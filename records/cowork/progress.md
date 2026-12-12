# Progress — the one current-state file (overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git. The full text before the consolidation of 2026-12-11
is `records/cowork/progress_full_before_consolidation_2026_12_11.md`.

**A new session's first act is `device_stage_files` on this file, then the Read tool; no device shell before it.**
**Working-tree files are read as staged copies through the Read tool, never with `cat`, `sed`, `grep` or `wc` in either
shell** (`docs/rules/conventions.md` lines 371 to 412). The device shell is for git object queries (`git hash-object`,
`git rev-parse`, `git cat-file`, `git ls-tree`, `git show <hash>:<path>`, `git grep` on `HEAD`) and for running
scripts. **No `git status` and no `git diff` of the whole tree there:** one left `.git/index.lock` behind this sitting
(*Errors*); a `git diff` limited to one path left none. *When in Rome* is a nested clone under
`tools/dcml/when_in_rome` (its `HEAD` `aa7539f1cf`): list it with `device_list_dir`.

## State (written by the session started 18:46 on 2026-12-12, `claude-fable-5-2`, at its handover)

- **Batch 34 is written and on disk, not committed**: `reading_pass/research_sorting.md`, blob `b32b3175da…` [checked:
  `git hash-object` on the device after the write, equal to the container copy's]. Against the current commit
  `190fd4570c` it has 2 changed lines (25 and 77) and 205 added ones at line 10928, which are Batches 33 and 34
  [checked: `git diff --numstat` on that path and its hunk headers]. Batch 33 was written by the session started about 18:29.
- **What Batch 34 is:** the other three folders of Academia's unrequested research of 2026-12-11 (jazz benchmark,
  MusicXML stress cases, cross-format differences), one routing row each, no ledger entry, by Batch 33's fitting. The
  five Markdown reports were read in full; no workbook, script, score or PDF was opened. All seven folders are now
  routed. No contradiction with a statement read; nothing to the next gathered edit list [reading]. Handed on:
  (1) **candidate pair classes for M-S32 (d)**: Clara Schumann songs and Monteverdi madrigals, *When in Rome* against
  DCML, both sides held (5 and 48 `analysis.txt` files at `aa7539f1cf`; the clones `c_schumann_lieder` and
  `monteverdi_madrigals`), not among M-S32 (d)'s four classes; M-S9 (a) and M-S36 are not yet checked for them;
  (2) a match of note content does not show that labels sit on the same bars (ABC Op. 131 vii), for the alignment
  rule M-S32 (d) 3 and 4 require; (3) Academia's computed sizes for an applied chord written against a change of key
  (M-S29 (c) 3, M-S39): recorded figures only (#19); (4) the stress suite's home is rows N-123 and N-124 and the build
  phase's tests, and its expected readings are not ground truth; (5) the five DCML sub-corpora the jazz reports
  recommend are held as clones; no source is admitted or fetched; (6) our `ABC` and `when_in_rome` clones are
  shallow, so a commit that is not held may lie on either side of our tip.
- **Also on disk, not committed:** the standing file, blob `f619548d88…` [checked this session: `git hash-object`],
  carrying the DCML-vocabulary edit list's §3 (the surface's edit (13), staleness fixes (a) to (d), the application
  commit `38b4829e8b…`); and this file.
- **Kept from the session started about 18:25, whose version of this file was never committed:** the application run
  of the DCML cadence vocabulary is verified at the git objects (route C). Three commits in a straight line on
  `4ee2f51e8a`: `48949408fd` (the Cowork side's 13 files), `38b4829e8b` (the two specification files),
  `190fd4570c` (the report). Both specification files stand at the list's H4 after-blobs: the L3 file
  `6b1d31e333…` (286,465 bytes), the measurement-design file `e8e344089e…` (402,585 bytes). The report (blob
  `ef691c78d4…`) was read whole: no stop; the guard's end run equal to its start run (76 runs, 62 passing, 14
  failing, 27 historical records). [This session: `HEAD` and `origin/master` are both `190fd4570c`, `git rev-parse`.]
