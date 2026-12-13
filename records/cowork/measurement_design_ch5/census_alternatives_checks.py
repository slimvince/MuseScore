"""Checks behind three figures of the measurement design's chapter 5, third portion, read off the held DCML harmony
files (written 2026-12-13 for finding 13 of the second fresh reader's findings; it reproduces checks first run on
2026-12-12 by scripts that were not kept).

Read-only. Over every harmonies/*.tsv under tools/dcml/<corpus>/ (all corpus folders, or those named), it reports:

  A. Columns whose name contains "alt" (any case) other than alt_label: the number of files holding one, and the
     names found.
  B. In the files that have no alt_label column: the label rows whose label holds a dash outside parentheses (the
     DCML way of writing an alternative inside one label), with the number of files holding one.
  C. Over the label rows with a value in alt_label, the phrase marks each side writes. A side's marks are the
     characters "{", "}" and backslash in its label, in their order. Counted: rows whose alternative writes a mark;
     of those, rows whose main label writes the same marks, rows whose main label writes none, and rows whose main
     label writes different marks; and the opposite count, rows whose main label writes a mark and whose
     alternative writes none.

A label row is a row whose label column holds a value, as in census_alternatives.py beside this file. Columns are read
by name from each file's own header line. The clones' commits are not read (the folders are nested clones).
Output: plain text on standard output.

Usage: python -I census_alternatives_checks.py <repository root> [corpus ...]
"""
import csv
import os
import sys

MARKS = "{}\\"


def marks(label):
    return "".join(ch for ch in (label or "") if ch in MARKS)


def dash_outside_parentheses(label):
    depth = 0
    for ch in label or "":
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == "-" and depth == 0:
            return True
    return False


def main():
    root = sys.argv[1]
    base = os.path.join(root, "tools", "dcml")
    corpora = sys.argv[2:] or sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)))
    print("# census_alternatives_checks.py; corpora: "
          + ("all folders under tools/dcml" if not sys.argv[2:] else " ".join(corpora)))
    folders = files = files_no_alt_label = 0
    other_alt_files = 0
    other_alt_names = set()
    dash_rows = 0
    dash_files = 0
    dash_examples = []
    alt_rows = alt_marked = same = main_none = different = opposite = 0
    different_examples = []
    for c in corpora:
        hdir = os.path.join(base, c, "harmonies")
        if not os.path.isdir(hdir):
            continue
        folders += 1
        for name in sorted(os.listdir(hdir)):
            if not name.endswith(".tsv"):
                continue
            files += 1
            with open(os.path.join(hdir, name), encoding="utf-8", newline="") as fh:
                reader = csv.DictReader(fh, delimiter="\t")
                fields = reader.fieldnames or []
                others = [f for f in fields if "alt" in f.lower() and f != "alt_label"]
                if others:
                    other_alt_files += 1
                    other_alt_names.update(others)
                has_alt_col = "alt_label" in fields
                if not has_alt_col:
                    files_no_alt_label += 1
                file_has_dash = False
                for row in reader:
                    label = (row.get("label") or "").strip()
                    if not label:
                        continue
                    if not has_alt_col:
                        if dash_outside_parentheses(label):
                            dash_rows += 1
                            file_has_dash = True
                            if len(dash_examples) < 10:
                                dash_examples.append(c + "/" + name + ": " + label)
                        continue
                    alt = (row.get("alt_label") or "").strip()
                    if not alt:
                        continue
                    alt_rows += 1
                    m_main, m_alt = marks(label), marks(alt)
                    if m_alt:
                        alt_marked += 1
                        if m_main == m_alt:
                            same += 1
                        elif not m_main:
                            main_none += 1
                        else:
                            different += 1
                            if len(different_examples) < 10:
                                different_examples.append(c + "/" + name + ": " + label + " | " + alt)
                    elif m_main:
                        opposite += 1
                if file_has_dash:
                    dash_files += 1
    print("corpus folders with a harmonies folder\t%d" % folders)
    print("harmonies files\t%d" % files)
    print("A. files with a column whose name contains 'alt' other than alt_label\t%d" % other_alt_files)
    print("A. such column names\t%s" % (", ".join(sorted(other_alt_names)) or "-"))
    print("B. files without an alt_label column\t%d" % files_no_alt_label)
    print("B. label rows in them with a dash outside parentheses\t%d" % dash_rows)
    print("B. files holding such a row\t%d" % dash_files)
    for e in dash_examples:
        print("B. example\t" + e)
    print("C. label rows with a value in alt_label\t%d" % alt_rows)
    print("C. of these, alternative writes a phrase mark\t%d" % alt_marked)
    print("C. of those, main label writes the same marks\t%d" % same)
    print("C. of those, main label writes no mark\t%d" % main_none)
    print("C. of those, main label writes different marks\t%d" % different)
    for e in different_examples:
        print("C. example (main | alternative)\t" + e)
    print("C. opposite: main label writes a mark, alternative writes none\t%d" % opposite)


if __name__ == "__main__":
    main()
