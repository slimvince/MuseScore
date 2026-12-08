# CC instruction — the working method's stage 1, resumed: land two Cowork files, bring one stale check artifact up to date, then do acts 3 to 8 of the first dispatch

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 2), model
> `claude-opus-5-5`. **Checked at the objects before handover:** commits `d599f6fbbf…` (A) and `f5a66a862e…` (B) were
> read from the loose git objects, each SHA-1 recomputed, and their trees compared with the start commit's: A adds
> exactly the 28 landing-set files and modifies the standing file, every blob as the first dispatch expected; B changes
> exactly the two frozen records, from `83db930c…`/`01bab0dd…` to `ff862cb0…`/`df2b361b…`. The Cowork side writes this
> file and never runs it. **Algorithm: none.** Nothing here changes the analysis.
> **If any expected result does not appear, stop at that step and report it.** On a stop, never undo a commit.

## 0. What this run does, in plain words

The first run (`records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`, landed in commit A)
stopped at its act 3, correctly: the check `tools/audit/gen_evidence_pin_membership.py --check` passed at the start
and failed in the baseline run. The cause is established, not guessed:

- That tool lists every ruling record in `records/cowork/rulings/` from the disk, on every run, by design (its own
  description: *"a ruling taken tomorrow from a generated document appears tomorrow"*).
- Its committed artifact `tools/audit/evidence_pin_membership.json` (blob `28e0d49da2d11f7e260f51a5e5763e780eeb177c`,
  unchanged since the start commit) lists 335 ruling records, the newest dated 2026-12-07.
- Four ruling records dated 2026-12-08 were written after the start commit's guard state was recorded (that guard state
  shows the check PASS with "ruling records read 335"). So the artifact is stale; the check is doing its job.
- What regenerating will change, worked out by applying the tool's own two derivation steps to the four records: the
  record list gains the four, the count goes from 335 to 339, and the list of documents *named in a ruling record but
  written by no tool* gains one entry,
  `cowork_retrospective_route_surface_2026_12_08.md`, named by
  `records/cowork/rulings/cowork_rulings_2026_12_08_retrospective_route_sitting.md`. No member, no pin, no stop
  changes: none of the four records names a tool as PINNED, and none names a generated document.

