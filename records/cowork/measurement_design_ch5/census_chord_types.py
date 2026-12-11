"""Census of the chord_type values of the label rows in the held DCML harmony files (measurement design, chapter 5,
part 1; 2026-12-11).

Read-only. For every corpus folder under tools/dcml/ with a harmonies/ folder, reads every harmonies/*.tsv and counts
the label rows (a non-empty "label" column) by the value of their "chord_type" column (empty written as "(none)").
These are rows, not durations. Output: TSV, one line per corpus and one line "ALL", the header first; the value
columns are the union of the values seen, in descending order of their total.

Usage: python -I census_chord_types.py <repository root>
"""
import csv
import os
import sys
from collections import Counter, OrderedDict

csv.field_size_limit(10**9)


def main():
    base = os.path.join(sys.argv[1], "tools", "dcml")
    per = OrderedDict()
    total = Counter()
    for d in sorted(os.listdir(base)):
        h = os.path.join(base, d, "harmonies")
        if not os.path.isdir(h):
            continue
        c = Counter()
        for f in sorted(os.listdir(h)):
            if not f.endswith(".tsv"):
                continue
            with open(os.path.join(h, f), encoding="utf-8", newline="") as fh:
                for r in csv.DictReader(fh, delimiter="\t"):
                    if (r.get("label") or "").strip():
                        c[(r.get("chord_type") or "").strip() or "(none)"] += 1
        per[d] = c
        total.update(c)
    keys = [k for k, _ in total.most_common()]
    print("\t".join(["corpus"] + keys))
    for d, c in per.items():
        print("\t".join([d] + [str(c[k]) for k in keys]))
    print("\t".join(["ALL"] + [str(total[k]) for k in keys]))


if __name__ == "__main__":
    main()
