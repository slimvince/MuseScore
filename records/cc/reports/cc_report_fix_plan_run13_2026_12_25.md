# CC report: run 13 of the fix plan (2026-12-25 to 26)

Instruction: `records/cc/instructions/cc_instruction_fix_plan_run13_2026_12_25.md`. Evidence: `records/cc/reports/run13/`
(file names below are in that folder). Step 1 of 12, second part. **Nothing is held. No written note changed. The one change of
readings is the status bar's, which was ruled. This run deleted none of the old analysis, and MuseScore's commands still ask
for the whole score until step 2.**

## 1. First checks

- 2026-12-25T19:26:42+01:00; Python 3.11.9; 24 processors, so at most 20 used. All checks passed; act 1's 20 files had the named blobs.
- Start suite, 248.4 s: composing 1240; notation 77 run, 73 passed, 4 skipped; pipeline snapshots 14 run, 13 passed, 1 skipped
  (`G0_start_lines.md`). a8: 3100 of 3100, `OVERALL: PASS`, +0 / -0 (`G0_diff_start.txt`).
- Baselines on the start state: the joint pass (705 of 705 equal to run 12's), the fixed selection of 51 pieces, and the status bar's
  text for run 11's clicks.

## 2. Commits, proofs and what is held

| commit | subject | closes |
|---|---|---|
| `389a8fd3d5` | record: run 13 of the fix plan, act 1 | - |
| `7ebed41ca0` | build (run 13): the fixed selection of proof pieces | plan §14's selection |
| `156dba4134` | build (run 13, W2): the chord track and the regions take their tones from the notes of the analysis's own note model | W2 |
| `9054e612f0` | fix (run 13, S): the status bar reads the selected note's passage, and nothing while the score is being changed | S |
| `988697d2be` | fix (run 13, K): jointdecoder includes what it uses; the build list's order | OI-486 |
| `b1c7ac6d43` | fix (run 13, K): a denial directly before a slowing word is no slowing mark | OI-489, the slowing part |
| `238c044f89` | fix (run 13, K): the callers of the old analysis ask for it by its flag; the texts follow | OI-487, OI-488 |
| `6b51c75e5d` | fix (run 13, K): one request builds one note model | the coordinator's extra patch (§8) |
| `af57ada27c` | build (run 13, G): the passage guard fails on any read outside its bound | G |
| `42c06b751f` | fix (run 13, S): the selected note is read again after a change that signals before its command is closed | review V3's point 1 |
| `fb6dfb69b9` | fix (run 13, G): the guard's source check knows more ways into the score | reviews V1 and V2 |

Every commit was pushed at once, without force, and `HEAD` equaled `origin/master`. **Held: nothing.**

**Proof of each** (`act4_*.log`, `act4_*_suite.md`), on the state it landed on: the suite without a failure, and the 51 pieces byte for byte
equal to the start (written chords in both voicings, annotations, `batch_analyze` output). K's three commits were proved together, and so
were the two repairs.

| state | composing | notation run / passed / skipped | suite s | selection s |
|---|---|---|---|---|
| W2 | 1252 | 78 / 74 / 4 | 409.8 | 571 |
| S | 1252 | 85 / 81 / 4 | 329.7 | 503 |
| K | 1253 | 85 / 81 / 4 | 307.2 | 435 |
| one note model | 1254 | 85 / 81 / 4 | 329.4 | 459 |
| G | 1262 | 87 / 83 / 4 | 361.5 | 535 |
| repairs | 1262 | 88 / 84 / 4 | 295.2 | 420 |

Snapshots stayed 14 run, 13 passed, 1 skipped. No golden changed.

**The final pass, on `fb6dfb69b9`** (`final13b.log`): 705 of 705 joint outputs equal to the start; a8 16 of 16 files identical;
`robust_stop_diff` `OVERALL: PASS`, +0 / -0 (`G0_diff_end2.txt`); 17,644 corpus files and 11 goldens unchanged. The same pass on `af57ada27c`, before the
repairs, was equal too (`final13.log`).

**Tests that fail on the code before:** the guard's section case (`W2_before_composing_tests.txt`); S's 7 status-bar tests
(`S_test_before.txt`); K's tests (`K_*_before.txt`); the one-note-model case (`M_before_composing_tests.txt`); the repair's test
(`R_before_notation_tests.txt`). **Tests that pass before, and so prove nothing about the change alone:** `TheChordTrackWritesWhatSounds` (it fails on
run 12's held patch, `W2_held_notation_tests.txt`), S's Pin 3, and eight tests of the new tone function, which have no separate run on the code before.

**Pinned tests changed:** `SomethingShownDecodesAsBefore` (old: the first status-bar query makes one whole-score record and the second is served
from the cache; new: both make none, and the cache is tested through the note seam's other caller), Pin 3 (old: the whole-score record's symbol; new: that of the note's
own passage), and `NothingShownDoesNotDecode` (tightened: no passage request either). `notationimplode_tests.cpp` did not need a change: in the suite
its four places run on the old analysis. With the present analysis both readings agree at those 9 ticks; over all notes of the two scores 25 of 199
differ (`S_places.tsv`).

## 3. The chord track's one source (W2)

- **One source.** The record hands over every note of the note model the analysis built, the upbeat's included, and one function makes the tones of
  each region and each chord-track stretch from them. On the present path the chord track no longer calls `collectRegionTones`, and neither it nor
  annotation builds a whole-score note model of its own. The pedal's tail is one function that the old helper and the record both call; the pedal marks come from the
  reader of notated marks. A tie across a gap in a voice sounds through the gap.
- **Written notes, both voicings:** 0 of 16,610 written chords changed on the 38 scores, in each voicing, and 0 of 24,760 on all 51. Chord symbols and
  numerals: 0 of 44,124 texts changed. Annotations: 0 of 68,672. Region bounds, keys, pitches and spellings: 0 of 10,441 regions. Review V1 recounted the chords.
- **Internal only:** the weights of the tones differ in 9,632 of 10,441 regions, and the bass mark in 234. Nothing written uses them.
- **Not tested:** a staff that becomes a drum set under a held pedal.

## 4. The status bar (S)

**The request.** With the present analysis on (the default), selecting a note analyzes the ticks the note is written for and grows them by
the ruled settings: stop test A, 1 bar, E1, at most 16 bars on each side (the registered limit changed from 32 to 16). It never asks for the whole score, and nothing is
cached; only the text on display is kept while that note stays selected and the score is unchanged.

**While the score is being changed** nothing is analyzed and no chord or key is shown: dragging or any other open command, note input, text
editing, a grip in hand. When the change ends, the note is read once. The tests count the requests: none in six moves of a drag, one reading after it; the same
for three entered notes, text editing and a grip.

**Answers** on run 11's clicks, 7,386 asked (for 10 of the 7,396 the test program found no note). Intervals are 95 % over pieces. (i) is the chorales, (ii) the
other scores with human analyses, (iii) the 23 large scores, which have none. From `S_answers.md`; V3 recounted the counts and the precision at the click.

| | (i) 2,528 clicks | (ii) 4,674 | (iii) 184 |
|---|---|---|---|
| any text changed, scores included | 1.62 % | 15.06 % | 57.07 % |
| first chord or key changed | 1.31 % | 13.33 % | 57.07 % |
| the same, clicks with a chord both times | 1.31 % | 5.14 % | 3.75 % |
| no chord shown, before and after | 0 and 0 | 416 and 12 | 104 and 2 |
| a chord lost | 0 | 0 | 0 |

| right at the click | before | after | difference | right to wrong, wrong to right |
|---|---|---|---|---|
| (i) root | 84.18 | 84.18 | 0.00 [-0.12, 0.12] | 2, 2 |
| (i) local key | 85.21 | 85.21 | 0.00 [-0.36, 0.36] | 11, 11 |
| (ii) root | 61.79 | 61.98 | +0.19 [-0.12, 0.49] | 15, 23 |
| (ii) local key | 63.88 | 63.34 | **-0.54 [-0.93, -0.14]** | 43, 20 |

The table is for clicks with a chord both times. Over the whole note, the (ii) local key difference is -0.70 [-1.68, 0.12]. The key grading of
(ii) is marked "not established" in its own code (V3). The 404 clicks in (ii) that show a chord only now are right in 59.16 % (root) and 59.65 % (local key).
Numerals come from run 11's stored readings, not from the text: (i) +0.58 [0.05, 1.13], (ii) +0.29 [-0.51, 1.09].

**First click, alone on the computer** (`S_timing_table.md`, median of 3, on the final state; the Mass before is 1 call):

| | before | after |
|---|---|---|
| the 14 ordinary scores | 2.1 to 33.9 s | 0.3 to 3.5 s |
| the Mass, part 1, 1,043 bars | 888.5 s | 3.8 s |

Every one of the 15 is faster, by 1.6 to 29 times on the ordinary scores. The predicted "under about 1 s" holds for only 4 of the 14.
Each new selection now takes such a time; before, later clicks in the same score were served from the stored whole-score answer.

## 5. K and G

**K.** All four items done; `gen_governing_surface_split.py --check` and the launcher tests pass on master.
- **For the deletion in run 14:** all of K's scripts but `run_dlc_baseline.py`; `c1_gen_devbed.py`; `stage5_2_2b_evidence.py`, `_jointfit.py` and
  `_surface.py`; `stage5_2_2c_sweep.py` and `stage5_2_2d_sweep.py`; the `--fixture` part of `hardening_battery.py`; the already dead `run_diag20_targeted.py`,
  `analyze_diag20.py` and `refresh_divergence_20260424/corpus_sweep.py` (still without the flag, its modes no longer exist); K's two test files. Of `characterise_bir_false.py` only its
  main default and old case sets go; the module stays.
- **They now stop with an error, not a mixed figure:** the stage 5 sweeps. The retired batch-stop commands write to `C:/tmp/legacy_corpus/<preset>`.
  `run_dlc_baseline.py` now deletes earlier outputs in its git-ignored folder.
- **Listed, not edited:** evidence scripts that would now be refused (`run9/R_legacy_dump.py`, `run10/R_flag_dumps.py`, `run10/B1_prove_b1_1.py`,
  `audit_p4/p4_run_closing.py`), and the ratified text at `docs/rules/gate_and_preset_policy.md:44-45`.
- `characterise_bir_false.py`'s default is listed, not switched, because a pinned expectation would change. The fermata part of OI-489 stays with step 4. The denial rule sees
  only a word directly before the slowing word.

**G.** Bars and segments are found through shared functions that record themselves, so a new walk needs no listing. The bound of each growth step is its bars, the bar before
and the downbeat of the bar after. **Read outside it, counted by the test:** ties followed back and ahead, entries of the time-signature map, the first and last bar, a line's stored
ends, the pedal look-back (4 whole notes before the passage at most, by whole bars), and the beat of a note sounding in. The most in one status-bar step: 3 bars with
time-signature entries, 2 ends of the score, 2 notes back, 1 ahead, 1 line, 7 onsets under a pedal. All 16 deliberate faults are caught (`G2_mutants_summary.txt`; number 11, a raw walk,
only by the source check, `G2_mutants_m11_composing.txt`). Growth to 16 bars is tested with a stand-in analysis.
- **Seen only because they are listed:** ties followed inside the engraving code, a line's ends, the two loops over the time-signature map (read about 4 times
  a step), key signatures, segments inside a measure, the beat lookup in `metricweights.cpp`.
- **Not seen:** the engraving code's line index, which it rebuilds from every line of the score after a line changed (normally at layout, before the
  click; not measured); staff and part lists; one bar or segment looked at past the end of a walk; raw walks in files the source check does not scan, such as
  the notation bridges. The source check searches text, so another spelling can escape it.
