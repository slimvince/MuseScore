# CC report — P4 over the audit's first portion: fire counts of its 94 branches on the Bach chorales and the large scores

> Report for `records/cc/instructions/cc_instruction_audit_p4_portion1_2026_12_16.md`, written by Claude Code.
> **Model note:** that instruction's banner addresses Claude Code on Sonnet (`claude-sonnet-5-5`). This run was executed
> by Claude Code on **Opus 5.5 (`claude-opus-5-5`)**, the model the user's session ran on. The instruction's first
> checks do not name the model and no STOP was taken for it. No subagent was used.

## 1. Start, environment and the first checks

- **Start time:** `2026-12-16T21:50:20+01:00` (from `date -Iseconds` before the first check). **Python:** `Python 3.14.3`.
- **Check 1 (banner):** PASS — the banner records a fresh reader's check (2026-12-16 21:40) and that only that
  reader's four fixes came after it.
- **Check 2:** PASS — `git rev-parse HEAD` and `git rev-parse origin/master` both gave
  `b518af54bb9d0b01f50ec2f4e5a4fae0a21ee04f`; `git remote -v` shows `upstream ... disabled (push)`.
- **Check 3:** PASS — `size_cap_check.py` exit 0 (`SIZE CAPS: PASS`); `upstream_push_disabled_check.py` exit 0
  (`DISABLED: every pushurl of the remote "upstream" is "disabled".`).
- **Check 4:** `git hash-object -w` on this instruction gave **`a17439146c4b675e40f8a849694858f4a848d714`**.
- **Check 5:** PASS — all five listed blobs matched exactly (`DEFECT_TYPES.md` b0582e92…, rulings log 14ee4780…,
  `progress.md` a0f59196…, pass-2 judgment 166a14f9…, `p4_check.py` a8011165…), each in the stated state.
- **Check 6:** PASS — `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` listed nothing;
  `tools/audit/specaudit/p4_portion1/` did not exist; `tools/dcml/bach_chorales/MS3/` holds 361 `.mscx` files and
  `tools/extra scores/large/` the 23 files `kLargeCorpus` names (counted by a script reading the folders).
- **Check 7:** PASS. **The build was NOT current at the start:** the first `ninja composing_tests
  pipeline_snapshot_tests` recompiled the composing-analysis and notation unity objects and relinked both
  executables (10 steps) before any file was touched; it ended `ninja-exit:0`. (The first attempt, ninja run
  directly from Git Bash as the instruction's shell line gives, failed with `Cannot open include file: 'cstddef'`
  because vcvars was not in that environment; the build was then run through a scratch `.bat` that calls
  `vcvars64.bat` and the same `ninja` targets, as `setup_and_build.bat` does.) Pass lines:
  - `composing_tests.exe`: `[  PASSED  ] 1186 tests.` (`YOU HAVE 2 DISABLED TESTS`)
  - `pipeline_snapshot_tests.exe` (one unsharded process, 4,605,380 ms): `[  PASSED  ] 13 tests.` with
    `[  SKIPPED  ] 1 test` (`PipelineDivergenceCObservation.GenerateReport`, skipped by its own environment gate) and
    `YOU HAVE 8 DISABLED TESTS`.

## 2. The five commits

| Act | Commit | Subject |
|---|---|---|
| 1 — landing | `48afb7f36a141092c9ce363adb9e942a83e6e2a2` | record: the second pass's check and its rulings of 2026-12-16 20:39, DT-27 in the catalogue, the P4 check script and dispatch |
| 2 — predictions | `ae72af444b60594bcfcec90f14a7e0bffa6977e4` | audit: P4 predictions for the first portion's 94 branches, written before any count |
| 3 — instrument | `39ae85235d439c22cc9965450c66fe9320448291` | audit: default-off P4 fire counter on the first portion's 94 branches and its DISABLED sweep test; removed again at the end of this run |
| 5 — freeze | `926d45ec236df6ba12c4eac5b6a86feab8b73365` | audit: P4 fire counts of the first portion's 94 branches on the Bach chorales and the large scores, frozen |
| 6 — revert | `47293faa0c79d91bed92941f42756117dc2e3f48` | Revert of the instrument commit (`git revert --no-edit`) |

