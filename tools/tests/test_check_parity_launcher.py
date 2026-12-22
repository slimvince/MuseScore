#!/usr/bin/env python3
"""
test_check_parity_launcher.py — tools/check_parity.py and tools/run_bach_preset.py (fix plan run 7,
piece L; pass 2's H-7.8-18): check_parity launches batch_analyze through run_bach_preset's
launcher, not through a copy.

check_parity ran the executable itself (no Git Bash route, no offscreen Qt platform), a copy of
run_bach_preset._run_batch_analyze that had drifted. Now it calls that launcher with
"--dump-regions <mode>" and its own 180-second allowance, which the launcher takes as its timeout
(default 120 s, unchanged for every other caller); a failure raises with the run's stderr.

No executable is run: the launcher is replaced by a stand-in, or the process start is.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_check_parity_launcher -v
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import check_parity as cp                     # noqa: E402
import run_bach_preset as rbp                 # noqa: E402


def _no_process(*_a, **_k):
    raise AssertionError("a process was started: not run_bach_preset's (replaced) launcher")


class CheckParityUsesTheSharedLauncher(unittest.TestCase):
    def test_dump_mode_and_timeout_reach_the_launcher(self):
        calls = []

        def launch(exe, xml_path, out_path, preset, diag_fh=None, extra_args="", timeout=None):
            calls.append((exe, preset, extra_args, timeout))
            Path(out_path).write_text(json.dumps({"regions": [{"startTick": 0}]}), encoding="utf-8")
            return True

        with tempfile.TemporaryDirectory() as td, \
                mock.patch.object(rbp, "_run_batch_analyze", launch), \
                mock.patch("subprocess.run", _no_process):
            got = cp._run_batch_analyze(Path("x.exe"), Path("s.mscx"), Path(td) / "n.json",
                                        "Standard", "notation")
        self.assertEqual(got, {"regions": [{"startTick": 0}]})
        self.assertEqual(calls, [(Path("x.exe"), "Standard", "--dump-regions notation", 180)])

    def test_a_failure_raises_with_the_stderr(self):
        def launch(exe, xml_path, out_path, preset, diag_fh=None, extra_args="", timeout=None):
            diag_fh.write("failed to load score\n")
            return False

        with tempfile.TemporaryDirectory() as td, \
                mock.patch.object(rbp, "_run_batch_analyze", launch), \
                mock.patch("subprocess.run", _no_process):
            with self.assertRaises(RuntimeError) as cm:
                cp._run_batch_analyze(Path("x.exe"), Path("s.mscx"), Path(td) / "b.json",
                                      "Standard", "batch")
        self.assertIn("mode 'batch'", str(cm.exception))
        self.assertIn("failed to load score", str(cm.exception))


class TheLauncherTakesATimeout(unittest.TestCase):
    def _timeouts(self, **kw):
        seen = []

        def run(cmd, **k):
            seen.append(k.get("timeout"))
            return types.SimpleNamespace(returncode=0, stderr=b"")

        with tempfile.TemporaryDirectory() as td, \
                mock.patch.object(rbp.subprocess, "run", run), \
                contextlib.redirect_stderr(io.StringIO()):
            ok = rbp._run_batch_analyze(Path(td) / "x.exe", Path(td) / "s.xml",
                                        Path(td) / "o.json", "Baroque", **kw)
        self.assertTrue(ok)
        return seen

    def test_default_and_given(self):
        self.assertEqual(self._timeouts(), [120])
        self.assertEqual(self._timeouts(timeout=180), [180])


if __name__ == "__main__":
    unittest.main()
