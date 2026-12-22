#!/usr/bin/env python3
"""
test_run_bach_preset_report.py — tools/run_bach_preset.py (fix plan run 6's K7-5, re-made in run 7
as piece R):

  1. the aggregate report records the manifest's inference arm and completeness verdict, the
     verdicts the run's two stops act on (pass 2's H-7.14-21);
  2. a score whose head cannot be read for the music21 version is named on stderr, not passed over
     in silence (H-7.14-18);
  3. --fullspine-no-override without --dump-fullspine is a usage error (H-7.14-24), raised while
     parsing, before any work;
  4. a guard (OI-409): run_bach_preset is the one home of the manifest's name and arm values, it
     imports nothing from characterise_bir_false, and the two modules import in either order (run
     6's K7-5 made them import each other).

No executable but Python is run and no corpus is read: the report is written into a temporary
folder from made-up figures, the usage error comes from argument parsing, and the guard imports the
two modules in fresh interpreters.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_run_bach_preset_report -v
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import run_bach_preset as rbp                 # noqa: E402


class TheReportCarriesTheStopsVerdicts(unittest.TestCase):
    def test_arm_and_completeness_are_in_the_report(self):
        manifest = {"complete": False, "inference_arm": "mixed",
                    "inference_arm_requested": "joint", "inference_arm_observed": "mixed"}
        with tempfile.TemporaryDirectory() as td:
            sp = rbp._write_report(Path(td), "Baroque", "20261222_000000", "abc1234",
                                   3, 4, 100, 80, 2.4, Path(td) / "out", manifest)
            rep = json.loads(Path(sp).read_text(encoding="utf-8"))
        self.assertEqual(Path(sp).name, "bach_baroque_20261222_000000.json")
        self.assertIs(rep["corpus_complete"], False)
        self.assertEqual(rep["inference_arm"], "mixed")
        self.assertEqual(rep["inference_arm_requested"], "joint")
        self.assertEqual(rep["inference_arm_observed"], "mixed")
        self.assertEqual(rep["aggregate"]["chord_identity_pct"], 80.0)
        self.assertEqual(rep["aggregate"]["mean_per_chorale_pct"], 80.0)
        self.assertEqual((rep["chorales_compared"], rep["chorales_total"]), (3, 4))


class AnUnreadableScoreIsNamed(unittest.TestCase):
    def test_unreadable_head_is_reported(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            (d / "a.xml").write_text("x", encoding="utf-8")
            (d / "b.xml").write_text("<software>music21 v.9.9.1</software>", encoding="utf-8")
            real = Path.read_text

            def flaky(self, *a, **k):
                if self.name == "a.xml":
                    raise OSError("made-up read failure")
                return real(self, *a, **k)

            err = io.StringIO()
            with mock.patch.object(Path, "read_text", flaky), contextlib.redirect_stderr(err):
                version = rbp._detect_music21_version(d)
        self.assertEqual(version, "9.9.1")
        self.assertIn("a.xml", err.getvalue())
        self.assertIn("made-up read failure", err.getvalue())


class FullspineNoOverrideNeedsTheDump(unittest.TestCase):
    def test_alone_is_a_usage_error(self):
        with tempfile.TemporaryDirectory() as td:
            argv = ["run_bach_preset.py", "--corpus-dir", td, "--output-dir", td,
                    "--skip-cpp", "--fullspine-no-override"]
            err = io.StringIO()
            with mock.patch.object(sys, "argv", argv), contextlib.redirect_stderr(err), \
                    contextlib.redirect_stdout(io.StringIO()), \
                    self.assertRaises(SystemExit) as cm:
                rbp.main()
        self.assertEqual(cm.exception.code, 2)
        self.assertIn("--fullspine-no-override is used only with --dump-fullspine", err.getvalue())


class TheManifestNamesHaveOneHome(unittest.TestCase):
    """OI-409: the writer (run_bach_preset) holds the names; the reader takes them from it."""

    def _python(self, code: str) -> subprocess.CompletedProcess:
        # A fresh interpreter, so no module is already loaded; the repository root as the
        # working folder and the tools folder on the path, as the tools themselves run.
        return subprocess.run([sys.executable, "-c", code], cwd=str(_TOOLS_DIR.parent),
                              capture_output=True, text=True, timeout=120,
                              env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
                                   "PYTHONPATH": str(_TOOLS_DIR)})

    def test_the_writer_imports_nothing_from_the_reader(self):
        r = self._python("import sys, run_bach_preset; "
                         "print('characterise_bir_false' in sys.modules)")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.strip(), "False")

    def test_both_import_orders_succeed(self):
        for code in ("import run_bach_preset, characterise_bir_false",
                     "import characterise_bir_false, run_bach_preset",
                     "import tools.run_bach_preset, tools.characterise_bir_false",
                     "import tools.characterise_bir_false, tools.run_bach_preset"):
            with self.subTest(code=code):
                r = self._python(code)
                self.assertEqual(r.returncode, 0, r.stderr)

    def test_the_reader_holds_the_writers_values(self):
        import characterise_bir_false as cbf
        for name in ("MANIFEST_NAME", "ARM_JOINT", "ARM_LEGACY", "ARM_MIXED", "ARM_UNKNOWN"):
            self.assertIs(getattr(cbf, name), getattr(rbp, name), name)


if __name__ == "__main__":
    unittest.main()
