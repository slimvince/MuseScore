# Run 3 of the fix plan: what to rule before the grading repair can be measured

Phase 5 of 5 (the fix plan), group 1 of 5 (measurement), run 3 of the fix plan. Checked against the committed report
`records/cc/reports/cc_report_fix_plan_run3_2026_12_22.md` (`def1008c09`) and its evidence in
`records/cc/reports/run3_wir/`. Cowork's own computations are marked [Cowork].

## Where run 3 stands

- **Nothing that grades was committed.** Two commits: the landing of your 06:29 rulings (`58412e001f`) and the
  report. The gate's figures at HEAD are unchanged (a8 byte-identical to the start).
- **W (the grading repair) stopped**, as your rulings require. The repeat rule unfolds a written-out repeat only when
  the second pass equals the first note for note. That holds in 6 of the 9 chorales (bwv110.7, bwv112.5, bwv20.7,
  bwv227.1, bwv277, bwv366) and fails in 3. A chorale that is neither placed nor on the leave-out list is never graded
  the old way, so the measurement stopped there.
- **T (bwv226.2 as the 13th transposed chorale) was measured alone and every check held:** root agreement 77.03 →
  77.46 % (+0.43, 95 % [0.00, +1.30]); the hard-stop duration 1,817,280 → 1,782,480, so the ordinary rule passes. All
  113 runs that move are in bwv226.2. The lower bound is 0 only because the whole change sits in one chorale (the
  resampling leaves it out in about 37 % of draws).
- **D (the diagnostic readers) was held** for one line in a file its brief did not name (question 5).
- **E: bwv364 is placed correctly.** Each of its six failing labels has a dissonance on the beat (three suspensions,
  one accented neighbor, two accented passing tones in the bass), and the labeled root arrives an eighth later.

## What differs in the three stopped chorales (`W_diag_c.txt`, confirmed by reviewer 2)

- **bwv245.40:** one note. The alto's pickup is B♭4 the first time and G4 the second. The pickup's label is `Eb: I`
  (per reviewer 2), and both notes belong to that chord; the second time the chord simply has no fifth (checked in the score by a Cowork reader).
- **bwv279:** two bass notes are an octave lower the second time (F♯3 → F♯2, E3 → E2). Same pitch names.
- **bwv190.7:** the score repeats three passages (A A B B C C D), but the When in Rome file marks only two repeat
  signs (at m8 and m14; m10 has a plain barline). The rule therefore treats B and C as one passage and unfolds A A (BC)
  (BC) D, which is wrong. With the score's own three passages every pair is identical (0 notes differ).
- Unfolded correctly, bwv245.40 and bwv279 have 97.5 % and 97.2 % of their labels' roots sounding (reviewer 2).
  **The root test is not a safeguard for loosened rules:** bwv190.7's wrong unfolding still scores 86.7 %, above 85 %.

## Why the scratch trial shows 86.09 % when run 2 showed 83.45 % [Cowork]

Root agreement is 1 − (root-disagreement time ÷ graded time). From the committed run lists (`run2_g3/a8_after`,
`run3_wir/a8_P`) and the trial file's per-chorale graded times (baroque; the presets are identical), each step computed from unrounded figures (for scale; no intervals):

| Step | Root agreement | Change |
|---|---|---|
| Before any repair | 77.03 % | |
| Run 2: split bars, beat units and pickups placed correctly (15 chorales still on the old placement) | 83.45 % | **+6.41: correct placement** |
| Leave out the 7 you ruled out | 84.14 % | +0.69: leaving out |
| Leave out the 3 stopped chorales too | 84.98 % | +0.85: leaving out |
| Unfold the 6 repeat chorales correctly (the trial) | 86.09 % | **+1.10: correct placement** |

