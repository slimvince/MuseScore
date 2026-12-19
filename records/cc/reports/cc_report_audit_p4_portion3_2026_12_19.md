# CC report — P4 over the audit's third portion (L3): fire counts of its 412 branches on the Bach chorales and the large scores

> Report for `records/cc/instructions/cc_instruction_audit_p4_portion3_2026_12_19.md`, written by Claude Code on
> Sonnet 5.5 (`claude-sonnet-5-5`). Act 2 used nine subagents (eight Sonnet pieces, one Opus piece).
> Written for: the Cowork side, which reads the meaning of each count.

## 1. Start, environment and the first checks

- **Start time:** `2026-12-19 21:49:11` local (the first command's `date`). **Python:** `Python 3.14.3`.
- **Check 1 (banner):** PASS — the banner records a fresh reader's check, RECORDED 2026-12-19.
- **Check 2:** PASS — `git rev-parse HEAD` and `origin/master` both `1cc4716fb4746a1c3b540d7c325f1ef33118e786` (the
  start commit); `git remote -v` shows `upstream ... disabled (push)`.
- **Check 3:** PASS — `size_cap_check.py` exit 0 (`SIZE CAPS: PASS`); `upstream_push_disabled_check.py` exit 0
  (`DISABLED: every pushurl of the remote "upstream" is "disabled".`).
- **Check 4:** `git hash-object -w` on the instruction gave **`b489cd79af8337a5ab4fd1f0996a771b85e1fad9`**.
- **Check 5:** PASS — the seven blobs equal the table's (`progress.md` a639cf8cf6…, `cowork_rulings_log.md` 6acb23ec0b…,
  `DEFECT_TYPES.md` 22986152a1…, `gen_inventory.py` 47ebbb18b1…, the adjudication 2e24b6752b…, `p4_check_portion3.py`
  9a7eead09f…, `p4_merge_portion3.py` 7958fbbcb9…), each in the stated state.
- **Check 6:** PASS — `git ls-files -m -- src/` and `-o --exclude-standard -- src/` listed nothing;
  `tools/audit/specaudit/p4_portion3/` did not exist; the chorale folder holds 361 `.mscx` files and
  `tools/extra scores/large/` 23 files (counted by `glob`).
