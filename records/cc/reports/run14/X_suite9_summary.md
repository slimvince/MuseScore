K=14 shards; pool 6 at once; exe-dir C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe9; batch_analyze C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe9/batch_analyze.exe; total wall 524.5 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 121 tests from 48 test suites ran. (86143 ms total) / [  PASSED  ] 121 tests. | 88.9 |
| composing_shard1 | 0 | [==========] 121 tests from 47 test suites ran. (70712 ms total) / [  PASSED  ] 121 tests. / YOU HAVE 1 DISABLED TEST | 71.9 |
| composing_shard2 | 0 | [==========] 121 tests from 44 test suites ran. (61333 ms total) / [  PASSED  ] 121 tests. / YOU HAVE 1 DISABLED TEST | 62.3 |
| composing_shard3 | 0 | [==========] 120 tests from 47 test suites ran. (75133 ms total) / [  PASSED  ] 120 tests. | 76.0 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (26660 ms total) / [  PASSED  ] 1 test. | 29.0 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (20823 ms total) / [  PASSED  ] 1 test. | 23.1 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (19471 ms total) / [  PASSED  ] 1 test. / YOU HAVE 3 DISABLED TESTS | 21.7 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (12613 ms total) / [  PASSED  ] 1 test. | 14.8 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (88607 ms total) / [  PASSED  ] 1 test. | 90.9 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (68600 ms total) / [  PASSED  ] 1 test. | 69.2 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (119558 ms total) / [  PASSED  ] 1 test. | 120.1 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (106896 ms total) / [  PASSED  ] 1 test. | 107.5 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (27358 ms total) / [  PASSED  ] 1 test. | 28.0 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (57017 ms total) / [  PASSED  ] 1 test. | 58.6 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (13590 ms total) / [  PASSED  ] 1 test. | 16.0 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (17120 ms total) / [  PASSED  ] 1 test. | 18.3 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (21756 ms total) / [  PASSED  ] 1 test. | 22.8 |
| pipeline_snapshot_shard13 | 0 | [==========] 0 tests from 0 test suites ran. (0 ms total) / [  PASSED  ] 0 tests. | 1.0 |
| notation_tests | 0 | [==========] 83 tests from 14 test suites ran. (293019 ms total) / [  PASSED  ] 74 tests. / [  SKIPPED ] 9 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 296.0 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 135.1 |
| test_batch_analyze_B3 | 0 | PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 2 checks run passed | 101.1 |
| test_batch_analyze_default_arm | 0 | batch_analyze default-arm checks passed (2) | 79.9 |
| test_batch_analyze_input_and_notes | 0 | PASS check_harpsichord_is_analyzed / PASS check_bwv227_bar_9_has_its_e / PASS check_chord_kinds_are_named_alike / batch_analyze input and notes checks passed (3; known failures: 1) | 110.5 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 76.2 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 145.1 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 64.9 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 524.5 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 208.9 |
| unittest_tools_tests | 0 | ................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 476 tests in 34.082s / OK (skipped=3) | 38.4 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.005s / OK | 0.7 |

Totals over the shards:
- composing: ran 483 (unique names 483), passed 483, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 13 (unique names 13), passed 13, skipped 0, failed 0, disabled per process summed 3
- notation: ran 83 (unique names 83), passed 74, skipped 9, failed 0, disabled per process summed 3