So of the trial's +9.05 points, **about 7.5 come from placing labels correctly and about 1.5 from leaving chorales out** (taking the steps in this
order). The leaving-out share is not a gain in the analysis: 6 of the 10 left out were graded at the wrong place in run 2 (31 to 42 % agreement) and bwv62.6 in the wrong key (13 %) [Cowork, from the same run lists], so dropping them removes mismeasurement rather than hard
music. The 3 placed correctly (bwv324 83 %, bwv48.3 92 %, bwv374 75 %) barely move the figure. For the ten, the old
placement's graded time stands in for run 2's; the difference is small. The trial is not a ruled state and is not for
ratification.

## Decisions

None of the rulings below changes our analysis, only how it is graded (and, for Q2 (d), a report sent outside the
project), so none changes the precision of the inference itself; they change how precisely we measure it. Any option that changes W's code means a new prediction
and review in run 4, which run 4 does anyway.

**Q1. bwv245.40 and bwv279: the second pass differs slightly from the first.**
- **(a) Leave both out and list them (recommended).**
  - Objective: loses 83,520 ticks (about 1.0 % of graded time) of two chorales whose labels would otherwise be placed
    correctly; they stay unmeasured.
  - Principles: the rule stays as ruled and nothing new is invented after seeing the failures (#17, #22); listed with
    the reason (#12).
  - Meta: the gate's grader.
- **(b) A general looser rule: compare pitch names rather than exact pitches** (octave-blind). bwv279 unfolds;
  bwv245.40 is left out.
  - Objective: keeps 30,240 ticks, loses 53,280. How often such a rule would accept a wrong unfolding elsewhere is
    unmeasured, and the root test cannot catch it (bwv190.7).
  - Principles: a rule shaped after seeing the failures (against #17); an instrument change that is not established
    (against #19).
  - Meta: the gate's grader.
- **(c) A general looser rule: (b), and also allow a differing note when both versions are tones of the chord the
  analysis names there.** Both unfold.
  - Objective: keeps both (83,520 ticks), but its rate of wrongly accepting a pass is unmeasured, with no independent
    check behind it.
  - Principles: as (b), more so (against #17, #19).
  - Meta: the gate's grader.
- **(d) Allow these two by name:** a committed exceptions file lists, for each, the exact notes that
  differ (bwv245.40: the alto pickup B♭4/G4; bwv279: the two bass octaves), and the tool unfolds the chorale only if
  the differences it finds are exactly those. Any other difference still stops.
  - Objective: keeps both, placed where the music is (97.5 % and 97.2 %), with no loosened rule that could accept an
    unknown case.
  - Principles: the general rule stays as ruled and each exception is a recorded fact checked against the score (#12,
    #16). But it reverses your 06:29 choice: you twice preferred no facts written by hand (Q1 (b) over reading endings,
    Q2 (b) over hand maps for three chorales), and the run 3 brief made that a rule. It is also fitted to differences
    already seen (against #17, #22), and the check only confirms the file matches the score, not that a pass with a
    different note is the same passage (against #19).
  - Meta: the gate's grader.

**Q2. bwv190.7: the analysis file is missing a repeat sign.**
- **(a) Leave it out and list it, with the missing sign recorded in OI-405.**
  - Objective: loses 60,960 ticks (about 0.73 % of graded time).
  - Principles: no new rule and no hand-read fact (#17, #19); listed (#12).
  - Meta: the gate's grader.
- **(b) Let the tool find repeats from the score itself** (consecutive identical passages).
  - Objective: keeps 60,960 ticks, but it is a second way of finding repeats that could unfold a passage the analyst
    meant to be heard once; its accuracy beyond this chorale is unmeasured.
  - Principles: two repeat rules side by side (against #6); unestablished (against #19).
  - Meta: the gate's grader.
- **(c) Record the missing boundary (m10, beat 4) as an entry in the same exceptions file as Q1 (d), verified in
  code.** The analysis file itself stays unchanged. The tool uses the boundary only if all three passage
  pairs are then identical note for note (they are: 0 notes differ), and the analysis's own labels agree (its m10
  beat 4 `I` matches the score's second pass there).
  - Objective: keeps 60,960 ticks, placed correctly; a measured error in the ground truth is corrected, not hidden.
  - Principles: the error in the ground truth is measured and corrected (#21); one recorded fact, verified in code
    (#12, #16). But it is a fact read by hand, against your 06:29 preference and the brief's rule, decided after
    the failure was seen (against #17, #22).
  - Meta: the gate's grader and its record of ground-truth corrections.
- **(d) (a), and report the missing sign to the When in Rome maintainers (recommended).** The chorale stays out
  until a corrected file is published; then the ruled rule places it with no hand-read fact. The report is a message
  outside the project, sent only with your go-ahead.
  - Objective: loses 60,960 ticks now (0.73 %); recovered only if the publishers correct the file (a corrected file
    then raises the ruled changed-file warning and is checked before use).
  - Principles: listed (#12); no new rule or hand-read fact (#17, #19). Choosing (d) is your go-ahead to send a
    short factual report; Cowork shows you the text first.
  - Meta: the gate's grader, and a message to the analysis's publishers.

**Q3. W's tie rule: a note written as two tied notes the second time counts as the same note.**
- **(a) Keep it (recommended).**
  - Objective: bwv277 unfolds and is graded at its place. A tie writes one sounding note, so nothing heard differs.
  - Principles: compares what sounds (#15): a tie writes one sounding note, whereas an octave or a different note is
    a different sound, which is why this differs from Q1 (b) and (c). Tested (#11). Like Q4, it decides bwv277 alone
    and is W's own reading, not in the brief; whether W wrote it before seeing bwv277 fail is not recorded (#17).
  - Meta: the gate's grader.
- **(b) Drop it.**
  - Objective: bwv277 is refused too and joins the leave-out list, losing its graded time.
  - Principles: the rule's literal wording ("the same pitches at the same offsets"); compares notation rather than sound
    (against #15).
  - Meta: the gate's grader.

**Q4. W's reading of a repeat sign at the end of a line.** In four files the `:||` ends a line with no beat after it.
In bwv227.1 and bwv366 the passage starts on a downbeat, so the second pass starts at the barline whichever way it is
read. In bwv277 and bwv279 the passage starts with a pickup; W takes the second pass to start at the same point of the
bar as the pickup did (one beat before the barline). **With Q1 (a), this decides bwv277 alone** (bwv279 is left out).
- **(a) Keep W's reading (recommended).**
  - Objective: bwv277 is graded at its place. The reading is confirmed there: the passes then match note for note
    (pitches and onsets; durations and rests are not compared), and the score writes the copy of the pickup exactly
    where the reading puts it (reviewer 2). Covered by one test on bwv277 (#11).
  - Principles: reads the sign as the music is written (#15). It is W's own reading, reported as a departure from the
    brief; when W chose it is not recorded (#17).
  - Meta: the gate's grader.
- **(b) Read the sign at the barline.** bwv227.1 and bwv366 are unchanged; bwv277's passes would no longer match (the
  second pass would start one beat after the score's copy of the pickup; inferred, not run), so it is left out and listed.
  - Objective: loses bwv277's graded time; no gain in accuracy.
  - Principles: the brief's literal wording; listed (#12).
  - Meta: the gate's grader.
- **(c) Refuse every sign at the end of a line.** bwv227.1, bwv277 and bwv366 are left out and listed.
  - Objective: loses three chorales' graded time, two of them with no doubt about where the repeat begins.
  - Principles: the strictest reading; listed (#12).
  - Meta: the gate's grader.

**Q5. A side report needs one more line.** Three side reports (not the gate) compare our chords with the published
analyses, and get the 12 transposed chorales wrong because they read the analyses in the published key. You ruled at
06:29 to correct them; for the chorales this needs one line in a fourth file, `compare_bach_wir.py`, which the
correction's brief did not name (reviewer 1 confirms there is no other clean route).
- **(a) Allow the line, with a test of the call (recommended).**
  - Objective: the diagnostic figures become right on the 12 transposed chorales (for example 9,596 → 9,965 of 18,356
    roots agreeing); no gate figure should move (predicted by D, proved in run 4).
  - Principles: one reading everywhere, as ruled at 06:29 (#6); the call is tested (#11).
  - Meta: diagnostic scripts.
- **(b) Work out the chorale's name from the file path inside `compare_when_in_rome.py`.**
  - Objective: the same figures, but 7 analysis files are read under more than one name, so the path is ambiguous.
  - Principles: a second way of naming chorales (against #6).
  - Meta: diagnostic scripts.
- **(c) Correct only layers 3 and 4 now, and list `compare_bach_wir` as uncorrected.**
  - Objective: that script's figures stay wrong on the 12 chorales.
  - Principles: two readings remain (against #6); listed (#12).
  - Meta: diagnostic scripts.

**Q6. The check script's cause finder.** Today it calls a chorale's low root-test share "placement" only when a
uniform shift repairs it, so it calls a misplaced repeat "analysis" (reviewer 2). Your 06:29 ruling already has every
chorale under 85 % examined before the re-baseline.
- **(a) Drop the automatic cause and list every chorale under 85 % for examination (recommended).** The cause is
  written by whoever examines it (as E did for bwv364), and no run stops on the script's guess.
  - Objective: no misclassified cause can let a misplacement through; each low chorale is looked at. The number to
    examine after the repair is unmeasured (36 chorales are under 85 % on the old placement, most of them because of
    the placement the repair fixes).
  - Principles: no unestablished instrument (#19); follows the ruled examination.
  - Meta: the check script.
- **(b) Correct the finder to recognize a shift that starts partway through** (as after a repeat), and establish it by
  requiring that the three known misplacements (bwv245.40, bwv279, bwv190.7) come out as "placement".
  - Objective: an automatic first reading, but tested only on the three cases it was corrected for, and those three
    are left out or excepted afterwards, so no live case is left to test it.
  - Principles: graded on the cases that shaped it (against #20); unestablished (against #19).
  - Meta: the check script.

## Part B: settled by earlier rulings or standing rules (done unless you object)

1. **Run 4 re-measures** with your answers: W, W with T, and T on top of W, with the five checks and the root test. You
   then ratify the new baseline from those figures, and the run after commits W and T **as separate commits** in the
   same run, with the snapshot and the re-baseline (the protocol; #14; 06:29 Part B item 1). If Q5 (a), D is committed in run 4 after proving the gate's figures unchanged. T's coverage figure is recomputed on the new placement.
2. **W's test edits** (reported, not asked, because your ruling forced them, unlike D's line in Q5): W edited two
   existing test files so that their made-up chorales have a score (your 06:29
   ruling 6, a missing score stops the gate, made them fail; their checked values did not change).
3. **Check 2 compares with run 2's committed placement, not run 1's figures:** the protocol in block (A) asks that
   every moved label be explained, not a comparison with run 1, and run 1's per-label output was never committed (only its tables are in run 1's report).
4. **The register:** OI-405 gains whatever you leave out (with bwv190.7's missing sign if left out); OI-390 stays open;
   notes record the run 3 outcome, the cause finder (with Q6) and D's held line (with Q5). For the commit run: the texts that still say "12 transposed", the stale hashes T
   makes, and `gen_fold_assignment` counting a left-out chorale as a parse failure.

## Questions

1. **bwv245.40 and bwv279:** (a) leave both out, (b) octave-blind rule, (c) chord-tone rule, or (d) allow these two by
   name with their exact differences checked? *Recommended: (a).*
2. **bwv190.7:** (a) leave out, (b) find repeats from the score, (c) record the missing boundary by hand, checked note
   for note, or (d) leave out and report the missing sign to the When in Rome maintainers? *Recommended: (d).*
3. **The tie rule:** (a) keep or (b) drop? *Recommended: (a).*
4. **A repeat sign at the end of a line:** (a) keep W's reading, (b) read it at the barline, or (c) refuse every such
   sign? *Recommended: (a).*
5. **The side report's extra line:** (a) allow it with a test, (b) name from the path, or (c) correct the other two
   only? *Recommended: (a).*
6. **The cause finder:** (a) drop it and examine every chorale under 85 %, or (b) correct it? *Recommended: (a).*
7. **Part B:** any objection? *Recommended: none.*
