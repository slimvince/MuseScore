"""Run 6 of the fix plan, piece K1, patch K1-1: the shared parser's reads that failed silently now
fail loudly or are recorded, a pivot's first numeral is kept, and `Cad64` is read.

Rows: H-7.11-28 (the marker reader's unreadable measure number), H-7.11-46 (an unreadable
remote.json), H-7.11-48 / F-7.S-10 (a missing
or malformed transposition-offsets file), H-7.11-37 (a measure-range repetition line), F-7.S-32 (a
pivot's first numeral overwritten), and the Cad64 part of F-7.11-5 (M-S26 (a): `Cad64` is read as
`I64`). Every fixture is written to a temporary folder; no corpus data is read.
"""
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import dcml_parser as dcml  # noqa: E402


def _write(path: Path, text: str) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return str(path)


_CHORALES = ("Corpus", "Early_Choral", "Bach,_Johann_Sebastian", "Chorales")


class MarkerMeasureNumber(unittest.TestCase):
    """H-7.11-28: a marker row whose `mn` cannot be read is recorded, never placed in measure 0."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = _write(Path(self.tmp.name) / "m.harmonies.tsv",
                           "mn\tmn_onset\tquarterbeats\tnumeral\tcadence\tphraseend\n"
                           "1\t0\t0\tI\t\t{\n"
                           "x\t1/2\t2\tV\tPAC\t\n")

    def tearDown(self):
        self.tmp.cleanup()

    def test_unreadable_measure_number_is_recorded_not_zero(self):
        skipped = []
        cadences, phrases = dcml.parse_cadence_phrase_markers(self.path, skipped=skipped)
        self.assertEqual([m.label for m in cadences], [])
        self.assertEqual([(m.label, m.measure_number) for m in phrases], [("{", 1)])
        self.assertEqual(len(skipped), 1)
        self.assertEqual(skipped[0][0], 1)

    def test_without_a_collector_the_skip_is_named_on_stderr(self):
        err = io.StringIO()
        with redirect_stderr(err):
            cadences, _ = dcml.parse_cadence_phrase_markers(self.path)
        self.assertEqual(cadences, [])
        self.assertIn("skipped 1", err.getvalue())


class WirIndexFailures(unittest.TestCase):
    """H-7.11-46: one unreadable remote.json never shrinks the When in Rome index silently."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        dcml._WIR_CACHE.clear()

    def tearDown(self):
        dcml._WIR_CACHE.clear()
        self.tmp.cleanup()

    def test_unreadable_remote_json_raises(self):
        folder = Path(self.tmp.name).joinpath(*_CHORALES, "001")
        _write(folder / "analysis.txt", "m1 C: I\n")
        _write(folder / "remote.json", "{ not json")
        with self.assertRaises(ValueError):
            dcml.find_wir_file(self.tmp.name, "bwv1.6")

    def test_readable_index_still_found(self):
        folder = Path(self.tmp.name).joinpath(*_CHORALES, "001")
        txt = _write(folder / "analysis.txt", "m1 C: I\n")
        _write(folder / "remote.json", json.dumps({"music21": ["bach/bwv1.6.mxl"]}))
        self.assertEqual(dcml.find_wir_file(self.tmp.name, "bwv1.6"), txt)


