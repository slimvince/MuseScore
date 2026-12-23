# Report: run 7 of the fix plan — the first re-baseline landed on the ratified figures, 50 patches committed, two held, nothing reverted

> Claude Code (Opus, `claude-opus-5-5`), 2026-12-22 17:55 to 2026-12-23 about 08:40. Instruction:
> `records/cc/instructions/cc_instruction_fix_plan_run7_2026_12_22.md` (blob `cc732f8521a5fed958328598f8576b9b1e8fb5db`).
> Phase 5 of 5 (the fix plan); group 1 of 5 (measurement) and group 2 of 5 (performance); run 7; paste 1 of 1.
>
> **Result.**
> - **The first re-baseline (17:28 Q1 (a)) landed:** the snapshot, K8-6, K1-3, K1-4, S-2 and the re-stamp, six commits
>   pushed together, every figure equal to run 6's stacked table (§3).
> - **50 patches committed** in all (52 commits with act 5's snapshot and re-stamp), each proved on the state it landed
>   on and pushed with `HEAD` = `origin/master`: C, S-1, act 5's four, R ×2, X1 ×7, X2 ×10, X3 ×4, L ×4, B1 ×5, B2-1,
>   B3 ×3, B4, B5 ×3, P2, P4 ×2, P5.
> - **Held:** B2-2 (its test fails after the patch: the committed B1-4 overturned its premise) and P3 (held for the user
>   by the instruction, with its proof and timing). X2's `X2-held-1.patch` was made for a later run and not applied.
> - **Surprise for the user:** P4 and P5 change no output, as required, but their predicted decode speed-ups did not
>   appear (§5).
> - **Reviews:** no first-kind point against any commit's content; reviewer V2's six wrong verdicts are applied in
>   `worklist_verdicts.csv`; nothing reverted (§7).
>
> Every figure below is quoted from the file that produced it (#17f); the files are in `records/cc/reports/run7/`, the
> rest in the session's scratch. **Byte-identity** means equal after replacing CRLF with LF on both sides.

## 1. First checks, start lines and act 2's baseline

| Check | Result |
|---|---|
| 0 | `date -Iseconds` 2026-12-22T17:55:49+01:00, exit 0; `python --version` Python 3.14.3, exit 0; `NUMBER_OF_PROCESSORS` 24, so **K = 8**; the run's date 2026-12-22 |
| 1 | the banner records the fresh reader's check; the only `PENDING` is check 1's own text (line 136); `## 4. The pieces' briefs` is line 387 |
| 2 | `HEAD` = `origin/master` = `ff475d1b451dce70c756e676cb895195cd0474b6`, subject `report: run 6 of the fix plan` — **the start commit** |
| 3 | `size_cap_check.py` exit 0 (`SIZE CAPS: PASS`); `upstream_push_disabled_check.py` exit 0 |
| 4 | `git hash-object -w` on the instruction: `cc732f8521a5fed958328598f8576b9b1e8fb5db` |
| 5 | all 23 blobs of the table equal on disk, each by its own `git hash-object` |
| 6 | `git ls-files -m`: the table's seven modified paths and `tools/audit/claude_md_finer_archive.json`; untracked under the named roots: the instruction, the 16 new paths and the two run-1 strays. `register_lint.py` exit 0 (422 row IDs, PASS); `index_status_lint.py --check` exit 0; `open_items_split_check.py` exit 0, last line `OVERALL PASS …`, `register_check.json` still `65db95cc…`; `gen_nongating_apparatus_rows.py --check` exit 0 |
| 7 | 118 data rows, unique ids; B1 24, B2 20, B3 26, B4 6, B5 7, X1 11, X2 14, X3 4, L 5, K8-6 1 |
| 8 | the start build was current (`ninja: no work to do`); the suite green — the start lines below |
| 9 | 17,644 `.ours.json` hashed, **equal to run 5's** `ours_hashes_start.json`; 75,791 files listed under `tools/corpus/`, `tools/dcml/`, `tools/reports/`; a8 exit 0; `robust_stop_diff.py` exit 0, `OVERALL: PASS`, every preset `(+0 / -0)` (`diff_start.txt`) |

**The start lines:** `composing_tests` 1187 passed (2 disabled); `notation_tests` 74 run, 70 passed, 4 skipped by
design; `pipeline_snapshot_tests` (8 shards) 14 run, 13 passed, 1 skipped; `batch_analyze regressions passed`; the
writers test 16 `PASS` lines, `batch_analyze reference writers: PASS`; `tools/tests` `Ran 418 tests`, `OK`;
`test_dcml_parser.py` `Ran 4 tests`, `OK`.

**The landing:** `002bda6af78dccbe13925a6bc26494ca8c3daff2` (24 files, 1,476 insertions, 18 deletions), pushed, refs
equal. The landing's changed paths are the not-yours archive file and the untracked strays.

**Act 2** (`act2_baseline_summary.md`, `act2_cmp_committed.txt`): the start binary copied to `<scratchpad>/bin/`
(`--help` exit 0). Wall times: Baroque 163 s, Jazz 184 s, Default 187 s, the Baroque repeat 194 s, the legacy Baroque
pass 57 s. **Against the committed corpus,** on every preset all 704 `.ours.json` and `.music21.json` are byte-identical;
`corpus_manifest.json` differs only in provenance (the binary's identity, git hash, timestamp, the committed manifest's
back-stamped arm fields). **The repeat equals the first pass** (705/705): the analysis is deterministic. The 20
chorales (seed 20261222) and the seven dump passes are listed in the summary.

## 2. The commits

Each Python commit's proof (act 4 step 2) is in the session's `A/<patch>/`: the two Python runs of the suite with the
count equal to the last plus the patch's new tests; a8 byte-identical to the a8 of the state it landed on (the start
a8 before act 5, `RB/a8_after` after); `robust_stop_diff.py` `OVERALL: PASS`, +0/−0; fingerprints and listing equal
the start's; `changed_paths.py` unchanged by the proof. Each tool whose code changed was run by its recorded command
before and after (§2's last column; files in `figures/`). Each C++ commit's proof (act 7) is in `C/<patch>/`: the
build; the whole suite with every B script then existing; the Baroque pass with the new binary byte-identical to act
2's (705 files), and for each piece's last patch Jazz and Default too, and for B1, B2 and B5 the legacy pass and all
seven dump passes; a8 identical; each new behavior test run on the code before (`pretest_before.txt`).

| # | Commit | Patch | Subject (prefix `fix (run 7, <piece>): `, `perf` for P) | Rows or items | Side figures |
|---|---|---|---|---|---|
| 1 | `fa180ebc32` | C-1 | the placement checker classes "label newly read" and "root changed at an unchanged place" | OI-410 | checker on run 6's stacked state: checks 2 and 4 NOT HELD → held |
| 2 | `4c8a808d6f` | S-1 | compare_rn's own rn_agree counts only the whole label (exact), labeled | Part B 1 (first half), F-7.10-8, H-7.10-36 | compare_rn rn_agree 74.5 → 60.4 % (regions), 72.5 → 52.9 % (duration) |
| 3–8 | act 5 | see §3 | | | |
| 9 | `f2ea68bed3` | R-1 | K7-5 re-made, run_bach_preset the one home of the manifest's names; stale comments corrected | OI-409 (in part, §7), OI-419 | report gains four keys |
| 10 | `6dd0055d59` | R-2 | BUILD_AND_TEST.md quotes the three-way line as printed; `--expect-arm` stated | Part B 4 | — |
| 11 | `a6bc0e2f12` | X1-1 | characterise_bir_false's music21-filtered total named a lower bound | F-7.7-10, F-7.17-2 | the total's wording; count 641 unchanged |
| 12 | `5061d08e9c` | X1-2 | compare_rn's S1/S2 named by what they compute | (F-7.10-13 in part) | two labels |
| 13 | `9474faf934` | X1-3 | `--cross-corpus --granularity-robust` prints each corpus's block | F-7.S-79 | 99 lines added; aggregate unchanged |
| 14 | `a18ff29eb0` | X1-4 | M-S27 (b), (d) values get one home in compare_rn | (homes only) | none |
| 15 | `74255b1ef6` | X1-5 | the union-of-boundaries grid built in one function | (home) | none |
| 16 | `d7e4018b1f` | X1-6 | the per-region BIR=false gate is one function | (home) | none |
| 17 | `15e02dfaa1` | X1-7 | the tick resolver's branch order stated once | (home) | none |
| 18 | `7253ad7f3a` | X2-1 | oracle_root_metric names the charged count a lower bound | F-7.13-2 | four labels |
| 19 | `9a04c97db1` | X2-2 | run_validation names music21's analysis and the three-way classes | F-7.14-6, F-7.14-8 | text only (full-run wording unmeasured, §8) |
| 20 | `b9fa605e6e` | X2-3 | run_bach_preset says music21's analysis, not ground truth | F-7.14-6 | one printed line |
| 21 | `bf3b58b5f4` | X2-4 | one score-selection rule, `run_bach_preset.score_xml_files` | (H-7.12-4 in part) | measure_joint_probe: 0 differences |
| 22 | `dfa8f0c155` | X2-5 | rerun_dcml_comparison takes its constants from compare_rn | H-7.10-12, H-7.10-38 | none |
| 23 | `f72a0ab2c6` | X2-6 | analyze_bir_true_iter19 imports `_infer_quality` | H-7.2-11 | legacy corpus: alt Major 66 → 7, clean alt 68 → 9, … (declared) |
| 24 | `1233182b20` | X2-7 | compare_progressions_oracle's matcher over `key_change_matcher` | (F-7.S-51 in part) | none (1024 matched both ways) |
| 25 | `85c7182b25` | X2-8 | theta_fit's F-B squash_note states what is applied | F-7.18-8 | the note's text |
| 26 | `a0e27d3093` | X2-9 | conformal_check withdraws "finite-sample-valid" | (F-7.11-10 wording) | — |
| 27 | `6c4455485d` | X2-10 | the H-7.16-6 fixture in whole-note fractions | H-7.16-6 | — |
| 28 | `f002af0e7c` | X3-1 | a8's batch gate calls `bir_false_gate` | H-7.7-36 | none |
| 29 | `0f2baa313d` | X3-2 | a8 exposes `merge_runs`; cc_eg2_probe calls it | H-7.7-21 | cc_eg2_probe unmeasured (§8) |
| 30 | `f5eec7993e` | X3-3 | the When in Rome fingerprint's one home; classify_key_disagreement stamps it | H-7.8-11 | two stamps per preset |
| 31 | `0ac3c03fae` | X3-4 | the mode probe's cells from `union_of_boundaries_cells` | (H-7.10-41 half) | none |
| 32 | `663076e106` | B4-1 | the key-collection probe's header says what its counters count | H-7.1-1, H-7.1-4 | — |
| 33 | `992083bb1e` | L-1 | run_bach_preset's byte-identity claims state what was measured | H-7.14-19 | help text |
| 34 | `5e30b9d45c` | L-2 | run_validation launches through run_bach_preset's helpers | H-7.14-25, H-7.14-26 | run_validation: 352/352 identical |
| 35 | `27d9a74898` | L-3 | check_parity launches through the shared launcher | H-7.8-18 | 20/20 reports identical |
| 36 | `bb9bb1dae7` | L-4 | measure_joint_probe reads `pedalBassPc` | H-7.12-15 | `pedal_owed_p1` moves (below) |
| 37–41 | `f12bf6efc3` … `28b050e76d` | B1-1…5 | comments; one copy each; template labels; the analysis' staff eligibility; diagnostics drop nothing | 9 rows | — |
| 42 | `19bc455a36` | B2-1 | the dumps share helpers; say they grade the L1.5 proxy | 5 rows | compare_l6_oracle: 0 differences |
| 43–45 | `c40f5a4e65`, `7ec815844f`, `a13c7082b4` | B3-1…3 | render comments and names; unknown arguments fail; unwritable outputs fail | 12 rows | — |
| 46–48 | `54cdc0575d`, `480ea71a76`, `a83614ca86` | B5-1…3 | parameter-defaults dump and θ override; fire trace and dump manifest; joint key menu | (all held, §7) | — |
| 49 | `fa953c483a` | P2-1 | the status bar skips the decode when nothing is shown | OI-387 remedy 2 | — |
| 50–51 | `92e1ae24ef`, `25300827fc` | P4-1, P4-2 | call counters; each note's emission inputs once per decode | OI-387 remedy 4 | — |
| 52 | `38e4a290b0` | P5-1 | the decoder's content scoring in parallel | OI-387 remedy 5 | — |

**L-4's figure** (`figures/L-4.md`): `pedal_owed_p1` Baroque 1 → 3 of 5 (0.2 → 0.6), Jazz 1 → 2 of 2 (0.5 → 1.0),
Default 1 → 3 of 5 (0.2 → 0.6); no other field moves.

**The suite at the end:** composing 1192 (1187 + P4's 2 + P5's 3), notation 73 passed (70 + P2's 3) with 4 skipped,
snapshot 13 + 1, regressions passed, writers 16, B1 script 5, B3 script 3, B5 script 6, `tools/tests` 503, parser 4.

**What each behavior test shows before** (each failed there; the patch's file): C's 11 (`FAILED (failures=7, errors=3)`
with the constants injected); S-1's 2 of 4; S-2's `NowExact`; R's three; X1's seven; X2's new tests; X3's two; L's
new tests; B1-4 (`Harpsichord` part analyzed: got no roots), B1-5 (3 of 5); B3-2 (unknown options accepted), B3-3
(unwritable outputs exit 0); B5-1 (2 of 2), B5-2 (3 of 5), B5-3 (6th check); P2 (`NothingShownDoesNotDecode`); P4-2
(e.g. 153,535 emission queries where 42 are expected). P5's test cannot compile before; the assertion that would fail
is "worker batches > 0 at 7 threads". **P5's own proofs:** the decode at 1, 2, 3, 7 threads and more threads than items
bit-identical; `MUSE_JOINT_DECODE_THREADS=3` honoured; the forced 1-thread and 24-thread Baroque passes byte-identical.

## 3. Act 5: the first re-baseline

- **Will they apply:** S-1's and S-2's code hunks together equal K2-5's apart from S-1's printed label (two lines,
  `RB/hunk_equality.txt`); all four (K8-6, K1-3, K1-4, S-2) applied in order in `C:/w7/stack` at the act's start
  `4c8a808d6f`.
- **The fresh "before":** a8 into `RB/a8_before`, byte-identical to the start a8; the `.ours.json` hashes equal `G0`'s.
- **The snapshot** `tools/robust_stop/snapshot_2026-12-22_pre_run7_label_reading/` (14 files and the note), each copy
  equal to its source by hash and to `HEAD:<path>` by blob; commit `c37aaf7dad`.
- **The four commits** (local), each with its own tests, the two suite runs and the hashes equal `G0`'s:
  - `516a0a9a96` **K8-6**: a8 differs from `a8_before` only in line 1 of the three variant-(a) cells files; `summary.json`
    identical.
  - `cabdb83b74` **K1-3**: `--grader-change` diff exit 0, `OVERALL: PASS`, runs (+2 / −4), class (b) −1,200 (reported).
  - `300530f6c5` **K1-4**: plain diff exit 0, `OVERALL: PASS`.
  - `c5bb8b6cbe` **S-2**: plain diff exit 0, `OVERALL: PASS`, every preset `reference=3103 candidate=3100 (+3 / -6)`,
    class (b) 1,009,320 → 1,007,640.
- **The protocol's checks on the committed state** (`RB/checks/`): replica, checks 1, 2, 3 and 4 all **held**. Check
  2's 8 moved labels are all "label newly read"; the three root changes "root changed at an unchanged place". **The
  check-5 table equals run 6's committed stacked check on every preset, value for value and interval for interval**
  (`RB/cmp_tables.txt`); so every figure of `stacked.md` matches. The 3 added and 6 removed runs are exactly those
  `K1-3.md` and `K1-4.md` name, on every preset.
- **The re-stamp** (§5's arguments) wrote the nine run lists and mappings, `summary.json` and `manifest.json`. Proof:
  the plain diff of `a8_after` against the new reference exit 0, `OVERALL: PASS`, `(+0 / -0)`; `reproduce_status`
  root 86.6117, rn 72.546, key_home 56.4364, key_local 82.5594 on every preset; `class_b_root_disagree_dur` 1,007,640,
  `scored_dur` 8,078,400, `coverage.wir_covered` 316, runs 3100; `agg.bucket_dur` exact 4,318,800, partial 1,541,760,
  key 1,045,800, quality 90,480, root_err 1,081,560 (the stacked table's). The texts' figures equal the manifest's at
  the rounding shown, and the historical 3103 and 4547 its superseded records' (60 checks, `RB/check_texts.txt`).
  Commit `af4de8edd9` (with `tools/robust_stop/README.md` and `docs/rules/gate_and_preset_policy.md`).
- **Pushed** all six together; refs equal; `C:/w7/before` removed.

| figure | ratified (before → after) | committed |
|---|---|---|
| root agreement | 86.5909 → 86.6117 % | 86.6117 % |
| Roman numerals | 72.5282 → 72.5460 % | 72.546 % |
| key home | 56.4364 % unchanged | 56.4364 % |
| key local | 82.5743 → 82.5594 % | 82.5594 % |
| hard-stop duration (class b) | 1,009,320 → 1,007,640 | 1,007,640 |
| class (a) | 73,920 unchanged | 73,920 |
| scored | 8,078,400 unchanged | 8,078,400 |
| variant (b) runs | 3,103 → 3,100 (+3 / −6) | 3,100 |
| bucket exact / partial | 4,272,720 / 1,586,400 → 4,318,800 / 1,541,760 | 4,318,800 / 1,541,760 |

## 4. The held patches

| Patch | Cause | Evidence |
|---|---|---|
| **B2-2** | rule 5: its own test fails after the patch. B1-4 (committed) made the tool use the analysis' staff predicate, under which a part named "Chords" is eligible; B2's test expects it excluded. The filter itself is not shown wrong. Restored; suite back to the committed lines. Rows F-7.4-1, H-7.4-3, H-7.4-15 held | `held/B2-2.md` |
| **P3-1** | held for the user by act 7 step 6. Proof: all outputs identical; notation 79 (73 + 6); 200/200 shuffled repeats and 20/20 suite repeats pass. Timing below. Restored | `held/P3-1.md` |
| X2-held-1 | X2's patch for F-7.18-3 (theta_fit's F-A graded on tonic and mode), made for group 3's refit and the second re-baseline; never applied | `held/X2-held-1.patch` |

## 5. The timings (act 8, nothing else running)

| piece | before | after |
|---|---|---|
| P2, status bar, nothing shown (K279) | — (no such test at the start; the unchanged shown path, 26,679 ms, is the old cost) | **0.0166 ms**, no decode |
| P3 (held), status bar on Brandenburg 4 III | 104,682 ms on the UI thread (upper bound) | UI-thread wait **29.5 ms**; record ready 106,164 ms |
| P4, Brandenburg 4 III decode | 106,100 ms | 101,445 ms |
| P4, joint decoder and slice tests | 22,524 ms | 21,251 ms |
| P5, decoder parity test | 19,116 ms | 17,765 ms (1 thread), 17,927 ms (default) |
| P5, Brandenburg 4 III decode | 106,100 ms | 101,102 ms (1 thread), 101,361 ms (default) |

The four Brandenburg outputs are byte-identical. **Each figure is one run, with no interval (#24): no speed-up from P4
or P5 is established.** Their predictions (P4: 30–70 % faster; P5: 1.4–3× at the default) were assumptions, and they
are falsified on this score; P4-2 cuts the emission queries of one decode from 153,535 to 42 with no visible change in
time. P4's "after" ran on HEAD, P5 included. Where the decode's time goes is not measured.

## 6. The worklist's verdicts

`worklist_verdicts.csv`, all 118 rows: **fixed 48, held 67, waits 2, already-fixed 1.**

| piece | fixed | held | waits | already-fixed |
|---|---|---|---|---|
| B1 | 9 | 15 | | |
| B2 | 5 | 13 | 2 | |
| B3 | 12 | 13 | | 1 (H-7.5-38, `17543b70fb`) |
| B4 | 2 | 4 | | |
| B5 | 0 | 7 | | |
| X1 | 3 | 8 | | |
| X2 | 8 | 6 | | |
| X3 | 3 | 1 | | |
| L | 5 | | | |
| K8-6 | 1 (F-7.2-7) | | | |

Where the held and waiting rows go (each row's note says which):
- **The second re-baseline** (17:28 Q3, Q4): rows that change what counts as agreement, a denominator, or how a key is
  graded — H-7.9-22, H-7.14-29, H-7.10-41 (a8's half), H-7.2-1, F-7.17-3, F-7.17-8 (in F-7.S-1), the D2 halves of
  H-7.7-17 and H-7.8-20, the home-key values of H-7.12-33 and H-7.8-26.
- **Group 3** (the joint arm's computation; OI-422's refit): B3's seven, F-7.11-10's code, F-7.18-3.
- **L3:** F-7.4-2 and F-7.4-3 (wait on the L3 cadence reading).
- **Files no piece owned, or other layers:** B1's and B2's `src/` and Python-reader rows, B4's four, B5's five (the
  readers `theta_fit.py` and `stage5_fit_driver.py` do not yet read what B5 publishes), X1's callers, X2's
  `l15_split`/`measure_fanout` copies, H-7.2-2's copy in `analyze_inversion_errors`.
- **B2-2's three** (held patch).
- **Needing a user decision:** H-7.6-26 (which key-signature mode fallback), H-7.6-29 (`--preset` on the joint path).

R's two items: OI-409 fixed in part (the import cycle is gone and `run_bach_preset` is the one home, but five tools and
three tests still read the names through `characterise_bir_false`; §7), OI-419 fixed.

## 7. The reviews, and what was reverted

**Nothing was reverted.**
- **V1 (Python commits and act 5)** (`review_V1.md`): **no first-kind point.** It re-checked act 5 end to end (the
  patches line for line, the snapshot's blobs, the re-stamped files against `a8_after`, the check table against run 6's,
  the +3/−6 runs) and re-ran C's and X3-2's tests on the code before (both fail). Second-kind points, recorded here:
  - R-1: OI-409's second half not met (five tools, three tests still take the names via `characterise_bir_false`), and
    R-1's new comment there says otherwise;
  - R-2: `BUILD_AND_TEST.md` still says gate block (C) carries the same command pairs, which lack `--expect-arm`;
  - three rows (H-7.2-1, H-7.2-2, F-7.S-1) still read `waits`: settled as held in `worklist_verdicts.csv`;
  - C: check 2's order of two labels at one place varies run to run (no verdict depends on it), and its classes record
    what was seen, not a cause;
  - X3-3: classify_key_disagreement's example lists vary run to run (pre-existing);
  - X3-4: the reading of "a line marked N" (§8);
  - X2-7's predicted rise in matches did not occur.
- **V2 (C++ commits)** (`review_V2.md`): **six first-kind points, all wrong verdicts in the pieces' line files**; no
  commit moved an output, golden or record; every behavior test fails before. Applied in `worklist_verdicts.csv`:
  - H-7.18-8, H-7.18-9, H-7.18-16, H-7.15-5, F-7.18-7 (B5): `fixed` → `held` — the data are now published, but the
    readers (`theta_fit.py`, `stage5_fit_driver.py`) do not use them;
  - F-7.4-2 (B2-1): `fixed` → `waits` (L3), as its twin F-7.4-3.

  It confirmed B2-2's hold cause (since B1-4 the tool and the note model share one staff predicate, so H-7.4-15 has
  mostly dissolved and should be re-checked before a remake), and the act 8 reading (no speed-up established; profile
  before any further performance work; P5 adds a per-decode pool of up to 23 threads, in the app too, for no measured
  gain). It closed a gap in the proof: eight diagnostic flags `run_bach_preset` never passes, start binary against
  HEAD, 2 chorales: 12 of 16 outputs byte-identical, 4 equal once their timing keys are dropped.

## 8. Departures from the instruction, slips, and the self-check

- **Order of acts.** Act 3's first wave started while act 2's Jazz, Default, repeat and legacy passes still ran (they
  do not depend on them); their wall times carry that load. Act 7 started (B4-1) while L was still working: L's
  files and act 7's do not overlap. L's patches were then taken in act 6 between B4-1 and B1-1.
- **Two comparison rules not written in the instruction**, each grounded in a measurement: the manifest's exe field is
  named `batch_analyze` (stripped with `timestamp` and `git_hash`); the two `--dump-fullspine` passes were compared
  with `wallTimeLegacyMs`, `wallTimeDecodeMs` and the manifest's per-file `sha256`/`size` dropped, after a repeat of
  the start binary's pass differed in exactly those.
- **My overload (a slip).** B1-5's first proof ran the suite, all three joint passes, the legacy pass, seven dump
  passes and a8 at once; six scores per pass ran past `run_bach_preset`'s 120 s timeout (`complete=False`, rc 1). No
  output differed, nothing was committed on it; the proof was redone with less concurrency (`C/B1-5_redo_run.txt`)
  and that scheme kept for the rest.
- **Unmeasured "before"s:** `cc_eg2_probe` has no runnable recorded command (X3-2; X3's random-input equivalence of the
  merge instead); X2-2's changed wording sits in `run_validation`'s full run, which this spot check (`--single
  bach/bwv66.6`) does not print (L's later full runs, before and after L-2/L-3, used the X2-2 code on both sides).
- **`check_parity` exits 2** on 19 of the 20 chorales, before and after alike: its own "not every region matches"
  verdict, not a failure.
- **P3's 200 repeats** ran in `notation_tests`, where its tests are (act 7 step 6 names `composing_tests`).
- **A piece wrote in the main tree:** L's backgrounded shell lost its working folder and created `C:\s\MS\rv_new_run.log`
  (empty) and `C:\s\MS\rv_done.txt` (one line). L confirmed both were its own and unused; the session removed them;
  `changed_paths.py` returned to the landing's. No proof was affected.
- **V2's first-kind points were applied as verdict corrections, not reverts**, as run 6 did: the commits' code is
  right and their subjects claim no row; reverting proven, output-neutral code would not correct a verdict.
- **The reading of "a line marked N"** (X3's brief): taken as the row's own place, as X3 did; X3-4 removes a line N
  row H-7.12-28 cites as evidence and keeps that row's own line. If the user reads cited lines as marked too, X3-4
  stands alone and can be reverted.
- **The reviewers' briefs** carried the commit list and the evidence paths beyond rule 6's items, as in run 6.
- **Act 8:** P2 has no "before" on the start copies (no test of that path existed); P4's "after" includes P5.
- **111 `bach_*.json` reports** moved out of `tools/reports/` by rule 10; the ignored-folder listing equals the start's
  at the end.

**The self-check** (`docs/rules/self_check.md`). Every patch's diff was read before it was applied, and the two
reviewers read every commit again. Against the principles: #13 — B2-2's failing test, my overload, L's stray files and
the act 8 timings each surfaced as a stop or a recorded surprise before anything was built around them; #6 — R-1
leaves readers that take the manifest's names through `characterise_bir_false` (recorded, not hidden); #17f — no
figure here is typed from memory, each is quoted from a generated file in `run7/`; #24 — act 8's figures are single
runs and are stated as such. This report writes no open-items row; the lines it would change are in §9.

## 9. For the user

**The first re-baseline landed**, on exactly the figures you ratified at 17:28: root agreement 86.61 %, Roman numerals
72.55 %, key home 56.44 %, key local 82.56 %; the hard-stop duration 1,007,640 ticks per preset (was 1,009,320); 3,100
runs (was 3,103). The outgoing reference is saved in `tools/robust_stop/snapshot_2026-12-22_pre_run7_label_reading/`.

**Held for you:**
1. **B2-2** — `--validate-slices` counts and the `--dump-vl` staff exclusion. Its own test failed after the patch,
   not because the code is wrong, but because B1-4 (committed earlier the same night) changed which staves the tool
   excludes, so the test's "Chords" part is no longer excluded. It can be re-made with the test adjusted; one of its
   three rows (H-7.4-15) may no longer be needed.
2. **P3** — the status bar decodes in the background. Proved: every output unchanged, its tests pass 200 times in a
   row. On Brandenburg 4 III the UI thread waits 29.5 ms instead of about 105 s. P3 itself lists open risks: the status
   text fills in a moment later, and whether quitting mid-decode is safe is not established.

**What moved that was not expected:**
- **P4 and P5 made the decode no measurably faster** (106 s → 101 s, one run each), against predicted large gains.
  Their outputs are unchanged, so they are committed, but P5 adds up to 23 worker threads per decode, in the app too,
  for no measured gain: worth a decision, and a profile before any further performance work.
- `run_bach_preset`'s first proof of B1-5 timed out under the load I put on the machine; redone, no effect.

**Committed records now stale** (listed, not regenerated):
- `tools/reports/joint_probe_measure.json`: its `pedal_owed_p1` (L-4 changes it: 0.2/0.5/0.2 → 0.6/1.0/0.6); its region
  counts also no longer match a fresh run, independent of this fix (L);
- `tools/theta_fit.py`'s docstring ("θ not exposed to --param-override", "the dump does not mark the re-resolved
  slices", "confidence term unavailable") and OI-129's residual text (B5);
- `BUILD_AND_TEST.md`'s statement that gate block (C) carries the same command pairs (R-2);
- `jointrender.h:49-50` still carries the comment H-7.1-14 corrected in `jointrender.cpp` (B3);
- the records run 6 listed as stale remain so.

**Pinned test values changed under rule 1's exception:** `tools/tests/test_metric_scripts.py`,
`TestCharacteriseBirFalse.test_total_bir_false_is_one` and `.test_main_validates_manifest_then_runs`: `"TOTAL genuine
BIR=false: 1"` → `"TOTAL BIR=false, music21-filtered (a lower bound on disagreement with the annotation): 1"` (X1-1).
Grounds: M-S1, ratified 2026-12-09 (a music21-filtered count is a lower bound on disagreement), and the wording the user
ratified for K8-6 at 17:28 Q1.

**Open-items lines this run would change** (proposed, not written):
- **OI-410** (the checker's cause classes): done, C-1 `fa180ebc32`.
- **OI-409** (the manifest names' home): the cycle is gone (R-1 `f2ea68bed3`); five tools and three tests still read
  the names through `characterise_bir_false`.
- **OI-419** (the stale "kept in sync" comments): done, R-1.
- **OI-387** (the decode cost): remedy 2 done (P2 `fa953c483a`); remedy 3 held (P3); remedies 4 and 5 committed
  (`25300827fc`, `38e4a290b0`) with no measured gain — the premise needs a profile.
- **OI-416** (H-7.16-6's fixture): done, X2-10 `6c4455485d`.
- **OI-422** (the #23 gap of fit-time records): widened by L-4's figure and B5's new published data its readers do
  not yet use.
- **Proposed new rows:** B2-2's re-make on the committed staff rule; `theta_fit.py` and `stage5_fit_driver.py` reading
  what B5 publishes; `classify_key_disagreement`'s arrival-order example lists, and C's label order, as
  non-reproducible outputs; P5's thread pool to keep or remove; a profile of the joint decode; `test_batch_analyze_B3.py`
  passing with its behavior checks skipped when `--batch-analyze` is left out (V2); H-7.3-11 and H-7.3-37 treated
  alike (V2).
