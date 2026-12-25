# V1: review of run 11's measurements

The report reviewed is `act9/report.md` (draft). I analyzed no whole score and ran no analysis executable. I changed
nothing in the repository.

## First-kind points (a reported statement is wrong)

**F1. Section 5.3, bullet "With B and 2 bars 9.81 % of (i)'s clicks reach both ends of the piece without settling."**
"Without settling" is false for most of them.
- 248 of 2,528 clicks (9.81 %) end with the whole piece read. In 237 of them the stop test also held at that same last step.
- Only 11 (0.44 %) reached both ends without settling.
- Cause: the loop checks "whole piece read" before "settled" (`M_scripts/evaluate.py` lines 56 to 59; the tool's outcome is the
  same). So "reached both ends" is not the opposite of "settled".
- The same holds for the column "reached both ends". Example: (ii) baseline 0.38 % is 18 clicks, and 7 of them also held.
- Evidence: `recompute.out.txt`, lines "ending ('i', 'bar2', 'B', 'whole', ...)".
- Correct text: "With B and 2 bars, 9.81 % of (i)'s growths end by reading the whole piece; in 237 of those 248 the reading
  settles at that same step, and 11 (0.44 %) never settle."

**F2. Section 9.1 item 4, "no limit changed any answer", and item 3, "E2 changed 1 answer of all 7,396, E3 changed 4".**
These hold only with A and a 1-bar step. Section 9 does not say so. With the other settings they are wrong.

Answers that differ from the same setting with E1 and limit 32:

| stop test, step | limit 8 | limit 16 | E2 | E3 |
|---|---|---|---|---|
| A, 1 bar | 0 | 0 | 1 | 4 |
| A, 2 bars | 2 | 0 | 1 | 4 |
| A, 1 sounding-set change | 0 | 0 | 4 | 18 |
| B, 1 bar | 1 | 0 | 0 | 5 |
| B, 2 bars | 4 | 0 | 0 | 4 |
| B, 1 sounding-set change | 0 | 0 | 3 | 21 |

- Evidence: `limits.out.txt` (M's data and M's own `evaluate.py`) and `recompute2.out.txt` (my own replay). Both agree.
- M's own JSON shows it too: (ii) "A, 2 bars" differs from the baseline in 167 clicks at limit 32 and 165 at limit 8.
- Section 5.2's table is correct, because it changes one setting at a time from the baseline.
- Correct text: name the condition (A, 1 bar), or give the largest counts (limit 8: 4; limit 16: 0; E2: 4; E3: 21, of 7,396).

**F3. Section 9.1, "On the longest score it took 2.7 to 6.5 s, against 15 minutes."**
The figures are right, but `bach_mass_bwv232_part1` is not the longest score of the sample.
- `beethoven_sym9_openscore` has 2,581 rows in the tool's measure table and 114,767 notes. The mass has 1,040 and 59,562
  (`M/facts/iii.pkl`; `recompute2.out.txt`).
- The symphony's whole-score analysis is empty, so it has no whole-score time. Its A, 1-bar growths took 0.15 to 3.9 s.
- Correct text: "On the longest score whose whole analysis could be timed".

**F4. Section 6 is titled "Every whole-score run", and the list is not complete (rule 11).** Missing from
`S6_whole_score_runs.tsv` and from the text below the table:
- **Z: 16 whole-score fact runs** (facts mode, 8 scores, twice): `Z/sizes/0..7_facts.jsonl`, `Z/sizes7/0..7_facts.jsonl`, made by
  `Z_sizes_real.py`.
- **M: 2 trial fact runs:** `M/facts_try/bwv10.7.xml.jsonl`, `op08n01.mscx.jsonl` (`M_prediction.md` mentions them).
- **M: the independent reader** (`read_score.py`) read every note of all 925 pieces for bar 0 and the bar lengths
  (`M/facts/reader_*.pkl`), and the scores of the 20 step-0 clicks. M's brief item 7 says this reading is to be listed. The
  list's line "M's establishment" holds only the 24 decodes.
- **P: two parity attempts that did not finish** (one failed, one stopped): `P_findings.md` section 5. How many runs they
  made is not recorded.
- **U: one trial decode** outside the log: `Ucheck/try.json` (`n07op59-1_02.mscx`, joint, empty).
- **O: 31 of its 2,232 growths read a whole piece.** The text names only M's growths of that kind (339 clicks have one).

Each count that is in the list is right. I recomputed every group's lines, outputs and hours.

## Second-kind points

