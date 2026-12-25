"""compare.py <measure dir> <out prefix>: item 4's comparison of the readings without O (base) and with it (new), graded by run 10's graders
(graders/: only their module path changed, to O's worktree, whose graders are the landing's, without G-1). Writes <prefix>.md and <prefix>_changed.jsonl."""
import collections,json,os,random,sys
os.environ['M_GRADER_TOOLS']='C:/w11/O/tools'
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0]=[H+'/scripts',H+'/graders']
import measure as m, grading as gr
D,P=sys.argv[1:3]
idt=lambda rd:[(c['start'],c['end'],c['tonicPc'],c['isMajor'],c['classKey']) for c in rd]
def ends(s):
    """test -> (step, reading): B's from the run itself, A's from its steps (two equal readings in a row; else the last non-empty step)"""
    st=s['steps']; k=next((t['k'] for t in st if t['counted'] and not t['changed']),None)
    a=k if k is not None else next((t['k'] for t in reversed(st) if not t['empty']),0)
    return {'A':(k if k is not None else st[-1]['k'],st[a]['reading']),'B':(s['lastStep'],s['answer'])}
def segs(rd): return ' '.join(f"[{c['start']},{c['end']}) {c['key']}:{c['romanNumeral'] or '-'}" for c in rd)
def kinds(x,y,a,b):
    """share of [a,b) whose key, root and numeral differ"""
    at=lambda r,t: next((c for c in r if c['start']<=t<c['end']),None)
    bs=sorted({a,b}|{c[k] for c in x+y for k in ('start','end') if a<=c[k]<=b}); w=collections.Counter()
    for t0,t1 in zip(bs,bs[1:]):
        p,q=at(x,t0),at(y,t0); d=t1-t0
        if not p or not q: w['seg']+=d*(p is not q); continue
        w['key']+=d*((p['tonicPc'],p['isMajor'])!=(q['tonicPc'],q['isMajor'])); w['root']+=d*(p['rootPc']!=q['rootPc']); w['class']+=d*(p['classKey']!=q['classKey'])
    return {k:round(v/(b-a),4) for k,v in w.items()}
rows=[]; ch=open(P+'_changed.jsonl','w',encoding='utf-8'); control=collections.Counter()
for n,pop,e in m.pieces():
    if not os.path.exists(f'{D}/{n}_new.out.done') or not os.path.exists(f'{D}/{n}_base.out.done'): 
        if m.requests(pop,e['id']): print('NOT DONE',n,e['id'])
        continue
    L=[json.loads(l) for l in open(m.R+f'P/parity/{n}_facts.out',encoding='utf-8')]; ff=L[0]['factFields']
    e0=next(l for l in L if l['type']=='facts')['events'][0]
    pickup=(e0[ff.index('measure')] if isinstance(e0,list) else e0['measure'])==0; mode=L[0]['declaredMode']
    R={}
    for tag in ('base','new'): R[tag]=[l for l in (json.loads(x) for x in open(f'{D}/{n}_{tag}.out',encoding='utf-8')) if l['type']=='selection']
    assert len(R['base'])==len(R['new'])
    G=gr.Grader(pop,e)
    for x,y in zip(R['base'],R['new']):
        assert (x['index'],x['step'],x['selStartTick'],x['selEndTick'])==(y['index'],y['step'],y['selStartTick'],y['selEndTick'])
        a,b=x['selStartTick'],x['selEndTick']; later=x['lo']>1 or (x['lo']==1 and pickup)
        same0=idt(x['steps'][0]['reading'])==idt(y['steps'][0]['reading'])
        nsteps=min(len(x['steps']),len(y['steps']))
        diffk=[k for k in range(nsteps) if idt(x['steps'][k]['reading'])!=idt(y['steps'][k]['reading'])]
        startk=next((t['k'] for t in y['steps'] if t['reachesStart']),None)
        if not later:
            control['selections in the first measure']+=1; control['of them, any step differs']+=bool(diffk) or len(x['steps'])!=len(y['steps'])
        control['steps that reach the start, compared']+=sum(1 for k in range(nsteps) if x['steps'][k]['reachesStart'])
        control['of them, differing']+=sum(1 for k in diffk if x['steps'][k]['reachesStart'])
        r=dict(pop=pop,id=e['id'],lo=x['lo'],hi=x['hi'],step=x['step'],a=a,b=b,later=later,mode=mode,diffk=diffk,n=nsteps,extent={})
        X,Y=ends(x),ends(y)
        r['first']=(x['steps'][0]['reading'],y['steps'][0]['reading'])
        for t in 'AB':
            r[t]=(X[t],Y[t]); r['same'+t]=idt(X[t][1])==idt(Y[t][1])
            r['g'+t]=tuple(G.reading(gr.reading(z[1]),a,b) for z in (X[t],Y[t]))
        r['g0']=tuple(G.reading(gr.reading(z),a,b) for z in r['first'])
        r['same0']=same0; rows.append(r)
        if later and (diffk or not r['sameA'] or not r['sameB']):
            o={k:r[k] for k in ('pop','id','lo','hi','step','a','b')}; o['stepsThatDiffer']=diffk; o['stepsCompared']=nsteps
            for t,s in (('0',same0),('A',r['sameA']),('B',r['sameB'])):
                if s: continue
                u,v=(r['first'] if t=='0' else (X[t][1],Y[t][1])); g=r['g'+t]
                o['step0' if t=='0' else 'answer'+t]={'without O':segs(u),'with O':segs(v),'share changed':kinds(u,v,a,b),
                   'graded ticks [root agree, dis, numeral agree, dis, key agree, dis]':{'without O':g[0],'with O':g[1]},
                   **({} if t=='0' else {'last step':[X[t][0],Y[t][0]]})}
            ch.write(json.dumps(o)+'\n')
