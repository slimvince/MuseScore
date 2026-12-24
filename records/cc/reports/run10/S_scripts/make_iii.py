"""Item 2's jobs: run 9's (iii) selections, every one at steps [1, 2]; longest scores first (run 9's walls)."""
import json,sys
from pathlib import Path
O,S=map(Path,sys.argv[1:3])
w={}
for ln in (O/'study/logs/study.tsv').read_text(encoding='utf-8').splitlines():
    p=ln.split('\t')
    if '/iii/' in p[0]: w[Path(p[0]).stem]=float(p[4])
jobs=[];n=0
for ln in (O/'setup/jobs_study_iii.tsv').read_text(encoding='utf-8').splitlines():
    sc,rq,out=ln.split('\t'); d=json.loads(Path(rq).read_text(encoding='utf-8'))
    for s in d['selections']: s['steps']=[1,2]; n+=1
    pid=Path(out).stem; r=S/'iii/requests'/f'{pid}.request.json'; r.parent.mkdir(parents=True,exist_ok=True)
    r.write_text(json.dumps(d),encoding='utf-8')
    jobs.append((w[pid],sc,r.as_posix(),(S/'iii/runs/iii'/f'{pid}.jsonl').as_posix()))
jobs.sort(key=lambda j:-j[0])
(S/'iii/jobs.tsv').write_text(''.join('\t'.join(j[1:])+'\n' for j in jobs),encoding='utf-8')
print(len(jobs),'jobs',n,'selections')
