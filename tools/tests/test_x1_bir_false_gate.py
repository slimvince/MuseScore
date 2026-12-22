#!/usr/bin/env python3
"""Run 7 of the fix plan, piece X1, patch X1-6: the per-region BIR=false gate is computed in one place,
characterise_bir_false.bir_false_gate, which run reads (finding H-7.2-2).

A refactor: run's printed result is unchanged (TestCharacteriseBirFalse in test_metric_scripts.py pins
it).  This test pins the new function on the hand-derived fixture tools/tests/fixtures/bir_corpus
(README.md there; test_metric_scripts.py section 9 derives it): of four regions only R0 (beat 1) is
kept.  It fails on the code before X1-6 (the function does not exist).

Run:  python -m unittest discover -s tools/tests -p "test_x1_bir_false_gate.py" -v
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest import mock

_THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_THIS_DIR.parent))

import characterise_bir_false as cbf  # noqa: E402
import compare_analyses as cmp        # noqa: E402
import dcml_parser as dcml            # noqa: E402

_FIX = _THIS_DIR / "fixtures"
_CORPUS = _FIX / "bir_corpus"


def _score(stem, score_root=None):
    return str(_FIX / "wir_placement" / "probe_one_bar_4_4.xml") if stem == "probe01" else None


def _load():
    _, ours = cmp.load_analysis(_CORPUS / "probe01.ours.json")
    _, m21 = cmp.load_analysis(_CORPUS / "probe01.music21.json")
    wir_txt = str(_CORPUS / "probe01.wir.txt")
    with mock.patch("dcml_parser.find_wir_file",
                    side_effect=lambda b, s: wir_txt if s == "probe01" else None), \
         mock.patch("dcml_parser.find_score_file", side_effect=_score):
        wir = dcml.load_wir_regions(str(_CORPUS), "probe01")
    return ours, m21, wir


class BirFalseGate(unittest.TestCase):

    def test_only_the_hand_derived_case_is_kept(self):
        ours, m21, wir = _load()
        kept = cbf.bir_false_gate(ours, m21, wir)
        self.assertEqual(len(kept), 1)
        our_r, their_r, wir_r = kept[0]
        self.assertIs(our_r, ours[0])                 # R0, beat 1
        self.assertFalse(our_r.bass_is_root)
        self.assertIsNotNone(wir_r)
        self.assertEqual(wir_r.root_pc, their_r.root_pc)   # music21 and the annotation agree
        self.assertNotEqual(our_r.root_pc, wir_r.root_pc)  # ours differs

    def test_no_annotation_keeps_nothing(self):
        ours, m21, _ = _load()
        self.assertEqual(cbf.bir_false_gate(ours, m21, []), [])


if __name__ == "__main__":
    unittest.main()
