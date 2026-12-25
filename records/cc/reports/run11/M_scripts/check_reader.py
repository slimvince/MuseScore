"""check_reader.py - read_score.py against the facts mode's notes (every note but bar 0's), piece by piece.
usage: check_reader.py <out.json>   (reads M/facts/*.pkl; pieces not read yet are skipped)
Equal = the same onsets, durations and pitch classes: under an octave line the tool gives the sounding octave, the reader the
written one; how many notes differ in the octave only is counted.
Writes {pop: {id: dict(equal, bar0, ...)}} and M/facts/reader_<pop>.pkl with the reader's notes and bars."""
import json, sys
from collections import Counter
from multiprocessing import Pool
from common import M, load, populations, save, write
from read_score import read


def one(job):
    pid, score, f = job
    try:
        r = read(score)
    except Exception as e:
        return pid, dict(equal=False, error=f"{type(e).__name__}: {e}"), None
    has0 = r["bars"][0][1] < r["bars"][0][2]
    a = r["bars"][0][1] if has0 else 0
    mine = Counter((o, d, k) for o, d, k, *_ in r["notes"] if o >= a and d > 0)
    tool = Counter((o, d, k) for o, d, k, *_ in f["notes"])
    full = sum((mine - tool).values())
    pc = lambda c: Counter(x for (o, d, k), n in c.items() for x in [(o, d, k % 12)] * n)
    only_mine, only_tool = pc(mine) - pc(tool), pc(tool) - pc(mine)
    ev = [e for e in f["events"] if e[3] == 0]
    b0 = sorted({(o, d) for o, d, *_ in r["notes"] if o < a})
    # bar 0's events are cut at bar 0's note onsets and ends: every one must be an event bound there
    evb = {e[1] for e in ev} | {e[2] for e in ev}
    return pid, dict(equal=not only_mine and not only_tool, notes=sum(tool.values()), only_reader=sum(only_mine.values()), octave_only=full - sum(only_mine.values()),
                     only_tool=sum(only_tool.values()), examples=[list(only_mine)[:3], list(only_tool)[:3]], bar0=has0, bar0_events=len(ev),
                     bar0_bounds_ok=(not has0 and not ev) or {x for o, d in b0 for x in (o, o + d)} == evb), r


if __name__ == "__main__":
    out = {}
    for pop, L in populations().items():
        if pop not in ("i", "ii", "iii") or not (M / f"facts/{pop}.pkl").exists():
            continue
        X = load(M / f"facts/{pop}.pkl")
        J = [(p["id"], p["score"], X[p["id"]]) for p in L if p["id"] in X and "error" not in X[p["id"]]]
        with Pool(2) as P:
            R = P.map(one, J, chunksize=4)
        out[pop] = {a: b for a, b, _ in R}
        save({a: c for a, _, c in R}, M / f"facts/reader_{pop}.pkl")
        v = out[pop].values()
        print(pop, len(R), "equal", sum(x["equal"] for x in v), "errors", Counter(x["error"][:60] for x in v if "error" in x),
              "with octave differences", sum(x.get("octave_only", 0) > 0 for x in v), "with bar 0", sum(x.get("bar0", False) for x in v), "bar-0 bounds not ok", [a for a, x in out[pop].items() if not x.get("bar0_bounds_ok")][:20])
        for a, x in [(a, x) for a, x in out[pop].items() if not x["equal"]][:15]:
            print("   ", a, {k: x[k] for k in x if k in ("error", "notes", "only_reader", "only_tool", "examples")})
    write(sys.argv[1], json.dumps(out, indent=1))
