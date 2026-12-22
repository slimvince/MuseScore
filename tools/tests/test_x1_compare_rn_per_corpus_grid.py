#!/usr/bin/env python3
"""Run 7 of the fix plan, piece X1, patch X1-3: in --cross-corpus, --granularity-robust prints each
corpus's duration-weighted block beside the aggregate.

  * F-7.S-79 (M-S12, convention 5): "a value over several corpora is published only beside its
    per-corpus values."  Before X1-3 the duration-weighted unit printed the CROSS-CORPUS AGGREGATE
    block alone.

Fails on the code before X1-3 (no per-corpus duration-weighted block); passes after.  The fixture is
tools/tests/fixtures/rn (fixtures/README.md), copied into two corpora named alpha and beta.

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_x1_compare_rn_per_corpus_grid.py" -v
"""

from __future__ import annotations

import io
import re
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
_GRID = "granularity-robust (duration-weighted, union-of-boundaries grid) ==="


def _run(argv):
    buf = io.StringIO()
    with mock.patch.object(sys, "argv", ["compare_rn.py"] + argv), redirect_stdout(buf):
        rc = crn.main()
    return rc, buf.getvalue()


class PerCorpusDurationBlocks(unittest.TestCase):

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
        rc, out = _run(["--cross-corpus", str(self.root), "--granularity-robust"])
        self.assertEqual(rc, 0)
        self.assertIn(f"=== alpha — {_GRID}", out)
        self.assertIn(f"=== beta — {_GRID}", out)
        self.assertIn(f"=== CROSS-CORPUS AGGREGATE — {_GRID}", out)
        # The per-corpus blocks come before the aggregate.
        self.assertLess(out.index(f"=== beta — {_GRID}"),
                        out.index(f"=== CROSS-CORPUS AGGREGATE — {_GRID}"))

    def test_aggregate_is_the_sum_of_the_corpora(self):
        rc, out = _run(["--cross-corpus", str(self.root), "--granularity-robust"])
        self.assertEqual(rc, 0)
        scored = [int(x) for x in re.findall(r"^\s+scored duration:\s+(\d+) ticks", out, re.M)]
        self.assertEqual(len(scored), 3)                 # alpha, beta, aggregate
        self.assertEqual(scored[0] + scored[1], scored[2])


if __name__ == "__main__":
    unittest.main()