1. **Sections 5.2 and 9.1, "score alike" and "about the same" as the whole-score reading.** No paired difference is given. My
   paired differences, baseline less whole score: (i) root +0.02 [-0.12, +0.17], numeral **+0.58 [+0.05, +1.16]**, local key +0.05
   [-0.44, +0.55]; (ii) +0.17 [-0.15, +0.51], +0.29 [-0.56, +1.09], -0.66 [-1.64, +0.19]. The numeral difference in (i) excludes 0. It is
   as large as the 0.6 points that section 9.1 calls "slightly worse" for B and for 2 bars. Use one word for both.
2. **The sounding-set step with B has no paired difference in the report.** Mine against the baseline: (i) root +0.24
   [-0.45, +0.85], numeral +0.40 [-0.84, +1.57], key **-2.55 [-3.64, -1.48]**; (ii) +0.39 [-0.29, +1.12], -0.57 [-1.51, +0.45],
   **-2.12 [-3.18, -0.96]**. So with B the numeral loss is no longer shown and a key loss remains. Section 9.1 tells the
   user only about the key. `M_click_tables.json` holds paired differences for every combination.
3. **Section 9.3 compares the two steps per step only.** One small step adds far less music than one bar step. At equal music
   (section 5.4) roots show no difference from 3 bars on. Section 9.3 should say this.
4. **Section 9.1's waiting times** do not say that they come from 35 clicks on 7 scores, 10 of the clicks on two large scores,
   or that loading the score is left out. Section 5.6 says both.
5. **Section 9.2, "the note alone gives no reading at all".** Step 0 is everything that sounds during the note, not the
   note alone.
6. **Bar 0.** 45 of the clicks used lie in bar 0 (40 in (i), 5 in (ii)). All 45 have an empty step 0, because the decoder never
   uses bar 0's notes. Section 5.1 should say so. The effect on 26.38 % and 46.54 % is small.
7. **Section 5.7 lists only some missed predictions.** Also missed: the median (under 1 bar predicted, 2.75 and 3.00 found);
   the largest in (ii) (above 15 predicted, 9.88 found); root in (ii) (57 to 63 predicted, 64.47 found); local key in (i) (76 to 82
   predicted, 83.92 found); the sounding-set step's cost under load (0.3 to 0.8 predicted, 0.11 found in (i)).
8. **Section 5.1's "planned 11,720".** Only 11,676 clicks could be drawn, because four Corelli movements have fewer than 20 onsets
   (`M_establishment/clicks_notes.txt`).
9. **Section 4's wording "no settled answer moved by more than its interval"** is unclear. Say "for the settled answers every
   interval holds 0".

## The six questions

1. **Premises and figures.** M's premises were checked before the queue: replay, limits, step 0, references, graders, tables. I
   compared every figure of sections 4, 5 and 9.1 to 9.3 with its generated file. Every number is quoted correctly. The
   errors are in words (F1 to F3).
2. **Findings.** They follow from the evidence, apart from F1 to F3 and second-kind points 1 to 3. The click draw is uniform over a
   piece's distinct onsets, then over the notes that begin there; bar 0 is included. The bands and the common sets are as
   declared. The equal-music comparison uses only clicks with a graded reading in both, and the report says so.
3. **Recommendation (rule 14).** None found in the report, the tables or the scripts.
4. **Whole-score runs (rule 11).** Not all listed: F4.
5. **Agreement with the whole-score reading** is nowhere treated as precision. Section 5.5 and the tables say it is not.
6. **Section 9 in plain words.** True to the figures except F2 and F3. Second-kind points 1 to 5 would make it less easy to misread.

## What I recomputed

All in this folder. The draws are my own (4,000 resamplings, another seed), so interval ends may differ in the second decimal.

- `recompute.py`, `recompute.out.txt`: from the raw growths in `M/runs/`, with my own replay, bands and resampling. More than 100
  figures: levels, paired differences, all three bands, music needed, step 0, right-to-wrong shares, equal music. **Every
  point value equals M's to two decimals.** The readings in M's data equal the raw ones (0 mismatches). The grades are read
  from M's data.
- `owngrade2.py`, `owngrade2.out.txt`: my own grader for (ii), from the DCML tables, without run 10's or the repository's code. Root
  64.44 against M's 64.47 %; local key 64.59 against 64.68 %. 4,550 of 4,672 clicks have the same root tally. Of the 122 that
  differ in root or key, 102 are clicks that my grader leaves ungraded. I did not write my own grader for (i).
- `recompute2.py`, `recompute2.out.txt`: act 7's medians from the raw outputs (all six medians, largest values and "slower"
  counts equal the report's); the whole-score times; the totals of section 6; the 17,644 hashes' count.
  The two hash files (`G0/ours_hashes_start.json`, `G0/h_act5.json`) are equal; I checked this in a run whose output I did not keep.
- `limits.py`, `limits.out.txt`: F2.

**Not checked:** O's effect figures were compared with `O_effect.md` and `O_findings.md`, not recomputed from O's raw outputs.
