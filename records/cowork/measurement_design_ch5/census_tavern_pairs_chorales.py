"""Census owed before any figure rests on M-S47 to M-S51 of the measurement-design specification (chapter 5, its
second portion; the rulings log, 2026-12-11, 21:08; `records/cowork/progress.md`, State). Read-only.

Reads the nested clone tools/dcml/when_in_rome at its HEAD, through git objects only (`git ls-files -z` for the list,
`git ls-tree` and one `git cat-file --batch` for the files' content at HEAD), and prints the clone's HEAD commit as its first line. The clone's `Tests`
folder is left out of every part.

Part 1, the TAVERN pairs: every directory under `Corpus/Variations_and_Grounds/` holding both `analysis.txt` (side A)
and `analysis_B.txt` (side B). In each file:
  - a `||` is placed by the measure token that opens its measure line (a line starting `m` and a digit) and by the
    token after it (`END` when it ends the line);
  - a `Form:` line is placed by the measure token of the first measure line after it (`NONE` if none follows), and
    keeps its text;
  - a `Form:` line is classed `first` when it is the first line of its file naming the theme or a given variation
    (its text begins with the word `Theme`, with `Variation` and a number, or with a bare number, as two pieces write
    their variations (`1 a`), any case), `other` when an earlier line of the file named the same theme or variation
    (the same number), and `unparsed` when its text begins with none of these.
Per pair it prints, for `||` and for `Form:` positions: the count in A, in B, in both (as multisets), in A only and in
B only; for `Form:` lines also the count at the same position in both files with a different text; and the classes
per side.

Part 2, the `Form:` classes over the whole folder `Corpus/Variations_and_Grounds/`: per file kind (the pair files
`analysis.txt`, `analysis_B.txt`, and the `analysis.txt` files with no `analysis_B.txt` beside them), the files and the
lines of each class, and the number of `first` lines whose text is not `<name> a` (case ignored).

Part 3, `Corpus/Early_Choral/` per source: per collection (the two folders below the composer level joined, e.g.
`Bach,_Johann_Sebastian/Chorales`) and file name (`analysis.txt`, `analysis_BCMH.txt`, ...; `.txt` files whose name
contains `analysis`, as census_phrases_cadences.py reads them): the files, the files with a `||` in a measure line,
the `||` tokens, the files with a `Form:` line and the `Form:` lines.

Part 4, the When in Rome totals of census_phrases_cadences.py's `--wir` part, recomputed with `Tests` left out and
with the commit printed: per top folder under `Corpus/`, the files, files with `||`, `||` tokens, files with `Form:`,
`Form:` lines.

Usage: python -I census_tavern_pairs_chorales.py <repository root> <output file>
The output is written as UTF-8 with line feeds only, whatever the platform.
"""
import os
import re
import subprocess
import sys
from collections import Counter

MEASURE = re.compile(r"^m\d")
NAMED = re.compile(r"^(theme|(?:variation\s*)?(\d+))(?=\s|$)", re.IGNORECASE)


def git(clone, *args):
    return subprocess.run(["git", "-C", clone, *args], capture_output=True, check=True).stdout


CACHE = {}


def load(clone, paths):
    """Reads every path's blob at HEAD in one `git cat-file --batch` process (one git call per file is too slow on a
    mounted folder)."""
    tree = git(clone, "ls-tree", "-r", "-z", "HEAD").decode("utf-8").split("\0")
    blob = {}
    for entry in tree:
        if entry:
            meta, path = entry.split("\t", 1)
            blob[path] = meta.split()[2]
    want = [p for p in paths if p in blob]
    data = git_input(clone, "".join(blob[p] + "\n" for p in want).encode(), "cat-file", "--batch")
    pos = 0
    for p in want:
        nl = data.index(b"\n", pos)
        size = int(data[pos:nl].split()[2])
        CACHE[p] = data[nl + 1:nl + 1 + size].decode("utf-8", errors="replace").splitlines()
        pos = nl + 1 + size + 1


def git_input(clone, stdin, *args):
    return subprocess.run(["git", "-C", clone, *args], input=stdin, capture_output=True, check=True).stdout


def text(clone, path):
    return CACHE[path]


def parse(lines):
    pipes, forms, pending = Counter(), [], []
    for line in lines:
        s = line.strip()
        if s.startswith("Form:"):
            pending.append(s[len("Form:"):].strip())
        elif MEASURE.match(s):
            toks = s.split()
            for t in pending:
                forms.append((toks[0], t))
            pending = []
            for i, tok in enumerate(toks):
                if tok == "||":
                    pipes[(toks[0], toks[i + 1] if i + 1 < len(toks) else "END")] += 1
    for t in pending:
        forms.append(("NONE", t))
    return pipes, forms


def classes(forms):
    seen, out = set(), []
    for _, t in forms:
        m = NAMED.match(t)
        if not m:
            out.append(("unparsed", t))
            continue
        name = m.group(2) or "theme"
        out.append(("other" if name in seen else "first", t))
        seen.add(name)
    return out


def ms(c):
    return sum(c.values())


