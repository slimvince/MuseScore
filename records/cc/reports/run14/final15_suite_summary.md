K=14 shards; pool 18 at once; exe-dir C:/s/MS/ninja_build_rel; batch_analyze C:/s/MS/ninja_build_rel/batch_analyze.exe; total wall 269.0 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 121 tests from 48 test suites ran. (65556 ms total) / [  PASSED  ] 121 tests. | 67.8 |
| composing_shard1 | 0 | [==========] 121 tests from 47 test suites ran. (54021 ms total) / [  PASSED  ] 121 tests. / YOU HAVE 1 DISABLED TEST | 54.8 |
| composing_shard2 | 0 | [==========] 121 tests from 44 test suites ran. (43787 ms total) / [  PASSED  ] 121 tests. / YOU HAVE 1 DISABLED TEST | 44.5 |
| composing_shard3 | 0 | [==========] 120 tests from 47 test suites ran. (63271 ms total) / [  PASSED  ] 120 tests. | 64.0 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (34135 ms total) / [  PASSED  ] 1 test. | 36.7 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (26948 ms total) / [  PASSED  ] 1 test. | 29.6 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (25344 ms total) / [  PASSED  ] 1 test. / YOU HAVE 3 DISABLED TESTS | 27.9 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (14580 ms total) / [  PASSED  ] 1 test. | 17.2 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (90702 ms total) / [  PASSED  ] 1 test. | 93.4 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (75554 ms total) / [  PASSED  ] 1 test. | 78.1 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (108016 ms total) / [  PASSED  ] 1 test. | 110.9 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (100668 ms total) / [  PASSED  ] 1 test. | 103.1 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (38006 ms total) / [  PASSED  ] 1 test. | 40.9 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (45189 ms total) / [  PASSED  ] 1 test. | 47.7 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (10398 ms total) / [  PASSED  ] 1 test. | 12.8 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (13620 ms total) / [  PASSED  ] 1 test. | 16.9 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (22649 ms total) / [  PASSED  ] 1 test. | 25.2 |
| pipeline_snapshot_shard13 | 0 | [==========] 0 tests from 0 test suites ran. (0 ms total) / [  PASSED  ] 0 tests. | 2.5 |
| notation_tests | 0 | [==========] 83 tests from 14 test suites ran. (218451 ms total) / [  PASSED  ] 74 tests. / [  SKIPPED ] 9 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 221.0 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 72.9 |
| test_batch_analyze_B3 | 0 | PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 2 checks run passed | 55.5 |
| test_batch_analyze_default_arm | 0 | batch_analyze default-arm checks passed (2) | 52.9 |
| test_batch_analyze_input_and_notes | 0 | PASS check_harpsichord_is_analyzed / PASS check_bwv227_bar_9_has_its_e / PASS check_chord_kinds_are_named_alike / batch_analyze input and notes checks passed (3; known failures: 1) | 60.5 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 46.2 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 85.2 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 40.1 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 269.0 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 134.3 |
| unittest_tools_tests | 0 | ................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 476 tests in 38.074s / OK | 42.1 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.025s / OK | 0.6 |

Totals over the shards:
- composing: ran 483 (unique names 483), passed 483, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 13 (unique names 13), passed 13, skipped 0, failed 0, disabled per process summed 3
- notation: ran 83 (unique names 83), passed 74, skipped 9, failed 0, disabled per process summed 3