Each was pushed to `origin` and `HEAD` equalled `origin/master` after each push. Act 1 staged exactly the six paths
(`git diff --cached --stat`: 6 files, 3 new). **The instrument commit `39ae85235d` is the one-cherry-pick re-add**
(the OI-110 disposition).

## 3. The instrument (act 3)

- `src/composing/analysis/auditfirecounter.h`, header-only, namespace `mu::composing::analysis::audit`: `fire(id, cond)`
  returns `cond`; only while the flag is on it adds to the true/false count of `id`, stored in a map keyed by the
  id's **text**. A per-thread table from the literal's address to its counter only speeds the lookup (every address
  with the same text reaches the same counter). While off: one relaxed atomic load — no allocation, lock or I/O.
  `setEnabled`, `reset` (zeroes the counts), `readCounts`.
- **94 wraps**, one per row, each `if (audit::fire("<address>", cond))` or `audit::fire("<address>", c) ? x : y`, plus
  one `#include` per file. Per-file counts at the instrument commit: `regiontonecollector.h` 6, `jointdecoder.cpp` 11,
  `jointfactadapter.cpp` 45, `note_model.cpp` 21, `metricweights.cpp` 8, `sectionrecordadapter.cpp` 3
  (`git diff --numstat` of each file: insertions = rows + 1, deletions = rows, except `jointdecoder.cpp` 13/12
  because row 109's condition spans two lines).
- **No row was wrapped by its `context`:** every one of the 94 rows has its tested condition on the row's own line.
  Each wrap sits one line below the row's line (the include added above it); `sites.csv` records each.
- `TEST(AuditPortion1Fire, DISABLED_Sweep)` in `pipeline_snapshot_tests.cpp`, with the two includes the instruction
  names, as act 3 point 3 describes; it reads the 94 addresses from `portion1_rows.csv` at run time (it printed
  `[p4] branch rows read: 94`).
- **The build** with the counter compiled in: `ninja-exit:0`; the only compiler warnings were two pre-existing
  C4100s in `chordanalyzer.cpp` and `chordsymbolformatter.cpp`, files this run did not touch.

### 3.1 The proof that the counter changes nothing — run SHARDED, on the user's ruling

**Deviation, ruled by the user in this session:** the user asked whether the snapshot suite could be parallelized and
then ruled: *"shard acts 3 and 6, list every shard line"*. So in acts 3 and 6 `composing_tests.exe` ran as one process
(unfiltered) and `pipeline_snapshot_tests.exe` ran unfiltered in **14 parallel processes** with
`GTEST_TOTAL_SHARDS=14` and `GTEST_SHARD_INDEX=0..13`. A sharded run prints one pass line per shard; **the suite's pass
line below is therefore the SUM of the shard lines, not one line read at its object**, and every shard line is listed
verbatim so the sum can be checked. Check 7's baseline was taken unsharded (it was already running when the question
was asked). Every test appears in exactly one shard, and the set of tests is exactly check 7's 14.

**Act 3 (counter compiled in, off):** `composing_tests.exe`: `[  PASSED  ] 1186 tests.` — identical to check 7.
`pipeline_snapshot_tests.exe`, shard lines verbatim (test run, pass line):

