#!/usr/bin/env python3
"""p4_merge_bundle47.py: merge the counts of the P4 run over the audit's portions 4 to 7 (written 2026-12-20).

Inputs: the in-app test's shards (<shards>/fires_<k>.csv `address,population,evaluated,true_count,false_count` and
<shards>/scores_<k>.csv `population,score,events,run,note`, k = 0 to K-1, every one present); the drivers' scratch
folder (<drivers>/driver_runs.csv; each driver's <driver>/py.csv from p4_pybranch.py and <driver>/fires/ba_*.csv
`address,true_count,false_count` from batch_analyze). The rows and populations are p4_rows_bundle47.py's, read from
the repository at --commit.

Output, in --out: fires.csv `address,population,evaluated,true_count,false_count,mixed`, one line per row and
population, in the rows' order, A then B then D; for a Python row true_count and false_count are p4_pybranch.py's
left and right and mixed its mixed (any driver), for a C++ row mixed is 1 when both counts are above 0; and
scores.csv, the shards' lines in order of population and score. A missing shard or driver file, an address that is
not a row, or a population a row does not take is an error (exit 2); a shard line repeated is an error.

Run:  python -I p4_merge_bundle47.py --repo . --commit HEAD --shards <dir> --k K --drivers <dir> --out <dir>
"""
import argparse
import csv
import glob
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p4_rows_bundle47 import POPS, p4_rows  # noqa: E402


def rd(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser()
    for x in ("--repo", "--commit", "--shards", "--drivers", "--out"):
        ap.add_argument(x, required=True)
    ap.add_argument("--k", type=int, required=True)
    a = ap.parse_args()
    rows = p4_rows(a.repo, a.commit)
    cnt = {}
    for ad, (g, *_r) in rows.items():
        for p in POPS[g]:
            cnt[(ad, p)] = [0, 0, 0]
    scores = []
    try:
        for k in range(a.k):
            seen = set()
            for r in rd(os.path.join(a.shards, "fires_%d.csv" % k)):
                key = (r["address"], r["population"])
                if key not in cnt or r["population"] not in ("A", "B"):
                    raise ValueError("shard %d: %s %s is not a row and population of the test" % (k, *key))
                if key in seen:
                    raise ValueError("shard %d: %s %s twice" % (k, *key))
                seen.add(key)
                t, fl = int(r["true_count"]), int(r["false_count"])
                if int(r["evaluated"]) != t + fl:
                    raise ValueError("shard %d: %s %s evaluated is not true plus false" % (k, *key))
                cnt[key][0] += t
                cnt[key][1] += fl
            scores += rd(os.path.join(a.shards, "scores_%d.csv" % k))
        runs = rd(os.path.join(a.drivers, "driver_runs.csv"))
        for d in runs:
            base = os.path.join(a.drivers, d["driver"])
            py = os.path.join(base, "py.csv")
            if os.path.exists(py):
                for r in rd(py):
                    key = (r["address"], "D")
                    if key not in cnt or rows[r["address"]][0] != "py":
                        raise ValueError("driver %s: %s is not a Python row" % (d["driver"], r["address"]))
                    cnt[key][0] += int(r["left"])
                    cnt[key][1] += int(r["right"])
                    cnt[key][2] = max(cnt[key][2], int(r["mixed"]))
            for f in sorted(glob.glob(os.path.join(base, "fires", "ba_*.csv"))):
                for r in rd(f):
                    key = (r["address"], "D")
                    if key not in cnt or rows[r["address"]][0] == "py":
                        raise ValueError("%s: %s is not a C++ row" % (f, r["address"]))
                    cnt[key][0] += int(r["true_count"])
                    cnt[key][1] += int(r["false_count"])
    except (OSError, KeyError, ValueError) as e:
        print("p4_merge_bundle47: %s" % e, file=sys.stderr)
        return 2
    os.makedirs(a.out, exist_ok=True)
    order = {"A": 0, "B": 1, "D": 2}
    with open(os.path.join(a.out, "fires.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["address", "population", "evaluated", "true_count", "false_count", "mixed"])
        for p in ("A", "B", "D"):
            for ad, (g, *_r) in rows.items():
                if p in POPS[g]:
                    t, fl, m = cnt[(ad, p)]
                    if g != "py":
                        m = 1 if t and fl else 0
                    w.writerow([ad, p, t + fl, t, fl, m])
    scores.sort(key=lambda r: (order.get(r["population"], 9), r["score"]))
    with open(os.path.join(a.out, "scores.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["population", "score", "events", "run", "note"])
        for r in scores:
            w.writerow([r["population"], r["score"], r["events"], r["run"], r["note"]])
    print("p4 merge: rows %d, lines %d, scores %d, drivers %d" % (len(rows), len(cnt), len(scores), len(runs)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
