"""V1's own recomputation of M's figures from M/runs (raw outputs) and the clicks. Own replay, own bands, own resampling.
Grades: taken from M/data/*.pkl only after checking that the readings there equal the raw ones (the grader itself is run 10's)."""
import json,os,pickle,random,sys,statistics as st
from collections import defaultdict,Counter
import numpy as np
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E1={'bar1':1,'bar2':2}
clicks=json.load(open(f'{S}/M/M_clicks.json'))['clicks']
def rd(js): return tuple((c['start'],c['end'],c['tonicPc'],c['isMajor'],c['classKey']) for c in js)
grow=[j for s in json.load(open(f'{S}/M/jobs/grow.json')) for j in s]
ext=[j for s in json.load(open(f'{S}/M/jobs/ext.json')) for j in s]
raw=defaultdict(dict); rnd={}
for kind,L in (('g',grow),('x',ext)):
    for j in L:
        if not os.path.exists(j['out']) or j['round']>4: continue
        for l in open(j['out'],encoding='utf-8'):
            x=json.loads(l)
            if x['type']!='selection' or 'error' in x: continue
            ci=j['clicks'][x['index']]; k=(j['pop'],j['id'],ci); rnd[k]=j['round']
            u='snd1' if x.get('stepUnit') else f"bar{x['step']}"
            if kind=='x': u+=f"@{x['limitBars']}"
            raw[k][u]=x
print('clicks',Counter(k[0] for k in raw))
def bars(s,bl): return (s['spanEndTick']-s['spanStartTick'])/bl
def replay(x,test,rule='E1'):
    """my reading of the rule: the growth ends when the same non-empty reading came NEED times in a row (E1: an empty step breaks the row)"""
    need={'A':2,'B':3}[test]; run=0; last=None
    for s in x['steps']:
        if s['empty']:
            if rule=='E1': run=0
            if rule=='E3' and last is not None: return 'cutE3',s['k'],last,False
            h=False
        else:
            r=rd(s['reading']); run=run+1 if run and r==rd(x['steps'][last]['reading']) else 1; last=s['k']; h=run>=need
        if s['whole']: return 'whole',s['k'],last,h
        if h: return 'settled',s['k'],last,True
    return ('cut' if x.get('ending')=='limit' else 'undet'),x['steps'][-1]['k'],last,False
D={p:{(c['piece'],c['click']):c for c in pickle.load(open(f'{S}/M/data/{p}.pkl','rb'))} for p in ('i','ii','iii')}
T={}; mism=0; heldwhole=Counter()
for k,R in raw.items():
    pop,pid,ci=k; c=clicks[pop][pid][ci]; d=D[pop][(pid,ci)]
    for u in ('bar1','bar2','snd1'):
        key=f'{u}@32' if f'{u}@32' in R else u; x=R[key]
        for t in 'AB':
            if not x['steps']: o=('noevents',0,None,False)
            else: o=replay(x,t)
            if u=='snd1' and key==u and o[0]=='cut': o=('undet',)+o[1:]
            heldwhole[(pop,u,t,o[0],o[3])]+=1
            r=dict(o=o,x=x,key=key,bl=c['barLen'],piece=pid,ans=o[2])
            if o[2] is not None and o[0]!='undet':
                ar=rd(x['steps'][o[2]]['reading']); first=next(s for s in x['steps'] if not s['empty'] and rd(s['reading'])==ar)
                r['need']=bars(first,c['barLen']); r['g']=d['g'].get((key,o[2])); r['read']=ar
                if [q[:5] for q in d['runs'][key]['steps'][o[2]]['reading']]!=[tuple(q) for q in ar]: mism+=1
            T[(pop,pid,ci,u,t)]=r
print('pkl/raw reading mismatches',mism)
for k,v in sorted(heldwhole.items()):
    if k[3] in('whole','cut','undet','noevents'): print('ending',k,v)
def boot(pop):
    ids=sorted(clicks[pop]); ids=[i for i in ids if (pop,i,0) in raw]
    rng=np.random.default_rng(7); return ids,rng.integers(0,len(ids),(4000,len(ids)))   # my own draws, not M's
B={p:boot(p) for p in ('i','ii','iii')}
def ratio(pop,rows):  # rows (piece,num,den)
    ids,ix=B[pop]; pos={p:i for i,p in enumerate(ids)}; n=np.zeros(len(ids)); d=np.zeros(len(ids))
    for p,a,b in rows: n[pos[p]]+=a; d[pos[p]]+=b
    return n,d
def show(lab,pop,rows,rows2=None):
    n,d=ratio(pop,rows); ix=B[pop][1]; f=100*n.sum()/d.sum(); dr=100*n[ix].sum(1)/d[ix].sum(1)
    if rows2 is not None:
        n2,d2=ratio(pop,rows2); f-=100*n2.sum()/d2.sum(); dr=dr-100*n2[ix].sum(1)/d2[ix].sum(1)
    print(f'{lab:70s} {f:8.2f} [{np.nanpercentile(dr,2.5):.2f}, {np.nanpercentile(dr,97.5):.2f}]')
