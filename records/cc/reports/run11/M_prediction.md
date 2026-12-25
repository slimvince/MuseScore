# Piece M, run 11: prediction (written before any click was drawn or any click measured)

Written 2026-12-24, on the landing `9717475ec2`. Not edited afterwards. Read so far: the instruction, run 10's S and act 7
records, the product mode and the bounded span's loop at the landing, run 9's stored outputs (for times only), and two
trial runs of the facts mode (one chorale, one Dvorak piece; no decode).

## What will be measured

The growth settings on clicked single notes (brief M): stop test A, B; step 1 bar, 2 bars, 1 sounding-set change; empty rule
E1, E2, E3; limit 8, 16, 32 bars. 54 combinations, on (i) 316 chorales x 10 clicks = 3,160; (ii) 586 DCML movements x 20 =
11,720; (iii) 23 large scores x 10 = 230.

## Definitions fixed now

- **Click:** an onset drawn uniformly, without replacement within a piece, over the piece's distinct note onsets (written notes,
  no grace notes, bar 0 and mid-bar included); then one of the written notes that begin there, uniformly. The range is that
  note's onset to its written end. A piece with fewer onsets gives all of them.
- **One stored sequence per click and step size:** the run with B, E1, the largest limit. A stops no later than B; E2 only adds
  chances to settle; E3 ends no later than E1; a smaller limit only cuts. So every combination is read from it.
- **Outcome:** settled; reached both ends; cut off (by the limit, by E3); no answer; undeterminable (a run ended early).
- **Answer:** the last non-empty step's reading inside the click.
- **Same reading:** the tool's: every segment's bounds inside the click, tonic, mode, class key.
- **Music needed:** the span of the first step whose reading equals the answer, in bars: its ticks divided by the nominal
  length of the bar the click starts in. Bands: less than a bar (< 1), one bar (1 to < 2), more (2 or more).
- **Right / wrong at a step** (per column root, numeral, local key): right = all of the click's graded ticks agree; wrong = some do
  not; ungraded = none is graded. A flip is between two consecutive non-empty steps, both graded.
- **At equal music:** the answer a growth shows having read at most m bars (its last non-empty step whose span is at most m bars,
  held once the stop test has held), m = the clicked range alone, 1, 2, 3, 5, 7.
- **Grading:** run 10's: (i) a8's cells restricted to the click; numeral agreement = exact or partial; (ii) `dcml_joint_grade`'s
  grid; numeral agreement = the exact label. The two numeral columns are therefore not comparable with each other.
- **Intervals:** 95 %, percentile, 2,000 resamplings of pieces, seed 20261224; paired differences against A, 1 bar, E1, 32.
- **Cost:** the sum of the first analysis time of each step's span, under load. It compares combinations only.

## Premises

| premise | state |
|---|---|
| Run 9's populations are present: 316, 586, 23 pieces, every score file present | verified (`pops.py`) |
| A sequence under B, E1, limit 32 holds every combination's steps | verified by reading `jointboundedspan.cpp` at the landing (`growBoundedSpan`, `ReadingRun`); to be checked on the build with real runs of each combination |
| `reuseAnalyses` gives the same lines as fresh analyses | verified at the landing by its own test (`test_batch_analyze_span_product.py`, check 4), read; unverified after P and Z |
| The product mode takes tick ranges and the sounding-set step | unverified: P and Z are not written yet |
| Notes in bar 0 are never evidence for the decoder | verified by reading (`Piece::prepare`: measure 0 notes are skipped) |
| The facts mode lists every written note but bar 0's | verified by reading (`spanStudyFactsJson` lists `notesByEvent`) |
| A step's reading holds every field the graders use, so a region made from it is graded as the tool's own document | to be checked on run 9's outputs, which hold both |
| The decode runs on one thread | verified: no thread setting in `src/composing` at the landing |
| Whole-score readings are the same in the start build and the measured build | unverified until act 4's proofs; to be spot-checked |

## What I expect

1. **Settled** under the baseline: (i) above 99 %; (ii) 97 to 99 %; (iii) 90 to 97 %. Cut off at 32: (i) under 0.2 %; (ii) 0.3 to 1 %;
   (iii) 1 to 4 %. A click in bar 0 is more often empty at step 0.
2. **Step 0 empty** more often than for whole-bar selections: 10 to 30 % of clicks (a short note can offer no chord to start with).
3. **Music needed**, baseline: less than a bar for 50 to 65 % of clicks; the rest more; "one bar" rare with bar steps, since step
   1 already spans three bars. Median under 1 bar, 90th percentile 3 bars, (ii)'s largest above 15.
   With the sounding-set step: less than a bar for 75 to 90 %.
4. **How good by band:** the answers that needed less than a bar are better than the others by 3 to 12 points in root.
5. **Against the human analyses**, baseline: (i) root 82 to 87 %, numeral 65 to 72 %, local key 76 to 82 %; (ii) root 57 to 63 %,
   numeral 18 to 23 %, local key 58 to 66 %. All a little below run 10's whole-bar selections.
6. **B against A:** root within 0.5 points, local key 0 to +1.5. **2 bars against 1:** local key 0 to +1.5, root within 0.5.
   **Sounding-set against 1 bar, A:** lower: root -1 to -5, numeral -2 to -7, local key -4 to -12, because two readings of
   nearly the same few notes agree easily.
7. **E2, E3 against E1:** under 0.3 % of answers differ with bar steps; more with the sounding-set step (0.5 to 3 %).
8. **Limits:** 8 against 32 changes under 0.1 % of answers.
9. **Agreement with the whole-score reading**, all three, baseline: (i) 90 to 95 %; (ii) 85 to 92 %; sounding-set step 10 to 20 points lower.
10. **Flips:** per step, right to wrong in root 1 to 3 % of steps with bar steps, wrong to right somewhat more; per step fewer with
    the sounding-set step. At 3 bars of music the two units' shares right differ by under 2 points once the stop test is set aside.
11. **Cost under load** against the baseline: B 1.8 to 2.1 times; 2 bars 1.4 to 1.8; sounding-set step 0.3 to 0.8 with A.
12. **Wall time** for everything at 6 processes: 7 to 12 hours, so the 8-hour budget is likely to cut (ii)'s later clicks.
13. **Establishment:** step 0's span holds exactly the sounding notes on 20 of 20 clicks.
