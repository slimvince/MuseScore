# R_compare_flags: A = `C:\Users\vince\AppData\Local\Temp\claude\s\712743335681\scratchpad\R\start1`, B = `C:\Users\vince\AppData\Local\Temp\claude\s\712743335681\scratchpad\act5\out_control`

A: `C:\Users\vince\AppData\Local\Temp\claude\s\712743335681\scratchpad\bin\batch_analyze.exe` sha256 b3bea08b2572b6f7, 1 process(es), 661.1 s, started 2026-12-24T10:19:12
B: `C:\Users\vince\AppData\Local\Temp\claude\s\712743335681\scratchpad\act5\control\batch_analyze.exe` sha256 f8146948e6263031, 8 process(es), 304.0 s, started 2026-12-24T11:42:34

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
