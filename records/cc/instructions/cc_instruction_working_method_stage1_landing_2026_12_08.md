# CC instruction — the working method's stage 1: land the Cowork files, restore two frozen records, then swap in the new `CLAUDE.md` and standing file if no check depends on the old ones

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`. **Checked at the objects before handover:** every commit, tree and blob hash below was read from
> the loose git objects (each SHA-1 recomputed) and every file blob was computed from the file on disk, the way
> `git hash-object` computes it (two control files reproduced their committed blobs exactly). The Cowork side writes
> this file and never runs it. **Algorithm: none.** Nothing here changes the analysis.
> **If any expected result does not appear, stop at that step and report it.** On a stop, never undo a commit.

## 0. What this run does, in plain words

The redesign of the working method (Ruling 1, answer "B", of
`records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`) replaces the long `CLAUDE.md`
with a short core and moves every section, unchanged, into `docs/rules/`. It also rewrites the standing file
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` as the present state only. The drafts are on disk, not in
git. This run:

- **(a)** commits every Cowork file not yet in git, in one commit;
- **(b)** puts two frozen records back to the content they had when their tools were retired, in one commit;
- **(c)** measures which live checks change their result when the two drafts replace the two files, and points each
  such check at the right `docs/rules` file where that is a one-line path change;
- **(d)** only if **every** changed check could be pointed: replaces `CLAUDE.md` and the standing file with the
  drafts, deleting the drafts; **otherwise it undoes the trial swap, stops, and reports the list**;
- **(e)** runs the live checks for the end state, commits that state, writes the report, and pushes.

