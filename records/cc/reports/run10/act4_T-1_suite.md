K=8 shards; pool 2 at once; exe-dir C:/s/MS/ninja_build_rel; batch_analyze C:/s/MS/ninja_build_rel/batch_analyze.exe; total wall 640.2 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 298 tests from 90 test suites ran. (20589 ms total) / [  PASSED  ] 298 tests. / YOU HAVE 1 DISABLED TEST | 21.5 |
| composing_shard1 | 0 | [==========] 297 tests from 88 test suites ran. (46808 ms total) / [  PASSED  ] 297 tests. | 47.7 |
| composing_shard2 | 0 | [==========] 297 tests from 87 test suites ran. (16540 ms total) / [  PASSED  ] 297 tests. | 17.2 |
| composing_shard3 | 0 | [==========] 297 tests from 90 test suites ran. (90308 ms total) / [  PASSED  ] 297 tests. / YOU HAVE 1 DISABLED TEST | 91.0 |
| pipeline_snapshot_shard0 | 0 | [==========] 2 tests from 2 test suites ran. (148138 ms total) / [  PASSED  ] 2 tests. / YOU HAVE 1 DISABLED TEST | 148.9 |
| pipeline_snapshot_shard1 | 0 | [==========] 2 tests from 2 test suites ran. (64299 ms total) / [  PASSED  ] 2 tests. | 65.0 |
| pipeline_snapshot_shard2 | 0 | [==========] 2 tests from 2 test suites ran. (48421 ms total) / [  PASSED  ] 1 test. / [  SKIPPED ] 1 test, listed below: / YOU HAVE 6 DISABLED TESTS | 49.2 |
| pipeline_snapshot_shard3 | 0 | [==========] 2 tests from 1 test suite ran. (34618 ms total) / [  PASSED  ] 2 tests. / YOU HAVE 1 DISABLED TEST | 35.4 |
| pipeline_snapshot_shard4 | 0 | [==========] 2 tests from 1 test suite ran. (28973 ms total) / [  PASSED  ] 2 tests. | 29.7 |
| pipeline_snapshot_shard5 | 0 | [==========] 2 tests from 1 test suite ran. (122100 ms total) / [  PASSED  ] 2 tests. | 122.9 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (81343 ms total) / [  PASSED  ] 1 test. | 82.1 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (125439 ms total) / [  PASSED  ] 1 test. | 126.2 |
| notation_tests | 0 | [==========] 77 tests from 11 test suites ran. (76742 ms total) / [  PASSED  ] 73 tests. / [  SKIPPED ] 4 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 77.6 |
| test_batch_analyze_B1 | 0 | PASS check_repeated_measure_number / PASS check_single_measure_number / PASS check_key_candidates_missing_tick / batch_analyze B1 checks passed (5) | 15.4 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 9.0 |
| test_batch_analyze_B3 | 0 | PASS H-S-7 quality map / PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 3 checks run passed | 10.3 |
| test_batch_analyze_B5 | 0 | PASS check_modulation_override_decision / PASS check_dump_manifest / PASS check_joint_key_menu / batch_analyze B5 checks passed (6) | 71.6 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 14.4 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 46.2 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 12.8 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 98.6 |
| unittest_tools_tests | 0 | ......................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 513 tests in 20.625s / OK | 30.6 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.016s / OK | 0.3 |

Totals over the shards:
- composing: ran 1189 (unique names 1189), passed 1189, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 14 (unique names 14), passed 13, skipped 1, failed 0, disabled per process summed 8
- notation: ran 77 (unique names 77), passed 73, skipped 4, failed 0, disabled per process summed 3
