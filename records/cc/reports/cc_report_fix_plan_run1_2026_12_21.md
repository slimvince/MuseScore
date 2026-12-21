# Report: run 1 of the fix plan — the first grader fixes (measurement group) and the decode-cost fixes (performance group)

> Claude Code (Opus, `claude-opus-5-5`), 2026-12-21, 15:53 to about 20:40. Instruction:
> `records/cc/instructions/cc_instruction_fix_plan_run1_2026_12_21.md` (blob `0f5b1f7f423482fec5b8075b41f4d26fd3352ba0`).
> Fix lists: `records/cowork/fix_plan/fix_lists_groups1_2_2026_12_21.md`. Phase 5 of 5, groups 1 and 2, run 1, paste 1 of 1.
> **Ten pieces: nine committed, none held** (M0 and M4 measure only and return no patch; P4 returned a patch, committed).
> **No ratified figure was re-baselined, no golden was refreshed, no open-items status, `STATUS.md` entry or
> decisions entry was written.** The appendices carry the measured tables verbatim from the files that produced
> them (#17f).

## 1. First checks and the start state

| Check | Result |
|---|---|
| 0 | `date -Iseconds` 2026-12-21T15:53:32+01:00, exit 0; `python --version` Python 3.14.3, exit 0 |
| 1 | the banner records the fresh reader's check (not `PENDING`); `## 4. The pieces' briefs` is line 298 |
| 2 | `HEAD` = `origin/master` = `842df1d9f1b4f195d4134c74622878c4974830a6`, subject `report: the resume of the closing run of portions 4 to 7` — **the start commit** |
| 3 | `size_cap_check.py` exit 0 (`SIZE CAPS: PASS`, again before the landing commit); `upstream_push_disabled_check.py` exit 0 |
| 4 | `git hash-object -w` on the instruction: `0f5b1f7f423482fec5b8075b41f4d26fd3352ba0` |
| 5 | all nine blobs of the table equal on disk |
| 6 | `git ls-files -m`: exactly the five named; untracked under the named roots: the instruction, the four new records, the two strays. `register_lint.py` exit 0 (397 row IDs); `index_status_lint.py --check` exit 0; `open_items_split_check.py` exit 0, `OVERALL PASS`, `register_check.json` still `f1518c9f…`; `gen_nongating_apparatus_rows.py --check` exit 0 |
| 7 | `NUMBER_OF_PROCESSORS` 24, so **K = 8** |
| 8 | the four targets built (ninja exit 0) and the suite green — the start lines below |

**The start lines** (the suite: `composing_tests`, `notation_tests`, `pipeline_snapshot_tests` as 8 shards, the
regression script, the two Python runs):

- composing: `1186 tests from 100 test suites ran`, `PASSED 1186`
- notation: `65 tests from 8 test suites ran`, `PASSED 61`, `SKIPPED 4` (the four OI-148 by-design skips)
- snapshot (sum of 8 shards): 14 ran, 13 passed, 1 skipped (`PipelineDivergenceCObservation.GenerateReport`); slowest shard 1,453 s
- regression: `batch_analyze regressions passed`
- `tools/tests`: `Ran 134 tests`, `OK`
- `test_dcml_parser.py`: `Ran 4 tests`, `OK`

## 2. The commits

| Act / piece | Commit | Subject begins |
|---|---|---|
| start | `842df1d9f1b4f195d4134c74622878c4974830a6` | report: the resume of the closing run of portions 4 to 7 |
| act 1, the landing | `19065b83ea6d4cb2ca76f7b2f21d2f31281bbc99` | record: the fix plan opens (phase 5 of 5) … |
| act 2, the counter | `dce4ea8f40dbf2512d4881b59f6d952c83cd819f` | fix (run 1, counter): a test-visible count … |
| P3 | `28f07891be1297396f9193b093baee727e1c8f78` | fix (run 1, P3): the note model reads the concert spelling … |
| M1 | `b009bb8d7851463d52d70ee7ec8c1938642c6e9c` | fix (run 1, M1): DCML roots in minor … |
| M2 | `111aa72df93e23fb241ba0a2784b4cc23af55ed1` | fix (run 1, M2): the numeral base … |
| M3 | `2730e35f29ccc602c7d7d0c09f7d36d8ec2ce36c` | fix (run 1, M3): the quality suffix … |
| M5 | `bdaf218e85a2182b278ae47d603029d6bc5c2143` | fix (run 1, M5): reference and result writers refuse … |
| P4 | `36a2b09ee6458b977e5cb770816aea9884248373` | fix (run 1, P4): batch_analyze --joint-inference force-exits … |
| P1 | `3077235ff7793103b8cb1b7f22718b8a79e97644` | fix (run 1, P1): region tuning produces the whole-score record once per call … |
| P2 | `58e09e7dfaeb39ca2ae9f7a8240fabb8189ec39c` | fix (run 1, P2): the note seam serves one record per score edit … |

Each was pushed at once and `git rev-parse HEAD` equalled `git rev-parse origin/master` after each. The order of
landing was P3, M1, M2, M3, M5, P4, P1, P2 (§6 records why it differs from the instruction's).

**The counter** (act 2): the exact text of act 2 step 1. Build exit 0; the suite equal to the start lines on every run.

## 3. The pieces

Counts in "proof" are the suite's lines after the piece was applied; each count equals the start line plus the
new tests of every piece committed before it and of the piece itself.

### P3 — the note model reads the concert spelling (OI-389): **committed**

- **Change:** `note_model.cpp` lines 54 and 97 read `n->tpc1()`; new test file `src/composing/tests/note_model_concert_pitch_tests.cpp` (one test: a score made a B-flat clarinet staff in memory through `Transpose::transpositionChanged`; the note model equal with Concert Pitch on and off and spelled in concert), its CMakeLists line.
- **Expected effect, written before:** the new test passes; no golden moves (none of the snapshot scores, nor the notation fixtures that read `tools/dcml/`, nor `src/composing/tests/data`, has a non-zero transposition — checked read-only by the piece).
- **Proof:** applied clean; build exit 0; suite: composing `1187` passed (+1), notation 65/61/4, snapshot 14/13/1, regressions passed, 134 OK, 4 OK; own test `1 test … PASSED`. **No golden moved.**
- **Measured beyond the row:** the Dvořák cello concerto II's joint output changed between P4's pre-fix run (counter-commit binary) and P4's proof run (after P3): 2,633 differing fields (key `Cmaj` → `Gmaj` from the opening; the movement is in G major). The score has 7 transposing staves; the only analysis-affecting change between the two binaries is P3, so the change is **attributed to P3 by elimination, not isolated by a run** (P4/dvorak_diff.txt in the session's scratchpad). P3 did not move any tuning offset on the snapshot corpus (the DualArm capture at the counter commit and the one after P3: identical, 5,068 notes).
- **Notes:** `git grep -n "tpc()" -- src/composing src/notation` finds no other analysis read of the displayed spelling (two comments only: `chordsymbolformatter.cpp:72`, `spellingview.h:84`). Specification text still naming `n->tpc()`: `cowork_tpc_capability_design.md:49, :104`, `ARCHITECTURE.md:8243`; the `tpc` field comments in `note_model.h` (82, 109) do not say concert (#10; not edited, outside the run's files). OI-246 describes the same defect.

### M1 — DCML roots in minor (`tools/dcml_parser.py`): **committed**

- **Change:** `_compute_root_pc`, `_resolve_dcml_key`, `_resolve_effective_dcml_key` take a required keyword-only `convention` (`CONVENTION_DCML` / `CONVENTION_ROMANTEXT`; an unknown value raises). One shared degree reading `_numeral_semitones`. The TSV parser and `compare_l6_oracle.py` (264–269) pass DCML; `parse_rntxt_file` passes RomanText. New test `tools/tests/test_dcml_root_conventions.py` (15 tests); `tools/tests/test_metric_scripts.py:194` passes the convention to its one direct call (value unchanged, 1).
- **Expected effect, written before:** the When in Rome figures (a8 root, RN, key home, key local, hard-stop duration) do not move; the DCML-TSV root figures and the L6 oracle's key track move wherever a minor key has a lower-case vi or vii or two accidentals.
- **Proof:** applied clean; own test `Ran 15 tests … OK`; `tools/tests` `Ran 149 tests … OK`; `test_dcml_parser.py` `Ran 4 tests … OK`. The piece's old-against-new comparison, run by the session in the main tree on the data: RomanText grid `old != new: 0`; When in Rome `1294 files, 171882 regions, files differing: 0`; DCML TSV `1424 files, 304239 regions, root_pc moved: 12986 (None->value 3, value->None 0)`.
- **Notes:** almost all moves are `#viio…` labels in minor (rooted on the tonic before, on the leading tone now). `records/cowork/pre_audit_run/item7_minor_sharp_check.py` (committed, cited by OI-385) now stops with a `TypeError` (calls without `convention`; outside `tools`/`src`; not edited). `DEFECT_TYPES.md` and the group-c item-10 ratification surface describe the old rule (not edited).

### M2 — the numeral base (`tools/compare_analyses.py`): **committed**

- **Change:** `_RN_BASE_PATTERN` is `^(#|b)?(It|Fr|Ger|N|VII|VI|IV|V|III|II|I)` (case ignored). New test `tools/tests/test_compare_analyses_rn_base.py` (11 tests). No existing test pinned the old reading.
- **Expected effect** (the piece did not write it separately before the change; it took it from the brief and the row, read before editing): the DCML summaries' `rn_agree_pct` falls; `classify` moves IV-against-I pairs out of `full_agree`; a8 unchanged (`classify_pair` does not use `_rn_base`; a8 reads `classify` only as `!= chord_disagree`).
- **Proof:** applied clean; own `Ran 11 tests … OK`; `tools/tests` `Ran 160 tests … OK`; `test_dcml_parser.py` 4 OK.

### M3 — the quality suffix (`tools/compare_rn.py`): **committed**

- **Change:** `extract_quality` reads its suffix through a new `_quality_suffix`: `/o` → `ø`; an applied target is dropped only at a slash followed by an optional accidental and a Roman numeral; `6/5`, `4/3`, `4/2` lose their slash; any other slash keeps today's cut. `normalise_rn` unchanged (it also feeds exact/partial string equality and `tools/joint_estimator/normalize.py`). New test `tools/tests/test_compare_rn_quality_slash.py` (8 tests).
- **Expected effect, written before** (the piece's file at 16:59:57): tokens change only for slashed figures and `/o`; applied targets and slash-free forms keep today's tokens; a8's key-against-quality split can move; a8's root and key columns do not.
- **Proof:** applied clean; own `Ran 8 tests … OK`; `tools/tests` `Ran 168 tests … OK`; `test_dcml_parser.py` 4 OK. The piece's census: in all When in Rome `analysis*.txt`, 5,953 occurrences change quality; DCML TSV `chord` column 0; our `romanNumeral` 0.
- **Notes:** a separate defect found, not fixed (outside the row): `has_majm7` recognizes only `M7|maj7|M9|maj9`, so `IVmaj6/5`, `Imaj6/5`, `IVmaj4/3` (119 When in Rome occurrences) now read Dom7 (were Maj; both wrong), and DCML `IVM65`-type forms read Dom7 today. This fix is the defect of OI-186.

### M5 — reference files overwritten with no build check (OI-391): **committed**

- **Change:** the five `batch_analyze` options that write tracked result files (`adapter_facts.json`, `joint_decode_parity.json`, `joint_endtoend_parity.json`, `joint_posterior_slice_parity.json`, `joint_spelling_parity_cpp.json`) and the three generators of their references (`gen_decode_parity_ref.py`, `gen_posterior_slice.py`, `gen_note_events.py`) refuse before any work unless given `--update-reference`. The C++ options stamp `head_at_run` and `tree_clean_at_run` (the repository's HEAD at run time, **not the build's commit**: a one-line configure-time definition goes stale without a reconfigure, so no CMake line was added); the Python generators stamp their commit and `instrument_tree_clean`. New test `tools/tests/test_joint_reference_writers.py` (10 tests, the Python writers). The regression script has no pattern for a C++ case of this kind; none added.
- **Expected effect, written before:** no value moves; no committed file in `tools/joint_estimator/` changes; counts unchanged but the Python line (+10).
- **Proof:** applied clean; build exit 0; own `Ran 10 tests … OK`; the piece's C++ proof script (scratchpad `M5/prove_cpp.py`, run by the session on the built binary) — 17 `PASS` lines, last `M5 cpp proof: PASS` (each option refuses without the flag and passes with it, the file unchanged; a write with the flag in a one-commit scratch repository stamps that repository's HEAD and `tree_clean_at_run` true; outside a repository both null; bwv323's values equal the committed file); no tracked `tools/joint_estimator` file changed. Suite: composing 1187, notation 65/61/4, snapshot 14/13/1, regressions passed, `Ran 178 tests … OK`, 4 OK.

### P4 — the abort on three large scores (OI-388): **committed**

- **Diagnosis (the piece's, with debugger evidence):** the abort is after the output is written, during the process's exit. The `--joint-inference` branch returned normally, so the C runtime ran the static destructors; `kors::modularity::ModulesIoCBase::~ModulesIoCBase` → `reset()` (`modulesioc.h:139-150`) calls each service's `onChanges` callbacks while iterating the callback map, and one is empty or freed → `std::_Xbad_function_call` → `terminate` → `abort` → `0xC0000409` (cdb from WinDbg on all three scores; under the debugger's heap Butterworth gives an access violation at the same place; run directly the exit code varies between `0xC0000005` and `0xC0000409` — a use of freed memory). Control: Brandenburg 4 iii reaches the same destructor with the same 19 services and exits 0. **Not established:** why only some scores trigger it. The standard path already avoids the teardown (`TerminateProcess`, its comment "crashes due to ordering constraints").
- **Change:** the joint branch ends with `TerminateProcess(GetCurrentProcess(), rc)` (Windows) then `std::_Exit(rc)`, carrying its exit code, as the file's OI-137b EXIT-PATH ASYMMETRY comment prescribes for a returning path seen to fail; that comment updated. The framework's teardown defect itself is not changed (it is in the vendored `muse` framework, under `docs/rules/local_patches.md`).
- **Expected effect, written before:** the three scores exit 0 with output byte-identical to the before files; other joint runs keep exit 0 and their bytes; the default path untouched.
- **Proof** (the session, on the built binary, in the session's console): `butterworth-the-banks-of-green-willow exit:0`, `holst-openscore-transcription-of-mercury exit:0`, `dvorak-cello-concerto-in-b-minor-mvt-ii exit:0`; the error path printed `joint-inference: cannot open output file: …` and `errpath exit:1`. Butterworth and Holst outputs byte-identical to the before files (sha256 prefixes `974317a994e60e2f`, `6bca3424abfb5b1c`); **Dvořák differs** — attributed to P3 (§3, P3). Suite: composing 1187, notation 65/61/4, snapshot 14/13/1, regressions passed, 178 OK, 4 OK. The exit codes were seen in the console, not written to a file (the per-score `.log` files hold the tools' own output, which is empty).
- **Notes:** Butterworth and Holst still give `"regions": []` (the known OI-215 empty decode), now with exit 0 and no message — OI-388 is not closed by this commit as if they were analyzed. The ~10 diagnostic return paths of `main` still return normally and stay exposed to the teardown defect.

### P1 — region tuning: one produce, not one per tie chain (OI-386): **committed** (a behavior difference for the user to ratify, §7)

- **Change:** `applyRegionTuning` keeps the record it produces before its loop (`std::optional<NotationRecordResult>`); `computeTieChainOffset` takes it and, on the record arm, reads the chain's chord and key from the **whole** record by the note seam's own lookup (`noteView` + `regionFromRecordSegment`, re-implemented as `noteContextFromHeldRecord` because `buildNoteContextFromRecord` is in an anonymous namespace of a file the piece could not change); the legacy arm still calls `analyzeNoteHarmonicContext`. Two new test files: `notationtuning_producecount_tests.cpp` (3 tests) and `notationtuning_splitcapture_tests.cpp` (2 DISABLED: the split capture and the timing).
- **Expected effect and the answer to OI-386's UNVERIFIED point, written before:** produces per call exactly 1; DualArm capture 0 differences; split capture: split-and-slur off 0 differences, split-and-slur on differences only on tie-chain notes, under 1 %, most scores 0. "Yes, the held record can give a different chord or key than today's per-chain decode, but only for a tie chain analyzed after an earlier edit in the same call changed what the decode reads" (a tie turned into a slur, or a phase-3 split adding onsets) — both need split-and-slur on.
- **Proof:**
  - count test, before the fix (tests patch only): `SplitOff` produces **13** (expected 1, FAILED), `SplitOn` **25** (FAILED), the parity test OK; after the fix all 3 OK (produces 1).
  - DualArmClassifiedCapture (split-and-slur off, from tick 0): counter commit against just before P1 — identical (5,068 notes); just before P1 against after — **identical, 5,068 notes, 0 differ**. Run time 4,952 s (counter commit) → 3,005 s (after).
  - the split capture (record arm, region starting mid-score, over the snapshot corpus, both split settings): **21 of 22 score-passes identical; `bach_bwv806_prelude` split-and-slur on differs** — Appendix C (the piece's comparison, cents only) and Appendix D (reviewer 3's comparison of every field, tie flags included: four matched note records differ and one note exists only before). Produces per call before 1 to 43, after 1 on every score-pass (Appendix C).
  - suite: composing 1187, notation `68 tests … PASSED 64`, 4 skipped (+3), snapshot 14/13/1, regressions passed, 178 OK, 4 OK.
  - **timing** (act 6, alone): `[p1 timing] … bach-brandenburg-concerto-no-4-bwv-1049-mvt-iii-presto.mscz applied=1 produces=1 applyRegionTuning_ms=103853` (Appendix E). The before is the produce count times one decode (141.7 s per decode, paste 2's report §10.1; the piece's reading: 284 to about 570 produces; paste 2 measured 18.6 h).
- **Notes:** the lookup now exists twice (`noteContextFromHeldRecord` beside `buildNoteContextFromRecord`, #6), guarded only by the parity test; `kSnapshotCorpus` in the split-capture test copies `kCorpus` (the brief asked for it). FreeDrift and the legacy arm are not covered by any capture (unchanged by reading).

### P2 — the note seam: one record per score edit (OI-387): **committed**

- **Change:** `analyzeHarmonicContextAtTick`'s record arm takes the record from a one-entry cache (`noteSeamRecord`), keyed by the `Score*`, the identity of its changes channel (`Channel::key()`; the cache holds a copy of the channel, so a later score at a reused address cannot match), the excluded staves and the Concert Pitch style; the record is dropped on every `Score::changesChannel()` notification (sent by `Score::endCmd` for every committed non-empty command and by `Score::undoRedo` after every undo and redo, `cmd.cpp:397, 445`), by `clearHarmonicDecodeCache` and `clearHarmonicDecodeCacheForTesting`; bypassed (fresh produce, nothing stored) while `undoStack()->hasActiveCommand()` or with no undo stack; a failed produce is never stored; the legacy arm unchanged; the "later concern" comment in the bridge corrected. New test file `notationnoteseam_recordcache_tests.cpp` (6 tests). `undo.h` not changed.
- **Expected effect, written before:** one whole-score decode per score state for a status-bar click, the context menu and a rest query; "Tune as" and region tuning unchanged (they run inside a command and bypass); no answer changes; no golden moves; the 6 new tests fail at the counter commit and pass after.
- **Proof:** applied clean (its CMakeLists line beside P1's, no conflict); build exit 0; suite: composing 1187, notation `74 tests … PASSED 70`, 4 skipped (+6), snapshot 14/13/1 (**no golden moved**; the suite ran in about 7 min instead of 25), regressions passed, 178 OK, 4 OK; own tests (`NotationNoteSeamRecordCache.*`, `NotationNoteSeamRecordArm.*`, `Notation_DecodeCacheTests.*`) `17 tests PASSED`, with `[ NOTE ] note seam record cache: the deleted score's address was REUSED by a later load`.
- **Timing** (act 6, alone; Appendix F): a cache hit costs about 0.14 ms per query (median `funnelPerQueryMs` 0.14175 / 0.14555 / 0.1443 / 0.1427 ms on the chorale, the mazurka, bwv806 prelude, Mozart K279); the first query after each edit still pays one produce (`produceColdMs` 5,237.61 / 8,313.58 / 21,721.6 / 26,974.3). The committed record before (`tools/notation_seams/noteseam_latency.json`, its `funnel_per_query_ms` median) was 5,226.5 / 8,435.3 / 21,652.1 / 26,992.1 ms per query. The sweep rewrote that tracked file; it was copied out and restored (`git checkout HEAD`).
- **Notes:** a known limit, written in the code: an edit made with no command open (`UndoStack::pushAndPerform`'s direct path, "layout() outside of a command (load)") or with the stack locked and no command open (`MasterNotation::setupNewScore`) sends no notification. `ARCHITECTURE.md:221-222` still says the record arm does "a whole-score produce per invocation … a record cache is a later measured concern" (#10; not edited).

### M0 — the recorded figures the grader fixes reach (no code change)

- `figures.py` (scratchpad `M0/figures.py`) grades the analysis outputs M0 made **once** with the counter commit's binary copy (2,043 `batch_analyze` runs, manifest with each run's sha256) plus a frozen copy of `tools/corpus/{baroque,jazz,default}`; the before run at the counter commit (15 runnable figures, `ok`; a second run identical on every row), the after run by the session (act 5) once M1, M2 and M3 were committed. **Appendix A is its table, verbatim.**
- **At the counter commit the a8 columns, the count inventory and the label tables reproduce their committed records exactly.** Records the before run does not reproduce (older code or corpus, not the graders): the L6 key-area figure (record 7.4/0.1, before 5.77/0.08), `fold_assignment.json`, `wir_alignment_probe.json`, the per-corpus cross-corpus figures.
- **Not runnable, and why** (the piece's list): the ten `run_*_validation.py` drivers (their `--skip-cpp` reuses files only in a folder the driver makes itself, so it would run `ninja_build_rel`'s binary; their figure is in the `dcml_summaries` rows); `run_validation.py`; `c1_reliability`, `theta_fit`, `calibration_fit` (dumps in `C:/tmp/c1` no driver makes); `classify_key_disagreement`, `measure_joint_probe` (run `batch_analyze` themselves); `probe_run`, `fit_run`, `search_run`, `adoption_measure`, `gen_window_study`, `gen_note_tables` (hours of decoding and/or fixed output paths; their grading goes through `a8.build_piece_grid`); `applied_chord_stake_2026_08_02/*.json` (generator not in the repository); several dump-dependent reports; about 30 historical diagnostics.
- **No committed record of the DCML summaries' `rn_agree_pct`** exists (the drivers write to the untracked `tools/reports/`).
- **The hard stop** (act 5 step 2, a measurement): `python tools/a8_rebaseline_measure.py --out-dir <scratchpad>/M0/a8_after` exit 0, `python tools/robust_stop_diff.py --candidate <scratchpad>/M0/a8_after` exit 0, last line: `OVERALL: PASS (hard stop = class-(b) duration non-increase + WiR coverage non-shrink, all presets)`; run-level set-diff 0 added, 0 removed.
- **Note:** M0's first test wrote `C:\s\MS\test\a8\`, `C:\s\MS\test\fold_assignment\` and two `.pyc` files by mistake; it removed them and the session verified the tree (no `test/` folder; the changed-paths count unchanged).

### M4 — When in Rome alignment, measured (no repair, no patch)

- Method: the a8 grader's five modules copied from the counter commit into the scratchpad, each module's `__file__` asserted there, data paths set after import; each cause corrected alone by handing the unchanged grader a corrected tick per label; a plumbing variant reproduces the plain run exactly; a piece-level bootstrap (2,000 resamples) gives each change's 95 % interval. **The check before the corrected columns passed:** at the counter commit the copy gives exactly block (A)'s columns (77.03 / 64.12 / 56.14 / 78.42, 1,817,280) and its `summary.json` equals the committed one on all three presets. **Appendix B is its file, verbatim.**
- **The numbers** (from Appendix B §3): root-agree 77.0341 % at the counter commit; with (a) split measures corrected alone 83.1030 (+6.0689; 95 % [+5.1559, +7.0794]); (b) RomanText beat units alone 77.0919 (+0.0578); (c) the pickup bar alone 77.1694 (+0.1353). The class-(b) hard-stop duration 1,817,280 → (a) 1,321,920 (−495,360), (b) 1,812,480, (c) 1,829,760 (+12,480 — the pickup's first beats become scored: +107,040 ticks of scored duration, so a duration stop compares unlike denominators).
- **Per cause:** (a) 156 pieces, 838 labels, 684,360 ticks displaced (root sounding at the label's tick 378 → 800 of 838); (b) 1 piece (bwv123.6, 3/2), 23 labels; (c) 219 pieces, 233 labels.
- **A surprise for the user (#13), not a STOP:** OI-184 called the alignment problem negligible by duration; on the joint arm, the split-measure placement alone hides about six points of root agreement and 27 % of the hard-stop duration — the ratified joint-arm figures understate its agreement.

## 4. Act 5 — the figures after (Appendix A) and what moved

- **The a8 ratified columns did not move** (root 77.0341, RN 64.1184, key home 56.1427, key local 78.4161, class-(b) 1,817,280, runs 4,547, on all three presets). **What moved in a8:** the bucket split, `key_disagree` −18,720 and `quality_disagree` +18,720 ticks on every preset (M3).
- **The DCML-TSV summaries:** the weighted root agreement rises (time-overlap 64.1672 → 64.8632, M1) and the weighted RN agreement falls (time-overlap 44.7954 → 41.4392; anchored 37.9646 → 34.0927; M2); Bach `classify`: `full_agree` 6,280 → 5,877, `chord_agree_key_differs` 5,381 → 5,784 (M2).
- **`--cross-corpus`, `--wir-bach`, the DLC baseline:** root up (M1), quality and key buckets shift (M3); `wir_bach_rn` root and RN unchanged, `key_disagree` 1,549 → 1,514, `quality_disagree` 147 → 182.
- **The L6 key track:** key-area GT count 3,558 → 3,562; precision unchanged; tonic-and-mode match unchanged.
- **The count inventory** (`tools/joint_estimator/count_inventory.json`): its quality tokens move (Dom7 1,871 → 2,861, HalfDim7 0 → 545, …) and both normalization gaps go to 0 (545 → 0, 1,999 → 0) — the committed file no longer reproduces from HEAD's code in its quality-keyed blocks. The label tables are unchanged (they do not read `extract_quality`).

### Act 6's timings (their lines are in §3, P1 and P2, and Appendices E and F)

They ran after every piece was committed and act 5 was done, P1's from 20:03:10 to 20:04:56 and
P2's from 20:05 to about 20:17, one after the other; **nothing else ran meanwhile** (no subagent, build, test or
capture; the four reviewers were started after P2's timing ended). No piece was held, so no timing was skipped.

## 5. Slips corrected

None. Every patch applied without a conflict (P2's CMakeLists line sits beside P1's without a clash); every build passed first time.

## 6. Departures

1. **The build wrapper.** `powershell Start-Process … -Wait` kept waiting after ninja exited 0 on the counter build (a compiler child process lingered); the session stopped that wrapper (the build had finished) and ran the suite directly. Later builds used a synchronous `& build.bat` call. The binary copy for M0, M4 and P4 was made after the counter build and before the counter commit (the same binary; `--help` exit 0, no DLL needed).
2. **Act 3 started while act 2 step 4 ran.** The act-2 DualArm capture took 82.5 min; the ten pieces were started while it ran (no piece reads it; it runs only the main tree's binary; act 4 runs it again just before P1).
3. **A running exe renamed.** To relink for P3 while the act-2 capture held `pipeline_snapshot_tests.exe`, the running exe was renamed (`…_act2cap.exe`); every later capture ran from a copy in `ninja_build_rel/` (`…_p1before.exe`, `…_p1after.exe`, `notation_tests_p1before.exe`, `notation_tests_p1after.exe`), so no capture blocked a build and no build changed a running capture. The five copies were deleted at the end.
4. **The order of act 4.** The instruction's order is M1, M2, M3, P3, P1, P2, M5, P4. P3 returned before M0 and went first (C++ only, no Python piece could go before M0). **M5 and P4 were taken before P1**, although P1 had returned, because P1's before captures ran for hours; M5 and P4 touch only `tools/batch_analyze.cpp`, three `tools/joint_estimator` generators and tests, none of P1's or P2's files. M5 was applied only after act 5 step 1 had finished.
5. **P1's fix applied while its split "before" capture ran.** The split capture before the fix ran from `notation_tests_p1before.exe`, built with the tests patch only; the fix was applied, built and proved while it finished (its binary could not change). P1's DualArm "before" was likewise taken from a copy at `2730e35f29`.
6. **Patches made against the hash.** The repository's hook (D-253) refuses `git diff … HEAD`; every code piece made its patch with `git diff --binary dce4ea8f40…` (the worktree's HEAD), the same content. The session used `tools/audit/changed_paths.py` in place of `git status --porcelain` for the same reason.
7. **A worktree-only test error.** In the fresh worktrees `test_metric_scripts.TestCharacteriseBirFalse.test_main_validates_manifest_then_runs` errors (CONTAMINATION: a fixture checked out with CRLF under `core.autocrlf=true`); it does not occur in the main tree, where every Python run passed.
8. **M2 wrote its expected effect from the brief and the row read before the change, not as a separate note** (its own statement).

## 7. The reviewers (act 6)

Four fresh reviewers, each given only the commits, their rows, rule 3 and the question. No commit was changed
because of them. Each says whether a point changes what a fix decides; the points that do, or that need a decision:

- **Reviewer 3, P1 (changes what the fix decides — the user's ratification, #14):** the committed behavior difference on `bach_bwv806_prelude`, split-and-slur on, is larger than the piece's cents-only comparison showed. In full (Appendix D): track 1 A4 at tick 12960 loses its forward tie (the new code cuts a tie the old code kept, 12960 → 14400), and the A4 at 14400 is no longer a tie continuation and is tuned +2.000 ¢ instead of 0.000; track 5's held C♯3 is kept as one tied chain (14400 tied forward, −11.700 ¢ instead of −13.700; 15120 tied back) where the old code broke it into three untied notes (the note at 14880 exists only before). Structural, not only offsets.
- **Reviewer 2, M5 (changes what the fix decides, in part):** the five C++ writers stamp the repository's run-time HEAD, not the build — the "record of the build" half of OI-391 is not delivered for them (declared in the commit, the code and `--help`); and there is no re-runnable test for the five C++ writers (the regression script has no pattern; the session's proof script is in the scratchpad only).
- **Reviewer 3, P2 (scope of the gain only):** "Tune as" gets no benefit — it opens a command before querying, so the bypass always produces; serving the cache inside an open command until its first change would need the user's decision.
- **Reviewer 1, M1 — a surprise outside the row (#13):** the RomanText path misreads When in Rome files **converted from DCML**, which keep DCML's spelling: Corelli `Op1No01/3/analysis.txt` m8, `#viio` in D minor (the leading tone C♯) is rooted on D. In minor keys: 1,913 `#vii…` primaries (and 1,799 more inside a minor tonicized key), 111 `#vi`, 51 `bVI`, 23 `bVII`, 53 such applied targets, in 421 files, 396 of them DCML conversions, none under the chorales. The a8 and BIR figures read only chorales and do not move; whether another graded consumer reads the converted files is not established.
- **Other points (none changes a decision):**
  - Reviewer 1: 24 TSV regions move only because of `##`/`bb` (Beethoven op. 131/i local keys `bbII`, `bbV`; Liszt `bbVII`; Chopin `##vio`), 3 of them enter the graded set — the row's effect column does not name them; the moved-row count is 12,986 (root) and 887 (local key), not the row's estimate of 11,381; `test_applied_targets_by_the_rule` never calls the parser; the parser comment's description of music21's CAUTIONARY setting is incomplete; `item7_minor_sharp_check.py` can no longer run (#16).
  - Reviewer 2: M2 and M3 each fail on the parent's code (39 and 21 failures) and do exactly their rows; M3 keeps today's cut for unrecognized slashes (`I6/4`, `V7/N`; every one gets the right token); M3 leaves stale comments in `gen_count_inventory.py` (83-89, 126, 301, 332-335) and `normalize.py:10-13` and makes `count_inventory.json` non-reproducible from HEAD in its quality-keyed blocks; M5 refuses on existence, not on being tracked; a Python stamp failure now raises (C++ writes null); refusal and failure share exit status 1; H-7.9-4 (three degree patterns) stays open.
  - Reviewer 3: the counter matches the instruction's text and counts failed produces too; P1's count tests are real checks (13 and 25 before), its parity test is not a check of the fix; the duplicated lookup (#6) needs a row; P2's six tests each fail on the code before it, test 6 ran with the address actually reused; P2's "cleared when its score goes" is met by key identity, not by clearing (memory only); the add-chord-symbols / Roman / Nashville loop (`notationinteraction.cpp:8302-8311`) produces the whole-score record once per selected note inside an open command — OI-386's pattern, not in any row; the P2 timing shows hits only, the first query after an edit still costs one produce.
  - Reviewer 4: P3 does exactly its row; its test fails on the old code by reading (it was not run red); `chordsymbolformatter.cpp:72` comment stale; P2's Concert Pitch key is now redundant for the note model (harmless); P4 avoids, in one place, a framework defect that is recorded nowhere; P4's exit codes are not on disk (the session quotes them above, from its console); Butterworth and Holst still produce empty analyses with exit 0.

## 8. For the user

**What moved, and by how much.**
- The ratified gate figures (block (A)) **did not move**: root 77.03, RN 64.12, key 56.14 / 78.42, the hard-stop duration 1,817,280; the hard stop passes with no run added or removed. Inside a8 only the split between "key disagrees" and "quality disagrees" moved: 18,720 ticks from the first to the second (M3).
- The DCML-table figures moved as expected: weighted root agreement up (M1, minor-key `#vii` and `vi` now rooted as the DCML annotators mean them; time-overlap +0.70, beat-snap +0.33, anchored +0.06 points), weighted Roman-numeral agreement down (M2, IV no longer counted as agreeing with I; −3.36, −3.79, −3.87 points). Every number is in Appendix A.
- The joint estimator's count inventory now counts 990 more dominant sevenths, 545 half-diminished sevenths and fewer triads, and its two recorded "gaps" fall to zero (M3). The committed inventory file is now stale against the code.
- **Golden files: none moved** in any piece.

**The re-baseline to rule (CLAUDE.md #22).** No gate figure requires one. To rule: whether to regenerate the committed records the grader fixes now contradict — `tools/joint_estimator/count_inventory.json` (and its stale comments), and the a8 bucket split in `tools/robust_stop/summary.json` / `manifest.json` (the class-(b) duration and every column are unchanged, so the hard stop itself does not move). The DCML summaries have no committed record to re-baseline.

**Your ratification is needed (#14):**
1. **P1** changes, on one score of the corpus (`bach_bwv806_prelude`, region tuning with split-and-slur on), which notes stay tied and three notes' tuning by 2 cents: the old code read the score after its own earlier edits in the same call; the new code reads the analysis made before any edit, the same one the rest of the call reads. Every other score and setting is identical. Revert = one commit (`3077235ff7`).
2. **P4** avoids the crash by not running the program's teardown on the joint path (the standard path already does this). The defect that crashed — a stale callback in the framework's teardown — is not fixed and is recorded nowhere yet.
3. **M5**: the five C++ writers stamp the repository's commit at run time, not the commit the binary was built from. Accept that as the record, or keep that half of OI-391 open.

**Surprises to see before anything is built on them (#13):**
- **M4:** the misplaced split measures hide about 6 points of root agreement on the joint arm (+6.07, 95 % [+5.16, +7.08]) and 27 % of the hard-stop duration. A repair would change the gate's denominators (the pickup repair even raises the hard-stop duration while every percentage rises), so its gate protocol must be written first (#22).
- **M1's reviewer:** When in Rome files converted from DCML are read with music21's rule, which misroots their minor-key `#vii` and `#vi` (none of the chorales; the a8 figures unaffected).
- **P3:** orchestral scores with transposing instruments now analyze differently (the Dvořák cello concerto II flips from C major to G major, which is its key) — any corpus measurement with transposing staves moves.

**Open-items rows whose status the run's results would change (proposed, not written):**

| Row | Proposed |
|---|---|
| OI-385 | DCML side fixed by M1; the RomanText side and the CAUTIONARY note stay; `item7_minor_sharp_check.py` no longer runs at HEAD |
| OI-386 | fixed by P1 (produces per call 1), pending the user's ratification of the bwv806 difference |
| OI-387 | remedy 1 done for the status bar and the context menu (P2); "Tune as" still produces per call |
| OI-388 | the abort avoided by P4; the framework teardown defect and the two empty decodes (OI-215) remain |
| OI-389 | fixed by P3; its effect on scores with transposing staves is large |
| OI-390 | measured by M4 (Appendix B); the repair is open |
| OI-391 | refusal done for all eight writers; the build stamp delivered for the three Python generators only |
| OI-186 | the slashed-figure and `/o` parts fixed by M3; the `maj` inversions (`has_majm7`) remain |
| OI-203 | the record cache built (P2) |
| OI-246 | the spelling half removed at Layer 1 by P3 |
| OI-184 | re-measured on the joint arm by M4 (cause c) |

**New rows proposed:** (1) the framework's `ModulesIoCBase::reset()` stale-callback teardown defect (and the ten diagnostic return paths still exposed to it); (2) the RomanText convention for When in Rome files converted from DCML; (3) the note-seam lookup duplicated in `notationtuningbridge.cpp` (#6; expose `buildNoteContextFromRecord`); (4) the add-chord-symbols / Roman / Nashville loop producing the whole-score record once per selected note; (5) `has_majm7` reading major-seventh inversions as Dom7; (6) the stale comments and record after M3 (`gen_count_inventory.py`, `normalize.py`, `count_inventory.json`) and the specification text still naming `n->tpc()` or "a record cache is a later concern" (`cowork_tpc_capability_design.md`, `ARCHITECTURE.md:221-222, 8243`, `note_model.h`, `chordsymbolformatter.cpp:72`); (7) no re-runnable test for M5's five C++ writers.

## 9. Where the evidence is

The session's scratchpad (`C:\Users\vince\AppData\Local\Temp\claude\s\579797358681\scratchpad\`, not durable) holds
every suite run (`suite_<tag>/`), every build log, each piece's folder (patches, returns, M0's `figures.py`,
`analysis/` and `before/`/`after/`, M4's scripts and runs, P1's captures and comparisons, P4's debugger traces),
and the four reviews (`R1/` to `R4/review.md`). The appendices below carry the measured tables verbatim.

## Appendix A — M0's table of the recorded figures, before and after (compare.md)

*Source: `M0/compare.md` in the session's scratchpad (sha256 c6ce5a5513956ee4), the whole file, verbatim; headings demoted two levels.*

| figure | record | before | after | change |
|---|---|---|---|---|
| meta: repo HEAD | | dce4ea8f40 | 2730e35f29 | DIFFERS |
| meta: sha256 tools/dcml_parser.py | | 6c433f87457b | cc4ca7553660 | DIFFERS |
| meta: sha256 tools/compare_analyses.py | | cc990c0a81f3 | 6682e92e2ee0 | DIFFERS |
| meta: sha256 tools/compare_rn.py | | 398204f0c88c | a63eee6cc3e5 | DIFFERS |
| a8: status | tools/robust_stop/manifest.json + summary.json; docs/rules/gate_and_preset_policy.md block (A) | ok | ok | same |
| a8: baroque.root_agree_pct | recorded 77.0341 | 77.0341 | 77.0341 | 0 |
| a8: baroque.rn_agree_pct | recorded 64.1184 | 64.1184 | 64.1184 | 0 |
| a8: baroque.key_agree_pct | recorded 56.1427 | 56.1427 | 56.1427 | 0 |
| a8: baroque.key_agree_pct_local | recorded 78.4161 | 78.4161 | 78.4161 | 0 |
| a8: baroque.key_parse_fail_pct | recorded 0.0000 | 0.0000 | 0.0000 | 0 |
| a8: baroque.class_b_root_disagree_dur | recorded 1817280 | 1817280 | 1817280 | 0 |
| a8: baroque.class_a_root_disagree_dur | recorded 89040 | 89040 | 89040 | 0 |
| a8: baroque.root_disagree_dur | recorded 1906320 | 1906320 | 1906320 | 0 |
| a8: baroque.variant_b_root_fail_runs | recorded 4547 | 4547 | 4547 | 0 |
| a8: baroque.variant_a_root_fail_runs | recorded 1468 | 1468 | 1468 | 0 |
| a8: baroque.batch_stop_count | recorded 515 | 515 | 515 | 0 |
| a8: baroque.scored_dur | recorded 8300640 | 8300640 | 8300640 | 0 |
| a8: baroque.wir_covered | recorded 326 | 326 | 326 | 0 |
| a8: baroque.bucket_dur.exact | recorded 3845400 | 3845400 | 3845400 | 0 |
| a8: baroque.bucket_dur.partial | recorded 1476840 | 1476840 | 1476840 | 0 |
| a8: baroque.bucket_dur.key_disagree | recorded 979680 | 979680 | 960960 | -18720 |
| a8: baroque.bucket_dur.quality_disagree | recorded 92400 | 92400 | 111120 | +18720 |
| a8: baroque.bucket_dur.root_err | recorded 1906320 | 1906320 | 1906320 | 0 |
| a8: jazz.root_agree_pct | recorded 77.0341 | 77.0341 | 77.0341 | 0 |
| a8: jazz.rn_agree_pct | recorded 64.1184 | 64.1184 | 64.1184 | 0 |
| a8: jazz.key_agree_pct | recorded 56.1427 | 56.1427 | 56.1427 | 0 |
| a8: jazz.key_agree_pct_local | recorded 78.4161 | 78.4161 | 78.4161 | 0 |
| a8: jazz.key_parse_fail_pct | recorded 0.0000 | 0.0000 | 0.0000 | 0 |
| a8: jazz.class_b_root_disagree_dur | recorded 1817280 | 1817280 | 1817280 | 0 |
| a8: jazz.class_a_root_disagree_dur | recorded 89040 | 89040 | 89040 | 0 |
| a8: jazz.root_disagree_dur | recorded 1906320 | 1906320 | 1906320 | 0 |
| a8: jazz.variant_b_root_fail_runs | recorded 4547 | 4547 | 4547 | 0 |
| a8: jazz.variant_a_root_fail_runs | recorded 1468 | 1468 | 1468 | 0 |
| a8: jazz.batch_stop_count | recorded 515 | 515 | 515 | 0 |
| a8: jazz.scored_dur | recorded 8300640 | 8300640 | 8300640 | 0 |
| a8: jazz.wir_covered | recorded 326 | 326 | 326 | 0 |
| a8: jazz.bucket_dur.exact | recorded 3845400 | 3845400 | 3845400 | 0 |
| a8: jazz.bucket_dur.partial | recorded 1476840 | 1476840 | 1476840 | 0 |
| a8: jazz.bucket_dur.key_disagree | recorded 979680 | 979680 | 960960 | -18720 |
| a8: jazz.bucket_dur.quality_disagree | recorded 92400 | 92400 | 111120 | +18720 |
| a8: jazz.bucket_dur.root_err | recorded 1906320 | 1906320 | 1906320 | 0 |
| a8: default.root_agree_pct | recorded 77.0341 | 77.0341 | 77.0341 | 0 |
| a8: default.rn_agree_pct | recorded 64.1184 | 64.1184 | 64.1184 | 0 |
| a8: default.key_agree_pct | recorded 56.1427 | 56.1427 | 56.1427 | 0 |
| a8: default.key_agree_pct_local | recorded 78.4161 | 78.4161 | 78.4161 | 0 |
| a8: default.key_parse_fail_pct | recorded 0.0000 | 0.0000 | 0.0000 | 0 |
| a8: default.class_b_root_disagree_dur | recorded 1817280 | 1817280 | 1817280 | 0 |
| a8: default.class_a_root_disagree_dur | recorded 89040 | 89040 | 89040 | 0 |
| a8: default.root_disagree_dur | recorded 1906320 | 1906320 | 1906320 | 0 |
| a8: default.variant_b_root_fail_runs | recorded 4547 | 4547 | 4547 | 0 |
| a8: default.variant_a_root_fail_runs | recorded 1468 | 1468 | 1468 | 0 |
| a8: default.batch_stop_count | recorded 515 | 515 | 515 | 0 |
| a8: default.scored_dur | recorded 8300640 | 8300640 | 8300640 | 0 |
| a8: default.wir_covered | recorded 326 | 326 | 326 | 0 |
| a8: default.bucket_dur.exact | recorded 3845400 | 3845400 | 3845400 | 0 |
| a8: default.bucket_dur.partial | recorded 1476840 | 1476840 | 1476840 | 0 |
| a8: default.bucket_dur.key_disagree | recorded 979680 | 979680 | 960960 | -18720 |
| a8: default.bucket_dur.quality_disagree | recorded 92400 | 92400 | 111120 | +18720 |
| a8: default.bucket_dur.root_err | recorded 1906320 | 1906320 | 1906320 | 0 |
| dcml_summaries: status | records/cc/reports/cc_metric_rebaseline_report.md §2 (cross-corpus weighted; per-DCML and per-ours); records/cc/reports/cc_measurement_pipeline_audit.md; records/cc/reports/cc_metric_round2_report.md and tools/corpus_registry.json (per-corpus run_*_validation agree_pct; Bach full_agree / overall from run_validation.py) | ok | ok | same |
| dcml_summaries: dvorak.time-overlap.agree_pct |  | 73.6010 | 73.6010 | 0 |
| dcml_summaries: dvorak.time-overlap.rn_agree_pct |  | 58.1509 | 56.3260 | -1.8249 |
| dcml_summaries: dvorak.anchored.agree_pct |  | 48.5583 | 48.3617 | -0.1966 |
| dcml_summaries: dvorak.anchored.rn_agree_pct |  | 39.7772 | 37.0249 | -2.7523 |
| dcml_summaries: chopin.time-overlap.agree_pct |  | 73.2743 | 73.6828 | +0.4085 |
| dcml_summaries: chopin.time-overlap.rn_agree_pct |  | 49.0129 | 46.1402 | -2.8727 |
| dcml_summaries: chopin.anchored.agree_pct |  | 65.1134 | 65.2619 | +0.1485 |
| dcml_summaries: chopin.anchored.rn_agree_pct |  | 44.8238 | 41.8659 | -2.9579 |
| dcml_summaries: corelli.time-overlap.agree_pct |  | 74.2757 | 75.2159 | +0.9402 |
| dcml_summaries: corelli.time-overlap.rn_agree_pct |  | 53.8209 | 50.1039 | -3.7170 |
| dcml_summaries: corelli.anchored.agree_pct |  | 54.9196 | 55.3361 | +0.4165 |
| dcml_summaries: corelli.anchored.rn_agree_pct |  | 41.9563 | 37.7550 | -4.2013 |
| dcml_summaries: mozart.time-overlap.agree_pct |  | 58.5299 | 59.1524 | +0.6225 |
| dcml_summaries: mozart.time-overlap.rn_agree_pct |  | 43.3497 | 40.0335 | -3.3162 |
| dcml_summaries: mozart.anchored.agree_pct |  | 41.9627 | 41.8962 | -0.0665 |
| dcml_summaries: mozart.anchored.rn_agree_pct |  | 36.1876 | 31.8696 | -4.3180 |
| dcml_summaries: schumann.time-overlap.agree_pct |  | 74.1546 | 74.1546 | 0 |
| dcml_summaries: schumann.time-overlap.rn_agree_pct |  | 62.8019 | 60.1449 | -2.6570 |
| dcml_summaries: schumann.anchored.agree_pct |  | 51.3602 | 51.2514 | -0.1088 |
| dcml_summaries: schumann.anchored.rn_agree_pct |  | 45.7018 | 42.4374 | -3.2644 |
| dcml_summaries: tchaikovsky.time-overlap.agree_pct |  | 61.1966 | 61.4815 | +0.2849 |
| dcml_summaries: tchaikovsky.time-overlap.rn_agree_pct |  | 39.1453 | 36.6382 | -2.5071 |
| dcml_summaries: tchaikovsky.anchored.agree_pct |  | 48.3623 | 47.7607 | -0.6016 |
| dcml_summaries: tchaikovsky.anchored.rn_agree_pct |  | 32.5869 | 29.8797 | -2.7072 |
| dcml_summaries: grieg.time-overlap.agree_pct |  | 60.2298 | 60.8527 | +0.6229 |
| dcml_summaries: grieg.time-overlap.rn_agree_pct |  | 34.9114 | 31.2846 | -3.6268 |
| dcml_summaries: grieg.anchored.agree_pct |  | 53.4168 | 53.4781 | +0.0613 |
| dcml_summaries: grieg.anchored.rn_agree_pct |  | 33.7995 | 29.5424 | -4.2571 |
| dcml_summaries: beethoven.time-overlap.agree_pct |  | 60.4752 | 61.4041 | +0.9289 |
| dcml_summaries: beethoven.time-overlap.rn_agree_pct |  | 43.1557 | 39.7079 | -3.4478 |
| dcml_summaries: beethoven.anchored.agree_pct |  | 51.3755 | 51.7685 | +0.3930 |
| dcml_summaries: beethoven.anchored.rn_agree_pct |  | 39.3069 | 35.5091 | -3.7978 |
| dcml_summaries: bach_suites.time-overlap.agree_pct |  | 62.5236 | 62.6706 | +0.1470 |
| dcml_summaries: bach_suites.time-overlap.rn_agree_pct |  | 44.4048 | 41.1295 | -3.2753 |
| dcml_summaries: bach_suites.anchored.agree_pct |  | 40.6532 | 39.7787 | -0.8745 |
| dcml_summaries: bach_suites.anchored.rn_agree_pct |  | 30.1151 | 26.0998 | -4.0153 |
| dcml_summaries: WEIGHTED.beat-snap.movements |  | 520 | 520 | 0 |
| dcml_summaries: WEIGHTED.beat-snap.aligned |  | 29933 | 29933 | 0 |
| dcml_summaries: WEIGHTED.beat-snap.agree_pct |  | 58.3236 | 58.6577 | +0.3341 |
| dcml_summaries: WEIGHTED.beat-snap.rn_scoreable |  | 29933 | 29933 | 0 |
| dcml_summaries: WEIGHTED.beat-snap.rn_agree_pct |  | 42.3613 | 38.5728 | -3.7885 |
| dcml_summaries: WEIGHTED.beat-snap.rn_agree_in_root_disagree |  | 982 | 612 | -370 |
| dcml_summaries: WEIGHTED.beat-snap.rn_disagree_in_root_agree |  | 5760 | 6624 | +864 |
| dcml_summaries: WEIGHTED.beat-snap.bass_is_root_in_disagree |  | 7356 | 7291 | -65 |
| dcml_summaries: WEIGHTED.time-overlap.movements |  | 520 | 520 | 0 |
| dcml_summaries: WEIGHTED.time-overlap.aligned |  | 62214 | 62214 | 0 |
| dcml_summaries: WEIGHTED.time-overlap.agree_pct |  | 64.1672 | 64.8632 | +0.6960 |
| dcml_summaries: WEIGHTED.time-overlap.rn_scoreable |  | 62214 | 62214 | 0 |
| dcml_summaries: WEIGHTED.time-overlap.rn_agree_pct |  | 44.7954 | 41.4392 | -3.3562 |
| dcml_summaries: WEIGHTED.time-overlap.rn_agree_in_root_disagree |  | 1510 | 1031 | -479 |
| dcml_summaries: WEIGHTED.time-overlap.rn_disagree_in_root_agree |  | 13562 | 15604 | +2042 |
| dcml_summaries: WEIGHTED.time-overlap.bass_is_root_in_disagree |  | 13167 | 12863 | -304 |
| dcml_summaries: WEIGHTED.anchored.bass_is_root_in_disagree |  | 26600 | 26581 | -19 |
| dcml_summaries: WEIGHTED.anchored.total_dcml |  | 90851 | 90851 | 0 |
| dcml_summaries: WEIGHTED.anchored.scoreable |  | 90731 | 90732 | +1 |
| dcml_summaries: WEIGHTED.anchored.agree_pct |  | 50.4337 | 50.4960 | +0.0623 |
| dcml_summaries: WEIGHTED.anchored.rn_scoreable |  | 90732 | 90732 | 0 |
| dcml_summaries: WEIGHTED.anchored.rn_agree_pct |  | 37.9646 | 34.0927 | -3.8719 |
| dcml_summaries: WEIGHTED.anchored.rn_agree_in_root_disagree |  | 4217 | 2514 | -1703 |
| dcml_summaries: WEIGHTED.anchored.rn_disagree_in_root_agree |  | 15530 | 17397 | +1867 |
| dcml_summaries: BACH.m21.overall_agreement_pct |  | 44.1849 | 41.3495 | -2.8354 |
| dcml_summaries: BACH.m21.chord_id_on_aligned_pct |  | 82.0446 | 82.0446 | 0 |
| dcml_summaries: BACH.rntxt.beat-snap.root_agree_pct |  | 78.8153 | 78.8153 | 0 |
| dcml_summaries: BACH.rntxt.beat-snap.rn_agree_pct |  | 72.3477 | 70.0971 | -2.2506 |
| dcml_summaries: BACH.rntxt.time-overlap.root_agree_pct |  | 75.9424 | 75.9424 | 0 |
| dcml_summaries: BACH.rntxt.time-overlap.rn_agree_pct |  | 70.5486 | 67.9666 | -2.5820 |
| dcml_summaries: BACH.m21.classify.full_agree |  | 6280 | 5877 | -403 |
| dcml_summaries: BACH.m21.classify.near_agree |  | 0 | 0 | 0 |
| dcml_summaries: BACH.m21.classify.chord_agree_rn_differs |  | 0 | 0 | 0 |
| dcml_summaries: BACH.m21.classify.chord_agree_key_differs |  | 5381 | 5784 | +403 |
| dcml_summaries: BACH.m21.classify.chord_disagree |  | 2552 | 2552 | 0 |
| dcml_summaries: BACH.m21.classify.unaligned |  | 0 | 0 | 0 |
| cross_corpus_rn: status | records/cc/reports/cc_metric_rebaseline_report.md §2 (per-corpus, compare_rn.py --cross-corpus) | ok | ok | same |
| cross_corpus_rn: dvorak.root_agree_pct |  | 73.6010 | 73.6010 | 0 |
| cross_corpus_rn: dvorak.rn_agree_pct |  | 53.6496 | 53.6496 | 0 |
| cross_corpus_rn: dvorak.key_disagree |  | 116 | 116 | 0 |
| cross_corpus_rn: dvorak.quality_disagree |  | 48 | 48 | 0 |
| cross_corpus_rn: chopin.root_agree_pct |  | 73.2843 | 73.6828 | +0.3985 |
| cross_corpus_rn: chopin.rn_agree_pct |  | 44.9619 | 45.1600 | +0.1981 |
| cross_corpus_rn: chopin.key_disagree |  | 1482 | 1495 | +13 |
| cross_corpus_rn: chopin.quality_disagree |  | 598 | 600 | +2 |
| cross_corpus_rn: corelli.root_agree_pct |  | 74.2757 | 75.2159 | +0.9402 |
| cross_corpus_rn: corelli.rn_agree_pct |  | 49.0325 | 49.3276 | +0.2951 |
| cross_corpus_rn: corelli.key_disagree |  | 1930 | 1961 | +31 |
| cross_corpus_rn: corelli.quality_disagree |  | 379 | 407 | +28 |
| cross_corpus_rn: mozart.root_agree_pct |  | 58.5299 | 59.1524 | +0.6225 |
| cross_corpus_rn: mozart.rn_agree_pct |  | 38.3934 | 38.6089 | +0.2155 |
| cross_corpus_rn: mozart.key_disagree |  | 1249 | 1266 | +17 |
| cross_corpus_rn: mozart.quality_disagree |  | 433 | 450 | +17 |
| cross_corpus_rn: schumann.root_agree_pct |  | 74.1546 | 74.1546 | 0 |
| cross_corpus_rn: schumann.rn_agree_pct |  | 58.4541 | 58.4541 | 0 |
| cross_corpus_rn: schumann.key_disagree |  | 53 | 53 | 0 |
| cross_corpus_rn: schumann.quality_disagree |  | 12 | 12 | 0 |
| cross_corpus_rn: tchaikovsky.root_agree_pct |  | 61.1966 | 61.4815 | +0.2849 |
| cross_corpus_rn: tchaikovsky.rn_agree_pct |  | 34.7009 | 34.7009 | 0 |
| cross_corpus_rn: tchaikovsky.key_disagree |  | 338 | 340 | +2 |
| cross_corpus_rn: tchaikovsky.quality_disagree |  | 127 | 130 | +3 |
| cross_corpus_rn: grieg.root_agree_pct |  | 60.2298 | 60.8527 | +0.6229 |
| cross_corpus_rn: grieg.rn_agree_pct |  | 28.4884 | 28.6130 | +0.1246 |
| cross_corpus_rn: grieg.key_disagree |  | 1600 | 1629 | +29 |
| cross_corpus_rn: grieg.quality_disagree |  | 693 | 700 | +7 |
| cross_corpus_rn: beethoven.root_agree_pct |  | 60.4752 | 61.4041 | +0.9289 |
| cross_corpus_rn: beethoven.rn_agree_pct |  | 38.0019 | 38.3279 | +0.3260 |
| cross_corpus_rn: beethoven.key_disagree |  | 3797 | 3877 | +80 |
| cross_corpus_rn: beethoven.quality_disagree |  | 1235 | 1290 | +55 |
| cross_corpus_rn: bach_suites.root_agree_pct |  | 62.5236 | 62.6706 | +0.1470 |
| cross_corpus_rn: bach_suites.rn_agree_pct |  | 39.9748 | 40.1008 | +0.1260 |
| cross_corpus_rn: bach_suites.key_disagree |  | 786 | 794 | +8 |
| cross_corpus_rn: bach_suites.quality_disagree |  | 288 | 281 | -7 |
| cross_corpus_rn: AGG.movements |  | 520 | 520 | 0 |
| cross_corpus_rn: AGG.matched |  | 62213 | 62214 | +1 |
| cross_corpus_rn: AGG.exact |  | 16953 | 16975 | +22 |
| cross_corpus_rn: AGG.partial |  | 7804 | 7930 | +126 |
| cross_corpus_rn: AGG.key_disagree |  | 11351 | 11531 | +180 |
| cross_corpus_rn: AGG.quality_disagree |  | 3813 | 3918 | +105 |
| cross_corpus_rn: AGG.root_err |  | 22292 | 21860 | -432 |
| cross_corpus_rn: AGG.root_aligned |  | 62213 | 62214 | +1 |
| cross_corpus_rn: AGG.root_agree |  | 39921 | 40354 | +433 |
| cross_corpus_rn: AGG.kd_eq_global |  | 2765 | 2822 | +57 |
| cross_corpus_rn: AGG.kd_ne_global |  | 8586 | 8709 | +123 |
| cross_corpus_rn: AGG.keyparse_fail |  | 816 | 816 | 0 |
| cross_corpus_rn: AGG.rn_agree_pct |  | 39.7939 | 40.0312 | +0.2373 |
| cross_corpus_rn: AGG.root_agree_pct |  | 64.1683 | 64.8632 | +0.6949 |
| cross_corpus_rn: AGG.grid.rn_agree_pct |  | 34.3052 | 34.5019 | +0.1967 |
| cross_corpus_rn: AGG.grid.exact_pct |  | 22.8672 | 22.8985 | +0.0313 |
| cross_corpus_rn: AGG.grid.partial_pct |  | 11.4379 | 11.6034 | +0.1655 |
| cross_corpus_rn: AGG.grid.key_disagree_pct |  | 16.0837 | 16.3051 | +0.2214 |
| cross_corpus_rn: AGG.grid.quality_disagree_pct |  | 6.1553 | 6.0818 | -0.0735 |
| cross_corpus_rn: AGG.grid.root_err_pct |  | 43.4558 | 43.1112 | -0.3446 |
| cross_corpus_rn: AGG.quality_pairs.distinct |  | 68 | 63 | -5 |
| cross_corpus_rn: AGG.quality_pair.Maj->Dom7 |  | 1060 | 1065 | +5 |
| cross_corpus_rn: AGG.quality_pair.Min->Maj |  | 559 | 558 | -1 |
| cross_corpus_rn: AGG.quality_pair.Maj->Min |  | 307 | 315 | +8 |
| cross_corpus_rn: AGG.quality_pair.Dom7->Maj |  | 228 | 229 | +1 |
| cross_corpus_rn: AGG.quality_pair.Min->Dom7 |  | 156 | 156 | 0 |
| cross_corpus_rn: AGG.quality_pair.Dim->Maj |  | 141 | 141 | 0 |
| cross_corpus_rn: AGG.quality_pair.Min->Dim |  | 102 | 109 | +7 |
| cross_corpus_rn: AGG.quality_pair.Min->Min7 |  | 97 | n/a | n/a |
| cross_corpus_rn: AGG.quality_pair.HalfDim7->Dim |  | n/a | 136 | n/a |
| wir_bach_rn: status | records/cc/reports/cc_metric_build_l0l1_report.md, cc_key_grading_rebaseline_report.md (compare_rn.py --wir-bach) | ok | ok | same |
| wir_bach_rn: covered |  | 326 | 326 | 0 |
| wir_bach_rn: total |  | 352 | 352 | 0 |
| wir_bach_rn: matched |  | 13052 | 13052 | 0 |
| wir_bach_rn: rn_agree_pct |  | 62.9482 | 62.9482 | 0 |
| wir_bach_rn: root_agree_pct |  | 75.9424 | 75.9424 | 0 |
| wir_bach_rn: exact |  | 6550 | 6550 | 0 |
| wir_bach_rn: partial |  | 1666 | 1666 | 0 |
| wir_bach_rn: key_disagree |  | 1549 | 1514 | -35 |
| wir_bach_rn: quality_disagree |  | 147 | 182 | +35 |
| wir_bach_rn: root_err |  | 3140 | 3140 | 0 |
| wir_bach_rn: kd_S1_eq_global |  | 601 | 575 | -26 |
| wir_bach_rn: kd_S2_ne_global |  | 948 | 939 | -9 |
| wir_bach_rn: keyparse_fail |  | 0 | 0 | 0 |
| wir_bach_rn: grid.scored_dur |  | 8300640 | 8300640 | 0 |
| wir_bach_rn: grid.rn_agree_pct |  | 61.4063 | 61.4063 | 0 |
| wir_bach_rn: grid.exact_pct |  | 44.2954 | 44.2954 | 0 |
| wir_bach_rn: grid.partial_pct |  | 17.1110 | 17.1110 | 0 |
| wir_bach_rn: grid.key_disagree_pct |  | 11.2835 | 11.0608 | -0.2227 |
| wir_bach_rn: grid.quality_disagree_pct |  | 1.1030 | 1.3257 | +0.2227 |
| wir_bach_rn: grid.root_err_pct |  | 26.2071 | 26.2071 | 0 |
| dlc_baseline: status | records/cc/reports/cc_corpus_wave1_report.md (run_dlc_baseline.py results) | ok | ok | same |
| dlc_baseline: bach_solo.root_agree_pct |  | 49.7900 | 50.2400 | +0.4500 |
| dlc_baseline: bach_solo.rn_agree_pct |  | 26.1900 | 26.2500 | +0.0600 |
| dlc_baseline: bartok_bagatelles.root_agree_pct |  | 45.9000 | 46.4500 | +0.5500 |
| dlc_baseline: bartok_bagatelles.rn_agree_pct |  | 8.5400 | 8.6500 | +0.1100 |
| dlc_baseline: beethoven_piano_sonatas.root_agree_pct |  | 61.1200 | 61.9400 | +0.8200 |
| dlc_baseline: beethoven_piano_sonatas.rn_agree_pct |  | 36.6600 | 36.9300 | +0.2700 |
| dlc_baseline: c_schumann_lieder.root_agree_pct |  | 70.1400 | 70.4400 | +0.3000 |
| dlc_baseline: c_schumann_lieder.rn_agree_pct |  | 46.3000 | 46.7600 | +0.4600 |
| dlc_baseline: couperin_clavecin.root_agree_pct |  | n/a | n/a | n/a |
| dlc_baseline: couperin_clavecin.rn_agree_pct |  | n/a | n/a | n/a |
| dlc_baseline: couperin_concerts.root_agree_pct |  | 67.7400 | 67.8900 | +0.1500 |
| dlc_baseline: couperin_concerts.rn_agree_pct |  | 43.0600 | 43.1300 | +0.0700 |
| dlc_baseline: debussy_suite_bergamasque.root_agree_pct |  | 57.4800 | 59.0900 | +1.6100 |
| dlc_baseline: debussy_suite_bergamasque.rn_agree_pct |  | 25.6600 | 26.5400 | +0.8800 |
| dlc_baseline: frescobaldi_fiori_musicali.root_agree_pct |  | 69.9300 | 71.3200 | +1.3900 |
| dlc_baseline: frescobaldi_fiori_musicali.rn_agree_pct |  | 24.3600 | 24.8300 | +0.4700 |
| dlc_baseline: handel_keyboard.root_agree_pct |  | 60.0000 | 60.0000 | 0 |
| dlc_baseline: handel_keyboard.rn_agree_pct |  | 51.7600 | 51.7600 | 0 |
| dlc_baseline: jc_bach_sonatas.root_agree_pct |  | 64.8300 | 64.9600 | +0.1300 |
| dlc_baseline: jc_bach_sonatas.rn_agree_pct |  | 45.1200 | 45.1900 | +0.0700 |
| dlc_baseline: kleine_geistliche_konzerte.root_agree_pct |  | 84.9700 | 85.5000 | +0.5300 |
| dlc_baseline: kleine_geistliche_konzerte.rn_agree_pct |  | 30.0000 | 30.1700 | +0.1700 |
| dlc_baseline: kozeluh_sonatas.root_agree_pct |  | 66.4000 | 67.4500 | +1.0500 |
| dlc_baseline: kozeluh_sonatas.rn_agree_pct |  | 43.6200 | 44.0500 | +0.4300 |
| dlc_baseline: liszt_pelerinage.root_agree_pct |  | 50.3500 | 51.8200 | +1.4700 |
| dlc_baseline: liszt_pelerinage.rn_agree_pct |  | 22.8100 | 23.2300 | +0.4200 |
| dlc_baseline: mahler_kindertotenlieder.root_agree_pct |  | 50.4900 | 50.7800 | +0.2900 |
| dlc_baseline: mahler_kindertotenlieder.rn_agree_pct |  | 20.9700 | 20.9700 | 0 |
| dlc_baseline: medtner_tales.root_agree_pct |  | 55.4700 | 55.6200 | +0.1500 |
| dlc_baseline: medtner_tales.rn_agree_pct |  | 23.3900 | 23.4600 | +0.0700 |
| dlc_baseline: mendelssohn_quartets.root_agree_pct |  | 62.8400 | 64.1800 | +1.3400 |
| dlc_baseline: mendelssohn_quartets.rn_agree_pct |  | 33.1700 | 33.6400 | +0.4700 |
| dlc_baseline: monteverdi_madrigals.root_agree_pct |  | 80.9900 | 81.6700 | +0.6800 |
| dlc_baseline: monteverdi_madrigals.rn_agree_pct |  | 41.0000 | 41.1800 | +0.1800 |
| dlc_baseline: pergolesi_stabat_mater.root_agree_pct |  | 74.9000 | 76.4700 | +1.5700 |
| dlc_baseline: pergolesi_stabat_mater.rn_agree_pct |  | 54.1200 | 54.9000 | +0.7800 |
| dlc_baseline: peri_euridice.root_agree_pct |  | 57.8000 | 57.7500 | -0.0500 |
| dlc_baseline: peri_euridice.rn_agree_pct |  | 25.6000 | 25.6000 | 0 |
| dlc_baseline: pleyel_quartets.root_agree_pct |  | 66.5400 | 67.4500 | +0.9100 |
| dlc_baseline: pleyel_quartets.rn_agree_pct |  | 44.7600 | 44.9200 | +0.1600 |
| dlc_baseline: poulenc_mouvements_perpetuels.root_agree_pct |  | 48.1200 | 48.1200 | 0 |
| dlc_baseline: poulenc_mouvements_perpetuels.rn_agree_pct |  | 31.5800 | 31.5800 | 0 |
| dlc_baseline: rachmaninoff_piano.root_agree_pct |  | 58.8900 | 61.1100 | +2.2200 |
| dlc_baseline: rachmaninoff_piano.rn_agree_pct |  | 33.0200 | 33.4900 | +0.4700 |
| dlc_baseline: ravel_piano.root_agree_pct |  | 56.2200 | 56.2200 | 0 |
| dlc_baseline: ravel_piano.rn_agree_pct |  | 19.6900 | 19.6900 | 0 |
| dlc_baseline: scarlatti_sonatas.root_agree_pct |  | n/a | n/a | n/a |
| dlc_baseline: scarlatti_sonatas.rn_agree_pct |  | n/a | n/a | n/a |
| dlc_baseline: schubert_winterreise.root_agree_pct |  | 69.4600 | 71.1200 | +1.6600 |
| dlc_baseline: schubert_winterreise.rn_agree_pct |  | 46.1900 | 46.3600 | +0.1700 |
| dlc_baseline: schulhoff_suite_dansante_en_jazz.root_agree_pct |  | 54.4400 | 54.4400 | 0 |
| dlc_baseline: schulhoff_suite_dansante_en_jazz.rn_agree_pct |  | 11.3400 | 11.3400 | 0 |
| dlc_baseline: schumann_liederkreis.root_agree_pct |  | 66.1700 | 67.0000 | +0.8300 |
| dlc_baseline: schumann_liederkreis.rn_agree_pct |  | 47.0000 | 47.1700 | +0.1700 |
| dlc_baseline: sweelinck_keyboard.root_agree_pct |  | 81.0900 | 83.2200 | +2.1300 |
| dlc_baseline: sweelinck_keyboard.rn_agree_pct |  | 26.9500 | 27.9000 | +0.9500 |
| dlc_baseline: wagner_overtures.root_agree_pct |  | 60.1900 | 60.9600 | +0.7700 |
| dlc_baseline: wagner_overtures.rn_agree_pct |  | 28.0800 | 28.0800 | 0 |
| dlc_baseline: wf_bach_sonatas.root_agree_pct |  | 56.9500 | 57.4500 | +0.5000 |
| dlc_baseline: wf_bach_sonatas.rn_agree_pct |  | 34.0400 | 34.2900 | +0.2500 |
| dlc_baseline: ALL.root_agree_pct |  | 65.6649 | 66.4711 | +0.8062 |
| dlc_baseline: ALL.rn_agree_pct |  | 33.6571 | 33.9229 | +0.2658 |
| dlc_baseline: ALL.rn_matched |  | 85545 | 85547 | +2 |
| dlc_baseline: ALL.key_disagree |  | 20650 | 20906 | +256 |
| dlc_baseline: ALL.quality_disagree |  | 6731 | 6938 | +207 |
| dlc_baseline: ALL.root_err |  | 29372 | 28683 | -689 |
| dlc_baseline: ALL.analyze_fail |  | 5 | 5 | 0 |
| dlc_baseline: ALL.grid.rn_agree_pct |  | 28.9424 | 29.1417 | +0.1993 |
| dlc_baseline: ALL.grid.root_agree_pct |  | 57.8075 | 58.1956 | +0.3881 |
| l6_key_track: status | records/cc/reports/cc_l6_build_report.md (key-area P/R) | ok | ok | same |
| l6_key_track: ABC.tonicmode_match_pct |  | 63.6364 | 63.6364 | 0 |
| l6_key_track: bach_en_fr_suites.tonicmode_match_pct |  | 89.8876 | 89.8876 | 0 |
| l6_key_track: chopin_mazurkas.tonicmode_match_pct |  | 71.4286 | 71.4286 | 0 |
| l6_key_track: corelli.tonicmode_match_pct |  | 70.2532 | 70.2532 | 0 |
| l6_key_track: cpe_bach_keyboard.tonicmode_match_pct |  | 65.6250 | 65.6250 | 0 |
| l6_key_track: dvorak_silhouettes.tonicmode_match_pct |  | 83.3333 | 83.3333 | 0 |
| l6_key_track: grieg_lyric_pieces.tonicmode_match_pct |  | 66.1972 | 66.1972 | 0 |
| l6_key_track: mozart_piano_sonatas.tonicmode_match_pct |  | 96.5517 | 96.5517 | 0 |
| l6_key_track: schumann_kinderszenen.tonicmode_match_pct |  | 84.6154 | 84.6154 | 0 |
| l6_key_track: tchaikovsky_seasons.tonicmode_match_pct |  | 83.3333 | 83.3333 | 0 |
| l6_key_track: beethoven_piano_sonatas.tonicmode_match_pct |  | 77.1429 | 77.1429 | 0 |
| l6_key_track: wagner_overtures.tonicmode_match_pct |  | 50.0000 | 50.0000 | 0 |
| l6_key_track: liszt_pelerinage.tonicmode_match_pct |  | 52.6316 | 52.6316 | 0 |
| l6_key_track: rachmaninoff_piano.tonicmode_match_pct |  | 81.8182 | 81.8182 | 0 |
| l6_key_track: schulhoff_suite_dansante_en_jazz.tonicmode_match_pct |  | 0.0000 | 0.0000 | 0 |
| l6_key_track: monteverdi_madrigals.tonicmode_match_pct |  | 40.0000 | 40.0000 | 0 |
| l6_key_track: ALL.keyarea.matched |  | 3 | 3 | 0 |
| l6_key_track: ALL.keyarea.gt |  | 3558 | 3562 | +4 |
| l6_key_track: ALL.keyarea.ours |  | 52 | 52 | 0 |
| l6_key_track: ALL.keyarea.precision_pct |  | 5.7692 | 5.7692 | 0 |
| l6_key_track: ALL.keyarea.recall_pct |  | 0.0843 | 0.0842 | -0.0001 |
| l6_key_track: ALL.tonicmode_match |  | 559 | 559 | 0 |
| l6_key_track: ALL.tonicmode_total |  | 766 | 766 | 0 |
| l6_key_track: ALL.tonicmode_match_pct |  | 72.9765 | 72.9765 | 0 |
| l6_key_track: ALL.boundary.precision_pct (control) |  | 33.7918 | 33.7918 | 0 |
| l6_key_track: ALL.boundary.recall_pct (control) |  | 19.3377 | 19.3377 | 0 |
| l6_key_track: ALL.movements_ok |  | 718 | 718 | 0 |
| l6_key_track: ALL.movements_fail |  | 0 | 0 | 0 |
| count_inventory: status | tools/joint_estimator/count_inventory.json (+ count_inventory_summary.txt) | ok | ok | same |
| count_inventory: totals.labels | recorded 18418 | 18418 | 18418 | 0 |
| count_inventory: totals.transition_pairs | recorded 16372 | 16372 | 16372 | 0 |
| count_inventory: totals.key_changes | recorded 1720 | 1720 | 1720 | 0 |
| count_inventory: normalized_classes.distinct | recorded 228 | 228 | 228 | 0 |
| count_inventory: raw_labels.distinct | recorded 230 | 230 | 230 | 0 |
| count_inventory: raw_unnormalized.count | recorded 2 | 2 | 2 | 0 |
| count_inventory: gap.halfdim_sigil_read_as_non_halfdim | recorded 545 | 545 | 0 | -545 |
| count_inventory: gap.seventh_figure_read_as_triad_quality | recorded 1999 | 1999 | 0 | -1999 |
| count_inventory: quality_token.Aug | recorded 27 | 27 | 25 | -2 |
| count_inventory: quality_token.Aug7 | recorded 3 | 3 | 5 | +2 |
| count_inventory: quality_token.Dim | recorded 981 | 981 | 873 | -108 |
| count_inventory: quality_token.Dim7 | recorded 192 | 192 | 300 | +108 |
| count_inventory: quality_token.Dom7 | recorded 1871 | 1871 | 2861 | +990 |
| count_inventory: quality_token.Maj | recorded 9814 | 9814 | 8824 | -990 |
| count_inventory: quality_token.Maj7 | recorded 88 | 88 | 88 | 0 |
| count_inventory: quality_token.Min | recorded 5089 | 5089 | 4190 | -899 |
| count_inventory: quality_token.Min7 | recorded 351 | 351 | 705 | +354 |
| count_inventory: sensitive.V6_to_vihalfdim | recorded 2 | 2 | 2 | 0 |
| count_inventory: sensitive.vihalfdim_to_IV | recorded 3 | 3 | 3 | 0 |
| count_inventory: sensitive.i_to_IVraised6 | recorded 40 | 40 | 40 | 0 |
| count_inventory: sensitive.vi_to_appliedTo_vi | recorded 11 | 11 | 11 | 0 |
| count_inventory: sensitive.applied_not_resolving_to_target | recorded 154 | 154 | 154 | 0 |
| count_inventory: sensitive.V_to_vi | recorded 236 | 236 | 236 | 0 |
| count_inventory: digest (provenance removed) | recorded 7d7d4efef4f4b444 | 7d7d4efef4f4b444 | de9b9af58e6853f4 | DIFFERS |
| count_inventory: quality_token.HalfDim7 |  | n/a | 545 | n/a |
| label_tables: status | tools/joint_estimator/tables_*.json, table_fit_inventory.json (records/cc/reports/cc_label_table_fit_report.md) | ok | ok | same |
| label_tables: digest.table_fit_inventory.json | recorded cf8251353acf7a82 | cf8251353acf7a82 | cf8251353acf7a82 | same |
| label_tables: digest.tables_all.json | recorded 1c675c4af69bd3b2 | 1c675c4af69bd3b2 | 1c675c4af69bd3b2 | same |
| label_tables: digest.tables_fold0.json | recorded c0c2585eb7621e4e | c0c2585eb7621e4e | c0c2585eb7621e4e | same |
| label_tables: digest.tables_fold1.json | recorded 3cd9af9538c02186 | 3cd9af9538c02186 | 3cd9af9538c02186 | same |
| label_tables: digest.tables_fold2.json | recorded a53ce3fe10058166 | a53ce3fe10058166 | a53ce3fe10058166 | same |
| label_tables: digest.tables_fold3.json | recorded 5ee5886dd1f20581 | 5ee5886dd1f20581 | 5ee5886dd1f20581 | same |
| label_tables: digest.tables_fold4.json | recorded 2afb2be77529f4f6 | 2afb2be77529f4f6 | 2afb2be77529f4f6 | same |
| fold_assignment: status | tools/joint_estimator/fold_assignment.json | ok | ok | same |
| fold_assignment: digest (provenance removed) | recorded 332669d69587ff47 | 5863fd0d448cea0f | 5863fd0d448cea0f | same |
| fold_assignment: fold0.stems | recorded 61 | 66 | 66 | 0 |
| fold_assignment: fold1.stems | recorded 66 | 66 | 66 | 0 |
| fold_assignment: fold2.stems | recorded 67 | 66 | 66 | 0 |
| fold_assignment: fold3.stems | recorded 65 | 65 | 65 | 0 |
| fold_assignment: fold4.stems | recorded 67 | 63 | 63 | 0 |
| wir_alignment_probe: status | tools/joint_estimator/wir_alignment_probe.json | ok | ok | same |
| wir_alignment_probe: digest (provenance removed) | recorded 9bf893eb7b7c988d | 5d357c0e8785c2ef | 5d357c0e8785c2ef | same |
| oracle_root_metric: status | records/cc/reports/cc_key_grading_rebaseline_report.md, cc_harness_group_report.md | ok | ok | same |
| oracle_root_metric: emit-json digest |  | 61231d992c197400 | 61231d992c197400 | same |
| oracle_root_metric: stdout digest |  | e725fc2ea02a76c1 | e725fc2ea02a76c1 | same |
| oracle_root_metric: stdout lines |  | 24 | 24 | 0 |
| mode_grading_probe: status | records/cc/reports/cc_mode_grading_adjudication_probe_report.md | ok | ok | same |
| mode_grading_probe: json digest |  | 5044c4bc3ceb1d78 | 5044c4bc3ceb1d78 | same |
| inversion_errors: status | the 24/13 (Jazz 35/7) headline (STATUS_ARCHIVE.md; docs/precision_metric_design.md) | ok | ok | same |
| inversion_errors: stdout digest |  | 3d40820ba3ba9f3a | 3d40820ba3ba9f3a | same |
| inversion_errors: stdout lines |  | 78 | 78 | 0 |
| e0_fullspine: status | records/cc/reports/cc_e0_fullspine_report.md | ok | ok | same |
| e0_fullspine: stdout digest |  | dc2b2399fea42bf3 | ff01d2bd8693cdd5 | DIFFERS |
| e0_fullspine: stdout lines |  | 516 | 516 | 0 |
| stepM_l5: status | records/cc/reports/cc_phase5c_stepM_report.md | ok | ok | same |
| stepM_l5: stdout digest |  | 1963332181de8b76 | 81be3d1fa6dda568 | DIFFERS |
| stepM_l5: stdout lines |  | 493 | 493 | 0 |

## Appendix B — M4's measurement of the When in Rome alignment (alignment.md)

*Source: `M4/alignment.md` in the session's scratchpad (sha256 95063276fb5ac8ca), the whole file, verbatim; headings demoted two levels.*

### M4 — When in Rome alignment, measured (run 1 of the fix plan; no repair, no patch)

Generated 2026-12-21T17:12:20+01:00 by `m4_report.py` from the runs in this folder (no number typed by hand). Counter commit `dce4ea8f40dbf2512d4881b59f6d952c83cd819f`. Nothing in the repository was written; no build; `batch_analyze` was not run (the committed `.ours.json` corpus is the grader's input).

#### 1. Method

- **The grader copies.** `a8_rebaseline_measure.py`, `compare_analyses.py`, `compare_rn.py`, `characterise_bir_false.py`, `dcml_parser.py` taken with `git show <counter>:tools/<file>` into this folder (the closure of a8's imports from `tools/`: no other module of `tools/` is imported). This folder is first on `sys.path`; no entry resolving to the main tree's `tools/` is on it (the copies' own lines insert `<scratchpad>/tools`, which does not exist); every grader module's `__file__` was asserted to be in this folder (`runs/*/modules.json`). Data paths set after import: `a8.WIR_DIR`, `characterise_bir_false._CORPUS_DIR`/`_WIR_DIR`, `compare_rn.REPO_ROOT`/`WIR_BASE_DEFAULT`, `dcml_parser._TRANSPOSE_OFFSETS_PATH` (to the main tree's `tools/robust_stop/corpus_transposition_offsets.json`; its load asserted non-empty). The corpus root is the main tree's `tools/corpus` (read only).
- **How a cause is corrected.** The grader places each When in Rome label by `_dcml_tick_for(measure, beat, anchors, tpb)`, the anchors rebuilt from our regions' (measure, beat). Each variant computes every label's tick and hands it to the unchanged grader as the label's `abs_tick` (the field `_dcml_time_spans` already prefers), so the cell loop, the self-validation against `grid_score_regions`, the class split and the run merge are the copies' own code. Variant `cur` (every label given the grader's own tick) must equal the plain run `base`: it does, on every column and preset (plumbing check).
  - **(a) split measures:** our regions renumbered with the event map keeping the FIRST xml-measure start of each metrical measure (the score's own start of measure N) instead of the later one (`buildEventMeasMap`'s dict overwrite, `jointfactadapter.cpp:239-253`), then the grader's own `_build_measure_anchors` and `_dcml_tick_for`.
  - **(b) RomanText beat units:** the in-measure offset is music21's `RTBeat(b).getOffset(TimeSignature)` (music21 9.9.1, `romanText/rtObjects.py`: `TimeSignature.getOffsetFromBeat`, beats in the meter's beat unit, `.33`/`.66` read as thirds) under the rntxt's own `Time Signature:` line in force at that measure, instead of (b−1) quarters.
  - **(c) the pickup bar:** an `m0` label in a score with a pickup is moved back by the pickup's padding (nominal bar − actual pickup), music21's `romanText/translate.py` `fixPickupMeasure` (`paddingLeft`).
- **The score's structure** is read from the MusicXML each `.ours.json` was produced from (`tools/corpus/<stem>.xml`), and `buildGrid` and `buildEventMeasMap` are replicated in Python. **Established at the data:** the replication reproduces the (measure, beat) of 13060 of 13060 regions of ours (the baroque preset, 326 graded pieces); `tpb` is 480.0 on every piece.
- **Duration displaced** of a piece = the time in [0, our last region's end) over which the active When in Rome label differs between the counter-commit placement and the corrected one. **Root sounding** = the label's root pitch class is among the notes sounding in the score at the label's tick (a corroborating check of which placement is right; a proxy, not the establishment).
- **Uncertainty:** a piece-level bootstrap (2000 resamples of the graded pieces, fixed seed) of each column's change against the counter commit; 95 % interval. The columns themselves are full-corpus values of a deterministic grader.

#### 2. The check before the corrected columns

- As-at-the-counter-commit columns equal block (A) of `docs/rules/gate_and_preset_policy.md` (root 77.03, RN 64.12, key 56.14 / 78.42, class-(b) 1,817,280): **yes** (measured 77.03 / 64.12 / 56.14 / 78.42 / 1,817,280).
- The run's `summary.json` equals the committed `tools/robust_stop/summary.json` at the counter commit in every field, all three presets: **yes**.
- The three presets give identical columns in every variant: **yes** (inference is preset-independent).
- The per-piece sums used by the bootstrap equal each run's aggregates: **yes**.

#### 3. The a8 columns (every preset; one value since the presets are identical)

| Column | as at the counter commit | (a) split measures corrected alone | (b) RomanText beat units corrected alone | (c) the pickup bar corrected alone | the three corrected together (extra column) |
|---|---|---|---|---|---|
| root-agree % | 77.0341 | 83.1030 (+6.0689; 95 % [+5.1559, +7.0794]) | 77.0919 (+0.0578; 95 % [+0.0000, +0.1760]) | 77.1694 (+0.1353; 95 % [+0.0252, +0.2503]) | 83.2182 (+6.1841; 95 % [+5.2755, +7.1708]) |
| RN-agree % | 64.1184 | 69.2491 (+5.1307; 95 % [+4.3493, +5.9653]) | 64.1705 (+0.0521; 95 % [+0.0000, +0.1584]) | 64.2298 (+0.1114; 95 % [-0.0020, +0.2343]) | 69.3466 (+5.2282; 95 % [+4.4427, +6.0468]) |
| key-agree vs home % | 56.1427 | 56.1427 (+0.0000; 95 % [+0.0000, +0.0000]) | 56.1427 (+0.0000; 95 % [+0.0000, +0.0000]) | 56.4156 (+0.2729; 95 % [+0.2064, +0.3433]) | 56.4156 (+0.2729; 95 % [+0.2064, +0.3433]) |
| key-agree vs local % | 78.4161 | 80.3172 (+1.9011; 95 % [+1.5466, +2.2920]) | 78.4393 (+0.0232; 95 % [+0.0000, +0.0704]) | 78.5539 (+0.1378; 95 % [+0.0677, +0.2035]) | 80.4536 (+2.0375; 95 % [+1.6795, +2.4238]) |
| class-(b) root-disagree duration (the hard stop) | 1,817,280 | 1,321,920 (-495,360; 95 % [-580,800, -420,000]) | 1,812,480 (-4,800; 95 % [-14,400, +0]) | 1,829,760 (+12,480; 95 % [+3,120, +21,840]) | 1,329,600 (-487,680; 95 % [-574,920, -409,920]) |
| class-(a) root-disagree duration | 89,040 | 80,640 (-8,400) | 89,040 (+0) | 89,760 (+720) | 81,360 (-7,680) |
| variant-(b) root-failing runs | 4,547 | 3,719 (-828) | 4,543 (-4) | 4,566 (+19) | 3,734 (-813) |
| scored duration | 8,300,640 | 8,300,640 (+0) | 8,300,640 (+0) | 8,407,680 (+107,040) | 8,407,680 (+107,040) |
| unscored duration | 186,720 | 186,720 (+0) | 186,720 (+0) | 79,680 (-107,040) | 79,680 (-107,040) |

Under (c) the pickup's first beats, unscored at the counter commit (no label covered [0, first label)), become scored, so the scored duration grows; the class-(b) root-disagree DURATION then rises although every agreement percentage rises. A duration hard stop compares unlike denominators across a change of the grader's coverage.

#### 4. Per cause: the pieces, the labels and the duration displaced

| Cause | pieces | labels moved | sum of absolute shifts (ticks) | duration displaced (ticks) | moved labels whose root sounds: at the counter commit → corrected |
|---|---|---|---|---|---|
| (a) split measures corrected alone | 156 | 838 | 1,121,280 | 684,360 | 378 → 800 of 838 |
| (b) RomanText beat units corrected alone | 1 | 23 | 16,320 | 15,120 | 9 → 22 of 23 |
| (c) the pickup bar corrected alone | 219 | 233 | 328,320 | 209,280 | 143 → 232 of 233 |
| the three corrected together (extra column) | 239 | 1094 | 1,465,920 | 908,760 | 530 → 1054 of 1094 |

Over all graded labels (18,418), the root sounds at the label's tick: as at the counter commit 16,864; (a) split measures corrected alone 17,286; (b) RomanText beat units corrected alone 16,877; (c) the pickup bar corrected alone 16,953; the three corrected together (extra column) 17,388.

##### 4a. Split measures

Metrical measures holding two xml measures (`N`/`Na`): 342 in 208 graded pieces. In 218 of them (in 156 pieces) a region of ours starts in the later part, so the grader anchors measure N at the later part's start and every When in Rome label of measure N lands late by the first part's length. In 124 no region of ours is numbered N (none starts in the later part); the grader interpolates N between its neighbors, which gives the right start. OI-390's 188 files with beat ≥ 5.0 (188 on the baroque preset, 187 graded) include the 46 graded pieces whose split measures are all unanchored, and miss the 15 affected pieces none of whose regions carries a beat of 5.0 or more. Checked by hand at bwv101.7: When in Rome's m4 (`IV b2 ii6 d: iv6 b3 V || b4 i`) is xml measures 4 + 4a (ticks 6240–8160); the counter commit places its b1 at 7680.

| piece | labels moved / labels | measures | shifts (ticks × labels) | duration displaced | root sounds (moved) | root-agree duration: counter → corrected |
|---|---|---|---|---|---|---|
| bwv328 | 34 / 228 | 4,8,10,13,17,21,37,41 | -1440×34 | 26,880 | 15 → 32 | 57,960 → 81,120 |
| bwv176.6 | 14 / 80 | 8,12,16 | -1440×14 | 10,080 | 6 → 14 | 21,120 → 29,040 |
| bwv402 | 13 / 88 | 4,6,8 | -1440×13 | 10,080 | 6 → 13 | 22,800 → 30,960 |
| bwv312 | 19 / 85 | 5,9,13 | -1440×19 | 9,840 | 6 → 19 | 14,400 → 21,120 |
| bwv340 | 17 / 98 | 6,10,15 | -1440×17 | 9,840 | 4 → 17 | 22,800 → 29,520 |
| bwv37.6 | 10 / 72 | 4,8,12 | -1440×10 | 9,840 | 4 → 10 | 20,640 → 29,280 |
| bwv383 | 11 / 111 | 11,17,23 | -960×11 | 8,640 | 7 → 11 | 38,640 → 45,840 |
| bwv17.7 | 6 / 89 | 15,22,29 | -960×6 | 7,200 | 5 → 6 | 40,320 → 47,040 |
| bwv419 | 6 / 46 | 4,8 | -1440×6 | 7,200 | 1 → 6 | 12,480 → 18,000 |
| bwv101.7 | 8 / 50 | 4,8 | -1440×8 | 6,720 | 2 → 8 | 13,920 → 19,920 |
| bwv102.7 | 9 / 57 | 4,8 | -1440×9 | 6,720 | 4 → 8 | 14,400 → 18,480 |
| bwv113.8 | 9 / 55 | 4,8 | -1440×9 | 6,720 | 5 → 9 | 11,760 → 16,320 |
| bwv13.6 | 6 / 46 | 4,8 | -1440×6 | 6,720 | 2 → 5 | 16,560 → 22,320 |
| bwv244.54 | 4 / 41 | 4,8 | -1440×4 | 6,720 | 3 → 4 | 13,680 → 19,920 |
| bwv258 | 10 / 48 | 4,8 | -1440×10 | 6,720 | 7 → 10 | 11,040 → 15,120 |
| bwv33.6 | 9 / 66 | 8,12 | -1440×9 | 6,720 | 4 → 8 | 21,120 → 26,880 |
| bwv346 | 7 / 69 | 5,10 | -1440×7 | 6,720 | 4 → 7 | 19,800 → 24,600 |
| bwv347 | 7 / 57 | 4,8 | -1440×7 | 6,720 | 3 → 7 | 14,400 → 18,720 |
| bwv378 | 7 / 61 | 6,12 | -1440×7 | 6,720 | 3 → 7 | 21,840 → 26,400 |
| bwv395 | 8 / 50 | 4,8 | -1440×8 | 6,720 | 2 → 8 | 14,400 → 19,440 |
| bwv399 | 7 / 47 | 4,8 | -1440×7 | 6,720 | 3 → 7 | 15,120 → 19,920 |
| bwv416 | 9 / 55 | 4,8 | -1440×9 | 6,720 | 3 → 9 | 14,880 → 19,680 |
| bwv425 | 8 / 138 | 16,21 | -1440×8 | 6,720 | 1 → 8 | 33,840 → 39,360 |
| bwv45.7 | 4 / 58 | 6,12 | -1440×4 | 6,720 | 2 → 4 | 20,400 → 25,200 |
| bwv47.5 | 7 / 40 | 4,8 | -1440×7 | 6,720 | 0 → 7 | 10,320 → 16,560 |
| bwv48.7 | 9 / 54 | 4,8 | -1440×9 | 6,720 | 0 → 9 | 11,520 → 15,840 |
| bwv86.6 | 9 / 46 | 4,8 | -1440×9 | 6,720 | 6 → 9 | 12,480 → 16,560 |
| bwv89.6 | 8 / 50 | 6,10 | -1440×8 | 6,720 | 2 → 8 | 15,600 → 20,400 |
| bwv94.8 | 4 / 51 | 6,10 | -1440×4 | 6,720 | 2 → 4 | 21,360 → 27,120 |
| bwv244.62 | 4 / 52 | 4,8 | -1440×4 | 6,480 | 3 → 4 | 14,160 → 19,920 |
| bwv257 | 9 / 49 | 4,8 | -1440×9 | 6,480 | 5 → 9 | 9,840 → 14,160 |
| bwv333 | 9 / 59 | 4,8 | -1440×9 | 6,480 | 7 → 8 | 10,560 → 16,080 |
| bwv334 | 11 / 55 | 4,8 | -1440×11 | 6,480 | 5 → 11 | 10,560 → 15,360 |
| bwv386 | 6 / 50 | 4,8 | -1440×6 | 6,480 | 4 → 6 | 15,120 → 19,440 |
| bwv427 | 6 / 52 | 4,8 | -1440×6 | 6,480 | 5 → 6 | 17,280 → 21,720 |
| bwv90.5 | 9 / 58 | 4,8 | -1440×9 | 6,480 | 2 → 9 | 13,920 → 19,200 |
| bwv305 | 10 / 75 | 4,8 | -1440×10 | 6,240 | 5 → 10 | 17,040 → 20,760 |
| bwv382 | 6 / 60 | 4,8 | -1440×3, -960×3 | 6,240 | 2 → 6 | 11,040 → 17,280 |
| bwv426 | 6 / 69 | 6,12 | -1440×2, -960×4 | 6,240 | 5 → 6 | 24,000 → 27,840 |
| bwv108.6 | 11 / 73 | 4,9 | -1440×5, -480×6 | 5,760 | 8 → 11 | 14,520 → 18,840 |
| bwv303 | 12 / 64 | 4,8 | -1440×7, -480×5 | 5,760 | 2 → 12 | 11,400 → 15,720 |
| bwv42.7 | 6 / 113 | 8,13 | -1440×4, -960×2 | 5,760 | 0 → 6 | 37,200 → 42,960 |
| bwv226.2 | 8 / 112 | 11,15 | -1440×6, -960×2 | 5,520 | 4 → 0 | 600 → 600 |
| bwv371 | 7 / 212 | 6,22 | -960×7 | 5,520 | 4 → 7 | 60,120 → 63,480 |
| bwv80.8 | 12 / 64 | 4,9 | -1440×6, -480×6 | 5,520 | 3 → 12 | 15,600 → 19,920 |
| bwv284 | 6 / 70 | 6,11 | -960×6 | 5,280 | 2 → 6 | 19,800 → 24,120 |
| bwv390 | 4 / 87 | 15,22 | -960×4 | 4,800 | 4 → 4 | 35,280 → 40,080 |
| bwv375 | 3 / 47 | 4 | -1440×3 | 3,840 | 2 → 3 | 12,240 → 15,360 |
| bwv394 | 4 / 48 | 8 | -1440×4 | 3,840 | 1 → 3 | 16,080 → 18,480 |
| bwv4.8 | 10 / 56 | 4,8 | -1440×5, -480×5 | 3,840 | 5 → 7 | 7,200 → 8,640 |
| bwv273 | 5 / 50 | 4 | -1440×5 | 3,600 | 1 → 5 | 13,920 → 16,560 |
| bwv103.6 | 4 / 55 | 8 | -1440×4 | 3,360 | 1 → 4 | 15,120 → 17,040 |
| bwv114.7 | 5 / 51 | 4 | -1440×5 | 3,360 | 4 → 5 | 12,960 → 15,600 |
| bwv133.6 | 5 / 41 | 4 | -1440×5 | 3,360 | 0 → 5 | 19,200 → 20,160 |
| bwv14.5 | 7 / 57 | 4 | -1440×7 | 3,360 | 4 → 6 | 14,400 → 15,840 |
| bwv151.5 | 3 / 42 | 4 | -1440×3 | 3,360 | 3 → 3 | 14,640 → 16,560 |
| bwv153.5 | 2 / 47 | 8 | -1440×2 | 3,360 | 1 → 2 | 16,560 → 19,920 |
| bwv16.6 | 5 / 47 | 8 | -1440×5 | 3,360 | 2 → 5 | 15,600 → 18,480 |
| bwv164.6 | 2 / 45 | 4 | -1440×2 | 3,360 | 1 → 2 | 15,840 → 17,760 |
| bwv166.6 | 2 / 36 | 5 | -1440×2 | 3,360 | 1 → 2 | 12,960 → 15,840 |
| bwv168.6 | 3 / 46 | 4 | -1440×3 | 3,360 | 1 → 3 | 13,920 → 16,320 |
| bwv177.5 | 6 / 72 | 4 | -1440×6 | 3,360 | 0 → 6 | 15,840 → 18,480 |
| bwv179.6 | 2 / 45 | 5 | -1440×2 | 3,360 | 1 → 2 | 10,320 → 13,440 |
| bwv183.5 | 4 / 52 | 8 | -1440×4 | 3,360 | 2 → 4 | 14,880 → 17,760 |
| bwv184.5 | 5 / 59 | 9 | -1440×5 | 3,360 | 1 → 5 | 22,560 → 24,000 |
| bwv244.25 | 4 / 54 | 8 | -1440×4 | 3,360 | 2 → 3 | 17,280 → 18,720 |
| bwv244.37 | 3 / 45 | 8 | -1440×3 | 3,360 | 0 → 3 | 16,800 → 19,680 |
| bwv244.44 | 2 / 43 | 8 | -1440×2 | 3,360 | 1 → 2 | 17,280 → 20,400 |
| bwv245.11 | 4 / 47 | 4 | -1440×4 | 3,360 | 2 → 4 | 16,800 → 19,440 |
| bwv245.17 | 4 / 51 | 6 | -1440×4 | 3,360 | 1 → 4 | 15,600 → 18,480 |
| bwv245.26 | 2 / 39 | 4 | -1440×2 | 3,360 | 1 → 2 | 19,200 → 21,600 |
| bwv248.35-3 | 5 / 61 | 7 | -1440×5 | 3,360 | 1 → 5 | 14,640 → 17,760 |
| bwv248.5 | 2 / 53 | 8 | -1440×2 | 3,360 | 1 → 2 | 15,360 → 18,720 |
| bwv254 | 5 / 55 | 7 | -1440×5 | 3,360 | 0 → 5 | 16,560 → 18,960 |
| bwv255 | 5 / 36 | 4 | -1440×5 | 3,360 | 3 → 5 | 11,040 → 13,920 |
| bwv256 | 5 / 48 | 4 | -1440×5 | 3,360 | 4 → 5 | 13,920 → 15,360 |
| bwv272 | 3 / 52 | 8 | -1440×3 | 3,360 | 2 → 3 | 16,800 → 20,160 |
| bwv276 | 12 / 132 | 21,26 | -480×12 | 3,360 | 12 → 1 | 46,080 → 44,160 |
| bwv278 | 6 / 67 | 8 | -1440×6 | 3,360 | 3 → 6 | 14,880 → 17,280 |
| bwv28.6 | 5 / 48 | 8 | -1440×5 | 3,360 | 1 → 5 | 17,040 → 19,200 |
| bwv280 | 4 / 63 | 4 | -1440×4 | 3,360 | 1 → 4 | 19,440 → 21,840 |
| bwv286 | 4 / 26 | 3 | -1440×4 | 3,360 | 1 → 4 | 6,480 → 8,880 |
| bwv287 | 2 / 47 | 4 | -1440×2 | 3,360 | 0 → 2 | 17,520 → 20,400 |
| bwv297 | 4 / 51 | 3 | -1440×4 | 3,360 | 2 → 4 | 15,840 → 18,240 |
| bwv300 | 2 / 60 | 6 | -1440×2 | 3,360 | 2 → 2 | 24,960 → 26,880 |
| bwv307 | 5 / 46 | 4 | -1440×5 | 3,360 | 3 → 5 | 14,880 → 17,280 |
| bwv314 | 4 / 46 | 4 | -1440×4 | 3,360 | 2 → 4 | 13,200 → 16,080 |
| bwv316 | 6 / 56 | 6 | -1440×6 | 3,360 | 5 → 6 | 13,920 → 17,280 |
| bwv317 | 6 / 72 | 8 | -1440×6 | 3,360 | 5 → 6 | 24,960 → 27,120 |
| bwv332 | 4 / 41 | 4 | -1440×4 | 3,360 | 3 → 4 | 11,760 → 13,680 |
| bwv335 | 5 / 36 | 4 | -1440×5 | 3,360 | 2 → 5 | 11,040 → 14,160 |
| bwv336 | 6 / 40 | 4 | -1440×6 | 3,360 | 1 → 6 | 10,320 → 12,720 |
| bwv338 | 6 / 53 | 4 | -1440×6 | 3,360 | 3 → 6 | 12,720 → 14,640 |
| bwv348 | 4 / 50 | 10 | -1440×4 | 3,360 | 2 → 2 | 12,000 → 12,480 |
| bwv350 | 4 / 86 | 9 | -1440×4 | 3,360 | 1 → 4 | 27,840 → 31,200 |
| bwv362 | 2 / 116 | 8 | -1440×2 | 3,360 | 0 → 2 | 36,960 → 40,320 |
| bwv364 | 2 / 38 | 7 | -1440×2 | 3,360 | 1 → 2 | 15,600 → 17,520 |
| bwv367 | 2 / 51 | 6 | -1440×2 | 3,360 | 1 → 2 | 18,480 → 20,880 |
| bwv369 | 2 / 43 | 4 | -1440×2 | 3,360 | 1 → 2 | 17,040 → 20,160 |
| bwv376 | 3 / 47 | 4 | -1440×3 | 3,360 | 3 → 3 | 13,920 → 15,840 |
| bwv377 | 5 / 40 | 4 | -1440×5 | 3,360 | 0 → 5 | 10,560 → 12,480 |
| bwv387 | 6 / 45 | 4 | -1440×6 | 3,360 | 2 → 4 | 11,280 → 13,200 |
| bwv401 | 6 / 53 | 8 | -1440×6 | 3,360 | 4 → 6 | 16,800 → 18,960 |
| bwv417 | 6 / 59 | 8 | -1440×6 | 3,360 | 1 → 6 | 16,800 → 19,320 |
| bwv418 | 3 / 66 | 10 | -1440×3 | 3,360 | 2 → 3 | 22,080 → 25,440 |
| bwv428 | 5 / 65 | 10 | -1440×5 | 3,360 | 1 → 5 | 23,280 → 24,960 |
| bwv429 | 6 / 75 | 12 | -1440×6 | 3,360 | 1 → 6 | 20,400 → 22,320 |
| bwv430 | 4 / 71 | 8 | -1440×4 | 3,360 | 2 → 4 | 22,800 → 23,280 |
| bwv434 | 2 / 42 | 5 | -1440×2 | 3,360 | 1 → 2 | 11,040 → 13,920 |
| bwv44.7 | 4 / 47 | 8 | -1440×4 | 3,360 | 0 → 4 | 18,240 → 20,880 |
| bwv64.4 | 3 / 52 | 10 | -1440×3 | 3,360 | 1 → 3 | 25,200 → 28,560 |
| bwv67.7 | 2 / 34 | 4 | -1440×2 | 3,360 | 1 → 2 | 12,480 → 15,840 |
| bwv84.5 | 4 / 36 | 5 | -1440×4 | 3,360 | 3 → 4 | 10,560 → 13,440 |
| bwv9.7 | 6 / 53 | 4 | -1440×6 | 3,360 | 3 → 6 | 13,680 → 15,360 |
| bwv313 | 5 / 51 | 4 | -1440×5 | 3,240 | 1 → 5 | 10,920 → 13,680 |
| bwv117.4 | 5 / 51 | 4 | -1440×5 | 3,120 | 3 → 5 | 13,200 → 15,120 |
| bwv127.5 | 4 / 57 | 4 | -1440×4 | 3,120 | 3 → 4 | 15,600 → 17,520 |
| bwv153.1 | 4 / 46 | 4 | -1440×4 | 3,120 | 1 → 3 | 11,280 → 13,680 |
| bwv155.5 | 5 / 50 | 4 | -1440×5 | 3,120 | 2 → 5 | 13,440 → 15,720 |
| bwv244.15 | 2 / 43 | 8 | -1440×2 | 3,120 | 1 → 2 | 17,520 → 20,640 |
| bwv245.22 | 4 / 37 | 4 | -1440×4 | 3,120 | 1 → 4 | 10,560 → 12,960 |
| bwv267 | 4 / 76 | 8 | -1440×4 | 3,120 | 0 → 4 | 24,240 → 27,120 |
| bwv270 | 2 / 51 | 8 | -1440×2 | 3,120 | 1 → 2 | 16,800 → 19,920 |
| bwv271 | 2 / 47 | 8 | -1440×2 | 3,120 | 1 → 2 | 15,360 → 18,480 |
| bwv293 | 5 / 42 | 4 | -1440×5 | 3,120 | 5 → 5 | 10,560 → 12,720 |
| bwv302 | 7 / 57 | 8 | -1440×7 | 3,120 | 4 → 7 | 17,760 → 19,800 |
| bwv311 | 2 / 71 | 6 | -1440×2 | 3,120 | 1 → 2 | 22,800 → 25,440 |
| bwv351 | 5 / 45 | 4 | -1440×5 | 3,120 | 2 → 5 | 11,760 → 13,560 |
| bwv374 | 2 / 82 | 6 | -1440×2 | 3,120 | 0 → 2 | 27,120 → 29,280 |
| bwv392 | 4 / 53 | 8 | -1440×4 | 3,120 | 1 → 4 | 17,040 → 19,680 |
| bwv393 | 3 / 50 | 8 | -1440×3 | 3,120 | 1 → 3 | 18,000 → 20,640 |
| bwv415 | 2 / 50 | 4 | -1440×2 | 3,120 | 1 → 2 | 17,760 → 19,920 |
| bwv432 | 4 / 41 | 4 | -1440×4 | 3,120 | 3 → 4 | 9,840 → 12,480 |
| bwv6.6 | 3 / 38 | 4 | -1440×3 | 3,120 | 1 → 3 | 11,760 → 14,160 |
| bwv154.8 | 4 / 64 | 5 | -960×4 | 2,880 | 3 → 4 | 19,800 → 22,680 |
| bwv248.33-3 | 3 / 53 | 5 | -960×3 | 2,880 | 2 → 3 | 19,440 → 21,360 |
| bwv372 | 4 / 74 | 3 | -960×4 | 2,880 | 4 → 4 | 24,240 → 25,680 |
| bwv380 | 4 / 60 | 5 | -960×4 | 2,880 | 3 → 4 | 18,360 → 21,240 |
| bwv410 | 3 / 55 | 5 | -960×3 | 2,880 | 2 → 3 | 23,040 → 24,960 |
| bwv411 | 5 / 69 | 9 | -960×5 | 2,880 | 1 → 5 | 18,720 → 20,880 |
| bwv43.11 | 2 / 40 | 16 | -960×2 | 2,880 | 1 → 2 | 26,640 → 29,520 |
| bwv275 | 3 / 62 | 9 | -960×3 | 2,640 | 2 → 3 | 22,560 → 24,240 |
| bwv409 | 3 / 43 | 6 | -960×3 | 2,640 | 1 → 3 | 19,200 → 21,120 |
| bwv422 | 3 / 58 | 5 | -960×3 | 2,640 | 1 → 3 | 20,640 → 22,560 |
| bwv145.5 | 2 / 46 | 12 | -960×2 | 2,400 | 1 → 2 | 21,120 → 23,040 |
| bwv194.12 | 2 / 36 | 8 | -960×2 | 2,400 | 1 → 2 | 17,520 → 19,920 |
| bwv269 | 2 / 59 | 14 | -960×2 | 2,400 | 1 → 2 | 24,960 → 26,880 |
| bwv295 | 2 / 45 | 8 | -960×2 | 2,400 | 1 → 2 | 18,240 → 20,160 |
| bwv306 | 2 / 45 | 8 | -960×2 | 2,400 | 1 → 2 | 18,000 → 19,440 |
| bwv326 | 2 / 55 | 8 | -960×2 | 2,400 | 1 → 2 | 18,000 → 19,920 |
| bwv327 | 2 / 41 | 8 | -960×2 | 2,400 | 0 → 2 | 18,720 → 20,640 |
| bwv343 | 3 / 59 | 8 | -960×3 | 2,400 | 3 → 3 | 21,360 → 23,280 |
| bwv48.3 | 4 / 37 | 5 | -480×4 | 1,920 | 4 → 2 | 17,280 → 15,840 |
| bwv140.7 | 1 / 69 | 8 | -1440×1 | 1,440 | 0 → 1 | 10,560 → 10,560 |
| bwv261 | 2 / 72 | 11 | -960×2 | 1,440 | 2 → 2 | 19,440 → 19,920 |
| bwv304 | 2 / 68 | 9 | -480×2 | 960 | 2 → 2 | 33,600 → 33,600 |

##### 4b. RomanText beat units

The rntxt meters of the graded labels: 4/4 16,474 labels in 291 pieces, 3/4 1,803 labels in 34 pieces, None 92 labels in 2 pieces, 3/2 39 labels in 1 pieces, 5/4 6 labels in 2 pieces, 2/4 3 labels in 2 pieces, 16/4 1 labels in 1 pieces. Only 3/2 has a beat that is not a quarter (`None` = no `Time Signature:` line in the file: bwv110.7, bwv144.3; both scores are 4/4, left on quarters). No graded piece is in 2/2, 6/8, 9/8 or 12/8. Multi-dot beat tokens (`b1.66.5`), which the grader's parser does not read: 0 in the graded files. rntxt meter against the score's at the same measure: 9 labels differ (bwv261 m11 2/4 vs 4/4, bwv276 m20 5/4 vs 4/4, bwv304 m8 5/4 vs 4/4, bwv324 m7 16/4 vs 4/4; all quarter-beat meters, so (b) does not move them).

| piece | labels moved / labels | measures | shifts (ticks × labels) | duration displaced | root sounds (moved) | root-agree duration: counter → corrected |
|---|---|---|---|---|---|---|
| bwv123.6 | 23 / 39 | 1,2,3,4,5,6,7,9,10,11,13,14,15 | +480×11, +720×2, +960×10 | 15,120 | 9 → 22 | 31,200 → 36,000 |

##### 4c. The pickup bar

Scores with a pickup: 220; with an `m0` label in When in Rome: 219; pickup with no `m0` label: bwv62.6 (When in Rome starts at m1 there); `m0` label with no pickup: 0. OI-184's 207 were counted on the legacy arm (its probe's contingency: 207 both, 12 When-in-Rome-`m0`-only, 1 ours-only); the joint arm's grid numbers every pickup 0, so the 12 join: 207 + 12 = 219 (checked by stem: the probe's 12 m0-only stems are all among the 219; its one ours-only stem is bwv62.6). At the counter commit the m0 label sits on m1's later beat and shadows m1's own label there (the first containing span wins), and [0, first label) is unscored.

| piece | labels moved / labels | measures | shifts (ticks × labels) | duration displaced | root sounds (moved) | root-agree duration: counter → corrected |
|---|---|---|---|---|---|---|
| bwv121.6 | 1 / 55 | 0 | -1440×1 | 1,920 | 1 → 1 | 22,080 → 24,000 |
| bwv384 | 2 / 31 | 0 | -960×2 | 1,920 | 1 → 2 | 12,000 → 12,480 |
| bwv244.10 | 1 / 47 | 0 | -1440×1 | 1,440 | 1 → 1 | 20,400 → 20,400 |
| bwv244.37 | 1 / 45 | 0 | -1440×1 | 1,440 | 1 → 1 | 16,800 → 16,800 |
| bwv244.46 | 1 / 42 | 0 | -1440×1 | 1,440 | 0 → 1 | 15,840 → 16,800 |
| bwv269 | 1 / 59 | 0 | -960×1 | 1,440 | 1 → 1 | 24,960 → 26,400 |
| bwv291 | 1 / 50 | 0 | -1440×1 | 1,440 | 0 → 1 | 18,720 → 19,680 |
| bwv44.7 | 1 / 47 | 0 | -1440×1 | 1,440 | 1 → 1 | 18,240 → 18,240 |
| bwv85.6 | 1 / 62 | 0 | -1440×1 | 1,440 | 1 → 1 | 21,360 → 21,840 |
| bwv244.3 | 1 / 43 | 0 | -1440×1 | 1,200 | 0 → 1 | 16,080 → 16,800 |
| bwv245.11 | 1 / 47 | 0 | -1440×1 | 1,200 | 1 → 1 | 16,800 → 16,800 |
| bwv245.17 | 1 / 51 | 0 | -1440×1 | 1,200 | 0 → 1 | 15,600 → 15,840 |
| bwv333 | 1 / 59 | 0 | -1440×1 | 1,200 | 0 → 1 | 10,560 → 11,280 |
| bwv345 | 1 / 49 | 0 | -1440×1 | 1,200 | 1 → 1 | 16,680 → 16,680 |
| bwv395 | 1 / 50 | 0 | -1440×1 | 1,200 | 1 → 1 | 14,400 → 14,400 |
| bwv398 | 1 / 58 | 0 | -1440×1 | 1,200 | 1 → 1 | 27,840 → 28,320 |
| bwv64.4 | 1 / 52 | 0 | -1440×1 | 1,200 | 1 → 1 | 25,200 → 25,920 |
| bwv101.7 | 1 / 50 | 0 | -1440×1 | 960 | 1 → 1 | 13,920 → 14,400 |
| bwv102.7 | 1 / 57 | 0 | -1440×1 | 960 | 1 → 1 | 14,400 → 14,880 |
| bwv103.6 | 1 / 55 | 0 | -1440×1 | 960 | 0 → 1 | 15,120 → 15,600 |
| bwv104.6 | 1 / 47 | 0 | -1440×1 | 960 | 0 → 1 | 15,240 → 16,200 |
| bwv110.7 | 1 / 44 | 0 | -1440×1 | 960 | 1 → 1 | 5,280 → 5,760 |
| bwv112.5 | 1 / 52 | 0 | -1440×1 | 960 | 0 → 1 | 9,360 → 10,320 |
| bwv113.8 | 1 / 55 | 0 | -1440×1 | 960 | 1 → 1 | 11,760 → 11,760 |
| bwv114.7 | 1 / 51 | 0 | -1440×1 | 960 | 1 → 1 | 12,960 → 12,960 |
| bwv117.4 | 2 / 51 | 0 | -1440×2 | 960 | 1 → 2 | 13,200 → 14,160 |
| bwv13.6 | 1 / 46 | 0 | -1440×1 | 960 | 1 → 1 | 16,560 → 16,560 |
| bwv133.6 | 2 / 41 | 0 | -1440×2 | 960 | 2 → 2 | 19,200 → 19,200 |
| bwv14.5 | 1 / 57 | 0 | -1440×1 | 960 | 1 → 1 | 14,400 → 15,360 |
| bwv144.3 | 1 / 48 | 0 | -1440×1 | 960 | 1 → 1 | 15,360 → 15,840 |
| bwv144.6 | 1 / 63 | 0 | -1440×1 | 960 | 0 → 1 | 21,600 → 22,080 |
| bwv148.6 | 1 / 51 | 0 | -1440×1 | 960 | 1 → 1 | 18,480 → 18,960 |
| bwv151.5 | 1 / 42 | 0 | -1440×1 | 960 | 1 → 1 | 14,640 → 14,640 |
| bwv153.1 | 1 / 46 | 0 | -1440×1 | 960 | 1 → 1 | 11,280 → 11,760 |
| bwv153.5 | 1 / 47 | 0 | -1440×1 | 960 | 0 → 1 | 16,560 → 17,040 |
| bwv155.5 | 1 / 50 | 0 | -1440×1 | 960 | 1 → 1 | 13,440 → 13,920 |
| bwv156.6 | 1 / 54 | 0 | -1440×1 | 960 | 0 → 1 | 20,400 → 20,880 |
| bwv16.6 | 1 / 47 | 0 | -1440×1 | 960 | 0 → 1 | 15,600 → 16,080 |
| bwv166.6 | 1 / 36 | 0 | -1440×1 | 960 | 1 → 1 | 12,960 → 13,440 |
| bwv168.6 | 1 / 46 | 0 | -1440×1 | 960 | 1 → 1 | 13,920 → 13,920 |
| bwv169.7 | 1 / 61 | 0 | -1440×1 | 960 | 1 → 1 | 26,160 → 26,160 |
| bwv17.7 | 1 / 89 | 0 | -960×1 | 960 | 1 → 1 | 40,320 → 40,800 |
| bwv174.5 | 1 / 84 | 0 | -1440×1 | 960 | 0 → 1 | 28,560 → 29,040 |
| bwv176.6 | 1 / 80 | 0 | -1440×1 | 960 | 0 → 1 | 21,120 → 21,600 |
| bwv179.6 | 1 / 45 | 0 | -1440×1 | 960 | 1 → 1 | 10,320 → 10,800 |
| bwv183.5 | 1 / 52 | 0 | -1440×1 | 960 | 1 → 1 | 14,880 → 15,360 |
| bwv184.5 | 1 / 59 | 0 | -1440×1 | 960 | 1 → 1 | 22,560 → 23,040 |
| bwv190.7 | 1 / 59 | 0 | -1440×1 | 960 | 0 → 1 | 25,680 → 26,640 |
| bwv194.12 | 1 / 36 | 0 | -960×1 | 960 | 1 → 1 | 17,520 → 18,000 |
| bwv197.10 | 1 / 38 | 0 | -1440×1 | 960 | 1 → 1 | 12,960 → 13,440 |
| bwv2.6 | 1 / 50 | 0 | -1440×1 | 960 | 1 → 1 | 17,040 → 17,520 |
| bwv20.11 | 1 / 44 | 0 | -1440×1 | 960 | 1 → 1 | 16,800 → 17,280 |
| bwv20.7 | 1 / 44 | 0 | -1440×1 | 960 | 1 → 1 | 13,680 → 14,160 |
| bwv226.2 | 1 / 112 | 0 | -1440×1 | 960 | 1 → 0 | 600 → 120 |
| bwv24.6 | 2 / 66 | 0 | -1440×2 | 960 | 1 → 2 | 22,200 → 22,680 |
| bwv244.25 | 1 / 54 | 0 | -1440×1 | 960 | 0 → 1 | 17,280 → 17,760 |
| bwv244.32 | 1 / 51 | 0 | -1440×1 | 960 | 0 → 1 | 18,000 → 18,480 |
| bwv245.22 | 1 / 37 | 0 | -1440×1 | 960 | 1 → 1 | 10,560 → 11,040 |
| bwv245.26 | 1 / 39 | 0 | -1440×1 | 960 | 1 → 1 | 19,200 → 20,160 |
| bwv245.3 | 1 / 44 | 0 | -1440×1 | 960 | 0 → 1 | 19,200 → 19,680 |
| bwv245.40 | 1 / 88 | 0 | -1440×1 | 960 | 0 → 1 | 16,320 → 16,800 |
| bwv248.35-3 | 1 / 61 | 0 | -1440×1 | 960 | 1 → 1 | 14,640 → 15,600 |
| bwv248.46-5 | 1 / 60 | 0 | -1440×1 | 960 | 0 → 1 | 18,720 → 19,200 |
| bwv248.5 | 2 / 53 | 0 | -1440×2 | 960 | 1 → 2 | 15,360 → 15,360 |
| bwv253 | 1 / 39 | 0 | -1440×1 | 960 | 1 → 1 | 17,760 → 18,240 |
| bwv254 | 1 / 55 | 0 | -1440×1 | 960 | 1 → 1 | 16,560 → 17,040 |
| bwv255 | 1 / 36 | 0 | -1440×1 | 960 | 0 → 1 | 11,040 → 11,520 |
| bwv256 | 1 / 48 | 0 | -1440×1 | 960 | 0 → 1 | 13,920 → 14,400 |
| bwv258 | 1 / 48 | 0 | -1440×1 | 960 | 0 → 1 | 11,040 → 11,520 |
| bwv260 | 1 / 54 | 0 | -1440×1 | 960 | 0 → 1 | 15,840 → 16,800 |
| bwv261 | 1 / 72 | 0 | -1440×1 | 960 | 1 → 1 | 19,440 → 19,920 |
| bwv264 | 1 / 38 | 0 | -1440×1 | 960 | 1 → 1 | 16,920 → 16,920 |
| bwv265 | 1 / 36 | 0 | -1440×1 | 960 | 0 → 1 | 12,000 → 12,480 |
| bwv267 | 1 / 76 | 0 | -1440×1 | 960 | 1 → 1 | 24,240 → 24,720 |
| bwv268 | 1 / 62 | 0 | -1440×1 | 960 | 1 → 1 | 17,760 → 18,720 |
| bwv272 | 2 / 52 | 0 | -1440×2 | 960 | 1 → 2 | 16,800 → 17,280 |
| bwv275 | 1 / 62 | 0 | -1440×1 | 960 | 1 → 1 | 22,560 → 23,040 |
| bwv276 | 1 / 132 | 0 | -1440×1 | 960 | 0 → 1 | 46,080 → 46,560 |
| bwv277 | 1 / 61 | 0 | -1440×1 | 960 | 0 → 1 | 11,520 → 12,000 |
| bwv279 | 1 / 52 | 0 | -1440×1 | 960 | 0 → 1 | 11,160 → 11,640 |
| bwv28.6 | 1 / 48 | 0 | -1440×1 | 960 | 1 → 1 | 17,040 → 17,520 |
| bwv280 | 1 / 63 | 0 | -1440×1 | 960 | 0 → 1 | 19,440 → 20,400 |
| bwv281 | 1 / 35 | 0 | -1440×1 | 960 | 1 → 1 | 13,680 → 14,160 |
| bwv282 | 1 / 36 | 0 | -960×1 | 960 | 1 → 1 | 19,320 → 19,800 |
| bwv285 | 1 / 59 | 0 | -1440×1 | 960 | 0 → 1 | 19,200 → 19,680 |
| bwv286 | 1 / 26 | 0 | -1440×1 | 960 | 1 → 1 | 6,480 → 6,960 |
| bwv287 | 1 / 47 | 0 | -1440×1 | 960 | 0 → 1 | 17,520 → 18,000 |
| bwv288 | 2 / 61 | 0 | -1440×2 | 960 | 2 → 2 | 18,240 → 18,240 |
| bwv289 | 2 / 57 | 0 | -1440×2 | 960 | 0 → 2 | 18,240 → 18,720 |
| bwv290 | 1 / 36 | 0 | -1440×1 | 960 | 0 → 1 | 13,680 → 14,640 |
| bwv296 | 1 / 49 | 0 | -1440×1 | 960 | 1 → 1 | 23,280 → 23,760 |
| bwv297 | 1 / 51 | 0 | -1440×1 | 960 | 1 → 1 | 15,840 → 16,320 |
| bwv298 | 2 / 44 | 0 | -1440×2 | 960 | 2 → 2 | 13,440 → 13,920 |
| bwv299 | 1 / 45 | 0 | -960×1 | 960 | 1 → 1 | 18,000 → 18,480 |
| bwv3.6 | 1 / 40 | 0 | -1440×1 | 960 | 1 → 1 | 12,000 → 12,960 |
| bwv300 | 1 / 60 | 0 | -1440×1 | 960 | 0 → 1 | 24,960 → 25,440 |
| bwv302 | 1 / 57 | 0 | -1440×1 | 960 | 1 → 1 | 17,760 → 17,760 |
| bwv303 | 1 / 64 | 0 | -1440×1 | 960 | 1 → 1 | 11,400 → 11,400 |
| bwv306 | 1 / 45 | 0 | -960×1 | 960 | 1 → 1 | 18,000 → 18,480 |
| bwv308 | 1 / 46 | 0 | -1440×1 | 960 | 0 → 1 | 18,000 → 18,480 |
| bwv311 | 1 / 71 | 0 | -1440×1 | 960 | 0 → 1 | 22,800 → 23,280 |
| bwv312 | 1 / 85 | 0 | -1440×1 | 960 | 1 → 1 | 14,400 → 14,880 |
| bwv313 | 2 / 51 | 0 | -1440×2 | 960 | 1 → 2 | 10,920 → 11,160 |
| bwv314 | 1 / 46 | 0 | -1440×1 | 960 | 1 → 1 | 13,200 → 13,200 |
| bwv316 | 1 / 56 | 0 | -1440×1 | 960 | 0 → 1 | 13,920 → 14,400 |
| bwv322 | 1 / 96 | 0 | -1440×1 | 960 | 0 → 1 | 32,760 → 33,720 |
| bwv326 | 1 / 55 | 0 | -960×1 | 960 | 1 → 1 | 18,000 → 17,520 |
| bwv327 | 1 / 41 | 0 | -960×1 | 960 | 1 → 1 | 18,720 → 18,240 |
| bwv328 | 1 / 228 | 0 | -1440×1 | 960 | 0 → 1 | 57,960 → 58,920 |
| bwv33.6 | 1 / 66 | 0 | -1440×1 | 960 | 0 → 1 | 21,120 → 21,600 |
| bwv334 | 1 / 55 | 0 | -1440×1 | 960 | 1 → 1 | 10,560 → 11,040 |
| bwv335 | 1 / 36 | 0 | -1440×1 | 960 | 1 → 1 | 11,040 → 11,040 |
| bwv336 | 1 / 40 | 0 | -1440×1 | 960 | 1 → 1 | 10,320 → 11,280 |
| bwv338 | 1 / 53 | 0 | -1440×1 | 960 | 1 → 1 | 12,720 → 13,680 |
| bwv340 | 1 / 98 | 0 | -1440×1 | 960 | 0 → 1 | 22,800 → 22,320 |
| bwv341 | 1 / 38 | 0 | -1440×1 | 960 | 0 → 1 | 13,680 → 14,160 |
| bwv343 | 2 / 59 | 0 | -960×2 | 960 | 0 → 2 | 21,360 → 21,840 |
| bwv346 | 1 / 69 | 0 | -1440×1 | 960 | 0 → 1 | 19,800 → 20,280 |
| bwv347 | 1 / 57 | 0 | -1440×1 | 960 | 1 → 1 | 14,400 → 14,880 |
| bwv348 | 1 / 50 | 0 | -1440×1 | 960 | 1 → 1 | 12,000 → 12,480 |
| bwv367 | 1 / 51 | 0 | -1440×1 | 960 | 1 → 1 | 18,480 → 18,960 |
| bwv368 | 1 / 73 | 0 | -960×1 | 960 | 1 → 1 | 39,840 → 39,840 |
| bwv369 | 1 / 43 | 0 | -1440×1 | 960 | 1 → 1 | 17,040 → 17,040 |
| bwv37.6 | 1 / 72 | 0 | -1440×1 | 960 | 1 → 1 | 20,640 → 21,120 |
| bwv370 | 1 / 36 | 0 | -1440×1 | 960 | 0 → 1 | 13,920 → 14,400 |
| bwv374 | 1 / 82 | 0 | -1440×1 | 960 | 1 → 1 | 27,120 → 27,840 |
| bwv375 | 1 / 47 | 0 | -1440×1 | 960 | 1 → 1 | 12,240 → 12,240 |
| bwv376 | 1 / 47 | 0 | -1440×1 | 960 | 1 → 1 | 13,920 → 13,920 |
| bwv377 | 1 / 40 | 0 | -1440×1 | 960 | 0 → 1 | 10,560 → 11,520 |
| bwv378 | 1 / 61 | 0 | -1440×1 | 960 | 1 → 1 | 21,840 → 22,320 |
| bwv382 | 1 / 60 | 0 | -1440×1 | 960 | 0 → 1 | 11,040 → 12,000 |
| bwv385 | 1 / 58 | 0 | -1440×1 | 960 | 1 → 1 | 24,000 → 24,000 |
| bwv386 | 1 / 50 | 0 | -1440×1 | 960 | 1 → 1 | 15,120 → 16,080 |
| bwv387 | 1 / 45 | 0 | -1440×1 | 960 | 1 → 1 | 11,280 → 11,760 |
| bwv388 | 1 / 54 | 0 | -1440×1 | 960 | 1 → 1 | 16,560 → 17,040 |
| bwv389 | 1 / 95 | 0 | -1440×1 | 960 | 1 → 1 | 31,920 → 32,400 |
| bwv390 | 1 / 87 | 0 | -960×1 | 960 | 1 → 1 | 35,280 → 35,280 |
| bwv392 | 1 / 53 | 0 | -1440×1 | 960 | 1 → 1 | 17,040 → 17,040 |
| bwv393 | 1 / 50 | 0 | -1440×1 | 960 | 1 → 1 | 18,000 → 18,480 |
| bwv394 | 1 / 48 | 0 | -1440×1 | 960 | 1 → 1 | 16,080 → 16,080 |
| bwv396 | 1 / 32 | 0 | -1440×1 | 960 | 1 → 1 | 13,680 → 14,160 |
| bwv4.8 | 1 / 56 | 0 | -1440×1 | 960 | 0 → 1 | 7,200 → 7,680 |
| bwv40.3 | 2 / 52 | 0 | -1440×2 | 960 | 1 → 2 | 17,760 → 18,000 |
| bwv401 | 1 / 53 | 0 | -1440×1 | 960 | 0 → 1 | 16,800 → 17,760 |
| bwv404 | 1 / 33 | 0 | -1440×1 | 960 | 1 → 1 | 10,080 → 10,080 |
| bwv412 | 1 / 58 | 0 | -1440×1 | 960 | 1 → 1 | 24,000 → 24,000 |
| bwv414 | 1 / 38 | 0 | -1440×1 | 960 | 1 → 1 | 17,760 → 18,240 |
| bwv415 | 1 / 50 | 0 | -1440×1 | 960 | 1 → 1 | 17,760 → 18,720 |
| bwv416 | 1 / 55 | 0 | -1440×1 | 960 | 0 → 1 | 14,880 → 15,360 |
| bwv417 | 2 / 59 | 0 | -1440×2 | 960 | 1 → 2 | 16,800 → 17,280 |
| bwv418 | 1 / 66 | 0 | -1440×1 | 960 | 1 → 1 | 22,080 → 22,560 |
| bwv419 | 1 / 46 | 0 | -1440×1 | 960 | 0 → 1 | 12,480 → 12,960 |
| bwv421 | 1 / 42 | 0 | -1440×1 | 960 | 1 → 1 | 15,480 → 15,480 |
| bwv425 | 1 / 138 | 0 | -1440×1 | 960 | 1 → 1 | 33,840 → 34,320 |
| bwv427 | 1 / 52 | 0 | -1440×1 | 960 | 1 → 1 | 17,280 → 18,240 |
| bwv428 | 1 / 65 | 0 | -1440×1 | 960 | 0 → 1 | 23,280 → 24,240 |
| bwv430 | 1 / 71 | 0 | -1440×1 | 960 | 0 → 1 | 22,800 → 23,760 |
| bwv431 | 1 / 51 | 0 | -1440×1 | 960 | 1 → 1 | 14,160 → 14,160 |
| bwv432 | 1 / 41 | 0 | -1440×1 | 960 | 1 → 1 | 9,840 → 9,840 |
| bwv434 | 1 / 42 | 0 | -1440×1 | 960 | 1 → 1 | 11,040 → 11,520 |
| bwv435 | 2 / 58 | 0 | -1440×2 | 960 | 2 → 2 | 17,520 → 18,000 |
| bwv436 | 1 / 54 | 0 | -1440×1 | 960 | 1 → 1 | 21,840 → 22,320 |
| bwv438 | 1 / 38 | 0 | -1440×1 | 960 | 1 → 1 | 13,680 → 14,160 |
| bwv45.7 | 1 / 58 | 0 | -1440×1 | 960 | 1 → 1 | 20,400 → 20,880 |
| bwv46.6 | 1 / 57 | 0 | -1440×1 | 960 | 1 → 1 | 30,720 → 31,200 |
| bwv47.5 | 1 / 40 | 0 | -1440×1 | 960 | 0 → 1 | 10,320 → 10,800 |
| bwv48.3 | 1 / 37 | 0 | -1440×1 | 960 | 0 → 1 | 17,280 → 17,760 |
| bwv48.7 | 1 / 54 | 0 | -1440×1 | 960 | 1 → 1 | 11,520 → 11,040 |
| bwv5.7 | 1 / 52 | 0 | -1440×1 | 960 | 1 → 1 | 20,880 → 20,880 |
| bwv64.2 | 1 / 42 | 0 | -1440×1 | 960 | 0 → 1 | 17,040 → 17,520 |
| bwv65.2 | 1 / 40 | 0 | -960×1 | 960 | 1 → 1 | 20,640 → 21,120 |
| bwv65.7 | 1 / 65 | 0 | -1440×1 | 960 | 0 → 1 | 24,000 → 24,480 |
| bwv67.7 | 1 / 34 | 0 | -1440×1 | 960 | 1 → 1 | 12,480 → 12,480 |
| bwv73.5 | 1 / 40 | 0 | -1440×1 | 960 | 1 → 1 | 22,080 → 22,560 |
| bwv74.8 | 1 / 60 | 0 | -1440×1 | 960 | 1 → 1 | 18,960 → 19,440 |
| bwv77.6 | 1 / 48 | 0 | -1440×1 | 960 | 0 → 1 | 19,920 → 20,400 |
| bwv80.8 | 1 / 64 | 0 | -1440×1 | 960 | 1 → 1 | 15,600 → 15,600 |
| bwv83.5 | 1 / 49 | 0 | -1440×1 | 960 | 0 → 1 | 18,480 → 18,960 |
| bwv84.5 | 1 / 36 | 0 | -1440×1 | 960 | 1 → 1 | 10,560 → 11,040 |
| bwv86.6 | 1 / 46 | 0 | -1440×1 | 960 | 1 → 1 | 12,480 → 12,480 |
| bwv88.7 | 1 / 38 | 0 | -1440×1 | 960 | 1 → 1 | 12,000 → 12,480 |
| bwv89.6 | 1 / 50 | 0 | -1440×1 | 960 | 1 → 1 | 15,600 → 16,080 |
| bwv9.7 | 1 / 53 | 0 | -1440×1 | 960 | 1 → 1 | 13,680 → 14,160 |
| bwv90.5 | 1 / 58 | 0 | -1440×1 | 960 | 1 → 1 | 13,920 → 14,400 |
| bwv94.8 | 1 / 51 | 0 | -1440×1 | 960 | 1 → 1 | 21,360 → 21,840 |
| bwv108.6 | 1 / 73 | 0 | -1440×1 | 720 | 1 → 1 | 14,520 → 14,520 |
| bwv126.6 | 1 / 115 | 0 | -1440×1 | 720 | 0 → 1 | 43,560 → 43,800 |
| bwv127.5 | 1 / 57 | 0 | -1440×1 | 720 | 0 → 1 | 15,600 → 16,320 |
| bwv164.6 | 1 / 45 | 0 | -1440×1 | 720 | 0 → 1 | 15,840 → 16,080 |
| bwv177.5 | 1 / 72 | 0 | -1440×1 | 720 | 1 → 1 | 15,840 → 16,080 |
| bwv197.5 | 1 / 74 | 0 | -1440×1 | 720 | 1 → 1 | 21,600 → 21,600 |
| bwv244.15 | 1 / 43 | 0 | -1440×1 | 720 | 1 → 1 | 17,520 → 17,760 |
| bwv244.44 | 1 / 43 | 0 | -1440×1 | 720 | 1 → 1 | 17,280 → 17,520 |
| bwv244.54 | 1 / 41 | 0 | -1440×1 | 720 | 1 → 1 | 13,680 → 13,920 |
| bwv244.62 | 1 / 52 | 0 | -1440×1 | 720 | 1 → 1 | 14,160 → 14,400 |
| bwv257 | 1 / 49 | 0 | -1440×1 | 720 | 1 → 1 | 9,840 → 9,840 |
| bwv270 | 1 / 51 | 0 | -1440×1 | 720 | 1 → 1 | 16,800 → 17,040 |
| bwv271 | 1 / 47 | 0 | -1440×1 | 720 | 0 → 1 | 15,360 → 15,600 |
| bwv273 | 1 / 50 | 0 | -1440×1 | 720 | 0 → 1 | 13,920 → 14,640 |
| bwv274 | 1 / 50 | 0 | -1440×1 | 720 | 0 → 1 | 12,240 → 12,960 |
| bwv278 | 1 / 67 | 0 | -1440×1 | 720 | 0 → 1 | 14,880 → 15,120 |
| bwv293 | 1 / 42 | 0 | -1440×1 | 720 | 1 → 1 | 10,560 → 10,560 |
| bwv294 | 1 / 79 | 0 | -1440×1 | 720 | 0 → 1 | 27,600 → 27,840 |
| bwv305 | 1 / 75 | 0 | -1440×1 | 720 | 1 → 1 | 17,040 → 17,760 |
| bwv307 | 1 / 46 | 0 | -1440×1 | 720 | 0 → 1 | 14,880 → 15,600 |
| bwv309 | 1 / 61 | 0 | -1440×1 | 720 | 0 → 1 | 19,680 → 20,400 |
| bwv315 | 1 / 58 | 0 | -1440×1 | 720 | 1 → 1 | 16,080 → 16,560 |
| bwv319 | 1 / 51 | 0 | -1440×1 | 720 | 0 → 1 | 19,440 → 19,680 |
| bwv332 | 1 / 41 | 0 | -1440×1 | 720 | 1 → 1 | 11,760 → 12,240 |
| bwv350 | 1 / 86 | 0 | -1440×1 | 720 | 0 → 1 | 27,840 → 28,560 |
| bwv351 | 1 / 45 | 0 | -1440×1 | 720 | 0 → 1 | 11,760 → 12,480 |
| bwv362 | 1 / 116 | 0 | -1440×1 | 720 | 0 → 1 | 36,960 → 37,200 |
| bwv399 | 1 / 47 | 0 | -1440×1 | 720 | 0 → 1 | 15,120 → 15,360 |
| bwv402 | 1 / 88 | 0 | -1440×1 | 720 | 0 → 1 | 22,800 → 23,040 |
| bwv42.7 | 1 / 113 | 0 | -1440×1 | 720 | 0 → 1 | 37,200 → 37,440 |
| bwv420 | 1 / 49 | 0 | -1440×1 | 720 | 0 → 1 | 14,880 → 15,600 |
| bwv429 | 1 / 75 | 0 | -1440×1 | 720 | 0 → 1 | 20,400 → 20,640 |
| bwv6.6 | 1 / 38 | 0 | -1440×1 | 720 | 0 → 1 | 11,760 → 12,480 |
| bwv96.6 | 1 / 40 | 0 | -1440×1 | 720 | 0 → 1 | 18,480 → 18,720 |

#### 5. Observations outside the three causes (not corrected here)

- **bwv4.8:** xml measure 4 is three beats and is not paired; the metrical grid drifts from the xml numbering after it (split check: first part ≠ metrical downbeat at [['bwv4.8', 8, 14880, 13920]]). The editorial-measure class (OI-184's 2026-07-20 ruling).
- **Score end ≠ our last region's end** in 11 pieces (not used by the measurement).
- **The joint arm's split-measure count:** `jointfactadapter.cpp`'s comment says 209/326 stems; this measurement finds 208 graded pieces with a metrical measure holding two xml measures (different definitions: xml suffix pairs against grid splits; not reconciled).

#### 6. Files (this folder)

`m4_lib.py`, `m4_run.py`, `m4_diag.py`, `m4_splits.py`, `m4_report.py` (the scripts); the grader copies; `runs/<variant>/` (a8's own outputs, `columns.json`, `modules.json`); `diag.json`, `splits.json`, `per_piece.json`; `ref_summary.json`, `ref_manifest.json` (the committed reference at the counter commit).

## Appendix C — P1's split capture, before against after (the piece's comparison, cents only)

*Source: `P1/compare_split.md` in the session's scratchpad (sha256 7dfb504643e85396), the whole file, verbatim; headings demoted two levels.*

### tuning capture comparison
before: C:/Users/vince/AppData/Local/Temp/claude/s/579797358681/scratchpad/P1/before_split/split_capture.tsv
after:  C:/Users/vince/AppData/Local/Temp/claude/s/579797358681/scratchpad/P1/after_split/split_capture.tsv

| score | pass/arm | notes matched | offsets differ | only before | only after |
|---|---|---|---|---|---|
| bach_bwv806_gigue | splitOff | 323 | 0 | 0 | 0 |
| bach_bwv806_gigue | splitOn | 327 | 0 | 0 | 0 |
| bach_bwv806_prelude | splitOff | 374 | 0 | 0 | 0 |
| bach_bwv806_prelude | splitOn | 382 | 2 | 1 | 0 |
| bach_chorale_001 | splitOff | 158 | 0 | 0 | 0 |
| bach_chorale_001 | splitOn | 159 | 0 | 0 | 0 |
| bach_chorale_003 | splitOff | 196 | 0 | 0 | 0 |
| bach_chorale_003 | splitOn | 207 | 0 | 0 | 0 |
| bach_chorale_137 | splitOff | 232 | 0 | 0 | 0 |
| bach_chorale_137 | splitOn | 236 | 0 | 0 | 0 |
| chopin_bi105_op30_1 | splitOff | 172 | 0 | 0 | 0 |
| chopin_bi105_op30_1 | splitOn | 172 | 0 | 0 | 0 |
| chopin_bi105_op30_2 | splitOff | 156 | 0 | 0 | 0 |
| chopin_bi105_op30_2 | splitOn | 156 | 0 | 0 | 0 |
| corelli_op01n08a | splitOff | 196 | 0 | 0 | 0 |
| corelli_op01n08a | splitOn | 200 | 0 | 0 | 0 |
| mozart_k279_1 | splitOff | 317 | 0 | 0 | 0 |
| mozart_k279_1 | splitOn | 319 | 0 | 0 | 0 |
| mozart_k280_1 | splitOff | 230 | 0 | 0 | 0 |
| mozart_k280_1 | splitOn | 230 | 0 | 0 | 0 |
| schumann_kinderszenen_n01 | splitOff | 180 | 0 | 0 | 0 |
| schumann_kinderszenen_n01 | splitOn | 197 | 0 | 0 | 0 |

| score | pass | region start | region end | applied before/after | produces before | produces after |
|---|---|---|---|---|---|---|
| bach_bwv806_gigue | splitOff | 5280 | 21840 | 1/1 | 1 | 1 |
| bach_bwv806_gigue | splitOn | 5280 | 21840 | 1/1 | 1 | 1 |
| bach_bwv806_prelude | splitOff | 12960 | 46080 | 1/1 | 23 | 1 |
| bach_bwv806_prelude | splitOn | 12960 | 46080 | 1/1 | 43 | 1 |
| bach_chorale_001 | splitOff | 5520 | 20640 | 1/1 | 2 | 1 |
| bach_chorale_001 | splitOn | 5520 | 20640 | 1/1 | 2 | 1 |
| bach_chorale_003 | splitOff | 6960 | 19200 | 1/1 | 1 | 1 |
| bach_chorale_003 | splitOn | 6960 | 19200 | 1/1 | 1 | 1 |
| bach_chorale_137 | splitOff | 8640 | 26880 | 1/1 | 8 | 1 |
| bach_chorale_137 | splitOn | 8640 | 26880 | 1/1 | 14 | 1 |
| chopin_bi105_op30_1 | splitOff | 5520 | 22080 | 1/1 | 4 | 1 |
| chopin_bi105_op30_1 | splitOn | 5520 | 22080 | 1/1 | 7 | 1 |
| chopin_bi105_op30_2 | splitOff | 5520 | 22080 | 1/1 | 1 | 1 |
| chopin_bi105_op30_2 | splitOn | 5520 | 22080 | 1/1 | 1 | 1 |
| corelli_op01n08a | splitOff | 8640 | 30720 | 1/1 | 4 | 1 |
| corelli_op01n08a | splitOn | 8640 | 30720 | 1/1 | 6 | 1 |
| mozart_k279_1 | splitOff | 8640 | 30720 | 1/1 | 7 | 1 |
| mozart_k279_1 | splitOn | 8640 | 30720 | 1/1 | 12 | 1 |
| mozart_k280_1 | splitOff | 6480 | 23040 | 1/1 | 1 | 1 |
| mozart_k280_1 | splitOn | 6480 | 23040 | 1/1 | 1 | 1 |
| schumann_kinderszenen_n01 | splitOff | 4320 | 15360 | 1/1 | 2 | 1 |
| schumann_kinderszenen_n01 | splitOn | 4320 | 15360 | 1/1 | 3 | 1 |

#### notes whose offset differs (score, pass/arm, tick, track/staff, pitch, index: before -> after cents)
bach_bwv806_prelude splitOn tick=14400 track=1 pitch=69 idx=0: 0.000 -> 2.000 (tieBack/tieFor before 1/0, after 0/0)
bach_bwv806_prelude splitOn tick=14400 track=5 pitch=49 idx=0: -13.700 -> -11.700 (tieBack/tieFor before 0/0, after 0/1)

#### notes present before only
bach_bwv806_prelude splitOn tick=14880 track=5 pitch=49 idx=0: -11.700

#### notes present after only

DIFFERENCES: 2 offsets differ, 1 before only, 0 after only

## Appendix D — P1's split capture, every field compared (reviewer 3's tieflags.py, re-run by the session)

*Source: `R3/tieflags_out.txt` in the session's scratchpad (sha256 c642a49f56f6b5f3), the whole file, verbatim; fenced as plain text.*

```text
('bach_bwv806_prelude', 'splitOn', 12960, 1, 69, 0) before ('0.000', '0', '1') after ('0.000', '0', '0') tie flags only
('bach_bwv806_prelude', 'splitOn', 14400, 1, 69, 0) before ('0.000', '1', '0') after ('2.000', '0', '0') offset
('bach_bwv806_prelude', 'splitOn', 14400, 5, 49, 0) before ('-13.700', '0', '0') after ('-11.700', '0', '1') offset
('bach_bwv806_prelude', 'splitOn', 15120, 5, 49, 0) before ('-11.700', '0', '0') after ('-11.700', '1', '0') tie flags only
matched notes with any field different: 4
only before: [('bach_bwv806_prelude', 'splitOn', 14880, 5, 49, 0)]
only after: []
```

## Appendix E — P1's timing line

*Source: `P1/timing_after.txt` in the session's scratchpad (sha256 55975703317505a8), lines 6 to 7 of the file, verbatim; fenced as plain text.*

```text
[p1 timing] score=C:/s/MS/tools/extra scores/large/bach-brandenburg-concerto-no-4-bwv-1049-mvt-iii-presto.mscz applied=1 produces=1 applyRegionTuning_ms=103853
[       OK ] Notation_TuningSplitCapture.DISABLED_TimeRegionTuningLargeScore (105242 ms)
```

## Appendix F — P2's timing block

*Source: `P2/timing_after.txt` in the session's scratchpad (sha256 f66ef0b5409c2d7d), lines 7 to 13 of the file, verbatim; fenced as plain text.*

```text
==== NOTESEAM-LATENCY BEGIN ====
runs_per_score=5 record_arm=on
score=bach_chorale_001 sizeClass="small SATB chorale" measures=23 notes=230 queries=80 funnelSampleTicks=12 produceColdMs=5237.61 funnelPerQueryMs(median/p95/max)=0.14175/0.1452/0.1452 memoizedPerQueryMs(median/p95/max)=0/0.0001/0.0002
score=chopin_bi105_op30_1 sizeClass="mid-size piano (mazurka)" measures=54 notes=589 queries=248 funnelSampleTicks=12 produceColdMs=8313.58 funnelPerQueryMs(median/p95/max)=0.14555/0.1652/0.1652 memoizedPerQueryMs(median/p95/max)=0/0.0001/0.0002
score=bach_bwv806_prelude sizeClass="contrapuntal keyboard prelude" measures=37 notes=866 queries=462 funnelSampleTicks=12 produceColdMs=21721.6 funnelPerQueryMs(median/p95/max)=0.1443/0.1604/0.1604 memoizedPerQueryMs(median/p95/max)=0.0001/0.0001/0.0002
score=mozart_k279_1 sizeClass="largest convenient (sonata mvt)" measures=100 notes=1978 queries=1441 funnelSampleTicks=12 produceColdMs=26974.3 funnelPerQueryMs(median/p95/max)=0.1427/0.1481/0.1481 memoizedPerQueryMs(median/p95/max)=0.0001/0.0002/0.0003
==== NOTESEAM-LATENCY END ====
```