**What the writer found before handover (a reading, not a result; your measurement in act 4 decides):** 25 of the 69
live check tools carry `CLAUDE.md` as a string literal (one of them, the shell read guard, only in test commands), and
some measure `CLAUDE.md` itself: `gen_claude_md_growth.py`, `gen_session_start_read_size.py`, and
`gen_governing_surface_split.py` with spans fixed by line number. A tool may also reach `CLAUDE.md` through a path held
in data (a decision's home), which a literal search cannot see; act 4 measures instead of guessing. A tool of that kind cannot be pointed by a path change, so a stop at act 5 is likely. A stop there is a
correct result of this run, not a failure: acts (a) and (b) still stand, and the list is what the next decision needs.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad and is read
   with the Read tool (the bash rules, now `docs/rules/bash_rules.md`; the same text as the section of `CLAUDE.md` you
   have loaded).
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities. Use
   `python tools/audit/changed_paths.py` instead of `git status` (the guard refuses `git status`). To copy a working-tree
   file into the scratchpad: `git hash-object -w <path>` and then `git cat-file -p <hash> > "<scratchpad>/<name>"`.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Do not run any tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Do not run any tool in a writing mode.
5. Every push is `git push origin master; echo "exit:$?"`, verified by reading `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` with the Read tool: both must hold the new commit.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. **`CLAUDE.md`** is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `19aa3b9897356ded8b822171537350ffd760f228` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start read**, for `STATUS.md` (expected 12,041 bytes), `DECISIONS.md` (120,603) and
   `tools/audit/nongating_apparatus_rows.json` (178,409), each command in its own call: `git rev-parse <the start
   commit>:<path>` and `git hash-object <path>` print the same blob; `git cat-file -s <that blob>` gives its size; the
   Grep tool in count mode with pattern `\r$` gives the lines ending in a carriage return; the size plus that count
   equals the expected value. All holding: the file is unchanged since the last sitting that read it, and is not read.
   Otherwise read it in full (`DECISIONS.md` in ranges of about 150 lines; of the gating file only
   `★_the_live_gating_answer` → `gating_ids`).
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then, for each file of the **landing set** below, `git hash-object <path>; echo "exit:$?"`
   must print the blob given. A file missing, listed with another status, or at another blob: STOP. **`docs/rules/` is
   a new directory, so the tool lists it as one untracked record, not 13** (git's `--untracked-files=normal`, stated in
   the tool's docstring); confirm with the Glob tool that `docs/rules/` holds exactly the 13 files below and nothing else.

   **The landing set: exactly these 29 files.** All untracked except the standing file, which is a tracked
   modification.

   | Path | Blob |
   |---|---|
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (modified) | `92c9db179a129f41ca57cfdb9051da0c2b684348` |
   | `ratification_surfaces/cowork_retrospective_route_surface_2026_12_08.md` | `16c8b902aa35aebae41fe8538d5994cb25b8c05c` |
   | `records/cowork/rulings/cowork_rulings_2026_12_08_retrospective_route_sitting.md` | `84c543621de1dba384b511c825446edd78f30c3a` |
   | `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_ninety.md` | `738941f80b185475f7c58e0f79e1052dfd70c806` |
   | `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_ninety_log.md` | `29dd6a6b2affca161ce99d29164d8beb3717da03` |
   | `cowork_detail_phase_retrospective_2026_12_08.md` | `0a2c20ccd5e66c458f379191a2a69c562fded754` |
   | `records/cowork/rulings/cowork_rulings_2026_12_08_retrospective_ratification_sitting.md` | `a56a533ef70930ccb9b6fd712de8a8bc8e607fe5` |
   | `records/cowork/rulings/cowork_rulings_2026_12_08_redesign_first_sitting.md` | `cae82a3f7182c637cfd9138b3e9f7bc18f1ac8cf` |
   | `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_ninety_one.md` | `b73f0947deceaec37eca2da86b748581faf019c9` |
   | `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_ninety_one_log.md` | `f47fcb9fa5db7bf8ad68f300714cd532e2d7a18d` |
   | `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md` | `fb06db06da019da2dbb1c047a3779103a8070c96` |
   | `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md` | `13bba5a5e721f6877ec5f6dabaaf06e43fe5b6b5` |
   | `docs/rules/autonomous_operation.md` | `8b9ad88864a6542d2a43b98b8eb6b1115d563e33` |
   | `docs/rules/bash_rules.md` | `f900b6ea4dc6804e99ed90866bb04d7fc427dfec` |
   | `docs/rules/build_and_test.md` | `81178dc52e78f5e31c770ae34bfb334ed9d38dd2` |
   | `docs/rules/conventions.md` | `f6981483dc3a35cbd6d05c22e15a2cf39bcec997` |
   | `docs/rules/decisions_register.md` | `153a49b1bb36370714cb090dffab4d38e76d5be6` |
   | `docs/rules/gate_and_preset_policy.md` | `744272343154916217b540e43788c8396782b867` |
   | `docs/rules/guiding_principles.md` | `c7068b95b72906bb23f58f37f8353683d9a36504` |
   | `docs/rules/local_patches.md` | `53417e71b17cacb112713862927a8eb305711c26` |
   | `docs/rules/open_items_register.md` | `3e9270b54fb2647327733f55aa63b6d8165c8480` |
   | `docs/rules/project_context.md` | `7064fc11b52aaca00564b7629089b14ffe2869ca` |
   | `docs/rules/score_corpora.md` | `e16b922768601d525b60ee27f28afa948c1301d1` |
   | `docs/rules/scoring_model_rules.md` | `b0d8de40e876aead1d9d70c2f33cfc0d6b3036bf` |
   | `docs/rules/self_check.md` | `121af98c5bdb77e0920f28a123e7af7cf65ca861` |
   | `CLAUDE_core_draft_2026_12_08.md` | `492f5d865de3d49648e2bbe3dcc98e6ac0132161` |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md` | `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525` |
   | `records/cowork/progress.md` | no expected value; record it |
   | this file | no expected value (pinned at check 4) |

   Also: `git hash-object CLAUDE.md` must print `60d00376c00d133e2b673982aacf8f95e48f4093` (equal to the start commit's).
   - **STOP class:** any other untracked or modified file under `records/cowork/`, `ratification_surfaces/`,
     `docs/rules/` or `records/cc/instructions/` (except
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`, untracked: not
     landed, not a stop); `CLAUDE.md` listed as modified; any tracked modification under `tools/`, except
     `tools/audit/claude_md_finer_archive.json`, which is not a modification if `git hash-object` on it prints
     `1df4f20771b6782cbb965c293db4d445bc7ec892` and `git rev-parse <the start commit>:tools/audit/claude_md_finer_archive.json`
     prints the same (otherwise STOP).
   - **Listed, not landed, not a stop:** anything else (the previous run found untracked paths under
     `scratch_artifacts/`, `Claude outputs/`, `Codex research inventory/`, `docs/research_papers/`,
     `external resarch summary/`, `tools/audit/derivation_exemplars/`, and `tools/audit/changed_paths_establishment.json`).
     List them in the report.

## 3. The acts, in order

**Act 1 — (a) land the Cowork files.** `git add` each path of the landing set by name (several per call is fine).
Then `python tools/audit/changed_paths.py --staged > "<scratchpad>/paths_staged.txt" 2>&1; echo "exit:$?"` and read
it: the staged set must be exactly the landing set (29 paths), and nothing else. Commit with the subject `record: land the Cowork files of 2026-12-08
(entries 1590 and 1591, the working-method redesign's stage-1 drafts, progress.md)`. Push and verify.
`git show --stat <the new commit> > "<scratchpad>/act1_stat.txt"; echo "exit:$?"`: exactly the landing set, the
standing file as modified, the rest as added. Otherwise STOP. Record the commit as **commit A**.

**Act 2 — (b) restore the two frozen records** (the retrospective's P-1, ratified;
`cowork_detail_phase_retrospective_2026_12_08.md` §2). `tools/audit/guard_state.json` lists both tools under
`historical_records` and says their artifacts are *"PRESERVED exactly as the wave that produced it wrote it"*; commits
`9e26a33a3ce8f4504248af0a3e0065211c509666` (both files) and `e10ac4ac635ad64f9a44d3567c1180dff4f69b60` (the second
file) regenerated them afterwards. Each command in its own call, each printing the value given, otherwise STOP:

| Command | `tools/audit/l3_outgoing_population.json` | `tools/audit/per_session_reading.json` |
|---|---|---|
| `git rev-parse <commit A>:<path>` | `83db930c3081038743eab95047cc2912926b9adc` | `01bab0dd9395cbbb632f70f84aa30529238e5f0d` |
| `git rev-parse f163efee3e81f204b22abcc5fb696eeae3707ca3:<path>` (the parent of `9e26a33a3c…`) | `ff862cb0fe4e426c352cd5d24119dc5c1e480f4f` | `df2b361b18aa09eaa5ed6c3f34008628cd39feb5` |
| `git rev-parse 110383e4b0a3b6f5042625cd599093e652b5d7d5:<path>` (a commit whose `guard_state.json` lists both tools under `historical_records`) | `ff862cb0fe4e426c352cd5d24119dc5c1e480f4f` | `df2b361b18aa09eaa5ed6c3f34008628cd39feb5` |

Then `git checkout 110383e4b0a3b6f5042625cd599093e652b5d7d5 -- tools/audit/l3_outgoing_population.json
tools/audit/per_session_reading.json; echo "exit:$?"`, and `git hash-object` on each prints `ff862cb0…` and
`df2b361b…` (full values above). Commit with
`git commit -m "<subject>" -- tools/audit/l3_outgoing_population.json tools/audit/per_session_reading.json; echo "exit:$?"`,
subject `record: P-1, the two frozen records restored to their content at their tools' retirement`. Push and verify;
`git show --stat` lists those two files only. Record it as **commit B**.

*Writer's check, for your information:* no live check reads either file (a search of all 69 live check tools for the
two file names found only dispatch names in comments). So act 3 should show no change from this act.

