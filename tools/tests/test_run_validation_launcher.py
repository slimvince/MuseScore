#!/usr/bin/env python3
"""
test_run_validation_launcher.py — tools/run_validation.py (fix plan run 7, piece L; pass 2's
H-7.14-25, H-7.14-26): batch_analyze is found and launched by run_bach_preset's helpers, not by
copies of them.

run_validation carried its own executable search (relative to the working folder), path
converters, Git Bash search and launcher (no offscreen Qt platform, its own 120-second timeout and
200-character failure cut), copies of run_bach_preset's that had drifted. Now step 2 calls
run_bach_preset._run_batch_analyze and the search is run_bach_preset._find_batch_analyze.

No executable is run and no corpus is read: run_bach_preset's launcher is replaced by a recorder,
and any process start fails the test.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_run_validation_launcher -v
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

import run_bach_preset as rbp                 # noqa: E402
import run_validation as rv                   # noqa: E402


def _no_process(*_a, **_k):
    raise AssertionError("a process was started: not run_bach_preset's (replaced) launcher")


class StepTwoUsesTheSharedLauncher(unittest.TestCase):
    def test_run_full_launches_through_run_bach_preset(self):
        calls = []

        def record(exe, xml_path, out_path, preset, *a, **k):
            calls.append((exe, Path(xml_path).name, Path(out_path).name, preset))
            return False

        with tempfile.TemporaryDirectory() as td:
            corpus = Path(td) / "corpus"
            corpus.mkdir()
            (corpus / "a.xml").write_text("x", encoding="utf-8")
            with mock.patch.object(rbp, "_run_batch_analyze", record), \
                    mock.patch("subprocess.run", _no_process), \
                    contextlib.redirect_stdout(io.StringIO()), \
                    contextlib.redirect_stderr(io.StringIO()):
                rv.run_full(Path(td), Path("made_up_batch_analyze.exe"), skip_music21=True,
                            skip_cpp=False, preset="Jazz")
        self.assertEqual(calls, [(Path("made_up_batch_analyze.exe"), "a.xml", "a.ours.json", "Jazz")])


class TheSearchIsRunBachPresets(unittest.TestCase):
    def test_search_delegates_and_warns_on_a_missing_hint(self):
        sentinel = Path("found_by_run_bach_preset.exe")
        err = io.StringIO()
        with mock.patch.object(rbp, "_find_batch_analyze", lambda hint: sentinel), \
                contextlib.redirect_stderr(err):
            self.assertIs(rv._find_batch_analyze(None), sentinel)
            self.assertIs(rv._find_batch_analyze("no/such/batch_analyze.exe"), sentinel)
        self.assertIn("not found", err.getvalue())

    def test_the_copies_are_gone(self):
        for name in ("_run_batch_analyze", "_to_unix_path", "_to_win_path", "_find_git_bash"):
            with self.subTest(helper=name):
                self.assertFalse(hasattr(rv, name))


if __name__ == "__main__":
    unittest.main()
