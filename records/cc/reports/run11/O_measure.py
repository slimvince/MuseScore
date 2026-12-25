"""measure.py <out dir>: item 4. Product mode over run 9's draw for P's parity pieces (20 chorales, 10 movements, and the 10 movements P added
because 6 of the 10 have no selection in that draw), on P's build without O (bin_base) and on O's (bin_new). Stop test B, E1, limit 32, steps
1 and 2: test A's ending and answer are read off the same steps (A needs 2 equal readings in a row, B 3). Resumable; at most O's quota at once."""
import json,os,random,subprocess,sys,threading,time
R='C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad/'
sys.path.insert(0,R+'P/scripts')
from pieces import entries,POP
STUDY='C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad/S/setup/requests/study/'
def requests(pop,pid):
    p=f'{STUDY}{pop}/{pid}.request.json'
    return json.load(open(p))['selections'] if os.path.exists(p) else []
def pieces():
    base=entries(); have={e['id'] for _,e in base}
    d=[e for e in sorted(json.load(open(POP,encoding='utf-8'))['ii'],key=lambda e:e['id']) if requests('ii',e['id'])]
    extra=[('ii',e) for e in random.Random(20261224).sample(d,10) if e['id'] not in have]
    return [(f'{n:02d}',pop,e) for n,(pop,e) in enumerate(base+extra)]
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    quota=lambda: json.load(open(R+'load/quota.json'))['O']
    jobs=[]
    for n,pop,e in pieces():
        sel=[{'lo':s['lo'],'hi':s['hi']} for s in requests(pop,e['id'])]
        if not sel: print(n,e['id'],'has no selection in the draw'); continue
        req=f'{out}/{n}.request.json'
        json.dump({'mode':'product','reuseAnalyses':True,'capScoreS':14000,'selections':sel,'settings':[{'stopTest':'B','stepBars':s,'emptyStep':'E1','limitBars':32} for s in (1,2)]},open(req,'w'))
        for tag in ('base','new'): jobs.append((f'{out}/{n}_{tag}.out',R+f'O/bin_{tag}/batch_analyze.exe',e['score'],req,len(sel)))
    und=lambda j: not json.loads(open(R+'P/parity/'+os.path.basename(j[0])[:2]+'_facts.out',encoding='utf-8').readline())['declaredMode']
    jobs.sort(key=und)   # the pieces without a declared mode last: there the prior is the same for every key
    jobs=[j for j in jobs if not os.path.exists(j[0]+'.done')]
    print(len(jobs),'jobs',sum(j[4] for j in jobs),'selection runs',flush=True)
    run=[]; log=open(out+'/times.tsv','a')
    while jobs or run:
        for r in run[:]:
            if r[0].poll() is not None:
                run.remove(r); w=time.time()-r[2]
                log.write(f'{r[1][0]}\t{r[0].returncode}\t{r[1][4]}\t{w:.1f}\t{quota()}\n'); log.flush()
                if r[0].returncode==0: open(r[1][0]+'.done','w').close()
                else: print('FAILED',r[1][0],r[0].returncode,flush=True)
        if jobs and len(run)<quota():
            j=jobs.pop(0); run.append((subprocess.Popen([j[1],j[2],j[0],'--span-study',j[3]],env=dict(os.environ,QT_QPA_PLATFORM='offscreen'),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL),j,time.time()))
        time.sleep(1)
    print('all done')
