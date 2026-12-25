"""usage: drive.py <exe> <out dir> [id prefix ...]   One process per score, never above load/quota.json's W share."""
import json, os, subprocess, sys, time
D = "C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad/"
exe, out, *pre = sys.argv[1:]
os.makedirs(out, exist_ok=True)
jobs = [l for l in open(D + "W/list.txt", encoding="utf-8").read().split("\n") if l and (not pre or l.startswith(tuple(pre)))]
done = lambda i: os.path.exists(f"{out}/{i}.tsv") and open(f"{out}/{i}.tsv", encoding="utf-8").read().endswith("END\n")
jobs = [j for j in jobs if not done(j.split("\t")[0])]
env = dict(os.environ, QT_QPA_PLATFORM="offscreen")
run = []; t = time.time(); bad = 0
while jobs or run:
    for r in run[:]:
        if r[1].poll() is not None:
            run.remove(r)
            f = f"{out}/{r[0]}.tsv"
            ok = os.path.exists(f) and open(f, encoding="utf-8").read().endswith("END\n")
            bad += not ok
            print(r[0], r[1].returncode, "ok" if ok else "INCOMPLETE", f"{time.time()-r[2]:.0f} s", flush=True)
    q = json.load(open(D + "load/quota.json"))["W"] - os.path.exists(D + "W/pause")
    if jobs and len(run) < q:
        j = jobs.pop(0); i = j.split("\t")[0]
        lf = f"{out}/{i}.list"; open(lf, "w", encoding="utf-8", newline="\n").write(j + "\n")
        p = subprocess.Popen([exe, "--w-driver", lf, out], env=env, stdout=subprocess.DEVNULL, stderr=open(f"{out}/{i}.log", "w"))
        run.append((i, p, time.time()))
    else:
        time.sleep(0.3)
print(f"bad {bad}; {time.time()-t:.0f} s")
