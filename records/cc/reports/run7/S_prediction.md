# S — prediction (written before any change; #17b)

Base: the landing `002bda6af78dccbe13925a6bc26494ca8c3daff2`. Source: `records/cc/reports/run6/held/K2-5.patch`
(read from the git blob; the working-tree copy is CRLF under `core.autocrlf=true` and does not apply as is).

## S-1 — exact only (`tools/compare_rn.py`; new `tools/tests/test_compare_rn_whole_label_agree.py`)

Changes: the module docstring's `rn_agree` line (K2-5's text); `format_report` and `format_grid_report` compute
`rn_agree` from `exact` alone (K2-5's hunks), each printed line labeled "whole label (exact)" instead of K2-5's
"exact only"; the `partial_match` line (region report) and the `partial` bucket line (duration report) stay printed on
their own lines, unchanged. Rows: F-7.10-8 (compare_rn's part), H-7.10-36. Part B item 1 (first half).

Expected effect:
- **a8:** no file moves (a8_rebaseline_measure.py calls `classify_pair` only, never `format_report` /
  `format_grid_report`; checked by `git grep`). No analysis output, no golden moves.
- **Another tool's figure — compare_rn itself, `--wir-bach` baroque:** the `rn_agree` line falls from exact+partial to
  exact alone. Region count: 74.5 % (9357/12563) → about 60.5 % (the exact share without S-2's notation equivalence;
  run 6 measured 61.2 % (7691/12563) with it). Duration: 72.5 % → about 52.9 % (the brief's expectation; run 6 measured
  53.5 % with S-2). The `exact_match` line, `partial_match` line, every bucket line, the pattern list, the key and
  quality breakdowns: unchanged, byte for byte. Jazz and Default move the same way.
- No other tool reads compare_rn's printed `rn_agree` line (git grep over `tools/`, outside `tools/audit/`: no parser).
- Test: the new test fails on the landing (rn_agree prints 70.0 %, exact+partial) and passes after.

## S-2 — the spelling part (`tools/compare_rn.py`; new `tools/tests/test_compare_rn_notation_equivalence.py`)

Changes: the docstring's `exact` line, the `_comparable_notation` block (three regexes and the function), and its
use in `classify_pair`'s exact test — K2-5's hunks verbatim. Tests: K2-5's `NowExact` and `StillPartial` classes.

Expected effect:
- **a8 moves:** `summary.json` `agg.bucket_dur` `exact` up and `partial` down by the same amount on every preset; on
  the landing alone +47,040 / −47,040 (run 6's K2-5: 4,272,720 → 4,319,760, 1,586,400 → 1,539,360); on act 5's stack
  (after K1-3, K1-4) the stacked table's 4,318,800 / 1,541,760. Every other a8 file and figure (root, RN agreement,
  key, hard stop, runs) unchanged: a8 credits exact and partial alike. No label, no run, no `.ours.json` moves.
- **compare_rn `--wir-bach` baroque, on S-1:** exact rises by the pairs made equal: region 60.5 % → 61.2 %
  (7691/12563), duration 52.9 % → 53.5 % (run 6's figures); `partial_match` falls by the same count; the top
  disagreement patterns lose the pairs now exact. Root, key, quality lines unchanged.
- Other tools whose figures split exact from partial move with it if run: `cc_stepM_l5_measure.py` (its rank 4 vs 3
  and the AppliedSecondary exact list), `test_metric_primitives_l0l1.py`'s fixtures only if they hold such spellings
  (expected not: the suite stays green). Tools that credit exact and partial together (`cc_eg2_probe`, `c1_reliability`,
  `run_dlc_baseline`, `cc_e0_fullspine_measure`'s rn_agree, `classify_key_disagreement`) do not move.
- Test: `NowExact` fails on the landing (9 subtests "partial" ≠ "exact"); `StillPartial` passes both ways (a guard).

## Both

Together the code hunks equal K2-5's, apart from S-1's printed label and the test files. S-1 and S-2 each apply alone on
the landing, and S-2 applies on S-1.
