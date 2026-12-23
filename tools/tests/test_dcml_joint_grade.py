#!/usr/bin/env python3
"""Run 8 of the fix plan, piece D: tools/dcml_joint_grade.py, the per-piece and per-range grader of
analysis outputs against the DCML harmony tables.

What is pinned:
  * the whole-piece figures are the committed functions' (compare_rn.score_regions, the
    compare_analyses direct and anchored summaries, compare_rn.grid_score_regions), on hand-made data
    and on the rn fixture;
  * the range mode is additive: over a partition of a piece into ranges, the scored, unscored, bucket,
    root and key durations sum to the whole piece's;
  * a reading that holds only the range's regions grades the range as the whole reading does;
  * the local key is read as the L6 oracle reads it (localkey resolved against globalkey);
  * the command line, both modes, on a temporary folder laid out as compare_rn --cross-corpus reads it.

On the code before this patch every test fails: the module does not exist (ImportError).

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_dcml_joint_grade.py" -v
"""

from __future__ import annotations

import json
import sys
import tempfile
from fractions import Fraction
import unittest
from pathlib import Path

_THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_THIS_DIR.parent))

import compare_analyses as cmp        # noqa: E402
import compare_rn as crn              # noqa: E402
import dcml_parser as dcml            # noqa: E402
import dcml_joint_grade as djg        # noqa: E402

_RN = _THIS_DIR / "fixtures" / "rn"


def _region(start, end, root, rn, key="Cmaj", measure=1):
    return {"measureNumber": measure, "beat": 1.0 + (start % 1920) / 480.0, "startTick": start,
            "endTick": end, "duration": (end - start) / 480.0, "rootPitchClass": root,
            "quality": "Major", "chordSymbol": "", "romanNumeral": rn, "key": key,
            "keyConfidence": 1.0, "bassIsRoot": True}


def _label(abs_tick, chord, numeral, localkey="I", globalkey="C"):
    key = dcml._resolve_effective_dcml_key(localkey, globalkey, "", convention=dcml.CONVENTION_DCML)
    return dcml.DcmlRegion(measure_number=1 + abs_tick // 1920, beat=1.0, global_key=globalkey,
                           local_key=localkey, chord_symbol=chord, roman_numeral=numeral,
                           root_pc=dcml._compute_root_pc(numeral, key, convention=dcml.CONVENTION_DCML),
                           abs_tick=abs_tick)


# Ours: I, IV, V, I (in C), then V/V and V read in G; annotation: I, IV, V, I in C, then a local key of
# V (G major): I, V. Boundaries of the two sides differ, so cells cut regions and labels.
OURS = [cmp._load_region(d) for d in (
    _region(0, 960, 0, "I"), _region(960, 1440, 5, "IV"), _region(1440, 2400, 7, "V"),
    _region(2400, 3840, 0, "I", measure=2), _region(3840, 4800, 2, "V", key="Gmaj", measure=3),
    _region(4800, 5760, 7, "I", key="Gmaj", measure=3))]
THEIRS = [_label(0, "I", "I"), _label(720, "IV", "IV"), _label(1440, "V7", "V"),
          _label(2880, "I", "I"), _label(3840, "I", "I", localkey="V"),
          _label(4320, "V", "V", localkey="V"), _label(5280, "I", "I", localkey="V")]


def _strip_anchor(g):
    return {k: v for k, v in g.items() if k != "anchor_placed_rows"}


def _sum_grids(grids):
    acc = {}
    for g in grids:
        djg._add(acc, _strip_anchor(g))
    return acc


