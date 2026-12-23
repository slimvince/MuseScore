# Decision surface after run 8 of the fix plan (phase 5 of 5)

Written 2026-12-23 by Cowork for Vincent. Sources: run 8's report `records/cc/reports/cc_report_fix_plan_run8_2026_12_23.md`
(commit `215d336a73`) and its evidence in `records/cc/reports/run8/`; OI-215, OI-227, OI-426, OI-430; DECISIONS D-011,
D-030, D-031, D-260 to D-265 (`decisions/group_B.md`, `group_C.md`); the rulings log entries of 2026-12-21 11:45,
2026-12-22 18:21 and 21:24 to 22:28, and 2026-12-23 10:18 to 10:25; the review of Academia's 23 December research.

## Where things stand

- **Committed in run 8:** four fixes (old texts, imports, a diagnostic re-made, a grader against the DCML human
  analyses). No analysis result, reference file or gate figure moved.
- **Not done: the span study.** It measures how far an analysis must grow from a selection before its reading settles.
  The measuring tool was finished, but its own new test looked up a field in the wrong section of the tool's output, so
  the rules held the tool back and the study could not run. I have written the two-line correction (Part B, item 1).
  As you ruled on 22 December (18:21 and 22:27), the build waits for the study's figures.
- **What run 8 measured:**
  - **All 9 actions** in MuseScore that show or write an analysis analyze the whole score today: selecting a note,
    the right-click menu on a note and on a rest, Tune as, Tune selection, the three annotation actions (chord symbols, Roman numerals,
    Nashville numbers) and Tools > Chord track.
  - **Two of them, Tune selection and Chord track,** fall back to the whole score whenever the selection is not a
    passage or a single note: nothing selected, a rest, or several notes picked one by one. Tune selection then
    retunes the whole score.
  - **Repeats:** Tune as, and Tune selection after a note was selected, analyze again a score the program already holds
    analyzed, and with a note
    selected, the status bar analyzes the whole score after every edit, including each note entered.
  - **Where the time goes:** 93 to 97 % is one step that walks through the piece in order and asks, for each pair of
    neighbouring chords, how likely the change is. The part P5 spreads over the computer's processors is 0.4 to 1.9 %.
  - **52 of 586 movements of the DCML pieces (about 9 %) get no analysis at all** from the whole-score analysis:
    21 Beethoven quartet movements, 8 Mozart sonata movements, 6 each from the Bach suites, Chopin and C. P. E. Bach,
    2 Corelli, 2 Grieg and 1 Tchaikovsky. Until now this had been found only on 13 of the 23 large test scores, all
    orchestral apart from one string quartet.

## About the 52 movements with no analysis

- **The likely causes, not yet checked on these 52.** The analysis divides the music into slices (a new slice begins
  wherever any note starts or stops) and groups them into chords of at most four successive slices. A chord is only
  considered if notes of at least two of its pitch classes *begin* inside it, its root among them; notes held over
  don't count. Where for several slices in a row at most one pitch class begins (a repeated note on one pitch while
  the others hold, or a held chord whose notes only end), no chord can be formed, and then the whole analysis fails (OI-215, proven in the code). A second,
  rarer cause empties it on very dense chromatic chords (OI-227).
- **What a user would see** (read from the code, not tried in MuseScore): on such a piece, no chord and no key
  anywhere, wherever they click, because the whole score is analyzed at once and one such passage empties all of it.
- **Earlier figures:** none of the 52 is a chorale, and OI-215 found that chorales never meet the first cause, so the
  gate's figures are unaffected. Run 1's DCML figures came from the analysis MuseScore used before the current one. It
  has failures of its own: all 66 C. P. E. Bach movements come out empty, and on four Corelli movements its analysis ends 20
  to 37 labels before the human one, and why is not known (to become an open item).
- **Next:** run 9 checks both causes on each of the 52 (Part B, item 4). Any change to how the analysis handles such
  passages changes the inference, so it comes to you as its own surface.

## Q1. The decoder's parallel scoring (P5): remove it, keep it with one processor by default, or keep it as it is?

Judged on the end user only (your rule of 10:22). In all three the analysis is the same, bit for bit, so none changes
the precision of the inference. P5 starts one extra thread per processor of the user's computer, minus one (23 on the
test machine).

- **(a) Remove it (recommended).**
  - Objective: no effect on precision. On Brandenburg 4 III, the part P5 can speed up is 1.1 % of about 100 seconds,
    so even unlimited processors would save about 1 second. The user loses nothing measurable.
  - Principles: the user's computer stops running extra threads that bring no measured gain (end-user rule). There is
    one way to score instead of two (#6, no duplication). It is one commit, which can be reverted (#14).
  - Meta: the decoder in MuseScore, its thread-count setting (an environment variable) and its tests.
- **(b) Keep it, with one processor by default.**
  - Objective: no effect on precision, and the same speed as (a).
  - Principles: the extra threads stop by default, but code stays that nothing uses (against #6).
  - Meta: a default setting only.
- **(c) Keep it as it is.**
  - Objective: no effect on precision, and no measured gain.
  - Principles: extra threads on the user's computer during every analysis, for no measured gain (end-user rule).
    Their effect on playback and editing at the same time is unmeasured.
  - Meta: nothing changes.

## Q2. Two decisions conflict: D-011 against the bounded-span decisions

D-011 reads: "WHOLE-score decode ONCE; deterministic; NO caching (a later, measured concern — #17's funnel, not built
speculatively)." Its register gives no date or ratifier of its own (a ruling of 17 August reaches it only by ratifying a
document that lists it), and says the whole-score extent "has no recorded derivation". Against it stand your ratified decisions of 2 July:
- D-030: the cost follows the passage being worked on, not the whole score;
- D-031: "Whole-score analysis is the degenerate case (selection = score)";
- D-260 to D-265: how the passage grows.

