"""The run 4 table (act 5 step 5), generated from the check scripts' JSON (no figure typed by hand).

Columns: P (R2's before), W (R2's after, change from P), WT (R3's after, change from P),
T on top of W (R4's change), T alone (run 3's R1 change, at a P whose a8 outputs are identical).
usage: make_table.py <R2.json> <R3.json> <R4.json> <R1.json> <out.md>
"""
import json, sys
from datetime import datetime

r2, r3, r4, r1 = (json.load(open(p, encoding='utf-8')) for p in sys.argv[1:5])
out = sys.argv[5]


def fmt(v, pct):
    if v is None:
        return 'n/a'
    return f'{v:.4f}' if pct else f'{v:,.0f}'


def sfmt(v, pct):
    if v is None:
        return 'n/a'
    return (f'{v:+.4f}' if pct else f'{v:+,.0f}')


def ci(c, pct, signed=False):
    f = sfmt if signed else fmt
    return f'[{f(c[0], pct)}, {f(c[1], pct)}]'


lines = [
    '# Run 4 — the table (P, W, W with T, T on top of W, and run 3\'s T alone)',
    '',
    f'Generated {datetime.now().astimezone().isoformat(timespec="seconds")} by `make_table.py` from the check '
    'scripts\' JSON files (`checks_R2`, `checks_R3`, `checks_R4` of this run; `run3_wir/checks_R1` of run 3); '
    'no number typed by hand. Each figure: value [95 % interval]; each change: change [95 % interval]. '
    'Intervals: percentile, 2,000 draws resampling the chorales, seed 20261222 (paired over the union of the '
    'two sides\' chorales, as each check file states).',
    '',
    f'Check: R2\'s before equals R3\'s before on every row and preset; R4\'s before equals R2\'s after; '
    f'R4\'s after equals R3\'s after (verified below).',
    '',
]
problems = []
for preset in ('baroque', 'jazz', 'default'):
    t2 = {r['figure']: r for r in r2['table'][preset]}
    t3 = {r['figure']: r for r in r3['table'][preset]}
    t4 = {r['figure']: r for r in r4['table'][preset]}
    t1 = {r['figure']: r for r in r1['table'][preset]}
    lines += [f'## {preset}', '',
              '| figure | P | W | change P→W | W and T | change P→WT | change W→WT (T on top of W) | T alone (run 3, R1) |',
              '|---|---|---|---|---|---|---|---|']
    for fig, a in t2.items():
        pct = fig.endswith('%')
        b, c, d = t3.get(fig), t4.get(fig), t1.get(fig)
        if b and a['before'] != b['before']:
            problems.append(f'{preset} {fig}: R2 before != R3 before')
        if c and c['before'] != a['after']:
            problems.append(f'{preset} {fig}: R4 before != R2 after')
        if c and b and c['after'] != b['after']:
            problems.append(f'{preset} {fig}: R4 after != R3 after')
        row = [fig,
               f"{fmt(a['before'], pct)} {ci(a['ci_before'], pct)}",
               f"{fmt(a['after'], pct)} {ci(a['ci_after'], pct)}",
               f"{sfmt(a['delta'], pct)} {ci(a['ci_delta'], pct, True)}",
               f"{fmt(b['after'], pct)} {ci(b['ci_after'], pct)}" if b else 'n/a',
               f"{sfmt(b['delta'], pct)} {ci(b['ci_delta'], pct, True)}" if b else 'n/a',
               f"{sfmt(c['delta'], pct)} {ci(c['ci_delta'], pct, True)}" if c else 'n/a',
               f"{sfmt(d['delta'], pct)} {ci(d['ci_delta'], pct, True)}" if d else 'n/a']
        lines.append('| ' + ' | '.join(row) + ' |')
    lines.append('')
lines += ['## Consistency', '', ('every check held' if not problems else 'PROBLEMS:'), '']
lines += [f'- {p}' for p in problems]
open(out, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('problems:', len(problems))
for p in problems:
    print(p)
