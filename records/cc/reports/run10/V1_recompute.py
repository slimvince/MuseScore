"""V1's own recomputation from the raw --span-study outputs (no S code used)."""
import json,os,random,sys,collections,pickle
O='C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad/S/'
S='C:/Users/vince/AppData/Local/Temp/claude/s/712743335681/scratchpad/S/'
J=json.load(open(S+'tables/S_settings_tables.json',encoding='utf-8'))
pops=json.load(open(O+'setup/populations.json',encoding='utf-8'))
G={'i':pickle.load(open(S+'data/grades_i_landing.pkl','rb')),'ii':pickle.load(open(S+'data/grades_ii_heldG1.pkl','rb'))}
def cells(r): return [(c['start'],c['end'],c['tonicPc'],c['isMajor'],c['classKey']) for c in r]
def ev(sel,need,rule,limit):
    """index of last step used, answer index, outcome"""
    n=sel['step']; hist=[]   # readings in the current run
    last=None
    for s in sel['steps']:
        if limit and s['k']*n>limit: return s['k']-1,last,'limit'
        if s['empty']:
            if rule=='E3' and last is not None: return s['k'],last,'E3'
            if rule!='E2': hist=[]
        else:
            c=cells(s['reading'])
            hist=hist+[c] if hist and hist[-1]==c else [c]
            last=s['k']
            if len(hist)>=need: return s['k'],last,'whole' if s['whole'] else 'settled'
        if s['whole']: return s['k'],last,'whole'
    if limit and (sel['steps'][-1]['k']+1)*n>limit: return sel['steps'][-1]['k'],last,'limit'
    return None,None,'undet'
def tickagree(r1,r2,a,b):
    pts=sorted({a,b}|{min(max(x,a),b) for c in r1+r2 for x in (c['start'],c['end'])}); d=t=0
    f=lambda r,x:next((c for c in r if c['start']<=x<c['end']),None)
    for x,y in zip(pts,pts[1:]):
        p,q=f(r1,x),f(r2,x)
        if p is None and q is None: continue
        d+=y-x
        if p and q and all(p[k]==q[k] for k in('tonicPc','isMajor','rootPc','quality')): t+=y-x
    return t,d
def boot(per,pieces,seed=777,n=2000):
    ks=sorted(pieces); r=random.Random(seed); st=lambda v:(sum(x[0] for x in v)/sum(x[1] for x in v)-sum(x[2] for x in v)/sum(x[3] for x in v))
    P={k:[sum(x[i] for x in per.get(k,[])) for i in range(4)] for k in ks}
    pt=st(P.values()); v=sorted(st([P[r.choice(ks)] for _ in ks]) for _ in range(n)); return [round(100*x,3) for x in (pt,v[int(.025*(n-1))],v[int(.975*(n-1))])]
