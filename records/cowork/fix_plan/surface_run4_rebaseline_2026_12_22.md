# Run 4: ratify the new grading baseline? A decision for you

Phase 5 of 5 (the fix plan), group 1 of 5 (measurement), run 4 of the fix plan. Written by Cowork, 2026-12-22, from
run 4's report `records/cc/reports/cc_report_fix_plan_run4_2026_12_22.md` (commit `e812a20dc0`) and its evidence in
`records/cc/reports/run4_wir/`. Checked by fresh readers before posting (rule 27).

Time is counted in ticks: 480 ticks to a quarter note. A preset is one of the program's three style settings
(baroque, jazz, default); every figure below is the same for all three.

## 1. What run 4 did

- **Committed:**
  - the landing of your 11:33 rulings (`9f66c4c228`);
  - **D**, the three side reports corrected for the 12 transposed chorales (`9f4f6d5dac`). D changed none of the
    gate's figures: all 16 output files of the gate's measurement are identical to the start;
  - the report (`e812a20dc0`).
- **Measured, not committed:**
  - **W**, the grading repair as you ruled it, with ten chorales left out and six written-out repeats unfolded;
  - **T**, bwv226.2's transposition.

  Every judged check of the protocol held, for W alone and for W with T. With T added on top of W, no label moved and
  only bwv226.2 changed.
- **Not changed:** our analysis itself. All 17,644 of our analysis files have the same fingerprint (hash) before and after. None of this
  changes how precisely our program infers harmony. It changes only how precisely we **measure** that precision.

I checked the report against the computer. These three are the only commits since run 3. Nothing under `src/`,
`tools/robust_stop/` or `tools/corpus/` changed. Since run 3's landing, the working tree holds the same one modified file and two leftover files.

## 2. The figures (95 % intervals from resampling the chorales)