| Shard | Test | Pass line |
|---|---|---|
| 0 | `SectionRecordAdapterAnnotation.RecordArmEmitsRecordDerivedStrings` | `[  PASSED  ] 1 test.` |
| 1 | `ImplodeRecordArm.RecordArmEmitsRecordDerivedChordTrack` | `[  PASSED  ] 1 test.` |
| 2 | `PipelineDivergenceCObservation.GenerateReport` (skipped) | `[  PASSED  ] 0 tests.` + `[  SKIPPED ] 1 test` |
| 3 | `…MatchesGoldenSnapshot/bach_chorale_001` | `[  PASSED  ] 1 test.` |
| 4 | `…MatchesGoldenSnapshot/bach_chorale_003` | `[  PASSED  ] 1 test.` |
| 5 | `…MatchesGoldenSnapshot/bach_bwv806_prelude` | `[  PASSED  ] 1 test.` |
| 6 | `…MatchesGoldenSnapshot/bach_bwv806_gigue` | `[  PASSED  ] 1 test.` |
| 7 | `…MatchesGoldenSnapshot/mozart_k279_1` | `[  PASSED  ] 1 test.` |
| 8 | `…MatchesGoldenSnapshot/mozart_k280_1` | `[  PASSED  ] 1 test.` |
| 9 | `…MatchesGoldenSnapshot/chopin_bi105_op30_1` | `[  PASSED  ] 1 test.` |
| 10 | `…MatchesGoldenSnapshot/chopin_bi105_op30_2` | `[  PASSED  ] 1 test.` |
| 11 | `…MatchesGoldenSnapshot/corelli_op01n08a` | `[  PASSED  ] 1 test.` |
| 12 | `…MatchesGoldenSnapshot/schumann_kinderszenen_n01` | `[  PASSED  ] 1 test.` |
| 13 | `…MatchesGoldenSnapshot/bach_chorale_137` | `[  PASSED  ] 1 test.` |

Sum: **13 passed, 1 skipped** = check 7's `[  PASSED  ] 13 tests.` with the same skipped test. Every process exited 0.
The goldens are byte-identical: none was refreshed, and `tools/audit/changed_paths.py` after the runs listed no path
under `src/notation/tests/pipeline_snapshot_tests/snapshots/`. The disabled-test count is spread over the shards
and was not compared, as the instruction says.

## 4. The count (act 4)

`pipeline_snapshot_tests.exe --gtest_also_run_disabled_tests --gtest_filter='*AuditPortion1Fire*'` ran to the end,
unstopped; pass line `[  PASSED  ] 1 test.` It wrote `fires.csv` and `scores.csv`. All 361 chorales ran **full**
(produceNotationRecord ok on every one; analyzeSectionFromRecord run). Of the 23 large scores, 11 ran full and 12
**facts-only** (their uncounted event count exceeds 4,000) — listed in §6. **No score failed to load, no record came
back not ok, and nothing crashed.**

## 5. The check script (act 5), verbatim

`python -I records/cowork/audit_p4/p4_check.py --repo . --instrument 39ae85235d439c22cc9965450c66fe9320448291
--predictions ae72af444b60594bcfcec90f14a7e0bffa6977e4 --out tools/audit/specaudit/p4_portion1` — exit 0, first run:

```
population A: scores 361 (full 361); DEAD 6, ALWAYS-TRUE 17, ALWAYS-FALSE 40, MIXED 31; predictions met 88 of 94
population B: scores 23 (facts-only 12, full 11); DEAD 6, ALWAYS-TRUE 16, ALWAYS-FALSE 31, MIXED 41; predictions met 92 of 94
rows 94, sites 94, counts 188, predictions 188, problems 0
```

`sites.csv` was generated by a scratch script from the instrument commit's blobs (`git show <commit>:<file>`, the one
line carrying each id), not typed.

## 6. The rows by outcome, with their predictions

Generated by a scratch script from the freeze commit's `fires.csv`, `predictions.csv` and `scores.csv`
(`git show 926d45ec23:…`), not transcribed by hand. "(missed)" marks an outcome that differs from the prediction.

**Population A, DEAD (6 rows)**

| Row | evaluated | true | false | Prediction |
|---|---:|---:|---:|---|
| `src/composing/analysis/notemodel/note_model.cpp:409:branches:1` | 0 | 0 | 0 | DEAD |
| `src/composing/analysis/scoreharvest/metricweights.cpp:147:branches:1` | 0 | 0 | 0 | DEAD |
| `src/composing/analysis/scoreharvest/metricweights.cpp:152:branches:1` | 0 | 0 | 0 | DEAD |
| `src/composing/analysis/scoreharvest/metricweights.cpp:158:branches:1` | 0 | 0 | 0 | DEAD |
| `src/composing/analysis/scoreharvest/metricweights.cpp:163:branches:1` | 0 | 0 | 0 | DEAD |
| `src/composing/analysis/scoreharvest/metricweights.cpp:173:branches:1` | 0 | 0 | 0 | DEAD |

