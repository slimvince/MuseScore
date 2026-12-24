K=8 shards; pool 3 at once; exe-dir C:/s/MS/ninja_build_rel; batch_analyze C:/s/MS/ninja_build_rel/batch_analyze.exe; total wall 328.4 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 299 tests from 92 test suites ran. (50389 ms total) / [  PASSED  ] 299 tests. / YOU HAVE 2 DISABLED TESTS | 51.2 |
| composing_shard1 | 0 | [==========] 299 tests from 91 test suites ran. (40450 ms total) / [  PASSED  ] 299 tests. | 41.3 |
| composing_shard2 | 0 | [==========] 298 tests from 87 test suites ran. (17315 ms total) / [  PASSED  ] 298 tests. | 18.1 |
| composing_shard3 | 0 | [==========] 298 tests from 89 test suites ran. (54117 ms total) / [  PASSED  ] 298 tests. | 55.0 |
| pipeline_snapshot_shard0 | 0 | [==========] 2 tests from 2 test suites ran. (98898 ms total) / [  PASSED  ] 2 tests. / YOU HAVE 1 DISABLED TEST | 99.4 |
| pipeline_snapshot_shard1 | 0 | [==========] 2 tests from 2 test suites ran. (43312 ms total) / [  PASSED  ] 2 tests. | 43.8 |
| pipeline_snapshot_shard2 | 0 | [==========] 2 tests from 2 test suites ran. (32231 ms total) / [  PASSED  ] 1 test. / [  SKIPPED ] 1 test, listed below: / YOU HAVE 6 DISABLED TESTS | 32.7 |
| pipeline_snapshot_shard3 | 0 | [==========] 2 tests from 1 test suite ran. (23450 ms total) / [  PASSED  ] 2 tests. / YOU HAVE 1 DISABLED TEST | 24.0 |
| pipeline_snapshot_shard4 | 0 | [==========] 2 tests from 1 test suite ran. (19384 ms total) / [  PASSED  ] 2 tests. | 19.9 |
| pipeline_snapshot_shard5 | 0 | [==========] 2 tests from 1 test suite ran. (83771 ms total) / [  PASSED  ] 2 tests. | 84.3 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (55866 ms total) / [  PASSED  ] 1 test. | 56.4 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (85917 ms total) / [  PASSED  ] 1 test. | 86.4 |
| notation_tests | 0 | [==========] 77 tests from 11 test suites ran. (57062 ms total) / [  PASSED  ] 73 tests. / [  SKIPPED ] 4 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 57.6 |
| test_batch_analyze_B1 | 0 | PASS check_repeated_measure_number / PASS check_single_measure_number / PASS check_key_candidates_missing_tick / batch_analyze B1 checks passed (5) | 11.9 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 7.8 |
| test_batch_analyze_B3 | 0 | PASS H-S-7 quality map / PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 3 checks run passed | 8.1 |
| test_batch_analyze_B5 | 0 | PASS check_modulation_override_decision / PASS check_dump_manifest / PASS check_joint_key_menu / batch_analyze B5 checks passed (6) | 58.3 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 11.4 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 35.7 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 12.7 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 73.1 |
| unittest_tools_tests | 0 | ......................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 513 tests in 16.188s / OK | 19.6 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.004s / OK | 0.2 |

Totals over the shards:
- composing: ran 1194 (unique names 1194), passed 1194, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 14 (unique names 14), passed 13, skipped 1, failed 0, disabled per process summed 8
- notation: ran 77 (unique names 77), passed 73, skipped 4, failed 0, disabled per process summed 3