- **Landing preflight** [checked on the device this session]: the tracked files that differ from `HEAD` are exactly
  the three above; the standing landing run's file equals its blob at `HEAD`, and its banner records a check after
  its latest correction; the one untracked file under `records/cc/instructions/` is the `-1.md` file that run
  excepts. That run's check 2a was not run here.
- **Errors of this session, classed.** (1) Against the device-shell bound: one `git diff --name-only HEAD` over the
  whole tree; it left an empty `.git/index.lock`, moved to `.git/stale-index-lock-cowork-2026-12-12`; no `.git/index.lock` remains [checked: listing]. The user may delete
  the stale file. (2) Wordings caught by the self-check of Batch 34 and fixed before the write: an unjudged
  claim that the suite lacks an oracle; case 12 called N-124's control; *movements* for pairs; an incomplete inclusion
  rule; *almost every source*; a paraphrase of the measure numbers; a clause contradicting its own point (d);
  *the heading* for a heading's opening words.
  (3) The session ran on `claude-fable-5-2`, not the `claude-opus-5-5` this file named; the user was told at its
  start. None is one of the seven tells. No tell counted.
- **Carried, unchanged:** the surface's §8 open points for the user; the edit list's §1 item 6 (a) and (b) (M-S48
  (a)'s ambiguous clause; *1̂* against *^1*, which is also F2); F1 (the measurement-design file's M-S52 (d) and M-S49
  (d), its line 3724, cite *"the L3 specification, lines 787 to 796"* for rules R3 to R5, which stand at lines 795 to
  804 since edit 8 [relayed]); F3 (the new DCML entry beside L3-S17 carries no *Defense* line, as the other entries
  there do; whether the surface's weighing of alternatives supplies one is not judged); the report's two findings of
  2026-12-12 (*side A*/*side B* undefined in the measurement-design file, first use line 3476; *block* for lines
  between two `||`) and the L2 terms table's wording of an applied chord's degree, all to the next gathered list;
  *figure* for a reported value: OI-229. The sorting work (wave 11, next item N-305); found-not-settled items (a),
  (c) to (f), (h); offered, not put: an Academia question on test annotations seen by a language model, OQ-L2-20; the
  *right place, wrong type* breakdown; never landed: `scratch_artifacts/`, the untracked `-1.md` instruction,
  `bwv1049_03_presto.mscx`; `tools/audit/claude_md_finer_archive.json` modified, never staged. 400 untracked paths
  remained at the last landing report [relayed].
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- This session: the three files equal their blobs at `HEAD`, the commit the values were recorded at [checked:
  `git hash-object` against `git rev-parse`]; modification times not read.

## The step in hand

None. Item 1 of the former "Next" (Batch 34) is done and on disk. What waits is the landing run (*Who does what*).

## Next

1. **Verify the landing run at the git objects** (first act): the landing commit shows exactly
   `reading_pass/research_sorting.md` (blob `b32b3175da…`), the standing file (blob `f619548d88…`) and this file, each
   as modified, and any untracked writing-side file the run found; `origin/master` at the run's last commit; the
   report read whole; the end-state guard result. If no landing run was made, or it stopped, say so and stop there.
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

1. **Now: the user** gives Claude Code the standing landing run. Model `claude-sonnet-5-5`, effort medium (a
   mechanical batch with stop conditions and a self-check). Paste: "Read and execute
   `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Your first tool call must be one read of that
   file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it
   gives." Wait for its closing message. Start no Cowork session while it runs.
2. **After Claude Code's closing message: the user** starts a new Cowork session (`claude-opus-5-5`, effort high:
   it derives specification statements), `C:\s\MS` writable and `C:\s\ms-antigravity` connected, and pastes:
   "C:\s\MS\records\cowork\progress.md: do item 1 of its "Next" section, and continue as it says. Your first act is to
   stage that file with device_stage_files and read the staged copy with the Read tool; use no device shell before you
   have read it."
3. The session started 18:46 on 2026-12-12 writes nothing further once this file is on disk; it answers questions
   from what it has read.