| | before | with W | with W and T |
|---|---|---|---|
| root agreement | 77.03 % | 86.09 % (+9.05 [+7.52, +10.75]) | **86.59 %** (+9.56 [+7.87, +11.45]) |
| Roman-numeral agreement | 64.12 % | 72.09 % (+7.97 [+6.61, +9.50]) | **72.53 %** (+8.41 [+6.90, +10.12]) |
| key agreement, against the home key | 56.14 % | 56.01 % (−0.13 [−0.91, +0.47]) | **56.44 %** (+0.29 [−0.72, +1.40]) |
| key agreement, against the local key | 78.42 % | 82.12 % (+3.71 [+2.86, +4.72]) | **82.57 %** (+4.16 [+3.03, +5.48]) |
| hard-stop duration (the gate's rule: ticks where the roots disagree and the notes decide the root) | 1,817,280 | 1,049,640 | **1,009,320** |
| scored duration (ticks graded) | 8,300,640 | 8,078,400 | **8,078,400** |
| unscored duration (ticks not graded) | 186,720 | 40,320 | 40,320 |
| chorales graded | 326 | 316 | 316 |

Key agreement against the home key barely moves with W. A chorale's home key is the same wherever the labels sit in
the bar; what moves it a little is which chorales and which stretches of time are graded, and T.

## 3. Where the +9.56 points of root agreement come from

These steps are my own computation from the measured outputs of runs 2, 3 and 4. Steps 2 to 5 have no intervals (step 1 is run 2's +6.41 [+5.45, +7.44]), and a
different order of steps would split the points a little differently.

| step, in the order computed | points | what it is |
|---|---|---|
| 1. labels placed at the right bar starts, beats and pickups (run 2's repair: 311 chorales placed from the score) | +6.41 | correct measurement |
| 2. seven chorales left out (06:29 ruling) | +0.69 | mostly removed misgrading (see below) |
| 3. three more left out (11:33 ruling) | +0.85 | removed misgrading |
| 4. the six written-out repeats unfolded | +1.10 | correct measurement |
| 5. bwv226.2's transposition corrected (T) | +0.51 | correct measurement |
| **total** | **+9.56** | |

**About 7.5 points come from placing labels correctly, 0.5 from bwv226.2's key, and about 1.5 from leaving chorales out.** Were the ten graded
wrongly before? On the old placement, seven of them scored only 13 to 42 % root agreement, against 77 % for the corpus.
Six of these have a known placement error (repeats, bar counts). bwv62.6's key does not match the score and no shift fits; the exact cause is unknown. The other three
(bwv324, bwv374, bwv48.3) were placed right and scored 75 to 92 %; leaving them out changes the average by only
−0.04 points. So the 1.5 points are almost all misgrading removed. The one uncertain part is bwv62.6, whose 14,880
graded ticks may hold real disagreement. None of the 9.56 points is a gain in the analysis itself.

## 4. Why scored duration falls by only 222,240 when the ten chorales carried 326,400

The gate grades a stretch of time only where both our analysis and the human analysis have a usable label. Elsewhere
the time is unscored.

- Leaving out the ten chorales removes their 326,400 scored ticks.
- In the 316 chorales that stay, **104,160 ticks that were not graded before are graded now**
  (8,078,400 − (8,300,640 − 326,400) = 104,160). Under the old placement, in most chorales the first label (the pickup)
  sat late, so the pickup had no human label and went ungraded. The repair puts the human labels where the human
  analysis puts them, so that time is now graded. The unfolded repeats add graded time too, because their second pass
  now carries labels. (Run 2, without the unfolding, measured a similar +102,240.)
- So: −326,400 + 104,160 = −222,240. The same newly graded time accounts for part of the fall in unscored time; the
  report does not split the rest chorale by chorale.

## 5. Settled by earlier rulings or standing rules: reported, not asked (Part B)

These follow from your rulings of 00:22, 06:29 and 11:33, or from the standing rules. They will be done unless you
object.

1. **The commit run** (run 5) commits W and T as separate commits. It saves a copy of the old reference and re-baselines
   on the figures you ratify, with the gate's key/quality split refreshed in it (00:22, Part B). Run 4's checks recorded one file under two different fingerprints, because its two copies stored line endings differently (reviewer 2, point 8). The commit run's record must not; it picks how and says so.
2. **T's figures on the new placement** go into the list of transposed chorales: shift 3 semitones, which fits 92.3 % of its 78 aligned chords
   (79.2 % at the old placement). Ruled at 11:33, Part B.
3. **Texts and hashes that T makes stale** are corrected in T's commit ("12 transposed" becomes 13; two recorded hashes
   of that list).
4. **Missing tests the reviewers found** are added, so that each guard the work relies on is tested (#11):
   - in W's commit: a test that a chorale under 85 % does not make the check fail and stop the run;
   - in a commit of its own (the repair commit changes nothing else, 00:22 Part B): tests that reach the three
     side-report calls reviewer 1 named.
5. **Two small fixes:** the check summary's wording for check 3, which now only lists low chorales (run 4's reviewer 2, point 6); and the script that assigns the cross-validation folds, which counts a left-out chorale as a file it failed to read (11:33, Part B).
6. **bwv364 stays graded.** It is the one chorale under 85 % (32 of 38). Its labels sit exactly where run 2 put them,
   and run 3's examiner found the placement correct: on each of its six failing beats, a non-chord tone sounds first.
7. **The open-items list:** OI-390 (the repair) records the commit. OI-405 lists the ten left-out chorales (bwv190.7's
   missing repeat sign is reported upstream as When in Rome issue #106). Run 4's notes go in. The correction of the three
   music21 side readers (06:29 Q3), now committed, gets its own register line, because no existing line names it.
8. **The programs that rebuild the fitted tables, weights, calibration maps and folds** read the new placement once W lands, with the ten left out (06:29 Q4 (b)). The committed tables stay as fitted until group 3; the break is declared (#23).
9. **One side report will grade fewer chorales once W lands:** the layer-3 key report reads through the shared reader,
   so it also leaves out the ten and reads the unfolded second passes. It would skip a chorale the reader refuses without saying so; the commit run makes it say so (#12, no silent loss). This side report is not part of the gate.

## 6. The decision

**Q1. Do you ratify the new grading baseline, including the graded set falling from 326 to 316 chorales?**

The gate's comparison tool reports the drop to 316 as `COVERAGE SHRUNK … FAIL`, and also prints a `SOURCE DRIFT`
warning because the ten no longer feed it. Both are expected. Under the protocol, only your ratification can accept the
drop.

- **(a) Ratify the "with W and T" figures (recommended).**
  - *Objective:* no change to inference precision. Measurement precision is the best available and measured. Labels
    are where the human analysis puts them. bwv226.2 is graded in the right key. The ten chorales your ruled rules could not place are left out and listed. Every later change to the analysis is then judged against a reference corrected for about 8 points of misplacement and wrong key.
  - *Principles:* this is a re-baseline you ratify (#14, #22), on checks that all held, with a full record (#16). The gate
    stops judging against a reference known to be misplaced (#9, #19, #21).
  - *Meta:* the gate's reference, the grader and the shared reader change. From then on, the programs that rebuild the fitted tables read the new placement (06:29 Q4 (b)), so the next refit (group 3) uses it. Our analysis and the committed fitted tables do not change now.
- **(b) Ratify "with W" only, and leave T out.**
  - *Objective:* no change to inference precision. One chorale stays graded in the wrong key: 0.51 points of root
    agreement and 40,320 ticks of false disagreement in the gate, all in bwv226.2 (the interval's lower bound is 0 only because the change sits in one chorale; the evidence for T is that its checks held and its 92.3 % fit), which would stay in the baseline at 1 of 112 labels sounding, a second chorale under 85 % whose cause is known. Measured.
  - *Principles:* this keeps a known error in the reference (against #9, #21), with no reason to: T passed every check,
    and you accepted it at 06:29 (Part B), with its effect to be approved with this re-baseline.
  - *Meta:* as (a), except that bwv226.2's correction waits.
- **(c) Don't ratify yet; keep the old baseline.**
  - *Objective:* no change to inference precision. Every analysis change in the rest of the plan would be judged on a
    reference that misplaces labels. About 8 points of root agreement (placement and T, not counting the 1.5 from leaving chorales out) are measured mismeasurement, and in the 316 chorales that stay, root disagreement falls by about 645,000 ticks, net. What that does to later
    gate decisions (a correct fix failing, a wrong one passing) is not measured.
  - *Principles:* this keeps a known-wrong instrument (against #9, #19, #21). Its one merit: nothing is accepted on a
    smaller graded set. But the ten are listed with their reasons (OI-405) and can return once a corrected file or a ruled rule places them.
  - *Meta:* nothing changes now; W and T stay uncommitted.

**Recommended: (a).**

## Questions

1. Ratify the new baseline "with W and T" (root 86.59 %, hard stop 1,009,320, scored 8,078,400, 316 chorales): (a),
   (b) with W only, or (c) not yet? *Recommended: (a).*
2. Part B (§5): any objection? *Recommended: none.*