- **Check 7:** the processor count `NUMBER_OF_PROCESSORS` is **24**; **K = 8** (24 − 2 = 22, at most 8).
- **Check 8:** PASS — `ninja composing_tests pipeline_snapshot_tests` (through a scratch `.bat` calling `vcvars64.bat`,
  as the earlier runs found necessary) reported `ninja: no work to do.`. Then, all at once, `composing_tests.exe` and
  `pipeline_snapshot_tests.exe` as 8 shards (`GTEST_TOTAL_SHARDS=8`):
  - `composing_tests.exe`: `[  PASSED  ] 1186 tests.` (`YOU HAVE 2 DISABLED TESTS`)
  - snapshot shards, verbatim pass lines: shard 0 `[  PASSED  ] 2 tests.`; 1 `[  PASSED  ] 2 tests.`; 2 `[  PASSED  ] 1
    test.` (with `[  SKIPPED ] 1 test`: `PipelineDivergenceCObservation.GenerateReport`); 3 `[  PASSED  ] 2 tests.`; 4
    `[  PASSED  ] 2 tests.`; 5 `[  PASSED  ] 2 tests.`; 6 `[  PASSED  ] 1 test.`; 7 `[  PASSED  ] 1 test.`; every shard
    `exit:0`. **The snapshot pass line is 2+2+1+2+2+2+1+1 = 13 passed, 1 skipped** (the second portion's 13/1).

## 2. The settings of piece T (read back by the sweep)

The sweep set the composing configuration and the chord-staff configuration before any score, and printed (verbatim):
`[p4] setting useJointNotationRecord=1 useRegionalAccumulation=1 modeNameConfidenceThreshold=0.35
minimumDisplayDurationBeats=0.5 minKeyStabilityBeats=8 onsetBoundaryThreshold(unset, read back)=0.25
chordStaffWriteChordSymbols=1 chordStaffFunctionNotation=roman chordStaffWriteKeyAnnotations=1
chordStaffHighlightNonDiatonic=1 chordStaffWriteCadenceMarkers=1`.
Each is the default `composingconfiguration.cpp` declares (`setDefaultValue`): `USE_JOINT_NOTATION_RECORD` true,
`USE_REGIONAL_ACCUMULATION` true, `MODE_NAME_CONFIDENCE_THRESHOLD` 0.35, `MINIMUM_DISPLAY_DURATION_BEATS` 0.5,
`MIN_KEY_STABILITY_BEATS` 8.0, `CHORD_STAFF_WRITE_CHORD_SYMBOLS` true, `CHORD_STAFF_FUNCTION_NOTATION` "roman",
`CHORD_STAFF_WRITE_KEY_ANNOTATIONS` true, `CHORD_STAFF_HIGHLIGHT_NON_DIATONIC` true,
`CHORD_STAFF_WRITE_CADENCE_MARKERS` true. `onsetBoundaryThreshold` was not set: its default is
`analysis::kDefaultOnsetBoundaryThreshold` and the read-back value is 0.25. Read in the code, the settings the three
paths read are: in `notationimplodebridge.cpp` the five chord-staff settings above and `useJointNotationRecord`,
`modeNameConfidenceThreshold`, `minimumDisplayDurationBeats`, `minKeyStabilityBeats`; in `notationcomposingbridge.cpp`
`useJointNotationRecord` (both entry points) and `minimumDisplayDurationBeats` (annotation path). The status-bar
*text* settings (`showKeyModeInStatusBar` and the like, read by `harmonicAnnotation`) are not read by the driver, which
calls `analyzeHarmonicContextAtTick` and not the text formatter; they were not set.

## 3. The five commits

| Act | Commit | Subject |
|---|---|---|
| 1 — landing | `55cb7c1c6a8e585b99184e30afe99163f242581b` | record: the 10:58 ruling, the generator's fix, DT-32, the second pass's adjudication of the third portion, and its P4 scripts and dispatch |
| 3 — predictions | `f5fe50220beea0df416151ec2e10c13e38ed1e80` | audit: P4 predictions for the third portion's 412 branches, written before any count |
| 3 — instrument | `9da41d9450a15bad72cfaebe659757e23084c87d` | audit: default-off P4 fire counter on the third portion's 412 branches and its DISABLED sharded sweep test; removed again at the end of this run |
| 5 — freeze | `ee45b468f6c7a3594045276a0f14676cc54fe077` | audit: P4 fire counts of the third portion's 412 branches on the Bach chorales and the large scores, and the two missed rows' verdicts, frozen |
| 6 — revert | `c86eb38edc922833056c218d5ab045884cdd22b8` | Revert of the instrument commit (`git revert --no-edit`) |

Each was pushed; `HEAD` equalled `origin/master` after each. Act 1 staged exactly the eight paths of check 5's table
(`git diff --cached --stat`: 8 files). **The instrument commit `9da41d9450` is the one-cherry-pick re-add.** The report
commit follows the table in the log. The report's own hash is not asked of it.

## 4. Act 2 — the eight pieces (nine subagents)

All started together in one message after the landing commit. No STOP was returned and **no subagent was redone**.

| Piece | Model | Took | Result |
|---|---|---|---|
| P1 (group 1: 93 rows) | Sonnet | 415 s | `pred_1.csv`, 186 lines, own csv check passed |
| P2 (group 2: 110 rows) | Sonnet | 115 s | `pred_2.csv`, 220 lines, check passed |
| P3 (group 3: 114 rows) | Sonnet | 258 s | `pred_3.csv`, 228 lines, check passed |
| P4 (group 4: 95 rows) | Sonnet | 335 s | `pred_4.csv`, 190 lines, check passed |
| V (the two missed rows' verdicts) | Opus | 256 s | `gap_verdicts.csv`, 2 lines, 14 fields |
| W1 (93 wraps) | Sonnet | 92 s | 93 fire addresses, verified by script |
| W2 (110 wraps) | Sonnet | 148 s | 110 |
| W3 (114 wraps) | Sonnet | 138 s | 114 |
| W4 (95 wraps) | Sonnet | 171 s | 95 (13 in `jointrender.cpp`) |

Piece T (the header and the test) was written by the session meanwhile. After all eight were back: the four prediction
files were concatenated into `predictions.csv` by script and parsed (824 lines, header exact, every line 4 fields, the
(address, population) pairs exactly the 412 rows × {A, B}, each once, 0 problems); `sites.csv` was generated by script
(15 files, 412 addresses, each found exactly once, 0 not found) before the predictions commit.

- **The wraps** (counts by subagent report; the session's check: `audit::fire(` stands on 407 lines of the 15 files,
  which hold 412 calls because `jointrender.cpp` has 4 lines with more than one and `sectionrecordadapter.cpp:302` has
  3): `if`/`else if` and ternary wraps as the instruction's form; the **one `switch`** in `functioncadence.cpp` (row
  182, with cases 183, 184, 187, 190), **four** in `harmonicvocabulary.cpp` (153, 195, 200, 553: 4 switch rows and 28 case
  rows) and **one** in `jointprimitives.cpp` (312, with cases 313 to 321) take their value once into
  `const auto auditSwitchValue`. **No row was wrapped by its `context`**: every row's tested condition was on its line, or,
  where the `?` begins its line, on the lines above (wrapped whole). No `constexpr` function was met.
- **Forms that are not the plain call:** `functionmodulation.cpp:153` is `fire(addr, static_cast<bool>(reread))` (a
  `std::function`, as the instruction says). Two `if`s whose condition was a declaration were rewritten with an
  initializer so the variable stays in scope and is evaluated once: `notationimplodebridge.cpp:1197` is `if (const
  joint::RecordSegment* rs = ...; fire(addr, rs))` and `notationcomposingbridge.cpp:1207` is `if (const ... rs = ...;
  fire(addr, static_cast<bool>(rs)))`. The `a.entry`/`b.entry` ternaries of `harmonicvocabulary.cpp` are wrapped
  as `a.entry != nullptr`.
- **The include form:** all 15 files carry `#include "composing/analysis/auditfirecounter.h"` (the path form the files'
  other composing includes take; a bare name does not resolve from a subfolder), after each file's last `#include`.
- **The test file's own omission (a fix of the build's refusal, rule 1):** the first build of act 3 failed in
  `pipeline_snapshot_tests.cpp` only (the session had not added `<map>`, `<set>` and the counter header's include to the
  test file); the three includes were added and the second build was clean (`ninja-exit:0`, no warning). Every wrapped
  composing and notation file compiled as written.
- **Piece V** created two helper files in the scratchpad for writing its CSV and deleted them; it changed nothing else.
  **Piece W4** noted that the dispatch's remark naming `jointdecoder.cpp:677` and `sectionrecordadapter.cpp:278`
  as `?`-begins-its-line cases comes from the second portion (those are not third-portion rows); it wrapped only the
  portion-3 rows.

## 5. Act 3 — the proof and the smoke run

With the counter compiled in and off (built with the clean second build): `composing_tests.exe` `[  PASSED  ] 1186
tests.` (2 disabled); the 8 snapshot shards `2, 2, 1, 2, 2, 2, 1, 1` passed (sum **13**), 1 skipped, every one `exit:0` —
equal to check 8's lines. **No golden changed** (`tools/audit/changed_paths.py` listed no path under
`src/notation/tests/pipeline_snapshot_tests/snapshots/`). The smoke run (`AUDIT_P4_SHARD=0/40`, started with the proof, in
parallel) took 1,737 s (`[p4] sweep seconds: 1737`; the first Brandenburg 3 score alone 1,404,981 ms): 10 chorales and B's
first score, all `run=full`; its tables had **824 fire lines** and 11 score lines, every score loaded; the folder was
deleted after.

## 6. Act 4 — the sweep

