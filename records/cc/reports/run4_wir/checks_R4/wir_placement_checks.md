# The five checks of the When in Rome alignment repair (OI-390)

Generated 2026-12-22T12:24:59+01:00 by `wir_placement_check.py` (no number typed by hand), role `same-placement`. The protocol: block (A) of `docs/rules/gate_and_preset_policy.md`, the bullet that begins "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS". Before: `C:\Users\vince\AppData\Local\Temp\claude\s\315449111004\scratchpad\wt-W\tools`; after: `C:\s\MS\tools`, each read through its own loader in its own process.

## Summary

- check 1 (our analysis did not change): **held**
- check 2 (every moved label accounted for): **held**
- check 3 (music21's whole-file placement and the root test): **held** (reported, not judged in this role)
- check 4 (every moved run explained): **held**
- check replica (each side reproduces its own a8 summary, its dump equals its loader, and its loader stops on no stem): **held**
- the replica per preset: baroque before yes / after yes, jazz before yes / after yes, default before yes / after yes
- before: dump equals the loader: yes; the loader stops on: no stem; leave-out list: bwv140.7, bwv190.7, bwv244.40, bwv245.40, bwv279, bwv324, bwv348, bwv374, bwv48.3, bwv62.6
- after: dump equals the loader: yes; the loader stops on: no stem; leave-out list: bwv140.7, bwv190.7, bwv244.40, bwv245.40, bwv279, bwv324, bwv348, bwv374, bwv48.3, bwv62.6
- every judged check held: **yes**

## Check 1 — our analysis did not change

17644 `.ours.json` hashes compared; differing: 0.

## Check 2 — every moved label accounted for

| cause | labels | chorales |
|---|---|---|
| split bar | 0 | 0 |
| beat unit | 0 | 0 |
| pickup | 0 | 0 |
| other | 0 | 0 |
| repeat unfolded | 0 | 0 |
| left out (OI-405) | 0 | 0 |
| UNEXPLAINED | 0 | 0 |
| all | 0 | 0 |

(`repeat unfolded` counts the labels after a written-out repeat that moved by the passages' length and the second-pass copies added; `left out (OI-405)` the labels of the chorales graded before and left out after.)

Chorales whose written-out repeat the after side unfolds, with the rule's three conditions as the loader reported them:

| chorale | passages | (a) the lengths | (b) the bars | (c) note for note |
|---|---|---|---|---|
| bwv110.7 | m0 + 3 quarters to m1 + 3 quarters (1 bars, 4 q; end read from the beat after the sign (b4)) | the score is 44 quarters; the file 40 (its last bar as the score writes it) + the passages 4 = 44 | 11 bars after the pickup = the file's 10 + 1 repeated; every bar but the pickup and the last a whole bar of its meter | passage 1 (m0 + 3 quarters to m1 + 3 quarters, 4 quarters): the second pass equals the first, 19 notes in 4 parts |
| bwv112.5 | m0 + 3 quarters to m4 + 3 quarters (4 bars, 16 q; end read from the beat after the sign (b4)) | the score is 57 quarters; the file 41 (its last bar as the score writes it) + the passages 16 = 57 | 14 bars after the pickup = the file's 10 + 4 repeated; every bar but the pickup and the last a whole bar of its meter | passage 1 (m0 + 3 quarters to m4 + 3 quarters, 16 quarters): the second pass equals the first, 85 notes in 4 parts |
| bwv20.7 | m0 + 3 quarters to m6 + 3 quarters (6 bars, 24 q; end read from the beat after the sign (b4)) | the score is 65 quarters; the file 41 (its last bar as the score writes it) + the passages 24 = 65 | 16 bars after the pickup = the file's 10 + 6 repeated; every bar but the pickup and the last a whole bar of its meter | passage 1 (m0 + 3 quarters to m6 + 3 quarters, 24 quarters): the second pass equals the first, 110 notes in 4 parts |
| bwv227.1 | m1 + 0 quarters to m7 + 0 quarters (6 bars, 24 q; end read from the sign ends its line: the second pass begins where the first began in its bar) | the score is 76 quarters; the file 52 (its last bar as the score writes it) + the passages 24 = 76 | 19 bars after the pickup = the file's 13 + 6 repeated; every bar but the pickup and the last a whole bar of its meter | passage 1 (m1 + 0 quarters to m7 + 0 quarters, 24 quarters): the second pass equals the first, 89 notes in 4 parts |
| bwv277 | m0 + 3 quarters to m4 + 3 quarters (4 bars, 16 q; end read from the sign ends its line: the second pass begins where the first began in its bar) | the score is 65 quarters; the file 49 (its last bar as the score writes it) + the passages 16 = 65 | 16 bars after the pickup = the file's 12 + 4 repeated; every bar but the pickup and the last a whole bar of its meter | passage 1 (m0 + 3 quarters to m4 + 3 quarters, 16 quarters): the second pass equals the first, 84 notes in 4 parts |
| bwv366 | m1 + 0 quarters to m9 + 0 quarters (8 bars, 24 q; end read from the sign ends its line: the second pass begins where the first began in its bar) | the score is 72 quarters; the file 48 (its last bar as the score writes it) + the passages 24 = 72 | 24 bars after the pickup = the file's 16 + 8 repeated; every bar but the pickup and the last a whole bar of its meter | passage 1 (m1 + 0 quarters to m9 + 0 quarters, 24 quarters): the second pass equals the first, 88 notes in 4 parts |

Chorales on the after side's leave-out list (OI-405), each with its reason:

- bwv140.7: the analysis counts about two bars for each of the score's (36 bars with a repeat sign at bar 16 against the score's 17 with one at bar 8)
- bwv190.7: the When in Rome file marks no repeat at m10, where the score repeats (A A B B C C D); reported upstream: When in Rome issue #106
- bwv244.40: a written-out repeat whose first and second endings the analysis gives only in Note lines
- bwv245.40: the written-out repeat's alto pickup differs (B♭4, then G4)
- bwv279: two bass notes of the written-out repeat are an octave lower
- bwv324: the score's ten-beat bar 7 is 18 beats in the analysis (it switches to 16/4 and 2/4)
- bwv348: a written-out repeat whose first and second endings the analysis gives only in Note lines
- bwv374: after its split bars are joined, the score still has one bar more than the analysis near the end (a three-beat bar 19)
- bwv48.3: a one-beat bar 5 in the score shifts its barlines by a beat against the analysis's
- bwv62.6: the analysis is in A minor, the score in G minor (two flats), and no shift fits the labels (20 of 39 at best)

Labels whose root changed at an unchanged place: bwv226.2: 112 (transposition (T)).

## Check 3 — music21's whole-file placement and the root test (reported, not judged in this role)

music21 9.9.1. Expected in advance: bwv261, bwv276, bwv304, bwv324, bwv4.8, bwv62.6, and repeats unfolded by the loader, skipped measures.

| chorale | labels differing / not in music21 / of | root sounds on the differing labels: grader / music21 | expected | explanation |
|---|---|---|---|---|
| bwv110.7 | 44 / 0 / 49 | 42 / 28 | yes | the written-out repeat is unfolded (1 passage): music21 does not unfold, so its tick is the file-numbered position (equal to the prediction on every differing label: yes), and the grader's tick is that position plus the passages before the label |
| bwv112.5 | 52 / 0 / 72 | 49 / 36 | yes | the written-out repeat is unfolded (1 passage): music21 does not unfold, so its tick is the file-numbered position (equal to the prediction on every differing label: yes), and the grader's tick is that position plus the passages before the label |
| bwv20.7 | 44 / 0 / 71 | 42 / 32 | yes | the written-out repeat is unfolded (1 passage): music21 does not unfold, so its tick is the file-numbered position (equal to the prediction on every differing label: yes), and the grader's tick is that position plus the passages before the label |
| bwv227.1 | 47 / 0 / 68 | 46 / 38 | yes | the written-out repeat is unfolded (1 passage): music21 does not unfold, so its tick is the file-numbered position (equal to the prediction on every differing label: yes), and the grader's tick is that position plus the passages before the label |
| bwv277 | 61 / 0 / 85 | 59 / 39 | yes | the written-out repeat is unfolded (1 passage): music21 does not unfold, so its tick is the file-numbered position (equal to the prediction on every differing label: yes), and the grader's tick is that position plus the passages before the label |
| bwv366 | 39 / 0 / 59 | 37 / 23 | yes | the written-out repeat is unfolded (1 passage): music21 does not unfold, so its tick is the file-numbered position (equal to the prediction on every differing label: yes), and the grader's tick is that position plus the passages before the label |
| bwv4.8 | 34 / 0 / 56 | 33 / 20 | yes | bar 4 is written 3 quarters (4); the file's meter gives 4 |

Outside the expected ones, or not explained: 0.

**The root test** (run 2's `root_sounding` measure at the label's tick; threshold 85 %): after 17,397 of 17,988 labels sound, before 17,287 of 17,988. Chorales under 85 % after: 1. Each is listed with its share and every label whose root does not sound; no cause is assigned here, and each is examined before the re-baseline.

| chorale | sounding / labels | share | share before |
|---|---|---|---|
| bwv364 | 32 / 38 | 84.2 % | 84.2 % |

The labels whose root does not sound at their tick:

| chorale | measure | beat | pass | label | root pitch class | tick |
|---|---|---|---|---|---|---|
| bwv364 | 1 | 4.0 | 1 | V6/III | 0 | 1440 |
| bwv364 | 2 | 2.0 | 1 | iio6 | 4 | 2400 |
| bwv364 | 4 | 2.0 | 1 | V6/5 | 2 | 6240 |
| bwv364 | 6 | 4.0 | 1 | iv6 | 0 | 11040 |
| bwv364 | 8 | 4.0 | 1 | viio7 | 1 | 14880 |
| bwv364 | 10 | 2.0 | 1 | viio7 | 6 | 17760 |

## Check 4 — the root-failing runs and the mapping

| preset | variant | runs before | runs after | added | removed | duration changed | mapping rows changed |
|---|---|---|---|---|---|---|---|
| baroque | a | 1,694 | 1,699 | 6 | 1 | 0 |  |
| baroque | b | 3,178 | 3,103 | 12 | 87 | 0 | 4 |
| jazz | a | 1,694 | 1,699 | 6 | 1 | 0 |  |
| jazz | b | 3,178 | 3,103 | 12 | 87 | 0 | 4 |
| default | a | 1,694 | 1,699 | 6 | 1 | 0 |  |
| default | b | 3,178 | 3,103 | 12 | 87 | 0 | 4 |

- baroque: moved runs by the causes in their chorale: transposition (T): 106
- jazz: moved runs by the causes in their chorale: transposition (T): 106
- default: moved runs by the causes in their chorale: transposition (T): 106

Every other graded figure that moves (named; values in check 5): baroque: root agreement %, Roman-numeral agreement %, key agreement, home %, key agreement, local %, hard-stop duration (class (b) root disagree), class (a) root-disagree duration, variant (b) root-failing runs, variant (a) root-failing runs, b_root_agree, b_root_dis, b_rn_agree, b_rn_dis, b_key_agree, b_key_dis, b_key_agree_local, b_key_dis_local, a_root_dis_dur, a_root_dis_cells, a_rn_dis_dur, a_key_dis_dur, b_root_dis_cells, b_cls_a_cells, b_cls_b_cells, a_cls_b_dur, a_cls_b_cells, bucket exact, bucket partial, bucket key_disagree, bucket quality_disagree, bucket root_err, batch_gate_count, still_failing_variant_b, still_failing_variant_a; jazz: root agreement %, Roman-numeral agreement %, key agreement, home %, key agreement, local %, hard-stop duration (class (b) root disagree), class (a) root-disagree duration, variant (b) root-failing runs, variant (a) root-failing runs, b_root_agree, b_root_dis, b_rn_agree, b_rn_dis, b_key_agree, b_key_dis, b_key_agree_local, b_key_dis_local, a_root_dis_dur, a_root_dis_cells, a_rn_dis_dur, a_key_dis_dur, b_root_dis_cells, b_cls_a_cells, b_cls_b_cells, a_cls_b_dur, a_cls_b_cells, bucket exact, bucket partial, bucket key_disagree, bucket quality_disagree, bucket root_err, batch_gate_count, still_failing_variant_b, still_failing_variant_a; default: root agreement %, Roman-numeral agreement %, key agreement, home %, key agreement, local %, hard-stop duration (class (b) root disagree), class (a) root-disagree duration, variant (b) root-failing runs, variant (a) root-failing runs, b_root_agree, b_root_dis, b_rn_agree, b_rn_dis, b_key_agree, b_key_dis, b_key_agree_local, b_key_dis_local, a_root_dis_dur, a_root_dis_cells, a_rn_dis_dur, a_key_dis_dur, b_root_dis_cells, b_cls_a_cells, b_cls_b_cells, a_cls_b_dur, a_cls_b_cells, bucket exact, bucket partial, bucket key_disagree, bucket quality_disagree, bucket root_err, batch_gate_count, still_failing_variant_b, still_failing_variant_a.

Every moved run, with its chorale's causes, is in `wir_placement_checks.json` (`check4`).

## Check 5 — the table (every a8 figure, before and after, 95 % intervals)

Intervals: percentile, 2000 draws resampling the chorales (paired, over the union of the two sides' chorales; a chorale graded on one side only counts zero on the other), seed 20261222. The before is the a8 run given as `--before-a8`.

### baroque

| figure | before [95 %] | after [95 %] | change [95 %] |
|---|---|---|---|
| root agreement % | 86.0859 [84.8129, 87.0431] | 86.5909 [85.9763, 87.2172] | +0.5051 [+0.0000, +1.5721] |
| Roman-numeral agreement % | 72.0870 [70.6307, 73.3323] | 72.5282 [71.4510, 73.5642] | +0.4412 [+0.0000, +1.3733] |
| key agreement, home % | 56.0086 [53.1705, 58.5450] | 56.4364 [53.7168, 58.9624] | +0.4278 [+0.0000, +1.3317] |
| key agreement, local % | 82.1227 [80.4420, 83.6056] | 82.5743 [81.2577, 83.8437] | +0.4516 [+0.0000, +1.4057] |
| hard-stop duration (class (b) root disagree) | 1,049,640 [957,960, 1,165,080] | 1,009,320 [942,240, 1,078,080] | -40,320 [-161,280, +0] |
| class (a) root-disagree duration | 74,400 [63,840, 85,200] | 73,920 [63,360, 84,720] | -480 [-1,920, +0] |
| scored duration | 8,078,400 [7,764,480, 8,425,440] | 8,078,400 [7,764,480, 8,425,440] | +0 [+0, +0] |
| unscored duration | 40,320 [27,840, 53,760] | 40,320 [27,840, 53,760] | +0 [+0, +0] |
| variant (b) root-failing runs | 3,178 [2,940, 3,466] | 3,103 [2,904, 3,312] | -75 [-300, +0] |
| variant (a) root-failing runs | 1,694 [1,563, 1,833] | 1,699 [1,567, 1,838] | +5 [+0, +15] |
| b_root_agree | 6,954,360 [6,681,600, 7,245,840] | 6,995,160 [6,721,440, 7,297,800] | +40,800 [+0, +122,400] |
| b_root_dis | 1,124,040 [1,027,920, 1,242,240] | 1,083,240 [1,014,600, 1,153,680] | -40,800 [-163,200, +0] |
| b_rn_agree | 5,823,480 [5,606,400, 6,064,680] | 5,859,120 [5,635,080, 6,105,120] | +35,640 [+0, +106,920] |
| b_rn_dis | 2,254,920 [2,109,240, 2,428,200] | 2,219,280 [2,085,840, 2,365,440] | -35,640 [-142,560, +0] |
| b_key_agree | 4,524,600 [4,305,000, 4,754,160] | 4,559,160 [4,334,040, 4,798,560] | +34,560 [+0, +103,680] |
| b_key_dis | 3,553,800 [3,277,680, 3,879,240] | 3,519,240 [3,249,960, 3,831,720] | -34,560 [-138,240, +0] |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_key_agree_local | 6,634,200 [6,382,920, 6,912,600] | 6,670,680 [6,420,480, 6,951,600] | +36,480 [+0, +109,440] |
| b_key_dis_local | 1,444,200 [1,301,040, 1,608,000] | 1,407,720 [1,284,960, 1,540,920] | -36,480 [-145,920, +0] |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| a_root_dis_dur | 545,880 [505,680, 585,600] | 547,560 [507,600, 587,520] | +1,680 [+0, +5,040] |
| a_root_dis_cells | 1,761 [1,619, 1,908] | 1,766 [1,623, 1,913] | +5 [+0, +15] |
| a_rn_dis_dur | 545,880 [505,680, 585,600] | 547,560 [507,600, 587,520] | +1,680 [+0, +5,040] |
| a_key_dis_dur | 240,600 [213,240, 268,200] | 240,360 [213,120, 267,960] | -240 [-960, +0] |
| b_root_dis_cells | 3,388 [3,114, 3,730] | 3,285 [3,075, 3,511] | -103 [-412, +0] |
| b_cls_a_cells | 252 [218, 287] | 250 [216, 284] | -2 [-8, +0] |
| b_cls_b_cells | 3,136 [2,871, 3,463] | 3,035 [2,828, 3,259] | -101 [-404, +0] |
| a_cls_a_dur | 26,520 [19,680, 33,600] | 26,520 [19,680, 33,600] | +0 [+0, +0] |
| a_cls_b_dur | 519,360 [481,920, 558,960] | 521,040 [483,600, 560,760] | +1,680 [+0, +5,040] |
| a_cls_a_cells | 83 [62, 105] | 83 [62, 105] | +0 [+0, +0] |
| a_cls_b_cells | 1,678 [1,543, 1,820] | 1,683 [1,550, 1,824] | +5 [+0, +15] |
| bucket exact | 4,245,720 [4,076,880, 4,432,080] | 4,272,720 [4,100,400, 4,455,600] | +27,000 [+0, +81,000] |
| bucket partial | 1,577,760 [1,500,240, 1,661,640] | 1,586,400 [1,509,120, 1,671,000] | +8,640 [+0, +25,920] |
| bucket key_disagree | 1,041,120 [960,960, 1,128,000] | 1,045,320 [964,320, 1,131,480] | +4,200 [+0, +12,600] |
| bucket quality_disagree | 89,760 [74,400, 105,120] | 90,720 [75,600, 106,320] | +960 [+0, +2,880] |
| bucket root_err | 1,124,040 [1,027,920, 1,242,240] | 1,083,240 [1,014,600, 1,153,680] | -40,800 [-163,200, +0] |
| batch_gate_count | 638 [578, 699] | 640 [580, 703] | +2 [+0, +6] |
| still_failing_variant_b | 638 [578, 699] | 640 [580, 703] | +2 [+0, +6] |
| still_failing_variant_a | 636 [576, 698] | 638 [579, 700] | +2 [+0, +6] |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| disappeared_variant_a | 2 [0, 5] | 2 [0, 5] | +0 [+0, +0] |

### jazz

| figure | before [95 %] | after [95 %] | change [95 %] |
|---|---|---|---|
| root agreement % | 86.0859 [84.8129, 87.0431] | 86.5909 [85.9763, 87.2172] | +0.5051 [+0.0000, +1.5721] |
| Roman-numeral agreement % | 72.0870 [70.6307, 73.3323] | 72.5282 [71.4510, 73.5642] | +0.4412 [+0.0000, +1.3733] |
| key agreement, home % | 56.0086 [53.1705, 58.5450] | 56.4364 [53.7168, 58.9624] | +0.4278 [+0.0000, +1.3317] |
| key agreement, local % | 82.1227 [80.4420, 83.6056] | 82.5743 [81.2577, 83.8437] | +0.4516 [+0.0000, +1.4057] |
| hard-stop duration (class (b) root disagree) | 1,049,640 [957,960, 1,165,080] | 1,009,320 [942,240, 1,078,080] | -40,320 [-161,280, +0] |
| class (a) root-disagree duration | 74,400 [63,840, 85,200] | 73,920 [63,360, 84,720] | -480 [-1,920, +0] |
| scored duration | 8,078,400 [7,764,480, 8,425,440] | 8,078,400 [7,764,480, 8,425,440] | +0 [+0, +0] |
| unscored duration | 40,320 [27,840, 53,760] | 40,320 [27,840, 53,760] | +0 [+0, +0] |
| variant (b) root-failing runs | 3,178 [2,940, 3,466] | 3,103 [2,904, 3,312] | -75 [-300, +0] |
| variant (a) root-failing runs | 1,694 [1,563, 1,833] | 1,699 [1,567, 1,838] | +5 [+0, +15] |
| b_root_agree | 6,954,360 [6,681,600, 7,245,840] | 6,995,160 [6,721,440, 7,297,800] | +40,800 [+0, +122,400] |
| b_root_dis | 1,124,040 [1,027,920, 1,242,240] | 1,083,240 [1,014,600, 1,153,680] | -40,800 [-163,200, +0] |
| b_rn_agree | 5,823,480 [5,606,400, 6,064,680] | 5,859,120 [5,635,080, 6,105,120] | +35,640 [+0, +106,920] |
| b_rn_dis | 2,254,920 [2,109,240, 2,428,200] | 2,219,280 [2,085,840, 2,365,440] | -35,640 [-142,560, +0] |
| b_key_agree | 4,524,600 [4,305,000, 4,754,160] | 4,559,160 [4,334,040, 4,798,560] | +34,560 [+0, +103,680] |
| b_key_dis | 3,553,800 [3,277,680, 3,879,240] | 3,519,240 [3,249,960, 3,831,720] | -34,560 [-138,240, +0] |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_key_agree_local | 6,634,200 [6,382,920, 6,912,600] | 6,670,680 [6,420,480, 6,951,600] | +36,480 [+0, +109,440] |
| b_key_dis_local | 1,444,200 [1,301,040, 1,608,000] | 1,407,720 [1,284,960, 1,540,920] | -36,480 [-145,920, +0] |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| a_root_dis_dur | 545,880 [505,680, 585,600] | 547,560 [507,600, 587,520] | +1,680 [+0, +5,040] |
| a_root_dis_cells | 1,761 [1,619, 1,908] | 1,766 [1,623, 1,913] | +5 [+0, +15] |
| a_rn_dis_dur | 545,880 [505,680, 585,600] | 547,560 [507,600, 587,520] | +1,680 [+0, +5,040] |
| a_key_dis_dur | 240,600 [213,240, 268,200] | 240,360 [213,120, 267,960] | -240 [-960, +0] |
| b_root_dis_cells | 3,388 [3,114, 3,730] | 3,285 [3,075, 3,511] | -103 [-412, +0] |
| b_cls_a_cells | 252 [218, 287] | 250 [216, 284] | -2 [-8, +0] |
| b_cls_b_cells | 3,136 [2,871, 3,463] | 3,035 [2,828, 3,259] | -101 [-404, +0] |
| a_cls_a_dur | 26,520 [19,680, 33,600] | 26,520 [19,680, 33,600] | +0 [+0, +0] |
| a_cls_b_dur | 519,360 [481,920, 558,960] | 521,040 [483,600, 560,760] | +1,680 [+0, +5,040] |
| a_cls_a_cells | 83 [62, 105] | 83 [62, 105] | +0 [+0, +0] |
| a_cls_b_cells | 1,678 [1,543, 1,820] | 1,683 [1,550, 1,824] | +5 [+0, +15] |
| bucket exact | 4,245,720 [4,076,880, 4,432,080] | 4,272,720 [4,100,400, 4,455,600] | +27,000 [+0, +81,000] |
| bucket partial | 1,577,760 [1,500,240, 1,661,640] | 1,586,400 [1,509,120, 1,671,000] | +8,640 [+0, +25,920] |
| bucket key_disagree | 1,041,120 [960,960, 1,128,000] | 1,045,320 [964,320, 1,131,480] | +4,200 [+0, +12,600] |
| bucket quality_disagree | 89,760 [74,400, 105,120] | 90,720 [75,600, 106,320] | +960 [+0, +2,880] |
| bucket root_err | 1,124,040 [1,027,920, 1,242,240] | 1,083,240 [1,014,600, 1,153,680] | -40,800 [-163,200, +0] |
| batch_gate_count | 638 [578, 699] | 640 [580, 703] | +2 [+0, +6] |
| still_failing_variant_b | 638 [578, 699] | 640 [580, 703] | +2 [+0, +6] |
| still_failing_variant_a | 636 [576, 698] | 638 [579, 700] | +2 [+0, +6] |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| disappeared_variant_a | 2 [0, 5] | 2 [0, 5] | +0 [+0, +0] |

### default

| figure | before [95 %] | after [95 %] | change [95 %] |
|---|---|---|---|
| root agreement % | 86.0859 [84.8129, 87.0431] | 86.5909 [85.9763, 87.2172] | +0.5051 [+0.0000, +1.5721] |
| Roman-numeral agreement % | 72.0870 [70.6307, 73.3323] | 72.5282 [71.4510, 73.5642] | +0.4412 [+0.0000, +1.3733] |
| key agreement, home % | 56.0086 [53.1705, 58.5450] | 56.4364 [53.7168, 58.9624] | +0.4278 [+0.0000, +1.3317] |
| key agreement, local % | 82.1227 [80.4420, 83.6056] | 82.5743 [81.2577, 83.8437] | +0.4516 [+0.0000, +1.4057] |
| hard-stop duration (class (b) root disagree) | 1,049,640 [957,960, 1,165,080] | 1,009,320 [942,240, 1,078,080] | -40,320 [-161,280, +0] |
| class (a) root-disagree duration | 74,400 [63,840, 85,200] | 73,920 [63,360, 84,720] | -480 [-1,920, +0] |
| scored duration | 8,078,400 [7,764,480, 8,425,440] | 8,078,400 [7,764,480, 8,425,440] | +0 [+0, +0] |
| unscored duration | 40,320 [27,840, 53,760] | 40,320 [27,840, 53,760] | +0 [+0, +0] |
| variant (b) root-failing runs | 3,178 [2,940, 3,466] | 3,103 [2,904, 3,312] | -75 [-300, +0] |
| variant (a) root-failing runs | 1,694 [1,563, 1,833] | 1,699 [1,567, 1,838] | +5 [+0, +15] |
| b_root_agree | 6,954,360 [6,681,600, 7,245,840] | 6,995,160 [6,721,440, 7,297,800] | +40,800 [+0, +122,400] |
| b_root_dis | 1,124,040 [1,027,920, 1,242,240] | 1,083,240 [1,014,600, 1,153,680] | -40,800 [-163,200, +0] |
| b_rn_agree | 5,823,480 [5,606,400, 6,064,680] | 5,859,120 [5,635,080, 6,105,120] | +35,640 [+0, +106,920] |
| b_rn_dis | 2,254,920 [2,109,240, 2,428,200] | 2,219,280 [2,085,840, 2,365,440] | -35,640 [-142,560, +0] |
| b_key_agree | 4,524,600 [4,305,000, 4,754,160] | 4,559,160 [4,334,040, 4,798,560] | +34,560 [+0, +103,680] |
| b_key_dis | 3,553,800 [3,277,680, 3,879,240] | 3,519,240 [3,249,960, 3,831,720] | -34,560 [-138,240, +0] |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_key_agree_local | 6,634,200 [6,382,920, 6,912,600] | 6,670,680 [6,420,480, 6,951,600] | +36,480 [+0, +109,440] |
| b_key_dis_local | 1,444,200 [1,301,040, 1,608,000] | 1,407,720 [1,284,960, 1,540,920] | -36,480 [-145,920, +0] |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| a_root_dis_dur | 545,880 [505,680, 585,600] | 547,560 [507,600, 587,520] | +1,680 [+0, +5,040] |
| a_root_dis_cells | 1,761 [1,619, 1,908] | 1,766 [1,623, 1,913] | +5 [+0, +15] |
| a_rn_dis_dur | 545,880 [505,680, 585,600] | 547,560 [507,600, 587,520] | +1,680 [+0, +5,040] |
| a_key_dis_dur | 240,600 [213,240, 268,200] | 240,360 [213,120, 267,960] | -240 [-960, +0] |
| b_root_dis_cells | 3,388 [3,114, 3,730] | 3,285 [3,075, 3,511] | -103 [-412, +0] |
| b_cls_a_cells | 252 [218, 287] | 250 [216, 284] | -2 [-8, +0] |
| b_cls_b_cells | 3,136 [2,871, 3,463] | 3,035 [2,828, 3,259] | -101 [-404, +0] |
| a_cls_a_dur | 26,520 [19,680, 33,600] | 26,520 [19,680, 33,600] | +0 [+0, +0] |
| a_cls_b_dur | 519,360 [481,920, 558,960] | 521,040 [483,600, 560,760] | +1,680 [+0, +5,040] |
| a_cls_a_cells | 83 [62, 105] | 83 [62, 105] | +0 [+0, +0] |
| a_cls_b_cells | 1,678 [1,543, 1,820] | 1,683 [1,550, 1,824] | +5 [+0, +15] |
| bucket exact | 4,245,720 [4,076,880, 4,432,080] | 4,272,720 [4,100,400, 4,455,600] | +27,000 [+0, +81,000] |
| bucket partial | 1,577,760 [1,500,240, 1,661,640] | 1,586,400 [1,509,120, 1,671,000] | +8,640 [+0, +25,920] |
| bucket key_disagree | 1,041,120 [960,960, 1,128,000] | 1,045,320 [964,320, 1,131,480] | +4,200 [+0, +12,600] |
| bucket quality_disagree | 89,760 [74,400, 105,120] | 90,720 [75,600, 106,320] | +960 [+0, +2,880] |
| bucket root_err | 1,124,040 [1,027,920, 1,242,240] | 1,083,240 [1,014,600, 1,153,680] | -40,800 [-163,200, +0] |
| batch_gate_count | 638 [578, 699] | 640 [580, 703] | +2 [+0, +6] |
| still_failing_variant_b | 638 [578, 699] | 640 [580, 703] | +2 [+0, +6] |
| still_failing_variant_a | 636 [576, 698] | 638 [579, 700] | +2 [+0, +6] |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| disappeared_variant_a | 2 [0, 5] | 2 [0, 5] | +0 [+0, +0] |

The left-out chorales' durations (ticks; the `.ours.json` length, and the scored duration the before side graded):

| chorale | baroque length / scored before | jazz length / scored before | default length / scored before |
|---|---|---|---|
| bwv140.7 | 32,640 / — | 32,640 / — | 32,640 / — |
| bwv190.7 | 61,440 / — | 61,440 / — | 61,440 / — |
| bwv244.40 | 30,720 / — | 30,720 / — | 30,720 / — |
| bwv245.40 | 53,760 / — | 53,760 / — | 53,760 / — |
| bwv279 | 30,720 / — | 30,720 / — | 30,720 / — |
| bwv324 | 20,160 / — | 20,160 / — | 20,160 / — |
| bwv348 | 30,720 / — | 30,720 / — | 30,720 / — |
| bwv374 | 36,960 / — | 36,960 / — | 36,960 / — |
| bwv48.3 | 19,680 / — | 19,680 / — | 19,680 / — |
| bwv62.6 | 15,360 / — | 15,360 / — | 15,360 / — |
| all | 332,160 / 0 | 332,160 / 0 | 332,160 / 0 |

Inputs (#16): music21 9.9.1; 326 score files, combined sha256 `8d50663fc27d1fa28007de7f659801f437ead6b5e543a181df79a00c3ead35db`; 326 When in Rome analysis.txt files, combined sha256 `0ee72d1ddacff0ccb11a675142e524b3dc12e1693f3df7c88e71e480a8a2b20f`; before: reads the scores yes, offsets file `C:\Users\vince\AppData\Local\Temp\claude\s\315449111004\scratchpad\wt-W\tools\robust_stop\corpus_transposition_offsets.json` sha256 `f1bc3e3765fe266735d6808e32202ccbc54915dd500a21800feaccf751dce10d`, leave-out list `C:\Users\vince\AppData\Local\Temp\claude\s\315449111004\scratchpad\wt-W\tools\wir_placement_exclusions.json` sha256 `dac4f092e3c9ba9062958e2836914a95f54b5d29eed0e8321a756087d8f0a3e7`; after: reads the scores yes, offsets file `C:\s\MS\tools\robust_stop\corpus_transposition_offsets.json` sha256 `9056ea69637e5d4311f87393cb33ab37d98405f3ce7b29f64aa9c47ecda7801b`, leave-out list `C:\s\MS\tools\wir_placement_exclusions.json` sha256 `d7f750575ce98e1382b263e238ed4424964f64723bddc0e790699ada7c38f903`. Every file's own hash is in `wir_placement_checks.json` (`fingerprints`).

Not done here (the protocol's check 5, for the commit run): the outgoing reference snapshot, the generated manifest and the user's ratification of the re-baseline.
