#!/usr/bin/env python3
"""The inventory of *figure* and its forms, for the OI-229 cleanup step ruled 2026-12-14, 21:32 (C).

Lists every token that starts with "figur" (figure, figures, figured, figuration, ...) in the
governing surfaces and the specifications, read from the git objects of one commit, never from
the working tree. Each occurrence gets a row: group, file, line, column, token, and a pre-sort
where a fixed rule settles the sense; every other row is left "unsorted" for a reader's judgment.

Pre-sort rules (each a rule of the text's form, never of meaning):
  R-FB   "figured bass" or "figured-bass"        -> musical (the figured bass)
  R-FIG  figuration, figurations                 -> musical (figuration)
  R-PUB  "Figure"/"Fig." with a capital F followed by a numeral -> a picture in a publication
         (a candidate only: the reader confirms it)
  R-NAME the token directly after an underscore, inside a file name (second pass, see main)

Run on the device, from the repository's root:
    python3 records/cowork/reserved_words/figure_inventory.py <commit>
Writes records/cowork/reserved_words/figure_inventory_rows.tsv beside itself.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "figure_inventory_rows.tsv")

GOVERNING = ["CLAUDE.md", "ARCHITECTURE.md"]
RULES_DIR = "docs/rules"
SPECS = [
    "FRAMEWORK.md",
    "cowork_derived_specification_l0_l1_2026_09_03.md",
    "cowork_derived_specification_l2_2026_10_10.md",
    "cowork_derived_specification_l3_2026_11_08.md",
    "cowork_derived_specification_voice_leading_axis_2026_12_02.md",
    "cowork_derived_specification_measurement_design_2026_12_09.md",
]

TOKEN = re.compile(r"\b[Ff]igur[A-Za-z]*")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True).stdout.decode("utf-8")


def presort(line: str, m: re.Match) -> str:
    tok = m.group(0)
    after = line[m.end():]
    if tok.lower() == "figured" and re.match(r"[\s-]+bass", after, re.I):
        return "musical:R-FB"
    if tok.lower().startswith("figuration"):
        return "musical:R-FIG"
    if tok in ("Figure", "Figures", "Fig") and re.match(r"\.?\s*\d", after):
        return "publication?:R-PUB"
    return "unsorted"


def main() -> int:
    commit = sys.argv[1]
    rules = sorted(p for p in git("ls-tree", "--name-only", commit, RULES_DIR + "/").split("\n")
                   if p.endswith(".md"))
    groups = [("governing", GOVERNING + rules), ("specification", SPECS)]
    rows = []
    for group, files in groups:
        for path in files:
            blob = git("rev-parse", f"{commit}:{path}").strip()
            text = git("cat-file", "blob", blob)
            for n, line in enumerate(text.split("\n"), 1):
                for m in TOKEN.finditer(line):
                    rows.append((group, path, blob[:10], n, m.start() + 1, m.group(0),
                                 presort(line, m), line.replace("\t", " ").rstrip("\r")))
    # Second pass, added after the fresh reader's check of 2026-12-14: the token's first search
    # (\b) does not start a match after an underscore, so a word inside an underscore-joined file
    # name was missed. Those occurrences are appended after the first 690 ids, so that the ids of
    # the first pass do not move, with the pre-sort R-NAME (a name of a file, never edited here).
    for group, files in groups:
        for path in files:
            blob = git("rev-parse", f"{commit}:{path}").strip()
            text = git("cat-file", "blob", blob)
            for n, line in enumerate(text.split("\n"), 1):
                for m in re.finditer(r"(?<=_)[Ff]igur[A-Za-z]*", line):
                    rows.append((group, path, blob[:10], n, m.start() + 1, m.group(0),
                                 "name:R-NAME", line.replace("\t", " ").rstrip("\r")))
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"# commit {git('rev-parse', commit).strip()}\n")
        fh.write("id\tgroup\tfile\tblob\tline\tcol\ttoken\tpresort\ttext\n")
        for i, r in enumerate(rows, 1):
            fh.write(f"F{i:04d}\t" + "\t".join(str(x) for x in r) + "\n")
    # The reading view: for every row not settled by R-FB or R-FIG, the token with 70 characters
    # before it and 45 after, so the sense can be judged without the whole line.
    short = {p: p.replace("cowork_derived_specification_", "spec_").replace(".md", "")
             for _g, fs in groups for p in fs}
    with open(OUT.replace("_rows.tsv", "_view.txt"), "w", encoding="utf-8", newline="\n") as fh:
        for i, (_g, path, _b, n, col, tok, ps, text) in enumerate(rows, 1):
            if ps.startswith(("musical", "name")):
                continue
            s = col - 1
            win = text[max(0, s - 70):s] + "[[" + tok + "]]" + text[s + len(tok):s + len(tok) + 45]
            fh.write(f"F{i:04d} {short[path]}:{n} {win.strip()}\n")
    counts = {}
    for r in rows:
        counts[r[6].split(":")[0]] = counts.get(r[6].split(":")[0], 0) + 1
    print(f"{len(rows)} occurrences; " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
