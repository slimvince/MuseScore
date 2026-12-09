#!/usr/bin/env python3
"""The size caps of R10: CLAUDE.md at most 200 lines, records/cowork/progress.md at most 10,000 bytes.

THE RULING.  R10 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md`,
ruled "A" by the user on 2026-12-09 at 08:09 (`records/cowork/rulings/cowork_rulings_log.md`, the
entry of that time): a check script fails when `CLAUDE.md` passes 200 lines or
`records/cowork/progress.md` passes 10,000 bytes, and it runs among the first checks of every
Claude Code landing.  This file is that script.  No algorithm of the analysis is touched by it.

WHAT IS MEASURED, AND HOW.
  * `CLAUDE.md`: its number of lines, counted on the file as it stands on disk as the number of
    line-feed bytes, plus one when the file is not empty and its last byte is not a line feed.
    A carriage return before a line feed (the working tree keeps CRLF line ends for this file)
    changes nothing in this count.
  * `records/cowork/progress.md`: its size in bytes on disk.  A copy with CRLF line ends would be
    larger on disk than its git blob; the cap is applied to the bytes on disk, as stored.
  * A file at its cap passes; a file past its cap fails.  A file that is missing fails, because
    the cap cannot be checked on it.

WHAT IT DOES NOT CHECK.  Any other file; whether the text is good; and R10's written part, that a
new standing rule names the rule it replaces.  It decides nothing and writes nothing.

Run:
    python tools/audit/size_cap_check.py
    python tools/audit/size_cap_check.py --root <folder>
The second form applies the same caps to the same two relative paths under another folder; it
exists so the check can be established on test copies.  Exit 0 when both files are within their
caps; exit 1 otherwise.
"""
from __future__ import annotations

import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

sys.path.insert(0, HERE)
from output_encoding import use_utf8_output      # noqa: E402  (path set above)

use_utf8_output()

CLAUDE_MD = "CLAUDE.md"
CLAUDE_MD_MAX_LINES = 200
PROGRESS_MD = "records/cowork/progress.md"
PROGRESS_MD_MAX_BYTES = 10000


def count_lines(data: bytes) -> int:
    """Line-feed bytes, plus one for a last line that has no line feed."""
    n = data.count(b"\n")
    if data and not data.endswith(b"\n"):
        n += 1
    return n


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=ROOT)
    args = ap.parse_args(argv)
    root = os.path.abspath(args.root)

    ok = True

    path = os.path.join(root, CLAUDE_MD)
    if not os.path.isfile(path):
        print(f"{CLAUDE_MD}: MISSING, cap {CLAUDE_MD_MAX_LINES} lines; cannot be checked")
        ok = False
    else:
        with open(path, "rb") as fh:
            lines = count_lines(fh.read())
        within = lines <= CLAUDE_MD_MAX_LINES
        ok = ok and within
        print(f"{CLAUDE_MD}: {lines} lines, cap {CLAUDE_MD_MAX_LINES}: "
              f"{'within the cap' if within else 'PAST THE CAP'}")

    path = os.path.join(root, *PROGRESS_MD.split("/"))
    if not os.path.isfile(path):
        print(f"{PROGRESS_MD}: MISSING, cap {PROGRESS_MD_MAX_BYTES} bytes; cannot be checked")
        ok = False
    else:
        size = os.path.getsize(path)
        within = size <= PROGRESS_MD_MAX_BYTES
        ok = ok and within
        print(f"{PROGRESS_MD}: {size} bytes, cap {PROGRESS_MD_MAX_BYTES}: "
              f"{'within the cap' if within else 'PAST THE CAP'}")

    print("SIZE CAPS: PASS" if ok else "SIZE CAPS: FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
