"""Settling step, second form: edges inside src/composing/ from clang's resolved references (cg_refs.csv,
cg_defs.csv), virtual calls widened to every override in a derived class; edges from code outside the module
by name (as settle.py), with the legacy segments.  Usage: python3 settle2.py <repo> <batch> <segments> <cg-dir> <out>"""
import csv, os, sys, re, importlib.util
from collections import defaultdict, deque

repo, batch_path, seg_path, cgdir, out = sys.argv[1:6]
POLICY = os.environ.get("POLICY", "specific")
NSEGS = [(x.split(':')[0], int(x.split(':')[1]), int(x.split(':')[2])) for x in os.environ.get("NEUTRAL_SEGS", "").split(";") if x]
NEUTRAL = [x for x in os.environ.get("NEUTRAL_UNITS", "").split(";") if x]
EXCLUDE_ROOTS = [x for x in os.environ.get("EXCLUDE_ROOTS", "").split(";") if x]   # regexes on unit ids treated as legacy-arm code
spec = importlib.util.spec_from_file_location("gi", os.path.join(repo, "tools/audit/gen_inventory.py"))
gi = importlib.util.module_from_spec(spec); spec.loader.exec_module(gi)
MOD = "src/composing/"
FK = {'FUNCTION_DECL', 'CXX_METHOD', 'CONSTRUCTOR', 'DESTRUCTOR', 'FUNCTION_TEMPLATE', 'CONVERSION_FUNCTION'}

defs = {d['usr']: d for d in csv.DictReader(open(os.path.join(cgdir, 'cg_defs.csv'), encoding='utf-8'))}
units = {}
for u, d in defs.items():
    units[u] = dict(file=d['file'], kind='function' if d['kind'] in FK else 'type', name=d['name'], start=int(d['line']), end=int(d['end']))
edges, ledges = defaultdict(set), defaultdict(set)
for r in csv.DictReader(open(os.path.join(cgdir, 'cg_refs.csv'), encoding='utf-8')):
    c = r['caller']
    if c.startswith('FS:') and c not in units:
        units[c] = dict(file=c[3:], kind='file-scope', name='<file-scope>', start=0, end=0)
    if r['callee'] in defs and c in units:
        edges[c].add(r['callee'])
# virtual dispatch: a reference to a virtual method reaches the same-named method of every derived class
derived = defaultdict(set)
for u, d in defs.items():
    for b in filter(None, d['bases'].split(';')):
        derived[b].add(u)
def all_derived(c):
    seen, q = set(), [c]
    while q:
        x = q.pop()
        for y in derived.get(x, ()):
            if y not in seen:
                seen.add(y); q.append(y)
    return seen
methods_by_parent = defaultdict(list)
for u, d in defs.items():
    if d['kind'] == 'CXX_METHOD':
        methods_by_parent[d['parent']].append(u)
virt_extra = {}
for u, d in defs.items():
    if d['kind'] == 'CXX_METHOD' and d['virtual']:
        ex = set()
        for cls in all_derived(d['parent']):
            ex |= {m for m in methods_by_parent[cls] if defs[m]['name'] == d['name']}
        virt_extra[u] = ex
for c in list(edges):
    for t in list(edges[c]):
        edges[c] |= virt_extra.get(t, set())
# fallback: every name of a module definition standing in module code where clang recorded no reference to
# that spelling on that line becomes a by-name edge (clang's AST is incomplete where included headers are stubs)
clang_sites = set()
for r in csv.DictReader(open(os.path.join(cgdir, 'cg_refs.csv'), encoding='utf-8')):
    clang_sites.add((r['file'], int(r['line']), r['spelling']))
_byname = defaultdict(list)
for u, d in defs.items():
    _byname[d['name']].append(u)
_byfile = defaultdict(list)
for u, d in defs.items():
    _byfile[d['file']].append(u)
fallback = 0
import subprocess as _sp
for p in sorted(_byfile):
    if '/tests/' in p:
        continue
    b = gi.blank_code(open(os.path.join(repo, p), encoding='utf-8', errors='replace').read().replace('\r', ''))
    for k, ln in enumerate(b.split('\n')):
        for m in gi.IDENT.finditer(ln):
            n = m.group(0)
            if n not in _byname or (p, k + 1, n) in clang_sites:
                continue
            before = ln[:m.start()].rstrip()
            after = ln[m.end():].lstrip()
            member_access = before.endswith('.') or before.endswith('->')
            own = None
            for u in _byfile[p]:
                d = defs[u]
                if int(d['start']) <= k + 1 <= int(d['end']) and (own is None or int(d['end']) - int(d['start']) < int(defs[own]['end']) - int(defs[own]['start'])):
                    own = u
            if own is None:
                if p.endswith('.cpp'):
                    own = 'FS:' + p
                    units.setdefault(own, dict(file=p, kind='file-scope', name='<file-scope>', start=0, end=0))
                else:
                    continue
            if int(defs.get(own, {}).get('line', -1)) == k + 1 and defs[own]['name'] == n:
                continue   # the definition's own name
            if own in defs and defs[own]['kind'] not in FK:
                continue   # a type's body: member declarations and field types are not calls (types: clang's refs)
            for t in _byname[n]:
                if defs[t]['kind'] in FK and member_access and not after.startswith('('):
                    continue   # a field read through an object, not a call
                if t != own and t not in edges[own]:
                    edges[own].add(t); fallback += 1