class WholePieceIsTheCommittedFunctions(unittest.TestCase):

    def _check(self, ours, theirs):
        fig = djg.grade_piece(ours, theirs)             # raises if the grid diverges from compare_rn
        st = crn.score_regions(ours, theirs)
        self.assertEqual(fig["region_count"], {k: getattr(st, k) for k in djg._COUNT_KEYS})
        for mode in cmp.DCML_MATCH_MODES:
            s = cmp.dcml_direct_summarize(cmp.compare_ours_vs_dcml_direct(ours, theirs, mode=mode))
            self.assertEqual(fig[f"direct_{mode}"], {k: s[k] for k in djg._DIRECT_KEYS})
        a = cmp.dcml_anchored_summarize(cmp.compare_dcml_anchored(ours, theirs))
        self.assertEqual(fig["anchored"], {k: a[k] for k in djg._ANCHORED_KEYS})
        gs = crn.grid_score_regions(ours, theirs)
        self.assertEqual(fig["grid"]["scored_dur"], gs.scored_dur)
        self.assertEqual(fig["grid"]["unscored_dur"], gs.unscored_dur)
        self.assertEqual(fig["grid"]["bucket_dur"],
                         {k: gs.bucket_dur.get(k, 0) for k in crn.RN_CATEGORIES})
        return fig

    def test_hand_made_piece(self):
        fig = self._check(OURS, THEIRS)
        g = fig["grid"]
        # Root: every cell agrees but [720, 960) (ours C, annotation IV on F), [2400, 2880) (ours C,
        # annotation V7 on G), [3840, 4320) (ours D, annotation I of G) and [4800, 5280) (ours G,
        # annotation V of G on D).
        self.assertEqual(g["root_agree_dur"], 5760 - 240 - 480 - 480 - 480)
        self.assertEqual(g["scored_dur"], 5760)
        self.assertEqual(g["anchor_placed_rows"], 0)

    def test_rn_fixture(self):
        # The fixture's table has no quarterbeats: every label is placed from our measure anchors.
        _, ours = cmp.load_analysis(_RN / "probe_rn.ours.json")
        theirs = dcml.parse_abc_harmonies_file(str(_RN / "probe_rn.harmonies.tsv"))
        fig = self._check(ours, theirs)
        self.assertEqual(fig["grid"]["anchor_placed_rows"], len(theirs))


class TheLocalKey(unittest.TestCase):

    def test_local_key_resolved_against_the_global_key(self):
        self.assertEqual(djg.annotation_local_key(_label(0, "I", "I", localkey="V")), "G")
        self.assertEqual(djg.annotation_local_key(_label(0, "I", "I", localkey="vi")), "a")
        self.assertEqual(djg.annotation_local_key(_label(0, "I", "I", localkey="I")), "C")

    def test_key_durations(self):
        g = djg.grade_piece(OURS, THEIRS)["grid"]
        # Ours says C major to 3840 and G major after; the annotation's local key is C to 3840 and G
        # after: the identity agrees everywhere.
        self.assertEqual(g["key_local_dur"], {"agree": 5760, "disagree": 0, "keyfail": 0,
                                              "dcml_keyfail": 0})
        # With our key written in a form outside the producer's vocabulary, every cell abstains.
        odd = [cmp._load_region({**_region(0, 5760, 0, "I"), "key": "C major"})]
        g2 = djg.grid_over_range(odd, THEIRS)
        self.assertEqual(g2["key_local_dur"]["keyfail"], g2["scored_dur"])


class RangesAreAdditive(unittest.TestCase):

    def _partition_sums(self, ours, theirs, cuts):
        whole = djg.grid_over_range(ours, theirs)
        parts = [djg.grid_over_range(ours, theirs, lo, hi) for lo, hi in zip(cuts, cuts[1:])]
        self.assertEqual(_sum_grids(parts), _sum_grids([whole]))

    def test_regular_partition(self):
        self._partition_sums(OURS, THEIRS, list(range(0, 5760 + 1, 480)))

    def test_irregular_partition_and_open_ends(self):
        self._partition_sums(OURS, THEIRS, [-1000, 100, 700, 1441, 3000, 3841, 5000, 99999])

    def test_partition_on_the_rn_fixture(self):
        _, ours = cmp.load_analysis(_RN / "probe_rn.ours.json")
        theirs = dcml.parse_abc_harmonies_file(str(_RN / "probe_rn.harmonies.tsv"))
        self._partition_sums(ours, theirs, list(range(0, 4320 + 1, 480)))

    def test_a_reading_of_the_range_alone(self):
        # The reading holds only the regions overlapping [1000, 4000): the range grades as with the
        # whole reading (every label carries abs_tick).
        lo, hi = 1000, 4000
        part = [r for r in OURS if r.end_tick > lo and r.start_tick < hi]
        a = djg.grid_over_range(OURS, THEIRS, lo, hi)
        b = djg.grid_over_range(part, THEIRS, lo, hi)
        self.assertEqual(a, b)
        self.assertEqual(a["scored_dur"], hi - lo)

    def test_an_empty_or_outside_range(self):
        g = djg.grid_over_range(OURS, THEIRS, 9000, 9600)
        self.assertEqual(g["scored_dur"], 0)
        self.assertEqual(g["unscored_dur"], 0)


