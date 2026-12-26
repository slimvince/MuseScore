# CC instruction: run 14 of the fix plan (step 1 of 12, one analysis only, third and last part): the old analysis deleted, with its switch, its settings, the preset choice, the "infer key and mode" checkbox and the unused third body of code, after what is worth keeping is saved and a named git tag keeps everything retrievable.

> **Released 2026-12-26 (Cowork).** Run 13's report is checked (W2, S, K and G committed, nothing held; start commit
> `960324a671`). **The user's answers of 2026-12-26 10:23** (project chat, on the post of 07:20 that listed the deletion
> as it now stands, the separate repairs and the crash): *"yes and a"*: (1) yes, run 14 starts with that list and saves
> directly to `master`; (2) (a), O fixes the crash in this run if its cause is the suspected kind (symbols removed from
> a list while the program still goes through it); otherwise O holds the fix and the user is asked again.
> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Every subagent runs on `model: opus`.
> **Parallel by design** (2026-12-18 22:28) **and using the cores** (2026-12-25 16:13, plan §14): after the first checks
> and act 2, **five pieces start in one message: M, P, S, Q and O** (each in its own worktree; S writes
> records only). The deletion X starts when M, P and S are integrated, rule 2's pass is committed and the tag is pushed. X's patches build on each other, so they are
> written in sequence by one subagent, but **each cumulative state is proved at the same time** in its own worktree and
> build folder (X-1; X-1+2; ...), and the full pass runs once on the final state. Only timings run alone (none planned).
> **What the user decided, and what this run is checked against** (rulings log, 2026-12-24 and 2026-12-25; the plan
> `records/cowork/fix_plan/fix_plan_2026_12_25.md` step 1 items 4 to 6 and 5a, §11, §12, §14, §16; times Stockholm):
> - **One analysis only; parallel paths and duplicated logic are forbidden** (09:16; 12:54). The old analysis (OI-180),
>   its switch `useJointNotationRecord`, its fallbacks and its tools go.
> - **The deletion list was approved** (12:54, question 1 (a)), with: *"delete still means YOU know that this existed
>   and can be retrieved in git-rep?"*: a named, pushed git tag and a record of every deleted part come first (act 4).
> - **The preset choice leaves the preferences**, anyone who had chosen a preset gets the default (12:26, (a)); **the
>   "infer key and mode" checkbox goes**, the controls for showing keys stay (13:18, (a)); **the dead "X ped." code goes**
>   (12:56, (a)); **the texture classifier goes only after** step 5's texture trial is committed on `master` (done in
>   `d6db22e901`) **and** its description, values, study and git place are saved (13:57: *"A - IFF it is persisted in plan
>   that this is to be done."*). These are the only changes a user sees in the preferences, and they are ruled.
> - **Nothing visible changes otherwise:** every present-analysis output, every chord-track written note (both
>   voicings) and a8 stay identical; any change is held and shown (CL-007).
> - **Standing rule, 2026-12-24 20:16** (*"... stop and ask."*): nothing in tuning changes except the deletion of the old
>   branch and the null-record fallback the approved list names (inventory B.5); no display, menu or preference change
>   beyond the ruled ones above.
> - **No inference while the score is being changed** (2026-12-25 19:19: *"My instinct says NO inference while
>   dragging (or any other ongoing score change)"*): run 13 left a held arrow key reading at each step (OI-495); piece Q
>   item 3 carries the ruling out. Q items 1 and 2 repair what run 13 itself broke (OI-493, OI-492) by restoring the
>   earlier behaviour, nothing more.
> - **OI-397** (a crash when chord symbols are written where some already exist) is annotation, not inference: O finds
>   its cause without changing anything, then fixes it within O item 2's limits (rule of 2026-12-24 20:16; the user's (a)
>   of 2026-12-26 10:23).
> - **Left out of Q:** a number held down in the Properties panel still gives a reading per step (run 13's report §9);
>   it is not a key the filter sees, and stays listed under OI-495 for step 2.
> - **No caching added** (2026-12-24 19:51). **Commits** go directly to `master` (12:26).
> - **"Prove nothing worthy is lost"** has reported (`records/cowork/fix_plan/loss_proof_2026_12_25/README_report_2026_12_25.md`)
>   and the user has seen it; the last check, of what exists only on the user's computer
>   (`records/cowork/fix_plan/loss_proof_2026_12_25/only_on_the_computer_2026_12_25.md`), found nothing of high or medium
>   worth there, so the deletion need not wait for it.
> **Checked before release by the writer:** 2026-12-26 against `960324a671` (start commit, line number, blob table). **Fresh reader's check:** 2026-12-25 on the draft, five first-kind points fixed
> (no deletion if W2 was held; the tag before anything is removed; the slicer with its users; the Tonicization test
> stays; the loss data files land in act 1); again 2026-12-26 on the text with Q and O, four first-kind points fixed (O finds the crash's real path first; Q item 2's comments; Q item 5's re-grading and driver; Q item 3's filter in notation, shortcuts, focus loss).

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run14_2026_12_25.md`. It reuses run 13's
instruction (`records/cc/instructions/cc_instruction_fix_plan_run13_2026_12_25.md`) rules 1 to 4 (and through them run 12's
rules) with `run14`, `C:/w14` and `C:/b14` in place of run 13's names and the file lists of §4 below, its first checks,
and its acts 2, 8 and 9 in form. **The deletion inventory** `records/cowork/fix_plan/deletion_inventory_raw_2026_12_25.md`
(sections A to L, read at `c737f8e795`) names what goes and what stays; where the code at the start commit differs, the
code decides and every difference is listed.

## 0. Positions

Phase 5 of 5; step 1 of 12 (one analysis only), third and last part; run 14 of the fix plan. Pieces: M, P, S, Q and O
at once, then X.

## 1. Rules

1. Run 13's rules 1 to 4 apply. Allowed files: act 1's records, the files Q's and O's headings name, the run's evidence and report, the record of what was
   deleted (act 9), `CLAUDE.md`'s reading table (one line, act 9), and the files each brief's heading names. X may delete
   any file the inventory's "goes" sections name and edit the files they name as changing.
2. **The old analysis's pass runs here once** (plan §14 item 4): in act 2, a pass of the old analysis
   (`--legacy-analysis`) over the 316 chorales is kept as the last record of its answers, beside run 12's and the loss
   proof's; it proves nothing about the present analysis and is not compared afterwards. Its outputs go under
   `records/cc/reports/run14/legacy_pass/` and are committed in act 4 with S's records: **X does not start until
   they are committed** (saved first, as the user was told).
3. **What must not change, proved on the final state:** every present-analysis output (the batch tool's default and
   `--joint-inference` passes, both equal to act 2's joint baseline; the manifests' `inference_arm_*` fields removed
   from both sides before comparing); a8 byte-identical and `robust_stop_diff.py` `OVERALL: PASS` with every `runs:` line
   `(+0 / -0)`; every chord-track written note in both voicings on run 12's 38 scores (run 12's `W_drive.py` and
   `W_compare.py`, all requests); the snapshot goldens except the old layers X-2 removes; the status bar's text on run
   13's click sample.
4. **A partial deletion is not committed:** if any X patch fails, **or if rule 3's proof on any cumulative state or on
   the final state shows any difference** in a present-analysis output, a chord-track written note, a8 or the
   status-bar text, all X patches are reset (`git reset --keep <HEAD before X>`), nothing of X is pushed, X is held as a
   whole with its findings, and the report's §9 tells the user (the user was told: if any chord, key or written
   chord-track note changes, nothing is deleted).

## 2. First checks

Run 13's first checks (with this run's names), and:
1. This banner reads no `PENDING` (apart from this line); `## 4. The pieces' briefs` is line 145.
2. `git rev-parse HEAD` and `origin/master` both give the start commit `960324a671` (run 13's last commit).
3. Run 13's report `records/cc/reports/cc_report_fix_plan_run13_2026_12_25.md` exists and says **W2 was committed**
   (the chord track has one note source; plan step 1 item 5a). If W2 was held, this run is not released: the user is
   asked first. Run 12's R (the mark reader) is committed, and run 12's D diagnosed OI-206 (plan step 1 item 0).
4. `git tag -l 'pre-deletion-*'` is empty (act 1 makes the tag).
5. The blob table of act 1 (`git hash-object` of each file in the working tree; the instruction's own blob is checked
   by the coordinator before dispatch):

   | file | blob |
   |---|---|
   | `OPEN_ITEMS.md` | `d8e273135687` |
   | `docs/known_bugs.md` | `8415609a0580` |
   | `open_items/OI-206.md` | `c662d1ba9815` |
   | `open_items/OI-397.md` | `dbd4b691b83a` |
   | `open_items/OI-445.md` | `ebdcd5cce9e6` |
   | `open_items/OI-453.md` | `0551a4510699` |
   | `open_items/OI-486.md` | `2ab277a68ca9` |
   | `open_items/OI-487.md` | `6f695d3c2d23` |
   | `open_items/OI-488.md` | `6aa20d3bf896` |
   | `open_items/OI-489.md` | `e79fb382c5d7` |
   | `open_items/OI-492.md` | `bdf445b1e155` |
   | `open_items/OI-493.md` | `f5a07fbe36b9` |
   | `open_items/OI-494.md` | `9e4064714315` |
   | `open_items/OI-495.md` | `3473146ea40f` |
   | `open_items/register_check.json` | `c9a64ac5f001` |
   | `records/cowork/fix_plan/loss_check_2026_12_25/all_named_values_2026_12_25.csv` | `b528ebe5eaeb` |
   | `records/cowork/fix_plan/loss_proof_2026_12_25/account_every_item.csv` | `f82a4b4d0eae` |
   | `records/cowork/fix_plan/loss_proof_2026_12_25/old_parts_switched_off.csv` | `003c8ea1963d` |
   | `records/cowork/fix_plan/loss_proof_2026_12_25/old_right_present_wrong_places.csv` | `745a8ae3f7b8` |
   | `records/cowork/progress.md` | `a5faf410c64f` |
   | `records/cowork/rulings/cowork_rulings_log.md` | `ee48ebbfe30d` |
   | `tools/audit/nongating_apparatus_rows.json` | `c39390636e39` |

## 3. The acts

**Act 1** lands act 1's records and this instruction, as run 13's act 1 did (they include the loss check's and loss
proof's data files that plan step 1 item 5a requires in the repository), then makes **the tag** on that commit, before
anything is removed: `git tag -a pre-deletion-2026-12-25 -m "last commit with the old analysis (run 14 of the fix
plan)"`, pushed (`git push origin pre-deletion-2026-12-25`), its hash written in the report. **Act 2**: worktrees and build folders, the
baselines of rule 3 on the start state, rule 2's old-analysis pass, and the fixed selection `tools/proof_selection.json`
as run 13 committed it. **Act 3**: M, P, S, Q and O in one message. **Act 4**: integrate M, then P, then Q, then O's item 2 (each
proved by the suite and the selection, each its own commit), then commit S's records, rule 2's pass, Q item 5's listing and O's cause. M and P only add, move or change; every removal is X's. **Act 5**: X (its brief); each cumulative state proved in parallel by the suite and the
selection; when all hold, rule 3's final proof on the last state; then push. **Act 8**: three reviewers in one message:
V1 the commits (each changes only what it should; nothing in tuning, display or preferences beyond the ruled items);
V2 **only for a second path, a leftover fallback, dead code that served the old analysis, and whole-score work** in what
the run touched; V3 the record of what was deleted against the diff (every deleted file and function is in it, in plain
words, with the tag). **Act 9**: the evidence into `records/cc/reports/run14/`, the record
`records/cowork/fix_plan/deleted_in_run14_2026_12_25.md` (each deleted part: what it did in plain words, its files, the
tag `pre-deletion-2026-12-25` and how to retrieve it: `git show pre-deletion-2026-12-25:<path>`), a pointer to it in the
plan's step 1, in OI-180 (dated note) and in `CLAUDE.md`'s reading table, and the report
`records/cc/reports/cc_report_fix_plan_run14_2026_12_25.md` (§1 checks, §2 commits and held patches, §3 the tag and the
record, §4 what was deleted and what stayed, with each difference from the inventory, §5 the proofs, §6 whole-score runs,
§7 reviews, §8 departures, §9 for the user in plain words).

**What this run does not do:** change any reading; build or change any part of the present analysis; change tuning
beyond the inventory's B.5 deletions; delete the voice-following code (`voicelinearview.*`, `voiceleadingprofiles.*`,
step 4), the interim cadence, pivot and key-area producers (step 9), the catalogue of progressions, the chord-symbol,
Roman-numeral and Nashville writers, the gate or its presets' folders (the gate rewrite), or any record.

## 4. The pieces' briefs

### M — tests that protect code that stays, moved off the old analysis first, and R's slowing words (loss check §C2, §C3, §C5, §C9; the test files named below; `src/composing/analysis/notemodel/notatedmarks.cpp` and `src/composing/tests/notated_marks_tests.cpp` for item 4)

1. Move each test of loss check §C3 (`records/cowork/fix_plan/loss_check_2026_12_25/what_would_be_lost_2026_12_25.md`)
   so that it runs on code that stays: the chord-name cases (D sharp as E flat, sharps in flat keys, unknown spelling,
   German H, Csusb9, Csus#4, C5b, no chord name in the bass) and chord-ending coverage; the seven chord-voicing tests
   (`chord_branch_tests.cpp:262-346`); the catalogue's root-movement check that `harmonicvocabulary.h:71-101` promises
   (written if it does not exist); harpsichord read and chord track not read (`test_batch_analyze_B1.py`); chord kinds
   named alike by program and grader; the key menu agrees with the reading; BWV 227.7 bar 9. Each keeps its assertion;
   one that fails on the present analysis is marked a known failure and listed, never loosened.
2. The Corelli cadence test (`notationimplode_tests.cpp:1740-1788`) is saved with the human answer (half cadence bar 8;
   authentic cadences bars 13, 21, 30, 39), not its present expectation; skipped or known failure as the interim
   producers give, and listed.
3. The K. 279 key test (about `notationimplode_tests.cpp:765-780`) and OI-148's human-checked key tests
   (`notationinteraction_harmony_pinning_tests.cpp:211, :265`) run on the present analysis with their assertions
   unchanged (known failures where they fail). All twelve Tonicization tests stay as they are (§C9).
4. R's mark reader knows allargando, calando, lentando, morendo and smorzando, as the old code does (plan step 1 item
   5a; loss check §C2). If it does not at the start commit, M adds them to `notatedmarks.cpp` with a test in
   `notated_marks_tests.cpp`.

### P — kept scripts and tests that use deleted ones (loss check §C4; the inventory's E and F; the scripts named there and in run 13's report)

For each script and test of §C4 and the inventory's F and G.5, and the old options still called by `run_bach_preset.py`,
`test_batch_analyze_span_study.py`, `test_run_bach_preset_report.py`, `gen_term_inventory.py` and `tools/audit` scripts:
it goes with the old analysis, or it is changed to run without it; the choice and the reason are listed. P changes what
stays; what goes is only **marked** (`<scratchpad>/P/goes.txt`) and X removes it. A script whose only purpose is to fit
or measure the old analysis goes. Inventory L.6 (`analyze_diag20.py`, `diag_iter8_bir_false.py`) is decided here too.
In `run_bach_preset.py` only the legacy append flags go (removed by X); the
`ARM_*` constants and the manifest schema stay (`a8_rebaseline_measure.py`, `characterise_bir_false.py`). Evidence
scripts under `records/` are never edited. Run 13's report §5 (K's list) is the starting point: all of K's scripts
(the `tools/` files of commit `238c044f89`) go
except `run_dlc_baseline.py`; also `c1_gen_devbed.py`, `stage5_2_2b_evidence`/`_jointfit`/`_surface`, the
`stage5_2_2c`/`d` sweeps, the `--fixture` part of `hardening_battery.py`, `run_diag20_targeted.py`, `analyze_diag20.py`,
`refresh_divergence_20260424/corpus_sweep.py` and K's two test files; of `characterise_bir_false.py` only the main
default and the old case sets.

### S — what is worth keeping, saved before the deletion (records only, under `records/cc/reports/run14/saved/`; no code)

Each saved item: what it does in plain words, its rule and every constant, the code quoted whole with path, lines and
the start commit's hash, and why it was kept. S first checks what is already saved in the repository (plan §11, §12,
the loss check's and loss proof's files, `musical_mechanisms_reread_2026_12_25.md`) and writes only what is missing,
listing what it found already saved.
1. The harvest's four mechanisms in code X deletes (`records/cowork/audit_close_2026_12_21.md` §3 rows 1, 3, 6, 7): key
   area length as evidence; mode discrimination and style-conditioned priors; the snap of a mid-tuplet chord boundary to
   the tuplet's start; harmonic sequence recognition (say whether the kept catalogue holds it).
