"""Item 5's last part: run 9's additivity check (d) extended to a8's local-key tallies ((i), its 19 graded chorales), and a
whole-population check of the local-key tallies against a8's own totals.
Part 1: grade_range over the partition at the measure starts, summed, equals the whole-piece grade, for all six tallies.
Part 2: the whole-piece tallies summed over a8's 316 chorales (committed tools/corpus/baroque) equal a8_start's agg."""
import json,sys
from collections import Counter
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'tools'))
import span_study_grade as g
V,A8,SAMPLE,POPS,OUT=map(Path,sys.argv[1:6]); BIG=10**12
K=('b_root_agree','b_root_dis','b_rn_agree','b_rn_dis','b_key_agree_local','b_key_dis_local','b_key_fail_local','b_dcml_keyfail_local','scored_dur','unscored_dur')
b=json.loads((A8/'summary.json').read_text(encoding='utf-8'))['baroque']; left=set(b['coverage']['wir_left_out_stems']); out=[];ok=True;n=0
for stem in SAMPLE.read_text(encoding='utf-8').split():
    if stem in left: out.append(f'{stem}: left out of a8 (OI-405); not checked'); continue
    L=[json.loads(x) for x in (V/f'{stem}.jsonl').read_text(encoding='utf-8').splitlines() if x.strip()]
    ours=g.regions_from_document(next(x for x in L if x['type']=='reference')['oursDocument']); rows=next(x for x in L if x['type']=='measures')['rows']
    w,m=g.load_wir(stem),g.load_m21(stem); bd=[-BIG]+[r[3] for r in rows][1:]+[BIG]; s=Counter()
    for a,c in zip(bd,bd[1:]): s.update(g.tally(g.grade_range(stem,[r for r in ours if r.start_tick<c and r.end_tick>a],w,m,a,c)))
    whole=g.tally(g.grade_range(stem,ours,w,m,-BIG,BIG)); bad=[k for k in K if s.get(k,0)!=whole.get(k,0)]; ok&=not bad; n+=1
    out.append(f"{stem}: {'PASS' if not bad else 'FAIL '+str(bad)} ranges={len(bd)-1} local key agree {s.get(K[4],0)}/{whole.get(K[4],0)} disagree {s.get(K[5],0)}/{whole.get(K[5],0)}")
tot=Counter(); pops=json.loads(POPS.read_text(encoding='utf-8'))['i']
for p in pops:
    d=json.loads((g.CORPUS_ROOT/'baroque'/f"{p['stem']}.ours.json").read_text(encoding='utf-8'))
    tot.update(g.tally(g.grade_range(p['stem'],g.regions_from_document(d),g.load_wir(p['stem']),g.load_m21(p['stem']),-BIG,BIG)))
for k in K:
    e=tot.get(k,0)==b['agg'][k]; ok&=e; out.append(f"all {len(pops)} chorales, {k}: {tot.get(k,0)} / a8 {b['agg'][k]} {'equal' if e else 'DIFFERENT'}")
out.append(f"OVERALL: {'PASS' if ok else 'FAIL'} ({n} chorales over the partition)"); OUT.write_text('\n'.join(out)+'\n',encoding='utf-8'); print('\n'.join(out))