def main():
    root = sys.argv[1]
    sys.stdout = open(sys.argv[2], "w", encoding="utf-8", newline="\n")
    clone = os.path.join(root, "tools", "dcml", "when_in_rome")
    head = git(clone, "rev-parse", "HEAD").decode().strip()
    print(f"# when_in_rome HEAD\t{head}\t(Tests folder left out of every part)")
    paths = [p for p in git(clone, "ls-files", "-z").decode("utf-8").split("\0")
             if p.startswith("Corpus/") and not p.startswith("Corpus/Tests/")]
    load(clone, [p for p in paths if p.endswith(".txt") and "analysis" in os.path.basename(p)])
    vg = "Corpus/Variations_and_Grounds/"
    vg_files = sorted(p for p in paths if p.startswith(vg) and os.path.basename(p) in ("analysis.txt", "analysis_B.txt"))
    dirs_b = {os.path.dirname(p) for p in vg_files if p.endswith("/analysis_B.txt")}
    dirs_a = {os.path.dirname(p) for p in vg_files if p.endswith("/analysis.txt")}
    pairs = sorted(dirs_a & dirs_b)

    print("\n## Part 1: TAVERN pairs, side A = analysis.txt, side B = analysis_B.txt")
    cols = ["pair", "pipe_A", "pipe_B", "pipe_both", "pipe_A_only", "pipe_B_only", "form_A", "form_B", "form_pos_both",
            "form_pos_A_only", "form_pos_B_only", "form_same_pos_other_text", "A_first", "A_other", "A_unparsed",
            "B_first", "B_other", "B_unparsed"]
    print("\t".join(cols))
    tot = Counter()
    for d in pairs:
        pa, fa = parse(text(clone, d + "/analysis.txt"))
        pb, fb = parse(text(clone, d + "/analysis_B.txt"))
        posa, posb = Counter(p for p, _ in fa), Counter(p for p, _ in fb)
        both_text = Counter(fa) & Counter(fb)
        both_pos = posa & posb
        ca, cb = Counter(k for k, _ in classes(fa)), Counter(k for k, _ in classes(fb))
        row = {"pipe_A": ms(pa), "pipe_B": ms(pb), "pipe_both": ms(pa & pb), "pipe_A_only": ms(pa - pb),
               "pipe_B_only": ms(pb - pa), "form_A": len(fa), "form_B": len(fb), "form_pos_both": ms(both_pos),
               "form_pos_A_only": ms(posa - posb), "form_pos_B_only": ms(posb - posa),
               "form_same_pos_other_text": ms(both_pos) - ms(both_text),
               "A_first": ca["first"], "A_other": ca["other"], "A_unparsed": ca["unparsed"],
               "B_first": cb["first"], "B_other": cb["other"], "B_unparsed": cb["unparsed"]}
        tot.update(row)
        print("\t".join([d[len(vg):]] + [str(row[k]) for k in cols[1:]]))
    print("\t".join([f"(all {len(pairs)} pairs)"] + [str(tot[k]) for k in cols[1:]]))

    print("\n## Part 2: Form: classes over Corpus/Variations_and_Grounds/")
    print("\t".join(["file_kind", "files", "form_lines", "first", "other", "unparsed", "first_not_ending_a"]))
    kinds = {"pair analysis.txt": [d + "/analysis.txt" for d in pairs],
             "pair analysis_B.txt": [d + "/analysis_B.txt" for d in pairs],
             "analysis.txt, no analysis_B.txt": sorted(d + "/analysis.txt" for d in dirs_a - dirs_b)}
    for kind, files in kinds.items():
        c = Counter()
        for p in files:
            for k, t in classes(parse(text(clone, p))[1]):
                c[k] += 1
                c["lines"] += 1
                if k == "first" and not re.search(r"\sa$", t, re.IGNORECASE):
                    c["first_not_a"] += 1
        print("\t".join([kind, str(len(files)), str(c["lines"]), str(c["first"]), str(c["other"]), str(c["unparsed"]),
                         str(c["first_not_a"])]))

    print("\n## Part 3: Corpus/Early_Choral/ per source")
    print("\t".join(["collection", "file_name", "files", "files_with_pipe", "pipe_tokens", "files_with_form",
                     "form_lines"]))
    ec = {}
    for p in paths:
        parts = p.split("/")
        if parts[1] != "Early_Choral" or not (p.endswith(".txt") and "analysis" in parts[-1]):
            continue
        c = ec.setdefault((parts[2] + "/" + parts[3], parts[-1]), Counter())
        pipes, forms = parse(text(clone, p))
        c["files"] += 1
        c["files_with_pipe"] += ms(pipes) > 0
        c["pipe_tokens"] += ms(pipes)
        c["files_with_form"] += len(forms) > 0
        c["form_lines"] += len(forms)
    for key in sorted(ec):
        c = ec[key]
        print("\t".join(list(key) + [str(c[k]) for k in ["files", "files_with_pipe", "pipe_tokens", "files_with_form",
                                                           "form_lines"]]))

    print("\n## Part 4: When in Rome per top folder, Tests left out")
    print("\t".join(["folder", "files", "files_with_pipe", "pipe_tokens", "files_with_form", "form_lines"]))
    per, total = {}, Counter()
    for p in paths:
        if not (p.endswith(".txt") and "analysis" in os.path.basename(p)):
            continue
        parts = p.split("/")
        c = per.setdefault(parts[1], Counter())
        pipes, forms = parse(text(clone, p))
        c["files"] += 1
        c["files_with_pipe"] += ms(pipes) > 0
        c["pipe_tokens"] += ms(pipes)
        c["files_with_form"] += len(forms) > 0
        c["form_lines"] += len(forms)
    keys = ["files", "files_with_pipe", "pipe_tokens", "files_with_form", "form_lines"]
    for top in sorted(per):
        total.update(per[top])
        print("\t".join([top] + [str(per[top][k]) for k in keys]))
    print("\t".join(["(all)"] + [str(total[k]) for k in keys]))


if __name__ == "__main__":
    main()
