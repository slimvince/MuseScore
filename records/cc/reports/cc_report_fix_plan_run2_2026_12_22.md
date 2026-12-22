# Report: run 2 of the fix plan — the register's new rows, run 1's three follow-ups, and the When in Rome alignment repair measured under its new protocol (not re-baselined)

> Claude Code (Opus, `claude-opus-5-5`), 2026-12-22, 01:01 to about 02:05. Instruction:
> `records/cc/instructions/cc_instruction_fix_plan_run2_2026_12_22.md` (blob `7a69ef2630656c62dabc7e768e237c42f79c9449`).
> Phase 5 of 5 (the fix plan); group 1 of 5 with run 1's follow-ups; run 2; paste 1 of 1.
> **Seven pieces: six committed, none held; G3 built and checked, not committed (as the instruction says), and its
> check 3 does not hold — a stop for the user under the protocol.** Nothing was re-baselined, no golden refreshed, no
> snapshot folder made, no open-items status, `STATUS.md` entry or decisions entry written. G3's table and checks are
> quoted verbatim from the files that produced them (#17f); every file is in `records/cc/reports/run2_g3/`.

## 1. First checks and the start state

| Check | Result |
|---|---|
| 0 | `date -Iseconds` 2026-12-22T01:01:04+01:00, exit 0; `python --version` Python 3.14.3, exit 0 |
| 1 | the banner records the fresh reader's check (the only `PENDING` in the file is check 1's own text); `## 4. The pieces' briefs` is line 277 |
| 2 | `HEAD` = `origin/master` = `5a3209a31a531a07f05c991005d72177cb86c156`, subject `report: run 1 of the fix plan (grader fixes and decode-cost fixes)` — **the start commit** |
| 3 | `size_cap_check.py` exit 0 (`SIZE CAPS: PASS`); `upstream_push_disabled_check.py` exit 0 |
| 4 | `git hash-object -w` on the instruction: `7a69ef2630656c62dabc7e768e237c42f79c9449` |
| 5 | all 28 blobs of the table equal on disk, each by its own `git hash-object` call |
| 6 | `git ls-files -m`: exactly the table's 18 `modified` paths and `tools/audit/claude_md_finer_archive.json`; untracked under the named roots: the instruction, the table's 10 `new` paths, the two run-1 strays. `register_lint.py` exit 0 (404 row IDs); `index_status_lint.py --check` exit 0; `open_items_split_check.py` exit 0, last line `OVERALL PASS …`, `register_check.json` still `b9cf7343…`; `gen_nongating_apparatus_rows.py --check` exit 0 |
| 7 | `NUMBER_OF_PROCESSORS` 24, so **K = 8** |
| 8 | the four targets built (`ninja: no work to do.`, exit 0); the suite green — the start lines below |
| 9 | 17,644 `tools/corpus/*/*.ours.json` hashed into `G0/ours_hashes_start.json`; a8 exit 0; `robust_stop_diff.py` exit 0, last line `OVERALL: PASS (hard stop = class-(b) duration non-increase + WiR coverage non-shrink, all presets)`, runs +0/−0 on every preset. Against the committed `summary.json` exactly six leaves differ: `key_disagree` 979,680 → 960,960 and `quality_disagree` 92,400 → 111,120 on each preset (run 1's M3, 18,720 ticks), as expected |

**The start lines** (the suite: `composing_tests`, `notation_tests`, `pipeline_snapshot_tests` as 8 shards, the
regression script, the two Python runs), equal to run 1's on every run:

- composing: `1187 tests from 101 test suites ran`, `PASSED 1187`
- notation: `74 tests from 10 test suites ran`, `PASSED 70`, `SKIPPED 4`
- snapshot (sum of 8 shards): 14 ran, 13 passed, 1 skipped
- regression: `batch_analyze regressions passed`
- `tools/tests`: `Ran 178 tests`, `OK`
- `test_dcml_parser.py`: `Ran 4 tests`, `OK`

**Lines added to the suite in this run** (the session ran them with the suite from R2 and R3 on):

- `python tools/test_batch_analyze_joint_empty_analysis.py --batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .` (R2)
- `python tools/test_batch_analyze_reference_writers.py --batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .` (R3)

## 2. The commits

| Act / piece | Commit | Subject begins |
|---|---|---|
| start | `5a3209a31a531a07f05c991005d72177cb86c156` | report: run 1 of the fix plan … |
| act 1, the landing | `9ef945513f3d019d1544f54780946719ceb34eea` | record: run 1's rulings (2026-12-21 23:37), the gate protocol … |
| G2 | `2b0356d1b6d10b9f68d72bd9c89cca2c1ba61aa3` | tools (run 2, G2): robust_stop_diff.py's declared grader-change mode |
| R1 | `892f46db6a96d9799b9dc10dc848a5d0a6094c9c` | fix (run 2, R1): one note-seam lookup, not two (OI-400) |
| R2 | `17543b70fbe5a23e66c3d18951e70a4e66634fb4` | fix (run 2, R2): an empty joint analysis fails loudly (H-7.5-38, OI-388) |
| R3 | `c1deedf4f8a23f27e8d9e93e817efdac87d16383` | fix (run 2, R3): a re-runnable test for the five batch_analyze reference writers (OI-404) |
| G1a | `3746d648e7b176f033900777f959a73844493fd6` | tools (run 2, G1a): the first 20 When in Rome readers read through load_wir_regions (#6) |
| G1b | `027422db06bb7a815dd87c9523f6d84b7d59bf3d` | tools (run 2, G1b): the last 15 When in Rome readers read through load_wir_regions (#6) |
| G3 | not committed | its patch: `records/cc/reports/run2_g3/G3.patch` (sha256 `b1571c0a…`), against `027422db06` |

The landing staged exactly the table's 28 paths and the instruction (`git diff --cached --stat`: 29 files). Each
commit was pushed at once and `git rev-parse HEAD` equalled `git rev-parse origin/master` after each. **G3's parent**
is `027422db06` (every other piece committed, none held).

## 3. The pieces

Counts in "proof" are the suite's lines after the piece was applied. Every patch applied with `git apply --3way`
with no conflict line; `git apply --numstat` and `changed_paths.py` named only the piece's files. For every before
and after command, the listing of `tools/corpus/` and `tools/reports/` (50,372 files, sizes and modification times)
was equal before and after, and `changed_paths.py` showed no other change.

### G2 — the gate tool's declared grader-change mode: **committed** (`2b0356d1b6`)

- **Taken first:** it returned first and touches none of R1–R3's files (`tools/robust_stop_diff.py` and a new test).
- **Change:** `--grader-change` prints a first line naming the protocol and saying the duration rule was not applied
  and why; per preset a `SCORED DURATION` line (reference from the manifest's `scored_dur`/`unscored_dur`, candidate
  from `agg`), the class-(b) line as `REPORTED … NOT JUDGED (grader change)`; the run-level set-diff, class-(a), key,
  parse-failure and source-drift lines as today; the exit depends only on coverage non-shrink and reference
  consistency. Without the flag nothing changes. New test `tools/tests/test_robust_stop_diff_grader_change.py` (6 tests).
- **Expected effect, written before:** without the flag, the same output and exit byte for byte; with it, as above.
- **Proof:** own `Ran 6 tests … OK`; `tools/tests` `Ran 184 tests … OK` (178 + 6); `test_dcml_parser` 4 OK; a8 at the
  piece: all 16 files identical to `G0/a8_start`; `robust_stop_diff.py --candidate G2/a8` (no flag): output
  byte-identical to `G0/diff_start.txt`, exit 0 both.
- **Notes:** the piece also checked the landing's own copy of the tool against the new one on five made-up cases and
  on the committed reference against itself (no-flag output identical). Its two worktree-only test errors (the CRLF
  fixture in `test_metric_scripts`, the missing `tools/dcml/`) do not occur in the main tree.

### R1 — one note-seam lookup, not two (OI-400): **committed** (`892f46db6a`)

- **Change:** `buildNoteContextFromRecord` leaves `notationcomposingbridge.cpp`'s anonymous namespace for
  `mu::notation` and is declared in `notationcomposingbridge.h` (with a forward declaration of
  `joint::NotationRecord`); `noteContextFromHeldRecord` (`notationtuningbridge.cpp`) keeps the null-score and
  `ChordRest` guards, calls it, returns false on an empty context, else `chordResults.front()`, `keyFifths`,
  `keyMode`. The `jointdecoder.h` include P1 added only for `ChordCache` is removed.
- **The premise, checked at the code by the session before applying:** the shared function sets `keyFifths`/`keyMode`
  from `region.keyModeResult` and puts `region.chordResult` first (`notationcomposingbridge.cpp:589-617` at the
  landing) — the two functions differed only in the guards and the alternatives. No STOP.
- **Expected effect, written before:** no behavior change; the split capture identical in every field; the
  produce-count and parity tests pass; no golden moves; run time within noise.
- **Proof:** build exit 0; suite: composing 1187, notation 74/70/4, snapshot 14/13/1 (no golden moved), regressions
  passed, Python 184 and 4; `Notation_TuningProduceCountTests.*` 3 PASSED; the split capture
  (`DISABLED_EmitTuningOffsets`, before on the build at `2b0356d1b6`, after on R1's) — `IDENTICAL: every line, every
  field` (5,143 lines: 22 calls, 5,119 notes).
- **Run time** (each capture alone): 342,661 ms before, 292,974 ms after. Per score-pass the differences go both ways
  (Chopin op. 30/2 split off 11,117 → 15,849; Mozart K279 split off 41,700 → 29,111): copying the alternatives into
  the context shows no cost above the run-to-run variation.
- **Notes (the piece's):** `ARCHITECTURE.md:4962-4963, 4974` still say the tuning bridge calls
  `analyzeNoteHarmonicContext`; `tools/notation_seams/gen_callpath_facts.py:67` and `partition_completeness.json:31`
  cite line numbers in `notationcomposingbridge.cpp` that were already stale at the landing (#10; not edited).

### R2 — an empty joint analysis fails loudly (H-7.5-38, OI-388): **committed** (`17543b70fb`)

- **Change:** `writeJointInferenceJson` returns the regions written; `runJointInference` writes its output exactly
  as before, then returns `kExitJointEmptyAnalysis = 3` (0, 1 and 2 already used) with one stderr line
  `joint-inference: EMPTY ANALYSIS for <stem>: <reason>` when the adapter failed, the decode is not complete, or no
  region was written (the first reason that holds). The former `adapter failed` stderr line is folded into that one
  line (a wording change the brief does not name). `--help` and the comment updated. New test
  `tools/test_batch_analyze_joint_empty_analysis.py` (a no-notes MusicXML score written into a temporary folder; a
  chorale).
- **The brief's "score the adapter cannot extract" does not exist on this path** (the piece's reading):
  `buildAdapterFacts` fails only on a null score and `main` exits 1 on a score that does not load, so the test uses
  the smallest empty case, a score with no notes (decode not complete, 0 events). The `!fx.ok` branch is kept as a guard.
- **Callers of `--joint-inference`** (`git grep`): `tools/run_bach_preset.py` counts a non-zero exit as FAILED,
  keeps the file without a fingerprint, writes `complete=false` and exits 1 ("CORPUS INCOMPLETE");
  `tools/audit/gen_oi357_production_arm_run.py:149` counts it as failed. a8's `empty_ours` is 0, so no corpus regen
  of the gate corpora changes. No caller newly fails on the gate corpora.
- **Expected effect, written before:** the new test fails before (`no-notes: exit 0 != 3`, the piece's
  `before_test_run.txt`) and passes after; the chorale exit 0, bytes unchanged; Butterworth and Holst exit 3 with the
  output bytes unchanged.
- **Before runs (act 4 step 0, on R1's build):** Butterworth exit 0, Holst exit 0, both stderr empty.
- **Proof:** build exit 0; suite unchanged (composing 1187, notation 74/70/4, snapshot 14/13/1, regressions passed,
  Python 184 and 4); the new test `batch_analyze --joint-inference empty-analysis checks passed`, exit 0; bwv227.7
  exit 0, output sha256 `1c7ca68b…af9a237` equal to `tools/corpus/baroque/bwv227.7.ours.json`; **Butterworth exit 3**
  (`the decode is not complete (1100 events; no state reaches the end of the piece)`), **Holst exit 3** (1743 events);
  both outputs byte-identical before and after (sha256 `974317a994e60e2f…`, `6bca3424abfb5b1c…`, run 1's prefixes).
- **Notes (the piece's):** `--help` still says the tables and weights are "read from `<artifact-dir>`" and "notation
  stays legacy" (both false at HEAD; also the `jointInferenceDir` comment and `run_bach_preset.py:463`) — not edited.

### R3 — a re-runnable test for M5's five C++ writers (OI-404): **committed** (`c1deedf4f8`)

- **Change:** new `tools/test_batch_analyze_reference_writers.py` (292 lines). For each of the five options, on
  bwv323 with every input present: refuses without `--update-reference` (non-zero exit, `REFUSED`, the file
  byte-identical); with the flag in a one-commit scratch repository, the file rewritten, `head_at_run` equal to that
  HEAD and `tree_clean_at_run` true; outside a repository both null; and, beyond the brief, a modified tracked file
  gives `tree_clean_at_run` false. Writes only in a temporary folder outside the repository
  (`GIT_CEILING_DIRECTORIES` set; global and system git settings off).
- **Would it fail on the code before M5:** shown by reading `git show bdaf218e85^:tools/batch_analyze.cpp` — the five
  drivers write unconditionally (`std::ofstream` at 4048, 4216, 4350, 4487, 4640) and carry no stamp; all 16 checks
  would fail. Not run on an old binary (that needs a build).
- **Expected effect, written before:** 16 PASS lines and `batch_analyze reference writers: PASS`, exit 0; no other
  count moves.
- **Proof:** build `ninja: no work to do.`; suite unchanged (composing 1187, notation 74/70/4, snapshot 14/13/1,
  regressions passed, R2's test passed, Python 184 and 4); the new test: 16 `PASS` lines, `batch_analyze reference
  writers: PASS`, exit 0.
- **Notes:** M5's proof script was not gone (run 1's scratchpad still held it); the piece read it for reference.
  The exit code of a run with the flag is printed, not asserted.

### G1a — the first 20 When in Rome readers through the shared loader: **committed** (`3746d648e7`)

- **Population:** `git grep -l "parse_rntxt_file" 9ef945513f -- 'tools/*.py' …` gives 39 files; the four comment-only
  ones unchanged and listed (`a8_rebaseline_measure.py`, `c1_reliability.py`, `classify_key_disagreement.py`,
  `oracle_root_metric.py`); of the 35, G1a takes the first 20 sorted.
- **Change:** every call `parse_rntxt_file(wir_path)` → `load_wir_regions(<base>, stem)` in the 20 files; docstrings
  naming the loader updated in four. **One call left on the raw parse, with a comment:**
  `cc_layer3_keymode_baseline.b_score_corpus` (its music21 second source reads the same file untransposed; correcting
  one side would break its two-parser concurrence on the 12 transposed stems).
- **Expected effect, written before** (the piece's table, from its own runs on the main tree's data): only the 12
  transposed stems move; the figures below.
- **Before and after (run by the session from the main tree, writing only to the scratchpad):**

| Script | Before | After |
|---|---|---|
| `compare_rn --wir-bach` (each preset) | rn_agree 8216, root_agree 9912, exact 6550, partial 1666, key_disagree 1514, root_err 3140 (of 13052) | 8582, 10344, 6864, 1718, 1580, 2708 |
| `analyze_inversion_errors` (each preset) | genuine 683 (bassIsRoot 185 / 498) | 713 (198 / 515) |
| `cc_layer3_keymode_baseline --legacy-audit` | direct 9784, stable 6125 | 10189, 6357 |
| `cc_layer3_keymode_baseline` (Increment-B) | — | identical |
| `cc_layer3_sweep_grade` | baroque 60.83 % (3796/6240), jazz 57.42 % (3583) | 63.0 % (3931), 59.62 % (3720) |
| `cc_layer4_chord_baseline` | — | identical |
| `cc_e0_fullspine_measure` | legacy root 75.9 %, chain 54.1 % | 79.3 %, 56.3 % |
| `cc_stepM_l5_measure` | legacy rn 5452 / 5109 / 5437, L5 5703 / 5296 / 5672 | 5681 / 5323 / 5673, 5950 / 5519 / 5922 |

- **Proof:** the piece's tests `Ran 119 tests … OK` in the main tree (the worktree's one CONTAMINATION error does not
  occur here); `tools/tests` 184 OK; `test_dcml_parser` 4 OK; a8 at the piece identical to the start on all 16 files.
- **Not run, and why** (the piece's list): ten scripts read the flat `tools/corpus/*.ours.json`, which holds no file
  since the corpus was split into preset folders (`analyze_bir_true_iter19`, `analyze_iter90_regressions`,
  `compare_gatej`, `compare_inversion_regressions`, the six `diag_*`); `analyze_wrong_root_iter90` writes a fixed
  path in the tree; `cc_eg2_probe` needs a `<rebuilt-root>/<preset>` layout and its report records no command.
- **Readers outside the population** (the piece's finding): `cc_layer3_keymode_baseline.m21_local_index` and
  `cc_layer4_chord_baseline.m21_chordtone_index` read When in Rome files through music21, not `parse_rntxt_file`, so
  the ruling's search does not reach them; `cc_layer4`'s ground truth stays uncorrected on the 12 stems.

### G1b — the last 15 When in Rome readers through the shared loader: **committed** (`027422db06`)

- **Change:** files 21–35 of the ruling's 35; every call → `load_wir_regions(<base>, stem)` (`theta_fit.py` two; the
  `stage5_2_2b_evidence.py` docstring names the loader). Every `find_wir_file` presence check stays (so
  `run_validation.compare_files`'s `dcml_regions is not None` is unchanged). No call left on the raw parse.
- **Expected effect, written before** (`G1b/expected_effect_before_measuring.md`): only the 12 transposed stems move.
- **Before and after (the session, from the main tree):** `rerun_dcml_comparison.py` (Bach chorales):
  beat-snap root_agree 9420 → 9834 of 11952 (78.8 → 82.3 %), time-overlap 9912 → 10344 of 13052 (75.9 → 79.3 %).
  rn_agree unchanged.
- **Proof:** `tools/tests` 184 OK; `test_dcml_parser` 4 OK; a8 identical to the start on all 16 files.
- **Not run by the session, and why:** eleven scripts read the flat `tools/corpus/*.ours.json` (empty);
  `diff_iter90_*` also need `C:/tmp/pre_corpus` (absent); `iter58_diagnostic` overwrites a tracked file;
  `stage5_2_2b_evidence` regenerates the corpus and writes `tools/fit_ledgers`; `run_validation` runs `batch_analyze`;
  `theta_fit` reads `C:/tmp/c1`. The piece's own scratch runs of these (through an in-memory switch to the preset
  folders) found every changed row on one of the 12 stems (`dump_birfalse_cases`/`iter95 bir_false` 498 → 515;
  `iter95 bir_true`/`iter92`/`iter94_jazz` 185 → 198; `find_enharmonic_errors_temp` 115 → 123; `theta_fit` F-B harm
  809 → 833).
- **Notes (the piece's):** `iter94_birtrue_dump` crashes on the jazz corpus before and after (`TypeError` at line 70,
  `prev_bass`); all 15 scripts are named in committed records.

### G3 — the When in Rome alignment repair (OI-390, OI-184's pickup): **built and checked, not committed**

See §4 for the act; the patch is `records/cc/reports/run2_g3/G3.patch`.

- **The patch (19 files):** `tools/dcml_parser.py` (`load_wir_regions(wir_base, stem, score_root=None)` sets only
  `abs_tick`; new `find_score_file`, `score_written_measures`, `wir_bar_starts`, `music21_beat_offset`,
  `place_wir_labels`, `wir_placement_status`; the module comment declares the lasting separation, #23);
  `tools/a8_rebaseline_measure.py` (passes `score_root=corpus_root`; coverage gains `wir_placed_from_score`,
  `wir_not_placed_stems`, `wir_score_sha256`; unplaced stems to stderr); **`tools/compare_analyses.py` — comment-only**
  (two comments that said the When in Rome path never carries `abs_tick`; not named in the brief, a departure the
  commit run may drop); `tools/tests/fixtures/README.md`; new `tools/wir_placement_dump.py`,
  `tools/wir_placement_check.py`, `tools/tests/test_wir_placement.py` (14 tests), and
  `tools/tests/fixtures/wir_placement/` (six chorales' reduced first part and When in Rome file, about 62 KB:
  bwv10.7, bwv101.7, bwv113.8, bwv123.6, bwv276, bwv4.8). No old-placement switch; `measure_number` and `beat`
  untouched; nothing under `tools/robust_stop/`.
- **The first premise holds** (the piece's): each of the 326 graded stems has its score at
  `tools/corpus/<stem>.xml`, named by each `.ours.json`'s `"source"`; the corpus manifest carries no score sha256, so
  the premise rests on the source field and on M4's 13,060 of 13,060 regions re-derived from these scores. The When
  in Rome clone holds no scores.
- **Where the score is found:** `score_root` first (a8 passes its `--corpus-root`), then `tools/corpus`. **How bars
  are counted:** a first measure shorter than its meter is bar 0; consecutive written measures join into one bar only
  when they add to exactly one bar of the When in Rome file's meter; the `number` attribute is not read (in 21 graded
  scores it does not give When in Rome's count). Within the bar: music21's beat and pickup rules, re-implemented
  (the loader does not import music21; the test compares with music21). **A stem whose bars cannot be matched stays
  on the old placement whole** (15 stems, each named with its reason in every a8 run).
- **Expected effect, written before:** Cowork's (the brief): root 77.03 → about 83.22, RN 64.12 → about 69.35, key
  56.14 → about 56.42 and 78.42 → about 80.45, hard stop 1,817,280 → about 1,329,600, scored +107,040; about 838, 23
  and 233 labels moved. **The piece wrote no prediction of its own before building** (its statement; a departure).
- **a8 run time:** 8.3 s at the parent, 10.2 s with the patch (the session's single timed runs; the piece measured
  6.82 → 9.23 s). Each score is parsed once per process (cached by stem).

## 4. Act 5 — G3: the repair, its five checks, and the table

1. **The before, at the parent `027422db06`:** the `.ours.json` hashes (17,644) equal the start's
   (`ours_hashes_before.json`); a8 exit 0, all 16 files identical to the start's; the diff (no flag) identical to the
   start's, `OVERALL: PASS`; the placement dump (`python -I <scratchpad>/G3/wir_placement_dump.py --tools-dir tools`):
   `326 stems, 18418 labels (baroque); the three presets give the same ticks: yes`, exit 0.
2. **The patch applied** (`--3way`, no conflict; exactly its 19 files). `tools/tests` `Ran 198 tests … OK` (184 +
   14); `test_dcml_parser` 4 OK; G3's own `Ran 14 tests … OK`.
3. **The after:** hashes equal (`ours_hashes_after.json`, `cmp` exit 0); a8 exit 0; `robust_stop_diff.py --candidate
   G3/a8_after --grader-change` exit 0 (G2 committed, so the flag exists), last line `OVERALL: PASS (grader-change
   mode: judged = WiR coverage non-shrink + reference consistency, all presets; the class-(b) duration was reported,
   not judged; …)`; per preset: runs 4547 → 3696 (+388 / −1239), coverage 326 → 326, scored 8,300,640 → 8,402,880
   (+102,240), unscored 186,720 → 82,560, class (b) 1,817,280 → 1,309,680 (−507,600) NOT JUDGED, class (a) 89,040 →
   81,360. The dump: `placed from the score: 311 stems; on the measure-anchor placement: 15`, exit 0.
4. **The five checks** (`tools/wir_placement_check.py`, exit 1): checks 1, 2, 4 **held**; check 3 **NOT HELD**; the
   replica reproduces the a8 summaries before and after on every preset. Verbatim below.
5. **G3 not committed.** Its patch, `ticks_before.json`, `ticks_after.json`, the two dump logs, the checks' `.md`,
   `.json` and log, the three hash files (start, before, after), `diff_before.txt`, `diff_after.txt`, and from
   `a8_before/` and `a8_after/` the summaries, the four run lists per preset and the mappings (33 files) were copied
   into `records/cc/reports/run2_g3/`; then G3's four changed files restored with `git checkout HEAD --`, its 15 new
   files `git rm --cached` and removed (and the empty fixture folder); `git diff --cached --name-only` empty;
   `changed_paths.py` equal to before G3 but for the new `records/cc/reports/run2_g3/`. `tools/robust_stop/` untouched.

**Whether every check held: no.** Checks 1, 2 and 4 held with every difference explained. **Check 3 has 12
differences outside its expected ones**, all of them chorales the repair leaves on the old placement (not placed and
then wrong: none placed and unexplained). They are a stop for the user (#13, the protocol), with both placements label
by label in `wir_placement_checks.json` under `check3`. Among the expected ones, **bwv62.6** is placed by the repair
and differs from music21 on all 39 labels (the root sounds on 8 under the repair, 12 under music21) — weak evidence
either way, put to the user as a possibly misplaced piece.

### G3's five checks and table, verbatim (`records/cc/reports/run2_g3/wir_placement_checks.md`)

#### The five checks of the When in Rome alignment repair (OI-390)

Generated 2026-12-22T01:46:15+01:00 by `tools/wir_placement_check.py` (no number typed by hand). The protocol: block (A) of `docs/rules/gate_and_preset_policy.md`, the bullet that begins "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS".

##### Summary

- check 1 (our analysis did not change): **held**
- check 2 (every moved label accounted for): **held**
- check 4 (every moved run explained): **held**
- check 3 (music21's whole-file placement): **NOT HELD**
- the replica (per-chorale figures recomputed with a8's own primitives) reproduces the a8 summaries: baroque before yes / after yes, jazz before yes / after yes, default before yes / after yes

##### Check 1 — our analysis did not change

17644 `.ours.json` hashes compared; differing: 0.

##### Check 2 — every moved label accounted for

| cause | labels moved here | chorales here | M4 labels | M4 chorales |
|---|---|---|---|---|
| split bar | 806 | 149 | 838 | 156 |
| beat unit | 23 | 1 | 23 | 1 |
| pickup | 223 | 209 | 233 | 219 |
| other | 65 | 2 | — | — |
| UNEXPLAINED | 0 | 0 | — | — |
| all | 1117 | 227 | 1094 | — |

Chorales left on the old measure-anchor placement (no usable score; listed, not moved): 15.

- bwv110.7: the file's last measure (10) is not the score's last bar (11): the bar counts differ
- bwv112.5: the file's last measure (10) is not the score's last bar (14): the bar counts differ
- bwv140.7: labels in measures not among the score's bars: [18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]
- bwv190.7: the file's last measure (18) is not the score's last bar (32): the bar counts differ
- bwv20.7: the file's last measure (10) is not the score's last bar (16): the bar counts differ
- bwv227.1: the file's last measure (13) is not the score's last bar (19): the bar counts differ
- bwv244.40: the file's last measure (12) is not the score's last bar (16): the bar counts differ
- bwv245.40: the file's last measure (21) is not the score's last bar (28): the bar counts differ
- bwv277: the file's last measure (12) is not the score's last bar (16): the bar counts differ
- bwv279: the file's last measure (12) is not the score's last bar (16): the bar counts differ
- bwv324: labels in measures not among the score's bars: [10]
- bwv348: the file's last measure (12) is not the score's last bar (16): the bar counts differ
- bwv366: the file's last measure (16) is not the score's last bar (24): the bar counts differ
- bwv374: the file's last measure (19) is not the score's last bar (20): the bar counts differ
- bwv48.3: the file's last measure (10) is not the score's last bar (11): the bar counts differ

Per-chorale differences from M4's counts, each with its reason:

| cause | chorale | M4 | here | why |
|---|---|---|---|---|
| split bar | bwv140.7 | 1 | 0 | not placed from the score here (labels in measures not among the score's bars: [18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]); M4 corrected it |
| split bar | bwv261 | 2 | 0 | M4 renumbered the analysis's own bar grid (a count on the score's metrical grid); this placement counts the bars as When in Rome does, and the two differ from: bar 11 written 2 quarters (14), the score's meter 4/4 gives 4, the file's 2/4 (here 31 labels of this chorale are classed 'other') |
| split bar | bwv276 | 12 | 0 | M4 renumbered the analysis's own bar grid (a count on the score's metrical grid); this placement counts the bars as When in Rome does, and the two differ from: bar 20 written 5 quarters (20 + 21), the score's meter 4/4 gives 4, the file's 5/4 |
| split bar | bwv304 | 2 | 0 | M4 renumbered the analysis's own bar grid (a count on the score's metrical grid); this placement counts the bars as When in Rome does, and the two differ from: bar 8 written 5 quarters (8 + 9), the score's meter 4/4 gives 4, the file's 5/4 |
| split bar | bwv348 | 4 | 0 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| split bar | bwv374 | 2 | 0 | not placed from the score here (the file's last measure (19) is not the score's last bar (20): the bar counts differ); M4 corrected it |
| split bar | bwv4.8 | 10 | 5 | M4 renumbered the analysis's own bar grid (a count on the score's metrical grid); this placement counts the bars as When in Rome does, and the two differ from: bar 4 written 3 quarters (4), the score's meter 4/4 gives 4, the file's 4/4 (here 34 labels of this chorale are classed 'other') |
| split bar | bwv48.3 | 4 | 0 | not placed from the score here (the file's last measure (10) is not the score's last bar (11): the bar counts differ); M4 corrected it |
| pickup | bwv110.7 | 1 | 0 | not placed from the score here (the file's last measure (10) is not the score's last bar (11): the bar counts differ); M4 corrected it |
| pickup | bwv112.5 | 1 | 0 | not placed from the score here (the file's last measure (10) is not the score's last bar (14): the bar counts differ); M4 corrected it |
| pickup | bwv190.7 | 1 | 0 | not placed from the score here (the file's last measure (18) is not the score's last bar (32): the bar counts differ); M4 corrected it |
| pickup | bwv20.7 | 1 | 0 | not placed from the score here (the file's last measure (10) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| pickup | bwv245.40 | 1 | 0 | not placed from the score here (the file's last measure (21) is not the score's last bar (28): the bar counts differ); M4 corrected it |
| pickup | bwv277 | 1 | 0 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| pickup | bwv279 | 1 | 0 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| pickup | bwv348 | 1 | 0 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| pickup | bwv374 | 1 | 0 | not placed from the score here (the file's last measure (19) is not the score's last bar (20): the bar counts differ); M4 corrected it |
| pickup | bwv48.3 | 1 | 0 | not placed from the score here (the file's last measure (10) is not the score's last bar (11): the bar counts differ); M4 corrected it |

The figures against M4's "all three corrected" ones, chorale by chorale (baroque; ticks of duration, this placement minus M4; chorales not listed are equal on every figure):

| chorale | scored | root agree | RN agree | key home | key local | hard stop | why |
|---|---|---|---|---|---|---|---|
| bwv110.7 | -480 | -480 | +0 | +0 | +0 | +0 | not placed from the score here (the file's last measure (10) is not the score's last bar (11): the bar counts differ); M4 corrected it |
| bwv112.5 | -480 | -960 | -960 | -480 | -480 | +480 | not placed from the score here (the file's last measure (10) is not the score's last bar (14): the bar counts differ); M4 corrected it |
| bwv190.7 | -480 | -960 | -960 | -480 | -960 | +480 | not placed from the score here (the file's last measure (18) is not the score's last bar (32): the bar counts differ); M4 corrected it |
| bwv20.7 | -480 | -480 | -480 | -480 | -480 | +0 | not placed from the score here (the file's last measure (10) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| bwv245.40 | -480 | -480 | +0 | -480 | -480 | +0 | not placed from the score here (the file's last measure (21) is not the score's last bar (28): the bar counts differ); M4 corrected it |
| bwv261 | +0 | +11,040 | +11,040 | +0 | +7,680 | -11,040 | counted as When in Rome counts the bars, where M4 renumbered the analysis's grid: bar 11 written 2 quarters (14), the score's meter 4/4 gives 4, the file's 2/4 |
| bwv276 | +0 | +1,920 | +1,680 | +0 | +960 | -1,920 | counted as When in Rome counts the bars, where M4 renumbered the analysis's grid: bar 20 written 5 quarters (20 + 21), the score's meter 4/4 gives 4, the file's 5/4 |
| bwv277 | -480 | -480 | -480 | +0 | -480 | +0 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| bwv279 | -480 | -480 | -480 | +0 | -480 | +0 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| bwv348 | -480 | -960 | -480 | -480 | -480 | +480 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| bwv374 | -480 | -2,880 | -1,440 | -480 | -1,440 | +2,400 | not placed from the score here (the file's last measure (19) is not the score's last bar (20): the bar counts differ); M4 corrected it |
| bwv4.8 | +0 | +9,360 | +9,360 | +0 | +7,680 | -9,360 | counted as When in Rome counts the bars, where M4 renumbered the analysis's grid: bar 4 written 3 quarters (4), the score's meter 4/4 gives 4, the file's 4/4 |
| bwv48.3 | -480 | +960 | +960 | -480 | -480 | -1,440 | not placed from the score here (the file's last measure (10) is not the score's last bar (11): the bar counts differ); M4 corrected it |
| all | -4,800 | +15,120 | +17,760 | -3,360 | +10,560 | -19,920 | |

Labels classed 'other', by chorale:

- bwv261: 31 labels (shifts -1920×29, -960×2); the score writes a bar at or before this one with another length than its own meter, so the old anchors (the analysis's numbering, a count on the score's metrical grid) are off from there on: bar 11 written 2 quarters (14), the score's meter 4/4 gives 4, the file's 2/4
- bwv4.8: 34 labels (shifts -1920×29, -1440×5); the score writes a bar at or before this one with another length than its own meter, so the old anchors (the analysis's numbering, a count on the score's metrical grid) are off from there on: bar 4 written 3 quarters (4), the score's meter 4/4 gives 4, the file's 4/4

##### Check 3 — music21's whole-file placement

music21 9.9.1 (run 1's M4 used 9.9.1). Expected in advance: bwv261, bwv276, bwv304, bwv324, bwv4.8, bwv62.6, and repeats, skipped measures.

Root sounding at the label's tick (support, not proof): before 16,864 of 18,418, after 17,435 of 18,418 (M4: 16,864 before, 17,388 with its three corrections).

| chorale | labels differing / not in music21 / of | root sounds on the differing labels: grader / music21 | expected | explanation |
|---|---|---|---|---|
| bwv110.7 | 1 / 0 / 44 | 1 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (10) is not the score's last bar (11): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv112.5 | 1 / 0 / 52 | 0 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (10) is not the score's last bar (14): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv140.7 | 1 / 0 / 69 | 0 / 1 | no | the stem is on the old measure-anchor placement (labels in measures not among the score's bars: [18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]) — the grader does not place it from the score; both placements are for the user to rule |
| bwv190.7 | 1 / 0 / 59 | 0 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (18) is not the score's last bar (32): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv20.7 | 1 / 0 / 44 | 1 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (10) is not the score's last bar (16): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv245.40 | 1 / 0 / 88 | 0 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (21) is not the score's last bar (28): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv277 | 1 / 0 / 61 | 0 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (12) is not the score's last bar (16): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv279 | 1 / 0 / 52 | 0 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (12) is not the score's last bar (16): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv324 | 5 / 0 / 22 | 5 / 0 | yes | the stem is on the old measure-anchor placement (labels in measures not among the score's bars: [10]) — the grader does not place it from the score; both placements are for the user to rule |
| bwv348 | 5 / 0 / 50 | 3 / 3 | no | the stem is on the old measure-anchor placement (the file's last measure (12) is not the score's last bar (16): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv374 | 3 / 0 / 82 | 1 / 3 | no | the stem is on the old measure-anchor placement (the file's last measure (19) is not the score's last bar (20): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv4.8 | 34 / 0 / 56 | 33 / 20 | yes | bar 4 is written 3 quarters (4); the file's meter gives 4 |
| bwv48.3 | 21 / 0 / 37 | 20 / 6 | no | the stem is on the old measure-anchor placement (the file's last measure (10) is not the score's last bar (11): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv62.6 | 39 / 0 / 39 | 8 / 12 | yes | the score has a pickup of 1 quarters and the file no measure-0 line, so music21 starts measure 1 at 0 |

Outside the expected ones: 12. Of them, on the old measure-anchor placement (not placed from the score; for the user to rule with both placements, which `wir_placement_checks.json` gives label by label under `check3`): 12 — bwv110.7, bwv112.5, bwv140.7, bwv190.7, bwv20.7, bwv245.40, bwv277, bwv279, bwv324, bwv348, bwv374, bwv48.3; placed and explained but not named in advance: 0; placed and UNEXPLAINED: 0.

##### Check 4 — the root-failing runs and the mapping

| preset | variant | runs before | runs after | added | removed | duration changed | mapping rows changed |
|---|---|---|---|---|---|---|---|
| baroque | a | 1,468 | 1,714 | 256 | 10 | 24 |  |
| baroque | b | 4,547 | 3,696 | 388 | 1239 | 53 | 171 |
| jazz | a | 1,468 | 1,714 | 256 | 10 | 24 |  |
| jazz | b | 4,547 | 3,696 | 388 | 1239 | 53 | 171 |
| default | a | 1,468 | 1,714 | 256 | 10 | 24 |  |
| default | b | 4,547 | 3,696 | 388 | 1239 | 53 | 171 |

- baroque: moved runs by the causes of the label moves in their chorale: pickup, split bar: 1627, pickup: 141, split bar: 107, other, pickup, split bar: 37, other, pickup: 30, beat unit: 28
- jazz: moved runs by the causes of the label moves in their chorale: pickup, split bar: 1627, pickup: 141, split bar: 107, other, pickup, split bar: 37, other, pickup: 30, beat unit: 28
- default: moved runs by the causes of the label moves in their chorale: pickup, split bar: 1627, pickup: 141, split bar: 107, other, pickup, split bar: 37, other, pickup: 30, beat unit: 28

Every moved run, with its chorale's causes, is in `wir_placement_checks.json` (`check4`).

##### Check 5 — the table (every a8 figure, before and after, 95 % intervals)

Intervals: percentile, 2000 draws resampling the chorales (paired), seed 20261222. The before is the a8 run given as `--a8-before` (a fresh run at the repair's parent). M4's "all three corrected" column is beside it.

###### baroque

| figure | before [95 %] | after [95 %] | change [95 %] | M4, all three corrected |
|---|---|---|---|---|
| root agreement % | 77.0341 [75.1710, 78.7471] | 83.4457 [81.5179, 85.0900] | +6.4116 [+5.4460, +7.4429] | 83.2182 |
| Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 69.5976 [67.7485, 71.3188] | +5.4791 [+4.6609, +6.3439] | 69.3466 |
| key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.4078 [53.6597, 59.1690] | +0.2651 [+0.1959, +0.3363] | 56.4156 |
| key agreement, local % | 78.4161 [76.7163, 80.0851] | 80.6252 [78.9386, 82.2402] | +2.2091 [+1.7628, +2.6587] | 80.4536 |
| hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,309,680 [1,160,040, 1,489,320] | -507,600 [-595,080, -427,320] | 1,329,600 |
| class (a) root-disagree duration | 89,040 [76,560, 101,520] | 81,360 [69,360, 93,120] | -7,680 [-12,960, -3,120] | 81,360 |
| scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,402,880 [8,077,920, 8,748,000] | +102,240 [+93,120, +110,880] | 8,407,680 |
| unscored duration | 186,720 [140,160, 267,360] | 82,560 [36,960, 161,280] | -104,160 [-112,800, -94,560] | 79,680 |
| variant (b) root-failing runs | 4,547 [4,178, 4,939] | 3,696 [3,379, 4,059] | -851 [-1,012, -710] | 3,734 |
| variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,714 [1,574, 1,862] | +246 [+206, +286] |  |
| b_root_agree | 6,394,320 [6,120,600, 6,673,920] | 7,011,840 [6,717,600, 7,300,560] | +617,520 [+533,760, +706,680] |  |
| b_root_dis | 1,906,320 [1,734,480, 2,099,040] | 1,391,040 [1,237,560, 1,574,640] | -515,280 [-602,040, -434,520] |  |
| b_rn_agree | 5,322,240 [5,090,160, 5,561,760] | 5,848,200 [5,617,680, 6,090,120] | +525,960 [+454,680, +601,080] |  |
| b_rn_dis | 2,978,400 [2,769,840, 3,203,400] | 2,554,680 [2,366,520, 2,774,040] | -423,720 [-496,080, -357,120] |  |
| b_key_agree | 4,660,200 [4,410,960, 4,923,720] | 4,739,880 [4,488,720, 4,999,080] | +79,680 [+71,040, +88,800] |  |
| b_key_dis | 3,640,440 [3,356,400, 3,945,480] | 3,663,000 [3,377,520, 3,970,920] | +22,560 [+16,320, +28,800] |  |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_key_agree_local | 6,509,040 [6,243,240, 6,795,480] | 6,774,840 [6,502,440, 7,056,600] | +265,800 [+226,320, +305,400] |  |
| b_key_dis_local | 1,791,600 [1,627,320, 1,961,280] | 1,628,040 [1,465,800, 1,798,920] | -163,560 [-199,920, -128,400] |  |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| a_root_dis_dur | 472,800 [430,200, 515,160] | 552,480 [512,040, 595,080] | +79,680 [+63,360, +95,880] |  |
| a_root_dis_cells | 1,524 [1,384, 1,675] | 1,782 [1,637, 1,944] | +258 [+215, +302] |  |
| a_rn_dis_dur | 472,800 [430,200, 515,160] | 552,480 [512,040, 595,080] | +79,680 [+63,360, +95,880] |  |
| a_key_dis_dur | 217,560 [190,200, 244,680] | 240,360 [213,480, 267,120] | +22,800 [+11,880, +33,840] |  |
| b_root_dis_cells | 4,980 [4,558, 5,424] | 3,960 [3,599, 4,389] | -1,020 [-1,215, -850] |  |
| b_cls_a_cells | 286 [248, 324] | 266 [229, 302] | -20 [-32, -9] |  |
| b_cls_b_cells | 4,694 [4,278, 5,136] | 3,694 [3,337, 4,109] | -1,000 [-1,197, -831] |  |
| a_cls_a_dur | 22,200 [16,320, 28,560] | 25,800 [19,200, 33,360] | +3,600 [+1,200, +6,480] |  |
| a_cls_b_dur | 450,600 [409,560, 490,920] | 526,680 [488,520, 567,960] | +76,080 [+60,960, +91,680] |  |
| a_cls_a_cells | 72 [53, 93] | 80 [59, 103] | +8 [+3, +15] |  |
| a_cls_b_cells | 1,452 [1,317, 1,595] | 1,702 [1,561, 1,856] | +250 [+210, +292] |  |
| bucket exact | 3,845,400 [3,667,080, 4,032,240] | 4,263,600 [4,084,920, 4,448,280] | +418,200 [+362,280, +477,840] |  |
| bucket partial | 1,476,840 [1,399,920, 1,558,680] | 1,584,600 [1,504,200, 1,671,240] | +107,760 [+85,560, +130,440] |  |
| bucket key_disagree | 960,960 [887,160, 1,038,000] | 1,063,560 [980,160, 1,150,440] | +102,600 [+78,360, +128,640] |  |
| bucket quality_disagree | 111,120 [94,440, 127,920] | 100,080 [83,640, 116,880] | -11,040 [-17,040, -5,280] |  |
| bucket root_err | 1,906,320 [1,734,480, 2,099,040] | 1,391,040 [1,237,560, 1,574,640] | -515,280 [-602,040, -434,520] |  |
| batch_gate_count | 515 [458, 571] | 650 [590, 709] | +135 [+109, +161] |  |
| still_failing_variant_b | 515 [458, 571] | 650 [590, 709] | +135 [+109, +161] |  |
| still_failing_variant_a | 506 [450, 561] | 647 [587, 707] | +141 [+115, +167] |  |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| disappeared_variant_a | 9 [3, 16] | 3 [0, 7] | -6 [-12, -1] |  |

###### jazz

| figure | before [95 %] | after [95 %] | change [95 %] | M4, all three corrected |
|---|---|---|---|---|
| root agreement % | 77.0341 [75.1710, 78.7471] | 83.4457 [81.5179, 85.0900] | +6.4116 [+5.4460, +7.4429] | 83.2182 |
| Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 69.5976 [67.7485, 71.3188] | +5.4791 [+4.6609, +6.3439] | 69.3466 |
| key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.4078 [53.6597, 59.1690] | +0.2651 [+0.1959, +0.3363] | 56.4156 |
| key agreement, local % | 78.4161 [76.7163, 80.0851] | 80.6252 [78.9386, 82.2402] | +2.2091 [+1.7628, +2.6587] | 80.4536 |
| hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,309,680 [1,160,040, 1,489,320] | -507,600 [-595,080, -427,320] | 1,329,600 |
| class (a) root-disagree duration | 89,040 [76,560, 101,520] | 81,360 [69,360, 93,120] | -7,680 [-12,960, -3,120] | 81,360 |
| scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,402,880 [8,077,920, 8,748,000] | +102,240 [+93,120, +110,880] | 8,407,680 |
| unscored duration | 186,720 [140,160, 267,360] | 82,560 [36,960, 161,280] | -104,160 [-112,800, -94,560] | 79,680 |
| variant (b) root-failing runs | 4,547 [4,178, 4,939] | 3,696 [3,379, 4,059] | -851 [-1,012, -710] | 3,734 |
| variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,714 [1,574, 1,862] | +246 [+206, +286] |  |
| b_root_agree | 6,394,320 [6,120,600, 6,673,920] | 7,011,840 [6,717,600, 7,300,560] | +617,520 [+533,760, +706,680] |  |
| b_root_dis | 1,906,320 [1,734,480, 2,099,040] | 1,391,040 [1,237,560, 1,574,640] | -515,280 [-602,040, -434,520] |  |
| b_rn_agree | 5,322,240 [5,090,160, 5,561,760] | 5,848,200 [5,617,680, 6,090,120] | +525,960 [+454,680, +601,080] |  |
| b_rn_dis | 2,978,400 [2,769,840, 3,203,400] | 2,554,680 [2,366,520, 2,774,040] | -423,720 [-496,080, -357,120] |  |
| b_key_agree | 4,660,200 [4,410,960, 4,923,720] | 4,739,880 [4,488,720, 4,999,080] | +79,680 [+71,040, +88,800] |  |
| b_key_dis | 3,640,440 [3,356,400, 3,945,480] | 3,663,000 [3,377,520, 3,970,920] | +22,560 [+16,320, +28,800] |  |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_key_agree_local | 6,509,040 [6,243,240, 6,795,480] | 6,774,840 [6,502,440, 7,056,600] | +265,800 [+226,320, +305,400] |  |
| b_key_dis_local | 1,791,600 [1,627,320, 1,961,280] | 1,628,040 [1,465,800, 1,798,920] | -163,560 [-199,920, -128,400] |  |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| a_root_dis_dur | 472,800 [430,200, 515,160] | 552,480 [512,040, 595,080] | +79,680 [+63,360, +95,880] |  |
| a_root_dis_cells | 1,524 [1,384, 1,675] | 1,782 [1,637, 1,944] | +258 [+215, +302] |  |
| a_rn_dis_dur | 472,800 [430,200, 515,160] | 552,480 [512,040, 595,080] | +79,680 [+63,360, +95,880] |  |
| a_key_dis_dur | 217,560 [190,200, 244,680] | 240,360 [213,480, 267,120] | +22,800 [+11,880, +33,840] |  |
| b_root_dis_cells | 4,980 [4,558, 5,424] | 3,960 [3,599, 4,389] | -1,020 [-1,215, -850] |  |
| b_cls_a_cells | 286 [248, 324] | 266 [229, 302] | -20 [-32, -9] |  |
| b_cls_b_cells | 4,694 [4,278, 5,136] | 3,694 [3,337, 4,109] | -1,000 [-1,197, -831] |  |
| a_cls_a_dur | 22,200 [16,320, 28,560] | 25,800 [19,200, 33,360] | +3,600 [+1,200, +6,480] |  |
| a_cls_b_dur | 450,600 [409,560, 490,920] | 526,680 [488,520, 567,960] | +76,080 [+60,960, +91,680] |  |
| a_cls_a_cells | 72 [53, 93] | 80 [59, 103] | +8 [+3, +15] |  |
| a_cls_b_cells | 1,452 [1,317, 1,595] | 1,702 [1,561, 1,856] | +250 [+210, +292] |  |
| bucket exact | 3,845,400 [3,667,080, 4,032,240] | 4,263,600 [4,084,920, 4,448,280] | +418,200 [+362,280, +477,840] |  |
| bucket partial | 1,476,840 [1,399,920, 1,558,680] | 1,584,600 [1,504,200, 1,671,240] | +107,760 [+85,560, +130,440] |  |
| bucket key_disagree | 960,960 [887,160, 1,038,000] | 1,063,560 [980,160, 1,150,440] | +102,600 [+78,360, +128,640] |  |
| bucket quality_disagree | 111,120 [94,440, 127,920] | 100,080 [83,640, 116,880] | -11,040 [-17,040, -5,280] |  |
| bucket root_err | 1,906,320 [1,734,480, 2,099,040] | 1,391,040 [1,237,560, 1,574,640] | -515,280 [-602,040, -434,520] |  |
| batch_gate_count | 515 [458, 571] | 650 [590, 709] | +135 [+109, +161] |  |
| still_failing_variant_b | 515 [458, 571] | 650 [590, 709] | +135 [+109, +161] |  |
| still_failing_variant_a | 506 [450, 561] | 647 [587, 707] | +141 [+115, +167] |  |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| disappeared_variant_a | 9 [3, 16] | 3 [0, 7] | -6 [-12, -1] |  |

###### default

| figure | before [95 %] | after [95 %] | change [95 %] | M4, all three corrected |
|---|---|---|---|---|
| root agreement % | 77.0341 [75.1710, 78.7471] | 83.4457 [81.5179, 85.0900] | +6.4116 [+5.4460, +7.4429] | 83.2182 |
| Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 69.5976 [67.7485, 71.3188] | +5.4791 [+4.6609, +6.3439] | 69.3466 |
| key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.4078 [53.6597, 59.1690] | +0.2651 [+0.1959, +0.3363] | 56.4156 |
| key agreement, local % | 78.4161 [76.7163, 80.0851] | 80.6252 [78.9386, 82.2402] | +2.2091 [+1.7628, +2.6587] | 80.4536 |
| hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,309,680 [1,160,040, 1,489,320] | -507,600 [-595,080, -427,320] | 1,329,600 |
| class (a) root-disagree duration | 89,040 [76,560, 101,520] | 81,360 [69,360, 93,120] | -7,680 [-12,960, -3,120] | 81,360 |
| scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,402,880 [8,077,920, 8,748,000] | +102,240 [+93,120, +110,880] | 8,407,680 |
| unscored duration | 186,720 [140,160, 267,360] | 82,560 [36,960, 161,280] | -104,160 [-112,800, -94,560] | 79,680 |
| variant (b) root-failing runs | 4,547 [4,178, 4,939] | 3,696 [3,379, 4,059] | -851 [-1,012, -710] | 3,734 |
| variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,714 [1,574, 1,862] | +246 [+206, +286] |  |
| b_root_agree | 6,394,320 [6,120,600, 6,673,920] | 7,011,840 [6,717,600, 7,300,560] | +617,520 [+533,760, +706,680] |  |
| b_root_dis | 1,906,320 [1,734,480, 2,099,040] | 1,391,040 [1,237,560, 1,574,640] | -515,280 [-602,040, -434,520] |  |
| b_rn_agree | 5,322,240 [5,090,160, 5,561,760] | 5,848,200 [5,617,680, 6,090,120] | +525,960 [+454,680, +601,080] |  |
| b_rn_dis | 2,978,400 [2,769,840, 3,203,400] | 2,554,680 [2,366,520, 2,774,040] | -423,720 [-496,080, -357,120] |  |
| b_key_agree | 4,660,200 [4,410,960, 4,923,720] | 4,739,880 [4,488,720, 4,999,080] | +79,680 [+71,040, +88,800] |  |
| b_key_dis | 3,640,440 [3,356,400, 3,945,480] | 3,663,000 [3,377,520, 3,970,920] | +22,560 [+16,320, +28,800] |  |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_key_agree_local | 6,509,040 [6,243,240, 6,795,480] | 6,774,840 [6,502,440, 7,056,600] | +265,800 [+226,320, +305,400] |  |
| b_key_dis_local | 1,791,600 [1,627,320, 1,961,280] | 1,628,040 [1,465,800, 1,798,920] | -163,560 [-199,920, -128,400] |  |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| a_root_dis_dur | 472,800 [430,200, 515,160] | 552,480 [512,040, 595,080] | +79,680 [+63,360, +95,880] |  |
| a_root_dis_cells | 1,524 [1,384, 1,675] | 1,782 [1,637, 1,944] | +258 [+215, +302] |  |
| a_rn_dis_dur | 472,800 [430,200, 515,160] | 552,480 [512,040, 595,080] | +79,680 [+63,360, +95,880] |  |
| a_key_dis_dur | 217,560 [190,200, 244,680] | 240,360 [213,480, 267,120] | +22,800 [+11,880, +33,840] |  |
| b_root_dis_cells | 4,980 [4,558, 5,424] | 3,960 [3,599, 4,389] | -1,020 [-1,215, -850] |  |
| b_cls_a_cells | 286 [248, 324] | 266 [229, 302] | -20 [-32, -9] |  |
| b_cls_b_cells | 4,694 [4,278, 5,136] | 3,694 [3,337, 4,109] | -1,000 [-1,197, -831] |  |
| a_cls_a_dur | 22,200 [16,320, 28,560] | 25,800 [19,200, 33,360] | +3,600 [+1,200, +6,480] |  |
| a_cls_b_dur | 450,600 [409,560, 490,920] | 526,680 [488,520, 567,960] | +76,080 [+60,960, +91,680] |  |
| a_cls_a_cells | 72 [53, 93] | 80 [59, 103] | +8 [+3, +15] |  |
| a_cls_b_cells | 1,452 [1,317, 1,595] | 1,702 [1,561, 1,856] | +250 [+210, +292] |  |
| bucket exact | 3,845,400 [3,667,080, 4,032,240] | 4,263,600 [4,084,920, 4,448,280] | +418,200 [+362,280, +477,840] |  |
| bucket partial | 1,476,840 [1,399,920, 1,558,680] | 1,584,600 [1,504,200, 1,671,240] | +107,760 [+85,560, +130,440] |  |
| bucket key_disagree | 960,960 [887,160, 1,038,000] | 1,063,560 [980,160, 1,150,440] | +102,600 [+78,360, +128,640] |  |
| bucket quality_disagree | 111,120 [94,440, 127,920] | 100,080 [83,640, 116,880] | -11,040 [-17,040, -5,280] |  |
| bucket root_err | 1,906,320 [1,734,480, 2,099,040] | 1,391,040 [1,237,560, 1,574,640] | -515,280 [-602,040, -434,520] |  |
| batch_gate_count | 515 [458, 571] | 650 [590, 709] | +135 [+109, +161] |  |
| still_failing_variant_b | 515 [458, 571] | 650 [590, 709] | +135 [+109, +161] |  |
| still_failing_variant_a | 506 [450, 561] | 647 [587, 707] | +141 [+115, +167] |  |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| disappeared_variant_a | 9 [3, 16] | 3 [0, 7] | -6 [-12, -1] |  |

Inputs (#16): music21 9.9.1; 326 score files, combined sha256 `8d50663fc27d1fa28007de7f659801f437ead6b5e543a181df79a00c3ead35db`; 326 When in Rome analysis.txt files, combined sha256 `0ee72d1ddacff0ccb11a675142e524b3dc12e1693f3df7c88e71e480a8a2b20f`; `tools/robust_stop/corpus_transposition_offsets.json` sha256 `f1bc3e3765fe266735d6808e32202ccbc54915dd500a21800feaccf751dce10d`. Every file's own hash is in `wir_placement_checks.json` (`fingerprints`).

Not done here (the protocol's check 5, for the commit run): the outgoing reference snapshot, the generated manifest and the user's ratification of the re-baseline.

## 5. Act 6 — the reviewers

Three fresh reviewers (`model: opus`), started in one message after act 5, each given only the commits (or G3's
patch and evidence), the briefs, rule 3 and the question. No commit was changed because of them. Their reviews are
in the session's scratchpad (`V1/`, `V2/`, `V3/review.md`; not durable); the points, with whether each changes what
the change decides:

**Reviewer 1 — R1, R2, R3 (no point changes a decision).**
- R1: the moved function's body is unchanged; `chordResults.empty()` is true exactly when the old
  `!nv.found || !nv.segment` was; the namespace split is clean (anonymous namespace closed at `:580`, reopened at
  `:627`); the removed `jointdecoder.h` include was unused; no new test (a refactor), evidence the identical capture.
  The run-time answer rests on one run each way, with no uncertainty (#24).
- R2: does what its brief says; code 3 unused elsewhere, `main` passes it through (`:5743-5755`). **Departure:** the
  brief's "a score the adapter cannot extract" cannot be made from the command line (the `!fx.ok` branch, `:4942`, is
  unreachable and untested) — a premise of the brief found false, stated in the test's docstring but not in the
  commit message. The test checks only the start of the stderr line, not which reason fired, and its chorale case
  does not check "unchanged" (the session checked it byte for byte outside the test). The old `adapter failed` line
  is gone (no reader). The test needs the gitignored `tools/corpus/bwv227.7.xml` (main tree only). The test is a
  real check (exit 0 on the old code). The caller list is complete.
- R3: matches its brief (one added check makes it stronger); all 16 checks would fail at `bdaf218e85^`. `run_exe`
  sets no working folder, so `batch_analyze` runs in the repository root (harmless today; `cwd=tmp` would make "never
  writes a file of this repository" certain). Main tree only (gitignored corpus).

**Reviewer 2 — G1a, G1b, G2.**
- G1a: the population (39 at `5a3209a31a`, `9ef945513f` and `c1deedf4f8` alike) and the split are right; every
  converted call uses its guard's base and stem. **A3 (changes what the change decides — for the user):**
  `cc_layer3_keymode_baseline.py:531` stays on the raw parse for a reason the brief does not allow (the brief permits
  only a file that is not When in Rome, or a stem that cannot be had; the stem is had at `:523`); Increment B still
  grades the 12 transposed stems against the wrong pitch while lines 208, 777, 973 and 1313 of the same script are
  corrected — one script grades those stems two ways; correcting the music21 side would be a consumer-side special
  case the loader's docstring forbids (`dcml_parser.py:679-681`). **A4 (changes what the change claims to settle):**
  `cc_layer4_chord_baseline.py:232` is converted with no effect — its graded root and tones come from music21's
  untransposed parse (`:237`, `:71`); the music21 readers (`cc_layer3_keymode_baseline.py:328`,
  `cc_layer4_chord_baseline.py:71`, `tools/compare_when_in_rome.py:87`) are outside the brief's grep population, so
  "every When in Rome reader" is not reached for them.
- G1b: all 17 calls converted with their guard's base and stem. B2: `theta_fit.py:104,153` is a fitting tool; any θ
  recorded from it no longer reproduces (a report item). B4: neither commit message carries the per-file report
  (this report's §3 does).
- G2: does what its brief asks; its test fails 4 of 6 against the parent's tool (the flag unknown), the 2 no-flag
  tests pass on both by design. The parse-failure and source-drift lines under the flag are checked by reading only;
  the unscored-duration line is beyond the brief's list (protocol check 5 asks for it); `_dd` would raise on a float
  (the real files hold integers); the docstring's exit-code line was already incomplete. No point changes a decision.

**Reviewer 3 — G3's patch and evidence** (applied in its own worktree: 14 tests, 553 subtests, none skipped,
music21 9.9.1; with HEAD's `dcml_parser.py` 180 subtests fail; the fixtures byte-equal to their sources, 61,837
bytes; the dump re-run gives all 18,418 rows identical).
- **P1 (decides: yes):** the old-placement fallback goes beyond the brief, which allows it only for a stem with no
  score (patch lines 480–487, `dcml_parser.py:1068-1072` once applied). All 15 have a score; the protocol's choices
  for such a piece are "corrected, or left out and listed", so grading it on the old placement is a third choice made
  before the user rules. The check script (`wir_placement_check.py:839`) also counts bwv324 as outside the expected
  list although it is on it.
- **P2 (decides: yes):** the guard behind 13 of the 15 fallbacks (`if file_last != last_bar`, patch 483–485) is
  untested: removing it leaves all 14 tests passing; without it bwv366's m9–m16 would land eight bars early, on the
  written-out repeat, unlisted.
- **P3 (decides: yes for other readers' reproducibility):** only a8 and the dump list the stems on the old placement;
  the 35 readers routed by G1a and G1b list nothing, although the brief says such a stem "is listed"; the default
  score folder `tools/corpus` is gitignored, so in a checkout without it every stem silently grades the old way.
- P4 (no): the test is a real check; the music21 whole-file test catches drift.
- P5 (no): the first premise holds, but G3's evidence compared only end ticks (11 differ); the reviewer's own check:
  on all 326 stems every bar start of our analysis lies on a written bar start of its score, and no analysis ends
  past its score.
- P6 (no): check 4 explains moved runs per chorale, not per run (enough given check 1, weaker than its words).
- P7 (no; for the ratification): other moving figures named — variant (a) runs 1,468 → 1,714, batch-gate count
  515 → 650, still-failing variant (a) +141, class (a) −7,680.
- P8 (no): a8's `summary.json` gains three fields; `wir_score_sha256` is not compared by `robust_stop_diff.py`, so a
  changed score after the re-baseline would go unnoticed — for the commit run.
- P9 (no): stale comments `classify_key_disagreement.py:449`, `cc_round3_measure.py:16` (When in Rome labels "carry
  no tick"); `cc_oi125_extrapolation_probe.py:80-82` now counts only the 15 old-placement stems, so its output changes.
- P10 (no): nothing guards a pickup label placed before the score's start (none occurs).
- **P11 (outside G3; a surprise, #13):** bwv62.6's When in Rome file is in A minor (`m1 a: i`) and our score in G
  minor (two flats); the stem is not in `corpus_transposition_offsets.json`, so its labels fail as wrong roots because
  of the key, not the placement.

## 6. Slips corrected

None. Every patch applied without a conflict; every build passed first time.

## 7. Departures

1. **The order of act 4.** The instruction's order is R1, R2, R3, G2, G1a, G1b. G2 returned first and went first: it
   touches none of R1–R3's files (the instruction's exception).
2. **The repository's hook (D-253)** refuses `git status`, `git diff … HEAD` and shell reads of working-tree paths:
   the session used `tools/audit/changed_paths.py` for `git status --porcelain`, wrote its helpers (hashing, listing,
   folder comparison, copying) as scratchpad scripts taking paths as arguments (the hook refuses a repository path
   inside `python -c` code), and the pieces made their patches with `git diff --binary <landing hash>` (the same
   content as against `HEAD` in their worktrees).
3. **`git apply --3way` stages what it applies** (it implies `--index`); each piece's files were staged by the apply
   and then staged again by path before its commit. G3's new files were therefore staged after the apply and were
   unstaged in its restore (rule 5's `git rm --cached`).
4. **The run-1 M4 per-piece file** read by G3's check script is in run 1's scratchpad
   (`…\579797358681\scratchpad\M4\per_piece.json`), not durable; check 2's comparison with M4's per-chorale figures
   depends on it.
5. **G3 changed `tools/compare_analyses.py`** (comments only), a file its brief does not name for change; and **G3
   wrote no prediction of its own** before building (it took Cowork's from the brief).
6. **R2 folds the old `adapter failed` stderr line** into its new single line — a wording change the brief does not name.
7. **R3 adds one check beyond its brief** (a modified tracked file gives `tree_clean_at_run` false).

## 8. For the user

**What moved, and by how much.**
- **The gate figures (block (A)) did not move** in any committed piece: a8 at every Python piece was byte-identical
  to the start on all 16 files, and no C++ piece touches the grader. **No golden moved.**
- **R2:** `batch_analyze --joint-inference` now exits **3** with one `EMPTY ANALYSIS` line when the analysis is empty;
  Butterworth and Holst, which exited 0 with empty analyses, now exit 3 (their output files are unchanged). A corpus
  regeneration through `run_bach_preset.py` now counts such a score as FAILED and reports the corpus incomplete —
  none of the gate corpora is affected (no empty analysis there).
- **G1a and G1b:** 35 scripts now read When in Rome through the shared loader, so the 2026-07 transposition
  correction reaches them; their figures move on the 12 transposed chorales only — e.g. `compare_rn --wir-bach` root
  agreement 9912 → 10344 of 13052, the secondary inversion metric 683 → 713 genuine errors (§3). None is a gate figure.
- **R1, R3, G2:** no figure moves (R1 is a refactor proven identical on the split capture; R3 and G2 add a test and a
  reporting mode).

**G3 — the alignment repair, before and after** (every preset identical; from check 5, 95 % intervals resampling
the chorales, 2,000 draws, seed 20261222):

| Figure | Before (at `027422db06`) | After (G3's patch) | Change |
|---|---|---|---|
| root agreement % | 77.0341 | 83.4457 | +6.4116 [+5.4460, +7.4429] |
| Roman-numeral agreement % | 64.1184 | 69.5976 | +5.4791 [+4.6609, +6.3439] |
| key agreement, home % | 56.1427 | 56.4078 | +0.2651 [+0.1959, +0.3363] |
| key agreement, local % | 78.4161 | 80.6252 | +2.2091 [+1.7628, +2.6587] |
| hard-stop duration (class (b)) | 1,817,280 | 1,309,680 | −507,600 [−595,080, −427,320] |
| scored duration | 8,300,640 | 8,402,880 | +102,240 |
| unscored duration | 186,720 | 82,560 | −104,160 |
| root-failing runs (variant b) | 4,547 | 3,696 | −851 (+388 / −1,239) |

Against Cowork's expectation from M4 (83.22, 69.35, 56.42, 80.45, 1,329,600, +107,040) the differences are small
and each is explained in check 2's per-chorale table: the 10 chorales left on the old placement lose M4's pickup and
split-bar corrections (−4,800 scored ticks), and bwv261, bwv276 and bwv4.8 are counted as When in Rome counts their
bars, where M4 renumbered our grid (their per-chorale differences are in check 2's second table, §4). Other a8 figures that move: variant (a)
root-failing runs 1,468 → 1,714, the older batch-stop count 515 → 650, 171 mapping rows, and every bucket.

**Check 3 does not hold — a stop for you before any re-baseline (#13, the protocol).** The repair leaves **15
chorales on the old placement**, because their When in Rome file and their score do not count the same bars; 12 of
them are outside check 3's expected list. For each, both placements are in
`records/cc/reports/run2_g3/wir_placement_checks.json` (`check3`), label by label. The piece's reading of why (from
bar counts and repeat signs, not note by note):
- **The score writes out repeats that the When in Rome file marks with repeat signs:** bwv110.7, bwv112.5, bwv190.7,
  bwv244.40, bwv245.40, bwv277, bwv279, bwv348, bwv366; and bwv20.7, bwv227.1 (graded against the When in Rome
  analysis of bwv20.11 and bwv227.11).
- **The file does not match the score:** bwv140.7 (36 measures in the file against 17 bars), bwv324 (the file's
  16/4 and 2/4 bars; on the expected list).
- **A written bar the file does not count:** bwv48.3 (a one-beat measure 5; the root sounds on 20 of the 21 differing
  labels under the old placement and on 6 under music21's), bwv374.
- **A possibly misplaced piece:** bwv62.6 is placed by the repair and differs from music21 on all 39 labels (root
  sounds 8 under the repair, 12 under music21's); the score has a one-quarter pickup and the file no `m0` line.
**To rule, for each:** place it another way (e.g. unfold the repeats), or leave it out of the graded set and list it.

**The re-baseline to ratify (#14) — not yet.** The protocol passes the repair only with all five checks; check 3
does not hold, so the re-baseline waits for your ruling on the 15 (and bwv62.6). The commit run then measures the
before again at its own parent, snapshots the outgoing reference, generates the manifest, and asks you to ratify.

**The consumers G3's one placement reaches** (the piece's list, from `git grep`, repeated on each caller found):
- a8 and `tools/robust_stop/` (the re-baseline); `stage5_fit_driver`; `adoption_measure_b`;
- other graded readers: `characterise_bir_false` (the BIR=false residual), `classify_key_disagreement`,
  `measure_joint_probe`, `mode_grading_adjudication_probe`, `oracle_root_metric`, `cc_oi125_extrapolation_probe`;
- the calibration maps: `c1_reliability` → `calibration_fit` → `tools/calibration_maps/` → `theta_fit`, `conformal_check`;
- the fitted tables and weights: `gen_note_tables.gt_segments` (the spans and the OI-184 left-out set) and through it
  `gen_factor_presence`, `gen_fermata_boundary`, `fit_weights`; `gen_fold_assignment`, `gen_window_study`,
  `gen_wir_alignment_probe`;
- the embedded weight vector's search: `probe_run.grade_regions` → `fit_run`, `search_run`, `search_direct`;
- G1a's and G1b's 35 routed readers;
- not reached: `gen_label_tables`, `gen_count_inventory`, `normalize`, `gen_mode_marginal` (they read only measure,
  beat or label), and every DCML-TSV path.
**Once committed these would no longer re-derive from HEAD:** the note, factor-presence and fermata tables,
`weight_fit.json`, `fold_assignment.json`, the embedded weights, `tools/calibration_maps/`, and the OI-184 left-out set.

**The point for you (the 00:33 ruling keeps the tables and weights as they are until group 3):** until the reader
unification, should those generators (a) keep a second, old placement path, so their committed outputs still
re-derive, or (b) take the one placement, re-derivation knowingly broken until group 3? The patch does (b) and adds
no old-placement switch; if you choose (a), it is added in the commit run.

**Surprises to see before anything is built on them (#13):**
- **Possibly untracked transpositions** (G3's measurement in scratch, not established): **bwv226.2** — the root
  sounds on 1 of 112 labels, and on 111 of 112 with the roots raised three semitones; **bwv62.6** — at best 20 of 39,
  at +5. Neither is in `corpus_transposition_offsets.json`.
- **Readers the ruling's search does not reach** (G1a): `cc_layer3_keymode_baseline.m21_local_index` and
  `cc_layer4_chord_baseline.m21_chordtone_index` read When in Rome through music21, uncorrected on the 12 stems; and
  `cc_layer3_keymode_baseline.b_score_corpus` was left on the raw parse to keep its two-parser concurrence.
- **About twenty older diagnostic scripts read nothing** at HEAD: they glob the flat `tools/corpus/*.ours.json`,
  empty since the corpus moved into preset folders (G1a's and G1b's lists).

**From the reviewers, for you to rule:**
- **G3's fallback (reviewer 3, P1):** the patch grades the 15 unmatched chorales on the old placement — a third
  choice beside the protocol's "corrected, or left out and listed", made before your ruling. Your ruling on the 15
  decides what the commit run does with them. The guard behind 13 of them is untested (P2), and only a8 and the dump
  list them; the 35 routed readers fall back silently (P3).
- **bwv62.6 (reviewer 3, P11):** its When in Rome file is in A minor and our score in G minor; it is not in the
  transposition offsets. With G3's bwv226.2 finding, two chorales may need an offset.
- **G1a's exception (reviewer 2, A3):** `cc_layer3_keymode_baseline.b_score_corpus` stays on the raw parse, which
  the brief did not allow; leave it and list it, or correct both its sides. And the music21 readers (A4) are outside
  the ruling's population: `cc_layer4`'s ground truth stays uncorrected on the 12 stems.

**Open-items rows whose status the run would change (proposed, not written):**

| Row | Proposed |
|---|---|
| OI-400 | fixed by R1 (`892f46db6a`): one lookup |
| OI-388 | an empty joint analysis now exits 3 with a message (R2); the framework teardown defect and the two empty decodes (OI-215) remain |
| OI-404 | fixed by R3 (`c1deedf4f8`) |
| OI-390 | repair built and checked (G3, not committed); check 3 not held: 15 chorales unplaced, for the user to rule |
| OI-184 | the pickup corrected in G3's patch (not committed); the leave-out by `measure_number` kept |

**New rows proposed:** (1) the 15 chorales whose When in Rome bars do not match their score (repeats written out,
mismatched files), and bwv62.6; (2) the possible untracked transpositions bwv226.2 and bwv62.6; (3) the When in Rome
readers through music21 that the loader does not reach (`m21_local_index`, `m21_chordtone_index`) and the raw call
kept in `b_score_corpus`; (4) the older diagnostics that glob the empty flat `tools/corpus/` and `iter94_birtrue_dump`'s
crash on jazz; (5) stale text: `batch_analyze --help` and the `jointInferenceDir` comment ("read from
`<artifact-dir>`", "notation stays legacy"), `run_bach_preset.py:463`, `ARCHITECTURE.md:4962-4963, 4974`, and the
stale line citations in `tools/notation_seams/gen_callpath_facts.py:67` and `partition_completeness.json:31`.
