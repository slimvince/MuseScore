"""Identify, at the pin of DCMLab/schema_annotation_data (76f810a1a5), the annotated entries that the
authors' own check (cleancorpusdata in schemata_code ismir2020, 32587e6) excluded in their saved run.

Usage: python3 -I schema_pin_check_rejections.py <ismir2020_classification.ipynb> <pin's data/mozart_sonatas folder>

Reads the saved outputs of the notebook's fourth code cell (loading and cleaning): each warning
"excludingincorrect instance for <variant> in <piece>" names the failing stage's number and the note IDs
of the notes annotated at that stage. For each warning, the instances of <variant> in <piece> at the pin
whose notes at that stage are exactly those note IDs (as a set) are listed. A warning is IDENTIFIED when
exactly one pin instance matches; a group of identical warnings is identified when the number of
matching pin instances equals the number of warnings in the group. The schema list and the Table 1
counts are read from the notebook's third code cell (its comments).
"""
import json, os, re, sys
from fractions import Fraction
from collections import Counter, defaultdict

nb = json.load(open(sys.argv[1], encoding='utf-8'))
base = sys.argv[2]
code = [c for c in nb['cells'] if c['cell_type'] == 'code']
setup = ''.join(code[2]['source'])
table1 = {m.group(1): int(m.group(2)) for m in re.finditer(r'^\s*"([^"]+)",?\s*#\s*(\d+)', setup, re.M)}
out4 = ''.join(''.join(o.get('text', '')) for o in code[3]['outputs'])
out4 = re.sub(r'\x1b\[[0-9;]*m', '', out4)
warns = re.findall(r'Warning: excludingincorrect instance for (\S+) in (\S+?):\n(.*?)(?=\n└)', out4, re.S)
print('warnings in cell 4:', len(warns))

groups = defaultdict(list)
for v, p, body in warns:
    m = re.search(r'inconsistent schema stage (\d+): TimedNote\S*?\}\}\[(.*?)\] in ', body, re.S)
    stage = int(m.group(1))
    ids = frozenset(re.findall(r'Note#(\S+?)<', m.group(2)))
    groups[(v, p, stage, ids)].append(body)

rejected = Counter()
notecheck = Counter()
unidentified = []
for (v, p, stage, ids), bodies in sorted(groups.items(), key=lambda x: (x[0][0], x[0][1])):
    f = os.path.join(base, 'annotations', v, f'{p}_{v}.json')
    insts = json.load(open(f, encoding='utf-8'))['instances'] if os.path.exists(f) else []
    match = [i for i, inst in enumerate(insts)
             if len(inst) >= stage and frozenset(inst[stage - 1]) == ids]
    # the notes the warnings print, against the pin's note list: id, spelled pitch, onset, offset
    nl = {n['id']: n for n in json.load(open(os.path.join(base, 'notelist', f'{p}.json'), encoding='utf-8'))}
    for body in bodies:
        for nid, on, off, pit in re.findall(r'Note#(\S+?)<(\S+?)-(\S+?)>\((\S+?)\)', body.split(' in SpelledIC')[0]):
            n = nl.get(nid)
            F = lambda x: Fraction(*map(int, x.split('//')))
            if n is None or n['p'] != pit:
                notecheck['absent or pitch differs'] += 1
                print('   NOTE ABSENT OR PITCH DIFFERS AT THE PIN:', nid, on, off, pit, n)
                continue
            pon, poff = Fraction(n['on']['n'], n['on']['d']), Fraction(n['off']['n'], n['off']['d'])
            if (pon, poff) == (F(on), F(off)):
                notecheck['equal in id, pitch, onset and offset'] += 1
            elif poff - pon == F(off) - F(on):
                notecheck['equal in id, pitch and duration; onset shifted'] += 1
                print('   onset shifted at the pin by', pon - F(on), ':', nid, pit)
            else:
                notecheck['duration differs'] += 1
                print('   DURATION DIFFERS AT THE PIN:', nid, on, off, pit, n)
    ok = len(match) == len(bodies)
    print(f'{v:26s} {p:7s} stage {stage} notes {sorted(ids)} warnings {len(bodies)} '
          f'pin instances matching {len(match)} {match} of {len(insts)} -> {"IDENTIFIED" if ok else "NOT IDENTIFIED"}')
    if ok:
        rejected[v] += len(bodies)
    else:
        unidentified.append((v, p, stage, sorted(ids), len(bodies), len(match)))
        print('   in the pin\'s note list of', p, ':', {i: (i in nl) for i in sorted(ids)},
              '; in any stage of a pin instance of', v, 'in', p, ':', any(i in st for inst in insts for st in inst for i in ids))

print()
print(f'{"variant":26s} pin  rejected  kept  Table1  kept-Table1')
tot = Counter()
for v in sorted(table1):
    d = os.path.join(base, 'annotations', v)
    n = sum(len(json.load(open(os.path.join(d, x), encoding='utf-8'))['instances'])
            for x in os.listdir(d) if x.endswith('.json')) if os.path.isdir(d) else 0
    k = n - rejected[v]
    tot['pin'] += n; tot['rej'] += rejected[v]; tot['kept'] += k; tot['t1'] += table1[v]
    print(f'{v:26s} {n:3d}  {rejected[v]:8d}  {k:4d}  {table1[v]:6d}  {k - table1[v]:+d}')
print(f'{"total":26s} {tot["pin"]:3d}  {tot["rej"]:8d}  {tot["kept"]:4d}  {tot["t1"]:6d}  {tot["kept"] - tot["t1"]:+d}')
print('variants in the run:', len(table1))
print('unidentified warning groups:', unidentified)
print('notes printed by the warnings, against the pin\'s note lists:', dict(notecheck))
