"""The check script's root test lists and assigns no cause (the user's ruling of 2026-12-22, 11:33,
Q6: the automatic cause for a chorale under 85 % is dropped; every such chorale is listed and
examined before the re-baseline, and no run stops on the script's guess).

wir_placement_check.root_test gives, per graded chorale, the labels whose root sounds at their
tick, the total and the share; for a chorale under 85 % it lists every label whose root does not
sound (stem, measure, beat, pass, label, root pitch class, tick), and it gives no cause, no
transposition, no shift and no music21 share. The score is the bwv110.7 fixture
(tools/tests/fixtures/wir_placement/); the labels are made up, so no ignored data is read.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

_TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_TOOLS))

import wir_placement_check as wpc  # noqa: E402

SCORE = Path(__file__).resolve().parent / "fixtures" / "wir_placement" / "bwv110.7.xml"
FIELDS = ("stem", "measure", "beat", "pass", "label", "root_pc", "tick")


def _label(stem, measure, beat, label, root_pc, tick, pas=1):
    return {"stem": stem, "i": 0, "measure": measure, "beat": beat, "label": label,
            "root_pc": root_pc, "tick": tick, "span_end": tick + 480, "pass": pas}


class TestRootTestListsWithoutACause(unittest.TestCase):

    def setUp(self):
        notes = wpc.score_measures_and_notes(str(SCORE))[1]
        self.on = sorted(wpc.sounding(notes, 0))
        self.assertTrue(self.on, "the fixture sounds at tick 0")
        self.off = [pc for pc in range(12) if pc not in self.on]
        self.sa = {"status": {"probe_low": {"score": str(SCORE)},
                              "probe_high": {"score": str(SCORE)}}}

    def _run(self, labels):
        return wpc.root_test({"labels": labels}, self.sa, str(SCORE.parent))

    def test_a_chorale_under_85_lists_every_silent_label_and_no_cause(self):
        labels = [_label("probe_low", 0, 4.0, "I", self.on[0], 0),
                  _label("probe_low", 0, 4.0, "V", self.off[0], 0, pas=2),
                  _label("probe_low", 1, 1.0, "IV", self.off[1], 0),
                  _label("probe_low", 1, 2.0, "Ger65", None, -1)]
        out, (n_all, t_all) = self._run(labels)
        rec = out["probe_low"]
        self.assertEqual((rec["sounding"], rec["labels"]), (1, 4))
        self.assertEqual(rec["share"], 0.25)
        self.assertEqual((n_all, t_all), (1, 4))
        self.assertEqual(set(rec), {"sounding", "labels", "share", "not_sounding"})
        self.assertEqual([tuple(r[f] for f in FIELDS) for r in rec["not_sounding"]],
                         [("probe_low", 0, 4.0, 2, "V", self.off[0], 0),
                          ("probe_low", 1, 1.0, 1, "IV", self.off[1], 0),
                          ("probe_low", 1, 2.0, 1, "Ger65", None, -1)])
        for r in rec["not_sounding"]:
            self.assertEqual(set(r), set(FIELDS))

    def test_a_chorale_at_or_over_85_lists_nothing(self):
        labels = [_label("probe_high", 0, 4.0, "I", self.on[0], 0) for _ in range(6)]
        labels += [_label("probe_high", 1, 1.0, "V", self.off[0], 0)]
        out, _tot = self._run(labels)
        rec = out["probe_high"]
        self.assertEqual((rec["sounding"], rec["labels"]), (6, 7))
        self.assertGreaterEqual(rec["share"], wpc.ROOT_TEST_THRESHOLD)
        self.assertEqual(set(rec), {"sounding", "labels", "share"})

    def test_the_root_test_takes_no_music21_placement(self):
        with self.assertRaises(TypeError):
            wpc.root_test({"labels": []}, self.sa, str(SCORE.parent), {})


if __name__ == "__main__":
    unittest.main()
