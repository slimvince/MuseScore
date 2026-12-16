# CC instruction — the audit's rules landing run: this step's records landed, the five rules of how the audit is run written into `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2 by the established applier, what that makes stale regenerated, and guard runs at the start and the end

> Written 2026-12-16 by the Cowork session started 12:22 (Stockholm) on `records/cowork/progress.md` ("Next", item 2),
> model `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a landing and one run
> of the established applier, every result predicted below (the rulings log, 2026-12-16, 01:39, question 3). Every
> subagent of this run, if any, runs on the session's model. Modeled on
> `records/cc/instructions/cc_instruction_audit_portion1_run_2026_12_16.md` (its rules and first checks) and on
> `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md` (its acts 4 and 5a), both of which ran
> and were verified at the objects.
>
> **What it is for.** The surface `ratification_surfaces/cowork_audit_rules_wordings_surface_2026_12_16.md` was ruled
> 2026-12-16, 13:07, *as recommended* (the rulings log, two entries): (1) A, the mixed outside unit stays in the first
> portion, so `tools/audit/specaudit/portion1_rows.csv` stands as committed; (2) A, the five rules of how the audit is
> run are adopted as worded. This run (a) lands the step's records, (b) applies the edit list
> `records/cowork/edit_lists/edit_list_audit_rules_2026_12_16.md` to `PHASE_CONSTRAINTS_AND_STOP_RULES.md`, (c)
> regenerates and commits whatever that application makes stale (the user's ruling 2 of 2026-12-02, 23:50), and (d)
> runs the guard runner at the start and the end.
>
> **Expectations, written before the run** (a surprise is a STOP unless the step says otherwise):
> - every file of §2 check 7 at the blob its table gives [checked: `git hash-object` on the device after landing];
> - the evidence-pin check exits 0 after act 1 [checked: the fresh reader ran `--check` on the start commit's
>   `tools/` and `records/cowork/rulings/` with the new rulings log swapped in: exit 0, the same first line, 8 members,
>   6 pinned, 0 unresolved];
> - the applier on a copy and on the working tree: exit 0, outcome `applied`, C1 to C4 `true`, 14 edits each found
>   once, at lines 95, 147, 149, 152, 156, 161, 162, 163, 164, 168, 171, 185, 188 and 208, `combined` empty, and
>   `PHASE_CONSTRAINTS_AND_STOP_RULES.md` going from `6bc08ed1f58399a4b9e4235a7da4c6c526bf2dfb` to
>   `0e301ee08d83546f5c913c422c83b841c2348009` [checked: the writer's dry run on a clone, below];
> - no guard newly failing after the application [reading: no guard is known to read §2 of that file; if one moves,
>   act 3 regenerates it];
> - the guard run at the end has the same run, passing and failing counts as the one at the start [reading: so it
>   did in the last three runs].
>
> **Checked before handover by the writer** [checked], on a clone of the central repository at the start commit
> `8448d7d714…` (Linux, Python 3.14), files compared as git blobs: the edit list run by
> `tools/audit/stretch_verify/apply_edit_list.py` (blob `03821fa3e2…` at the start commit) on a copy of
> `PHASE_CONSTRAINTS_AND_STOP_RULES.md` gave the expectation above; every blob of §2 check 7's first table is the blob
> of the file landed on the device. Not reproduced (only the run gives them): the guard runs, the evidence-pin check,
> and whether any guard moves.
>
>
> **Checked 2026-12-16 by a fresh reader that wrote none of this file** (a subagent of the writing session, given this
> file, the files it lands, the two dispatches it is modeled on and a clone at the start commit). It reproduced every
> blob of §2 check 7 and the count of 15 files (12 created), the applier's dry run (outcome, lines and final blob), and
> the evidence-pin check with the new rulings log; it found the order of acts sound and every tool it runs present and
> outside `historical_records`. **No finding of the first kind.** Of the second kind, corrected: the edit list's
> carriage returns are now checked beside the target's; the new folder's single record in `changed_paths.py` is said;
> a scratchpad copy no act used is dropped from act 0; a stray period in the edit list's H4 is corrected (so its blob
> changed, and check 4 and the table carry the new one). **Changes after the check, not seen by any reader:** those
> corrections, and this record.
>
> The Cowork side writes this file and never runs it, and does not touch it or any file it names while the run is
> going. **Algorithm: none.** Records, and one edit list of governance text; no analysis code, specification, test,
> golden, tool or measured value of the analysis changes.
> **If any expected result does not appear, stop at that step and report it, unless the step itself says what to do
> instead.** On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start and keeps its result. Restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's 15 files in one commit, this file among them. Then checks the evidence pin.
3. **Act 2.** Applies the edit list to a copy, then to the working tree, and commits the one changed file.
4. **Act 3.** Finds any guard the application made newly fail, regenerates its artifact, and commits it (none
   expected).
5. **Act 4.** Runs the guard runner again and compares it with act 0. Restores `guard_state.json`; commits nothing.
6. **Act 5.** Writes the report, with the self-check, and lands it.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities. That means no
   `git grep` either, and no `cat` or `ls` of a scratchpad file: the repository's shell hook refuses it. Use
   `python tools/audit/changed_paths.py` instead of `git status`, in every form.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout; if it runs past that and the shell moves it to the background, let
   it finish and report that. Never run a tool that `tools/audit/guard_state.json` lists under `historical_records`,
   in any form. Run a tool in writing form only where an act names that form. Edit no file except as an act says.
5. Every push is `git push origin master; echo "exit:$?"`. Verify it by reading `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` with the Read tool: both must hold the new commit.
6. **Restoring `guard_state.json`**, wherever an act says so, is two calls:
   - `git cat-file -p HEAD:tools/audit/guard_state.json > tools/audit/guard_state.json; echo "exit:$?"`;
   - `git add tools/audit/guard_state.json; echo "exit:$?"`.

   Confirm with the Grep tool that the file has no line ending in a carriage return, and with `changed_paths.py` that
   it is not listed. Never `git restore` it.
7. Never stage any of these:
   - `tools/audit/claude_md_finer_archive.json`;
   - `tools/audit/changed_paths_establishment.json`;
   - the untracked `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`;
   - the untracked `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`;
   - anything under a `__pycache__/` folder, or under `scratch_artifacts/` or `docs/research_papers/`.
8. **The scripts** `records/cowork/audit_sizing/scripts/cmp_guard.py` and the applier are used where they stand, run
   with `python -I` from the repository's top folder; each is checked once, by its blob, in §2 check 7. **Do not run
   `records/cowork/audit_withholding/withholding_check.py`**: this run lands it and does not use it.

**Four orders from `cowork_audit_protocol.md`, carried because this run does not read it:**
- (i) this file and the edit list are pinned with `git hash-object -w` (§2 check 4), and read from those pins if read
  again;
- (ii) the report's self-check covers all five items: the guiding principles touched, and conformance; the conventions
  (American English, no self-invented labels, music-theory words in their musical sense only); every number cited to
  its object; the file-tools rule; the uncertainty of each comparison (#24);
- (iii) every number in the report is read at its object in this session with the command named, never copied from
  this file;
- (iv) this file's banner records its check (§2 check 0).

## 2. First checks, before any act

0. **The check of this file.** Read its banner. It must record a check by a fresh reader that wrote none of this file,
   and say which changes, if any, came after that check. Otherwise STOP, before any other act.
1. **This file** is your first tool call, read alone. `CLAUDE.md` is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`. Its date (`YYYY-MM-DD`) is **the run's date**.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`. `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `8448d7d714fc689ff810f8ea1862d6492d0da672`, which is **the start
   commit**. Otherwise STOP.
