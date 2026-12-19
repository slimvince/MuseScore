#!/usr/bin/env python3
"""Merge the shards of P4's sweep over the audit's third portion (L3) into fires.csv and scores.csv.

Written 2026-12-19 by the Cowork side for records/cc/instructions/cc_instruction_audit_p4_portion3_2026_12_19.md
(act 4). The sweep runs as K processes at once, shard k of K taking the scores whose index in its population's list
(0-based, in the list's order) is k modulo K; each writes fires_<k>.csv (address,population,evaluated,true_count,
false_count, one line per branch row per population, zeros included) and scores_<k>.csv (population,score,events,run,
note) into one scratch folder. This script checks that the K shards are all there, each covers the same rows, and no
score appears in two shards; then it sums the counts row by row and concatenates the score lines, ordered by
population and score, and writes fires.csv and scores.csv into the output folder. It judges nothing.

Run:
    python3 -I p4_merge_portion3.py --shards <scratch folder> --k <K> --out <output folder>

EXIT STATUS: 0 when both tables are written; 2 on a usage error, a missing or unreadable shard, a shard whose rows
differ from shard 0's, a score in two shards, or a count that is not a whole number (nothing is written then).
"""
import argparse
import csv
import os
import sys

FH = ["address", "population", "evaluated", "true_count", "false_count"]
SH = ["population", "score", "events", "run", "note"]


def fail(msg):
    sys.stderr.write(msg + "\n")
    sys.exit(2)


def read(path, header):
    try:
        with open(path, encoding="utf-8", newline="") as f:
            rows = list(csv.reader(f))
    except (OSError, UnicodeDecodeError) as e:
        fail(f"cannot read {path}: {e}")
    if not rows or rows[0] != header:
        fail(f"{path}: header is not {','.join(header)}")
    return rows[1:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shards", required=True)
    ap.add_argument("--k", required=True, type=int)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.k < 1:
        fail("--k is at least 1")
    total, keys, scores, seen = {}, None, [], set()
    for k in range(a.k):
        rows = read(os.path.join(a.shards, f"fires_{k}.csv"), FH)
        these = [(r[0], r[1]) for r in rows]
        if len(set(these)) != len(these):
            fail(f"fires_{k}.csv repeats a row")
        if keys is None:
            keys = these
        elif set(these) != set(keys):
            fail(f"fires_{k}.csv covers other rows than fires_0.csv")
        for r in rows:
            if len(r) != 5 or not all(x.isdigit() for x in r[2:]):
                fail(f"fires_{k}.csv: a line is not address,population and three whole numbers: {r}")
            t = total.setdefault((r[0], r[1]), [0, 0, 0])
            for j in range(3):
                t[j] += int(r[2 + j])
        for r in read(os.path.join(a.shards, f"scores_{k}.csv"), SH):
            if len(r) != 5:
                fail(f"scores_{k}.csv: a line has {len(r)} fields")
            if (r[0], r[1]) in seen:
                fail(f"score {r[0]} {r[1]} is in two shards")
            seen.add((r[0], r[1]))
            scores.append(r)
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "fires.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(FH)
        for key in keys:
            w.writerow([key[0], key[1], *total[key]])
    with open(os.path.join(a.out, "scores.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(SH)
        for r in sorted(scores, key=lambda r: (r[0], r[1])):
            w.writerow(r)
    print(f"merged {a.k} shards: {len(keys)} count lines, {len(scores)} scores")


if __name__ == "__main__":
    main()
