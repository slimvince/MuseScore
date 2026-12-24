K=8 shards; pool 4 at once; exe-dir C:/s/MS/ninja_build_rel; batch_analyze C:/s/MS/ninja_build_rel/batch_analyze.exe; total wall 366.5 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 299 tests from 92 test suites ran. (56123 ms total) / [  PASSED  ] 299 tests. / YOU HAVE 2 DISABLED TESTS | 58.6 |
| composing_shard1 | 0 | [==========] 299 tests from 91 test suites ran. (41129 ms total) / [  PASSED  ] 299 tests. | 46.9 |
| composing_shard2 | 0 | [==========] 298 tests from 87 test suites ran. (16444 ms total) / [  PASSED  ] 298 tests. | 22.3 |
| composing_shard3 | 0 | [==========] 298 tests from 89 test suites ran. (68866 ms total) / [  PASSED  ] 298 tests. | 71.2 |
| pipeline_snapshot_shard0 | 0 | [==========] 2 tests from 2 test suites ran. (150570 ms total) / [  PASSED  ] 2 tests. / YOU HAVE 1 DISABLED TEST | 152.7 |
| pipeline_snapshot_shard1 | 0 | [==========] 2 tests from 2 test suites ran. (65746 ms total) / [  PASSED  ] 2 tests. | 66.5 |
| pipeline_snapshot_shard2 | 0 | [==========] 2 tests from 2 test suites ran. (48274 ms total) / [  PASSED  ] 1 test. / [  SKIPPED ] 1 test, listed below: / YOU HAVE 6 DISABLED TESTS | 49.0 |
| pipeline_snapshot_shard3 | 0 | [==========] 2 tests from 1 test suite ran. (35027 ms total) / [  PASSED  ] 2 tests. / YOU HAVE 1 DISABLED TEST | 35.6 |
| pipeline_snapshot_shard4 | 0 | [==========] 2 tests from 1 test suite ran. (29359 ms total) / [  PASSED  ] 2 tests. | 30.0 |
| pipeline_snapshot_shard5 | 0 | [==========] 2 tests from 1 test suite ran. (125326 ms total) / [  PASSED  ] 2 tests. | 125.9 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (81970 ms total) / [  PASSED  ] 1 test. | 82.7 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (128530 ms total) / [  PASSED  ] 1 test. | 129.2 |
| notation_tests | 0 | [==========] 77 tests from 11 test suites ran. (75653 ms total) / [  PASSED  ] 73 tests. / [  SKIPPED ] 4 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 77.9 |
| test_batch_analyze_B1 | 0 | PASS check_repeated_measure_number / PASS check_single_measure_number / PASS check_key_candidates_missing_tick / batch_analyze B1 checks passed (5) | 15.2 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 8.7 |
| test_batch_analyze_B3 | 0 | PASS H-S-7 quality map / PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 3 checks run passed | 9.2 |
| test_batch_analyze_B5 | 0 | PASS check_modulation_override_decision / PASS check_dump_manifest / PASS check_joint_key_menu / batch_analyze B5 checks passed (6) | 68.9 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 14.0 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 46.4 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 13.0 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 100.5 |
| unittest_tools_tests | 0 | ......................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 513 tests in 18.824s / OK | 22.9 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.005s / OK | 0.2 |

Totals over the shards:
- composing: ran 1194 (unique names 1194), passed 1194, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 14 (unique names 14), passed 13, skipped 1, failed 0, disabled per process summed 8
- notation: ran 77 (unique names 77), passed 73, skipped 4, failed 0, disabled per process summed 3
