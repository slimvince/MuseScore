# The four settings graded (run 10, piece S)

Generated from `S_settings_tables.json` by `render_md.py`; no figure is typed. Every figure is followed by its 95 % interval by resampling pieces (2000 draws, seed 20261224, percentile). The baseline is **A, step 1, E1, no limit (reference)** (run 9's rule A). Paired differences are in percentage points over the selections determinable (and, for readings, answered) under both. No row is a recommendation (rule 14).

A and B are the stop tests (two and three equal consecutive readings); the step is in bars on each side; E1, E2 and E3 are the empty-step rules; the limit is in bars on each side. "No limit" is a reference only. The stop test compares the key cells of the reading (bounds, tonic, mode, class key), not chord roots and qualities.

An interval of zero width ([100.00, 100.00], [+0.00, +0.00]) means that every resampled value is the same because the data hold no differing case. It is not a statement that the uncertainty is zero.

**(ii) Roman numeral: from a held patch** (G-1, applied in S's worktree; held because it moves a8). The root and local-key columns do not depend on it. G's findings: the exact numeral figure is still too low by at most 0.032 points (at most 0.096 in one corpus), where both sides write the same augmented sixth on different roots. **(i) is graded with the landing's grader, without the patch.**

**(ii) local key:** G established how the DCML key labels are resolved to a tonic and a mode; how our keys are compared with them is not covered by that check.

## (i) Bach chorales: 316 pieces, 4394 selections

Share of the answered selections' duration that the human grading covers, baseline: 99.71 [99.60, 99.82] %.

### Stop test, empty step and limit, one at a time (step 1, every selection)

| combination | n | settled % | reached the whole score % | cut off by the limit % | cut off by E3 % | no answer (n) | undeterminable (n) | another answer than the baseline (n) |
|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 4394 | 100.00 [100.00, 100.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 0 | 0 |
| B, step 1, E1, no limit (reference) | 4394 | 99.95 [99.88, 100.00] | 0.05 [0.00, 0.12] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 0 | 128 |
| A, step 1, E2, no limit (reference) | 4394 | 100.00 [100.00, 100.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 0 | 0 |
| A, step 1, E3, no limit (reference) | 4394 | 100.00 [100.00, 100.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 0 | 0 |
| A, step 1, E1, limit 8 | 4394 | 100.00 [100.00, 100.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 0 | 0 |
| A, step 1, E1, limit 16 | 4394 | 100.00 [100.00, 100.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 0 | 0 |
| A, step 1, E1, limit 32 | 4394 | 100.00 [100.00, 100.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 0 | 0 |

| combination | settled extent, median (bars) | settled extent, 90th (bars) | settled extent, largest (bars) | whole growth, median | whole growth, 90th | whole growth, largest | cost: mean ms per selection | cost against one whole-score decode | cost ratio to the baseline (paired) |
|---|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 1 [1, 2] | 2 [2, 2] | 6 [5, 6] | 1 [1, 2] | 2 [2, 2] | 6 [5, 6] | 2467 [2343, 2607] | 0.318 [0.294, 0.345] | 1.000 [1.000, 1.000] |
| B, step 1, E1, no limit (reference) | 3 [2, 3] | 3 [3, 3] | 7 [6, 7] | 3 [2, 3] | 3 [3, 3] | 7 [6, 7] | 5098 [4880, 5335] | 0.657 [0.607, 0.713] | 2.066 [2.039, 2.094] |
| A, step 1, E2, no limit (reference) | 1 [1, 2] | 2 [2, 2] | 6 [5, 6] | 1 [1, 2] | 2 [2, 2] | 6 [5, 6] | 2467 [2343, 2607] | 0.318 [0.294, 0.345] | 1.000 [1.000, 1.000] |
| A, step 1, E3, no limit (reference) | 1 [1, 2] | 2 [2, 2] | 6 [5, 6] | 1 [1, 2] | 2 [2, 2] | 6 [5, 6] | 2467 [2343, 2607] | 0.318 [0.294, 0.345] | 1.000 [1.000, 1.000] |
| A, step 1, E1, limit 8 | 1 [1, 2] | 2 [2, 2] | 6 [5, 6] | 1 [1, 2] | 2 [2, 2] | 6 [5, 6] | 2467 [2343, 2607] | 0.318 [0.294, 0.345] | 1.000 [1.000, 1.000] |
| A, step 1, E1, limit 16 | 1 [1, 2] | 2 [2, 2] | 6 [5, 6] | 1 [1, 2] | 2 [2, 2] | 6 [5, 6] | 2467 [2343, 2607] | 0.318 [0.294, 0.345] | 1.000 [1.000, 1.000] |
| A, step 1, E1, limit 32 | 1 [1, 2] | 2 [2, 2] | 6 [5, 6] | 1 [1, 2] | 2 [2, 2] | 6 [5, 6] | 2467 [2343, 2607] | 0.318 [0.294, 0.345] | 1.000 [1.000, 1.000] |

| combination: agreement with the whole-score reading | n | tonic % | mode % | chord % | all three % | all three: paired difference | whole-score reading empty (n) | of these answered % |
|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 4394 | 98.68 [98.28, 99.04] | 99.46 [99.26, 99.62] | 99.41 [99.21, 99.60] | 98.37 [97.94, 98.77] | +0.00 [+0.00, +0.00] | 0 | - |
| B, step 1, E1, no limit (reference) | 4394 | 99.85 [99.74, 99.94] | 99.93 [99.85, 99.99] | 99.94 [99.90, 99.98] | 99.81 [99.70, 99.91] | +1.44 [+1.08, +1.83] | 0 | - |
| A, step 1, E2, no limit (reference) | 4394 | 98.68 [98.28, 99.04] | 99.46 [99.26, 99.62] | 99.41 [99.21, 99.60] | 98.37 [97.94, 98.77] | +0.00 [+0.00, +0.00] | 0 | - |
| A, step 1, E3, no limit (reference) | 4394 | 98.68 [98.28, 99.04] | 99.46 [99.26, 99.62] | 99.41 [99.21, 99.60] | 98.37 [97.94, 98.77] | +0.00 [+0.00, +0.00] | 0 | - |
| A, step 1, E1, limit 8 | 4394 | 98.68 [98.28, 99.04] | 99.46 [99.26, 99.62] | 99.41 [99.21, 99.60] | 98.37 [97.94, 98.77] | +0.00 [+0.00, +0.00] | 0 | - |
| A, step 1, E1, limit 16 | 4394 | 98.68 [98.28, 99.04] | 99.46 [99.26, 99.62] | 99.41 [99.21, 99.60] | 98.37 [97.94, 98.77] | +0.00 [+0.00, +0.00] | 0 | - |
| A, step 1, E1, limit 32 | 4394 | 98.68 [98.28, 99.04] | 99.46 [99.26, 99.62] | 99.41 [99.21, 99.60] | 98.37 [97.94, 98.77] | +0.00 [+0.00, +0.00] | 0 | - |

| combination: root against the human analysis | n answered | all answered % | n common | common set % | baseline on the common set % | paired difference | whole-score reading, every selection % |
|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 4394 | 87.20 [86.55, 87.83] | 4394 | 87.20 [86.55, 87.83] | 87.20 [86.55, 87.83] | +0.00 [+0.00, +0.00] | 87.18 [86.55, 87.80] |
| B, step 1, E1, no limit (reference) | 4394 | 87.18 [86.55, 87.80] | 4394 | 87.18 [86.55, 87.80] | 87.20 [86.55, 87.83] | -0.02 [-0.12, +0.09] | 87.18 [86.55, 87.80] |
| A, step 1, E2, no limit (reference) | 4394 | 87.20 [86.55, 87.83] | 4394 | 87.20 [86.55, 87.83] | 87.20 [86.55, 87.83] | +0.00 [+0.00, +0.00] | 87.18 [86.55, 87.80] |
| A, step 1, E3, no limit (reference) | 4394 | 87.20 [86.55, 87.83] | 4394 | 87.20 [86.55, 87.83] | 87.20 [86.55, 87.83] | +0.00 [+0.00, +0.00] | 87.18 [86.55, 87.80] |
| A, step 1, E1, limit 8 | 4394 | 87.20 [86.55, 87.83] | 4394 | 87.20 [86.55, 87.83] | 87.20 [86.55, 87.83] | +0.00 [+0.00, +0.00] | 87.18 [86.55, 87.80] |
| A, step 1, E1, limit 16 | 4394 | 87.20 [86.55, 87.83] | 4394 | 87.20 [86.55, 87.83] | 87.20 [86.55, 87.83] | +0.00 [+0.00, +0.00] | 87.18 [86.55, 87.80] |
| A, step 1, E1, limit 32 | 4394 | 87.20 [86.55, 87.83] | 4394 | 87.20 [86.55, 87.83] | 87.20 [86.55, 87.83] | +0.00 [+0.00, +0.00] | 87.18 [86.55, 87.80] |

| combination: Roman numeral against the human analysis | n answered | all answered % | n common | common set % | baseline on the common set % | paired difference | whole-score reading, every selection % |
|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 4394 | 72.98 [71.84, 74.07] | 4394 | 72.98 [71.84, 74.07] | 72.98 [71.84, 74.07] | +0.00 [+0.00, +0.00] | 73.00 [71.83, 74.06] |
| B, step 1, E1, no limit (reference) | 4394 | 73.00 [71.85, 74.06] | 4394 | 73.00 [71.85, 74.06] | 72.98 [71.84, 74.07] | +0.02 [-0.17, +0.23] | 73.00 [71.83, 74.06] |
| A, step 1, E2, no limit (reference) | 4394 | 72.98 [71.84, 74.07] | 4394 | 72.98 [71.84, 74.07] | 72.98 [71.84, 74.07] | +0.00 [+0.00, +0.00] | 73.00 [71.83, 74.06] |
| A, step 1, E3, no limit (reference) | 4394 | 72.98 [71.84, 74.07] | 4394 | 72.98 [71.84, 74.07] | 72.98 [71.84, 74.07] | +0.00 [+0.00, +0.00] | 73.00 [71.83, 74.06] |
| A, step 1, E1, limit 8 | 4394 | 72.98 [71.84, 74.07] | 4394 | 72.98 [71.84, 74.07] | 72.98 [71.84, 74.07] | +0.00 [+0.00, +0.00] | 73.00 [71.83, 74.06] |
| A, step 1, E1, limit 16 | 4394 | 72.98 [71.84, 74.07] | 4394 | 72.98 [71.84, 74.07] | 72.98 [71.84, 74.07] | +0.00 [+0.00, +0.00] | 73.00 [71.83, 74.06] |
| A, step 1, E1, limit 32 | 4394 | 72.98 [71.84, 74.07] | 4394 | 72.98 [71.84, 74.07] | 72.98 [71.84, 74.07] | +0.00 [+0.00, +0.00] | 73.00 [71.83, 74.06] |

| combination: local key against the human analysis | n answered | all answered % | n common | common set % | baseline on the common set % | paired difference | whole-score reading, every selection % |
|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 4394 | 82.35 [81.05, 83.56] | 4394 | 82.35 [81.05, 83.56] | 82.35 [81.05, 83.56] | +0.00 [+0.00, +0.00] | 82.53 [81.25, 83.74] |
| B, step 1, E1, no limit (reference) | 4394 | 82.52 [81.23, 83.71] | 4394 | 82.52 [81.23, 83.71] | 82.35 [81.05, 83.56] | +0.17 [-0.07, +0.42] | 82.53 [81.25, 83.74] |
| A, step 1, E2, no limit (reference) | 4394 | 82.35 [81.05, 83.56] | 4394 | 82.35 [81.05, 83.56] | 82.35 [81.05, 83.56] | +0.00 [+0.00, +0.00] | 82.53 [81.25, 83.74] |
| A, step 1, E3, no limit (reference) | 4394 | 82.35 [81.05, 83.56] | 4394 | 82.35 [81.05, 83.56] | 82.35 [81.05, 83.56] | +0.00 [+0.00, +0.00] | 82.53 [81.25, 83.74] |
| A, step 1, E1, limit 8 | 4394 | 82.35 [81.05, 83.56] | 4394 | 82.35 [81.05, 83.56] | 82.35 [81.05, 83.56] | +0.00 [+0.00, +0.00] | 82.53 [81.25, 83.74] |
| A, step 1, E1, limit 16 | 4394 | 82.35 [81.05, 83.56] | 4394 | 82.35 [81.05, 83.56] | 82.35 [81.05, 83.56] | +0.00 [+0.00, +0.00] | 82.53 [81.25, 83.74] |
| A, step 1, E1, limit 32 | 4394 | 82.35 [81.05, 83.56] | 4394 | 82.35 [81.05, 83.56] | 82.35 [81.05, 83.56] | +0.00 [+0.00, +0.00] | 82.53 [81.25, 83.74] |

### Step, on the 879 selections with both steps

| combination | n | settled % | reached the whole score % | cut off by the limit % | cut off by E3 % | no answer (n) | undeterminable (n) | another answer than the baseline (n) |
|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 879 | 100.00 [100.00, 100.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 0 | 0 |
| A, step 2, E1, no limit (reference) | 879 | 99.89 [99.64, 100.00] | 0.11 [0.00, 0.36] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 0 | 30 |

| combination | settled extent, median (bars) | settled extent, 90th (bars) | settled extent, largest (bars) | whole growth, median | whole growth, 90th | whole growth, largest | cost: mean ms per selection | cost against one whole-score decode | cost ratio to the baseline (paired) |
|---|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 1 [1, 1] | 2 [2, 2] | 5 [3, 5] | 1 [1, 1] | 2 [2, 2] | 5 [3, 5] | 2407 [2257, 2584] | 0.315 [0.286, 0.349] | 1.000 [1.000, 1.000] |
| A, step 2, E1, no limit (reference) | 2 [2, 4] | 4 [4, 4] | 6 [6, 6] | 2 [2, 4] | 4 [4, 4] | 6 [6, 6] | 3961 [3732, 4216] | 0.519 [0.472, 0.571] | 1.646 [1.602, 1.688] |

| combination: agreement with the whole-score reading | n | tonic % | mode % | chord % | all three % | all three: paired difference | whole-score reading empty (n) | of these answered % |
|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 879 | 98.23 [97.38, 98.96] | 99.21 [98.63, 99.67] | 99.39 [99.04, 99.70] | 97.99 [97.05, 98.79] | +0.00 [+0.00, +0.00] | 0 | - |
| A, step 2, E1, no limit (reference) | 879 | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | +2.01 [+1.20, +2.94] | 0 | - |

| combination: root against the human analysis | n answered | all answered % | n common | common set % | baseline on the common set % | paired difference | whole-score reading, every selection % |
|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 879 | 86.68 [85.37, 87.93] | 879 | 86.68 [85.37, 87.93] | 86.68 [85.37, 87.93] | +0.00 [+0.00, +0.00] | 86.76 [85.43, 88.04] |
| A, step 2, E1, no limit (reference) | 879 | 86.76 [85.43, 88.04] | 879 | 86.76 [85.43, 88.04] | 86.68 [85.37, 87.93] | +0.08 [-0.08, +0.25] | 86.76 [85.43, 88.04] |

| combination: Roman numeral against the human analysis | n answered | all answered % | n common | common set % | baseline on the common set % | paired difference | whole-score reading, every selection % |
|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 879 | 73.26 [71.23, 75.31] | 879 | 73.26 [71.23, 75.31] | 73.26 [71.23, 75.31] | +0.00 [+0.00, +0.00] | 73.15 [71.09, 75.27] |
| A, step 2, E1, no limit (reference) | 879 | 73.15 [71.09, 75.27] | 879 | 73.15 [71.09, 75.27] | 73.26 [71.23, 75.31] | -0.11 [-0.67, +0.39] | 73.15 [71.09, 75.27] |

| combination: local key against the human analysis | n answered | all answered % | n common | common set % | baseline on the common set % | paired difference | whole-score reading, every selection % |
|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 879 | 83.25 [81.20, 85.24] | 879 | 83.25 [81.20, 85.24] | 83.25 [81.20, 85.24] | +0.00 [+0.00, +0.00] | 83.38 [81.26, 85.33] |
| A, step 2, E1, no limit (reference) | 879 | 83.38 [81.26, 85.33] | 879 | 83.38 [81.26, 85.33] | 83.25 [81.20, 85.24] | +0.13 [-0.51, +0.81] | 83.38 [81.26, 85.33] |

### Every combination whose root agreement differs from the baseline's by more than its interval

(the paired difference's 95 % interval leaves out 0; 24 combinations at step 1 on every selection, 24 at step 2 on the selections with both steps)

None.

## (ii) the DCML corpora: 295 pieces, 7162 selections

Share of the answered selections' duration that the human grading covers, baseline: 99.65 [99.53, 99.76] %.

### Stop test, empty step and limit, one at a time (step 1, every selection)

| combination | n | settled % | reached the whole score % | cut off by the limit % | cut off by E3 % | no answer (n) | undeterminable (n) | another answer than the baseline (n) |
|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 7162 | 99.22 [98.82, 99.60] | 0.60 [0.28, 0.97] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 17 | 13 | 0 |
| B, step 1, E1, no limit (reference) | 7162 | 98.97 [98.51, 99.39] | 0.82 [0.45, 1.25] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 17 | 15 | 506 |
| A, step 1, E2, no limit (reference) | 7162 | 99.22 [98.82, 99.60] | 0.60 [0.28, 0.97] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 17 | 13 | 0 |
| A, step 1, E3, no limit (reference) | 7162 | 98.95 [98.51, 99.35] | 0.38 [0.12, 0.68] | 0.00 [0.00, 0.00] | 0.61 [0.36, 0.89] | 17 | 4 | 9 |
| A, step 1, E1, limit 8 | 7162 | 99.22 [98.82, 99.60] | 0.15 [0.01, 0.35] | 0.63 [0.31, 1.00] | 0.00 [0.00, 0.00] | 21 | 0 | 0 |
| A, step 1, E1, limit 16 | 7162 | 99.22 [98.82, 99.60] | 0.25 [0.06, 0.51] | 0.53 [0.26, 0.84] | 0.00 [0.00, 0.00] | 21 | 0 | 0 |
| A, step 1, E1, limit 32 | 7162 | 99.22 [98.82, 99.60] | 0.49 [0.20, 0.85] | 0.28 [0.11, 0.48] | 0.00 [0.00, 0.00] | 20 | 1 | 0 |

| combination | settled extent, median (bars) | settled extent, 90th (bars) | settled extent, largest (bars) | whole growth, median | whole growth, 90th | whole growth, largest | cost: mean ms per selection | cost against one whole-score decode | cost ratio to the baseline (paired) |
|---|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 2 [2, 2] | 3 [3, 3] | 7 [6, 7] | 2 [2, 2] | 3 [3, 3] | 474 [67, 474] | 3514 [3229, 3842] | 0.146 [0.125, 0.170] | 1.000 [1.000, 1.000] |
| B, step 1, E1, no limit (reference) | 3 [3, 3] | 4 [4, 5] | 12 [9, 12] | 3 [3, 3] | 5 [4, 5] | 474 [86, 474] | 6622 [6092, 7225] | 0.275 [0.237, 0.321] | 1.885 [1.813, 1.953] |
| A, step 1, E2, no limit (reference) | 2 [2, 2] | 3 [3, 3] | 7 [6, 7] | 2 [2, 2] | 3 [3, 3] | 474 [67, 474] | 3511 [3226, 3840] | 0.146 [0.125, 0.170] | 0.999 [0.998, 1.000] |
| A, step 1, E3, no limit (reference) | 2 [2, 2] | 3 [3, 3] | 7 [6, 7] | 2 [2, 2] | 3 [3, 3] | 474 [33, 474] | 3501 [3217, 3831] | 0.145 [0.125, 0.169] | 0.997 [0.994, 0.999] |
| A, step 1, E1, limit 8 | 2 [2, 2] | 3 [3, 3] | 7 [6, 7] | 2 [2, 2] | 3 [3, 3] | 8 [8, 8] | 3352 [3165, 3547] | 0.139 [0.122, 0.158] | 0.951 [0.880, 1.000] |
| A, step 1, E1, limit 16 | 2 [2, 2] | 3 [3, 3] | 7 [6, 7] | 2 [2, 2] | 3 [3, 3] | 16 [16, 16] | 3408 [3201, 3614] | 0.139 [0.123, 0.159] | 0.952 [0.884, 1.000] |
| A, step 1, E1, limit 32 | 2 [2, 2] | 3 [3, 3] | 7 [6, 7] | 2 [2, 2] | 3 [3, 3] | 32 [32, 32] | 3632 [3292, 4013] | 0.144 [0.126, 0.166] | 0.958 [0.896, 1.000] |

| combination: agreement with the whole-score reading | n | tonic % | mode % | chord % | all three % | all three: paired difference | whole-score reading empty (n) | of these answered % |
|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 6459 | 98.11 [97.73, 98.46] | 98.67 [98.34, 98.95] | 98.16 [97.73, 98.54] | 96.80 [96.18, 97.33] | +0.00 [+0.00, +0.00] | 668 | 96.71 [94.09, 98.78] |
| B, step 1, E1, no limit (reference) | 6459 | 99.56 [99.37, 99.71] | 99.66 [99.49, 99.80] | 99.57 [99.44, 99.69] | 99.21 [98.99, 99.40] | +2.41 [+2.01, +2.90] | 668 | 96.41 [93.78, 98.53] |
| A, step 1, E2, no limit (reference) | 6459 | 98.11 [97.73, 98.46] | 98.67 [98.34, 98.95] | 98.16 [97.73, 98.54] | 96.80 [96.18, 97.33] | +0.00 [+0.00, +0.00] | 668 | 96.71 [94.09, 98.78] |
| A, step 1, E3, no limit (reference) | 6459 | 98.11 [97.73, 98.46] | 98.67 [98.34, 98.95] | 98.14 [97.71, 98.52] | 96.78 [96.16, 97.32] | -0.02 [-0.04, +0.00] | 668 | 97.31 [94.58, 99.29] |
| A, step 1, E1, limit 8 | 6459 | 98.11 [97.73, 98.46] | 98.67 [98.34, 98.95] | 98.16 [97.73, 98.54] | 96.80 [96.18, 97.33] | +0.00 [+0.00, +0.00] | 668 | 97.31 [94.58, 99.29] |
| A, step 1, E1, limit 16 | 6459 | 98.11 [97.73, 98.46] | 98.67 [98.34, 98.95] | 98.16 [97.73, 98.54] | 96.80 [96.18, 97.33] | +0.00 [+0.00, +0.00] | 668 | 97.31 [94.58, 99.29] |
| A, step 1, E1, limit 32 | 6459 | 98.11 [97.73, 98.46] | 98.67 [98.34, 98.95] | 98.16 [97.73, 98.54] | 96.80 [96.18, 97.33] | +0.00 [+0.00, +0.00] | 668 | 97.31 [94.58, 99.29] |

| combination: root against the human analysis | n answered | all answered % | n common | common set % | baseline on the common set % | paired difference | whole-score reading, every selection % |
|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 7132 | 63.03 [61.60, 64.37] | 7132 | 63.03 [61.60, 64.37] | 63.03 [61.60, 64.37] | +0.00 [+0.00, +0.00] | 63.11 [61.62, 64.53] |
| B, step 1, E1, no limit (reference) | 7130 | 62.96 [61.51, 64.29] | 7130 | 62.96 [61.51, 64.29] | 63.03 [61.60, 64.37] | -0.07 [-0.19, +0.06] | 63.11 [61.62, 64.53] |
| A, step 1, E2, no limit (reference) | 7132 | 63.03 [61.60, 64.37] | 7132 | 63.03 [61.60, 64.37] | 63.03 [61.60, 64.37] | +0.00 [+0.00, +0.00] | 63.11 [61.62, 64.53] |
| A, step 1, E3, no limit (reference) | 7141 | 63.03 [61.61, 64.37] | 7132 | 63.03 [61.60, 64.37] | 63.03 [61.60, 64.37] | +0.00 [-0.01, +0.02] | 63.11 [61.62, 64.53] |
| A, step 1, E1, limit 8 | 7141 | 63.03 [61.60, 64.37] | 7132 | 63.03 [61.60, 64.37] | 63.03 [61.60, 64.37] | +0.00 [+0.00, +0.00] | 63.11 [61.62, 64.53] |
| A, step 1, E1, limit 16 | 7141 | 63.03 [61.60, 64.37] | 7132 | 63.03 [61.60, 64.37] | 63.03 [61.60, 64.37] | +0.00 [+0.00, +0.00] | 63.11 [61.62, 64.53] |
| A, step 1, E1, limit 32 | 7141 | 63.03 [61.60, 64.37] | 7132 | 63.03 [61.60, 64.37] | 63.03 [61.60, 64.37] | +0.00 [+0.00, +0.00] | 63.11 [61.62, 64.53] |

| combination: Roman numeral against the human analysis | n answered | all answered % | n common | common set % | baseline on the common set % | paired difference | whole-score reading, every selection % |
|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 7132 | 22.55 [21.25, 23.86] | 7132 | 22.55 [21.25, 23.86] | 22.55 [21.25, 23.86] | +0.00 [+0.00, +0.00] | 22.67 [21.22, 24.06] |
| B, step 1, E1, no limit (reference) | 7130 | 22.58 [21.27, 23.89] | 7130 | 22.58 [21.27, 23.89] | 22.56 [21.24, 23.87] | +0.03 [-0.14, +0.20] | 22.67 [21.22, 24.06] |
| A, step 1, E2, no limit (reference) | 7132 | 22.55 [21.25, 23.86] | 7132 | 22.55 [21.25, 23.86] | 22.55 [21.25, 23.86] | +0.00 [+0.00, +0.00] | 22.67 [21.22, 24.06] |
| A, step 1, E3, no limit (reference) | 7141 | 22.55 [21.25, 23.87] | 7132 | 22.56 [21.24, 23.87] | 22.55 [21.25, 23.86] | +0.01 [-0.01, +0.03] | 22.67 [21.22, 24.06] |
| A, step 1, E1, limit 8 | 7141 | 22.55 [21.24, 23.86] | 7132 | 22.55 [21.25, 23.86] | 22.55 [21.25, 23.86] | +0.00 [+0.00, +0.00] | 22.67 [21.22, 24.06] |
| A, step 1, E1, limit 16 | 7141 | 22.55 [21.24, 23.86] | 7132 | 22.55 [21.25, 23.86] | 22.55 [21.25, 23.86] | +0.00 [+0.00, +0.00] | 22.67 [21.22, 24.06] |
| A, step 1, E1, limit 32 | 7141 | 22.55 [21.24, 23.86] | 7132 | 22.55 [21.25, 23.86] | 22.55 [21.25, 23.86] | +0.00 [+0.00, +0.00] | 22.67 [21.22, 24.06] |

| combination: local key against the human analysis | n answered | all answered % | n common | common set % | baseline on the common set % | paired difference | whole-score reading, every selection % |
|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 7132 | 66.96 [64.72, 69.12] | 7132 | 66.96 [64.72, 69.12] | 66.96 [64.72, 69.12] | +0.00 [+0.00, +0.00] | 67.02 [64.47, 69.35] |
| B, step 1, E1, no limit (reference) | 7130 | 67.23 [64.94, 69.45] | 7130 | 67.23 [64.94, 69.45] | 66.99 [64.74, 69.17] | +0.24 [-0.00, +0.48] | 67.02 [64.47, 69.35] |
| A, step 1, E2, no limit (reference) | 7132 | 66.96 [64.72, 69.12] | 7132 | 66.96 [64.72, 69.12] | 66.96 [64.72, 69.12] | +0.00 [+0.00, +0.00] | 67.02 [64.47, 69.35] |
| A, step 1, E3, no limit (reference) | 7141 | 66.98 [64.75, 69.15] | 7132 | 66.96 [64.71, 69.11] | 66.96 [64.72, 69.12] | -0.00 [-0.02, +0.00] | 67.02 [64.47, 69.35] |
| A, step 1, E1, limit 8 | 7141 | 66.99 [64.76, 69.15] | 7132 | 66.96 [64.72, 69.12] | 66.96 [64.72, 69.12] | +0.00 [+0.00, +0.00] | 67.02 [64.47, 69.35] |
| A, step 1, E1, limit 16 | 7141 | 66.99 [64.76, 69.15] | 7132 | 66.96 [64.72, 69.12] | 66.96 [64.72, 69.12] | +0.00 [+0.00, +0.00] | 67.02 [64.47, 69.35] |
| A, step 1, E1, limit 32 | 7141 | 66.99 [64.76, 69.15] | 7132 | 66.96 [64.72, 69.12] | 66.96 [64.72, 69.12] | +0.00 [+0.00, +0.00] | 67.02 [64.47, 69.35] |

### Step, on the 1431 selections with both steps

| combination | n | settled % | reached the whole score % | cut off by the limit % | cut off by E3 % | no answer (n) | undeterminable (n) | another answer than the baseline (n) |
|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 1431 | 99.02 [98.36, 99.58] | 0.77 [0.28, 1.38] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 5 | 3 | 0 |
| A, step 2, E1, no limit (reference) | 1431 | 98.81 [98.04, 99.44] | 1.05 [0.43, 1.78] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 6 | 2 | 97 |

| combination | settled extent, median (bars) | settled extent, 90th (bars) | settled extent, largest (bars) | whole growth, median | whole growth, 90th | whole growth, largest | cost: mean ms per selection | cost against one whole-score decode | cost ratio to the baseline (paired) |
|---|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 2 [2, 2] | 3 [3, 3] | 6 [5, 6] | 2 [2, 2] | 3 [3, 3] | 59 [30, 59] | 3557 [3046, 4405] | 0.149 [0.120, 0.192] | 1.000 [1.000, 1.000] |
| A, step 2, E1, no limit (reference) | 4 [4, 4] | 4 [4, 4] | 10 [8, 10] | 4 [4, 4] | 4 [4, 4] | 88 [34, 88] | 5814 [4600, 7486] | 0.243 [0.187, 0.325] | 1.361 [1.197, 1.484] |

| combination: agreement with the whole-score reading | n | tonic % | mode % | chord % | all three % | all three: paired difference | whole-score reading empty (n) | of these answered % |
|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 1291 | 97.97 [97.26, 98.57] | 98.53 [97.98, 99.01] | 98.42 [97.73, 98.98] | 96.93 [96.01, 97.73] | +0.00 [+0.00, +0.00] | 137 | 94.89 [89.51, 99.00] |
| A, step 2, E1, no limit (reference) | 1291 | 99.37 [98.98, 99.70] | 99.44 [99.07, 99.75] | 99.41 [98.89, 99.78] | 98.88 [98.24, 99.39] | +1.94 [+1.38, +2.57] | 137 | 94.89 [89.74, 98.91] |

| combination: root against the human analysis | n answered | all answered % | n common | common set % | baseline on the common set % | paired difference | whole-score reading, every selection % |
|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 1423 | 62.95 [61.11, 64.84] | 1423 | 62.95 [61.11, 64.84] | 62.95 [61.11, 64.84] | +0.00 [+0.00, +0.00] | 63.05 [61.02, 65.11] |
| A, step 2, E1, no limit (reference) | 1423 | 62.77 [60.95, 64.65] | 1422 | 62.78 [60.96, 64.65] | 62.94 [61.09, 64.83] | -0.16 [-0.37, +0.03] | 63.05 [61.02, 65.11] |

| combination: Roman numeral against the human analysis | n answered | all answered % | n common | common set % | baseline on the common set % | paired difference | whole-score reading, every selection % |
|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 1423 | 22.55 [20.70, 24.38] | 1423 | 22.55 [20.70, 24.38] | 22.55 [20.70, 24.38] | +0.00 [+0.00, +0.00] | 22.84 [20.76, 24.84] |
| A, step 2, E1, no limit (reference) | 1423 | 22.65 [20.80, 24.49] | 1422 | 22.65 [20.80, 24.50] | 22.54 [20.70, 24.36] | +0.11 [-0.12, +0.35] | 22.84 [20.76, 24.84] |

| combination: local key against the human analysis | n answered | all answered % | n common | common set % | baseline on the common set % | paired difference | whole-score reading, every selection % |
|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 1423 | 66.90 [63.95, 69.74] | 1423 | 66.90 [63.95, 69.74] | 66.90 [63.95, 69.74] | +0.00 [+0.00, +0.00] | 66.89 [63.66, 70.02] |
| A, step 2, E1, no limit (reference) | 1423 | 67.02 [64.03, 69.97] | 1422 | 67.01 [64.02, 69.95] | 66.89 [63.94, 69.74] | +0.12 [-0.23, +0.49] | 66.89 [63.66, 70.02] |

### Every combination whose root agreement differs from the baseline's by more than its interval

(the paired difference's 95 % interval leaves out 0; 24 combinations at step 1 on every selection, 24 at step 2 on the selections with both steps)

None.

## (iii) the large scores: 23 pieces, 230 selections

(iii) has no human analysis; it is compared only with the whole-score reading.

### Stop test, empty step and limit, one at a time (step 1, every selection)

| combination | n | settled % | reached the whole score % | cut off by the limit % | cut off by E3 % | no answer (n) | undeterminable (n) | another answer than the baseline (n) |
|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 230 | 98.26 [96.52, 99.57] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 4 | 0 |
| B, step 1, E1, no limit (reference) | 230 | 97.83 [96.09, 99.57] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 5 | 19 |
| A, step 1, E2, no limit (reference) | 230 | 98.26 [96.52, 99.57] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 4 | 0 |
| A, step 1, E3, no limit (reference) | 230 | 97.39 [95.22, 99.13] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 1.30 [0.00, 2.61] | 0 | 3 | 2 |
| A, step 1, E1, limit 8 | 230 | 98.26 [96.52, 99.57] | 0.00 [0.00, 0.00] | 1.74 [0.43, 3.48] | 0.00 [0.00, 0.00] | 3 | 0 | 0 |
| A, step 1, E1, limit 16 | 230 | 98.26 [96.52, 99.57] | 0.00 [0.00, 0.00] | 1.74 [0.43, 3.48] | 0.00 [0.00, 0.00] | 3 | 0 | 0 |
| A, step 1, E1, limit 32 | 230 | 98.26 [96.52, 99.57] | 0.00 [0.00, 0.00] | 1.74 [0.43, 3.48] | 0.00 [0.00, 0.00] | 3 | 0 | 0 |

| combination | settled extent, median (bars) | settled extent, 90th (bars) | settled extent, largest (bars) | whole growth, median | whole growth, 90th | whole growth, largest | cost: mean ms per selection | cost against one whole-score decode | cost ratio to the baseline (paired) |
|---|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 2 [2, 2] | 3 [3, 3] | 5 [4, 5] | 2 [2, 2] | 3 [3, 3] | 5 [4, 5] | 2781 [2069, 3830] | 0.006 [0.003, 0.019] | 1.000 [1.000, 1.000] |
| B, step 1, E1, no limit (reference) | 3 [3, 3] | 4 [4, 5] | 8 [6, 8] | 3 [3, 3] | 4 [4, 5] | 8 [6, 8] | 5844 [4412, 7855] | 0.013 [0.007, 0.041] | 2.098 [1.959, 2.299] |
| A, step 1, E2, no limit (reference) | 2 [2, 2] | 3 [3, 3] | 5 [4, 5] | 2 [2, 2] | 3 [3, 3] | 5 [4, 5] | 2778 [2067, 3824] | 0.006 [0.003, 0.019] | 0.999 [0.996, 1.000] |
| A, step 1, E3, no limit (reference) | 2 [2, 2] | 3 [3, 3] | 5 [4, 5] | 2 [2, 2] | 3 [3, 3] | 5 [4, 5] | 2753 [2035, 3800] | 0.006 [0.003, 0.019] | 0.992 [0.978, 1.000] |
| A, step 1, E1, limit 8 | 2 [2, 2] | 3 [3, 3] | 5 [4, 5] | 2 [2, 2] | 3 [3, 3] | 8 [8, 8] | 2802 [2107, 3804] | 0.007 [0.003, 0.020] | 1.000 [1.000, 1.000] |
| A, step 1, E1, limit 16 | 2 [2, 2] | 3 [3, 3] | 5 [4, 5] | 2 [2, 2] | 3 [3, 3] | 16 [16, 16] | 2940 [2237, 3942] | 0.007 [0.003, 0.021] | 1.000 [1.000, 1.000] |
| A, step 1, E1, limit 32 | 2 [2, 2] | 3 [3, 3] | 5 [4, 5] | 2 [2, 2] | 3 [3, 3] | 32 [32, 32] | 4310 [2785, 6184] | 0.010 [0.004, 0.032] | 1.000 [1.000, 1.000] |

| combination: agreement with the whole-score reading | n | tonic % | mode % | chord % | all three % | all three: paired difference | whole-score reading empty (n) | of these answered % |
|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 100 | 99.18 [97.09, 100.00] | 99.73 [99.03, 100.00] | 99.73 [99.04, 100.00] | 98.91 [96.67, 100.00] | +0.00 [+0.00, +0.00] | 130 | 96.92 [94.17, 99.23] |
| B, step 1, E1, no limit (reference) | 100 | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | 99.73 [99.04, 100.00] | 99.73 [99.04, 100.00] | +0.82 [+0.00, +2.90] | 130 | 96.15 [93.33, 98.67] |
| A, step 1, E2, no limit (reference) | 100 | 99.18 [97.09, 100.00] | 99.73 [99.03, 100.00] | 99.73 [99.04, 100.00] | 98.91 [96.67, 100.00] | +0.00 [+0.00, +0.00] | 130 | 96.92 [94.17, 99.23] |
| A, step 1, E3, no limit (reference) | 100 | 99.18 [97.09, 100.00] | 99.73 [99.03, 100.00] | 99.18 [97.65, 100.00] | 98.36 [95.80, 100.00] | -0.55 [-1.90, +0.00] | 130 | 97.69 [95.00, 100.00] |
| A, step 1, E1, limit 8 | 100 | 99.18 [97.09, 100.00] | 99.73 [99.03, 100.00] | 99.73 [99.04, 100.00] | 98.91 [96.67, 100.00] | +0.00 [+0.00, +0.00] | 130 | 97.69 [95.00, 100.00] |
| A, step 1, E1, limit 16 | 100 | 99.18 [97.09, 100.00] | 99.73 [99.03, 100.00] | 99.73 [99.04, 100.00] | 98.91 [96.67, 100.00] | +0.00 [+0.00, +0.00] | 130 | 97.69 [95.00, 100.00] |
| A, step 1, E1, limit 32 | 100 | 99.18 [97.09, 100.00] | 99.73 [99.03, 100.00] | 99.73 [99.04, 100.00] | 98.91 [96.67, 100.00] | +0.00 [+0.00, +0.00] | 130 | 97.69 [95.00, 100.00] |

### Step, on the 223 selections with both steps (pairs cut by a time cap and left out: 7 of 230)

| combination | n | settled % | reached the whole score % | cut off by the limit % | cut off by E3 % | no answer (n) | undeterminable (n) | another answer than the baseline (n) |
|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 223 | 100.00 [100.00, 100.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 0 | 0 |
| A, step 2, E1, no limit (reference) | 223 | 100.00 [100.00, 100.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0.00 [0.00, 0.00] | 0 | 0 | 21 |

| combination | settled extent, median (bars) | settled extent, 90th (bars) | settled extent, largest (bars) | whole growth, median | whole growth, 90th | whole growth, largest | cost: mean ms per selection | cost against one whole-score decode | cost ratio to the baseline (paired) |
|---|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 2 [2, 2] | 3 [3, 3] | 5 [4, 5] | 2 [2, 2] | 3 [3, 3] | 5 [4, 5] | 2765 [2044, 3827] | 0.006 [0.003, 0.019] | 1.000 [1.000, 1.000] |
| A, step 2, E1, no limit (reference) | 4 [4, 4] | 4 [4, 6] | 8 [6, 8] | 4 [4, 4] | 4 [4, 6] | 8 [6, 8] | 4441 [3296, 5962] | 0.010 [0.005, 0.030] | 1.606 [1.486, 1.763] |

| combination: agreement with the whole-score reading | n | tonic % | mode % | chord % | all three % | all three: paired difference | whole-score reading empty (n) | of these answered % |
|---|---|---|---|---|---|---|---|---|
| A, step 1, E1, no limit (reference) | 100 | 99.18 [97.09, 100.00] | 99.73 [99.03, 100.00] | 99.73 [99.04, 100.00] | 98.91 [96.67, 100.00] | +0.00 [+0.00, +0.00] | 123 | 100.00 [100.00, 100.00] |
| A, step 2, E1, no limit (reference) | 100 | 100.00 [100.00, 100.00] | 100.00 [100.00, 100.00] | 99.73 [99.04, 100.00] | 99.73 [99.04, 100.00] | +0.82 [+0.00, +2.90] | 123 | 100.00 [100.00, 100.00] |

