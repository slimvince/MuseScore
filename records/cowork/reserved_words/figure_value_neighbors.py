#!/usr/bin/env python3
"""Which rows the *figure* edit list edits stand within three lines of a *value* or *values* already in the text.

A finding tool for the open question of the edit list's §3 (records/cowork/edit_lists/
edit_list_reserved_word_figure_2026_12_14.md): where the passage already uses *value* in another sense (a fitted
value, a label's reading at a moment, a mass), the ruled replacement can collide with it. This script only lists
the candidates; which of them collide is a judgment made at the text.

The rows edited are the inventory's "number" rows, less FRAMEWORK.md's from its "# APPENDIX B" heading on, plus its
"verb" row (the ruling of 2026-12-14, 22:39; the edit list's §1 items 1 and 2).
Run: python3 -I figure_value_neighbors.py <sorted tsv> <base folder holding the files at the inventory's commit>
Prints one line per candidate: id, file, line, the number of *value(s)* within lines n-3 to n+3, then those lines'
*value(s)* with 40 characters each side.
"""
import re
import sys

V = re.compile(r"\bvalues?\b")


def main():
    tsv, base = sys.argv[1:3]
    rows = [l.split("\t", 9) for l in open(tsv, encoding="utf-8").read().rstrip("\n").split("\n")[2:]]
    cache = {}
    count = 0
    for r in rows:
        if r[6] not in ("number", "verb"):
            continue
        f, n = r[2], int(r[3])
        if f not in cache:
            cache[f] = open(base + "/" + f, encoding="utf-8", newline="").read().replace("\r\n", "\n").split("\n")
        L = cache[f]
        if f == "FRAMEWORK.md":
            appb = next(i for i, l in enumerate(L, 1) if l.startswith("# APPENDIX B"))
            if n >= appb:
                continue
        found = []
        for k in range(max(1, n - 3), min(len(L), n + 3) + 1):
            for m in V.finditer(L[k - 1]):
                found.append(f"{k}: ...{L[k - 1][max(0, m.start() - 40):m.end() + 40]}...")
        if found:
            count += 1
            print(f"{r[0]}\t{f}\t{n}\t{len(found)}")
            for x in found:
                print("    " + x)
    print(f"candidates: {count}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
