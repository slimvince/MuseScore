# The five checks of the When in Rome alignment repair (OI-390)

Generated 2026-12-22T07:51:13+01:00 by `wir_placement_check.py` (no number typed by hand), role `same-placement`. The protocol: block (A) of `docs/rules/gate_and_preset_policy.md`, the bullet that begins "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS". Before: `C:\Users\vince\AppData\Local\Temp\claude\s\651506836664\scratchpad\wt-P\tools`; after: `C:\s\MS\tools`, each read through its own loader in its own process.

## Summary

- check 1 (our analysis did not change): **held**
- check 2 (every moved label accounted for): **held**
- check 3 (music21's whole-file placement and the root test): **NOT HELD** (reported, not judged in this role)
- check 4 (every moved run explained): **held**
- check replica (each side reproduces its own a8 summary, its dump equals its loader, and its loader stops on no stem): **held**
- the replica per preset: baroque before yes / after yes, jazz before yes / after yes, default before yes / after yes
- before: dump equals the loader: yes; the loader stops on: no stem; leave-out list: none
- after: dump equals the loader: yes; the loader stops on: no stem; leave-out list: none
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

Labels whose root changed at an unchanged place: bwv226.2: 112 (transposition (T)).

## Check 3 — music21's whole-file placement and the root test (reported, not judged in this role)

music21 9.9.1. Expected in advance: bwv261, bwv276, bwv304, bwv324, bwv4.8, bwv62.6, and repeats unfolded by the loader, skipped measures.

| chorale | labels differing / not in music21 / of | root sounds on the differing labels: grader / music21 | expected | explanation |
|---|---|---|---|---|
| bwv101.7 | 9 / 0 / 50 | 3 / 9 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv102.7 | 10 / 0 / 57 | 5 / 9 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv103.6 | 5 / 0 / 55 | 1 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv104.6 | 1 / 0 / 47 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv108.6 | 12 / 0 / 73 | 9 / 12 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv110.7 | 1 / 0 / 44 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv112.5 | 1 / 0 / 52 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv113.8 | 10 / 0 / 55 | 6 / 10 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv114.7 | 6 / 0 / 51 | 5 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv117.4 | 7 / 0 / 51 | 4 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv121.6 | 1 / 0 / 55 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv123.6 | 23 / 0 / 39 | 9 / 22 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv126.6 | 1 / 0 / 115 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv127.5 | 5 / 0 / 57 | 3 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv13.6 | 7 / 0 / 46 | 3 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv133.6 | 7 / 0 / 41 | 2 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv14.5 | 8 / 0 / 57 | 5 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv140.7 | 1 / 0 / 69 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv144.3 | 1 / 0 / 48 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv144.6 | 1 / 0 / 63 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv145.5 | 2 / 0 / 46 | 1 / 2 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv148.6 | 1 / 0 / 51 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv151.5 | 4 / 0 / 42 | 4 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv153.1 | 5 / 0 / 46 | 2 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv153.5 | 3 / 0 / 47 | 1 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv154.8 | 4 / 0 / 64 | 3 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv155.5 | 6 / 0 / 50 | 3 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv156.6 | 1 / 0 / 54 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv16.6 | 6 / 0 / 47 | 2 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv164.6 | 3 / 0 / 45 | 1 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv166.6 | 3 / 0 / 36 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv168.6 | 4 / 0 / 46 | 2 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv169.7 | 1 / 0 / 61 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv17.7 | 7 / 0 / 89 | 6 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv174.5 | 1 / 0 / 84 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv176.6 | 15 / 0 / 80 | 6 / 15 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv177.5 | 7 / 0 / 72 | 1 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv179.6 | 3 / 0 / 45 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv183.5 | 5 / 0 / 52 | 3 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv184.5 | 6 / 0 / 59 | 2 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv190.7 | 1 / 0 / 59 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv194.12 | 3 / 0 / 36 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv197.10 | 1 / 0 / 38 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv197.5 | 1 / 0 / 74 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv2.6 | 1 / 0 / 50 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv20.11 | 1 / 0 / 44 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv20.7 | 1 / 0 / 44 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv226.2 | 9 / 0 / 112 | 4 / 9 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv24.6 | 2 / 0 / 66 | 1 / 2 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv244.10 | 1 / 0 / 47 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv244.15 | 3 / 0 / 43 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv244.25 | 5 / 0 / 54 | 2 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv244.3 | 1 / 0 / 43 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv244.32 | 1 / 0 / 51 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv244.37 | 4 / 0 / 45 | 1 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv244.44 | 3 / 0 / 43 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv244.46 | 1 / 0 / 42 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv244.54 | 5 / 0 / 41 | 4 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv244.62 | 5 / 0 / 52 | 4 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv245.11 | 5 / 0 / 47 | 3 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv245.17 | 5 / 0 / 51 | 1 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv245.22 | 5 / 0 / 37 | 2 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv245.26 | 3 / 0 / 39 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv245.3 | 1 / 0 / 44 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv245.40 | 1 / 0 / 88 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv248.33-3 | 3 / 0 / 53 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv248.35-3 | 6 / 0 / 61 | 2 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv248.46-5 | 1 / 0 / 60 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv248.5 | 4 / 0 / 53 | 2 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv253 | 1 / 0 / 39 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv254 | 6 / 0 / 55 | 1 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv255 | 6 / 0 / 36 | 3 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv256 | 6 / 0 / 48 | 4 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv257 | 10 / 0 / 49 | 6 / 10 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv258 | 11 / 0 / 48 | 7 / 11 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv260 | 1 / 0 / 54 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv261 | 32 / 0 / 72 | 13 / 31 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv264 | 1 / 0 / 38 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv265 | 1 / 0 / 36 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv267 | 5 / 0 / 76 | 1 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv268 | 1 / 0 / 62 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv269 | 3 / 0 / 59 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv270 | 3 / 0 / 51 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv271 | 3 / 0 / 47 | 1 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv272 | 5 / 0 / 52 | 3 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv273 | 6 / 0 / 50 | 1 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv274 | 1 / 0 / 50 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv275 | 4 / 0 / 62 | 3 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv276 | 1 / 0 / 132 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv277 | 1 / 0 / 61 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv278 | 7 / 0 / 67 | 3 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv279 | 1 / 0 / 52 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv28.6 | 6 / 0 / 48 | 2 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv280 | 5 / 0 / 63 | 1 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv281 | 1 / 0 / 35 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv282 | 1 / 0 / 36 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv284 | 6 / 0 / 70 | 2 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv285 | 1 / 0 / 59 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv286 | 5 / 0 / 26 | 2 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv287 | 3 / 0 / 47 | 0 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv288 | 2 / 0 / 61 | 2 / 2 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv289 | 2 / 0 / 57 | 0 / 2 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv290 | 1 / 0 / 36 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv291 | 1 / 0 / 50 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv293 | 6 / 0 / 42 | 6 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv294 | 1 / 0 / 79 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv295 | 2 / 0 / 45 | 1 / 2 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv296 | 1 / 0 / 49 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv297 | 5 / 0 / 51 | 3 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv298 | 2 / 0 / 44 | 2 / 2 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv299 | 1 / 0 / 45 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv3.6 | 1 / 0 / 40 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv300 | 3 / 0 / 60 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv302 | 8 / 0 / 57 | 5 / 8 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv303 | 13 / 0 / 64 | 3 / 13 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv305 | 11 / 0 / 75 | 6 / 11 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv306 | 3 / 0 / 45 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv307 | 6 / 0 / 46 | 3 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv308 | 1 / 0 / 46 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv309 | 1 / 0 / 61 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv311 | 3 / 0 / 71 | 1 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv312 | 20 / 0 / 85 | 7 / 20 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv313 | 7 / 0 / 51 | 2 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv314 | 5 / 0 / 46 | 3 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv315 | 1 / 0 / 58 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv316 | 7 / 0 / 56 | 5 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv317 | 6 / 0 / 72 | 5 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv319 | 1 / 0 / 51 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv322 | 1 / 0 / 96 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv324 | 5 / 0 / 22 | 5 / 0 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv326 | 3 / 0 / 55 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv327 | 3 / 0 / 41 | 1 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv328 | 35 / 0 / 228 | 15 / 33 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv33.6 | 10 / 0 / 66 | 4 / 9 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv332 | 5 / 0 / 41 | 4 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv333 | 10 / 0 / 59 | 7 / 9 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv334 | 12 / 0 / 55 | 6 / 12 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv335 | 6 / 0 / 36 | 3 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv336 | 7 / 0 / 40 | 2 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv338 | 7 / 0 / 53 | 4 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv340 | 18 / 0 / 98 | 4 / 18 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv341 | 1 / 0 / 38 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv343 | 5 / 0 / 59 | 3 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv345 | 1 / 0 / 49 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv346 | 8 / 0 / 69 | 4 / 8 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv347 | 8 / 0 / 57 | 4 / 8 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv348 | 5 / 0 / 50 | 3 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv350 | 5 / 0 / 86 | 1 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv351 | 6 / 0 / 45 | 2 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv362 | 3 / 0 / 116 | 0 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv364 | 2 / 0 / 38 | 1 / 2 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv367 | 3 / 0 / 51 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv368 | 1 / 0 / 73 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv369 | 3 / 0 / 43 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv37.6 | 11 / 0 / 72 | 5 / 11 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv370 | 1 / 0 / 36 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv371 | 7 / 0 / 212 | 4 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv372 | 4 / 0 / 74 | 4 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv374 | 3 / 0 / 82 | 1 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv375 | 4 / 0 / 47 | 3 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv376 | 4 / 0 / 47 | 4 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv377 | 6 / 0 / 40 | 0 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv378 | 8 / 0 / 61 | 4 / 8 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv380 | 4 / 0 / 60 | 3 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv382 | 7 / 0 / 60 | 2 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv383 | 11 / 0 / 111 | 7 / 11 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv384 | 2 / 0 / 31 | 1 / 2 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv385 | 1 / 0 / 58 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv386 | 7 / 0 / 50 | 5 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv387 | 7 / 0 / 45 | 3 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv388 | 1 / 0 / 54 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv389 | 1 / 0 / 95 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv390 | 5 / 0 / 87 | 5 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv392 | 5 / 0 / 53 | 2 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv393 | 4 / 0 / 50 | 2 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv394 | 5 / 0 / 48 | 2 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv395 | 9 / 0 / 50 | 3 / 9 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv396 | 1 / 0 / 32 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv398 | 1 / 0 / 58 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv399 | 8 / 0 / 47 | 3 / 8 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv4.8 | 40 / 0 / 56 | 10 / 25 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv40.3 | 2 / 0 / 52 | 1 / 2 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv401 | 7 / 0 / 53 | 4 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv402 | 14 / 0 / 88 | 6 / 14 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv404 | 1 / 0 / 33 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv409 | 3 / 0 / 43 | 1 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv410 | 3 / 0 / 55 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv411 | 5 / 0 / 69 | 1 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv412 | 1 / 0 / 58 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv414 | 1 / 0 / 38 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv415 | 3 / 0 / 50 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv416 | 10 / 0 / 55 | 3 / 10 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv417 | 8 / 0 / 59 | 2 / 8 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv418 | 4 / 0 / 66 | 3 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv419 | 7 / 0 / 46 | 1 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv42.7 | 7 / 0 / 113 | 0 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv420 | 1 / 0 / 49 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv421 | 1 / 0 / 42 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv422 | 3 / 0 / 58 | 1 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv425 | 9 / 0 / 138 | 2 / 9 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv426 | 6 / 0 / 69 | 5 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv427 | 7 / 0 / 52 | 6 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv428 | 6 / 0 / 65 | 1 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv429 | 7 / 0 / 75 | 1 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv43.11 | 2 / 0 / 40 | 1 / 2 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv430 | 5 / 0 / 71 | 2 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv431 | 1 / 0 / 51 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv432 | 5 / 0 / 41 | 4 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv434 | 3 / 0 / 42 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv435 | 2 / 0 / 58 | 2 / 2 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv436 | 1 / 0 / 54 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv438 | 1 / 0 / 38 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv44.7 | 5 / 0 / 47 | 1 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv45.7 | 5 / 0 / 58 | 3 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv46.6 | 1 / 0 / 57 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv47.5 | 8 / 0 / 40 | 0 / 8 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv48.3 | 21 / 0 / 37 | 20 / 6 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv48.7 | 10 / 0 / 54 | 1 / 10 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv5.7 | 1 / 0 / 52 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv6.6 | 4 / 0 / 38 | 1 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv62.6 | 39 / 0 / 39 | 8 / 12 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv64.2 | 1 / 0 / 42 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv64.4 | 4 / 0 / 52 | 2 / 4 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv65.2 | 1 / 0 / 40 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv65.7 | 1 / 0 / 65 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv67.7 | 3 / 0 / 34 | 2 / 3 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv73.5 | 1 / 0 / 40 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv74.8 | 1 / 0 / 60 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv77.6 | 1 / 0 / 48 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv80.8 | 13 / 0 / 64 | 4 / 13 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv83.5 | 1 / 0 / 49 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv84.5 | 5 / 0 / 36 | 4 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv85.6 | 1 / 0 / 62 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv86.6 | 10 / 0 / 46 | 7 / 10 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv88.7 | 1 / 0 / 38 | 1 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv89.6 | 9 / 0 / 50 | 3 / 9 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv9.7 | 7 / 0 / 53 | 4 / 7 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv90.5 | 10 / 0 / 58 | 3 / 10 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv94.8 | 5 / 0 / 51 | 3 / 5 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |
| bwv96.6 | 1 / 0 / 40 | 0 / 1 | no | the grader before run 2's repair (the old measure-anchor placement, on our own analysis's bars): its ticks are not placed from the score, and check 3 does not explain them (reported) |

