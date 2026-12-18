# CC report — P4 over the audit's second portion: fire counts of its 560 branches on the Bach chorales and the large scores

> Report for `records/cc/instructions/cc_instruction_audit_p4_portion2_2026_12_18.md`, written by Claude Code on
> Sonnet 5.5 (`claude-sonnet-5-5`), as the instruction's banner addresses. No subagent was used.
> Written for: the Cowork side, which reads the meaning of each count.

## 1. Start, environment and the first checks

- **Start time:** `2026-12-18 15:37:58` local (the first command's `date`). **Python:** `Python 3.14.3`.
- **Check 1 (banner):** PASS — the banner records a fresh reader's check, RECORDED 2026-12-18.
- **Check 2:** PASS — `git rev-parse HEAD` and `origin/master` both `80119c39dd42a456dcf022ad96f0e11d300bc45c`;
  `git remote -v` shows `upstream ... disabled (push)`.
- **Check 3:** PASS — `size_cap_check.py` exit 0 (`SIZE CAPS: PASS`); `upstream_push_disabled_check.py` exit 0
  (`DISABLED: every pushurl of the remote "upstream" is "disabled".`).
- **Check 4:** `git hash-object -w` on the instruction gave **`8c6db4772016cea780ecd67395abd9109854a129`**.
- **Check 5:** PASS — `progress.md` f25e2adb80…, `gap_adjudication_2026_12_18.md` aacfd4acfb…,
  `p4_check_portion2.py` bc764c2b63…; each in the stated state.
- **Check 6:** PASS — `git ls-files -m -- src/` and `-o --exclude-standard -- src/` listed nothing;
  `tools/audit/specaudit/p4_portion2/` did not exist; the chorale folder and `tools/extra scores/large/` hold the
  scores the sweep read (361 chorales and 23 large scores: `scores.csv` has 361 and 23 lines, and the check script's
  count of scores per population passed).
- **Check 7:** PASS. `ninja composing_tests pipeline_snapshot_tests` (through a scratch `.bat` calling `vcvars64.bat`,
  as the first portion's run found necessary) reported `ninja: no work to do.`.
  - `composing_tests.exe`: `[  PASSED  ] 1186 tests.` (`YOU HAVE 2 DISABLED TESTS`)
  - `pipeline_snapshot_tests.exe` (one unsharded process, 15:40:25 to 16:49:30): `[  PASSED  ] 13 tests.` with
    `[  SKIPPED ] 1 test` (`PipelineDivergenceCObservation.GenerateReport`) and `YOU HAVE 8 DISABLED TESTS`.

## 2. The settings of act 3 (read back by the sweep)

The sweep set the composing configuration before any score and printed `[p4] setting useJointNotationRecord=1
useRegionalAccumulation=1 minimumDisplayDurationBeats=0.5`: `setUseJointNotationRecord(true)` (default true),
`setUseRegionalAccumulation(true)` (default true), `setMinimumDisplayDurationBeats(0.5)` (default 0.5), the three
defaults `composingconfiguration.cpp` declares. Read in the code, these are the only settings the record arm of the
two in-app paths reads: `useJointNotationRecord` (both entry points), `minimumDisplayDurationBeats` (the annotation
path). `useRegionalAccumulation` is not read by the record arm (the legacy path reads it); it was set because the
instruction names it. The status-bar text settings (`showKeyModeInStatusBar` and the like) are read by the status-bar
formatting function, which the driver does not call.

## 3. The five commits

| Act | Commit | Subject |
|---|---|---|
| 1 — landing | `dfbad2a6b78e1bcd7f0f251b3ec857159bf45849` | record: the gap run's adjudication, the progress file, and the second portion's P4 check script and dispatch |
| 2 — predictions | `c1bc06a970e69388751b7cf112e1ceb5c3c33e9a` | audit: P4 predictions for the second portion's 560 branches, written before any count |
| 3 — instrument | `bdb4e48afbcb7f063d516d6ee9d58523ea90623d` | audit: default-off P4 fire counter on the second portion's 560 branches and its DISABLED sweep test; removed again at the end of this run |
| 5 — freeze | `010f5694dc364c8cd8c445a4ad7a9e0ed7969bc9` | audit: P4 fire counts of the second portion's 560 branches on the Bach chorales and the large scores, frozen |
| 6 — revert | `c58ba5c461209da70a669de421def0c8a8440279` | Revert of the instrument commit (`git revert --no-edit`) |

Each was pushed; `HEAD` equalled `origin/master` after each. Act 1 staged exactly the four paths (`git diff --cached
--stat`: 4 files, 3 new). **The instrument commit `bdb4e48afb` is the one-cherry-pick re-add.** The report commit follows
the table in the log.

## 4. The instrument (act 3)

- `src/composing/analysis/auditfirecounter.h` is the first portion's header, unchanged (its blob
  `2b5c5c4453257f26940dbbefd6f849e0e2ae38a1` equals that at `39ae85235d`).
- **560 wraps** were applied by a scratch script that reads the row list and finds each tested expression, not typed
  by hand (the script is in the session scratchpad, not in the repository). 26 files, 26 includes
  (`composing/analysis/auditfirecounter.h`, after each file's last `#include`). Per file the fire calls equal the rows.
  Instrument commit: 28 files, 1,027 insertions, 526 deletions.
- **`switch` rows (6) and `case` rows (47):** as the instruction's rule: `const auto auditSwitchValue = <expr>;`, the
  switch row `fire(addr, true)`, each case row `fire(addr, auditSwitchValue == <label>)`, then `switch
  (auditSwitchValue)`. `constexpr` was dropped from `keyModeIsMajor` in the instrument commit only; no constant
  expression needed it, so no STOP.
- **No row was wrapped by its `context`:** every branch row's tested condition is on its line, or, where the `?` begins
  its line, on the lines above (wrapped whole, the call spanning the lines): `regiontonecollector.cpp:367`,
  `regiontoneprimitives.cpp:356`, `tonicizationlabeler.cpp:156`, `jointdecoder.cpp:677`,
  `sectionrecordadapter.cpp:278` and `:302` (n=1), `notationcomposingbridge.cpp:1481`. An `if` with an initializer
  (`functionrelationallabel.cpp:324, 327, 330, 333`) wraps the condition after the `;`.
- **One deviation from "wrap the tested expression once":** `forwardoverride.cpp:87` is wrapped as
  `fire(addr, static_cast<bool>(reread))`, because `reread` is a `std::function` and the first build failed with
  `cannot convert argument 2 from 'const std::function<void (int)>' to 'bool'`. Every other wrap compiled as written.
- `TEST(AuditPortion2Fire, DISABLED_Sweep)` in `pipeline_snapshot_tests.cpp` (plus includes `<map>`, `<set>` and the
  counter header). It printed `[p4] branch rows read: 560`.
- **The proof:** build `ninja-exit:0` (the first attempt was stopped by the `std::function` error above; the second
  built clean, no new warning). With the counter compiled in and off: `composing_tests.exe` `[  PASSED  ] 1186
  tests.`; `pipeline_snapshot_tests.exe` (one unsharded process, 17:12:37 to 18:30) `[  PASSED  ] 13 tests.`, 1 skipped,
  `YOU HAVE 9 DISABLED TESTS` (8 plus the new one, as the instruction says). No golden path changed
  (`tools/audit/changed_paths.py` listed no path under `src/notation/tests/pipeline_snapshot_tests/snapshots/`).

## 5. The count (act 4) and the sweep

`pipeline_snapshot_tests.exe --gtest_also_run_disabled_tests --gtest_filter='*AuditPortion2Fire*'` ran from 18:31:13 to
22:04:19 (`[p4] sweep seconds: 12785`), unstopped; `[  PASSED  ] 1 test.` It wrote `fires.csv` and `scores.csv`.
All 361 chorales ran **full** (about 20 s each). Of the 23 large scores, 11 ran full and 12 were **skipped** (events
over 4,000, listed in section 7). **No score failed to load and nothing crashed.** The status-bar calls were at the
first ChordRest tick of the first measure, of the measure number `(n+1)/2` (the middle) and of the last measure.
The status-bar function was called as `analyzeHarmonicContextAtTick(score, tick)`, with its default arguments.

## 6. The check script (act 5), verbatim

`python -I records/cowork/audit_p4/p4_check_portion2.py --repo . --instrument bdb4e48afb --predictions c1bc06a970
--out tools/audit/specaudit/p4_portion2` — exit 0, first run:

```
population A: scores 361 (full 361); DEAD 246, ALWAYS-TRUE 53, ALWAYS-FALSE 84, MIXED 177; predictions met 525 of 560
population B: scores 23 (full 11, skipped 12); DEAD 246, ALWAYS-TRUE 52, ALWAYS-FALSE 76, MIXED 186; predictions met 522 of 560
rows 560, sites 560, counts 1120, predictions 1120, problems 0
```

`sites.csv` was generated by the instrumenting script (the line carrying each id at the working tree, the same as at
the instrument commit), not typed.

## 7. The rows by outcome, with their predictions

Generated by a scratch script from the freeze commit's `fires.csv` and `scores.csv` and the predictions commit's
`predictions.csv` (`git show <commit>:<path>`), not transcribed by hand. MIXED rows are not listed (177 on A, 186 on B).

**Population A, DEAD (246 rows)** — each entry `line:n evaluated/true/false`; `(pred X)` marks a prediction other than DEAD

- `src/composing/analysis/chord/chordslicedecoder.cpp` (16): 685:1; 1328:1; 1338:1; 1347:1; 1349:1; 1353:1; 1365:1; 1369:1; 1394:1; 1396:1; 1402:1; 1408:1; 1418:1; 1419:1; 1421:1; 1422:1
- `src/composing/analysis/engravingbridge/regiontonecollector.cpp` (18): 115:1; 121:1; 124:1; 130:1; 135:1; 138:1; 165:1; 167:1; 184:1; 188:1; 199:1; 202:1; 277:1; 280:1; 320:1; 327:1; 336:1; 361:1
- `src/composing/analysis/engravingbridge/regiontoneprimitives.cpp` (18): 297:1; 315:1; 320:1; 323:1; 327:1; 335:1; 340:1; 356:1; 360:1; 382:1; 401:1; 406:1; 409:1; 413:1; 417:1; 425:1; 430:1; 441:1
- `src/composing/analysis/engravingbridge/spellingview.cpp` (6): 38:1; 47:1; 59:1; 64:1; 66:1; 72:1
- `src/composing/analysis/function/forwardoverride.cpp` (7): 32:1; 34:1; 61:1; 64:1; 74:1; 77:1; 87:1
- `src/composing/analysis/function/functionprogression.cpp` (5): 148:1; 165:1; 169:1; 179:1; 183:1
- `src/composing/analysis/function/functionrelationallabel.cpp` (31): 78:1; 84:1; 89:1; 93:1; 96:1; 115:1; 118:1; 123:1; 142:1; 145:1; 169:1; 170:1; 171:1; 172:1; 173:1; 174:1; 189:1; 194:1; 196:1; 199:1; 203:1; 218:1; 244:1; 275:1; 282:1; 296:1; 307:1; 324:1; 327:1; 330:1; 333:1
- `src/composing/analysis/function/functionresolver.cpp` (80): 74:1; 79:1; 97:1; 100:1; 103:1; 117:1; 118:1; 118:2; 119:1; 119:2; 120:1; 120:2; 127:1; 140:1; 173:1; 174:1; 200:1; 204:1; 209:1; 210:1; 215:1; 216:1; 217:1; 224:1; 225:1; 231:1; 232:1; 237:1; 238:1; 245:1; 246:1; 251:1; 252:1; 260:1; 261:1; 268:1; 269:1; 270:1; 277:1; 278:1; 284:1; 292:1; 296:1; 303:1; 313:1; 315:1; 321:1; 330:1; 337:1; 343:1; 389:1; 393:1; 404:1; 412:1; 413:1; 425:1; 428:1; 436:1; 440:1; 446:1; 451:1; 468:1; 493:1; 518:1; 548:1; 567:1; 570:1; 573:1; 576:1; 580:1; 583:1; 599:1; 620:1; 630:1; 635:1; 637:1; 642:1; 655:1; 665:1; 667:1
- `src/composing/analysis/function/tonicizationlabeler.cpp` (18): 46:1; 52:1; 70:1; 79:1; 92:1; 97:1; 102:1; 113:1; 120:1; 123:1; 127:1; 131:1; 137:1; 148:1; 150:1; 156:1; 158:1; 163:1
- `src/composing/analysis/harmony/harmonicsegmenter.cpp` (1): 944:1
- `src/composing/analysis/joint/jointadapter.cpp` (6): 140:1; 147:1; 153:1; 277:1; 432:1; 496:1 (pred ALWAYS-TRUE)
- `src/composing/analysis/joint/jointprimitives.cpp` (5): 257:1; 463:1; 466:1; 469:1; 473:1
- `src/composing/analysis/joint/jointtables.cpp` (3): 61:1; 67:1; 195:1
- `src/composing/analysis/joint/jointweights.cpp` (1): 57:1
- `src/composing/analysis/key/keymodeanalyzer.h` (10): 61:1; 62:1; 63:1; 64:1; 65:1; 66:1; 67:1; 68:1; 69:1; 70:1
- `src/composing/analysis/key/keymodesequence.cpp` (1): 429:1
- `src/composing/analysis/key/keyresolver.cpp` (1): 198:1
- `src/composing/analysis/region/sparsechordrefinement.cpp` (12): 40:1; 49:1; 52:1; 55:1; 58:1; 61:1; 64:1; 98:1; 192:1; 205:1; 211:1; 216:1
- `src/notation/internal/notationcomposingbridge.cpp` (7): 746:1; 1419:1; 1429:1; 1430:1; 1432:1; 1433:1; 1517:1

**Population A, ALWAYS-TRUE (53 rows)** — each entry `line:n evaluated/true/false`; `(pred X)` marks a prediction other than ALWAYS-TRUE

- `src/composing/analysis/chord/analysisutils.h` (1): 48:1 1559/1559/0
- `src/composing/analysis/engravingbridge/regiontonecollector.cpp` (4): 65:1 14563/14563/0; 229:1 82941/82941/0; 317:1 14563/14563/0; 367:1 14563/14563/0
- `src/composing/analysis/joint/jointadapter.cpp` (14): 40:1 4080087500/4080087500/0; 78:1 106118024/106118024/0; 126:1 1444/1444/0; 222:1 88052/88052/0; 253:1 2131283980/2131283980/0; 276:1 1494512/1494512/0; 303:1 1494512/1494512/0 (pred DEAD); 319:1 69636948/69636948/0; 381:1 1853763636/1853763636/0; 387:1 124921220/124921220/0 (pred MIXED); 391:1 2226024888/2226024888/0; 424:1 640110836/640110836/0; 425:1 640110836/640110836/0; 490:1 227005184/227005184/0 (pred MIXED)
- `src/composing/analysis/joint/jointdecoder.cpp` (10): 136:1 337556/337556/0; 199:1 33543/33543/0; 262:1 1444/1444/0; 272:1 2490394760/2490394760/0; 376:1 1018844/1018844/0; 463:1 7456256/7456256/0; 493:1 58252/58252/0; 552:1 1444/1444/0; 666:1 69636948/69636948/0; 787:1 747256/747256/0
- `src/composing/analysis/joint/jointprimitives.cpp` (9): 53:1 16458639/16458639/0 (pred MIXED); 150:1 9629532/9629532/0; 151:1 9629532/9629532/0; 152:1 9629532/9629532/0; 550:1 2069623488/2069623488/0; 559:1 2052216128/2052216128/0; 574:1 298908/298908/0 (pred DEAD); 587:1 9799352/9799352/0 (pred MIXED); 619:1 7782420/7782420/0
- `src/composing/analysis/joint/jointweights.cpp` (1): 44:1 411770096/411770096/0
- `src/composing/analysis/key/keymodeanalyzer.cpp` (1): 841:1 1049/1049/0
- `src/composing/analysis/scoreharvest/metricweights.cpp` (1): 76:1 97504/97504/0
- `src/composing/analysis/section/sectionrecordadapter.cpp` (6): 123:1 46896/46896/0 (pred MIXED); 208:1 1610096/1610096/0; 242:1 15632/15632/0; 248:1 15632/15632/0; 278:1 15632/15632/0; 302:1 15632/15632/0
- `src/notation/internal/notationcomposingbridge.cpp` (6): 730:1 1083/1083/0; 1411:1 361/361/0; 1456:1 722/722/0; 1472:1 361/361/0; 1481:1 361/361/0; 1494:1 361/361/0

**Population A, ALWAYS-FALSE (84 rows)** — each entry `line:n evaluated/true/false`; `(pred X)` marks a prediction other than ALWAYS-FALSE

- `src/composing/analysis/chord/analysisutils.h` (4): 49:1 1559/0/1559; 50:1 1559/0/1559; 62:1 1559/0/1559; 63:1 1559/0/1559
- `src/composing/analysis/engravingbridge/regiontonecollector.cpp` (11): 58:1 14563/0/14563; 155:1 14563/0/14563; 157:1 14563/0/14563; 177:1 14563/0/14563; 220:1 82941/0/82941; 225:1 82941/0/82941; 233:1 82941/0/82941; 254:1 5861/0/5861; 275:1 14563/0/14563; 348:1 14563/0/14563; 359:1 14563/0/14563
- `src/composing/analysis/joint/jointadapter.cpp` (19): 88:1 1444/0/1444; 168:1 1444/0/1444; 173:1 1444/0/1444; 192:1 4215234884/0/4215234884; 197:1 4215234884/0/4215234884 (pred MIXED); 236:1 2136183656/0/2136183656 (pred MIXED); 240:1 2136183656/0/2136183656; 247:1 2131283980/0/2131283980; 273:1 1494512/0/1494512; 279:1 1494512/0/1494512; 287:1 1494512/0/1494512 (pred MIXED); 291:1 1494512/0/1494512 (pred ALWAYS-TRUE); 297:1 1494512/0/1494512 (pred DEAD); 346:1 6174608/0/6174608 (pred MIXED); 459:1 106118024/0/106118024; 476:1 76587084/0/76587084; 486:1 227005184/0/227005184; 494:1 227005184/0/227005184 (pred MIXED); 501:1 227005184/0/227005184
- `src/composing/analysis/joint/jointdecoder.cpp` (17): 149:1 118052/0/118052; 193:1 100645/0/100645; 249:1 323456/0/323456 (pred MIXED); 289:1 77093204/0/77093204; 382:1 1009624/0/1009624; 441:1 131981040/0/131981040; 497:1 1398048/0/1398048 (pred MIXED); 501:1 1398048/0/1398048; 521:1 6058208/0/6058208; 581:1 6622876/0/6622876 (pred MIXED); 591:1 13245752/0/13245752 (pred MIXED); 653:1 457672/0/457672 (pred MIXED); 661:1 69636948/0/69636948 (pred MIXED); 773:1 69636948/0/69636948; 816:1 69636948/0/69636948; 838:1 1444/0/1444; 863:1 58252/0/58252
- `src/composing/analysis/joint/jointprimitives.cpp` (11): 100:1 10099282/0/10099282 (pred MIXED); 114:1 8477836/0/8477836; 180:1 9013633/0/9013633; 202:1 5354053/0/5354053; 207:1 10206076/0/10206076; 209:1 10206076/0/10206076; 223:1 8477836/0/8477836; 227:1 8477836/0/8477836; 256:1 3428195/0/3428195; 583:1 9799352/0/9799352 (pred MIXED); 604:1 124921220/0/124921220
- `src/composing/analysis/joint/jointtables.cpp` (6): 43:1 11552/0/11552; 47:1 11552/0/11552; 114:1 23104/0/23104 (pred MIXED); 119:1 23104/0/23104 (pred MIXED); 208:1 2888/0/2888; 213:1 2888/0/2888
- `src/composing/analysis/scoreharvest/metricweights.cpp` (2): 79:1 97504/0/97504; 81:1 97504/0/97504
- `src/composing/analysis/section/sectionrecordadapter.cpp` (4): 161:1 15632/0/15632; 165:1 15632/0/15632; 188:1 15632/0/15632; 194:1 15632/0/15632
- `src/notation/internal/notationcomposingbridge.cpp` (10): 710:1 1083/0/1083; 715:1 1083/0/1083; 735:1 1083/0/1083; 1393:1 361/0/361; 1398:1 361/0/361; 1402:1 361/0/361; 1444:1 722/0/722; 1461:1 361/0/361; 1499:1 361/0/361; 1504:1 361/0/361

**Population B, DEAD (246 rows)** — each entry `line:n evaluated/true/false`; `(pred X)` marks a prediction other than DEAD

- `src/composing/analysis/chord/chordslicedecoder.cpp` (16): 685:1; 1328:1; 1338:1; 1347:1; 1349:1; 1353:1; 1365:1; 1369:1; 1394:1; 1396:1; 1402:1; 1408:1; 1418:1; 1419:1; 1421:1; 1422:1
- `src/composing/analysis/engravingbridge/regiontonecollector.cpp` (18): 115:1; 121:1; 124:1; 130:1; 135:1; 138:1; 165:1; 167:1; 184:1; 188:1; 199:1; 202:1; 277:1; 280:1; 320:1; 327:1; 336:1; 361:1
- `src/composing/analysis/engravingbridge/regiontoneprimitives.cpp` (18): 297:1; 315:1; 320:1; 323:1; 327:1; 335:1; 340:1; 356:1; 360:1; 382:1; 401:1; 406:1; 409:1; 413:1; 417:1; 425:1; 430:1; 441:1
- `src/composing/analysis/engravingbridge/spellingview.cpp` (6): 38:1; 47:1; 59:1; 64:1; 66:1; 72:1
- `src/composing/analysis/function/forwardoverride.cpp` (7): 32:1; 34:1; 61:1; 64:1; 74:1; 77:1; 87:1
- `src/composing/analysis/function/functionprogression.cpp` (5): 148:1; 165:1; 169:1; 179:1; 183:1
- `src/composing/analysis/function/functionrelationallabel.cpp` (31): 78:1; 84:1; 89:1; 93:1; 96:1; 115:1; 118:1; 123:1; 142:1; 145:1; 169:1; 170:1; 171:1; 172:1; 173:1; 174:1; 189:1; 194:1; 196:1; 199:1; 203:1; 218:1; 244:1; 275:1; 282:1; 296:1; 307:1; 324:1; 327:1; 330:1; 333:1
- `src/composing/analysis/function/functionresolver.cpp` (80): 74:1; 79:1; 97:1; 100:1; 103:1; 117:1; 118:1; 118:2; 119:1; 119:2; 120:1; 120:2; 127:1; 140:1; 173:1; 174:1; 200:1; 204:1; 209:1; 210:1; 215:1; 216:1; 217:1; 224:1; 225:1; 231:1; 232:1; 237:1; 238:1; 245:1; 246:1; 251:1; 252:1; 260:1; 261:1; 268:1; 269:1; 270:1; 277:1; 278:1; 284:1; 292:1; 296:1; 303:1; 313:1; 315:1; 321:1; 330:1; 337:1; 343:1; 389:1; 393:1; 404:1; 412:1; 413:1; 425:1; 428:1; 436:1; 440:1; 446:1; 451:1; 468:1; 493:1; 518:1; 548:1; 567:1; 570:1; 573:1; 576:1; 580:1; 583:1; 599:1; 620:1; 630:1; 635:1; 637:1; 642:1; 655:1; 665:1; 667:1
- `src/composing/analysis/function/tonicizationlabeler.cpp` (18): 46:1; 52:1; 70:1; 79:1; 92:1; 97:1; 102:1; 113:1; 120:1; 123:1; 127:1; 131:1; 137:1; 148:1; 150:1; 156:1; 158:1; 163:1
- `src/composing/analysis/harmony/harmonicsegmenter.cpp` (1): 944:1
- `src/composing/analysis/joint/jointadapter.cpp` (6): 140:1; 147:1; 153:1; 277:1; 432:1; 496:1 (pred ALWAYS-TRUE)
- `src/composing/analysis/joint/jointprimitives.cpp` (5): 257:1; 463:1; 466:1; 469:1; 473:1
- `src/composing/analysis/joint/jointtables.cpp` (3): 61:1; 67:1; 195:1
- `src/composing/analysis/joint/jointweights.cpp` (1): 57:1
- `src/composing/analysis/key/keymodeanalyzer.h` (10): 61:1; 62:1; 63:1; 64:1; 65:1; 66:1; 67:1; 68:1; 69:1; 70:1
- `src/composing/analysis/key/keymodesequence.cpp` (1): 429:1
- `src/composing/analysis/key/keyresolver.cpp` (1): 198:1
- `src/composing/analysis/region/sparsechordrefinement.cpp` (12): 40:1; 49:1; 52:1; 55:1; 58:1; 61:1; 64:1; 98:1; 192:1; 205:1; 211:1; 216:1
- `src/notation/internal/notationcomposingbridge.cpp` (7): 746:1; 1419:1; 1429:1; 1430:1; 1432:1; 1433:1; 1517:1

**Population B, ALWAYS-TRUE (52 rows)** — each entry `line:n evaluated/true/false`; `(pred X)` marks a prediction other than ALWAYS-TRUE

- `src/composing/analysis/chord/analysisutils.h` (1): 48:1 1118/1118/0
- `src/composing/analysis/engravingbridge/regiontonecollector.cpp` (4): 65:1 3892/3892/0; 229:1 60169/60169/0; 317:1 3892/3892/0; 367:1 3892/3892/0
- `src/composing/analysis/joint/jointadapter.cpp` (14): 40:1 2258136532/2258136532/0; 78:1 54189464/54189464/0; 126:1 44/44/0; 222:1 2440/2440/0; 253:1 865433428/865433428/0; 276:1 27320/27320/0; 303:1 27320/27320/0 (pred DEAD); 319:1 32186704/32186704/0; 381:1 745541636/745541636/0; 387:1 53692972/53692972/0 (pred MIXED); 391:1 900017056/900017056/0; 424:1 546071104/546071104/0; 425:1 546071104/546071104/0; 490:1 106088520/106088520/0 (pred MIXED)
- `src/composing/analysis/joint/jointdecoder.cpp` (9): 199:1 1071/1071/0; 262:1 44/44/0; 272:1 1018130140/1018130140/0; 376:1 535804/535804/0; 463:1 1992704/1992704/0; 493:1 15568/15568/0; 552:1 44/44/0; 666:1 32186704/32186704/0; 787:1 13660/13660/0
- `src/composing/analysis/joint/jointprimitives.cpp` (9): 53:1 1671105/1671105/0 (pred MIXED); 150:1 266840/266840/0; 151:1 266840/266840/0; 152:1 266840/266840/0; 550:1 836195268/836195268/0; 559:1 826289076/826289076/0; 574:1 8280/8280/0 (pred DEAD); 587:1 3706152/3706152/0 (pred MIXED); 619:1 3005260/3005260/0
- `src/composing/analysis/joint/jointweights.cpp` (1): 44:1 183289608/183289608/0
- `src/composing/analysis/key/keymodeanalyzer.cpp` (1): 841:1 773/773/0
- `src/composing/analysis/scoreharvest/metricweights.cpp` (1): 76:1 64061/64061/0
- `src/composing/analysis/section/sectionrecordadapter.cpp` (6): 123:1 11721/11721/0 (pred MIXED); 208:1 402421/402421/0; 242:1 3907/3907/0; 248:1 3907/3907/0; 278:1 3907/3907/0; 302:1 3907/3907/0
- `src/notation/internal/notationcomposingbridge.cpp` (6): 730:1 33/33/0; 1411:1 11/11/0; 1456:1 242/242/0; 1472:1 11/11/0; 1481:1 11/11/0; 1494:1 11/11/0

**Population B, ALWAYS-FALSE (76 rows)** — each entry `line:n evaluated/true/false`; `(pred X)` marks a prediction other than ALWAYS-FALSE

- `src/composing/analysis/chord/analysisutils.h` (3): 49:1 1118/0/1118; 50:1 1118/0/1118; 51:1 1118/0/1118
- `src/composing/analysis/engravingbridge/regiontonecollector.cpp` (11): 58:1 3892/0/3892; 155:1 3892/0/3892; 157:1 3892/0/3892; 177:1 3892/0/3892; 220:1 60169/0/60169; 225:1 60169/0/60169; 233:1 60169/0/60169; 254:1 8282/0/8282; 275:1 3892/0/3892; 348:1 3892/0/3892; 359:1 3892/0/3892
- `src/composing/analysis/joint/jointadapter.cpp` (18): 88:1 44/0/44; 168:1 44/0/44; 173:1 44/0/44; 192:1 1696036496/0/1696036496; 197:1 1696036496/0/1696036496 (pred MIXED); 236:1 867286504/0/867286504 (pred MIXED); 240:1 867286504/0/867286504; 247:1 865433428/0/865433428; 273:1 27320/0/27320; 279:1 27320/0/27320; 287:1 27320/0/27320 (pred MIXED); 291:1 27320/0/27320 (pred ALWAYS-TRUE); 297:1 27320/0/27320 (pred DEAD); 346:1 3256000/0/3256000 (pred MIXED); 459:1 54189464/0/54189464; 476:1 37590164/0/37590164; 494:1 106088520/0/106088520 (pred MIXED); 501:1 106088520/0/106088520
- `src/composing/analysis/joint/jointdecoder.cpp` (14): 193:1 3213/0/3213; 249:1 9856/0/9856 (pred MIXED); 289:1 34179408/0/34179408; 441:1 61803344/0/61803344; 497:1 373632/0/373632 (pred MIXED); 501:1 373632/0/373632; 521:1 1619072/0/1619072; 581:1 3367956/0/3367956 (pred MIXED); 591:1 6735912/0/6735912 (pred MIXED); 653:1 253672/0/253672 (pred MIXED); 661:1 32186704/0/32186704 (pred MIXED); 773:1 32186704/0/32186704; 816:1 32186704/0/32186704; 863:1 15568/0/15568
- `src/composing/analysis/joint/jointprimitives.cpp` (11): 100:1 1028768/0/1028768 (pred MIXED); 114:1 622533/0/622533; 180:1 649758/0/649758; 202:1 390244/0/390244; 207:1 743945/0/743945; 209:1 743945/0/743945; 223:1 622533/0/622533; 227:1 622533/0/622533; 256:1 108149/0/108149; 583:1 3706152/0/3706152 (pred MIXED); 604:1 53692972/0/53692972
- `src/composing/analysis/joint/jointtables.cpp` (6): 43:1 352/0/352; 47:1 352/0/352; 114:1 704/0/704 (pred MIXED); 119:1 704/0/704 (pred MIXED); 208:1 88/0/88; 213:1 88/0/88
- `src/composing/analysis/section/sectionrecordadapter.cpp` (4): 161:1 3907/0/3907; 165:1 3907/0/3907; 188:1 3907/0/3907; 194:1 3907/0/3907
- `src/notation/internal/notationcomposingbridge.cpp` (9): 710:1 33/0/33; 715:1 33/0/33; 735:1 33/0/33; 1393:1 11/0/11; 1398:1 11/0/11; 1402:1 11/0/11; 1444:1 242/0/242; 1461:1 11/0/11; 1499:1 11/0/11

**Rows dead on one population and live on the other**

None.

**Rows whose outcome differs from their prediction** (address; population; prediction; outcome; evaluated/true/false)

- analysisutils.h:51:branches:1 | A | ALWAYS-FALSE | MIXED | 1559/18/1541
- analysisutils.h:61:branches:1 | A | ALWAYS-FALSE | MIXED | 1559/3/1556
- regiontonecollector.cpp:212:branches:1 | A | ALWAYS-FALSE | MIXED | 88808/6/88802
- jointadapter.cpp:197:branches:1 | A | MIXED | ALWAYS-FALSE | 4215234884/0/4215234884
- jointadapter.cpp:236:branches:1 | A | MIXED | ALWAYS-FALSE | 2136183656/0/2136183656
- jointadapter.cpp:287:branches:1 | A | MIXED | ALWAYS-FALSE | 1494512/0/1494512
- jointadapter.cpp:291:branches:1 | A | ALWAYS-TRUE | ALWAYS-FALSE | 1494512/0/1494512
- jointadapter.cpp:297:branches:1 | A | DEAD | ALWAYS-FALSE | 1494512/0/1494512
- jointadapter.cpp:303:branches:1 | A | DEAD | ALWAYS-TRUE | 1494512/1494512/0
- jointadapter.cpp:346:branches:1 | A | MIXED | ALWAYS-FALSE | 6174608/0/6174608
- jointadapter.cpp:387:branches:1 | A | MIXED | ALWAYS-TRUE | 124921220/124921220/0
- jointadapter.cpp:408:branches:1 | A | ALWAYS-FALSE | MIXED | 640110836/8682256/631428580
- jointadapter.cpp:413:branches:1 | A | ALWAYS-TRUE | MIXED | 18255212/9572956/8682256
- jointadapter.cpp:490:branches:1 | A | MIXED | ALWAYS-TRUE | 227005184/227005184/0
- jointadapter.cpp:494:branches:1 | A | MIXED | ALWAYS-FALSE | 227005184/0/227005184
- jointadapter.cpp:496:branches:1 | A | ALWAYS-TRUE | DEAD | 0/0/0
- jointdecoder.cpp:249:branches:1 | A | MIXED | ALWAYS-FALSE | 323456/0/323456
- jointdecoder.cpp:497:branches:1 | A | MIXED | ALWAYS-FALSE | 1398048/0/1398048
- jointdecoder.cpp:581:branches:1 | A | MIXED | ALWAYS-FALSE | 6622876/0/6622876
- jointdecoder.cpp:591:branches:1 | A | MIXED | ALWAYS-FALSE | 13245752/0/13245752
- jointdecoder.cpp:653:branches:1 | A | MIXED | ALWAYS-FALSE | 457672/0/457672
- jointdecoder.cpp:661:branches:1 | A | MIXED | ALWAYS-FALSE | 69636948/0/69636948
- jointdecoder.cpp:735:branches:1 | A | ALWAYS-FALSE | MIXED | 463544/5872/457672
- jointprimitives.cpp:53:branches:1 | A | MIXED | ALWAYS-TRUE | 16458639/16458639/0
- jointprimitives.cpp:100:branches:1 | A | MIXED | ALWAYS-FALSE | 10099282/0/10099282
- jointprimitives.cpp:547:branches:1 | A | ALWAYS-FALSE | MIXED | 2079411700/9788212/2069623488
- jointprimitives.cpp:556:branches:1 | A | ALWAYS-FALSE | MIXED | 2061845660/9629532/2052216128
- jointprimitives.cpp:567:branches:1 | A | ALWAYS-TRUE | MIXED | 64178172/63879264/298908
- jointprimitives.cpp:569:branches:1 | A | ALWAYS-FALSE | MIXED | 63879264/307572/63571692
- jointprimitives.cpp:574:branches:1 | A | DEAD | ALWAYS-TRUE | 298908/298908/0
- jointprimitives.cpp:583:branches:1 | A | MIXED | ALWAYS-FALSE | 9799352/0/9799352
- jointprimitives.cpp:587:branches:1 | A | MIXED | ALWAYS-TRUE | 9799352/9799352/0
- jointtables.cpp:114:branches:1 | A | MIXED | ALWAYS-FALSE | 23104/0/23104
- jointtables.cpp:119:branches:1 | A | MIXED | ALWAYS-FALSE | 23104/0/23104
- sectionrecordadapter.cpp:123:branches:1 | A | MIXED | ALWAYS-TRUE | 46896/46896/0
- analysisutils.h:52:branches:1 | B | ALWAYS-FALSE | MIXED | 1118/34/1084
- analysisutils.h:60:branches:1 | B | ALWAYS-FALSE | MIXED | 1118/18/1100
- analysisutils.h:61:branches:1 | B | ALWAYS-FALSE | MIXED | 1118/3/1115
- analysisutils.h:62:branches:1 | B | ALWAYS-FALSE | MIXED | 1118/15/1103
- analysisutils.h:63:branches:1 | B | ALWAYS-FALSE | MIXED | 1118/36/1082
- jointadapter.cpp:197:branches:1 | B | MIXED | ALWAYS-FALSE | 1696036496/0/1696036496
- jointadapter.cpp:236:branches:1 | B | MIXED | ALWAYS-FALSE | 867286504/0/867286504
- jointadapter.cpp:287:branches:1 | B | MIXED | ALWAYS-FALSE | 27320/0/27320
- jointadapter.cpp:291:branches:1 | B | ALWAYS-TRUE | ALWAYS-FALSE | 27320/0/27320
- jointadapter.cpp:297:branches:1 | B | DEAD | ALWAYS-FALSE | 27320/0/27320
- jointadapter.cpp:303:branches:1 | B | DEAD | ALWAYS-TRUE | 27320/27320/0
- jointadapter.cpp:346:branches:1 | B | MIXED | ALWAYS-FALSE | 3256000/0/3256000
- jointadapter.cpp:387:branches:1 | B | MIXED | ALWAYS-TRUE | 53692972/53692972/0
- jointadapter.cpp:408:branches:1 | B | ALWAYS-FALSE | MIXED | 546071104/20017640/526053464
- jointadapter.cpp:413:branches:1 | B | ALWAYS-TRUE | MIXED | 21268036/1250396/20017640
- jointadapter.cpp:490:branches:1 | B | MIXED | ALWAYS-TRUE | 106088520/106088520/0
- jointadapter.cpp:494:branches:1 | B | MIXED | ALWAYS-FALSE | 106088520/0/106088520
- jointadapter.cpp:496:branches:1 | B | ALWAYS-TRUE | DEAD | 0/0/0
- jointdecoder.cpp:249:branches:1 | B | MIXED | ALWAYS-FALSE | 9856/0/9856
- jointdecoder.cpp:497:branches:1 | B | MIXED | ALWAYS-FALSE | 373632/0/373632
- jointdecoder.cpp:581:branches:1 | B | MIXED | ALWAYS-FALSE | 3367956/0/3367956
- jointdecoder.cpp:591:branches:1 | B | MIXED | ALWAYS-FALSE | 6735912/0/6735912
- jointdecoder.cpp:653:branches:1 | B | MIXED | ALWAYS-FALSE | 253672/0/253672
- jointdecoder.cpp:661:branches:1 | B | MIXED | ALWAYS-FALSE | 32186704/0/32186704
- jointdecoder.cpp:838:branches:1 | B | ALWAYS-FALSE | MIXED | 44/24/20
- jointprimitives.cpp:53:branches:1 | B | MIXED | ALWAYS-TRUE | 1671105/1671105/0
- jointprimitives.cpp:100:branches:1 | B | MIXED | ALWAYS-FALSE | 1028768/0/1028768
- jointprimitives.cpp:547:branches:1 | B | ALWAYS-FALSE | MIXED | 836466508/271240/836195268
- jointprimitives.cpp:556:branches:1 | B | ALWAYS-FALSE | MIXED | 826555916/266840/826289076
- jointprimitives.cpp:567:branches:1 | B | ALWAYS-TRUE | MIXED | 29307920/29299640/8280
- jointprimitives.cpp:569:branches:1 | B | ALWAYS-FALSE | MIXED | 29299640/8520/29291120
- jointprimitives.cpp:574:branches:1 | B | DEAD | ALWAYS-TRUE | 8280/8280/0
- jointprimitives.cpp:583:branches:1 | B | MIXED | ALWAYS-FALSE | 3706152/0/3706152
- jointprimitives.cpp:587:branches:1 | B | MIXED | ALWAYS-TRUE | 3706152/3706152/0
- jointtables.cpp:114:branches:1 | B | MIXED | ALWAYS-FALSE | 704/0/704
- jointtables.cpp:119:branches:1 | B | MIXED | ALWAYS-FALSE | 704/0/704
- sectionrecordadapter.cpp:123:branches:1 | B | MIXED | ALWAYS-TRUE | 11721/11721/0
- notationcomposingbridge.cpp:1504:branches:1 | B | ALWAYS-FALSE | MIXED | 11/6/5

Missed predictions: 73 (A and B together).

**Scores not run in full**

- B bach-mass-in-b-minor-bwv-232-part-1.mscz — events 11196, skipped: events 11196 exceed the 4000-event cap: both in-app paths decode the whole score
- B bach-the-art-of-the-fugue.mscz — events 20430, skipped: events 20430 exceed the 4000-event cap: both in-app paths decode the whole score
- B beethoven-ludwig-van-symphony-no-7-op-92-i-poco-sostenuto.mscz — events 4948, skipped: events 4948 exceed the 4000-event cap: both in-app paths decode the whole score
- B beethoven-symphony-no-9-op-125.mscz — events 15067, skipped: events 15067 exceed the 4000-event cap: both in-app paths decode the whole score
- B dvorak-cello-concerto-in-b-minor-mvt-1.mscz — events 4084, skipped: events 4084 exceed the 4000-event cap: both in-app paths decode the whole score
- B faure-piano-quintet-no-2-op-115.mscz — events 9745, skipped: events 9745 exceed the 4000-event cap: both in-app paths decode the whole score
- B gluck-iphigenie-en-aulide-vocal-score.mscz — events 29677, skipped: events 29677 exceed the 4000-event cap: both in-app paths decode the whole score
- B holst-the-planets-op-32.mscz — events 11336, skipped: events 11336 exceed the 4000-event cap: both in-app paths decode the whole score
- B mozart-symphony-no-41-jupiter-k-551.mscz — events 6811, skipped: events 6811 exceed the 4000-event cap: both in-app paths decode the whole score
- B mozart-symphony-no-41-jupiter.mscz — events 6811, skipped: events 6811 exceed the 4000-event cap: both in-app paths decode the whole score
- B string-quartet-in-d-minor-d-810-death-and-the-maiden-franz-schubert.mscz — events 9120, skipped: events 9120 exceed the 4000-event cap: both in-app paths decode the whole score
- B symphony-no9-op125-ludwig-van-beethoven-beethoven-symphony-no-9-op-125-arranged-bu-andrew-moranty-credit-to-openscore.mscz — events 15067, skipped: events 15067 exceed the 4000-event cap: both in-app paths decode the whole score

Load-failed scores: 0.

## 8. Facts noted while reading the misses (no judgement; the meaning is the Cowork side's)

- **`ionianTonicPcFromFifths` is evaluated 1,559 times on A and 1,118 on B.** On A the -5 and 5 fifths rows are
  mixed (18 and 3 true), on B the -4, 4, 5, 6 and 7 fifths rows are (34, 18, 3, 15 and 36 true); the predictions had
  them always false (see the misses list).
- **The signature-prior lookup in `jointadapter.cpp` (`priorLogp`, lines 273 to 303)** is evaluated 1,494,512 times on
  A and 27,320 on B, and on every call: `:273` false (the declared mode is never major or minor), `:287` false (the
  band cell is not stored), `:291` false (the mode cell is not stored), `:297` false, `:303` true. So every call
  reaches the residual fallback `base / residual`. The predictions had `:287` mixed, `:291` always true, `:297` dead.
  This is a count, not a judgement; what it bears on is the Cowork side's to read.
- **The back-off parent functions in `jointprimitives.cpp`** (`547/556/567/569/574`) show the transition and entry
  back-off walks do reach their string-node branches (`574`: 298,908 true on A, 8,280 on B), and `547/556/569` are
  mixed; the predictions had them always false or dead.
- **`jointadapter.cpp:496`** (the plain boundary table lookup) is dead on both populations: the fermata or no-fermata
  cell is always present and reliable (`:490` always true), so the plain table is never consulted.
- **`jointdecoder.cpp:136` is always true on A** (337,556 evaluations, no fermata fact on any chorale note; the
  first portion's report records why: the chorales' fermatas are articulations) and `:149` always false on A.
- `dvorak-cello-concerto-in-b-minor-movement-iii` (3,515 events) took 3,708 ms for its four whole-score decodes,
  against 65,956 ms for `haydn-symphony-no-6` (2,976 events) and 986,659 ms for the Brandenburg 3 score (3,129
  events). Its counts are in the tables as measured; why it is fast was not looked at.

## 9. A standing rule given by the user during this run, for the Cowork side

The user said during this run: **"Rule: when possible design pieces of work to be parallelized in order to make use of
hardware and shorten lead times."** This run did not parallelize: about 8 of its 9 hours were machine time run one
process at a time — three unfiltered `pipeline_snapshot_tests` runs (check 7: 69 minutes; act 3: 78 minutes; act 6:
68 minutes) and a 12,785-second sweep. The first portion's P4 run sharded the suite 14 ways on a user ruling. What
could be sharded or split without changing what is measured: the suite runs (gtest shards, every shard line listed),
and the sweep (a split by score index, one process per slice, with the counts merged afterwards; the counter is
thread-safe, a merge step is the only change). The instruction said "no filter" and "do not stop it", so this run
did none of that and records the cost here. **The request to the Cowork side:** home this rule (the user's, 2026-12-18)
in the place the standing rules live, and write the sharding and the split into the next instruction up front; a CC
session does not read the user's memory notes, and follows an instruction's explicit words ("no filter", "one
process") over a rule it has not been given in a file.

## 10. Act 6 — the counter removed

`git revert --no-edit bdb4e48afb…` → `c58ba5c461…` (28 files, 526 insertions, 1,027 deletions — the instrument's mirror),
pushed; `git diff 80119c39dd HEAD -- src/` written to a scratchpad file: **empty**. `git ls-files -m -- src/` and
`-o --exclude-standard -- src/` list nothing. Rebuilt both targets: `ninja-exit:0`. Runs (one unsharded process
each): `composing_tests.exe`: `[  PASSED  ] 1186 tests.` (2 disabled); `pipeline_snapshot_tests.exe` (22:17:15 to
23:25:37): `[  PASSED  ] 13 tests.`, 1 skipped, `YOU HAVE 8 DISABLED TESTS` — check 7's pass lines.

## 11. What did not happen

No row was judged and no verdict changed; nothing was fixed or tuned; no constant, behaviour or golden changed
(`--update-goldens` was never run); nothing under `tools/corpus/` or `tools/robust_stop/` was touched; no other tool,
specification or record was edited; `STATUS.md` was not updated; no open-items row or register entry was written. The
implode and tuning paths were not driven. `tools/audit/claude_md_finer_archive.json` and every path modified or
untracked at the start and not named by the instruction was left unstaged. No subagent was used. No running build or
measurement was stopped. `src/` is as at the start commit. The predictions table was not changed after its commit,
and no table was changed after the freeze commit. The deviations from the instruction's letter: the build route
through `vcvars64.bat` (check 7), and `static_cast<bool>` at `forwardoverride.cpp:87`. One memory note
(`feedback_parallelize_work.md`) was written to the user's own memory folder, outside the repository.
