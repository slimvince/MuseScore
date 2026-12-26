K=14 shards; pool 20 at once; exe-dir C:/s/MS/ninja_build_rel; batch_analyze C:/s/MS/ninja_build_rel/batch_analyze.exe; total wall 248.4 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 310 tests from 98 test suites ran. (66590 ms total) / [  PASSED  ] 310 tests. / YOU HAVE 2 DISABLED TESTS | 68.0 |
| composing_shard1 | 0 | [==========] 310 tests from 97 test suites ran. (52252 ms total) / [  PASSED  ] 310 tests. | 53.6 |
| composing_shard2 | 0 | [==========] 310 tests from 94 test suites ran. (50302 ms total) / [  PASSED  ] 310 tests. | 51.2 |
| composing_shard3 | 0 | [==========] 310 tests from 95 test suites ran. (43157 ms total) / [  PASSED  ] 310 tests. | 44.0 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (34259 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 35.7 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (26923 ms total) / [  PASSED  ] 1 test. | 28.3 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (0 ms total) / [  PASSED  ] 0 tests. / [  SKIPPED ] 1 test, listed below: / YOU HAVE 6 DISABLED TESTS | 1.2 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (25784 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 26.9 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (15788 ms total) / [  PASSED  ] 1 test. | 17.1 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (90801 ms total) / [  PASSED  ] 1 test. | 92.2 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (77106 ms total) / [  PASSED  ] 1 test. | 78.5 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (107526 ms total) / [  PASSED  ] 1 test. | 109.0 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (99384 ms total) / [  PASSED  ] 1 test. | 100.8 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (39108 ms total) / [  PASSED  ] 1 test. | 40.5 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (47579 ms total) / [  PASSED  ] 1 test. | 48.9 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (10792 ms total) / [  PASSED  ] 1 test. | 12.1 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (14154 ms total) / [  PASSED  ] 1 test. | 15.3 |
| pipeline_snapshot_shard13 | 0 | [==========] 1 test from 1 test suite ran. (23806 ms total) / [  PASSED  ] 1 test. | 25.2 |
| notation_tests | 0 | [==========] 77 tests from 11 test suites ran. (72859 ms total) / [  PASSED  ] 73 tests. / [  SKIPPED ] 4 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 74.2 |
| test_batch_analyze_B1 | 0 | PASS check_repeated_measure_number / PASS check_single_measure_number / PASS check_key_candidates_missing_tick / batch_analyze B1 checks passed (5) | 60.9 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 48.5 |
| test_batch_analyze_B3 | 0 | PASS H-S-7 quality map / PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 3 checks run passed | 48.8 |
| test_batch_analyze_B5 | 0 | PASS check_modulation_override_decision / PASS check_dump_manifest / PASS check_joint_key_menu / batch_analyze B5 checks passed (6) | 119.7 |
| test_batch_analyze_default_arm | 0 | batch_analyze default-arm checks passed (38) | 57.0 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 42.3 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 74.5 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 34.6 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 248.4 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 121.3 |
| unittest_tools_tests | 0 | ...................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 531 tests in 25.023s / OK | 37.3 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.025s / OK | 0.5 |

Totals over the shards:
- composing: ran 1240 (unique names 1240), passed 1240, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 14 (unique names 14), passed 13, skipped 1, failed 0, disabled per process summed 8
- notation: ran 77 (unique names 77), passed 73, skipped 4, failed 0, disabled per process summed 3