print("fallback by-name edges inside the module:", fallback)
# every module declaration USR that has no definition: unresolved callee; reported
mod_by_name = defaultdict(list)
for u, d in defs.items():
    mod_by_name[d['name']].append(u)

# outside the module, by name
names = {r["name"]: r for r in csv.DictReader(open(os.path.join(repo, "tools/audit/specaudit/calls_names.csv"), encoding="utf-8"))}
specific = {n for n, r in names.items() if r["class"] == "specific"}
ext_files = sorted(r["file"] for r in csv.DictReader(open(os.path.join(repo, "tools/audit/specaudit/calls_files.csv"), encoding="utf-8"))
                   if r["reach"] != "none" and "/tests/" not in r["file"]) + ["tools/batch_analyze.cpp"]
segs = [(r["file"], int(r["first_line"]), int(r["last_line"])) for r in csv.DictReader(open(seg_path, encoding="utf-8"), delimiter="\t")]
def read(p):
    path = batch_path if p == "tools/batch_analyze.cpp" else os.path.join(repo, p)
    return open(path, encoding="utf-8", errors="replace").read().replace("\r", "")
finfo = {}
ext_by_name = defaultdict(list)
for p in ext_files:
    b = gi.blank_code(read(p)); lines = b.split("\n")
    us = []
    for f in gi.extract_functions(b):
        u = "X:%s:%d:%s" % (p, f["start_line"], f["name"])
        units[u] = dict(file=p, kind="function", name=f["name"], start=f["start_line"], end=f["end_line"])
        us.append(u); ext_by_name[f["name"]].append(u)
    u = "XS:%s" % p
    units[u] = dict(file=p, kind="file-scope", name="<file-scope>", start=1, end=len(lines))
    finfo[p] = (lines, us)
def owner(p, ln):
    lines, us = finfo[p]
    best = None
    for u in us:
        x = units[u]
        s = x["start"]; k = s - 1
        while k >= 1 and s - k <= 3 and lines[k - 1].strip() and not lines[k - 1].rstrip().endswith((";", "{", "}")):
            k -= 1
        s = k + 1
        if s <= ln <= x["end"] and (best is None or x["end"] - s < best[1]):
            best = (u, x["end"] - s)
    return best[0] if best else ("XS:%s" % p if p.endswith(".cpp") else None)
BRIDGE = re.compile(r"(notation(composing|implode|tuning|harmonicrhythm)bridge[a-z]*\.(cpp|h)|notationanalysisinternal\.h|batch_analyze\.cpp)$")
other_defined = {units[u]["name"] for u in units if u.startswith("X:") and not BRIDGE.search(units[u]["file"])}
for n in list(ext_by_name):
    keep = [u for u in ext_by_name[n] if BRIDGE.search(units[u]["file"])]
    if n in other_defined:
        keep = []
    ext_by_name[n] = keep
sites = {}
for p, (lines, us) in finfo.items():
    for k, ln in enumerate(lines):
        for m in gi.IDENT.finditer(ln):
            n = m.group(0)
            tg = []
            if n in names and (POLICY == "all" or n in specific):
                tg += mod_by_name.get(n, [])
            tg += ext_by_name.get(n, [])
            if not tg:
                continue
            o = owner(p, k + 1)
            if o is None:
                continue
            if any(f == p and a <= k + 1 <= z for f, a, z in NSEGS):
                continue
            leg = any(f == p and a <= k + 1 <= z for f, a, z in segs)
            for t in tg:
                if t != o:
                    (ledges if leg else edges)[o].add(t)
                    sites.setdefault((o, t), (k + 1, leg))
# units named as legacy-arm code by EXCLUDE_ROOTS: all their edges become legacy edges
for u in list(units):
    if any(re.search(rx, u) for rx in EXCLUDE_ROOTS):
        ledges[u] |= edges.pop(u, set())
        ledges[u].add(u)  # the unit itself is a legacy source

