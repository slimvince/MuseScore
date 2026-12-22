# Run 1 of the fix plan: what is left for you to decide (phase 5 of 5)

Run 1 (commits `19065b83ea` to `5a3209a31a`) made 8 fixes and 2 measurements. Its report is
`records/cc/reports/cc_report_fix_plan_run1_2026_12_21.md`. This surface needs no check after you read it, so all
the questions are at the end. "Run 2" is the next Claude Code paste. It is not written yet.

**Words used below.**
- The **joint arm** is our production analysis (the joint estimator).
- The **gate** is the hard regression stop on the 326 Bach chorales, graded against the When in Rome analyses. Its
  pinned figures are in `tools/robust_stop/`, and **a8** is the tool that computes them.
- A **tick** is 1/480 of a quarter note.
- The **hard-stop duration** is the total time where our root disagrees with the annotation, in the class of chords
  the stop watches. Lower is better.
- A **tie chain** is a run of notes joined by ties.
- An **open item** (OI-nnn) is a row in our register of known problems.

## Part A. The figures, before and after (for information)

- **The gate figures did not move.** Root 77.03 %, Roman numeral 64.12 %, key 56.14 % (home) and 78.42 % (local),
  hard-stop duration 1,817,280 ticks. The hard stop passes with no run added or removed.
- **Inside a8, 18,720 ticks (about 39 quarter notes) moved** from the "key disagrees" bucket to the "quality
  disagrees" bucket. The cause is fix M3, which reads chords with a slash in their figure (V6/5, vii/o7) correctly
  now, so some disagreements are filed under quality instead of key. No agreement was lost. Major-seventh inversions
  such as IVmaj6/5 (119 labels) still read wrong; that is a known open defect, OI-186.
- **The figures graded against the DCML lab's annotations moved.** These are nine corpora (Corelli, Mozart, Chopin,
  Dvořák, Schumann, Tchaikovsky, Grieg, Beethoven, Bach suites), each graded three ways of lining labels up in time
  (*time-overlap*, *beat-snap*, *anchored*).
  - **Root agreement**, weighted over the nine: +0.70 points (time-overlap), +0.33 (beat-snap), +0.06 (anchored).
    Per corpus, from −0.87 (Bach suites, anchored) to +0.94 (Corelli, time-overlap). The rise comes from fix M1: in
    minor keys, DCML's `#viio` (the leading-tone chord) used to be rooted on the tonic. The anchored figure falls in
    five of the nine corpora, and the report does not explain those falls.
  - **Roman-numeral agreement**, weighted: −3.36 (time-overlap), −3.79 (beat-snap), −3.87 (anchored). Per corpus,
    from −1.82 to −4.32. On the Bach-chorale rows of the same summaries the fall is −2.25 to −2.58. The cause is
    fix M2.
- **What the Roman-numeral drop means.** The analysis did not get worse. The grader read IV, iv and It6 as I, so a
  chord we called IV "agreed" with an annotator's I. These summary figures were too high by the amounts above, and
  the new ones are the honest ones. They are written only to uncommitted report files, so there is nothing to
  re-baseline. A figure from these summaries quoted before today should be read that much lower. The other
  Roman-numeral comparisons did not fall: the cross-corpus figure rose 0.24 points and the DLC baseline 0.27.
- **Speed.**
  - Region tuning on Brandenburg 4 III: about 18.6 hours before, 104 seconds now (fix P1).
  - A repeated note click or context menu on an unchanged score: 5 to 27 seconds before, about 0.14 ms now (fix P2).
  - The first click after each edit still costs one full analysis. "Tune as" gets no gain, because it always
    analyzes afresh.

## Part B. Three findings to see before anything is built on them

1. **Split measures hide about 6 root points (M4).** Some measures are written in two parts in the score. In 218
   of the 342 such measures on the gate's chorales, the joint arm places the whole measure's annotations late, by
   the length of its first part. Correcting only that would give root agreement 83.10 % instead of 77.03 % (+6.07
   points, 95 % interval +5.16 to +7.08), and 27 % less hard-stop duration. So the gate figures understate the
   joint arm.
2. **When in Rome files converted from DCML are misrooted.** There are 396 such files, none of them chorales. They
   keep DCML's spelling, but our RomanText reader roots them by music21's rule, so their minor-key `#vii` and `#vi`
   are a semitone off. The gate is unaffected. Whether another graded figure reads those files is not established.
3. **Scores with transposing instruments now analyze differently (fix P3, concert pitch).** The Dvořák cello concerto
   II moved from C major to G major, which is its key. This was attributed to P3 by elimination; no run isolated it.
   Any measurement on scores with transposing staves moves. Whether any committed figure includes such scores is
   not established.

## Part C. Settled by standing rules (I report them; you may object)

