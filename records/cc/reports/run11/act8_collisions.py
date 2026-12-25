import json,subprocess,time,os
import sys
LIM=int(sys.argv[1])
W='C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad/act8/fix/'
M=W+'../../M/'
g=json.load(open(M+'jobs/grow.json'))
exe=W+'../../binM/batch_analyze.exe'
def strip(o):
    if isinstance(o,dict): return {k:strip(v) for k,v in o.items() if not k.endswith('Ms') and k not in('reused','cached')}
    if isinstance(o,list): return [strip(x) for x in o]
    return o
for rnd,pid in ((0,'corelli__op04n10a'),(1,'corelli__op04n10a'),(1,'beethoven__n12op127_03')):
    j=next(x for x in g[rnd] if x['id']==pid)
    rq=json.load(open(j['request'])); out={}
    for reuse in (True,False):
        rq['reuseAnalyses']=reuse
        for s in rq['settings']: s['limitBars']=LIM
        p=f'{W}ru{LIM}_{rnd}_{pid}_{reuse}'
        json.dump(rq,open(p+'.req.json','w')); t=time.time()
        r=subprocess.run([exe,j['score'],p+'.jsonl','--span-study',p+'.req.json'],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
        print(pid,rnd+1,'reuse',reuse,'exit',r.returncode,round(time.time()-t,1),'s')
        out[reuse]=[strip(json.loads(l)) for l in open(p+'.jsonl',encoding='utf-8')]
    A=[x for x in out[True] if x['type']=='selection'];B=[x for x in out[False] if x['type']=='selection']
    for a,b in zip(A,B):
        tag=(a['index'],a['step'],a.get('stepUnit','bars'))
        if a!=b:
            print('  DIFF',tag,'ending',a.get('ending'),b.get('ending'),'answerStep',a.get('answerStep'),b.get('answerStep'),'answer same',a.get('answer')==b.get('answer'))
            for s,u in zip(a['steps'],b['steps']):
                if s!=u: print('    step',s['k'],s.get('fromTick'),s['spanStartTick'],s['spanEndTick'],'\n      reuse',json.dumps(s['reading'])[:300],'\n      fresh',json.dumps(u['reading'])[:300])
        else: print('  same',tag)

    print('  lines compared',len(A),len(B),'equal',A==B)
