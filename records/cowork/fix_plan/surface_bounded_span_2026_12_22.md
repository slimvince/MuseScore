# Clicking a note analyzes the whole score: a bounded span, and background analysis (a decision for you)

Phase 5 of 5, the fix plan. Written 2026-12-22 by Cowork after your messages of 17:59 and 18:06 (project chat).
Nothing here is built. Run 7, now running, is not changed by it unless you choose so in Q5.

## Your three questions, answered from the code and the records

1. **Yes, a click still analyzes the whole score.** The part of the program that produces the analysis for MuseScore
   cannot be told a span (OI-212), so every place that asks it (the status bar when you click a note, the chord-symbol
   and Roman-numeral annotation, the chord track, Tune as, the context menu) analyzes the whole piece and then looks up
   the music asked about. Since run 1, the status bar, the context menu and Tune as on a note reuse one stored analysis per score edit; the chord-symbol and Roman-numeral annotation, the chord track and Tune as on a selected passage do not (that last one reads one analysis per call since run 1). The first click after every edit still waits for a whole analysis: in run 1, 5.2 s on a 23-bar chorale, 8.3 s on a mazurka, 21.7 s on a Bach prelude, 27.0 s on a 100-bar Mozart movement.
2. **No stale inference from your edits.** That stored analysis is thrown away on every committed edit, undo and redo; it is not used while an edit is still open; a failed analysis is never stored (run 1, six tests). It only stops the program redoing identical work on an unchanged score. One recorded exception: changes MuseScore makes outside any undoable step (during loading, when a new score is set up) do not throw it away; it is renewed at your next edit.
3. **No, background analysis was never approved.** OI-387 lists it as a remedy needing its own ratified commit. The
   words "the performance group's later remedies" in the 17:28 record are being corrected (Part B). Run 7 builds,
   tests and times a trial of it, then takes it out again and never commits it (Q5).

## What was decided before, what the code does, what is measured

- **The ruled design is bounded.** On 2026-07-02 you ratified the bounded-context contract (D-030, D-031;
  `cowork_bounded_context_design.md` §2 and §3): the cost follows the music you are working on, not the whole score;
  after an edit only the changed passage plus a margin is analyzed again; and the span can grow. The analysis reads
  more music only as evidence, and stops growing when its reading of your selection stops changing (the contract's
  item 6); the amount is discovered, never chosen (item 5). Where the score's start or end cuts it short, the result
  says so (item 10). A whole-score analysis is the special case where the selection is the whole score, which is what
  the batch tool and the gate do.
- **The code went whole-score without a ruling.** The July instructions that connected the analysis to MuseScore
  asked for a whole-score analysis (a Cowork error, recorded in OI-206). OI-210 and OI-212 record the contradiction.
- **Chorales:** with a window of 4 bars centered on the queried bar, the analysis gave the same key and chord as the
  whole piece at 98.2 % of the 1,485 downbeats tested in 109 chorales; 8 bars, 99.9 %; 16 bars (about 92 % of an
  average chorale), 100 %. The chord root agreed with the human analysis equally often at every window from 8 bars
  (81.8 % of those downbeats, on that study's older alignment, not the gate's current 86.59 %). Off-beat notes were
  not tested; this was the Python version of the analysis with fixed windows, not the growing rule; no uncertainty
  was computed (`tools/joint_estimator/window_study.json`).
- **Beyond chorales:** not measured for this analysis. A June study of the older analyzer compared its growing
  window with a coarse whole-score path; its difference came from that coarseness, which this analysis does not
  have, so it says nothing here.
- **Large orchestral scores (OI-215):** one passage where too few pitch classes start together sinks a whole-score
  analysis, which then returns nothing. Observed on 2 of the 23 large test scores and certain, by a proven condition,
  on 11 more that were never run. A bounded span escapes this only at clicks whose span does not reach such a
  passage; cutting a window can also create such a passage at its edge; and the contract does not say what the
  growing rule does if one step comes back empty. How many clicks would get an answer, and how accurate those answers
  are (the analysis was fitted on chorales), is not measured.
- **Cost:** about 1 to 2 s at 4 to 8 bars on chorale windows (23 to 48 notes and chords on average) in the Python
  version. Not measured in C++ (on one whole chorale the C++ version was about 1.65 times slower than the Python one, OI-216), nor on orchestral textures, nor for the growing rule, which pays for every step it takes.

## Q1. How much of the score should a click analyze? (OI-210, OI-212)

Meta for every option: the producer of MuseScore's analysis and the places that call it, plus D-030's status. The
batch tool and the gate stay whole-score under every option, so no gate figure moves.

