# CC instruction — landing of the redesign's R6 and R8 and the rulings log, 2026-12-08

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, for Claude Code on Sonnet (a mechanical run, R8 of the redesign). **Checked before handover:** the
> three fixed blobs in §2 were recomputed from the files on disk, staged back after the Cowork side committed them. The Cowork side writes
> this file and never runs it. **Algorithm: none.** Nothing here changes a specification, a tool or analysis code.
> **If any expected result does not appear, stop at that step and report it.** On a stop, never undo a commit.

## 0. What this run does, in plain words

1. Lands four Cowork files in one commit: `records/cowork/progress.md` and
   `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (both modified), `records/cowork/rulings/cowork_rulings_log.md`
   and this file (both new).
2. Runs the guard runner once as an observation, compares the result with the guard state at the start commit,
   restores the guard state, and reports every difference. **It commits no guard state.** The rulings log is the first
   new file under `records/cowork/rulings/` since the start commit; a tool that reads that folder may show it.
3. Writes the report and lands it.

## 1. Rules for every act

Rules 1 to 5 of §1 of `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md`
apply, rule 7 of §1 of `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fourth_run_2026_12_08.md`
(restoring `guard_state.json`) applies, and rule 8 of
`records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fifth_run_2026_12_08.md` applies. Read the
three sections with the Read tool before act 1. There are no specification edits in this run, so no undo command is
needed; if a step says STOP, write the report (act 3) and push it.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. `CLAUDE.md` is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `11375e9300f998adcb8ce4840329cca2029d194f` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_redesign_r6_r8_landing_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object` on each path below, each in its own call:

   | Path | Blob | Status in `changed_paths.py` |
   |---|---|---|
   | `records/cowork/progress.md` | `a336b26896458da896f7fcc4d90715eba7af9ad7` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `ba66b8aab476cb0e9a7a746decf5a0f696fb543f` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `d65feb486c7eba2f0db7a6f467744bdd0f2ee247` | untracked |
   | `tools/audit/guard_state.json` | `423342ad` followed by the rest of its hash as `git rev-parse HEAD:tools/audit/guard_state.json` prints it | unchanged |

   For the last row, run `git rev-parse HEAD:tools/audit/guard_state.json; echo "exit:$?"` and check that it begins
   `423342ad`; record the full hash as **the base blob**.
   - **STOP class:** any tracked modification other than `progress.md`, the standing file and the permitted archive
     file `tools/audit/claude_md_finer_archive.json`; a blob above that differs.
   - **Listed, not landed, not a stop:** any other untracked file. Give their count in the report.

## 3. The acts, in order

**Act 1 — land the four Cowork files.** Stage exactly `records/cowork/progress.md`,
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`, `records/cowork/rulings/cowork_rulings_log.md` and this
file. `changed_paths.py --staged` (into a scratchpad file): exactly those four. Commit, subject `record: progress.md,
the standing file with the redesign's R6 and R8, the rulings log, and their landing dispatch of 2026-12-08`. Push and
verify. `git show --stat`: the two records modified, the other two added, nothing else. **Commit Z1.**

**Act 2 — the guard observation (nothing committed).**

1. Write with the Write tool, exactly, `<scratchpad>/cmp_df.py`: the script of act 3 step 1 of
   `records/cc/instructions/cc_instruction_documentation_fixes_2026_12_08.md`, copied from that file with the Read
   tool. `git hash-object "<scratchpad>/cmp_df.py"` must print `36ce30c4783c19078f3487013676aeefad0487fd` (otherwise
   STOP).
2. `git cat-file -p <the base blob> > "<scratchpad>/guard_base.json"; echo "exit:$?"`.
3. Run the guard runner (`python tools/audit/gen_guard_state.py > "<scratchpad>/guard_o_out.txt" 2>&1; echo
   "exit:$?"`). Copy the result to `<scratchpad>/guard_o.json` (`git hash-object -w`, then `git cat-file -p`), record
   its blob, then restore `guard_state.json` by rule 7, and confirm with `changed_paths.py` (into a scratchpad file)
   that no tracked modification is left but the permitted archive file.
4. `python "<scratchpad>/cmp_df.py" "<scratchpad>/guard_base.json" "<scratchpad>/guard_o.json"; echo "exit:$?"`.
   **Whatever it prints is reported, not a stop**: its exit code and every line; and for every run it marks BAD or
   ALLOWED, the full stdout and stderr of that run from both copies. If the observation blob equals the base blob, say
   so; there is then nothing to list.

**Act 3 — the report**, `records/cc/reports/cc_report_redesign_r6_r8_landing_2026_12_08.md`, plain English: the first
checks; Z1 and its `--stat`; the untracked count; act 2's blobs, comparison output and the runs that differ; and the
self-check: the Z1 diff re-read against `docs/rules/self_check.md`, each number with the tool that printed it, and any
uncertainty (#24; every comparison here is an exact equality). A finding is recorded in the report for the Cowork side,
not fixed. Stage it alone, subject `report: the landing of the redesign's R6 and R8, 2026-12-08`, push, verify.

Your closing message says in short: whether Z1 landed; the comparison's last line and which runs differed; and, on a
stop, at which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register, tool or specification text. It regenerates nothing and commits no
guard state. It does not `git add` `tools/audit/claude_md_finer_archive.json`.
