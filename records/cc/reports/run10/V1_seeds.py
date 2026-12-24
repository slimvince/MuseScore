"""(ii), B against A, human local key: the interval's lower end over 40 seeds (numpy draws), from S's grades pickles; plus the
augmented-sixth residual on (ii)'s own selections; plus a re-grade of a sample from the raw documents."""
import pickle,sys,json,os,random,numpy as np,collections
S='C:/Users/vince/AppData/Local/Temp/claude/s/712743335681/scratchpad/'
import importlib.util
sys.argv=['x']
R=pickle.load(open(S+'S/data/ii.pkl','rb')); G=pickle.load(open(S+'S/data/grades_ii_heldG1.pkl','rb')); L=pickle.load(open(S+'S/data/grades_ii_landing.pkl','rb'))
def ans(r,need):
    eq=0;last=None;c=None
    for s in r['steps']:
        if s['empty']: eq=0
        else:
            x=[t[:5] for t in s['reading']]; eq=eq+1 if eq and x==c else 1; c=x; last=s['k']
            if eq>=need: return s['k'],True
        if s['whole']: return last,True
    return None,False
one=[r for r in R if r['step']==1]; P=sorted({r['piece'] for r in one}); ix={p:i for i,p in enumerate(P)}
for nm,j in (('root',0),('numeral',2),('local key',4)):
    v=np.zeros((len(P),4))
    for r in one:
        a,b=ans(r,3)[0],ans(r,2)[0]
        if a is None or b is None: continue
        x,y=G[(r['piece'],r['index'],1,a)],G[(r['piece'],r['index'],1,b)]
        v[ix[r['piece']]]+= (x[j],x[j]+x[j+1],y[j],y[j]+y[j+1])
    lo=[]
    for sd in range(40):
        g=np.random.default_rng(sd); q=v[g.integers(0,len(P),(2000,len(P)))].sum(1); d=np.sort(q[:,0]/q[:,1]-q[:,2]/q[:,3]); lo.append((100*d[49],100*d[1949]))
    t=v.sum(0); print(nm,'point',round(100*(t[0]/t[1]-t[2]/t[3]),4),'lower end over 40 seeds: min',round(min(x[0] for x in lo),4),'max',round(max(x[0] for x in lo),4),'above 0 in',sum(x[0]>0 for x in lo),'; upper',round(min(x[1] for x in lo),3),round(max(x[1] for x in lo),3))
