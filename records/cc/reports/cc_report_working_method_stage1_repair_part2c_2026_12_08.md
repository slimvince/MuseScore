# CC report — the working method's stage 1, repair part 2c: three notes at the moved session-start clauses, and the swap of `CLAUDE.md` and the standing file

> Run of `records/cc/instructions/cc_instruction_working_method_stage1_repair_part2c_2026_12_08.md` (pinned blob
> `f7e02bac166267fecfe7b6b0041999e8bf64faa5`), 2026-12-08, model `claude-opus-5-5`. **Every act completed as
> predicted; no stop.** Commits Y1, Y2 and Y3 landed and were pushed; this report is the fourth commit.

## 1. First checks

- **Start time:** `2026-12-08T20:35:36+01:00`.
- **The tip:** `.git/HEAD` read `ref: refs/heads/master`; `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both read `6e03268cd8dcadcf59744ff57741518fbd48bdc6` (the start commit).
- **The pin:** the instruction file hashed to `f7e02bac166267fecfe7b6b0041999e8bf64faa5`.
- **The session-start read:** for each file the start commit's blob and the working-tree blob were the same, and the
  size plus the count of lines ending in a carriage return gave the expected sum, so none of the three was read:

  | File | Blob | Size | CR lines | Sum | Expected |
  |---|---|---|---|---|---|
  | `STATUS.md` | `ff151de4e3ada8c213dc080e794438a093c357c1` | 12,041 | 0 | 12,041 | 12,041 |
  | `DECISIONS.md` | `f12b0e2d209ad80da26d715209682f1b80897a56` | 121,681 | 772 | 122,453 | 122,453 |
  | `tools/audit/nongating_apparatus_rows.json` | `f398a27c8c380a1914e74898a9d627b75380a2ed` | 175,758 | 2,651 | 178,409 | 178,409 |

- **The working tree:** `changed_paths.py` listed **400 records**, as expected: `progress.md` modified, the archive file
  modified (the permitted exception), this run's instruction and edit list untracked, the session-18 instruction
  untracked, and the rest as in the 2b report §2. No STOP-class path. Each blob, one call each:

  | Path | Blob | Expected |
  |---|---|---|
  | `records/cowork/progress.md` | `d8debee3ef232772cd1047e3c5c1127080c7585a` | no expected value |
  | the edit list | `b5a07e935c8a7edd66dd84faf7909f754c60d094` | equal |
  | `CLAUDE.md` | `60d00376c00d133e2b673982aacf8f95e48f4093` | equal |
  | `CLAUDE_core_draft_2026_12_08.md` | `492f5d865de3d49648e2bbe3dcc98e6ac0132161` | equal |
  | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `92c9db179a129f41ca57cfdb9051da0c2b684348` | equal |
  | the standing-file rewrite | `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525` | equal |
  | `docs/rules/open_items_register.md` | `3e9270b54fb2647327733f55aa63b6d8165c8480` | equal |
  | `docs/rules/build_and_test.md` | `81178dc52e78f5e31c770ae34bfb334ed9d38dd2` | equal |
  | `tools/audit/guard_state.json` | `ca1131870e2198c29746494f243e2ad2260f96cc` | equal |
  | `tools/audit/guard_classification.json` | `83b849c06ba6020578ef32d7821fea7689711845` | equal |
  | `tools/audit/prune_at_amendment_lint.py` | `9d944b45e57b36f89ff148340f9ad3e327670214` | equal |
  | `tools/audit/claude_md_rule_triage.py` | `f4ca68d647f986796f4f0cea62bd86b298e0ff2b` | equal |
  | `tools/audit/claude_md_finer_archive.json` (working tree and start commit) | `1df4f20771b6782cbb965c293db4d445bc7ec892` | equal |

- **Grep counts of lines ending in a carriage return:** `guard_state.json` 0; `docs/rules/open_items_register.md` 0;
  `docs/rules/build_and_test.md` 0; `CLAUDE_core_draft_2026_12_08.md` 174; the rewrite 207. All as expected.

## 2. The commits

- **Y1** `ae838c3c0c1c52abfb47e85c725fb6275ea06c80` — `record: progress.md and the stage-1 repair, part 2c, with its
  edit list`. Staged set before the commit: exactly the three paths. `--stat`: the instruction (257 lines) and edit
  list (44 lines) added, `records/cowork/progress.md` modified (116 lines changed); 3 files, nothing else. After it,
  `changed_paths.py` listed 397 records, the only tracked modification the archive file.
- **Y2** `97a04bcea38f5de010dcef0603450eb8d945335f` — `rules: the core CLAUDE.md and the present-state standing file
  swapped in, with three notes at the moved session-start clauses`. Staged set before the commit: exactly the six
  paths of the undo (`CLAUDE.md` M, `CLAUDE_core_draft_2026_12_08.md` D, `docs/rules/build_and_test.md` M,
  `docs/rules/open_items_register.md` M, `records/cowork/handoff/cowork_rules_and_plan_in_force.md` M, the rewrite D).
  `--stat`: `CLAUDE.md` 1808 lines changed, the core draft 174 deleted, `docs/rules/build_and_test.md` 4,
  `docs/rules/open_items_register.md` 2, the standing file 2755, the rewrite 207 deleted; 6 files, 262 insertions,
  4688 deletions, nothing else. After it, `changed_paths.py` listed 397 records, the only tracked modification the
  archive file.
- **Y3** `e13a7e132fda188cb3f4442d0fea128d599299c6` — `record: guard state after the stage-1 repair, part 2c`.
  `--stat`: `tools/audit/guard_state.json` only (1 line changed).

Each push was verified by reading `.git/refs/heads/master` and `.git/refs/remotes/origin/master`: both held the new
commit each time.

## 3. Act 2 — the baseline Q-B1

The guard runner exited 0. **Q-B1 is the blob `ca1131870e2198c29746494f243e2ad2260f96cc`, equal to the 2b end state**,
so no run-by-run comparison was needed and nothing was listed. `guard_state.json` was restored by rule 7 (`git cat-file
-p HEAD:…`, then `git add`): 0 carriage-return lines, not listed by `changed_paths.py`, nothing staged. The two
scratchpad files (`exp_lint_stdout.txt`, 0 carriage-return lines, and `cmp_2c.py`) were written exactly as given.

## 4. Act 3 — the applier

`apply_edit_list.py` exited 0, outcome `applied`, checks C1 to C4 all true, 3 edits, none combined:

- edit 1, `docs/rules/open_items_register.md`, 1 line → 1 line, 1 occurrence, at line 29;
- edit 2, `docs/rules/build_and_test.md`, 1 → 1, 1 occurrence, at line 8;
- edit 3, `docs/rules/build_and_test.md`, 1 → 1, 1 occurrence, at line 28.

| File | Before | After |
|---|---|---|
| `docs/rules/open_items_register.md` | `3e9270b5…`, 12,989 bytes, 148 LF | `37746e6cf8a91e02846f6f9ac29c1dd3b353123c`, 13,140 bytes, 148 LF |
| `docs/rules/build_and_test.md` | `81178dc5…`, 6,020 bytes, 91 LF | `7102cf55c96800025c1f0af0d53d5c75633df835`, 6,357 bytes, 91 LF |

Both "after" blobs confirmed by `git hash-object`, one call each; Grep count of carriage-return lines 0 in each.

## 5. Act 4 — the swap, step by step

1. `git mv -f CLAUDE_core_draft_2026_12_08.md CLAUDE.md`: exit 0.
2. `git mv -f` of the rewrite onto `records/cowork/handoff/cowork_rules_and_plan_in_force.md`: exit 0.
3. `git hash-object CLAUDE.md`: `492f5d865de3d49648e2bbe3dcc98e6ac0132161`, as expected.
4. `git hash-object records/cowork/handoff/cowork_rules_and_plan_in_force.md`:
   `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525`, as expected.
5. The Glob tool found neither draft.
6. `changed_paths.py --staged`: `CLAUDE.md` M, the core draft D, the standing file M, the rewrite D; 4 records, nothing
   else. `changed_paths.py`: those four, the two `docs/rules/` files (` M`), the archive file; 403 records.

## 6. Act 5 — the trial run Q-B2

1. The guard runner exited 0. Q-B2 is the blob `678e004f5445ef9db00c63690bd2b5fb1412b8f3`, copied to the scratchpad;
   `guard_state.json` restored by rule 7 (0 carriage-return lines).
2. `cmp_2c.py` on Q-B1, Q-B2 and the expected lines: **exit 0**, its only line
   `runs 76 -> 76 summary 76 63 13 27 bad 0`. Every run is equal in exit code, verdict, stdout and stderr except the
   prune check, whose stdout is exactly the nineteen expected lines, its `CLAUDE.md` line now the core's
   (`hits 0 (backlog 0, breach 0), near misses 1, pointers 0`). No top-level field differs.
3. `gen_guard_classification.py --check`: **exit 0**, one line `the guard classification re-derives`.

## 7. Q-B2 against Q-B3

After Y2, the guard runner (Q-B3) exited 0 and `git hash-object tools/audit/guard_state.json` printed
`678e004f5445ef9db00c63690bd2b5fb1412b8f3`, **the Q-B2 blob**. A run-by-run comparison of the Q-B2 copy against the
working-tree file: 76 runs each, the same run keys in the same order, 0 runs differing, and every top-level field equal.
The runner's summary line: `76 guard(s) run, 13 failing, 5 not run, 27 historical record(s)`. Y3 was committed.

## 8. The self-check

The Y2 diff of the two `docs/rules/` files (`git show 97a04bcea3 -- docs/rules/open_items_register.md
docs/rules/build_and_test.md`) was re-read against `docs/rules/self_check.md`. It is exactly the three one-line edits
of the edit list, each a parenthetical appended at the end of an existing line; no other line changed, and the line
counts are unchanged (148 and 91). No file name appears in any of the three appended texts. The two swapped files were
checked by blob only, as the instruction says.

**One finding, surfaced and not corrected (outside this run's authorized scope):** each of the three appended texts
opens with the word *Note* in its non-musical sense (*"(Note, 2026-12-08: …)"*). The conventions reserve bare *note*
for a pitch event and require every non-musical use to be qualified (*remark*, *annotation*, *entry*), and say no new
collision is introduced. The texts are the edit list's, applied verbatim as the instruction required; this run may
edit a `docs/rules/` file only through that edit list and changes no register, so it neither rewords them nor adds an
open-items row. It is reported here for the Cowork side to decide.

## 9. What this run did not do

It changed no specification, no analysis code, no register and no tool. It edited no `docs/rules/` file except through
the edit list, and changed `CLAUDE.md` and the standing file only by the two moves. It regenerated nothing but the
guard state, and did not `git add` `tools/audit/claude_md_finer_archive.json`. It did not read `CLAUDE.md` after act 4
except by `git hash-object`.