ch.close()
def boot(groups,stat,seed=20261224,n=2000):
    ks=sorted(groups); v0=stat([r for k in ks for r in groups[k]]); rg=random.Random(seed); vs=[]
    for _ in range(n):
        v=stat([r for k in (rg.choice(ks) for _ in ks) for r in groups[k]])
        if v is not None: vs.append(v)
    vs.sort(); return (v0,vs[int(.025*(len(vs)-1))],vs[int(.975*(len(vs)-1))]) if vs else (v0,None,None)
f=lambda t: 'none' if t[0] is None else f'{t[0]:+.2f} [{t[1]:+.2f}, {t[2]:+.2f}]'
pc=lambda key: (lambda rs: 100*sum(not r[key] for r in rs)/len(rs) if rs else None)
def delta(t,i):
    def s(rs):
        o=[sum(r['g'+t][j][i] for r in rs) for j in (0,1)]; d=[sum(r['g'+t][j][i]+r['g'+t][j][i+1] for r in rs) for j in (0,1)]
        return 100*(o[1]/d[1]-o[0]/d[0]) if all(d) else None
    return s
def level(t,i,j):
    def s(rs):
        d=sum(r['g'+t][j][i]+r['g'+t][j][i+1] for r in rs); return 100*sum(r['g'+t][j][i] for r in rs)/d if d else None
    return s
out=[]; W=out.append
W('Generated by `scripts/compare.py`. Selections starting after the first measure; 95 % intervals by resampling pieces (2,000 draws, seed 20261224).\n')
W('| population | step | pieces | selections | step 0 changed | answer changed, A | answer changed, B |\n|---|---|---|---|---|---|---|')
sel=lambda pop,md,st:[r for r in rows if r['later'] and r['pop']==pop and (md is None or bool(r['mode'])==md) and r['step']==st]
def grp(rs):
    g=collections.defaultdict(list)
    for r in rs: g[r['id']].append(r)
    return g
NAMES={('i',None):'(i) chorales, all with a declared mode',('ii',True):'(ii) movements with a declared mode',('ii',False):'(ii) movements without one'}
for (pop,md),nm in NAMES.items():
    for st in (1,2):
        rs=sel(pop,md,st); g=grp(rs)
        if not rs: continue
        c=lambda k:f"{sum(not r[k] for r in rs)} of {len(rs)}, {f(boot(g,pc(k))).replace('+','')} %"
        W(f"| {nm} | {st} | {len(g)} | {len(rs)} | {c('same0')} | {c('sameA')} | {c('sameB')} |")
W('\nAgreement with the human analysis, by duration: without O, with O, and the difference with O less without, in percentage points.\n')
W('| population | step | reading | root | Roman numeral | local key |\n|---|---|---|---|---|---|')
for (pop,md),nm in NAMES.items():
    for st in (1,2):
        rs=sel(pop,md,st); g=grp(rs)
        if not rs: continue
        for t,tn in (('0','step 0'),('A','answer, A'),('B','answer, B')):
            if t=='0' and st==2: continue
            cells=[f"{level(t,i,0)(rs):.2f}, {level(t,i,1)(rs):.2f}: {f(boot(g,delta(t,i)))}" for i in (0,2,4)]
            W(f"| {nm} | {st} | {tn} | {cells[0]} | {cells[1]} | {cells[2]} |")
W('\nThe changed readings, one by one: what changed (some duration of the selection), and whether the graded agreement went up or down.\n')
W('| population | step | reading | changed | key changed | root changed | only the key | root up, down | numeral up, down | local key up, down |\n|---|---|---|---|---|---|---|---|---|---|')
for (pop,md),nm in NAMES.items():
    for st in (1,2):
        for t in '0AB':
            if t=='0' and st==2: continue
            rs=[r for r in sel(pop,md,st) if not r['same'+t]]
            if not rs: continue
            pr=[(r['first'] if t=='0' else (r[t][0][1],r[t][1][1])) for r in rs]; ks=[kinds(u,v,r['a'],r['b']) for (u,v),r in zip(pr,rs)]
            ud=lambda i:f"{sum(r['g'+t][1][i]>r['g'+t][0][i] for r in rs)}, {sum(r['g'+t][1][i]<r['g'+t][0][i] for r in rs)}"
            W(f"| {nm} | {st} | {'step 0' if t=='0' else 'answer, '+t} | {len(rs)} | {sum(k.get('key',0)>0 for k in ks)} | {sum(k.get('root',0)>0 for k in ks)} | {sum(k.get('key',0)>0 and not k.get('root',0) for k in ks)} | {ud(0)} | {ud(2)} | {ud(4)} |")
ext=lambda t: collections.Counter((r[t][1][0]>r[t][0][0])-(r[t][1][0]<r[t][0][0]) for r in rows if r['later'])
W(f"\nLast step of the growth with O against without (selections and steps together): A {dict(ext('A'))}, B {dict(ext('B'))} (1: later, -1: earlier).")
W(f"\nControls: {dict(control)}.")
open(P+'.md','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n'); print('\n'.join(out))
