#!/usr/bin/env python3
"""THE LIST OF KNOWN BUGS, generated from the open-items register, and the check that keeps it true.

The register (`OPEN_ITEMS.md` plus `open_items/OI-<n>.md`) stays the one home (#6). This tool reads it and writes
`docs/known_bugs.md`. Nothing is written by hand there. The rule is (g) in `docs/rules/open_items_register.md`.

THE MARK. The name cell of every OPEN row starts with one mark:
    [BUG <area>, step <n>]     area: inference | failure | read-off | display | tools
    [CHOICE, step <n>]         an open design choice
    [TO DO, step <n>]          planned work that is missing
    [IDEA, no step]            a later idea
    [RECORDS]                  upkeep of the project's own records
    [OLD ANALYSIS, step 1]     goes to the archive when the old analysis is deleted
A step may be a list ("4 and 6") or "no step". A row that belongs with another open row ends its mark with
"with OI-<n>"; that row carries the text.

THE TEXT. A BUG row without "with" has one or more sections in its detail file:
    ## Known bug: <title>
    <what goes wrong, in plain words>
    - Area: ...   - Rank: <place within the area>   - Step: ...   - Known: ...   - Effect: ... (optional)
A section with a line "- Fixed: <commit>" is left out. So is every section of a resolved row.

THE CHECK FAILS when an open row has no valid mark, a "with" points at nothing open, a bug has no text, a section
lacks a field, a section's area is unknown, or the generated file is not what the register gives now.

Run:  python tools/audit/gen_known_bugs.py            write docs/known_bugs.md
      python tools/audit/gen_known_bugs.py --check    write nothing, exit 1 on any fault
"""
from __future__ import annotations

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from index_status_lint import CANONICAL, CELLS_PER_ROW, ROW, leading_token, split_row  # noqa: E402

STEP = r"(?:step \d+(?:(?:, \d+)* and \d+)?|no step)"
MARK = re.compile(r"^\[(?:BUG (?P<area>inference|failure|read-off|display|tools), " + STEP
                  + r"|(?:CHOICE|TO DO|IDEA), " + STEP + r"|RECORDS|OLD ANALYSIS, step 1)(?:, with (?P<w>OI-\d+))?\] ")
AREAS = [
    ("inference", "A", "How chords and keys are found", "The most harmful first, by judgment."),
    ("failure", "B", "Too much read, too slow, or silently failed", ""),
    ("read-off", "C", "Cadences, key areas and pivots", "They come from old rules that stay until step 9."),
    ("display", "D", "Display, menus and commands", "Nothing here is fixed before the user says yes, item by item."),
    ("tools", "E", "Our own graders, tools and tests", "They do not change an answer in MuseScore. They can make "
     "us believe a wrong figure."),
]
SECTION = re.compile(r"^## Known bug: (.+)$")
FIELD = re.compile(r"^- (Area|Rank|Step|Known|Effect|Fixed): (.+)$")


def open_rows(root):
    rows, faults = {}, []
    with open(os.path.join(root, "OPEN_ITEMS.md"), encoding="utf-8") as fh:
        for ln in fh:
            if not ROW.match(ln):
                continue
            c = split_row(ln)
            tok = leading_token(c[4]) if len(c) == CELLS_PER_ROW else None
            if tok is None:
                faults.append(f"{c[0]}: the row does not parse (run index_status_lint.py)")
            elif CANONICAL[tok] == "open":
                rows[c[0]] = c[1]
    return rows, faults


def sections(root, oid):
    path = os.path.join(root, "open_items", oid + ".md")
    out, cur = [], None
    if not os.path.isfile(path):
        return out
    with open(path, encoding="utf-8") as fh:
        for ln in fh.read().splitlines():
            m = SECTION.match(ln)
            if m:
                cur = {"id": oid, "title": m.group(1), "text": []}
                out.append(cur)
            elif ln.startswith("## "):
                cur = None
            elif cur is not None:
                f = FIELD.match(ln)
                if f:
                    cur[f.group(1)] = f.group(2)
                elif ln.strip():
                    cur["text"].append(ln.strip())
    return out


def collect(root):
    rows, faults = open_rows(root)
    marks = {i: MARK.match(n) for i, n in rows.items()}
    bugs, partners = [], {}
    for i, m in marks.items():
        if m is None:
            faults.append(f"{i}: the name does not start with a valid mark")
            continue
        w = m.group("w")
        if w:
            if w not in rows or w == i or (marks[w] and marks[w].group("w")):
                faults.append(f"{i}: 'with {w}' does not name an open row that carries the text")
            partners.setdefault(w, []).append(i)
        secs = [s for s in sections(root, i) if "Fixed" not in s]
        if m.group("area") and not w and not secs:
            faults.append(f"{i}: a bug without a 'Known bug' section")
        for s in secs:
            lack = [k for k in ("Area", "Rank", "Step", "Known") if k not in s] + ([] if s["text"] else ["text"])
            if lack or s["Area"] not in [a[0] for a in AREAS] or not s["Rank"].isdigit():
                faults.append(f"{i}: section '{s['title']}' lacks or misstates {', '.join(lack) or 'Area or Rank'}")
            else:
                bugs.append(s)
    return bugs, partners, faults


def num(i):
    return int(i.split("-")[1])


def render(bugs, partners):
    n = {a[0]: sum(b["Area"] == a[0] for b in bugs) for a in AREAS}
    out = ["# Known bugs", "",
           "> Generated from the open-items register by `tools/audit/gen_known_bugs.py`. Do not edit: change the item's "
           "own file in `open_items/` and run the tool.", "",
           f"{len(bugs)} known bugs. A bug is something the program does other than what the music, a decision or the "
           "specification asks for. \"Step\" is the step of the 12-step plan that fixes it.", ""]
    for key, letter, head, intro in AREAS:
        out += [f"## {letter}. {head} ({n[key]})", ""]
        if intro:
            out += [intro, ""]
        for k, b in enumerate(sorted((b for b in bugs if b["Area"] == key),
                                     key=lambda b: (int(b["Rank"]), num(b["id"]), b["title"])), 1):
            ids = [b["id"]] + sorted(partners.get(b["id"], []), key=num)
            out += [f"**{letter}{k}. {b['title']}.** {' '.join(b['text'])}", "",
                    " ".join([f"*Known:* {b['Known']}"] + ([f"*Effect:* {b['Effect']}"] if "Effect" in b else [])
                             + [f"*Step:* {b['Step']}", f"*Item:* {', '.join(ids)}."]), ""]
    return "\n".join(out).rstrip("\n") + "\n"


def main(argv, root=os.path.dirname(os.path.dirname(HERE))):
    out_path = os.path.join(root, "docs", "known_bugs.md")
    bugs, partners, faults = collect(root)
    text = "" if faults else render(bugs, partners)
    if "--check" in argv and not faults:
        have = open(out_path, encoding="utf-8", newline="").read().replace("\r\n", "\n") if os.path.isfile(out_path) else None
        if have != text:
            faults.append("docs/known_bugs.md is not what the register gives now: run the tool without --check")
    if faults:
        print(f"KNOWN BUGS: FAIL ({len(faults)})")
        for f in faults:
            print("  " + f)
        return 1
    if "--check" not in argv:
        with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
    print(f"KNOWN BUGS: PASS, {len(bugs)} bugs")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
