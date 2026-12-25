"""check_graders.py - M's grading of READINGS (the product mode writes no document) against run 10's stored grades of the DOCUMENTS,
on run 9's stored outputs. usage: check_graders.py <run 9 study/study> <run 10 S/data> <out.txt> [g1]
With "g1" (the grader holds G-1): (ii) against run 10's grades made with G-1; in (i), which run 10 graded without it, only
numeral columns may differ, and how many do is printed.
1. every non-empty step's and every whole-score reading's grade, made from the reading = run 10's stored grade from the document;
2. the whole-score reading cut from the document's regions = the tool's own reading of the selection (tonic, mode, root, quality, numeral);
3. every quality name of a reading has one name in the document (QUALITY; the document's are the triads')."""
import json, sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path
from common import jl, load, populations, write
from grading import QUALITY, Grader, reading, reading_of_regions

RUNS, DATA = Path(sys.argv[1]), Path(sys.argv[2])


def one(job):
    pop, p = job
    G, out, bad_ref, q, n_ref = Grader(pop, p), {}, [], Counter(), 0
    span = {}
    for x in jl(RUNS / pop / f"{p['id']}.jsonl"):
        if x["type"] == "selection" and "error" not in x:
            a, b = span[x["index"]] = (x["selStartTick"], x["selEndTick"])
            for t in x["steps"]:
                if not t["empty"]:
                    rd = reading(t["reading"])
                    out[(p["id"], x["index"], x["step"], t["k"])] = G.reading(rd, a, b)
                    for s, r in zip(rd, t["oursDocument"]["regions"]):
                        q[(s[6], r["quality"])] += 1
        elif x["type"] == "reference":
            for s in x["selections"]:
                if s["index"] in span:
                    a, b = span[s["index"]]
                    rd = reading(s["reading"])
                    out[(p["id"], s["index"], "ref")] = G.reading(rd, a, b)
                    mine = reading_of_regions(x["oursDocument"]["regions"], a, b)
                    n_ref += 1
                    f = lambda r, m: [(c[0], c[1], c[2], c[3], c[5], m.get(c[6], c[6]), c[7], c[8]) for c in r]
                    if f(rd, QUALITY) != f(mine, {}):
                        bad_ref.append((p["id"], s["index"], f(rd, QUALITY), f(mine, {})))
    return out, bad_ref, q, n_ref


if __name__ == "__main__":
    P, lines, ok = populations(), [], True
    for pop in ("i", "ii"):
        g1 = sys.argv[4:] == ["g1"]
        want = load(DATA / ("grades_ii_heldG1.pkl" if g1 and pop == "ii" else f"grades_{pop}_landing.pkl"))
        J = [(pop, p) for p in P[pop] if (RUNS / pop / f"{p['id']}.jsonl").exists()]
        got, bad, q, n = {}, [], Counter(), 0
        with Pool(3) as pool:
            for o, b, c, k in pool.imap_unordered(one, J, chunksize=4):
                got.update(o); bad += b; q += c; n += k
        diff = [k for k in want if tuple(want[k]) != got.get(k)]
        extra = [k for k in got if k not in want]
        if g1 and pop == "i":
            moved = [k for k in diff if tuple(want[k])[:2] == got[k][:2] and tuple(want[k])[4:] == got[k][4:]]
            lines.append(f"(i) with G-1: {len(moved)} grades differ in the numeral columns only: {[(k, want[k][2:4], got[k][2:4]) for k in moved[:4]]}")
            diff = [k for k in diff if k not in set(moved)]
        pairs = {}
        for (a, b) in q:
            pairs.setdefault(a, set()).add(b)
        one_one = all(len(v) == 1 for v in pairs.values()) and all(QUALITY.get(a) in v for a, v in pairs.items())
        ok &= not diff and not extra and not bad and one_one
        lines += [f"({pop}) {len(J)} pieces; grades compared {len(want)}, differ {len(diff)}, only here {len(extra)}; whole-score readings "
                  f"compared {n}, differ {len(bad)}; qualities {({a: sorted(v) for a, v in pairs.items()})} as mapped: {one_one}"]
        lines += [f"    grade {k}: run 10 {want[k]} here {got.get(k)}" for k in diff[:8]] + [f"    reading {b}" for b in bad[:4]]
    lines.append(f"OVERALL: {'PASS' if ok else 'FAIL'}")
    write(sys.argv[3], "\n".join(lines) + "\n")
    print("\n".join(lines))
