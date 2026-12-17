# CC instruction — the second portion's row-list run: the waiting records and the second portion's files landed, then its row list written by script and committed

> Written 2026-12-17 by the Cowork session started 07:14 (Stockholm) on `records/cowork/progress.md` ("Next", item 1),
> model `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a landing and one
> script run, every result predicted below (the ruling of 2026-12-16, 01:39: Claude Code with Sonnet does the audit's
> mechanical batches). **Use no subagent.** Modeled on the first portion's records landing run
> (`records/cc/instructions/cc_instruction_audit_portion1_records_landing_2026_12_16.md`, which ran and was verified
> at the objects); its guard runs are left out.
>
> **What it is for.** The audit's first portion is certified (the rulings log, 2026-12-17, 07:13). The Cowork side's
> record of its P4 check, that ruling and the progress file are on disk, not in git; so are the second portion's
> script, its expected output, its check script and the dispatch of its blind pass's first run. This run (a) lands
> them in one commit, (b) runs the script that writes the second portion's row list and commits that list, and (c)
> checks the evidence pin.
>
> **Expectations, written before the run** (a surprise is a STOP unless the step says otherwise):
> - every file of §2 check 6's table at the blob it gives [checked: `git hash-object` on the device before release];
> - the script prints exactly the six lines of act 2 and exits 0, and the row list's blob is
>   `1a8b205142ffeb1a10b481cba766a1dc2582f888` [checked: the same script on a clone at the start commit];
> - the evidence-pin check exits 0 [reading: so it did in the last landing runs].
>
> **Checked by a fresh reader:** yes, 2026-12-17, before landing. It reproduced the script's output and blob and found
> no fault of its own beyond the placeholders, now filled; one point on the other dispatch changed the two scripts'
> blobs, which this table now gives. Nothing changed after that but these fills.
>
> The Cowork side writes this file and never runs it. **Algorithm: none.** Records and one audit table only; no
> analysis code, specification, test, golden or measured value changes.
> **If any expected result does not appear, stop at that step and report it, unless the step itself says what to do
> instead.** On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 1.** Lands 8 files in one commit, this file among them.
2. **Act 2.** Runs `records/cowork/audit_portion2/scripts/portion2_rows.py`, which writes
   `tools/audit/specaudit/portion2_rows.csv`, checks its output, and commits that file alone.
3. **Act 3.** Checks the evidence pin.
4. **Act 4.** Writes the report and lands it.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities (no `cat`, `ls`, `grep`
   or `git grep` in the shell); `python tools/audit/changed_paths.py` instead of `git status`, in every form.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Every push is `git push origin master; echo "exit:$?"`. Verify it with `git rev-parse HEAD` and
   `git rev-parse origin/master`: both must give the new commit.
5. Never stage `tools/audit/claude_md_finer_archive.json`, the untracked
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` or
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`, or anything under a `__pycache__/` folder.
6. **The files landed are not read as prose.** Some of them name what the audit's blind passes withhold; reading them
   is not part of this run. Check them by blob only. Run no script this run lands except `portion2_rows.py` in act 2.
7. Edit no file. The only file this run writes is the row list (act 2) and the report (act 4).

## 2. First checks, before any act

0. **The check of this file.** Its banner must record a check by a fresh reader and say which changes, if any, came
   after it. Otherwise STOP, before any other act.
1. **Start time:** `date -Iseconds; echo "exit:$?"`. Its date is **the run's date**.
2. **The tip:** `git rev-parse HEAD` and `git rev-parse origin/master` both give
   `15693d1622fc1711d9aba7bd1aec767f7fc70ca1`, **the start commit**. Otherwise STOP.
3. **The pin:** `git hash-object -w records/cc/instructions/cc_instruction_audit_portion2_rowlist_run_2026_12_17.md; echo "exit:$?"`.
   Record it; it has no expected value.
4. **The two standing checks**, each in its own call: `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`. Each must exit 0; otherwise STOP.
5. **The session-start values.** For each of `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, `git rev-parse 15693d1622:<path>` and `git hash-object <path>` must
   print the same blob. Otherwise report it; that is not a STOP.
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path below, each in its own call; every one must
   print the blob shown. In the table, `a2/` stands for `records/cowork/audit_portion2/` and `ins/` for
   `records/cc/instructions/`; write the full path in every command.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cowork/audit_p4/p4_judgment_portion1_2026_12_17.md` | `7cd080a9eeaa074e810b2c38181cac9e1194aae2` | untracked |
   | `records/cowork/rulings/cowork_rulings_log.md` | `dcb51a5dd58d9ff550bf1816706d0f59aea19c85` | modified |
   | `records/cowork/progress.md` | `d3c7a76aa49b43a391d272e0da50a315a6818d5e` | modified |
   | `a2/scripts/portion2_rows.py` | `0771e1edc11ea1707380b9e6ba526a85a109b972` | untracked |
   | `a2/expected_portion2_rows_stdout_2026_12_17.txt` | `7693b9ba63de990a844fb116d7b17a0a74d8e9cd` | untracked |
   | `a2/p2_batch_check.py` | `4107e606d520f38d239362cfe75707de4a80981f` | untracked |
   | `ins/cc_instruction_audit_portion2_batch1_2026_12_17.md` | `dc6a8b34c236265d038497762081166b3465c2b1` | untracked |
   | `ins/cc_instruction_audit_portion2_rowlist_run_2026_12_17.md` (this file) | the pin of check 3 | untracked |

   **STOP class:** any blob above that differs; any tracked modification other than the two *modified* rows and
   `tools/audit/claude_md_finer_archive.json`; any untracked file under `records/cowork/`, `records/cc/`,
   `ratification_surfaces/`, `open_items/`, `decisions/` or `tools/audit/` that is not in the table, other than the
   two files of rule 5, files under a `__pycache__/` folder and the four old report files git ignores
   (`records/cc/reports/cc_e2d_architecture_review_report.md`, `cc_e2d_investigation_report.md`,
   `cc_e2d_v3c_investigation_report.md`, `cc_foundation_stage0_report.md`). Report the number of other untracked
   paths; it has no expected value.
7. `tools/audit/specaudit/portion2_rows.csv` does not exist yet.
8. **Python.** `python -c "import sys; print(sys.version)"; echo "exit:$?"`. Report the version.

## 3. The acts, in order

**Act 1 — land the 8 files.** Stage exactly the 8 paths of check 6's table, each by its own full path, in one
`git add`. `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_1.txt" 2>&1; echo "exit:$?"`, read:
exactly those 8. Commit with the subject
`record: the first portion's P4 check and its sign-off of 2026-12-17 07:13, the progress file, the second portion's row-list and check scripts, and the dispatches of its row-list run and its blind pass's first run`.
Push and verify. `git show --stat --summary HEAD` into a scratchpad file: 8 files, 6 of them with a `create mode`
line. **The landing commit.**