2. The texture classifier (`voiceleading/textureclassifier*`, loss check §C8): the definitions of its 20 quantities,
   their averages and spreads, the four sets of centre values, the three default limits, its study, and the tag as its
   git place. X deletes it only after this file exists (13:57).
3. The Jazz values' musical ideas, each marked **untested**, with its source lines (`git grep -n -i jazz` over the code X
   deletes).
4. The second check's additions (plan §12): repeated notes in passing motion, closes whose leading tone does not rise,
   and the exact major and relative-minor note sets (R12-01 cites only a deleted file).
5. OI-192's list: point to the loss proof's `old_right_present_wrong_places.csv` (3,878 places) as the list; no new pass.
6. Every value the loss check names (`records/cowork/fix_plan/loss_check_2026_12_25/`, the complete
   `all_named_values_2026_12_25.csv`, 1,435 values) is present in the repository; if the CSV is missing, S says so and
   the deletion waits (plan step 1 item 5a).
**Complete** when items 1 to 6 are written or found saved. X does not start otherwise.

### Q — the status bar: run 13's two faults, the held arrow key, the 13 tests, and a listing (independent of the deletion; `src/composing/composingconfiguration.cpp`, `src/composing/icomposinganalysisconfiguration.h`, `src/notation/internal/notationaccessibility.cpp` and `.h`, `src/notation/inotationaccessibility.h` if a method is added, a new key filter file beside the gate in `src/notation/internal/` with the `CMakeLists.txt` that lists it and the module file that installs it, `src/notation/tests/` and its `CMakeLists.txt`; item 5: a small passage driver and run 13's graders under `records/cc/reports/run14/Q/`, records only)

