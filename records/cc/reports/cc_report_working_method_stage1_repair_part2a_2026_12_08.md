# CC report — the working method's stage 1, repair part 2a

> Run of `records/cc/instructions/cc_instruction_working_method_stage1_repair_part2a_2026_12_08.md` (pinned at blob
> `10951a76cb8c79dde181750b16989e610dfb5163`, written to the object store before any act), 2026-12-08, model
> `claude-opus-5-5`. Started `2026-12-08T19:03:15+01:00` at the start commit `e3914ee356`. **Outcome: every act ran
> to its expected result; no stop.** Four commits landed (W1 to W4), plus this report.

## 1. First checks

- **The tip.** `.git/HEAD` read `ref: refs/heads/master`; `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both read `e3914ee356de854d390450ec41f5e066a4be2838`.
- **Rules read before act 1.** §1 of the first dispatch (rules 1 to 6), §1 of the fourth dispatch (rules 6 and 7), §1
  of the fifth dispatch (rule 8), and §2 check 5 of the landing instruction, each with the Read or Grep tool.
- **The session-start read.** Each file has the same blob at the start commit and on disk, and its size plus its
  carriage-return count equals the expected sum, so none of the three was read:

  | File | Blob | Size | Lines ending in CR | Sum | Expected |
  |---|---|---|---|---|---|
  | `STATUS.md` | `ff151de4e3…` | 12,041 | 0 | 12,041 | 12,041 |
  | `DECISIONS.md` | `f12b0e2d20…` | 121,681 | 772 | 122,453 | 122,453 |
  | `tools/audit/nongating_apparatus_rows.json` | `f398a27c8c…` | 175,758 | 2,651 | 178,409 | 178,409 |

- **The working tree.** `changed_paths.py` listed **401 records**, as expected. Under `records/` the only entries were
  `progress.md` (modified), the ruling record, this run's instruction file and edit list (untracked), and the
  not-landed stretch-9 instruction. The only tracked modification under `tools/` was
  `tools/audit/claude_md_finer_archive.json`, at `1df4f20771b6782cbb965c293db4d445bc7ec892` both on disk and at the
  start commit. Nothing differs from the fifth report §2 beyond the four files named, so nothing more is listed.
- **The 21 blob checks**, one call each, all as given: `progress.md` `8637a3cf93e4c410d31df64689fe432f84c4470c` (no
  expected value); the ruling record `bf290d25…`; the edit list `4b5e52c5…`; `CLAUDE.md` `60d00376…`; the standing
  file `92c9db17…`; the core draft `492f5d86…`; the rewrite draft `b50c2d9f…`; `DECISIONS.md` `f12b0e2d…`;
  `backbone_decisions.json` `c0b0c984…`; `gen_guard_classification.py` `8ce61791…`; `gen_guard_state.py` `0cf4442f…`;
  `gen_derivation_boot_pack.py` `54a3c169…`; `guard_state.json` `9c52cbb6…`; `guard_classification.json` `931e4494…`;
  `derivation_boot_pack.json` `a67dcc97…`; `evidence_pin_membership.json` `7615da7d…`; `session_start_read_size.json`
  `30d8fecc…`; `defense_share.json` `9a296cfa…`; `docs/rules/guiding_principles.md` `c7068b95…`;
  `docs/rules/conventions.md` `f6981483…`; `docs/rules/self_check.md` `121af98c…`.
- **The seven Grep counts** (pattern `\r$`, count mode): `evidence_pin_membership.json` 0,
  `derivation_boot_pack.json` 0, `guard_state.json` 0, `guard_classification.json` 0, `gen_guard_classification.py` 0,
  `gen_guard_state.py` 0, `gen_derivation_boot_pack.py` 0.

## 2. The commits

Each one was pushed with `git push origin master`, then verified by reading both refs. Each `git show --stat` lists
exactly its own paths.

| Commit | Hash | `--stat` |
|---|---|---|
| **W1** `record: progress.md, the session-start tools ruling, and the stage-1 repair, part 2a, with its edit list` | `cd9e8f4906546eb0b092178bf33c60050f971f92` | the instruction file (added, 404), its edit list (added, 172), `records/cowork/progress.md` (modified, 133), the ruling record (added, 35); 4 files, +671 −73 |
| **W2** `record: the evidence pin brought up to date` | `d4f863148b784af9475d628a8d21e6ee8b0e474a` | `tools/audit/evidence_pin_membership.json`, +2 −1 |
| **W3** `tools: retire the two session-start measurements; the boot pack's member (2) reads docs/rules` | `60e16cd367634ab4e096df49fbe437a97b9caa3b` | `derivation_boot_pack.json` (60), `gen_derivation_boot_pack.py` (20), `gen_guard_classification.py` (47), `gen_guard_state.py` (12); 4 files, +94 −45 |
| **W4** `record: guard state and guard classification after the stage-1 repair, part 2a` | `5870836b19a27d5e12b592d9532cb9920f7a3a1f` | `guard_classification.json` (28), `guard_state.json` (90); 2 files, +35 −83 |

