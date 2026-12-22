#!/usr/bin/env python3
"""
test_rerun_dcml_comparison_homes.py — rerun_dcml_comparison takes the cross-corpus table, the
output-to-table pairing rule and the percentage from compare_rn, their one home (fix plan run 7,
piece X2; pass 2's H-7.10-12 and H-7.10-38, #6).

The tool used to hold a verbatim copy of each; a change to compare_rn's would have left the copy
behind. No corpus is read: the pairing rule is exercised on a temporary folder.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_rerun_dcml_comparison_homes -v
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import compare_rn as crn                  # noqa: E402
import rerun_dcml_comparison as rr        # noqa: E402


class OneHomeEach(unittest.TestCase):
    def test_the_names_are_compare_rn_s_own_objects(self):
        self.assertIs(rr.CROSS_CORPORA, crn.CROSS_CORPORA)
        self.assertIs(rr._find_tsv, crn._find_tsv)
        self.assertIs(rr._pct, crn._pct)

    def test_the_pairing_rule_and_the_percentage_still_read_as_before(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            (d / "a.harmonies.tsv").write_text("x", encoding="utf-8")
            (d / "b.tsv").write_text("x", encoding="utf-8")
            self.assertEqual(rr._find_tsv(d, "a"), d / "a.harmonies.tsv")
            self.assertEqual(rr._find_tsv(d, "b"), d / "b.tsv")
            self.assertIsNone(rr._find_tsv(d, "c"))
        self.assertEqual(rr._pct(1, 4), 25.0)
        self.assertEqual(rr._pct(1, 0), 0.0)


if __name__ == "__main__":
    unittest.main()