Your ruling of 21 December at 11:45 also put "the record cache" into the fix plan, which run 1 built. The store is
dropped at every edit, with one recorded gap: an edit made with no command open is not signalled.

The rule (conventions, step 2) sends such a conflict to you. None of the three choices changes the precision of the
inference. Only (c) stops the decided bounded-span build.

- **(a) Retire D-011's whole-score and no-caching halves, and keep "the analysis is deterministic" as its own entry
  (recommended).**
  - Objective: no effect on precision. It removes what would stop the decided build, and keeps the guarantee that the
    same music always gives the same analysis (no other live entry states it).
  - Principles: D-031 already covers an explicit whole-score request (select all, the batch tool, the gate). D-030 and
    your 11:45 ruling already cover storing results. One statement for each concern (#6), and the records agree with
    your decisions and the code (#10).
  - Meta: the decisions register.
- **(b) Narrow D-011 to "an explicit whole-score request is analyzed once, deterministically", and drop its "no
  caching".**
  - Objective: as (a).
  - Principles: the records agree (#10), and "once" matches your requirement against repeated analysis, but it partly
    repeats D-031 (against #6).
  - Meta: as (a).
- **(c) Leave both as they are.**
  - Objective: no effect now, but the bounded-span build would stop on the conflict.
  - Principles: two live decisions contradict each other (against #10).
  - Meta: nothing changes.

## Q3. In the build after the study: what should Tune selection and Chord track do when the selection is not a passage or a single note?

Today they then analyze and act on the whole score. Your requirement of 22 December (21:24 to 22:28) forbids that unless
the whole score is selected or explicitly asked for. It does not say what they should do instead. This decides what the
user sees, judged on the end user only. None of the three changes the precision of the inference for a passage or a
single note.

- **(a) Grey the two actions out until a passage or a single note is selected (recommended).**
  - Objective: no effect on precision. Nothing outside the selection is analyzed or retuned.
  - Principles: never acts on more than the user selected (your requirement; D-260, the output covers exactly the
    selection). It follows how MuseScore already greys out actions that need a selection. One commit you can revert
    (#14).
  - Meta: the two actions' menu entries.
- **(b) Ask "Analyze and retune the whole score?"**
  - Objective: no effect on precision. The whole score is analyzed only after a yes.
  - Principles: a yes is an explicit request, so it meets your requirement. It adds a dialog, although Select all
    already does the same in one step.
  - Meta: the two actions and a new dialog.
- **(c) As (a), except that several notes picked one by one are tuned or reduced by themselves, analyzed over the
  passage from the first to the last of them.**
  - Objective: no effect on precision for passages. For the picked notes, the analysis covers the stretch between them;
    how precise that is for scattered notes is unmeasured.
  - Principles: does what such a selection suggests, but it is new behavior for both actions, and Chord track has no
    obvious meaning for scattered notes. It needs its own design (#17, before anything is built).
  - Meta: the two actions' behavior and a new design.

## Part B: these follow from earlier rulings or standing rules, and are done unless you object

1. **The span study runs first in run 9,** with the measuring tool's test corrected in two lines (the test now reads
   the field from the section where the tool writes it). The correction has not been run yet. Run 9 proves it: the test
   must fail on the code before the tool exists and pass with it, and both reviewers confirm before anything is
   committed. The test's other seven checks passed in run 8.
2. **A working rule for later runs.** This is my own instruction's rule, so it is not a question for you (conventions,
   step 2: "a bar this side wrote for itself is not a question for the user"). When a piece's only failure is in its own
   new test, and the failure is shown to be a mistake in the test, not in the code, a fresh helper corrects the test. The
   corrected test must still fail on the code before and pass after, both reviewers confirm before anything is
   committed, and the report shows the corrected lines. Any other failing test still stops that piece.
3. **Run 7's diagnostic-output checks are re-proved.** With the current analysis switched on, five diagnostic options
   (cadence anchors, tonicizations, L5, modulations, the joint key) add nothing to the output. So run 7's checks of
   those five, for its fix groups B1, B2 and B5 (nine commits), compared only the ordinary output. Reading the
   code, the five options work on the older analysis. Run 9 runs them there, before and after those groups, says
   whether that reaches the code the groups changed, and explains every difference. Later runs check the five that way.
4. **The 52 empty movements are diagnosed:** for each, where the first passage that cannot be analyzed is, and which of
   the two causes explains it.
5. **Two test-only savings that keep every check (estimates):** one shared record in one test file (about 8 s per suite
   run), and one test script not re-running commands it has already run (3 needless runs out of 17, about 13 s).
6. **Records:**
   - the open-items lines run 8 proposed;
   - from the review of Academia's 23 December research, songs with two analyses each, noted only as candidates for a
     later measurement: all 24 of Schubert's Winterreise, 6 Clara Schumann songs, and perhaps 4 Monteverdi madrigals.
     Whether one side of each pair counts as a human analysis, whether the two are independent and whether they line up
     bar for bar is unchecked, and adding them is not decided.

## Questions

1. P5 parallel scoring: (a), (b) or (c)? *Recommended: (a).*
2. D-011 against the bounded-span decisions: (a), (b) or (c)? *Recommended: (a).*
3. Tune selection and Chord track without a passage or single note: (a), (b) or (c)? *Recommended: (a).*
4. Any objection to Part B? *Recommended: none.*
