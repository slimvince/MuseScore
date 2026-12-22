#!/usr/bin/env python3
"""key_change_matcher.py — the one matching procedure of the measurement design.

Specification: statement M-S28 (b) of `cowork_derived_specification_measurement_design_2026_12_09.md`, as amended
2026-12-13, 13:15 (the rulings log, question 1 of chapter 5's third-portion surface, "A2"). M-S47 (c) and M-S48 name
the same procedure for phrase positions and cadence places, so this one module serves key changes, phrase positions
and cadence places alike (principle 6).

The rule, M-S28 (b): each change of either side is matched to at most one change of the other, within the tolerance.
Of all the matchings that meet this, the one taken has

  1. the largest number of matched pairs; among those,
  2. the largest number of hits (a matched pair whose two changes arrive at the same key); among those,
  3. the smallest sum of the distances between the two changes of each pair; and
  4. an equality that remains is resolved by the order pinned here (#16): among the matchings still equal, the one
     that holds the candidate pair first in the order (distance, the analysis change's earliest position, the ground
     truth change's earliest position, analysis index, ground-truth index); among those still equal, the one that
     holds the next candidate pair in that order; and so on.

A matched pair that arrives at different keys is *right place, wrong key*: not a hit, counted apart. Unmatched changes
of the analysis are false; unmatched changes of the ground truth are missed. Precision is hits over the analysis's
changes, recall hits over the ground truth's changes (M-S28 (c)). A caller that grades a place only (M-S47, M-S48)
gives no key on either side (`key=None`), so every matched pair is a hit.

Distance. A change holds one position in ticks, or several: a pivot's ground-truth change lies at the pivot's span, and
a change of the analysis at either edge of that span matches it (M-S28 (f)). (M-S47 (b)'s RomanText `||`, measured to
the chord on either side of it with its own rule at an equality, has no caller yet and is not served here.) The
distance between two changes is the smallest absolute
difference between a position of one and a position of the other; its signed offset (M-S28 (e)) is the analysis's
position minus the ground truth's, for the first such nearest pair of positions (in the order the positions are given),
negative when the analysis is earlier. The statement that uses this matching may define its distance otherwise; it
then passes its positions so that this distance is its own.

Tolerance. Given per ground-truth change, in ticks (M-S28 (d): the score's notated beat and bar at the ground truth's
change; the caller computes them, since the meter is read from the ground truth's source). A pair is a candidate only
when its distance is at most the ground-truth change's tolerance.

Method: the four criteria are one integer weight per candidate pair, ordered so that each criterion outweighs every
later one; the matching of largest total weight is found exactly by the Hungarian method (Kuhn 1955; Munkres 1957;
the O(n^3) form with potentials), separately on each connected group of candidate pairs. The pinned order of
criterion 4 gives each candidate pair its own power of two, so no two matchings weigh the same and the result is
unique and reproducible.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Hashable, Optional, Sequence, Union


@dataclass(frozen=True)
class Change:
    """One change of either side: its position(s) in ticks, and the key it arrives at (None: place only)."""
    positions: tuple
    key: Optional[Hashable] = None

    @staticmethod
    def at(tick: int, key: Optional[Hashable] = None) -> "Change":
        return Change(positions=(int(tick),), key=key)


@dataclass(frozen=True)
class Pair:
    analysis: int      # index into the analysis's changes
    truth: int         # index into the ground truth's changes
    distance: int      # ticks, >= 0
    offset: int        # analysis position minus ground-truth position (negative: the analysis is earlier)
    hit: bool          # both changes arrive at the same key


@dataclass
class Matching:
    pairs: list = field(default_factory=list)   # Pair, sorted by analysis index
    analysis_count: int = 0
    truth_count: int = 0

    @property
    def hits(self) -> int:
        return sum(1 for p in self.pairs if p.hit)

    @property
    def right_place_wrong_key(self) -> int:
        return sum(1 for p in self.pairs if not p.hit)

    @property
    def false_changes(self) -> list:
        """Indices of the analysis's unmatched changes."""
        used = {p.analysis for p in self.pairs}
        return [i for i in range(self.analysis_count) if i not in used]

    @property
    def missed_changes(self) -> list:
        """Indices of the ground truth's unmatched changes."""
        used = {p.truth for p in self.pairs}
        return [j for j in range(self.truth_count) if j not in used]

    @property
    def hit_offsets(self) -> list:
        """Signed offsets of the hits (M-S28 (e))."""
        return [p.offset for p in self.pairs if p.hit]

    @property
    def precision(self) -> float:
        return self.hits / self.analysis_count if self.analysis_count else 0.0

    @property
    def recall(self) -> float:
        return self.hits / self.truth_count if self.truth_count else 0.0


