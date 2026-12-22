# The four held figure-moving patches, stacked (act 4 step 7)

**Patches:** K8-6, K1-3, K1-4 and K2-5, applied in act 4's order with `git apply --3way` in a scratch worktree at HEAD
`cdfa9702dff4e673762990accc34915666e59501` (K7-10's commit). Each applied cleanly. K7-5 is held, but it is not
figure-moving and is not in the stack. The worktree was removed afterwards.

**How a8 was run** (`stacked/stack_a8.py`, a copy of the session's wrapper). It imports a8 and the modules it reads
from the worktree's `tools/`, and sets every path constant those modules derive from their own location to
`C:\s\MS`:
- `a8._ROOT`, `a8.WIR_DIR`;
- `compare_rn.REPO_ROOT`, `WIR_BASE_DEFAULT`;
- `characterise_bir_false._ROOT`, `_CORPUS_DIR`, `_WIR_DIR`;
- `run_bach_preset._REPO_ROOT`;
- `dcml_parser._TRANSPOSE_OFFSETS_PATH`, `WIR_EXCLUSIONS_PATH`, `DEFAULT_SCORE_ROOT`.

It asserts that each module comes from the worktree and calls a8 with `--corpus-root C:\s\MS\tools\corpus`. **First,
the wrapper at HEAD unchanged reproduced the start a8:** 16 files, byte-identical after CRLF→LF.

**The stacked a8** (`stacked/a8_stacked/`):
- `robust_stop_diff.py --candidate` without the flag: exit 0, `OVERALL: PASS`; the same on every preset:
  - class-(b) 1,009,320 → 1,007,640 (−1,680);
  - runs `reference=3103 candidate=3100 (+3 / -6)`;
  - key, local 82.5743 % → 82.5594 %; key, home unchanged.
- With `--grader-change`: exit 0, `OVERALL: PASS` (`stacked/diff_grader_change.txt`).
- The `.ours.json` fingerprints are equal to the start's.

**The checks and the intervals.** `tools/wir_placement_check.py --role placement`: before = HEAD (a scratch export),
after = the stacked worktree (`stacked/wir_placement_checks.md` and `.json`).
- Checks 1, 3 and the replica held.
- Checks 2 and 4 are NOT HELD, for the reason given in `K1-3.md`: the tool has no cause class for a newly read label
  (K1-3) or a root changed at an unchanged place (K1-4).

The table is quoted from check 5, baroque; jazz and default are the same. Run 4's method: percentile, 2,000 draws
resampling chorales, seed 20261222.

| figure | before | after | change [95 %] |
|---|---|---|---|
| root agreement % | 86.5909 | 86.6117 | +0.0208 [+0.0000, +0.0439] |
| Roman-numeral agreement % | 72.5282 | 72.5460 | +0.0178 [+0.0029, +0.0382] |
| key agreement, home % | 56.4364 | 56.4364 | +0.0000 [+0.0000, +0.0000] |
| key agreement, local % | 82.5743 | 82.5594 | -0.0149 [-0.0446, +0.0000] |
| hard-stop duration (class (b) root disagree) | 1,009,320 | 1,007,640 | -1,680 [-3,600, +0] |
| class (a) root-disagree duration | 73,920 | 73,920 | +0 [+0, +0] |
| scored duration | 8,078,400 | 8,078,400 | +0 [+0, +0] |
| unscored duration | 40,320 | 40,320 | +0 [+0, +0] |
| variant (b) root-failing runs | 3,103 | 3,100 | -3 [-7, +0] |
| variant (a) root-failing runs | 1,699 | 1,700 | +1 [+0, +3] |
| bucket exact | 4,272,720 | 4,318,800 | +46,080 [+35,040, +57,360] |
| bucket partial | 1,586,400 | 1,541,760 | -44,640 [-56,400, -33,360] |
| bucket key_disagree | 1,045,320 | 1,045,800 | +480 [+0, +1,440] |
| bucket quality_disagree | 90,720 | 90,480 | -240 [-720, +0] |
| bucket root_err | 1,083,240 | 1,081,560 | -1,680 [-3,600, +0] |
| batch_gate_count | 640 | 641 | +1 [+0, +3] |

Every other figure is in the checks file. The changes add up across the parts:
- class (b): K1-3 gives −1,200 and K1-4 gives −480;
- the root and Roman-numeral moves come from K1-3 and K1-4;
- the exact/partial shift comes mostly from K2-5;
- K8-6 changes no figure.