**Population A, ALWAYS-TRUE (17 rows)**

| Row | evaluated | true | false | Prediction |
|---|---:|---:|---:|---|
| `src/composing/analysis/joint/jointdecoder.cpp:109:branches:1` | 83225 | 83225 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointdecoder.cpp:136:branches:1` | 84389 | 84389 | 0 | MIXED (missed) |
| `src/composing/analysis/joint/jointfactadapter.cpp:218:branches:1` | 84389 | 84389 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/notemodel/note_model.cpp:199:branches:1` | 165894 | 165894 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/notemodel/note_model.cpp:206:branches:1` | 168790 | 168790 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/notemodel/note_model.cpp:275:branches:1` | 168790 | 168790 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/notemodel/note_model.cpp:276:branches:1` | 168790 | 168790 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/scoreharvest/metricweights.cpp:142:branches:1` | 299 | 299 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:160:branches:1` | 5278 | 5278 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:344:branches:1` | 5414 | 5414 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:348:branches:1` | 361 | 361 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:358:branches:1` | 361 | 361 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:381:branches:1` | 722 | 722 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:382:branches:1` | 722 | 722 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:383:branches:1` | 722 | 722 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:411:branches:1` | 84389 | 84389 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/section/sectionrecordadapter.cpp:347:branches:1` | 14563 | 14563 | 0 | ALWAYS-TRUE |

**Population A, ALWAYS-FALSE (40 rows)**

| Row | evaluated | true | false | Prediction |
|---|---:|---:|---:|---|
| `src/composing/analysis/engravingbridge/regiontonecollector.h:76:branches:1` | 118868 | 0 | 118868 | ALWAYS-FALSE |
| `src/composing/analysis/engravingbridge/regiontonecollector.h:80:branches:1` | 118868 | 0 | 118868 | ALWAYS-FALSE |
| `src/composing/analysis/engravingbridge/regiontonecollector.h:83:branches:1` | 118868 | 0 | 118868 | ALWAYS-FALSE |
| `src/composing/analysis/engravingbridge/regiontonecollector.h:96:branches:1` | 118868 | 0 | 118868 | ALWAYS-FALSE |
| `src/composing/analysis/engravingbridge/regiontonecollector.h:99:branches:1` | 118868 | 0 | 118868 | ALWAYS-FALSE |
| `src/composing/analysis/engravingbridge/regiontonecollector.h:102:branches:1` | 118868 | 0 | 118868 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointdecoder.cpp:149:branches:1` | 29513 | 0 | 29513 | MIXED (missed) |
| `src/composing/analysis/joint/jointfactadapter.cpp:69:branches:1` | 113902 | 0 | 113902 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:116:branches:1` | 5414 | 0 | 5414 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:119:branches:1` | 5414 | 0 | 5414 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:207:branches:1` | 89803 | 0 | 89803 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:214:branches:1` | 84389 | 0 | 84389 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:258:branches:1` | 29513 | 0 | 29513 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:77:branches:1` | 168782 | 0 | 168782 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:81:branches:1` | 5728 | 0 | 5728 | MIXED (missed) |
| `src/composing/analysis/notemodel/note_model.cpp:121:branches:1` | 1444 | 0 | 1444 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:125:branches:1` | 1444 | 0 | 1444 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:173:branches:1` | 722 | 0 | 722 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:178:branches:1` | 722 | 0 | 722 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:236:branches:1` | 12 | 0 | 12 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:244:branches:1` | 12 | 0 | 12 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:329:branches:1` | 722 | 0 | 722 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:359:branches:1` | 14563 | 0 | 14563 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:389:branches:1` | 14563 | 0 | 14563 | ALWAYS-FALSE |
| `src/composing/analysis/scoreharvest/metricweights.cpp:60:branches:1` | 97504 | 0 | 97504 | ALWAYS-FALSE |
| `src/composing/analysis/scoreharvest/metricweights.cpp:66:branches:1` | 97504 | 0 | 97504 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:134:branches:1` | 361 | 0 | 361 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:144:branches:1` | 5414 | 0 | 5414 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:178:branches:1` | 5034 | 0 | 5034 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:185:branches:1` | 361 | 0 | 361 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:329:branches:1` | 361 | 0 | 361 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:362:branches:1` | 361 | 0 | 361 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:364:branches:1` | 361 | 0 | 361 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:396:branches:1` | 84389 | 0 | 84389 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:399:branches:1` | 84389 | 0 | 84389 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:418:branches:1` | 84389 | 0 | 84389 | MIXED (missed) |
| `src/composing/analysis/joint/jointfactadapter.cpp:474:branches:1` | 117998 | 0 | 117998 | MIXED (missed) |
| `src/composing/analysis/joint/jointfactadapter.cpp:489:branches:1` | 29513 | 0 | 29513 | MIXED (missed) |
| `src/composing/analysis/section/sectionrecordadapter.cpp:320:branches:1` | 361 | 0 | 361 | ALWAYS-FALSE |
| `src/composing/analysis/section/sectionrecordadapter.cpp:344:branches:1` | 14563 | 0 | 14563 | ALWAYS-FALSE |

**Population B, DEAD (6 rows)**

| Row | evaluated | true | false | Prediction |
|---|---:|---:|---:|---|
| `src/composing/analysis/notemodel/note_model.cpp:409:branches:1` | 0 | 0 | 0 | DEAD |
| `src/composing/analysis/scoreharvest/metricweights.cpp:147:branches:1` | 0 | 0 | 0 | DEAD |
| `src/composing/analysis/scoreharvest/metricweights.cpp:152:branches:1` | 0 | 0 | 0 | DEAD |
| `src/composing/analysis/scoreharvest/metricweights.cpp:158:branches:1` | 0 | 0 | 0 | DEAD |
| `src/composing/analysis/scoreharvest/metricweights.cpp:163:branches:1` | 0 | 0 | 0 | DEAD |
| `src/composing/analysis/scoreharvest/metricweights.cpp:173:branches:1` | 0 | 0 | 0 | DEAD |

**Population B, ALWAYS-TRUE (16 rows)**

| Row | evaluated | true | false | Prediction |
|---|---:|---:|---:|---|
| `src/composing/analysis/joint/jointdecoder.cpp:109:branches:1` | 824085 | 824085 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:218:branches:1` | 824114 | 824114 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/notemodel/note_model.cpp:199:branches:1` | 929248 | 929248 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/notemodel/note_model.cpp:206:branches:1` | 969898 | 969898 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/notemodel/note_model.cpp:275:branches:1` | 969898 | 969898 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/notemodel/note_model.cpp:276:branches:1` | 969898 | 969898 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/scoreharvest/metricweights.cpp:142:branches:1` | 3203935 | 3203935 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:160:branches:1` | 23846 | 23846 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:344:branches:1` | 23922 | 23922 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:348:branches:1` | 23 | 23 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:358:branches:1` | 23 | 23 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:381:branches:1` | 580 | 580 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:382:branches:1` | 580 | 580 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:383:branches:1` | 580 | 580 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/joint/jointfactadapter.cpp:411:branches:1` | 824114 | 824114 | 0 | ALWAYS-TRUE |
| `src/composing/analysis/section/sectionrecordadapter.cpp:347:branches:1` | 3892 | 3892 | 0 | ALWAYS-TRUE |

**Population B, ALWAYS-FALSE (31 rows)**

| Row | evaluated | true | false | Prediction |
|---|---:|---:|---:|---|
| `src/composing/analysis/engravingbridge/regiontonecollector.h:76:branches:1` | 5190814 | 0 | 5190814 | ALWAYS-FALSE |
| `src/composing/analysis/engravingbridge/regiontonecollector.h:80:branches:1` | 5190814 | 0 | 5190814 | ALWAYS-FALSE |
| `src/composing/analysis/engravingbridge/regiontonecollector.h:83:branches:1` | 5190814 | 0 | 5190814 | ALWAYS-FALSE |
| `src/composing/analysis/engravingbridge/regiontonecollector.h:102:branches:1` | 5190814 | 0 | 5190814 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:69:branches:1` | 996725 | 0 | 996725 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:116:branches:1` | 23922 | 0 | 23922 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:207:branches:1` | 848036 | 0 | 848036 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:214:branches:1` | 824114 | 0 | 824114 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:258:branches:1` | 172611 | 0 | 172611 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:77:branches:1` | 913826 | 0 | 913826 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:121:branches:1` | 68 | 0 | 68 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:125:branches:1` | 68 | 0 | 68 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:173:branches:1` | 34 | 0 | 34 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:178:branches:1` | 34 | 0 | 34 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:236:branches:1` | 3435 | 0 | 3435 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:329:branches:1` | 34 | 0 | 34 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:359:branches:1` | 3892 | 0 | 3892 | ALWAYS-FALSE |
| `src/composing/analysis/notemodel/note_model.cpp:389:branches:1` | 3892 | 0 | 3892 | ALWAYS-FALSE |
| `src/composing/analysis/scoreharvest/metricweights.cpp:60:branches:1` | 64061 | 0 | 64061 | ALWAYS-FALSE |
| `src/composing/analysis/scoreharvest/metricweights.cpp:66:branches:1` | 64061 | 0 | 64061 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:134:branches:1` | 23 | 0 | 23 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:144:branches:1` | 23922 | 0 | 23922 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:178:branches:1` | 23843 | 0 | 23843 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:185:branches:1` | 23 | 0 | 23 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:329:branches:1` | 23 | 0 | 23 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:362:branches:1` | 23 | 0 | 23 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:364:branches:1` | 23 | 0 | 23 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:396:branches:1` | 824114 | 0 | 824114 | ALWAYS-FALSE |
| `src/composing/analysis/joint/jointfactadapter.cpp:399:branches:1` | 824114 | 0 | 824114 | ALWAYS-FALSE |
| `src/composing/analysis/section/sectionrecordadapter.cpp:320:branches:1` | 11 | 0 | 11 | ALWAYS-FALSE |
| `src/composing/analysis/section/sectionrecordadapter.cpp:344:branches:1` | 3892 | 0 | 3892 | ALWAYS-FALSE |

