# R — the repeated whole-score analyses in tests and measurements (run 8, read-only)

Piece R of run 8 of the fix plan; landing `bc23390e63`. R ran **no analysis process** (rule 6) and wrote only under
`<scratchpad>/R/`. Every time quoted below is read from a generated file: `R/times.md` / `R/times.json` (made by
`R/scripts/gen_times.py` from `G0/suite_start/*.txt` and `G0/act2_times.md`), `R/dump_passes_compare.txt` (made by
`R/scripts/compare_dump_passes.py`) and `R/legacy_vs_committed.txt` (made by `R/scripts/compare_folders.py`). **Load:**
every test time is from the start lines, measured with up to 8 processes running at once (`G0/start_lines.md` line 5),
not alone; act 2's wall times ran 8 workers (`G0/act2_baseline_summary.md`). "Estimate" marks every figure not
measured; most estimates are upper bounds that take the whole-score decode to be all of a test's time.

Prediction: `C:/Users/vince/AppData/Local/Temp/claude/s/955702481956/scratchpad/R/prediction.md`.

## The table (brief item 6)

| # | Place | What it repeats | How often | The time | The saving | Measured or estimated |
|---|---|---|---|---|---|---|
| 1 | Run instructions' proof scheme (run 7 act 7 step 4; run 8 act 4) | the joint pass per preset (D-003: the three presets' outputs are equal once `"preset"` is dropped, 352/352, `G0/presets_check.txt`) | run 7: Jazz + Default after each C++ piece's last patch; run 8: once per run | run 7: Jazz 184 s + Default 187 s per piece (run 7's report §1, 24 workers); run 8: Baroque 451.4 s (8 workers) | **left for the session (item 5, act 9)** | session |
| 2 | Regenerating the committed corpus: `BUILD_AND_TEST.md` lines 281–283; `tools/robust_stop/manifest.json` reproduce note (and its two snapshots' notes) | three joint passes whose outputs differ only in the `"preset"` label | each corpus regeneration | 2 × 451.4 = 902.8 s if Jazz and Default each took as long as Baroque at 8 workers; 371 s at run 7's 24 workers | ≈ 902.8 s per regeneration at 8 workers (one pass plus a relabelled copy; a change to the regeneration procedure, not made here) | estimate (8 workers); run 7's 371 s measured in run 7 |
| 3 | The gate's a8 (`tools/a8_rebaseline_measure.py`, block (A)) and `tools/robust_stop_diff.py` | **grading**, not analysis: the three committed preset folders graded one after the other (`PRESETS`, line 76; loop line 724); no process is started (no `subprocess`/`batch_analyze` in either file) | every a8 | a8 at the start 19.4 s (`G0/a8_times.md`) | ≤ 2/3 of 19.4 s ≈ 12.9 s per a8; deferred: "the joint analysis measured once in the gate waits for the second re-baseline" (Q3 of 10:25) | estimate |
| 4 | `pipeline_snapshot_tests`, `MatchesGoldenSnapshot` (11 tests) | **three whole-score joint decodes per test of one score's notes**: the note seam (≈2 sample ticks per measure, served by the record cache: one produce), `addHarmonicAnnotationsToSelection` (its own produce, `notationcomposingbridge.cpp:1638`), `populateChordTrack` on a fresh copy with two empty excluded staves (its own produce, `notationimplodebridge.cpp:1421`) | every suite run | sum of the 11: 589,847 ms (`times.md`) | a record shared by the three seams (3 → 1): ≤ 393,231 ms of test time; needs a `src/` change (the bridges produce their own records; the record cache across seams is OI-430's question with D-011), so a later run | estimate (upper bound) |
| 5 | `SectionRecordAdapterAnnotation.RecordArmEmitsRecordDerivedStrings` | 5 whole-score decodes: chorale 001 three times (the test's oracle produce, the emitter's, the Nashville block's emitter), chorale 003 twice | every suite run | 33,880 ms | ≤ 3/5 ≈ 20.3 s with a record shared with the emitter (`src/` change) | estimate |
| 6 | `ImplodeRecordArm.RecordArmEmitsRecordDerivedChordTrack` | 4 decodes: per chorale the test's oracle produce and `populateChordTrack`'s (empty excluded chord-track staves) | every suite run | 25,796 ms | ≤ 1/2 ≈ 12.9 s (`src/` change) | estimate |
| 7 | The snapshot binary across tests | chorale 001's notes decoded 8 times (3 + 3 + 2), chorale 003's 7 times (3 + 2 + 2) per suite run, in different tests and shards (separate processes) | every suite run | in rows 4–6 | no saving beyond rows 4–6 while the tests run in separate shards | — |
| 8 | `JointParallelDecodeTests.DecodeIsBitIdenticalAtEveryThreadCount` | 15 decodes + 15 posterior slices (thread counts 1, 2, 3, 7, more than the work items; selected arm on bwv324 and bwv352, identity arm on bwv324) | every suite run | 49,583 ms | none: the repeats are the proof (equality across thread counts) | — |
| 9 | `JointParallelDecodeTests.SharedChordCacheGivesTheSameDecode` | 3 decodes of bwv352 (reference, cold cache, warm cache) | every suite run | 19,454 ms | none: the proof | — |
| 10 | `JointProducerTests` (CoreMatchesParts…, ScoreWrapperEquals…, ExcludeStavesScopes…) | 4, 2 and 3 decodes: each compares two paths on one input (decode-by-parts vs producer; wrapper vs core; empty set vs default) | every suite run | 28,495 / 12,168 / 11,826 ms | none: the proof | — |
| 11 | `SectionRecordAdapterTests` (MapsRecordFields…, WindowSelects…, NullScoreAndDegenerate…) | the same `pb_chorale.mscx` default record produced in each of the three tests (and twice more in row 10); the three assert on the record's mapping, not on producing it | every suite run | 3,958 / 4,036 / 3,936 ms | ≈ 8 s with one record shared by the suite (a test-only change; determinism of the decode is established by rows 8–9 and act 2's repeat, 705/705) | estimate |
| 12 | Joint unit tests on note-event pieces (bwv324 in `JointSliceTests` ×2, `JointRecordTests.ProvenanceBlock…`, `JointEmissionInputsTests.PosteriorSlice…`, rows 8 and 10) | the same piece decoded in several tests; whether the adapter, signature and mode arguments coincide is **not verified** per fixture | every suite run | 1,581–2,342 ms each | small; ≤ about 5 s (estimate) where the arguments coincide; `DecodeQueriesEachNoteInputOncePerDecode` must decode inside its counter window and cannot share | estimate |
| 13 | `Notation_DecodeCacheTests.CachedEqualsUncachedAcrossWarmSweep` | cached and uncached analysis at every chord tick of Corelli op01n08d, on the legacy arm (inferred: `ReclickAddsNoBuilds`, run just before, requires legacy window builds and passes) | every suite run | 19,691 ms | none: the proof (cache byte-identity); not a joint decode | — |
| 14 | `Notation_TuningProduceCountTests.RecordArmTieChainOffsetsEqualNoteSeamAnswer` | 2 decodes of analysis-equal content (the tuning call's, and the note seam's after the tuning command drops the cache) on a generated score | every suite run | 4,823 ms | none: the proof (two paths compared) | — |
| 15 | OI-401's open-command loop; "Tune as" | **no test runs the loop** (`NotationInteraction::addAnalyzedHarmonyToSelection` needs a wired `NotationInteraction`, `notationinteraction_harmony_pinning_tests.cpp:35-36`; the pinning tests call `analyzeNoteHarmonicContext` outside any command). "Tune as" runs in `NotationNoteSeamSkipDecode` on the small fixture `harmony_pinning_i_iv_v_i.mscx` | — | the three skip-decode tests together 634 ms (`notation_tests.txt` line 167) | none in tests; the cost is the production one OI-401 records | — |
| 16 | `tools/test_batch_analyze_B5.py` on bwv227.7 | the identical command `--dump-fullspine` twice (lines 123, 152) and `--dump-fullspine --fullspine-no-override` three times (lines 126, 154, 256): 3 repeated runs of the 17 score analyses the script makes (R's count by reading) | every suite run | 76.1 s for the script | ≈ 3/17 × 76.1 ≈ 13 s by reusing the first output (a test-only change; the script already strips the two wall-time keys that differ between runs) | estimate (runs taken as equal in cost) |
| 17 | `tools/test_batch_analyze_reference_writers.py` | bwv323 (102 notes) decoded by each of five options inside and outside a scratch repository, and once more | every suite run | 45.1 s | none without a stamp-only path; the decodes are incidental to the stamp checks | — |
| 18 | **Act 2's (and act 4's for B) five appended-dump passes** (`--dump-cadence-anchor`, `--dump-tonicization`, `--dump-l5`, `--dump-modulation`, `--dump-joint-key`, each with `--joint-inference`) | **the plain joint pass on the 20 chorales, five times**: every output equals `F/start/baroque`'s file of the same name, 20/20 per flag, and the five folders are identical to each other (`R/dump_passes_compare.txt`); no dump section is written | each dump set (act 2 once; act 4 once more for B) | 154.5 s together at act 2 (`times.md`) | 154.5 s per set (measured), or one pass that does exercise the dump writers (below): **STOP 1** | measured |
| 19 | Act 2's repeated Baroque pass | the joint pass, a second time | once per run | 447.7 s | none: it establishes determinism (#19) | — |
| 20 | Proof scheme of this run (item 5) | one Baroque pass per C++ patch; the three presets once per run; no analysis pass for a Python patch | — | **session (act 9, from act 4's wall times)** | **session** | session |

## 1. Presets (brief item 1)

First check 7 passed: 352 of 352 Baroque `.ours.json` equal their Jazz and Default namesakes once `"preset"` is dropped
(`G0/presets_check.txt`). **No script in `tools/` runs the joint analysis once per preset:** the only files that both
pass `--joint-inference` and name the presets are `tools/batch_analyze.cpp` and `tools/run_bach_preset.py`, which
take one preset per run (`git grep` over `tools/` outside `tools/audit/`). The per-preset joint passes live in texts:
the run instructions' proofs (row 1), and the corpus regeneration lines (row 2). The snapshot suite runs no preset
(`MatchesGoldenSnapshot` sets only `setUseRegionalAccumulation` and `setUseJointNotationRecord`). `run_validation.py`
runs one preset per invocation (`--preset`, default `Standard`, line 590) on the legacy arm. The graders (row 3) repeat
grading, not analysis.

Not repeats in D-003's sense, because they run the **legacy arm**, which reads the preset: `hardening_battery.py` gate 5
(lines 167–183, three presets, no `--joint-inference`), `stage5_2_2c_byteproof.py` (three presets, no
`--joint-inference`), `stage5_fit_driver.py` `regen` (per preset, with `--param-override`). See note 2.

## 2. Tests (brief item 2)

Rows 4–17. Premises, each by reading at the landing:
- The note seam serves every query on one score state from one produce (`noteSeamRecord`,
  `notationcomposingbridge.cpp:695-739`); for a score loaded by `ScoreRW::readScore` this is **established** by
  `NotationNoteSeamRecordCache.TwoTicksOfOneScoreProduceOnce` (pins one produce for two queries; passes in the start
  lines). `addHarmonicAnnotationsToSelection` and `populateChordTrack` call `produceNotationRecord` directly, uncached
  (`notationcomposingbridge.cpp:1638`, `notationimplodebridge.cpp:1421`) — **verified by reading**.
- That the implode copy's decode (two empty chord-track staves excluded) reads the same notes as the other two is
  **unverified** (inferred: excluded staves contribute no notes to the fact surface).
- `buildSnapshot`'s legacy parts (`analyzeHarmonicRhythm`, `analyzeSection`, the tick-local path) are bounded to the
  16-measure window (`pipeline_snapshot_tests.cpp:765-805`); they are not whole-score decodes.
- Which arm the ambient flag gives `notation_tests` before the first record-arm test is **not established**: the
  setting's default is `true` (`composingconfiguration.cpp:178`), yet `Notation_DecodeCacheTests.ReclickAddsNoBuilds`
  (which needs legacy window builds) passes first. R treats rows 13 and the implode tests as legacy-arm by that
  inference only (note 3).

## 3. What could use a passage once spans exist (brief item 3) — all estimates

- **The 11 golden tests** assert only on the first 16 measures (`kMaxAnalysisMeasures`, line 249; the annotation seam
  also reads about 8 measures of Roman-numeral lookahead, `notationcomposingbridge.cpp:1621-1625`). One decode of the
  window with no extension, taking decode cost as linear in length: ≤ (1 − window fraction) of each test, summed
  ≤ 385,428 ms; zero for chorales 003 and 137 and Corelli op01n08a (12, 14 and 16 measures); largest for K280-1
  (144 measures, ≤ 99,804 ms) and K279-1 (100 measures, ≤ 103,850 ms) (`times.md`, measures counted from the first
  staff of each `.mscx`). **Condition:** the goldens pin readings of the whole-score decode; a passage decode gives the
  same readings only where the bounded reading in the window equals the whole-score one (D-261, D-264; S's study
  measures how often) — elsewhere a golden would move, which is a held change, not a saving. This and row 4's saving
  do not add.
- **Rows 5 and 6** assert inside the same 16-measure window on chorales 001 (23 measures) and 003 (12): ≤ 7/23 of
  chorale 001's share; nothing for 003.
- **Not passage cases:** the joint unit tests' decode-parity oracles are whole-piece references
  (`probe_corpus_decode.json`, `decode_parity_ref.json`); the a8 graders and the batch tests measure the whole score's
  analysis on purpose; the dump checks compare whole files.

## 4. Act 7's timing runs (brief item 4) — the exact commands

The five slowest snapshot tests in the start lines (`times.md`): `mozart_k279_1` (123,631 ms), `mozart_k280_1`
(112,280), `bach_bwv806_prelude` (100,303), `bach_bwv806_gigue` (81,455), `chopin_bi105_op30_2` (47,529). Run by the
session in act 7, with nothing else running (Git Bash), at HEAD's build:

```
S=C:/Users/vince/AppData/Local/Temp/claude/s/955702481956/scratchpad
mkdir -p "$S/R/act7"; echo "exit:$?"
cd "$S/R/act7" && PYTHONDONTWRITEBYTECODE=1 python -I "$S/R/scripts/act7_snapshot_timing.py" C:/s/MS/ninja_build_rel/pipeline_snapshot_tests.exe "$S/R/act7" > "$S/R/act7/run.txt" 2>&1; echo "exit:$?"
```

The script runs these fifteen commands one at a time, round-robin (round 1 = the five in this order, then rounds 2
and 3), each with the working directory `C:/s/MS/ninja_build_rel` and `MUSE_JOINT_DECODE_THREADS` as the environment
has it (unset, as in the start lines), each output to `$S/R/act7/<id>_run<r>.txt`:

```
pipeline_snapshot_tests.exe --gtest_filter=Corpus/PipelineSnapshotTests.MatchesGoldenSnapshot/mozart_k279_1 --gtest_print_time=1
pipeline_snapshot_tests.exe --gtest_filter=Corpus/PipelineSnapshotTests.MatchesGoldenSnapshot/mozart_k280_1 --gtest_print_time=1
pipeline_snapshot_tests.exe --gtest_filter=Corpus/PipelineSnapshotTests.MatchesGoldenSnapshot/bach_bwv806_prelude --gtest_print_time=1
pipeline_snapshot_tests.exe --gtest_filter=Corpus/PipelineSnapshotTests.MatchesGoldenSnapshot/bach_bwv806_gigue --gtest_print_time=1
pipeline_snapshot_tests.exe --gtest_filter=Corpus/PipelineSnapshotTests.MatchesGoldenSnapshot/chopin_bi105_op30_2 --gtest_print_time=1
```

It writes `$S/R/act7/lines.md`: per run the exit code, gtest's time for the test and the process wall time; per test
the median and range of three; exit 0 only if all fifteen pass with a time line. (Act 4 changes no `src/` file the
snapshot binary compiles beyond T's two comment lines, so HEAD's build and `<scratchpad>/bin/`'s start copy should
time the same code; the start copy can be passed instead.)

## 5. The proof scheme of this run (brief item 5)

Left for the session (act 9): row 20, from act 4's wall times against run 7's scheme. Inputs R read for it: run 7's
scheme was one Baroque pass per C++ patch plus Jazz and Default after each C++ piece's last patch (run 7's instruction,
act 7 step 4, lines 331–336), over nine C++ pieces (B4, B1, B2, B3, B5, P2, P3, P4, P5; run 7's report §2 rows 32 and
37–52, P3 held), plus two extra Baroque passes for P5 (step 6).

