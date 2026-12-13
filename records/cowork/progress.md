# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files are read as staged copies through the Read tool, never with `cat`, `sed`, `grep` or `wc` in either
shell, container copies included** (`docs/rules/conventions.md` lines 371 to 412). The device shell is for git object
queries (`git hash-object`, `git rev-parse`, `git cat-file`, `git ls-tree`, `git show <hash>:<path>`, `git grep` on
`HEAD`), `git ls-files -m` and `git ls-files -o` (neither leaves a lock), and running scripts. **No `git status` in any
form and no `git diff` of the whole tree there** (one left `.git/index.lock` behind). The measurement-design file's
statement headings: `git hash-object -w` on it, then `git show <blob> | grep -n '^\*\*M-S'`, then the Read tool with an
offset. **A line range put into a reader's brief is read at its object first, never estimated.**

## State (written by the session started 13:16 on 2026-12-13, `claude-opus-5-5`)

- **The third portion's edit list and its dispatch are written and checked, not run:**
  `records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion3_2026_12_13.md` (48 edits, one file,
  blob `3d7181c7bd…`) and `records/cc/instructions/cc_instruction_chapter5_portion3_application_2026_12_13.md`.
  The applier, run here on a copy, applied all 48 (checks C1 to C4 true), the target going from blob `12ca5bf4bb…` to
  `07be24306d…` [checked]. A fresh reader checked the list: adopted words exact, way (A) fully removed, no algorithm change; its other
  findings were upheld at the file and applied before the blobs were taken (the list's §1 item 9).
- **Flagged for the user, words this side wrote where the ruling adopted a sense** (the edit list's §1 item 3): M-S47
  (c)'s clause (Edit 11), named by the ruling; M-S59 (b) and its heading (Edits 36, 37); the narrowing sentences in the
  two banners (Edits 2, 8); §C5.19's point (1) (Edit 15). A correction before the run changes the expected blob, and
  the dispatch is then re-checked by the writing side before it is handed over.
- **Checked here:** the standing landing run does take `reading_pass/` (its instruction's §0, line 13, and the landing
  set at lines 118 and 180, read at the git object); this dispatch lands Batches 35 and 36 itself.
  `gen_evidence_pin_membership.py --check` exits 0 with the rulings log as it stands on disk, so the dispatch expects 0
  and carries the owed exit-1 branch.
- **Errors of this session, classed:** (1) two counts in the first draft never derived (22 terms where §C5.19 names
  20; *five* clauses where six were kept), caught by the reader and corrected: one degradation tell, made twice, so this
  session hands over here. (2) Two slips against this file's shell rule, neither leaving a lock or changing a file: a
  `git status --porcelain` limited to paths, and a `cat` of a working-tree file with its output discarded.
- **Found, carried to the next gathered list with F1:** M-S49 (e) 2 cites the L3 specification's line 848 for the
  *Subdominant half cadence* row, which stands at line 859 of the L3 file at blob `6b1d31e333…` [checked]; whether
  M-S49 (e) 1's lines 1659 to 1661 moved was not checked.
- **Carried, unchanged:** this file at commit `474b2bc358`, *State*, the bullet *Carried, unchanged* (F1 corrected:
  the cited line is 3724, in M-S49 (d)). The clones' commits are not stamped (#16, owed).
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- This session: the three files equal those sizes [checked: the device's listing]; none read.

## The step in hand

Chapter 5's third portion, applied by Claude Code under the dispatch, then verified at the git objects.

## Next

1. **Claude Code runs the dispatch** (*Who does what*, item 1).
2. **A new Cowork session verifies the run at the git objects** (the report, the commits, the target file's blob
   against the edit list's H4), and, if it holds, records chapter 5 as ratified and applied in the standing file's §3
   and §4 (documentation only).
3. **Then chapter 6**, which takes up Batch 36's key-scope set and the proposal routed beside BS-4 (a). The L3 gaps of
   OQ-M26 (1), (2) and OQ-M27 are owed as an L3 act with its own surface; the user places when.

## Who does what

1. **Now: the user** reads the flagged words if he wishes (the edit list's §1 item 3). If he changes none, he starts
   Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium (a mechanical run with every result predicted), in
   `C:\s\MS`, and pastes:
   "Read and execute `records/cc/instructions/cc_instruction_chapter5_portion3_application_2026_12_13.md`. Your first
   tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel
   with it. Then follow the order it gives."
   He waits for its closing message. If he changes any flagged words, he gives them to this session instead, and runs
   nothing until it has re-checked the list and the dispatch.
2. **After the run: the user** starts a new Cowork session. Model `claude-opus-5-5`, effort low (a verification at the
   objects against predicted values). `C:\s\MS` writable; `C:\s\ms-antigravity` not needed. Paste:
   "C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section, and continue as it says. Your first act is to
   stage that file with device_stage_files and read the staged copy with the Read tool; use no device shell before you
   have read it."
3. This session writes nothing further once this file is on disk, except a correction of flagged words the user gives
   it before the run; it answers questions from what it has read.
