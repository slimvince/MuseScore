#!/usr/bin/env python3
"""Generates the measurement list of the ruling of 2026-12-09, 22:21: every row of the research sorting that names it.

Reads reading_pass/research_sorting.md (the placement rows above its corrections sections), the ledger
(reading_pass/research_ledger.md, for the names of ledger entries) and the hand decisions on chapter 5
(reading_pass/research_measurement_list_chapter5.tsv); writes the list. Documentation only: it changes no
specification and no algorithm; chapter 6 of the measurement-design specification takes the list as its input.

A row part is on the list when one of its destination clauses is a measurement clause in the sense of
gen_research_edit_list.py's classify() (role 'measurement'), or names the measurement list, "standing file §6" or
§4, or the measurement-design inputs anywhere in the clause. The functions rows(), split_top(), parts(),
base_class() and classify() are copied unchanged from gen_research_edit_list.py (SHA-256 recorded in the output),
so both lists read the sorting file the same way.

Usage (on the computer, from the repository root):
  python3 -I reading_pass/tools/gen_research_measurement_list.py "$PWD" reading_pass/research_measurement_list_chapter5.tsv OUT.md

Stops (exit 2) if a hand decision names no row part of the list or names one twice, or names a fact that is not
one of chapter 5's.
"""
import re, sys, os, hashlib, collections
MS, HAND, OUTMD = sys.argv[1:4]
SRC = os.path.join(MS, 'reading_pass/research_sorting.md')
raw = open(SRC, 'rb').read(); SHA = hashlib.sha256(raw).hexdigest()
L = raw.decode('utf-8').split('\n')
END = next(i for i, l in enumerate(L) if l.startswith('## Corrections of 2026-12-05'))
CLASSES = ['Confirmation', 'Our current method rules otherwise', 'Alternative path or building block',
           'Candidate answer', 'New question', 'Measurement input', 'Outside our layers']
OURS = re.compile(r'(?<![\w-])(L2-S\d+|L3-S\d+|OQ-L2-\d+|OQ-L3-\d+|OQ-M\d+|M-S\d+|MP-\d+|SP-\d+|PW-\d+|VC-\d+|IC-L\d|DP-[A-Z]+|DP\d+|R-\d+|S-\d+|OQ-\d+|C-\d+)(?![\w-])')

# ---- copied unchanged from gen_research_edit_list.py ----
def rows():
    cur = None
    for i in range(END):
        l = L[i]
        if l.startswith('|') and i + 1 < END and L[i + 1].startswith('|---'):
            cur = l.split('|')[1].strip(); continue
        if l.startswith('|---') or not l.startswith('| ') or cur not in ('Identifier', 'New item'):
            continue
        c = [x.strip() for x in l.strip()[1:-1].split('|')]
        if cur == 'Identifier':
            ident, part, path, cls, dest = c[:5]
        else:
            ident, _, _, path, cls, dest = c[:6]; part = '—'
        yield i + 1, ident, part, cls, dest

def split_top(s, sep=';'):
    out, depth, buf = [], 0, ''
    for ch in s:
        if ch in '([': depth += 1
        if ch in ')]': depth -= 1
        if ch == sep and depth == 0:
            out.append(buf.strip()); buf = ''
        else:
            buf += ch
    if buf.strip(): out.append(buf.strip())
    return out

def parts(cls, dest):
    """Pairs (part letter or '', class, destination text)."""
    if re.match(r'\(a\) ', cls):
        cp = re.findall(r'\(([a-d])\) ([^;]+)', cls)
        idx = [m.start() for m in re.finditer(r'(?:^|; )\(([a-d])\) ', dest)]
        letters = [re.match(r'(?:; )?\(([a-d])\) ', dest[k:]).group(1) for k in idx]
        segs = {}
        for n, k in enumerate(idx):
            e = idx[n + 1] if n + 1 < len(idx) else len(dest)
            segs[letters[n]] = re.sub(r'^(?:; )?\([a-d]\) ', '', dest[k:e]).strip()
        return [(p, c.strip(), segs.get(p)) for p, c in cp]
    return [('', cls, dest)]

def base_class(c):
    for k in CLASSES:
        if c.startswith(k): return k
    return None

