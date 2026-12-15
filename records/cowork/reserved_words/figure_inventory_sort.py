#!/usr/bin/env python3
"""The sort by sense of the *figure* inventory: the writer's judgment, recorded as data.

Reads figure_inventory_rows.tsv (written by figure_inventory.py) and writes
figure_inventory_sorted.tsv beside it, with one sense per row:
  musical      the chord's inversion field, a thoroughbass figure, figuring, a cadential figure
  number       a numerical value
  publication  a numbered picture in a published source ("Figure 3")
  verb         the verb "to figure (out)", to work out
  word-named   the word itself named as a word (a conventions passage, a quoted name or phrase
               whose meaning the text discusses, a list of term names), not a use
  name         inside the name of a file, an element or an event; not edited by this cleanup
Rows settled by R-FB or R-FIG keep the rule's sense; every other row is sorted by the judgment
below, made on the row's text and, for the rows in NEEDED_CONTEXT, the lines before it at HEAD.
Run: python3 figure_inventory_sort.py   (in the folder holding figure_inventory_rows.tsv)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def ids(*spec):
    out = set()
    for s in spec:
        if "-" in s:
            a, b = s.split("-")
            out |= {f"F{i:04d}" for i in range(int(a[1:]), int(b[1:]) + 1)}
        else:
            out.add(s)
    return out


NUMBER = ids("F0001-F0014", "F0020", "F0022-F0025", "F0027-F0029", "F0035-F0045",
             "F0058", "F0067", "F0069", "F0070", "F0071", "F0074", "F0084", "F0085", "F0089",
             "F0096", "F0097", "F0100", "F0109", "F0129", "F0130", "F0139", "F0140", "F0151",
             "F0199", "F0309", "F0330", "F0333", "F0347-F0419", "F0422-F0435", "F0437-F0476", "F0641-F0648",
             "F0651", "F0652", "F0654", "F0661", "F0662", "F0668-F0678", "F0682", "F0687-F0690")
PUBLICATION = ids("F0068", "F0112", "F0138", "F0329", "F0436", "F0477", "F0683", "F0684")
VERB = ids("F0021")
# Word-named: the first nine by the writer; F0032 and F0034 (the conventions entry's own glosses,
# overriding R-FIG) and the sixteen after them moved here on the fresh reader's check, 2026-12-14
# (records/cowork/reserved_words/figure_reader_findings_answers.md).
WORD_NAMED = ids("F0030", "F0031", "F0033", "F0119", "F0167", "F0346", "F0606", "F0656", "F0657",
                 "F0032", "F0034",
                 "F0106", "F0117", "F0283", "F0286", "F0287", "F0315", "F0497-F0500", "F0607",
                 "F0612", "F0614", "F0615", "F0640", "F0660")
# Name: an element or event name, or a part of a file name (the reader's section 2), joining the
# R-NAME rows of the second pass. A name is not edited by this cleanup (Ruling 30: code
# identifiers are a later decision).
NAME = ids("F0225", "F0302", "F0306", "F0521", "F0533", "F0535", "F0546", "F0570")
NOTES = {
    "F0625": "'figure counts': counts of written label figures; checked by the fresh reader at line "
             "2653 ('a figure holding 9, 11 or 13 written after a numeral')",
    "F0031": "the convention's own gloss of the number sense ('a reported figure'), inside the word's entry",
    "F0347": "quotes the block of docs/rules/gate_and_preset_policy.md line 256 (row F0039)",
    "F0682": "quotes M-S18 (d) of the same file (row F0386)",
    "F0082": "Bach's thoroughbass figures (FRAMEWORK.md lines 2075 to 2076)",
    "F0083": "Bach's thoroughbass figures (FRAMEWORK.md lines 2075 to 2076)",
}
NEEDED_CONTEXT = ["F0020", "F0036", "F0058", "F0067", "F0082", "F0109", "F0129", "F0130", "F0199",
                  "F0347", "F0625", "F0644", "F0687", "F0688", "F0689"]


def main() -> int:
    src = os.path.join(HERE, "figure_inventory_rows.tsv")
    lines = open(src, encoding="utf-8").read().rstrip("\n").split("\n")
    head, cols, body = lines[0], lines[1].split("\t"), lines[2:]
    out = [head, "id\tgroup\tfile\tline\tcol\ttoken\tsense\thow\tnote\ttext"]
    counts = {}
    for row in body:
        r = dict(zip(cols, row.split("\t", len(cols) - 1)))
        i, ps = r["id"], r["presort"]
        overlap = sum(i in s for s in (NUMBER, PUBLICATION, VERB, WORD_NAMED, NAME))
        if overlap > 1 or (ps.startswith("musical") and i in NUMBER | PUBLICATION | VERB):
            print(f"STOP: {i} is in two senses")
            return 1
        if i in WORD_NAMED or i in NAME:
            sense = "word-named" if i in WORD_NAMED else "name"
            how = "judgment (fresh reader)" if ps.startswith("musical") or i in NAME else "judgment"
        elif ps.startswith(("musical", "name")):
            sense, how = ps.split(":")
        else:
            how = "judgment" + (" (lines before read)" if i in NEEDED_CONTEXT else "")
            sense = ("number" if i in NUMBER else "publication" if i in PUBLICATION else
                     "verb" if i in VERB else "musical")
        out.append("\t".join([i, r["group"], r["file"], r["line"], r["col"], r["token"], sense, how,
                              NOTES.get(i, ""), r["text"]]))
        key = (r["group"], r["file"], sense)
        counts[key] = counts.get(key, 0) + 1
    open(os.path.join(HERE, "figure_inventory_sorted.tsv"), "w", encoding="utf-8",
         newline="\n").write("\n".join(out) + "\n")
    # The reader's view: every row, its sense and how it was sorted, and the token in a window of
    # 70 characters before and 45 after.
    with open(os.path.join(HERE, "figure_inventory_reader_view.txt"), "w", encoding="utf-8",
              newline="\n") as fh:
        for row in out[2:]:
            i, _g, f, n, col, tok, sense, how, note, text = row.split("\t", 9)
            s = int(col) - 1
            win = text[max(0, s - 70):s] + "[[" + tok + "]]" + text[s + len(tok):s + len(tok) + 45]
            fh.write(f"{i} {sense:<11} {how:<28} {f}:{n} {win.strip()}"
                     + (f"   NOTE: {note}" if note else "") + "\n")
    tot = {}
    for (g, f, s), n in sorted(counts.items()):
        print(f"{g}\t{f}\t{s}\t{n}")
        tot[s] = tot.get(s, 0) + n
    print("TOTAL", tot, sum(tot.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
