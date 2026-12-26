K=14 shards; pool 6 at once; exe-dir C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe7; batch_analyze C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe7/batch_analyze.exe; total wall 347.0 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 125 tests from 48 test suites ran. (58231 ms total) / [  PASSED  ] 125 tests. | 58.9 |
| composing_shard1 | 0 | [==========] 124 tests from 48 test suites ran. (41414 ms total) / [  PASSED  ] 124 tests. / YOU HAVE 1 DISABLED TEST | 42.1 |
| composing_shard2 | 0 | [==========] 124 tests from 46 test suites ran. (39531 ms total) / [  PASSED  ] 124 tests. / YOU HAVE 1 DISABLED TEST | 40.2 |
| composing_shard3 | 0 | [==========] 124 tests from 48 test suites ran. (62086 ms total) / [  PASSED  ] 124 tests. | 62.7 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (29109 ms total) / [  PASSED  ] 1 test. | 31.4 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (22070 ms total) / [  PASSED  ] 1 test. | 24.4 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (20677 ms total) / [  PASSED  ] 1 test. / YOU HAVE 3 DISABLED TESTS | 23.3 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (11848 ms total) / [  PASSED  ] 1 test. | 14.1 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (85157 ms total) / [  PASSED  ] 1 test. | 87.5 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (67936 ms total) / [  PASSED  ] 1 test. | 68.7 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (105736 ms total) / [  PASSED  ] 1 test. | 106.4 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (95271 ms total) / [  PASSED  ] 1 test. | 95.9 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (31870 ms total) / [  PASSED  ] 1 test. | 32.6 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (39999 ms total) / [  PASSED  ] 1 test. | 40.7 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (8247 ms total) / [  PASSED  ] 1 test. | 9.0 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (11876 ms total) / [  PASSED  ] 1 test. | 12.5 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (18747 ms total) / [  PASSED  ] 1 test. | 19.5 |
| pipeline_snapshot_shard13 | 0 | [==========] 0 tests from 0 test suites ran. (0 ms total) / [  PASSED  ] 0 tests. | 0.6 |
| notation_tests | 0 | [==========] 83 tests from 14 test suites ran. (239875 ms total) / [  PASSED  ] 74 tests. / [  SKIPPED ] 9 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 242.3 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 27.8 |
| test_batch_analyze_B3 | 0 | PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 2 checks run passed | 22.6 |
| test_batch_analyze_default_arm | 0 | batch_analyze default-arm checks passed (2) | 37.3 |
| test_batch_analyze_input_and_notes | 0 | PASS check_harpsichord_is_analyzed / PASS check_bwv227_bar_9_has_its_e / PASS check_chord_kinds_are_named_alike / batch_analyze input and notes checks passed (3; known failures: 1) | 36.7 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 30.5 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 57.1 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 22.7 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 286.5 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 114.3 |
| unittest_tools_tests | 0 | ................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 476 tests in 16.692s / OK (skipped=3) | 18.6 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.004s / OK | 0.3 |

Totals over the shards:
- composing: ran 497 (unique names 497), passed 497, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 13 (unique names 13), passed 13, skipped 0, failed 0, disabled per process summed 3
- notation: ran 83 (unique names 83), passed 74, skipped 9, failed 0, disabled per process summed 3
