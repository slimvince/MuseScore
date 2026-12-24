"""con_report.py OUT.md DIR... : sums the "constructions" outputs under the DIRs; per population, and every score with a difference."""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

EDGE = {'approachPcs', 'hasNext', 'fermCtx'}


class Tot:
    def __init__(self):
        self.scores = self.sels = self.spans = self.distinct = self.diff = 0
        self.cmp = Counter()
        self.dif = Counter()


T = defaultdict(Tot)
rows, bad = [], []
for d in sys.argv[2:]:
    for f in sorted(Path(d).rglob('*.jsonl')):
        L = [json.loads(x) for x in f.read_text(encoding='utf-8').splitlines() if x.strip()]
        if not L or L[-1]['type'] != 'end' or L[-1]['exit'] != 0:
            bad.append((f.name, L[-1]['type'] if L else 'empty'))
            continue
        p = f.parent.name
        t = T[p]
        tot = [x for x in L if x['type'] == 'totals'][0]
        sp = [x for x in L if x['type'] == 'span' and 'k' in x]
        t.scores += 1
        t.sels += len({x['index'] for x in sp})
        t.spans += tot['spans']
        t.distinct += len({(x['eventLo'], x['eventHi']) for x in sp})
        t.diff += tot['spansDiffering']
        t.cmp.update(tot['compared'])
        t.dif.update(tot['differing'])
        if tot['spansDiffering']:
            ex = [x for x in sp if x['firstField']][0]
            rows.append((p, f.stem, tot['spans'], tot['spansDiffering'], tot['differing'],
                         f"[{ex['lo']},{ex['hi']}] step {ex['step']} k {ex['k']}: {ex['firstField']} {ex['firstAt']}"))
o = ['| population | scores | selections | spans | distinct spans | spans with a difference | values compared | values differing | of them in the three edge fields |',
     '|---|---|---|---|---|---|---|---|---|']
for p, t in sorted(T.items()):
    o.append(f"| {p} | {t.scores} | {t.sels} | {t.spans} | {t.distinct} | {t.diff} | {sum(t.cmp.values())} | {sum(t.dif.values())} | "
             f"{sum(v for k, v in t.dif.items() if k in EDGE)} |")
o += ['', '| field | ' + ' | '.join(f'{p}: compared, differing' for p in sorted(T)) + ' |', '|---|' + '---|' * len(T)]
for k in sorted({k for t in T.values() for k in t.cmp}):
    o.append(f"| {k}{' (edge)' if k in EDGE else ''} | " + ' | '.join(f"{T[p].cmp[k]}, {T[p].dif[k]}" for p in sorted(T)) + ' |')
o += ['', 'Scores with a difference: %d' % len(rows)]
o += [f"- {r[0]} {r[1]}: {r[3]} of {r[2]} spans; {json.dumps(r[4])}; first: {r[5]}" for r in rows]
o += ['', 'Outputs without a clean end: %s' % (bad or 'none')]
Path(sys.argv[1]).write_text('\n'.join(o) + '\n', encoding='utf-8')
print('\n'.join(o)[:9000])
