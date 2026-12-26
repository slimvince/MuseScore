#!/usr/bin/env python3
"""
test_run_bach_preset_arm.py — tools/run_bach_preset.py (fix plan run 12, piece T): the arm a run asks for.

  1. without a flag, and with --joint-inference, the run asks for the joint arm;
  2. an output of the other arm stops the run.

batch_analyze is not run: its launch is replaced by one that writes a made-up output, in this process.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_run_bach_preset_arm -v
"""
from __future__ import annotations

import concurrent.futures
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


class TheArmARunAsksFor(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.corpus = self.dir / "corpus"
        self.corpus.mkdir()
        (self.corpus / "a.xml").write_text("x", encoding="utf-8")
        (self.corpus / "a.music21.json").write_text('{"regions": []}', encoding="utf-8")
        self.out = self.dir / "out"
        self.launched = []

    def _run(self, flags, writes):
        """main() with these flags, the launch writing an output of the arm `writes`: (exit, manifest, stderr)."""
        def launch(exe, xml_path, out_path, preset, diag_fh=None, extra_args="", timeout=120):
            self.launched.append(extra_args)
            Path(out_path).write_text(json.dumps({"analysisPath": writes, "regions": []}), encoding="utf-8")
            return True

        argv = ["run_bach_preset.py", "--corpus-dir", str(self.corpus), "--output-dir", str(self.out)] + flags
        err = io.StringIO()
        code = 0
        with mock.patch.object(sys, "argv", argv), \
                mock.patch.object(rbp, "_run_batch_analyze", launch), \
                mock.patch.object(rbp, "_find_batch_analyze", lambda hint: Path("made_up.exe")), \
                mock.patch.object(rbp, "_write_report", lambda *a, **k: Path("no_report")), \
                mock.patch.object(concurrent.futures, "ProcessPoolExecutor", concurrent.futures.ThreadPoolExecutor), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
            try:
                rbp.main()
            except SystemExit as exc:
                code = exc.code
        manifest = self.out / rbp.MANIFEST_NAME
        return code, json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else None, err.getvalue()

    def test_no_flag_asks_for_the_joint_arm(self):
        code, manifest, err = self._run([], "joint")
        self.assertEqual((code, manifest["inference_arm_requested"]), (0, rbp.ARM_JOINT), err)
        self.assertEqual(self.launched, [""])

    def test_joint_inference_is_still_accepted(self):
        code, manifest, err = self._run(["--joint-inference", "D"], "joint")
        self.assertEqual((code, manifest["inference_arm_requested"]), (0, rbp.ARM_JOINT), err)
        self.assertEqual(self.launched, ["--joint-inference D"])

    def test_the_other_arm_in_the_output_stops_the_run(self):
        code, _, err = self._run([], "batch")
        self.assertEqual(code, 1)
        self.assertIn("INFERENCE-ARM FAULT", err)


if __name__ == "__main__":
    unittest.main()
