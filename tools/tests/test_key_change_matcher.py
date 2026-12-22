#!/usr/bin/env python3
"""
test_key_change_matcher.py — the one matcher of M-S28 (b) (tools/key_change_matcher.py) and
compare_l6_oracle's route to it (fix plan run 6, piece K6; F-7.S-50, F-7.S-51, F-7.6-6).

M-S28 (b), as amended 2026-12-13: of all one-to-one matchings within the tolerance, the one with
the most matched pairs; among those the most hits; among those the smallest distance sum; a
remaining equality by an order pinned with the tool. A pair arriving at different keys is right
place, wrong key. Checked by hand cases and against an exhaustive search on seeded random cases.

No data files: the score_l6 check writes its TSV to a temporary folder.

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_key_change_matcher.py" -v
"""

from __future__ import annotations

import os
import random
import sys
import tempfile
import unittest
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS))

import compare_l6_oracle as l6  # noqa: E402


def _kcm():
    import key_change_matcher  # the module this piece adds
    return key_change_matcher


class OracleRoutedToTheOneMatcher(unittest.TestCase):
    """compare_l6_oracle.match_points (read also by c1_reliability) gives M-S28 (b)'s matching."""

    def test_most_pairs_not_nearest_first(self):
        # Nearest first takes (500, 400) at distance 100 and leaves 0 and 900 unmatched: one pair.
        # M-S28 (b) takes (0, 400) and (500, 900): two pairs.
        m = l6.match_points([0, 500], [400, 900], 480)
        self.assertEqual(m.matched, 2)
        self.assertEqual(sorted((o, g) for o, g, _ in m.pairs), [(0, 400), (500, 900)])
        self.assertEqual(m.ours_unmatched, [])
        self.assertEqual(m.gt_unmatched, [])
        self.assertEqual(m.precision, 1.0)

    def test_pair_tuple_indexes_the_sorted_unique_truth(self):
        m = l6.match_points([960, 960, 10], [970, 0, 970], 480)
        self.assertEqual(m.ours_total, 2)
        self.assertEqual(m.gt_total, 2)
        for o, g, gi in m.pairs:
            self.assertEqual(sorted({0, 970})[gi], g)

    def test_key_change_at_another_key_is_not_a_hit(self):
        m = l6.match_points([1920], [1920], 480,
                            ours_keys={1920: (7, False)}, gt_keys={1920: (2, True)})
        self.assertEqual(m.matched, 1)
        self.assertEqual(m.hits, 0)
        self.assertEqual(m.right_place_wrong_key, 1)
        self.assertEqual(m.precision, 0.0)
        self.assertEqual(m.recall, 0.0)

    def test_score_l6_key_areas_graded_by_arrival_key(self):
        # GT: C major from 0, G major from tick 1920 (quarterbeats 4), back to C at 3840.
        # L6 key areas: C from 0, G from 1920 (a hit), F from 3840 (right place, wrong key).
        with tempfile.TemporaryDirectory() as tmp:
            tsv = os.path.join(tmp, "x.harmonies.tsv")
            header = ["mn", "mn_onset", "quarterbeats", "globalkey", "localkey", "chord", "numeral",
                      "relativeroot", "cadence", "phraseend"]
            rows = [("1", "0", "0", "C", "I", "I", "I"), ("2", "0", "4", "C", "V", "I", "I"),
                    ("3", "0", "8", "C", "I", "I", "I")]
            with open(tsv, "w", encoding="utf-8", newline="") as f:
                f.write("\t".join(header) + "\n")
                for r in rows:
                    f.write("\t".join(list(r) + ["", "", ""]) + "\n")
            fs = {"l6": {"punctuationSpans": [], "cadenceAlignments": [], "keyAreas": [
                {"startTick": 0, "endTick": 1920, "localTonicPc": 0, "localMinorMode": False},
                {"startTick": 1920, "endTick": 3840, "localTonicPc": 7, "localMinorMode": False},
                {"startTick": 3840, "endTick": 5760, "localTonicPc": 5, "localMinorMode": False},
            ]}}
            r = l6.score_l6("x", fs, Path(tsv))
        km = r["keyarea"]
        self.assertEqual((km.matched, km.hits, km.right_place_wrong_key), (2, 1, 1))
        self.assertEqual((km.ours_total, km.gt_total), (2, 2))
        self.assertEqual(km.precision, 0.5)


