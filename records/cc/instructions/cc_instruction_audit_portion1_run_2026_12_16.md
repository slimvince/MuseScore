# CC instruction — the audit's first portion: this step's records landed, the caller units outside the module tagged by unit with a second tagger's sample, the first portion's row list written, and guard runs at the start and the end

> Written 2026-12-16 by the Cowork session started 11:30 (Stockholm) on `records/cowork/progress.md` ("Next", item 1),
> model `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: the audit's mechanical
> batches go to Claude Code with Sonnet (the rulings log, 2026-12-16, 01:39, question 3); the taggers' judgment is
> bounded by their brief and measured by a second tagger, so medium effort is enough. Every subagent of this run runs
> on the session's model; set no other model. Modeled on
> `records/cc/instructions/cc_instruction_audit_calls_and_units_run_2026_12_16.md`, whose run landed and was verified
> at the objects.
>
> **What it is for.** The settling surface was ruled 2026-12-16, 11:17, *as recommended* (the rulings log, three
> entries): (1) C, the settling record's reading C is the settling step's result; (2) A, the six mixed units with an
> L0 or L1 charter go in the first portion; (3) A, the caller scan's caller units outside the module are tagged by unit
> first, under the unit taggers' brief with a second tagger's sample, and their L0 and L1 units join the first portion.
> This run (a) lands the step's records, (b) tags the 44 caller units outside the module that reading C leaves
> audited (56 outside test folders, less 12 exempt), and (c) writes the first portion's row list: the 226 audited
> L0/L1-tagged rows of A, the 64 rows of the six mixed units, and the rows of the outside caller units tagged L0, L1,
> or `mixed` with L0 or L1 among their charters. **The last clause is the writer's reading** [judgment]: ruling (3)
> names *"their L0 and L1 units"*; a mixed outside unit with an L0 or L1 charter is placed as ruling (2) places such
> units of the module. The report names those units, so the Cowork side can take them out if the user reads it
> otherwise.
>
> **The rows of an outside unit** are one `unit` row on its first line and its branch and literal rows, found by the
> caller scan's own functions (imported from `tools/audit/gen_inventory.py`), and reconciled per unit against
> `tools/audit/specaudit/calls_callers.csv`. The scan sized those units by branches and literals only; the `unit` row
> is added so that a unit with neither still appears [judgment].
>
> **This run is not a blind pass**, so the withholding script of the ruling of 2026-12-16, 01:39 (question 1) does not
> bind it. Its tag table is the first pass's input, so the taggers are given only their brief
> `records/cowork/audit_portion1/outside_unit_tagger_brief_2026_12_16.md` (which points into the two earlier briefs)
> and their units. Your own prompts to the subagents are the verbatim texts of acts 3 and 4, with only the paths and
> units filled in: add nothing.
>
> **Expectations, written before the run** (§3.6 of the phase surface: a surprise is a STOP):
> - the unit list, its blob and the draw are act 2's exactly [checked: the writer's clone, below];
> - the second tagger agrees with the first on at least 16 of its 20 units [reading: Cowork's expectation, as the
>   last run's 24 of 30; it found 25];
> - the row list holds 226 rows of part `A-L0L1` (L0 104, L1 122) and 64 of part `A-mixed`, and reconciles
>   [checked: the clone]; the outside part has no expected size (it follows the tags);
> - the evidence-pin check exits 0 after act 1 [reading: so it did after the last run's act 1; this run lands no
>   generated document and no tool with a pin];
> - the guard run at the end equals the one at the start [reading: so it did in the last two runs].
>
> **Checked before handover by the writer** [checked], on a clone of the central repository at the start commit
> `2bcb585bb3…` (Linux, Python 3.14, files compared as git blobs, with the settling record's files at the blobs
> §2 check 7 gives):
> - `outside_units.py --list` gives act 2's output and blob; `--draw` gives act 2's draw;
> - `outside_units.py --count`, run on a made-up table of the 44 units, validates and counts; with a made-up
>   second table of the 20 drawn units it writes the agreement; it refuses with exit 2 a table with a unit not of the
>   list, a unit tagged twice and a unit left out;
> - `portion1_rows.py` on that made-up table gives 226 and 64 rows of A and reconciles every outside unit's branch and
>   literal rows with `calls_callers.csv` (every unit the made-up table placed in the portion, 23; the fresh reader's
>   table placed all 44); with one unit's count changed it exits 3. Its column `n` numbers rows that share a file, a
>   line and a kind, so each row has its own address.
> Not reproduced (only the run gives them): the guard runs, the evidence-pin check, the tagging, the second tagger,
> and the outside part's size.
>
> **Checked 2026-12-16 by a fresh reader that wrote none of this file** (a subagent of the writing session, given
> this file, the brief, the scripts, the expected files, the rulings and the clone to run them on). It reproduced act
> 2's output, blob and draw, every blob of §2 check 7's second table, the session-start sums, the row list's 226 and
> 64 rows of A (by its own selection from the settling record's row table) and the scripts' refusals. **Its upheld
> finding of the first kind, corrected:** the brief did not say what a file-scope unit holds where a header class
> writes member bodies inline, or whether functions that are not units belong to it (now: the lines no function body
> holds, every function body out of it). **Of the second kind, corrected:** `--count`'s sums are identities and
> cannot fail on a valid table (now said so, here and at act 5); rows that share a file, a line and a kind could not
> be told apart (column `n` added); the batches are grouped by file, not in the list's order; the made-up count of 23
> units named; Y3's subject now names the mixed outside units. Not changed: the brief does not name the Glob tool (the
> prompt's *"Read nothing the brief does not name"* covers it).
> **One fresh reader then checked those corrections only:** no finding of the first kind; it reproduced act 2, the
> row list with unique addresses and the refusals. Of the second kind, corrected: a function's lines begin at its
> name, so a return type above it is scope; the bounds of a file-scope unit include ambiguous names.
> **Changes after the checks, not seen by any reader:** that last wording of the brief, the landing table of §2
> check 7, filled from `git hash-object` on the user's computer after the files were landed there, and this record.
>
> The Cowork side writes this file and never runs it, and does not touch it or any file it names while the run is
> going. **Algorithm: none.** Records, two record scripts, a tag table and a row list; no analysis code,
> specification, test, golden, tool or measured value of the analysis changes.
> **If any expected result does not appear, stop at that step and report it, unless the step itself says what to do
> instead.** On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start and keeps its result. Restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's 24 files in one commit, this file among them. Then checks the evidence pin.
3. **Act 2.** Writes the list of the 44 outside caller units to tag, and draws the second tagger's 20.
4. **Act 3.** Three fresh subagents tag the 44 units, by the brief, each into your scratchpad.
5. **Act 4.** Then one more fresh subagent tags the 20 drawn units, by the same brief.
6. **Act 5.** The two tables enter the tree; the script validates them, counts, reconciles and measures the
   agreement. Committed.
7. **Act 6.** Writes the first portion's row list. Committed.
8. **Act 7.** Runs the guard runner again and compares it with act 0. Restores `guard_state.json`; commits nothing.
9. **Act 8.** Writes the report, with the self-check, and lands it.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities. That means no
   `git grep` either, and no `cat` or `ls` of a scratchpad file: the repository's shell hook refuses it. Use
   `python tools/audit/changed_paths.py` instead of `git status`, in every form.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Never run a tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Run a tool in writing form only where an act names that form: the guard runner;
   `tools/audit/gen_evidence_pin_membership.py`, only where act 1 step 3 says so. Edit no file except as an act says.
   Edit none of the files act 1 lands.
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
8. **The scripts.** This run's own two are landed by act 1 under `records/cowork/audit_portion1/scripts/`; the earlier
   runs' `merge_units.py` and `cmp_sample.py` (under `records/cowork/audit_calls/scripts/`) and `cmp_text.py` and
   `cmp_guard.py` (under `records/cowork/audit_sizing/scripts/`) are used where they stand. All are run with
   `python -I`, from the repository's root. Each is checked once, by its blob, in §2 check 7.
9. **Subagents.** Each subagent of acts 3 and 4 is a fresh one (the Agent tool, general-purpose), started with the
   verbatim text the act gives, `<scratchpad>` written as your scratchpad's absolute path. Act 3's three may run in
   parallel. A subagent's reply is not evidence: what it wrote is read and checked by the act's script.
10. **The self-check of `CLAUDE.md`** for this run's two scripts is made in act 8, after the tag table is committed in
    act 5, so that nothing this session reads from the defect catalog can reach a tagger's prompt (the ruling of
    2026-12-16, 01:39, question 1, applies that order to the blind passes; this run keeps it).

**Four orders from `cowork_audit_protocol.md`, carried because this run does not read it:**
- (i) this file is pinned with `git hash-object -w` (§2 check 4), and is read from that pin if read again;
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
2. **Start time:** `date -Iseconds; echo "exit:$?"`. Its date part (`YYYY-MM-DD`) is **the run's date**.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`. `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `2bcb585bb30d965b5c914efc566dd671661d56b6`, which is **the start
   commit**. Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_audit_portion1_run_2026_12_16.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The two standing checks**, each in its own call:
   - `python tools/audit/size_cap_check.py; echo "exit:$?"`;
   - `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`.

   Each must exit 0; otherwise STOP and report its whole output.
6. **The session-start values.** For each of `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call:
   - `git rev-parse 2bcb585bb3:<path>` and `git hash-object <path>` must print the same blob;
   - `git cat-file -s <that blob>` gives its size;
   - the Grep tool, in count mode, with the pattern `\r$`, gives the lines ending in a carriage return.

   The size plus that count must equal 12041, 122453 and 178752 respectively. If all hold, none is read. Otherwise read
   the one that differs in full and report it; that is not a STOP.
7. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list. In the table, `as/` stands for
   `records/cowork/audit_settling/` and `p1/` for `records/cowork/audit_portion1/`. Write the full path in every
   command.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cowork/progress.md` | `49d8aa8ad41485ccbf863a230f5a506318de299b` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `ca347d173f9cf17489dca2add54e094f96b5a61d` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `4807c0102035b71372137707ec4c2786e20dfbdf` | modified |
   | `ratification_surfaces/cowork_audit_settling_surface_2026_12_16.md` | `09396a535fbc75b8d3f6635723caee962c3ac118` | untracked |
   | `as/settling_record_2026_12_16.md` | `22eadb8dd6cd4583d60bf455e7098e28addb42d7` | untracked |
   | `as/out/handcheck_reading_c.txt` | `34bb6925ee1e3051a7153e43601f904afab5cf55` | untracked |
   | `as/out/rows_settled_reading_c.csv` | `7575e7f27a53137d1314ef6a89bbc92bcc2b6acd` | untracked |
   | `as/out/settle_reading_c.csv` | `0dadd3867dca51e064200b34ed7884bd614cde6b` | untracked |
   | `as/scripts/cg_module.py` | `ea9978a08da9e2ce6bd4fc3d0390b806678c58e4` | untracked |
   | `as/scripts/handcheck.py` | `2af11a7994b8c28eb40f888b86318cdf687a637e` | untracked |
   | `as/scripts/legacy_segments.tsv` | `eac56c4248d2c8f51fbd0ec241afa94ddf37e320` | untracked |
   | `as/scripts/legacy_segments_wide.tsv` | `7babe3733f01729bbfa38fe3a15a23f3f589d825` | untracked |
   | `as/scripts/make_stubs.py` | `1fd7850205d77c91dafab1403f8d2efb037189a5` | untracked |
   | `as/scripts/rows.py` | `9ce3a81417cbaf463c65dc0e29318c81cf3b5481` | untracked |
   | `as/scripts/run_c.sh` | `4ab4366754580a5abc97da235263a8f8c94e5a51` | untracked |
   | `as/scripts/run_strict.sh` | `4d1fb6e5b5160d835d8728738218adb4e4172ecd` | untracked |
   | `as/scripts/run_wide.sh` | `afefb2b156510168596dcbc385d50ecf3309b574` | untracked |
   | `as/scripts/settle2.py` | `046b958470428bac337f15407dc334d169a04e91` | untracked |
   | `p1/outside_unit_tagger_brief_2026_12_16.md` | `324dd5896cfdf69de88d45bc162886d3b496cd29` | untracked |
   | `p1/expected_outside_units_stdout_2026_12_16.txt` | `eaf9a591c26843fbd42405b3948cadb9c46be102` | untracked |
   | `p1/expected_outside_draw_2026_12_16.txt` | `d162adf7e24405655d779bc125822b357d24a152` | untracked |
   | `p1/scripts/outside_units.py` | `455765fc862ebd838c770b2892fc39c86cb3e957` | untracked |
   | `p1/scripts/portion1_rows.py` | `583ecfe90d31409c8a159296bdbd433a5b2ce05f` | untracked |
   | `records/cc/instructions/cc_instruction_audit_portion1_run_2026_12_16.md` (this file) | the pin of check 4 | untracked |

   Also, each in its own call: `git rev-parse 2bcb585bb3:<path>` and `git hash-object <path>` both print the blob
   shown, and `changed_paths.py` does not list the path:

   | Path | Blob at the start commit and on disk |
   |---|---|
   | `tools/audit/gen_inventory.py` (imported in act 6) | `21a029c16fb1e36cb5832f3b5c6950d399a3a313` |
   | `tools/audit/specaudit/calls_callers.csv` (act 2) | `2b36779b75642c23ea1ae93ac96ca934f99aafc8` |
   | `tools/audit/specaudit/calls_hits.csv` (act 2) | `b94fc33c2ab5ef10fb5a119feacdcdddbc264d71` |
   | `tools/audit/specaudit/unit_tag_table.csv` (read by the settling step's rows) | `99433f7028e3029d6c97eb0842f9f3a2d6ef1ce8` |
   | `FRAMEWORK.md` (read by the taggers) | `9d594e954d911989d6fcbc7f29b48d019da3d754` |
   | `records/cowork/audit_calls/unit_tagger_brief_2026_12_16.md` (read by the taggers) | `a8a4df0c2464ad225cd8178a6a65c59ebb2b109d` |
   | `records/cowork/audit_sizing/tagger_brief_2026_12_16.md` (read by the taggers) | `3d8a5823dc86f8ad3f682b6d2cdf304ff8eeda7b` |
   | `records/cowork/audit_calls/scripts/merge_units.py` | `0baea2778b0cc76e55e1fb3018d50d14620a0e63` |
   | `records/cowork/audit_calls/scripts/cmp_sample.py` | `3fee2ce9f0b1296f0a110b5c9078dc2f4a00fb7d` |
   | `records/cowork/audit_sizing/scripts/cmp_text.py` | `1d5322a4a36d198ec1ea6f7964446e36ba6cca63` |
   | `records/cowork/audit_sizing/scripts/cmp_guard.py` | `ee0d0089cc41b0085657d42c91c9d65b3c664eff` |
   | `tools/audit/guard_state.json` | `7f520974fb0a98e9a114ea143fd82ad224be352c` |
   | `tools/audit/evidence_pin_membership.json` | `1c0f9fd7608db138b15a68ab3c7f92d53229697b` |

   - **STOP class:**
     - any tracked modification other than the *modified* rows of the first table and
       `tools/audit/claude_md_finer_archive.json`;
     - that archive file at a blob other than `1df4f20771b6782cbb965c293db4d445bc7ec892`;
     - any blob above that differs;
     - any untracked file under `records/cowork/`, `records/cc/reports/`, `ratification_surfaces/`, `reading_pass/`,
       `open_items/`, `decisions/` or `tools/audit/` that is not in the first table, other than a file under a
       `__pycache__/` folder, the four report files git ignores (below) and the `.mscx` file of rule 7;
     - any untracked file under `records/cc/instructions/` other than this file and the `-1.md` file of rule 7;
     - any file under `tools/audit/specaudit/` whose name begins `outside_` or `portion1_`.
   - **Listed, not landed, not a STOP:** `records/cc/reports/cc_e2d_architecture_review_report.md`,
     `cc_e2d_investigation_report.md`, `cc_e2d_v3c_investigation_report.md` and `cc_foundation_stage0_report.md`, if
     `changed_paths.py` lists them at all; and every other untracked path (under `scratch_artifacts/`,
     `Claude outputs/`, `Codex research inventory/`, `docs/research_papers/`, `external resarch summary/`, and the
     rest). Report their number; it has no expected value (the last run left 412).
8. **Python.** `python -c "import sys; print(sys.version)"; echo "exit:$?"`. Report the version. The last run ran
   3.14.3. On any version, go on and say which in the report.

## 3. The acts, in order

**Act 0 — the guard run at the start (nothing committed).**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_s_out.txt" 2>&1; echo "exit:$?"` (timeout 600000
   ms): exit 0. Copy the result to `<scratchpad>/guard_s.json`: first `git hash-object -w tools/audit/guard_state.json`,
   then `git cat-file -p <that hash> > "<scratchpad>/guard_s.json"`. Record that hash as **the start-run blob**. Then
   restore `guard_state.json` by rule 6. Read its `summary` with the Grep tool and report it. If
   `tools/audit/changed_paths_establishment.json` is now listed as modified, report it and never stage it.
