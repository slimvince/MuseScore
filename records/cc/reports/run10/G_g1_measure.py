"""usage: g1_measure.py <tools dir> <out txt>. Our It/N cells on run 8's joint outputs (D/E2) against the DCML tables."""
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import compare_rn as crn, compare_analyses as cmp, dcml_parser as dcml
ROOT=Path('C:/Users/vince/AppData/Local/Temp/claude/s/955702481956/scratchpad/D/E2/cross')
R=Path('C:/s/MS')
tot=Counter(); pairs=Counter(); buck=Counter(); np=0
for label,d in crn.discover_corpora(ROOT).items():
    for p in sorted(d.glob('*.ours.json')):
        tsv=crn._find_tsv(R/crn.CROSS_CORPORA[label]['tsv_dir'],p.name.replace('.ours.json',''))
        if tsv is None: continue
        _,o=cmp.load_analysis(p); t=dcml.parse_abc_harmonies_file(str(tsv))
        if not o or not t: continue
        np+=1
        for t0,t1,oi,di in crn.union_of_boundaries_cells(o,t):
            if oi is None or di is None: continue
            pr=crn.classify_pair(o[oi],t[di])
            if pr is None: continue
            w=t1-t0; tot['all']+=w; buck[pr.category]+=w
            a=pr.ours_rn; b=pr.dcml_rn
            if a[:2]=='It' or a[:1]=='N' or b[:2] in('It','Ge','Fr'):
                tot['ours '+a if a[:1]=='N' or a[:2]=='It' else 'ours other']+=w
                pairs[(a,b,pr.category, cmp.roots_agree(pr.ours_root_pc,pr.dcml_root_pc))]+=w
with open(sys.argv[2],'w',encoding='utf-8') as f:
    print('pieces',np,'scored',tot['all'],file=f)
    for k,v in buck.most_common(): print(k,v,round(100*v/tot['all'],4),file=f)
    for k,v in tot.items(): print(k,v,round(100*v/tot['all'],4),file=f)
    fam=Counter()
    for (a,b,c,r),v in pairs.items():
        ours='It' if a[:2]=='It' else 'N' if a[:1]=='N' else 'other'
        th=b[:2] if b[:2] in('It','Ge','Fr') else 'bII' if b.startswith('bII') else 'other'
        fam[(ours,th,c)]+=v
    for k,v in fam.most_common(): print(v,round(100*v/tot['all'],4),k,file=f)
    print('--- ours It/N against an augmented sixth or bII',file=f)
    for (a,b,c,r),v in pairs.most_common():
        if (a[:2]=='It' or a[:1]=='N') and (b[:2] in('It','Ge','Fr') or b.startswith('bII')): print(v,a,b,c,'root',r,file=f)