- **Not bounded yet:** the chord track, annotation and tuning still ask for the whole score's record (step 2). The new chord-track test checks only that notes and marks are read once.

## 6. Whole-score runs

`S6_whole_score_runs.tsv` lists those that left a timed log; the sessions' other runs in the worktrees of W2 and S are not all in it.

| part | wall | cores |
|---|---|---|
| five worktree builds and the joint baseline, together | 878 s; the joint baseline 874.9 s | 8 for the baseline, the builds beside it |
| status-bar baseline, 925 jobs | 3,987 s | 15.1 |
| selection baseline (two superseded runs before it: 372 s and 182 s) | 442 s | 15.2 |
| six proofs on master's state, suite and selection at once | 495 to 689 s each, with the build | up to 20; the selection 9.9 |
| final pass, before the repairs and after | 782.5 and 634.7 s | up to 19 and 20 |
| timing, alone | 26 min | 1 |

No Jazz, Default or old-analysis pass was run.

## 7. Reviews

`V1_review.md`, `V2_review.md`, `V3_review.md`. Nothing was reverted. First-kind points:
1. **V3: after some finished changes the note was not read again** (the Properties panel, concert pitch, the harp pedal popup). New with S. **Repaired**, with a test that failed before.
2. **V3: 10 clicks without a note were counted as "no chord".** Corrected; the first count is `S_answers_first_count.md`.
3. **V1: comments that S made false.** Four corrected. **Two remain**, in files this run may not change: `composingconfiguration.cpp:194` and `icomposinganalysisconfiguration.h:157-158`.
4. **V2: the guard's source check claimed more than it tested.** Widened, its limits written down, the pedal exception narrowed, and a score with split bars added.