R={}
for pop in ('i','ii','iii'):
    base=S+'iii/runs/iii/' if pop=='iii' else O+'study/study/'+pop+'/'
    D=[]
    for p in pops[pop]:
        f=base+p['id']+'.jsonl'
        if not os.path.exists(f): continue
        L=[json.loads(x) for x in open(f,encoding='utf-8') if x.strip()]
        ref=next((x for x in L if x['type']=='reference'),None); rr={x['index']:x['reading'] for x in ref['selections']} if ref else {}
        sel=collections.defaultdict(dict)
        for x in L:
            if x['type']=='selection' and 'error' not in x:
                for t in x['steps']: t.pop('oursDocument',None)
                sel[x['index']][x['step']]=x
        for i,v in sel.items(): D.append((p['id'],i,v,rr.get(i),ref is not None,ref['nSegments'] if ref else None))
    R[pop]=D
    d1=[d for d in D if 1 in d[2]]; pieces={d[0] for d in d1}
    print('==',pop,len(d1),'selections',len(pieces),'pieces; no reference line:',sum(not d[4] for d in d1),'pieces without:',len({d[0] for d in d1 if not d[4]}),'; reading empty',sum(d[4] and not d[3] for d in d1))
    for lim in (8,16,32):
        o=[ev(d[2][1],2,'E1',lim) for d in d1]; cut=[(d,e) for d,e in zip(d1,o) if e[2]=='limit']; print('limit',lim,'cut',len(cut),round(100*len(cut)/len(d1),2),'no answer',sum(e[1] is None for e in o))
        if lim==8:
            q=collections.Counter()
            for d,e in cut:
                st=d[2][1]; later=[s for s in st['steps'] if s['k']>8]
                q[(st['end'],'later stored nonempty',any(not s['empty'] for s in later),'whole-score analysis has segments',None if d[5] is None else d[5]>0,'whole reading here nonempty',bool(d[3]))]+=1
            for k,v in q.items(): print('   ',v,k)
    for name,need,rule in (('B',3,'E1'),('E2',2,'E2'),('E3',2,'E3')):
        per=collections.defaultdict(list);ph=[collections.defaultdict(list) for _ in range(3)];other=0;cost=[0,0]
        for d in d1:
            s=d[2][1];x,y=ev(s,need,rule,None),ev(s,2,'E1',None)
            if x[0] is not None and y[0] is not None:
                ms=lambda k:sum(sum(t[m] for m in('sliceMs','loadMs','decodeMs','assemblyMs')) for t in s['steps'][:k+1]); cost[0]+=ms(x[0]);cost[1]+=ms(y[0])
            if x[1] is None or y[1] is None: continue
            a,b=s['steps'][x[1]]['reading'],s['steps'][y[1]]['reading']; other+=cells(a)!=cells(b)
            if d[3]: per[d[0]].append(tickagree(a,d[3],s['selStartTick'],s['selEndTick'])+tickagree(b,d[3],s['selStartTick'],s['selEndTick']))
            if pop!='iii':
                g,h=G[pop][(d[0],d[1],1,x[1])],G[pop][(d[0],d[1],1,y[1])]
                for j in range(3): ph[j][d[0]].append((g[2*j],g[2*j]+g[2*j+1],h[2*j],h[2*j]+h[2*j+1]))
        print(name,'other',other,'cost',round(cost[0]/cost[1],3),'agree diff',boot(per,pieces),*([boot(z,pieces) for z in ph] if pop!='iii' else []))
    # step
    cap=('capSelection','capScore'); dd=[d for d in D if 1 in d[2] and 2 in d[2] and not(pop=='iii' and any(d[2][s]['end'] in cap for s in(1,2)))]
    per=collections.defaultdict(list);ph=[collections.defaultdict(list) for _ in range(3)];other=0;cost=[0,0];full=0;nn=0
    for d in dd:
        x,y=ev(d[2][2],2,'E1',None),ev(d[2][1],2,'E1',None)
        ms=lambda s,k:sum(sum(t[m] for m in('sliceMs','loadMs','decodeMs','assemblyMs')) for t in s['steps'][:k+1])
        if x[0] is not None and y[0] is not None: cost[0]+=ms(d[2][2],x[0]);cost[1]+=ms(d[2][1],y[0])
        if x[1] is None or y[1] is None: continue
        a,b=d[2][2]['steps'][x[1]]['reading'],d[2][1]['steps'][y[1]]['reading'];other+=cells(a)!=cells(b); s=d[2][1]
        if d[3]:
            u=tickagree(a,d[3],s['selStartTick'],s['selEndTick']); full+=u[0]==u[1]; nn+=1; per[d[0]].append(u+tickagree(b,d[3],s['selStartTick'],s['selEndTick']))
        if pop!='iii':
            g,h=G[pop][(d[0],d[1],2,x[1])],G[pop][(d[0],d[1],1,y[1])]
            for j in range(3): ph[j][d[0]].append((g[2*j],g[2*j]+g[2*j+1],h[2*j],h[2*j]+h[2*j+1]))
    pc={d[0] for d in dd}
    print('step2',len(dd),'other',other,'cost',round(cost[0]/cost[1],3),'full agreement',full,'of',nn,'diff',boot(per,pc),*([boot(z,pc) for z in ph] if pop!='iii' else []))
    # baseline and whole on the same selections
    if pop!='iii':
        for lab,keep in (('as tabled: baseline on all answered, whole on every selection',lambda b,w:True),('same selections, both graded',lambda b,w:b is not None and w is not None and sum(b[:2]) and sum(w[:2]))):
            A=[0]*6;W=[0]*6;na=nw=0
            for d in d1:
                y=ev(d[2][1],2,'E1',None); b=G[pop].get((d[0],d[1],1,y[1])) if y[1] is not None else None; w=G[pop].get((d[0],d[1],'ref'))
                if not keep(b,w): continue
                if b: A=[p+q for p,q in zip(A,b)]; na+=1
                if w: W=[p+q for p,q in zip(W,w)]; nw+=sum(w[:2])>0
            r=lambda T:[round(100*T[2*j]/(T[2*j]+T[2*j+1]),2) for j in range(3)]
            print(lab,'| baseline',na,r(A),'ticks',A[0]+A[1],'| whole, with graded ticks',nw,r(W),'ticks',W[0]+W[1])