class TheMatcherItself(unittest.TestCase):

    def test_hits_before_distance(self):
        k = _kcm()
        a = [k.Change.at(0, "X")]
        g = [k.Change.at(100, "Y"), k.Change.at(200, "X")]
        m = k.match_changes(a, g, 480)
        self.assertEqual([(p.analysis, p.truth, p.hit) for p in m.pairs], [(0, 1, True)])
        self.assertEqual(m.missed_changes, [0])

    def test_distance_before_order(self):
        k = _kcm()
        m = k.match_changes([k.Change.at(100)], [k.Change.at(0), k.Change.at(60)], 480)
        self.assertEqual([(p.truth, p.distance, p.offset) for p in m.pairs], [(1, 40, 40)])

    def test_pinned_order_on_equal_distance(self):
        k = _kcm()
        # Both truths at distance 100: the pinned order takes the earlier ground-truth position.
        m = k.match_changes([k.Change.at(100)], [k.Change.at(200), k.Change.at(0)], 480)
        self.assertEqual([(p.truth, p.offset) for p in m.pairs], [(1, 100)])

    def test_pivot_matched_at_either_edge(self):
        k = _kcm()
        pivot = k.Change(positions=(960, 1440), key="F")
        m = k.match_changes([k.Change.at(1440, "F")], [pivot], 0)
        self.assertEqual([(p.distance, p.offset, p.hit) for p in m.pairs], [(0, 0, True)])
        m = k.match_changes([k.Change.at(1400, "F")], [pivot], 0)
        self.assertEqual(m.pairs, [])
        m = k.match_changes([k.Change.at(900, "F")], [pivot], 480)
        self.assertEqual([p.offset for p in m.pairs], [-60])

    def test_tolerance_per_truth_change(self):
        k = _kcm()
        g = [k.Change.at(1000), k.Change.at(5000)]
        m = k.match_changes([k.Change.at(1400), k.Change.at(5400)], g, [480, 240])
        self.assertEqual([(p.analysis, p.truth) for p in m.pairs], [(0, 0)])
        self.assertEqual(m.false_changes, [1])
        self.assertEqual(m.missed_changes, [1])
        with self.assertRaises(ValueError):
            k.match_changes([], g, [480])
        with self.assertRaises(ValueError):
            k.match_changes([], g, -1)

    def test_counts_and_shares(self):
        k = _kcm()
        a = [k.Change.at(0, 1), k.Change.at(1000, 2), k.Change.at(9000, 3)]
        g = [k.Change.at(10, 1), k.Change.at(1000, 5), k.Change.at(5000, 4), k.Change.at(7000, 4)]
        m = k.match_changes(a, g, 100)
        self.assertEqual((m.hits, m.right_place_wrong_key), (1, 1))
        self.assertEqual(m.false_changes, [2])
        self.assertEqual(m.missed_changes, [2, 3])
        self.assertEqual(m.hit_offsets, [-10])
        self.assertAlmostEqual(m.precision, 1 / 3)
        self.assertAlmostEqual(m.recall, 1 / 4)

    def test_empty_sides(self):
        k = _kcm()
        m = k.match_changes([], [], 480)
        self.assertEqual((m.pairs, m.precision, m.recall), ([], 0.0, 0.0))
        m = k.match_changes([k.Change.at(0)], [], 480)
        self.assertEqual(m.false_changes, [0])

    def test_against_exhaustive_search(self):
        """The four criteria, checked against every matching on seeded random cases."""
        k = _kcm()
        rng = random.Random(20261222)
        for _ in range(400):
            na, nt = rng.randint(0, 5), rng.randint(0, 5)
            keys = [None] if rng.random() < 0.3 else ["A", "B"]
            a = [k.Change.at(rng.randrange(0, 2000, 40), rng.choice(keys)) for _ in range(na)]
            g = [k.Change.at(rng.randrange(0, 2000, 40), rng.choice(keys)) for _ in range(nt)]
            tol = [rng.choice([0, 120, 480]) for _ in range(nt)]
            got = k.match_changes(a, g, tol)
            self.assertEqual(sorted((p.analysis, p.truth) for p in got.pairs), _exhaustive(k, a, g, tol))


def _exhaustive(k, a, g, tol):
    cands = []
    for i, x in enumerate(a):
        for j, y in enumerate(g):
            d, _ = k.distance_and_offset(x, y)
            if d <= tol[j]:
                cands.append((d, min(x.positions), min(y.positions), i, j))
    cands.sort()
    best, best_key = [], None

    def rec(idx, used_a, used_g, chosen):
        nonlocal best, best_key
        if idx == len(cands):
            pairs = [cands[c] for c in chosen]
            hits = sum(1 for c in pairs if a[c[3]].key == g[c[4]].key)
            key = (len(pairs), hits, -sum(c[0] for c in pairs),
                   tuple(1 if c in chosen else 0 for c in range(len(cands))))
            if best_key is None or key > best_key:
                best_key, best = key, sorted((c[3], c[4]) for c in pairs)
            return
        rec(idx + 1, used_a, used_g, chosen)
        c = cands[idx]
        if c[3] not in used_a and c[4] not in used_g:
            rec(idx + 1, used_a | {c[3]}, used_g | {c[4]}, chosen + [idx])

    rec(0, frozenset(), frozenset(), [])
    return best


if __name__ == "__main__":
    unittest.main()