`pipeline_snapshot_tests.exe --gtest_also_run_disabled_tests --gtest_filter='*AuditPortion3Fire*'` as 8 processes at once
(`AUDIT_P4_SHARD=k/8`), from `22:43:59` to `23:35:12` local, none stopped. Each ended with `[  PASSED  ] 1 test.` and
`exit:0`. The shards' own `sweep seconds`: shard 0 3,072; 1 2,985; 2 2,654; 3 2,193; 4 1,554; 5 1,578; 6 2,280; 7 1,590.
The merge script exited 0: `merged 8 shards: 824 count lines, 384 scores`. **All 361 chorales ran full. Of the 23 large
scores, 11 ran full and 12 were skipped** (events over 4,000, listed in section 8). **No score failed to load and nothing
crashed.** The status-bar calls were at the first ChordRest tick of the first, of the (n+1)/2-th and of the last measure,
as `analyzeHarmonicContextAtTick(score, tick)` with its default arguments; the chord track on a fresh load with
`appendChordTrackStaffPair` (counter off), then `populateChordTrack(fresh, 0, endTick, trebleStaffIdx)` (counter on).
The shard processes did not disturb each other (no shared file; each wrote its own `fires_k.csv`, `scores_k.csv`).

## 7. The check script (act 5), verbatim

`python -I records/cowork/audit_p4/p4_check_portion3.py --repo . --instrument 9da41d9450 --predictions f5fe50220b --out
tools/audit/specaudit/p4_portion3` — exit 0, first run:

```
population A: scores 361 (full 361); DEAD 220, ALWAYS-TRUE 46, ALWAYS-FALSE 41, MIXED 105; predictions met 392 of 412
population B: scores 23 (full 11, skipped 12); DEAD 220, ALWAYS-TRUE 48, ALWAYS-FALSE 39, MIXED 105; predictions met 400 of 412
rows 412, sites 412, counts 824, predictions 824, problems 0
```

`sites.csv` was generated by script from the wrapped files (the line carrying each address), not typed. Tables frozen
in `ee45b468f6`; none changed after.

## 8. The rows by outcome, with their predictions

Generated by a scratch script from the freeze commit's `fires.csv` and `scores.csv` and the predictions commit's
`predictions.csv` (`git show <commit>:<path>`), not transcribed by hand. MIXED rows are not listed (105 on A, 105 on B).
The outcome words are the check script's: DEAD = 0 evaluated; ALWAYS-TRUE = false count 0; ALWAYS-FALSE = true count 0.

**Population A (the 361 Bach chorales), DEAD (220 rows)** — each entry `line:n` ; `(pred X)` marks a prediction other than DEAD

- `src/composing/analysis/function/functioncadence.cpp` (62): 42:1; 58:1; 62:1; 84:1; 88:1; 91:1; 107:1; 110:1; 128:1; 140:1; 148:1; 149:1; 151:1; 166:1; 169:1; 172:1; 176:1; 179:1; 182:1; 183:1; 184:1; 187:1; 190:1; 196:1; 220:1; 223:1; 226:1; 230:1; 239:1; 248:1; 256:1; 264:1; 274:1; 295:1; 298:1; 309:1; 317:1; 320:1; 326:1; 352:1; 355:1; 360:1; 367:1; 375:1; 381:1; 400:1; 403:1; 406:1; 410:1; 416:1; 444:1; 447:1; 453:1; 456:1; 461:1; 474:1; 499:1; 509:1; 512:1; 515:1; 518:1; 521:1
- `src/composing/analysis/function/functionmodulation.cpp` (7): 53:1; 66:1; 70:1; 77:1; 119:1; 138:1; 153:1
- `src/composing/analysis/grouping/groupinglayer.cpp` (24): 53:1; 57:1; 76:1; 105:1; 121:1; 130:1; 131:1; 153:1; 156:1; 163:1; 167:1; 177:1; 178:1; 180:1; 198:1; 199:1; 207:1; 213:1; 218:1; 231:1; 233:1; 257:1; 261:1; 264:1
- `src/composing/analysis/progression/progressionrecognizer.cpp` (32): 34:1; 46:1; 47:1; 53:1; 67:1; 89:1; 95:1; 112:1; 115:1; 151:1; 171:1; 174:1; 190:1; 207:1; 226:1; 230:1; 241:1; 250:1; 284:1; 297:1; 303:1; 312:1; 318:1; 321:1; 326:1; 366:1; 382:1; 387:1; 391:1; 394:1; 396:1; 404:1
- `src/composing/analysis/vocabulary/harmonicvocabulary.cpp` (68): 35:1; 41:1; 45:1; 138:1; 153:1; 154:1; 155:1; 156:1; 157:1; 158:1; 178:1; 190:1; 193:1; 195:1; 196:1; 196:2; 196:3; 196:4; 196:5; 196:6; 196:7; 196:8; 200:1; 201:1; 201:2; 201:3; 201:4; 201:5; 201:6; 201:7; 377:1; 380:1; 381:1; 382:1; 385:1; 386:1; 400:1; 425:1; 431:1; 451:1; 468:1; 473:1; 478:1; 487:1; 492:1; 516:1; 520:1; 532:1; 537:1; 553:1; 554:1; 555:1; 556:1; 557:1; 559:1; 560:1; 562:1; 563:1; 564:1; 565:1; 567:1; 568:1; 582:1; 587:1; 591:1; 593:1; 595:1; 598:1
- `src/notation/internal/notationcomposingbridge.cpp` (8): 1239:1; 1246:1; 1259:1; 1260:1; 1261:1; 1267:1; 1271:1; 1324:1
- `src/notation/internal/notationimplodebridge.cpp` (19): 606:1; 608:1; 613:1; 616:1; 725:1; 730:1; 742:1; 756:1; 757:1; 766:1; 767:1; 968:1 (pred MIXED); 1084:1 (pred MIXED); 1091:1 (pred ALWAYS-FALSE); 1096:1 (pred ALWAYS-FALSE); 1207:1; 1210:1; 1364:1; 1367:1

**Population A (the 361 Bach chorales), ALWAYS-TRUE (46 rows)** — each entry `line:n` `evaluated/true/false` ; `(pred X)` marks a prediction other than ALWAYS-TRUE

