"""runner.py - S's queue: --span-study jobs under the load quota (rule 10; run_span_study.py's environment and log line).
usage: runner.py --exe EXE --jobs JOBS.tsv --log LOG.tsv --quota FILE --k K --budget-h H
Reads quota["S"] before every single start; starts none while running >= min(K, quota); never stops a running process;
starts nothing new after the budget."""
import argparse,datetime,json,os,subprocess,time
from pathlib import Path
ap=argparse.ArgumentParser()
for a in ('--exe','--jobs','--log','--quota'): ap.add_argument(a,required=True)
ap.add_argument('--k',type=int,required=True); ap.add_argument('--budget-h',type=float,default=8)
a=ap.parse_args()
jobs=[l.rstrip('\r\n').split('\t') for l in Path(a.jobs).read_text(encoding='utf-8').splitlines() if l.strip()]
def done(o):
    p=Path(o)
    if not p.exists(): return False
    L=[x for x in p.read_text(encoding='utf-8').splitlines() if x.strip()]
    try: return bool(L) and json.loads(L[-1]).get('type') in ('end','truncated')
    except ValueError: return False
env=dict(os.environ); env.setdefault('QT_QPA_PLATFORM','offscreen')
def quota():
    for _ in range(5):
        try: return int(json.loads(Path(a.quota).read_text(encoding='utf-8'))['S'])
        except Exception: time.sleep(1)
    return 0
T0=time.time(); run=[]; log=Path(a.log); log.parent.mkdir(parents=True,exist_ok=True)
now=lambda: datetime.datetime.now().isoformat(timespec='seconds')
pend=[j for j in jobs if not done(j[2])]
print(now(),'pending',len(pend),flush=True)
while pend or run:
    for r in run[:]:
        if r['p'].poll() is not None:
            run.remove(r); r['e'].close()
            if Path(r['err']).stat().st_size==0: os.remove(r['err'])
            with log.open('a',encoding='utf-8') as fh:
                fh.write(f"{r['j'][2]}\t{r['p'].returncode}\t{r['s']}\t{now()}\t{time.time()-r['t']:.1f}\tstartrunning={r['n']}\tquota={r['q']}\n")
            print(now(),'done',Path(r['j'][2]).name,r['p'].returncode,flush=True)
    if pend and time.time()-T0>a.budget_h*3600:
        print(now(),'BUDGET reached; not started:',[j[2] for j in pend],flush=True); pend=[]
    q=quota()
    if pend and len(run)<min(a.k,q):
        j=pend.pop(0); Path(j[2]).parent.mkdir(parents=True,exist_ok=True)
        err=str(Path(j[2]).with_suffix('.stderr.txt')); e=open(err,'w',encoding='utf-8')
        p=subprocess.Popen([a.exe,j[0],j[2],'--span-study',j[1]],env=env,stdout=subprocess.DEVNULL,stderr=e)
        run.append(dict(p=p,j=j,t=time.time(),s=now(),n=len(run)+1,q=q,e=e,err=err))
        print(now(),'start pid',p.pid,Path(j[2]).name,'running',len(run),'quota',q,flush=True); continue
    time.sleep(5 if (not pend or len(run)>=min(a.k,q)) and q>0 else 15)
print(now(),'queue done',flush=True)