Second kind, left as they are: after a display setting changes, the selected note keeps its old text until another note is selected or the
score is edited; each growth step builds its note model anew over its whole span; the status bar reads back under a pedal for tones it does not use;
`recordTones` scans the record's notes from the first one for every region.

## 8. Departures

1. **The coordinator's choices, not the user's:**
   - W2 also changed `jointfactadapter.cpp`, `.h` and `jointnotationproducer.cpp`. A test shows that the decode reads none of the added notes.
   - The guard allows two more reads outside the passage: the later notes of a tie that starts in it, and the end stored in a line that overlaps it. No bar outside is walked for
     either, and the test fails if more notes are read ahead than the ties account for. The decode does not use the ending such a tie gives; verified at the code: the ending is made
     in `note_model.cpp`, the decode's notes take the written length instead, and `jointnotationproducer.cpp:87-88` attaches the sounding notes only after the decode's input is fixed.
   - One extra patch so that a request builds one note model.
2. The pieces started before the last two baselines were complete. The selection baseline was taken again with the final driver. A fifth worktree carried the driver.
3. W2's 38 scores were compared inside the selection run, with a new driver that first removes a score's own chord symbols (§9, the crash).
4. The reviews ran during the final pass and before the timing, and the final pass was run again after the repairs.
5. W2 briefly exceeded the load limit about 20:28.
6. V3's review found the count error in S's figures; the grading script was corrected and run again.

