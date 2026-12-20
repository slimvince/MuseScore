#!/usr/bin/env python3
"""p4_rows_bundle47.py: the rows the P4 run of the audit's portions 4 to 7 counts, and their populations (shared by
the run's driver runner, merge and check scripts; written 2026-12-20).

The rows (kind `branches`):
  src    rows of the row list tools/audit/specaudit/bundle47_rows.csv in a C++ file under src/, and the catch-up
         rows of part `unit` (tools/audit/specaudit/bundle47_catchup_rows.csv): populations A (the Bach chorales)
         and B (the large scores), both through the in-app test driver, and D (the drivers of drivers.csv, through
         the counter compiled into batch_analyze);
  tool   rows of the row list in a C++ file under tools/ (tools/batch_analyze.cpp): population D;
  py     rows of the row list in a Python file: population D (p4_pybranch.py).
The catch-up rows of parts moved and back are rows of the row list already (counted under their address there);
the 121 rows of emitImplodedChordTrack that part moved takes from the third portion were counted by that portion's
P4 (commit c4a3ad6ec3, its fires.csv) on code unchanged since, and are not counted again.
"""
import csv
import io
import subprocess

ROWS = "tools/audit/specaudit/bundle47_rows.csv"
CROWS = "tools/audit/specaudit/bundle47_catchup_rows.csv"
POPS = {"src": ("A", "B", "D"), "tool": ("D",), "py": ("D",)}


def _read(repo, commit, path):
    if commit:
        r = subprocess.run(["git", "-C", repo, "show", "%s:%s" % (commit, path)], capture_output=True)
        if r.returncode != 0:
            raise RuntimeError("git show %s:%s failed" % (commit, path))
        return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
    with open("%s/%s" % (repo, path), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def p4_rows(repo, commit=None):
    """address -> (group, file, line, n), in the lists' order."""
    out = {}
    rows = [r for r in _read(repo, commit, ROWS) if r["kind"] == "branches"]
    rows += [r for r in _read(repo, commit, CROWS) if r["kind"] == "branches" and r["part"] == "unit"]
    for r in rows:
        f = r["file"]
        g = "py" if f.endswith(".py") else ("src" if f.startswith("src/") else "tool")
        out["%s:%s:branches:%s" % (f, r["line"], r["n"])] = (g, f, int(r["line"]), int(r["n"]))
    return out
