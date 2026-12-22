"""The When-in-Rome label placement (dcml_parser.load_wir_regions; OI-390, OI-184's pickup).

Pins the placement of six chorales from small fixtures (tools/tests/fixtures/wir_placement/; how
they were made is in tools/tests/fixtures/README.md), so a later change to the placement shows
(#11), and runs the protocol's check 3 as a test: the placement against music21's own whole-file
placement of the same When in Rome files, so the two cannot drift apart unseen (block (A) of
docs/rules/gate_and_preset_policy.md, the bullet "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS
CHECKS"). The music21 tests skip, with a message, when music21 is not installed.

Every pinned tick below is derived by hand from the fixture score's written measures (480 ticks a
quarter), never read back from the code:
  bwv101.7  pickup of 1 quarter; bar 4 written as 4 (3 quarters) + 4a (1 quarter)
  bwv113.8  the pickup written as measure "1"; bar 4 written as two numbered measures "5" (3) + "6" (1)
  bwv123.6  3/2: a beat is a half note (960 ticks)
  bwv276    the file's 5/4 bar 20 = written measures 20 (4 quarters) + 21 (1 quarter)
  bwv4.8    bar 4 written with 3 quarters (before a repeat sign), not paired
  bwv10.7   no pickup, no split bar
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

_TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_TOOLS))

import dcml_parser as dcml  # noqa: E402

FIX = Path(__file__).resolve().parent / "fixtures" / "wir_placement"
STEMS = ("bwv10.7", "bwv101.7", "bwv113.8", "bwv123.6", "bwv276", "bwv4.8")

try:
    import music21  # noqa: F401
    HAVE_MUSIC21 = True
except ImportError:
    HAVE_MUSIC21 = False


def _placed(stem):
    """(labels, their ticks in the labels' order, reason). None of these six fixtures has a
    written-out repeat, so every label is placed once, on pass 1."""
    wir = str(FIX / f"{stem}.analysis.txt")
    regs = dcml.parse_rntxt_file(wir)
    placements, reason = dcml.place_wir_labels(regs, wir, str(FIX / f"{stem}.xml"))
    if placements is None:
        return regs, None, reason
    assert all(p == 1 for _i, _t, p in placements), stem
    ticks = [t for _i, t, _p in sorted(placements)]
    assert len(ticks) == len(regs), stem
    return regs, ticks, reason


def _tick(stem, measure, beat):
    regs, ticks, reason = _placed(stem)
    assert ticks is not None, reason
    hits = [t for r, t in zip(regs, ticks) if r.measure_number == measure and r.beat == beat]
    assert len(hits) == 1, (stem, measure, beat, hits)
    return hits[0]


class TestPinnedPlacement(unittest.TestCase):
    """Hand-derived ticks (the module docstring gives each score's structure)."""

    def test_every_fixture_is_placed(self):
        for stem in STEMS:
            with self.subTest(stem=stem):
                regs, ticks, reason = _placed(stem)
                self.assertIsNone(reason)
                self.assertEqual(len(ticks), len(regs))

    def test_pickup_label_is_offset_from_the_end_of_the_pickup(self):
        # m0 b4 in 4/4 before a one-quarter pickup: bar 1 starts at 480; 480 - (4 - 3) * 480 = 0
        self.assertEqual(_tick("bwv101.7", 0, 4.0), 0)
        self.assertEqual(_tick("bwv4.8", 0, 4.0), 0)

    def test_split_bar_is_one_bar_from_its_first_piece(self):
        # bwv101.7 m4 = written 4 + 4a; bar 4 starts after the pickup and bars 1-3: (1 + 12) * 480
        self.assertEqual(_tick("bwv101.7", 4, 1.0), 6240)
        self.assertEqual(_tick("bwv101.7", 4, 4.0), 6240 + 3 * 480)   # in the written piece 4a
        self.assertEqual(_tick("bwv101.7", 5, 1.0), 8160)

    def test_bars_are_counted_not_read_from_the_number_attribute(self):
        # bwv113.8: the pickup is written as measure "1" and bar 4 as measures "5" + "6"
        self.assertEqual(_tick("bwv113.8", 0, 4.0), 0)
        self.assertEqual(_tick("bwv113.8", 1, 1.0), 480)
        self.assertEqual(_tick("bwv113.8", 4, 4.0), 6240 + 3 * 480)
        self.assertEqual(_tick("bwv113.8", 5, 1.0), 8160)

    def test_beat_unit_is_the_meters_own_beat(self):
        # bwv123.6 in 3/2: beat 3 is two half notes into the bar; beat 2.5 one and a half
        self.assertEqual(_tick("bwv123.6", 1, 3.0), 1920)
        self.assertEqual(_tick("bwv123.6", 2, 2.5), 6 * 480 + 3 * 480)

    def test_the_files_meter_joins_written_measures_into_one_bar(self):
        # bwv276 m20 is 5/4 in the file: written 20 (4 quarters) + 21 (1 quarter)
        self.assertEqual(_tick("bwv276", 20, 1.0), (1 + 19 * 4) * 480)
        self.assertEqual(_tick("bwv276", 20, 5.0), (1 + 19 * 4 + 4) * 480)
        self.assertEqual(_tick("bwv276", 21, 1.0), (1 + 19 * 4 + 5) * 480)

    def test_an_irregular_written_bar_is_its_own_bar(self):
        # bwv4.8 bar 4 is written with three quarters; bar 5 follows it
        self.assertEqual(_tick("bwv4.8", 4, 1.0), (1 + 3 * 4) * 480)
        self.assertEqual(_tick("bwv4.8", 5, 1.0), (1 + 3 * 4 + 3) * 480)

    def test_plain_chorale(self):
        self.assertEqual(_tick("bwv10.7", 1, 1.0), 0)
        self.assertEqual(_tick("bwv10.7", 3, 3.0), 2 * 1920 + 960)


class TestBeatRule(unittest.TestCase):
    """music21's RomanText beat rule, value for value (romanText.rtObjects.RTBeat.getOffset)."""

    def test_offsets(self):
        cases = [((4, 4), 1.0, 0), ((4, 4), 2.5, Fraction(3, 2)), ((4, 4), 1.33, Fraction(1, 3)),
                 ((4, 4), 2.66, Fraction(5, 3)), ((3, 2), 2.0, 2), ((3, 2), 1.5, 1),
                 ((6, 8), 2.0, Fraction(3, 2)), ((3, 8), 1.5, Fraction(3, 4)),
                 ((4, 4), 5.0, 0)]      # a beat beyond the meter's last: music21's offset 0
        for ts, beat, off in cases:
            with self.subTest(ts=ts, beat=beat):
                self.assertEqual(dcml.music21_beat_offset(beat, ts), off)

    @unittest.skipUnless(HAVE_MUSIC21, "music21 is not installed: the beat rule is not compared")
    def test_against_music21(self):
        from music21 import meter
        from music21.romanText import rtObjects
        for ts in ("2/4", "3/4", "4/4", "5/4", "16/4", "2/2", "3/2", "4/2", "6/8", "9/8",
                   "12/8", "3/8", "6/4", "5/8"):
            num, den = (int(x) for x in ts.split("/"))
            m21ts = meter.TimeSignature(ts)
            for tok in ("b1", "b1.5", "b2", "b2.25", "b2.33", "b2.66", "b3", "b3.75", "b4",
                        "b4.5", "b6"):
                with self.subTest(ts=ts, beat=tok):
                    want = Fraction(rtObjects.RTBeat(tok).getOffset(m21ts)).limit_denominator(1000)
                    got = dcml.music21_beat_offset(float(tok[1:]), (num, den))
                    self.assertEqual(got, want)


@unittest.skipUnless(HAVE_MUSIC21, "music21 is not installed: check 3 (the placement against "
                                   "music21's whole-file placement) is not run")
class TestAgainstMusic21WholeFile(unittest.TestCase):
    """Check 3 as a test: every label's tick equals music21's own placement of the whole file,
    except bwv4.8 from bar 5 on, where music21 sizes the written three-quarter bar 4 by the file's
    4/4 (the difference named in advance by the protocol)."""

    @staticmethod
    def _music21_ticks(stem):
        from music21 import converter, roman, stream
        s = converter.parse(str(FIX / f"{stem}.analysis.txt"), format="romantext")
        p = s.parts[0] if s.parts else s
        out = {}
        for M in p.getElementsByClass(stream.Measure):
            pad = Fraction(M.paddingLeft).limit_denominator(10000)
            for rn in M.getElementsByClass(roman.RomanNumeral):
                o = Fraction(rn.offset).limit_denominator(10000)
                out.setdefault((M.number, o + pad),
                               int(round((Fraction(M.offset).limit_denominator(10000) + o) * 480)))
        return out

    def test_fixtures(self):
        for stem in STEMS:
            regs, ticks, reason = _placed(stem)
            m21 = self._music21_ticks(stem)
            changes = dcml._rntxt_time_signatures(str(FIX / f"{stem}.analysis.txt"))
            for r, t in zip(regs, ticks):
                key = (r.measure_number,
                       dcml.music21_beat_offset(r.beat, dcml._ts_for_measure(changes, r.measure_number)))
                with self.subTest(stem=stem, measure=r.measure_number, beat=r.beat):
                    self.assertIn(key, m21)
                    expected = m21[key]
                    if stem == "bwv4.8" and r.measure_number >= 5:
                        expected -= 480       # the written bar 4 has 3 quarters, the file's 4
                    self.assertEqual(t, expected)


class TestLoader(unittest.TestCase):
    """load_wir_regions end to end: it sets abs_tick only, and a stem it cannot place stops the
    reader (no old-placement fallback: the user's rulings of 2026-12-22, 06:29) — a missing score
    with WirScoreMissing, a bar count that differs with WirPlacementStop — and is named by
    wir_placement_status."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        chor = self.tmp / "wir" / "Corpus" / "Early_Choral" / "Bach,_Johann_Sebastian" / "Chorales"
        for i, (stem, src) in enumerate((("probe_g3_placed", "bwv101.7"),
                                         ("probe_g3_noscore", "bwv101.7"),
                                         ("probe_g3_mismatch", "bwv10.7"))):
            d = chor / f"{i:03d}"
            d.mkdir(parents=True)
            shutil.copyfile(FIX / f"{src}.analysis.txt", d / "analysis.txt")
            (d / "remote.json").write_text(json.dumps({"music21": [f"{stem}.mxl"]}), encoding="utf-8")
        self.scores = self.tmp / "scores"
        self.scores.mkdir()
        shutil.copyfile(FIX / "bwv101.7.xml", self.scores / "probe_g3_placed.xml")
        shutil.copyfile(FIX / "bwv101.7.xml", self.scores / "probe_g3_mismatch.xml")  # wrong score
        self.wir = str(self.tmp / "wir")

    def test_placed_stem_gets_abs_tick_only(self):
        plain = dcml.parse_rntxt_file(dcml.find_wir_file(self.wir, "probe_g3_placed"))
        regs = dcml.load_wir_regions(self.wir, "probe_g3_placed", score_root=str(self.scores))
        self.assertEqual(len(regs), len(plain))
        for a, b in zip(regs, plain):
            self.assertIsNotNone(a.abs_tick)
            self.assertEqual((a.measure_number, a.beat, a.chord_symbol, a.root_pc, a.local_key),
                             (b.measure_number, b.beat, b.chord_symbol, b.root_pc, b.local_key))
        self.assertEqual([r.abs_tick for r in regs], _placed("bwv101.7")[1])
        st = dcml.wir_placement_status(self.wir, "probe_g3_placed", score_root=str(self.scores))
        self.assertTrue(st["placed"])

    def test_no_score_stops_the_reader(self):
        with self.assertRaises(dcml.WirScoreMissing) as cm:
            dcml.load_wir_regions(self.wir, "probe_g3_noscore", score_root=str(self.scores))
        self.assertEqual(cm.exception.stem, "probe_g3_noscore")
        st = dcml.wir_placement_status(self.wir, "probe_g3_noscore", score_root=str(self.scores))
        self.assertFalse(st["placed"])
        self.assertTrue(st["reason"].startswith("no score found"))

    def test_bar_count_mismatch_stops_the_reader(self):
        # bwv10.7's file (21 measures) against bwv101.7's score (12 bars)
        with self.assertRaises(dcml.WirPlacementStop) as cm:
            dcml.load_wir_regions(self.wir, "probe_g3_mismatch", score_root=str(self.scores))
        self.assertNotIsInstance(cm.exception, dcml.WirScoreMissing)
        self.assertEqual(cm.exception.stem, "probe_g3_mismatch")
        st = dcml.wir_placement_status(self.wir, "probe_g3_mismatch", score_root=str(self.scores))
        self.assertFalse(st["placed"])
        self.assertIn("measures not among the score's bars", st["reason"])


if __name__ == "__main__":
    unittest.main()