1. **Stale text (OI-493):** after a status-bar display setting changes (the four `show*InStatusBarChanged`,
   `analyzeForChordSymbols`, `analyzeForFunction`, `analysisAlternatives`), the text kept for the selected note is
   dropped and the note is read once, so the new text shows at once, as it did before run 13. Only that; nothing else
   about the display changes. A test changes a setting with a note
   selected and expects the new text without another selection.
2. **The two false comments (OI-492):** `composingconfiguration.cpp:194` ("the user has not chosen them yet") and
   `icomposinganalysisconfiguration.h:157-158` ("placeholders until the user has chosen them; nothing reads these
   settings yet") say instead that the status bar's passage request reads these settings, and that the values were
   ruled on 2026-12-25 at 11:58 and are provisional until step 7 (run 13's V1, `records/cc/reports/run13/V1_review.md`).
3. **The held arrow key (OI-495; ruling 19:19):** arrow keys reach the program as shortcuts, so the gate sees no key
   event. A small application-wide event filter in `src/notation/internal/`, beside the gate (installed as
   `applicationactioncontroller.cpp:46` installs its own), watches `KeyPress` **and** `ShortcutOverride` (both carry
   `isAutoRepeat()`): such an event with `isAutoRepeat()` true, for a key that is not a modifier, marks a change in
   progress, exactly as S's gate does for a drag; that key's `KeyRelease` with `isAutoRepeat()` false ends it, and so do
   focus leaving the score and the window losing activation; at the end a new method calls
   `NotationAccessibility::updateAccessibilityInfo()` (`notationaccessibility.cpp:233`) once. A single press reads as
   today. **No timer.** A test in `src/notation/tests/` sends a press, three auto-repeat events and a release, and counts
   one reading for the first press, none during the repeats and one after the release; another ends the state by focus
   loss. Release events with `isAutoRepeat()` true between repeats are ignored by the same rule. If the flag cannot be
   read reliably for shortcuts on Windows, Q holds item 3 and reports why, and does not guess.
4. **The 13 tests that depend on stored settings (OI-494):** each sets the settings it depends on (key mode and key
   certainty among them) before it runs, so that all 26 of `Notation_DecodeCacheTests` and `Notation_ImplodeTests` pass
   with no stored settings file and with one, and every assertion stays as it is. Each test restores what it set, so
   the stored file is never changed. A test that fails then on the
   program's defaults is a known failure, listed, never loosened.
5. **The 63 key changes (read only; OI-453):** find the 43 clicks where run 13's status bar turned a right local key
   wrong and the 20 it turned right by grading again with run 13's graders (`records/cc/reports/run13/S_graders_*.py`)
   on `S_answers.json` / `S_answers.differ.tsv`. For each, a small driver asks the passage reading for that click and
   lists from `BoundedSpanResult` (`jointboundedspan.h:232-248`): the steps taken, the ending (Settled, WholeScore,
   Limit, EmptyStep, NoEvents) and the span's bars; the whole score's key is the `before` text, so no whole-score run.
   Into `records/cc/reports/run14/Q_key_changes.md`, with counts per ending. Nothing is changed on account of it; step
   7's measurement takes it up.

### O — the crash when chord symbols are written where some already exist (OI-397; item 1 records only; item 2, ruled (a) 2026-12-26 10:23: `src/notation/internal/notationinteraction.cpp`, the file item 1 finds, `src/notation/tests/`)

1. **Find the cause, change nothing.** Run 13's crash came through `addHarmonicAnnotationsToSelection`
   (`notationcomposingbridge.cpp:1563`), not through the two loops OI-397 names: its driver
   (`records/cc/reports/run13/P_p_driver.inc:155-172`) removed the existing symbols first to avoid it. Run that driver
   path once without the removal, on Grieg op. 12 no. 1 and op. 43 no. 5 on the user's computer (they are not in the
   repository), under a debugger or with a stack trace, and write the faulting frame and its cause into
   `records/cc/reports/run14/O_cause.md`.
2. **The fix (the user's (a), 2026-12-26 10:23), only if item 1's cause is the suspected kind** (symbols removed from
   a container while it is being gone through) in that writing path: that place is fixed by collecting first and
   removing afterwards, as `notationimplodebridge.cpp:838` does, and so are the two loops of the same kind at
   `notationinteraction.cpp:8234` and `:8345`; a test writes a chord symbol, a Roman numeral and a Nashville number
   twice on one note and on a selection and expects one of each, and the Grieg run of item 1 no longer crashes. If the
   cause is of another kind, or item 1 cannot make the crash happen or find the faulting frame, nothing is changed: O
   holds item 2, and the report says what was found, for the user.

### X — the deletion (the inventory's files; `src/composing/`, `src/notation/`, `src/preferences/qml/MuseScore/Preferences/` and its model for the ruled preference items only, `tools/batch_analyze.cpp`, the scripts and tests P marks to go)

1. **What goes:** the inventory's A.1, A.2 (old parts only), B (the switch and the old branches in the four bridges,
   tuning's null-record fallback included), C (the unused third body, OI-284), D, E.2, F as P marked, G.1, G.2
   (old parts, **except the Tonicization test**: all twelve stay, loss check §C9), G.4 (fixtures that reset the switch),
   G.5's rows marked "goes" (its regressions checks 1-3 move; check 4 waits for step 3); the preset choice (J first item: the buttons, the 21 mode
   sliders, the 21 `composing/modePrior*` keys, `applyModePriorPreset`/`currentModePriorPreset`, `key/modepriorpresets`
   with its test); the "infer key and mode" checkbox and its key; the dead "X ped." block (`notationcomposingbridge.cpp`,
   about :1447-1475 at `c737f8e795`); the texture classifier with its test (after S item 2). The chord track's old note collection (W2 was
   committed, first check 3): `collectRegionTones`, `weightedPcView` and their helpers in
   `engravingbridge/regiontonecollector.*`, keeping W2's shared pedal-tail function; `NoteModel::build` stays.
   `NoteModel::extend` (`notemodel/note_model.*`) goes if no caller is left.
