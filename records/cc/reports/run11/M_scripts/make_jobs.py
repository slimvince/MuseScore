"""make_jobs.py - the queue's requests and job lists (brief M, items 2 and 3).
usage: make_jobs.py grow            -> M/jobs/grow.json   rounds of 2 clicks per piece: 1 to 5 (all populations), 6 to 10 ((ii))
       make_jobs.py refs [DIR ...]  -> M/jobs/refs.json   whole-score decodes; a piece whose .ours.json lies in a DIR is not decoded again
       make_jobs.py ext             -> M/jobs/ext.json    sounding-set growths the limit 8 touched, run with the limits 16 and 32
A DIR that marks finished files (NAME.ok) is read by its marks. "empty=LOG" (a reading check's log.tsv): pieces it logs with exit code 3
after the change are known to be empty and are not decoded again
One growth per click and step size (B, E1, 32 bars; the sounding-set step first with 8 bars) holds every combination's steps, but for limits
of the sounding-set step past a side the limit held (evaluate.py)."""
import json, sys
from pathlib import Path
from common import CLICKS, M, ROUND, ROUNDS, jl, load, populations, write
import interface as itf
from evaluate import needs_own
from grading import reading

GROW = [("B", "bar1", "E1", 32), ("B", "bar2", "E1", 32), ("B", "snd1", "E1", 8)]
EXT = [("B", "snd1", "E1", 16), ("B", "snd1", "E1", 32)]
CAP = 3600


def clicks():
    return json.loads((M / "M_clicks.json").read_text(encoding="utf-8"))["clicks"]


def weight(p, pop):   # longer first inside a stage, so that no long job is left for the end
    f = facts(pop)[p["id"]]
    ev = f["events"]
    bars = max(1, len(f["measures"]["rows"]))
    return len(ev) / bars          # events per bar: what a growth step costs


CACHE = {}


def facts(pop):
    if pop not in CACHE:
        CACHE[pop] = load(M / f"facts/{pop}.pkl")
    return CACHE[pop]


def grow():
    C, P, jobs = clicks(), populations(), []
    for r in range(ROUNDS):
        stage = []
        for pop in ("iii", "ii", "i"):
            for p in P[pop]:
                c = C[pop].get(p["id"], [])[r * ROUND:(r + 1) * ROUND]
                if not c:
                    continue
                req = M / f"requests/r{r + 1}/{pop}/{p['id']}.json"
                write(req, json.dumps(itf.request([(x["start"], x["end"]) for x in c], GROW, True, CAP)))
                stage.append((pop != "iii", -weight(p, pop), dict(kind="grow", pop=pop, id=p["id"], round=r + 1, clicks=[x["index"] for x in c],
                              settings=GROW, score=p["score"], request=str(req), out=str(M / f"runs/r{r + 1}/{pop}/{p['id']}.jsonl"))))
        jobs.append([j for _, _, j in sorted(stage, key=lambda x: x[:2])])
    write(M / "jobs/grow.json", json.dumps(jobs))
    print("rounds", [len(x) for x in jobs])


def refs(dirs):
    jobs, have = [], {}
    logs = [Path(d[6:]) for d in dirs if d.startswith("empty=")]
    dirs = [d for d in dirs if not d.startswith("empty=")]
    marked = {d for d in dirs if any(Path(d).glob("*.ok"))}
    L = [l.split("\t") for f in logs for l in f.read_text(encoding="utf-8").splitlines()]
    empty = sorted(f"{l[0]}/{l[1]}" for l in L if l[2] == "after" and l[3] == "3")
    for pop in ("iii", "ii", "i"):
        for p in populations()[pop]:
            f = next((Path(d) / n for d in dirs for n in (f"{pop}/{p['id']}.ours.json", f"{p['id']}.ours.json") if (Path(d) / n).exists() and (d not in marked or (Path(d) / (n + ".ok")).exists())), None)
            if f:
                have[f"{pop}/{p['id']}"] = str(f)
            elif f"{pop}/{p['id']}" not in empty:
                jobs.append(dict(kind="ref", pop=pop, id=p["id"], score=p["score"], out=str(M / f"refs/{pop}/{p['id']}.ours.json")))
    jobs.sort(key=lambda j: (j["pop"] != "iii", -len(facts(j["pop"])[j["id"]]["events"])))
    write(M / "jobs/refs.json", json.dumps([jobs]))
    write(M / "jobs/refs_have.json", json.dumps(have, indent=0))
    write(M / "jobs/refs_empty.json", json.dumps(empty, indent=0))
    print("to decode", len(jobs), "reused", {q: sum(k.startswith(q + "/") for k in have) for q in CLICKS}, "known empty", len(empty))


def ext():
    P, jobs = {(q, p["id"]): p for q in CLICKS for p in populations()[q]}, []
    C = clicks()
    for stage in json.loads((M / "jobs/grow.json").read_text(encoding="utf-8")):
        out = []
        for j in stage:
            if not Path(j["out"]).exists():
                continue
            g = itf.growths(jl(j["out"]), [tuple(s) for s in j["settings"]])
            for x in g:
                for s in x.get("steps", []):
                    s["reading"] = reading(s["reading"])
            cut = [j["clicks"][x["index"]] for x in g if x["unit"] == "snd1" and "steps" in x and needs_own(x)]
            if cut:
                c = C[j["pop"]][j["id"]]
                req = M / f"requests/ext/r{j['round']}/{j['pop']}/{j['id']}.json"
                write(req, json.dumps(itf.request([(c[i]["start"], c[i]["end"]) for i in cut], EXT, True, CAP)))
                out.append(dict(kind="ext", pop=j["pop"], id=j["id"], round=j["round"], clicks=cut, settings=EXT, score=P[(j["pop"], j["id"])]["score"],
                                request=str(req), out=str(M / f"runs/ext/r{j['round']}/{j['pop']}/{j['id']}.jsonl")))
        jobs.append(out)
    write(M / "jobs/ext.json", json.dumps(jobs))
    print("growths to extend", [sum(len(j["clicks"]) for j in s) for s in jobs], "jobs", [len(s) for s in jobs])


if __name__ == "__main__":
    {"grow": grow, "refs": lambda: refs(sys.argv[2:]), "ext": ext}[sys.argv[1]]()
