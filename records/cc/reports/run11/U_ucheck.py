"""U's reading check (U's brief item 3). usage: ucheck.py run <exe after> <out dir> | ucheck.py cmp <out dir>
Whole-score joint analysis of every movement of population (ii) and the 23 scores of (iii), start build and U's build.
Resumable; processes at once = quota.json's SESSION; 60 min cap. Scores named in <out>/first.txt run first."""
import json, os, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace("\\", "/")
P = json.load(open("C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad/S/setup/populations.json", encoding="utf-8"))
mode = sys.argv[1]; out = sys.argv[-1]
pieces = P["ii"] + P["iii"]
if mode == "run":
    exes = {"before": S + "/bin/batch_analyze.exe", "after": sys.argv[2]}
    os.makedirs(out + "/before", exist_ok=True); os.makedirs(out + "/after", exist_ok=True)
    first = open(out + "/first.txt").read().split() if os.path.exists(out + "/first.txt") else []
    pieces.sort(key=lambda p: (p["id"] not in first and p["stem"] not in first, -os.path.getsize(p["score"])))
    jobs = [(p, s) for p in pieces for s in ("before", "after")]
    lock = threading.Lock(); running = [0]
    env = dict(os.environ, QT_QPA_PLATFORM="offscreen"); env["PATH"] = "C:/Qt/6.10.1/msvc2022_64/bin;" + env["PATH"]
    def quota():
        try: return json.load(open(S + "/load/quota.json"))["SESSION"]
        except Exception: return 0
    def go(j):
        p, s = j; o = f"{out}/{s}/{p['id']}.ours.json"
        if os.path.exists(o + ".ok"): return
        while True:
            with lock:
                if running[0] < quota(): running[0] += 1; break
            time.sleep(1)
        t = time.time()
        try:
            rc = subprocess.run([exes[s], p["score"], o, "--preset", "Baroque", "--joint-inference", "C:/s/MS/tools/joint_estimator"],
                                env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=3600).returncode
        except subprocess.TimeoutExpired: rc = "CAP"
        with lock:
            running[0] -= 1
            open(out + "/log.tsv", "a", encoding="utf-8").write(f"{p['pop']}\t{p['id']}\t{s}\t{rc}\t{time.time()-t:.1f}\n")
        if rc == 0: open(o + ".ok", "w").write("")
    with ThreadPoolExecutor(8) as ex: list(ex.map(go, jobs))
    print("done")
else:
    changed, unchecked, same = [], [], 0
    for p in pieces:
        a, b = (f"{out}/{s}/{p['id']}.ours.json" for s in ("before", "after"))
        if not (os.path.exists(a + ".ok") and os.path.exists(b + ".ok")): unchecked.append(p["id"]); continue
        x, y = (open(f, "rb").read().replace(b"\r\n", b"\n") for f in (a, b))
        if x == y: same += 1
        else: changed.append(p["id"])
    print(f"scores {len(pieces)}: outputs identical {same}, differing {len(changed)}, not checked {len(unchecked)}")
    print("differing:", changed); print("not checked:", unchecked[:40])