**Act 3 — the baseline run (B1).** `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_b1_out.txt" 2>&1;
echo "exit:$?"`. Copy the result to the scratchpad with `git hash-object -w tools/audit/guard_state.json` and
`git cat-file -p <hash> > "<scratchpad>/guard_b1.json"`, then `git restore tools/audit/guard_state.json; echo "exit:$?"`.
Also `git cat-file -p 7687453b56dab0952b2927ead06d39b03b08597c > "<scratchpad>/guard_start.json"` (the start commit's
`guard_state.json`). Write a small comparison script in the scratchpad (it reads only scratchpad copies) that, for each
run keyed by tool and arguments, compares `exit_code`, `verdict`, `stdout` and `stderr`, and compares `summary` and
`the_population` → `unclassified_candidates`. Start values: run 78, passing 65, failing 13. **A run that passed at the
start and fails in B1: STOP** (commits A and B stand). Any other difference: list it in the report, not a stop.

**Act 4 — the trial swap (B2), nothing committed.** Each command in its own call:
`git mv -f CLAUDE_core_draft_2026_12_08.md CLAUDE.md; echo "exit:$?"` and
`git mv -f records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md records/cowork/handoff/cowork_rules_and_plan_in_force.md; echo "exit:$?"`.
`git hash-object CLAUDE.md` prints `492f5d865de3d49648e2bbe3dcc98e6ac0132161` and `git hash-object
records/cowork/handoff/cowork_rules_and_plan_in_force.md` prints `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525`; otherwise
undo as act 5's stop path says and STOP. (The `CLAUDE.md` in your context stays as loaded; that is expected.) Run the
guard runner again into `guard_b2_out.txt`, copy to `guard_b2.json` the same way, restore `guard_state.json`. Compare
B1 with B2 with your script. **D** is the set of runs whose `exit_code`, `verdict`, `stdout` or `stderr` differ.

Also, with the Grep tool (files-with-matches mode), search `tools/`, `hooks/`, `.claude/` and `reading_pass/tools/`
for `CLAUDE\.md` and, separately, for `cowork_rules_and_plan_in_force`. Put both file lists in the report. They are
information only; only D is acted on.