Outside the expected ones, or not explained: 240 — bwv101.7, bwv102.7, bwv103.6, bwv104.6, bwv108.6, bwv110.7, bwv112.5, bwv113.8, bwv114.7, bwv117.4, bwv121.6, bwv123.6, bwv126.6, bwv127.5, bwv13.6, bwv133.6, bwv14.5, bwv140.7, bwv144.3, bwv144.6, bwv145.5, bwv148.6, bwv151.5, bwv153.1, bwv153.5, bwv154.8, bwv155.5, bwv156.6, bwv16.6, bwv164.6, bwv166.6, bwv168.6, bwv169.7, bwv17.7, bwv174.5, bwv176.6, bwv177.5, bwv179.6, bwv183.5, bwv184.5, bwv190.7, bwv194.12, bwv197.10, bwv197.5, bwv2.6, bwv20.11, bwv20.7, bwv226.2, bwv24.6, bwv244.10, bwv244.15, bwv244.25, bwv244.3, bwv244.32, bwv244.37, bwv244.44, bwv244.46, bwv244.54, bwv244.62, bwv245.11, bwv245.17, bwv245.22, bwv245.26, bwv245.3, bwv245.40, bwv248.33-3, bwv248.35-3, bwv248.46-5, bwv248.5, bwv253, bwv254, bwv255, bwv256, bwv257, bwv258, bwv260, bwv261, bwv264, bwv265, bwv267, bwv268, bwv269, bwv270, bwv271, bwv272, bwv273, bwv274, bwv275, bwv276, bwv277, bwv278, bwv279, bwv28.6, bwv280, bwv281, bwv282, bwv284, bwv285, bwv286, bwv287, bwv288, bwv289, bwv290, bwv291, bwv293, bwv294, bwv295, bwv296, bwv297, bwv298, bwv299, bwv3.6, bwv300, bwv302, bwv303, bwv305, bwv306, bwv307, bwv308, bwv309, bwv311, bwv312, bwv313, bwv314, bwv315, bwv316, bwv317, bwv319, bwv322, bwv324, bwv326, bwv327, bwv328, bwv33.6, bwv332, bwv333, bwv334, bwv335, bwv336, bwv338, bwv340, bwv341, bwv343, bwv345, bwv346, bwv347, bwv348, bwv350, bwv351, bwv362, bwv364, bwv367, bwv368, bwv369, bwv37.6, bwv370, bwv371, bwv372, bwv374, bwv375, bwv376, bwv377, bwv378, bwv380, bwv382, bwv383, bwv384, bwv385, bwv386, bwv387, bwv388, bwv389, bwv390, bwv392, bwv393, bwv394, bwv395, bwv396, bwv398, bwv399, bwv4.8, bwv40.3, bwv401, bwv402, bwv404, bwv409, bwv410, bwv411, bwv412, bwv414, bwv415, bwv416, bwv417, bwv418, bwv419, bwv42.7, bwv420, bwv421, bwv422, bwv425, bwv426, bwv427, bwv428, bwv429, bwv43.11, bwv430, bwv431, bwv432, bwv434, bwv435, bwv436, bwv438, bwv44.7, bwv45.7, bwv46.6, bwv47.5, bwv48.3, bwv48.7, bwv5.7, bwv6.6, bwv62.6, bwv64.2, bwv64.4, bwv65.2, bwv65.7, bwv67.7, bwv73.5, bwv74.8, bwv77.6, bwv80.8, bwv83.5, bwv84.5, bwv85.6, bwv86.6, bwv88.7, bwv89.6, bwv9.7, bwv90.5, bwv94.8, bwv96.6.

