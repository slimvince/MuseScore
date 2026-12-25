# Check of trials.md

**Verdict: the figures stand. Four sentences need rewording (marked "reword").**

Route: the slow program (probe_decoder.py) with single rules changed by monkeypatch, on 54 randomly drawn chorales (18, then 36 others); my own grader; my own bootstrap. In 8 arms on 54 chorales, 432 of 432 outputs were identical to those of fast.py. All 315 were then regraded with my grader, using fast.py's search.

Points against the baseline; "all" = exact numeral and key.

| Claim | My figure, 315 chorales | Slow program, 18 / 36 chorales | Verdict |
|---|---|---|---|
| Baseline, all | 52.6 % | 52.4 / 53.0 % | holds |
| 1. All 24 keys | all +5.3 (+4.5 to +6.1), key +4.0 | +2.8 (-0.6 to +5.7) / +5.7 | holds |
| 1. Ties favour low pitch numbers | Human key cut, by whole human label: B minor 60 %, A minor 48 %. With the tie order reversed: 7 % and 7 %, but C minor rises from 6 to 62 % | | holds. Reword: 78 % of the cut time is a tie, 22 % is a worse fit |
| 2. Sounding notes | all +2.2, root +2.7, key -1.0 | all +2.9 / +2.6, root +3.5 / +1.9 | holds |
| 3. Human key given | all +13.2 | +9.5 / +13.2 | holds |
| 3. Human chord changes given | all **-2.3** with the six-key rule, +11.6 only with all 24 keys | -1.7 / -2.1, and +10.6 / +12.1 | Reword: "+12" needs both changes |
| 3. Both given | all +21.7 | +20.3 / +22.1 | holds |
| 4. Seventh lookup repaired (7b) | all -1.2 (-1.9 to -0.6) | -1.8 / -0.6, each margin includes 0 | holds on 315. V to V7 in major: 0.002 %, repaired 38.6 % |
| 5. 78.5 % of differing time in stretches with a forbidden part | 79.0 % by my own code | | Figure holds. Reword: see below |
| 5. Chord succession strongest against | 2,137 of 2,623 stretches (81 %) recounted from why.pkl | | Count holds. Reword: see below |
| 6. Pickup notes never read | All pickup notes moved by a tritone: same result and score in 12 of 12 chorales. 213 chorales, 1.3 % of the time | | holds |
| 7. Bass of the first moment only | Printed inversion equals the first moment's lowest struck note in 12,437 of 12,528 segments; the code (ev_bass[i]) agrees. The other 91 were not examined | | holds |

## Point 5: what the 78.5 % does not mean
Only 35.2 % of the differing time is itself inside a forbidden human segment. With stretches as unbroken runs of differing time it is 63.3 %. The 78.5 % comes from joining neighbouring stretches, so one forbidden segment marks a long one.

"Chord succession speaks most strongly" is a count of the largest term. Taking succession away would make the human reading win in 49 % of stretches (47 % where it was allowed throughout). It is not proof that the succession table is wrong: the program's path is by construction the one with the best total, and extra chords cost extra moves.

## Point 7: inversion errors with the right root (all 315)
These are 12.5 % of all time. Program's chord kept, only the bass changed:

| Bass taken from | errors put right | share of all time | right inversions spoiled | net |
|---|---|---|---|---|
| lowest struck note of the program's whole stretch | 53.4 % | 6.7 % | 5.1 % | +1.6 |
| lowest sounding note at the human label's start | 75.3 % | 9.5 % | 0.1 % | +9.4 |
| lowest sounding note at the program's own start | 6.9 % | 0.9 % | 1.4 % | -0.6 |

The second row uses the human's boundaries, so it is a diagnosis, not a reachable gain: most of these errors are missed inversion changes inside one program chord. Taking the lowest note of the stretch is a poor repair.

## Mistakes looked for in the scripts
- Key set, grading, bootstrap: no mistake found. The bootstrap draws whole chorales, paired with the baseline.
- Leakage: none found; human answers enter only the arms named so.
- Sample: all 315 chorales, not chosen by result.
- "Human changes given" also gives changes of inversion and key, so part of its inversion gain (+11.6) is built in.
- My grader gives seventh 76.2 and inversion 73.6 (report 75.8 and 73.1); the other baseline figures agree to 0.1.
- Tables were fitted on these same chorales; the report says so.

Not checked: the other trials (4, 5a to 5c, 5e, 5g to 5p, 6, 7a, 7c, 7d, 9 to 11).
Scripts: /root/w/check/chk_*.py.