1. **M5's stamp (OI-391).** Five options of the analysis program write reference files.
   - **Done in run 1:** they now refuse to overwrite a reference file unless told to.
   - **Still open:** they record the repository's commit at the time they run, not the commit the program was built
     from. #16 (every measurement is stamped to its instrument's commit) asks for the build's commit. A simple build
     setting goes stale until the build is reconfigured, which is why run 1 did not add one, and the method is still
     to be found. OI-391's stamp half stays open until it is.
   - **Run 2** turns run 1's one-off proof script into a re-runnable test (#11: regression tests in sync with code).
2. **The new open items.** The report proposes 7 new rows and status notes on 11 rows. Among the new rows are the
   framework's shutdown defect (question 2), the duplicated lookup (question 1) and the converted files (Part B
   item 2). They are written in run 2, with your rulings. The register is where found problems are kept (#3, #13).

## Part D. The choices

### Question 1. P1's tuning change (full form, because tuning behavior changes)

**What changed.** Region tuning used to analyze the whole score once for each tie chain, up to 43 times per call on
the test scores. Now it analyzes once per call. There were 22 test runs: 11 scores, each with "split and slur
sustained notes" off and on. On 21 of them every note is identical. The one that differs is the bwv806 prelude
(English Suite 1, 12/8), with split-and-slur on, in bars 5 and 6. I counted those bars from the score file; they
were not checked by ear.

- Two notes' tuning moves by 2 cents: an A4 from 0.000 to +2.000 ¢, and a C♯3 from −13.700 to −11.700 ¢.
- The ties change. An A4 tie that the old code kept is now cut. A held C♯3 that the old code had as three separate
  notes is now two notes tied together.

What was measured: the production setting on those 11 scores. The "free drift" tuning mode and the legacy setting
are unchanged by reading the code, not by a run.

**Why it differs.** While tuning runs, it edits the score: it splits held notes and turns ties into slurs. The old
code analyzed each later tie chain from this half-edited score. The new code uses the single analysis made before
any edit, which the rest of the tuning call already used. Which result is musically better is a reading, not
established. You can judge it by looking at bars 5 and 6.

To reuse that analysis, P1 copied a small lookup that exists elsewhere, so the same code is now in two places.
Making the original reusable would remove the copy.

- **(a) Ratify the new behavior, and remove the duplicated lookup in run 2.**
  - *Objective (#4, maximum-precision inference):* neither result is established as more accurate (a reading).
  - *Principles:* the whole call reads one analysis, so the tuning is consistent within a call. The duplicated
    lookup is against #6 (no duplicated code) until run 2 removes it. The change is one revertible commit (#14).
    Tuning is usable on large scores again.
  - *Meta level:* acts on tuning, a consumer of the analysis, not on the inference.
- **(b) Revert the commit (`3077235ff7`).**
  - *Objective:* neither result is established as more accurate (a reading).
  - *Principles:* removes the duplicated lookup (#6). Brings back about 18.6 hours on Brandenburg 4 III. Later
    chains are again analyzed on the tuning's half-finished edits.
  - *Meta level:* acts on tuning.
- **(c) Keep one analysis, but analyze again after each split or slur edit.**
  - I expect this to give the old results exactly, because the analysis is deterministic. The same comparison
    would check that.
  - Its cost is one extra analysis per such edit. How many edits a call makes is not measured, so its speed is
    not known.
  - *Objective:* as (b).
  - *Principles:* keeps the old outputs. Keeps the duplicated lookup until run 2 (#6).
  - *Meta level:* acts on tuning.

**Recommendation: (a).**
- *Objective:* no result is better established. That the analysis should see the score before the tuning's own
  edits is a reading, and bars 5 and 6 let you check it.
- *Principles:* one analysis per call keeps the call consistent, the duplicate goes in run 2 (#6), and the change
  stays one revertible commit (#14). It also keeps the speed, which (b) gives up and (c) leaves unmeasured.
- *Meta level:* it touches only tuning, not the inference.

### Question 2. P4, the crash at the end of three large scores (full form, because a production path's exit changes)

**What happened.** On Butterworth, Holst "Mercury" and Dvořák cello concerto II, the joint analysis wrote its output
and then crashed while the program shut down (OI-388).
- **The cause,** found with a debugger: during shutdown the framework calls a stored function whose memory is already
  freed (a stale callback). Why only some scores trigger it is not established.
- **P4's change:** this path now skips the shutdown, as the program's main path already does. A code comment in
  `batch_analyze.cpp` allows that for the main path, because it writes and closes its output by hand, and the joint
  path does too.
- **What remains:** Butterworth and Holst still produce empty analyses (a known defect, OI-215). Before P4 those runs
  ended with a crash code. Now they end with exit 0 and no message. The corpus driver `run_bach_preset.py` counts a
  run as successful when its exit code is 0 (checked at its code). Whether any committed figure includes these two
  scores is not established.

- **(a) Keep P4, row the framework defect, and in run 2 make an empty or incomplete analysis exit with an error and a
  message.** This is the audit's finding H-7.5-38, moved forward from later in the plan.
  - *Objective:* outputs are byte-identical to before, so no inference changes. An empty analysis is reported
    again instead of counting as a result.
  - *Principles:* it builds around a defect whose cause is not fully established, which #3 and #13 ask to stop on.
    The row keeps it visible. It ends the silent pass before it can mislead a measurement. Two revertible commits
    (#14).
  - *Meta level:* acts on the batch tool's exit, then on how it reports failure.
- **(b) Keep P4 and row the defect, but leave the empty-analysis exit for its later turn in the plan.**
  - *Objective:* as (a), except that the two empty analyses count as successes until then.
  - *Principles:* as (a), with the silent pass kept for longer.
  - *Meta level:* the batch tool's exit only.
- **(c) Revert P4 until the framework defect is diagnosed and fixed.**
  - *Objective:* no change to outputs.
  - *Principles:* does not build around an unexplained defect (#3, #13), and the crash stays loud. The fix is in
    vendored framework code, under `docs/rules/local_patches.md`, so it is slower.
  - *Meta level:* the batch tool, then the framework.

**Recommendation: (a).**
- *Objective:* no analysis changes, and the empty ones become visible again.
- *Principles:* its con is building around a defect not fully understood (#3, #13). That is outweighed because the
  defect is in shutdown, after the output is written and closed, and is rowed rather than hidden. The silent pass
  ends in the very next run. Each step is revertible (#14).
- *Meta level:* the batch tool only. The framework fix can follow later without holding up measurement.

### Question 3. The two committed records the fixes made stale (short form: records, not an algorithm)

- **The count inventory** (`tools/joint_estimator/count_inventory.json`) is the committed count of chord labels in
  the chorale ground truth, by quality and fold. Its quality counts now differ from what the fixed grader gives: for
  example, 990 more dominant sevenths and 545 half-diminished sevenths. Its one reader, the label-table generator,
  reads only its totals and "sensitive cells", which did not change. The major-seventh inversions (OI-186) still
  read wrong in it.
- **The gate's summary** (`tools/robust_stop/summary.json` and `manifest.json`) holds the old key/quality bucket
  split. No gate figure changes. Changing the gate's reference is yours to ratify (#14 and the gate policy), with
  the old record snapshotted first (#16).

- **(a) Regenerate both in run 2.**
  - *Objective:* nothing measured changes.
  - *Principles:* records match the code now (#11). The inventory still carries OI-186's misreading, and the gate's
    summary changes again at the split-measure repair.
  - *Meta level:* records only.
- **(b) Regenerate each with the fix that completes it:** the inventory after OI-186, and the gate's summary
  together with the split-measure repair.
  - *Objective:* nothing measured changes.
  - *Principles:* each record changes once. Both stay out of step with the code until then (against #11).
  - *Meta level:* records only.
- **(c) The gate's summary now, the inventory after OI-186.**
  - *Objective:* nothing measured changes.
  - *Principles:* the gate's reference matches the code now (#11) but changes twice. The inventory changes once.
  - *Meta level:* records only.

**Recommendation: (b).**
- *Objective:* no gate figure moves, and nothing reads the parts of the inventory that changed, so waiting costs
  nothing in the measurements.
- *Principles:* each record changes once, with the fix that finishes it. The short time out of step is the
  accepted cost (#11).
- *Meta level:* records only.

### Question 4. When to write the gate protocol for the split-measure repair (short form)

**Why a protocol is needed first.** #22 requires a protocol, written in advance, for the largest change a gate will
face. The alignment repairs change what the gate measures. For example, the pickup repair adds 107,040 ticks of
newly scored time, so the hard-stop duration rises by 12,480 ticks even though every percentage improves. Without a
protocol, the stop would "fail" a correct repair.

- **(a) Cowork drafts the protocol now, for you to rule.**
  - *Objective:* the repair, worth about 6 root points of honest measurement, can follow soon.
  - *Principles:* #22 is met before the change.
  - *Meta level:* governance of the gate.
- **(b) Later, after the rest of the measurement group.**
  - *Objective:* the repair waits, because #22 forbids it until the protocol exists, so later fixes keep being
    measured on a gate that misplaces labels for longer.
  - *Principles:* #22 is still met, only later.
  - *Meta level:* governance of the gate.

**Recommendation: (a).**
- *Objective:* every later fix is measured on this gate, so its repair matters early.
- *Principles:* (a) and (b) meet #22 equally. (a) lets the repair follow sooner.
- *Meta level:* governance only, no code.

## The questions

1. **P1 tuning:** (a) ratify and remove the duplicate in run 2, (b) revert, or (c) re-analyze after each split or
   slur edit? *Recommended: (a).*
2. **P4 crash:** (a) keep it and make empty analyses fail loudly in run 2, (b) keep it and leave the empty-analysis
   exit for later, or (c) revert until the framework is fixed? *Recommended: (a).*
3. **Stale records:** (a) regenerate both in run 2, (b) each with the fix that completes it, or (c) the gate's
   summary now and the inventory later? *Recommended: (b).*
4. **Split-measure gate protocol:** (a) draft it now, or (b) later? *Recommended: (a).*
5. **Part C:** any objection? *Recommended: none.*
