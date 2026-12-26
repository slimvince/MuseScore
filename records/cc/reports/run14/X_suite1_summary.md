K=14 shards; pool 6 at once; exe-dir C:/b14/X; batch_analyze C:/b14/X/batch_analyze.exe; total wall 424.4 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 321 tests from 101 test suites ran. (60559 ms total) / [  PASSED  ] 321 tests. / YOU HAVE 1 DISABLED TEST | 63.5 |
| composing_shard1 | 0 | [==========] 320 tests from 99 test suites ran. (51868 ms total) / [  PASSED  ] 320 tests. / YOU HAVE 1 DISABLED TEST | 52.9 |
| composing_shard2 | 0 | [==========] 320 tests from 95 test suites ran. (43258 ms total) / [  PASSED  ] 320 tests. | 44.1 |
| composing_shard3 | 0 | [==========] 320 tests from 99 test suites ran. (72317 ms total) / [  PASSED  ] 320 tests. | 73.2 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (35139 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 38.1 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (27283 ms total) / [  PASSED  ] 1 test. | 30.3 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (1 ms total) / [  PASSED  ] 0 tests. / [  SKIPPED ] 1 test, listed below: / YOU HAVE 6 DISABLED TESTS | 2.9 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (25595 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 28.6 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (15930 ms total) / [  PASSED  ] 1 test. | 18.8 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (99830 ms total) / [  PASSED  ] 1 test. | 101.0 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (80509 ms total) / [  PASSED  ] 1 test. | 81.7 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (128773 ms total) / [  PASSED  ] 1 test. | 129.9 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (114291 ms total) / [  PASSED  ] 1 test. | 115.5 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (33262 ms total) / [  PASSED  ] 1 test. | 34.2 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (52033 ms total) / [  PASSED  ] 1 test. | 53.2 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (11459 ms total) / [  PASSED  ] 1 test. | 12.5 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (15263 ms total) / [  PASSED  ] 1 test. | 16.4 |
| pipeline_snapshot_shard13 | 0 | [==========] 1 test from 1 test suite ran. (23884 ms total) / [  PASSED  ] 1 test. | 25.0 |
| notation_tests | 0 | [==========] 98 tests from 15 test suites ran. (156186 ms total) / [  PASSED  ] 93 tests. / [  SKIPPED ] 5 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 158.9 |
| test_batch_analyze_B2_2 | 1 | Traceback (most recent call last): /     raise AssertionError( / AssertionError: batch_analyze --validate-slices failed for C:\w14\X\tools\corpus\bwv227.7.xml (exit 1) | 90.7 |
| test_batch_analyze_B3 | 0 | PASS H-7.6-10 unknown arguments / PASS H-7.6-23 unwritable output / all 2 checks run passed | 129.5 |
| test_batch_analyze_default_arm | 1 | Traceback (most recent call last): /     raise AssertionError(f"{flags}: exit {done.returncode}\nstderr:\n{done.stderr}") / AssertionError: []: exit 1 | 48.2 |
| test_batch_analyze_input_and_notes | 1 | PASS check_harpsichord_is_analyzed / PASS check_chord_kinds_are_named_alike | 122.5 |
| test_batch_analyze_joint_empty_analysis | 1 | Traceback (most recent call last): /     raise AssertionError( / AssertionError: chorale bwv227.7.xml: exit 1 != 0 | 81.7 |
| test_batch_analyze_reference_writers | 2 | setup failed: no covered piece has a score in C:\w14\X\tools\corpus | 1.9 |
| test_batch_analyze_regressions | 0 | batch_analyze regressions passed | 79.3 |
| test_batch_analyze_span_product | 1 | Traceback (most recent call last): /     raise AssertionError(f"{name}: exit {completed.returncode} != {expect_rc}\nstderr:\n{completed.stderr}") / AssertionError: growth: exit 1 != 0 | 424.4 |
| test_batch_analyze_span_study | 1 | Traceback (most recent call last): /     raise AssertionError(f"joint run: exit {completed.returncode}\nstderr:\n{completed.stderr}") / AssertionError: joint run: exit 1 | 37.1 |
| unittest_tools_tests | 1 | characterise_bir_false.CorpusValidationError: CONTAMINATION: probe01.ours.json fingerprint differs from the Baroque manifest (foreign-preset / stale file) / Traceback (most recent call last): / Ran 476 tests in 37.729s / FAILED (errors=1, skipped=3) | 42.2 |
| unittest_dcml_parser | 1 | Traceback (most recent call last): / FileNotFoundError: [Errno 2] No such file or directory: 'C:\\w14\\X\\tools\\dcml\\corelli\\harmonies\\op01n08d.harmonies.tsv' / Ran 4 tests in 0.014s / FAILED (errors=1) | 0.7 |

Totals over the shards:
- composing: ran 1281 (unique names 1281), passed 1281, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 14 (unique names 14), passed 13, skipped 1, failed 0, disabled per process summed 8
- notation: ran 98 (unique names 98), passed 93, skipped 5, failed 0, disabled per process summed 3
