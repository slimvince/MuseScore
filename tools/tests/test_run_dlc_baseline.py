#!/usr/bin/env python3
"""
test_run_dlc_baseline.py — tools/run_dlc_baseline.py scores one analysis, the joint one (fix plan run 13,
piece K):

  1. a corpus's record names the analysis its files report, and only what the run itself wrote is scored;
  2. with --skip-cpp, a folder whose files are all, or partly, another analysis's is not scored, and the
     run ends with exit code 1.

No program is run and no annotation is read: the launch and the scorer are replaced by stand-ins.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_run_dlc_baseline -v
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

import run_bach_preset as rbp                 # noqa: E402
import run_dlc_baseline as dlc                # noqa: E402


class OneAnalysisIsScored(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        (self.tmp / "dcml" / "c" / "MS3").mkdir(parents=True)
        (self.tmp / "dcml" / "c" / "MS3" / "s1.mscx").write_text("", encoding="utf-8")
        self.folder = self.tmp / "out" / "c"
        self.folder.mkdir(parents=True)
        self.launched = 0
        self.scored = []

    def _write(self, name, analysis_path):
        (self.folder / f"{name}.ours.json").write_text(json.dumps({"analysisPath": analysis_path}),
                                                       encoding="utf-8")

    def _run(self, *args):
        def one(_exe, mscx, *_rest):
            self.launched += 1
            self._write(mscx.stem, "joint")
            return True

        def score(out_dir, _hdir):
            self.scored.append(sorted(p.name for p in out_dir.glob("*.ours.json")))

        err, code = io.StringIO(), 0
        with mock.patch.object(sys, "argv", ["x", "--corpora", "c", *args]), \
                mock.patch.object(dlc, "_DCML", self.tmp / "dcml"), \
                mock.patch.object(dlc, "_OUT_ROOT", self.tmp / "out"), \
                mock.patch.object(dlc, "_find_batch_analyze", lambda: Path("ba.exe")), \
                mock.patch.object(dlc, "_run_one", one), \
                mock.patch.object(dlc.crn, "score_corpus", score), \
                contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            try:
                dlc.main()
            except SystemExit as exc:
                code = exc.code
        rec = json.loads((self.tmp / "out" / "results.json").read_text(encoding="utf-8"))["c"]
        return code, rec, err.getvalue()

    def test_the_record_names_the_analysis(self):
        self._write("left_by_another_run", "batch")
        code, rec, err = self._run()
        self.assertEqual((code, self.launched, rec["inference_arm"]), (0, 1, rbp.ARM_JOINT), err)
        self.assertEqual(self.scored, [["s1.ours.json"]], "only what this run wrote is scored")

    def test_files_of_another_analysis_are_not_scored(self):
        for left, observed in ((("s1", "batch"),), rbp.ARM_LEGACY), \
                              ((("s1", "joint"), ("s2", "batch")), rbp.ARM_MIXED):
            with self.subTest(observed=observed):
                self.scored = []
                for name, path in left:
                    self._write(name, path)
                code, rec, err = self._run("--skip-cpp")
                self.assertEqual((code, self.launched, self.scored, rec["inference_arm"]),
                                 (1, 0, [], observed), err)
                self.assertNotIn("root_agree_pct", rec)


if __name__ == "__main__":
    unittest.main()
