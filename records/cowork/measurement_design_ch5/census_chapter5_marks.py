"""Census of the chapter 5 marks in the held DCML harmony files (measurement design, chapter 5; 2026-12-11).

Read-only. For each corpus folder under tools/dcml/ given on the command line (all when none is given), reads every
harmonies/*.tsv and counts the label rows, and the rows carrying a value in each of the columns that hold a chapter 5
fact: cadence (with its values), phraseend (with its values), changes, pedal, figbass, chord_type, bass_note.
Output: one TSV line per corpus on standard output, the header first. The columns are read by name from each file's
own header line; a file without a column counts as zero for it, and the number of such files is reported.

Usage: python -I census_chapter5_marks.py <repository root> [corpus ...]
"""
import csv
import os
import sys
from collections import Counter

COLUMNS = ["cadence", "phraseend", "changes", "pedal", "figbass", "chord_type", "bass_note"]


def census(folder):
    files = rows = 0
    filled = Counter()
    missing = Counter()
    values = {"cadence": Counter(), "phraseend": Counter()}
    hdir = os.path.join(folder, "harmonies")
    if not os.path.isdir(hdir):
        return None
    for name in sorted(os.listdir(hdir)):
        if not name.endswith(".tsv"):
            continue
        files += 1
        with open(os.path.join(hdir, name), encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh, delimiter="\t")
            fields = reader.fieldnames or []
            for c in COLUMNS:
                if c not in fields:
                    missing[c] += 1
            for row in reader:
                if not (row.get("label") or "").strip():
                    continue
                rows += 1
                for c in COLUMNS:
                    v = (row.get(c) or "").strip()
                    if v:
                        filled[c] += 1
                        if c in values:
                            values[c][v] += 1
    return files, rows, filled, missing, values


def fmt(counter):
    return ";".join(f"{k}={counter[k]}" for k in sorted(counter)) or "-"


def main():
    root = sys.argv[1]
    base = os.path.join(root, "tools", "dcml")
    names = sys.argv[2:] or sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)))
    if len(sys.argv) <= 2 or sys.argv[2] == "--header":
        print("\t".join(["corpus", "files", "label_rows"] + [f"rows_{c}" for c in COLUMNS]
                        + ["cadence_values", "phraseend_values", "files_missing_column"]))
        names = [n for n in names if n != "--header"]
    for n in names:
        r = census(os.path.join(base, n))
        if r is None:
            print("\t".join([n, "no harmonies folder"]))
            continue
        files, rows, filled, missing, values = r
        print("\t".join([n, str(files), str(rows)] + [str(filled[c]) for c in COLUMNS]
                        + [fmt(values["cadence"]), fmt(values["phraseend"]), fmt(missing)]))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