**Predictions missed (outcome differs from the prediction)**

| Row | Population | Prediction | Outcome | evaluated | true | false |
|---|---|---|---|---:|---:|---:|
| `src/composing/analysis/joint/jointdecoder.cpp:136:branches:1` | A | MIXED | ALWAYS-TRUE | 84389 | 84389 | 0 |
| `src/composing/analysis/joint/jointdecoder.cpp:149:branches:1` | A | MIXED | ALWAYS-FALSE | 29513 | 0 | 29513 |
| `src/composing/analysis/notemodel/note_model.cpp:81:branches:1` | A | MIXED | ALWAYS-FALSE | 5728 | 0 | 5728 |
| `src/composing/analysis/joint/jointfactadapter.cpp:418:branches:1` | A | MIXED | ALWAYS-FALSE | 84389 | 0 | 84389 |
| `src/composing/analysis/joint/jointfactadapter.cpp:474:branches:1` | A | MIXED | ALWAYS-FALSE | 117998 | 0 | 117998 |
| `src/composing/analysis/joint/jointfactadapter.cpp:489:branches:1` | A | MIXED | ALWAYS-FALSE | 29513 | 0 | 29513 |
| `src/composing/analysis/engravingbridge/regiontonecollector.h:96:branches:1` | B | ALWAYS-FALSE | MIXED | 5571790 | 184885 | 5386905 |
| `src/composing/analysis/notemodel/note_model.cpp:244:branches:1` | B | ALWAYS-FALSE | MIXED | 3641 | 5 | 3636 |

