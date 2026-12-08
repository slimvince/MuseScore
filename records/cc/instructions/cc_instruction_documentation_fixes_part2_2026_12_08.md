# CC instruction — documentation-only fixes, part 2, 2026-12-08: three staleness findings of the external audit, and the two points of the part-1 self-check

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 2), model
> `claude-opus-5-5`. **Checked before handover, on container copies of the files as they stand on disk at the current
> commit `d947e06242`** (each equal, as a git blob, to the "before" blob named in act 2): the edit list was applied by
> `tools/audit/stretch_verify/apply_edit_list.py` and gave the blobs of act 2. The Cowork side writes this file and
> never runs it. **Algorithm: none.** Every edit is documentation only. **If any expected result does not appear, stop
> at that step and report it.** On a stop, never undo a commit.

## 0. What this run does, in plain words

1. Lands four Cowork files: `records/cowork/progress.md`, `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
   (the standing file, rewritten), this file and its edit list.
2. Applies the edit list: 8 edits in three files. Edit 1 brings `FRAMEWORK.md`'s fourth-and-seventh cadence cue into
   line with the ratified S-47 (audit finding 11). Edit 2 brings S-41's falsifier into line with S-41 as widened (audit
   finding 10). Edits 3 to 5 stop the L2 banner calling the file not ratified (audit finding 16, L2 half). Edits 6 to 8
   qualify three reserved words in text the coherence review added (the two points the part-1 run's report, §6,
   recorded for the Cowork side). Edit 2 adds four lines to the L0/L1 file, edit 3 adds one to the L2 file and edit 5
   removes one from it; the other edits keep their line counts.
3. Runs the guard runner once as a trial before committing, and once after. **Predicted:** every run equal to the
   part-1 end state (`tools/audit/guard_state.json` at the start commit, blob `2e2b55c6…`) in exit code, verdict, stdout
   and stderr, except the stdout of `tools/audit/gen_derivation_boot_pack.py --check`, whose three lines for
   `07_the_charter_the_layers_and_the_decisions.md` go from *"would render 62970"* to *"would render 63053"*: that
   member renders `FRAMEWORK.md` §5 and §9 (`CHARTER_MEMBER_7` in the tool), and edits 1 and 6 add 83 characters to
   §5, edit 7 being in §8. The summary stays `76 63 13 27`.

## 1. Rules for every act

Rules 1 to 5 of §1 of `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md`
apply, rule 7 of §1 of `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fourth_run_2026_12_08.md`
(restoring `guard_state.json`) applies, and rule 8 of
`records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fifth_run_2026_12_08.md` applies. Read the
three sections with the Read tool before act 1. **The undo, wherever a step says "undo and STOP"**, is this one
command:

```
git restore --source=HEAD --staged --worktree FRAMEWORK.md cowork_derived_specification_l0_l1_2026_09_03.md cowork_derived_specification_l2_2026_10_10.md; echo "exit:$?"
```

then `git hash-object` on each of the three paths, each in its own call, each giving its "before" blob in act 2, and
`changed_paths.py` (into a scratchpad file) showing no tracked modification but the permitted archive file
`tools/audit/claude_md_finer_archive.json`. Then write the report (act 5) and push it.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. `CLAUDE.md` is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `d947e06242dd8db113e2f4bca3f95c5ff24565a4` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_documentation_fixes_part2_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object` on each path below, each in its own call:

   | Path | Blob | Status in `changed_paths.py` |
   |---|---|---|
   | `records/cowork/progress.md` | no expected value (written after the start commit) | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `cdf524f80ca9f123ac59fec0cf9d5ec1d4bdba4c` | modified |
   | `records/cc/instructions/cc_instruction_documentation_fixes_part2_edit_list_2026_12_08.md` | `be15e332a6ec3f35f50966e3bf6df78896779c42` | untracked |
   | `tools/audit/guard_state.json` | `2e2b55c6931bdbace50c70b741d0b95440969457` | unchanged |

   and the three files of act 2, each at its "before" blob, each unchanged.
   - **STOP class:** any tracked modification other than `progress.md`, the standing file and the permitted archive
     file (working tree and start commit both `1df4f20771b6782cbb965c293db4d445bc7ec892`); a blob above that differs.
   - **Listed, not landed, not a stop:** any other untracked file. The part-1 report §5 counted 397 records after its
     last commit; **401 are expected here** (`progress.md` and the standing file modified, this file and its edit list
     untracked). A different count is listed in the report, not a stop.

## 3. The acts, in order

