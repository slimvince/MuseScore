# Piece T (run 10) — checks and notes

Local commits in `C:/w10/T` (detached, on the landing `0256de7116`): T-1 `2d0edabf37`, T-2 `adb2191b50`, T-3 `eaa0b6bacc`.
The three patches applied in order to an index at the landing give the same trees as these commits.

## The checks (run 9's 50-check runner, `run_checks.py`; outputs in the folders named)

| Check | landing (`checks_0_before`) | T-1 (`checks_1_T1`) | T-2 (`checks_2_T2`) | T-3 (`checks_3_T3`) |
|---|---|---|---|---|
| `gen_decisions_register.py --check` | 0 | 0 | 0 | 0 |
| `gen_retired_subject_moves.py --check` | 0 | 0 | 0 | 0 |
| `gen_cluster_dispositions.py --verify` | 1; found 473/477, lines 448/467 | 1; 474/478, 449/468 | 1; 475/479, 450/469 | 1; as T-2 |
| `apply_soft_discard.py --check` | 2; population 680 | 2; 681 | 2; 682 | 2; 682 |
| `apply_residue_discard.py --check` | 2; 680, live 515 / 477 | 2; 681, 516 / 478 | 2; 682, 517 / 479 | 2; as T-2 |
| the four register checks, `size_cap_check.py` | 0 | 0 | 0 | 0 |

Every other check's exit code and output is identical at all four states (`cmp.py`: 47, 47 and 50 of 50 files identical).
`--verify` gains no failure line: the same 4 misses and 19 line drifts throughout.
