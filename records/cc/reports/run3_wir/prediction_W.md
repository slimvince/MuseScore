# W — prediction (#17b), written 2026-12-22 before any change in the worktree

Written before G3.patch is applied and before any code is changed or measured. Sources read for it: the run 2
report §3 (G3), §4 (the five checks and the table), §5 (reviewer 3); `records/cc/reports/run2_g3/wir_placement_checks.json`
(the 15 stems on the old placement and their reasons); `compare_analyses._dcml_time_spans` (the last label's span runs
to the piece's end). Nothing below is a measured number of this run; every figure is an estimate.

## Premises (labels per #17a)

- P1 FACT (run 2 evidence): 15 stems stayed on the old placement in G3; 6 of them are on the leave-out list
  (bwv244.40, bwv348, bwv140.7, bwv324, bwv48.3, bwv374), the other 9 are exactly the nine to unfold. bwv62.6 was
  placed by G3 and is now left out.
- P2 FACT (`compare_analyses.py:657-662`): the last When in Rome label's span runs to the piece's end, so under the
  old placement the written-out repeats of the nine were already scored (graded against misplaced labels).
- P3 ASSUMPTION: the nine scores' second passes are note-for-note identical to the first (Cowork read the files, not
  the notes). If one fails condition (c), that stem is a STOP for W, not graded.
- P4 ASSUMPTION: the seven left-out stems weigh about 2.2 % of graded time (Cowork's reading), about 26,000 ticks each.

## Predicted effect of W against run 2's after (G3: root 83.45, RN 69.60, hard stop 1,309,680, scored 8,402,880)

Per preset (the three presets give the same figures, as in run 2):

| figure | run 2 after | W predicted | range |
|---|---|---|---|
| root agreement % | 83.45 | about 85.2 | 84.3 to 86.2 |
| Roman-numeral agreement % | 69.60 | about 71.0 | 70.2 to 72.2 |
| key agreement, local % | 80.63 | about 81.3 | 80.6 to 82.3 |
| key agreement, home % | 56.41 | about 56.5 | 55.5 to 57.5 (direction unsure) |
| hard-stop duration (class (b)) | 1,309,680 | about 1,140,000 | 1,060,000 to 1,240,000 (falls) |
| scored duration | 8,402,880 | about 8,215,000 | 8,170,000 to 8,260,000 (falls by the seven; unfolding adds little scored time, P2) |
| variant (b) root-failing runs | 3,696 | about 3,450 | 3,300 to 3,600 (falls) |

Against P (the grader before G3: root 77.03, hard stop 1,817,280, scored 8,300,640), W gives the G3 change plus the
above: root about +8 points, hard stop about −670,000, scored about −85,000.

Mechanism for the size: the seven left out remove about 185,000 scored ticks, about a third of them root-disagree
(four were badly placed: bwv48.3, bwv374, bwv62.6, bwv324); the nine unfolded move their post-repeat bars and the
written-out repeat from misplaced labels to placed ones, turning roughly 100,000 to 140,000 ticks of root disagreement
into agreement.

## Predicted label counts and coverage

- a8 coverage: `wir_covered` 326 → 319, `wir_left_out` 7, `no_wir` = total − 319 − 7, parse failures unchanged.
- Labels (baroque dump): 18,418 → about 18,290 (about −350 labels of the seven, about +220 second-pass labels of the
  nine).
- The unfold rule fires on exactly the nine (bwv20.7, bwv110.7, bwv112.5, bwv190.7, bwv227.1, bwv245.40, bwv277,
  bwv279, bwv366), condition (c) passing on all nine (P3; confidence moderate).
- No stem raises the missing-score exception on the real corpus.

## Predicted checks (R2: P→W)

- Check 1 holds (W changes no analysis).
- Check 2: G3's moves (split bar, beat unit, pickup, other) plus "repeat unfolded" for the nine and "left out
  (OI-405)" for the seven; nothing unexplained. Against run 2's `ticks_after.json`: only the nine and the seven differ.
- Check 3: placed labels differ from music21 only in the G3-expected stems (bwv261, bwv276, bwv304, bwv4.8) and in the
  nine unfolded (music21's file-numbered position, shown equal to music21's). Root test under 85 %: bwv226.2
  (about 1 %, transposition, T's piece) and bwv364 (about 84 %, E's piece); each of the nine unfolded at or above 85 %
  (confidence moderate); possibly one or two more chorales just under 85 % with an analysis cause.
- Check 4 holds with the moved runs classed.
