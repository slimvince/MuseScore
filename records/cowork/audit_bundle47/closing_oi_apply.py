#!/usr/bin/env python3
"""Write the closing run's open-items rows OI-386 to OI-397 and the note on OI-131 (the audit's portions 4 to 7, 2026-12-21).

Written 2026-12-21 by the Cowork side. It takes the rows and detail files verbatim from
records/cowork/audit_bundle47/closing_oi_rows_2026_12_21.md (Block R, the Block D template and its table, and the
OI-131 note), replaces `<RUN>` by the closing run's instruction path and `<K3>` by --k3, and nothing else, and writes:
  OPEN_ITEMS.md            the twelve index rows, inserted in order on the lines after the row `| OI-385 |`;
  open_items/OI-<n>.md     twelve new detail files (n 386 to 397), each ending in one line feed;
  open_items/OI-131.md     the note appended at its end, after one blank line.
Line feeds only. It refuses (exit 2, nothing written) unless: OPEN_ITEMS.md has exactly one row `| OI-385 |` and no row
OI-386 or later (nor OPEN_ITEMS_ARCHIVE.md); no open_items/OI-386.md to OI-397.md exists; OI-131.md exists and does not
already carry the note; --k3 is one line, not empty, with no `|`; the rows file gives twelve rows and twelve table lines.

Run, from the repository's root:
    python -I records/cowork/audit_bundle47/closing_oi_apply.py --repo . --k3 "<K3's result line>"
    (--dry-run prints what it would write and writes nothing)
EXIT STATUS: 0 written; 2 refused.
"""
import argparse
import os
import re
import sys

RUN = "records/cc/instructions/cc_instruction_audit_bundle47_closing_2026_12_21.md"
SRC = "records/cowork/audit_bundle47/closing_oi_rows_2026_12_21.md"
IDS = list(range(386, 398))


def refuse(msg):
    print("closing_oi_apply: REFUSED: " + msg, file=sys.stderr)
    sys.exit(2)


def read(path):
    with open(path, "rb") as f:
        return f.read().decode("utf-8")


def fenced_blocks(text):
    return re.findall(r"^```\n(.*?)^```$", text, flags=re.S | re.M)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--k3", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    k3 = a.k3.strip()
    if not k3 or "\n" in k3 or "\r" in k3 or "|" in k3:
        refuse("--k3 must be one non-empty line without `|`")
    src = read(os.path.join(a.repo, SRC)).replace("\r\n", "\n")
    blocks = fenced_blocks(src)
    if len(blocks) != 3:
        refuse("the rows file should hold three fenced blocks (Block R, Block D, the note), found %d" % len(blocks))
    block_r, block_d, note = blocks
    rows = [l for l in block_r.split("\n") if l.strip()]
    if [re.match(r"^\| OI-(\d+) \|", l).group(1) if re.match(r"^\| OI-(\d+) \|", l) else None for l in rows] != \
            [str(i) for i in IDS]:
        refuse("Block R must be the twelve rows OI-386 to OI-397, in order")
    table = {}
    for l in src.split("\n"):
        m = re.match(r"^\| (\d{3}) \| (\d+) \| (.*?) \| (.*) \|$", l)
        if m and int(m.group(1)) in IDS:
            table[int(m.group(1))] = (m.group(2), m.group(3), m.group(4))
    if sorted(table) != IDS:
        refuse("the Block D table must have one line for each of OI-386 to OI-397")

    def fill(s):
        return s.replace("<RUN>", RUN).replace("<K3>", k3)

    oi = os.path.join(a.repo, "OPEN_ITEMS.md")
    index = read(oi)
    if "\r" in index:
        refuse("OPEN_ITEMS.md holds carriage returns")
    lines = index.split("\n")
    at = [k for k, l in enumerate(lines) if l.startswith("| OI-385 |")]
    if len(at) != 1:
        refuse("OPEN_ITEMS.md must have exactly one row OI-385 (found %d)" % len(at))
    later = re.compile(r"^\| OI-(38[6-9]|39\d|[4-9]\d\d|\d{4,}) ")
    for name in ("OPEN_ITEMS.md", "OPEN_ITEMS_ARCHIVE.md"):
        p = os.path.join(a.repo, name)
        if os.path.exists(p) and any(later.match(l) for l in read(p).split("\n")):
            refuse("%s already has a row OI-386 or later" % name)
    for i in IDS:
        if os.path.exists(os.path.join(a.repo, "open_items", "OI-%d.md" % i)):
            refuse("open_items/OI-%d.md exists" % i)
    p131 = os.path.join(a.repo, "open_items", "OI-131.md")
    if not os.path.exists(p131):
        refuse("open_items/OI-131.md is missing")
    t131 = read(p131)
    note_text = fill(note.rstrip("\n"))
    if "Note 2026-12-21" in t131:
        refuse("open_items/OI-131.md already carries the note")
    if "\r" in t131:
        refuse("open_items/OI-131.md holds carriage returns")

    new_lines = lines[:at[0] + 1] + [fill(r) for r in rows] + lines[at[0] + 1:]
    writes = {oi: "\n".join(new_lines)}
    for i in IDS:
        item, title, body = table[i]
        text = block_d.replace("<n>", str(i)).replace("<TITLE>", title).replace("<BODY>", body)
        text = text.replace("<i>", item)
        writes[os.path.join(a.repo, "open_items", "OI-%d.md" % i)] = fill(text.rstrip("\n")) + "\n"
    writes[p131] = t131.rstrip("\n") + "\n\n" + note_text + "\n"
    added = [fill(r) for r in rows] + [writes[p] for p in writes if p != oi]
    for t in added:
        if re.search(r"<RUN>|<K3>|<n>|<TITLE>|<BODY>|<i>", t):
            refuse("a placeholder is left in the text written")
    if a.dry_run:
        for p, t in writes.items():
            print("=== %s (%d bytes)" % (os.path.relpath(p, a.repo), len(t.encode("utf-8"))))
        return 0
    for p, t in writes.items():
        with open(p, "wb") as f:
            f.write(t.encode("utf-8"))
    print("closing_oi_apply: wrote OPEN_ITEMS.md (12 rows after OI-385), open_items/OI-386.md to OI-397.md, "
          "and the note on open_items/OI-131.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