- `src/composing/analysis/joint/jointdecoder.cpp` (1): 199:1 42647/42647/0
- `src/composing/analysis/joint/jointnotationrecord.cpp` (5): 85:1 10/10/0 (pred DEAD); 185:1 1805/1805/0; 201:1 1805/1805/0; 221:1 72815/72815/0; 250:1 72815/72815/0
- `src/composing/analysis/joint/jointprimitives.cpp` (2): 312:1 103690/103690/0; 399:1 60396/60396/0
- `src/composing/analysis/section/sectioncadencedetection.cpp` (3): 134:1 72/72/0; 148:1 6/6/0; 258:1 510/510/0
- `src/composing/analysis/section/sectionrecordadapter.cpp` (4): 208:1 3110085/3110085/0; 242:1 30195/30195/0; 248:1 30195/30195/0; 302:1 30195/30195/0
- `src/notation/internal/notationcomposingbridge.cpp` (12): 1110:1 361/361/0; 1125:1 580/580/0; 1168:1 580/580/0; 1179:1 14544/14544/0; 1200:1 14544/14544/0; 1207:1 14544/14544/0; 1209:1 14544/14544/0; 1222:1 14544/14544/0; 1277:1 29088/29088/0; 1286:1 29088/29088/0; 1344:1 361/361/0; 1481:1 361/361/0
- `src/notation/internal/notationimplodebridge.cpp` (19): 596:1 6/6/0 (pred DEAD); 598:1 6/6/0 (pred DEAD); 713:1 10828/10828/0; 792:1 10882/10882/0; 815:1 10828/10828/0; 845:1 361/361/0; 848:1 361/361/0; 851:1 361/361/0; 897:1 475/475/0; 934:1 718/718/0; 977:1 3/3/0 (pred MIXED); 1042:1 332/332/0; 1131:1 15036/15036/0; 1154:1 15036/15036/0; 1184:1 15036/15036/0; 1192:1 15017/15017/0; 1282:1 1026/1026/0; 1317:1 361/361/0; 1360:1 32148/32148/0

**Population A (the 361 Bach chorales), ALWAYS-FALSE (41 rows)** — each entry `line:n` `evaluated/true/false` ; `(pred X)` marks a prediction other than ALWAYS-FALSE

- `src/composing/analysis/joint/jointdecoder.cpp` (1): 193:1 127961/0/127961
- `src/composing/analysis/joint/jointnotationrecord.cpp` (2): 75:1 10/0/10 (pred DEAD); 82:1 10/0/10 (pred DEAD)
- `src/composing/analysis/joint/jointprimitives.cpp` (7): 318:1 103690/0/103690; 365:1 1937336/0/1937336; 370:1 3692540/0/3692540; 372:1 3692540/0/3692540; 391:1 3182900/0/3182900; 406:1 3092309/0/3092309; 416:1 103690/0/103690
- `src/composing/analysis/joint/jointrender.cpp` (1): 51:1 72815/0/72815
- `src/composing/analysis/section/sectioncadencedetection.cpp` (2): 68:1 722/0/722; 164:1 361/0/361
- `src/composing/analysis/section/sectionrecordadapter.cpp` (1): 194:1 30195/0/30195
- `src/notation/internal/notationcomposingbridge.cpp` (8): 1078:1 361/0/361; 1081:1 361/0/361; 1185:1 14544/0/14544; 1230:1 14544/0/14544; 1295:1 29088/0/29088; 1313:1 14544/0/14544; 1351:1 39/0/39; 1365:1 510/0/510
- `src/notation/internal/notationimplodebridge.cpp` (19): 556:1 361/0/361; 566:1 361/0/361; 629:1 29509/0/29509; 634:1 29509/0/29509; 651:1 361/0/361; 715:1 10828/0/10828; 804:1 10882/0/10882; 808:1 10882/0/10882; 828:1 730/0/730; 832:1 730/0/730; 907:1 950/0/950; 965:1 193/0/193 (pred MIXED); 1105:1 15036/0/15036; 1116:1 15036/0/15036 (pred MIXED); 1121:1 15036/0/15036; 1155:1 15036/0/15036; 1188:1 15017/0/15017; 1219:1 15011/0/15011; 1322:1 39/0/39

**Population B (the 23 large scores; 11 run, 12 skipped), DEAD (220 rows)** — each entry `line:n` ; `(pred X)` marks a prediction other than DEAD

- `src/composing/analysis/function/functioncadence.cpp` (62): 42:1; 58:1; 62:1; 84:1; 88:1; 91:1; 107:1; 110:1; 128:1; 140:1; 148:1; 149:1; 151:1; 166:1; 169:1; 172:1; 176:1; 179:1; 182:1; 183:1; 184:1; 187:1; 190:1; 196:1; 220:1; 223:1; 226:1; 230:1; 239:1; 248:1; 256:1; 264:1; 274:1; 295:1; 298:1; 309:1; 317:1; 320:1; 326:1; 352:1; 355:1; 360:1; 367:1; 375:1; 381:1; 400:1; 403:1; 406:1; 410:1; 416:1; 444:1; 447:1; 453:1; 456:1; 461:1; 474:1; 499:1; 509:1; 512:1; 515:1; 518:1; 521:1
- `src/composing/analysis/function/functionmodulation.cpp` (7): 53:1; 66:1; 70:1; 77:1; 119:1; 138:1; 153:1
- `src/composing/analysis/grouping/groupinglayer.cpp` (24): 53:1; 57:1; 76:1; 105:1; 121:1; 130:1; 131:1; 153:1; 156:1; 163:1; 167:1; 177:1; 178:1; 180:1; 198:1; 199:1; 207:1; 213:1; 218:1; 231:1; 233:1; 257:1; 261:1; 264:1
- `src/composing/analysis/progression/progressionrecognizer.cpp` (32): 34:1; 46:1; 47:1; 53:1; 67:1; 89:1; 95:1; 112:1; 115:1; 151:1; 171:1; 174:1; 190:1; 207:1; 226:1; 230:1; 241:1; 250:1; 284:1; 297:1; 303:1; 312:1; 318:1; 321:1; 326:1; 366:1; 382:1; 387:1; 391:1; 394:1; 396:1; 404:1
- `src/composing/analysis/section/sectioncadencedetection.cpp` (1): 148:1
- `src/composing/analysis/vocabulary/harmonicvocabulary.cpp` (68): 35:1; 41:1; 45:1; 138:1; 153:1; 154:1; 155:1; 156:1; 157:1; 158:1; 178:1; 190:1; 193:1; 195:1; 196:1; 196:2; 196:3; 196:4; 196:5; 196:6; 196:7; 196:8; 200:1; 201:1; 201:2; 201:3; 201:4; 201:5; 201:6; 201:7; 377:1; 380:1; 381:1; 382:1; 385:1; 386:1; 400:1; 425:1; 431:1; 451:1; 468:1; 473:1; 478:1; 487:1; 492:1; 516:1; 520:1; 532:1; 537:1; 553:1; 554:1; 555:1; 556:1; 557:1; 559:1; 560:1; 562:1; 563:1; 564:1; 565:1; 567:1; 568:1; 582:1; 587:1; 591:1; 593:1; 595:1; 598:1
- `src/notation/internal/notationcomposingbridge.cpp` (8): 1239:1; 1246:1; 1259:1; 1260:1; 1261:1; 1267:1; 1271:1; 1324:1
- `src/notation/internal/notationimplodebridge.cpp` (18): 596:1; 598:1; 606:1; 608:1; 613:1; 616:1; 725:1; 730:1; 742:1; 756:1; 757:1; 766:1; 767:1; 1084:1 (pred MIXED); 1091:1 (pred ALWAYS-FALSE); 1096:1 (pred ALWAYS-FALSE); 1207:1; 1210:1

