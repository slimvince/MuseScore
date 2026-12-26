K=14 shards; pool 6 at once; exe-dir C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe5; batch_analyze C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe5/batch_analyze.exe; total wall 417.6 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 263 tests from 85 test suites ran. (61853 ms total) / [  PASSED  ] 263 tests. | 64.5 |
| composing_shard1 | 0 | [==========] 263 tests from 83 test suites ran. (51566 ms total) / [  PASSED  ] 263 tests. / YOU HAVE 1 DISABLED TEST | 52.4 |
| composing_shard2 | 0 | [==========] 263 tests from 86 test suites ran. (76076 ms total) / [  PASSED  ] 263 tests. | 77.3 |
| composing_shard3 | 0 | [==========] 262 tests from 87 test suites ran. (57753 ms total) / [  PASSED  ] 262 tests. / YOU HAVE 1 DISABLED TEST | 58.5 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (36468 ms total) / [  PASSED  ] 1 test. | 39.4 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (27952 ms total) / [  PASSED  ] 1 test. | 30.9 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (25722 ms total) / [  PASSED  ] 1 test. / YOU HAVE 3 DISABLED TESTS | 28.7 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (16055 ms total) / [  PASSED  ] 1 test. | 19.0 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (107168 ms total) / [  PASSED  ] 1 test. | 110.1 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (86202 ms total) / [  PASSED  ] 1 test. | 87.3 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (127350 ms total) / [  PASSED  ] 1 test. | 128.5 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (115118 ms total) / [  PASSED  ] 1 test. | 116.1 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (40182 ms total) / [  PASSED  ] 1 test. | 41.1 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (48033 ms total) / [  PASSED  ] 1 test. | 48.8 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (10513 ms total) / [  PASSED  ] 1 test. | 11.3 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (12689 ms total) / [  PASSED  ] 1 test. | 13.5 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (20570 ms total) / [  PASSED  ] 1 test. | 21.2 |
| pipeline_snapshot_shard13 | 0 | [==========] 0 tests from 0 test suites ran. (0 ms total) / [  PASSED  ] 0 tests. | 0.7 |
| notation_tests | 0 | [==========] 84 tests from 14 test suites ran. (285819 ms total) / [  PASSED  ] 75 tests. / [  SKIPPED ] 9 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 288.3 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 38.2 |
| test_batch_analyze_B3 | 0 | PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 2 checks run passed | 42.8 |
| test_batch_analyze_default_arm | 0 | batch_analyze default-arm checks passed (2) | 52.0 |
| test_batch_analyze_input_and_notes | 0 | PASS check_harpsichord_is_analyzed / PASS check_bwv227_bar_9_has_its_e / PASS check_chord_kinds_are_named_alike / batch_analyze input and notes checks passed (3; known failures: 1) | 53.7 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 42.8 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 55.6 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 17.9 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 388.9 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 133.4 |
| unittest_tools_tests | 0 | ................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 476 tests in 27.366s / OK (skipped=3) | 32.1 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.006s / OK | 0.7 |

Totals over the shards:
- composing: ran 1051 (unique names 1051), passed 1051, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 13 (unique names 13), passed 13, skipped 0, failed 0, disabled per process summed 3
- notation: ran 84 (unique names 84), passed 75, skipped 9, failed 0, disabled per process summed 3