After W1, `changed_paths.py --staged` before the commit listed exactly the four files. After the commit,
`changed_paths.py` listed **397 records**, and the only tracked modification was the archive file.

## 3. Act 1b — the evidence pin

1. The old artifact was copied from `e3914ee356`.
2. `predict_pin.py` exited 0 with `ruling records 341 blob b6d7bb2ba023ed955fc21d8aacfbcfe2f6ea1d56 47889`.
3. `gen_evidence_pin_membership.py` exited 0. Its first three lines were exactly
   `wrote tools/audit/evidence_pin_membership.json`, `  generated ratification documents 7; ruling records read 341`
   and `  members 8 — pinned 6, UNRESOLVED 0`.
4. `git hash-object` gave `b6d7bb2ba023ed955fc21d8aacfbcfe2f6ea1d56`, **equal to the prediction**.
5. `--check` exited 0 (`the evidence pin's class membership re-derives`).

## 4. Act 2 — the baseline (Q-B1)

- **The guard runner** exited 0. Q-B1's `guard_state.json` was blob `fcfae6b3a11f42fb7277aeb493f6fc9d45fedbb6`. It
  was copied to the scratchpad, and then `guard_state.json` was restored by rule 7: `cat-file` from HEAD, `git add`,
  0 CR lines, and not listed by `changed_paths.py`.
- **Q-B1 compared with V5's state** (`9c52cbb6…`), run by run: 78 runs in both, in the same order. **Exactly one run
  differs:** `gen_evidence_pin_membership.py --check`, where one stdout line changed,
  `  generated ratification documents 7; ruling records read 340` → `… 341`. There were no top-level differences.
  `gen_filing_convention_application.py --check` did not differ at all.
- **Act 2 step 2:** `gen_guard_classification.py --check` exited 0 with the one line
  `the guard classification re-derives`.
- **Steps 3 and 4.** The two old files were copied from `e3914ee356`. The five scratchpad files were written exactly
  as given: `boot_n_check.py`, `predict_manifest.py`, `predict_gc.py`, `cmp_qb.py` and `exp_boot_tail.txt`.

## 5. Act 3 — the edit list

`apply_edit_list.py` exited 0 with outcome `applied`, checks C1 to C4 all true, five edits, and none combined:

| Edit | File | Lines (current → new) | At line |
|---|---|---|---|
| 1 | `gen_guard_classification.py` | 15 → 9 | 857 |
| 2 | `gen_guard_classification.py` | 19 → 8 | 871 |
| 3 | `gen_guard_state.py` | 4 → 16 | 1340 |
| 4 | `gen_derivation_boot_pack.py` | 12 → 23 | 295 |
| 5 | `gen_derivation_boot_pack.py` | 3 → 6 | 8916 |

The per-file lines, each blob also confirmed by `git hash-object` in its own call:

| File | Before | After |
|---|---|---|
| `gen_guard_classification.py` | `8ce61791…` 135,980 bytes, 1,620 LF | `e2236cad11b5646a93e5f54c8b835c01a2985ab6` 134,381 bytes, 1,603 LF |
| `gen_guard_state.py` | `0cf4442f…` 122,764 bytes, 1,516 LF | `81f4a1718a5b39632496b1869852b87a2e2d4b9f` 123,872 bytes, 1,528 LF |
| `gen_derivation_boot_pack.py` | `54a3c169…` 695,407 bytes, 9,582 LF | `38a237de84cad3de6eccf24c13e7b54852a262d4` 696,622 bytes, 9,596 LF |

## 6. Act 4 — the boot pack

| Step | Result |
|---|---|
| a | exit 0; `member-2 records changed 5 blob cd7cef28cdee41d2ac7b1e44d8f4b961b3c88906 1780497` |
| b | `gen_derivation_boot_pack.py` exited 0 |
| c | exit 0; `notices in Q-B1 7 same seven True same order True` and `next line 'wrote tools\\audit\\derivation_boot_pack.json' is the wrote line True` |
| d | a scratchpad script (`tail_cmp.py`) compared the lines after the `wrote` line with `exp_boot_tail.txt`: `tail lines 15 expected 15 equal True`, and nothing follows them |
| e | `git hash-object tools/audit/derivation_boot_pack.json` gave `cd7cef28cdee41d2ac7b1e44d8f4b961b3c88906`, **equal to the prediction** |
| f | `changed_paths.py` listed 401 records. The tracked modifications were exactly the archive file, the manifest and the three tools; nothing under `tools/audit/derivation_boot_pack/` was modified or added |
| g | `--check` exited 0. Its 34 stdout lines equal, line for line, Q-B1's recorded stdout for that run, and Q-B1 recorded no stderr for it |

