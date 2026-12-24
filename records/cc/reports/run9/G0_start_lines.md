# The start lines (first check 8), at the start commit 215d336a73

Build: `ninja composing_tests notation_tests pipeline_snapshot_tests batch_analyze` in `ninja_build_rel` (scratch `scripts/build4.bat`: `vcvars64.bat` then `ninja`) → `ninja: no work to do.` (BUILD_EXIT 0).
Run with at most K = 8 processes at once (scratchpad `scripts/run_suite.py`, `G0/suite_start/summary.md`); total wall 205.5 s. Every command exit 0.
Each wall time below was measured under that load (up to 8 processes at once), not alone.

| run | pass line | wall s |
|---|---|---|
| composing_tests | `[==========] 1192 tests from 103 test suites ran.` `[  PASSED  ] 1192 tests.` (2 disabled) | 205.5 |
| notation_tests | `77 tests from 11 test suites ran.` `[  PASSED  ] 73 tests.` `[  SKIPPED ] 4 tests` (3 disabled) | 75.5 |
| pipeline_snapshot_tests shard 0/8 | 2 ran, 2 passed | 132.1 |
| pipeline_snapshot_tests shard 1/8 | 2 ran, 2 passed | 57.7 |
| pipeline_snapshot_tests shard 2/8 | 2 ran, 1 passed, 1 skipped | 42.3 |
| pipeline_snapshot_tests shard 3/8 | 2 ran, 2 passed | 29.7 |
| pipeline_snapshot_tests shard 4/8 | 2 ran, 2 passed | 23.6 |
| pipeline_snapshot_tests shard 5/8 | 2 ran, 2 passed | 108.9 |
| pipeline_snapshot_tests shard 6/8 | 1 ran, 1 passed | 74.2 |
| pipeline_snapshot_tests shard 7/8 | 1 ran, 1 passed | 114.7 |
| pipeline_snapshot_tests, all shards | 14 ran, 13 passed, 1 skipped | — |
| test_batch_analyze_regressions.py | `batch_analyze regressions passed` | 15.5 |
| test_batch_analyze_reference_writers.py | `batch_analyze reference writers: PASS` | 45.5 |
| test_batch_analyze_B1.py | `batch_analyze B1 checks passed (5)` | 15.1 |
| test_batch_analyze_B2_2.py | `batch_analyze B2-2 checks passed` | 11.3 |
| test_batch_analyze_B3.py | `all 3 checks run passed` | 11.0 |
| test_batch_analyze_B5.py | `batch_analyze B5 checks passed (6)` | 74.8 |
| test_batch_analyze_joint_empty_analysis.py | `batch_analyze --joint-inference empty-analysis checks passed` | 13.8 |
| unittest discover tools/tests | `Ran 513 tests`, `OK` | 28.8 |
| unittest discover tools test_dcml_parser.py | `Ran 4 tests`, `OK` | 0.2 |

Check 9: 17,644 `.ours.json` hashed (`G0/ours_hashes_start.json`); 75,791 files listed under `tools/corpus/`, `tools/dcml/`, `tools/reports/` (`G0/ignored_listing_start.json`); a8 exit 0 in 17.5 s; `robust_stop_diff.py` exit 0, `OVERALL: PASS`, every preset `runs: reference=3100 candidate=3100 (+0 / -0)` (`G0/diff_start.txt`).
