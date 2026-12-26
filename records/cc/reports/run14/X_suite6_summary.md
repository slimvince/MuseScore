K=14 shards; pool 6 at once; exe-dir C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe6; batch_analyze C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe6/batch_analyze.exe; total wall 352.3 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 129 tests from 51 test suites ran. (61530 ms total) / [  PASSED  ] 129 tests. | 63.8 |
| composing_shard1 | 0 | [==========] 129 tests from 50 test suites ran. (48665 ms total) / [  PASSED  ] 129 tests. / YOU HAVE 1 DISABLED TEST | 49.3 |
| composing_shard2 | 0 | [==========] 129 tests from 48 test suites ran. (35780 ms total) / [  PASSED  ] 129 tests. | 36.4 |
| composing_shard3 | 0 | [==========] 129 tests from 49 test suites ran. (62258 ms total) / [  PASSED  ] 129 tests. / YOU HAVE 1 DISABLED TEST | 63.0 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (29314 ms total) / [  PASSED  ] 1 test. | 31.9 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (22531 ms total) / [  PASSED  ] 1 test. | 25.0 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (20223 ms total) / [  PASSED  ] 1 test. / YOU HAVE 3 DISABLED TESTS | 22.7 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (12732 ms total) / [  PASSED  ] 1 test. | 15.3 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (88020 ms total) / [  PASSED  ] 1 test. | 90.6 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (73215 ms total) / [  PASSED  ] 1 test. | 73.9 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (113143 ms total) / [  PASSED  ] 1 test. | 114.0 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (101177 ms total) / [  PASSED  ] 1 test. | 101.8 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (34492 ms total) / [  PASSED  ] 1 test. | 35.2 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (43635 ms total) / [  PASSED  ] 1 test. | 44.5 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (9469 ms total) / [  PASSED  ] 1 test. | 10.2 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (12222 ms total) / [  PASSED  ] 1 test. | 12.9 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (19538 ms total) / [  PASSED  ] 1 test. | 20.2 |
| pipeline_snapshot_shard13 | 0 | [==========] 0 tests from 0 test suites ran. (0 ms total) / [  PASSED  ] 0 tests. | 0.7 |
| notation_tests | 0 | [==========] 83 tests from 14 test suites ran. (238151 ms total) / [  PASSED  ] 74 tests. / [  SKIPPED ] 9 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 240.6 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 39.9 |
| test_batch_analyze_B3 | 0 | PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 2 checks run passed | 23.2 |
| test_batch_analyze_default_arm | 0 | batch_analyze default-arm checks passed (2) | 36.2 |
| test_batch_analyze_input_and_notes | 0 | PASS check_harpsichord_is_analyzed / PASS check_bwv227_bar_9_has_its_e / PASS check_chord_kinds_are_named_alike / batch_analyze input and notes checks passed (3; known failures: 1) | 45.1 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 32.1 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 62.8 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 35.9 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 317.0 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 128.1 |
| unittest_tools_tests | 0 | ................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 476 tests in 20.253s / OK (skipped=3) | 22.9 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.004s / OK | 0.5 |

Totals over the shards:
- composing: ran 516 (unique names 516), passed 516, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 13 (unique names 13), passed 13, skipped 0, failed 0, disabled per process summed 3
- notation: ran 83 (unique names 83), passed 74, skipped 9, failed 0, disabled per process summed 3
