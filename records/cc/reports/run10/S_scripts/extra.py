"""extra.py - est/extra.json: (1) mean cost over EVERY selection, a run a cap ended being charged the steps it stored (a
lower bound); (2) numeral and local-key differences whose interval leaves out 0; (3) the direction of the (iii) pairs cut."""
import json,pickle,sys
from pathlib import Path
from collections import defaultdict
S=Path(sys.argv[1]); sys.path.insert(0,str(S/'scripts')); import settings_tables as T
R=json.loads((S/'tables/S_settings_tables.json').read_text(encoding='utf-8')); o={'cost':{},'sig':{},'pairs':{}}
for p in ('i','ii','iii'):
    X=[r for r in pickle.load(open(S/f'data/{p}.pkl','rb')) if r['step']==1]; P=T.Pieces({r['piece'] for r in X},T.SEED); one=P.sums((r['piece'],1) for r in X); o['cost'][p]={}
    for lab,c in (('no limit (lower bound)',T.BASE),('E3, no limit (lower bound)',('A',1,'E3',None)),('limit 32',('A',1,'E1',32)),('limit 16',('A',1,'E1',16)),('limit 8',('A',1,'E1',8))):
        v=[];n=0
        for r in X:
            e=T.evaluate(r,c[0],c[2],c[3]); und=e['outcome']=='undeterminable'; n+=und
            v.append((r['piece'],sum(s['ms'] for s in (r['steps'] if und else r['steps'][:e['k']+1]))/1000))
        o['cost'][p][lab]=[P.ratio(P.sums(v),one)[0],n,max(x for _,x in v)]
    if p!='iii':
        o['sig'][p]=[(n,h,f[k]) for fr in ('all','pairs') for n,g in R[p][fr].items() if fr=='all' or 'step 2' in n for f in [g['paired differences against the baseline']] for h in ('rn','key_local') for k in [f'human: {h}, common set'] if f[k][1]>0 or f[k][2]<0]
        o['sig'][p+' B local key raw']=R[p]['all'][T.combo_name(('B',1,'E1',None))]['paired differences against the baseline']['human: key_local, common set']
by=defaultdict(dict)
for r in pickle.load(open(S/'data/iii.pkl','rb')): by[(r['piece'],r['index'])][r['step']]=r
for k,v in by.items():
    if any(v[s]['end'] in ('capSelection','capScore') for s in v):
        t=' / '.join(f"step {s} {'settled' if v[s]['stopA'] is not None else 'did not settle (ended '+v[s]['end']+')'}" for s in (1,2)); o['pairs'][t]=o['pairs'].get(t,0)+1
(S/'est/extra.json').write_text(json.dumps(o,indent=1),encoding='utf-8'); print(json.dumps(o,indent=0)[:6000])