2. `git cat-file -p 7f520974fb0a98e9a114ea143fd82ad224be352c > "<scratchpad>/guard_committed.json"; echo "exit:$?"`.
3. **R-9's condition** (the tools a landing reads pass at the start). With the Grep tool on
   `<scratchpad>/guard_s.json`, find the runs of `tools/audit/gen_status_batch_bound.py` and
   `tools/audit/gen_evidence_pin_membership.py`. Each must have `"exit_code": 0`. Otherwise STOP before act 1, and
   report each such run's whole output.

**Act 1 — land the Cowork side's files, then check the evidence pin.**

1. Stage exactly the 24 paths of the first table in §2 check 7, each file by its own full path (never a folder), in
   one `git add` naming them all. Then
   `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_y1.txt" 2>&1; echo "exit:$?"`, read: exactly
   those 24. Commit with the subject
   `record: the Cowork side's files of the first portion's run: progress file, standing file, rulings log of 2026-12-16 11:17, the settling surface, the settling record with its scripts and outputs, the outside taggers' brief, expected outputs and scripts, and this dispatch`.
   Push and verify. Put `git show --stat --summary HEAD` into a scratchpad file: 24 files, of them 21 with a
   `create mode` line, nothing else.
   **Commit Y1.**
2. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
   **expected exit 0**, the output's first line `the evidence pin's class membership re-derives`.
   Exit 2: STOP. Exit 0: skip step 3 and commit nothing.
3. **Only on exit 1** (not expected; report it): run the writing form once,
   `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_write.txt" 2>&1; echo "exit:$?"`. Then run
   `--check` again into `<scratchpad>/pin_check2.txt`: it must exit 0, with the same first line; otherwise STOP.
   Read `git diff -- tools/audit/evidence_pin_membership.json` (into a scratchpad file) and report every added and
   removed line. Stage that file alone; `changed_paths.py --staged` must list that path alone. Commit with the subject
   `record: evidence_pin_membership.json regenerated after the records of the first portion's run entered the tree in <Y1's short hash>`.
   Push and verify. **Commit Y1b.**
