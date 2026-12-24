K=8 shards; pool 8 at once; exe-dir C:/s/MS/ninja_build_rel; batch_analyze C:/s/MS/ninja_build_rel/batch_analyze.exe; total wall 144.2 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 301 tests from 93 test suites ran. (39917 ms total) / [  PASSED  ] 301 tests. / YOU HAVE 2 DISABLED TESTS | 42.0 |
| composing_shard1 | 0 | [==========] 301 tests from 92 test suites ran. (28456 ms total) / [  PASSED  ] 301 tests. | 30.6 |
| composing_shard2 | 0 | [==========] 300 tests from 88 test suites ran. (11914 ms total) / [  PASSED  ] 300 tests. | 14.0 |
| composing_shard3 | 0 | [==========] 300 tests from 90 test suites ran. (49663 ms total) / [  PASSED  ] 300 tests. | 55.2 |
| pipeline_snapshot_shard0 | 0 | [==========] 2 tests from 2 test suites ran. (98654 ms total) / [  PASSED  ] 2 tests. / YOU HAVE 1 DISABLED TEST | 100.7 |
| pipeline_snapshot_shard1 | 0 | [==========] 2 tests from 2 test suites ran. (43660 ms total) / [  PASSED  ] 2 tests. | 46.0 |
| pipeline_snapshot_shard2 | 0 | [==========] 2 tests from 2 test suites ran. (32534 ms total) / [  PASSED  ] 1 test. / [  SKIPPED ] 1 test, listed below: / YOU HAVE 6 DISABLED TESTS | 34.6 |
| pipeline_snapshot_shard3 | 0 | [==========] 2 tests from 1 test suite ran. (23084 ms total) / [  PASSED  ] 2 tests. / YOU HAVE 1 DISABLED TEST | 25.1 |
| pipeline_snapshot_shard4 | 0 | [==========] 2 tests from 1 test suite ran. (19201 ms total) / [  PASSED  ] 2 tests. | 19.8 |
| pipeline_snapshot_shard5 | 0 | [==========] 2 tests from 1 test suite ran. (81980 ms total) / [  PASSED  ] 2 tests. | 82.5 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (54788 ms total) / [  PASSED  ] 1 test. | 55.3 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (83997 ms total) / [  PASSED  ] 1 test. | 84.5 |
| notation_tests | 0 | [==========] 77 tests from 11 test suites ran. (57677 ms total) / [  PASSED  ] 73 tests. / [  SKIPPED ] 4 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 59.7 |
| test_batch_analyze_B1 | 0 | PASS check_repeated_measure_number / PASS check_single_measure_number / PASS check_key_candidates_missing_tick / batch_analyze B1 checks passed (5) | 12.9 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 7.0 |
| test_batch_analyze_B3 | 0 | PASS H-S-7 quality map / PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 3 checks run passed | 7.9 |
| test_batch_analyze_B5 | 0 | PASS check_modulation_override_decision / PASS check_dump_manifest / PASS check_joint_key_menu / batch_analyze B5 checks passed (6) | 51.9 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 10.7 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 32.8 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 9.9 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 68.4 |
| unittest_tools_tests | 0 | ......................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 513 tests in 15.312s / OK | 19.6 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.004s / OK | 0.2 |

Totals over the shards:
- composing: ran 1202 (unique names 1202), passed 1202, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 14 (unique names 14), passed 13, skipped 1, failed 0, disabled per process summed 8
- notation: ran 77 (unique names 77), passed 73, skipped 4, failed 0, disabled per process summed 3
