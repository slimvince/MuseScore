#!/usr/bin/env python3
"""The form check of the closing run's blind batch 4.C2 (the audit's portions 4 to 7, closing run, 2026-12-21).

Written 2026-12-21. It is the blind pass's form check records/cowork/audit_bundle47/bundle47_check.py (verified on
thirty batches and, through bundle47_catchup_check.py, on seven catch-up batches), run unchanged on the closing row list
tools/audit/specaudit/bundle47_closing_rows.csv: the seven rows of pickPeaks and phraseBoundaryTicks
(phraseboundaryview.cpp:257 and :461) that the catch-up row list missed (the adjudication of 2026-12-21, §4 item 4).

Run, from anywhere:
    python3 -I closing_blind_check.py --repo <repository folder> --commit <commit> --batch 4.C2 --out <output folder>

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
m.ROWS = "tools/audit/specaudit/bundle47_closing_rows.csv"
m.BATCH = re.compile(r"^(4)\.(C2)$")

if __name__ == "__main__":
    for i, a in enumerate(sys.argv):
        if a == "--batch" and i + 1 < len(sys.argv) and not m.BATCH.match(sys.argv[i + 1]):
            print("closing_blind_check: --batch must be 4.C2", file=sys.stderr)
            sys.exit(2)
    sys.exit(m.main())
