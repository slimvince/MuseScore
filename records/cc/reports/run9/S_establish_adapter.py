"""Establishment (d) of the DCML grader's adapter (run 9, act 6 item 2).

On 10 population-(ii) pieces drawn with seed 20261223 (from the pieces whose study output carries a complete,
non-empty whole-score reference), the adapter's tallies over a measure partition covering the whole grid's span
of each piece, summed, must equal the same mapping applied to dcml_joint_grade.py's whole-piece grid, both over
the study's own whole-score reference reading (the "reference" line's oursDocument).

The measure partition: the distinct start ticks of the piece's measure rows (the study's measures mode:
[measure, first, last+1, start, end]), sorted; ranges [t_k, t_{k+1}), the first opened to -inf and the last to
+inf, so the partition covers the whole grid's span whatever it is (the annotation can run past our last tick).

usage: establish_adapter.py --populations FILE --runs DIR --measures DIR --out FILE.json
exit 0 iff every drawn piece's six tallies are equal.
"""
import argparse
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dcml_grader_adapter as ad   # noqa: E402

SEED = 20261223
BIG = 10 ** 12


def read_jsonl(p):
    return [json.loads(x) for x in Path(p).read_text(encoding="utf-8").splitlines() if x.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--populations", required=True)
    ap.add_argument("--runs", required=True)
    ap.add_argument("--measures", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    pops = json.loads(Path(a.populations).read_text(encoding="utf-8"))
    eligible = []
    for p in pops["ii"]:
        path = Path(a.runs) / "ii" / f"{p['id']}.jsonl"
        if not path.exists():
            continue
        ref = next((x for x in read_jsonl(path) if x.get("type") == "reference"), None)
        if ref and ref.get("complete") and ref["oursDocument"]["regions"]:
            eligible.append(p)
    eligible.sort(key=lambda p: p["id"])
    drawn = sorted(random.Random(SEED).sample(eligible, min(10, len(eligible))), key=lambda p: p["id"])
    out = {"seed": SEED, "eligible": len(eligible), "pieces": []}
    ok = True
    for p in drawn:
        ref = next(x for x in read_jsonl(Path(a.runs) / "ii" / f"{p['id']}.jsonl") if x.get("type") == "reference")
        regions = ref["oursDocument"]["regions"]
        meas = next(x for x in read_jsonl(Path(a.measures) / "ii" / f"{p['id']}.jsonl") if x.get("type") == "measures")
        starts = sorted({r[3] for r in meas["rows"]})
        bounds = [-BIG] + starts[1:] + [BIG]
        summed = {}
        for lo, hi in zip(bounds, bounds[1:]):
            for k, v in ad.grade(p, regions, lo, hi).items():
                summed[k] = summed.get(k, 0) + v
        whole = ad.grade_whole(p, regions)
        eq = summed == whole
        ok &= eq
        out["pieces"].append({"id": p["id"], "ranges": len(bounds) - 1, "summed": summed, "whole": whole,
                              "equal": eq})
        print(f"{p['id']}: {len(bounds) - 1} ranges; equal {eq}")
    out["all_equal"] = ok
    Path(a.out).write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("ALL EQUAL" if ok else "NOT EQUAL", f"({len(drawn)} pieces of {len(eligible)} eligible)")
    sys.exit(0 if ok and drawn else 1)


if __name__ == "__main__":
    main()