A stale derived artifact is fixed without a ruling (the user's standing rule of 2026-09-22). This run:

- **R1** commits this file and the overwritten `records/cowork/progress.md`;
- **R2** regenerates `tools/audit/evidence_pin_membership.json`, checks that the change is exactly the one above, and
  commits it;
- **then acts 3 to 8 of the first dispatch**, as written there, with the changes listed in §3 below.

## 1. Rules for every act

The first dispatch's §1 rules 1, 2, 3 and 5 apply unchanged. Rule 4 applies with one exception: **R2 runs
`tools/audit/gen_evidence_pin_membership.py` once in writing mode.** No other tool is run in a writing mode, and no
tool listed under `historical_records` in `tools/audit/guard_state.json` is run in any form.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. Then read the first dispatch,
   `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`, in full (acts 3 to 8 are
   carried out from its text). **`CLAUDE.md`** is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `f5a66a862efaaad5b222bf2f68dc914c959d6900` (**commit B**, this run's
   start commit). Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_working_method_stage1_resume_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start read:** exactly as the first dispatch's §2 check 5, with `<the start commit>` = commit B and
   the same expected sizes (`STATUS.md` 12,041, `DECISIONS.md` 120,603, `tools/audit/nongating_apparatus_rows.json`
   178,409).
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then each command in its own call, each printing the value given:
   - `git hash-object records/cowork/progress.md` prints `2fae6294a4aaa4e915ff67c65334fa1a5dc0b2ad` (listed as modified);
   - `git hash-object CLAUDE.md` prints `60d00376c00d133e2b673982aacf8f95e48f4093`;
   - `git hash-object records/cowork/handoff/cowork_rules_and_plan_in_force.md` prints
     `92c9db179a129f41ca57cfdb9051da0c2b684348`;
   - `git hash-object CLAUDE_core_draft_2026_12_08.md` prints `492f5d865de3d49648e2bbe3dcc98e6ac0132161`;
   - `git hash-object records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md` prints
     `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525`;
   - `git hash-object tools/audit/evidence_pin_membership.json` prints `28e0d49da2d11f7e260f51a5e5763e780eeb177c`;
   - `git hash-object tools/audit/gen_evidence_pin_membership.py` prints `2aeed1b36fda00423a59fc16251eaf09dc16b1cd`.
   - **STOP class:** any untracked or modified file under `records/cowork/`, `ratification_surfaces/`, `docs/rules/` or
     `records/cc/instructions/` other than `records/cowork/progress.md` (modified), this file (untracked), and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (untracked:
     not landed, not a stop); `CLAUDE.md` listed as modified; any tracked modification under `tools/`, with the first
     dispatch's exception for `tools/audit/claude_md_finer_archive.json` applied as written there.
   - **Listed, not landed, not a stop:** anything else. List it in the report.

## 3. The acts, in order

**Act R1 — land the two Cowork files.** `git add records/cowork/progress.md
records/cc/instructions/cc_instruction_working_method_stage1_resume_2026_12_08.md; echo "exit:$?"`. Then
`python tools/audit/changed_paths.py --staged > "<scratchpad>/paths_staged.txt" 2>&1; echo "exit:$?"`, read it: exactly
those two paths. Commit with the subject `record: progress.md and the stage-1 resume dispatch`. Push and verify.
`git show --stat`: `progress.md` modified, the dispatch added, nothing else. Record it as **commit R1**.

**Act R2 — bring the stale artifact up to date.**
1. `git cat-file -p 28e0d49da2d11f7e260f51a5e5763e780eeb177c > "<scratchpad>/epm_old.json"; echo "exit:$?"`.
2. `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/epm_write_out.txt" 2>&1; echo "exit:$?"`. Exit 0,
   and the output says `ruling records read 339` and `members 8 — pinned 6, UNRESOLVED 0`.
3. Copy the new artifact to the scratchpad (`git hash-object -w tools/audit/evidence_pin_membership.json`, then
   `git cat-file -p <hash> > "<scratchpad>/epm_new.json"`). Write a small script in the scratchpad that reads only the
   two scratchpad copies as JSON and checks that they are equal except for exactly these three differences:
   - `counts` → `ruling_records_read`: 335 → 339;
   - `ruling_records_read` (the list): the new list is the old list plus exactly these four, nothing removed:
     `records/cowork/rulings/cowork_rulings_2026_12_08_redesign_first_sitting.md`,
     `records/cowork/rulings/cowork_rulings_2026_12_08_retrospective_ratification_sitting.md`,
     `records/cowork/rulings/cowork_rulings_2026_12_08_retrospective_route_sitting.md`,
     `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`;
   - `named_in_a_ruling_record_but_not_generated` → `documents`: the old entries unchanged, plus exactly one new key
     `cowork_retrospective_route_surface_2026_12_08.md` whose value is
     `["records/cowork/rulings/cowork_rulings_2026_12_08_retrospective_route_sitting.md"]`.
   Any other difference: `git restore tools/audit/evidence_pin_membership.json; echo "exit:$?"` and STOP (commit R1
   stands).
4. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/epm_check.txt" 2>&1; echo "exit:$?"`:
   exit 0, first line `the evidence pin's class membership re-derives`.
5. `git commit -m "record: evidence pin membership re-derived to read the four ruling records of 2026-12-08" --
   tools/audit/evidence_pin_membership.json; echo "exit:$?"`. Push and verify; `git show --stat` lists that file only.
   Record it as **commit R2**.

**Then acts 3 to 8 of the first dispatch, in its order and with its text, with these changes only:**
- **Act 3:** the start values and `guard_start.json` stay as written there (the guard state of commit
  `19aa3b9897…`, blob `7687453b…`, run 78, passing 65, failing 13). One difference is expected and is listed, not a
  stop: the stdout of `tools/audit/gen_evidence_pin_membership.py --check` now says `ruling records read 339`. **A run
  that passed at the start and fails now is still a STOP.** `gen_filing_convention_application.py --check` failed at
  the start too; if it still fails, that is information, not a stop.
- **Act 5, the stop path:** the `git hash-object` values to verify are the ones in §2 check 6 above.
- **Act 6:** the commits it makes are named **commit C** and **commit D** as written there.
- **Act 8, the report:** also states this run's first checks, commits R1 and R2 with their `--stat`, R2's output and
  the script's result, and the two commits of the first run (A `d599f6fbbf555d875aa164e0431587d92f4a8082`, B
  `f5a66a862efaaad5b222bf2f68dc914c959d6900`).

Your closing message says in short: which commits landed, whether the swap was committed, and, if not, the list of
runs that could not be pointed (each with its tool and what it looks for in `CLAUDE.md`).

## 4. What this run does not do

It changes no specification and no analysis code. It edits no tool except the one path constant the first dispatch's
act 5 allows, and no data file or artifact except `tools/audit/evidence_pin_membership.json` (R2), `guard_state.json`
through the guard runner, and the files the swap moves. It does not decide what happens to a check that could not be
pointed; that goes back to the user.
