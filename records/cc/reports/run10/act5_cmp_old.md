# R_compare_flags: A = `C:\Users\vince\AppData\Local\Temp\claude\s\712743335681\scratchpad\act5\out_old`, B = `C:\Users\vince\AppData\Local\Temp\claude\s\712743335681\scratchpad\R\start1`

A: `C:\Users\vince\AppData\Local\Temp\claude\s\712743335681\scratchpad\act5\old\batch_analyze.exe` sha256 83f1fdef21b653af, 8 process(es), 212.7 s, started 2026-12-24T11:47:39
B: `C:\Users\vince\AppData\Local\Temp\claude\s\712743335681\scratchpad\bin\batch_analyze.exe` sha256 b3bea08b2572b6f7, 1 process(es), 661.1 s, started 2026-12-24T10:19:12

| Flag | Files | Identical | Differing | Of those, all of an intended pattern | Removed fields |
|---|---|---|---|---|---|
| `--dump-fullspine` | 20 | 20 | 0 | 0 | wallTimeLegacyMs, wallTimeDecodeMs |
| `--decode-keymode` | 20 | 20 | 0 | 0 | none |
| `--decode-chords` | 20 | 20 | 0 | 0 | none |
| `--reachback-ab` | 20 | 20 | 0 | 0 | offMs, onMs, offMsTotal, onMsTotal |
| `--diagnose-measures` | 20 | 11 | 9 | 8 | none |
| `--dump-key-candidates` | 20 | 14 | 6 | 6 | none |
| `--dump-region-keymargin` | 20 | 20 | 0 | 0 | none |
| `--dump-vl` | 20 | 20 | 0 | 0 | none |
| `--dump-fanout` | 20 | 20 | 0 | 0 | none |
| `--dump-joint-probe` | 20 | 20 | 0 | 0 | none |

Runs that wrote to stderr (not compared): A 0, B 0.

