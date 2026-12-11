"""Census of the elaboration marks the held annotations write (measurement design, chapter 5, the elaborations;
2026-12-11).

Read-only. Two parts, chosen on the command line.

DCML part (the default): for each corpus folder under tools/dcml/ given on the command line (all when none is given),
reads every harmonies/*.tsv and counts the label rows, the rows with a value in the `changes` column, the change
tokens in that column by class, the rows with a value in the `pedal` column, and the labels that open a pedal point
(a `[` in the label) and close one (a `]`). The `changes` string is cut into tokens by the regular expression TOKEN
below (an optional `+`, `-`, `^` or `v`, optional flats or sharps, then 13, 11 or one digit; the DCML reference writes
the digits in descending order, so 11 and 13 are never two digits). Each token is classed by the DCML reference's
sections *Suspensions and retardations*, *Direction markers*, *Replacement of octave doublings*, *Replacement of the
root by its lower neighbour* and *Added and missing notes*:
  added      the token starts with `+`;
  missing    the token starts with `-`;
  octave     9, 11 or 13 (any accidental or marker);
  above      2, 4 or 6 with no `^`, and no `#` unless `v` stands before it;
  below      7 or 0 (any accidental); 2, 4 or 6 with `^`, or with `#` and no `v`;
  member     1, 3 or 5 with an accidental (a changed chord member, as `b3` in the augmented-sixth equivalents);
  other      anything else (reported so that nothing is dropped; its tokens are listed in the last column).
Output: one TSV line per corpus, the header first.

When in Rome part (`--wir`): over the analysis files of the nested clone tools/dcml/when_in_rome (tracked `.txt` files
whose name contains `analysis`), per top folder under `Corpus/`, counts the files, the files with a `Pedal:` line, the
`Pedal:` lines, and in the measure lines (those starting with `m` and a digit) the bracketed notes by kind: `[add…]`,
`[no…]`, `[#…]` or `[b…]`; the tokens `Cad64` and `V54`; a `54` written after a numeral other than `V` (`54_other`);
and a figure written after a numeral that holds 11 or 13 (`fig_11_13`) or else holds 9 (`fig_9`, as `V9`). Counts are occurrences, not
distinct labels, and include every analysis file of a piece (a second analyst's file included). The file list is read
with `git ls-files -z`, so paths with non-ASCII characters are counted (amended 2026-12-11, second sitting: the first
run lost 205 such files).

Usage: python -I census_elaborations.py <repository root> [corpus ...]
       python -I census_elaborations.py <repository root> --wir
"""
import csv
import os
import re
import subprocess
import sys
from collections import Counter

TOKEN = re.compile(r"[+\-^v]?(?:b+|#+)?(?:13|11|\d)")
CLASSES = ["above", "below", "octave", "added", "missing", "member", "other"]
# A Roman numeral (with an optional root accidental, quality sign or `Cad`) and the figure written right after it.
FIGURE = re.compile(r"(?<![\w#])[#b]*((?:[iIvV]+|Cad))[o+\u00f8%/]*(\d+)")


def klass(tok):
    if tok.startswith("+"):
        return "added"
    if tok.startswith("-"):
        return "missing"
    digits = re.sub(r"\D", "", tok)
    if digits in ("9", "11", "13"):
        return "octave"
    if digits in ("7", "0"):
        return "below"
    if digits in ("2", "4", "6"):
        if "^" in tok:
            return "below"
        if "#" in tok and "v" not in tok:
            return "below"
        return "above"
    if digits in ("1", "3", "5") and ("b" in tok or "#" in tok):
        return "member"
    return "other"


def dcml(folder):
    hdir = os.path.join(folder, "harmonies")
    if not os.path.isdir(hdir):
        return None
    files = rows = rows_changes = rows_pedal = opens = closes = 0
    toks = Counter()
    other = Counter()
    for name in sorted(os.listdir(hdir)):
        if not name.endswith(".tsv"):
            continue
        files += 1
        with open(os.path.join(hdir, name), encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                label = (row.get("label") or "").strip()
                if not label:
                    continue
                rows += 1
                ch = (row.get("changes") or "").strip()
                if ch:
                    rows_changes += 1
                    for t in TOKEN.findall(ch):
                        k = klass(t)
                        toks[k] += 1
                        if k == "other":
                            other[t] += 1
                if (row.get("pedal") or "").strip():
                    rows_pedal += 1
                opens += "[" in label
                closes += "]" in label
    other_values = ";".join(f"{k}={other[k]}" for k in sorted(other)) or "-"
    return [files, rows, rows_changes] + [toks[c] for c in CLASSES] + [rows_pedal, opens, closes, other_values]


def wir(root):
    clone = os.path.join(root, "tools", "dcml", "when_in_rome")
    # -z: without it git quotes every path holding a non-ASCII character, and such a path then fails the test below
    # (the first run of 2026-12-11 lost 205 files that way).
    out = subprocess.run(["git", "-C", clone, "ls-files", "-z"], capture_output=True, check=True).stdout
    paths = [p for p in out.decode("utf-8").split("\0") if p.endswith(".txt") and "analysis" in os.path.basename(p)]
    per = {}
    measure = re.compile(r"^m\d")
    for p in paths:
        parts = p.split("/")
        top = parts[1] if parts[0] == "Corpus" and len(parts) > 2 else parts[0]
        c = per.setdefault(top, Counter())
        c["files"] += 1
        with open(os.path.join(clone, p), encoding="utf-8", errors="replace") as fh:
            has_pedal = False
            for line in fh:
                s = line.strip()
                if s.startswith("Pedal:"):
                    c["pedal_lines"] += 1
                    has_pedal = True
                elif measure.match(s):
                    c["add"] += len(re.findall(r"\[add", s))
                    c["no"] += len(re.findall(r"\[no", s))
                    c["sharp_flat"] += len(re.findall(r"\[[#b]", s))
                    c["Cad64"] += len(re.findall(r"Cad64", s))
                    c["V54"] += len(re.findall(r"\bV54\b", s))
                    for num, fig in FIGURE.findall(s):
                        if fig == "54" and num != "V":
                            c["54_other"] += 1
                        elif re.search(r"11|13", fig):
                            c["fig_11_13"] += 1
                        elif "9" in fig:
                            c["fig_9"] += 1
            c["files_with_pedal"] += has_pedal
    return per


def main():
    root = sys.argv[1]
    if sys.argv[2:3] == ["--wir"]:
        cols = ["files", "files_with_pedal", "pedal_lines", "add", "no", "sharp_flat", "Cad64", "V54", "54_other",
                "fig_9", "fig_11_13"]
        print("\t".join(["when_in_rome_folder"] + cols))
        per = wir(root)
        total = Counter()
        for top in sorted(per):
            total.update(per[top])
            print("\t".join([top] + [str(per[top][c]) for c in cols]))
        print("\t".join(["(all)"] + [str(total[c]) for c in cols]))
        return
    base = os.path.join(root, "tools", "dcml")
    names = sys.argv[2:] or sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)))
    print("\t".join(["corpus", "files", "label_rows", "rows_changes"] + [f"tok_{c}" for c in CLASSES]
                    + ["rows_pedal", "labels_opening_pedal", "labels_closing_pedal", "other_values"]))
    for n in names:
        r = dcml(os.path.join(base, n))
        if r is None:
            print("\t".join([n, "no harmonies folder"]))
        else:
            print("\t".join([n] + [str(x) for x in r]))
        sys.stdout.flush()


if __name__ == "__main__":
    main()
