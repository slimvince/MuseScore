"""extract.py - the stored growths and the whole-score readings of the clicks, compact, with their grades.
usage: extract.py [--runs DIR] [--procs 3]      -> M/data/<pop>.pkl, M/est/extract_check.txt
Per click: dict(pop, piece, click, round, a, b, barLen, runs={unit: run}, ref=reading or None (no decode), refEmpty,
g={(run, k): grade}, gref=grade); a run is named by its step, with "@16" or "@32" for a sounding-set run of that limit.
refEmpty: the whole score's analysis is empty (exit code 3), so the piece has no reference. Every run is also replayed under its own settings and compared with the tool's own ending."""
import argparse, json
from collections import Counter
from multiprocessing import Pool
from pathlib import Path
import interface as itf
from common import CLICKS, M, jl, populations, save, write
from evaluate import evaluate, free
from grading import Grader, reading, reading_of_regions

ap = argparse.ArgumentParser()
ap.add_argument("--procs", type=int, default=3)
a = ap.parse_args()


def one(job):
    pop, p, clicks, files, ref = job
    out, notes = {}, Counter()
    for c in clicks:
        out[c["index"]] = dict(pop=pop, piece=p["id"], click=c["index"], a=c["start"], b=c["end"], barLen=c["barLen"], measure=c["measure"],
                               onBeat=c["start"] == c["barStart"], runs={}, ref=None, refEmpty=None, g={}, gref=None)
    for f, j in files:
        for i in j["clicks"]:                 # a click the score cap left unreached stays in the tables as "not run"
            out[i].setdefault("round", j["round"])
        first = {}                 # with reused analyses a span's time is its first analysis's
        for g in itf.growths(jl(f), [tuple(s) for s in j["settings"]]):
            c = out[j["clicks"][g["index"]]]
            if g["error"]:
                notes["error: " + g["error"]] += 1
                continue
            if g["ending"] == "no_events":
                notes["no events"] += 1
            if g["steps"] and (g["a"], g["b"]) != (c["a"], c["b"]):
                notes["the tool cut the click's range to its events"] += 1
            for s in g["steps"]:
                s["ms"] = first.setdefault((s["s"], s["e"], s["rs"], s["re"]), s["ms"])
                s["reading"] = reading(s["reading"])
            run = dict(unit=g["unit"], limit=g["limit"], ending=g["ending"], steps=g["steps"])
            if g["steps"]:
                e = evaluate(run, g["test"], g["rule"], g["limit"])
                if g["ending"] == "capped":
                    ok = e["outcome"] == "undeterminable"
                else:
                    ok = (e["outcome"], e["ans"], e["k"]) == (g["ending"], g["answerStep"], g["lastStep"]) and (
                        e["ans"] is None or reading(g["answer"]) == g["steps"][e["ans"]]["reading"])
                notes["replay equal" if ok else f"REPLAY DIFFERS: {pop} {p['id']} click {c['click']} {g['unit']}: {e} / {g['ending']} {g['answerStep']} {g['lastStep']}"] += 1
            c["runs"][g["unit"] if j["kind"] == "grow" else f"{g['unit']}@{g['limit']}"] = run
    for c in out.values():
        r = c["runs"].get("snd1")
        for x in (c["runs"].get("snd1@16"), c["runs"].get("snd1@32")):
            if r and x:
                n = min(free(r), len(x["steps"]))
                same = [(s["s"], s["e"], s["reading"]) for s in r["steps"][:n]] == [(s["s"], s["e"], s["reading"]) for s in x["steps"][:n]]
                notes["other limit's run equal before a side was held" if same else f"LIMITS DIFFER EARLY: {pop} {p['id']} {c['click']}"] += 1
    G = Grader(pop, p) if pop != "iii" else None
    regs = [] if ref == "EMPTY" else json.loads(Path(ref).read_text(encoding="utf-8"))["regions"] if ref else None
    for c in out.values():
        if G:
            seen = {}
            for u, r in c["runs"].items():
                for s in r["steps"]:
                    if not s["empty"]:
                        if s["reading"] not in seen:
                            seen[s["reading"]] = G.reading(s["reading"], c["a"], c["b"])
                        c["g"][(u, s["k"])] = seen[s["reading"]]
        if regs is not None:
            c["ref"] = reading_of_regions(regs, c["a"], c["b"])
            c["refEmpty"] = not regs
            if G:
                c["gref"] = G.regions(regs, c["a"], c["b"]) if regs else (0,) * 6
    return [c for c in out.values() if "round" in c], notes


if __name__ == "__main__":
    C = json.loads((M / "M_clicks.json").read_text(encoding="utf-8"))["clicks"]
    J = [j for s in json.loads((M / "jobs/grow.json").read_text(encoding="utf-8")) for j in s]
    if (M / "jobs/ext.json").exists():
        J += [j for s in json.loads((M / "jobs/ext.json").read_text(encoding="utf-8")) for j in s]
    empty = set(json.loads((M / "jobs/refs_empty.json").read_text(encoding="utf-8"))) if (M / "jobs/refs_empty.json").exists() else set()
    have = json.loads((M / "jobs/refs_have.json").read_text(encoding="utf-8")) if (M / "jobs/refs_have.json").exists() else {}
    lines = []
    for pop in CLICKS:
        jobs = []
        for p in populations()[pop]:
            f = [(j["out"], j) for j in J if j["pop"] == pop and j["id"] == p["id"] and Path(j["out"]).exists()]
            r = have.get(f"{pop}/{p['id']}") or str(M / f"refs/{pop}/{p['id']}.ours.json")
            if f:
                jobs.append((pop, p, C[pop][p["id"]], f, "EMPTY" if f"{pop}/{p['id']}" in empty else r if Path(r).exists() else None))
        rows, notes = [], Counter()
        with Pool(a.procs) as P:
            for x, n in P.imap(one, jobs, chunksize=2):
                rows += x; notes += n
        save(rows, M / f"data/{pop}.pkl")
        n = lambda f: sum(bool(f(c)) for c in rows)
        lines.append(f"({pop}) pieces {len(jobs)}, clicks {len(rows)}; whole-score reading at {n(lambda c: c['ref'])}, none because the whole score's "
                     f"analysis is empty {n(lambda c: c['refEmpty'])}, nothing at the click {n(lambda c: c['ref'] is not None and not c['ref'] and not c['refEmpty'])}, "
                     f"not decoded {n(lambda c: c['ref'] is None)}")
        lines += [f"    {v} x {k}" for k, v in sorted(notes.items(), key=lambda t: -t[1])]
    write(M / "est/extract_check.txt", "\n".join(lines) + "\n")
    print("\n".join(x[:300] for x in lines))
