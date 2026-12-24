# G-1 — `N`, `It` and `It/ii` in the numeral grading: what changes, what moves, what is left

## What the patch does

In `compare_rn.classify_pair`, the shared per-cell verdict:
- `N…` is compared as `bII…`, the bare `N` as `bII6` (RomanText's shorthand of `N6`; music21 9.9.1 gives both the same notes);
- two augmented sixths are the same label where kind, figure and applied target agree; a bare token is its usual figure
  (`It` = `It6`, `Ger` = `Ger6` = `Ger65`, `Fr` = `Fr6` = `Fr43`; the DCML tables' `figbass` column and music21 agree).

`split_rn(normalise_rn(·))` itself still gives None for these labels, against the brief's wording. Its None, and
`extract_quality`'s `?`, are pinned in `tools/tests/test_metric_scripts.py` (rule 1: no pinned value changes), and
`tools/joint_estimator/normalize.py` routes the labels on that None.

## a8 moves

On the chorales (`g1_a8.py` over `tools/corpus/baroque`, a8's grid; `g1_a8_before.txt`, `g1_a8_after_G-2.txt`), 7 cells
change category, none its root or key verdict:

| Cells | Ticks | Change | Cause |
|---|---|---|---|
| bwv2.6, bwv174.5, bwv248.35-3, bwv276, bwv418 | 2,400 | `partial` to `key_disagree` (2,160) or `quality_disagree` (240) | the annotation's `N` / `N6` now has a degree, and ours (IV, VI) is another |
| bwv351 (`It` / `It6`), bwv60.5 (`It/ii` / `It6/ii`) | 960 | `partial` to `exact` | one label in two spellings |

Totals before and after, of 8,078,400 scored ticks: exact 4,318,800 to 4,319,760; partial 1,541,760 to 1,538,400;
key_disagree 1,045,800 to 1,047,960; quality_disagree 90,480 to 90,720; root_err unchanged at 1,081,560. a8 itself was not
run by this piece.

## The DCML numeral columns, on run 8's joint outputs (534 pieces, `g1_residual.txt`)

| | before | after |
|---|---|---|
| exact, all corpora | 20.422 % | 20.426 % |
| exact + partial, all corpora | 42.400 % | 42.388 % |

**The effect is small because the roots differ, not the spelling.** DCML roots `It6` and `Ger6` as vii/V and `Fr6` as V/V.
The joint writer roots its `It` on the tonic of its key. The verdict tests the root first, so our `It` against DCML's `It6`
in the same key is `root_err` before and after the patch.

**What is left:**
- **exact is still too low by at most 0.032 points** (20,010 ticks where both sides have the same augmented-sixth label
  but different roots); by corpus at most 0.096 points (mozart), then cpe_bach 0.077, beethoven 0.033, tchaikovsky
  0.028, grieg 0.013, the other five 0. Run 8's V1 bounded it at 1.62 points;
- **exact + partial still includes 0.238 points** where our augmented sixth meets another label on the same root and is
  compared by root alone (at most 0.490, grieg). `test_metric_scripts.py` pins that fallback;
- our `It` stands for all three kinds, so against `Ger6` or `Fr6` it is never exact.

Crediting the 0.032 points needs the augmented sixths taken out of the root test (M-S25 (c)). That is a counting change of
the second re-baseline (OI-411), so it is not made here.

## Seen beside it, not changed

The legacy writer's `It+6`, if it occurs, would be read as the tonic with an augmented sign: `_IT6_RE` does not match the
`+`. Not measured. Run 8's V1 counted 11 legacy regions `Ger+6`, which stay compared by root alone.
