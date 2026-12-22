"""The placement checker's two cause classes of OI-410 (Part B item 2 of the surface ruled
2026-12-22, 17:28): "label newly read" and "root changed at an unchanged place".

The protocol's check (2) asks that every moved label be classed by cause and check (4) that every
moved root-failing run be explained (block (A) of docs/rules/gate_and_preset_policy.md, the bullet
that begins "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS"). Run 6's K1-3 (the RomanText
Neapolitan now read) and K1-4 (applied chains rooted through the chain) left checks 2 and 4 NOT
HELD for want of these classes (records/cc/reports/run6/held/K1-3.md, K1-4.md).

Each class is assigned only from evidence the checker computes, never by stem:
  * "label newly read": the before side's parser does not read the label's token and the after
    side's does (the side workers' `token_read`, through each side's own parse_rntxt_file), the
    after side's parse has it at that measure and beat, and the before side has no label at its
    tick (or one label it replaces there, which is classed with it);
  * "root changed at an unchanged place": the same label at the same tick on both sides, another
    root pitch class, the same transposition offset.
A move with neither stays UNEXPLAINED. No ignored data and no music21 are needed: the sides, the
dumps and a one-line When in Rome file are built here, and no score is found (bars None).
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

_TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_TOOLS))

import wir_placement_check as wpc  # noqa: E402

STEM = "probe"
FIELDS = ["stem", "measure", "beat", "label", "root_pc", "tick", "pass"]


def _label(measure, beat, label, root_pc, tick, pas=1):
    return {"stem": STEM, "measure": measure, "beat": beat, "label": label, "root_pc": root_pc,
            "tick": tick, "pass": pas}


def _side(wp, parsed, token_read, offset=0):
    return {"status": {}, "left_out_list": {}, "wir_files": {STEM: str(wp)},
            "transposition": {STEM: offset}, "parsed": {STEM: parsed}, "token_read": token_read,
            "runs": {p: {"a": [], "b": []} for p in wpc.PRESETS}}


class _Case(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.wp = self.tmp / "analysis.txt"
        self.wp.write_text("Time Signature: 4/4\nm1 a: i b2 N6 b3 V\n", encoding="utf-8")

    def tearDown(self):
        self._tmp.cleanup()

    def check2(self, before, after, sb, sa, role="placement"):
        return wpc.check2({"labels": before}, {"labels": after}, sb, sa, self.tmp, role)


class TestLabelNewlyRead(_Case):

    def test_a_label_the_before_parser_skipped_is_newly_read(self):
        before = [_label(1, 1.0, "i", 9, 0), _label(1, 3.0, "V", 4, 960)]
        after = [_label(1, 1.0, "i", 9, 0), _label(1, 2.0, "N6", 10, 480),
                 _label(1, 3.0, "V", 4, 960)]
        sb = _side(self.wp, [[1, 1.0, "i"], [1, 3.0, "V"]], {"i": True, "N6": False, "V": True})
        sa = _side(self.wp, [[1, 1.0, "i"], [1, 2.0, "N6"], [1, 3.0, "V"]],
                   {"i": True, "N6": True, "V": True})
        moved, problems, roots = self.check2(before, after, sb, sa)
        self.assertEqual(problems, [])
        self.assertEqual(roots, [])
        self.assertEqual([(r["label"], r["before"], r["after"], r["cause"]) for r in moved],
                         [("N6", None, 480, wpc.NEWLY_READ)])
        self.assertIn("'N6'", moved[0]["explanation"])
        self.assertEqual(wpc.cause_class(moved[0]["cause"]), wpc.NEWLY_READ)

    def test_a_newly_read_label_and_the_label_it_replaces_are_both_classed(self):
        # a pivot `VI6 a: N6` at m26 b4.5: the before parser skips `N6`, so its label there is
        # `VI6`; the after parser reads `N6`, which is the label at that tick (M-S28 (f))
        before = [_label(26, 1.0, "i", 9, 36000), _label(26, 4.5, "VI6", 5, 37680)]
        after = [_label(26, 1.0, "i", 9, 36000), _label(26, 4.5, "N6", 10, 37680)]
        sb = _side(self.wp, [[26, 1.0, "i"], [26, 4.5, "VI6"]],
                   {"i": True, "VI6": True, "a:": False, "N6": False})
        sa = _side(self.wp, [[26, 1.0, "i"], [26, 4.5, "N6"]],
                   {"i": True, "VI6": True, "a:": False, "N6": True})
        moved, problems, roots = self.check2(before, after, sb, sa)
        self.assertEqual(problems, [])
        self.assertEqual(sorted((r["label"], r["before"], r["after"], r["cause"]) for r in moved),
                         [("N6", None, 37680, wpc.NEWLY_READ),
                          ("VI6", 37680, None, wpc.NEWLY_READ)])

    def test_check4_counts_a_run_in_a_chorale_with_a_newly_read_label_as_explained(self):
        before = [_label(1, 1.0, "i", 9, 0)]
        after = [_label(1, 1.0, "i", 9, 0), _label(1, 2.0, "N6", 10, 480)]
        sb = _side(self.wp, [[1, 1.0, "i"]], {"i": True, "N6": False})
        sa = _side(self.wp, [[1, 1.0, "i"], [1, 2.0, "N6"]], {"i": True, "N6": True})
        for p in wpc.PRESETS:
            sb["runs"][p]["b"] = [[STEM, 480, 9, 10, 480, "b"]]
        moved, _problems, roots = self.check2(before, after, sb, sa)
        a8b, a8a = self.tmp / "a8b", self.tmp / "a8a"
        for d in (a8b, a8a):
            d.mkdir()
            for p in wpc.PRESETS:
                (d / f"{p}_mapping.json").write_text(json.dumps({"summary": {}, "rows": []}),
                                                     encoding="utf-8")
        c4, unexplained = wpc.check4(sb, sa, a8b, a8a, moved, roots)
        self.assertEqual(unexplained, 0)
        self.assertEqual(c4["baroque"]["b"]["rows"][0]["causes_in_stem"], wpc.NEWLY_READ)


class TestRootChangedAtAnUnchangedPlace(_Case):

    def test_a_root_changed_at_the_same_tick_is_classed_and_check4_explains_its_run(self):
        before = [_label(1, 1.0, "i", 0, 0), _label(1, 2.0, "V/V/III", 2, 480)]
        after = [_label(1, 1.0, "i", 0, 0), _label(1, 2.0, "V/V/III", 5, 480)]
        sb = _side(self.wp, [[1, 1.0, "i"], [1, 2.0, "V/V/III"]], {})
        sa = _side(self.wp, [[1, 1.0, "i"], [1, 2.0, "V/V/III"]], {})
        for p in wpc.PRESETS:
            sb["runs"][p]["b"] = [[STEM, 480, 7, 2, 480, "b"]]
        moved, problems, roots = self.check2(before, after, sb, sa, role="same-placement")
        self.assertEqual((moved, problems), ([], []))
        self.assertEqual([(r["label"], r["before"], r["after"], r["cause"]) for r in roots],
                         [("V/V/III", 2, 5, wpc.ROOT_CHANGED)])
        a8 = self.tmp / "a8"
        a8.mkdir()
        for p in wpc.PRESETS:
            (a8 / f"{p}_mapping.json").write_text(json.dumps({"summary": {}, "rows": []}),
                                                  encoding="utf-8")
        _c4, unexplained = wpc.check4(sb, sa, a8, a8, moved, roots)
        self.assertEqual(unexplained, 0)

    def test_a_changed_offset_stays_transposition(self):
        before = [_label(1, 1.0, "i", 0, 0)]
        after = [_label(1, 1.0, "i", 3, 0)]
        sb = _side(self.wp, [[1, 1.0, "i"]], {}, offset=0)
        sa = _side(self.wp, [[1, 1.0, "i"]], {}, offset=3)
        _moved, _problems, roots = self.check2(before, after, sb, sa, role="same-placement")
        self.assertEqual([r["cause"] for r in roots], [wpc.TRANSPOSED])


class TestAgainstRun2(_Case):

    def test_a_run2_row_whose_differing_labels_are_newly_read_is_explained(self):
        before = [_label(1, 1.0, "i", 9, 0), _label(1, 3.0, "V", 4, 960)]
        after = [_label(1, 1.0, "i", 9, 0), _label(1, 2.0, "N6", 10, 480),
                 _label(1, 3.0, "V", 4, 960)]
        sb = _side(self.wp, [[1, 1.0, "i"], [1, 3.0, "V"]], {"i": True, "N6": False, "V": True})
        sa = _side(self.wp, [[1, 1.0, "i"], [1, 2.0, "N6"], [1, 3.0, "V"]],
                   {"i": True, "N6": True, "V": True})
        moved, _problems, _roots = self.check2(before, after, sb, sa)
        run2 = self.tmp / "ticks_after.json"
        run2.write_text(json.dumps({"label_fields": FIELDS,
                                    "labels": [[L[f] for f in FIELDS] for L in before]}),
                        encoding="utf-8")
        rows = wpc.against_run2({"labels": after}, sa, str(run2), {"labels": before}, moved)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["labels_differing"], 1)
        self.assertTrue(rows[0]["cause"].startswith(wpc.NEWLY_READ), rows[0]["cause"])

    def test_a_run2_row_with_another_difference_stays_unexplained(self):
        before = [_label(1, 1.0, "i", 9, 0), _label(1, 3.0, "V", 4, 960)]
        after = [_label(1, 1.0, "i", 9, 0), _label(1, 2.0, "N6", 10, 480),
                 _label(1, 3.0, "V", 4, 960)]
        sb = _side(self.wp, [[1, 1.0, "i"], [1, 3.0, "V"]], {"i": True, "N6": False, "V": True})
        sa = _side(self.wp, [[1, 1.0, "i"], [1, 2.0, "N6"], [1, 3.0, "V"]],
                   {"i": True, "N6": True, "V": True})
        moved, _problems, _roots = self.check2(before, after, sb, sa)
        run2_labels = [_label(1, 1.0, "i", 9, 0), _label(1, 3.0, "V", 4, 720)]  # V elsewhere
        run2 = self.tmp / "ticks_after.json"
        run2.write_text(json.dumps({"label_fields": FIELDS,
                                    "labels": [[L[f] for f in FIELDS] for L in run2_labels]}),
                        encoding="utf-8")
        rows = wpc.against_run2({"labels": after}, sa, str(run2), {"labels": before}, moved)
        self.assertEqual([r["cause"] for r in rows], ["UNEXPLAINED"])


class TestNeitherCause(_Case):
    """Each fixture holds a label of one of the two classes beside a move with neither cause: the
    first is classed, the second stays UNEXPLAINED (so the classes are not handed out by chorale)."""

    def _causes(self, moved):
        return {(r["label"], r["measure"], r["beat"]): r["cause"] for r in moved}

    def test_an_added_label_the_before_parser_reads_stays_unexplained(self):
        before = [_label(1, 1.0, "i", 9, 0)]
        after = [_label(1, 1.0, "i", 9, 0), _label(1, 2.0, "N6", 10, 480),
                 _label(1, 4.0, "iv6", 2, 1440)]
        sb = _side(self.wp, [[1, 1.0, "i"]], {"i": True, "N6": False, "iv6": True})
        sa = _side(self.wp, [[1, 1.0, "i"], [1, 2.0, "N6"], [1, 4.0, "iv6"]],
                   {"i": True, "N6": True, "iv6": True})
        moved, _problems, _roots = self.check2(before, after, sb, sa)
        c = self._causes(moved)
        self.assertEqual(c[("N6", 1, 2.0)], wpc.NEWLY_READ)
        self.assertTrue(c[("iv6", 1, 4.0)].startswith("UNEXPLAINED"), c)

    def test_a_skipped_token_added_where_the_before_parse_has_a_label_stays_unexplained(self):
        # the before parse has a label at m1 b2 that the before dump does not place at that tick:
        # not "no label there", and no label at the tick to be replaced
        before = [_label(1, 1.0, "i", 9, 0)]
        after = [_label(1, 1.0, "i", 9, 0), _label(1, 2.0, "N6", 10, 480),
                 _label(1, 4.0, "N", 10, 1440)]
        sb = _side(self.wp, [[1, 1.0, "i"], [1, 2.0, "iv6"]],
                   {"i": True, "N6": False, "N": False})
        sa = _side(self.wp, [[1, 1.0, "i"], [1, 2.0, "N6"], [1, 4.0, "N"]],
                   {"i": True, "N6": True, "N": True})
        moved, _problems, _roots = self.check2(before, after, sb, sa)
        c = self._causes(moved)
        self.assertEqual(c[("N", 1, 4.0)], wpc.NEWLY_READ)
        self.assertTrue(c[("N6", 1, 2.0)].startswith("UNEXPLAINED"), c)

    def test_a_root_change_with_a_moved_tick_stays_unexplained(self):
        before = [_label(1, 1.0, "i", 9, 0), _label(1, 2.0, "V", 4, 480),
                  _label(1, 3.0, "V/V/III", 2, 960)]
        after = [_label(1, 1.0, "i", 9, 0), _label(1, 2.0, "V", 7, 720),
                 _label(1, 3.0, "V/V/III", 5, 960)]
        sb = _side(self.wp, [[1, 1.0, "i"], [1, 2.0, "V"], [1, 3.0, "V/V/III"]],
                   {"i": True, "V": True, "V/V/III": True})
        sa = _side(self.wp, [[1, 1.0, "i"], [1, 2.0, "V"], [1, 3.0, "V/V/III"]],
                   {"i": True, "V": True, "V/V/III": True})
        moved, _problems, roots = self.check2(before, after, sb, sa)
        rc = {r["label"]: r["cause"] for r in roots}
        self.assertEqual(rc["V/V/III"], wpc.ROOT_CHANGED)
        self.assertTrue(rc["V"].startswith("UNEXPLAINED"), rc)
        self.assertEqual([r["label"] for r in moved], ["V"])
        self.assertTrue(moved[0]["cause"].startswith("UNEXPLAINED"), moved[0]["cause"])


class TestTheSideWorkersReading(unittest.TestCase):

    def test_tokens_and_their_reading_through_a_sides_own_parser(self):
        with tempfile.TemporaryDirectory() as d:
            wp = Path(d) / "analysis.txt"
            wp.write_text("Composer: J. S. Bach\nTime Signature: 4/4\nm1 a: i b2 N6 || b3 V\n"
                          "m1var1 b2 Nope\nNote: m2 not a measure line\nm2 BAD\n",
                          encoding="utf-8")
            tokens = wpc.measure_line_tokens(wp)

            def parse(path):
                tok = Path(path).read_text(encoding="utf-8").split()[-1]
                if tok == "BAD":
                    raise ValueError("unreadable")
                return [tok] if tok in {"i", "V"} else []
            reads = wpc.read_tokens(parse, tokens)
        self.assertEqual(tokens, {"a:", "i", "b2", "N6", "||", "b3", "V", "BAD"})
        self.assertEqual(reads, {"a:": False, "i": True, "b2": False, "N6": False, "||": False,
                                 "b3": False, "V": True, "BAD": None})


if __name__ == "__main__":
    unittest.main()
