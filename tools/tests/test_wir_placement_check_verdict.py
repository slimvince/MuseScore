"""Check 3's verdict is music21's whole-file placement alone; the root test lists and never judges
(the user's ruling of 2026-12-22, 11:33, Q6; the gap named by run 4's reviewer 2, point 4, and the
summary wording of its point 6; ruled to be closed in W's commit, 2026-12-22, 13:18, Part B).

Two levels:
  * wir_placement_check.decide_check3, given a music21 comparison whose every differing chorale is
    expected and explained, and a root test listing a chorale under 85 %, gives check 3 held; given
    an unexplained difference it gives not held; without music21, not held;
  * a whole check-script run (wir_placement_check.main, with the side workers, the dumps and the
    other checks stubbed so that each holds) on that same comparison and root test exits 0, records
    check 3 held and every judged check held, lists the chorale under 85 %, and its summary line
    says the root test only lists.
So the test fails if the verdict is made to depend on the root test, in decide_check3 or in main.
No ignored data and no music21 are needed (check3 and root_test are stubbed).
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

_TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_TOOLS))

import wir_placement_check as wpc  # noqa: E402

UNDER = "probe_under"


def _music21_comparison(explained=True):
    """check3's (per_stem, version): one chorale differing from music21, expected; explained or not."""
    return ({"probe_differing": {"labels_differ": 2, "labels_not_in_music21": 0, "of": 10,
                                 "explanation": "a made-up explanation",
                                 "explained": explained, "expected": True, "unfolded": False,
                                 "root_sounds_grader": 2, "root_sounds_music21": 0,
                                 "labels": [], "not_in_music21": []}},
            "9.9.9-test")


def _root_test(_dump, _side, _corpus_root):
    """root_test's (per chorale, (sounding, labels)): one chorale under 85 %, one over."""
    return ({UNDER: {"sounding": 1, "labels": 4, "share": 0.25,
                     "not_sounding": [{"stem": UNDER, "measure": 1, "beat": 1.0, "pass": 1,
                                       "label": "V", "root_pc": 7, "tick": 0}] * 3},
             "probe_over": {"sounding": 9, "labels": 10, "share": 0.9}},
            (10, 14))


class TestDecideCheck3(unittest.TestCase):

    def _decide(self, comparison):
        with mock.patch.object(wpc, "check3", side_effect=comparison), \
             mock.patch.object(wpc, "root_test", side_effect=_root_test):
            return wpc.decide_check3({"labels": []}, {}, {"labels": []}, {}, "corpus")

    def test_a_chorale_under_85_does_not_stop_check_3(self):
        record, m21v, held = self._decide(lambda *a: _music21_comparison(explained=True))
        self.assertIs(held, True)
        self.assertEqual(m21v, "9.9.9-test")
        self.assertEqual(record["outside_expected"], [])
        self.assertEqual(record["root_test"]["under_threshold"], [UNDER])
        self.assertEqual(record["root_test"]["threshold"], wpc.ROOT_TEST_THRESHOLD)

    def test_an_unexplained_music21_difference_stops_check_3(self):
        record, _m21v, held = self._decide(lambda *a: _music21_comparison(explained=False))
        self.assertIs(held, False)
        self.assertEqual(record["outside_expected"], ["probe_differing"])

    def test_without_music21_check_3_is_not_held(self):
        def no_music21(*_a):
            raise ImportError("No module named 'music21'")
        record, m21v, held = self._decide(no_music21)
        self.assertIs(held, False)
        self.assertIsNone(m21v)
        self.assertEqual(record, {"music21": None, "error": "music21 is not installed"})