**Population B (the 23 large scores; 11 run, 12 skipped), ALWAYS-TRUE (48 rows)** — each entry `line:n` `evaluated/true/false` ; `(pred X)` marks a prediction other than ALWAYS-TRUE

- `src/composing/analysis/joint/jointdecoder.cpp` (1): 199:1 1398/1398/0
- `src/composing/analysis/joint/jointnotationrecord.cpp` (4): 185:1 55/55/0; 201:1 55/55/0; 221:1 19460/19460/0; 250:1 19460/19460/0
- `src/composing/analysis/joint/jointprimitives.cpp` (3): 312:1 47430/47430/0; 385:1 845127/845127/0 (pred MIXED); 399:1 15631/15631/0
- `src/composing/analysis/section/sectioncadencedetection.cpp` (2): 134:1 250/250/0; 258:1 345/345/0
- `src/composing/analysis/section/sectionrecordadapter.cpp` (4): 208:1 803297/803297/0; 242:1 7799/7799/0; 248:1 7799/7799/0; 302:1 7799/7799/0
- `src/notation/internal/notationcomposingbridge.cpp` (12): 1110:1 5/5/0; 1125:1 127/127/0; 1168:1 127/127/0; 1179:1 3610/3610/0; 1200:1 3610/3610/0; 1207:1 3610/3610/0; 1209:1 3610/3610/0; 1222:1 3610/3610/0; 1277:1 45543/45543/0; 1286:1 45543/45543/0; 1344:1 5/5/0; 1481:1 11/11/0
- `src/notation/internal/notationimplodebridge.cpp` (22): 588:1 12393/12393/0; 644:1 12393/12393/0; 713:1 2468/2468/0; 792:1 2468/2468/0; 815:1 2468/2468/0; 845:1 5/5/0; 848:1 5/5/0; 851:1 5/5/0; 897:1 97/97/0; 934:1 113/113/0; 968:1 3/3/0 (pred MIXED); 974:1 23/23/0; 1042:1 103/103/0; 1131:1 3425/3425/0; 1154:1 3425/3425/0; 1184:1 3425/3425/0; 1192:1 3187/3187/0; 1197:1 3187/3187/0; 1215:1 3187/3187/0; 1282:1 702/702/0; 1317:1 5/5/0; 1367:1 8/8/0

**Population B (the 23 large scores; 11 run, 12 skipped), ALWAYS-FALSE (39 rows)** — each entry `line:n` `evaluated/true/false` ; `(pred X)` marks a prediction other than ALWAYS-FALSE

- `src/composing/analysis/joint/jointdecoder.cpp` (1): 193:1 4194/0/4194
- `src/composing/analysis/joint/jointnotationrecord.cpp` (1): 75:1 55/0/55 (pred DEAD)
- `src/composing/analysis/joint/jointprimitives.cpp` (6): 365:1 501181/0/501181; 370:1 955319/0/955319; 372:1 955319/0/955319; 391:1 822757/0/822757; 406:1 799327/0/799327; 416:1 47430/0/47430
- `src/composing/analysis/joint/jointrender.cpp` (1): 51:1 19460/0/19460
- `src/composing/analysis/section/sectioncadencedetection.cpp` (3): 68:1 10/0/10; 142:1 10/0/10; 164:1 5/0/5
- `src/composing/analysis/section/sectionrecordadapter.cpp` (1): 194:1 7799/0/7799
- `src/notation/internal/notationcomposingbridge.cpp` (8): 1078:1 5/0/5; 1081:1 5/0/5; 1185:1 3610/0/3610; 1230:1 3610/0/3610; 1295:1 45543/0/45543; 1313:1 3610/0/3610; 1351:1 125/0/125; 1365:1 345/0/345
- `src/notation/internal/notationimplodebridge.cpp` (18): 556:1 5/0/5; 566:1 5/0/5; 629:1 12393/0/12393; 634:1 12393/0/12393; 651:1 5/0/5; 715:1 2468/0/2468; 804:1 2468/0/2468; 808:1 2468/0/2468; 832:1 113/0/113; 907:1 194/0/194; 1105:1 3425/0/3425; 1116:1 3425/0/3425 (pred MIXED); 1121:1 3425/0/3425; 1155:1 3425/0/3425; 1188:1 3187/0/3187; 1219:1 3187/0/3187; 1322:1 125/0/125; 1364:1 8/0/8

**Rows dead on one population and live on the other**

