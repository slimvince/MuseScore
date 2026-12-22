# The gate's protocol for the When in Rome alignment repair: what is left for you to decide

Phase 5 of 5 (the fix plan). On 2026-12-21 at 23:37 you ruled that Cowork drafts this protocol now (question 4 of
run 1's surface; recorded in `records/cowork/rulings/cowork_rulings_log.md`, not yet committed). This surface needs no
check after you read it, so all the questions are at the end. Nothing here has been built. Once ruled, the protocol is
written into the gate's rule (`docs/rules/gate_and_preset_policy.md`, block (A)) before the repair is made, as #22
asks.

**Words used below.**
- The **gate** is the hard regression stop on the 326 Bach chorales that have a When in Rome analysis. Its committed
  reference is the folder `tools/robust_stop/`. **a8** (`tools/a8_rebaseline_measure.py`) computes its figures, and
  `tools/robust_stop_diff.py` compares a new measurement with the reference. Its rule is **block (A)** of
  `docs/rules/gate_and_preset_policy.md`.
- The **grader** is a8 together with the Python modules it reads the annotations and our analyses through
  (`compare_analyses.py`, `compare_rn.py`, `dcml_parser.py`, `characterise_bir_false.py`).
- **Our analysis** is the production analysis (the joint estimator). Its output per score is a `.ours.json` file in
  `tools/corpus/` (352 scores per preset, 326 of them graded), made by the analysis program `batch_analyze`.
- A **When in Rome label** is one item of the human analysis, written as a measure and a beat ("m5 b3 V7"), in a text
  format called RomanText that the music21 software defines and reads.
- A **tick** is 1/480 of a quarter note.
- The **hard-stop duration** is the total time where our root disagrees with the annotation, in the class of chords
  the stop watches (chords whose root the notes decide). Lower is better. The gate's rule is that it must not rise.
- The **scored duration** is the time a8 grades: where both a human label and one of our regions are in force. a8
  already publishes it and the unscored rest.
- A **split measure** is one bar the score writes as two pieces (common at a chorale's phrase ends). A **pickup** is
  the short bar before the first full bar; When in Rome calls it measure 0.
- A **re-baseline** replaces the gate's committed reference with a new measurement, after you ratify it.
- **#n** is a guiding principle in `CLAUDE.md`. #22: every hard gate carries a protocol, written and ratified in
  advance, for the largest change it will face.
- **OI-nnn** is a row in the register of known problems. OI-184 is the closed 2026-07 row on the pickup misplacement;
  OI-390 is the open row that re-found it in the audit.
- **M4** is run 1's measurement of the alignment (report `records/cc/reports/cc_report_fix_plan_run1_2026_12_21.md`,
  Appendix B).

## Part A. What the repair is, and why the gate's rule cannot judge it

**How the grader places a label today.** A When in Rome label gives only a measure and a beat, so the grader must
work out its tick. It does so from our own analysis: it reads the measure and beat our `.ours.json` regions carry and
infers where each bar starts (`compare_analyses.py:563-628`, used at `:647-651`). So where a human label lands depends on the output being
graded.

**What M4 measured** [checked at the report]: three causes put labels in the wrong place.
1. **Split measures.** Our analysis numbers the first piece of a split bar as part of the bar before (beat 5 of a
   4/4 bar, for example). The cause is the project's own note-extraction script of 2026-07, whose bar lookup keeps
   only the later piece of a split bar; our analysis copies it on purpose, to match the tables that script produced
   (`jointfactadapter.cpp:226-253` says so). The grader then thinks bar N starts at its second piece, and every label
   of bar N lands late by the first piece's length: 218 of the 342 split bars, in 156 chorales, 838 labels.
2. **Beat units.** The grader counts every beat as a quarter note; When in Rome counts in the meter's own beat (a half
   note in 3/2). One chorale, bwv123.6, 23 labels.
3. **The pickup.** The measure-0 label lands two or three beats late, and the time before it is not graded. 219
   chorales, 233 labels (OI-184, OI-390).

**What correcting them does** (M4, every number from Appendix B; the intervals are 95 %, from resampling the
chorales):

| Figure | Now | All three corrected (M4) |
|---|---|---|
| Root agreement | 77.03 % | 83.22 % (+6.18, interval +5.28 to +7.17) |
| Roman-numeral agreement | 64.12 % | 69.35 % (+5.23, +4.44 to +6.05) |
| Key agreement, home | 56.14 % | 56.42 % (+0.27, +0.21 to +0.34) |
| Key agreement, local | 78.42 % | 80.45 % (+2.04, +1.68 to +2.42) |
| Hard-stop duration (ticks) | 1,817,280 | 1,329,600 (−487,680, −574,920 to −409,920) |
| Scored duration (ticks) | 8,300,640 | 8,407,680 (+107,040, all from the pickup) |

