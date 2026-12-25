#!/usr/bin/env python3
"""One-off: clear the open-items register (the user's word of 2026-12-25, 11:38: "When you feel it is safe to clear the
register without loss of useful knowledge - do so"). Run once per part from any folder:

    python clear_register.py --repo <repository> --part 1 --date 2026-12-25   finished and replaced items; marks; new items
    python clear_register.py --repo <repository> --part 2 --date <date>       ONLY after the old analysis has been deleted
                                                                             and what the deletion would lose has been settled

It reads plan.json and gen_known_bugs.py beside it. It STOPS before writing anything when an item it would archive has
changed since the review, when an open item has no mark in the plan, or when a part was already applied. Nothing is erased: each
archived row goes word for word to the end of OPEN_ITEMS_ARCHIVE.md, a short row stays in the index's last section,
and the detail files are only added to. New items take the next free numbers.
"""
import argparse, ast, hashlib, json, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser(); ap.add_argument('--repo', required=True); ap.add_argument('--part', type=int, choices=(1, 2), required=True)
ap.add_argument('--date', required=True); A = ap.parse_args()
P = json.load(open(os.path.join(HERE, 'plan.json'), encoding='utf-8'))
p = lambda *x: os.path.join(A.repo, *x)
rd = lambda f: open(p(f), encoding='utf-8', newline='').read().replace('\r\n', '\n')
def wr(f, t):
    with open(p(f), 'w', encoding='utf-8', newline='\n') as h: h.write(t)
def stop(m): sys.exit('STOP, nothing written: ' + m)
split = lambda l: [c.strip() for c in l.strip().strip('|').split(' | ')]
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()[:16]
num = lambda i: int(i.split('-')[1])
BY = f'on the user\'s word of 2026-12-25, 11:38'
SECT = '## Z. Archived items: finished or replaced (short rows, so that every number stays findable)'
lines = rd('OPEN_ITEMS.md').rstrip('\n').split('\n')
row = {split(l)[0]: (n, l, split(l)) for n, l in enumerate(lines) if l.startswith('| OI-')}
is_open = lambda i: not row[i][2][4].startswith('✅')
marked = any(re.match(r'\[(BUG|CHOICE|TO DO|IDEA|RECORDS|OLD)', r[2][1]) for r in row.values())
target = P['close'] if A.part == 1 else P['old']
PLAN = 'records/cowork/fix_plan/fix_plan_2026_12_25.md'; REC = 'records/cowork/register_clearing_2026_12_25'
if not os.path.exists(p(PLAN)): stop(f'{PLAN} is not in the repository; many archived items name it as the place where their facts live, so land it first')
if A.part == 1 and marked: stop('part 1 was already applied')
arch_doc = rd('ARCHITECTURE.md'); PT = 'Tracked at `OPEN_ITEMS.md` OI-62.' if A.part == 1 else 'tracked as OI-108(b)'
if arch_doc.count(PT) != 1: stop(f'ARCHITECTURE.md: expected once: {PT}')
if A.part == 2 and not marked: stop('part 1 comes first')
bare = lambda l: re.sub(r'^(\| OI-\d+ \| )\[[A-Z][^\]]*\] ', r'\1', l)
missing = [i for i in target if i not in row]
if missing: stop('not in the index: ' + ', '.join(missing))
if A.part == 2 and not any(is_open(i) for i in target): stop('part 2 was already applied')
moved = [i for i in target if i in P['sha'] and is_open(i) and sha(bare(row[i][1])) != P['sha'][i]]
if moved: stop('changed since the review, read again first: ' + ', '.join(moved))
if A.part == 1:
    un = [i for i in row if is_open(i) and i not in P['marks'] and i not in P['close']]
    if un: stop('open items without a mark in plan.json, add one for each: ' + ', '.join(un))
