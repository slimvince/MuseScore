#!/usr/bin/env python3
"""The form check of one catch-up batch's blind verdicts (the audit's portions 4 to 7, paste 2).

Written 2026-12-20. It is the blind pass's form check records/cowork/audit_bundle47/bundle47_check.py (verified on
thirty batches), run unchanged on the catch-up row list tools/audit/specaudit/bundle47_catchup_rows.csv instead of
the row list: this file loads that check, points its row list at the catch-up rows, admits the catch-up batches
`<portion>.C1` (portion 1, 2 or 3 for the rows carried back to L1, L2 or L3; 4 to 7 as before; portion 1's home is
L0 and L1 both), and runs it. A row
batch's tables, rules and count lines are the blind pass's.

Run, from anywhere:
    python3 -I bundle47_catchup_check.py --repo <repository folder> --commit <commit> --batch <1.C1 ... 7.C1> --out <output folder>

EXIT STATUS: as bundle47_check.py (0 no problem, 1 problems, 2 usage or input error).
"""
import importlib.util
import os
import re
import sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("bundle47_check", os.path.join(here, "bundle47_check.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.ROWS = "tools/audit/specaudit/bundle47_catchup_rows.csv"
m.BATCH = re.compile(r"^([1-7])\.(C1)$")


class _HomeL0L1(str):
    """Portion 1 is L0 and L1: a 1.C1 row whose code answers to either stays home (its tag check WRONG:L0 or
    WRONG:L1 is not "away"), so it keeps a verdict."""

    def __eq__(self, other):
        return other in ("L0", "L1")

    def __ne__(self, other):
        return other not in ("L0", "L1")

    __hash__ = str.__hash__


m.HOMES = dict(m.HOMES, **{"1": _HomeL0L1("L1"), "2": "L2", "3": "L3"})

if __name__ == "__main__":
    for i, a in enumerate(sys.argv):
        if a == "--batch" and i + 1 < len(sys.argv) and not m.BATCH.match(sys.argv[i + 1]):
            print("bundle47_catchup_check: --batch must be <portion>.C1 for portions 1 to 7", file=sys.stderr)
            sys.exit(2)
    sys.exit(m.main())
