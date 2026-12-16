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
there.** The device has no scratch folder and `/tmp` there is not writable: a file the shell writes goes beside the
records it serves. **A line range or a count put into a reader's brief is read at its object first.** A file given to
a subagent is staged first and given by its staged path. Edit on a container copy with the Edit tool, land with
`device_commit_files` guarded by the device file's modification time, prove by `git hash-object` on both sides. Do not
list the repository's root folder or `records/cowork/handoff/`. For a file not in git, a heading list is printed by a
short Python script over the staged copy; to find passages, a Python script may print line numbers only, never content.
`git ls-files -o` on a whole folder lists ignored files too and is slow on the device: name the folders. The
modification time in milliseconds for the landing guard: `stat -c '%.3Y' <path>` on the device, not a folder listing.
**A landing call waits for the edit it lands; never send both in one parallel batch.**

## State (session of 2026-12-16 from 01:50, `claude-opus-5-5`)

- **Pace (R-2):** step in hand: the audit's sizing run. Done in 1 sitting: its dispatch
  `records/cc/instructions/cc_instruction_audit_sizing_run_2026_12_16.md`, with the generator patch, the taggers' brief,
  two expected outputs and seven scripts under `records/cowork/audit_sizing/`; every expected value rebuilt on a clone
  of the central repository at `ba72321172…`; checked by a fresh reader, its upheld findings corrected, the corrections checked by a second, whose own
  findings were corrected and not checked by a third (the dispatch's banner).
- **The design of the last sitting, as written into the dispatch** (each part checked at its source), with these
  changes, each with its ground [checked]:
  (1) a third population counted apart: the 26 tracked C++ files under `src/` outside `src/composing/` that include a
  path containing `composing/` (the notation bridges and their tests, menus, preferences), since DT-26, made a rule of
  the audit at 01:39, asks that an enumeration's own scope be checked;
  (2) the generator extracted only from files its July tags mark deep, and writes those tags: the new mode
  `--layer specaudit` extracts from every code file and writes no July tag (DT-21);
  (3) "tuning" in the design is the temperaments under `intonation/`, tagged `outside`; the priors and weights a layer
  judges with are that layer's (`FRAMEWORK.md` §3.3); writing the reading back and displaying it gets its own tag,
  `write-back`, since §1.1 makes it part of what the analysis does while no §5 block charters it, so the next surface
  rules on its scope;
  (4) the extraction is checked on today's code by a fresh reader's hand count on three files drawn by seed (#19);
  the writer's own hand count agrees exactly. Found doing it: a constructor with a member-initializer list is counted
  but named by its last initializer; the patch adds this to the generator's stated limits;
  (5) the status takes `unclear` beside survives, retires and partly retires, never guessed (#1);
  (6) declared before the run: the second tagger agrees on at least 17 of 20 tags and 17 of 20 statuses.
- **Corrected** [checked: `git ls-tree -r` at `ba72321172…`]: the surface's §1 item 11 said 256 tracked files under
  `src/composing/`; there are 255. Corrected in place, both former wordings kept (the file is not yet in git).
- **Staleness fixed in the standing file** (the user's rule of 2026-09-22): §3 names the specification files' blobs of
  commit `8409830204…`; §4 records the pre-audit run as done and the audit as open, with its standing reads ruled;
  Owed item 5's §10 entry recorded as settled by the record.
- **Open with the user:** nothing to rule.
- **Carried, unchanged:** `tools/audit/claude_md_finer_archive.json` modified, not touched; ten files under
  `scratch_artifacts/` the user may delete; 141 `tmp_obj_*` files under `.git/objects`, none a lock file.
- **Not yet committed:** this file, the standing file, the rulings log's four entries of 2026-12-16, 01:39, the
  surface, and the dispatch with its files under `records/cowork/audit_sizing/`. They go with the run's act 1.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,752.
- Their modification times: 1795856653, 1797373985, 1797374192 [checked: `stat` on the device, 2026-12-16 from
  01:50; all equal to the values recorded, so none was read again]. The run changes none of the three.
- **Errors, classed:** one of the last sitting's, corrected above (a count of files given as 256). This sitting's,
  all caught before landing: the brief cited §1.1 for putting write-back outside the analysis, the opposite of what
  §1.1 says (a citation not read for that claim; found by the fresh reader); the patch file's banner kept an earlier
  blob after a change (found by the fresh reader); a fault procedure, a batch listing and the order of the merges that
  could not be followed as written (found by the fresh reader); a weak first draw for the hand check and a dash a
  Windows console may not encode (found by the writer). None is one of the seven degradation tells; the first is close
  to one, so a second like it would mean handing over.

## Next

1. **Claude Code runs the sizing run** (who does what, item 1).
2. **A new Cowork session verifies the run at the objects** (its report, the commits, the tag table and counts under
   `tools/audit/specaudit/`), then writes the surface on how the audit is cut and ordered, with: the sizes per tag and
   status; the threshold and first portion of ruling (2) of 01:39; whether populations B (measurement tools) and C
   (code outside the module that includes it) are in the audit; the second tagger's disagreements and every `unclear`
   status, each settled by a look-up where the record can; the scope of `write-back`; how the run's statuses map to P2's
   RETIRES (R1 to R9) and SURVIVES; and the wordings of ruling (4)'s five rules. The tag table's free-text reasons
   become a read of the blind pass, so the withholding script of ruling (1) must cover them.

## Who does what

1. **Now: the user** opens Claude Code on `C:\s\MS`, selects Opus (`claude-opus-5-5`), effort medium [judgment: the
   taggers' judgment is the run's substance, the rules are fixed in the brief and a second tagger measures the result],
   and pastes: "Read and execute `records/cc/instructions/cc_instruction_audit_sizing_run_2026_12_16.md`. Your first
   tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel
   with it. Then follow the order it gives."
2. **When Claude Code has reported: the user** selects Opus (`claude-opus-5-5`), effort high [judgment: verifying a
   judgment run and writing a full-form surface], starts a new Cowork session attached to `C:\s\MS`, and pastes:
   "C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Your first act is to stage that file with
   device_stage_files and read the staged copy with the Read tool; use no device shell before you have read it."
3. This session writes nothing further once this file is landed; it answers questions from what it has read.