4. **Act 0's comparison, for the report only, not a STOP:**
   `python -I records/cowork/audit_sizing/scripts/cmp_guard.py "<scratchpad>/guard_committed.json" "<scratchpad>/guard_s.json" > "<scratchpad>/cmp_s.txt" 2>&1; echo "exit:$?"`,
   read: every difference from the committed state, tool by tool, with each run's exit in both. Expected [reading]: no
   difference, as in the last run.

**Act 2 — the unit list, and the draw.** Each command in its own call.

1. `python -I records/cowork/audit_portion1/scripts/outside_units.py --list tools/audit/specaudit/outside_units.tsv > "<scratchpad>/ou_out.txt" 2>&1; echo "exit:$?"`:
   exit 0; then
   `python -I records/cowork/audit_sizing/scripts/cmp_text.py "<scratchpad>/ou_out.txt" records/cowork/audit_portion1/expected_outside_units_stdout_2026_12_16.txt; echo "exit:$?"`:
   `equal`; and `git hash-object tools/audit/specaudit/outside_units.tsv; echo "exit:$?"`:
   `7ba992a62e0947c1288a6ed0d6f5c7ceb892d308`. Otherwise STOP. Its first line, for the report:
   `outside_units: caller units outside tests 56, exempt under reading C 12, to tag 44 (function 32, file-scope 12)`.