**The root test** (run 2's `root_sounding` measure at the label's tick; threshold 85 %): after 16,964 of 18,418 labels sound, before 16,864 of 18,418. Chorales under 85 % after: 36; of them with the placement as the cause found: bwv110.7, bwv123.6, bwv261, bwv47.5.

| chorale | sounding / labels | share | share before | cause found |
|---|---|---|---|---|
| bwv110.7 | 28 / 44 | 63.6 % | 63.6 % | placement: music21's placement sounds on 28, a uniform shift of 1920 ticks on 42 of 44 |
| bwv112.5 | 35 / 52 | 67.3 % | 67.3 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 28, music21 36, a shift of -960 ticks 30 of 52); an eighth after the label 26 of 52 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv123.6 | 25 / 39 | 64.1 % | 64.1 % | placement: music21's placement sounds on 38, a uniform shift of 960 ticks on 36 of 39 |
| bwv140.7 | 13 / 69 | 18.8 % | 18.8 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 16, music21 14, a shift of 480 ticks 20 of 69); an eighth after the label 13 of 69 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv176.6 | 66 / 80 | 82.5 % | 82.5 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 56, music21 75, a shift of 480 ticks 46 of 80); an eighth after the label 57 of 80 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv190.7 | 41 / 59 | 69.5 % | 69.5 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 30, music21 42, a shift of -960 ticks 35 of 59); an eighth after the label 42 of 59 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv20.7 | 32 / 44 | 72.7 % | 72.7 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 34, music21 32, a shift of 480 ticks 27 of 44); an eighth after the label 28 of 44 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv227.1 | 38 / 47 | 80.9 % | 80.9 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 32, music21 38, a shift of -1920 ticks 27 of 47); an eighth after the label 34 of 47 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv244.40 | 31 / 49 | 63.3 % | 63.3 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 28, music21 31, a shift of -480 ticks 26 of 49); an eighth after the label 28 of 49 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv245.40 | 53 / 88 | 60.2 % | 60.2 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 50, music21 54, a shift of 960 ticks 47 of 88); an eighth after the label 48 of 88 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv261 | 52 / 72 | 72.2 % | 72.2 % | placement: music21's placement sounds on 70, a uniform shift of -1920 ticks on 44 of 72 |
| bwv277 | 38 / 61 | 62.3 % | 62.3 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 36, music21 39, a shift of -1440 ticks 34 of 61); an eighth after the label 35 of 61 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv279 | 31 / 52 | 59.6 % | 59.6 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 31, music21 32, a shift of 1920 ticks 29 of 52); an eighth after the label 31 of 52 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv286 | 22 / 26 | 84.6 % | 84.6 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 22, music21 25, a shift of 480 ticks 17 of 26); an eighth after the label 22 of 26 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv287 | 39 / 47 | 83.0 % | 83.0 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 44, music21 42, a shift of 480 ticks 31 of 47); an eighth after the label 37 of 47 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv303 | 53 / 64 | 82.8 % | 82.8 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 52, music21 63, a shift of -960 ticks 38 of 64); an eighth after the label 38 of 64 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv312 | 69 / 85 | 81.2 % | 81.2 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 64, music21 82, a shift of -1440 ticks 45 of 85); an eighth after the label 61 of 85 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv313 | 43 / 51 | 84.3 % | 84.3 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 37, music21 48, a shift of 480 ticks 29 of 51); an eighth after the label 34 of 51 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv334 | 45 / 55 | 81.8 % | 81.8 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 38, music21 51, a shift of -1440 ticks 31 of 55); an eighth after the label 41 of 55 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv336 | 33 / 40 | 82.5 % | 82.5 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 31, music21 38, a shift of 480 ticks 21 of 40); an eighth after the label 34 of 40 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv340 | 81 / 98 | 82.7 % | 82.7 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 77, music21 95, a shift of 480 ticks 59 of 98); an eighth after the label 65 of 98 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv347 | 48 / 57 | 84.2 % | 84.2 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 46, music21 52, a shift of 960 ticks 31 of 57); an eighth after the label 48 of 57 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv348 | 29 / 50 | 58.0 % | 58.0 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 23, music21 29, a shift of -960 ticks 25 of 50); an eighth after the label 29 of 50 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv364 | 31 / 38 | 81.6 % | 81.6 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 31, music21 32, a shift of 480 ticks 25 of 38); an eighth after the label 36 of 38 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv366 | 23 / 39 | 59.0 % | 59.0 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 24, music21 23, a shift of 480 ticks 26 of 39); an eighth after the label 24 of 39 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv377 | 33 / 40 | 82.5 % | 82.5 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 31, music21 39, a shift of -1440 ticks 22 of 40); an eighth after the label 31 of 40 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv395 | 41 / 50 | 82.0 % | 82.0 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 41, music21 47, a shift of -1440 ticks 30 of 50); an eighth after the label 38 of 50 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv4.8 | 26 / 56 | 46.4 % | 46.4 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 32, music21 41, a shift of -1920 ticks 38 of 56); an eighth after the label 28 of 56 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv416 | 45 / 55 | 81.8 % | 81.8 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 36, music21 52, a shift of -1440 ticks 31 of 55); an eighth after the label 44 of 55 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv417 | 48 / 59 | 81.4 % | 81.4 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 43, music21 54, a shift of 480 ticks 37 of 59); an eighth after the label 46 of 59 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv419 | 38 / 46 | 82.6 % | 82.6 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 31, music21 44, a shift of -1440 ticks 23 of 46); an eighth after the label 36 of 46 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv47.5 | 32 / 40 | 80.0 % | 80.0 % | placement: music21's placement sounds on 40, a uniform shift of -1440 ticks on 24 of 40 |
| bwv48.7 | 44 / 54 | 81.5 % | 81.5 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 32, music21 53, a shift of -1440 ticks 27 of 54); an eighth after the label 35 of 54 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv62.6 | 8 / 39 | 20.5 % | 20.5 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 20, music21 12, a shift of 960 ticks 16 of 39); an eighth after the label 12 of 39 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv80.8 | 53 / 64 | 82.8 % | 82.8 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 51, music21 62, a shift of -960 ticks 37 of 64); an eighth after the label 45 of 64 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |
| bwv90.5 | 45 / 58 | 77.6 % | 77.6 % | analysis: neither a transposition, music21's placement nor a uniform shift of one to four beats makes the roots sound clearly more often (at least 85 % and 20 points more; best: transposition 42, music21 52, a shift of -960 ticks 30 of 58); an eighth after the label 42 of 58 sound — the reading is the analysis's (roots that arrive after the label, passing, implied or incomplete chords) |

