K=14 shards; pool 10 at once; exe-dir C:/s/MS/ninja_build_rel; batch_analyze C:/s/MS/ninja_build_rel/batch_analyze.exe; total wall 329.7 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 313 tests from 96 test suites ran. (65061 ms total) / [  PASSED  ] 313 tests. / YOU HAVE 1 DISABLED TEST | 67.9 |
| composing_shard1 | 0 | [==========] 313 tests from 96 test suites ran. (53190 ms total) / [  PASSED  ] 313 tests. | 54.0 |
| composing_shard2 | 0 | [==========] 313 tests from 100 test suites ran. (93099 ms total) / [  PASSED  ] 313 tests. / YOU HAVE 1 DISABLED TEST | 93.9 |
| composing_shard3 | 0 | [==========] 313 tests from 96 test suites ran. (12255 ms total) / [  PASSED  ] 313 tests. | 13.0 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (32181 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 35.2 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (24193 ms total) / [  PASSED  ] 1 test. | 27.2 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (0 ms total) / [  PASSED  ] 0 tests. / [  SKIPPED ] 1 test, listed below: / YOU HAVE 6 DISABLED TESTS | 3.1 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (22478 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 25.7 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (13950 ms total) / [  PASSED  ] 1 test. | 17.0 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (103935 ms total) / [  PASSED  ] 1 test. | 107.0 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (83191 ms total) / [  PASSED  ] 1 test. | 86.2 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (127860 ms total) / [  PASSED  ] 1 test. | 130.8 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (115391 ms total) / [  PASSED  ] 1 test. | 118.4 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (37559 ms total) / [  PASSED  ] 1 test. | 38.6 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (48642 ms total) / [  PASSED  ] 1 test. | 49.5 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (10836 ms total) / [  PASSED  ] 1 test. | 11.6 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (14443 ms total) / [  PASSED  ] 1 test. | 15.2 |
| pipeline_snapshot_shard13 | 0 | [==========] 1 test from 1 test suite ran. (23745 ms total) / [  PASSED  ] 1 test. | 24.6 |
| notation_tests | 0 | [==========] 85 tests from 13 test suites ran. (85256 ms total) / [  PASSED  ] 81 tests. / [  SKIPPED ] 4 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 88.0 |
| test_batch_analyze_B1 | 0 | PASS check_repeated_measure_number / PASS check_single_measure_number / PASS check_key_candidates_missing_tick / batch_analyze B1 checks passed (5) | 66.3 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 32.1 |
| test_batch_analyze_B3 | 0 | PASS H-S-7 quality map / PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 3 checks run passed | 48.4 |
| test_batch_analyze_B5 | 0 | PASS check_modulation_override_decision / PASS check_dump_manifest / PASS check_joint_key_menu / batch_analyze B5 checks passed (6) | 126.6 |
| test_batch_analyze_default_arm | 0 | batch_analyze default-arm checks passed (38) | 61.4 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 39.8 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 79.0 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 34.7 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 329.7 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 150.8 |
| unittest_tools_tests | 0 | ...................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 531 tests in 22.973s / OK | 28.5 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.005s / OK | 0.5 |

Totals over the shards:
- composing: ran 1252 (unique names 1252), passed 1252, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 14 (unique names 14), passed 13, skipped 1, failed 0, disabled per process summed 8
- notation: ran 85 (unique names 85), passed 81, skipped 4, failed 0, disabled per process summed 3