- src/composing/analysis/section/sectioncadencedetection.cpp:148:branches:1 | A ALWAYS-TRUE (6, 6, 0) | B DEAD (0, 0, 0)
- src/notation/internal/notationimplodebridge.cpp:596:branches:1 | A ALWAYS-TRUE (6, 6, 0) | B DEAD (0, 0, 0)
- src/notation/internal/notationimplodebridge.cpp:598:branches:1 | A ALWAYS-TRUE (6, 6, 0) | B DEAD (0, 0, 0)
- src/notation/internal/notationimplodebridge.cpp:968:branches:1 | A DEAD (0, 0, 0) | B ALWAYS-TRUE (3, 3, 0)
- src/notation/internal/notationimplodebridge.cpp:1364:branches:1 | A DEAD (0, 0, 0) | B ALWAYS-FALSE (8, 0, 8)
- src/notation/internal/notationimplodebridge.cpp:1367:branches:1 | A DEAD (0, 0, 0) | B ALWAYS-TRUE (8, 8, 0)

**Rows whose outcome differs from their prediction** (address; population; prediction; outcome; evaluated/true/false)

- src/composing/analysis/joint/jointnotationrecord.cpp:75:branches:1 | A | DEAD | ALWAYS-FALSE | 10/0/10
- src/composing/analysis/joint/jointnotationrecord.cpp:82:branches:1 | A | DEAD | ALWAYS-FALSE | 10/0/10
- src/composing/analysis/joint/jointnotationrecord.cpp:85:branches:1 | A | DEAD | ALWAYS-TRUE | 10/10/0
- src/composing/analysis/joint/jointnotationrecord.cpp:228:branches:1 | A | ALWAYS-TRUE | MIXED | 72815/72805/10
- src/composing/analysis/joint/jointnotationrecord.cpp:253:branches:1 | A | ALWAYS-FALSE | MIXED | 72815/10/72805
- src/composing/analysis/joint/jointprimitives.cpp:321:branches:1 | A | ALWAYS-FALSE | MIXED | 103690/120/103570
- src/notation/internal/notationimplodebridge.cpp:588:branches:1 | A | ALWAYS-TRUE | MIXED | 29509/29503/6
- src/notation/internal/notationimplodebridge.cpp:596:branches:1 | A | DEAD | ALWAYS-TRUE | 6/6/0
- src/notation/internal/notationimplodebridge.cpp:598:branches:1 | A | DEAD | ALWAYS-TRUE | 6/6/0
- src/notation/internal/notationimplodebridge.cpp:644:branches:1 | A | ALWAYS-TRUE | MIXED | 29509/29503/6
- src/notation/internal/notationimplodebridge.cpp:965:branches:1 | A | MIXED | ALWAYS-FALSE | 193/0/193
- src/notation/internal/notationimplodebridge.cpp:968:branches:1 | A | MIXED | DEAD | 0/0/0
- src/notation/internal/notationimplodebridge.cpp:974:branches:1 | A | ALWAYS-TRUE | MIXED | 7/3/4
- src/notation/internal/notationimplodebridge.cpp:977:branches:1 | A | MIXED | ALWAYS-TRUE | 3/3/0
- src/notation/internal/notationimplodebridge.cpp:1084:branches:1 | A | MIXED | DEAD | 0/0/0
- src/notation/internal/notationimplodebridge.cpp:1091:branches:1 | A | ALWAYS-FALSE | DEAD | 0/0/0
- src/notation/internal/notationimplodebridge.cpp:1096:branches:1 | A | ALWAYS-FALSE | DEAD | 0/0/0
- src/notation/internal/notationimplodebridge.cpp:1116:branches:1 | A | MIXED | ALWAYS-FALSE | 15036/0/15036
- src/notation/internal/notationimplodebridge.cpp:1197:branches:1 | A | ALWAYS-TRUE | MIXED | 15017/15011/6
- src/notation/internal/notationimplodebridge.cpp:1215:branches:1 | A | ALWAYS-TRUE | MIXED | 15017/15011/6
- src/composing/analysis/joint/jointnotationrecord.cpp:75:branches:1 | B | DEAD | ALWAYS-FALSE | 55/0/55
- src/composing/analysis/joint/jointnotationrecord.cpp:82:branches:1 | B | DEAD | MIXED | 55/10/45
- src/composing/analysis/joint/jointnotationrecord.cpp:85:branches:1 | B | DEAD | MIXED | 45/40/5
- src/composing/analysis/joint/jointnotationrecord.cpp:228:branches:1 | B | ALWAYS-TRUE | MIXED | 19460/19405/55
- src/composing/analysis/joint/jointnotationrecord.cpp:253:branches:1 | B | ALWAYS-FALSE | MIXED | 19460/55/19405
- src/composing/analysis/joint/jointprimitives.cpp:318:branches:1 | B | ALWAYS-FALSE | MIXED | 47430/275/47155
- src/composing/analysis/joint/jointprimitives.cpp:385:branches:1 | B | MIXED | ALWAYS-TRUE | 845127/845127/0
- src/notation/internal/notationimplodebridge.cpp:968:branches:1 | B | MIXED | ALWAYS-TRUE | 3/3/0
- src/notation/internal/notationimplodebridge.cpp:1084:branches:1 | B | MIXED | DEAD | 0/0/0
- src/notation/internal/notationimplodebridge.cpp:1091:branches:1 | B | ALWAYS-FALSE | DEAD | 0/0/0
- src/notation/internal/notationimplodebridge.cpp:1096:branches:1 | B | ALWAYS-FALSE | DEAD | 0/0/0
- src/notation/internal/notationimplodebridge.cpp:1116:branches:1 | B | MIXED | ALWAYS-FALSE | 3425/0/3425

Missed predictions: 32 (A and B together).

**Scores not run in full**