- **(a) Keep D-030: grow the span until the reading of the selection stops changing (recommended).**
  - *Objective (precision):* on chorales, if the rule's steps reach 4 bars and then 8, the evidence bounds the difference from the whole score to the 1 of 1,485 downbeats where 8 bars differed. Under the contract the span starts at the selection itself; steps starting from the note are unmeasured, and smaller steps make an early false stop more likely. The growing rule's own stop is not measured, and the one time a cheaper stop was measured (August, D-622)
    it stopped too early. On orchestral scores it can give readings where the whole score gives none; how often and
    how accurately is not measured. Elsewhere unmeasured.
    - *Principles:* brings the code back in line with its ratified specification (#10); the fix OI-212 names, a span given to the producer rather
    than a change in how it infers, keeps to the layers (#7) and is not precision tuning, so #8 does not hold it
    back; one producer serves whole and bounded alike (#6).
  - *Meta:* the producer, its callers, and the stored analysis (which is then kept per span as well as per edit).
- **(b) Revise D-030: whole-score stays the interactive form, made faster by the stored analysis and run 7's speed
  work.**
  - *Objective (precision):* on chorales the same. On most large orchestral scores no answer at all (OI-215), unless
    the analysis itself is changed for that case (OI-215, OI-227). Elsewhere unmeasured.
  - *Principles:* the simplest code, but leaves the large-score requirement (OI-209) unmet on most symphonies, against
    maximum precision (#4), and overturns a ratified decision without new evidence (#14).
  - *Meta:* the architecture's contract and D-030/D-031; no producer change.
- **(c) A fixed window, for example 8 bars centered on the note.**
  - *Objective (precision):* on chorales 99.9 % of downbeats as the whole piece. Elsewhere a fixed size can stop
    before the reading has settled; unmeasured.
  - *Principles:* cheaper and predictable, but a chosen amount, which the contract's item 5 forbids (D-030); it would
    need that item revised (#14).
  - *Meta:* as (a), plus a revision of D-030's item 5.
- **(d) Whole score for the first reading, then only the changed passage plus a margin after each edit.**
  - *Objective (precision):* on chorales the same; the empty answers on large scores stay (OI-215).
  - *Principles:* meets the contract's second requirement but not its first (#14); the first click on a large score
    still waits for a whole analysis.
  - *Meta:* the stored analysis and the producer.

## Q2. When?

Meta for both options: the fix plan's order (group 3 is the layer-by-layer work on the analysis code).

- **(a) Measure first, in run 8, then build (recommended).** Before measuring, a written list of the premises and a
  prediction for each (#17), one specified growing rule (the step size, which the contract leaves to the analysis; the start is the selection; the stop test; what an empty step does), and
  the instruments established (#19): a test harness that hands the C++ analysis a slice of the score, since the
  producer cannot take a span yet, and a grader of this analysis against the DCML human analyses (Mozart and
  Beethoven sonatas, Chopin mazurkas, Bach suites and others), built if missing, with the corpora's versions recorded
  (#9, #16, #21). Run 8 then measures, read-only: accuracy against the human analyses on the gate's 316 chorales and
  on the DCML pieces; agreement with the whole-score reading where that finishes; the number of clicks that get an
  answer on the 23 large scores (no human analyses there, so not accuracy); and the cost. The numbers come back to
  you; then the build.
  - *Objective (precision):* measures what is unmeasured above, beyond chorales included, before anything changes;
    nothing changes until then.
  - *Principles:* investigate where facts are scarce (#5); the Premise Gate (#17) and established instruments (#19)
    before building.
- **(b) In group 3, with the layer-by-layer work.**
  - *Objective (precision):* the same end state later; until then every click and Tune as keeps the whole-score
    analysis and its empty answers on large scores.
  - *Principles:* nothing in #8 asks for the wait (this is conformance, not precision tuning); code and specification stay apart longest (#10).

Building directly in run 8 is not offered: it would skip the Premise Gate (#17).

## Q3. Should analysis ever run in the background, and in which form?

Your point is kept: **a score changing during the analysis and a score changing after it are two different
problems.** For the status bar and the note menu, the second already has an answer: the stored analysis is thrown away at every edit, and the next request analyzes again (under a bounded span, only the changed passage plus a margin). What has been written into the score (chord symbols, Roman numerals, tunings) stays as written after later edits; that question is not decided here. Q3 is about running the analysis while
you keep working; Q4 is about changes during it.

Meta for every option: MuseScore's threading and the producer's callers.

- **(a) None for now; decide after the bounded span is measured in C++ (recommended).**
  - *Objective (precision):* none on the analysis; no risk to what is shown.
  - *Principles:* nothing built that is not shown to be needed (#5, #18: "a bounded click is still too slow" is a
    premise not yet checked).
- **(b) In the background when a reading is asked for** (a click, a menu): MuseScore stays responsive and the reading
  appears when ready.
    - *Objective (precision):* none intended; what is shown is only as safe as Q4's method.
  - *Principles:* needs its own ratified commit (#14).
- **(c) Always in the background:** after every change the analysis is redone at once, so readings are ready before
  you ask. It needs two things: detecting every change that can affect the analysis (a bounded span narrows what
  counts), and a way to force an analysis regardless.
  - *Objective (precision):* none intended; a missed change would show a reading for music that is no longer there,
    so every way a change could be missed must be listed and shown not to happen (#17, #18). Unmeasured.
  - *Principles:* the largest structural change of the three (#14); the cost of analyzing after every edit on a
    large score is unmeasured (#5).

## Q4. If background analysis is ever allowed: how is it kept safe from changes during the analysis?

Meta for every option: the producer and MuseScore's threading.

- **(a) Analyze a fixed copy (recommended).** At the start, on MuseScore's main thread, copy the notes the analysis
  needs; analyze the copy in the background; show the result only if the score is unchanged since the copy, else
  discard it and start again.
  - *Objective (precision):* the analysis never sees a half-edited score, so it cannot mix old and new notes.
    - *Principles:* the background never touches the live score, a claim that must still be shown at the code (#17, #18). **Unverified:** how much of the reading of the
    score can be moved onto the main thread for the copy, and what the copy costs on a large score.
- **(b) Read the live score in the background and discard the result if it changed.**
  - *Objective (precision):* a changed score's result is not shown, but while it runs the analysis can read a bar
    being edited, so it can crash or read a mix before the discard.
    - *Principles:* discarding does not prevent the unsafe read; the claim that nothing reads a half-edited bar must be shown (#17, #18). Run 7's trial is closer to this, with a guard that nothing reads during an open edit. It must show at the code that no other thread touches the score while it analyzes, or stop; tests (a forced timing of the edit, 200 shuffled repeats) come on top. Such faults can appear once in hundreds of edits.
- **(c) Block edits while the analysis runs.**
  - *Objective (precision):* safe for the analysis.
  - *Principles:* safe but brings back the freeze for edits, which defeats the purpose.

## Q5. Run 7's background trial, already under way

Meta for both options: run 7's scope.

- **(a) Let it finish as evidence; run 7 does not commit it, and it is held for your ruling (recommended).**
  - *Objective (precision):* none on the analysis; its timings and tests inform Q3 and Q4.
  - *Principles:* evidence before deciding (#5); no behavior change without your ruling (#14).
- **(b) Stop it now:** you tell Claude Code to skip the background trial.
  - *Objective (precision):* none.
  - *Principles:* nothing built that you have not approved, even as a trial (#14); Q3 and Q4 are then decided without
    its timings.

## Part B: settled by rulings or standing rules, done unless you object

1. The rulings log gets a dated correction: the 17:28 entry's "the performance group's later remedies" did not
   approve background analysis, which needs its own ruling (Q3). It lands with run 8: writing on your computer during
   run 7 would upset that run's checks.
2. Run 7's other speed work rests on that 17:28 item, which still covers it: skipping analyses nobody sees, computing
   each note's inputs once per analysis, and scoring in parallel. Each must leave every analysis output exactly
   unchanged and lands as its own revertible commit (#14). They help under any span, most in the batch tool and the
   gate, which stay whole-score.
3. OI-210 and OI-212 get notes recording your answers; OI-215 and its sibling OI-227 stay open as questions about the analysis itself.
4. The register entry D-011 ("the producer analyzes the whole score once and does not cache") gets a note that run 1's stored analysis, ruled 2026-12-21, and your answer to Q1 supersede it where they apply.

## Questions

1. How much a click analyzes: (a) grow the span until the reading settles (D-030), (b) whole score, (c) a fixed
   window, or (d) whole score first, then only changed passages? *Recommended: (a).*
2. When: (a) measure first in run 8, then build, or (b) in group 3? *Recommended: (a).*
3. Background analysis: (a) none for now, decided after the bounded span is measured, (b) in the background when a
   reading is asked for, or (c) always in the background, with change detection and a way to force it?
   *Recommended: (a).*
4. If background analysis is ever allowed: (a) analyze a fixed copy, (b) read the live score and discard if changed,
   or (c) block edits while it runs? *Recommended: (a).*
5. Run 7's background trial: (a) let it finish as evidence, held for your ruling, or (b) stop it now?
   *Recommended: (a).*
6. Any objection to Part B? *Recommended: none.*