def classify(clause, bc):
    """Returns (role, write, hand): role of the clause; identifiers of ours to write; reason for hand, or ''."""
    lc = clause.lower()
    ours = list(dict.fromkeys(OURS.findall(clause)))
    if 'new open question' in lc or lc.startswith('proposed to the user'):
        return 'new-question', [], ''
    if 'attached to the question whether' in lc:
        return 'pending-question', [], ''
    if '§8.7' in clause or 'candidate parallel method' in lc:
        role = 'candidate-8.7'
    elif re.sub(r'^(the|and)\s+', '', lc).startswith(('measurement list', 'standing file §6', 'standing file §4', 'measurement-design inputs')):
        role = 'measurement'
    elif 'kept in the ledger' in lc or lc.startswith('ledger'):
        role = 'ledger'
    else:
        role = 'statement'
    hand = []
    if role == 'candidate-8.7':
        if re.match(r'beside `FRAMEWORK\.md` §8\.7', clause): hand.append('beside §8.7')
        if re.search(r'kept out|keeps it out|no candidate parallel method|only through (?:a|the) redesign|under the bars', lc): hand.append('negative or conditional')
        if ours: hand.append('ours named in a §8.7 clause')
        if re.search(r'\bunless\b', lc): hand.append('unless')
        return role, ours, '; '.join(dict.fromkeys(hand))
    if not ours:
        if role == 'statement' and 'beside' in lc: return 'section-target', [], 'a section, not a statement identifier'
        return (role if role != 'statement' else 'note'), [], ''
    if re.search(r'\bwhether\b', lc) and not re.match(r'(beside|attached to)\b', lc): hand.append('whether')
    m = re.search(r'\bunless\b', clause)
    if m and OURS.search(clause[m.end():]): hand.append('unless')
    if any(x.startswith('C-') for x in ours): hand.append('C-n: which file')
    if bc in ('New question', 'Outside our layers') or bc is None: hand.append('class ' + str(bc))
    return role, ours, '; '.join(hand)


# ---- end of the copied part ----

def die(m):
    sys.stderr.write('STOP: ' + m + '\n'); sys.exit(2)

EDIT_GEN = os.path.join(MS, 'reading_pass/tools/gen_research_edit_list.py')
GEN_SHA = hashlib.sha256(open(EDIT_GEN, 'rb').read()).hexdigest()
LEDGER = os.path.join(MS, 'reading_pass/research_ledger.md')
LED_SHA = hashlib.sha256(open(LEDGER, 'rb').read()).hexdigest()
HAND_SHA = hashlib.sha256(open(HAND, 'rb').read()).hexdigest()
names = {}
for l in open(LEDGER, encoding='utf-8'):
    if l.startswith('| ') and not l.startswith('| Identifier'):
        c = [x.strip() for x in l.strip()[1:-1].split('|')]
        if len(c) >= 3: names[c[0]] = c[2]

def rows_full():
    cur = None
    for i in range(END):
        l = L[i]
        if l.startswith('|') and i + 1 < END and L[i + 1].startswith('|---'):
            cur = l.split('|')[1].strip(); continue
        if l.startswith('|---') or not l.startswith('| ') or cur not in ('Identifier', 'New item'):
            continue
        c = [x.strip() for x in l.strip()[1:-1].split('|')]
        if cur == 'Identifier':
            ident, part, path, cls, dest = c[:5]; name = names.get(ident)
            if name is None: die('no ledger name for ' + ident)
        else:
            ident, name, _, path, cls, dest = c[:6]; part = '—'
        yield i + 1, ident, part, name, path, cls, dest

NAMES_IT = re.compile(r'measurement list|standing file §[46]|measurement-design input', re.I)
FACTS = ['quality', 'bass note', 'phrase ends', 'cadence', 'sections', 'figured bass', 'harmonic rhythm', 'calibration']
items = []
for line, ident, part, name, path, cls, dest in rows_full():
    for p, c, d in parts(cls, dest):
        if d is None: die('no destination part for %s %s' % (ident, p))
        bc = base_class(c)
        mc = [cl for cl in split_top(d) if classify(cl, bc)[0] == 'measurement' or NAMES_IT.search(cl)]
        if not mc: continue
        label = ident + (' ' + part if part != '—' else '') + (' (' + p + ')' if p else '')
        items.append(dict(line=line, label=label, cls=bc, name=name, path=path, clauses=mc))