2. `python -I records/cowork/audit_portion1/scripts/outside_units.py --draw tools/audit/specaudit/outside_units.tsv > "<scratchpad>/draw.txt" 2>&1; echo "exit:$?"`,
   then `python -I records/cowork/audit_sizing/scripts/cmp_text.py "<scratchpad>/draw.txt" records/cowork/audit_portion1/expected_outside_draw_2026_12_16.txt; echo "exit:$?"`:
   `equal`. Otherwise STOP. Its 20 `sample` lines are act 4's units.

**Act 3 — the tagging.** Three fresh subagents, one per batch below, each started with this text, verbatim, with `N`
the batch's number and the batch's units after it, one per line, exactly as written below:

> You are a unit tagger for the code audit. Read
> `records/cowork/audit_portion1/outside_unit_tagger_brief_2026_12_16.md` whole with the Read tool, and follow it
> exactly. Write your table to `<scratchpad>/ounits_N.tsv`. Read nothing the brief does not name, and edit no file of
> the repository. Reply with one line: the number of units you tagged.
>
> Your units:

The batches (18, 17 and 9 units; the 44 units of `outside_units.tsv`, grouped by file [checked: the writer's clone]):

1. ```
   S:src/notation/internal/notationanalysisinternal.h
   S:src/notation/internal/notationcomposingbridge.cpp
   F:src/notation/internal/notationcomposingbridge.cpp:585:buildNoteContextFromRecord
   F:src/notation/internal/notationcomposingbridge.cpp:703:analyzeHarmonicContextAtTick
   F:src/notation/internal/notationcomposingbridge.cpp:818:harmonicAnnotation
   F:src/notation/internal/notationcomposingbridge.cpp:985:analyzeNoteHarmonicContext
   F:src/notation/internal/notationcomposingbridge.cpp:1001:formatChordResultForStatusBar
   F:src/notation/internal/notationcomposingbridge.cpp:1062:emitHarmonicAnnotations
   F:src/notation/internal/notationcomposingbridge.cpp:1386:addHarmonicAnnotationsToSelection
   S:src/notation/internal/notationcomposingbridge.h
   S:src/notation/internal/notationcomposingbridgehelpers.cpp
   F:src/notation/internal/notationcomposingbridgehelpers.cpp:77:scoreNoteSpelling
   F:src/notation/internal/notationcomposingbridgehelpers.cpp:100:diatonicDegreeForRootPc
   F:src/notation/internal/notationcomposingbridgehelpers.cpp:114:applyTonicPriorToSparseChord
   S:src/notation/internal/notationcomposingbridgehelpers.h
   S:src/notation/internal/notationharmonicrhythmbridge.cpp
   F:src/notation/internal/notationinteraction.cpp:8256:addAnalyzedHarmonyToSelection
   F:src/notation/internal/notationinteraction.cpp:8822:addAnalyzedTuning
   ```
2. ```
   S:src/notation/internal/notationimplodebridge.cpp
   F:src/notation/internal/notationimplodebridge.cpp:107:fallbackModeSuffix
   F:src/notation/internal/notationimplodebridge.cpp:114:keyAnnotationBaseLabel
   F:src/notation/internal/notationimplodebridge.cpp:154:collectStableKeyAnnotationCandidates
   F:src/notation/internal/notationimplodebridge.cpp:304:sameUserFacingInference
   F:src/notation/internal/notationimplodebridge.cpp:331:addChordChainFromPitches
   F:src/notation/internal/notationimplodebridge.cpp:538:emitImplodedChordTrack
   F:src/notation/internal/notationimplodebridge.cpp:1384:populateChordTrack
   S:src/notation/internal/notationimplodebridge.h
   F:src/notation/internal/notationtuningbridge.cpp:73:analysisConfig
   F:src/notation/internal/notationtuningbridge.cpp:81:preferredTuningSystem
   F:src/notation/internal/notationtuningbridge.cpp:170:computeTieChainOffset
   F:src/notation/internal/notationtuningbridge.cpp:479:hasTuningAnchorExpression
   F:src/notation/internal/notationtuningbridge.cpp:512:computeSusceptibility
   F:src/notation/internal/notationtuningbridge.cpp:533:applyTuningAtNote
   F:src/notation/internal/notationtuningbridge.cpp:747:applyRegionTuning
   S:src/notation/internal/notationtuningbridge.h
   ```
3. ```
   F:src/app/appfactory.cpp:297:newGuiApp
   F:src/app/appfactory.cpp:439:addConsoleModules
   F:src/appshell/qml/MuseScore/AppShell/appmenumodel.cpp:103:setupConnections
   F:src/appshell/qml/MuseScore/AppShell/appmenumodel.cpp:481:makeTuneSelectionItem
   S:src/appshell/qml/MuseScore/AppShell/appmenumodel.h
   F:src/notationscene/qml/MuseScore/NotationScene/notationcontextmenumodel.cpp:55:appendAnalysisItemsForContext
   S:src/notationscene/qml/MuseScore/NotationScene/notationcontextmenumodel.h
   F:src/preferences/qml/MuseScore/Preferences/composingpreferencesmodel.cpp:337:setTuningMode
   S:src/preferences/qml/MuseScore/Preferences/composingpreferencesmodel.h
   ```

Pass the units without the ``` lines. The three tables stay in your scratchpad until act 4's subagent has replied:
nothing of the tagging enters the tree before then (P5: the second tagger is barred from the first tagging, by its
brief). When all three have replied, check with the Read tool that each `<scratchpad>/ounits_<n>.tsv` exists; a
missing table is a STOP.

**Act 4 — the second tagger.** One fresh subagent, started with act 3's text, verbatim, with `N` written as `second`,
followed by the 20 units of act 2's `sample` lines, one per line, as they stand there (without the word `sample`).
Start it only after act 3's three have replied. When it has replied, check with the Read tool that
`<scratchpad>/ounits_second.tsv` exists; otherwise STOP.

**Act 5 — the counts, the agreement, and the commit.** Nothing of the tagging enters the tree until step 2, so that a
correction tagger of step 1 works with the first tagging out of the tree (P5).

0. **The two tables merged in your scratchpad**, each command in its own call:
   - `python -I records/cowork/audit_calls/scripts/merge_units.py "<scratchpad>/outside_unit_tag_table_input.tsv" "<scratchpad>/ounits_1.tsv" "<scratchpad>/ounits_2.tsv" "<scratchpad>/ounits_3.tsv" > "<scratchpad>/merge1.txt" 2>&1; echo "exit:$?"`:
     exit 0, `tables 3 lines 44 problems 0`;
   - `python -I records/cowork/audit_calls/scripts/merge_units.py "<scratchpad>/outside_unit_second_input.tsv" "<scratchpad>/ounits_second.tsv" > "<scratchpad>/merge2.txt" 2>&1; echo "exit:$?"`:
     exit 0, `tables 1 lines 20 problems 0`;
   - `python -I records/cowork/audit_calls/scripts/cmp_sample.py "<scratchpad>/outside_unit_second_input.tsv" "<scratchpad>/draw.txt" > "<scratchpad>/sample_check.txt" 2>&1; echo "exit:$?"`:
     exit 0, `table 20 sample 20 missing 0 extra 0`.

   A missing header: STOP. Any other problem, or a merge line count other than 44 (first table) or 20 (second), goes
   to step 1's correction, for the table it concerns, whatever step 1's check run then exits with:
   - `twice: X` (the merge kept the last line of unit X): every line of X is removed from the batch tables that hold
     it, and X is re-tagged;
   - the sample check's units listed after `missing:` are re-tagged for the second table, and those listed after
     `extra:` have their lines removed from `ounits_second.tsv` and are not re-tagged.
1. **The check run, into your scratchpad:**
   `python -I records/cowork/audit_portion1/scripts/outside_units.py --count "<scratchpad>/outside_unit_tag_table_input.tsv" --second "<scratchpad>/outside_unit_second_input.tsv" --units tools/audit/specaudit/outside_units.tsv --out-dir "<scratchpad>/check" > "<scratchpad>/ou_check.txt" 2> "<scratchpad>/ou_check_err.txt"; echo "exit:$?"`.
   - **Exit 2** (a table is invalid), or a problem of step 0. Each fault is a line of `ou_check_err.txt` beginning
     `UNIT TABLE INVALID:` or `SECOND UNIT TABLE INVALID:`. The script reports the first table's faults, and the
     second's only once the first is valid, so this correction may be made once for each table. For each fault, find
     its unit: a fault naming `line N` names line N of the merged table it concerns (read that line with the Read
     tool; its first field is the unit); a fault beginning `untagged:` names the unit itself.
     - A line whose unit is `not a unit of the list`: remove that line from the batch table that holds it, with the
       Edit tool; it is not re-tagged (a unit it was meant for is named `untagged` and is re-tagged).
     - Every other unit named: remove its line, if any, from the batch table that holds it
       (`<scratchpad>/ounits_<n>.tsv` or `ounits_second.tsv`), with the Edit tool; it is re-tagged.
     - Step 0's problems as step 0 says.
     - For the second table, also: every `sample` unit of act 2's draw that `ounits_second.tsv` no longer holds is
       re-tagged, and every unit it holds that is not a `sample` unit is removed and not re-tagged.
     - The units to re-tag go to one fresh subagent per table, started with act 3's text, `N` written as `fix` for the
       first table or `fixsecond` for the second, its units after `Your units:`.
     - Then step 0's merge for that table again, with `"<scratchpad>/ounits_fix.tsv"` or
       `"<scratchpad>/ounits_fixsecond.tsv"` named last (the expected line counts unchanged), step 0's sample check
       again for the second table, and this step again.

     Report every fault and its correction. A third round of correction, or a second for the same table: STOP.
   - **Exit 3** (a sum per tag does not equal the list's, an identity): STOP; the script is at fault.
   - **Exit 0:** `ou_check.txt` holds `reconciliation: ok` and a line beginning `second tagger: units 20`.
2. **The tables into the tree, and the same run there.** Each command in its own call:
   - `python -I records/cowork/audit_calls/scripts/merge_units.py tools/audit/specaudit/outside_unit_tag_table_input.tsv "<scratchpad>/outside_unit_tag_table_input.tsv"; echo "exit:$?"`:
     `tables 1 lines 44 problems 0`;
   - `python -I records/cowork/audit_calls/scripts/merge_units.py tools/audit/specaudit/outside_unit_second_input.tsv "<scratchpad>/outside_unit_second_input.tsv"; echo "exit:$?"`:
     `tables 1 lines 20 problems 0`;
   - `python -I records/cowork/audit_portion1/scripts/outside_units.py --count tools/audit/specaudit/outside_unit_tag_table_input.tsv --second tools/audit/specaudit/outside_unit_second_input.tsv --units tools/audit/specaudit/outside_units.tsv --out-dir tools/audit/specaudit > "<scratchpad>/ou_count.txt" 2> "<scratchpad>/ou_count_err.txt"; echo "exit:$?"`:
     exit 0;
   - `python -I records/cowork/audit_sizing/scripts/cmp_text.py "<scratchpad>/ou_count.txt" "<scratchpad>/ou_check.txt"; echo "exit:$?"`:
     `equal`. Otherwise STOP.
3. **The agreement against the expectation.** From the line of `ou_count.txt` beginning `second tagger:`: the
   agreements of 20, with their interval. **Expected: at least 16.** If lower, that is a STOP for the report's first
   line, but this act still commits (step 5), and act 6 still runs, so that the work is kept for the Cowork side, with
   the subject's ending given there.
4. `changed_paths.py`: under `tools/audit/specaudit/`, nothing modified, and these five untracked:
   `outside_units.tsv`, `outside_unit_tag_table_input.tsv`, `outside_unit_second_input.tsv`,
   `outside_unit_tag_table.csv`, `outside_unit_second_agreement.csv`. `git hash-object` on `outside_units.tsv`: the
   blob of act 2 step 1, unchanged. Otherwise STOP.
5. Stage those five files by their full paths; `changed_paths.py --staged` lists exactly those five. Commit with the
   subject
   `record: the audit's outside caller units tagged by unit: 44 units outside the module that reading C leaves audited, a second tagger's sample of 20, rows per tag`,
   adding ` (agreement below the declared expectation: not established)` at its end if step 3 found it so. Push and
   verify. **Commit Y2.**

**Act 6 — the first portion's row list.**

1. `python -I records/cowork/audit_portion1/scripts/portion1_rows.py tools/audit/specaudit/outside_unit_tag_table.csv tools/audit/specaudit/portion1_rows.csv > "<scratchpad>/p1_out.txt" 2> "<scratchpad>/p1_err.txt"; echo "exit:$?"`:
   - exit 0, and `p1_out.txt`'s first line begins `first portion: rows ` and holds `A-L0L1 226, A-mixed 64`; its
     second line is `  rows of A by tag: L0 104, L1 122`; its last line is `reconciliation: ok`;
   - `p1_err.txt` empty; report its lines, if any.

   Exit 3 or any other result: STOP (commit nothing; leave the file for the report).
2. `changed_paths.py`: under `tools/audit/specaudit/`, exactly `portion1_rows.csv` untracked and nothing modified;
   a `__pycache__/` folder under `tools/audit/` from the import is not staged. Stage that file alone;
   `changed_paths.py --staged` lists it alone. Commit with the subject
   `record: the audit's first portion's row list: the audited L0 and L1 rows of A, the rows of the six mixed units with an L0 or L1 charter, and the outside caller units tagged L0 or L1 or mixed with an L0 or L1 charter`.
   Push and verify. **Commit Y3.**

**Act 7 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000
   ms): exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does, and record **the end-run blob**. Then
   restore `guard_state.json` by rule 6.
2. `python -I records/cowork/audit_sizing/scripts/cmp_guard.py "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read. **Expected: exit 0**, a last line ending `differences 0`. Commit nothing, whatever it shows. If it differs,
   put in the report the whole output and, tool by tool, the full stdout and stderr of every run that differs, from the
   two scratchpad copies, and whether each passed or failed in each. **A check that passes in act 0 and fails in act 7
   is a STOP for the report's first line** (the run is over; nothing is undone): name it and give its whole output.

**Act 8 — the report**, `records/cc/reports/cc_report_audit_portion1_run_2026_12_16.md`, in plain English. It holds:
- the first checks, each value read with its command, and the Python version;
- act 0's summary and its comparison with the committed state;
- each commit with its `--stat`;
- the evidence-pin check's exit and first line;
- act 2: `ou_out.txt` whole, the blob, and the draw's comparison;
- acts 3 and 4: each subagent's one-line reply;
- act 5: each merge's and the sample check's line, each exit, every fault and correction if any, and `ou_count.txt`
  whole; the units on which the two taggers disagree, read from
  `tools/audit/specaudit/outside_unit_second_agreement.csv`, each with both tags (not the reasons);
- act 6: `p1_out.txt` whole, and the outside units it takes, read from
  `tools/audit/specaudit/outside_unit_tag_table.csv`, each with its tag and charters (not the reasons), **the units
  tagged `mixed` marked**, since the banner's reading places them;
- act 7's comparison output and blobs;
- the number of untracked paths left;
- **for the next Cowork sitting:** that this run changes none of the three session-start comparison files, read with
  `git diff --stat <the start commit> HEAD -- STATUS.md DECISIONS.md tools/audit/nongating_apparatus_rows.json`, which
  must print nothing;
- the self-check, made now that Y2 is committed (rule 10): the two scripts as landed in Y1, re-read against
  `docs/rules/self_check.md`, `docs/rules/conventions.md` and `DEFECT_TYPES.md` read whole, with the five items of §1's
  order (ii).

A finding is recorded for the Cowork side, not fixed. Do not copy any tagger's reasons into the report: the tables are
in the tree. Keep commit and blob hashes out of the report's last 25 non-empty lines: the filing-convention guard reads
a document's closing lines for a hash beside words of the kind *removed* or *retired*. Stage the report alone, with the
subject `report: the audit's first portion's run, <the run's date>`. Push and verify.

Your closing message says in short:
- which commits landed;
- the evidence-pin check's exit, and whether Y1b landed;
- whether the unit list and draw were as expected;
- the second tagger's agreement, and whether it met the expectation;
- the first portion's rows by part, and how many outside units are tagged `mixed`;
- whether act 7 equaled act 0;
- on a stop, at which step and why.

## 4. What this run does not do

- It changes no analysis code, test, golden, corpus, tool under `tools/` or specification, decides no algorithm, and
  ratifies nothing.
- It gives no verdict on any row and counts no fire rate (P4).
- It does not tag the scan's ambiguous-only units, nor the caller units in test files (not rows of the audit), nor
  population B.
- It writes no withholding script and no blind pass's dispatch, and does not draw the 120 rows Opus checks.
- It lands the progress file, the standing file, the rulings log, the surface and the settling record with its
  scripts and outputs as they stand on disk, and edits none of them.
- It does not run the standing landing run or the standing lighter applier run.
