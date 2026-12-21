#!/usr/bin/env python3
"""The form check of the closing run's review batch 4.C2 (the audit's portions 4 to 7, closing run, 2026-12-21).

Written 2026-12-21. It is the second pass's check records/cowork/audit_bundle47/bundle47_pass2_check.py, run unchanged
as for a catch-up review batch, pointed at the closing row list tools/audit/specaudit/bundle47_closing_rows.csv and the
closing blind tables tools/audit/specaudit/bundle47_closing/4.C2/. A hit's covered_by may also name a finding of any
catch-up blind batch (tools/audit/specaudit/bundle47_catchup/<p>.C1/findings.csv, p 1 to 7). Hits are H-4.C2-<n>.

Run, from anywhere:
    python3 -I closing_pass2_check.py --repo <repository folder> --commit <commit> --piece 4.C2 --out <folder>

EXIT STATUS: as bundle47_pass2_check.py (0 no problem, 1 problems, 2 usage or input error).
"""
import importlib.util
import os
import re
import sys

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("bundle47_pass2_check", os.path.join(here, "bundle47_pass2_check.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.CROWS = "tools/audit/specaudit/bundle47_closing_rows.csv"
m.CBLIND = "tools/audit/specaudit/bundle47_closing/%s/%s.csv"
m.BATCH = re.compile(r"^(4)\.(C2)$")
m.FREF = re.compile(r"^F-[1-7]\.(?:\d+|S|C1|C2)-\d+$")


class _Piece(str):
    """The batch name 4.C2, read by the second pass's loader as a catch-up batch (its test is `endswith(".C1")`)."""

    def endswith(self, suffix, *args):
        if suffix == ".C1":
            return True
        return str.endswith(self, suffix, *args)

    __hash__ = str.__hash__


_load = m.load


def _load_closing(repo, commit, piece):
    mine, verdict, family, finding_ids, batches = _load(repo, commit, _Piece(piece))
    for p in range(1, 8):
        for r in m.csv_at(repo, commit, "tools/audit/specaudit/bundle47_catchup/%d.C1/findings.csv" % p):
            finding_ids.add(r["finding"])
    return mine, verdict, family, finding_ids, batches


m.load = _load_closing

if __name__ == "__main__":
    for i, a in enumerate(sys.argv):
        if a == "--piece" and i + 1 < len(sys.argv) and sys.argv[i + 1] != "4.C2":
            print("closing_pass2_check: --piece must be 4.C2", file=sys.stderr)
            sys.exit(2)
    sys.exit(m.main())
