K=14 shards; pool 6 at once; exe-dir C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe2; batch_analyze C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/X/exe2/batch_analyze.exe; total wall 278.6 s

| run | exit | lines | wall s |
|---|---|---|---|
| composing_shard0 | 0 | [==========] 321 tests from 101 test suites ran. (75850 ms total) / [  PASSED  ] 321 tests. / YOU HAVE 1 DISABLED TEST | 79.8 |
| composing_shard1 | 0 | [==========] 320 tests from 99 test suites ran. (59502 ms total) / [  PASSED  ] 320 tests. / YOU HAVE 1 DISABLED TEST | 60.7 |
| composing_shard2 | 0 | [==========] 320 tests from 95 test suites ran. (50387 ms total) / [  PASSED  ] 320 tests. | 51.4 |
| composing_shard3 | 0 | [==========] 320 tests from 99 test suites ran. (87642 ms total) / [  PASSED  ] 320 tests. | 88.7 |
| pipeline_snapshot_shard0 | 0 | [==========] 1 test from 1 test suite ran. (38221 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 39.6 |
| pipeline_snapshot_shard1 | 0 | [==========] 1 test from 1 test suite ran. (29340 ms total) / [  PASSED  ] 1 test. | 30.7 |
| pipeline_snapshot_shard2 | 0 | [==========] 1 test from 1 test suite ran. (7 ms total) / [  PASSED  ] 0 tests. / [  SKIPPED ] 1 test, listed below: / YOU HAVE 6 DISABLED TESTS | 1.4 |
| pipeline_snapshot_shard3 | 0 | [==========] 1 test from 1 test suite ran. (27787 ms total) / [  PASSED  ] 1 test. / YOU HAVE 1 DISABLED TEST | 29.2 |
| pipeline_snapshot_shard4 | 0 | [==========] 1 test from 1 test suite ran. (16647 ms total) / [  PASSED  ] 1 test. | 18.1 |
| pipeline_snapshot_shard5 | 0 | [==========] 1 test from 1 test suite ran. (124791 ms total) / [  PASSED  ] 1 test. | 126.3 |
| pipeline_snapshot_shard6 | 0 | [==========] 1 test from 1 test suite ran. (95445 ms total) / [  PASSED  ] 1 test. | 96.8 |
| pipeline_snapshot_shard7 | 0 | [==========] 1 test from 1 test suite ran. (151112 ms total) / [  PASSED  ] 1 test. | 152.4 |
| pipeline_snapshot_shard8 | 0 | [==========] 1 test from 1 test suite ran. (138319 ms total) / [  PASSED  ] 1 test. | 139.5 |
| pipeline_snapshot_shard9 | 0 | [==========] 1 test from 1 test suite ran. (43378 ms total) / [  PASSED  ] 1 test. | 44.6 |
| pipeline_snapshot_shard10 | 0 | [==========] 1 test from 1 test suite ran. (56803 ms total) / [  PASSED  ] 1 test. | 58.1 |
| pipeline_snapshot_shard11 | 0 | [==========] 1 test from 1 test suite ran. (12555 ms total) / [  PASSED  ] 1 test. | 13.9 |
| pipeline_snapshot_shard12 | 0 | [==========] 1 test from 1 test suite ran. (18657 ms total) / [  PASSED  ] 1 test. | 20.3 |
| pipeline_snapshot_shard13 | 0 | [==========] 1 test from 1 test suite ran. (36135 ms total) / [  PASSED  ] 1 test. | 37.5 |
| notation_tests | 0 | [==========] 98 tests from 15 test suites ran. (178095 ms total) / [  PASSED  ] 93 tests. / [  SKIPPED ] 5 tests, listed below: / YOU HAVE 3 DISABLED TESTS | 180.4 |

Totals over the shards:
- composing: ran 1281 (unique names 1281), passed 1281, skipped 0, failed 0, disabled per process summed 2
- pipeline_snapshot: ran 14 (unique names 14), passed 13, skipped 1, failed 0, disabled per process summed 8
- notation: ran 98 (unique names 98), passed 93, skipped 5, failed 0, disabled per process summed 3
