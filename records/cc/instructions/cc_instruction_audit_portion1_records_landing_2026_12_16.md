# CC instruction — the first portion's records landing run: the Cowork side's records of the two blind passes and their P6 checks landed, with guard runs at the start and the end

> Written 2026-12-16 by the Cowork session started 15:05 (Stockholm) on `records/cowork/progress.md` ("Next"), model
> `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a landing only, every result
> predicted below. Every subagent of this run, if any, runs on the session's model. Modeled on
> `records/cc/instructions/cc_instruction_audit_rules_landing_run_2026_12_16.md` (its rules, first checks and acts 0,
> 1 and 4), which ran and was verified at the objects; its applier act is left out, since nothing here is applied.
>
> **What it is for.** The first portion's blind pass (`28d720d9f3`, `e5d5878502`) failed its P6 sample; the user ruled
> the premise word RULED (the rulings log, 2026-12-16, 15:13); Opus rewrote the portion (`4b77b537b6`, `2a207b8acc`),
> and its P6 sample passed. The Cowork side's records of those steps are on disk, not in git. This run (a) lands them
> in one commit, (b) checks the evidence pin, and (c) runs the guard runner at the start and the end.
>
> **Expectations, written before the run** (a surprise is a STOP unless the step says otherwise):
> - every file of §2 check 7's first table at the blob it gives [checked: `git hash-object` on the device after
>   landing, and on the writer's copies];
> - the evidence-pin check exits 0 after act 1 [reading: the rulings log changes by one appended entry, as in the last
>   landing run, where it exited 0];
> - the guard run at the end has the same run, passing and failing counts as the one at the start [reading: so it did
>   in the last runs].
>
> **Checked by a fresh reader:** yes, 2026-12-16 16:10, before landing. It found four points (an ambiguous "its" in act 0,
> the pin check's other exit codes, §4's list of edited files, the establishment file in rule 7); all four are fixed.
>
> The Cowork side writes this file and never runs it, and does not touch it or any file it names while the run is
> going. **Algorithm: none.** Records only; no analysis code, specification, test, golden, tool or measured value of the
> analysis changes.
> **If any expected result does not appear, stop at that step and report it, unless the step itself says what to do
> instead.** On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start and keeps its result. Restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's 13 files in one commit, this file among them. Then checks the evidence pin.
3. **Act 2.** Runs the guard runner again and compares it with act 0. Restores `guard_state.json`; commits nothing.
4. **Act 3.** Writes the report, with the self-check, and lands it.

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
   - `tools/audit/changed_paths_establishment.json` (tracked and unchanged at the start; check 7 STOPs if it is modified);
   - the untracked `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`;
   - the untracked `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`;
   - anything under a `__pycache__/` folder, or under `scratch_artifacts/` or `docs/research_papers/`.
8. **The script** `records/cowork/audit_sizing/scripts/cmp_guard.py` is used where it stands, run with `python -I` from
   the repository's top folder; it is checked once, by its blob, in §2 check 7. **Run no script this run lands**, and
   no check script of the audit's passes.
9. **The files landed are not read as prose.** Some of them name what the audit's blind passes withhold; reading them
   is not part of this run. Check them by blob only.

**Four orders from `cowork_audit_protocol.md`, carried because this run does not read it:**
- (i) this file is pinned with `git hash-object -w` (§2 check 4), and read from that pin if read again;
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
   `.git/refs/remotes/origin/master` both read `2a207b8accb1e152e7ca4f9576fcdc81073d772d`, which is **the start
   commit**. Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_audit_portion1_records_landing_2026_12_16.md; echo "exit:$?"`.
   Record it; it has no expected value.
5. **The two standing checks**, each in its own call:
   - `python tools/audit/size_cap_check.py; echo "exit:$?"`;
   - `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`.

   Each must exit 0; otherwise STOP and report its whole output.
