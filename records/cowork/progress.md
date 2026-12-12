# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files are read as staged copies through the Read tool, never with `cat`, `sed`, `grep` or `wc` in either
shell** (`docs/rules/conventions.md` lines 371 to 412). The device shell is for git object queries (`git hash-object`,
`git rev-parse`, `git cat-file`, `git ls-tree`, `git show <hash>:<path>`, `git grep` on `HEAD`) and for running
scripts. **No `git status` and no `git diff` of the whole tree there** (one left `.git/index.lock` behind); a
`git diff` limited to one path leaves none. *When in Rome* is a nested clone under `tools/dcml/when_in_rome` (its
`HEAD` `aa7539f1cf`): list it with `device_list_dir`.

## State (written by the session started 19:07 on 2026-12-12, `claude-fable-5-2`, at its handover)

- **The landing run is verified at the git objects; it stopped at its act 2.** Landing commit `1d95f0dc8b` on
  `190fd4570c`: exactly three paths, each modified: `reading_pass/research_sorting.md` (blob `b32b3175da…`), the
  standing file (`f619548d88…`), this file's former version (`df258882ee…`). Report commit `f3bdf33814`: the report
  alone (blob `121ed8c8df…`, read whole). `HEAD` and `origin/master` are `f3bdf33814` [checked: `git diff-tree`,
  `git rev-parse`]. Not done by it: its act 2 commit of the artifact, and its act 4, the end-state guard run.