## 7. Act 5 — the trial run (Q-B2) and the classification

1. **The guard runner** exited 0. Q-B2's `guard_state.json` was blob `0aef6ed0fd117e16506a8744d1415e836faca1ca`, and
   it was copied to the scratchpad before anything was restored.
2. `gen_guard_classification.py` exited 0 with the two lines `wrote tools\audit\guard_classification.json` and
   `  live 69 · point-in-time 26 · neither 3 · live-and-failing 13`.
3. `predict_gc.py` exited 0. Its line ends `blob 83b849c06ba6020578ef32d7821fea7689711845 128503`, and its counts are
   `tools_classified 98`, `re_derives_a_live_invariant 69`, `records_a_point_in_time_measurement 26`,
   `neither_not_a_guard 3` and `live_tools_that_FAIL_at_the_committed_tree_and_STAY 13`. `git hash-object` on the
   written file gave `83b849c0…`, **equal**.
4. `guard_state.json` and then `guard_classification.json` were restored by rule 7. Both have 0 CR lines, and
   `changed_paths.py` then listed only the archive file, the manifest and the three tools.
5. `cmp_qb.py` exited 0 with `runs 78 -> 76 historical 25 -> 27 summary 76 63 13 27 bad 0`.

## 8. Act 6 — the end-state run (Q-B3)

After W3, `changed_paths.py` listed 397 records, and the only tracked modification was the archive file. The guard
runner then exited 0. Q-B3's `guard_state.json` was blob `0aef6ed0fd117e16506a8744d1415e836faca1ca`, **equal to
Q-B2**. A run-by-run comparison of Q-B2 with Q-B3 gave 76 runs in both, in the same order, with 0 runs differing and no
top-level difference. `gen_guard_classification.py` printed the same two lines as in act 5 step 2, and its artifact
was `83b849c0…`. W4 then committed both files.

## 9. The self-check

I re-read the W3 diff of the three tools (`git show 60e16cd367 -- <the three tools>`) against
`docs/rules/self_check.md`. That meant checking it against the guiding principles, the conventions and
`DEFECT_TYPES.md` (DT-1 to DT-26 and the notes beneath the table). The diff contains exactly the five edits the edit
list describes and nothing else:

- In `VERDICTS`, the two verdicts become `POINT` and cite the ruling.
- Two entries are added to `HISTORICAL`.
- Member (2)'s `source`, `rendered_from` and three per-file spans are changed.
- In `build_subject`, a span may now name its own file, and that file is recorded at the head of the span's record.

Every other member keeps its old path, since `spec.get("file", m["source"])` returns the member's own source when a
span names no file. This is borne out by the regenerated manifest equalling the prediction, which changed only the
five member-(2) records. No figure was typed by hand (DT-11), every artifact was regenerated by its tool (#17f), no
retired tool was run after act 3, and neither retired artifact was touched (#12).

**One point I surface for the Cowork side, without acting on it.** The `HISTORICAL` text added to `gen_guard_state.py`
says, in the present tense, that *"the core `CLAUDE.md` of 2026-12-08 carries none of the three, so the subject is
removed"*. The `VERDICTS` text says the same about `gen_defense_share.py`'s spans: *"which the core `CLAUDE.md` of
2026-12-08 no longer defines"*. At this commit the `CLAUDE.md` in the tree is still the long file, blob `60d00376…`, and
it still carries rule (a), the read list and the six-span block. The core exists only as
`CLAUDE_core_draft_2026_12_08.md`, and becomes `CLAUDE.md` at part 2c. The `gen_guard_classification.py` text is
worded for after the swap ("After that swap the tool STOPS"). The `gen_guard_state.py` text is accurate if "the core
`CLAUDE.md` of 2026-12-08" is read as naming the ruled core document. It is not accurate if it is read as naming the
file now at `CLAUDE.md`. This instruction's §0 already applies the same care to the three one-line notes that it
holds back for part 2c.

I did not correct this here, for two reasons. This run edits tools only through the edit list (rule 4). Its §4 also
rules out any register change, so it does not open an `OPEN_ITEMS.md` row. I am recording it here for the Cowork
side to rule on: either part 2c makes the text true as it stands, or the wording is changed. Neither retirement
depends on it, because the ruling retires both tools either way.
