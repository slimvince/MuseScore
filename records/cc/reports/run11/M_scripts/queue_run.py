"""queue_run.py - M's queue (brief M; rules 10 and 16).
usage: queue_run.py --exe EXE --k 6 [--budget-h 8] [--stages r1,refs,ext1,r2,ext2,...]
Reads load/quota.json before every start; starts nothing while its running count is at or above min(k, quota); never stops a
process; starts nothing after the budget, which counts from the moment the quota first
reaches --count-from (M/queue_state.json), so a restart does not renew it.
Resumes: a job whose output is there is not run again (an output gets its name only when its process has ended).
Default order (common.STAGES): rounds of 2 clicks on every piece; after round 1 the whole-score references; after each round its
sounding-set growths cut at 8 bars, run on to 32. A budget cut leaves whole rounds, and at most one unfinished one."""
import argparse, datetime, json, os, subprocess, sys, time
from pathlib import Path
from common import M, STAGES, env, quota

ap = argparse.ArgumentParser()
ap.add_argument("--exe", required=True)
ap.add_argument("--k", type=int, required=True)
ap.add_argument("--budget-h", type=float, default=8)
ap.add_argument("--count-from", type=int, default=4, help="the quota at which the budget starts to count (rule 16, as the session set it)")
ap.add_argument("--stages", default=",".join(STAGES))
ap.add_argument("--only", default="", help="for a trial: piece ids, comma separated")
a = ap.parse_args()
now = lambda: datetime.datetime.now().isoformat(timespec="seconds")
S = M / ("queue_state_trial.json" if a.only else "queue_state.json")     # a trial does not start the budget


def spent():
    """Hours of the budget used: 0 until the quota first reaches --count-from; from then on wall time, over restarts too."""
    if not S.exists():
        if quota() < a.count_from:
            return 0.0
        S.write_text(json.dumps({"t0": time.time(), "start": now()}), encoding="utf-8")
        print(now(), "the budget starts: quota", quota(), flush=True)
    return (time.time() - json.loads(S.read_text(encoding="utf-8"))["t0"]) / 3600


R = M / "reserve.txt"
log = M / "queue_log.tsv"


def stage_jobs(name):
    if name.startswith("ext"):
        subprocess.run([sys.executable, str(Path(__file__).parent / "make_jobs.py"), "ext"], check=True)
        J = json.loads((M / "jobs/ext.json").read_text(encoding="utf-8"))
        out = J[int(name[3:]) - 1]
    elif name == "refs":
        out = json.loads((M / "jobs/refs.json").read_text(encoding="utf-8"))[0]
    else:
        out = json.loads((M / "jobs/grow.json").read_text(encoding="utf-8"))[int(name[1:]) - 1]
    return [j for j in out if not Path(j["out"]).exists() and (not a.only or j["id"] in a.only.split(","))]


def command(j, part):
    if j["kind"] == "ref":      # the batch tool's single-score joint analysis (the preset name is required and not read, D-003)
        return [a.exe, j["score"], part, "--preset", "Baroque", "--joint-inference", "C:/s/MS/tools/joint_estimator"]
    return [a.exe, j["score"], part, "--span-study", j["request"]]


run = []


def reap():
    for r in run[:]:
        rc = r["p"].poll()
        if rc is None:
            continue
        run.remove(r)
        r["e"].close()
        part, err = Path(r["part"]), Path(r["err"])
        good = part.exists() and rc in ((0, 3) if r["j"]["kind"] == "ref" else (0, 4))   # 3: an empty analysis; 4: the score cap
        if good:
            os.replace(part, r["j"]["out"])
        if err.exists() and err.stat().st_size == 0:
            err.unlink()
        with log.open("a", encoding="utf-8") as fh:
            fh.write(f"{r['stage']}\t{r['j']['kind']}\t{r['j']['pop']}\t{r['j']['id']}\t{rc}\t{r['s']}\t{now()}\t{time.time() - r['t']:.1f}"
                     f"\trunning={r['n']}\tquota={r['q']}\t{'ok' if good else 'NO OUTPUT'}\n")


over = False
for stage in a.stages.split(","):
    if over:
        print(now(), "not started: stage", stage, flush=True)
        continue
    while stage.startswith("ext") and any(r["j"]["kind"] == "grow" for r in run):    # its list needs the growths' outputs
        reap(); time.sleep(2)
    pend = stage_jobs(stage)
    print(now(), "stage", stage, "jobs", len(pend), f"at {spent():.2f} h", flush=True)
    n = 0
    while pend:
        reap()
        if spent() > a.budget_h:
            print(now(), "BUDGET reached in stage", stage, "- not started:", len(pend), flush=True)
            over = True
            break
        q = max(0, quota() - (int(R.read_text()) if R.exists() else 0))       # M/reserve.txt: slots M's own checks are using
        if len(run) >= min(a.k, q):
            time.sleep(15 if q == 0 else 1)
            continue
        j = pend.pop(0)
        Path(j["out"]).parent.mkdir(parents=True, exist_ok=True)
        part, err = j["out"] + ".part", j["out"] + ".stderr.txt"
        e = open(err, "wb")
        p = subprocess.Popen(command(j, part), env=env(), stdout=subprocess.DEVNULL, stderr=e)
        run.append(dict(p=p, j=j, t=time.time(), s=now(), n=len(run) + 1, q=q, e=e, err=err, part=part, stage=stage))
        n += 1
        if n % 50 == 0:
            print(now(), stage, "started", n, "left", len(pend), "running", len(run), "quota", q, f"at {spent():.2f} h", flush=True)
while run:
    reap(); time.sleep(2)
print(now(), "queue done", f"at {spent():.2f} h", flush=True)
