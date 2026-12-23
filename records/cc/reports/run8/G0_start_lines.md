# The start lines (first check 8), at the start commit 1778418a7d

Build: `ninja composing_tests notation_tests pipeline_snapshot_tests batch_analyze` in `ninja_build_rel` → `ninja: no work to do.` (BUILD_EXIT 0).
Run with at most K = 8 processes at once (scratchpad `scripts/run_suite.py`); total wall 214.7 s. Every command exit 0.
Each wall time below was measured under that load (up to 8 processes at once), not alone.

| run | pass line | wall s |
|---|---|---|
| composing_tests | `[==========] 1192 tests from 103 test suites ran.` `[  PASSED  ] 1192 tests.` (2 disabled) | 214.6 |
| notation_tests | `77 tests from 11 test suites ran.` `[  PASSED  ] 73 tests.` `[  SKIPPED ] 4 tests` (the four by-design skips; 3 disabled) | 78.9 |
| pipeline_snapshot_tests shard 0/8 | 2 ran, 2 passed | 147.2 |
| pipeline_snapshot_tests shard 1/8 | 2 ran, 2 passed (chopin_bi105_op30_1 38,984 ms) | 65.9 |
| pipeline_snapshot_tests shard 2/8 | 2 ran, 1 passed, 1 skipped (`PipelineDivergenceCObservation.GenerateReport`) | 48.6 |
| pipeline_snapshot_tests shard 3/8 | 2 ran, 2 passed | 36.0 |
| pipeline_snapshot_tests shard 4/8 | 2 ran, 2 passed | 30.4 |
| pipeline_snapshot_tests shard 5/8 | 2 ran, 2 passed | 122.9 |
| pipeline_snapshot_tests shard 6/8 | 1 ran, 1 passed (bach_bwv806_gigue 81,455 ms) | 82.2 |
| pipeline_snapshot_tests shard 7/8 | 1 ran, 1 passed (mozart_k279_1 123,631 ms) | 124.4 |
| pipeline_snapshot_tests, all shards | 14 ran, 13 passed, 1 skipped | — |
| test_batch_analyze_regressions.py | `batch_analyze regressions passed` | 11.8 |
| test_batch_analyze_reference_writers.py | 16 `PASS` lines, `batch_analyze reference writers: PASS` | 45.1 |
| test_batch_analyze_B1.py | `batch_analyze B1 checks passed (5)` | 14.9 |
| test_batch_analyze_B3.py | `all 3 checks run passed` | 8.6 |
| test_batch_analyze_B5.py | `batch_analyze B5 checks passed (6)` | 76.1 |
| test_batch_analyze_joint_empty_analysis.py | `batch_analyze --joint-inference empty-analysis checks passed` | 14.1 |
| unittest discover tools/tests | `Ran 503 tests`, `OK` | 30.3 |
| unittest discover tools test_dcml_parser.py | `Ran 4 tests`, `OK` | 0.2 |

Per-test times of the snapshot suite are in each shard's file (`suite_start/pipeline_snapshot_shard<i>.txt`, `--gtest_print_time=1`).