## Check 4 — the root-failing runs and the mapping

| preset | variant | runs before | runs after | added | removed | duration changed | mapping rows changed |
|---|---|---|---|---|---|---|---|
| baroque | a | 1,468 | 1,472 | 5 | 1 | 0 |  |
| baroque | b | 4,547 | 4,482 | 21 | 86 | 0 | 3 |
| jazz | a | 1,468 | 1,472 | 5 | 1 | 0 |  |
| jazz | b | 4,547 | 4,482 | 21 | 86 | 0 | 3 |
| default | a | 1,468 | 1,472 | 5 | 1 | 0 |  |
| default | b | 4,547 | 4,482 | 21 | 86 | 0 | 3 |

- baroque: moved runs by the causes in their chorale: transposition (T): 113
- jazz: moved runs by the causes in their chorale: transposition (T): 113
- default: moved runs by the causes in their chorale: transposition (T): 113

Every other graded figure that moves (named; values in check 5): baroque: root agreement %, Roman-numeral agreement %, key agreement, home %, key agreement, local %, hard-stop duration (class (b) root disagree), class (a) root-disagree duration, variant (b) root-failing runs, variant (a) root-failing runs, b_root_agree, b_root_dis, b_rn_agree, b_rn_dis, b_key_agree, b_key_dis, b_key_agree_local, b_key_dis_local, a_root_dis_dur, a_root_dis_cells, a_rn_dis_dur, a_key_dis_dur, b_root_dis_cells, b_cls_a_cells, b_cls_b_cells, a_cls_b_dur, a_cls_b_cells, bucket exact, bucket partial, bucket key_disagree, bucket quality_disagree, bucket root_err, batch_gate_count, still_failing_variant_b, still_failing_variant_a; jazz: root agreement %, Roman-numeral agreement %, key agreement, home %, key agreement, local %, hard-stop duration (class (b) root disagree), class (a) root-disagree duration, variant (b) root-failing runs, variant (a) root-failing runs, b_root_agree, b_root_dis, b_rn_agree, b_rn_dis, b_key_agree, b_key_dis, b_key_agree_local, b_key_dis_local, a_root_dis_dur, a_root_dis_cells, a_rn_dis_dur, a_key_dis_dur, b_root_dis_cells, b_cls_a_cells, b_cls_b_cells, a_cls_b_dur, a_cls_b_cells, bucket exact, bucket partial, bucket key_disagree, bucket quality_disagree, bucket root_err, batch_gate_count, still_failing_variant_b, still_failing_variant_a; default: root agreement %, Roman-numeral agreement %, key agreement, home %, key agreement, local %, hard-stop duration (class (b) root disagree), class (a) root-disagree duration, variant (b) root-failing runs, variant (a) root-failing runs, b_root_agree, b_root_dis, b_rn_agree, b_rn_dis, b_key_agree, b_key_dis, b_key_agree_local, b_key_dis_local, a_root_dis_dur, a_root_dis_cells, a_rn_dis_dur, a_key_dis_dur, b_root_dis_cells, b_cls_a_cells, b_cls_b_cells, a_cls_b_dur, a_cls_b_cells, bucket exact, bucket partial, bucket key_disagree, bucket quality_disagree, bucket root_err, batch_gate_count, still_failing_variant_b, still_failing_variant_a.

