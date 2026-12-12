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

## State (written by the session started 19:29 on 2026-12-12, `claude-fable-5-2`, at its handover)

- **The finishing run is verified at the git objects** [checked: `git log`, `git diff-tree`, `git ls-remote`, the
  report read whole]. On `f3bdf33814`, in a straight line: `474b2bc358` (this file's former version and the finishing
  instruction), `f62d55bc8c` (`tools/audit/evidence_pin_membership.json` alone, blob `caff599294…`), `864f9863be`
  (`tools/audit/guard_state.json` alone, blob `54c3099978…`: 76 run, 63 passing, 13 failing, 27 historical records, the
  evidence-pin check passing, and that run the only one of the 76 that differs from the state committed before),
  `9102e7a163` (the report alone). `HEAD`, `origin/master` and the server's `master` are `9102e7a163`.
- **Chapter 5's third portion is derived and written, not in git** [checked: the file staged back, blob
  `fb0e784a48…`, 459,627 bytes; before, blob `e8e344089e…`]. It stands at the end of
  `cowork_derived_specification_measurement_design_2026_12_09.md` as §C5.19 to §C5.24: M-S52 and M-S53 (the harmonic
  rhythm), M-S54 to M-S58 (the calibration of the published masses), M-S59 (test pieces, the stop, the ceiling),
  OQ-M20 to OQ-M25, the comparison with today's design (written after the statements) and three audit questions. Three
  status sentences were brought up to date (the file's banner, chapter 5's banner, §C5.13). **It changes no algorithm
  of the analysis.** Not done: the fresh-reader check (§C5.24), the ratification surface, the edit list that moves its
  terms to §0.
- **What the fresh reader is asked to check first** (marked in the text): M-S54's premise (L2's rival forms were read
  at the statements of L2-S40 to L2-S42 only); M-S58 (a) (how the mass of one phrase end is formed, L3-S35 not read);
  M-S59's premise (chapter 4 read at M-S34's opening only; M-S38 by its heading); L3-S4 and the Temperley percentages,
  relayed; M-S58 (d) (from §0's terms and two opening sentences); L2-S35, not read.
- **Added, untracked, not taken by the standing landing run** (it lists them and leaves them): the census of
  alternative labels, `records/cowork/measurement_design_ch5/census_alternatives.py` (blob `440da4a71c…`) and
  `census_alternatives_2026_12_12.tsv` (blob `727c59260a…`): 4,353 of 246,166 label rows in 634 of 1,308 files carry
  an alternative, 1.75 % of the labelled duration, per corpus from none to 12.2 %. Checked against the earlier census on
  ten corpus lines and by a second count on two corpora. The clones' commits are not stamped in it (#16, owed). They
  are landed by the dispatch that applies the portion after ratification.
- **The model.** The standing file §1 item 23 names `claude-opus-5-5` for a deriving sitting. This session said so
  before deriving and stopped; the user answered "continue on Fable" (19:35).
- **A correction to F1** [checked: `git grep` on `HEAD`]. The line that cites *"the L3 specification, lines 787 to
  796"* is line 3724 of the measurement-design file, in M-S49 (d). The former file's "M-S52 (d)" came from the Claude
  Code report of the DCML run; no M-S52 stood in the file then. M-S52 is now the third portion's first statement.
- **Errors of this session, classed.** Waste, no rule broken: the standing file read whole where §1 and §4 were
  needed; the Academia folder listed whole where the question 5 folder was needed; Batch 32's opening read whole where
  its question 5 row was needed. One reversal: the first message said the session was continuing, and it then stopped
  on reading the standing file's model rule. No tell counted; the declared readings above are the nearest thing to
  one. The session is long; it hands over here.
- **Owed, carried:** a run whose first commit lands the rulings log runs, after that commit,
  `gen_evidence_pin_membership.py --check` and, on exit 1, the writing form, a second `--check` and a commit of the
  artifact (this file at commit `474b2bc358`, *State*, the bullet *Owed, found here*). The rulings log is unchanged by
  this session.
- **Carried, unchanged:** this file at commit `474b2bc358`, *State*, the bullet *Carried, unchanged* (F1 as corrected
  above), and its *Next* items 3 and 4.
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- This session: the three files equal their blobs at `9102e7a163` and have those sizes [checked: `git hash-object`,
  `git rev-parse`, `stat`]; none read.

## The step in hand

None. What waits is the standing landing run (*Who does what*).

## Next

1. **Verify the landing run at the git objects** (first act). On `9102e7a163`: a landing commit of exactly two paths,
   both modified: `cowork_derived_specification_measurement_design_2026_12_09.md` at blob `fb0e784a48…` and this file;
   then the report, read whole; then, if the guard run changed `tools/audit/guard_state.json`, a commit of that file
   alone (expected summary 76, 63, 13, 27; if the regenerated file equals the committed one there is no such commit,
   the standing file's Owed item 15); `origin/master` at the last. The two census files stay untracked. If no run was
   made, or it stopped, say so and stop there.
2. **Then the fresh-reader check of the third portion** (the standing file §1 item 24): a fresh subagent, given only
   §C5.19 to §C5.23, the ratified statements they cite, L3-S30 to L3-S36, L2-S35 and L2-S40 to L2-S42, Academia's
   answer 5 with its saved sources (`C:\s\ms-antigravity\academia_chat_2026-12-11\ch5-q5\`), the census of alternatives
   with its script, and the ten conventions; asked to check correctness at the sources, coherence, completeness,
   overstatement, wording and any change of algorithm, and the places named above first. Its findings go word for
   word into `records/cowork/measurement_design_ch5/portion3_reader_findings_<date>.md`; each is then checked at its
   object and answered, and the text corrected. Judge the sitting's capacity out loud before answering them.
3. **Then, a sitting of its own:** the ratification surface for the third portion. OQ-M20 (which outcome and which
   moments carry the calibration claim) is a real choice for the user; OQ-M21 is an L2 question for him.
4. **After ratification:** the edit list (terms to §0, status lines) and its dispatch, which also lands the two census
   files; then chapter 6.

## Who does what

1. **Now: the user** gives Claude Code the standing landing run. Model `claude-sonnet-5-5`, effort medium (a
   mechanical run with stop conditions). Paste: "Read and execute
   `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Your first tool call must be one read of that
   file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it
   gives." Wait for its closing message. Start no Cowork session while it runs. (This session read that instruction
   whole and checked its landing set against the working tree as `tools/audit/changed_paths.py` lists it: the two
   modified files are in the set; the two census files are listed and left; no path it names as a STOP is present.)
2. **After Claude Code's closing message: the user** starts a new Cowork session (`claude-opus-5-5`, effort high: it
   judges a reader's findings on specification statements), `C:\s\MS` writable and `C:\s\ms-antigravity` connected,
   and pastes: "C:\s\MS\records\cowork\progress.md: do item 1 of its "Next" section, and continue as it says. Your
   first act is to stage that file with device_stage_files and read the staged copy with the Read tool; use no device
   shell before you have read it."
3. The session started 19:29 on 2026-12-12 writes nothing further once this file is on disk; it answers questions
   from what it has read.
