#!/usr/bin/env python3
"""
test_open_items_split_baseline_reference.py — `open_items_split_check.py --split-baseline` refuses,
before any work, to overwrite its committed report (open_items/split_reconciliation.json, the
record that the 2026-07-26 register split lost and added nothing) unless --update-reference is
given (OI-391's rule). The default living mode is unchanged.

The report paths are redirected to a temporary folder and the work is replaced by stand-ins, so no
tracked file is touched and git is not read. A stand-in that raises proves the refusal comes
before any work.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_open_items_split_baseline_reference -v
"""
from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import open_items_split_check as oisc       # noqa: E402


def _must_not_run(*_a, **_k):
    raise AssertionError("work started before the overwrite guard")


class SplitBaselineRefusesItsReport(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.addCleanup(self._td.cleanup)
        self.report = Path(self._td.name) / "split_reconciliation.json"

    def _main(self, argv):
        with mock.patch.object(sys, "argv", ["open_items_split_check.py", *argv]), \
                contextlib.redirect_stdout(io.StringIO()):
            return oisc.main()

    def test_refused_before_any_work_while_the_report_exists(self):
        self.report.write_text("old", encoding="utf-8")
        with mock.patch.object(oisc, "REPORT_PATH", str(self.report)), \
                mock.patch.object(oisc, "read_presplit_rows", _must_not_run), \
                mock.patch.object(oisc, "run_living", _must_not_run):
            with self.assertRaises(SystemExit) as cm:
                self._main(["--split-baseline"])
        self.assertIn("REFUSED", str(cm.exception))
        self.assertIn("--update-reference", str(cm.exception))
        self.assertEqual(self.report.read_text(encoding="utf-8"), "old")

    def test_runs_with_the_option(self):
        self.report.write_text("old", encoding="utf-8")
        ran = []
        with mock.patch.object(oisc, "REPORT_PATH", str(self.report)), \
                mock.patch.object(oisc, "run_split_baseline", lambda args: ran.append(args) or 0), \
                mock.patch.object(oisc, "run_living", _must_not_run):
            self.assertEqual(self._main(["--split-baseline", "--update-reference"]), 0)
        self.assertEqual(len(ran), 1)

    def test_living_mode_is_not_refused(self):
        self.report.write_text("old", encoding="utf-8")
        ran = []
        with mock.patch.object(oisc, "REPORT_PATH", str(self.report)), \
                mock.patch.object(oisc, "run_split_baseline", _must_not_run), \
                mock.patch.object(oisc, "run_living", lambda args: ran.append(args) or 0):
            self.assertEqual(self._main([]), 0)
        self.assertEqual(len(ran), 1)


if __name__ == "__main__":
    unittest.main()