**Act 2 — the row list.**
1. From the repository's top folder:
   `python -I records/cowork/audit_portion2/scripts/portion2_rows.py tools/audit/specaudit/portion2_rows.csv > "<scratchpad>/rows_out.txt" 2>&1; echo "exit:$?"`.
   **Expected exit 0.** Read the output with the Read tool. It must be these six lines exactly:

   ```
   second portion: rows 2643 (A-L2 2500, A-mixed 104, outside 36, from-P1 3)
     files 72, units 164
     by kind: branches 560, crosslayer 213, decls 108, fields 378, functions 203, literals 1174, unit 7
     by batch: 1: 381, 2: 376, 3: 355, 4: 421, 5: 367, 6: 273, 7: 213, 8: 257
     outside: units 7 (L2 5, mixed 2)
   reconciliation: ok
   ```

   Confirm it also with
   `python -I -c "import sys; a=open(sys.argv[1]).read().splitlines(); b=open(sys.argv[2]).read().splitlines(); print(a==b)" "<scratchpad>/rows_out.txt" records/cowork/audit_portion2/expected_portion2_rows_stdout_2026_12_17.txt; echo "exit:$?"`:
   it prints `True`. Any other exit or output: STOP (exit 3 is a count mismatch, 4 a row already in the first
   portion, 5 a row no batch takes; report the output whole).
2. `git hash-object tools/audit/specaudit/portion2_rows.csv; echo "exit:$?"` gives
   `1a8b205142ffeb1a10b481cba766a1dc2582f888`. Otherwise STOP and leave the file uncommitted.
3. Stage that file alone; `changed_paths.py --staged` lists it alone. Commit with the subject
   `record: the audit's second portion's row list: the audited L2 rows of A, the rows of the mixed units whose earliest charter is L2, the outside caller units tagged L2 or mixed with L2 first, and the 3 rows the first portion's tag check sent to L2 (2,643 rows, 8 batches)`.
   Push and verify. **The row-list commit.** If the run leaves a `__pycache__/` folder under `tools/audit/`, leave it
   unstaged.

**Act 3 — the evidence pin.**
`python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
**expected exit 0**, the output's first line `the evidence pin's class membership re-derives`. Exit 0: commit nothing.
Exit 2, or any exit other than 0 and 1: STOP. **Only on exit 1** (not expected; report it): run
`python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_write.txt" 2>&1; echo "exit:$?"`, then
`--check` again, which must exit 0. Put `git diff -- tools/audit/evidence_pin_membership.json` in a scratchpad file
and report every added and removed line; a line not caused by a path this run added is a STOP. Stage that file
alone and commit with the subject
`record: evidence_pin_membership.json regenerated after the second portion's files entered the tree`. Push and verify.

**Act 4 — the report**, `records/cc/reports/cc_report_audit_portion2_rowlist_run_2026_12_17.md`, in plain English:
the first checks, each value read with its command, and the Python version; each commit with its `--stat`; the
script's output, verbatim, and the row list's blob; the evidence-pin check's exit and first line; the number of
untracked paths left; and a self-check against `docs/rules/self_check.md` and `docs/rules/conventions.md` over what
this run did (the files landed are not read, rule 6). Keep commit and blob hashes out of the report's last 25
non-empty lines. Stage the report alone, with the subject `report: the second portion's row-list run, <the run's date>`
(the blind pass's first run checks that its start commit's subject begins `report: the second portion's row-list run`).
Push and verify. **The report commit is the last commit of this run.**

Your closing message says in short: which commits landed; whether the script's output and the row list's blob were
as expected; the evidence-pin check's exit; on a stop, at which step and why. And, for the user, that the next run is
`records/cc/instructions/cc_instruction_audit_portion2_batch1_2026_12_17.md`, on Opus.

## 4. What this run does not do

It changes no analysis code, test, golden, corpus, specification or tool; decides no algorithm; ratifies nothing;
runs no audit pass and no check script of the audit; and lands the files of §2 check 6 as they stand on disk.