class CommandLine(unittest.TestCase):

    def test_whole_and_range(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            tsv_dir = td / "repo" / crn.CROSS_CORPORA["mozart"]["tsv_dir"]
            tsv_dir.mkdir(parents=True)
            rows = ["mn\tmn_onset\tquarterbeats\tglobalkey\tlocalkey\trelativeroot\tchord\tnumeral"]
            for lab in THEIRS:
                rows.append(f"{lab.measure_number}\t0\t{Fraction(lab.abs_tick, 480)}\t{lab.global_key}\t"
                            f"{lab.local_key}\t\t{lab.chord_symbol}\t{lab.roman_numeral}")
            (tsv_dir / "K000-1.harmonies.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
            ours_dir = td / "out" / "mozart_t"
            ours_dir.mkdir(parents=True)
            ours_path = ours_dir / "K000-1.ours.json"
            ours_json = {"regions": [_region(r.start_tick, r.end_tick, r.root_pc, r.roman_numeral,
                                             r.key, r.measure_number) for r in OURS]}
            ours_path.write_text(json.dumps(ours_json), encoding="utf-8")
            (ours_dir / "K999-9.ours.json").write_text(json.dumps(ours_json), encoding="utf-8")
            # A truncated output with a table: named and counted, not graded, not fatal.
            (tsv_dir / "K000-2.harmonies.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
            (ours_dir / "K000-2.ours.json").write_text('{"regions": [', encoding="utf-8")

            out = td / "whole.json"
            rc = djg.main(["whole", "--root", str(td / "out"), "--out", str(out),
                           "--repo-root", str(td / "repo")])
            self.assertEqual(rc, 0)
            w = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(w["aggregate"]["pieces"], 1)
            self.assertEqual([(s["piece"], s["reason"].split(":")[0]) for s in w["skipped"]],
                             [("K000-2", "load failed"), ("K999-9", "no table")])
            st = crn.score_corpus(ours_dir, tsv_dir)
            self.assertEqual(w["corpora"]["mozart"]["region_count"]["matched"], st.matched)
            self.assertEqual(w["corpora"]["mozart"]["region_count"]["root_agree"], st.root_agree)
            gs = crn.grid_score_corpus_tsv(ours_dir, tsv_dir)
            self.assertEqual(w["aggregate"]["grid"]["scored_dur"], gs.scored_dur)

            items = {"items": [{"id": i, "corpus": "mozart", "piece": "K000-1", "lo": lo, "hi": hi,
                                "reading": str(ours_path)}
                               for i, (lo, hi) in enumerate([(0, 1920), (1920, 3840), (3840, 5760)])]}
            items["items"].append({"id": "inline", "corpus": "mozart", "piece": "K000-1", "lo": 0,
                                   "hi": 1920, "reading": ours_json["regions"][:3]})
            ip = td / "items.json"
            ip.write_text(json.dumps(items), encoding="utf-8")
            out2 = td / "range.json"
            rc = djg.main(["range", "--items", str(ip), "--out", str(out2),
                           "--repo-root", str(td / "repo")])
            self.assertEqual(rc, 0)
            r = json.loads(out2.read_text(encoding="utf-8"))
            grids = [it["grid"] for it in r["items"][:3]]
            self.assertEqual(_sum_grids(grids), _sum_grids([w["pieces"][0]["grid"]]))
            self.assertEqual(_strip_anchor(r["items"][3]["grid"]), _strip_anchor(grids[0]))


if __name__ == "__main__":
    unittest.main()
