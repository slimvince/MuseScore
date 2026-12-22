# The five checks of the When in Rome alignment repair (OI-390)

Generated 2026-12-22T01:46:15+01:00 by `tools/wir_placement_check.py` (no number typed by hand). The protocol: block (A) of `docs/rules/gate_and_preset_policy.md`, the bullet that begins "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS".

## Summary

- check 1 (our analysis did not change): **held**
- check 2 (every moved label accounted for): **held**
- check 4 (every moved run explained): **held**
- check 3 (music21's whole-file placement): **NOT HELD**
- the replica (per-chorale figures recomputed with a8's own primitives) reproduces the a8 summaries: baroque before yes / after yes, jazz before yes / after yes, default before yes / after yes

## Check 1 — our analysis did not change

17644 `.ours.json` hashes compared; differing: 0.

## Check 2 — every moved label accounted for

| cause | labels moved here | chorales here | M4 labels | M4 chorales |
|---|---|---|---|---|
| split bar | 806 | 149 | 838 | 156 |
| beat unit | 23 | 1 | 23 | 1 |
| pickup | 223 | 209 | 233 | 219 |
| other | 65 | 2 | — | — |
| UNEXPLAINED | 0 | 0 | — | — |
| all | 1117 | 227 | 1094 | — |

Chorales left on the old measure-anchor placement (no usable score; listed, not moved): 15.

- bwv110.7: the file's last measure (10) is not the score's last bar (11): the bar counts differ
- bwv112.5: the file's last measure (10) is not the score's last bar (14): the bar counts differ
- bwv140.7: labels in measures not among the score's bars: [18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]
- bwv190.7: the file's last measure (18) is not the score's last bar (32): the bar counts differ
- bwv20.7: the file's last measure (10) is not the score's last bar (16): the bar counts differ
- bwv227.1: the file's last measure (13) is not the score's last bar (19): the bar counts differ
- bwv244.40: the file's last measure (12) is not the score's last bar (16): the bar counts differ
- bwv245.40: the file's last measure (21) is not the score's last bar (28): the bar counts differ
- bwv277: the file's last measure (12) is not the score's last bar (16): the bar counts differ
- bwv279: the file's last measure (12) is not the score's last bar (16): the bar counts differ
- bwv324: labels in measures not among the score's bars: [10]
- bwv348: the file's last measure (12) is not the score's last bar (16): the bar counts differ
- bwv366: the file's last measure (16) is not the score's last bar (24): the bar counts differ
- bwv374: the file's last measure (19) is not the score's last bar (20): the bar counts differ
- bwv48.3: the file's last measure (10) is not the score's last bar (11): the bar counts differ

Per-chorale differences from M4's counts, each with its reason:

| cause | chorale | M4 | here | why |
|---|---|---|---|---|
| split bar | bwv140.7 | 1 | 0 | not placed from the score here (labels in measures not among the score's bars: [18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]); M4 corrected it |
| split bar | bwv261 | 2 | 0 | M4 renumbered the analysis's own bar grid (a count on the score's metrical grid); this placement counts the bars as When in Rome does, and the two differ from: bar 11 written 2 quarters (14), the score's meter 4/4 gives 4, the file's 2/4 (here 31 labels of this chorale are classed 'other') |
| split bar | bwv276 | 12 | 0 | M4 renumbered the analysis's own bar grid (a count on the score's metrical grid); this placement counts the bars as When in Rome does, and the two differ from: bar 20 written 5 quarters (20 + 21), the score's meter 4/4 gives 4, the file's 5/4 |
| split bar | bwv304 | 2 | 0 | M4 renumbered the analysis's own bar grid (a count on the score's metrical grid); this placement counts the bars as When in Rome does, and the two differ from: bar 8 written 5 quarters (8 + 9), the score's meter 4/4 gives 4, the file's 5/4 |
| split bar | bwv348 | 4 | 0 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| split bar | bwv374 | 2 | 0 | not placed from the score here (the file's last measure (19) is not the score's last bar (20): the bar counts differ); M4 corrected it |
| split bar | bwv4.8 | 10 | 5 | M4 renumbered the analysis's own bar grid (a count on the score's metrical grid); this placement counts the bars as When in Rome does, and the two differ from: bar 4 written 3 quarters (4), the score's meter 4/4 gives 4, the file's 4/4 (here 34 labels of this chorale are classed 'other') |
| split bar | bwv48.3 | 4 | 0 | not placed from the score here (the file's last measure (10) is not the score's last bar (11): the bar counts differ); M4 corrected it |
| pickup | bwv110.7 | 1 | 0 | not placed from the score here (the file's last measure (10) is not the score's last bar (11): the bar counts differ); M4 corrected it |
| pickup | bwv112.5 | 1 | 0 | not placed from the score here (the file's last measure (10) is not the score's last bar (14): the bar counts differ); M4 corrected it |
| pickup | bwv190.7 | 1 | 0 | not placed from the score here (the file's last measure (18) is not the score's last bar (32): the bar counts differ); M4 corrected it |
| pickup | bwv20.7 | 1 | 0 | not placed from the score here (the file's last measure (10) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| pickup | bwv245.40 | 1 | 0 | not placed from the score here (the file's last measure (21) is not the score's last bar (28): the bar counts differ); M4 corrected it |
| pickup | bwv277 | 1 | 0 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| pickup | bwv279 | 1 | 0 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| pickup | bwv348 | 1 | 0 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| pickup | bwv374 | 1 | 0 | not placed from the score here (the file's last measure (19) is not the score's last bar (20): the bar counts differ); M4 corrected it |
| pickup | bwv48.3 | 1 | 0 | not placed from the score here (the file's last measure (10) is not the score's last bar (11): the bar counts differ); M4 corrected it |

The figures against M4's "all three corrected" ones, chorale by chorale (baroque; ticks of duration, this placement minus M4; chorales not listed are equal on every figure):

| chorale | scored | root agree | RN agree | key home | key local | hard stop | why |
|---|---|---|---|---|---|---|---|
| bwv110.7 | -480 | -480 | +0 | +0 | +0 | +0 | not placed from the score here (the file's last measure (10) is not the score's last bar (11): the bar counts differ); M4 corrected it |
| bwv112.5 | -480 | -960 | -960 | -480 | -480 | +480 | not placed from the score here (the file's last measure (10) is not the score's last bar (14): the bar counts differ); M4 corrected it |
| bwv190.7 | -480 | -960 | -960 | -480 | -960 | +480 | not placed from the score here (the file's last measure (18) is not the score's last bar (32): the bar counts differ); M4 corrected it |
| bwv20.7 | -480 | -480 | -480 | -480 | -480 | +0 | not placed from the score here (the file's last measure (10) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| bwv245.40 | -480 | -480 | +0 | -480 | -480 | +0 | not placed from the score here (the file's last measure (21) is not the score's last bar (28): the bar counts differ); M4 corrected it |
| bwv261 | +0 | +11,040 | +11,040 | +0 | +7,680 | -11,040 | counted as When in Rome counts the bars, where M4 renumbered the analysis's grid: bar 11 written 2 quarters (14), the score's meter 4/4 gives 4, the file's 2/4 |
| bwv276 | +0 | +1,920 | +1,680 | +0 | +960 | -1,920 | counted as When in Rome counts the bars, where M4 renumbered the analysis's grid: bar 20 written 5 quarters (20 + 21), the score's meter 4/4 gives 4, the file's 5/4 |
| bwv277 | -480 | -480 | -480 | +0 | -480 | +0 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| bwv279 | -480 | -480 | -480 | +0 | -480 | +0 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| bwv348 | -480 | -960 | -480 | -480 | -480 | +480 | not placed from the score here (the file's last measure (12) is not the score's last bar (16): the bar counts differ); M4 corrected it |
| bwv374 | -480 | -2,880 | -1,440 | -480 | -1,440 | +2,400 | not placed from the score here (the file's last measure (19) is not the score's last bar (20): the bar counts differ); M4 corrected it |
| bwv4.8 | +0 | +9,360 | +9,360 | +0 | +7,680 | -9,360 | counted as When in Rome counts the bars, where M4 renumbered the analysis's grid: bar 4 written 3 quarters (4), the score's meter 4/4 gives 4, the file's 4/4 |
| bwv48.3 | -480 | +960 | +960 | -480 | -480 | -1,440 | not placed from the score here (the file's last measure (10) is not the score's last bar (11): the bar counts differ); M4 corrected it |
| all | -4,800 | +15,120 | +17,760 | -3,360 | +10,560 | -19,920 | |

Labels classed 'other', by chorale:

- bwv261: 31 labels (shifts -1920×29, -960×2); the score writes a bar at or before this one with another length than its own meter, so the old anchors (the analysis's numbering, a count on the score's metrical grid) are off from there on: bar 11 written 2 quarters (14), the score's meter 4/4 gives 4, the file's 2/4
- bwv4.8: 34 labels (shifts -1920×29, -1440×5); the score writes a bar at or before this one with another length than its own meter, so the old anchors (the analysis's numbering, a count on the score's metrical grid) are off from there on: bar 4 written 3 quarters (4), the score's meter 4/4 gives 4, the file's 4/4

## Check 3 — music21's whole-file placement

music21 9.9.1 (run 1's M4 used 9.9.1). Expected in advance: bwv261, bwv276, bwv304, bwv324, bwv4.8, bwv62.6, and repeats, skipped measures.

Root sounding at the label's tick (support, not proof): before 16,864 of 18,418, after 17,435 of 18,418 (M4: 16,864 before, 17,388 with its three corrections).

| chorale | labels differing / not in music21 / of | root sounds on the differing labels: grader / music21 | expected | explanation |
|---|---|---|---|---|
| bwv110.7 | 1 / 0 / 44 | 1 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (10) is not the score's last bar (11): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv112.5 | 1 / 0 / 52 | 0 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (10) is not the score's last bar (14): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv140.7 | 1 / 0 / 69 | 0 / 1 | no | the stem is on the old measure-anchor placement (labels in measures not among the score's bars: [18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]) — the grader does not place it from the score; both placements are for the user to rule |
| bwv190.7 | 1 / 0 / 59 | 0 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (18) is not the score's last bar (32): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv20.7 | 1 / 0 / 44 | 1 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (10) is not the score's last bar (16): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv245.40 | 1 / 0 / 88 | 0 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (21) is not the score's last bar (28): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv277 | 1 / 0 / 61 | 0 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (12) is not the score's last bar (16): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv279 | 1 / 0 / 52 | 0 / 1 | no | the stem is on the old measure-anchor placement (the file's last measure (12) is not the score's last bar (16): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv324 | 5 / 0 / 22 | 5 / 0 | yes | the stem is on the old measure-anchor placement (labels in measures not among the score's bars: [10]) — the grader does not place it from the score; both placements are for the user to rule |
| bwv348 | 5 / 0 / 50 | 3 / 3 | no | the stem is on the old measure-anchor placement (the file's last measure (12) is not the score's last bar (16): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv374 | 3 / 0 / 82 | 1 / 3 | no | the stem is on the old measure-anchor placement (the file's last measure (19) is not the score's last bar (20): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv4.8 | 34 / 0 / 56 | 33 / 20 | yes | bar 4 is written 3 quarters (4); the file's meter gives 4 |
| bwv48.3 | 21 / 0 / 37 | 20 / 6 | no | the stem is on the old measure-anchor placement (the file's last measure (10) is not the score's last bar (11): the bar counts differ) — the grader does not place it from the score; both placements are for the user to rule |
| bwv62.6 | 39 / 0 / 39 | 8 / 12 | yes | the score has a pickup of 1 quarters and the file no measure-0 line, so music21 starts measure 1 at 0 |

Outside the expected ones: 12. Of them, on the old measure-anchor placement (not placed from the score; for the user to rule with both placements, which `wir_placement_checks.json` gives label by label under `check3`): 12 — bwv110.7, bwv112.5, bwv140.7, bwv190.7, bwv20.7, bwv245.40, bwv277, bwv279, bwv324, bwv348, bwv374, bwv48.3; placed and explained but not named in advance: 0; placed and UNEXPLAINED: 0.

## Check 4 — the root-failing runs and the mapping

| preset | variant | runs before | runs after | added | removed | duration changed | mapping rows changed |
|---|---|---|---|---|---|---|---|
| baroque | a | 1,468 | 1,714 | 256 | 10 | 24 |  |
| baroque | b | 4,547 | 3,696 | 388 | 1239 | 53 | 171 |
| jazz | a | 1,468 | 1,714 | 256 | 10 | 24 |  |
| jazz | b | 4,547 | 3,696 | 388 | 1239 | 53 | 171 |
| default | a | 1,468 | 1,714 | 256 | 10 | 24 |  |
| default | b | 4,547 | 3,696 | 388 | 1239 | 53 | 171 |

- baroque: moved runs by the causes of the label moves in their chorale: pickup, split bar: 1627, pickup: 141, split bar: 107, other, pickup, split bar: 37, other, pickup: 30, beat unit: 28
- jazz: moved runs by the causes of the label moves in their chorale: pickup, split bar: 1627, pickup: 141, split bar: 107, other, pickup, split bar: 37, other, pickup: 30, beat unit: 28
- default: moved runs by the causes of the label moves in their chorale: pickup, split bar: 1627, pickup: 141, split bar: 107, other, pickup, split bar: 37, other, pickup: 30, beat unit: 28

Every moved run, with its chorale's causes, is in `wir_placement_checks.json` (`check4`).

## Check 5 — the table (every a8 figure, before and after, 95 % intervals)

Intervals: percentile, 2000 draws resampling the chorales (paired), seed 20261222. The before is the a8 run given as `--a8-before` (a fresh run at the repair's parent). M4's "all three corrected" column is beside it.

### baroque

| figure | before [95 %] | after [95 %] | change [95 %] | M4, all three corrected |
|---|---|---|---|---|
| root agreement % | 77.0341 [75.1710, 78.7471] | 83.4457 [81.5179, 85.0900] | +6.4116 [+5.4460, +7.4429] | 83.2182 |
| Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 69.5976 [67.7485, 71.3188] | +5.4791 [+4.6609, +6.3439] | 69.3466 |
| key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.4078 [53.6597, 59.1690] | +0.2651 [+0.1959, +0.3363] | 56.4156 |
| key agreement, local % | 78.4161 [76.7163, 80.0851] | 80.6252 [78.9386, 82.2402] | +2.2091 [+1.7628, +2.6587] | 80.4536 |
| hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,309,680 [1,160,040, 1,489,320] | -507,600 [-595,080, -427,320] | 1,329,600 |
| class (a) root-disagree duration | 89,040 [76,560, 101,520] | 81,360 [69,360, 93,120] | -7,680 [-12,960, -3,120] | 81,360 |
| scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,402,880 [8,077,920, 8,748,000] | +102,240 [+93,120, +110,880] | 8,407,680 |
| unscored duration | 186,720 [140,160, 267,360] | 82,560 [36,960, 161,280] | -104,160 [-112,800, -94,560] | 79,680 |
| variant (b) root-failing runs | 4,547 [4,178, 4,939] | 3,696 [3,379, 4,059] | -851 [-1,012, -710] | 3,734 |
| variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,714 [1,574, 1,862] | +246 [+206, +286] |  |
| b_root_agree | 6,394,320 [6,120,600, 6,673,920] | 7,011,840 [6,717,600, 7,300,560] | +617,520 [+533,760, +706,680] |  |
| b_root_dis | 1,906,320 [1,734,480, 2,099,040] | 1,391,040 [1,237,560, 1,574,640] | -515,280 [-602,040, -434,520] |  |
| b_rn_agree | 5,322,240 [5,090,160, 5,561,760] | 5,848,200 [5,617,680, 6,090,120] | +525,960 [+454,680, +601,080] |  |
| b_rn_dis | 2,978,400 [2,769,840, 3,203,400] | 2,554,680 [2,366,520, 2,774,040] | -423,720 [-496,080, -357,120] |  |
| b_key_agree | 4,660,200 [4,410,960, 4,923,720] | 4,739,880 [4,488,720, 4,999,080] | +79,680 [+71,040, +88,800] |  |
| b_key_dis | 3,640,440 [3,356,400, 3,945,480] | 3,663,000 [3,377,520, 3,970,920] | +22,560 [+16,320, +28,800] |  |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_key_agree_local | 6,509,040 [6,243,240, 6,795,480] | 6,774,840 [6,502,440, 7,056,600] | +265,800 [+226,320, +305,400] |  |
| b_key_dis_local | 1,791,600 [1,627,320, 1,961,280] | 1,628,040 [1,465,800, 1,798,920] | -163,560 [-199,920, -128,400] |  |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| a_root_dis_dur | 472,800 [430,200, 515,160] | 552,480 [512,040, 595,080] | +79,680 [+63,360, +95,880] |  |
| a_root_dis_cells | 1,524 [1,384, 1,675] | 1,782 [1,637, 1,944] | +258 [+215, +302] |  |
| a_rn_dis_dur | 472,800 [430,200, 515,160] | 552,480 [512,040, 595,080] | +79,680 [+63,360, +95,880] |  |
| a_key_dis_dur | 217,560 [190,200, 244,680] | 240,360 [213,480, 267,120] | +22,800 [+11,880, +33,840] |  |
| b_root_dis_cells | 4,980 [4,558, 5,424] | 3,960 [3,599, 4,389] | -1,020 [-1,215, -850] |  |
| b_cls_a_cells | 286 [248, 324] | 266 [229, 302] | -20 [-32, -9] |  |
| b_cls_b_cells | 4,694 [4,278, 5,136] | 3,694 [3,337, 4,109] | -1,000 [-1,197, -831] |  |
| a_cls_a_dur | 22,200 [16,320, 28,560] | 25,800 [19,200, 33,360] | +3,600 [+1,200, +6,480] |  |
| a_cls_b_dur | 450,600 [409,560, 490,920] | 526,680 [488,520, 567,960] | +76,080 [+60,960, +91,680] |  |
| a_cls_a_cells | 72 [53, 93] | 80 [59, 103] | +8 [+3, +15] |  |
| a_cls_b_cells | 1,452 [1,317, 1,595] | 1,702 [1,561, 1,856] | +250 [+210, +292] |  |
| bucket exact | 3,845,400 [3,667,080, 4,032,240] | 4,263,600 [4,084,920, 4,448,280] | +418,200 [+362,280, +477,840] |  |
| bucket partial | 1,476,840 [1,399,920, 1,558,680] | 1,584,600 [1,504,200, 1,671,240] | +107,760 [+85,560, +130,440] |  |
| bucket key_disagree | 960,960 [887,160, 1,038,000] | 1,063,560 [980,160, 1,150,440] | +102,600 [+78,360, +128,640] |  |
| bucket quality_disagree | 111,120 [94,440, 127,920] | 100,080 [83,640, 116,880] | -11,040 [-17,040, -5,280] |  |
| bucket root_err | 1,906,320 [1,734,480, 2,099,040] | 1,391,040 [1,237,560, 1,574,640] | -515,280 [-602,040, -434,520] |  |
| batch_gate_count | 515 [458, 571] | 650 [590, 709] | +135 [+109, +161] |  |
| still_failing_variant_b | 515 [458, 571] | 650 [590, 709] | +135 [+109, +161] |  |
| still_failing_variant_a | 506 [450, 561] | 647 [587, 707] | +141 [+115, +167] |  |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| disappeared_variant_a | 9 [3, 16] | 3 [0, 7] | -6 [-12, -1] |  |

### jazz

| figure | before [95 %] | after [95 %] | change [95 %] | M4, all three corrected |
|---|---|---|---|---|
| root agreement % | 77.0341 [75.1710, 78.7471] | 83.4457 [81.5179, 85.0900] | +6.4116 [+5.4460, +7.4429] | 83.2182 |
| Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 69.5976 [67.7485, 71.3188] | +5.4791 [+4.6609, +6.3439] | 69.3466 |
| key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.4078 [53.6597, 59.1690] | +0.2651 [+0.1959, +0.3363] | 56.4156 |
| key agreement, local % | 78.4161 [76.7163, 80.0851] | 80.6252 [78.9386, 82.2402] | +2.2091 [+1.7628, +2.6587] | 80.4536 |
| hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,309,680 [1,160,040, 1,489,320] | -507,600 [-595,080, -427,320] | 1,329,600 |
| class (a) root-disagree duration | 89,040 [76,560, 101,520] | 81,360 [69,360, 93,120] | -7,680 [-12,960, -3,120] | 81,360 |
| scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,402,880 [8,077,920, 8,748,000] | +102,240 [+93,120, +110,880] | 8,407,680 |
| unscored duration | 186,720 [140,160, 267,360] | 82,560 [36,960, 161,280] | -104,160 [-112,800, -94,560] | 79,680 |
| variant (b) root-failing runs | 4,547 [4,178, 4,939] | 3,696 [3,379, 4,059] | -851 [-1,012, -710] | 3,734 |
| variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,714 [1,574, 1,862] | +246 [+206, +286] |  |
| b_root_agree | 6,394,320 [6,120,600, 6,673,920] | 7,011,840 [6,717,600, 7,300,560] | +617,520 [+533,760, +706,680] |  |
| b_root_dis | 1,906,320 [1,734,480, 2,099,040] | 1,391,040 [1,237,560, 1,574,640] | -515,280 [-602,040, -434,520] |  |
| b_rn_agree | 5,322,240 [5,090,160, 5,561,760] | 5,848,200 [5,617,680, 6,090,120] | +525,960 [+454,680, +601,080] |  |
| b_rn_dis | 2,978,400 [2,769,840, 3,203,400] | 2,554,680 [2,366,520, 2,774,040] | -423,720 [-496,080, -357,120] |  |
| b_key_agree | 4,660,200 [4,410,960, 4,923,720] | 4,739,880 [4,488,720, 4,999,080] | +79,680 [+71,040, +88,800] |  |
| b_key_dis | 3,640,440 [3,356,400, 3,945,480] | 3,663,000 [3,377,520, 3,970,920] | +22,560 [+16,320, +28,800] |  |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_key_agree_local | 6,509,040 [6,243,240, 6,795,480] | 6,774,840 [6,502,440, 7,056,600] | +265,800 [+226,320, +305,400] |  |
| b_key_dis_local | 1,791,600 [1,627,320, 1,961,280] | 1,628,040 [1,465,800, 1,798,920] | -163,560 [-199,920, -128,400] |  |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| a_root_dis_dur | 472,800 [430,200, 515,160] | 552,480 [512,040, 595,080] | +79,680 [+63,360, +95,880] |  |
| a_root_dis_cells | 1,524 [1,384, 1,675] | 1,782 [1,637, 1,944] | +258 [+215, +302] |  |
| a_rn_dis_dur | 472,800 [430,200, 515,160] | 552,480 [512,040, 595,080] | +79,680 [+63,360, +95,880] |  |
| a_key_dis_dur | 217,560 [190,200, 244,680] | 240,360 [213,480, 267,120] | +22,800 [+11,880, +33,840] |  |
| b_root_dis_cells | 4,980 [4,558, 5,424] | 3,960 [3,599, 4,389] | -1,020 [-1,215, -850] |  |
| b_cls_a_cells | 286 [248, 324] | 266 [229, 302] | -20 [-32, -9] |  |
| b_cls_b_cells | 4,694 [4,278, 5,136] | 3,694 [3,337, 4,109] | -1,000 [-1,197, -831] |  |
| a_cls_a_dur | 22,200 [16,320, 28,560] | 25,800 [19,200, 33,360] | +3,600 [+1,200, +6,480] |  |
| a_cls_b_dur | 450,600 [409,560, 490,920] | 526,680 [488,520, 567,960] | +76,080 [+60,960, +91,680] |  |
| a_cls_a_cells | 72 [53, 93] | 80 [59, 103] | +8 [+3, +15] |  |
| a_cls_b_cells | 1,452 [1,317, 1,595] | 1,702 [1,561, 1,856] | +250 [+210, +292] |  |
| bucket exact | 3,845,400 [3,667,080, 4,032,240] | 4,263,600 [4,084,920, 4,448,280] | +418,200 [+362,280, +477,840] |  |
| bucket partial | 1,476,840 [1,399,920, 1,558,680] | 1,584,600 [1,504,200, 1,671,240] | +107,760 [+85,560, +130,440] |  |
| bucket key_disagree | 960,960 [887,160, 1,038,000] | 1,063,560 [980,160, 1,150,440] | +102,600 [+78,360, +128,640] |  |
| bucket quality_disagree | 111,120 [94,440, 127,920] | 100,080 [83,640, 116,880] | -11,040 [-17,040, -5,280] |  |
| bucket root_err | 1,906,320 [1,734,480, 2,099,040] | 1,391,040 [1,237,560, 1,574,640] | -515,280 [-602,040, -434,520] |  |
| batch_gate_count | 515 [458, 571] | 650 [590, 709] | +135 [+109, +161] |  |
| still_failing_variant_b | 515 [458, 571] | 650 [590, 709] | +135 [+109, +161] |  |
| still_failing_variant_a | 506 [450, 561] | 647 [587, 707] | +141 [+115, +167] |  |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| disappeared_variant_a | 9 [3, 16] | 3 [0, 7] | -6 [-12, -1] |  |

### default

| figure | before [95 %] | after [95 %] | change [95 %] | M4, all three corrected |
|---|---|---|---|---|
| root agreement % | 77.0341 [75.1710, 78.7471] | 83.4457 [81.5179, 85.0900] | +6.4116 [+5.4460, +7.4429] | 83.2182 |
| Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 69.5976 [67.7485, 71.3188] | +5.4791 [+4.6609, +6.3439] | 69.3466 |
| key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.4078 [53.6597, 59.1690] | +0.2651 [+0.1959, +0.3363] | 56.4156 |
| key agreement, local % | 78.4161 [76.7163, 80.0851] | 80.6252 [78.9386, 82.2402] | +2.2091 [+1.7628, +2.6587] | 80.4536 |
| hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,309,680 [1,160,040, 1,489,320] | -507,600 [-595,080, -427,320] | 1,329,600 |
| class (a) root-disagree duration | 89,040 [76,560, 101,520] | 81,360 [69,360, 93,120] | -7,680 [-12,960, -3,120] | 81,360 |
| scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,402,880 [8,077,920, 8,748,000] | +102,240 [+93,120, +110,880] | 8,407,680 |
| unscored duration | 186,720 [140,160, 267,360] | 82,560 [36,960, 161,280] | -104,160 [-112,800, -94,560] | 79,680 |
| variant (b) root-failing runs | 4,547 [4,178, 4,939] | 3,696 [3,379, 4,059] | -851 [-1,012, -710] | 3,734 |
| variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,714 [1,574, 1,862] | +246 [+206, +286] |  |
| b_root_agree | 6,394,320 [6,120,600, 6,673,920] | 7,011,840 [6,717,600, 7,300,560] | +617,520 [+533,760, +706,680] |  |
| b_root_dis | 1,906,320 [1,734,480, 2,099,040] | 1,391,040 [1,237,560, 1,574,640] | -515,280 [-602,040, -434,520] |  |
| b_rn_agree | 5,322,240 [5,090,160, 5,561,760] | 5,848,200 [5,617,680, 6,090,120] | +525,960 [+454,680, +601,080] |  |
| b_rn_dis | 2,978,400 [2,769,840, 3,203,400] | 2,554,680 [2,366,520, 2,774,040] | -423,720 [-496,080, -357,120] |  |
| b_key_agree | 4,660,200 [4,410,960, 4,923,720] | 4,739,880 [4,488,720, 4,999,080] | +79,680 [+71,040, +88,800] |  |
| b_key_dis | 3,640,440 [3,356,400, 3,945,480] | 3,663,000 [3,377,520, 3,970,920] | +22,560 [+16,320, +28,800] |  |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_key_agree_local | 6,509,040 [6,243,240, 6,795,480] | 6,774,840 [6,502,440, 7,056,600] | +265,800 [+226,320, +305,400] |  |
| b_key_dis_local | 1,791,600 [1,627,320, 1,961,280] | 1,628,040 [1,465,800, 1,798,920] | -163,560 [-199,920, -128,400] |  |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| a_root_dis_dur | 472,800 [430,200, 515,160] | 552,480 [512,040, 595,080] | +79,680 [+63,360, +95,880] |  |
| a_root_dis_cells | 1,524 [1,384, 1,675] | 1,782 [1,637, 1,944] | +258 [+215, +302] |  |
| a_rn_dis_dur | 472,800 [430,200, 515,160] | 552,480 [512,040, 595,080] | +79,680 [+63,360, +95,880] |  |
| a_key_dis_dur | 217,560 [190,200, 244,680] | 240,360 [213,480, 267,120] | +22,800 [+11,880, +33,840] |  |
| b_root_dis_cells | 4,980 [4,558, 5,424] | 3,960 [3,599, 4,389] | -1,020 [-1,215, -850] |  |
| b_cls_a_cells | 286 [248, 324] | 266 [229, 302] | -20 [-32, -9] |  |
| b_cls_b_cells | 4,694 [4,278, 5,136] | 3,694 [3,337, 4,109] | -1,000 [-1,197, -831] |  |
| a_cls_a_dur | 22,200 [16,320, 28,560] | 25,800 [19,200, 33,360] | +3,600 [+1,200, +6,480] |  |
| a_cls_b_dur | 450,600 [409,560, 490,920] | 526,680 [488,520, 567,960] | +76,080 [+60,960, +91,680] |  |
| a_cls_a_cells | 72 [53, 93] | 80 [59, 103] | +8 [+3, +15] |  |
| a_cls_b_cells | 1,452 [1,317, 1,595] | 1,702 [1,561, 1,856] | +250 [+210, +292] |  |
| bucket exact | 3,845,400 [3,667,080, 4,032,240] | 4,263,600 [4,084,920, 4,448,280] | +418,200 [+362,280, +477,840] |  |
| bucket partial | 1,476,840 [1,399,920, 1,558,680] | 1,584,600 [1,504,200, 1,671,240] | +107,760 [+85,560, +130,440] |  |
| bucket key_disagree | 960,960 [887,160, 1,038,000] | 1,063,560 [980,160, 1,150,440] | +102,600 [+78,360, +128,640] |  |
| bucket quality_disagree | 111,120 [94,440, 127,920] | 100,080 [83,640, 116,880] | -11,040 [-17,040, -5,280] |  |
| bucket root_err | 1,906,320 [1,734,480, 2,099,040] | 1,391,040 [1,237,560, 1,574,640] | -515,280 [-602,040, -434,520] |  |
| batch_gate_count | 515 [458, 571] | 650 [590, 709] | +135 [+109, +161] |  |
| still_failing_variant_b | 515 [458, 571] | 650 [590, 709] | +135 [+109, +161] |  |
| still_failing_variant_a | 506 [450, 561] | 647 [587, 707] | +141 [+115, +167] |  |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |  |
| disappeared_variant_a | 9 [3, 16] | 3 [0, 7] | -6 [-12, -1] |  |

Inputs (#16): music21 9.9.1; 326 score files, combined sha256 `8d50663fc27d1fa28007de7f659801f437ead6b5e543a181df79a00c3ead35db`; 326 When in Rome analysis.txt files, combined sha256 `0ee72d1ddacff0ccb11a675142e524b3dc12e1693f3df7c88e71e480a8a2b20f`; `tools/robust_stop/corpus_transposition_offsets.json` sha256 `f1bc3e3765fe266735d6808e32202ccbc54915dd500a21800feaccf751dce10d`. Every file's own hash is in `wir_placement_checks.json` (`fingerprints`).

Not done here (the protocol's check 5, for the commit run): the outgoing reference snapshot, the generated manifest and the user's ratification of the re-baseline.
