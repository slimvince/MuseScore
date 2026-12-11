#!/usr/bin/env python3
"""The checking script of step 4 of `cowork_research_placement_procedure_2026_12_02.md`: pointers in both directions
between the research ledger, the research sorting and the specification files. Written 2026-12-11 by the Cowork
session started 00:54 that day, for the ruling of 2026-12-09, 22:21 ("Claude Code applies the list in one run with the
placement procedure's step 4 checking script"). It reads and prints only; it changes no file.

Usage (from the repository root, after the research lines are applied):
  python3 -I reading_pass/tools/research_pointer_check.py "$PWD" reading_pass/research_edit_list_2026_12_10.md

What it reads: `reading_pass/research_ledger.md` (the identifiers in its "## Entries" table); the live placement rows of
`reading_pass/research_sorting.md` (tables headed "Identifier" or "New item", above "## Corrections of 2026-12-05", the
same rows gen_research_edit_list.py reads); the readable edit list named (its place headings and its table "Every
clause and what was done with it"); and the six specification files at the repository root.

Checks; each failure is printed, and the script ends with exit 2 if any check fails:
  P1 every placement row has a class (a non-empty Class cell);
  P2 every identifier a placement row names is in the ledger;
  P3 every ledger entry has at least one placement row; the entries with none are counted and listed as unsorted
     (the procedure's "count of unsorted entries"); any unsorted entry is a failure;
  P4 every identifier written in a specification file (in a bullet starting "- Research" or "  - Research", or in
     the paragraph of candidates in FRAMEWORK.md §8.7) is a row label of the sorting (its identifier with its part);
  P5 every clause the edit list's table decides "write:<places>" has its row label, under its class, in the Research
     bullet of each of those places, and every clause decided "cand:parallel" or "cand:block" has its row label in
     that group of the §8.7 paragraph (the procedure's "a destination does not contain its identifier").

How P5 finds a place's bullet (LIMITS, declared): the edit list's place headings "### <places> — line N
(`<first 70 characters of the place's first line>`)" are taken per file in the order of N; each place's start is the
first line after the previous place's start whose stripped text starts with those characters; the file is then read
once, a start opening its place and each Research bullet closing the innermost open place. A start the file does not
have, a bullet with no open place, or a place left without a bullet fails. An earlier line that happens to start with
the same characters would be taken as the start; the stack check would then most likely fail, not pass silently. A place whose first line no longer starts with the recorded characters
fails, so the script must be re-aimed (its edit list regenerated) once the specification files' place lines change.
"""
import re, sys, os, collections

MS, EL = sys.argv[1], sys.argv[2]
def rd(p): return open(os.path.join(MS, p), encoding='utf-8').read().split('\n')
SPECS = ['FRAMEWORK.md', 'cowork_derived_specification_l0_l1_2026_09_03.md',
         'cowork_derived_specification_l2_2026_10_10.md', 'cowork_derived_specification_l3_2026_11_08.md',
         'cowork_derived_specification_voice_leading_axis_2026_12_02.md',
         'cowork_derived_specification_measurement_design_2026_12_09.md']
SHOW = {'Confirmation': 'Confirmation', 'Our current method rules otherwise': 'Our current method rules otherwise, unmeasured',
        'Alternative path or building block': 'Alternative path or building block', 'Candidate answer': 'Candidate answer',
        'Measurement input': 'Measurement input'}
fails = []
def fail(k, m): fails.append((k, m))

# ledger
LG = rd('reading_pass/research_ledger.md')
s = LG.index('## Entries'); e = next(i for i in range(s + 1, len(LG)) if LG[i].startswith('## '))
ledger = [l.split('|')[1].strip() for l in LG[s:e] if l.startswith('| ') and not l.startswith('| Identifier')]
LS = set(ledger)

# sorting rows (as gen_research_edit_list.py's rows())
L = rd('reading_pass/research_sorting.md')
END = next(i for i, l in enumerate(L) if l.startswith('## Corrections of 2026-12-05'))
rowsl = []; cur = None
for i in range(END):
    l = L[i]
    if l.startswith('|') and i + 1 < END and L[i + 1].startswith('|---'):
        cur = l.split('|')[1].strip(); continue
    if l.startswith('|---') or not l.startswith('| ') or cur not in ('Identifier', 'New item'): continue
    c = [x.strip() for x in l.strip()[1:-1].split('|')]
    if cur == 'Identifier': ident, part, cls = c[0], c[1], c[3]
    else: ident, part, cls = c[0], '—', c[4]
    rowsl.append((i + 1, ident, part, cls))
labels = set()
for ln, ident, part, cls in rowsl:
    if not cls: fail('P1', 'sorting line %d: %s has no class' % (ln, ident))
    if ident not in LS: fail('P2', 'sorting line %d: %s is not in the ledger' % (ln, ident))
    base = ident + (' ' + part if part != '—' else '')
    labels.add(base)
    for p in re.findall(r'\(([a-d])\) ', cls): labels.add('%s (%s)' % (base, p))
placed = {r[1] for r in rowsl}
unsorted = [x for x in ledger if x not in placed]
for x in unsorted: fail('P3', 'ledger entry %s has no placement row' % x)

