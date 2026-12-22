# Run 2 of the fix plan: what is left for you to decide before the When in Rome repair is committed

Phase 5 of 5 (the fix plan), run 2. Report: `records/cc/reports/cc_report_fix_plan_run2_2026_12_22.md` (commit
`270da0620f`); the repair's evidence: `records/cc/reports/run2_g3/`. Cowork checked the report at the commits and
looked at the scores and analysis files named below itself; numbers marked [review] were measured in this review,
not by the run. All the questions are at the end.

**Words used below.**
- The **repair** places each label of the human When in Rome analysis by finding its bar's start in our score (your
  ruling of 00:22).
- The **old placement** is today's: it borrows the bar numbers of our own analysis's output.
- The **gate** is the pass/fail check on the 326 Bach chorales; the chorales it scores are the **graded set**, and it
  weighs them by time, not by number of labels.
- The **root test** asks, for each label, whether the root it names is among the notes sounding at its place. In a
  correctly placed chorale it holds for about 95 % of labels (bwv10.7: 50 of 52; bwv101.7: 49 of 50). It is support,
  not proof.
- A **tick** is 1/480 of a quarter note. **#n** is a principle in `CLAUDE.md`.

## What run 2 did

Six pieces are committed and pushed. No gate figure and no golden moved, and nothing under `tools/robust_stop/`, the
fitted tables or the analysis code changed [checked at the commits].
- **R1:** the note-seam lookup exists once; the tuning you ratified at 23:37 is unchanged in every field.
- **R2:** an empty analysis now stops with an error instead of finishing silently (Butterworth, Holst).
- **R3:** a test you can re-run for the five reference writers.
- **G1a, G1b:** 35 scripts read When in Rome through the shared reader, so the 2026-07 transposition correction
  reaches them; their figures move only on the 12 transposed chorales. None is a gate figure.
- **G2:** the gate tool's declared mode for a grading change (the protocol's).

**The repair (G3) was built and measured, not committed.** Before and after, with 95 % intervals:

| Figure | Before | After | Change |
|---|---|---|---|
| Root agreement | 77.03 % | 83.45 % | +6.41 [+5.45, +7.44] |
| Roman-numeral agreement | 64.12 % | 69.60 % | +5.48 [+4.66, +6.34] |
| Key agreement, home | 56.14 % | 56.41 % | +0.27 [+0.20, +0.34] |
| Key agreement, local | 78.42 % | 80.63 % | +2.21 [+1.76, +2.66] |
| Time our root disagrees (ticks; the gate's hard stop) | 1,817,280 | 1,309,680 | −507,600 [−595,080, −427,320] |
| Time graded (ticks) | 8,300,640 | 8,402,880 | +102,240 |
| Time not graded (ticks) | 186,720 | 82,560 | −104,160 |

A few secondary counts move too (listed in the report's §8). Our analysis did not change (check 1); every moved label
is explained (check 2); every moved failing stretch is listed (check 4). **Check 3 did not hold:** 15 chorales could
not be placed by the repair, because their analysis file and our score do not count the same bars, and the patch
left them on the old placement, which the protocol does not offer. Your answers change the table; the commit run
measures it again and brings it to you to ratify (#14).

**A limit of check 3, found in this review.** music21's placement, the independent check you ruled, makes the same
mistake as the old placement on written-out repeats, and did not flag bwv226.2's transposition. The repair's bar count
and the root test caught them. Question 5 asks whether to add the root test to check 3.

## Part A. What differs in the 15 chorales, and in two more

**Eleven have a repeat that our score writes out and the analysis marks with a repeat sign:** bwv20.7, bwv110.7,
bwv112.5, bwv190.7 (two repeats), bwv227.1, bwv244.40, bwv245.40, bwv277, bwv279, bwv348, bwv366 (bwv20.7 and
bwv227.1 are graded against the analyses of bwv20.11 and bwv227.11, the same tunes). They are exactly the graded
chorales whose analysis has a repeat sign and whose score has none [review]. For example, bwv277's analysis has bars 0
to 12 with a repeat sign after bar 4; our score writes bars 1 to 4 twice and has bars 0 to 16. Under the old placement
every label after the repeat lands on the written-out repeat, one section too early, and the final chord's label is
stretched over the whole last section. The root test shows it: 58 % to 81 % per chorale (bwv348: 29 of 50; bwv277:
38 of 61; bwv227.1: 38 of 47). Together they are 389,760 ticks, 4.6 % of the graded time [review].

**Four differ in another way:**
- **bwv140.7** (Wachet auf): the analysis counts about two bars for each of ours (36 bars with a repeat sign at bar
  16, against our 17 with a repeat sign at bar 8; its own note says "unusual quarter-note-based rhythm"). Old
  placement: root test 13 of 69, badly misplaced.
- **bwv324:** our score writes bar 7 as one irregular bar of ten beats; the analysis counts that stretch as its own
  bars (it switches to 16/4 and 2/4: 18 beats against our 10). Old placement: 22 of 22, right.
- **bwv48.3:** our score writes a one-beat bar 5 in the middle, after which its barlines fall one beat later than the
  analysis's. Old placement: 35 of 37, right.
- **bwv374:** after its split bars are joined, our score still has one bar more than the analysis near the end (a
  three-beat bar 19). Old placement: 80 of 82, right.

**Two have a different key in the analysis:**
- **bwv226.2:** our score is in B-flat major, the analysis in G major, a minor third lower. Raised three semitones,
  its labels pass the root test on 111 of 112 (1 of 112 as they are). (Part B item 1.)
- **bwv62.6:** our score (two flats, ending on G) reads as G minor; the analysis is in A minor. No shift explains
  it: the best, five semitones, passes on 20 of 39, and moving it a beat and down a tone passes on 21 [review]. The
  analysis may be of another setting.

## Part B. Settled by standing rules and rulings (reported; you may object)

1. **bwv226.2 becomes the 13th transposed edition, in its own commit**, measured before and after and ratified with
   the re-baseline. It meets both criteria of the 2026-07 transposition ruling (OI-142): the same root offset, +3, on 92 % of its aligned chords (79 % on today's placement; the rule asks 70 %), the
   same on all three presets, and a key signature (two flats) that fits our reading, not the analysis's G major
   [review]. Today about 43,000 of its 46,000 ticks fail as wrong roots; after the repair, the correction makes about
   41,000 agree, about half a point of root agreement, and its home key is graded B-flat instead of G [review]. Why the 2026-07 search found only 12 is not checked; today's code and placement already flag it (79 %), so our
   analysis has most likely changed since.
   It does not go into the repair's commit (your 00:22 ruling: that commit changes nothing else).
2. **The reviewers' points on the repair's code** are fixed in the commit run: a test for the bar-count guard; every
   chorale left unplaced listed by every reader, not only by the gate; stale comments.
3. **The commit run writes its own prediction before building** (#17b; G3 did not, a departure the report records).
4. **The register:** the commit run writes the new rows the report proposes, with your answers, and the status
   changes it lists (OI-184, OI-388, OI-390, OI-400, OI-404).
5. **R2:** the analysis-failure branch the brief asked to test cannot be reached from the command line; noted on
   OI-388.

## Part C. The choices

Questions 1, 2, 5 and 6 do not change the analysis's precision: they change how precisely the gate measures it.
Question 3 touches only diagnostic scripts, and Question 4 changes no precision until group 3.

### Question 1. The eleven chorales with a written-out repeat (full form: the measurement changes)

In (a) and (b) the reader unfolds the repeat signs when it loads the analysis (the files are not changed), so the
repeated bars carry their labels twice, as our score writes them twice. The check that it is right: the root test,
and that the score's two written passages are the same music bar by bar (music21's own unfolding cannot be the check:
it repeats the one-beat pickup bar and puts the second pass a beat late [review]).

- **(a) Unfold all eleven.** bwv244.40 and bwv348 have a first and second ending written only in the analysis's
  notes, which its reader ignores, so their endings are read by hand and recorded.
  - *Objective (#4):* every label lands where the music is. Simulated on 8 of the 11: the labels after the repeat pass
    the root test 46 % → 95 % [review; the gate's figures not run]. Graded time barely changes (it is already the
    whole chorale), but it is graded against the right chords.
  - *Principles:* one placement for every chorale (#6); independent of our output (#19); extends the 00:22 rule
    "count bars as When in Rome counts them" to unfolding, which is yours to rule; two hand-read endings to keep
    (#11).
  - *Meta level:* the measurement tool only.
- **(b) Unfold the nine without written-out endings; leave bwv244.40 and bwv348 out, listed.**
  - *Objective:* the same correction on nine; two chorales (about 0.7 % of graded time) stop counting.
  - *Principles:* as (a), with no hand-read facts; the two left out stay listed (#12, no information lost).
  - *Meta level:* the measurement tool only.
- **(c) Leave all eleven out, listed.**
  - *Objective:* no misplaced label is graded, but 4.6 % of the graded time leaves the gate, and the intervals widen
    slightly.
  - *Principles:* within the protocol as ruled; the information is kept in the list (#12), but the gate loses real
    evidence (#4).
  - *Meta level:* the measurement tool only.
- **(d) Keep them on the old placement.**
  - *Objective:* known to be wrong: root test 58–81 %, labels one section off.
  - *Principles:* not among the protocol's choices; borrows our own output's bar numbers (against #19 and block (A)'s
    rule that no self-annotation enters a measurement).
  - *Meta level:* the measurement tool only.

**Recommendation: (b).** It corrects nine chorales by a rule that can be checked, without facts written by hand;
(a) adds two more (0.7 % of graded time) at the cost of hand-read
endings.

### Question 2. bwv140.7, bwv324, bwv48.3, bwv374 and bwv62.6 (full form)

- **(a) A hand map for bwv324, bwv48.3 and bwv374 (which analysis bar and beat is which place in our score), checked
  by the root test; bwv140.7 and bwv62.6 left out and listed.**
  - *Objective:* the three (78,000 ticks, 0.9 % of graded time) stay graded where the root test says they belong; the two misplaced ones (about 46,000 ticks, 0.55 %) stop distorting the
    gate.
  - *Principles:* bwv48.3 needs a beat-level map, beyond the bar-start rule you ruled; the maps rest only on the root
    test (music21 is itself wrong on bwv48.3), so independence (#19) is weak; hand-made facts to keep (#11).
  - *Meta level:* the measurement tool only.
- **(b) Leave all five out, listed, each as an open item to place later.**
  - *Objective:* about 1.5 % of graded time leaves the gate, 0.9 % of it placed correctly
    today; no error is graded.
  - *Principles:* within the protocol and the ruled bar-start method; nothing hand-made (#6, #19); kept in the list
    (#12).
  - *Meta level:* the measurement tool only.
- **(c) Keep bwv324, bwv48.3 and bwv374 on the old placement; leave out the other two.**
  - *Objective:* the same placements as (a) today.
  - *Principles:* a second placement method that borrows our own output's bar numbers, for good (against #6, #19);
    not among the protocol's choices.
  - *Meta level:* the measurement tool only.
- **(d) Try a general rule first: count the analysis's bars by elapsed time in its own meters instead of matching our
  barlines; place whichever of the five it fits (by the root test), leave the rest out.**
  - *Objective:* would place bwv48.3 (its analysis bars fall exactly four beats apart, 41 beats as in our score) but not bwv324,
    whose analysis counts 18 beats where our score writes 10 [review]; untested on the others.
  - *Principles:* one general rule rather than hand facts (#6), but a second way of counting bars beside the ruled
    one, and unmeasured.
  - *Meta level:* the measurement tool only.

**Recommendation: (b).** It costs 0.9 % of graded time that is right today and keeps the gate on one ruled,
independent method; (d) can be tried later on the open items.

### Question 3. Three diagnostic scripts left partly uncorrected (short form)

G1a left one call in `cc_layer3_keymode_baseline.py` on the uncorrected reader, to keep it agreeing with the
script's second reader (music21), which the correction does not reach. So that script grades the 12 transposed
chorales two ways. Your 00:22 ruling routed all 35 such scripts through the shared reader; this call is inside one of
them. Diagnostic only: no gate figure, no effect on the analysis. One more routed script, `cc_layer4_chord_baseline.py`, takes its graded roots from a music21 reader, so it too stays
uncorrected on the 12, and `compare_when_in_rome.py` reads When in Rome only through music21. The 00:22 ruling
covered the one call; it did not reach the three music21 readers.

- **(a) Route the call as ruled, and correct all three music21 readers through one helper in the shared reader.**
  *Objective:* the three scripts' figures become right on the 12. *Principles:* follows 00:22 for the one call;
  correcting the music21 readers goes beyond 00:22, so it is yours to rule (#6, one reading); the helper must sit in
  the shared reader, not in the scripts, or it breaks OI-142's rule against special cases in a consumer.
  *Meta level:* a diagnostic script and the shared reader.
- **(b) Leave the one call as an exception to 00:22, and the music21 readers as they are, listed.** *Objective:*
  the three scripts stay wrong on the 12. *Principles:* an
  exception to your ruling, and two readings in one script (against #6). *Meta level:* a diagnostic script.

**Recommendation: (a).**

### Question 4. Whether the programs that rebuild the fitted tables take the new places now (full form)

In plain words: the programs that rebuild the fitted tables and weights would, from now on, put the labels in the
new places, so a rebuild before group 3 would give different tables. Your 00:33 ruling keeps the committed tables until
group 3, and OI-184's ruling of 2026-07-20 calls them the record of how they were fitted until then. Nothing rebuilds
them before group 3, so in every option the analysis's precision is unchanged until then. Whether the tables rebuild
exactly from today's code is not known (not checked).

- **(a) The programs keep the old placement code until group 3, by a setting group 3 removes.**
  - *Objective:* none now. A rebuild before group 3 would come back as committed only if the tables rebuild exactly
    today (unknown).
  - *Principles:* a temporary second placement in the code against #6, lawful under #23 if
    declared with group 3 as its end; it sits inside the gate's own grader.
  - *Meta level:* the fitting programs and the grader, temporarily.
- **(b) The programs take the new places now.**
  - *Objective:* none now. A rebuild before group 3 would differ from the committed tables, and OI-184's list of left-out
    misaligned spans would shrink if rebuilt.
  - *Principles:* one placement everywhere (#6); the committed tables keep their stamp of the commit they came from,
    as the ruling of 2026-07-20 says, but cannot be rebuilt from today's code until group 3 (#16), to be declared
    under #23; the θ fitting program (`theta_fit.py`) has been in the same state since G1b: its recorded θ no
    longer re-derives.
  - *Meta level:* the fitting programs.
- **(c) Until group 3 the programs read the old places from a frozen data file**, which group 3 deletes.
  - *Objective:* none now; as (a) on rebuilding, and as unknown.
  - *Principles:* no old placement logic in the code, but still a second source of places that the programs switch to
    (#6), plus a file to keep.
  - *Meta level:* the fitting programs' input.

**Recommendation: (b), declared under #23.** No option changes precision before group 3, and whether the tables
rebuild exactly today is unknown, so (a)'s gain is uncertain; (b) adds no code, and the committed tables stay the
ruled record until they are counted again.

### Question 5. Add the root test to check 3 (short form: the ruled check changes)

- **(a) Yes: check 3 also runs the root test on every chorale, and any chorale below 85 % is examined before the re-baseline** (the threshold is set from this run's figures,
  in the gap between 84 % and 87.5 %, not an established cut-off). *Objective:* catches whole-chorale mismatches that music21 misses. On this run's placement it flags
  all 14 misplaced or mis-keyed chorales, and one more not yet examined, bwv364 (32 of 38, 84 %); the next lowest are
  at 87.5–89.7 % [review]. It does not flag bwv324, bwv48.3 or bwv374, which the bar count found and which are right.
  *Principles:* strengthens the independent check (#19, #21); an addition to a ruled protocol, so yours (#22).
  *Meta level:* the gate's checks.
- **(b) No: check 3 stays as ruled.** *Objective:* a mismatch of this kind can pass check 3 unseen. *Principles:* no
  change to the protocol. *Meta level:* none.

**Recommendation: (a)**, with bwv364 examined in the commit run.

### Question 6. When a score is missing or has changed (short form: what the gate does)

The scores are not stored in git. Today, if the score folder is missing, the repair's reader falls back to the old
placement for every chorale; and the gate tool records one combined fingerprint of all the scores but does not compare it. For the analysis files,
the gate already compares a fingerprint and only warns when it differs.

- **(a) Refuse: the gate stops with an error if a graded chorale's score is missing or its fingerprint differs from
  the reference's.** *Objective:* the gate never grades the old way, or against a different score, unseen.
  *Principles:* follows from ruling out the old placement (Questions 1 and 2) and #16 (provenance); stricter than
  the analysis files; needs a fingerprint per chorale to say which one changed; a new failing condition in a gate,
  so yours (#22). *Meta level:* the gate's tool.
- **(b) Refuse on a missing score; on a changed fingerprint, warn, as the gate already does for the analysis files.**
  *Objective:* never grades the old way; a changed score is shown but not stopped. *Principles:* the same rule as the
  analysis files (#6), and #16. *Meta level:* the gate's tool.
- **(c) Warn and go on.** *Objective:* a missing folder would grade all 326 chorales the old way with only a warning.
  *Principles:* the unruled fallback the reviewer flagged. *Meta level:* the gate's tool.

**Recommendation: (b).** A missing score must stop the gate, or it silently grades the old way; a changed score is
shown the same way a changed analysis file already is.

## The questions

1. **The eleven chorales with a written-out repeat:** (a) unfold all eleven, two endings read by hand, (b) unfold
   nine and leave bwv244.40 and bwv348 out, (c) leave all eleven out, or (d) keep the old placement?
   *Recommended: (b).*
2. **bwv140.7, bwv324, bwv48.3, bwv374 and bwv62.6:** (a) hand maps for three and two left out, (b) all five left out
   and listed, (c) three on the old placement and two left out, or (d) try a general rule first?
   *Recommended: (b).*
3. **The three partly uncorrected diagnostic scripts:** (a) route the call as ruled and correct the three music21
   readers in the shared reader, or (b) leave them, listed? *Recommended: (a).*
4. **The table-rebuilding programs until group 3:** (a) keep the old placement code, (b) take the new places now, or (c) read the old places from a frozen file?
   *Recommended: (b), declared under #23.*
5. **The root test in check 3:** (a) yes, (b) no? *Recommended: (a).*
6. **A missing or changed score:** (a) the gate refuses on both, (b) it refuses on a missing score and warns on a
   changed one, or (c) it warns and goes on? *Recommended: (b).*
7. **Part B:** any objection? *Recommended: none.*