## STOP

**STOP 1 (a premise of the instruction contradicted by code; for act 4's B proof step "the dump passes, each equal").**
With `--joint-inference`, `batch_analyze` returns at `batch_analyze.cpp:6397-6418` after `runJointInference`, before
the only uses of `dumpCadenceAnchor`, `dumpTonicization`, `dumpModulation`, `dumpJointKey` and `dumpL5`
(lines 6456, 6481, 6516); `--dump-fullspine` is handled earlier (line 6312) and is unaffected. Act 2's five
appended-dump passes, run with `--joint-inference` (`G0/act2_baseline_summary.md` line 25–26), are therefore the plain
joint output: 20/20 files per flag equal to `F/start/baroque`'s, the five folders identical to each other, top-level
keys `source, preset, analysisPath, regions` only (`R/dump_passes_compare.txt`). Comparing them before and after a
patch proves nothing about the dump writers; it repeats the joint check on 20 chorales five times (154.5 s at act 2).
Without `--joint-inference` the five flags can be given in one run: `writeJson` writes each requested section into one
output (`batch_analyze.cpp:1615-1651`) and `run_bach_preset.py` passes every set flag (lines 611–634); such a pass
(legacy arm) would exercise the writers once, at about the cost of one 20-chorale pass (estimate). **Run 7 had the
same gap:** its act 2 prescribed the dump passes "with `--joint-inference` as for the baseline" (run 7's instruction,
line 225, read from the committed blob), and its B1, B2 and B5 proofs compared those passes (line 336), so for these
five flags they compared the joint output only. R changed nothing; the session decides act 4's B step.

## Notes

1. **Prediction against finding.** E1 (at least three places running the joint analysis per preset in code): wrong —
   none in code; only texts (rows 1–2). E2 (a8 starts no analysis): confirmed. E3 (repeated decodes in the snapshot
   suite): confirmed, three per golden test. E4 (passage-only assertions): confirmed for the snapshot suite, with the
   convergence condition. E5 (five slowest): four of five right (K279-1, BWV806 gigue, and the slowest of shards 0
   and 5, which are K280-1 and BWV806 prelude); the fifth is `chopin_bi105_op30_2`, not `_1` as predicted.
   Not predicted: STOP 1 and note 2 — each a fact base R lacked (#3).
2. **Stale against the joint corpus.** `tools/stage5_2_2c_byteproof.py` and `tools/audit/hardening_battery.py` gate 5
   regenerate without `--joint-inference` and compare with `tools/corpus/<preset>`, which holds the joint arm: the
   legacy Baroque pass of act 2 equals 0 of 352 committed files (`R/legacy_vs_committed.txt`), so both would report
   352 differences per preset at HEAD. Not in any piece's files; for the session (an `OPEN_ITEMS.md` row is the
   Cowork side's, rule 1).
3. **The ambient record flag in `notation_tests`** (section 2, last premise) is not established; if it is ON for
   `Notation_ImplodeTests`, those tests decode whole scores on the joint arm and belong in the table. A run-order
   dependence of the arm is a determinism question beyond R's brief.
4. Rows 4–6 cannot be removed in the tests alone without weakening what they prove (each seam's own path to the record
   is the object); the saving needs the record shared across seams in `src/`, which this run does not touch (§5 of the
   instruction). The snapshot suite's wall time is bounded by its slowest shard (shard 7, 124.4 s, `G0/start_lines.md`),
   so a per-test saving shortens the suite only through the slowest shards.
5. Files R wrote: `R/prediction.md`, `R/audit.md`, `R/times.md`, `R/times.json`, `R/dump_passes_compare.txt`,
   `R/legacy_vs_committed.txt`, `R/scripts/gen_times.py`, `R/scripts/compare_dump_passes.py`,
   `R/scripts/compare_folders.py`, `R/scripts/act7_snapshot_timing.py` (not run).
