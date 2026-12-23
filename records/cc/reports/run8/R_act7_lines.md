# Act 7 — R's timing runs (five slowest snapshot tests, three times each, alone)

Executable: C:\s\MS\ninja_build_rel\pipeline_snapshot_tests.exe
MUSE_JOINT_DECODE_THREADS: (unset)
Order: round-robin, one process at a time.

| test | run | exit | gtest ms | wall s |
|---|---|---|---|---|
| mozart_k279_1 | 1 | 0 | 82125 | 82.71 |
| mozart_k280_1 | 1 | 0 | 75344 | 75.86 |
| bach_bwv806_prelude | 1 | 0 | 71803 | 72.33 |
| bach_bwv806_gigue | 1 | 0 | 54772 | 55.33 |
| chopin_bi105_op30_2 | 1 | 0 | 31642 | 32.17 |
| mozart_k279_1 | 2 | 0 | 82819 | 83.36 |
| mozart_k280_1 | 2 | 0 | 73772 | 74.3 |
| bach_bwv806_prelude | 2 | 0 | 65617 | 66.14 |
| bach_bwv806_gigue | 2 | 0 | 53435 | 53.96 |
| chopin_bi105_op30_2 | 2 | 0 | 31203 | 31.73 |
| mozart_k279_1 | 3 | 0 | 82435 | 82.95 |
| mozart_k280_1 | 3 | 0 | 77143 | 77.69 |
| bach_bwv806_prelude | 3 | 0 | 81207 | 81.75 |
| bach_bwv806_gigue | 3 | 0 | 60546 | 61.25 |
| chopin_bi105_op30_2 | 3 | 0 | 33056 | 33.6 |

| test | gtest ms median | gtest ms range | wall s median | wall s range |
|---|---|---|---|---|
| mozart_k279_1 | 82435 | 82125 to 82819 | 82.95 | 82.71 to 83.36 |
| mozart_k280_1 | 75344 | 73772 to 77143 | 75.86 | 74.3 to 77.69 |
| bach_bwv806_prelude | 71803 | 65617 to 81207 | 72.33 | 66.14 to 81.75 |
| bach_bwv806_gigue | 54772 | 53435 to 60546 | 55.33 | 53.96 to 61.25 |
| chopin_bi105_op30_2 | 31642 | 31203 to 33056 | 32.17 | 31.73 to 33.6 |

Runs not passing or without a time line: 0