nxt = max(map(num, row)) + 1; ID = {}
STEPKEY = lambda k: f'step:{k}'
if A.part == 1:
    for b in P['new']: ID[b['key']] = f'OI-{nxt}'; nxt += 1
    for k in sorted(P['steps'], key=int): ID[STEPKEY(k)] = f'OI-{nxt}'; nxt += 1
    json.dump(ID, open(os.path.join(HERE, 'numbers_given.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
else: ID = json.load(open(os.path.join(HERE, 'numbers_given.json'), encoding='utf-8'))
cont = {i: list(dict.fromkeys(ID.get(b, b) for b in L)) for i, L in P['cont'].items()}
arch = rd('OPEN_ITEMS_ARCHIVE.md').rstrip('\n'); stubs = []
for i in sorted(target, key=num):
    n, l, c = row[i]; go = f' Still useful parts: {", ".join(cont[i])}.' if i in cont else ''
    if is_open(i):
        w, r = P['why'][i]; st = f'✅ {w} {A.date} — {r.rstrip(".")}; {BY}.'
    else: st = c[4]
    if 'ARCHIVED 20' in c[2]: d = c[2] + ('.' + go if go else '')
    else:
        arch += (f'\n\n> **From `OPEN_ITEMS.md`, row {i}.** Moved word for word on {A.date}, {BY}; read in full before the move '
                 f'(`records/cowork/register_clearing_2026_12_25/`).\n\n' + bare(l))
        d = f'→ ARCHIVED {A.date}: the full row is in `OPEN_ITEMS_ARCHIVE.md`' + ('.' + go if go else '')
        if not is_open(i): st = st if len(st) < 170 else st[:150].rsplit(' ', 1)[0] + ' … → full status in `OPEN_ITEMS_ARCHIVE.md`'
    name = re.sub(r'^\[[A-Z][^\]]*\] ', '', c[1])
    stubs.append(f'| {i} | {name} | {d} | {c[3]} | {st} | {c[5]} |')
gone = {row[i][0] for i in target}
SRC = '`records/cowork/register_clearing_2026_12_25/`'
WHERE = '> Where the useful facts of each archived item live now: `records/cowork/register_clearing_2026_12_25/where_each_fact_lives.csv`, one line per fact, by item number. The full rows are in `OPEN_ITEMS_ARCHIVE.md`.'
HEAD = '> STATUS IS AUTHORITATIVE IN THE INDEX (OPEN_ITEMS.md) — this file carries narrative and provenance only and is NEVER the status of record'
body = []
for n, l in enumerate(lines):
    if n in gone: continue
    if A.part == 1 and l.startswith('| OI-'):
        i = split(l)[0]
        if is_open(i): l = l.replace(f'| {i} | ', f'| {i} | {P["marks"][i]} ', 1)
    body.append(l)
new_files = {}; add = {}
TH = ['| ID | name | description | layer / gate | status | detail |', '|---|---|---|---|---|---|']
if A.part == 1:
    nr = []
    for b in P['new']:
        i = ID[b['key']]
        nr.append(f'| {i} | {b["mark"]} {b["name"]} | {b["desc"]} | {b["layer"]} | OPEN — rowed {A.date} (Cowork, the review of the register, {SRC}) | [detail](open_items/{i}.md) |')
        new_files[i] = f'# {i} — {b["name"]}\n\n{HEAD}\n\n**Rowed {A.date} (Cowork)** from the review of all known bugs ({SRC}); checked in the code at `c737f8e795`.\n\n{b["sec"]}\n\n*Resolution belongs in the INDEX row; dated notes may be appended here.*\n'
    for k in sorted(P['steps'], key=int):
        i = ID[STEPKEY(k)]; t = f'Read at step {k}: what older, archived items found'
        nr.append(f'| {i} | [TO DO, step {k}] {t} | Facts, traps and unfinished parts from archived items that step {k} of the plan needs; read when the step is prepared, and closed when each point has its place in the step. | the analysis and its measurements | OPEN — rowed {A.date} (Cowork, the clearing of the register, {SRC}) | [detail](open_items/{i}.md) |')
        new_files[i] = f'# {i} — {t}\n\n{HEAD}\n\n**Rowed {A.date} (Cowork)** when the register was cleared {BY}. Each point was found in an archived item and in no place that is still read. Code lines are as of `c737f8e795`.\n\n' + '\n'.join(f'- **{o}:** {x}' for o, x in P['steps'][k]) + '\n\n*Resolution belongs in the INDEX row; dated notes may be appended here.*\n'
    for i, L in P['notes'].items(): add.setdefault(i, []).append(f'**Note {A.date} (Cowork), from archived items ({SRC}):**\n\n' + '\n'.join(f'- **{o}:** {x}' for o, x in L))
    for i, L in P['sections'].items(): add.setdefault(i, []).extend(L)
    body += ['', '## Y. Added when the register was cleared (2026-12-25)', ''] + TH + nr + ['', SECT, '', WHERE, ''] + TH
else:
    if SECT not in body: stop('the section for archived items is not there')
def key(l): return num(split(l)[0])
z = body.index(SECT); tail = [l for l in body[z:] if l.startswith('| OI-')]; body = [l for n, l in enumerate(body) if not (n > z and l.startswith('| OI-'))]
while body[-1] == '': body.pop()
body += sorted(tail + stubs, key=key)
# the verdict table: verdicts of rows that close move to the retired ones, whole
G = 'tools/audit/gen_nongating_apparatus_rows.py'; src = rd(G); tree = ast.parse(src); sl = src.split('\n'); ret = []; cut = set()
for node in tree.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') in ('V', 'RETIRED_VERDICTS'):
        if node.targets[0].id == 'RETIRED_VERDICTS': rline = node.lineno; continue
        for k, v in zip(node.value.keys, node.value.values):
            if k.value in target:
                seg = sl[k.lineno - 1:v.end_lineno]
                last = seg[-1][:v.end_col_offset if v.end_lineno > k.lineno else None]
                b = len(last.encode()) and last.rstrip().rstrip(',')
                assert b.endswith(')'), k.value
                seg[-1] = b[:-1] + ','; seg += [f'              "RETIRED {A.date} - the row was archived when the register was cleared, {BY}."),']
                ret += seg; cut |= set(range(k.lineno - 1, v.end_lineno))
out = [l for n, l in enumerate(sl) if n not in cut]
at = next(n for n, l in enumerate(out) if l.startswith('RETIRED_VERDICTS'))
out[at + 1:at + 1] = ret; gsrc = '\n'.join(out); ast.parse(gsrc)
if A.part == 1:
    R = 'docs/rules/open_items_register.md'; rule = rd(R).rstrip('\n') + f'''

**★ RULE (g) — EVERY OPEN ROW SAYS WHAT IT IS, AND THE LIST OF KNOWN BUGS IS GENERATED (proposed to the user
2026-12-25, 11:36; the user, 11:38: "When you feel it is safe to clear the register without loss of useful knowledge - do
so").** The name cell of every open row begins with one mark: a bug, an open choice, work to do, an idea, upkeep of
records, or a part of the old analysis, with its step of the 12-step plan. A bug's detail file carries its text in
plain words. `tools/audit/gen_known_bugs.py` owns the marks and the form of that text, writes `docs/known_bugs.md`,
and with `--check` fails when a mark, a text or the list is missing or stale. Run it with the other register checks.
A finished or replaced row goes word for word to `OPEN_ITEMS_ARCHIVE.md` once its useful parts have a place that is
still read; a short row stays in the index's last section, and its detail file stays where it is.
'''
    B = 'docs/rules/bash_rules.md'; bash = rd(B).rstrip('\n') + '''

**Search for users of code with `git grep`** (from OI-395, 2026-12-25). The Grep tool leaves out files that `.gitignore`
matches, also when they are tracked: nine tracked `tools/cc_*` scripts are invisible to it. "Nobody uses this" is
established only by `git grep`, and code that reads source files as text must be looked for as well (OI-157).
'''
    D = 'DEFECT_TYPES.md'; dt = rd(D); k = dt.index('| DT-35 |'); e = dt.index('\n', k); r35 = dt[k:e]
    cell = r35.split(' | '); cell[3 - 0] = cell[3] + '; also hits (2026-12-25, from OI-333, OI-381, OI-432): a check that re-reads a saved result instead of making it again; a check that recomputes a figure with the same wrong definition; a before-and-after comparison of output that the run never writes' if len(cell) > 3 else stop('DT-35 has another form')
    dt = dt[:k] + ' | '.join(cell) + dt[e:]
    wr(R, rule); wr(B, bash); wr(D, dt); shutil.copyfile(os.path.join(HERE, 'gen_known_bugs.py'), p('tools/audit/gen_known_bugs.py'))
    t = rd('tools/audit/gen_known_bugs.py'); wr('tools/audit/gen_known_bugs.py', t)
for i, L in add.items():
    f = f'open_items/{i}.md'; wr(f, rd(f).rstrip('\n') + '\n\n' + '\n\n'.join(L) + '\n')
for i, t in new_files.items(): wr(f'open_items/{i}.md', t)
wr('ARCHITECTURE.md', arch_doc.replace(PT, f'Tracked at `OPEN_ITEMS.md` {ID["step:11"]} (before: OI-62).' if A.part == 1 else f'tracked in {ID["step:1"]} (before: OI-108(b))'))
os.makedirs(p(REC), exist_ok=True)
for f in ('README.md', 'where_each_fact_lives.csv', 'fresh_reader.csv', 'plan.json', 'numbers_given.json', 'clear_register.py', 'prove.py'):
    if os.path.exists(os.path.join(HERE, f)) and os.path.abspath(HERE) != os.path.abspath(p(REC)): shutil.copyfile(os.path.join(HERE, f), p(REC, f))
if A.part == 1:  # the table is written with step names; give it the numbers handed out just now
    t = rd(REC + '/where_each_fact_lives.csv')
    for k, i in ID.items(): t = re.sub(r'\b' + re.escape(k) + r'\b', i, t) if k.startswith('step:') else t
    wr(REC + '/where_each_fact_lives.csv', t)
wr('OPEN_ITEMS.md', '\n'.join(body) + '\n'); wr('OPEN_ITEMS_ARCHIVE.md', arch + '\n'); wr(G, gsrc)
print(f'part {A.part}: {len(target)} items in the archive section now, {len(new_files)} new items, {len(add)} detail files added to')
for c in (['tools/audit/gen_known_bugs.py'], ['tools/audit/gen_nongating_apparatus_rows.py']):
    r = subprocess.run([sys.executable] + c, cwd=A.repo, capture_output=True, text=True, encoding='utf-8'); print(c[0], r.returncode, (r.stdout + r.stderr).strip()[-600:])
