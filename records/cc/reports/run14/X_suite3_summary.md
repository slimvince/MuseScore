K=14 shards; pool 6 at once; exe-dir C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe3; batch_analyze C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe3/batch_analyze.exe; total wall 898.2 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 321 tests from 101 test suites ran. (87532 ms total) / [  PASSED  ] 321 tests. / YOU HAVE 1 DISABLED TEST | 91.8 |
| composing_shard1 | 0 | [==========] 320 tests from 99 test suites ran. (67823 ms total) / [  PASSED  ] 320 tests. / YOU HAVE 1 DISABLED TEST | 71.2 |
| composing_shard2 | 0 | [==========] 320 tests from 95 test suites ran. (56684 ms total) / [  PASSED  ] 320 tests. | 58.9 |
| composing_shard3 | 0 | [==========] 320 tests from 99 test suites ran. (77390 ms total) / [  PASSED  ] 320 tests. | 78.5 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (29710 ms total) / [  PASSED  ] 1 test. | 32.5 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (22413 ms total) / [  PASSED  ] 1 test. | 25.2 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (20480 ms total) / [  PASSED  ] 1 test. / YOU HAVE 3 DISABLED TESTS | 23.3 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (12388 ms total) / [  PASSED  ] 1 test. | 15.2 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (92838 ms total) / [  PASSED  ] 1 test. | 95.7 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (76686 ms total) / [  PASSED  ] 1 test. | 77.6 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (139169 ms total) / [  PASSED  ] 1 test. | 140.4 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (124181 ms total) / [  PASSED  ] 1 test. | 125.4 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (37545 ms total) / [  PASSED  ] 1 test. | 38.8 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (44862 ms total) / [  PASSED  ] 1 test. | 45.9 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (9356 ms total) / [  PASSED  ] 1 test. | 10.3 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (13352 ms total) / [  PASSED  ] 1 test. | 14.3 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (25189 ms total) / [  PASSED  ] 1 test. | 26.2 |
| pipeline_snapshot_shard13 | 0 | [==========] 0 tests from 0 test suites ran. (0 ms total) / [  PASSED  ] 0 tests. | 1.0 |
| notation_tests | 0 | [==========] 84 tests from 14 test suites ran. (324305 ms total) / [  PASSED  ] 75 tests. / [  SKIPPED ] 9 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 327.0 |
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 213.1 |
| test_batch_analyze_B3 | 0 | PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 2 checks run passed | 129.5 |
| test_batch_analyze_default_arm | 0 | batch_analyze default-arm checks passed (2) | 92.1 |
| test_batch_analyze_input_and_notes | 0 | PASS check_harpsichord_is_analyzed / PASS check_bwv227_bar_9_has_its_e / PASS check_chord_kinds_are_named_alike / batch_analyze input and notes checks passed (3; known failures: 1) | 121.9 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 86.3 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 209.1 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 81.2 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 898.2 |
| test_batch_analyze_span_study | 0 | batch_analyze --span-study checks passed | 433.7 |
| unittest_tools_tests | 0 | ................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 476 tests in 33.924s / OK (skipped=3) | 37.5 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.004s / OK | 0.7 |

Totals over the shards:
- composing: ran 1281 (unique names 1281), passed 1281, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 13 (unique names 13), passed 13, skipped 0, failed 0, disabled per process summed 3
- notation: ran 84 (unique names 84), passed 75, skipped 9, failed 0, disabled per process summed 3