Our analysis is not changed by any of this; only where the human labels land changes. A check that rests on no
placement rule agrees: the label's root is among the notes sounding at its tick for 16,864 of the 18,418 graded labels
now, and 17,388 after the correction.

**Why the gate's rule cannot judge this.** The rule fails any rise of the hard-stop duration. That is sound when our
analysis changes and the grading stays the same. Here the grading changes, and with it the time graded:
- The three corrections together lower the duration, so today's rule would pass them, but by comparing durations
  over different amounts of graded time.
- The pickup correction alone adds 107,040 ticks of graded time and raises the duration by 12,480, although every
  agreement percentage rises. The rule would fail it.
- More generally, the rule lets our analysis's score decide whether a correction of the instrument is accepted: a
  correct correction that newly grades hard passages would fail, and amending the rule then, under a live diff, is
  what #22 forbids. Past grader corrections never raised the duration (the 2026-07 transposition correction, OI-142,
  lowered it; the 2026-07 mode-grading change left it unchanged), so the rule never had to judge one that did.

## Part B. Settled by standing principles and earlier rulings (I report them; you may object)

1. **The repair goes ahead now, in the fix plan.** Your 2026-07-20 ruling (OI-184's row) bundled the pickup repair
   with the later "reader unification" (the analysis's own fact layer becomes the single source of the note events,
   the tables are counted again, the weights fitted again, and the 2026-07 extraction scripts retired). Your ruling of
   2026-12-21, 13:19 adopted the fix plan's opening, which puts the When in Rome alignment (split measures, then
   OI-184's pickup repair) in the measurement group now, each grader change re-baselined once
   (`records/cowork/fix_plan/fix_plan_opening_2026_12_21.md`, lines 31 to 37), and your 23:37 ruling ties the gate
   summary's refresh to this repair. Neither later ruling mentions the bundle, so that the gate's part leaves it is my
   reading of them. The rest of the unification keeps its scope and its own later re-baseline, and OI-184's interim
   rule for the fitted tables (332 misaligned spans left out of their counts) stays in force until then.
2. **One placement for every When in Rome reader (#6).** 53 tool files read When in Rome files: 18 through the
   shared loader `load_wir_regions`, and 35 by calling the parser `dcml_parser.parse_rntxt_file` directly, most of
   them old diagnostic scripts (two unit tests that parse made-up text are not counted) (among them the `--wir-bach` figure, `compare_rn.py:861-866`, which so also misses the 2026-07
   correction for 12 transposed editions). The repair gives every reader the same placement, so the direct readers are
   routed through the shared loader first, in commits of their own; the figures that are recorded somewhere are
   measured before and after. None is a gate figure.
3. **The repair commit changes nothing else**, so that every change in the figures is the grader's (#14: one
   revertible commit per change). Its "before" is a fresh a8 run at the repair's parent commit, not the committed
   reference, whose key and quality split is already out of step since run 1.
4. **Inputs are fingerprinted (#16).** Before the repair, a hash of every `.ours.json` (the corpus folder is not in
   git); in the manifest, the music21 version used and a hash of every score file the grader reads.
5. **The outgoing reference is kept** before it is replaced, in `tools/robust_stop/snapshot_<date>_pre_oi390/`, as the
   four earlier re-baselines did (#16), and the new manifest is generated, not typed (#17f).
6. **Every figure carries its interval** (#24), and the scored and unscored durations are shown before and after.
7. **The re-baseline is yours to ratify** (#14), shown the before and after table; the gate's split between "key
   disagrees" and "quality disagrees" is refreshed in it (your 23:37 ruling).
8. **The analysis side of the same bar lookup is recorded as a dated note on OI-390** (the open row that already names
   this lookup). The lookup also sets the metric position our analysis reads for each event: on a split bar, the event
   on the bar's real downbeat is read as beat 5, a weak beat, and the first event of the bar's second piece is read as
   beat 1, a downbeat, although it falls mid-bar. That feeds the joint estimator's boundary term, which weighs where
   chords change (`jointdecoder.cpp:332`), on every chorale with a split bar (208 graded). The fitted tables share
   it. [checked at the code by reading; its effect on the analysis is not measured.] It belongs to the reader
   unification, not to the gate.

## Part C. The choices

### Question 1. How a label's tick is found (full form: a measurement algorithm changes)

In every option the tick is set once, in the shared loader, as a label's own tick; the grader already prefers a
label's own tick when it has one (`compare_analyses.py:647-651`), which is how the DCML lab's annotations are placed,
from a column of their own. The gate's convention that "no self-annotation ever enters a measurement" (block (A))
bears on all three: today's placement borrows our own output's bar numbers.

- **(a) music21 places the labels from the When in Rome file alone.** music21 reads the file and builds its own
  timeline from it; the tick is a label's time on it × 480.
  - *Objective (#4):* no part of our program is involved. But the timeline is built from the file alone, so an error
    carries on to every later label of the piece. In a scratch test (music21 10.5) it infers the pickup's length from
    the first measure-0 label, starts at measure 1 when there is no measure-0 line (bwv62.6 has a pickup and none),
    sizes each bar by the file's own meter (four chorales' files differ from the score: bwv261, bwv276, bwv304,
    bwv324), and expands repeats and fills skipped measures, which the shared loader skips. Those pieces would be
    misplaced from that point on.
  - *Principles:* built on the software that defines the format (#1); independent of the measured program (#19,
    #21); no second bar grid (#6).
  - *Meta level:* the measurement tool only.
- **(b) The grader finds each bar's start in the score, and places the label in its bar by music21's rules.** The
  bar starts come from the MusicXML file the analysis was made from (in the corpus folder), counted the way When in
  Rome counts bars: the pickup is bar 0, and the two pieces of a split bar are one bar. The beat within the bar, and
  the pickup's offset, follow music21's published rules. Each label is anchored to its own bar, so an error cannot
  carry on.
  - *Objective:* independent of our analysis and program, and robust where (a) drifts. Its own weak point is a bar the
    score writes irregularly (bwv4.8's three-beat bar 4), where its count may differ from the file's.
  - *Principles:* independent instrument (#19, #21). Con: a second implementation, in Python, of the bar grid our
    program computes (`jointfactadapter.cpp`, `buildGrid`), against #6. It has no retirement: retiring it would mean
    reading our program's grid, which is option (c). So it would be declared in the grader as a lasting separation of
    the instrument from the program it measures, bounded to bar starts (no beat or analysis logic), with the check in
    Question 2 run as a test so the two cannot drift apart unseen. Choosing (b) rules that separation.
  - *Meta level:* the measurement tool only.
- **(c) The analysis program publishes the bar grid it already computes, and the grader reads it.** `batch_analyze`
  writes each score's bar starts (the numbering it already uses for notes, which is right on split bars).
  - *Objective:* about the same placement as (b) on today's chorales, but the ground truth's placement depends on our
    program, so a later slip in its grid would move the ground truth unseen.
  - *Principles:* one grid (#6), and the corollary "a derived fact is published once on its producing layer's output,
    and consumers read it". Against #19, #21 and block (A)'s no-self-annotation convention. All 352 × 3 `.ours.json`
    files are made again and must be identical in every analysis field. Two commits.
  - *Meta level:* the analysis program's output and the measurement tool.

**Recommendation: (b), with (a) as its independent check** (Question 2, check 3).
- *Objective:* it is independent of what is graded and anchors every label to its own bar, so no error carries on;
  (a)'s known drifts make it the better check than the placement.
- *Principles:* #19, #21 and the no-self-annotation convention favor it over (c); its #6 cost is declared (#23) as a
  lasting separation, kept to bar starts and tested, and choosing (b) is your ruling on that reading of #6.
  Where the objective and a design rule conflict, the objective leads (the decision-surface order, step 4).
- *Meta level:* the measurement tool only.

### Question 2. How the gate judges a grader change of this kind (full form: the gate's rule changes)

**Which changes this covers.** Any change to the grader that moves where a human label lands or changes the scored
duration. A grader change that moves neither (like run 1's numeral and quality fixes) stays under the ordinary rule.
Whether a commit is of this kind is visible in its diff (it changes the grader) and in check 2 below.

**What every option requires** (any failure is a stop for you, #13):
1. *Our analysis did not change:* every `.ours.json` hash equal to the one taken before (for option (c) of
   Question 1: identical in every analysis field).
2. *Every moved label is accounted for:* for each label, its tick before and after; each moved label classed by
   cause (split bar, beat unit, pickup) from the score's bar structure, and any other move explained. The counts per
   cause are compared with M4's (838, 23 and 233 labels) and the columns with M4's "all three corrected" column. M4
   placed split bars by renumbering our regions and the grader's old method of filling unanchored bars between
   anchored ones, so small differences can be expected; each is explained, and an unexplained one is a stop.
3. *An independent check of the placement (#19):* each label's tick compared with music21's own placement (option
   (a) of Question 1). The differences expected in advance are the pieces named there (bwv62.6; bwv261, bwv276, bwv304
   and bwv324 after their meter differs; repeats and skipped measures) and bwv4.8; each found difference is explained,
   and one outside them is a stop. Where the check shows that the repaired grader misplaces a piece, the piece is
   reported to you with both placements, and you decide before the re-baseline whether it is corrected or left out
   and listed. The root-sounding count (17,388 of 18,418 predicted) is reported beside, as support, not proof. A few
   chorales go into a regression test, so a later change to the placement shows (#11).
4. *Every moved root-failing run is explained:* both of the reference's lists of root-failing runs and its mapping
   of the older case-by-case stop's cases; any other graded figure that moves is named.
5. *Snapshot, intervals, ratification:* as in Part B items 3 to 7.

**The options differ in what decides pass or fail.** All four pass the recommended repair: its duration falls by
487,680, on time graded both before and after as well, and as a rate (21.9 % to 15.8 %). They differ on a correct
correction that newly grades harder passages.

- **(a) The duration rule is not applied to such a commit; it passes by the checks above, then a re-baseline.**
  `robust_stop_diff.py` gets a declared grader-change mode: it reports the scored-duration and run differences instead
  of judging the duration. Without the mode nothing changes. After the re-baseline the duration rule resumes,
  unchanged. This amends block (A)'s hard-stop clause ("Any preset increasing ⟹ FAIL") for this kind of change only.
  - *Objective:* the strict rule keeps judging every change to the analysis; a correction of the instrument is judged
    by whether it is right, not by our analysis's score.
  - *Principles:* meets #22 with block (A)'s explained diff, snapshot and ratification, and #19's establishment. Con:
    the mode is chosen by the person running the tool. It is not detected (the scored duration also moves with
    analysis changes: the 2026-07 adoption of the joint estimator moved it to 8,300,640 from 8,293,680 on two presets
    and 8,291,520 on the third), so the
    commit's diff and check 2 are what show it was right to choose it.
  - *Meta level:* governance of the gate, and a small change to a gate tool.
- **(b) The duration rule applies, but only to time graded both before and after.**
  - *Objective:* compares like with like. A correct correction still fails if our analysis disagrees more with the
    correctly placed labels on that time.
  - *Principles:* still lets the measured analysis judge its instrument (against #19), so it can again force an
    amendment under a live diff (#22).
  - *Meta level:* the gate's rule and tool.
- **(c) The rule becomes a rate for good: the hard-stop duration divided by the scored duration.**
  - *Objective:* for analysis changes with unchanged scored duration it judges as today. For a grader change it fails
    a correct correction whose newly graded time is harder than average.
  - *Principles:* the same objection as (b) (#19, #22), and it changes the ratified rule's unit for good.
  - *Meta level:* governance of the gate, permanently.
- **(d) Today's rule and block (A)'s re-baseline discipline, unchanged, with the checks above.**
  - *Objective:* passes this repair, as it passed the 2026-07 transposition correction (OI-142), which OI-184 named as
    the model for the pickup repair.
  - *Principles:* no new rule. But a correct grader change whose duration rises would fail, and the rule would then
    have to be amended under a live diff, which #22 exists to prevent.
  - *Meta level:* none now.

**Recommendation: (a).**
- *Objective:* our analysis stays under the strict rule, and a correction of the measurement goes in on its proof,
  not on our score.
- *Principles:* it is the only option under which our analysis never decides whether its instrument is accepted
  (#19), so no future correction forces an amendment under a live diff (#22). (d) is the simplest and suffices for
  this repair, but leaves the next such change unprotected.
- *Meta level:* governance of the gate, plus a declared mode in one gate tool.

## The questions

1. **How a label's tick is found:** (a) music21 places the labels from the file alone, (b) the grader anchors each
   label to its bar's start in the score, or (c) the analysis program publishes its bar grid? *Recommended: (b), with
   (a) as its check.*
2. **The gate's rule for such a change:** (a) not applied, the checks and a re-baseline instead, with a declared mode
   in `robust_stop_diff.py`, (b) applied to time graded both before and after, (c) a rate, for good, or (d) today's
   rule with the checks? *Recommended: (a).*
3. **Part B:** any objection? *Recommended: none.*
