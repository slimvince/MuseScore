"""facts_run.py - each piece's written notes and events, by the facts mode (no decode), one process at a time under the quota.
usage: facts_run.py <exe>
Writes M/facts/<pop>.pkl: {id: dict(header, measures, events, notes, wall)}; the raw output is deleted after reading. Resumes.
notes: (onset, dur, midi, part, tied); the tool lists every note except bar 0's (Piece::prepare)."""
import json, subprocess, sys, time
from common import M, env, jl, load, populations, quota, save

exe = sys.argv[1]
d = M / "facts"
d.mkdir(exist_ok=True)
req = d / "facts.request.json"
req.write_text(json.dumps({"mode": "facts", "selections": []}), encoding="utf-8")
P = populations()
for pop in ("i", "ii", "iii"):
    f = d / f"{pop}.pkl"
    R = load(f) if f.exists() else {}
    for n, p in enumerate(P[pop]):
        if p["id"] in R:
            continue
        while quota() < 1:
            time.sleep(15)
        raw = d / "raw.jsonl"
        raw.unlink(missing_ok=True)
        t = time.time()
        r = subprocess.run([exe, p["score"], str(raw), "--span-study", str(req)], env=env(), stdout=subprocess.DEVNULL,
                           stderr=subprocess.PIPE)
        w = time.time() - t
        if r.returncode != 0 or not raw.exists():
            R[p["id"]] = dict(error=f"exit {r.returncode}: {r.stderr.decode('utf-8', 'replace')[-300:]}", wall=w)
            print(pop, p["id"], R[p["id"]]["error"], flush=True)
        else:
            L = {x["type"]: x for x in jl(raw)}
            E = L["facts"]["events"]
            R[p["id"]] = dict(header=L["header"], measures=L["measures"], events=[tuple(e[:4]) for e in E],
                              notes=[(o, du, mi, pa, ti) for e in E for o, du, _, mi, _, pa, _, _, _, _, ti, _ in e[13]], wall=w)
        if n % 25 == 24:
            save(R, f)
            print(time.strftime("%H:%M:%S"), pop, len(R), flush=True)
    save(R, f)
    print(time.strftime("%H:%M:%S"), pop, "done", len(R), "errors", sum("error" in x for x in R.values()),
          "wall s", round(sum(x["wall"] for x in R.values())), flush=True)
(d / "raw.jsonl").unlink(missing_ok=True)
