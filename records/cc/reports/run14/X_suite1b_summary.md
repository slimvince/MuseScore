K=14 shards; pool 5 at once; exe-dir C:/b14/X; batch_analyze C:/b14/X/batch_analyze.exe; total wall 788.3 s

| run | exit | lines | wall s |
|---|---|---|---|
| test_batch_analyze_B2_2 | 0 | batch_analyze B2-2 checks passed | 233.6 |
| test_batch_analyze_default_arm | 0 | batch_analyze default-arm checks passed (2) | 107.2 |
| test_batch_analyze_input_and_notes | 0 | PASS check_harpsichord_is_analyzed / PASS check_bwv227_bar_9_has_its_e / PASS check_chord_kinds_are_named_alike / batch_analyze input and notes checks passed (3; known failures: 1) | 148.6 |
| test_batch_analyze_joint_empty_analysis | 0 | batch_analyze --joint-inference empty-analysis checks passed | 105.7 |
| test_batch_analyze_reference_writers | 0 | PASS --joint-spelling-parity with --update-reference outside a repository (exit 0): joint_spelling_parity_cpp.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-adapter-facts with --update-reference outside a repository (exit 0): adapter_facts.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / PASS --joint-decode-from-adapter with --update-reference outside a repository (exit 0): joint_endtoend_parity.json rewritten, head_at_run and tree_clean_at_run null [head_at_run=None, tree_clean_at_run=None] / batch_analyze reference writers: PASS | 220.5 |
| test_batch_analyze_span_product | 0 | batch_analyze --span-study product checks passed | 788.2 |
| test_batch_analyze_span_study | 1 | Traceback (most recent call last): / FileNotFoundError: [Errno 2] No such file or directory: 'C:\\w14\\X\\tools\\corpus\\baroque\\bwv227.7.ours.json' | 54.2 |
| unittest_tools_tests | 0 | ................................................................................................[compare_rn] score_piece: DROPPED K000-2.ours.json — ours load failed (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / [compare_rn] grid_score_piece_tsv: DROPPED K000-2.ours.json (JSONDecodeError: Expecting value: line 1 column 14 (char 13)) / Ran 476 tests in 61.482s / OK (skipped=3) | 66.2 |
| unittest_dcml_parser | 0 | Ran 4 tests in 0.012s / OK | 0.9 |

Totals over the shards:
