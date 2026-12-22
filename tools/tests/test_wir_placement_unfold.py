"""The unfolding of a written-out repeat, and the guard that keeps one from taking labels early
(dcml_parser's placement section, rule 4; ruled by the user 2026-12-22, 06:29, Q1 (b); reviewer 3
of run 2, P2).

Fixtures (tools/tests/fixtures/wir_placement/; how they were made is in
tools/tests/fixtures/README.md): two chorales whose score writes out a repeat that the When in Rome
file marks with `:||`:
  bwv110.7  all four parts. The pickup (1 quarter) and three beats of bar 1 are repeated: the file's
            `m1 … b3 i :|| b4 D: I`; the score has bars 0 (1 quarter), 1-10 (4 quarters) and 11
            (3 quarters): 44 quarters, the file's 40 plus the 4 of the passage.
  bwv277    parts 1 and 2. The sign ends its line (`m4 … b3 i :||`): the pickup and bars 1-4 up to
            the pickup's copy at bar 4's fourth beat are repeated (16 quarters); in part 2 the second
            pass writes as two tied eighths (bar 8) what the first writes as one quarter (bar 4).

Every pinned tick below is derived by hand from those written measures (480 ticks a quarter),
never read back from the code.
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

_TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_TOOLS))

import dcml_parser as dcml  # noqa: E402

FIX = Path(__file__).resolve().parent / "fixtures" / "wir_placement"


def _place(stem, wir=None, score=None):
    wir = str(wir or FIX / f"{stem}.analysis.txt")
    regs = dcml.parse_rntxt_file(wir)
    placements, reason = dcml.place_wir_labels(regs, wir, str(score or FIX / f"{stem}.xml"))
    return regs, placements, reason


def _ticks(regs, placements, measure, beat):
    """{pass: tick} of the label at (measure, beat)."""
    idx = [i for i, r in enumerate(regs) if r.measure_number == measure and r.beat == beat]
    assert len(idx) == 1, (measure, beat, idx)
    return {p: t for i, t, p in placements if i == idx[0]}


class TestTheGuard(unittest.TestCase):
    """Reviewer 3's P2: a score that writes out a repeat has more bars than its file; without the
    guard (the file's last measure must be the score's last bar) every label after the repeat
    would land on the written-out repeat, a whole passage early."""

    def test_written_out_repeat_with_no_repeat_sign_is_refused(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        text = (FIX / "bwv110.7.analysis.txt").read_bytes().decode("utf-8")
        self.assertIn(":||", text)
        wir = tmp / "analysis.txt"
        wir.write_bytes(text.replace(":|| ", "").encode("utf-8"))
        regs, placements, reason = _place("bwv110.7", wir=wir)
        self.assertIsNone(placements)
        self.assertIn("the file's last measure (10) is not the score's last bar (11)", reason)


class TestUnfolding(unittest.TestCase):

    def test_bwv110_7_the_pickup_and_three_beats(self):
        regs, placements, reason = _place("bwv110.7")
        self.assertIsNone(reason)
        # 44 labels, five of them (m0 b4, m1 b1, b2, b2.5, b3) before the :|| and placed twice
        self.assertEqual(len(regs), 44)
        self.assertEqual(len(placements), 49)
        self.assertEqual(sum(1 for _i, _t, p in placements if p == 2), 5)
        # time order
        self.assertEqual([t for _i, t, _p in placements], sorted(t for _i, t, _p in placements))
        # m0 b4: the pickup, 0; its copy at bar 1's fourth beat: (1 + 3) * 480
        self.assertEqual(_ticks(regs, placements, 0, 4.0), {1: 0, 2: 1920})
        # m1 b1: bar 1 starts after the pickup, 480; the second pass's bar 1 is the score's bar 2
        self.assertEqual(_ticks(regs, placements, 1, 1.0), {1: 480, 2: 5 * 480})
        self.assertEqual(_ticks(regs, placements, 1, 2.5), {1: 480 + 720, 2: 5 * 480 + 720})
        # m1 b4 (after the :||) is placed once, in the score's bar 2: (1 + 4 + 3) * 480
        self.assertEqual(_ticks(regs, placements, 1, 4.0), {1: 8 * 480})
        # every later bar one bar later than its number: m2 in bar 3, m10 in bar 11
        self.assertEqual(_ticks(regs, placements, 2, 1.0), {1: (1 + 8) * 480})
        self.assertEqual(_ticks(regs, placements, 10, 1.0), {1: (1 + 40) * 480})

    def test_bwv277_a_sign_at_the_end_of_its_line_and_a_tie(self):
        regs, placements, reason = _place("bwv277")
        self.assertIsNone(reason)
        # m0 b4: the pickup, 0; its copy where the pickup is written again, bar 4's fourth beat
        self.assertEqual(_ticks(regs, placements, 0, 4.0), {1: 0, 2: (1 + 12 + 3) * 480})
        # m4 b3: bar 4 (1 + 12 quarters) + 2; the second pass's bar 4 is the score's bar 8
        self.assertEqual(_ticks(regs, placements, 4, 3.0), {1: 15 * 480, 2: (1 + 28 + 2) * 480})
        # m5, the first bar after the repeat, is the score's bar 9; m12 its bar 16
        self.assertEqual(_ticks(regs, placements, 5, 1.0), {1: (1 + 32) * 480})
        self.assertEqual(_ticks(regs, placements, 12, 1.0), {1: (1 + 60) * 480})

    def test_a_second_pass_that_differs_is_refused(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        tree = ET.parse(FIX / "bwv110.7.xml")
        part = tree.getroot().findall("part")[0]
        # written measure "2" holds the second pass's first three beats: change its first pitch
        meas = [m for m in part.findall("measure") if m.get("number") == "2"][0]
        note = [n for n in meas.findall("note") if n.find("pitch") is not None
                and not any(t.get("type") == "stop" for t in n.findall("tie"))][0]
        step = note.find("pitch").find("step")
        step.text = "C" if step.text != "C" else "D"
        score = tmp / "bwv110.7.xml"
        tree.write(score, encoding="utf-8", xml_declaration=True)
        regs, placements, reason = _place("bwv110.7", score=score)
        self.assertIsNone(placements)
        self.assertIn("(c)", reason)
        self.assertIn("notes differ between the two passes", reason)


class TestTheLoaderUnfolds(unittest.TestCase):
    """load_wir_regions end to end on an unfolded stem: the copies come back as labels of their
    own, in time order, with the annotation's own measure and beat, and wir_placement_status reports
    the three conditions held."""

    def test_load(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        d = tmp / "wir" / "Corpus" / "Early_Choral" / "Bach,_Johann_Sebastian" / "Chorales" / "000"
        d.mkdir(parents=True)
        shutil.copyfile(FIX / "bwv110.7.analysis.txt", d / "analysis.txt")
        (d / "remote.json").write_text(json.dumps({"music21": ["probe_w_unfold.mxl"]}),
                                       encoding="utf-8")
        scores = tmp / "scores"
        scores.mkdir()
        shutil.copyfile(FIX / "bwv110.7.xml", scores / "probe_w_unfold.xml")
        regs = dcml.load_wir_regions(str(tmp / "wir"), "probe_w_unfold", score_root=str(scores))
        self.assertEqual(len(regs), 49)
        self.assertEqual([r.abs_tick for r in regs], sorted(r.abs_tick for r in regs))
        copies = [r for r in regs if r.abs_tick == 1920]
        self.assertEqual([(r.measure_number, r.beat) for r in copies], [(0, 4.0)])
        st = dcml.wir_placement_status(str(tmp / "wir"), "probe_w_unfold", score_root=str(scores))
        self.assertTrue(st["placed"])
        self.assertTrue(st["unfold"]["fired"])
        self.assertTrue(all(st["unfold"][c]["held"] for c in ("a", "b", "c")))
        self.assertEqual([(P["bars"], P["quarters"]) for P in st["unfold"]["passages"]], [(1, "4")])


if __name__ == "__main__":
    unittest.main()
