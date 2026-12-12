"""Listing behind the placement of census_tavern_pairs_chorales_2026_12_11.tsv (chapter 5, second portion: M-S50 (f),
M-S51 (d), §C5.13 of the measurement-design specification). Read-only.

Reads the nested clone tools/dcml/when_in_rome at its HEAD through git objects only (`git ls-tree` and one
`git cat-file --batch`) and prints the clone's HEAD commit as its first line. For the TAVERN pairs (every directory
under `Corpus/Variations_and_Grounds/` holding both `analysis.txt` and `analysis_B.txt`) it lists:
  1. per file, every `Form:` line after the file's first whose preceding measure line (a line starting `m` and a digit)
     carries no `||` token, i.e. a block that begins without a `||` closing the block before; with a count per side;
  2. per pair, the `||` positions (measure token, next token or `END`) in one file and not the other (multisets);
  3. per pair, the `Form:` lines (measure of the next measure line, text) in one file and not the other (multisets);
  4. the first line naming the theme or a given variation (as census_tavern_pairs_chorales.py classes it) whose text
     does not end in ` a`, per file;
  5. every `||` in a pair file that does not end its measure line;
  6. the folder's `analysis.txt` files with no `analysis_B.txt` beside them, with their header lines and the texts of
     their first eight `Form:` lines.

Usage: python -I listing_tavern_pairs.py <repository root> <output file>
The output is written as UTF-8 with line feeds only, whatever the platform.
"""
import os
import re
import subprocess
import sys
from collections import Counter

MEASURE = re.compile(r"^m\d")
NAMED = re.compile(r"^(theme|(?:variation\s*)?(\d+))(?=\s|$)", re.IGNORECASE)
VG = "Corpus/Variations_and_Grounds/"


def git(clone, *args, stdin=None):
    return subprocess.run(["git", "-C", clone, *args], input=stdin, capture_output=True, check=True).stdout


def load(clone):
    blob = {}
    for entry in git(clone, "ls-tree", "-r", "-z", "HEAD").decode("utf-8").split("\0"):
        if entry:
            meta, path = entry.split("\t", 1)
            blob[path] = meta.split()[2]
    files = sorted(p for p in blob if p.startswith(VG) and os.path.basename(p) in ("analysis.txt", "analysis_B.txt"))
    data = git(clone, "cat-file", "--batch", stdin="".join(blob[p] + "\n" for p in files).encode())
    text, pos = {}, 0
    for p in files:
        nl = data.index(b"\n", pos)
        size = int(data[pos:nl].split()[2])
        text[p] = data[nl + 1:nl + 1 + size].decode("utf-8", errors="replace").splitlines()
        pos = nl + 1 + size + 1
    return text


def blocks(lines):
    """Each `Form:` line as (text, measure token of the next measure line or NONE, the last measure line before it)."""
    out, last, pending = [], None, []
    for line in lines:
        s = line.strip()
        if s.startswith("Form:"):
            pending.append((s[len("Form:"):].strip(), last))
        elif MEASURE.match(s):
            for t, prev in pending:
                out.append((t, s.split()[0], prev))
            pending, last = [], s
    for t, prev in pending:
        out.append((t, "NONE", prev))
    return out


def pipes(lines):
    c = Counter()
    for line in lines:
        s = line.strip()
        if MEASURE.match(s):
            toks = s.split()
            for i, tok in enumerate(toks):
                if tok == "||":
                    c[(toks[0], toks[i + 1] if i + 1 < len(toks) else "END")] += 1
    return c


def fmt(c):
    return ", ".join(f"{k[0]} {k[1]}" + (f" x{n}" if n > 1 else "") for k, n in sorted(c.items()))


def main():
    root = sys.argv[1]
    sys.stdout = open(sys.argv[2], "w", encoding="utf-8", newline="\n")
    clone = os.path.join(root, "tools", "dcml", "when_in_rome")
    print(f"# when_in_rome HEAD\t{git(clone, 'rev-parse', 'HEAD').decode().strip()}")
    text = load(clone)
    dirs_a = {os.path.dirname(p) for p in text if p.endswith("/analysis.txt")}
    dirs_b = {os.path.dirname(p) for p in text if p.endswith("/analysis_B.txt")}
    pairs = sorted(dirs_a & dirs_b)
    sides = ("analysis.txt", "analysis_B.txt")

    print("\n## 1. Blocks after a file's first that begin without a || closing the block before")
    count = Counter()
    for d in pairs:
        for side in sides:
            for t, m, prev in blocks(text[d + "/" + side])[1:]:
                if prev is None or "||" not in prev.split():
                    count[side] += 1
                    print(f"{d[len(VG):]}\t{side}\tForm: {t}\tat {m}\tpreceding measure line: {prev or ''}")
    for side in sides:
        n_pairs = len({d for d in pairs if any(prev is None or "||" not in prev.split()
                                               for _, _, prev in blocks(text[d + "/" + side])[1:])})
        print(f"(total {side})\t{count[side]} blocks in {n_pairs} pairs")

    print("\n## 2. || positions in one file of a pair and not the other")
    for d in pairs:
        a, b = pipes(text[d + "/analysis.txt"]), pipes(text[d + "/analysis_B.txt"])
        if a != b:
            print(f"{d[len(VG):]}\tA only: {fmt(a - b)}\tB only: {fmt(b - a)}")

    print("\n## 3. Form: lines (measure, text) in one file of a pair and not the other")
    for d in pairs:
        fa = Counter((m, t) for t, m, _ in blocks(text[d + "/analysis.txt"]))
        fb = Counter((m, t) for t, m, _ in blocks(text[d + "/analysis_B.txt"]))
        if fa != fb:
            print(f"{d[len(VG):]}\tA only: {fmt(fa - fb)}\tB only: {fmt(fb - fa)}")

    print("\n## 4. First lines naming the theme or a given variation whose text does not end in ' a'")
    for d in pairs:
        for side in sides:
            seen = set()
            for t, m, _ in blocks(text[d + "/" + side]):
                k = NAMED.match(t)
                if k:
                    name = k.group(2) or "theme"
                    if name not in seen and not re.search(r"\sa$", t, re.IGNORECASE):
                        print(f"{d[len(VG):]}\t{side}\tForm: {t}\tat {m}")
                    seen.add(name)

    print("\n## 5. || in a pair file not ending its measure line")
    for d in pairs:
        for side in sides:
            for (m, nxt), n in sorted(pipes(text[d + "/" + side]).items()):
                if nxt != "END":
                    print(f"{d[len(VG):]}\t{side}\t{m} {nxt}\t{n}")

    print("\n## 6. analysis.txt files of the folder with no analysis_B.txt beside them")
    for d in sorted(dirs_a - dirs_b):
        lines = text[d + "/analysis.txt"]
        head = [l.strip() for l in lines[:6] if l.split(":", 1)[0] in ("Composer", "Title", "Analyst")]
        forms = [t for t, _, _ in blocks(lines)]
        print(f"{d[len(VG):]}\t{len(forms)} Form: lines\t{' | '.join(head)}\tfirst eight: {forms[:8]}")


if __name__ == "__main__":
    main()
