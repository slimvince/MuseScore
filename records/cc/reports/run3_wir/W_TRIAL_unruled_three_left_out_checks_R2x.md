# The five checks of the When in Rome alignment repair (OI-390)

Generated 2026-12-22T07:44:07+01:00 by `wir_placement_check.py` (no number typed by hand), role `placement`. The protocol: block (A) of `docs/rules/gate_and_preset_policy.md`, the bullet that begins "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS". Before: `C:\Users\vince\AppData\Local\Temp\claude\s\651506836664\scratchpad\W\land\tools`; after: `C:\Users\vince\AppData\Local\Temp\claude\s\651506836664\scratchpad\W\trial_Wx\tools`, each read through its own loader in its own process.

## Summary

- check 1 (our analysis did not change): **held**
- check 2 (every moved label accounted for): **held**
- check 3 (music21's whole-file placement and the root test): **held**
- check 4 (every moved run explained): **held**
- check replica (each side reproduces its own a8 summary, its dump equals its loader, and its loader stops on no stem): **held**
- the replica per preset: baroque before yes / after yes, jazz before yes / after yes, default before yes / after yes
- before: dump equals the loader: yes; the loader stops on: no stem; leave-out list: none
- after: dump equals the loader: yes; the loader stops on: no stem; leave-out list: bwv140.7, bwv190.7, bwv244.40, bwv245.40, bwv279, bwv324, bwv348, bwv374, bwv48.3, bwv62.6
- every judged check held: **yes**

## Check 1 — our analysis did not change

17644 `.ours.json` hashes compared; differing: 0.

## Check 2 — every moved label accounted for

| cause | labels | chorales |
|---|---|---|
| split bar | 806 | 149 |
| beat unit | 23 | 1 |
| pickup | 227 | 213 |
| other | 65 | 2 |
| repeat unfolded | 287 | 6 |
| left out (OI-405) | 547 | 10 |
| UNEXPLAINED | 0 | 0 |
| all | 1955 | 243 |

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
- bwv190.7: TRIAL ONLY (scratch): condition (c) refuses the unfolding
- bwv244.40: a written-out repeat whose first and second endings the analysis gives only in Note lines
- bwv245.40: TRIAL ONLY (scratch): condition (c) refuses the unfolding
- bwv279: TRIAL ONLY (scratch): condition (c) refuses the unfolding
- bwv324: the score's ten-beat bar 7 is 18 beats in the analysis (it switches to 16/4 and 2/4)
- bwv348: a written-out repeat whose first and second endings the analysis gives only in Note lines
- bwv374: after its split bars are joined, the score still has one bar more than the analysis near the end (a three-beat bar 19)
- bwv48.3: a one-beat bar 5 in the score shifts its barlines by a beat against the analysis's
- bwv62.6: the analysis is in A minor, the score in G minor (two flats), and no shift fits the labels (20 of 39 at best)

Labels classed 'other', by chorale:

- bwv261: 31 labels (shifts -1920×29, -960×2); the score writes a bar at or before this one with another length than its own meter, so the old anchors (the analysis's numbering, a count on the score's metrical grid) are off from there on: bar 11 written 2 quarters (14), the score's meter 4/4 gives 4, the file's 2/4
- bwv4.8: 34 labels (shifts -1920×29, -1440×5); the score writes a bar at or before this one with another length than its own meter, so the old anchors (the analysis's numbering, a count on the score's metrical grid) are off from there on: bar 4 written 3 quarters (4), the score's meter 4/4 gives 4, the file's 4/4

Against run 2's committed `ticks_after.json` (every chorale with a differing label):

| chorale | labels differing | labels in run 2 | labels here | cause |
|---|---|---|---|---|
| bwv110.7 | 45 | 44 | 49 | repeat unfolded: re-placed (run 2 graded it on the old placement), its second-pass labels added |
| bwv112.5 | 53 | 52 | 72 | repeat unfolded: re-placed (run 2 graded it on the old placement), its second-pass labels added |
| bwv140.7 | 69 | 69 | 0 | left out (OI-405): its labels are gone |
| bwv190.7 | 59 | 59 | 0 | left out (OI-405): its labels are gone |
| bwv20.7 | 45 | 44 | 71 | repeat unfolded: re-placed (run 2 graded it on the old placement), its second-pass labels added |
| bwv227.1 | 47 | 47 | 68 | repeat unfolded: re-placed (run 2 graded it on the old placement), its second-pass labels added |
| bwv244.40 | 49 | 49 | 0 | left out (OI-405): its labels are gone |
| bwv245.40 | 88 | 88 | 0 | left out (OI-405): its labels are gone |
| bwv277 | 62 | 61 | 85 | repeat unfolded: re-placed (run 2 graded it on the old placement), its second-pass labels added |
| bwv279 | 52 | 52 | 0 | left out (OI-405): its labels are gone |
| bwv324 | 22 | 22 | 0 | left out (OI-405): its labels are gone |
| bwv348 | 50 | 50 | 0 | left out (OI-405): its labels are gone |
| bwv366 | 39 | 39 | 59 | repeat unfolded: re-placed (run 2 graded it on the old placement), its second-pass labels added |
| bwv374 | 82 | 82 | 0 | left out (OI-405): its labels are gone |
| bwv48.3 | 37 | 37 | 0 | left out (OI-405): its labels are gone |
| bwv62.6 | 39 | 39 | 0 | left out (OI-405): its labels are gone |

## Check 3 — music21's whole-file placement and the root test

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

**The root test** (run 2's `root_sounding` measure at the label's tick; threshold 85 %): after 17,287 of 17,988 labels sound, before 16,864 of 18,418. Chorales under 85 % after: 2.

| chorale | sounding / labels | share | share before | cause found |
|---|---|---|---|---|
| bwv226.2 | 1 / 112 | 0.9 % | 5.4 % | transposition: raised 3 semitones, 111 of 112 sound |
| bwv364 | 32 / 38 | 84.2 % | 81.6 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 33, music21 32, a shift of 480 ticks 24 of 38); an eighth after the label 38 of 38 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |

## Check 4 — the root-failing runs and the mapping

| preset | variant | runs before | runs after | added | removed | duration changed | mapping rows changed |
|---|---|---|---|---|---|---|---|
| baroque | a | 1,468 | 1,694 | 277 | 51 | 24 |  |
| baroque | b | 4,547 | 3,178 | 429 | 1798 | 56 | 201 |
| jazz | a | 1,468 | 1,694 | 277 | 51 | 24 |  |
| jazz | b | 4,547 | 3,178 | 429 | 1798 | 56 | 201 |
| default | a | 1,468 | 1,694 | 277 | 51 | 24 |  |
| default | b | 4,547 | 3,178 | 429 | 1798 | 56 | 201 |

- baroque: moved runs by the causes in their chorale: pickup, split bar: 1627, left out (OI-405): 398, pickup, repeat unfolded: 190, pickup: 141, split bar: 107, repeat unfolded: 77, other, pickup, split bar: 37, other, pickup: 30, beat unit: 28
- jazz: moved runs by the causes in their chorale: pickup, split bar: 1627, left out (OI-405): 398, pickup, repeat unfolded: 190, pickup: 141, split bar: 107, repeat unfolded: 77, other, pickup, split bar: 37, other, pickup: 30, beat unit: 28
- default: moved runs by the causes in their chorale: pickup, split bar: 1627, left out (OI-405): 398, pickup, repeat unfolded: 190, pickup: 141, split bar: 107, repeat unfolded: 77, other, pickup, split bar: 37, other, pickup: 30, beat unit: 28

Every other graded figure that moves (named; values in check 5): baroque: root agreement %, Roman-numeral agreement %, key agreement, home %, key agreement, local %, hard-stop duration (class (b) root disagree), class (a) root-disagree duration, scored duration, unscored duration, variant (b) root-failing runs, variant (a) root-failing runs, b_root_agree, b_root_dis, b_rn_agree, b_rn_dis, b_key_agree, b_key_dis, b_key_agree_local, b_key_dis_local, a_root_dis_dur, a_root_dis_cells, a_rn_dis_dur, a_key_dis_dur, b_root_dis_cells, b_cls_a_cells, b_cls_b_cells, a_cls_a_dur, a_cls_b_dur, a_cls_a_cells, a_cls_b_cells, bucket exact, bucket partial, bucket key_disagree, bucket quality_disagree, bucket root_err, batch_gate_count, still_failing_variant_b, still_failing_variant_a, disappeared_variant_a; jazz: root agreement %, Roman-numeral agreement %, key agreement, home %, key agreement, local %, hard-stop duration (class (b) root disagree), class (a) root-disagree duration, scored duration, unscored duration, variant (b) root-failing runs, variant (a) root-failing runs, b_root_agree, b_root_dis, b_rn_agree, b_rn_dis, b_key_agree, b_key_dis, b_key_agree_local, b_key_dis_local, a_root_dis_dur, a_root_dis_cells, a_rn_dis_dur, a_key_dis_dur, b_root_dis_cells, b_cls_a_cells, b_cls_b_cells, a_cls_a_dur, a_cls_b_dur, a_cls_a_cells, a_cls_b_cells, bucket exact, bucket partial, bucket key_disagree, bucket quality_disagree, bucket root_err, batch_gate_count, still_failing_variant_b, still_failing_variant_a, disappeared_variant_a; default: root agreement %, Roman-numeral agreement %, key agreement, home %, key agreement, local %, hard-stop duration (class (b) root disagree), class (a) root-disagree duration, scored duration, unscored duration, variant (b) root-failing runs, variant (a) root-failing runs, b_root_agree, b_root_dis, b_rn_agree, b_rn_dis, b_key_agree, b_key_dis, b_key_agree_local, b_key_dis_local, a_root_dis_dur, a_root_dis_cells, a_rn_dis_dur, a_key_dis_dur, b_root_dis_cells, b_cls_a_cells, b_cls_b_cells, a_cls_a_dur, a_cls_b_dur, a_cls_a_cells, a_cls_b_cells, bucket exact, bucket partial, bucket key_disagree, bucket quality_disagree, bucket root_err, batch_gate_count, still_failing_variant_b, still_failing_variant_a, disappeared_variant_a.

Every moved run, with its chorale's causes, is in `wir_placement_checks.json` (`check4`).

## Check 5 — the table (every a8 figure, before and after, 95 % intervals)

