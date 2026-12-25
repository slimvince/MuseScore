# CC instruction: run 13 of the fix plan (step 1 of 12, one analysis only, second part): the chord track's notes from one source with no written note changed (the second note-collecting path and the last whole-score note collection for a passage removed), the status bar's one-note request read from the passage instead of the whole score (the July fault, OI-206), and small faults run 12 found. The deletion of the old analysis is run 14.

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Every subagent runs on `model: opus`.
> **Parallel by design** (2026-12-18 22:28) **and using the cores** (2026-12-25 16:13, plan §14): after the first checks
> and act 2, **four pieces start in one message**: **W2, S, K, G**. Each is proved in its own worktree and build folder at
> the same time (plan §14: independent patches are proved in parallel, then integrated, and the full pass runs once on
> the final state). **Kept in sequence, and why:** integration into the main tree, one patch at a time in the order W2,
> S, K, G, because G's guard must see W2's sites and S's request, and each commit is proved on the state it lands on.
> Timing runs alone (D's method), with nothing else of this run running.
> **What the user decided, and what this run is checked against** (rulings log, entries of 2026-12-24 and 2026-12-25;
> the plan `records/cowork/fix_plan/fix_plan_2026_12_25.md` steps 1 and 2 and §14, §16; times Stockholm):
> - **Parallel paths and duplicated logic are forbidden** (09:16; 12:54 on the chord track's two note collections:
>   *"duplicated paths / duplicated logic that should be eradicated"*). Run 12's W-2 was held because written notes
>   changed (926 of 16,610, "as written"). W2 removes the second path **with no written note changed**.
> - **Whole-score work is eradicated** (2026-12-22 22:27; 2026-12-24 20:05, 20:08): only an explicit whole-score request
>   may decode, collect notes, build facts or grids, or search bars. Nobody reports it removed until a test proves it for
>   every caller.
> - **The bounded reading on a click is decided** (D-030, D-260 to D-265) and its settings are ruled, provisionally:
>   grow 1 bar, stop after 2 equal answers, keep growing over an empty reading, 16 bars on each side (2026-12-25 11:58,
>   questions 4 to 6; the window is always whole bars, OI-453). Step 2 replaces the commands' whole-score request; S
>   brings forward the status bar's one-note request only (run 12's D: the July fault).
> - **The sustain pedal is a fact** (12:59), and by L0/L1 S-54 written releases stay as written: the consumer builds the
>   extended set. W2's note source does that for the chord track's written notes by the old helper's rule; the analysis
>   itself uses the pedal from step 6.
> - **Errors are fixed, not asked**; a fault is a bug (12:23). **No change of the readings without the user's approval**
>   (CL-007): a changed reading or written note is held and shown, except where this instruction says it was ruled.
> - **Standing rule, 2026-12-24 20:16:** *"if you want to fix anything that is not related to abstract inference (like
>   presentation to end user in a non abstract way, or anything that is not inference at all like tuning) - stop and
>   ask."* This run changes no preference page, no stored setting key and nothing in tuning; the one changed default is the
>   bounded reading's ruled limit (S's item 2). The chord track's cut chord at a
>   triplet (Chopin op. 59 no. 1, bars 72 and 74), anything else that changes written notes or the display, and tuning's
>   whole-score note model are **not touched** (the user is asked first); S's status bar infers nothing
>   while a change of the score is in progress (the user, 2026-12-25 19:19; S's item 4).
> - **No caching is added** (2026-12-24 19:51). The existing whole-score record cache stays for the commands that still
>   use it until step 2.
> - **Commits** (12:26): finished, tested work goes directly to `master`.
> **The rule for every commit:** every output of the present analysis unchanged (rule 8), a8 byte-identical, the suite
> holding, every chord-track written note unchanged in both voicings (W2's comparison), except S's status-bar answers,
> which change by the ruled bounded reading and are counted and reported (S's item 6).
> **Checked before release by the writer:** 2026-12-25 (blobs, line number, start commit). **Fresh reader's check:** 2026-12-25,
> seven first-kind points, all fixed (guard bound per growth step, integration order, S only on the status bar, the ruled
> settings' home, pinned tests, W2's one source for passages, K's files); corrections reader: 2026-12-25, four first-kind
> points, all fixed (run 12's rule numbers, a test that does not pin the default, the whole-score list, G proves S's bound); S's item 4 (the ruling of
> 19:19) checked against the code by a third reader, five first-kind points fixed.

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run13_2026_12_25.md`. It reuses, as
written and read there, run 12's instruction (`records/cc/instructions/cc_instruction_fix_plan_run12_2026_12_25.md`)
rules 1 to 10 with `run13`, `C:/w13` and `C:/b13` in place of run 12's names and with the file lists of §4 below, its
first checks 0, 3, 4, 7 and 8, and its acts 2 and 8 to 9 in form. Run 12's report and evidence
(`records/cc/reports/cc_report_fix_plan_run12_2026_12_25.md`, `records/cc/reports/run12/`) are cited below.

## 0. Positions

Phase 5 of 5; step 1 of 12 (one analysis only), second part; run 13 of the fix plan. Pieces: 4 (W2, S, K, G). The
deletion (step 1's third part) is run 14, after "Prove nothing worthy is lost" has reported and the user has seen it
(plan step 1, item 5a).

## 1. Rules

1. Run 12's rules 1 to 10 apply, with these changes: rule 1's allowed files are act 1's records, `tools/proof_selection.json`,
   the run's evidence and report, and the files each brief's heading names (a test expectation changes only where a brief
   names it); `docs/` stays closed; `src/composing/analysis/joint/` stays closed except the files W2's, S's, K's and
   G's headings name. Run 12's rule 6 (load), the "Load quota" sentence of its rule 4 and its rule 9 (the proof scheme) are **replaced** by
   rules 2 and 3 below, and its rule 7 by rule 4; the rest of its rule 4 (subagents) stands. As in run 12's rule 9, **no
   Jazz or Default analysis is run** (2026-12-24 20:10).
2. **The proof scheme** is plan §14: each patch, in its own worktree, by the suite plus the fixed selection
   `tools/proof_selection.json` compared byte for byte (analysis outputs and written annotations). The session writes
   that selection in act 2, as plan §14 defines it, every piece and kind named there (at least: the 20-chorale core of runs 9 to 11, plus upbeats,
   bwv140.7, one unfolded chorale such as bwv110.7, near and far modulations, minor and Dorian-signature chorales,
   fermatas stored as articulations, the named classical and piano pieces with pedal, Grieg op. 65 no. 6 and op. 43
   no. 5, English Suite 4's Prelude, the large orchestral score with transposing staves, a key-signature change, a % bar
   and a movement with no analysis, OI-215), with the reason for each piece
   and what it cannot catch. The full corpus pass and a8 run **once**, on the final state; a difference there is found by
   bisecting the run's commits with the selection widened to the pieces that moved. **No pass of the old analysis** runs
   in this run (plan §14 item 4: only the deletion run needs it).
3. **Load and cores** (the user, 2026-12-25 16:13: *"Also remember to parallellize whenever possible. I have unused cores
   on my CPU."*; plan §14): no fixed limit of 8. Analyses run up to the processor count less a small reserve of 4, unless
   memory or a measured slowdown says less; the other project's session on this computer is left room. Independent
   patches are built and proved at the same time, each in its own worktree and build folder. Corpus passes, the suite's
   shards and the piece selection start the **longest pieces first**, so that no long score runs alone at the end.
   **Only timings run alone.** The report gives, **per part**, the wall time and the number of cores in use.
4. **Whole-score work** — decoding, collecting notes, building facts, building the meter grid or bar map, searching for
   bars — is done over the whole score only by: the baselines, the per-patch selection proofs, the bisection runs and the
   final pass (rule 2), the suite, W2's comparison runs and S's comparison; each listed in the report's §6 with its wall
   time. **No code this run commits does whole-score work on a passage request** (G's guard).

## 2. First checks

Run 12's first checks 0, 3, 4, 7 and 8 (in check 0, **L** is rule 3's number, not "at most 8"), and:
1. This banner reads no `PENDING` (apart from this line); `## 4. The pieces' briefs` is line 150.
2. `git rev-parse HEAD` and `origin/master` both give the start commit `d6db22e901aa0eab1487ba3fe789b499039c1276`.
5. **The blob table of act 1:** each file below is in the working tree, uncommitted, with exactly this blob; nothing else
   differs from the start commit: `git status --porcelain` lists these paths (state as in the table's last column), this instruction (untracked), `tools/audit/claude_md_finer_archive.json` only if it shows as modified,
   as it did at run 12, and run 12's tolerated strays
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx` if present (any other untracked path is listed in the
   report and left alone; a STOP only if it is under `src/` or `tools/` outside `tools/audit/`). Before act 1 commits, each exits 0: `tools/audit/index_status_lint.py`,
   `tools/audit/register_lint.py`, `tools/open_items_split_check.py`, `tools/audit/gen_known_bugs.py --check`,
   `tools/audit/gen_nongating_apparatus_rows.py --check`, `tools/audit/gen_governing_surface_split.py --check`, `tools/audit/gen_findings_index.py --check`,
   `tools/audit/size_cap_check.py`. Act 1 commits them with this instruction in one commit, `record: run 13 of the fix
   plan, act 1 (instruction, plan step 2, six open items and four notes from run 12's report, two findings for step 5, the ruling of 19:19)`.

| Path | Blob (`git hash-object`) | State |
|---|---|---|
| `OPEN_ITEMS.md` | `490e64299c7afc5a3ee92cef987dd0e1b8670e56` | modified |
| `docs/known_bugs.md` | `0e94fadd0b5dfaa4892da4ed88ce50c66464ae8a` | modified |
| `open_items/OI-206.md` | `47323502cd2dd6eb635add0eea339d6c2af61102` | modified |
| `open_items/OI-245.md` | `2510ab5bcea4c9c2a399250f523524f074042a46` | modified |
| `open_items/OI-445.md` | `a191c92c577a1a1972ddfe1d13392b8c8f1b1d96` | modified |
| `open_items/OI-462.md` | `fefb2ae320f331048c279e4ea689b8c07fdd8d28` | modified |
| `open_items/register_check.json` | `f0a15de894ac202fe9181deef54b27fbdf06370e` | modified |
| `records/cowork/fix_plan/findings_index.csv` | `87a2c823482daeaacdeef02d372fa452e1204c2b` | modified |
| `records/cowork/fix_plan/fix_plan_2026_12_25.md` | `7eabfb57e5966bc19f54daf77ed8ed54e2794b50` | modified |
| `records/cowork/fix_plan/prose_findings_2026_12_25.csv` | `721ed705454542077f0933e5d2d098da1aca08dd` | modified |
| `records/cowork/progress.md` | `245e9de8ff86397080f74ff8bdd4cf572045326c` | modified |
| `records/cowork/rulings/cowork_rulings_log.md` | `097e5e01b199d2636eceba15c8a18cbd432a40aa` | modified |
| `tools/audit/nongating_apparatus_rows.json` | `79ebd26a51c965a28550d7b07ffb6c6f2165690f` | modified |
| `open_items/OI-486.md` | `8fc5efc2d532cb3a25fff448b9a09fe0c75469d6` | new |
| `open_items/OI-487.md` | `b7766dee238b4ab6c010a6753683a61628e2377a` | new |
| `open_items/OI-488.md` | `abe6c7027806f81585ccc0444f9e9bdc85e2f680` | new |
| `open_items/OI-489.md` | `cc94c563bfa84dffd1dd6df767bb9cb7551f71fd` | new |
| `open_items/OI-490.md` | `3fb25b2c1d94bc217ca804e18b0781fc0429751e` | new |
| `open_items/OI-491.md` | `99299ccedf1ead8944369a78f8e43d8a8380e2e2` | new |
| `records/cowork/fix_plan/loss_proof_2026_12_25/only_on_the_computer_2026_12_25.md` | `c7236ff8a9f940fb7fe6d607180c9bee4fb42caa` | new |

## 3. The acts

**Act 1** lands act 1's records and this instruction, as run 12's act 1 did. **Act 2**: worktrees `C:/w13/<piece>`,
build folders `C:/b13/<piece>`, the start copies and baselines as run 12's act 2, plus W2's chord-track comparison on
the start state (run 12's `W_drive.py` and `W_compare.py`, 38 scores, all requests, both voicings) and S's status-bar
baseline (S's item 6). **Act 3**: W2, S, K, G in one message. **Act 4**: integration W2, S, K, G, each proved by rule 2's
per-patch part on the state it lands on; G comes last because its guard must cover W2's sites and S's request: after K is committed,
G is **always** remade on HEAD by one fresh subagent under run 12's act 4 rule, conflict or not, and adds there the cases
for W2's sites and S's request. **A conflict** with a patch committed since its base is handled by run 12's act
4 rule (one fresh subagent remakes the patch on HEAD in a new worktree under `C:/w13/`; held only if the remake fails);
W-2 already edits the guard test. **Act 5**: the final pass (rule 2), using the cores;
then S's timing, **alone**. **Act 8**: three reviewers in one message:
V1 the commits (each changes only what it should; tests fail before; no preference page, setting key, tuning or presentation
change; S's ruled default in its item 2 is the one allowed change of a default); V2 **only for a second path and for whole-score work** in what the run touched, by the guard's list and by
reading; V3 S's answers (are the changed status-bar answers the ruled reading, are the counts right). **Act 9**: the
evidence into `records/cc/reports/run13/` and the report `records/cc/reports/cc_report_fix_plan_run13_2026_12_25.md`
(§1 checks, §2 commits and held patches, §3 the chord track's one source and the written-notes comparison, §4 the status
bar's request and what it does while the score is being changed, §5 K and G, §6 whole-score runs, §7 reviews, §8 departures, §9 for the user in
plain words).

**What this run does not do:** delete the old analysis or its switch (run 14); change tuning or the chord track's
writing rules; connect MuseScore's other commands to the passage reading (step 2); store answers; change a fitted value,
a golden, the gate's presets or folders; write open-items rows.

## 4. The pieces' briefs

### W2 — the chord track's notes from one source, no written note changed (start from run 12's held `records/cc/reports/run12/held/W/W-2.patch`; its files, `src/composing/analysis/engravingbridge/regiontonecollector.cpp` and `.h` for item 1b's move, `src/composing/analysis/notemodel/note_model.cpp` and `.h` for item 1c only, `src/composing/tests/joint_passage_guard_tests.cpp`
only as W-2 changes it, new tests under `src/composing/tests/` and `src/notation/tests/`, and R's reader `src/composing/analysis/notemodel/notatedmarks.cpp` and `.h` for reading only)

1. Apply W-2 on the start commit (it applies there; `git apply --check` passes). **One note source** means: one note
   model, built once per request, whose notes serve both the decode and the chord track. The decode's own input and
   every reading stay exactly as they are; only what the record hands to the chord track grows. Three changes:
   a. **Upbeat:** the record hands the chord track every note of the note model it built, the upbeat's included (remove
      W-2's `n.measure != 0` filter in `jointnotationrecord.cpp`). The decode's own filter for a passage
      (`jointfactadapter.cpp:662`, which drops an upbeat's notes and notes ended before the passage) stays: it applies to
      the decode's input only, not to the record's list. Changing the decode's handling of the upbeat is step 4.
   b. **Sustain pedal:** the old helper's pedal tail (`regiontonecollector.cpp` Pass 4, about :98-141 and :270 onward,
      which calls `buildPedalWindowIndex` from `scoreharvest/metricweights.cpp`) is **moved** into one shared function that
      both the old helper and the record call, never copied. The shared function takes the pedal windows as its input,
      so that no second way of finding pedal windows feeds it; it keeps its rule, its look-back limit of 4 whole notes
      (`backLimitInt`, `regiontonecollector.cpp:151`) and its weight from the same preference read
      (`pedalTailWeightMultiplier`), and the preference itself is not changed. For the record, the pedal windows come
      from R's reader for the stretch's tick range (run 12's comparison: 674 of 674, 124 of 124, 56 of 56 windows agree). For a passage
      whose start lies inside a pedal, the note model also reads the notes struck from that pedal's start, never further
      back than the old helper's look-back limit; that bounded read is the guard's pedal exception (G). Everything the decode reads (its facts, the melodic approach,
      `FactNotes`, `jointfactadapter.cpp:537-662`) keeps its range [the bar before, `last->endTick()+1`); the extra notes
      reach the record's list only. Written releases
      stay as written (S-54). Invisible pedal marks are counted as the old helper counts them; whether they should is
      step 4's question.
   c. **A tie across a gap in a voice** (BWV 806 Prelude, bar 20, beat 11): the tie chain sounds through the gap, as the
      old note model does.
2. **The guard** (run 11's, extended by W-2) passes; on the code before W-2 it fails.
3. **Annotation's** whole-score note model, whose tones it never reads (run 12, V3), is left out. Tuning's is not
   touched (rule of 2026-12-24 20:16).
4. **Acceptance:** on the 38 scores, all requests (whole score and passages, the "4 bars at 5 places" included), both
   voicings, **0 of 16,610 written chords changed** against act 2's baseline; chord symbols, numerals, texts, region
   bounds and key areas unchanged; every present-analysis output unchanged. Any remaining change: the patch is **held**,
   with every changed note and its cause in `records/cc/reports/run13/held/W2/`, and the report says so in §9 for the
   user. A held W2 is an acceptable outcome; a second note collection or a changed decode input is not.
5. W-2 removes the chord track's call to `collectRegionTones` and its whole-score `NoteModel::build` on the present
   path; they stay removed only if 4 holds. The old helper itself goes with the deletion in run 14.
6. Not here: every octave of a note (plan §15, N024), which would change written notes; the Chopin op. 59 no. 1 cut chord
   (asked first).

### S — the status bar's one-note request reads the passage, not the whole score, and never while the score is being changed (`src/notation/internal/notationcomposingbridge.cpp` and `.h`; `src/notation/internal/notationaccessibility.cpp` and `.h`; `src/composing/analysis/joint/jointboundedspan.h` for item 2's constant only; tests: new ones under `src/notation/tests/`, and the expectations named in item 5)

1. **Only `harmonicAnnotation`** (and item 4's gate around its call) (called from `notationaccessibility.cpp:204` when one note is selected) changes: it asks
   `produceBoundedNotationRecord` (`jointboundedspan.h:270`) for the selection [the note's tick,
   its end) with the settings read from the configuration (whose default is item 2's constant), and builds its text
   from that record through the existing `buildNoteContextFromRecord`, not a second text builder. The whole-score request is **removed from this caller**, not kept
   beside it. The shared functions it used today, `analyzeNoteHarmonicContextDetails`, `analyzeNoteHarmonicContext`,
   `analyzeHarmonicContextAtTick` and `noteSeamRecord` with its cache, **stay as they are** for their other callers
   (context menu, adding a harmony, tuning, annotation) until step 2 replaces them. This temporary split is allowed:
   the bounded path is the target path, each caller moves to it once, and step 2 removes the whole-score one. The legacy
   switch's arm is not touched.
2. **The ruled settings** have one home: set `kPlaceholderBoundedSpanSettings` in `jointboundedspan.h:109` to
   `{ BoundedSpanStopTest::A, 1, BoundedSpanEmptyStep::E1, 16 }` (ruled 2026-12-25 11:58, provisional) and its comment to
   say so; the registered defaults in `composingconfiguration.cpp` read it unchanged (no setting key, no preference
   page changes). The tests that read the constant follow it; no test in `joint_boundedspan_tests.cpp` changes (its
   :418 checks a refused value, not the default). A limit of 32 stored by an earlier build on the user's computer is the
   user's own value and is not touched.
3. No answer is stored: no new cache. A test proves that selecting one note produces no whole-score record (the
   whole-score produce count stays 0). That its reads stay inside the bound is proved by G (G's item 3).
4. **No inference while a change of the score is in progress** (the user, 2026-12-25 19:19: *"My instinct says NO
   inference while dragging (or any other ongoing score change)"*). Today the status bar asks again on every
   `selectionChanged` and every `notationChanged` (`notationaccessibility.cpp:44-50`, both calling
   `updateAccessibilityInfo`); during a drag that is every mouse move. From this run, while a change is in progress
   the status bar starts **no** analysis and shows **no** chord or key (the rest of its text, such as the note's name
   and staff, still updates); when the change has ended, the one selected note is read once with the bounded reading.
   `NotationAccessibility` keeps only the score getter today (`notationaccessibility.h:57`), so S stores the
   `INotationInteractionPtr` from `notation->interaction()` as a member in its constructor (all the queries below are
   const there). **One state, read on its change:** S computes "a change is in progress" from the queries below at each
   notification and reads the note **once, when that state goes from in progress to idle** (it remembers the previous
   state), never once per notification: at a drag's end `endDrag` sends `notationChanged`, `dragChanged` and
   `notationChanged` again (`notationinteraction.cpp:1391` onward), and they must give one read. The kinds:
   - **Dragging a note or other element:** in progress while `isDragStarted()` is true or the score's undo stack has an
     open command (`UndoStack::hasActiveCommand()`, `undo.h:275`; the command opens at `startDrag`, about :1235, and
     closes in `endDrag`).
   - **Entering notes (note input mode):** in progress while `noteInput()->isNoteInputMode()` is true (no command stays
     open between notes); it ends at `noteInputEnded()`. MIDI input is covered in note input mode only.
   - **Editing text or a value** (lyrics included): in progress while `isTextEditingStarted()` is true; it ends at
     `textEditingEnded()`.
   - **Grip editing:** in progress while `isGripEditStarted()` is true; it sends only `notationChanged`, so its end is
     seen as the state going idle at a `notationChanged`. `isEditingElement()` is **not** used: it means only that an
     element is in edit mode, which can last long without any change.
   - **Not gated:** a palette element hovered over the score sends `dropChanged` (and so `notationChanged`) at each new
     target without changing the score; the interface has no "drop in progress" query, so S does not gate it and the
     report says so. Playback changes nothing. The bridge's existing cache bypass under an open command
     (`notationcomposingbridge.cpp:711`) is not touched.
   - **Holding an arrow key to move a note:** each press is a complete command of its own, and the code does not tell a
     held key's repeats from separate presses. S does **not** guess (no timer, no delay is added): each finished step
     is read once, and the report says so in §9, so that the user can decide whether more is wanted.
   S gates only the status bar's harmonic part (`notationaccessibility.cpp:204`, which is in S's files); if a kind
   above cannot be told apart safely in the code, S says so in the report and does not guess. **Tests:** no analysis
   request during a drag of N moves and exactly one after it ends; none during note input (several notes entered) and
   exactly one after it ends; none during text editing; the text shows no chord while a change is in progress. The
   right-click menu and the commands are not changed here: the same rule is written into the plan's step 2 for them.
5. **Pinned expectations** that compare the status bar with the whole-score reading change only as listed here, each
   with the old and new expectation in the report: `notationnoteseam_skipdecode_tests.cpp` (`SomethingShownDecodesAsBefore`:
   the status bar no longer produces the whole-score record; the cache case is kept for the remaining callers),
   `notationnoteseam_record_tests.cpp` Pin 3, and `notationimplode_tests.cpp` at about :985, :1079, :1272 and :1453
   (status bar against the chord track: compared where the bounded and whole-score readings agree, and each place where
   they differ listed). Nothing else is loosened.
6. **Answers:** on the click sample of run 11 (its 7,396 clicks, or the subset in the open music), the status-bar text
   before and after is compared and the changed share reported, with its precision against the human analyses where
   they exist. This change is ruled (D-030, 2026-12-25 11:58); the figures go to the user in §9.
7. **Timing** (act 5, alone): first click on the 14 ordinary scores and the Mass, as run 12's D measured.

### K — small faults found by run 12 (`src/composing/analysis/joint/jointdecoder.cpp`, `src/composing/analysis/CMakeLists.txt`, `src/composing/analysis/notemodel/notatedmarks.cpp` and `.h`, `src/composing/tests/notated_marks_tests.cpp`, `BUILD_AND_TEST.md`, `tools/CMakeLists.txt`, `src/composing/analysis/chord/keycollectionprobe.h`, and the scripts of item 4)

1. `jointdecoder.cpp`: add the include for `normalizePc`; restore `src/composing/analysis/CMakeLists.txt`'s order to what
   it was before run 12's stopgap, and prove the build.
2. R: "senza rallentare" (and any "senza" or "non" before a slowing word) is not published as a slowing; a test in
   `notated_marks_tests.cpp`.
3. The texts that call the old analysis the default: `BUILD_AND_TEST.md` lines 27-46 and 214-272, `tools/CMakeLists.txt`'s
   description, `keycollectionprobe.h`'s comments. `docs/rules/gate_and_preset_policy.md:44-45` lies inside a ratified
   block and is **not** changed: it is listed for the gate rewrite (presets removed, ruled 2026-12-25 12:26).
4. The scripts of run 12's report §7: each given `--legacy-analysis` explicitly where it is needed until run 14, or listed
   for deletion with the old analysis; `stage5_fit_driver.py` and `run_dlc_baseline.py` no longer mix the two;
   `characterise_bir_false.py` runs the present analysis or is listed; `test_check_parity_launcher.py` tests the real
   launcher's refusal. Scripts kept as evidence under `records/cc/reports/` are listed, never edited.

### G — the guard fails on any read outside its bound, wherever it comes from (`src/composing/tests/joint_passage_guard_tests.cpp`; for the read recorder `src/composing/analysis/notemodel/note_model.h` and `.cpp`, `notatedmarks.cpp`, `src/composing/analysis/joint/jointfactadapter.cpp` and `jointboundedspan.cpp`)

1. **The bound, for every growth step of a passage request:** the bars of that step's own span (the click's reading
   grows 1 bar per step on each side, up to 16 each side), **one bar before it, and the downbeat of the bar after it**
   (the note model is built to `last->endTick()+1`, `jointfactadapter.cpp:535-537`). **Bounded exceptions,** each
   counted and listed: tie chains reached back from a note in the span; point lookups (`jointfactadapter.cpp:163, 175, 425`): one per meter change of
   the score, plus the first and the last bar; the pedal span look-back of W2's item 1b. A read outside the bound and not one of these fails.
2. **Wherever it comes from:** the recording moves down to the reads every reader shares (the note model's walk of
   measures and segments and its measure lookups, and R's walk), so that a new place that walks the score is recorded
   without being listed; the existing `recordRead` calls stay. The report names any read that still becomes visible only by listing.
3. Cases: the passage requests of W2's sites, S's status-bar request with growth to the limit (that every read of it
   falls inside the bound for each growth step), and R's reader. Shown to
   fail on the start commit (where the adapter still walks the score), and to pass on the final state.
