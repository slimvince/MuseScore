#!/usr/bin/env python3
"""Generates the gathered edit list of the ruling of 2026-12-10, 15:55: the research lines in the specifications.

Reads reading_pass/research_sorting.md (the placement rows above its corrections sections) and the hand decisions
file; writes the edit list. Documentation only: it changes no specification; Claude Code applies the list later.

Usage (on the computer, from the repository root):
  python3 -I reading_pass/tools/gen_research_edit_list.py "$PWD" reading_pass/research_edit_list_hand_decisions.tsv OUT.md
  An optional fourth argument APPLIER.md also writes the same insertions as an edit list in the form
  tools/audit/stretch_verify/apply_edit_list.py reads (added 2026-12-11): one edit per insertion point, its current
  text the anchor line (with the lines above it until it occurs once in the file), its new text the same followed by
  what the readable list inserts there; per file from the bottom up; the line near the top last.

Stops (exit 2) if a clause the script cannot decide has no hand decision, if a hand decision matches no clause or
more than one, if a place is not found, or if a row of a class that is not written would be written.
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


def die(m):
    sys.stderr.write('STOP: ' + m + '\n'); sys.exit(2)

SPECS = ['FRAMEWORK.md', 'cowork_derived_specification_l0_l1_2026_09_03.md',
         'cowork_derived_specification_l2_2026_10_10.md', 'cowork_derived_specification_l3_2026_11_08.md',
         'cowork_derived_specification_voice_leading_axis_2026_12_02.md',
         'cowork_derived_specification_measurement_design_2026_12_09.md']
FAM = [(r'L2-S\d+|OQ-L2-\d+', 2), (r'L3-S\d+|OQ-L3-\d+|IC-L\d', 3), (r'S-\d+|OQ-\d+', 1),
       (r'MP-\d+|SP-\d+|PW-\d+|VC-\d+', 4), (r'M-S\d+|OQ-M\d+', 5), (r'DP-[A-Z]+|DP\d+|R-\d+', 0)]
TXT = {}; SHAS = {}
for f in SPECS:
    raw2 = open(os.path.join(MS, f), 'rb').read(); SHAS[f] = hashlib.sha256(raw2).hexdigest()
    TXT[f] = raw2.decode('utf-8').split('\n')
HEADING = re.compile(r'^#{1,6}\s')
BOLD_ID = re.compile(r'^(?:[-|>]\s*)?\*\*\*?((?:[A-Z][A-Za-z0-9]*)(?:-[A-Za-z]*[0-9]+[a-z]?)+)[.:*\s]')
SECTION = {  # place name: (file index, regex for its first line)
    'FRAMEWORK §3.1': (0, r'^### 3\.1 '), 'FRAMEWORK §3.3': (0, r'^### 3\.3 '),
    'FRAMEWORK §8.4': (0, r'^\*\*8\.4 '), 'FRAMEWORK §8.6': (0, r'^\*\*8\.6 '), 'FRAMEWORK §8.7': (0, r'^\*\*8\.7 '),
    'FRAMEWORK §S4 (b)': (0, r'^\*\*\(b\) By time scale'), 'FRAMEWORK C-2': (0, r'^\*\*C-2 '), 'FRAMEWORK C-9': (0, r'^\*\*C-9 '),
    'FRAMEWORK §5 L0 block': (0, r'^### L0 '), 'FRAMEWORK §5 L1 block': (0, r'^### L1 '), 'FRAMEWORK §5 L3 block': (0, r'^### L3 '),
    'FRAMEWORK §5 contract row L0 → L3': (0, r'^\| L0 → L3 \|'),
    'FRAMEWORK §5 contract row L0 → voice-leading axis': (0, r'^\| L0 → voice-leading axis \|'),
    'Shape statement 3': (4, r'^### Shape statement 3 '), 'Shape statement 4': (4, r'^### Shape statement 4 '),
    'Shape statement 8': (4, r'^### Shape statement 8 '),
    'L2 §0 term Reading': (2, r'^\| \*\*Reading\*\* \|'),
    'L3 added text, Ruling 1 part B': (3, r'^### Added — .*l3_display_sitting\.md, Ruling 1, part B$'),
}
ROWNAME = {  # the ruling of 2026-12-10, 18:32: a line after a table names its row (kind, name)
    'FRAMEWORK §5 contract row L0 → L3': ('row', 'L0 → L3'),
    'FRAMEWORK §5 contract row L0 → voice-leading axis': ('row', 'L0 → voice-leading axis'),
    'L2 §0 term Reading': ('term', 'Reading'),
}
FIRST_ONLY = {'FRAMEWORK §5 contract row L0 → L3': 'the first of two rows: the §5 table; the other is in §S5'}

def locate(place):
    if place in SECTION:
        fi, rx = SECTION[place]; f = SPECS[fi]
        hits = [i for i, l in enumerate(TXT[f]) if re.search(rx, l)]
        if place in FIRST_ONLY: hits = hits[:1]
    else:
        fi = next((n for rx, n in FAM if re.fullmatch(rx, place)), None)
        if fi is None: die('no family for ' + place)
        f = SPECS[fi]
        if place.startswith('DP'):
            rx = r'^\*\*(?:DP-[A-Z]+, )*' + re.escape(place) + r'\b'
            if place == 'DP-H' or place == 'DP-G': rx = r'^\*\*DP-F, DP-G, DP-H '
        else:
            rx = None
        hits = [i for i, l in enumerate(TXT[f]) if (re.search(rx, l) if rx else (BOLD_ID.match(l) and BOLD_ID.match(l).group(1) == place))]
        if not hits:  # the voice-leading axis file heads its statements: "### Stock-pattern statement SP-2 — ..."
            hits = [i for i, l in enumerate(TXT[f]) if HEADING.match(l) and re.search(r'\b' + re.escape(place) + r'\b', l)]
        hits = hits[:1]  # a later bold line with the same identifier is a back-reference (OQ-M1 at chapter 2)
    if len(hits) != 1: die('%s found %d times' % (place, len(hits)))
    return f, hits[0]

def end_of(f, i, place):
    t = TXT[f]
    if t[i].startswith('|'):           # a table row: the line goes after the table
        j = i
        while j + 1 < len(t) and t[j + 1].startswith('|'): j += 1
        return j
    lvl = len(re.match(r'^(#*)', t[i]).group(1))
    if t[i].startswith('- '):          # a bullet: it ends before the first non-blank line that is not indented
        j = i + 1
        while j < len(t) and (t[j].strip() == '' or t[j][0] in ' \t'): j += 1
        j -= 1
        while j > i and t[j].strip() == '': j -= 1
        return j
    j = i + 1
    while j < len(t):
        l = t[j]
        m = re.match(r'^(#{1,6})\s', l)
        if m and (lvl == 0 or len(m.group(1)) <= lvl): break
        if lvl == 0 and (BOLD_ID.match(l) or re.match(r'^\*\*(DP-|DP\d|C-\d|8\.\d|\([a-z]\) )', l)): break
        j += 1
    j -= 1
    while j > i and (t[j].strip() == '' or t[j].strip() == '---'): j -= 1
    return j

# hand decisions
hand = []
for l in open(HAND, encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    lab, pre, dec, why = l.rstrip('\n').split('\t')
    hand.append([lab, pre, dec, why, 0])

outside = []
out = []
for line, ident, part, cls, dest in rows():
    for p, c, d in parts(cls, dest):
        label = ident + (' ' + part if part != '—' else '') + (' (' + p + ')' if p else '')
        bc = base_class(c)
        if d is None: die('no destination part for ' + label)
        for cl in split_top(d):
            role, ours, flag = classify(cl, bc)
            if role == 'section-target': flag = 'a section, not a statement identifier'
            ms = [h for h in hand if h[0] == label and cl.startswith(h[1])]
            if len(ms) > 1: die('two decisions match %s: %s' % (label, cl[:60]))
            if ms:
                ms[0][4] += 1; dec = ms[0][2]; how = 'hand: ' + ms[0][3]
            elif flag:
                die('no hand decision for %s [%s]: %s' % (label, flag, cl[:90]))
            else:
                how = 'script'
                if role == 'candidate-8.7' and bc not in ('Our current method rules otherwise', 'Alternative path or building block'):
                    dec = 'write:FRAMEWORK §8.7'   # a Confirmation or Measurement input placed at §8.7 is a line there, not a candidate
                elif role == 'candidate-8.7':
                    dec = 'cand:block' if re.search(r'building block|requirement on', cl) else 'cand:parallel'
                elif ours and role in ('statement', 'measurement', 'ledger'):
                    dec = 'write:' + '|'.join(ours)
                else:
                    dec = 'none'
                if re.search(r"L0 contract's|§5's L0 block", cl) and not dec.startswith('cand'):
                    dec = (dec + '|' if dec.startswith('write:') else 'write:') + 'FRAMEWORK §5 L0 block'
            if re.search(r'principle #\d+|OI-\d+', cl) and re.search(r'\b(beside|with)\b', cl):
                outside.append((label, cl))
            out.append(dict(line=line, label=label, cls=bc, clause=cl, role=role, dec=dec, how=how))
for h in hand:
    if h[4] != 1: die('hand decision matched %d clauses: %s %s' % (h[4], h[0], h[1]))

BULLET = ['Confirmation', 'Our current method rules otherwise', 'Alternative path or building block',
          'Candidate answer', 'Measurement input']
SHOW = {'Our current method rules otherwise': 'Our current method rules otherwise, unmeasured'}
lines = collections.defaultdict(lambda: collections.defaultdict(list))
cands = {'parallel': [], 'block': []}
for r in out:
    for d in r['dec'].split(' + '):
        if d.startswith('write:'):
            if r['cls'] not in BULLET: die('a %s row written: %s' % (r['cls'], r['label']))
            for pl in d[6:].split('|'):
                if r['label'] not in lines[pl][r['cls']]: lines[pl][r['cls']].append(r['label'])
        elif d.startswith('cand:'):
            g = d[5:]
            if r['label'] not in cands[g]: cands[g].append(r['label'])
both = set(cands['parallel']) & set(cands['block'])
if both: die('in both groups: ' + ', '.join(sorted(both)))

TOP = ("A bullet headed 'Research' under a statement names the rows of `reading_pass/research_sorting.md` that bear "
       "on it, by class (the ruling of 2026-12-09, 22:21). The classes are as sorted, some a reading; a row's claim "
       "about a paper is not yet traced unless the row says so. A candidate parallel method listed in `FRAMEWORK.md` "
       "§8.7 is not admitted; admitting one is a separate ruling that changes the algorithm.")
OPEN87 = ("A candidate parallel method listed in `FRAMEWORK.md` §8.7 is not admitted; admitting one is a separate "
          "ruling that changes the algorithm.")
groups = collections.OrderedDict()   # places whose line lands at the same point (rows of one table) share one line
for pl, byc in lines.items():
    f, i = locate(pl); e = end_of(f, i, pl)
    g = groups.setdefault((f, e), {'pls': [], 'i': i, 'byc': collections.defaultdict(list)})
    g['pls'].append(pl); g['i'] = min(g['i'], i)
    for c, labs in byc.items():
        for x in labs:
            if x not in g['byc'][c]: g['byc'][c].append(x)
placed = []
for (f, e), g in groups.items():
    ind = '  ' if TXT[f][g['i']].startswith('- ') else ''
    head = '- Research. '
    if TXT[f][g['i']].startswith('|'):
        if any(p not in ROWNAME for p in g['pls']): die('a table-row place with no row name: ' + ', '.join(g['pls']))
        kinds = {ROWNAME[p][0] for p in g['pls']}
        if len(kinds) != 1: die('rows and terms in one line: ' + ', '.join(g['pls']))
        k = kinds.pop(); names = [ROWNAME[p][1] for p in g['pls']]
        head = '- Research, for the %s%s %s. ' % (k, 's' if len(names) > 1 else '', ' and '.join(names))
    bullet = ind + head + ' '.join(SHOW.get(c, c) + ': ' + ', '.join(g['byc'][c]) + '.' for c in BULLET if g['byc'].get(c))
    placed.append((SPECS.index(f), g['i'], ' and '.join(g['pls']), f, e, bullet))
placed.sort()

# The open-question texts the user ruled (the rulings log, 2026-12-10). The texts are taken from the log, never typed
# here: (the entry's time, the identifier the text opens with, the words the entry uses for its place, the file, the
# anchor in that file). Each anchor is the text before it, so each file's texts are one chain after one existing place.
LOG = os.path.join(MS, 'records/cowork/rulings/cowork_rulings_log.md')
lraw = open(LOG, 'rb').read(); LSHA = hashlib.sha256(lraw).hexdigest(); LL = lraw.decode('utf-8').split('\n')
L2F, L3F = SPECS[2], SPECS[3]
RULED = [('17:58', 'OQ-L2-19', '(after OQ-L2-18)', L2F, 'OQ-L2-18')]
for tm, n in [('18:01', 20), ('18:03', 21), ('18:11', 22), ('18:13', 23), ('18:20', 24), ('20:29', 25), ('21:16', 26),
              ('21:18', 27), ('21:21', 28), ('21:33', 29), ('21:45', 30), ('21:49', 31), ('21:57', 32), ('22:08', 33),
              ('22:21', 34), ('22:25', 35), ('22:28', 36), ('22:33', 37)]:
    RULED.append((tm, 'OQ-L2-%d' % n, 'after OQ-L2-%d' % (n - 1), L2F, 'OQ-L2-%d' % (n - 1)))
RULED += [('18:05', 'OQ-L3-16', 'after OQ-L3-15', L3F, 'OQ-L3-15'), ('22:12', 'OQ-L3-17', 'after OQ-L3-16', L3F, 'OQ-L3-16'),
          ('21:52', 'Open beside §8.7', 'beside §8.7 of `FRAMEWORK.md`', SPECS[0], 'FRAMEWORK §8.7')]
ADDED = [('17:59', 'OQ-L2-19', 'added at the end of OQ-L2-19')]   # a sentence added to a ruled text

def ruled_text(tm, opens, where):
    h = [i for i, l in enumerate(LL) if l.startswith('## 2026-12-10, %s: ' % tm)]
    if len(h) != 1: die('the log entry of %s found %d times' % (tm, len(h)))
    i = h[0] + 1
    while i < len(LL) and not LL[i].startswith('**What is ruled:**'):
        if LL[i].startswith('## '): die('no "What is ruled" in the entry of ' + tm)
        i += 1
    j = i
    while j < len(LL) and not LL[j].startswith('>'): j += 1
    if where not in ' '.join(LL[i:j]): die('the entry of %s does not say "%s"' % (tm, where))
    q = []
    while j < len(LL) and LL[j].startswith('>'): q.append(LL[j][2:] if LL[j].startswith('> ') else LL[j][1:]); j += 1
    if opens and not q[0].startswith('- **' + opens): die('the text of %s does not open with %s' % (tm, opens))
    return q

rtexts = {}
for tm, ident, where, f, anchor in RULED:
    rtexts[ident] = ruled_text(tm, ident, where)
    if ident.startswith('OQ') and any(re.search(r'\b' + re.escape(ident) + r'\b', l) for l in TXT[f]):
        die(ident + ' is already in ' + f)
for tm, ident, where in ADDED:
    add = ruled_text(tm, None, where)
    rtexts[ident][-1] += ' ' + add[0]; rtexts[ident] += ['  ' + x for x in add[1:]]
chains = collections.OrderedDict()
for tm, ident, where, f, anchor in RULED:
    if anchor in rtexts:
        c = [v for v in chains.values() if anchor in v['ids']][0]
        if c['ids'][-1] != anchor: die('%s does not follow the last text of its chain' % ident)
        c['ids'].append(ident)
    else:
        if anchor in chains: die('two chains after ' + anchor)
        chains[anchor] = {'f': f, 'ids': [ident]}
W = []
w = W.append
w('# Gathered edit list: the research lines in the specifications — generated 2026-12-10')
w('')
w('> Generated by `reading_pass/tools/gen_research_edit_list.py` from `reading_pass/research_sorting.md` (SHA-256 `%s`) and the hand decisions in `reading_pass/research_edit_list_hand_decisions.tsv`, with the open-question texts the user ruled taken from `records/cowork/rulings/cowork_rulings_log.md`, in the form ruled 2026-12-10, 15:55 (`records/cowork/rulings/cowork_rulings_log.md`). **Documentation only: no algorithm is changed.** Nothing here is applied yet; Claude Code applies it in one run (the ruling of 2026-12-09, 22:21). Line numbers are those of the specification files at the SHA-256 values below and move once lines are inserted: apply from the bottom of each file up, or locate by the anchor text.' % SHA)
w('>')
w('> **What a line is made from.** Each destination clause of each placement row (the ' + str(len(list(rows()))) + ' rows of the Identifier and New item tables above the corrections sections; current wordings, the corrections keeping only former ones) was split at its top-level semicolons. A clause naming a statement or open question of ours by identifier puts the row, under its class, in that place\'s line; this includes identifiers after "with", as the re-check of 2026-12-09 reads "with" (NC-04 (a)). The script sends to hand the clauses that match fixed patterns: "beside" with no identifier; a §8.7 clause that keeps a method out, names a bar ("only through a redesign", "under the bars"), says "unless" or names an identifier; a "whether" clause; a C-n identifier; a row of a class that is not written. It has no test for an identifier named only inside a reason, a quotation or a parenthesis; such cases were found by hand review, by the fresh reader and by a scan of every script-written clause for identifiers that stand only inside parentheses, and were decided by hand. Every hand decision, with its reason, is in the hand decisions file. "New question" rows and parts are not written until the user rules each; "Outside our layers" rows stay in the ledger; measurement-list clauses go to the measurement list, the second part of "Next" item 2, unless they name a place of ours. A §8.7 candidate is grouped as a building block when its clause says "building block" or "requirement on", otherwise as a parallel method, unless a hand decision says otherwise. Batches 27 to 31 (Academia\'s routing tables) carry no class and are not in this list.')
w('')
w('## The files, with their SHA-256 when the list was generated')
w('')
for f in SPECS: w('- `%s` `%s`' % (f, SHAS[f]))
w('')
w('## Counts (by the generator)')
w('')
w('- Lines: %d, for %d places (places that are rows of one table share one line); row-place pairs: %d.' % (len(placed), len(lines), sum(len(v) for b in lines.values() for v in b.values())))
w('- Ruled open-question texts: %d, after %d places.' % (sum(len(v['ids']) for v in chains.values()), len(chains)))
w('- §8.7 candidates: %d parallel methods, %d building blocks.' % (len(cands['parallel']), len(cands['block'])))
w('- Clauses: %d; decided by script %d, by hand %d.' % (len(out), sum(r['how'] == 'script' for r in out), sum(r['how'] != 'script' for r in out)))
for f in SPECS:
    w('- `%s`: %d lines.' % (f, sum(p[3] == f for p in placed)))
w('')
for f in SPECS:
    ps = [p for p in placed if p[3] == f]
    if not ps: continue
    w('## `%s`' % f)
    w('')
    t = TXT[f]
    top = next(i for i, l in enumerate(t) if l.startswith('## '))
    w('**Once, near its top**: insert before line %d (`%s`), as its own paragraph followed by a blank line:' % (top + 1, t[top][:80]))
    w('')
    w('> ' + TOP)
    w('')
    for _, i, pl, _, e, bullet in ps:
        w('### %s — line %d (`%s`)' % (pl, i + 1, t[i].strip()[:70]))
        w('')
        if bullet.startswith('  - '):
            w('Insert directly after line %d (`%s`), as a bullet nested under the open question:' % (e + 1, t[e].strip()[:90]))
        else:
            w('Insert after line %d (`%s`), with a blank line before it:' % (e + 1, t[e].strip()[:90]))
        if t[i].startswith('|'):
            w('')
            w('*The place is a table row; the line follows the table and names its row (the ruling of 2026-12-10, 18:32).*')
        w('')
        w('    ' + bullet)
        w('')
        if pl == 'FRAMEWORK §8.7':
            pass
    if f == 'FRAMEWORK.md':
        i87 = locate('FRAMEWORK §8.7')[1]; e87 = end_of(f, i87, 'FRAMEWORK §8.7')
        w('### §8.7, the paragraph of candidates (the rulings of 2026-12-10, 15:55 and 18:31: it opens with the third sentence of the top paragraph, then lists the candidates in two groups)')
        w('')
        w('Insert after line %d, before the Research bullet above.' % (e87 + 1))
        w('')
        w('    ' + OPEN87 + ' Candidate parallel methods: ' + ', '.join(cands['parallel']) + '. Candidate building blocks: ' + ', '.join(cands['block']) + '.')
        w('')
    for anchor, c in chains.items():
        if c['f'] != f: continue
        fa, ia = locate(anchor); ea = end_of(fa, ia, anchor)
        names = ', '.join(c['ids'])
        w('### The ruled open questions after %s: %s' % (anchor, names))
        w('')
        if anchor == 'FRAMEWORK §8.7':
            w('Insert after the paragraph of candidates above, before the Research bullet of §8.7, with a blank line before it. [reading: the ruling of 21:52 says "beside §8.7" and names no point; the point is the generator\'s]')
        else:
            w('Insert after line %d (`%s`), the end of %s, and after any Research bullet this list nests under %s, in this order, with no blank line between them (the form of the open questions above them):' % (ea + 1, t[ea].strip()[:90], anchor, anchor))
        w('')
        for ident in c['ids']:
            for x in rtexts[ident]: w('    ' + x)
        w('')
w('## Points settled since the list was first built')
w('')
w('1. **The §8.7 paragraph\'s opening:** ruled 2026-12-10, 18:31 "A" (the third sentence only, as built).')
w('2. **A place that is a table row:** ruled 2026-12-10, 18:32 "B" (the line after the table names its row): %s.' % ', '.join(sorted(ROWNAME)))
w('3. **The ruled open-question texts** are written from the rulings log (SHA-256 `%s`), each taken from its entry\'s blockquote by the generator, not typed: %s; the sentence of 17:59 is added at the end of OQ-L2-19. One placement is the generator\'s reading: the open question of 21:52 is written "beside §8.7", after the paragraph of candidates.' % (LSHA, ', '.join(i for v in chains.values() for i in v['ids'])))
w('')
w('## Places outside the specification files, not written here')
w('')
w('Clauses that also name a guiding principle or an open item (`docs/rules/guiding_principles.md`, `OPEN_ITEMS.md`). The ruling of 15:55 covers the specification files only; these stay in the sorting file. Any identifier of ours in the same clause is written as above.')
w('')
for lab, cl in outside: w('- %s: %s' % (lab, cl[:200]))
w('')
w('## Every clause and what was done with it')
w('')
w('| Sorting line | Row | Class | Clause (start) | Role | Decision | By |')
w('|---|---|---|---|---|---|---|')
for r in out:
    w('| %d | %s | %s | %s | %s | %s | %s |' % (r['line'], r['label'], r['cls'], r['clause'][:110].replace('|', '/'), r['role'], r['dec'], r['how'][:6]))
w('')
open(OUTMD, 'w', encoding='utf-8').write('\n'.join(W))

if len(sys.argv) > 4:   # the same insertions in the applier's form (added 2026-12-11)
    APPLIER = sys.argv[4]
    ins = collections.defaultdict(list)   # (file, line index) -> [(order, separator, text)]
    tops = {}
    for f in SPECS:
        if any(p[3] == f for p in placed): tops[f] = next(i for i, l in enumerate(TXT[f]) if l.startswith('## '))
    for _, i, pl, f, e, bullet in placed:
        ins[(f, e)].append((2, '\n' if bullet.startswith('  - ') else '\n\n', bullet))
    i87 = locate('FRAMEWORK §8.7')[1]; e87 = end_of('FRAMEWORK.md', i87, 'FRAMEWORK §8.7')
    ins[('FRAMEWORK.md', e87)].append((0, '\n\n', OPEN87 + ' Candidate parallel methods: ' + ', '.join(cands['parallel']) + '. Candidate building blocks: ' + ', '.join(cands['block']) + '.'))
    for anchor, c in chains.items():
        fa, ia = locate(anchor); ea = end_of(fa, ia, anchor)
        txt = '\n'.join(x for ident in c['ids'] for x in rtexts[ident])
        if anchor == 'FRAMEWORK §8.7':
            ins[(fa, ea)].append((1, '\n\n', txt))
        else:
            if not TXT[fa][ia].startswith('- '): die('a chain anchor that is not a bullet: ' + anchor)
            if any(o == 2 and not t_.startswith('  - ') for o, _, t_ in ins[(fa, ea)]): die('a top-level bullet where a chain follows: ' + anchor)
            ins[(fa, ea)].append((3, '\n', txt))
    E = []
    for f in SPECS:
        full = '\n'.join(TXT[f])
        def cur_for(k0, k1, up):   # widen until the text occurs exactly once (overlapping occurrences counted)
            while True:
                cur = '\n'.join(TXT[f][k0:k1 + 1])
                n = 0; x = full.find(cur)
                while x != -1: n += 1; x = full.find(cur, x + 1)
                if n == 1: return cur
                if up: k0 -= 1
                else: k1 += 1
                if k0 < 0 or k1 >= len(TXT[f]): die('no unique text at %s line %d' % (f, k1 + 1))
        for (ff, e) in sorted((k for k in ins if k[0] == f), key=lambda k: -k[1]):
            blocks = sorted(ins[(ff, e)], key=lambda b: b[0])
            if len({b[0] for b in blocks}) != len(blocks): die('two insertions of one kind at %s line %d' % (f, e + 1))
            cur = cur_for(e, e, True)
            E.append((f, 'after line %d' % (e + 1), cur, cur + ''.join(sep + t_ for _, sep, t_ in blocks)))
        if f in tops:   # the applier ends an edit at a line starting '## ' or '### ', so the anchor is the last line above the heading
            k = tops[f] - 1
            while k >= 0 and TXT[f][k].strip() == '': k -= 1
            if k < 0 or tops[f] - k != 2: die('%s: not one blank line between line %d and the heading' % (f, k + 1))
            cur = cur_for(k, k, True)
            E.append((f, 'after line %d (the line near the top, before line %d)' % (k + 1, tops[f] + 1), cur, cur + '\n\n' + TOP))
    A = []
    a = A.append
    a('# The research lines in the specifications, in the applier\'s form — generated 2026-12-11')
    a('')
    a('> Generated by `reading_pass/tools/gen_research_edit_list.py` (its fourth argument) in the same run as `%s`: the same insertions as that readable list, one edit per insertion point, for `tools/audit/stretch_verify/apply_edit_list.py` with the repository root as its base folder. **Documentation only: no algorithm is changed.** Each edit\'s current text is the anchor line, widened upward until it occurs once in the file as it stood; each new text is the current text followed by what is inserted there. The edits run per file from the bottom up, the line near the top last. The specification files\' SHA-256 when generated are in the readable list. Sorting file SHA-256 `%s`; rulings log SHA-256 `%s`.' % (os.path.basename(OUTMD), SHA, LSHA))
    a('')
    a('## Edits')
    a('')
    for n, (f, where, cur, new) in enumerate(E, 1):
        if any(l == '````' for l in (cur + '\n' + new).split('\n')): die('a fence inside a text: %s %s' % (f, where))
        if any(l.startswith('## ') or l.startswith('### ') for l in (cur + '\n' + new).split('\n')): die('a heading line inside a text: %s %s' % (f, where))
        a('### Edit %d — %s, %s' % (n, f, where))
        a('')
        a('**File:** `%s`' % f)
        a('')
        a('````'); a(cur); a('````')
        a('')
        a('````'); a(new); a('````')
        a('')
    open(APPLIER, 'w', encoding='utf-8', newline='\n').write('\n'.join(A))
    print('applier edits', len(E))
print('places', len(placed), 'pairs', sum(len(v) for b in lines.values() for v in b.values()), 'cand', len(cands['parallel']), len(cands['block']), 'clauses', len(out))