6. **The session-start values.** For each of `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call:
   - `git rev-parse 2a207b8acc:<path>` and `git hash-object <path>` must print the same blob;
   - `git cat-file -s <that blob>` gives its size;
   - the Grep tool, with `output_mode` "count" and the pattern `\r$`, gives the lines ending in a carriage return.

   The size plus that count must equal 12041, 122453 and 178752 respectively. If all hold, none is read. Otherwise read
   the one that differs in full and report it; that is not a STOP.
7. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list. In the table, `p1/` stands for
   `records/cowork/audit_pass1/` and `r1/` for `records/cowork/audit_rewrite1/`; write the full path in every command.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cowork/progress.md` | `d2d0e9f3195645c7a53dd1f93144aa857f2b283a` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `e6d122490818cd28c39f3c6334cf83b0d20fe494` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `614de036a72c3d0c5896045c3d3f5cfff06ad9e8` | modified |
   | `records/cowork/audit_withholding/withholding_requirements.tsv` | `bf668fd463c323fb5b5a3acc5c6f3ef68f4e57fc` | modified |
   | `p1/withholding_settlement_pass1_portion1_2026_12_16.md` | `a4a103af207bb8197ce390c0eb7bc6fe0b79f085` | untracked |
   | `p1/p6_sample_check_portion1_2026_12_16.md` | `72ac497739e1b45cc5f86b35840b54e8821a43b7` | untracked |
   | `p1/p6_sample_check_portion1_2026_12_16.csv` | `8b1b2a2227c062806b99693ee8a279b60dc0f19c` | untracked |
   | `p1/p6_sample_addresses_seed_1321685318.txt` | `91437d9e8c68f7bcc5434cdb683f9e94eab275ea` | untracked |
   | `r1/withholding_settlement_rewrite1_portion1_2026_12_16.md` | `2db0160e63e41b80154105e4556e4f8c01c72fa0` | untracked |
   | `r1/p6_sample_check_rewrite1_portion1_2026_12_16.md` | `d220cbbaefb98be4b1b199bad01e7699836b63d3` | untracked |
   | `r1/p6_sample_check_rewrite1_portion1_2026_12_16.csv` | `1a25e5ad1ed71de5c8a1ca8ed1d0c3dffeaa6fb2` | untracked |
   | `r1/p6_sample_addresses_seed_41592653.txt` | `d7425f63e10383398b4bc12a4e62e9f00feb0d1c` | untracked |
   | `records/cc/instructions/cc_instruction_audit_portion1_records_landing_2026_12_16.md` (this file) | the pin of check 4 | untracked |

   The table has 13 rows, this file among them, so Act 1 lands **13 files**.

   Also, each in its own call: `git rev-parse 2a207b8acc:<path>` and `git hash-object <path>` both print the blob
   shown, and `changed_paths.py` does not list the path:

   | Path | Blob at the start commit and on disk |
   |---|---|
   | `records/cowork/audit_sizing/scripts/cmp_guard.py` | `ee0d0089cc41b0085657d42c91c9d65b3c664eff` |
   | `tools/audit/guard_state.json` | `7f520974fb0a98e9a114ea143fd82ad224be352c` |
   | `tools/audit/evidence_pin_membership.json` | `1c0f9fd7608db138b15a68ab3c7f92d53229697b` |

   `changed_paths.py` may list each of the two new-file folders (`records/cowork/audit_pass1/` holds tracked files
   already; `records/cowork/audit_rewrite1/` too) as files or as one record; their files' blobs are checked one by one
   above.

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
     elsewhere). Report their number; it has no expected value.
8. **Python.** `python -c "import sys; print(sys.version)"; echo "exit:$?"`. Report the version.

## 3. The acts, in order

**Act 0 — the guard run at the start (nothing committed).**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_s_out.txt" 2>&1; echo "exit:$?"`: exit 0. Copy the
   result to `<scratchpad>/guard_s.json`: first `git hash-object -w tools/audit/guard_state.json`, then
   `git cat-file -p <that hash> > "<scratchpad>/guard_s.json"`. Record that hash as **the start-run blob**. Then
   restore `guard_state.json` by rule 6. Read the `summary` of `<scratchpad>/guard_s.json` with the Grep tool and report it.