4. **The pins:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_audit_rules_landing_run_2026_12_16.md; echo "exit:$?"`
   and `git hash-object -w records/cowork/edit_lists/edit_list_audit_rules_2026_12_16.md; echo "exit:$?"`. Record
   both; the second must be `91bfeb10c8f18cb1545bf5209e63a96ec1e1f832`, the first has no expected value.
5. **The two standing checks**, each in its own call:
   - `python tools/audit/size_cap_check.py; echo "exit:$?"`;
   - `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`.

   Each must exit 0; otherwise STOP and report its whole output.
6. **The session-start values.** For each of `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call:
   - `git rev-parse 8448d7d714:<path>` and `git hash-object <path>` must print the same blob;
   - `git cat-file -s <that blob>` gives its size;
   - the Grep tool, with `output_mode` "count" and the pattern `\r$`, gives the lines ending in a carriage return.

   The size plus that count must equal 12041, 122453 and 178752 respectively. If all hold, none is read. Otherwise read
   the one that differs in full and report it; that is not a STOP.
7. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list. In the table, `aw/` stands for
   `records/cowork/audit_withholding/`; write the full path in every command.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cowork/progress.md` | `82a09803d3aba1f483e211555f036c6a4ae3fff7` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `ab4dcb32bf589531c9c8885e0303dd20f4829030` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `3ffcb1b7c61e421dc6bf64bccbb2ccde0cfeb96f` | modified |
   | `ratification_surfaces/cowork_audit_rules_wordings_surface_2026_12_16.md` | `74fca28bd7cf393825f5510de6477d5f5a3bc25e` | untracked |
   | `records/cowork/edit_lists/edit_list_audit_rules_2026_12_16.md` | `91bfeb10c8f18cb1545bf5209e63a96ec1e1f832` | untracked |
   | `aw/withholding_check.py` | `3a4b9fb0fe9ba12a14acc1766a5a1f6eea9a6f89` | untracked |
   | `aw/withholding_requirements.tsv` | `062171f82b8fd0031fa1ff719dd2294572110386` | untracked |
   | `aw/withholding_check_established_2026_12_16.md` | `bb643295293c702e1a5ff46b65ebcc6a9b553b88` | untracked |
   | `aw/hand/constructed_dispatch.md` | `64c846afeba2a7a95a51b2d25ad902ed2c073ae0` | untracked |
   | `aw/hand/empty_dispatch.md` | `9d9faba8fb10858a7fb3c9815e713544c01802cc` | untracked |
   | `aw/hand/expected_first_round_constructed.txt` | `11c8113ff18b9a5a623bf7aab0a1e1fb0ab5c71d` | untracked |
   | `aw/hand/expected_second_round.txt` | `987560574d2c8ae9a1838353789de3504228b20c` | untracked |
   | `aw/hand/forms_dispatch.md` | `a4b44a9979f0fb8eff2b5f7a745894c19ee7ff88` | untracked |
   | `aw/hand/two_markers_dispatch.md` | `63f4cb93b4f8ae5a07c0725567de805c1f66dc17` | untracked |
   | `records/cc/instructions/cc_instruction_audit_rules_landing_run_2026_12_16.md` (this file) | the pin of check 4 | untracked |

   Also, each in its own call: `git rev-parse 8448d7d714:<path>` and `git hash-object <path>` both print the blob
   shown, and `changed_paths.py` does not list the path:

   | Path | Blob at the start commit and on disk |
   |---|---|
   | `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (the edit list's target) | `6bc08ed1f58399a4b9e4235a7da4c6c526bf2dfb` |
   | `tools/audit/stretch_verify/apply_edit_list.py` | `03821fa3e2b5da524c17707bf609aa3dbe1fa69f` |
   | `records/cowork/audit_sizing/scripts/cmp_guard.py` | `ee0d0089cc41b0085657d42c91c9d65b3c664eff` |
   | `tools/audit/guard_state.json` | `7f520974fb0a98e9a114ea143fd82ad224be352c` |
   | `tools/audit/evidence_pin_membership.json` | `1c0f9fd7608db138b15a68ab3c7f92d53229697b` |

   With the Grep tool, `output_mode` "count", the pattern `\r$` on `PHASE_CONSTRAINTS_AND_STOP_RULES.md` and on
   `records/cowork/edit_lists/edit_list_audit_rules_2026_12_16.md` must give 0 for each (the applier refuses a carriage
   return, and `git hash-object` alone would not show one, since `.gitattributes` normalizes line ends).
   `changed_paths.py` lists the new folder `records/cowork/audit_withholding/` as one record, not as its nine files;
   their blobs are checked one by one above.

   - **STOP class:**
     - any tracked modification other than the *modified* rows of the first table and
       `tools/audit/claude_md_finer_archive.json`;
     - that archive file at a blob other than `1df4f20771b6782cbb965c293db4d445bc7ec892`;
     - any blob above that differs;
     - any untracked file under `records/cowork/`, `records/cc/reports/`, `ratification_surfaces/`, `reading_pass/`,
       `open_items/`, `decisions/` or `tools/audit/` that is not in the first table, other than a file under a
       `__pycache__/` folder, the four report files git ignores (below) and the `.mscx` file of rule 7;
     - any untracked file under `records/cc/instructions/` other than this file and the `-1.md` file of rule 7.
   - **Listed, not landed, not a STOP:** `records/cc/reports/cc_e2d_architecture_review_report.md`,
     `cc_e2d_investigation_report.md`, `cc_e2d_v3c_investigation_report.md` and `cc_foundation_stage0_report.md`, if
     `changed_paths.py` lists them at all; and every other untracked path (under `scratch_artifacts/`,
     `Claude outputs/`, `Codex research inventory/`, `docs/research_papers/`, `external resarch summary/`, and
     elsewhere). Report their number; it has no expected value (the last run left 412).
8. **Python.** `python -c "import sys; print(sys.version)"; echo "exit:$?"`. Report the version.

## 3. The acts, in order

**Act 0 — the guard run at the start (nothing committed).**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_s_out.txt" 2>&1; echo "exit:$?"`: exit 0. Copy the
   result to `<scratchpad>/guard_s.json`: first `git hash-object -w tools/audit/guard_state.json`, then
   `git cat-file -p <that hash> > "<scratchpad>/guard_s.json"`. Record that hash as **the start-run blob**. Then
   restore `guard_state.json` by rule 6. Read its `summary` with the Grep tool and report it.
2. **R-9's condition.** With the Grep tool on `<scratchpad>/guard_s.json`, find the runs of
   `tools/audit/gen_status_batch_bound.py` and `tools/audit/gen_evidence_pin_membership.py`. Each must have
   `"exit_code": 0`. Otherwise STOP before act 1, and report each such run's whole output.

**Act 1 — land the Cowork side's files, then check the evidence pin.**

1. Stage exactly the 15 paths of the first table in §2 check 7, each file by its own full path (never a folder), in
   one `git add` naming them all. Then
   `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`, read: exactly
   those 15. Commit with the subject
   `record: the Cowork side's files of the audit rules step: progress file, standing file, rulings log of 2026-12-16 13:07, the rules-wordings surface, the edit list, the withholding script with its hand check, and this dispatch`.
   Push and verify. Put `git show --stat --summary HEAD` into a scratchpad file: 15 files, of them 12 with a
   `create mode` line, nothing else. **Commit Z1.**
2. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
   **expected exit 0**, the output's first line `the evidence pin's class membership re-derives`. Exit 2: STOP.
   Exit 0: commit nothing.
3. **Only on exit 1** (not expected; report it): run the writing form once,
   `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_write.txt" 2>&1; echo "exit:$?"`. Then run
   `--check` again into `<scratchpad>/pin_check2.txt`: it must exit 0, with the same first line; otherwise STOP.
   Read `git diff -- tools/audit/evidence_pin_membership.json` (into a scratchpad file) and report every added and
   removed line; a moved line not caused by a path Z1 added or modified is a STOP. Stage that file alone;
   `changed_paths.py --staged` must list it alone. Commit with the subject
   `record: evidence_pin_membership.json regenerated after the records of the audit rules step entered the tree in <Z1's short hash>`.
   Push and verify. **Commit Z1b.**

**Act 2 — apply the edit list.** The edit list's edits are not read as prose by you; you report what the applier did.

1. **To a copy.** Copy `PHASE_CONSTRAINTS_AND_STOP_RULES.md` from the working tree to
   `<scratchpad>/run/R/PHASE_CONSTRAINTS_AND_STOP_RULES.md`; its `git hash-object` must print
   `6bc08ed1f58399a4b9e4235a7da4c6c526bf2dfb`. Then
   `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_audit_rules_2026_12_16.md "<scratchpad>/run/R" "<scratchpad>/run/copy_report.json" > "<scratchpad>/run/copy_out.txt" 2>&1; echo "exit:$?"`.
   Expected: exit 0; outcome `applied`; C1 to C4 `true`; 14 edits, each with `occurrences` 1, at the lines the banner
   gives, in that order; `combined` empty; one file changed; the copy's `git hash-object` printing
   `0e301ee08d83546f5c913c422c83b841c2348009`. Anything else: STOP; the working tree is not touched.
2. **To the working tree**, from the repository's top folder:
   `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_audit_rules_2026_12_16.md . "<scratchpad>/run/apply_report.json" > "<scratchpad>/run/apply_out.txt" 2>&1; echo "exit:$?"`.
   Expected: as step 1, and `git hash-object PHASE_CONSTRAINTS_AND_STOP_RULES.md` printing `0e301ee08d…` in full.
3. **Whatever step 2's exit code**, `changed_paths.py` again: after exit 0, the one tracked modification besides
   `claude_md_finer_archive.json` is `PHASE_CONSTRAINTS_AND_STOP_RULES.md`; after exit 2, it is not listed. List every
   untracked path ending `.apply_edit_list.tmp`: none after exit 0; after exit 2, report each and restore nothing.
   Anything other than expected in steps 1 to 3: STOP.
4. **The diff, for the report.** `git diff HEAD -- PHASE_CONSTRAINTS_AND_STOP_RULES.md > "<scratchpad>/run/apply_diff.txt"; echo "exit:$?"`;
   read it whole and write its added and removed lines into the report (not compared with anything; not a STOP).
5. Stage `PHASE_CONSTRAINTS_AND_STOP_RULES.md` alone; `changed_paths.py --staged` lists it alone. Commit with the
   subject
   `record: the audit's five rules of how it is run written into PHASE_CONSTRAINTS_AND_STOP_RULES.md §2.2, rows P-1 to P-3 of its §3 answered, P-4 kept pending (rulings of 2026-12-16, 01:39 and 2026-12-16, 13:07)`.
   Push and verify; `git show --stat HEAD` shows that one file, modified. **Commit Z2.**

**Act 3 — what the application makes stale, regenerated** (the user's ruling 2 of 2026-12-02, 23:50; as act 5a of
`records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md`).

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_3_out.txt" 2>&1; echo "exit:$?"` and copy it to
   `<scratchpad>/guard_3.json` as act 0 does; restore `guard_state.json` by rule 6. Compare `summary` →
   `failing_tools` in `<scratchpad>/guard_3.json` with `<scratchpad>/guard_s.json`. A guard, taken by tool and
   arguments together, that fails now and did not fail in act 0 is **newly failing**. None: this act ends, with no
   commit (expected).
2. **Each newly failing guard, in turn.** Read the tool's docstring for the form that writes its artifact, and
   nothing else of the tool; where it gives none: STOP. Run `changed_paths.py`, that form, then `changed_paths.py`
   again: the files the writing form changed are those listed as modified after it and not before it. Run the guard
   again with the arguments `failing_tools` gives; it must exit 0. For each changed file,
   `git diff HEAD -- <that file> > "<scratchpad>/<tool>_3_diff.txt"; echo "exit:$?"`, read it, and report the
   movement by field. **A movement is admitted only where every moved field is caused by a file Z1 or Z2 changed**
   (`git diff --name-only 8448d7d714 HEAD; echo "exit:$?"`); name the cause. Otherwise STOP. Never run a tool listed
   under `historical_records`.
3. Repeat step 1 once after step 2: a guard newly failing again: STOP.
4. If any file was rewritten: stage exactly those files by name, subject
   `record: artifacts the application of edit_list_audit_rules_2026_12_16.md made stale, regenerated`, push, verify,
   and `git show --stat` shows those files alone. **Commit Z3** (not expected).

**Act 4 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"`: exit 0. Copy it to
   `<scratchpad>/guard_e.json` the way act 0 does, and record **the end-run blob**. Then restore `guard_state.json`
   by rule 6.
2. `python -I records/cowork/audit_sizing/scripts/cmp_guard.py "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read. **Expected: the summary's run, passing and failing counts equal**, and every tool's exit the same in both.
   Commit nothing, whatever it shows. Report every difference it lists, tool by tool, with each run's exit in both;
   a difference of output with the same exit is reported, not a STOP. **A check that passes in act 0 and fails here
   is a STOP for the report's first line** (the run is over; nothing is undone): name it and give its whole output.

**Act 5 — the report**, `records/cc/reports/cc_report_audit_rules_landing_run_2026_12_16.md`, in plain English. It
holds:
- the first checks, each value read with its command, and the Python version;
- act 0's summary and R-9's condition;
- each commit with its `--stat`;
- the evidence-pin check's exit and first line;
- act 2: both applier outputs whole, the copy's and the file's blobs, and the diff's added and removed lines;
- act 3: the comparison of `failing_tools`, and each regeneration if any;
- act 4's comparison output and blobs;
- the number of untracked paths left;
- **for the next Cowork sitting:** `git diff --stat 8448d7d714 HEAD -- STATUS.md DECISIONS.md tools/audit/nongating_apparatus_rows.json`,
  which must print nothing (report it if it does; not a STOP);
- the self-check: the diff of `PHASE_CONSTRAINTS_AND_STOP_RULES.md` re-read against `docs/rules/self_check.md`,
  `docs/rules/conventions.md` and `DEFECT_TYPES.md` read whole, with the five items of §1's order (ii).

A finding is recorded for the Cowork side, not fixed. Keep commit and blob hashes out of the report's last 25
non-empty lines: the filing-convention guard reads a document's closing lines for a hash beside words of the kind
*removed* or *retired*. Stage the report alone, with the subject `report: the audit rules landing run, <the run's date>`.
Push and verify.

Your closing message says in short:
- which commits landed;
- the evidence-pin check's exit, and whether Z1b landed;
- whether the applier gave the expected result and blob;
- whether any guard was newly failing, and whether Z3 landed;
- whether act 4 equaled act 0;
- on a stop, at which step and why.

## 4. What this run does not do

- It changes no analysis code, test, golden, corpus, tool under `tools/` or specification, decides no algorithm, and
  ratifies nothing.
- It edits no file but `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (by the applier), `guard_state.json` (restored), and an
  artifact act 3 regenerates.
- It does not run the withholding script, write a blind pass's dispatch, or touch `tools/audit/specaudit/`.
- It lands the progress file, the standing file, the rulings log, the surface, the edit list and the withholding
  script's folder as they stand on disk, and edits none of them.
- It does not run the standing landing run or the standing lighter applier run.