Intervals: percentile, 2000 draws resampling the chorales (paired, over the union of the two sides' chorales; a chorale graded on one side only counts zero on the other), seed 20261222. The before is the a8 run given as `--before-a8`.

### baroque

| figure | before [95 %] | after [95 %] | change [95 %] |
|---|---|---|---|
| root agreement % | 77.0341 [75.1710, 78.7471] | 86.0859 [84.8784, 87.0456] | +9.0518 [+7.5196, +10.7510] |
| Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 72.0870 [70.7672, 73.3781] | +7.9686 [+6.6091, +9.4973] |
| key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.0086 [53.2840, 58.6982] | -0.1340 [-0.9106, +0.4731] |
| key agreement, local % | 78.4161 [76.7163, 80.0851] | 82.1227 [80.5423, 83.6500] | +3.7066 [+2.8603, +4.7157] |
| hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,049,640 [951,840, 1,152,960] | -767,640 [-940,200, -622,440] |
| class (a) root-disagree duration | 89,040 [76,560, 101,520] | 74,400 [63,360, 85,440] | -14,640 [-21,840, -8,160] |
| scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,078,400 [7,719,840, 8,432,160] | -222,240 [-466,080, -18,240] |
| unscored duration | 186,720 [140,160, 267,360] | 40,320 [28,800, 53,760] | -146,400 [-224,160, -104,160] |
| variant (b) root-failing runs | 4,547 [4,178, 4,939] | 3,178 [2,913, 3,446] | -1,369 [-1,706, -1,087] |
| variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,694 [1,554, 1,843] | +226 [+161, +286] |
| b_root_agree | 6,394,320 [6,120,600, 6,673,920] | 6,954,360 [6,649,800, 7,269,000] | +560,040 [+399,720, +710,400] |
| b_root_dis | 1,906,320 [1,734,480, 2,099,040] | 1,124,040 [1,023,840, 1,231,920] | -782,280 [-957,840, -634,080] |
| b_rn_agree | 5,322,240 [5,090,160, 5,561,760] | 5,823,480 [5,576,160, 6,086,040] | +501,240 [+373,680, +627,960] |
| b_rn_dis | 2,978,400 [2,769,840, 3,203,400] | 2,254,920 [2,093,040, 2,409,360] | -723,480 [-907,560, -566,640] |
| b_key_agree | 4,660,200 [4,410,960, 4,923,720] | 4,524,600 [4,277,880, 4,776,120] | -135,600 [-319,920, +6,000] |
| b_key_dis | 3,640,440 [3,356,400, 3,945,480] | 3,553,800 [3,258,960, 3,873,240] | -86,640 [-173,040, -16,320] |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_key_agree_local | 6,509,040 [6,243,240, 6,795,480] | 6,634,200 [6,344,760, 6,935,520] | +125,160 [-50,040, +274,560] |
| b_key_dis_local | 1,791,600 [1,627,320, 1,961,280] | 1,444,200 [1,297,200, 1,595,160] | -347,400 [-453,000, -258,720] |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| a_root_dis_dur | 472,800 [430,200, 515,160] | 545,880 [504,360, 586,920] | +73,080 [+49,320, +95,640] |
| a_root_dis_cells | 1,524 [1,384, 1,675] | 1,761 [1,612, 1,921] | +237 [+167, +299] |
| a_rn_dis_dur | 472,800 [430,200, 515,160] | 545,880 [504,360, 586,920] | +73,080 [+49,320, +95,640] |
| a_key_dis_dur | 217,560 [190,200, 244,680] | 240,600 [213,120, 267,600] | +23,040 [+10,200, +35,400] |
| b_root_dis_cells | 4,980 [4,558, 5,424] | 3,388 [3,091, 3,704] | -1,592 [-1,966, -1,281] |
| b_cls_a_cells | 286 [248, 324] | 252 [214, 288] | -34 [-50, -19] |
| b_cls_b_cells | 4,694 [4,278, 5,136] | 3,136 [2,848, 3,439] | -1,558 [-1,925, -1,256] |
| a_cls_a_dur | 22,200 [16,320, 28,560] | 26,520 [19,680, 34,200] | +4,320 [+1,200, +7,680] |
| a_cls_b_dur | 450,600 [409,560, 490,920] | 519,360 [480,480, 559,440] | +68,760 [+46,440, +90,240] |
| a_cls_a_cells | 72 [53, 93] | 83 [61, 107] | +11 [+3, +21] |
| a_cls_b_cells | 1,452 [1,317, 1,595] | 1,678 [1,534, 1,829] | +226 [+161, +285] |
| bucket exact | 3,845,400 [3,667,080, 4,032,240] | 4,245,720 [4,056,480, 4,444,080] | +400,320 [+300,720, +499,080] |
| bucket partial | 1,476,840 [1,399,920, 1,558,680] | 1,577,760 [1,493,640, 1,665,000] | +100,920 [+63,720, +136,440] |
| bucket key_disagree | 960,960 [887,160, 1,038,000] | 1,041,120 [957,720, 1,128,360] | +80,160 [+43,560, +114,480] |
| bucket quality_disagree | 111,120 [94,440, 127,920] | 89,760 [74,160, 104,760] | -21,360 [-32,160, -11,880] |
| bucket root_err | 1,906,320 [1,734,480, 2,099,040] | 1,124,040 [1,023,840, 1,231,920] | -782,280 [-957,840, -634,080] |
| batch_gate_count | 515 [458, 571] | 638 [577, 697] | +123 [+90, +155] |
| still_failing_variant_b | 515 [458, 571] | 638 [577, 697] | +123 [+90, +155] |
| still_failing_variant_a | 506 [450, 561] | 636 [575, 696] | +130 [+97, +161] |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| disappeared_variant_a | 9 [3, 16] | 2 [0, 5] | -7 [-13, -2] |

### jazz

| figure | before [95 %] | after [95 %] | change [95 %] |
|---|---|---|---|
| root agreement % | 77.0341 [75.1710, 78.7471] | 86.0859 [84.8784, 87.0456] | +9.0518 [+7.5196, +10.7510] |
| Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 72.0870 [70.7672, 73.3781] | +7.9686 [+6.6091, +9.4973] |
| key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.0086 [53.2840, 58.6982] | -0.1340 [-0.9106, +0.4731] |
| key agreement, local % | 78.4161 [76.7163, 80.0851] | 82.1227 [80.5423, 83.6500] | +3.7066 [+2.8603, +4.7157] |
| hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,049,640 [951,840, 1,152,960] | -767,640 [-940,200, -622,440] |
| class (a) root-disagree duration | 89,040 [76,560, 101,520] | 74,400 [63,360, 85,440] | -14,640 [-21,840, -8,160] |
| scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,078,400 [7,719,840, 8,432,160] | -222,240 [-466,080, -18,240] |
| unscored duration | 186,720 [140,160, 267,360] | 40,320 [28,800, 53,760] | -146,400 [-224,160, -104,160] |
| variant (b) root-failing runs | 4,547 [4,178, 4,939] | 3,178 [2,913, 3,446] | -1,369 [-1,706, -1,087] |
| variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,694 [1,554, 1,843] | +226 [+161, +286] |
| b_root_agree | 6,394,320 [6,120,600, 6,673,920] | 6,954,360 [6,649,800, 7,269,000] | +560,040 [+399,720, +710,400] |
| b_root_dis | 1,906,320 [1,734,480, 2,099,040] | 1,124,040 [1,023,840, 1,231,920] | -782,280 [-957,840, -634,080] |
| b_rn_agree | 5,322,240 [5,090,160, 5,561,760] | 5,823,480 [5,576,160, 6,086,040] | +501,240 [+373,680, +627,960] |
| b_rn_dis | 2,978,400 [2,769,840, 3,203,400] | 2,254,920 [2,093,040, 2,409,360] | -723,480 [-907,560, -566,640] |
| b_key_agree | 4,660,200 [4,410,960, 4,923,720] | 4,524,600 [4,277,880, 4,776,120] | -135,600 [-319,920, +6,000] |
| b_key_dis | 3,640,440 [3,356,400, 3,945,480] | 3,553,800 [3,258,960, 3,873,240] | -86,640 [-173,040, -16,320] |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_key_agree_local | 6,509,040 [6,243,240, 6,795,480] | 6,634,200 [6,344,760, 6,935,520] | +125,160 [-50,040, +274,560] |
| b_key_dis_local | 1,791,600 [1,627,320, 1,961,280] | 1,444,200 [1,297,200, 1,595,160] | -347,400 [-453,000, -258,720] |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| a_root_dis_dur | 472,800 [430,200, 515,160] | 545,880 [504,360, 586,920] | +73,080 [+49,320, +95,640] |
| a_root_dis_cells | 1,524 [1,384, 1,675] | 1,761 [1,612, 1,921] | +237 [+167, +299] |
| a_rn_dis_dur | 472,800 [430,200, 515,160] | 545,880 [504,360, 586,920] | +73,080 [+49,320, +95,640] |
| a_key_dis_dur | 217,560 [190,200, 244,680] | 240,600 [213,120, 267,600] | +23,040 [+10,200, +35,400] |
| b_root_dis_cells | 4,980 [4,558, 5,424] | 3,388 [3,091, 3,704] | -1,592 [-1,966, -1,281] |
| b_cls_a_cells | 286 [248, 324] | 252 [214, 288] | -34 [-50, -19] |
| b_cls_b_cells | 4,694 [4,278, 5,136] | 3,136 [2,848, 3,439] | -1,558 [-1,925, -1,256] |
| a_cls_a_dur | 22,200 [16,320, 28,560] | 26,520 [19,680, 34,200] | +4,320 [+1,200, +7,680] |
| a_cls_b_dur | 450,600 [409,560, 490,920] | 519,360 [480,480, 559,440] | +68,760 [+46,440, +90,240] |
| a_cls_a_cells | 72 [53, 93] | 83 [61, 107] | +11 [+3, +21] |
| a_cls_b_cells | 1,452 [1,317, 1,595] | 1,678 [1,534, 1,829] | +226 [+161, +285] |
| bucket exact | 3,845,400 [3,667,080, 4,032,240] | 4,245,720 [4,056,480, 4,444,080] | +400,320 [+300,720, +499,080] |
| bucket partial | 1,476,840 [1,399,920, 1,558,680] | 1,577,760 [1,493,640, 1,665,000] | +100,920 [+63,720, +136,440] |
| bucket key_disagree | 960,960 [887,160, 1,038,000] | 1,041,120 [957,720, 1,128,360] | +80,160 [+43,560, +114,480] |
| bucket quality_disagree | 111,120 [94,440, 127,920] | 89,760 [74,160, 104,760] | -21,360 [-32,160, -11,880] |
| bucket root_err | 1,906,320 [1,734,480, 2,099,040] | 1,124,040 [1,023,840, 1,231,920] | -782,280 [-957,840, -634,080] |
| batch_gate_count | 515 [458, 571] | 638 [577, 697] | +123 [+90, +155] |
| still_failing_variant_b | 515 [458, 571] | 638 [577, 697] | +123 [+90, +155] |
| still_failing_variant_a | 506 [450, 561] | 636 [575, 696] | +130 [+97, +161] |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| disappeared_variant_a | 9 [3, 16] | 2 [0, 5] | -7 [-13, -2] |

### default

| figure | before [95 %] | after [95 %] | change [95 %] |
|---|---|---|---|
| root agreement % | 77.0341 [75.1710, 78.7471] | 86.0859 [84.8784, 87.0456] | +9.0518 [+7.5196, +10.7510] |
| Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 72.0870 [70.7672, 73.3781] | +7.9686 [+6.6091, +9.4973] |
| key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.0086 [53.2840, 58.6982] | -0.1340 [-0.9106, +0.4731] |
| key agreement, local % | 78.4161 [76.7163, 80.0851] | 82.1227 [80.5423, 83.6500] | +3.7066 [+2.8603, +4.7157] |
| hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,049,640 [951,840, 1,152,960] | -767,640 [-940,200, -622,440] |
| class (a) root-disagree duration | 89,040 [76,560, 101,520] | 74,400 [63,360, 85,440] | -14,640 [-21,840, -8,160] |
| scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,078,400 [7,719,840, 8,432,160] | -222,240 [-466,080, -18,240] |
| unscored duration | 186,720 [140,160, 267,360] | 40,320 [28,800, 53,760] | -146,400 [-224,160, -104,160] |
| variant (b) root-failing runs | 4,547 [4,178, 4,939] | 3,178 [2,913, 3,446] | -1,369 [-1,706, -1,087] |
| variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,694 [1,554, 1,843] | +226 [+161, +286] |
| b_root_agree | 6,394,320 [6,120,600, 6,673,920] | 6,954,360 [6,649,800, 7,269,000] | +560,040 [+399,720, +710,400] |
| b_root_dis | 1,906,320 [1,734,480, 2,099,040] | 1,124,040 [1,023,840, 1,231,920] | -782,280 [-957,840, -634,080] |
| b_rn_agree | 5,322,240 [5,090,160, 5,561,760] | 5,823,480 [5,576,160, 6,086,040] | +501,240 [+373,680, +627,960] |
| b_rn_dis | 2,978,400 [2,769,840, 3,203,400] | 2,254,920 [2,093,040, 2,409,360] | -723,480 [-907,560, -566,640] |
| b_key_agree | 4,660,200 [4,410,960, 4,923,720] | 4,524,600 [4,277,880, 4,776,120] | -135,600 [-319,920, +6,000] |
| b_key_dis | 3,640,440 [3,356,400, 3,945,480] | 3,553,800 [3,258,960, 3,873,240] | -86,640 [-173,040, -16,320] |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_key_agree_local | 6,509,040 [6,243,240, 6,795,480] | 6,634,200 [6,344,760, 6,935,520] | +125,160 [-50,040, +274,560] |
| b_key_dis_local | 1,791,600 [1,627,320, 1,961,280] | 1,444,200 [1,297,200, 1,595,160] | -347,400 [-453,000, -258,720] |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| a_root_dis_dur | 472,800 [430,200, 515,160] | 545,880 [504,360, 586,920] | +73,080 [+49,320, +95,640] |
| a_root_dis_cells | 1,524 [1,384, 1,675] | 1,761 [1,612, 1,921] | +237 [+167, +299] |
| a_rn_dis_dur | 472,800 [430,200, 515,160] | 545,880 [504,360, 586,920] | +73,080 [+49,320, +95,640] |
| a_key_dis_dur | 217,560 [190,200, 244,680] | 240,600 [213,120, 267,600] | +23,040 [+10,200, +35,400] |
| b_root_dis_cells | 4,980 [4,558, 5,424] | 3,388 [3,091, 3,704] | -1,592 [-1,966, -1,281] |
| b_cls_a_cells | 286 [248, 324] | 252 [214, 288] | -34 [-50, -19] |
| b_cls_b_cells | 4,694 [4,278, 5,136] | 3,136 [2,848, 3,439] | -1,558 [-1,925, -1,256] |
| a_cls_a_dur | 22,200 [16,320, 28,560] | 26,520 [19,680, 34,200] | +4,320 [+1,200, +7,680] |
| a_cls_b_dur | 450,600 [409,560, 490,920] | 519,360 [480,480, 559,440] | +68,760 [+46,440, +90,240] |
| a_cls_a_cells | 72 [53, 93] | 83 [61, 107] | +11 [+3, +21] |
| a_cls_b_cells | 1,452 [1,317, 1,595] | 1,678 [1,534, 1,829] | +226 [+161, +285] |
| bucket exact | 3,845,400 [3,667,080, 4,032,240] | 4,245,720 [4,056,480, 4,444,080] | +400,320 [+300,720, +499,080] |
| bucket partial | 1,476,840 [1,399,920, 1,558,680] | 1,577,760 [1,493,640, 1,665,000] | +100,920 [+63,720, +136,440] |
| bucket key_disagree | 960,960 [887,160, 1,038,000] | 1,041,120 [957,720, 1,128,360] | +80,160 [+43,560, +114,480] |
| bucket quality_disagree | 111,120 [94,440, 127,920] | 89,760 [74,160, 104,760] | -21,360 [-32,160, -11,880] |
| bucket root_err | 1,906,320 [1,734,480, 2,099,040] | 1,124,040 [1,023,840, 1,231,920] | -782,280 [-957,840, -634,080] |
| batch_gate_count | 515 [458, 571] | 638 [577, 697] | +123 [+90, +155] |
| still_failing_variant_b | 515 [458, 571] | 638 [577, 697] | +123 [+90, +155] |
| still_failing_variant_a | 506 [450, 561] | 636 [575, 696] | +130 [+97, +161] |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| disappeared_variant_a | 9 [3, 16] | 2 [0, 5] | -7 [-13, -2] |

The left-out chorales' durations (ticks; the `.ours.json` length, and the scored duration the before side graded):

| chorale | baroque length / scored before | jazz length / scored before | default length / scored before |
|---|---|---|---|
| bwv140.7 | 32,640 / 31,200 | 32,640 / 31,200 | 32,640 / 31,200 |
| bwv190.7 | 61,440 / 60,960 | 61,440 / 60,960 | 61,440 / 60,960 |
| bwv244.40 | 30,720 / 30,720 | 30,720 / 30,720 | 30,720 / 30,720 |
| bwv245.40 | 53,760 / 53,280 | 53,760 / 53,280 | 53,760 / 53,280 |
| bwv279 | 30,720 / 30,240 | 30,720 / 30,240 | 30,720 / 30,240 |
| bwv324 | 20,160 / 20,160 | 20,160 / 20,160 | 20,160 / 20,160 |
| bwv348 | 30,720 / 30,240 | 30,720 / 30,240 | 30,720 / 30,240 |
| bwv374 | 36,960 / 36,000 | 36,960 / 36,000 | 36,960 / 36,000 |
| bwv48.3 | 19,680 / 18,720 | 19,680 / 18,720 | 19,680 / 18,720 |
| bwv62.6 | 15,360 / 14,880 | 15,360 / 14,880 | 15,360 / 14,880 |
| all | 332,160 / 326,400 | 332,160 / 326,400 | 332,160 / 326,400 |

Inputs (#16): music21 9.9.1; 326 score files, combined sha256 `8d50663fc27d1fa28007de7f659801f437ead6b5e543a181df79a00c3ead35db`; 326 When in Rome analysis.txt files, combined sha256 `0ee72d1ddacff0ccb11a675142e524b3dc12e1693f3df7c88e71e480a8a2b20f`; before: reads the scores no (the grader before run 2), offsets file `C:\Users\vince\AppData\Local\Temp\claude\s\651506836664\scratchpad\W\land\tools\robust_stop\corpus_transposition_offsets.json` sha256 `f1bc3e3765fe266735d6808e32202ccbc54915dd500a21800feaccf751dce10d`, leave-out list `None` sha256 `None`; after: reads the scores yes, offsets file `C:\Users\vince\AppData\Local\Temp\claude\s\651506836664\scratchpad\W\trial_Wx\tools\robust_stop\corpus_transposition_offsets.json` sha256 `f1bc3e3765fe266735d6808e32202ccbc54915dd500a21800feaccf751dce10d`, leave-out list `C:\Users\vince\AppData\Local\Temp\claude\s\651506836664\scratchpad\W\trial_Wx\tools\wir_placement_exclusions.json` sha256 `09986f6d65ea18da0409eb403dc6cbfa783f3bf30c1684e7f84edb140726f123`. Every file's own hash is in `wir_placement_checks.json` (`fingerprints`).

Not done here (the protocol's check 5, for the commit run): the outgoing reference snapshot, the generated manifest and the user's ratification of the re-baseline.
