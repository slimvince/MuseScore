# Piece W, run 4 — prediction (written before any change; not edited afterwards)

Written 2026-12-22, before `W.patch` is applied in the worktree and before any edit.

## What I will change (against the landing `9f66c4c228`)

Run 3's `W.patch` as it stands, plus:
1. `tools/wir_placement_exclusions.json`: ten stems (the seven + bwv245.40, bwv279, bwv190.7, each `OI-405`, with the
   brief's reasons); `"ruled"` names 2026-12-22 11:33 (Q1 (a) for bwv245.40, bwv279; Q2 (d) for bwv190.7).
2. `tools/tests/test_wir_placement_stops.py`: `RULED` becomes the ten (the test that pins the list).
3. `tools/wir_placement_check.py`: the root test assigns no cause; it lists every chorale under 85 % with its share
   and each label whose root does not sound (stem, measure, beat, pass, label, root pitch class, tick); no check
   result depends on a cause; docstring and Markdown no longer speak of a cause found.
No change to `dcml_parser.py` or any other code.

## Premises (#17)

- P1 FACT (run 3 report §3 W; `W_TRIAL_unruled_three_left_out_checks_R2x.md`): with exactly these ten left out, the
  loader stops on no stem, unfolds six, and every check held; that trial used the same `dcml_parser` I will ship.
- P2 ASSUMPTION: the trial's leave-out copy differs from mine only in the reason texts and `ruled` text, which no
  code reads for placement. So the grading is the trial's.
- P3 ASSUMPTION: dropping the cause changes only the check script's report and check 3's verdict logic, not any tick,
  dump or a8 figure (the check script is not read by a8).

## Quantitative prediction: a8 figures, W against P (each preset identical)

| figure | P | W (predicted) |
|---|---|---|
| root agreement % | 77.0341 | 86.0859 (±0.0001; identical to the trial) |
| hard-stop duration (class (b)) | 1,817,280 | 1,049,640 |
| scored duration | 8,300,640 | 8,078,400 |
| unscored duration | 186,720 | 40,320 |
| variant (b) root-failing runs | 4,547 | 3,178 |
| variant (a) root-failing runs | 1,468 | 1,694 |

Cowork's comparison figures (86.09 / 1,049,640 / 8,078,400) I expect matched exactly, since P (run 3's a8_P, equal
by first check 8) is unchanged. Confidence: high (P1); the only way to miss is if P moved (first check 8) or the trial
copy differed in code from run 3's committed W.patch.

- The dump: 316 stems placed, 6 unfolded (bwv110.7, bwv112.5, bwv20.7, bwv227.1, bwv277, bwv366), 10 left out,
  stopped on none, 17,988 labels per preset, exit 0.
- Check 2: 1,955 moved labels in 243 chorales (left out 547 in 10; repeat unfolded 287 in 6); UNEXPLAINED 0.
- Check 3, root test (R2): 2 chorales under 85 % — bwv226.2 (1 of 112) and bwv364 (32 of 38), now listed without
  cause, with their 111 and 6 non-sounding labels. R3 (with T): bwv364 only (bwv226.2 about 101-111 of 112).
- With T on top (R4): root agreement about +0.4 to +0.5 points, bwv226.2 alone moving (Cowork: about half a point).
- Tests: `tools/tests` 210 at run 3 (184 + 26) → 210 + any I add; I plan to add one test file for the root-test
  listing (a few tests), so about 212-214, all passing in the main tree (the CRLF `test_metric_scripts` case may
  error only in a worktree, known).
- `robust_stop_diff --grader-change`: `OVERALL: FAIL` non-zero, coverage shrunk by ten (expected per brief).
