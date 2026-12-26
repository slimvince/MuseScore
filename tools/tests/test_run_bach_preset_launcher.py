#!/usr/bin/env python3
"""
test_run_bach_preset_launcher.py — run_bach_preset._run_batch_analyze, the one launch of batch_analyze
the Python tools use (fix plan run 7, piece L; pass 2's H-7.8-18).

  1. the launch stops after 120 seconds unless the caller gives its own allowance (the process start is
     replaced by a stand-in);
  2. a run the real program refuses is reported as failed, and the program's error reaches the caller's
     diagnostic stream; so is a score that does not exist. Nothing is analyzed: the program refuses an
     option it does not know before it looks for the score.

Run (BATCH_ANALYZE names the program; without it run_bach_preset's search, and with none found the
second part is skipped):
    cd C:\\s\\MS && python -m unittest tools.tests.test_run_bach_preset_launcher -v
"""
from __future__ import annotations

import contextlib
import io
import os
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import run_bach_preset as rbp                 # noqa: E402


class TheLauncherTakesATimeout(unittest.TestCase):
    def _timeouts(self, **kw):
        seen = []

        def run(cmd, **k):
            seen.append(k.get("timeout"))
            return types.SimpleNamespace(returncode=0, stderr=b"")

        with tempfile.TemporaryDirectory() as td, \
                mock.patch("platform.system", lambda: "Windows"), \
                mock.patch.object(rbp.subprocess, "run", run), \
                contextlib.redirect_stderr(io.StringIO()):
            ok = rbp._run_batch_analyze(Path(td) / "x.exe", Path(td) / "s.xml",
                                        Path(td) / "o.json", "Baroque", **kw)
        self.assertTrue(ok)
        return seen

    def test_default_and_given(self):
        self.assertEqual(self._timeouts(), [120])
        self.assertEqual(self._timeouts(timeout=180), [180])


class TheRealProgramsErrorIsReported(unittest.TestCase):
    def setUp(self):
        self.exe = rbp._find_batch_analyze(os.environ.get("BATCH_ANALYZE"))
        if self.exe is None:
            self.skipTest("batch_analyze is not built")
        self.exe = self.exe.resolve()

    def _error(self, extra_args):
        diag = io.StringIO()
        with tempfile.TemporaryDirectory() as td, contextlib.redirect_stderr(io.StringIO()):
            ok = rbp._run_batch_analyze(self.exe, Path(td) / "no_such_score.mscx", Path(td) / "o.json",
                                        "Standard", diag_fh=diag, extra_args=extra_args)
        self.assertFalse(ok)
        return diag.getvalue()

    def test_a_refused_option(self):
        self.assertIn("unknown option '--no-such-option'", self._error("--no-such-option"))

    def test_a_score_that_does_not_exist(self):
        self.assertIn("failed to load score", self._error(""))


if __name__ == "__main__":
    unittest.main()