Every moved run, with its chorale's causes, is in `wir_placement_checks.json` (`check4`).

## Check 5 — the table (every a8 figure, before and after, 95 % intervals)

Intervals: percentile, 2000 draws resampling the chorales (paired, over the union of the two sides' chorales; a chorale graded on one side only counts zero on the other), seed 20261222. The before is the a8 run given as `--before-a8`.

### baroque

| figure | before [95 %] | after [95 %] | change [95 %] |
|---|---|---|---|
| root agreement % | 77.0341 [75.1710, 78.7471] | 77.4620 [75.7648, 79.0313] | +0.4279 [+0.0000, +1.3006] |
| Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 64.4871 [62.6497, 66.1732] | +0.3686 [+0.0000, +1.1205] |
| key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.5532 [53.8631, 59.0458] | +0.4106 [+0.0000, +1.2479] |
| key agreement, local % | 78.4161 [76.7163, 80.0851] | 78.8469 [77.3675, 80.3399] | +0.4308 [+0.0000, +1.3094] |
| hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,782,480 [1,630,080, 1,955,160] | -34,800 [-104,400, +0] |
| class (a) root-disagree duration | 89,040 [76,560, 101,520] | 88,320 [75,840, 101,040] | -720 [-2,160, +0] |
| scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,300,640 [7,972,320, 8,646,720] | +0 [+0, +0] |
| unscored duration | 186,720 [140,160, 267,360] | 186,720 [140,160, 267,360] | +0 [+0, +0] |
| variant (b) root-failing runs | 4,547 [4,178, 4,939] | 4,482 [4,137, 4,854] | -65 [-195, +0] |
| variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,472 [1,341, 1,614] | +4 [+0, +12] |
| b_root_agree | 6,394,320 [6,120,600, 6,673,920] | 6,429,840 [6,155,880, 6,711,960] | +35,520 [+0, +106,560] |
| b_root_dis | 1,906,320 [1,734,480, 2,099,040] | 1,870,800 [1,713,600, 2,046,120] | -35,520 [-106,560, +0] |
| b_rn_agree | 5,322,240 [5,090,160, 5,561,760] | 5,352,840 [5,116,680, 5,598,120] | +30,600 [+0, +91,800] |
| b_rn_dis | 2,978,400 [2,769,840, 3,203,400] | 2,947,800 [2,751,000, 3,165,600] | -30,600 [-91,800, +0] |
| b_key_agree | 4,660,200 [4,410,960, 4,923,720] | 4,694,280 [4,440,360, 4,956,960] | +34,080 [+0, +102,240] |
| b_key_dis | 3,640,440 [3,356,400, 3,945,480] | 3,606,360 [3,324,960, 3,903,480] | -34,080 [-102,240, +0] |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_key_agree_local | 6,509,040 [6,243,240, 6,795,480] | 6,544,800 [6,280,320, 6,830,280] | +35,760 [+0, +107,280] |
| b_key_dis_local | 1,791,600 [1,627,320, 1,961,280] | 1,755,840 [1,609,080, 1,910,160] | -35,760 [-107,280, +0] |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| a_root_dis_dur | 472,800 [430,200, 515,160] | 474,000 [431,400, 516,000] | +1,200 [+0, +3,600] |
| a_root_dis_cells | 1,524 [1,384, 1,675] | 1,528 [1,387, 1,679] | +4 [+0, +12] |
| a_rn_dis_dur | 472,800 [430,200, 515,160] | 474,000 [431,400, 516,000] | +1,200 [+0, +3,600] |
| a_key_dis_dur | 217,560 [190,200, 244,680] | 217,320 [189,720, 244,560] | -240 [-720, +0] |
| b_root_dis_cells | 4,980 [4,558, 5,424] | 4,889 [4,510, 5,309] | -91 [-273, +0] |
| b_cls_a_cells | 286 [248, 324] | 283 [246, 321] | -3 [-9, +0] |
| b_cls_b_cells | 4,694 [4,278, 5,136] | 4,606 [4,242, 5,024] | -88 [-264, +0] |
| a_cls_a_dur | 22,200 [16,320, 28,560] | 22,200 [16,320, 28,560] | +0 [+0, +0] |
| a_cls_b_dur | 450,600 [409,560, 490,920] | 451,800 [411,120, 492,120] | +1,200 [+0, +3,600] |
| a_cls_a_cells | 72 [53, 93] | 72 [53, 93] | +0 [+0, +0] |
| a_cls_b_cells | 1,452 [1,317, 1,595] | 1,456 [1,321, 1,597] | +4 [+0, +12] |
| bucket exact | 3,845,400 [3,667,080, 4,032,240] | 3,867,600 [3,683,520, 4,052,640] | +22,200 [+0, +66,600] |
| bucket partial | 1,476,840 [1,399,920, 1,558,680] | 1,485,240 [1,407,480, 1,567,200] | +8,400 [+0, +25,200] |
| bucket key_disagree | 960,960 [887,160, 1,038,000] | 964,920 [890,160, 1,042,200] | +3,960 [+0, +11,880] |
| bucket quality_disagree | 111,120 [94,440, 127,920] | 112,080 [94,920, 129,360] | +960 [+0, +2,880] |
| bucket root_err | 1,906,320 [1,734,480, 2,099,040] | 1,870,800 [1,713,600, 2,046,120] | -35,520 [-106,560, +0] |
| batch_gate_count | 515 [458, 571] | 516 [459, 572] | +1 [+0, +3] |
| still_failing_variant_b | 515 [458, 571] | 516 [459, 572] | +1 [+0, +3] |
| still_failing_variant_a | 506 [450, 561] | 507 [451, 562] | +1 [+0, +3] |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| disappeared_variant_a | 9 [3, 16] | 9 [3, 16] | +0 [+0, +0] |

### jazz

| figure | before [95 %] | after [95 %] | change [95 %] |
|---|---|---|---|
| root agreement % | 77.0341 [75.1710, 78.7471] | 77.4620 [75.7648, 79.0313] | +0.4279 [+0.0000, +1.3006] |
| Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 64.4871 [62.6497, 66.1732] | +0.3686 [+0.0000, +1.1205] |
| key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.5532 [53.8631, 59.0458] | +0.4106 [+0.0000, +1.2479] |
| key agreement, local % | 78.4161 [76.7163, 80.0851] | 78.8469 [77.3675, 80.3399] | +0.4308 [+0.0000, +1.3094] |
| hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,782,480 [1,630,080, 1,955,160] | -34,800 [-104,400, +0] |
| class (a) root-disagree duration | 89,040 [76,560, 101,520] | 88,320 [75,840, 101,040] | -720 [-2,160, +0] |
| scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,300,640 [7,972,320, 8,646,720] | +0 [+0, +0] |
| unscored duration | 186,720 [140,160, 267,360] | 186,720 [140,160, 267,360] | +0 [+0, +0] |
| variant (b) root-failing runs | 4,547 [4,178, 4,939] | 4,482 [4,137, 4,854] | -65 [-195, +0] |
| variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,472 [1,341, 1,614] | +4 [+0, +12] |
| b_root_agree | 6,394,320 [6,120,600, 6,673,920] | 6,429,840 [6,155,880, 6,711,960] | +35,520 [+0, +106,560] |
| b_root_dis | 1,906,320 [1,734,480, 2,099,040] | 1,870,800 [1,713,600, 2,046,120] | -35,520 [-106,560, +0] |
| b_rn_agree | 5,322,240 [5,090,160, 5,561,760] | 5,352,840 [5,116,680, 5,598,120] | +30,600 [+0, +91,800] |
| b_rn_dis | 2,978,400 [2,769,840, 3,203,400] | 2,947,800 [2,751,000, 3,165,600] | -30,600 [-91,800, +0] |
| b_key_agree | 4,660,200 [4,410,960, 4,923,720] | 4,694,280 [4,440,360, 4,956,960] | +34,080 [+0, +102,240] |
| b_key_dis | 3,640,440 [3,356,400, 3,945,480] | 3,606,360 [3,324,960, 3,903,480] | -34,080 [-102,240, +0] |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_key_agree_local | 6,509,040 [6,243,240, 6,795,480] | 6,544,800 [6,280,320, 6,830,280] | +35,760 [+0, +107,280] |
| b_key_dis_local | 1,791,600 [1,627,320, 1,961,280] | 1,755,840 [1,609,080, 1,910,160] | -35,760 [-107,280, +0] |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| a_root_dis_dur | 472,800 [430,200, 515,160] | 474,000 [431,400, 516,000] | +1,200 [+0, +3,600] |
| a_root_dis_cells | 1,524 [1,384, 1,675] | 1,528 [1,387, 1,679] | +4 [+0, +12] |
| a_rn_dis_dur | 472,800 [430,200, 515,160] | 474,000 [431,400, 516,000] | +1,200 [+0, +3,600] |
| a_key_dis_dur | 217,560 [190,200, 244,680] | 217,320 [189,720, 244,560] | -240 [-720, +0] |
| b_root_dis_cells | 4,980 [4,558, 5,424] | 4,889 [4,510, 5,309] | -91 [-273, +0] |
| b_cls_a_cells | 286 [248, 324] | 283 [246, 321] | -3 [-9, +0] |
| b_cls_b_cells | 4,694 [4,278, 5,136] | 4,606 [4,242, 5,024] | -88 [-264, +0] |
| a_cls_a_dur | 22,200 [16,320, 28,560] | 22,200 [16,320, 28,560] | +0 [+0, +0] |
| a_cls_b_dur | 450,600 [409,560, 490,920] | 451,800 [411,120, 492,120] | +1,200 [+0, +3,600] |
| a_cls_a_cells | 72 [53, 93] | 72 [53, 93] | +0 [+0, +0] |
| a_cls_b_cells | 1,452 [1,317, 1,595] | 1,456 [1,321, 1,597] | +4 [+0, +12] |
| bucket exact | 3,845,400 [3,667,080, 4,032,240] | 3,867,600 [3,683,520, 4,052,640] | +22,200 [+0, +66,600] |
| bucket partial | 1,476,840 [1,399,920, 1,558,680] | 1,485,240 [1,407,480, 1,567,200] | +8,400 [+0, +25,200] |
| bucket key_disagree | 960,960 [887,160, 1,038,000] | 964,920 [890,160, 1,042,200] | +3,960 [+0, +11,880] |
| bucket quality_disagree | 111,120 [94,440, 127,920] | 112,080 [94,920, 129,360] | +960 [+0, +2,880] |
| bucket root_err | 1,906,320 [1,734,480, 2,099,040] | 1,870,800 [1,713,600, 2,046,120] | -35,520 [-106,560, +0] |
| batch_gate_count | 515 [458, 571] | 516 [459, 572] | +1 [+0, +3] |
| still_failing_variant_b | 515 [458, 571] | 516 [459, 572] | +1 [+0, +3] |
| still_failing_variant_a | 506 [450, 561] | 507 [451, 562] | +1 [+0, +3] |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| disappeared_variant_a | 9 [3, 16] | 9 [3, 16] | +0 [+0, +0] |

### default

| figure | before [95 %] | after [95 %] | change [95 %] |
|---|---|---|---|
| root agreement % | 77.0341 [75.1710, 78.7471] | 77.4620 [75.7648, 79.0313] | +0.4279 [+0.0000, +1.3006] |
| Roman-numeral agreement % | 64.1184 [62.2400, 65.8872] | 64.4871 [62.6497, 66.1732] | +0.3686 [+0.0000, +1.1205] |
| key agreement, home % | 56.1427 [53.4134, 58.9001] | 56.5532 [53.8631, 59.0458] | +0.4106 [+0.0000, +1.2479] |
| key agreement, local % | 78.4161 [76.7163, 80.0851] | 78.8469 [77.3675, 80.3399] | +0.4308 [+0.0000, +1.3094] |
| hard-stop duration (class (b) root disagree) | 1,817,280 [1,649,040, 2,004,840] | 1,782,480 [1,630,080, 1,955,160] | -34,800 [-104,400, +0] |
| class (a) root-disagree duration | 89,040 [76,560, 101,520] | 88,320 [75,840, 101,040] | -720 [-2,160, +0] |
| scored duration | 8,300,640 [7,972,320, 8,646,720] | 8,300,640 [7,972,320, 8,646,720] | +0 [+0, +0] |
| unscored duration | 186,720 [140,160, 267,360] | 186,720 [140,160, 267,360] | +0 [+0, +0] |
| variant (b) root-failing runs | 4,547 [4,178, 4,939] | 4,482 [4,137, 4,854] | -65 [-195, +0] |
| variant (a) root-failing runs | 1,468 [1,337, 1,610] | 1,472 [1,341, 1,614] | +4 [+0, +12] |
| b_root_agree | 6,394,320 [6,120,600, 6,673,920] | 6,429,840 [6,155,880, 6,711,960] | +35,520 [+0, +106,560] |
| b_root_dis | 1,906,320 [1,734,480, 2,099,040] | 1,870,800 [1,713,600, 2,046,120] | -35,520 [-106,560, +0] |
| b_rn_agree | 5,322,240 [5,090,160, 5,561,760] | 5,352,840 [5,116,680, 5,598,120] | +30,600 [+0, +91,800] |
| b_rn_dis | 2,978,400 [2,769,840, 3,203,400] | 2,947,800 [2,751,000, 3,165,600] | -30,600 [-91,800, +0] |
| b_key_agree | 4,660,200 [4,410,960, 4,923,720] | 4,694,280 [4,440,360, 4,956,960] | +34,080 [+0, +102,240] |
| b_key_dis | 3,640,440 [3,356,400, 3,945,480] | 3,606,360 [3,324,960, 3,903,480] | -34,080 [-102,240, +0] |
| b_key_fail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_key_agree_local | 6,509,040 [6,243,240, 6,795,480] | 6,544,800 [6,280,320, 6,830,280] | +35,760 [+0, +107,280] |
| b_key_dis_local | 1,791,600 [1,627,320, 1,961,280] | 1,755,840 [1,609,080, 1,910,160] | -35,760 [-107,280, +0] |
| b_key_fail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| b_dcml_keyfail_local | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| a_root_dis_dur | 472,800 [430,200, 515,160] | 474,000 [431,400, 516,000] | +1,200 [+0, +3,600] |
| a_root_dis_cells | 1,524 [1,384, 1,675] | 1,528 [1,387, 1,679] | +4 [+0, +12] |
| a_rn_dis_dur | 472,800 [430,200, 515,160] | 474,000 [431,400, 516,000] | +1,200 [+0, +3,600] |
| a_key_dis_dur | 217,560 [190,200, 244,680] | 217,320 [189,720, 244,560] | -240 [-720, +0] |
| b_root_dis_cells | 4,980 [4,558, 5,424] | 4,889 [4,510, 5,309] | -91 [-273, +0] |
| b_cls_a_cells | 286 [248, 324] | 283 [246, 321] | -3 [-9, +0] |
| b_cls_b_cells | 4,694 [4,278, 5,136] | 4,606 [4,242, 5,024] | -88 [-264, +0] |
| a_cls_a_dur | 22,200 [16,320, 28,560] | 22,200 [16,320, 28,560] | +0 [+0, +0] |
| a_cls_b_dur | 450,600 [409,560, 490,920] | 451,800 [411,120, 492,120] | +1,200 [+0, +3,600] |
| a_cls_a_cells | 72 [53, 93] | 72 [53, 93] | +0 [+0, +0] |
| a_cls_b_cells | 1,452 [1,317, 1,595] | 1,456 [1,321, 1,597] | +4 [+0, +12] |
| bucket exact | 3,845,400 [3,667,080, 4,032,240] | 3,867,600 [3,683,520, 4,052,640] | +22,200 [+0, +66,600] |
| bucket partial | 1,476,840 [1,399,920, 1,558,680] | 1,485,240 [1,407,480, 1,567,200] | +8,400 [+0, +25,200] |
| bucket key_disagree | 960,960 [887,160, 1,038,000] | 964,920 [890,160, 1,042,200] | +3,960 [+0, +11,880] |
| bucket quality_disagree | 111,120 [94,440, 127,920] | 112,080 [94,920, 129,360] | +960 [+0, +2,880] |
| bucket root_err | 1,906,320 [1,734,480, 2,099,040] | 1,870,800 [1,713,600, 2,046,120] | -35,520 [-106,560, +0] |
| batch_gate_count | 515 [458, 571] | 516 [459, 572] | +1 [+0, +3] |
| still_failing_variant_b | 515 [458, 571] | 516 [459, 572] | +1 [+0, +3] |
| still_failing_variant_a | 506 [450, 561] | 507 [451, 562] | +1 [+0, +3] |
| disappeared_variant_b | 0 [0, 0] | 0 [0, 0] | +0 [+0, +0] |
| disappeared_variant_a | 9 [3, 16] | 9 [3, 16] | +0 [+0, +0] |

Inputs (#16): music21 9.9.1; 326 score files, combined sha256 `8d50663fc27d1fa28007de7f659801f437ead6b5e543a181df79a00c3ead35db`; 326 When in Rome analysis.txt files, combined sha256 `0ee72d1ddacff0ccb11a675142e524b3dc12e1693f3df7c88e71e480a8a2b20f`; before: reads the scores no (the grader before run 2), offsets file `C:\Users\vince\AppData\Local\Temp\claude\s\651506836664\scratchpad\wt-P\tools\robust_stop\corpus_transposition_offsets.json` sha256 `f1bc3e3765fe266735d6808e32202ccbc54915dd500a21800feaccf751dce10d`, leave-out list `None` sha256 `None`; after: reads the scores no (the grader before run 2), offsets file `C:\s\MS\tools\robust_stop\corpus_transposition_offsets.json` sha256 `9056ea69637e5d4311f87393cb33ab37d98405f3ce7b29f64aa9c47ecda7801b`, leave-out list `None` sha256 `None`. Every file's own hash is in `wir_placement_checks.json` (`fingerprints`).

Not done here (the protocol's check 5, for the commit run): the outgoing reference snapshot, the generated manifest and the user's ratification of the re-baseline.