2. **R-9's condition.** With the Grep tool on `<scratchpad>/guard_s.json`, find the runs of
   `tools/audit/gen_status_batch_bound.py` and `tools/audit/gen_evidence_pin_membership.py`. Each must have
   `"exit_code": 0`. Otherwise STOP before act 1, and report each such run's whole output.

**Act 1 — land the Cowork side's files, then check the evidence pin.**

1. Stage exactly the 13 paths of the first table in §2 check 7, each file by its own full path (never a folder), in
   one `git add` naming them all. Then
   `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`, read: exactly
   those 13. Commit with the subject
   `record: the Cowork side's records of the first portion's two blind passes: P6 checks, withholding settlements, the rulings log of 2026-12-16 15:13, the standing and progress files, and this dispatch`.
   Push and verify. Put `git show --stat --summary HEAD` into a scratchpad file: 13 files, of them 9 with a
   `create mode` line, nothing else. **Commit Z1.**
2. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
   **expected exit 0**, the output's first line `the evidence pin's class membership re-derives`. Exit 2, or any exit
   other than 0, 1 or 2: STOP. Exit 0: commit nothing.
3. **Only on exit 1** (not expected; report it): run the writing form once,
   `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_write.txt" 2>&1; echo "exit:$?"`. Then run
   `--check` again into `<scratchpad>/pin_check2.txt`: it must exit 0, with the same first line; otherwise STOP.
   Read `git diff -- tools/audit/evidence_pin_membership.json` (into a scratchpad file) and report every added and
   removed line; a moved line not caused by a path Z1 added or modified is a STOP. Stage that file alone;
   `changed_paths.py --staged` must list it alone. Commit with the subject
   `record: evidence_pin_membership.json regenerated after the first portion's records entered the tree in <Z1's short hash>`.
   Push and verify. **Commit Z1b.**

**Act 2 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"`: exit 0. Copy it to
   `<scratchpad>/guard_e.json` the way act 0 does, and record **the end-run blob**. Then restore `guard_state.json`
   by rule 6.
2. `python -I records/cowork/audit_sizing/scripts/cmp_guard.py "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read. **Expected: the summary's run, passing and failing counts equal**, and every tool's exit the same in both.
   Commit nothing, whatever it shows. Report every difference it lists, tool by tool, with each run's exit in both;
   a difference of output with the same exit is reported, not a STOP. **A check that passes in act 0 and fails here
   is a STOP for the report's first line** (the run is over; nothing is undone): name it and give its whole output.

**Act 3 — the report**, `records/cc/reports/cc_report_audit_portion1_records_landing_2026_12_16.md`, in plain
English. It holds:
- the first checks, each value read with its command, and the Python version;
- act 0's summary and R-9's condition;
- each commit with its `--stat`;
- the evidence-pin check's exit and first line;
- act 2's comparison output and blobs;
- the number of untracked paths left;
- **for the next Cowork sitting:** `git diff --stat 2a207b8acc HEAD -- STATUS.md DECISIONS.md tools/audit/nongating_apparatus_rows.json`,
  which must print nothing (report it if it does; not a STOP);
- the self-check, against `docs/rules/self_check.md` and `docs/rules/conventions.md`, with the five items of §1's
  order (ii), over what this run did (the files landed are not read, rule 9).

A finding is recorded for the Cowork side, not fixed. Keep commit and blob hashes out of the report's last 25
non-empty lines: the filing-convention guard reads a document's closing lines for a hash beside words of the kind
*removed* or *retired*. Stage the report alone, with the subject `report: the first portion's records landing run, <the run's date>`.
Push and verify.

Your closing message says in short:
- which commits landed;
- the evidence-pin check's exit, and whether Z1b landed;
- whether act 2 equaled act 0;
- on a stop, at which step and why.

## 4. What this run does not do

- It changes no analysis code, test, golden, corpus, tool under `tools/` or specification, decides no algorithm, and
  ratifies nothing.
- It edits no file but `guard_state.json` (restored) and, only on act 1 step 3's exit 1,
  `tools/audit/evidence_pin_membership.json`.
- It runs no check script of the audit and does not touch `tools/audit/specaudit/`.
- It lands the files of §2 check 7 as they stand on disk, and edits none of them.
