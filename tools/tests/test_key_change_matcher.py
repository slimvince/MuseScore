#!/usr/bin/env python3
"""
test_key_change_matcher.py — the one matcher of M-S28 (b) (tools/key_change_matcher.py)
(fix plan run 6, piece K6; F-7.S-50, F-7.S-51, F-7.6-6).

M-S28 (b), as amended 2026-12-13: of all one-to-one matchings within the tolerance, the one with
the most matched pairs; among those the most hits; among those the smallest distance sum; a
remaining equality by an order pinned with the tool. A pair arriving at different keys is right
place, wrong key. Checked by hand cases and against an exhaustive search on seeded random cases.

No data files.

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_key_change_matcher.py" -v
"""

from __future__ import annotations

import random
import sys
import unittest
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS))

import key_change_matcher  # noqa: E402


def _kcm():
    return key_change_matcher


def _pairs(analysis, truth, tolerance):
    """The matched (analysis tick, truth tick) pairs of two lists of ticks."""
    k = _kcm()
    m = k.match_changes([k.Change.at(t) for t in analysis], [k.Change.at(t) for t in truth], tolerance)
    return sorted((analysis[p.analysis], truth[p.truth]) for p in m.pairs)


class TheMostPairs(unittest.TestCase):
    """The cases that tell M-S28 (b)'s matching from a nearest-first one, written by hand."""

    def test_most_pairs_not_nearest_first(self):
        # Nearest first takes (500, 400) at distance 100 and leaves 0 and 900 unmatched: one pair.
        # M-S28 (b) takes (0, 400) and (500, 900): two pairs.
        self.assertEqual(_pairs([0, 500], [400, 900], 480), [(0, 400), (500, 900)])
        # In the order of the analysis, 450 takes its nearest, 500, and 900 is left: one pair.
        self.assertEqual(_pairs([450, 900], [0, 500], 480), [(450, 0), (900, 500)])

    def test_tolerance_and_one_to_one(self):
        self.assertEqual(len(_pairs([0], [480], 480)), 1)       # at the tolerance
        self.assertEqual(len(_pairs([0], [481], 480)), 0)       # beyond it
        self.assertEqual(len(_pairs([0, 10], [5], 480)), 1)     # one truth change, one pair
        self.assertEqual(len(_pairs([], [5], 480)), 0)
        self.assertEqual(len(_pairs([100, 100], [100, 100], 480)), 2)   # repeated ticks kept

    def test_key_change_at_another_key_is_not_a_hit(self):
        k = _kcm()
        m = k.match_changes([k.Change.at(1920, (7, False))], [k.Change.at(1920, (2, True))], 480)
        self.assertEqual((len(m.pairs), m.hits, m.right_place_wrong_key), (1, 0, 1))
        self.assertEqual((m.precision, m.recall), (0.0, 0.0))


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
