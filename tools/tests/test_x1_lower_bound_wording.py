#!/usr/bin/env python3
"""Run 7 of the fix plan, piece X1, patch X1-1: characterise_bir_false's music21-filtered total is named
a lower bound on disagreement with the annotation, never a count of "genuine" errors.

  * F-7.7-10, F-7.17-2 (M-S1): "A count taken only over the cases where an algorithmic analysis also
    disagrees with ours is never called agreement with the ground truth; it is reported as a lower bound
    on disagreement with the human annotation."

Fails on the code before X1-1 (the total line read "TOTAL genuine BIR=false: 1"); passes after. Uses the
hand-derived fixture tools/tests/fixtures/bir_corpus (README.md there): one counted case.

Run:  python -m unittest discover -s tools/tests -p "test_x1_lower_bound_wording.py"
"""
from __future__ import annotations

import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

_THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_THIS_DIR.parent))

import characterise_bir_false as cbf  # noqa: E402

_FIX = _THIS_DIR / "fixtures"


def _score(stem, score_root=None):
    return str(_FIX / "wir_placement" / "probe_one_bar_4_4.xml") if stem == "probe01" else None


def _run_fixture() -> str:
    corpus = _FIX / "bir_corpus"
    wir_txt = str(corpus / "probe01.wir.txt")
    buf = io.StringIO()
    with mock.patch("dcml_parser.find_wir_file",
                    side_effect=lambda b, s: wir_txt if s == "probe01" else None), \
         mock.patch("dcml_parser.find_score_file", side_effect=_score), \
         redirect_stdout(buf):
        cbf.run(corpus, corpus)
    return buf.getvalue()


class MusicFilteredTotalWording(unittest.TestCase):

    def test_total_is_named_a_lower_bound(self):
        out = _run_fixture()
        self.assertIn("TOTAL BIR=false, music21-filtered (a lower bound on disagreement with the "
                      "annotation): 1", out)

    def test_total_is_not_called_genuine(self):
        out = _run_fixture()
        self.assertNotIn("genuine", out)


if __name__ == "__main__":
    unittest.main()