**Rows dead on one population and live on the other**

None: every row that is DEAD on one population is DEAD on the other.

**Scores not run in full**

| Population | Score | events | run | note |
|---|---|---:|---|---|
| B | bach-mass-in-b-minor-bwv-232-part-1.mscz | 11196 | facts-only | events 11196 exceed the 4000-event cap: buildAdapterFacts only |
| B | bach-the-art-of-the-fugue.mscz | 20430 | facts-only | events 20430 exceed the 4000-event cap: buildAdapterFacts only |
| B | beethoven-ludwig-van-symphony-no-7-op-92-i-poco-sostenuto.mscz | 4948 | facts-only | events 4948 exceed the 4000-event cap: buildAdapterFacts only |
| B | beethoven-symphony-no-9-op-125.mscz | 15067 | facts-only | events 15067 exceed the 4000-event cap: buildAdapterFacts only |
| B | dvorak-cello-concerto-in-b-minor-mvt-1.mscz | 4084 | facts-only | events 4084 exceed the 4000-event cap: buildAdapterFacts only |
| B | faure-piano-quintet-no-2-op-115.mscz | 9745 | facts-only | events 9745 exceed the 4000-event cap: buildAdapterFacts only |
| B | gluck-iphigenie-en-aulide-vocal-score.mscz | 29677 | facts-only | events 29677 exceed the 4000-event cap: buildAdapterFacts only |
| B | holst-the-planets-op-32.mscz | 11336 | facts-only | events 11336 exceed the 4000-event cap: buildAdapterFacts only |
| B | mozart-symphony-no-41-jupiter-k-551.mscz | 6811 | facts-only | events 6811 exceed the 4000-event cap: buildAdapterFacts only |
| B | mozart-symphony-no-41-jupiter.mscz | 6811 | facts-only | events 6811 exceed the 4000-event cap: buildAdapterFacts only |
| B | string-quartet-in-d-minor-d-810-death-and-the-maiden-franz-schubert.mscz | 9120 | facts-only | events 9120 exceed the 4000-event cap: buildAdapterFacts only |
| B | symphony-no9-op125-ludwig-van-beethoven-beethoven-symphony-no-9-op-125-arranged-bu-andrew-moranty-credit-to-openscore.mscz | 15067 | facts-only | events 15067 exceed the 4000-event cap: buildAdapterFacts only |

