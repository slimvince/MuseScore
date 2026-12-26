K=14 shards; pool 10 at once; exe-dir C:/s/MS/ninja_build_rel; batch_analyze C:/s/MS/ninja_build_rel/batch_analyze.exe; total wall 329.4 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 314 tests from 96 test suites ran. (65267 ms total) / [  PASSED  ] 314 tests. / YOU HAVE 1 DISABLED TEST | 68.2 |
| composing_shard1 | 0 | [==========] 314 tests from 96 test suites ran. (49461 ms total) / [  PASSED  ] 314 tests. | 50.3 |
| composing_shard2 | 0 | [==========] 313 tests from 100 test suites ran. (104158 ms total) / [  PASSED  ] 313 tests. / YOU HAVE 1 DISABLED TEST | 105.0 |
| composing_shard3 | 0 | [==========] 313 tests from 96 test suites ran. (18763 ms total) / [  PASSED  ] 313 tests. | 19.5 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (32082 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 34.9 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (24758 ms total) / [  PASSED  ] 1 test. | 30.6 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (0 ms total) / [  PASSED  ] 0 tests. / [  SKIPPED ] 1 test, listed below: / YOU HAVE 6 DISABLED TESTS | 2.5 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (22143 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 24.7 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (12324 ms total) / [  PASSED  ] 1 test. | 15.2 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (103040 ms total) / [  PASSED  ] 1 test. | 105.7 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (82573 ms total) / [  PASSED  ] 1 test. | 85.1 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (133188 ms total) / [  PASSED  ] 1 test. | 136.2 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (118641 ms total) / [  PASSED  ] 1 test. | 121.6 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (37389 ms total) / [  PASSED  ] 1 test. | 38.3 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (50104 ms total) / [  PASSED  ] 1 test. | 50.9 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (11525 ms total) / [  PASSED  ] 1 test. | 12.3 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (15291 ms total) / [  PASSED  ] 1 test. | 16.1 |
| pipeline_snapshot_shard13 | 0 | [==========] 1 test from 1 test suite ran. (24021 ms total) / [  PASSED  ] 1 test. | 24.9 |
| notation_tests | 0 | [==========] 85 tests from 13 test suites ran. (87309 ms total) / [  PASSED  ] 81 tests. / [  SKIPPED ] 4 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 90.3 |
| test_batch_analyze_B1 | 0 | PASS check_repeated_measure_number / PASS check_single_measure_number / PASS check_key_candidates_missing_tick / batch_analyze B1 checks passed (5) | 73.3 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 36.9 |
| test_batch_analyze_B3 | 0 | PASS H-S-7 quality map / PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 3 checks run passed | 45.1 |
| test_batch_analyze_B5 | 0 | PASS check_modulation_override_decision / PASS check_dump_manifest / PASS check_joint_key_menu / batch_analyze B5 checks passed (6) | 135.1 |
| test_batch_analyze_default_arm | 0 | batch_analyze default-arm checks passed (38) | 67.8 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 43.6 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 91.2 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 37.4 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 329.4 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 162.1 |
| unittest_tools_tests | 0 | .....................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 542 tests in 52.659s / OK | 58.8 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.006s / OK | 0.6 |

Totals over the shards:
- composing: ran 1254 (unique names 1254), passed 1254, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 14 (unique names 14), passed 13, skipped 1, failed 0, disabled per process summed 8
- notation: ran 85 (unique names 85), passed 81, skipped 4, failed 0, disabled per process summed 3
