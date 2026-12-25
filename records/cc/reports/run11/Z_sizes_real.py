"""sizes_real.py <exe> <out dir>: the sounding-set step on real scores (3 chorales, 5 movements; 6 selections each, one event
spread over the piece), stop tests A and B, 1 and 4 boundaries, limit 8, guard on. Checks every step's ticks against the
whole score's event edges, the limit against the 1-bar step's, and the guard; prints step counts and silent steps."""
import json, os, subprocess, sys, time
S = "C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad"
sys.path.insert(0, S + "/P/scripts")
from pieces import thirty
exe, out = sys.argv[1:3]
os.makedirs(out, exist_ok=True)
env = dict(os.environ, QT_QPA_PLATFORM="offscreen")


def run(score, req, name):
    while json.load(open(S + "/load/quota.json"))["Z"] < 1:
        time.sleep(15)
    json.dump(req, open(f"{out}/{name}.req.json", "w"))
    r = subprocess.run([exe, score, f"{out}/{name}.jsonl", "--span-study", f"{out}/{name}.req.json"], env=env,
                       stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    assert r.returncode == 0, (name, r.returncode, r.stderr[-300:])
    return [json.loads(ln) for ln in open(f"{out}/{name}.jsonl", encoding="utf-8")]


def setting(stop, limit=8, **step):
    return {"stopTest": stop, "emptyStep": "E1", "limitBars": limit, **step}


SETS = [setting(t, stepSoundingSetChanges=n) for t in "AB" for n in (1, 4)] + [setting(t, stepBars=1) for t in "AB"]
P = thirty()
bad = steps = silent = growths = silent_end = 0
for i, (pid, score) in enumerate(P[:3] + P[20:25]):
    facts = run(score, {"mode": "facts", "selections": []}, f"{i}_facts")
    ev = [(e[1], e[2]) for e in next(ln for ln in facts if ln["type"] == "facts")["events"]]
    edges = sorted({t for e in ev for t in e})
    sel = [ev[len(ev) * k // 6 + 2] for k in range(6)]
    t0 = time.time()
    lines = run(score, {"mode": "product", "guard": True, "reuseAnalyses": True, "settings": SETS,
                        "selections": [{"startTick": a, "endTick": b} for a, b in sel]}, f"{i}_sizes")
    last = None
    ends = {}
    most = 0
    for ln in lines:
        if ln["type"] == "guard" and ln["scope"] == "selection":
            lo, hi = ln["allowed"]
            for place, read in ln["places"].items():
                if place not in ("point lookup", "tied chain start") and any(not lo <= m < hi for m in read["measures"]):
                    bad += "stepUnit" in last; print("GUARD" if "stepUnit" in last else "BARS (not counted)", pid, last["index"], last["step"], last.get("stepUnit"), place, lo, hi, read["measures"][:3], read["measures"][-3:])
        if ln["type"] != "selection":
            continue
        last = ln
        if "stepUnit" not in ln:
            continue
        growths += 1
        most = max(most, len(ln["steps"]))
        a, b = edges.index(ln["selStartTick"]), edges.index(ln["selEndTick"])
        for s, p in zip(ln["steps"], [None] + ln["steps"]):
            steps += 1
            lo, hi = max(0, a - s["k"] * ln["step"]), min(len(edges) - 1, b + s["k"] * ln["step"])
            # a side may stand short of these only at the limit, or past the last edge at the score's end
            if s["fromTick"] != edges[lo] and not (s["fromTick"] > edges[lo] or s["fromTick"] == 0):
                bad += 1; print("FROM", pid, ln["index"], s["k"])
            if s["toTick"] != edges[hi] and not (s["toTick"] < edges[hi] or s["reachesEnd"]):
                bad += 1; print("TO", pid, ln["index"], s["k"])
            if p and s["fromTick"] > edges[lo] and s["fromTick"] != p["fromTick"] and ln["step"] == 1:
                bad += 1; print("SHORT", pid, ln["index"], s["k"])
            if p and s["nEvents"] == p["nEvents"]:
                silent += 1
                silent_end += s is ln["steps"][-1] and ln["ending"] == "settled"
    print(pid, f"{len(ev)} events, most steps {most}, {time.time() - t0:.0f} s", flush=True)
print(f"{growths} growths, {steps} steps, {silent} added no event ({silent_end} of them the settling step), {bad} problems")
sys.exit(bad > 0)