**Act 1 — land the four Cowork files.** Stage exactly `records/cowork/progress.md`,
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`, this file and its edit list. `changed_paths.py --staged`
(into a scratchpad file): exactly those four. Commit, subject `record: progress.md, the standing file and the
documentation-fixes part-2 dispatch of 2026-12-08, with its edit list`. Push and verify. `git show --stat`: the two
records modified, the other two added, nothing else. **Commit Z1.**

**Act 2 — apply the edit list (nothing committed yet).** `python -I tools/audit/stretch_verify/apply_edit_list.py
records/cc/instructions/cc_instruction_documentation_fixes_part2_edit_list_2026_12_08.md . "<scratchpad>/apply_report.json";
echo "exit:$?"`. **Expected:** exit 0, outcome `applied`, C1 to C4 true, 8 edits, none combined, each occurrence count
1, the line counts per edit as printed below, and exactly these three files, each also confirmed by `git hash-object`
in its own call, and each with Grep count 0 for `\r$`; otherwise undo and STOP:

| Edit | File | Lines | At line |
|---|---|---|---|
| 1 | `FRAMEWORK.md` | 2 → 2 | 410 |
| 2 | `cowork_derived_specification_l0_l1_2026_09_03.md` | 2 → 6 | 1203 |
| 3 | `cowork_derived_specification_l2_2026_10_10.md` | 1 → 2 | 5 |
| 4 | `cowork_derived_specification_l2_2026_10_10.md` | 2 → 2 | 16 |
| 5 | `cowork_derived_specification_l2_2026_10_10.md` | 3 → 2 | 30 |
| 6 | `FRAMEWORK.md` | 1 → 1 | 675 |
| 7 | `FRAMEWORK.md` | 1 → 1 | 1036 |
| 8 | `cowork_derived_specification_l2_2026_10_10.md` | 1 → 1 | 1511 |

| File | Before | After |
|---|---|---|
| `FRAMEWORK.md` | `9089d886297d0030480ef2be978b7a787181f760` (202,623 bytes, 2,570 LF) | `7e982cde5ce6e12184a7864521e7b8e964c6d3ac` (202,710, 2,570 LF) |
| `cowork_derived_specification_l0_l1_2026_09_03.md` | `268fd2c7d7d1e00adf9fe011eb24e9bc4d3df3b6` (149,479, 1,793 LF) | `d5fb465418e0adf47965e23557365b2f101d8cee` (149,808, 1,797 LF) |
| `cowork_derived_specification_l2_2026_10_10.md` | `56f161221107d366c90d2e4cea8b39e92b205658` (234,303, 2,515 LF) | `699436cf14e377fc0c67b2721c54f1efc6fc038c` (234,311, 2,515 LF) |

**Act 3 — the trial guard run (nothing committed yet).**

1. Write with the Write tool, exactly, `<scratchpad>/cmp_df.py`: the script of act 3 step 1 of
   `records/cc/instructions/cc_instruction_documentation_fixes_2026_12_08.md`, copied from that file with the Read
   tool. `git hash-object "<scratchpad>/cmp_df.py"` must print `36ce30c4783c19078f3487013676aeefad0487fd` (otherwise
   undo and STOP).
2. `git cat-file -p 2e2b55c6931bdbace50c70b741d0b95440969457 > "<scratchpad>/guard_base.json"; echo "exit:$?"`.
3. Run the guard runner (`python tools/audit/gen_guard_state.py > "<scratchpad>/guard_t_out.txt" 2>&1; echo
   "exit:$?"`): exit 0. Copy the result to `<scratchpad>/guard_t.json` (`git hash-object -w`, then `git cat-file -p`),
   record its blob, then restore `guard_state.json` by rule 7.
4. `python "<scratchpad>/cmp_df.py" "<scratchpad>/guard_base.json" "<scratchpad>/guard_t.json"; echo "exit:$?"`:
   **exit 0**, last line `runs 76 -> 76 summary 76 63 13 27 allowed 1 bad 0` (or `… allowed 0 bad 0`). Put the
   boot-pack run's stdout lines that differ, from both copies, in the report, and say whether they match the
   prediction of §0 item 3; a mismatch there is reported, not a stop.

Any other miss: undo and STOP, and list the differences tool by tool (the full stdout and stderr of every run that
differs, from the two scratchpad copies).

**Act 4 — commit, then the end-state run.** Push and verify after each commit.

- **Z2** `spec: documentation-only fixes of 2026-12-08, part 2 — the S-47 presence cue in FRAMEWORK, S-41's falsifier,
  the L2 banner's status, and three qualified reserved words` — `git add` the three files of act 2 (one command naming
  them), then `changed_paths.py --staged` (into a scratchpad file): exactly those three, then commit. `git show
  --stat`: those three and nothing else.

Then run the guard runner once more: its blob must equal the trial blob of act 3 step 3; if not, restore by rule 7 and
list the differences against the trial copy, commit nothing further except the report. If it equals the trial blob
and that blob is not `2e2b55c6…`:

- **Z3** `record: guard state after the documentation fixes of 2026-12-08, part 2` — `tools/audit/guard_state.json`.

If it equals `2e2b55c6…`, there is nothing to commit; restore nothing.

**Act 5 — the report**, `records/cc/reports/cc_report_documentation_fixes_part2_2026_12_08.md`, plain English: the
first checks; each commit and its `--stat`; the applier's report (per-file lines, checks, edit lines); act 3's
comparison line and the boot-pack stdout lines that moved, against the prediction; the end-state blob; and the
self-check: the Z2 diff of every file re-read against `docs/rules/self_check.md`, `docs/rules/conventions.md` (the
reserved words and American English) and `DEFECT_TYPES.md` read whole, each number with the tool that printed it, and
any uncertainty (#24; every comparison here is an exact equality). A finding outside the 8 edits is recorded in the
report for the Cowork side, not fixed. Stage it alone, subject `report: the documentation fixes of 2026-12-08, part 2`,
push, verify.

Your closing message says in short: which commits landed; whether the applier gave the three blobs; the comparison's
last line and whether the boot-pack lines matched the prediction; whether the end-state run equalled the trial; and,
on a stop, at which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register or tool, and no specification text beyond the 8 edits. It
regenerates nothing except the guard state. It does not `git add` `tools/audit/claude_md_finer_archive.json`.
