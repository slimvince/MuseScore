K=8 shards; pool 8 at once; exe-dir C:/s/MS/ninja_build_rel; batch_analyze C:/s/MS/ninja_build_rel/batch_analyze.exe; total wall 367.4 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 308 tests from 97 test suites ran. (56519 ms total) / [  PASSED  ] 308 tests. / YOU HAVE 2 DISABLED TESTS | 57.3 |
| composing_shard1 | 0 | [==========] 308 tests from 96 test suites ran. (33667 ms total) / [  PASSED  ] 308 tests. | 34.4 |
| composing_shard2 | 0 | [==========] 307 tests from 93 test suites ran. (37670 ms total) / [  PASSED  ] 307 tests. | 38.4 |
| composing_shard3 | 0 | [==========] 307 tests from 94 test suites ran. (40124 ms total) / [  PASSED  ] 307 tests. | 40.8 |
| pipeline_snapshot_shard0 | 0 | [==========] 2 tests from 2 test suites ran. (138324 ms total) / [  PASSED  ] 2 tests. / YOU HAVE 1 DISABLED TEST | 139.1 |
| pipeline_snapshot_shard1 | 0 | [==========] 2 tests from 2 test suites ran. (49894 ms total) / [  PASSED  ] 2 tests. | 50.7 |
| pipeline_snapshot_shard2 | 0 | [==========] 2 tests from 2 test suites ran. (33326 ms total) / [  PASSED  ] 1 test. / [  SKIPPED ] 1 test, listed below: / YOU HAVE 6 DISABLED TESTS | 34.1 |
| pipeline_snapshot_shard3 | 0 | [==========] 2 tests from 1 test suite ran. (23864 ms total) / [  PASSED  ] 2 tests. / YOU HAVE 1 DISABLED TEST | 24.6 |
| pipeline_snapshot_shard4 | 0 | [==========] 2 tests from 1 test suite ran. (25937 ms total) / [  PASSED  ] 2 tests. | 26.5 |
| pipeline_snapshot_shard5 | 0 | [==========] 2 tests from 1 test suite ran. (129709 ms total) / [  PASSED  ] 2 tests. | 130.5 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (86394 ms total) / [  PASSED  ] 1 test. | 87.2 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (137848 ms total) / [  PASSED  ] 1 test. | 138.6 |
| notation_tests | 0 | [==========] 77 tests from 11 test suites ran. (78660 ms total) / [  PASSED  ] 73 tests. / [  SKIPPED ] 4 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 79.5 |
| test_batch_analyze_B1 | 0 | PASS check_repeated_measure_number / PASS check_single_measure_number / PASS check_key_candidates_missing_tick / batch_analyze B1 checks passed (5) | 27.2 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 16.6 |
| test_batch_analyze_B3 | 0 | PASS H-S-7 quality map / PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 3 checks run passed | 16.8 |
| test_batch_analyze_B5 | 0 | PASS check_modulation_override_decision / PASS check_dump_manifest / PASS check_joint_key_menu / batch_analyze B5 checks passed (6) | 104.7 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 17.9 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 56.0 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 22.1 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 253.2 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 130.0 |
| unittest_tools_tests | 0 | ...................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 526 tests in 29.172s / OK | 40.1 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.014s / OK | 0.3 |

Totals over the shards:
- composing: ran 1230 (unique names 1230), passed 1230, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 14 (unique names 14), passed 13, skipped 1, failed 0, disabled per process summed 8
- notation: ran 77 (unique names 77), passed 73, skipped 4, failed 0, disabled per process summed 3
