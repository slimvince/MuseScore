# R_compare_flags: A = `start1`, B = `start2`

A: `C:\Users\vince\AppData\Local\Temp\claude\s\712743335681\scratchpad\bin\batch_analyze.exe` sha256 b3bea08b2572b6f7, 1 process(es), 661.1 s, started 2026-12-24T10:19:12
B: `C:\Users\vince\AppData\Local\Temp\claude\s\712743335681\scratchpad\bin\batch_analyze.exe` sha256 b3bea08b2572b6f7, 1 process(es), 4299.3 s, started 2026-12-24T10:30:14

| Flag | Files | Identical | Differing | Of those, all of an intended pattern | Removed fields |
|---|---|---|---|---|---|
| `--dump-fullspine` | 20 | 20 | 0 | 0 | wallTimeLegacyMs, wallTimeDecodeMs |
| `--decode-keymode` | 20 | 20 | 0 | 0 | none |
| `--decode-chords` | 20 | 20 | 0 | 0 | none |
| `--reachback-ab` | 20 | 20 | 0 | 0 | offMs, onMs, offMsTotal, onMsTotal |
| `--diagnose-measures` | 20 | 20 | 0 | 0 | none |
| `--dump-key-candidates` | 20 | 20 | 0 | 0 | none |
| `--dump-region-keymargin` | 20 | 20 | 0 | 0 | none |
| `--dump-vl` | 20 | 20 | 0 | 0 | none |
| `--dump-fanout` | 20 | 20 | 0 | 0 | none |
| `--dump-joint-probe` | 20 | 20 | 0 | 0 | none |

Runs that wrote to stderr (not compared): A 0, B 0.


VERDICT: IDENTICAL
