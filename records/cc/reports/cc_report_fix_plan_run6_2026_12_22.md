# Report: run 6 of the fix plan — 32 patches committed, five held (four figure-moving, one a STOP), N's three questions measured, nothing reverted

> Claude Code (Opus, `claude-opus-5-5`), 2026-12-22, 15:18 to about 17:00. Instruction:
> `records/cc/instructions/cc_instruction_fix_plan_run6_2026_12_22.md` (blob `c1f6087d2f2629eea516cd799185fbb1a4125076`).
> Phase 5 of 5 (the fix plan); group 1 of 5 (measurement); run 6; paste 1 of 1.
>
> **Result.** After the landing, 32 patches were committed one at a time in act 4's order, each proved on the state it
> landed on and pushed with `HEAD` = `origin/master`.
> - **The proof of every committed patch:** the suite green, with its count equal to the last count plus the patch's
>   new tests; a fresh a8 byte-identical to the start a8 (after CRLF→LF); `robust_stop_diff.py` `OVERALL: PASS`, +0/−0
>   on every preset; the `.ours.json` fingerprints and the ignored-folder listing equal to the start's; no tracked
>   file rewritten.
> - **Held for the user:** four patches that move an a8 figure (K8-6, K1-3, K1-4, K2-5) and one that STOPped on an
>   import cycle with a committed patch (K7-5).
> - **Not done:** no golden refreshed; no fitted table, weight, calibration map, split registry, fold assignment or
>   baseline JSON regenerated; nothing re-baselined.
> - **Reviews:** they found no first-kind point against any commit's content, so nothing was reverted. Their
>   first-kind points on verdicts are applied in `worklist_verdicts.csv`.
>
> Every figure below is quoted from the file that produced it (#17f); the files are in `records/cc/reports/run6/`.
> **Byte-identity** means equal after replacing CRLF with LF on both sides.

## 1. First checks and the start lines

| Check | Result |
|---|---|
| 0 | `date -Iseconds` 2026-12-22T15:18:34+01:00, exit 0; `python --version` Python 3.14.3, exit 0; `NUMBER_OF_PROCESSORS` 24 |
| 1 | the banner records the fresh reader's check; the only `PENDING` in the file is check 1's own text (line 148); `## 4. The pieces' briefs` is line 311 |
| 2 | `HEAD` = `origin/master` = `b520f91c647bc3932d03b5eaefd1e509829adb1f`, subject `report: run 5 of the fix plan` — **the start commit** |
| 3 | `size_cap_check.py` exit 0 (`SIZE CAPS: PASS`); `upstream_push_disabled_check.py` exit 0 (`DISABLED: …`) |
| 4 | `git hash-object -w` on the instruction: `c1f6087d2f2629eea516cd799185fbb1a4125076` |
| 5 | all nine blobs of the table equal on disk, each by its own `git hash-object` call |
| 6 | `git ls-files -m`: exactly the table's six modified paths and `tools/audit/claude_md_finer_archive.json`. Untracked under the named roots: the instruction, the two new paths and the two run-1 strays. `register_lint.py` exit 0 (408 row IDs, PASS); `index_status_lint.py --check` exit 0; `open_items_split_check.py` exit 0, last line `OVERALL PASS …`, `register_check.json` `afb8f1cf…` after it; `gen_nongating_apparatus_rows.py --check` exit 0 |
| 7 | 402 data rows, unique ids; K1 35, K2 40, K3 41, K4 57, K6 11, K7 65, K8 11, N 63, K5-run7 76, G3 3 |
| 8 | the suite green — the start lines below |
| 9 | 17,644 `.ours.json` hashed: **equal to run 5's** `ours_hashes_start.json`; 75,791 files listed under `tools/corpus/`, `tools/dcml/` and `tools/reports/`; a8 run twice, the two outputs (16 files each) byte-identical; `robust_stop_diff.py` exit 0, `OVERALL: PASS`, every preset `(+0 / -0)` (`diff_start.txt`) |

**The start lines** (each equal to the instruction's expectation): `tools/tests` `Ran 256 tests`, `OK`;
`test_dcml_parser.py` `Ran 4 tests`, `OK`; `batch_analyze regressions passed`; the writers test 16 `PASS` lines,
`batch_analyze reference writers: PASS`.

**The landing:** `f2a87b67e19bff8a4795b5654c365bb6e9a02bae`. It staged exactly the table's nine paths and the
instruction (10 files, 892 insertions, 29 deletions), was pushed, and the refs agreed. The landing's changed paths
(`changed_paths.py`) are the not-yours archive file and the untracked strays.

## 2. The commits

Each commit's proof (act 4 step 2) is in the session's scratch under `A/<patch>/`. The `tools/test_batch_analyze_*`
scripts import no module of `tools/` and no patch touched what they run, so they were not run again. `test_dcml_parser.py`
gave `Ran 4 tests`, `OK` after every patch.

| # | Commit | Patch | Subject (prefix `fix (run 6, <piece>): `) | Rows closed | `tools/tests` after |
|---|---|---|---|---|---|
| 1 | `b36760296e` | K8-1 | one preset list: the diff and the re-stamp read a8's PRESETS | H-7.14-10 | 256 |
| 2 | `fd565f17d1` | K8-2 | one share-of-scored derivation for the diff's key columns and the re-stamp's columns; a missing abstain figure reads n/a | H-7.14-2, -5 | 261 |
| 3 | `48c3e46192` | K8-3 | the coverage reconcile states its false-negative paths | H-7.14-4 | 265 |
| 4 | `92b3857b87` | K8-4 | the re-stamp refuses unsafe writes and names its operator-declared provenance | H-7.14-13 | 276 |
| 5 | `58d4589031` | K8-5 | a8 stops when a graded When in Rome file cannot be read for its fingerprint; variant (a) a lower bound (M-S1) | H-7.2-10 | 278 |
| 6 | `4a127a93eb` | K1-1 | the shared parser: beat units stated, one row reader, failures made loud, a pivot's first numeral kept, Cad64 as I64 | F-7.11-8, F-7.S-32, H-7.11-26, -27, -28, -29, -37, -46, -48 | 290 |
| 7 | `82924c12e4` | K1-2 | DCML local keys and applied targets written as chains resolved through every link (ms3 2.7.1) | F-7.11-9, the TSV half (the row stays held: K1-4) | 295 |
| 8 | `224413b796` | K2-1 | the comparators' wording, named constants, guards, one overlap search, report options in every mode | F-7.9-4, -12, H-7.9-2, -10, -11, -21, -23, -24, -26, -29, -32, -43, -44, H-7.10-16, -51, -52, H-7.11-50 | 311 |
| 9 | `0a99acab9c` | K2-2 | compare_analyses reads both key strings into a tonic | F-7.9-6, H-7.9-15 | 318 |
| 10 | `4d41004edc` | K2-3 | extract_quality: bracketed notes, the diminished sign's place, 9/11/13, M/maj, +M7 | F-7.10-18 | 325 |
| 11 | `bebe1e3161` | K2-4 | one numeral and bass tally for the two DCML summaries | H-7.9-40 | 325 |
| 12 | `9f15aa24fc` | K3-1 | music21_batch names its output music21's, enforces the version pin, reports failures | F-7.13-1, H-7.13-4, -5, -8, -9 | 333 |
| 13 | `5d4b8b9c29` | K3-2 | characterise_bir_false: music21's label as music21's, a lower bound, manifest and arm names from run_bach_preset, `--expect-arm` | F-7.7-11, -12, H-7.7-33, -38 | 338 |
| 14 | `fc1930a077` | K3-3 | analyze_inversion_errors: the three-way set only, no missing margin as 0.0, skips reported, qualities read right | F-7.2-8, -11, H-7.2-13, -15, -16, -17, -19, -20, -23 to -32, H-7.C1-2 | 345 |
| 15 | `290a872f7f` | K3-4 | retire `tools/compare_gatej.py` (`git grep` finds no reader outside `tools/audit/`) | F-7.6-9 | 345 |
| 16 | `c6fcd61437` | K4-1 | stage5_fit_driver refuses to truncate, overwrite or append to a committed ledger or registry without `--update-reference` | H-7.15-3, -6, -8; the destructive default | 353 |
| 17 | `59ffe0252e` | K4-2 | c1_reliability, calibration_fit, conformal_check: one checked reader, no filled confidence, load failures counted, joint arm demanded, outputs stamped | H-7.11-2, -6, -9, -11, -12, H-7.6-36, -54, -57, H-7.7-3, -5, -6, -7, -11, -15, -16 | 365 |
| 18 | `265ac75ee1` | K4-3 | theta_fit: one checked loader, constants by reference, per-piece counts, limits stated | H-7.11-4, H-7.18-5, H-7.6-35, H-7.18-13, -28, -31, -32, -33 | 369 |
| 19 | `ea523c90f3` | K4-4 | c1_reliability and calibration_fit publish M-S55 (d)'s direction | F-7.6-5 | 373 |
| 20 | `dd9b001761` | K4-5 | theta_fit admits a θ candidate only at or above the current bar at every C | F-7.18-11, H-7.18-20 | 376 |
| 21 | `01814ab7cc` | K4-6 | measure_fanout reports the share over the cap of 3, checked against the C++, and stamps binary and scores | H-7.12-2, -3, -5, -6 | 379 |
| 22 | `dba5c82ecd` | K4-7 | c1_reliability's L1.5 row grades against phrase ends only | H-7.6-53 | 380 |
| 23 | `852ce41ef7` | K6-1 | the one matcher of M-S28 (b) in `key_change_matcher.py`, with compare_l6_oracle routed to it | none fully (F-7.S-50, -51, F-7.6-6 in part, held) | 392 |
| 24 | `684a26ee21` | K7-1 | gen_fold_assignment refuses to overwrite its default output without `--update-reference` (settled item 1) | — | 396 |
| 25 | `847a7641df` | K7-2 | sha256_file_lf calls canonicalize_lf (#6) (settled item 2) | — | 396 |
| 26 | `35f0a5ee35` | K7-3 | open_items_split_check `--split-baseline` refuses to overwrite without `--update-reference` | — (brief item) | 399 |
| 27 | `02289f5314` | K7-4 | run_validation refuses to write `tools/corpus`; church modes diatonic; headline names both figures and the left-out chorales | F-7.14-11, H-7.14-27, -28, -31, -32, -33 | 404 |
| 28 | `6762145795` | K7-6 | the mode probe: arm demanded, verdict() claim corrected, conflict table and Rule B from compare_rn, payload stamped | F-7.12-9, H-7.12-20, -21, -22, -25, -34 | 408 |
| 29 | `5448e1c550` | K7-7 | the EG-2 and OI-125 probes check arms, name dropped stems, validate corpora | H-7.7-23, -24, -26, -28, -31, -32 | 413 |
| 30 | `c511e5804e` | K7-8 | the joint probe's keyConf count and executable stamp; classify and check_parity onto one definition | H-7.12-14, -18, H-7.8-12, -13, -14, -17, -19 | 415 |
| 31 | `185444bf4f` | K7-9 | oracle_root_metric: the no-charged-record report, exit 2 on two folders of one preset, its test reads its rules | H-7.13-23, -24, H-7.17-18, -19 | 417 |
| 32 | `cdfa9702df` | K7-10 | test fixes: the constants docstring, a fixture's beat, the snapshot manifest against kCorpus | H-7.16-1, -15, H-7.17-20 | 418 |

**What each proves beyond the common proof:**
- **K8.** Every K8 patch also ran the start commit's `robust_stop_diff.py` with `--reference C:\s\MS\tools\robust_stop`
  on the patch's a8; its output equalled `diff_start.txt`. K8-1, -2 and -4 also ran the re-stamp's `--dry-run`, which
  equalled K8's landing run (regenerated by the session at HEAD first: identical).
- **Behavior tests.** Each new behavior test failed before its fix and passed after: the pieces' `*_before`/`*_after`
  outputs, and for every K1 patch the session's own before-run (exit 1). V1 and V2 re-ran every new test module on
  the parent's code: all fail before and pass after.
- **K1-1.** The parse comparison over every annotation file on disk: the 304,239 TSV regions and 41,143 markers and
  all 19,652 chorale regions are unchanged. 325 non-chorale When in Rome files now raise and 467 change region count;
  `git grep` finds no grader that reads them (every caller goes through `load_wir_regions` and the chorale index).
- **K7-2.** The offsets file and the leave-out list hash to `f2284e92…` and `dac4f092…` with the old and the new
  function, the after-side values of `records/cc/reports/run5/checks_C/wir_placement_checks.json`.
- **K7-3.** `open_items_split_check.py` still passes, and `register_check.json` is still `afb8f1cf…`.
- **Existing tests.** K7-9 and K7-10 change existing test files without changing a pinned expected value, as V2
  confirmed. K7-10's fixture input `beat=1.5 → 2.0` leaves its assertions at 1920 and 1440.

**Other graders' figures, before and after** (act 4 step 3; files in `figures/`; no committed record regenerated):

| Patch | Tool | Before → after (quoted from the figures file) |
|---|---|---|
| K1-2 | DLC baseline (ALL) | root_agree_pct 66.5479 → 66.7952; rn_agree_pct 34.1769 → 34.2812; key_disagree 21452 → 21518; quality_disagree 7087 → 7147; root_err 29492 → 29274; grid root 58.0704 → 58.2776; grid RN 29.2602 → 29.3578 |
| K1-2 | `compare_rn --cross-corpus` (weighted) | root_agree 64.9 % (40329/62129) → 65.2 % (40522/62129); rn_agree 36.6 % → 36.7 %; per corpus in the file |
| K2-2 | compare_analyses music21 split (each preset) | chord_agree_rn_differs 0 → 745; chord_agree_key_differs 5784 → 5039; the other categories unchanged |
| K2-3 | `compare_rn --wir-bach` quality table (each preset) | Maj→Dom7 18 → 16; Maj→Maj7 4 → 6 |
| K3-3 | analyze_inversion_errors printed sections | three-way counts unchanged (845 = 205/640; 111 = 48/63); joint baroque: the margin sections now say the margin is absent (were "100 % < 0.25", "Blocker C 205/205"); legacy baroque_4bi: clean alternative 48 → 47, only non-clean 0 → 1, Blocker C 0 → 1, should-have-fired 34 → 33 |
| K4-4 | c1_reliability, calibration_fit | `signed_gap` → `direction`, same size, opposite sign, labels unchanged (14 table lines); `signed_gap_pre` → `direction_pre`, negated exactly (8 values in 4 maps) |
| K4-7 | c1_reliability L1.5 table | overall correct 0.1420 → 0.0994; ECE 0.1394 → 0.1026; direction −0.1209 → −0.0783 |
| K6-1 | compare_l6_oracle | fullspine boundary hits 3155 → 3166, P 0.34823 → 0.34945, R 0.22373 → 0.22451; `--l6` boundary hits 2727 → 2738; key area hits 4 → 2, right place wrong key 0 → 2; cadence, tonic/mode and c1 unchanged |

## 3. The held patches

| Patch | Cause | Class | The rule of block (A) that applies |
|---|---|---|---|
| K8-6 | a8's bytes move: line 1 (the title) of the three variant-(a) cells files; no figure moves | (ii) | the hard stop: passes, +0/−0 |
| K1-3 | the RomanText Neapolitan read as bII: six new labels, two pivots' second reading now the label; a8's root, RN, local key and class (b) move | (i), on the strict reading (K1 read it as (ii)) | "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS" |
| K1-4 | RomanText applied chains rooted through the whole chain: three labels' roots; a8's root, RN and class (b) move | (ii) | the hard stop: passes (−480) |
| K2-5 | notation equivalence and exact-only rn_agree in compare_rn: a8's `bucket_dur` exact/partial move | (ii) | the hard stop: passes, +0/−0 |
| K7-5 | a STOP (rule 5): with the committed K3-2 it forms an import cycle; the suite fails, a8 cannot start | not figure-moving | — |

Each held patch's file (`held/<patch>.md`) gives its evidence: the patch, its a8 output, its checks and its diffs.

- **K8-6.** The plain diff: exit 0, `OVERALL: PASS`, runs (+0 / −0). No figure moves, so no interval was drawn.
- **K1-3.** Check 1 (every `.ours.json` hash equal) and check 3 held.
  - Checks 2 and 4 print NOT HELD: the tool has no cause class for a label that is newly read. All eight moves have
    that one cause and are listed in the file.
  - Scored and unscored durations: 8,078,400 and 40,320 on both sides.
  - `--grader-change` and the plain diff both give `OVERALL: PASS`. Runs (+2 / −4), all class (b), named.
  - Figures with paired intervals (baroque; jazz and default the same):
    - root 86.5909 → 86.6058, +0.0149 [+0.0000, +0.0351];
    - RN 72.5282 → 72.5431, +0.0149 [+0.0000, +0.0351];
    - local key 82.5743 → 82.5594, −0.0149 [−0.0446, +0.0000];
    - class (b) 1,009,320 → 1,008,120, −1,200 [−2,880, +0];
    - batch gate count 640 → 641.
- **K1-4.** The same-placement check: no label moved; three roots changed at unchanged places, by the patch's own
  cause.
  - Runs (+1 / −2).
  - Root 86.5909 → 86.5969, +0.0059 [+0.0000, +0.0183]; RN +0.0030 [+0.0000, +0.0093]; class (b) −480 [−1,440, +0].
- **K2-5.** The same-placement check held every judged check: no label moved and no run moved.
  - Bucket exact 4,272,720 → 4,319,760, +47,040 [+36,000, +58,080]; partial −47,040 [−58,320, −36,240].
  - a8's root, RN and key columns unchanged.
  - compare_rn `--wir-bach` rn_agree 74.5 % → 61.2 % (regions) and 72.5 % → 53.5 % (duration).
  - V2: K2-5 joins two separable changes. One is the notation equivalence, which moves a8's split. The other is
    the exact-only rule, which moves compare_rn alone.
- **K7-5.** `characterise_bir_false.py:46` imports from `run_bach_preset`, and K7-5's `run_bach_preset.py:41` reads
  `cbf.MANIFEST_NAME`. That gives `AttributeError` at import, so a8 exits 1 and `tools/tests` gives 41
  failures and errors.
  - V2 adds: it also ties the writer's schema to `MANIFEST_SCHEMA_WITH_ARM`, against K3-2's comment.

**The four figure-moving patches stacked** (act 4 step 7; `held/stacked.md`). In a scratch worktree at
`cdfa9702df`, the wrapper reproduced the start a8 unchanged first. With K8-6, K1-3, K1-4 and K2-5 applied:
- the plain diff gives `OVERALL: PASS`, runs (+3 / −6), class (b) 1,009,320 → 1,007,640;
- root +0.0208 [+0.0000, +0.0439];
- **RN +0.0178 [+0.0029, +0.0382], the only moved agreement figure whose interval excludes zero** (V2);
- local key −0.0149 [−0.0446, +0.0000];
- bucket exact +46,080 [+35,040, +57,360].

The stacked changes equal the sums of the parts.

## 4. N's three measurements

N changed nothing in the repository. Its copy of the grader (`git show` of the landing, every path constant pointed at
the main tree) reproduced the start a8 byte for byte before any alternative. Every interval follows run 4's method,
and the three presets give the same number on every figure. The tables below are those of N's `summary.md`,
unchanged; the full measurements, commands and seeds are in `run6/N/D1.md`, `D2.md` and `D3.md`, and the prediction
written first is `run6/N/prediction.md`.

### D1 — the global key of a When in Rome file (M-S5)

| alternative | home-key figure | local-key figure | other effects |
|---|---|---|---|
| (a) as the specification says (M-S5, settled, ruled "A" 2026-12-09): home key "not covered" on When in Rome files | no value — 0 of 316 chorales covered | 82.57 % [81.26, 83.84], unchanged | the variant-(a) key figure (240,360 ticks), stage5's key share, the key-disagreement classifier's failing set, compare_rn's S1/S2 split (619 / 1,099 region pairs) and the L3 calibration's correctness label lose their ground truth on the chorales; switching that label to the local key changes it on 37 % of the time (2,998,080 ticks) |
| (b) keep the first key token, labeled "first key of the file", not ground truth | 56.44 % [53.72, 58.96] (same number, new name) | unchanged | the one chorale where the parser's guess is not even the first key token (bwv365: first token C, guess a) would need its label settled |
| (c) as today | 56.44 % [53.72, 58.96] | unchanged | nothing |
| (d) a home key from another annotation | no value — 0 of 316 covered: the DCML Bach chorale corpus held has no harmony labels and no annotated key | unchanged | as (a) |

### D2 — the counting conventions (M-S11, M-S16, M-S17 against OI-33 and OI-155)

| convention | root | RN | key home / local | hard-stop class (b) | what it publishes |
|---|---|---|---|---|---|
| today | 86.59 % [85.98, 87.22] | 72.53 % [71.45, 73.56] | 56.44 % / 82.57 % | 1,009,320 [942,240, 1,078,080] | 40,320 left out, one total |
| C2 rests and other unanalyzed annotated time charged on root | 86.16 % (−0.43 [−0.57, −0.30]) | 72.17 % (−0.36 [−0.48, −0.25]) | unchanged | 1,049,640 (+40,320 [+27,840, +53,760]) | 40,320 as declined time on the key axis |
| C3 our unreadable key charged as a disagreement | unchanged | unchanged | unchanged (none today) | unchanged | — |
| C4 an unreadable annotation key left out of the key denominator | unchanged | unchanged | unchanged (none today) | unchanged | — |
| C5 all left-out time published by cause | unchanged | unchanged | unchanged | unchanged | the causes (above), plus 10 left-out chorales 332,160 ticks and 26 chorales with no annotation 751,680 ticks |
| all five | as C2 | as C2 | unchanged | as C2 | as C2 and C5 |
| C1 (side tools) duration instead of region counts | region-pair tools read 1.95 to 2.73 points higher than duration, one-per-label tools 0.6 to 2.2 points lower (each difference outside its interval) | | | | |

### D3 — the hard stop's form (M-S18, M-S21)

| setting | smallest class-(b) change seen in ≥ 80 % of 500 draws (n = 10 / 40 / 160 chorales touched) |
|---|---|
| as the brief asks: d added to n chorales, nothing else moving (by chorale, and by work: same) | 5 / 4 / 4 ticks — the test counts how many chorales moved, not by how much |
| added for realism: the same, on top of a both-ways background as large as the OI-178 adoption's | about 288,000 / 192,000 / 192,000 ticks (thresholds lie above 192,000 / 144,000 / 144,000), i.e. 14 to 29 % of today's 1,009,320 |

| change | class-(b) change [paired 95 %] | (c) today | (b) today + interval | (a) specification |
|---|---|---|---|---|
| run 4's W (placement repair) | −766,680 [−937,560, −622,440] | pass | pass | counts (declared fall, seen) |
| run 4's T (bwv226.2 transposition) | −40,320 [−161,280, +0] | pass | pass | **no finding** — one chorale can never exclude zero |
| OI-178 adoption (baroque; jazz, default alike) | −898,640 [−1,056,760, −753,400] | pass | pass | counts (declared fall, seen) |

**N's notes the user should see** (from its return and `summary.md`):
- The RomanText parser silently folds the labels it cannot read into the label before them: 8 Neapolitans, one German
  sixth and one French sixth; 11 skipped tokens in 9 files. The held K1-3 handles the Neapolitans.
- The published key share divides by all scored time, which is C3's arithmetic. OI-33's text leaves a declined key out
  of the denominator, and so does stage5's formula. All three give the same number today because both fail counts are
  zero.
- D3's second setting, a both-ways background as large as the OI-178 adoption's, is N's addition beyond the brief, and
  it is labeled as such.
- The per-chorale class (b) split cannot be recovered exactly from run 4's P or from either OI-178 snapshot: their run
  lists are 960 ticks off the summary.
- N could not measure these, for want of inputs: the C1 values for measure_joint_probe, theta_fit and run_bach_preset;
  the home-key values of the closed-work probes; and paired intervals for the OI-178 adoption's figures other than
  class (a) and (b).

## 5. The worklist's verdicts

`run6/worklist_verdicts.csv`: all 402 rows, with `verdict` and `commit` added. The commit column holds the committed
patch's hash, or the held patch's name with "(held)". A row needing a held patch reads `held`, with its committed part
marked "(in part)". Counts (from the merge):

| piece | fixed | already-fixed | held | waits | other |
|---|---|---|---|---|---|
| K1 | 9 | 7 | 19 | 0 | |
| K2 | 21 | 3 | 16 | 0 | |
| K3 | 29 | 1 | 11 | 0 | |
| K4 | 34 | 0 | 9 | 14 | |
| K6 | 0 | 0 | 5 | 6 | |
| K7 | 32 | 0 | 30 | 3 | |
| K8 | 6 | 0 | 5 | 0 | |
| N | | | | | 63 `N` |
| K5-run7 | | | | | 76 `run 7` |
| G3 | | | | | 3 `group 3` |
| **all** | **131** | **11** | **95** | **23** | **142** |

**Where `worklist_verdicts.csv` departs from a piece's own `lines.csv`** (the pieces' files are kept as returned, as
`<piece>_lines.csv`):
- **Rows a piece marked `fixed` whose fix is in a held patch now read `held`:**
  - H-7.11-43 (K1-3);
  - F-7.11-9 (its TSV half is committed in `82924c12e4`; its RomanText half is the held K1-4);
  - F-7.10-8 and H-7.10-36 (K2-5);
  - H-7.14-15, -18, -21, -23, -24 and H-7.17-12, -13 (K7-5).
  
  These corrections are V1's and V2's first-kind points.
- **H-7.16-6** read `waits` on F-7.11-8, which K1-1 fixed in this run (V2). It now reads `held`: its fixture, which
  writes quarter notes where the parser now reads whole-note fractions, is for a later run.
- **Two returns disagree with their own files:** K1's return said 15 fixed, 7 already fixed and 13 held, while its
  `lines.csv` has 11, 7 and 17. K2's said 22 fixed and 15 held, while its file has 23 and 14. The files govern.

**The rows left `waits`** (23), with what each waits on:
- **Group 3** (a re-made split registry by work, development and test pieces, a capacity budget): F-7.6-8, F-7.7-1,
  F-7.7-2, F-7.7-3, F-7.11-11, F-7.14-12, F-7.15-1, F-7.15-2, F-7.S-21, F-7.S-56, H-7.15-18 (K4).
- **B-alt alternatives and group 3's development pieces:** F-7.S-22 (K4).
- **L3's builds** (principal value masses, phrase reading, principal cadences, a DCML vocabulary at L3): F-7.6-1,
  F-7.6-7 (K4); F-7.4-4, F-7.S-52, F-7.S-54, F-7.S-66 (K6).
- **L2's principal value mass** (F-7.S-60): F-7.S-61, F-7.S-64 (K6).
- **H-7.14-19, the unestablished offscreen and byte-identity claim of the shared launcher:** H-7.14-25, H-7.14-26,
  H-7.8-18 (K7).

## 6. The reviews, and what was reverted

**Nothing was reverted.** Neither reviewer found a first-kind point against a commit's content: no a8 figure, analysis
output, committed record, golden or pinned test value moved, and no file outside a piece's heading changed apart from
new tests. Both re-ran the new behavior tests on the parent's code: every one fails before its fix.

- **V1** (K8, K1, K2, K3; `run6/V1_review.md`). Its four first-kind points are wrong verdicts: H-7.11-43, F-7.11-9,
  F-7.10-8 and H-7.10-36. All are applied in `worklist_verdicts.csv` (§5). Its other points:
  - **K3-2's import direction is right under #6:** the reader takes the names from the writer. There is no cycle at
    HEAD.
  - **Stale comments:** `run_bach_preset.py:39` (K7's file) still says "Kept in sync with
    characterise_bir_false.MANIFEST_NAME". Four other tools carry copies of the manifest name.
  - **Holds that point at each other:** H-7.2-1 ↔ H-7.10-41 and H-7.2-2 ↔ H-7.7-36. Each needs one patch across two
    pieces' files.
  - **Fixed only in part:** H-7.11-37 and H-7.9-21. Behind H-7.9-21 there is a live defect: a DCML table row with no
    quarterbeats is placed at a quarter of its true offset.
  - **New findings:**
    - a8's score-file read still falls back to empty bytes;
    - K1-1 drops a marker whose measure number is unreadable (fires on 0 rows);
    - K2-1 makes `inject_m21_rn.py` need music21;
    - K2-3 rests on a reading of `M`/`maj` that K2 calls open;
    - K3-3 makes the duplicate `_infer_quality` in `analyze_bir_true_iter19.py` read differently.
  - **Departures it found:** K2-4 has no prediction. K1-2's declared side figures for the L6 key track and the
    `run_*_validation` figures were not measured.
- **V2** (K4, K6, K7 and every held patch; `run6/V2_review.md`). Its two first-kind points are verdicts: K7's
  `lines.csv` for K7-5's seven rows, and H-7.16-6. Both are applied in §5. Every held patch's class, figures,
  intervals and cause check out. Its other points:
  - K4-6's figure-neutral claim holds: the printed "truncation" share is now the >3 share, which the committed fanout
    report already names as the one the cap discards.
  - K4-7's "unmeasurable" note was true only of K4's worktree.
  - K7-5's second problem, the schema tie, is now added to `held/K7-5.md`.
  - K2-5 should be split in two (§3).
  - The stacked RN interval excludes zero (§3).
  - **Disputed holds:** K4's hold of H-7.15-5 ("needs C++") does not stand beside its own source-reading tests. K4
    and K7 ruled opposite ways on the lazy `gen_note_events` import.
  - **Smaller items:**
    - K4-2's H-7.7-16 is half fixed: an unknown arm only warns;
    - after K7-2 a scratch copy of `wir_placement_check.py` needs `tools/` on the path;
    - K7-3 duplicates the overwrite guard with no #23 bound;
    - K6's note for F-7.S-50 is stale (at HEAD the key area goes 4 → 2, not 4 → 3);
    - `held/K8-6.md` said 1,769 lines where each file has 1,768 (corrected).

## 7. Departures from the instruction, slips, and the self-check

- **The "after" state of the held patches' checks.** Act 4 step 5 (i) asks for the after side "in the piece's
  worktree at the patch". K1's worktree was at K1-4, on the landing, without the commits made since. The session used
  scratch exports instead: `git archive` of HEAD's `tools/`, with the patch applied by `git apply`. Their `dcml_parser.py`
  and `compare_rn.py` were checked identical to the main tree's under proof. The session also ran the same-placement
  check for K1-4 and K2-5 (class (ii)), to get the paired intervals and a check that no label moved.
- **K1-3 classed (i)** on the stricter reading, against K1's (ii). Both readings are recorded in `held/K1-3.md`.
- **A scratch helper overwrote a scratch result.** The session's `scripts/copy.py` shadowed Python's standard `copy`
  module. When `difflib` was imported by a table script in the same folder, it ran the helper with that script's
  arguments and copied K1-2's "before" folder over its first "after" folder. Only scratch files were touched. The
  after side was taken again into a fresh folder and matched K1's own run apart from the path field, and the helper
  was renamed. `figures/K1-2.md` says so.
- **K3-4's `git rm`** found the deletion already staged by `git apply --3way` and exited 128. The commit carries
  exactly the deletion.
- **Side figures the pieces did not foresee.** K4-7's L1.5 table, which K4 called unmeasurable, was measured: the
  dev-bed dumps exist in the main tree. K4-4's c1 runs exited 0, with 14 table lines rather than K4's expected exit 1
  and 12 lines. K6-1's figures were taken at HEAD, after K1-2, K4-4 and K4-7 had changed its inputs: the key area
  goes 4 → 2 hits where K6 measured 4 → 3 at the landing, and `figures/K6-1_landing_vs_head_before.md` explains every
  difference.
- **The reviewers' briefs** carried the commit list and the evidence paths as well as rule 6's items: act 5 names what
  they check, and they could not find it otherwise.
- **The proof's suite runs** did not point `TMP`/`TEMP` into the scratchpad; the patches' own test commands did.
- **Shell reads the repository's hook refused** (D-253): `ls`, `cat`, `grep`, `git diff` without a hash, and inline
  `python -c` naming a repository path. Each was redone with the file tools or a scratchpad script; nothing was read
  wrongly. Three inline `python -c` reads of scratchpad files were used for counting; they only read.
- **Pieces' own declared breaks:** K4 ran three processes at once for a few minutes and used `git stash` in its
  worktree. All its entries were popped or dropped, and the stash list is back to its one original entry.

**The self-check** (`docs/rules/self_check.md`). The diff of every committed patch was read before it was applied,
and the two reviewers read every commit again. Against the principles:
- **#13:** the K3-2/K7-5 cycle surfaced as a STOP for its patch.
- **#6:** two pieces chose opposite homes for one set of constants. That is surfaced for the user in §8; the committed
  state has one home (`run_bach_preset`) and the stale comment that V1 names.
- **#17f:** no figure in this report is typed from memory. Each is quoted from a generated file in `run6/`.
- **This report itself:** it writes no open-items row; the lines it would change are proposed in §8.

## 8. For the user

**Held for you: four figure-moving patches.** Each is sound on its own proof. Each changes a figure of the gate's
committed reference, so it was not committed.
1. **K8-6:** the variant-(a) cells files' title says "a lower bound on disagreement with the human annotation"
   instead of "(genuine)". It changes the bytes of three a8 files and no figure.
2. **K1-3:** the parser reads the RomanText Neapolitan (`N`, `N6`), which it dropped before. Six labels appear where
   none was graded, and two pivots now take the Neapolitan as their label. On the strict reading this moves where
   labels land, so the protocol's five checks apply. The checking tool lacks a cause class for "a label now read", so
   checks 2 and 4 cannot pass as it stands.
3. **K1-4:** the parser roots RomanText applied chains such as `V/V/III` through the whole chain. Three labels' roots
   change; no label moves; the hard stop passes.
4. **K2-5:** the label comparison treats notation the standards make equivalent as equal, and compare_rn's own
   Roman-numeral agreement counts only the whole label. a8's exact/partial split moves by about 47,000 ticks of
   8,078,400; its root, Roman-numeral and key columns do not. compare_rn's figure falls from 72.5 % to 53.5 % by
   duration. It could be split into its two parts.

Together the four lower the hard-stop duration by 1,680 ticks. Only the Roman-numeral agreement change,
+0.0178 [+0.0029, +0.0382], has an interval that excludes zero.

**Held for you: one STOP.** K7-5 and the committed K3-2 each made the other's module the one home of the corpus
manifest's names, so the two import each other. As committed, the home is `run_bach_preset` (K3-2). The rest of K7-5
can be re-made once that is settled.

**N's three questions, measured, not decided:**
1. **The global key of a When in Rome file.** RomanText writes no home key. The gate's whole "home key" column,
   56.44 %, is graded against the parser's guess, the first key token. That guess differs from the annotator's local
   key on 41 % of the scored time. No other annotation held supplies a home key for these chorales. The local key
   column, 82.57 %, is the same under every alternative.
2. **The counting conventions.** Inside the graded chorales the only time left out today is 40,320 ticks of rests in
   42 chorales. Charging it as root disagreement (C2) lowers root agreement by 0.43 points and raises the hard-stop
   duration by 40,320. The other conventions change no number today. Side tools that count regions read up to about
   2.7 points away from their duration values.
3. **The hard stop's form.** Today's rule, with or without the interval beside it, passes run 4's two changes and the
   OI-178 adoption. The specification's rule counts the two large ones and records no finding for a change confined
   to one chorale (T), because such a change can never exclude zero.

**Committed side records whose figures are now stale** (listed, not regenerated):
- `tools/corpus_registry.json`, `records/cc/reports/cc_corpus_wave1_report.md` and §2 of
  `records/cc/reports/cc_metric_rebaseline_report.md` (K1-2);
- the `quality` tokens of `tools/joint_estimator/count_inventory.json` (K2-3);
- the four `tools/calibration_maps/*.json` (`signed_gap_pre`, K4-4) and `records/cc/reports/cc_c1_reliability_report.md`
  (the signed gap's sign and name, K4-4; the L1.5 table, K4-7);
- `records/cc/reports/cc_engage_fanout_measure_report.md` (it reads the >2 share as the cap's; K4-6's printout now
  names >3);
- **documents** (not records): `BUILD_AND_TEST.md` quotes the old "Three-way music21_dcml_agree genuine errors" line
  (K3-3). The legacy commands it lists at its Corpus Regression Check are now refused on a joint-arm corpus unless
  `--expect-arm` is given (K3-2).

**K4's code fixes that widen the declared #23 gap of 06:29 Q4 (b)** (K4's list; nothing regenerated). The committed
fit-time records now differ from what the code would write:
- the calibration maps would carry `direction_pre` with the opposite sign, plus piece counts, provenance and a scale
  note;
- the fit ledgers' rows would carry `_provenance`;
- the audit's default rule list drops GateA, GateF, GateGB and GateGC, which the loader already rejects;
- theta_fit's single loader now also skips pieces with no analysis regions or a failed alignment (no figure changed on
  the current data).

**Open-items lines this run would change** (proposed, not written):
- **OI-391:** its rule now also guards `gen_fold_assignment.py` (K7-1, `684a26ee21`), `stage5_fit_driver.py` (K4-1),
  `run_validation.py --output tools` (K7-4) and `open_items_split_check.py --split-baseline` (K7-3). Run 5's §8 item 2
  (the fold assignment's protection) is done.
- **Run 5's proposed #6 row** (`sha256_file_lf`): done in K7-2 (`847a7641df`), with the hashes unchanged.
- **OI-406** (the flat corpus folder): `compare_gatej.py` is retired (K3-4, `290a872f7f`).
- **Proposed new rows:**
  - the home of the manifest names (K3-2 against K7-5), and K7-5's rework;
  - the placement checker's missing cause classes for a newly read label and a root changed at an unchanged place,
    needed before K1-3 or K1-4 could pass the protocol;
  - the parser's silent folding of unreadable labels (German and French sixths remain; N);
  - `:||:` not read as a repeat in bwv328, and five chorales with two numerals on one beat (K1);
  - a8's score-file read falling back to empty bytes (K8, V1);
  - analyze_inversion_errors' Blocker A, structurally near zero (K3);
  - a DCML table row with no quarterbeats placed at a quarter of its offset (V1, behind H-7.9-21);
  - H-7.16-6's fixture, unblocked by K1-1 (V2);
  - #6 copies left in files outside this run's:
    - `joint_estimator/normalize.py` `_peel_applied` and `compare_rn._DEGREE_RE` (K1);
    - `compare_progressions_oracle._match_points` and `l15_split.py`'s within-tolerance test (K6);
    - four other copies of the manifest name (V1);
  - the guard duplicated in `open_items_split_check.py` without a #23 bound (V2);
  - the stale comments in `run_bach_preset.py:39` and `characterise_bir_false.py`.
