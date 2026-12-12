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
`HEAD` `aa7539f1cf`): list it with `device_list_dir`. The measurement-design file sits at the repository's root.

## State (written by the session started 20:56 on 2026-12-12, `claude-opus-5-5`, at its handover)

- **All 27 findings are corrected in the text.** The measurement-design file on disk hashes to `cdb5c65579…` (480,569
  bytes) [checked: `git hash-object` on the device equals the container copy it was written from]; it was `fb0e784a48…`
  before the first edit [checked]. `git diff` limited to that path shows the first changed passage at line 3972, inside
  the portion (§C5.19 to §C5.24) [checked]. Each answer of
  `records/cowork/measurement_design_ch5/portion3_reader_findings_answers_2026_12_12.md` was applied as written, its
  [reading] marks kept; status lines of M-S52 to M-S59 and the banner now say "checked by a fresh reader, its findings
  corrected (§C5.24); not ratified". §C5.19 gained a paragraph naming what the corrections change in the measurement
  (none changes an algorithm of the analysis or a ratified statement). §C5.24 is rewritten as §C5.18 is: the reader,
  the verdicts, the three choices for the ratification surface (agreement at coverage and the stop; who computes the
  ground truth's metric class, one alternative being an L1 change; Duc's fraction form, OQ-M25).
- **Weighed and written** (§C5.24, M-S54): (i) and (ii) on L2-S40's defense and falsifier and L2-S42's withheld mass
  *"per span"* [checked: the L2 file, lines 1826 to 1975, read by this sitting]; (iii) the DCML tutorial's *Solution 2*.
  For (iii) a read-only script over every held `harmonies/*.tsv` with `alt_label` found: of 4,353 alternatives, 299
  write a phrase mark, 278 the same as the main reading, 21 only in the alternative [checked]. So ratified M-S47 (c)'s
  clause *"carry no alternative"* is wider than the held tables; M-S47 was not edited; it goes on the surface.
- **A second fresh reader is needed** (§C5.24): about 50 edits, several of them rules the answers derived.
- **Carried:** the reader's findings file (blob `aa6e4dd8a8…`) and its answers file (blob `995ff92bf2…`) under
  `records/cowork/measurement_design_ch5/`, and the census files `census_alternatives.py` (blob `440da4a71c…`) and
  `census_alternatives_2026_12_12.tsv` (blob `727c59260a…`), all untracked. The landing run does not take that folder
  (its §1 check 4: listed, not landed, not a STOP); they wait for the dispatch of *Next*, item 4. The clones' commits
  are not stamped (#16, owed). `HEAD` = `origin/master` = `bcc49bc85c` [checked at this sitting's start].
- **Errors of this session, classed.** One of the seven tells, corrected at once: a Tao and others quotation taken
  from the answers file was first labelled [checked], then relabelled [relayed]. Seams where new text joined old lines
  over 120 characters were found by a length check and rewrapped.
- **Owed, carried:** a run whose first commit lands the rulings log runs, after that commit,
  `gen_evidence_pin_membership.py --check` and, on exit 1, the writing form, a second `--check` and a commit of the
  artifact (this file at commit `474b2bc358`, *State*, the bullet *Owed, found here*). The rulings log is unchanged.
- **Carried, unchanged:** this file at commit `474b2bc358`, *State*, the bullet *Carried, unchanged* (with the F1
  correction recorded in this file's blob `9ac3362f5f…`: the cited line is 3724, in M-S49 (d)).
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- This session: the three files equal those sizes [checked: `stat` on the device]; none read.

## The step in hand

The standing landing run, by Claude Code (*Who does what*). It lands the measurement-design file and this file.

## Next

1. **The standing landing run** (`records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`), now.
2. **Then a new Cowork session: the second fresh reader of the third portion.** First, verify the landing at the git
   objects (the landing commit holds the blob `cdb5c65579…` and this file). Then a fresh subagent is given only §C5.19
   to §C5.24 as corrected, both records of the first reader, the census of alternatives with its script, the sources
   the statements cite, and the ten conventions, reading by the Read tool only; its findings are recorded word for
   word in `records/cowork/measurement_design_ch5/portion3_second_reader_findings_<date>.md`, each checked at its object
   and answered in a file beside it, then corrected in the text, as for the second portion (§C5.18). Judge capacity
   out loud before it.
3. **Then, a sitting of its own:** the ratification surface for the third portion. OQ-M20 and OQ-M21 (an L2 question)
   for the user, with the three choices §C5.24 names; and M-S47 (c)'s clause with the count of 21 (§C5.24 (iii)).
4. **After ratification:** the edit list (terms to §0, status lines) and its dispatch, which also lands the census
   files and the findings and answers files; then chapter 6.

## Who does what

1. **Now: the user** hands the standing landing run to Claude Code. Model: Claude Code with Sonnet, effort low (a
   standing, checked instruction of mechanical acts). Paste: "Read and execute
   `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Your first tool call must be one read of that
   file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it
   gives." Wait for its closing message; do not start a Cowork session before it ends.
2. **Then: the user** starts a new Cowork session. Model `claude-opus-5-5`, effort high (it judges a reader's findings
   against ratified rules and writes corrections). `C:\s\MS` writable. Paste: "C:\s\MS\records\cowork\progress.md: do
   item 2 of its "Next" section, and continue as it says. Your first act is to stage that file with device_stage_files
   and read the staged copy with the Read tool; use no device shell before you have read it."
3. The session started 20:56 on 2026-12-12 writes nothing further once this file is on disk; it answers questions
   from what it has read.
