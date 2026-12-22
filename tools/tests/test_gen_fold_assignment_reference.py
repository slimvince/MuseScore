#!/usr/bin/env python3
"""
test_gen_fold_assignment_reference.py — `gen_fold_assignment.py` refuses, before any work, to write
its default output (the committed tools/joint_estimator/fold_assignment.json) while that file exists,
unless --update-reference is given (OI-391's rule, as tests/test_joint_reference_writers.py tests the
other joint reference generators). A path given with --out is written as before.

Every output path is a temporary file (ART_PATH is redirected), and the coverage enumeration is
replaced by a stand-in: no corpus, score or When in Rome file is read and no tracked file is
touched. A stand-in that raises proves the refusal comes before any work.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_gen_fold_assignment_reference -v
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))
sys.path.insert(0, str(_TOOLS_DIR / "joint_estimator"))

import gen_fold_assignment as GFA             # noqa: E402


def _must_not_run(*_a, **_k):
    raise AssertionError("work started before the overwrite guard")


def _fake_coverage():
    covered = ["s1", "s2"]
    stem_wir = {"s1": "/made-up/001/analysis.txt", "s2": "/made-up/002/analysis.txt"}
    stem_dur = {"s1": 1920, "s2": 960}
    diag = {"total_ours_files": 2, "empty_ours": 0, "no_wir": 0, "wir_parse_fail": 0,
            "wir_left_out": 0, "wir_left_out_stems": [], "covered": 2}
    return covered, stem_wir, stem_dur, diag


class GenFoldAssignmentRefusesTheReference(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.addCleanup(self._td.cleanup)
        self.tmp = Path(self._td.name)
        self.art = self.tmp / "fold_assignment.json"

    def _main(self, argv):
        with mock.patch.object(sys, "argv", ["gen_fold_assignment.py", *argv]), \
                contextlib.redirect_stdout(io.StringIO()):
            return GFA.main()

    def _stubs(self, coverage):
        return [mock.patch.object(GFA, "ART_PATH", self.art, create=True),
                mock.patch.object(GFA, "enumerate_coverage", coverage),
                mock.patch.object(GFA, "_rel", lambda p: Path(p).as_posix()),
                mock.patch.object(GFA, "_git_head", lambda: "h")]

    def test_refused_before_any_work_while_the_default_output_exists(self):
        self.art.write_text("old", encoding="utf-8")
        with contextlib.ExitStack() as st:
            for p in self._stubs(_must_not_run):
                st.enter_context(p)
            with self.assertRaises(SystemExit) as cm:
                self._main([])
        self.assertIn("REFUSED", str(cm.exception))
        self.assertIn("--update-reference", str(cm.exception))
        self.assertEqual(self.art.read_text(encoding="utf-8"), "old")

    def test_written_with_the_option(self):
        self.art.write_text("old", encoding="utf-8")
        with contextlib.ExitStack() as st:
            for p in self._stubs(_fake_coverage):
                st.enter_context(p)
            self._main(["--update-reference"])
        out = json.loads(self.art.read_text(encoding="utf-8"))
        self.assertEqual(out["coverage_count"], 2)
        self.assertEqual(sorted(out["stem_index"]), ["s1", "s2"])

    def test_written_when_the_default_output_is_absent(self):
        with contextlib.ExitStack() as st:
            for p in self._stubs(_fake_coverage):
                st.enter_context(p)
            self._main([])
        self.assertEqual(json.loads(self.art.read_text(encoding="utf-8"))["coverage_count"], 2)

    def test_another_path_is_written_without_the_option(self):
        self.art.write_text("old", encoding="utf-8")
        other = self.tmp / "elsewhere.json"
        other.write_text("old", encoding="utf-8")
        with contextlib.ExitStack() as st:
            for p in self._stubs(_fake_coverage):
                st.enter_context(p)
            self._main(["--out", str(other)])
        self.assertEqual(json.loads(other.read_text(encoding="utf-8"))["coverage_count"], 2)
        self.assertEqual(self.art.read_text(encoding="utf-8"), "old")


if __name__ == "__main__":
    unittest.main()
