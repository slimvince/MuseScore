#!/usr/bin/env python3
"""
test_compare_rn_report_modes.py — run 6 of the fix plan, piece K2, patch K2-1.

  * H-7.10-51  --quality-breakdown prints its tables in the single-set modes too (it was read
               only in --cross-corpus and did nothing elsewhere);
  * H-7.10-52  in --cross-corpus, --key-breakdown prints each corpus's breakdown beside the
               aggregate (M-S12, convention 5).

Both fail on the code before the patch.  The fixture is tools/tests/fixtures/rn (one
quality_disagree and one key_disagree pair; fixtures/README.md).

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_compare_rn_report_modes.py" -v
"""

from __future__ import annotations

import io
import shutil
import sys
import tempfile
import unittest
from collections import OrderedDict
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

_THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_THIS_DIR.parent))

import compare_rn as crn              # noqa: E402

_RN = _THIS_DIR / "fixtures" / "rn"


def _run(argv):
    buf = io.StringIO()
    with mock.patch.object(sys, "argv", ["compare_rn.py"] + argv), redirect_stdout(buf):
        rc = crn.main()
    return rc, buf.getvalue()


class QualityBreakdownInEveryMode(unittest.TestCase):

    def test_single_pair(self):
        rc, out = _run([str(_RN / "probe_rn.ours.json"), str(_RN / "probe_rn.harmonies.tsv"),
                        "--quality-breakdown"])
        self.assertEqual(rc, 0)
        self.assertIn("QUALITY DISAGREE BREAKDOWN", out)
        self.assertIn("total quality_disagree: 1", out)

    def test_corpus(self):
        rc, out = _run(["--corpus", str(_RN), "--tsv-dir", str(_RN), "--quality-breakdown"])
        self.assertEqual(rc, 0)
        self.assertIn("QUALITY DISAGREE BREAKDOWN", out)

    def test_absent_without_the_option(self):
        rc, out = _run([str(_RN / "probe_rn.ours.json"), str(_RN / "probe_rn.harmonies.tsv")])
        self.assertEqual(rc, 0)
        self.assertNotIn("QUALITY DISAGREE BREAKDOWN", out)


class PerCorpusKeyBreakdown(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        root = Path(self._tmp.name)
        for corpus in ("alpha_run", "beta_run"):
            d = root / corpus
            d.mkdir()
            shutil.copy(_RN / "probe_rn.ours.json", d / "probe_rn.ours.json")
        self.root = root
        table = OrderedDict([
            ("alpha", {"ours_glob": "alpha_*", "tsv_dir": str(_RN)}),
            ("beta",  {"ours_glob": "beta_*",  "tsv_dir": str(_RN)}),
        ])
        p = mock.patch.object(crn, "CROSS_CORPORA", table)
        p.start()
        self.addCleanup(p.stop)

    def test_each_corpus_beside_the_aggregate(self):
        rc, out = _run(["--cross-corpus", str(self.root), "--key-breakdown"])
        self.assertEqual(rc, 0)
        self.assertIn("=== alpha — KEY-CONTEXT BREAKDOWN", out)
        self.assertIn("=== beta — KEY-CONTEXT BREAKDOWN", out)
        self.assertIn("=== CROSS-CORPUS AGGREGATE — KEY-CONTEXT BREAKDOWN", out)


if __name__ == "__main__":
    unittest.main()
