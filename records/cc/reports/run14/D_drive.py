"""usage: drive.py <driver exe> <out dir> [--sel <proof_selection.json>] [--list <W list.txt>] [--clicks <dir with clicks.list>] [--cpu 20] [--only PREFIX ...]
Runs the driver, one process per score, longest first. With --sel it also runs batch_analyze's own output for each piece (json/<id>.json)."""
import argparse,json,os,subprocess,sys,time
from concurrent.futures import ThreadPoolExecutor
ap=argparse.ArgumentParser(); ap.add_argument("exe"); ap.add_argument("out"); ap.add_argument("--sel"); ap.add_argument("--list"); ap.add_argument("--clicks"); ap.add_argument("--cpu",type=int,default=20); ap.add_argument("--only",nargs="*"); ap.add_argument("--analysis-exe")
a=ap.parse_args(); R="C:/s/MS/"; os.makedirs(a.out,exist_ok=True)
env=dict(os.environ,QT_QPA_PLATFORM="offscreen"); jobs=[]
if a.sel:
    os.makedirs(a.out+"/json",exist_ok=True)
    for p in json.load(open(a.sel,encoding="utf-8"))["pieces"]:
        s=R+p["score"]; big=1e12 if "large" in p["id"] else 0
        jobs.append((p["id"],f"{p['id']}\t{s}"+("\tfew" if p["requests"]=="few" else ""),"sel",os.path.getsize(s)+big))
        jobs.append((p["id"],s,"json",os.path.getsize(s)*.1+big))
if a.list:
    for l in open(a.list,encoding="utf-8").read().split("\n"):
        if l: jobs.append((l.split("\t")[0],l,"sel",os.path.getsize(l.split("\t")[1])))
if a.clicks:
    for l in open(a.clicks+"/clicks.list",encoding="utf-8").read().split("\n"):
        if l: jobs.append((l.split("\t")[0],l,"clicks",os.path.getsize(l.split("\t")[1])))
if a.only: jobs=[j for j in jobs if j[0].startswith(tuple(a.only))]
jobs.sort(key=lambda j:-j[3]); bad=[]; times=[]
def run(j):
    i,line,kind,_=j; t=time.time()
    if kind=="json":
        o=f"{a.out}/json/{i}.json"; preset="Baroque" if "/tools/corpus/" in line else "Standard"
        rc=subprocess.run([a.analysis_exe or a.exe,line,o,"--preset",preset],env=env,stdout=subprocess.DEVNULL,stderr=open(f"{a.out}/json/{i}.log","wb")).returncode
        ok=rc in (0,3) and os.path.exists(o)   # 3: an empty analysis, written as such
    else:
        lf=f"{a.out}/{i}.list"; open(lf,"w",encoding="utf-8",newline="\n").write(line+"\n"); o=f"{a.out}/{i}.tsv"
        rc=subprocess.run([a.exe,"--p-driver",kind,lf,a.out],env=env,stdout=subprocess.DEVNULL,stderr=open(f"{a.out}/{i}.log","wb")).returncode
        ok=os.path.exists(o) and open(o,encoding="utf-8").read().endswith("END\n")
    times.append((time.time()-t,i,kind))
    if not ok: bad.append((i,kind,rc))
t=time.time()
with ThreadPoolExecutor(a.cpu) as ex: list(ex.map(run,jobs))
print(f"{len(jobs)} jobs, bad {bad}; wall {time.time()-t:.0f} s, {sum(x[0] for x in times)/(time.time()-t):.1f} cores in use; longest {sorted(times)[-3:]}")
sys.exit(1 if bad else 0)