C={'root':0,'numeral':2,'key':4}
def G(r,c): g=r['g']; return (r['piece'],g[C[c]],g[C[c]]+g[C[c]+1])
def sel(pop,u,t): return {k[1:3]:r for k,r in T.items() if k[0]==pop and k[3]==u and k[4]==t}
for pop in ('i','ii'):
    base=sel(pop,'bar1','A')
    for c in C:
        show(f'({pop}) baseline {c}',pop,[G(r,c) for r in base.values() if r.get('g')])
        for u,t in (('bar1','B'),('bar2','A'),('snd1','A'),('snd1','B'),('bar2','B')):
            o=sel(pop,u,t); com=[k for k in o if o[k].get('g') and base[k].get('g')]
            show(f'({pop}) {t},{u} less baseline {c}',pop,[G(o[k],c) for k in com],[G(base[k],c) for k in com])
        for b,f in (('<1',lambda x:x<1),('1',lambda x:1<=x<2),('2+',lambda x:x>=2)):
            show(f'({pop}) baseline {c} needed {b}',pop,[G(r,c) for r in base.values() if r.get('g') and f(r['need'])])
        w=[k for k,r in base.items() if r.get('g') and D[pop][k]['gref'] and sum(D[pop][k]['gref'][:2]) and sum(r['g'][:2])]
        gr=lambda k:(k[0],D[pop][k]['gref'][C[c]],sum(D[pop][k]['gref'][C[c]:C[c]+2]))
        show(f'({pop}) both ways: baseline LESS whole-score {c} (n={len(w)})',pop,[G(base[k],c) for k in w],[gr(k) for k in w])
        sB=sel(pop,'snd1','B'); 
for pop in ('i','ii','iii'):
    for u in ('bar1','snd1'):
        s=sel(pop,u,'A'); N=[r['need'] for r in s.values() if 'need' in r]
        q=sorted(N); print(pop,u,'needed <1',round(100*sum(x<1 for x in N)/len(N),2),'1..2',round(100*sum(1<=x<2 for x in N)/len(N),2),'2+',round(100*sum(x>=2 for x in N)/len(N),2),'median',round(st.median(N),3),'p90',round(q[int(round(.9*(len(q)-1)))],3),'max',round(q[-1],3),'values of 1..2:',Counter(round(x,2) for x in N if x<2 and x>=1).most_common(4))
    s=sel(pop,'bar1','A'); e0=sum(bool(r['x']['steps']) and r['x']['steps'][0]['empty'] for r in s.values()); print(pop,'step0 empty',e0,len(s),round(100*e0/len(s),2),'no answer',sum(r['ans'] is None for r in s.values()))
for u in ('bar1','snd1'):
  for pop in ('i','ii'):
    for c in ('root','key'):
        rw=[];wr=[];lost=[]
        for k,r in sel(pop,u,'A').items():
            d=D[pop][k]; v=[]
            for s in r['x']['steps'][:r['o'][1]+1]:
                if s['empty']: continue
                g=d['g'].get((r['key'],s['k'])); a,b=g[C[c]],g[C[c]+1]
                if a+b: v.append(b==0)
            if v: lost.append((k[0],any(v) and not v[-1],1))
            for a,b in zip(v,v[1:]): rw.append((k[0],a and not b,1)); wr.append((k[0],b and not a,1))
        print(pop,u,c,'steps',len(rw)); show(f'({pop}) {u} {c} right to wrong','%s'%pop,rw); show(f'({pop}) {u} {c} wrong to right',pop,wr); show(f'({pop}) {u} {c} lost at the end',pop,lost)
def atm(r,m,d):
    k=None
    for s in r['x']['steps'][:r['o'][1]+1]:
        if s['k'] and bars(s,r['bl'])>m+1e-9: break
        if not s['empty']: k=s['k']
    return None if k is None else d['g'].get((r['key'],k))
for pop in ('i','ii'):
    a=sel(pop,'bar1','A'); b=sel(pop,'snd1','A')
    for c in ('root','key'):
        for m in (1,3,7):
            P=[(k[0],atm(a[k],m,D[pop][k]),atm(b[k],m,D[pop][k])) for k in a]
            P=[(p,x,y) for p,x,y in P if x and y and sum(x[C[c]:C[c]+2]) and sum(y[C[c]:C[c]+2])]
            show(f'({pop}) equal music <= {m}: {c} (n={len(P)})',pop,[(p,y[C[c]+1]==0,1) for p,x,y in P],[(p,x[C[c]+1]==0,1) for p,x,y in P])
