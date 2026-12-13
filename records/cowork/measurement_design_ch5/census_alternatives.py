"""Census of the alternative readings recorded in the held DCML harmony files (measurement design, chapter 5,
third portion; 2026-12-12).

Read-only. For each corpus folder under tools/dcml/ given on the command line (all when none is given), reads every
harmonies/*.tsv and counts: the label rows; the rows whose alt_label column holds a value; the files holding at least
one such row; and, where the file has a duration_qb column, the summed duration_qb of all label rows and of the rows
with an alternative (in quarter notes, as the file states them; a row with an empty or unreadable duration counts as
zero and is counted in rows_no_duration). A file without an alt_label column is counted in files_missing_alt_label.
The columns are read by name from each file's own header line.
Output: one TSV line per corpus on standard output, the header first, and a last line of totals.
The first output line names the script's arguments; the clone's commit is not read (the folders are nested clones).

Usage: python -I census_alternatives.py <repository root> [corpus ...]
"""
import csv
import os
import sys
from fractions import Fraction


def to_fraction(text):
    text = (text or "").strip()
    if not text:
        return None
    try:
        return Fraction(text)
    except (ValueError, ZeroDivisionError):
        try:
            return Fraction(str(float(text)))
        except ValueError:
            return None


def census(folder):
    hdir = os.path.join(folder, "harmonies")
    if not os.path.isdir(hdir):
        return None
    out = dict(files=0, rows=0, alt_rows=0, alt_files=0, missing=0, no_dur=0, dur=Fraction(0), alt_dur=Fraction(0))
    for name in sorted(os.listdir(hdir)):
        if not name.endswith(".tsv"):
            continue
        out["files"] += 1
        with open(os.path.join(hdir, name), encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh, delimiter="\t")
            fields = reader.fieldnames or []
            if "alt_label" not in fields:
                out["missing"] += 1
            has_alt = False
            for row in reader:
                if not (row.get("label") or "").strip():
                    continue
                out["rows"] += 1
                d = to_fraction(row.get("duration_qb"))
                if d is None:
                    out["no_dur"] += 1
                    d = Fraction(0)
                out["dur"] += d
                if (row.get("alt_label") or "").strip():
                    out["alt_rows"] += 1
                    out["alt_dur"] += d
                    has_alt = True
            if has_alt:
                out["alt_files"] += 1
    return out


def main():
    root = sys.argv[1]
    base = os.path.join(root, "tools", "dcml")
    corpora = sys.argv[2:] or sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)))
    print("# census_alternatives.py; corpora: " + ("all folders under tools/dcml" if not sys.argv[2:] else " ".join(corpora)))
    print("\t".join(["corpus", "files", "label_rows", "rows_with_alt_label", "files_with_alt_label",
                     "files_missing_alt_label", "rows_no_duration", "duration_qb_all", "duration_qb_alt",
                     "alt_duration_share_percent"]))
    tot = dict(files=0, rows=0, alt_rows=0, alt_files=0, missing=0, no_dur=0, dur=Fraction(0), alt_dur=Fraction(0))
    for c in corpora:
        r = census(os.path.join(base, c))
        if r is None:
            print(c + "\tno harmonies folder")
            continue
        for k in tot:
            tot[k] += r[k]
        share = "%.3f" % (100 * float(r["alt_dur"] / r["dur"])) if r["dur"] else "-"
        print("\t".join(str(x) for x in [c, r["files"], r["rows"], r["alt_rows"], r["alt_files"], r["missing"],
                                         r["no_dur"], "%.2f" % float(r["dur"]), "%.2f" % float(r["alt_dur"]), share]))
    share = "%.3f" % (100 * float(tot["alt_dur"] / tot["dur"])) if tot["dur"] else "-"
    print("\t".join(str(x) for x in ["TOTAL", tot["files"], tot["rows"], tot["alt_rows"], tot["alt_files"],
                                     tot["missing"], tot["no_dur"], "%.2f" % float(tot["dur"]),
                                     "%.2f" % float(tot["alt_dur"]), share]))


if __name__ == "__main__":
    main()
