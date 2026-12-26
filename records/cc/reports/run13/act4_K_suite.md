K=14 shards; pool 10 at once; exe-dir C:/s/MS/ninja_build_rel; batch_analyze C:/s/MS/ninja_build_rel/batch_analyze.exe; total wall 307.2 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 314 tests from 96 test suites ran. (59618 ms total) / [  PASSED  ] 314 tests. / YOU HAVE 1 DISABLED TEST | 62.5 |
| composing_shard1 | 0 | [==========] 313 tests from 96 test suites ran. (53812 ms total) / [  PASSED  ] 313 tests. | 54.6 |
| composing_shard2 | 0 | [==========] 313 tests from 100 test suites ran. (94124 ms total) / [  PASSED  ] 313 tests. / YOU HAVE 1 DISABLED TEST | 94.9 |
| composing_shard3 | 0 | [==========] 313 tests from 96 test suites ran. (17716 ms total) / [  PASSED  ] 313 tests. | 18.5 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (30311 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 33.2 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (22550 ms total) / [  PASSED  ] 1 test. | 25.4 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (0 ms total) / [  PASSED  ] 0 tests. / [  SKIPPED ] 1 test, listed below: / YOU HAVE 6 DISABLED TESTS | 2.8 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (20294 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 23.1 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (12656 ms total) / [  PASSED  ] 1 test. | 15.2 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (103965 ms total) / [  PASSED  ] 1 test. | 107.1 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (84555 ms total) / [  PASSED  ] 1 test. | 88.3 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (131435 ms total) / [  PASSED  ] 1 test. | 134.3 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (116911 ms total) / [  PASSED  ] 1 test. | 120.1 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (36345 ms total) / [  PASSED  ] 1 test. | 37.3 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (50179 ms total) / [  PASSED  ] 1 test. | 51.0 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (11154 ms total) / [  PASSED  ] 1 test. | 11.9 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (14689 ms total) / [  PASSED  ] 1 test. | 15.5 |
| pipeline_snapshot_shard13 | 0 | [==========] 1 test from 1 test suite ran. (23756 ms total) / [  PASSED  ] 1 test. | 24.6 |
| notation_tests | 0 | [==========] 85 tests from 13 test suites ran. (86392 ms total) / [  PASSED  ] 81 tests. / [  SKIPPED ] 4 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 89.6 |
| test_batch_analyze_B1 | 0 | PASS check_repeated_measure_number / PASS check_single_measure_number / PASS check_key_candidates_missing_tick / batch_analyze B1 checks passed (5) | 66.8 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 30.9 |
| test_batch_analyze_B3 | 0 | PASS H-S-7 quality map / PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 3 checks run passed | 42.9 |
| test_batch_analyze_B5 | 0 | PASS check_modulation_override_decision / PASS check_dump_manifest / PASS check_joint_key_menu / batch_analyze B5 checks passed (6) | 127.7 |
| test_batch_analyze_default_arm | 0 | batch_analyze default-arm checks passed (38) | 62.0 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 45.5 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 79.2 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 36.9 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 307.1 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 153.9 |
| unittest_tools_tests | 0 | .....................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 542 tests in 43.154s / OK | 48.9 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.004s / OK | 0.5 |

Totals over the shards:
- composing: ran 1253 (unique names 1253), passed 1253, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 14 (unique names 14), passed 13, skipped 1, failed 0, disabled per process summed 8
- notation: ran 85 (unique names 85), passed 81, skipped 4, failed 0, disabled per process summed 3
