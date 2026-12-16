# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files on the computer are read as staged copies, never with `cat`, `sed`, `grep`, `wc`, `awk`, `head`,
`tail` or `diff` in the device shell** (`docs/rules/conventions.md` lines 375 to 416). Container files (staged copies,
the session's own scratch) and git object output may be read with shell text utilities (R-6 of the retrospective,
ratified 2026-12-15, 18:52). The device shell is for git object queries (`git hash-object`, `git rev-parse`,
`git cat-file`, `git ls-tree`, `git show <hash>:<path>`, `git grep` on `HEAD`, `git diff <blob> <blob>`),
`git ls-files -m` and `-o`, `stat` for the session-start comparison, and running scripts. **No `git status` in any
form and no `git diff` of the whole tree there.** The device has no scratch folder and `/tmp` there is not writable.
**A line range or a count put into a reader's brief is read at its object first.** Edit on a container copy, land
with `device_commit_files` guarded by the device file's modification time, prove by `git hash-object` on both sides.
Do not list the repository's root folder or `records/cowork/handoff/`. **A landing call waits for the edit it lands.**
A clone of the central repository in the container (`git clone --filter=blob:none`, sparse checkout,
`core.autocrlf true`) gives the device's blobs; a dispatch's tools are built and tested there.

## State (session of 2026-12-16 from 11:30, `claude-opus-5-5`)

- **Ruled 2026-12-16, 11:17, *as recommended*** (the rulings log, three entries): the settling step's reading C; the
  six mixed units with an L0 or L1 charter in the first portion; the caller units outside the module tagged by unit
  before the first pass. **Open with the user:** nothing to rule.
- **The first portion's dispatch is written and checked:**
  `records/cc/instructions/cc_instruction_audit_portion1_run_2026_12_16.md`, with its brief, two scripts and expected
  outputs under `records/cowork/audit_portion1/`. It lands this step's records (the settling record, its scripts and
  outputs, the surface, the rulings log, this file, the standing file), tags the 44 outside caller units that reading
  C leaves audited (56 outside test folders less 12 exempt; 378 branches, 61 literals) in three batches with a second
  tagger's sample of 20, and writes `tools/audit/specaudit/portion1_rows.csv`: 226 rows of A tagged L0 or L1, 64 rows
  of the six mixed units, and the rows of the outside units tagged L0, L1, or mixed with L0 or L1 [checked: the
  scripts on a clone at `2bcb585bb3`, with made-up tag tables].
- **A reading of the writer's, named in the dispatch:** an outside unit tagged mixed with an L0 or L1 charter joins
  the first portion, as ruling (2) places such units of the module; ruling (3) names only *"their L0 and L1 units"*.
  The run's report lists those units; if the user reads ruling (3) otherwise, they come out of the row list.
- **An outside unit's rows** are one `unit` row plus its branch and literal rows (the scan's own sizing), reconciled
  per unit against `calls_callers.csv`.
- **Carried, unchanged:** `tools/audit/claude_md_finer_archive.json` modified, not touched; eleven files under
  `scratch_artifacts/` the user may delete; 141 `tmp_obj_*` files under `.git/objects`, none a lock file.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,752.
- Their modification times: 1795856653, 1797373985, 1797374192 [checked: `stat` on the device, 2026-12-16 at 11:36;
  all equal to the values recorded, so none was read again].
- **Errors, classed:** the dispatch's fresh reader upheld one finding of the first kind (the brief left unclear what a
  file-scope unit holds) and five of the second; a second reader, on the corrections only, none of the first kind and
  two of the second; all corrected (the dispatch's banner). None is one of the seven tells.

## Next

1. **The user hands the dispatch to Claude Code** (below).
2. **After that run, a new Cowork session (Opus) verifies it at the objects**: the commits and blobs the dispatch
   predicts, the agreement of the second tagger, the row list's parts; the outside units tagged mixed are put to the
   user only if the report shows any. Then, before the first pass's dispatch: ruling (4)'s five wordings with their
   edit list, put to the user; ruling (1)'s withholding script, checked once against a hand check.

## Who does what

1. **Now: the user** starts Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium [judgment: a landing, a bounded
   tagging batch measured by a second tagger, and a scripted row list], in `C:\s\MS`, and pastes: "Read and execute
   `records/cc/instructions/cc_instruction_audit_portion1_run_2026_12_16.md`. Your first tool call must be one read of
   that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order
   it gives."
2. **Wait** for Claude Code's closing message. Edit no file under `C:\s\MS` while it runs.
3. **Then: the user** selects Opus (`claude-opus-5-5`), effort high [judgment: verification at the objects, then the
   wordings and the withholding script], starts a new Cowork session attached to `C:\s\MS`, and pastes:
   "C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Your first act is to stage that file with
   device_stage_files and read the staged copy with the Read tool; use no device shell before you have read it."
4. This session writes nothing further once this file is landed; it answers questions from what it has read.