class TestACheckScriptRun(unittest.TestCase):
    """main, role placement, with every check but 3 stubbed to hold."""

    def _side(self, tmp, name):
        offsets = tmp / f"{name}_offsets.json"
        offsets.write_bytes(b'{\r\n  "offsets": {}\r\n}\r\n' if name == "before"
                            else b'{\n  "offsets": {}\n}\n')
        leave_out = tmp / f"{name}_leave_out.json"
        leave_out.write_bytes(b'{"stems": {}}\n')
        return {"tools_dir": f"{name}/tools", "modules": {}, "loader": {"takes_score_root": True},
                "offsets_file": str(offsets), "exclusions_file": str(leave_out),
                "left_out_list": {}, "stops": {}, "dump_matches_loader": True,
                "dump_mismatch_stems": [], "status": {}, "wir_files": {},
                "replica": {p: {"reproduces": True, "differences": []} for p in wpc.PRESETS},
                "per": {p: {} for p in wpc.PRESETS},
                "left_out_lengths": {p: {} for p in wpc.PRESETS}}

    def test_a_run_with_a_chorale_under_85_holds_every_judged_check(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            sides = {"before": self._side(tmp, "before"), "after": self._side(tmp, "after")}
            hashes = tmp / "hashes.json"
            hashes.write_text(json.dumps({"baroque/probe.ours.json": "0" * 64}), encoding="utf-8")
            out = tmp / "out"
            argv = ["--role", "placement", "--before-tools-dir", "b", "--after-tools-dir", "a",
                    "--corpus-root", str(tmp), "--wir-dir", str(tmp),
                    "--before-a8", "b8", "--after-a8", "a8", "--before-dump", "bd",
                    "--after-dump", "ad", "--before-hashes", str(hashes),
                    "--after-hashes", str(hashes), "--run2-ticks-after", "r2",
                    "--out-dir", str(out), "--draws", "1"]
            with mock.patch.object(wpc, "run_sides", return_value=sides), \
                 mock.patch.object(wpc, "read_dump", return_value={"labels": []}), \
                 mock.patch.object(wpc, "check2", return_value=([], [], [])), \
                 mock.patch.object(wpc, "against_run2", return_value=[]), \
                 mock.patch.object(wpc, "check4", return_value=({}, 0)), \
                 mock.patch.object(wpc, "check3",
                                   side_effect=lambda *a: _music21_comparison(explained=True)), \
                 mock.patch.object(wpc, "root_test", side_effect=_root_test), \
                 mock.patch.object(wpc, "figure_defs", return_value=[]), \
                 mock.patch.object(wpc, "bootstrap", return_value={}), \
                 contextlib.redirect_stdout(io.StringIO()):
                rc = wpc.main(argv)
            R = json.loads((out / "wir_placement_checks.json").read_text(encoding="utf-8"))
            md = (out / "wir_placement_checks.md").read_text(encoding="utf-8")
            expected_inputs = {side: {"offsets_file": wpc.input_file_record(s["offsets_file"]),
                                      "leave_out_list": wpc.input_file_record(s["exclusions_file"])}
                               for side, s in sides.items()}

        self.assertEqual(rc, 0)
        self.assertIn("3", R["judged"])
        self.assertIs(R["held"]["3"], True)
        self.assertIs(R["every_judged_check_held"], True)
        self.assertEqual(R["check3"]["root_test"]["under_threshold"], [UNDER])
        summary = [ln for ln in md.splitlines() if ln.startswith("- check 3 (")]
        self.assertEqual(len(summary), 1)
        self.assertIn("music21's whole-file placement alone", summary[0])
        self.assertIn("the root test only lists the chorales under 85 %", summary[0])
        self.assertTrue(summary[0].endswith("**held**"))
        # the inputs it fingerprints are hashed independently of line endings (W's item 3)
        for side, recs in expected_inputs.items():
            for key, rec in recs.items():
                self.assertIsNotNone(rec["sha256"])
                self.assertEqual(R["fingerprints"]["sides"][side][key], rec)
        # the before side's offsets file is a CRLF copy of the after side's
        self.assertEqual(R["fingerprints"]["sides"]["before"]["offsets_file"]["sha256"],
                         R["fingerprints"]["sides"]["after"]["offsets_file"]["sha256"])


if __name__ == "__main__":
    unittest.main()