def distance_and_offset(a: Change, g: Change) -> tuple:
    """(distance, signed offset) of analysis change @p a against ground-truth change @p g."""
    best = None
    for pa in a.positions:
        for pg in g.positions:
            d = abs(int(pa) - int(pg))
            if best is None or d < best[0]:
                best = (d, int(pa) - int(pg))
    if best is None:
        raise ValueError("a change holds no position")
    return best


def _hungarian_max(w: list) -> list:
    """Exact maximum-weight assignment of a square integer matrix @p w (list of rows).
    Returns col_of_row. The Hungarian method with potentials, on costs -w."""
    n = len(w)
    max_abs = max((abs(x) for row in w for x in row), default=0)
    inf = 1 << (max_abs.bit_length() + n.bit_length() + 4)
    u = [0] * (n + 1)
    v = [0] * (n + 1)
    p = [0] * (n + 1)      # p[j]: row (1-based) assigned to column j
    way = [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [inf] * (n + 1)
        used = [False] * (n + 1)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = inf
            j1 = 0
            row = w[i0 - 1]
            for j in range(1, n + 1):
                if not used[j]:
                    cur = -row[j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    col_of_row = [0] * n
    for j in range(1, n + 1):
        if p[j]:
            col_of_row[p[j] - 1] = j - 1
    return col_of_row


def match_changes(analysis: Sequence[Change], truth: Sequence[Change],
                  tolerance: Union[int, Sequence[int]]) -> Matching:
    """Match the analysis's changes to the ground truth's by M-S28 (b) (the module docstring).

    @p tolerance: ticks, one value for every ground-truth change or one per ground-truth change."""
    na, nt = len(analysis), len(truth)
    if isinstance(tolerance, int):
        tols = [tolerance] * nt
    else:
        tols = [int(t) for t in tolerance]
        if len(tols) != nt:
            raise ValueError(f"{len(tols)} tolerances for {nt} ground-truth changes")
    if any(t < 0 for t in tols):
        raise ValueError("a tolerance is negative")

    # The candidate pairs, in the pinned order of criterion 4.
    cands = []
    for i, a in enumerate(analysis):
        for j, g in enumerate(truth):
            d, off = distance_and_offset(a, g)
            if d <= tols[j]:
                cands.append((d, min(a.positions), min(g.positions), i, j, off, a.key == g.key))
    cands.sort(key=lambda c: c[:5])

    # Connected groups of candidate pairs (union-find over analysis nodes 0..na-1, truth nodes na..na+nt-1).
    parent = list(range(na + nt))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for c in cands:
        ra, rb = find(c[3]), find(na + c[4])
        if ra != rb:
            parent[ra] = rb
    groups: dict = {}
    for c in cands:
        groups.setdefault(find(c[3]), []).append(c)

    pairs = []
    for gc in groups.values():           # gc keeps the pinned order
        rows = sorted({c[3] for c in gc})
        cols = sorted({c[4] for c in gc})
        k = len(gc)
        m = min(len(rows), len(cols))
        max_d = max(c[0] for c in gc)
        d_unit = 1 << k                              # outweighs every sum of criterion-4 terms
        h_unit = d_unit * (m * max_d + 2)            # outweighs every distance-sum difference plus ties
        p_unit = h_unit * (m + 1)                    # outweighs every hits difference plus the rest
        n = max(len(rows), len(cols))
        ri = {r: x for x, r in enumerate(rows)}
        ci = {c: y for y, c in enumerate(cols)}
        w = [[0] * n for _ in range(n)]
        info = {}
        for rank, c in enumerate(gc):
            d, _pa, _pg, i, j, off, hit = c
            x, y = ri[i], ci[j]
            w[x][y] = p_unit + (h_unit if hit else 0) - d_unit * d + (1 << (k - 1 - rank))
            info[(x, y)] = Pair(analysis=i, truth=j, distance=d, offset=off, hit=hit)
        for x, y in enumerate(_hungarian_max(w)):
            if (x, y) in info:
                pairs.append(info[(x, y)])
    pairs.sort(key=lambda p: (p.analysis, p.truth))
    return Matching(pairs=pairs, analysis_count=na, truth_count=nt)