# specification files: Research bullets and the §8.7 paragraph
TXT = {f: rd(f) for f in SPECS}
RB = re.compile(r'^(  )?- Research(?:, for the [^.]*)?\. (.*)$')
CL = '|'.join(re.escape(v) for v in SHOW.values())
def parse_bullet(rest):
    out = {}
    for m in re.finditer(r'(%s): (.*?)\.(?= (?:%s):|$)' % (CL, CL), rest):
        out[m.group(1)] = [x.strip() for x in split_list(m.group(2))]
    return out
def split_list(s):
    out, d, b = [], 0, ''
    for ch in s:
        if ch == '(': d += 1
        if ch == ')': d -= 1
        if ch == ',' and d == 0: out.append(b); b = ''
        else: b += ch
    out.append(b); return out
OPEN87 = 'A candidate parallel method listed in `FRAMEWORK.md` §8.7 is not admitted; admitting one is a separate ruling that changes the algorithm. Candidate parallel methods: '
p87 = [l for l in TXT['FRAMEWORK.md'] if l.startswith(OPEN87)]
if len(p87) != 1: fail('P5', 'the §8.7 paragraph of candidates found %d times' % len(p87)); groups = {'parallel': [], 'block': []}
else:
    m = re.match(re.escape(OPEN87) + r'(.*)\. Candidate building blocks: (.*)\.$', p87[0])
    groups = {'parallel': [x.strip() for x in split_list(m.group(1))], 'block': [x.strip() for x in split_list(m.group(2))]}
written = 0
for f in SPECS:
    for n, l in enumerate(TXT[f], 1):
        m = RB.match(l)
        if not m: continue
        for c, labs in parse_bullet(m.group(2)).items():
            for x in labs:
                written += 1
                if x not in labels: fail('P4', '%s:%d: %s is not a row label of the sorting' % (f, n, x))
for g in groups.values():
    for x in g:
        written += 1
        if x not in labels: fail('P4', 'FRAMEWORK.md §8.7 paragraph: %s is not a row label of the sorting' % x)

# P5 from the edit list
E = open(EL, encoding='utf-8').read().split('\n')
anchors = {}; curf = None
for l in E:
    if l.startswith('## Points settled'): break
    m = re.match(r'^## `(.+)`$', l)
    if m: curf = m.group(1); continue
    m = re.match(r'^### (.+) — line (\d+) \(`(.*)`\)$', l)
    if m and curf:
        grp = m.group(1)
        for pl in grp.split(' and '):
            anchors[pl] = (curf, int(m.group(2)), m.group(3), grp)
t0 = E.index('## Every clause and what was done with it')
dec = []
for l in E[t0:]:
    if not l.startswith('| ') or l.startswith('| Sorting line'): continue
    c = [x.strip() for x in l.strip()[1:-1].split('|')]
    dec.append((c[1], c[2], '|'.join(c[5:-1])))   # a decision naming several places holds '|', unescaped
# Each place's bullet: per file, the places are taken in the order of their recorded line numbers, and each start is
# the first line after the previous place's start whose stripped text starts with the recorded characters; then the
# file is read once, a start opening its place and a Research bullet closing the innermost open place (places nest,
# e.g. a statement inside a section that ends with its own bullet).
own = {}
for f in SPECS:
    grps = sorted({(v[1], v[2], v[3]) for v in anchors.values() if v[0] == f})
    t = TXT[f]; prev = -1; starts = {}
    for n_, a, grp in grps:
        k = next((x for x in range(prev + 1, len(t)) if t[x].strip().startswith(a)), None)
        if k is None: fail('P5', '%s: the start of %s (line %d) not found' % (f, grp, n_)); continue
        starts[k] = grp; prev = k
    stack = []
    for x, l in enumerate(t):
        if x in starts: stack.append(starts[x])
        m = RB.match(l)
        if m:
            if not stack: fail('P5', '%s:%d: a Research bullet with no open place' % (f, x + 1)); continue
            own[stack.pop()] = parse_bullet(m.group(2))
    for grp in stack: fail('P5', '%s: no Research bullet for %s' % (f, grp))
def bullets_at(pl):
    g = anchors[pl][3]
    return [own[g]] if g in own else []
checked = 0
for lab, cls, d in dec:
    for part in d.split(' + '):
        if part.startswith('write:'):
            for pl in part[6:].split('|'):
                checked += 1
                if pl not in anchors: fail('P5', '%s: place %s has no heading in the edit list' % (lab, pl)); continue
                if not any(lab in b.get(SHOW.get(cls, cls), []) for b in bullets_at(pl)):
                    fail('P5', '%s (%s) not in the Research bullet of %s' % (lab, cls, pl))
        elif part.startswith('cand:'):
            checked += 1
            if lab not in groups.get(part[5:], []): fail('P5', '%s not in the §8.7 %s group' % (lab, part[5:]))

print('ledger entries %d; placement rows %d; unsorted %d; labels written in the specifications %d; destinations checked %d'
      % (len(ledger), len(rowsl), len(unsorted), written, checked))
for k in ('P1', 'P2', 'P3', 'P4', 'P5'):
    ms = [m for kk, m in fails if kk == k]
    print('%s %s' % (k, 'pass' if not ms else 'FAIL (%d)' % len(ms)))
    for m in ms[:40]: print('   ', m)
sys.exit(2 if fails else 0)
