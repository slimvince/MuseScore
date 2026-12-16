"""Rows of population A (outside tests) placed against the settling result and the tags.
Usage: python3 rows.py <repo> <settle csv> <cg_defs.csv> <out-dir>"""
import csv, os, sys
from collections import defaultdict, Counter
repo, settle_csv, defs_csv, out = sys.argv[1:5]
SA = os.path.join(repo, "tools/audit/specaudit")
def rd(p, **kw):
    return list(csv.DictReader(open(p, encoding="utf-8", newline=""), **kw))
status = {r["id"]: r["settled"] for r in rd(settle_csv)}
defs = defaultdict(list)
for d in rd(defs_csv):
    defs[d["file"]].append((int(d["start"]), int(d["end"]), d["usr"], d["name"], d["kind"]))
def owner(f, ln):
    best = None
    for s, e, u, n, k in defs.get(f, ()):
        if s <= ln <= e and (best is None or e - s < best[1] - best[0]):
            best = (s, e, u, n, k)
    return best
tags = {r["file"]: r for r in rd(os.path.join(SA, "tag_table.csv"))}
utag = {r["unit"]: r for r in rd(os.path.join(SA, "unit_tag_table.csv"))}
units = defaultdict(list)
for r in rd(os.path.join(SA, "units.tsv"), delimiter="\t"):
    units[r["file"]].append(r)
def unit_of(f, ln):
    best = None
    for r in units[f]:
        if r["kind"] == "file-scope":
            continue
        s, e = int(r["first_line"]), int(r["last_line"])
        if s <= ln <= e and (best is None or e - s < int(best["last_line"]) - int(best["first_line"])):
            best = r
    if best is None:
        best = next(r for r in units[f] if r["kind"] == "file-scope")
    return best["unit"]
kinds = {"functions": "start_line", "literals": "line", "branches": "line", "fields": "line", "decls": "line",
         "crosslayer": "line", "io": "line"}
rows = []
for k, col in kinds.items():
    for r in rd(os.path.join(SA, "specaudit_%s.csv" % k)):
        f = r["file"]
        if not f.startswith("src/composing/") or "/tests/" in f or f not in tags:
            continue
        ln = int(r[col])
        o = owner(f, ln) if k != "crosslayer" else None
        st = status.get(o[2], "outside the legacy arm's reach") if o else "file scope"
        t = tags[f]
        if t["tag"] == "mixed":
            u = unit_of(f, ln)
            tag, ch = utag[u]["tag"], utag[u]["charters"]
        else:
            u, tag, ch = "", t["tag"], t["charters"]
        rows.append(dict(file=f, line=ln, kind=k, owner=(o[3] if o else ""), settled=("exempt" if st == "exempt" else "audited"),
                         reach=st, file_tag=t["tag"], file_status=t["status"], unit=u, tag=tag, charters=ch))
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "rows_settled.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, list(rows[0].keys()), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print("rows of A outside tests:", len(rows))
c = Counter(r["settled"] for r in rows); print("exempt:", c["exempt"], "audited:", c["audited"])
print("exempt rows by kind:", dict(Counter(r["kind"] for r in rows if r["settled"] == "exempt")))
print("exempt rows by row tag:", dict(Counter(r["tag"] for r in rows if r["settled"] == "exempt")))
print("exempt rows by file status:", dict(Counter(r["file_status"].split(" ")[0] for r in rows if r["settled"] == "exempt")))
ff = Counter(r["file"] for r in rows if r["settled"] == "exempt"); tot = Counter(r["file"] for r in rows)
whole = [f for f in ff if ff[f] == tot[f]]
print("files with every row exempt:", len(whole), "; files with some rows exempt:", len(ff))
def first(r):
    return r["tag"] in ("L0", "L1")
fp = [r for r in rows if first(r)]
print("L0/L1-tagged rows: %d, of them exempt %d, audited %d" % (len(fp), sum(r["settled"] == "exempt" for r in fp), sum(r["settled"] == "audited" for r in fp)))
mx = [r for r in rows if r["tag"] == "mixed" and set(r["charters"].split(",")) & {"L0", "L1"}]
print("rows of mixed units with L0 or L1 among their charters: %d, of them exempt %d" % (len(mx), sum(r["settled"] == "exempt" for r in mx)))
for u, n in sorted(Counter((r["unit"], r["settled"]) for r in mx).items()):
    print("   ", u[0], u[1], n)
