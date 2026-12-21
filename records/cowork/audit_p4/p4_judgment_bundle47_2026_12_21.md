# P4 of the audit's portions 4 to 7: the Cowork side's reading (step 6 of 7)

Written 2026-12-21 from paste 2 (predictions `9800216954`, instrument `331e70d3d7`, freeze 2 `aabc955610`, revert
`652be245f8`, report `10f6d91245`).

## 1. The check

`p4_check_bundle47.py` re-run on a clone at `aabc955610` gave the run's lines, 0 problems:

| Group | Population | Rows | Dead | One-sided | Mixed | Predictions met |
|---|---|---|---|---|---|---|
| src | A (361 chorales, all in full) | 799 | 405 | 262 | 132 | 783 |
| src | B (23 large scores, 11 in full, 12 skipped over 4,000 events) | 799 | 400 | 258 | 141 | 767 |
| src | D (batch tool drivers) | 799 | 422 | 106 | 271 | 706 |
| batch tool | D | 699 | 125 | 264 | 310 | 633 |
| Python | D | 1,702 | 549 | 602 | 551 | 1,465 |

`src/` and `tools/batch_analyze.cpp` equal the start commit; the suites passed at the start, with the counter in and
off, and after the revert.

## 2. What the counts say

- **No count contradicts the adjudication.** Every pass-2 hit marked legacy-only or unreached was compared with its
  row's in-app counts. Rows that fire in the app carry hits whose arm names the other copy (H-4.1-3, H-5.1-13,
  H-5.2-11: the live copy fires, the legacy one is the finding), or a guard that is always true (H-6.5-3:
  `notationtuningbridge.cpp:87` true 361 of 361 times, so the absent-configuration fallback is never taken, as the hit
  says). Live hits on rows dead in the app confirm their text (H-5.2-20, the key area never fed) or sit on the
  Tune-as path, which is off at the defaults (H-6.5-14, -15; recorded in the adjudication §3 item 5). H-6.1-20's file
  is not compiled into the test target and has no count.
- **The tuning group is dead on D (200 of 200):** the batch tool does not reach tuning. Expected; its in-app counts
  carry it.
- **Missed predictions (444 lines).** Only 30 are "predicted dead, found live", all in `chordsymbolformatter.cpp`
  (augmented major-seventh suffixes at 326-331, the Cb and Fb names at 108, and nearby): the music has these chords. The
  rest are one-sided against mixed. No finding; the always-true and always-false conditions go to the fix plan as notes
  (class 5), to remove or justify when that code is rebuilt.
- **What the counts cannot show:** a dead sub-test inside a multi-line Python condition, or a dead disjunct inside one
  C++ `if` (7.10 and 7.18 self-checks). The rows concerned already carry hits.
- **Rows without a D count:** the four timed-out Python drivers (`compare_rn_cross_corpus`, `c1_reliability`,
  `calibration_fit`, `conformal_check`), the failed `cc_eg2_probe_default_own` (a 351-of-352 corpus), the five joint
  diagnostic options (they write tracked files, so no driver), `check_parity.py` and `open_items_split_check.py`.
  Their rows keep their blind verdicts; no verdict rests on a count.
- **Two functions with no row and no count:** `phraseboundaryview.cpp:257` and `:461` (closing run, K1 and K2).

## 3. What the run found beyond the counts

The per-tie-chain whole-score decode in region tuning, the whole-score decode per click, and the 0xC0000409 abort on
three large scores: in the adjudication's §4, items 2 and 3, for the fix plan's performance group.