Load-failed scores: 0.

## 7. Facts established while reading the misses (no judgement; the meaning is the Cowork side's)

**The six missed predictions on A are all fermata rows** (`note_model.cpp:81`, `jointfactadapter.cpp:418`, `:474`,
`:489`, `jointdecoder.cpp:136`, `:149`). On the 361 chorales, `chordHasFermata` evaluated 5,728 segment annotations
and found **no** fermata on the chord's track, so no note and no event of any chorale carries a fermata fact. The
prediction assumed the chorales' phrase-end fermatas reach these rows. A read-only look at the score files (Grep over
`tools/dcml/bach_chorales/MS3/`) shows why the count is what it is: the files contain **no `<Fermata>` element**
(0 matches) — their fermatas are written as chord articulations, `<Articulation><subtype>fermataAbove</subtype>`
(the word "fermata", any case, occurs 4,531 times across all 361 files; e.g. `001 Aus meines Herzens Grunde.mscx`
lines 262–264). `chordHasFermata` (`note_model.cpp:73-86`) reads only Fermata items among the segment's annotations.
On the large scores the same rows do fire (`note_model.cpp:81` B: 1,334 true; `jointfactadapter.cpp:418` B: 1,310 true).
This was not taken as a STOP: it is none of the four STOP events of the instruction's rule 4 (the count was produced
and is consistent with what the code reads), and the instruction gives the meaning of each count to the Cowork side.
It is surfaced here first so it is not read past. **What it bears on is not established here** (e.g. whether the
fitted fermata covariate sees on these files what it saw on the fitting data).