**Act 5 — point what can be pointed.** If D is empty, go to act 6. Otherwise, for each run in D, read the tool's source
only as far as needed to find where it opens `CLAUDE.md` or the standing file. The tool **can be pointed** only if all
three hold:
1. it opens the working-tree `CLAUDE.md` through one path constant on one line (not a git revision, not a path taken
   from a data file);
2. every heading or quoted string it looks for in that file occurs, by the Grep tool in fixed-string mode, in exactly
   one file of `docs/rules/`, the same file for all of them;
3. after changing only that constant's value to that `docs/rules/<file>.md` path, running the tool alone with its
   guard arguments (output to the scratchpad) gives the same exit code as in B1, and every stdout line that differs
   from B1 contains `CLAUDE.md` or `docs/rules/`.

A tool that fails any of the three is **not pointable**: `git restore <tool>; echo "exit:$?"` at once. A run in D
because of the standing file is not pointable (its content is the point of the change). Do not edit anything else in a
tool, and do not edit any data file or artifact.

- **If every run in D was pointed:** go to act 6.
- **If any run in D is not pointable — the stop path:** undo everything uncommitted:
  `git restore --source=HEAD --staged --worktree CLAUDE.md CLAUDE_core_draft_2026_12_08.md records/cowork/handoff/cowork_rules_and_plan_in_force.md records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md; echo "exit:$?"`,
  and `git restore --source=HEAD --staged --worktree <tool>` for every tool you pointed. Verify with `git hash-object`:
  `CLAUDE.md` `60d00376c00d133e2b673982aacf8f95e48f4093`; the standing file `92c9db179a129f41ca57cfdb9051da0c2b684348`;
  the two drafts `492f5d86…` and `b50c2d9f…` (full values in §2); and `changed_paths.py` shows no tracked modification
  beyond those of §2 check 6. Then skip act 6, do act 7, and write the report with the D list (act 8).

**Act 6 — (d) the swap, committed.** Only when every run in D was pointed (or D is empty).
- If any tool was pointed: `git commit -m "tools: point the checks that read CLAUDE.md by section at docs/rules" -- <each
  pointed tool>; echo "exit:$?"`. Push, verify; `git show --stat` lists exactly those tools. Record it as **commit C**.
- `git commit -m "rules: CLAUDE.md becomes the core and the standing file the present state (redesign stage 1, R1 and R2)"
  -- CLAUDE.md CLAUDE_core_draft_2026_12_08.md records/cowork/handoff/cowork_rules_and_plan_in_force.md
  records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md; echo "exit:$?"`. Push, verify.
  `git rev-parse <new commit>:CLAUDE.md` prints `492f5d865de3d49648e2bbe3dcc98e6ac0132161`;
  `git rev-parse <new commit>:records/cowork/handoff/cowork_rules_and_plan_in_force.md` prints
  `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525`; `git show --stat` shows those two modified and the two drafts deleted,
  nothing else. Record it as **commit D**.

**Act 7 — (e) the end-state run.** Run the guard runner into `guard_end_out.txt` and copy it to `guard_end.json` as in
act 3. Compare with B1. It holds when every run has B1's exit code and verdict, and every stdout difference is one
act 5 accepted (on the stop path: no difference at all). **If it holds:** `git commit -m "record: guard state after the
working-method stage-1 run" -- tools/audit/guard_state.json; echo "exit:$?"`, push, verify. **If not:**
`git restore tools/audit/guard_state.json`, report the differences tool by tool, and commit nothing further except the
report.

**Act 8 — the report**, `records/cc/reports/cc_report_working_method_stage1_landing_2026_12_08.md`, plain English,
stating: the start time and the start commit; the pin hash; the session-start read result; the path enumeration (what
was landed, what was listed and not landed); each commit's hash and its `--stat`; act 2's values; B1 against the start
(the summary and any difference); D, and for each run in D the tool, the line where it opens the file, what it looks
for, and pointed or not pointed with the reason (the condition that failed); the two Grep file lists of act 4; act 7's
result; the self-check (the diff of every tool you edited, re-read against `docs/rules/self_check.md`). Stage it alone,
subject `report: the working method's stage-1 run`, push, verify.

Your closing message says the same in short: which commits landed, whether the swap was committed, and, if not, the
list of runs that could not be pointed.

## 4. What this run does not do

It changes no specification and no analysis code. It runs no historical-record tool and no tool in a writing mode. It
edits no tool except the one path constant act 5 allows, and no data file or artifact except `guard_state.json`
through the guard runner and the two files act 2 restores. It does not decide what happens to a check that could not
be pointed; that goes back to the user.
