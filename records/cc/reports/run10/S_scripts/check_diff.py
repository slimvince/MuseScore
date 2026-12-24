"""The paired differences against a plain re-computation (Python loops, no shared code but evaluate()): 4 cells per table."""
import json,pickle,random,sys
from collections import defaultdict
sys.path.insert(0,sys.argv[1]); import settings_tables as T
J=json.load(open(sys.argv[2],encoding='utf-8')); D=sys.argv[3]; bad=0
def boot(pp,stat):
    ks=sorted(pp); rng=random.Random(20261224); v=[]
    for _ in range(2000):
        x=stat([pp[rng.choice(ks)] for _ in ks]); 
        if x is not None: v.append(x)
    v.sort(); return [stat([pp[k] for k in ks]),v[int(.025*(len(v)-1))],v[int(.975*(len(v)-1))]]
def st(g):
    a=b=c=d=0
    for l in g:
        for w,x,y,z in l: a+=w;b+=x;c+=y;d+=z
    return a/b-c/d if b and d else None
for pop,grades in (('i',sys.argv[4]),('ii',sys.argv[5])):
    R=pickle.load(open(f'{D}/{pop}.pkl','rb')); G=pickle.load(open(grades,'rb')); by=defaultdict(dict)
    for r in R: by[(r['piece'],r['index'])][r['step']]=r
    for frame,c in (('all',('B',1,'E1',None)),('pairs',('A',2,'E1',None))):
        for fig,kind in (('human: root, common set','h'),('agreement with the whole-score reading, all_three','w')):
            pp=defaultdict(list)
            for (p,i),v in by.items():
                if 1 not in v or (frame=='pairs' and 2 not in v): continue
                pp[p]
                a=T.evaluate(v[c[1]],c[0],c[2],c[3]); b=T.evaluate(v[1],'A','E1',None)
                if a['ans'] is None or b['ans'] is None: continue
                if kind=='h':
                    x=G[(p,i,c[1],a['ans'])]; y=G[(p,i,1,b['ans'])]; pp[p].append((x[0],x[0]+x[1],y[0],y[0]+y[1]))
                elif v[1]['ref']:
                    x,y=(T.agreement(q['steps'][e['ans']]['reading'],v[1]['ref'],q['a'],q['b']) for q,e in ((v[c[1]],a),(v[1],b))); pp[p].append((x[4],x[0],y[4],y[0]))
            mine=boot(pp,st); have=J[pop][frame][T.combo_name(c)]['paired differences against the baseline'][fig]
            ok=all(abs(m-h)<1e-12 for m,h in zip(mine,have)); bad+=not ok; print(pop,frame,T.combo_name(c),fig,mine,'equal' if ok else f'DIFFERENT {have}')
print('OVERALL:','PASS' if not bad else 'FAIL')