labs = collections.Counter(x['label'] for x in items)
dup = [k for k, v in labs.items() if v > 1]
if dup: die('label on two rows: ' + ', '.join(dup))
byl = {x['label']: x for x in items}
seen = set()
for l in open(HAND, encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    lab, facts, why = l.rstrip('\n').split('\t')
    if lab not in byl: die('hand decision names no row of the list: ' + lab)
    if lab in seen: die('hand decision twice: ' + lab)
    seen.add(lab)
    fs = [f.strip() for f in facts.split(';')]
    for f in fs:
        if f not in FACTS: die('not a chapter 5 fact: %s (%s)' % (f, lab))
    byl[lab]['ch5'] = fs; byl[lab]['why'] = why

W = []; w = W.append
n5 = sum('ch5' in x for x in items)
w('# The measurement list: every research row that names it — generated 2026-12-10')
w('')
w('> Generated by `reading_pass/tools/gen_research_measurement_list.py` from `reading_pass/research_sorting.md` (SHA-256 `%s`), `reading_pass/research_ledger.md` (`%s`, for the names of ledger entries) and the hand decisions in `reading_pass/research_measurement_list_chapter5.tsv` (`%s`); the row-reading functions are copied unchanged from `reading_pass/tools/gen_research_edit_list.py` (`%s`). Ruled 2026-12-09, 22:21 (`records/cowork/rulings/cowork_rulings_log.md`): "one measurement list built from every row that names it, rows needing chapter 5\'s facts marked as waiting for chapter 5"; chapter 6 of the measurement-design specification takes the whole list as its input. **Documentation only: no algorithm is changed, nothing is written into a specification, and no metric or ground truth is chosen here.**' % (SHA, LED_SHA, HAND_SHA, GEN_SHA))
w('>')
w('> **Which rows.** A row part is listed when one of its destination clauses (split at top-level semicolons, as for the edit list) begins with "measurement list", "standing file §6", "standing file §4" or "measurement-design inputs", or names one of them anywhere in the clause. "Standing file §6" and "§4" are the measurement list under older names (the standing file\'s former numbering; now §4 of `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, *For the measurement-design phase*). Rows of class "New question" are listed, but their question is put to the user before anything is built on them; "Outside our layers" rows name no measurement list and are not here. Batches 27 to 31 carry no class; their tables are not Identifier or New item tables, so the generator does not read them.')
w('>')
w('> **Waits for chapter 5.** Chapter 5 is "the other published facts: the chord\'s quality and bass note, phrase ends, the cadence and its type, the grouping into sections, the figured bass, the harmonic rhythm, and the calibration of the published uncertainty; for each, whether any held corpus annotates it" (`ratification_surfaces/cowork_measurement_design_granularity_surface_2026_12_09.md`, §1 item 2). A row is marked when what it proposes to measure, by its name, its measurement clause or its reason, is one of those facts or is graded on one; a corpus or reference row is marked when it annotates one of those facts, since chapter 5 asks whether any held corpus does. "In part" in the reason means the row also measures facts of chapters 1 to 3. A method comparison is marked only when its own row says it grades a chapter 5 fact; one that measures whether readings survive is not. The decisions are by hand, each with its reason; [reading] marks a decision that is my reading of the row, open to the user\'s correction. Three general readings stand behind several of them: the harmonic rhythm is a chord\'s own length as a fact in itself, and a row that measures where chord boundaries fall is not marked for it, M-S13 of chapter 2 grading boundary placement (ruled 2026-12-10, 18:34; the rows were sorted by their stated reasons, a reading); GTTM grouping annotations used as boundary ground truth (N-274) are phrase ends, though GTTM\'s grouping reaches from motive to section; and two kinds of row are not chapter 5\'s facts but the inputs routed to chapter 6 or facts of other layers: melodic phrase boundaries kept per voice (the voice-leading axis), and the similarity measure of L1\'s restatement relation (OQ-L3-5), a row being marked only when its restatement evidence is graded as boundaries or sections. A row is not marked for the ceiling (chapter 4) or for chapter 3\'s facts; the ruling names only chapter 5.')
w('')
w('## Counts (by the generator)')
w('')
w('- Row parts listed: %d; marked as waiting for chapter 5: %d; not waiting: %d.' % (len(items), n5, len(items) - n5))
cc = collections.Counter(x['cls'] for x in items)
w('- By class: ' + '; '.join('%s %d' % (k, cc[k]) for k in CLASSES if cc[k]) + '.')
fc = collections.Counter(f for x in items for f in x.get('ch5', []))
w('- Chapter 5 facts named (a row may name several): ' + '; '.join('%s %d' % (f, fc[f]) for f in FACTS) + '.')
w('')
w('## Waiting for chapter 5, by fact')
w('')
for f in FACTS:
    ls = [x['label'] for x in items if f in x.get('ch5', [])]
    w('- **%s** (%d): %s.' % (f, len(ls), ', '.join(ls) if ls else 'none'))
w('')
w('## Every listed row')
w('')
w('Sorting line, row, class, what it proposes (the ledger\'s name for an identifier row, the row\'s own name for a new item), its measurement clause(s) as the sorting file states them, and whether it waits for chapter 5.')
w('')
w('| Sorting line | Row | Class | What it proposes | Measurement clause(s) | Chapter 5 |')
w('|---|---|---|---|---|---|')
for x in items:
    ch = ('waits: ' + ', '.join(x['ch5']) + ' — ' + x['why']) if 'ch5' in x else '—'
    w('| %d | %s | %s | %s | %s | %s |' % (x['line'], x['label'], x['cls'], x['name'].replace('|', '/'), ' ; '.join(x['clauses']).replace('|', '/'), ch.replace('|', '/')))
w('')
open(OUTMD, 'w', encoding='utf-8').write('\n'.join(W))
print('listed', len(items), 'chapter5', n5)
