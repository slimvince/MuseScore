K=14 shards; pool 6 at once; exe-dir C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe4; batch_analyze C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe4/batch_analyze.exe; total wall 367.5 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 131 tests from 52 test suites ran. (58857 ms total) / [  PASSED  ] 131 tests. | 59.6 |
| composing_shard1 | 0 | [==========] 131 tests from 51 test suites ran. (42645 ms total) / [  PASSED  ] 131 tests. / YOU HAVE 1 DISABLED TEST | 43.3 |
| composing_shard2 | 0 | [==========] 131 tests from 48 test suites ran. (39421 ms total) / [  PASSED  ] 131 tests. / YOU HAVE 1 DISABLED TEST | 40.1 |
| composing_shard3 | 0 | [==========] 130 tests from 51 test suites ran. (61748 ms total) / [  PASSED  ] 130 tests. | 62.4 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (29657 ms total) / [  PASSED  ] 1 test. | 31.8 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (23142 ms total) / [  PASSED  ] 1 test. | 25.4 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (21466 ms total) / [  PASSED  ] 1 test. / YOU HAVE 3 DISABLED TESTS | 23.7 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (12964 ms total) / [  PASSED  ] 1 test. | 15.2 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (100809 ms total) / [  PASSED  ] 1 test. | 103.1 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (84478 ms total) / [  PASSED  ] 1 test. | 85.2 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (120226 ms total) / [  PASSED  ] 1 test. | 120.9 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (116132 ms total) / [  PASSED  ] 1 test. | 116.8 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (49177 ms total) / [  PASSED  ] 1 test. | 49.9 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (43963 ms total) / [  PASSED  ] 1 test. | 44.9 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (8282 ms total) / [  PASSED  ] 1 test. | 9.0 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (11230 ms total) / [  PASSED  ] 1 test. | 11.9 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (19494 ms total) / [  PASSED  ] 1 test. | 20.2 |
| pipeline_snapshot_shard13 | 0 | [==========] 0 tests from 0 test suites ran. (0 ms total) / [  PASSED  ] 0 tests. | 0.7 |
| notation_tests | 0 | [==========] 83 tests from 14 test suites ran. (237908 ms total) / [  PASSED  ] 74 tests. / [  SKIPPED ] 9 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 240.7 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 34.8 |
| test_batch_analyze_B3 | 0 | PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 2 checks run passed | 42.3 |
| test_batch_analyze_default_arm | 0 | batch_analyze default-arm checks passed (2) | 45.1 |
| test_batch_analyze_input_and_notes | 0 | PASS check_harpsichord_is_analyzed / PASS check_bwv227_bar_9_has_its_e / PASS check_chord_kinds_are_named_alike / batch_analyze input and notes checks passed (3; known failures: 1) | 54.5 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 35.0 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 81.7 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 28.8 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 338.1 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 112.6 |
| unittest_tools_tests | 0 | ................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 476 tests in 24.290s / OK (skipped=3) | 26.8 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.005s / OK | 0.4 |

Totals over the shards:
- composing: ran 523 (unique names 523), passed 523, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 13 (unique names 13), passed 13, skipped 0, failed 0, disabled per process summed 3
- notation: ran 83 (unique names 83), passed 74, skipped 9, failed 0, disabled per process summed 3