for u in list(units):
    if any(re.search(rx, u) for rx in NEUTRAL):
        edges.pop(u, None); ledges.pop(u, None)
def closure(starts, adjs):
    seen = set(starts); par = {s: None for s in starts}; q = deque(starts)
    while q:
        u = q.popleft()
        for a in adjs:
            for v in a.get(u, ()):
                if v not in seen:
                    seen.add(v); par[v] = u; q.append(v)
    return seen, par
S = set().union(*ledges.values()) if ledges else set()
RL, parL = closure(list(S), [edges, ledges])
excluded = {u for u in units if any(re.search(rx, u) for rx in EXCLUDE_ROOTS)}
roots = [u for u in units if u not in RL and u not in excluded and not u.startswith("XS:") and not any(re.search(rx, u) for rx in NEUTRAL)]
if os.environ.get("TRUE_ROOTS"):
    indeg = defaultdict(int)
    for a in (edges, ledges):
        for o, ts in a.items():
            for t in ts:
                if t != o: indeg[t] += 1
    def true_root(u):
        x = units[u]
        if not x["file"].startswith(MOD):
            return (not BRIDGE.search(x["file"])) or indeg[u] == 0
        if x["kind"] == "file-scope":
            return True
        if u in defs and defs[u]["virtual"]:
            return True
        if re.search(r"composing(module|configuration)\.cpp$", x["file"]):
            return True
        return False
    os.makedirs(out, exist_ok=True)
    dead = [u for u in roots if not true_root(u)]
    roots = [u for u in roots if true_root(u)]
    with open(os.path.join(out, "dead_roots.txt"), "w") as fh:
        for u in sorted(dead, key=lambda u:(units[u]["file"], units[u]["start"])):
            fh.write("%s\t%s\t%s\t%s\n" % (units[u]["file"], units[u]["start"], units[u]["kind"], units[u]["name"]))
Live, parLive = closure(roots, [edges])
exempt = RL - Live
def chain(par, u):
    r = []
    while u is not None:
        r.append(u); u = par[u]
    return r
def lab(u):
    x = units[u]
    return "%s@%s:%s" % (x["name"], x["file"].split("/")[-1], x["start"])
os.makedirs(out, exist_ok=True)
rows = []
for u in sorted(RL, key=lambda u: (units[u]["file"], units[u]["start"])):
    x = units[u]
    rows.append(dict(id=u, file=x["file"], kind=x["kind"], name=x["name"], start=x["start"], end=x["end"],
                     in_module="yes" if x["file"].startswith(MOD) else "no",
                     settled="exempt" if u in exempt else "live",
                     witness=" <- ".join(lab(v) for v in (chain(parLive, u) if u in Live else chain(parL, u)))))
with open(os.path.join(out, "settle2_%s.csv" % POLICY), "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, list(rows[0].keys()), lineterminator="\n"); w.writeheader(); w.writerows(rows)
exm = [u for u in exempt if units[u]["file"].startswith(MOD)]
print("policy %s: units %d, legacy sources %d, reached from the legacy arm %d (module %d), exempt %d (module: functions %d, types %d)" % (
    POLICY, len(units), len(S), len(RL), sum(1 for u in RL if units[u]['file'].startswith(MOD)), len(exempt),
    sum(1 for u in exm if units[u]["kind"] == "function"), sum(1 for u in exm if units[u]["kind"] == "type")))
if os.environ.get("BOUNDARY"):
    bnd = sorted({o for o, ts in edges.items() if o not in RL and ts & RL})
    res = []
    for b in bnd:
        kept, _ = closure([b], [edges])
        res.append((len({k for k in kept & RL if units[k]['file'].startswith(MOD)}), b))
    for n, b in sorted(res, reverse=True)[:60]:
        print("%5d %s" % (n, b))
if os.environ.get("REPORT"):
    unreached = [u for u in units if units[u]["file"].startswith(MOD) and u not in Live and u not in RL and units[u]["kind"] != "file-scope"]
    from collections import Counter as _C
    print("module units live (not legacy-reached) %d, legacy-reached %d, unreached %d" % (
        sum(1 for u in Live if units[u]["file"].startswith(MOD) and u not in RL), sum(1 for u in RL if units[u]["file"].startswith(MOD)), len(unreached)))
    for k, v in _C(units[u]["file"].split("composing/")[1] for u in unreached).most_common(25):
        print("   unreached", v, k)
    for n in os.environ["REPORT"].split(","):
        for u in units:
            if units[u]["name"] == n and units[u]["file"].startswith(MOD):
                print("   ", n, "live" if u in Live else ("exempt" if u in exempt else "unreached"))
