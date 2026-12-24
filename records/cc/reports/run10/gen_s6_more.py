"""Imported by gen_s6.py (added after V1's F1): the pieces' own proofs and tests, and growths that reached the whole score."""
import datetime
import glob
import json
import re


def more(S, rd, add, R):
    rec = json.load(open(S + 'R/smoke/_run_record.json', encoding='utf-8'))
    add('R trial', 'ten flags on bwv164.6, 10 processes one after another', 'whole score', rec['wallSecondsTotal'])
    for f, w in (('B1/chain.log', 'B1 own tests'), ('B1/chain2.log', 'B1 own tests, again')):
        for l in rd(f).splitlines():
            m = re.match(r'(\S+): exit \d+, (\d+) s', l)
            if m and m.group(1) == 'prove_b1_1':
                add('B1 own proof', 'prove_b1_1: 20 joint, 20 legacy, 4 key-menu and the span-study runs', 'whole score', m.group(2))
            elif m:
                add(w, m.group(1), 'mixed', m.group(2))
    R.append(('B1 own proof', 'prove_b1_1 once more, on the main build (act 4)', 'whole score', 'not kept'))
    for l in rd('B2/suite.log').splitlines():
        m = re.match(r'(\S+) exit \d+ ([\d.]+) s', l)
        if m:
            add('B2 own tests', m.group(1), 'mixed', m.group(2))
    prev = None
    for l in rd('B1b/chain2.log').splitlines():
        m = re.match(r'(\S+) exit:\d+ (\S+)', l)
        if m:
            now = datetime.datetime.fromisoformat(m.group(2))
            if prev and 'test' in m.group(1):
                add('B1-2 own tests', m.group(1), 'mixed', (now - prev).total_seconds())
            prev = now
    add('act 4, beside the suite', 'B2-1: test_batch_analyze_span_product', 'mixed', 110)
    add('act 4b, beside the suite', 'the guard test on the code before', 'mixed', 102)
    R.append(('act 4b, beside the suite', 'the snapshot tests of the throwaway folder, 6 processes', 'mixed', 'not kept'))

    wall = {l.split('\t')[0].replace('\\', '/'): l.split('\t') for l in rd('B1b/runs.tsv').splitlines()}

    def reach(p):
        x = open(p, encoding='utf-8', errors='replace').read()
        return '"whole": true' in x or '"whole":true' in x

    for f in sorted(glob.glob(S + 'B1b/out*/**/*.jsonl', recursive=True)):
        f = f.replace('\\', '/')
        if ('/reader' in f or '/subpiece' in f) and reach(f):
            r = wall.get(f)
            if r:
                add('B1-2, a growth that reached the whole score', f, 'growth', r[4])
            else:
                R.append(('B1-2, a growth that reached the whole score', f.replace(S, ''), 'growth', 'not kept'))
    for l in rd('act7/log.tsv').splitlines():
        p = l.split('\t')
        q = p[1].replace('\\', '/')
        q = q[4:] if q.startswith('out/') else q
        if '__whole' not in q and reach(S + 'act7/out/' + q.lstrip('/')):
            add('act 7, a growth that reached the whole score', q, 'growth', p[3])


def table(R):
    g = {}
    for w, x, k, t in R:
        g.setdefault((w, k), []).append(t)
    o = ['| run | processes | kind | longest, s | sum of wall times, s |', '|---|---|---|---|---|']
    for (w, k), v0 in g.items():
        v = [float(x) for x in v0 if x != 'not kept']
        n = len(v0) - len(v)
        lo = f'{max(v):,.1f}' if v else 'not kept'
        s = f'{sum(v):,.0f}' if v else 'not kept'
        o.append(f"| {w} | {len(v0)} | {k} | {lo} | {s}{f' ({n} not kept)' if n and v else ''} |")
    return o