class OffsetsFileFailures(unittest.TestCase):
    """H-7.11-48 / F-7.S-10: a missing or malformed offsets file is an error, not an empty map."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.tmp.cleanup()

    def _load(self, path):
        with mock.patch.object(dcml, "_TRANSPOSE_OFFSETS_PATH", path), \
                mock.patch.object(dcml, "_TRANSPOSE_OFFSETS_CACHE", None):
            return dcml._load_transposition_offsets()

    def test_missing_file_raises(self):
        with self.assertRaises(OSError):
            self._load(os.path.join(self.tmp.name, "absent.json"))

    def test_malformed_file_raises(self):
        p = _write(Path(self.tmp.name) / "bad.json", json.dumps({"offsets": {"bwv1": {}}}))
        with self.assertRaises(KeyError):
            self._load(p)

    def test_well_formed_file_reads(self):
        p = _write(Path(self.tmp.name) / "ok.json",
                   json.dumps({"offsets": {"bwv1": {"offset": -2}}}))
        self.assertEqual(self._load(p), {"bwv1": 10})


class MeasureRangeRepetition(unittest.TestCase):
    """H-7.11-37: a measure-range repetition line is refused, never dropped."""

    def test_measure_range_line_raises(self):
        with tempfile.TemporaryDirectory() as d:
            p = _write(Path(d) / "analysis.txt",
                       "Composer: x\nTime Signature: 4/4\n"
                       "m1 C: I b3 V\nm2 I\nm3-4 = m1-2\nm5 V b3 I\n")
            with self.assertRaises(ValueError) as cm:
                dcml.parse_rntxt_file(p)
            self.assertIn("m3-4 = m1-2", str(cm.exception))


class PivotFirstReading(unittest.TestCase):
    """F-7.S-32: both numerals of a pivot are kept (M-S28 (f) as amended): the region carries the
    second, in the new key; its `pivot_first` carries the first, in the prevailing key."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = _write(Path(self.tmp.name) / "analysis.txt",
                           "Time Signature: 4/4\nm1 C: I b3 vi G: ii\nm2 V b3 I\n")

    def tearDown(self):
        self.tmp.cleanup()

    def test_pivot_keeps_both_readings(self):
        regs = dcml.parse_rntxt_file(self.path)
        self.assertEqual([(r.measure_number, r.beat, r.local_key, r.chord_symbol) for r in regs],
                         [(1, 1.0, "C", "I"), (1, 3.0, "G", "ii"), (2, 1.0, "G", "V"),
                          (2, 3.0, "G", "I")])
        pivot = regs[1]
        self.assertEqual(pivot.root_pc, 9)
        first = pivot.pivot_first
        self.assertIsNotNone(first)
        self.assertEqual((first.local_key, first.chord_symbol, first.roman_numeral, first.root_pc,
                          first.measure_number, first.beat, first.abs_tick),
                         ("C", "vi", "vi", 9, 1, 3.0, None))
        self.assertIsNone(regs[0].pivot_first)

    def test_same_beat_numerals_without_a_key_token_are_not_a_pivot(self):
        p = _write(Path(self.tmp.name) / "a2.txt", "m1 C: I b3 V V7\n")
        regs = dcml.parse_rntxt_file(p)
        self.assertEqual([r.chord_symbol for r in regs], ["I", "V7"])
        self.assertIsNone(regs[1].pivot_first)

    def test_transposition_moves_the_first_reading_too(self):
        pivot = dcml.parse_rntxt_file(self.path)[1]
        moved = dcml._transpose_region(pivot, 2)
        self.assertEqual((moved.local_key, moved.root_pc), ("A", 11))
        self.assertEqual((moved.pivot_first.local_key, moved.pivot_first.root_pc), ("D", 11))


class CadentialSixFour(unittest.TestCase):
    """The Cad64 part of F-7.11-5: `Cad64` is read as `I64` (M-S26 (a), pinned under M-S3 (e))."""

    def test_cad64_read_as_tonic_six_four(self):
        with tempfile.TemporaryDirectory() as d:
            p = _write(Path(d) / "analysis.txt", "m1 g: Cad64 b3 V7\nm2 i\n")
            regs = dcml.parse_rntxt_file(p)
        self.assertEqual([(r.beat, r.chord_symbol, r.roman_numeral, r.root_pc) for r in regs],
                         [(1.0, "Cad64", "I64", 7), (3.0, "V7", "V7", 2), (1.0, "i", "i", 7)])


if __name__ == "__main__":
    unittest.main()
