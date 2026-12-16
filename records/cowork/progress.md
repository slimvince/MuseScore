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

## State (session of 2026-12-16 from 12:22, `claude-opus-5-5`)

- **The first portion's run is verified at the objects** (commits `1e52fe90ed` to `8448d7d714`; no Y1b): every landed
  blob as its dispatch gives, the second tagger 16 of 20, the row list 293 rows, addresses unique [checked: `git log`,
  `git ls-tree`, `git show` on the device; the surface's §0].
- **Ruled 2026-12-16, 13:07, *as recommended*** (the rulings log, two entries), on
  `ratification_surfaces/cowork_audit_rules_wordings_surface_2026_12_16.md`: (1) A, the mixed outside unit
  `notationcomposingbridgehelpers.h` stays in the first portion; (2) A, the five rules of how the audit is run (from
  DT-20, DT-21, DT-26, C31 (a), C40's method half) adopted as worded. **Open with the user:** nothing to rule.
- **Written and landed on the device, not yet in git:** the surface; the edit list
  `records/cowork/edit_lists/edit_list_audit_rules_2026_12_16.md` (14 edits to `PHASE_CONSTRAINTS_AND_STOP_RULES.md`,
  filled, dry run applied, expected blob `0e301ee08d…`); `records/cowork/audit_withholding/` (ruling (1)'s withholding
  script, checked once against a hand check, three rounds); the rulings log; the standing file (§4 item 4's "Next in
  it" brought up to date); this file; and the dispatch below.
- **The dispatch** `records/cc/instructions/cc_instruction_audit_rules_landing_run_2026_12_16.md` lands those files,
  applies the edit list, regenerates what that makes stale, and runs the guards at the start and the end. Checked by a
  fresh reader (its banner).
- **For the first pass's dispatch** (from the withholding script): the boot conflicts. `STATUS.md` names open-items
  identifiers six times, and `cowork_audit_protocol.md` lines 1 to 176 nine times; that dispatch's writer settles both.
- **Carried, unchanged:** `tools/audit/claude_md_finer_archive.json` modified, not touched; eleven files under
  `scratch_artifacts/` the user may delete; 141 `tmp_obj_*` files under `.git/objects`, none a lock file.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,752.
- Their modification times: 1795856653, 1797373985, 1797374192 [the first portion's run changed none of the three:
  `git diff --stat 2bcb585bb3 8448d7d714` on them prints nothing].
- **Errors, classed:** two fresh readers upheld eight findings of the first kind and fifteen of the second on the
  surface, the list and the script; all corrected (the surface's §4). In the hand checks this session misnumbered one
  text's lines and missed one path the script found (the record says where). None is one of the seven tells.

## Next

1. **The user hands the dispatch to Claude Code** (below).
2. **After that run, a new Cowork session (Opus)** verifies it at the objects (the commits, `PHASE_CONSTRAINTS_AND_STOP_RULES.md`
   at `0e301ee08d…`, the guard comparison), then writes the first pass's dispatch for the first portion's 293 rows:
   blind (P5, P8), Sonnet writing the verdicts (ruling (2) of 01:39), the threshold and the 120 rows Opus checks
   (the rulings log, 09:05, question 6), the five rules of §2.2, and the withholding script run on it before release.

## Who does what

1. **Now: the user** starts Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium [judgment: a landing and one
   established applier run, every result predicted], in `C:\s\MS`, and pastes: "Read and execute
   `records/cc/instructions/cc_instruction_audit_rules_landing_run_2026_12_16.md`. Your first tool call must be one
   read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow
   the order it gives."
2. **Wait** for Claude Code's closing message. Edit no file under `C:\s\MS` while it runs.
3. **Then: the user** selects Opus (`claude-opus-5-5`), effort high [judgment: verification at the objects, then a
   blind pass's dispatch], starts a new Cowork session attached to `C:\s\MS`, and pastes:
   "C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Your first act is to stage that file with
   device_stage_files and read the staged copy with the Read tool; use no device shell before you have read it."