- **Why it stopped** [checked]. `gen_evidence_pin_membership.py --check` exited 1; the run wrote
  `tools/audit/evidence_pin_membership.json` anew and left it uncommitted: on disk blob `caff599294…`, committed
  `fb02ea5d56…`. The difference is one added key, three lines: in the table `named_in_a_ruling_record_but_not_generated`
  → `documents`, the surface `cowork_measurement_design_granularity_surface_2026_12_09.md` with the one record
  `records/cowork/rulings/cowork_rulings_log.md` (`git diff HEAD` on that path; the key's place read in the file).
  **Cause:** the log's entry of 2026-12-09, 22:21 names that surface in its *Provenance* paragraph (the log's lines
  465 to 468), one of the two places the tool reads; no tool writes that surface, so it goes to that table. The entry
  entered git in `15b720374d` (2026-12-11, 09:29, the research-lines run's first commit); the artifact was last
  written in `76f3a67d0d` (2026-12-09) (the tool's own block reader, run over each committed version of the log). No
  member, pin or count moves: 8 members, 6 pinned. `--check` on the rewritten file exits 0 (run on the device).
  **The movement is correct. The stop was correct too:** act 2 admits a movement only where the landing commit caused
  it, and it caused none of this.
- **How it fits the earlier guard result** [checked: `guard_state.json` at each commit]. The 14 failing runs of the
  committed guard state (blob `1a675cb9cd…`, committed in `0a369f7239`, 2026-12-11) include this check, with *"STALE
  vs the derivation"*; at `6ca1896e17` (2026-12-09) it passed (76 runs, 63 passing, 13 failing). The DCML run compared
  its end run with its start run and with that committed state, so the red stood in all three and nothing stopped. The
  reports of the research-lines, chapter 4 and chapter 5 first-portion runs name this difference from the committed
  state; none of those runs wrote the artifact anew.
- **Two wordings of the landing run's report are wrong; its conclusion holds** [checked]: it puts the added key
  *"under route A's table"* (it is in the table of documents no tool writes, outside the pin's class), and it dates
  the staleness by the log's last change, `48949408fd`.
- **Written and checked, not run:** `records/cc/instructions/cc_instruction_landing_run_finish_1d95f0dc8b_2026_12_12.md`
  (*Who does what*). Its expected end-state result was simulated from the two committed guard states with the
  dispatches' `cmp_guard.py` (blob `ee0d0089…`): two differences, the evidence-pin run and `summary`; 76, 63, 13, 27.
- **Owed, found here:** a run whose first commit lands the rulings log does not check the evidence pin, against the
  standing file's §2 item 4 [reading]. The next dispatch that lands the log runs, after that commit,
  `gen_evidence_pin_membership.py --check` and, on exit 1, the writing form, a second `--check` and a commit of the
  artifact, as the landing run's act 2 does. It goes with the standing file's Owed item 6.
- **Errors of this session, classed.** (1) Waste, no rule broken: one script printed all 80 of the log's blocks, and
  the standing file was read whole where §2 was needed. (2) The session ran on `claude-fable-5-2`; the former file
  named `claude-opus-5-5` for a session that derives specification statements, and this one derived none. No tell counted.
- **Carried, unchanged:** the surface's §8 open points for the user; the edit list's §1 item 6 (a) and (b) (M-S48
  (a)'s ambiguous clause; *1̂* against *^1*, which is also F2); F1 (the measurement-design file's M-S52 (d) and M-S49
  (d), its line 3724, cite *"the L3 specification, lines 787 to 796"* for rules R3 to R5, which stand at lines 795 to
  804 since edit 8 [relayed]); F3 (the new DCML entry beside L3-S17 carries no *Defense* line, as the other entries
  there do; whether the surface's weighing of alternatives supplies one is not judged); the report's two findings of
  2026-12-12 (*side A*/*side B* undefined in the measurement-design file, first use line 3476; *block* for lines
  between two `||`) and the L2 terms table's wording of an applied chord's degree, all to the next gathered list;
  *figure* for a reported value: OI-229. The sorting work (wave 11, next item N-305; all seven folders of Academia's
  research of 2026-12-11 routed, Batches 33 and 34 [relayed]); Batch 34's six handed-on points: this file at commit
  `1d95f0dc8b`, *State*, second bullet. Found-not-settled items (a), (c) to (f), (h); offered, not put: an Academia
  question on test annotations seen by a language model, OQ-L2-20; the *right place, wrong type* breakdown; never
  landed: `scratch_artifacts/`, the untracked `-1.md` instruction, `bwv1049_03_presto.mscx`;
  `tools/audit/claude_md_finer_archive.json` listed as modified, equal to its blob. The user may delete
  `.git/stale-index-lock-cowork-2026-12-12`.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- This session: the three files equal their blobs at `f3bdf33814` and have those sizes [checked: `git hash-object`,
  `git rev-parse`, `stat`]; none read.

## The step in hand

None. What waits is the finishing run (*Who does what*).

## Next

1. **Verify the finishing run at the git objects** (first act). On `f3bdf33814`, in a straight line: a commit of this
   file (modified) and the instruction (added); a commit of `tools/audit/evidence_pin_membership.json` alone, blob
   `caff599294…`; if the guard run gave the expected result, a commit of `tools/audit/guard_state.json` alone, its
   summary 76, 63, 13, 27 and the evidence-pin run passing; the report, read whole; `origin/master` at the last. If
   no run was made, or it stopped, say so and stop there.
2. **Then:** chapter 5's third portion (harmonic rhythm, calibration; Academia's question 5), under the
   measurement-design standing reads (the standing file's §4 item 3). Batch 33's benchmark-size row bears on it
   through M-S18. Judge the sitting's capacity out loud before deriving.
3. **Owed, a step of its own:** the surface's §8 points for the user (R5's overtaken condition; which chords L2 may
   publish with an applied target; *none of this vocabulary's types* beside *no cadence*); British spellings in the
   specification files, each site judged, and whether OI-229 covers spelling.
4. **Carried:** the standing file's §4 and its Owed list; Owed item 7 with Academia's rows; the audit questions §C1.5,
   §C2.5, §C3.5, §C4.5's A12, §C5.5, §C5.11 and §C5.17; the reserved-word finding on chapters 1 to 4; OQ-M6 to OQ-M12
   and OQ-M14 to OQ-M19; L3-S8's defense, judged not stale (edit list of 2026-12-11, §1 item 6); Batch 34's candidate
   pair classes for M-S32 (d), for the sitting that next takes up M-S32.

## Who does what

1. **Now: the user** gives Claude Code the finishing instruction, and not the standing landing run again. Model
   `claude-sonnet-5-5`, effort medium (a mechanical run with stop conditions). Paste: "Read and execute
   `records/cc/instructions/cc_instruction_landing_run_finish_1d95f0dc8b_2026_12_12.md`. Your first tool call must be
   one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then
   follow the order it gives." Wait for its closing message. Start no Cowork session while it runs.
2. **After Claude Code's closing message: the user** starts a new Cowork session (`claude-opus-5-5`, effort high:
   it derives specification statements), `C:\s\MS` writable and `C:\s\ms-antigravity` connected, and pastes:
   "C:\s\MS\records\cowork\progress.md: do item 1 of its "Next" section, and continue as it says. Your first act is to
   stage that file with device_stage_files and read the staged copy with the Read tool; use no device shell before you
   have read it."
3. The session started 19:07 on 2026-12-12 writes nothing further once this file and the instruction are on disk; it
   answers questions from what it has read.
