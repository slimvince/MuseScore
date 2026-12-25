"""act7_make.py - the timing sample and act 7's requests (brief M, item 6): 7 scores drawn with the seed (2 chorales, 3 DCML movements,
2 large scores), the first 5 of each score's drawn clicks. usage: act7_make.py
-> M/act7/sample.json and M/act7/jobs.json: per repetition, per score: 6 growth runs (A, B x 1 bar, 2 bars, 1 sounding-set change;
E1, 32; fresh analyses, no reuse), one whole-score decode by the command of the brief's item 3, and one run that only loads the score
and reads its facts (mode "measures", no decode), so that the load can be taken off the whole-score run's wall time."""
import json, random
from common import CLICKS, M, SEED, load, populations, write
from make_jobs import clicks
import interface as itf

C, P = clicks(), {(q, p["id"]): p for q in CLICKS for p in populations()[q]}
rng = random.Random(f"{SEED}:timing")
pick = [(q, i) for q, n in (("i", 2), ("ii", 3), ("iii", 2)) for i in rng.sample([x for x in sorted(C[q]) if len(C[q][x]) >= 5], n)]
A = M / "act7"
jobs, info = [], []
write(A / "requests/measures.json", json.dumps({"mode": "measures"}))
for q, i in pick:
    c = C[q][i][:5]
    info.append(dict(pop=q, id=i, score=P[(q, i)]["score"], events=len(load(M / f"facts/{q}.pkl")[i]["events"]), clicks=c))
    for t in "AB":
        for u in itf.UNITS:
            write(A / f"requests/{i}__{t}_{u}.json", json.dumps(itf.request([(x["start"], x["end"]) for x in c], [(t, u, "E1", 32)], False)))
for rep in (1, 2, 3):
    for q, i in pick:
        s = P[(q, i)]["score"]
        for t in "AB":
            for u in itf.UNITS:
                jobs.append(dict(rep=rep, id=i, kind=f"{t}_{u}", score=s, args=["--span-study", str(A / f"requests/{i}__{t}_{u}.json")], out=f"r{rep}/{i}__{t}_{u}.jsonl"))
        jobs.append(dict(rep=rep, id=i, kind="whole", score=s, args=["--preset", "Baroque", "--joint-inference", "C:/s/MS/tools/joint_estimator"], out=f"r{rep}/{i}__whole.ours.json"))
        jobs.append(dict(rep=rep, id=i, kind="load", score=s, args=["--span-study", str(A / "requests/measures.json")], out=f"r{rep}/{i}__load.jsonl"))
write(A / "sample.json", json.dumps(info, indent=1))
write(A / "jobs.json", json.dumps(jobs, indent=0))
print(len(jobs), "runs;", [(x["pop"], x["id"], x["events"]) for x in info])