DIFFERENCE: --diagnose-measures bwv166.6 [all of the pattern repeated-measure]
    3 differing value(s)
      [diagnose_measures][measure 6 occurrence 1][occurrence]: A "<absent>" | B 1
      [diagnose_measures][measure 6 occurrence 1][occurrences]: A "<absent>" | B 2
      [diagnose_measures][measure 6 occurrence 2]: A "<absent>" | B {"context": "NONE (isolated region — progression signals computed with null temporal context; inter-region ...
DIFFERENCE: --diagnose-measures bwv244.10 [all of the pattern repeated-measure]
    3 differing value(s)
      [diagnose_measures][measure 1 occurrence 1][occurrence]: A "<absent>" | B 1
      [diagnose_measures][measure 1 occurrence 1][occurrences]: A "<absent>" | B 2
      [diagnose_measures][measure 1 occurrence 2]: A "<absent>" | B {"context": "NONE (isolated region — progression signals computed with null temporal context; inter-region ...
DIFFERENCE: --diagnose-measures bwv256 [all of the pattern repeated-measure]
    3 differing value(s)
      [diagnose_measures][measure 5 occurrence 1][occurrence]: A "<absent>" | B 1
      [diagnose_measures][measure 5 occurrence 1][occurrences]: A "<absent>" | B 2
      [diagnose_measures][measure 5 occurrence 2]: A "<absent>" | B {"context": "NONE (isolated region — progression signals computed with null temporal context; inter-region ...
DIFFERENCE: --diagnose-measures bwv316 [all of the pattern repeated-measure]
    3 differing value(s)
      [diagnose_measures][measure 7 occurrence 1][occurrence]: A "<absent>" | B 1
      [diagnose_measures][measure 7 occurrence 1][occurrences]: A "<absent>" | B 2
      [diagnose_measures][measure 7 occurrence 2]: A "<absent>" | B {"context": "NONE (isolated region — progression signals computed with null temporal context; inter-region ...
DIFFERENCE: --diagnose-measures bwv336 [all of the pattern repeated-measure]
    3 differing value(s)
      [diagnose_measures][measure 5 occurrence 1][occurrence]: A "<absent>" | B 1
      [diagnose_measures][measure 5 occurrence 1][occurrences]: A "<absent>" | B 2
      [diagnose_measures][measure 5 occurrence 2]: A "<absent>" | B {"context": "NONE (isolated region — progression signals computed with null temporal context; inter-region ...
DIFFERENCE: --diagnose-measures bwv382 [all of the pattern repeated-measure]
    9 differing value(s)
      [diagnose_measures][measure 5 occurrence 1][occurrence]: A "<absent>" | B 1
      [diagnose_measures][measure 5 occurrence 1][occurrences]: A "<absent>" | B 2
      [diagnose_measures][measure 10 occurrence 1][occurrence]: A "<absent>" | B 1
      [diagnose_measures][measure 10 occurrence 1][occurrences]: A "<absent>" | B 2
      [diagnose_measures][measure 11 occurrence 1][occurrence]: A "<absent>" | B 1
      [diagnose_measures][measure 11 occurrence 1][occurrences]: A "<absent>" | B 2
      [diagnose_measures][measure 5 occurrence 2]: A "<absent>" | B {"context": "NONE (isolated region — progression signals computed with null temporal context; inter-region ...
      [diagnose_measures][measure 10 occurrence 2]: A "<absent>" | B {"context": "NONE (isolated region — progression signals computed with null temporal context; inter-region ...
DIFFERENCE: --diagnose-measures bwv7.7 [all of the pattern repeated-measure]
    3 differing value(s)
      [diagnose_measures][measure 1 occurrence 1][occurrence]: A "<absent>" | B 1
      [diagnose_measures][measure 1 occurrence 1][occurrences]: A "<absent>" | B 2
      [diagnose_measures][measure 1 occurrence 2]: A "<absent>" | B {"context": "NONE (isolated region — progression signals computed with null temporal context; inter-region ...
DIFFERENCE: --diagnose-measures bwv80.8
    1120 differing value(s)
      [diagnose_measures][measure 10 occurrence 1][beat]: A 1 | B 3
      [diagnose_measures][measure 10 occurrence 1][output_symbol]: A "B/Eb" | B "D"
      [diagnose_measures][measure 10 occurrence 1][collected_notes][0][pitch_class]: A 3 | B 2
      [diagnose_measures][measure 10 occurrence 1][collected_notes][0][pc_name]: A "D#" | B "D"
      [diagnose_measures][measure 10 occurrence 1][collected_notes][0][midi]: A 51 | B 50
      [diagnose_measures][measure 10 occurrence 1][collected_notes][0][weight]: A 0.45 | B 0.85
      [diagnose_measures][measure 10 occurrence 1][collected_notes][0][duration_ticks]: A 480 | B 720
      [diagnose_measures][measure 10 occurrence 1][collected_notes][2][pitch_class]: A 11 | B 9
DIFFERENCE: --diagnose-measures bwv84.5 [all of the pattern repeated-measure]
    3 differing value(s)
      [diagnose_measures][measure 6 occurrence 1][occurrence]: A "<absent>" | B 1
      [diagnose_measures][measure 6 occurrence 1][occurrences]: A "<absent>" | B 2
      [diagnose_measures][measure 6 occurrence 2]: A "<absent>" | B {"context": "NONE (isolated region — progression signals computed with null temporal context; inter-region ...
DIFFERENCE: --dump-key-candidates bwv244.10 [all of the pattern no-region-tick]
    1 differing value(s)
      [key_candidate_dump][stub 23040]: A "<absent>" | B {"tick": 23040, "error": "no region contains this tick"}
DIFFERENCE: --dump-key-candidates bwv383 [all of the pattern no-region-tick]
    3 differing value(s)
      [key_candidate_dump][stub 9600]: A "<absent>" | B {"tick": 9600, "error": "no region contains this tick"}
      [key_candidate_dump][stub 24000]: A "<absent>" | B {"tick": 24000, "error": "no region contains this tick"}
      [key_candidate_dump][stub 27840]: A "<absent>" | B {"tick": 27840, "error": "no region contains this tick"}
DIFFERENCE: --dump-key-candidates bwv412 [all of the pattern no-region-tick]
    2 differing value(s)
      [key_candidate_dump][stub 5280]: A "<absent>" | B {"tick": 5280, "error": "no region contains this tick"}
      [key_candidate_dump][stub 11040]: A "<absent>" | B {"tick": 11040, "error": "no region contains this tick"}
DIFFERENCE: --dump-key-candidates bwv46.6 [all of the pattern no-region-tick]
    6 differing value(s)
      [key_candidate_dump][stub 3360]: A "<absent>" | B {"tick": 3360, "error": "no region contains this tick"}
      [key_candidate_dump][stub 7200]: A "<absent>" | B {"tick": 7200, "error": "no region contains this tick"}
      [key_candidate_dump][stub 11040]: A "<absent>" | B {"tick": 11040, "error": "no region contains this tick"}
      [key_candidate_dump][stub 19680]: A "<absent>" | B {"tick": 19680, "error": "no region contains this tick"}
      [key_candidate_dump][stub 24480]: A "<absent>" | B {"tick": 24480, "error": "no region contains this tick"}
      [key_candidate_dump][stub 29280]: A "<absent>" | B {"tick": 29280, "error": "no region contains this tick"}
DIFFERENCE: --dump-key-candidates bwv7.7 [all of the pattern no-region-tick]
    1 differing value(s)
      [key_candidate_dump][stub 34560]: A "<absent>" | B {"tick": 34560, "error": "no region contains this tick"}
DIFFERENCE: --dump-key-candidates bwv84.5 [all of the pattern no-region-tick]
    1 differing value(s)
      [key_candidate_dump][stub 5280]: A "<absent>" | B {"tick": 5280, "error": "no region contains this tick"}

VERDICT: DIFFERENT