**The two missed predictions on B:** `regiontonecollector.h:96` (`!st->show()`) is MIXED (184,885 true) — some large
scores have hidden staves, which the prediction assumed they did not; `note_model.cpp:244` (a grace note tied back)
is MIXED (5 true of 3,641) — the prediction assumed a grace note is never tied back.

## 8. Act 6 — the counter removed

`git revert --no-edit 39ae85235d…` → `47293faa0c…` (8 files, 95 insertions, 475 deletions — the instrument's mirror),
pushed; `git diff b518af54bb9d0b01f50ec2f4e5a4fae0a21ee04f HEAD -- src/` written to a scratchpad file: **empty**.
`git ls-files -m -- src/` and `-o --exclude-standard -- src/` list nothing. Rebuilt both targets: `ninja-exit:0`
(the build's PowerShell wrapper returned later than the build itself; the log's `ninja-exit:0` line is written only
after ninja returns, and no ninja, cl or link process was alive when the runs below started; what held the wrapper
was not established — a lingering compiler PDB server is likely but unverified).

Runs (sharded as in §3.1, on the user's ruling): `composing_tests.exe`: `[  PASSED  ] 1186 tests.` —
`pipeline_snapshot_tests.exe` shard lines verbatim:

| Shard | Test | Pass line |
|---|---|---|
| 0 | `SectionRecordAdapterAnnotation.RecordArmEmitsRecordDerivedStrings` | `[  PASSED  ] 1 test.` |
| 1 | `ImplodeRecordArm.RecordArmEmitsRecordDerivedChordTrack` | `[  PASSED  ] 1 test.` |
| 2 | `PipelineDivergenceCObservation.GenerateReport` (skipped) | `[  PASSED  ] 0 tests.` + `[  SKIPPED ] 1 test` |
| 3 | `…MatchesGoldenSnapshot/bach_chorale_001` | `[  PASSED  ] 1 test.` |
| 4 | `…MatchesGoldenSnapshot/bach_chorale_003` | `[  PASSED  ] 1 test.` |
| 5 | `…MatchesGoldenSnapshot/bach_bwv806_prelude` | `[  PASSED  ] 1 test.` |
| 6 | `…MatchesGoldenSnapshot/bach_bwv806_gigue` | `[  PASSED  ] 1 test.` |
| 7 | `…MatchesGoldenSnapshot/mozart_k279_1` | `[  PASSED  ] 1 test.` |
| 8 | `…MatchesGoldenSnapshot/mozart_k280_1` | `[  PASSED  ] 1 test.` |
| 9 | `…MatchesGoldenSnapshot/chopin_bi105_op30_1` | `[  PASSED  ] 1 test.` |
| 10 | `…MatchesGoldenSnapshot/chopin_bi105_op30_2` | `[  PASSED  ] 1 test.` |
| 11 | `…MatchesGoldenSnapshot/corelli_op01n08a` | `[  PASSED  ] 1 test.` |
| 12 | `…MatchesGoldenSnapshot/schumann_kinderszenen_n01` | `[  PASSED  ] 1 test.` |
| 13 | `…MatchesGoldenSnapshot/bach_chorale_137` | `[  PASSED  ] 1 test.` |

Sum: 13 passed, 1 skipped — check 7's pass lines. Every process exited 0.

## 9. What did not happen

No row was judged and no verdict changed; nothing was fixed or tuned; no constant, behaviour or golden changed
(`--update-goldens` was never run); nothing under `tools/corpus/` or `tools/robust_stop/` was touched; no other tool,
specification or record was edited; `STATUS.md` was not updated; no open-items row or register entry was written.
`tools/audit/claude_md_finer_archive.json` and every path modified or untracked at the start and not named by the
instruction was left unstaged. No subagent was used. No running build or measurement was stopped. `src/` is as at the
start commit. The predictions table was not changed after its commit, and no table was changed after the freeze
commit. The deviations from the instruction's letter are three, each stated where it occurs: the model (banner note),
the build route through `vcvars64.bat` (§1, check 7), and the sharded suite runs in acts 3 and 6 (§3.1, the user's
ruling).
