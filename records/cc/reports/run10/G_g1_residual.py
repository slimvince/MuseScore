"""usage: g1_residual.py <tools dir> <out txt>
Run 8's joint outputs (D/E2) against the DCML tables, with G-1 applied: per corpus, the exact share before and after
G-1, the duration where both labels are one augmented sixth but the roots differ (root_err), the duration where our
augmented sixth still falls back to the root alone (partial); and what bass our N regions have."""
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, sys.argv[1])
import compare_analyses as cmp
import compare_rn as crn
import dcml_parser as dcml

ROOT = Path('C:/Users/vince/AppData/Local/Temp/claude/s/955702481956/scratchpad/D/E2/cross')
R = Path('C:/s/MS')
c = defaultdict(Counter)
bass = Counter()


def old_category(pr):
    """The category before G-1: a label N, It, Ger or Fr on either side compared by the root alone."""
    a = crn.split_rn(crn.normalise_rn(pr.ours_rn_raw))
    b = crn.split_rn(crn.normalise_rn(pr.dcml_rn_raw))
    if a is None or b is None:
        return 'partial' if cmp.roots_agree(pr.ours_root_pc, pr.dcml_root_pc) else 'root_err'
    return pr.category


for label, d in crn.discover_corpora(ROOT).items():
    for p in sorted(d.glob('*.ours.json')):
        tsv = crn._find_tsv(R / crn.CROSS_CORPORA[label]['tsv_dir'], p.name.replace('.ours.json', ''))
        if tsv is None:
            continue
        _, o = cmp.load_analysis(p)
        t = dcml.parse_abc_harmonies_file(str(tsv))
        if not o or not t:
            continue
        for r in o:
            if (r.roman_numeral or '')[:1] == 'N':
                bass[(r.roman_numeral, bool(r.bass_is_root))] += 1
        for t0, t1, oi, di in crn.union_of_boundaries_cells(o, t):
            if oi is None or di is None:
                continue
            pr = crn.classify_pair(o[oi], t[di])
            if pr is None:
                continue
            w = t1 - t0
            for k in (label, 'all'):
                c[k]['scored'] += w
                c[k]['old_' + old_category(pr)] += w
                c[k]['new_' + pr.category] += w
                a6 = crn._augmented_sixth(pr.ours_rn)
                if a6 is not None:
                    if a6 == crn._augmented_sixth(pr.dcml_rn) and pr.category == 'root_err':
                        c[k]['same_a6_root_err'] += w
                    if pr.category == 'partial':
                        c[k]['a6_partial'] += w
with open(sys.argv[2], 'w', encoding='utf-8') as f:
    print('corpus | scored ticks | exact % before | exact % after | exact+partial % before | after | same '
          'augmented sixth, roots differ % | our augmented sixth, root-only partial %', file=f)
    for k, v in c.items():
        s = v['scored']
        pc = lambda x: f'{100 * x / s:.3f}'
        print(k, s, pc(v['old_exact']), pc(v['new_exact']), pc(v['old_exact'] + v['old_partial']),
              pc(v['new_exact'] + v['new_partial']), pc(v['same_a6_root_err']), pc(v['a6_partial']),
              sep=' | ', file=f)
    print('same augmented sixth, roots differ, all, ticks:', c['all']['same_a6_root_err'], file=f)
    print('our N regions, (label, bassIsRoot): count', dict(bass), file=f)
