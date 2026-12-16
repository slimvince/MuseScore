# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files on the computer are read as staged copies, never with `cat`, `sed`, `grep`, `wc`, `awk`, `head`,
`tail` or `diff` in the device shell** (`docs/rules/conventions.md` lines 375 to 416). Container files (staged copies,
the session's own scratch) and git object output may be read with shell text utilities (R-6 of the retrospective,
ratified 2026-12-15, 18:52; `conventions.md` follows with the next gathered list).
The device shell is for git object queries (`git hash-object`, `git rev-parse`, `git cat-file`, `git ls-tree`, `git show
<hash>:<path>`, `git grep` on `HEAD`, `git diff <blob> <blob>`), `git ls-files -m` and `git ls-files -o`, `stat` for the
session-start comparison, and running scripts. **No `git status` in any form and no `git diff` of the whole tree
there.** The device has no scratch folder and `/tmp` there is not writable: print to standard output rather than write
a file; a file the shell must write goes beside the records it serves. **A line range or a count put into a reader's
brief is read at its object first.** A file given to a subagent is staged first and given by its staged path. Edit on
a container copy with the Edit tool, land with `device_commit_files` guarded by the device file's modification time,
prove by `git hash-object` on both sides. Do not list the repository's root folder or `records/cowork/handoff/`. For a
file not in git, a heading list is printed by a short Python script over the staged copy; to find passages, a Python
script may print line numbers only, never content. `git ls-files -o` on a whole folder lists ignored files too and is
slow on the device: name the folders. The modification time in milliseconds for the landing guard: `stat -c '%.3Y'
<path>` on the device, not a folder listing. **A landing call waits for the edit it lands; never send both in one
parallel batch.** A clone of the central repository in the container (`git clone --filter=blob:none`, sparse checkout,
`core.autocrlf true`) gives the device's blobs; a dispatch's tools are built and tested there.

## State (session of 2026-12-16 from 09:08, `claude-opus-5-5`)

- **The dispatch is written and checked:**
  `records/cc/instructions/cc_instruction_audit_calls_and_units_run_2026_12_16.md` (Claude Code on Sonnet, effort
  medium). Act 1 lands this step's 16 files; act 2 adds `--calls` to `gen_inventory.py --layer specaudit` (patch
  `records/cowork/audit_calls/gen_inventory_calls_patch_2026_12_16.md`); act 4 checks the scan by hand on three files;
  acts 3 and 5 to 7 cut the 25 mixed files into 233 units (`tools/audit/specaudit_units.py`) and tag them under
  `records/cowork/audit_calls/unit_tagger_brief_2026_12_16.md`, with a second tagger's 30. Its banner records its checks.
- **What the scan gave on the writer's clone** [checked: the clone at `65c6a95e60`, the scan's output]: 32 files
  outside the module reach it (the 26 of population C directly, 6 through a header); 810 of the module's 1,020 names
  are specific (no file outside the module uses or defines them); 155 caller units (137 functions, 18 file scopes) in
  27 files, one outside C (the composing preferences model), 99 of them in 9 files under a `tests/` folder, holding
  584 branches and 358 literals; 542 units name only ambiguous names (1,489 branches, 153 literals), listed apart and
  to be read at the code before their portion is cut; 3,535 candidate call edges inside the module. A second route
  (gcc's comment stripper) found the same 1,107 specific and qualified hits. The dispatch's banner states the scan's
  five known limits.
- **Judged:** the scan's edges serve ruling (1)'s settling step as its caller list; reachability through the legacy
  arm is still read at the code by Opus.
- **Open with the user:** nothing to rule.
- **Carried, unchanged:** `tools/audit/claude_md_finer_archive.json` modified, not touched; eleven files under
  `scratch_artifacts/` the user may delete; 141 `tmp_obj_*` files under `.git/objects`, none a lock file.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,752.
- Their modification times: 1795856653, 1797373985, 1797374192 [checked: `stat` on the device, 2026-12-16 at 09:10;
  all equal to the values recorded, so none was read again].
- **Errors, classed:** a commit identifier written into the dispatch before it was read at its object (the sizing
  run's act 1, written `1d4c9d1a0d…`, is `d180a9c1bc…`; found by the writer's check, corrected): a value asserted
  without being derived, one of the seven tells. Four fresh readers in turn (the banner): the
  first found that names a file outside the module defines counted as the module's, so units calling nothing in the
  module were callers, and that arithmetic identities were called DT-26's reconciliation (a defined term glossed, the
  second tell); the rest were faults of design or wording, each corrected. Two tells: handed over at this
  verified stop.

## Next

1. **The user hands the dispatch to Claude Code** (below).
2. **After that run, a new Cowork session (Opus) verifies it at the objects**: the commits and blobs the dispatch
   predicts, the hand check, the unit counts and the agreement; files whose units differ from their file-level tag
   (DT-21) are findings to place. Then ruling (1)'s settling step (Opus), from
   `tools/audit/specaudit/calls_module_edges.csv` and the code; then the first portion's cut (the L0 and L1 rows).
3. **Before the first pass's dispatch:** ruling (4)'s five wordings with their edit list, put to the user; ruling
   (1)'s withholding script, checked once against a hand check.

## Who does what

1. **Now: the user** starts Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium [judgment: mechanical batches
   and bounded tagging, measured by a second tagger], in `C:\s\MS`, and pastes: "Read and execute
   `records/cc/instructions/cc_instruction_audit_calls_and_units_run_2026_12_16.md`. Your first tool call must be one
   read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow
   the order it gives."
2. **Wait** for Claude Code's closing message. Edit no file under `C:\s\MS` while it runs.
3. **Then: the user** selects Opus (`claude-opus-5-5`), effort high [judgment: verification at the objects, then the
   settling step's design], starts a new Cowork session attached to `C:\s\MS`, and pastes:
   "C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Your first act is to stage that file with
   device_stage_files and read the staged copy with the Read tool; use no device shell before you have read it."
4. This session writes nothing further once this file is landed; it answers questions from what it has read.