- B bach-mass-in-b-minor-bwv-232-part-1.mscz — events 11196, skipped: events 11196 exceed the 4000-event cap: every path decodes the whole score
- B bach-the-art-of-the-fugue.mscz — events 20430, skipped: events 20430 exceed the 4000-event cap: every path decodes the whole score
- B beethoven-ludwig-van-symphony-no-7-op-92-i-poco-sostenuto.mscz — events 4948, skipped: events 4948 exceed the 4000-event cap: every path decodes the whole score
- B beethoven-symphony-no-9-op-125.mscz — events 15067, skipped: events 15067 exceed the 4000-event cap: every path decodes the whole score
- B dvorak-cello-concerto-in-b-minor-mvt-1.mscz — events 4084, skipped: events 4084 exceed the 4000-event cap: every path decodes the whole score
- B faure-piano-quintet-no-2-op-115.mscz — events 9745, skipped: events 9745 exceed the 4000-event cap: every path decodes the whole score
- B gluck-iphigenie-en-aulide-vocal-score.mscz — events 29677, skipped: events 29677 exceed the 4000-event cap: every path decodes the whole score
- B holst-the-planets-op-32.mscz — events 11336, skipped: events 11336 exceed the 4000-event cap: every path decodes the whole score
- B mozart-symphony-no-41-jupiter-k-551.mscz — events 6811, skipped: events 6811 exceed the 4000-event cap: every path decodes the whole score
- B mozart-symphony-no-41-jupiter.mscz — events 6811, skipped: events 6811 exceed the 4000-event cap: every path decodes the whole score
- B string-quartet-in-d-minor-d-810-death-and-the-maiden-franz-schubert.mscz — events 9120, skipped: events 9120 exceed the 4000-event cap: every path decodes the whole score
- B symphony-no9-op125-ludwig-van-beethoven-beethoven-symphony-no-9-op-125-arranged-bu-andrew-moranty-credit-to-openscore.mscz — events 15067, skipped: events 15067 exceed the 4000-event cap: every path decodes the whole score

Load-failed scores: 0. Full runs with a note: 0.

## 9. Facts noted while reading the outcome lists (no judgement; the meaning is the Cowork side's)

- **193 of the 220 rows dead on both populations are five whole files**: `functioncadence.cpp` (62), `harmonicvocabulary.cpp`
  (68), `progressionrecognizer.cpp` (32), `groupinglayer.cpp` (24), `functionmodulation.cpp` (7), each dead on A and on B
  (as predicted). The rest of the 220: `notationcomposingbridge.cpp` 8 (the legacy-arm lines, 1324), the implode bridge 19
  on A and 18 on B (the legacy-arm lines 1207, 1210, the tuplet-clearing lines 725 to 767, the fallback region lines 606,
  608, 613, 616, and others), and on B `sectioncadencedetection.cpp:148`.
- **Rows dead on one population and live on the other: 6.** `sectioncadencedetection.cpp:148` (A 6/6/0, B dead);
  `notationimplodebridge.cpp:596` and `:598` (A 6/6/0, B dead: the region-lookup fallback is reached on A six times and
  on B never); `:968` (A dead, B 3/3/0); `:1364` and `:1367` (A dead, B 8/0/8 and 8/8/0).
- **The region lookup of the implode bridge**: line 588 is 29,503 true and 6 false on A (29,509 evaluated) and 12,393 true,
  0 false on B; line 644 is the same on A and 12,393 always-true on B. The 6 false evaluations on A are the same 6
  that reach 596 and 598 (both true).
- **The augmented-sixth sub-type** (`jointnotationrecord.cpp:75`, `:82`, `:85`) was predicted dead on both populations.
  It was reached: on A 10 times (75 and 82 always false, 85 always true); on B 55 times at 75 (always false), 55 at 82
  (10 true) and 45 at 85 (40 true). Line 253 (the AugSixth commit test) is mixed on both (A 10 true of 72,815; B 55 of
  19,460), and 228 is mixed on both (A 10 false, B 55 false).
- **`jointprimitives.cpp`**: 318 is mixed on B (275 true of 47,430) and always false on A (103,690); 321 (the case-11
  label) is mixed on A (120 true of 103,690); 385 is always true on B (845,127 of 845,127) and mixed on A. The
  `jointprimitives.cpp` lines 365, 370, 372, 391, 406, 416 are always false on both populations; 399 always true on both.
- **The implode bridge's rootless-class and key-modulation lines**: 1084, 1091 and 1096 (predicted mixed or always false)
  are dead on both populations; 1116 is always false on both (15,036 on A, 3,425 on B); 965 is always false on A
  (193 evaluations); 977 is always true on A (3 evaluations); 968 is dead on A and always true on B (3 evaluations).
- **`jointdecoder.cpp:193`** is always false on both (A 127,961; B 4,194) and `:199` always true on both (A 42,647; B
  1,398). **`sectionrecordadapter.cpp:194`** is always false on both and `:208`, `:242`, `:248`, `:302` always true on
  both. **`jointrender.cpp:51`** is always false on both (A 72,815; B 19,460).
- **The two missed rows** (`jointrender.cpp:81:branches:4`, `:83:branches:2`) were counted: they are MIXED on both
  populations (they are not in the lists above, which hold the non-MIXED rows only).
- **Cost:** the first Brandenburg score (3,129 events) took 1,404,981 ms through the four decodes of the three paths in the
  smoke run; the 8-way sweep ran 51 minutes from start to end (the longest shard 3,072 s), against 12,785 s for the
  second portion's one-process sweep over fewer paths.

## 10. The two missed rows' verdicts (piece V)

Written blind, as the blind pass's rubric (§4 of the third portion's blind dispatch), from the landing commit's code.
Rows copied unchanged into `tools/audit/specaudit/p4_portion3/gap_verdicts.csv` (committed in the freeze commit).

| Row | Verdict | Tag check | Disagreement | Findings |
|---|---|---|---|---|
| `src/composing/analysis/joint/jointrender.cpp:81:branches:4` (`bassRole == "root"`, seventh chord, gives `7`) | FACT | CONFIRMED | CODE-WRONG | G-3-1; G-3-2 |
| `src/composing/analysis/joint/jointrender.cpp:83:branches:2` (`bassRole == "third"`, triad, gives `6`) | FACT | CONFIRMED | CODE-WRONG | G-3-1; G-3-2 |

Piece V's `gap_findings.md` text, in full:

**G-3-1** — kind `DISAGREEMENT`; five_way `CODE-WRONG`. Where: `jointrender.cpp:81`, `:83`, `jointnotationrecord.cpp:251`.
The figure conditions `bassRole == "root"` (line 81, with `hasSeventh`) and `bassRole == "third"` (line 83, without it)
test a role that is not L2's figure. The only caller, `jointnotationrecord.cpp:251`, passes `bassFactorRole(info,
firstBass)`, where `firstBass` is `piece.evBass[s.i]`: the lowest sounding pitch class of the segment's first event,
matched against the chord's factors. The joint decoder publishes no figure that could be passed instead. Its vocabulary
is built from `classFromKey(k).inversionFree()` (`jointdecoder.cpp:248` and `:260`; `LabelClass::inversionFree` sets the
inversion to `""`, `labelclass.cpp:50`). So `SegmentSummary::inversion`, copied verbatim into `RecordSegment::inversion`,
is empty, and the figure inside the published `romanNumeral` is decided at L3 by reading the notes. This disagrees with
L2-S28 (*"the chord member the reading takes as the span's structural bass, which is not necessarily the lowest pitch
sounding at the span's first slice"*; defense: *"So 'the bass at the first event' is wrong as a rule"*), with L3-S4 (*"It
is the structural bass, not the lowest sounding pitch of any slice"*; falsifier: *"falsified if the published bass note
is the lowest sounding pitch rather than the member L2's figure names"*), and with the L3 charter of `FRAMEWORK.md` §5
(*"It may not consume anything L2 did not publish, and it may not revise L2"*; the chord's figure is in L2's *Publishes*
list). In an arpeggiated or Alberti span, the case L2-S28 and L3-S4 name, the first event's lowest pitch can be a member
other than the structural bass, and these branches then publish the wrong figure (7 or 6) or none. The proposed class
is CODE-WRONG at these rows. The repair needs a figure decided at L2, which the joint estimator lacks, and that absence
belongs to L2's portion. The blind pass's line for the function (`jointrender.cpp:59:functions:1`) names the same matter
as F-3-5 ("takes its figure from a sounding bass rather than L2's figure"); the branch neighbors `81:branches:1` to `:3`
and `83:branches:1` carry `NONE` for the same condition chain. The adjudication can merge this finding with F-3-5 and
decide whether those neighbors should carry it.

**G-3-2** — kind `ABSENT`; five_way `MISSING`. Where: `jointrender.cpp:81`, `:83`. L3-S25 makes the span figure *"the
spelled intervals above the structural bass"*. L3-S27 makes *"The full figure (every spelled interval of L3-S25)"* the
published fact, with an abbreviated figure only *"a view of it under a declared convention"*, and its falsifier reads
*"falsified if L3 publishes only an abbreviated figure"*. These two branches write only the short forms `7` (for 7/5/3)
and `6` (for 6/3), and the root-position triad's 5/3 is written as nothing. All of them are bare numbers, without the
spelled intervals or the accidentals of L3-S26, and they reach the record only inside the `romanNumeral` string.
`RecordSegment` has no figure field (`jointnotationrecord.h`, the struct read whole), and Grep over `src/composing/` at
the landing commit for `figuredbass`, `figured bass` and `fullFigure` (case ignored, tests excluded) finds nothing. So
the full figure that L3-S27 requires is missing entirely. The proposed class is MISSING, as an `ABSENT` finding: the
rows' `disagreement` column carries G-3-1's class, not this one. A remark for the adjudication: L3-S25's own list writes
triads in full (5/3, 6/3, 6/4) but sevenths in short form (7, 6/5, 4/3, 4/2). By that list alone, `7` could pass for a
full figure; L3-S27's *"every spelled interval"* reads it as 7/5/3. The adjudication may want to check whether this
absence is already recorded at a row of the L3 figured bass elsewhere in the portion.

Three things piece V noted outside its rows (not findings of this run): (1) the blind pass's line for
`jointrender.cpp:59:functions:1` says `romanNumeral` has "no reader in src outside tests", but at the landing commit it is
read in production on the record arm at `notationcomposingbridge.cpp:1209` and `notationimplodebridge.cpp:1198` (piece
V's `consumers` column names both); (2) the role-to-figure map exists twice — `roleFigures` at `jointadapter.cpp:65-79`
holds the same map as the branches at lines 81 and 83, with the seventh role giving `{"2","4/2"}` there and `4/2` in the
render (a principle-6 matter; the rubric has no finding kind for it on a premise row, so none was recorded); (3) it
created and deleted two scratchpad helper files.

## 11. Act 6 — the counter removed

`git revert --no-edit 9da41d9450…` → `c86eb38edc…` (17 files changed, 400 insertions, 968 deletions — the instrument's
mirror; `src/composing/analysis/auditfirecounter.h` deleted), pushed. `git diff 1cc4716fb4746a1c3b540d7c325f1ef33118e786
HEAD -- src/` written to a scratchpad file: **empty (0 bytes)**. `git ls-files -m -- src/` and `-o --exclude-standard --
src/` list nothing. Rebuilt both targets: `ninja-exit:0`. Runs (composing once, snapshots as 8 shards): `composing_tests.exe`
`[  PASSED  ] 1186 tests.`; the snapshot shards `2, 2, 1, 2, 2, 2, 1, 1` passed (sum **13**), 1 skipped, every one `exit:0` —
check 8's pass lines.

## 12. What did not happen

No row but the two missed ones was judged and no verdict changed; nothing was fixed or tuned; no constant, behaviour or
golden changed (`--update-goldens` was never run); nothing under `tools/corpus/` or `tools/robust_stop/` was touched; no
other tool, specification or record was edited; `STATUS.md` was not updated; no open-items row or register entry was
written. The tuning path and the batch tool were not driven. `tools/audit/claude_md_finer_archive.json` and every path
modified or untracked at the start and not named by the instruction was left unstaged. No running build or measurement
was stopped. `src/` is as at the start commit. The predictions table was not changed after its commit, and no table was
changed after the freeze commit. No subagent was redone. The deviations from the instruction's letter: the build route
through `vcvars64.bat` (check 8); the `static_cast<bool>` wrap at `functionmodulation.cpp:153` (named by the
instruction) and the two initializer-form `if`s (`notationimplodebridge.cpp:1197`, `notationcomposingbridge.cpp:1207`);
the test file's three includes added after the first build refused (section 4); the first act-3 snapshot proof was run in
parallel with the smoke run as the instruction says, so its wall times are not a measure of either alone. The report's
own hash is not asked of it.