2. **What stays** (the inventory's I, read whole, and loss check §C6 and §C7): the interim cadence and pivot detectors
   and key-area producers (step 9), the chord-track key logic, the writers and their declarations (the chord-symbol
   formatter's declaration moved out of `chordanalyzer.h` first, OI-108), `chordvoicing`, `harmonicvocabulary`,
   `voiceleadingprofiles` and `voicelinearview` with `--dump-vl`, `metricweights`, the note model, R's mark reader, the
   record adapter, `jointboundedspan`, the note seam's record cache (step 2 removes it), the mode and scale tables, the
   staff rule, `groupKeyAreas`, `diatonicDegreeForRootPc`, `docs/scoring_model.md`, the shared test scores,
   `modeNameConfidenceThreshold`, `fallbackModeSuffix`, `minimumDisplayDurationBeats`, `minKeyStabilityBeats` and the
   status-bar and menu display settings (step 11), the batch tool's `--preset` (X moves its four preset **names** into
   `batch_analyze.cpp` as a plain list without values, since `modepriorpresets` is deleted), and everything M moved.
3. **The old boundary reader** (`phraseboundaryview`, inventory A.3) goes only if no staying code calls it (R's reader
   replaces it). The slicer goes only with it, **together with** the batch tool's `--validate-slices`, `slicer_tests`,
   and the validate parts of `test_batch_analyze_B2_2.py` and the B3 test; if the reader stays, all of these stay, and
   the report lists them.
4. **Stored settings:** a saved preset, mode-prior values, the checkbox's key and the switch key are no longer read;
   anyone who had chosen a preset gets the default. No migration code beyond that.
5. **The goldens:** the `"implode"`, `"keyAreas"` and `"tickLocal"` layers and `"annotation[].key"` go from
   `buildSnapshot` and the goldens; every other part of every golden is byte-identical to act 2's copy.
6. **Patches,** each building and passing the suite on its own: X-1 the batch tool's old modes and flags, and the scripts
   and tests P marked; X-2 the goldens' old layers; X-3 the switch, the old branches in the four bridges and tuning's
   fallback, with the fixtures (G.4) and the hook tests; X-4 the old modules and old parts of kept files with their
   tests; X-5 the unused third body; X-6 the settings, the preset choice, the checkbox, "X ped." and the texts that name
   the switch (`BUILD_AND_TEST.md`, `CLAUDE.md` block (A); `docs/rules/gate_and_preset_policy.md` is not edited and is
   listed for the gate rewrite); X-7 the texture classifier (after S item 2); X-8 the chord track's old note collection; X-9 the old boundary reader, the slicer and the parts item 3 names (only
   if item 3 allows).
7. **Search proof:** `git grep -n` over `src/` and `tools/` (outside `tools/audit/` and `records/`) for every deleted
   function, type, file name, flag and setting key (`<scratchpad>/X/deleted_names.txt`) and for `useJointNotationRecord`
   returns nothing but comments X lists.
