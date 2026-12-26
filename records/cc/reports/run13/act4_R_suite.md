K=14 shards; pool 10 at once; exe-dir C:/s/MS/ninja_build_rel; batch_analyze C:/s/MS/ninja_build_rel/batch_analyze.exe; total wall 295.2 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 316 tests from 96 test suites ran. (57192 ms total) / [  PASSED  ] 316 tests. / YOU HAVE 1 DISABLED TEST | 60.9 |
| composing_shard1 | 0 | [==========] 316 tests from 96 test suites ran. (56808 ms total) / [  PASSED  ] 316 tests. | 57.6 |
| composing_shard2 | 0 | [==========] 315 tests from 100 test suites ran. (93723 ms total) / [  PASSED  ] 315 tests. / YOU HAVE 1 DISABLED TEST | 94.6 |
| composing_shard3 | 0 | [==========] 315 tests from 96 test suites ran. (16205 ms total) / [  PASSED  ] 315 tests. | 17.0 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (28128 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 31.1 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (19782 ms total) / [  PASSED  ] 1 test. | 22.3 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (0 ms total) / [  PASSED  ] 0 tests. / [  SKIPPED ] 1 test, listed below: / YOU HAVE 6 DISABLED TESTS | 2.8 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (18411 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 21.1 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (11932 ms total) / [  PASSED  ] 1 test. | 14.5 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (97035 ms total) / [  PASSED  ] 1 test. | 99.6 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (78104 ms total) / [  PASSED  ] 1 test. | 84.0 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (121124 ms total) / [  PASSED  ] 1 test. | 123.7 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (108270 ms total) / [  PASSED  ] 1 test. | 110.5 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (34609 ms total) / [  PASSED  ] 1 test. | 35.3 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (46607 ms total) / [  PASSED  ] 1 test. | 47.4 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (10413 ms total) / [  PASSED  ] 1 test. | 11.2 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (13994 ms total) / [  PASSED  ] 1 test. | 14.8 |
| pipeline_snapshot_shard13 | 0 | [==========] 1 test from 1 test suite ran. (22364 ms total) / [  PASSED  ] 1 test. | 23.2 |
| notation_tests | 0 | [==========] 88 tests from 13 test suites ran. (97746 ms total) / [  PASSED  ] 84 tests. / [  SKIPPED ] 4 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 100.3 |
| test_batch_analyze_B1 | 0 | PASS check_repeated_measure_number / PASS check_single_measure_number / PASS check_key_candidates_missing_tick / batch_analyze B1 checks passed (5) | 57.6 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 24.2 |
| test_batch_analyze_B3 | 0 | PASS H-S-7 quality map / PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 3 checks run passed | 30.3 |
| test_batch_analyze_B5 | 0 | PASS check_modulation_override_decision / PASS check_dump_manifest / PASS check_joint_key_menu / batch_analyze B5 checks passed (6) | 119.4 |
| test_batch_analyze_default_arm | 0 | batch_analyze default-arm checks passed (38) | 60.7 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 44.0 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 76.9 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 37.9 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 295.2 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 150.3 |
| unittest_tools_tests | 0 | .....................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 542 tests in 51.025s / OK | 56.5 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.005s / OK | 0.5 |

Totals over the shards:
- composing: ran 1262 (unique names 1262), passed 1262, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 14 (unique names 14), passed 13, skipped 1, failed 0, disabled per process summed 8
- notation: ran 88 (unique names 88), passed 84, skipped 4, failed 0, disabled per process summed 3