## 9. For the user

**The chord track now has one source of notes, the analysis's own.** Not one written note changed, in either voicing, in 51 scores with 24,760 written chords, pedaled music
included.

**The status bar no longer reads the whole score when you click a note.** The first click in the B minor Mass took almost 15 minutes and now takes about 4
seconds. In ordinary scores it took 2 to 34 seconds and now takes 0.3 to 3.5 seconds. That is still slow for a click, and it is now the time for every newly selected note, since nothing is stored.

**While you change the score, nothing is analyzed**, as you decided: dragging, entering notes, editing text, moving a handle. The chord and key disappear meanwhile and come back once,
when the change is finished.
- Holding an arrow key, or a number field in the Properties panel, counts as many small finished changes, so the note is read after each. The program cannot tell this from separate presses. Say if you want
  that to wait too.
- Dragging a symbol from a palette over the score, and playing notes on a MIDI keyboard outside note input, are not recognized as a change in progress.

**What the status bar says has changed in some places.** In chorales about 1 click in 75 shows another chord or key, and it is right as often as before. In the other scores with human
analyses, 404 clicks that showed no chord now show one, right about 6 times in 10. Where there was already a chord, the chord's root is right as often as before, but the key is
right slightly less often: 63.3 % instead of 63.9 %. No click lost its chord.

**Two small things you may notice.** If you change what the status bar shows, the selected note keeps its old text until you select another note or edit. And where there is no reading, it says "key:
C maj", which is a default and not a finding; that is old. I tested through the program's own objects, not by hand in the running program.

**The analysis reads outside a passage** only what §5 lists, and never walks the rest of the score. The commands for the chord track, annotation and tuning still ask for the whole
score until step 2.

**A crash that was known only as a risk has now been seen (OI-397):** writing a chord symbol where the score already has one crashed on Grieg op. 12 no. 1 and op. 43 no. 5. It is older than this run and was not
touched.

**Proposed changes to the open items (not written):** close OI-486, OI-487 and OI-488; OI-489: the slowing part done; OI-206: the status bar done, the commands left for step 2; OI-445: the chord track's and the
regions' own whole-score collections are gone from the present path; OI-397: seen, with the two pieces. New: the two false comments (§7), the old text after a display setting changes, and the notation tests'
dependence on a stored settings file (without it 13 tests fail, on the start state too, `S_base_no_settings_file.txt`).

**Files on the computer that this run left alone:** the modified `tools/audit/claude_md_finer_archive.json`, run 12's two strays, and untracked files under `scratch_artifacts/`, `Claude outputs/`,
`Codex research inventory/`, `docs/research_papers/` and `external resarch summary/`.
