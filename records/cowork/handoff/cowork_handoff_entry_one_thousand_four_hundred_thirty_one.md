# Cowork handoff entry 1431 — 2026-12-02 — THE REGENERATION DISPATCH CHECKED, NO CORRECTION, AND HANDED TO THE USER FOR CLAUDE CODE

**The current entry point.** Entry 1430 stands as written; this entry takes over from it. The rules and the plan in force
are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. The user's words and the files staged are in the log
beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means
this sitting's inference.

## 1. State

- **Session-start values** [checked at the folder listings]: `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md`
  120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416 (all equal to entry
  1430 §1).
- **The connected folders:** `C:\s\MS` and `C:\s\ms-antigravity`.
- **Git** [checked at the three reference files]: analysis repository `master` = `origin/master` at
  `5c5ec2588c4cbdfe20abad9a283b44189b1bed24`. Research repository not read.
- **Written by this sitting, not yet in git**, each landed with the commit tool and proved by staging back and comparing
  [checked]: `records/cc/instructions/cc_instruction_regeneration_after_admission_statement_2026_12_02.md` (the status
  line and one check paragraph in its banner; nothing else); `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
  (one Done line, the Next line, the provenance line); this entry and its log.
- **Still not in git from earlier sittings:** entries 1429 and 1430 with their logs, and their changes to the standing
  file; the regeneration run lands them in its act 1.
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The dispatch's account of the tools holds** [checked at each tool's `main` and `__main__` block]: each of the eight
   gives 1 on a difference and 2 on a STOP; the writing form is the tool run without `--check`; each `--check` compares
   with the artifact as it stands on disk (`at_tree` and the population tools' `open` read the working file), so the
   second `--check` after a writing form can give 0 before anything is committed.
2. **The order of act 3 is forced as the dispatch says** [checked at the code]: `gen_l0_l1_outgoing_population.py` and
   `gen_l3_outgoing_population.py` read `tools/audit/specification_document_set.json`; `gen_per_session_reading.py`
   reads `tools/audit/session_start_read_size.json` and stops on a difference from its in-process measurement, and calls
   `gen_defense_share.build()` in-process rather than reading `defense_share.json`. The only other artifacts the six read
   (`artifact_inventory.json`, `l3_withheld_documents.json`, `backbone_decisions.json`, `claude_md_finer_archive.json`,
   `claude_md_prune_backlog.json`) are none of the eight's outputs.
3. **The handoff population is the only population of `gen_per_session_reading.py` a landing moves** [checked at its
   folder and prefix constants]: its dispatch and report populations are fixed to the L3 comparison-tabulation prefixes,
   so the run's own report and instruction do not move it; the handoff entries the landing commit adds do, and are
   admitted.
4. **The four commits the dispatch names by full hash exist under those hashes** [checked, `gitobj.py`, each hash
   recomputed]: `f16ecec683…` → `163c5d3982…` → `30754a4635…` → `5c5ec2588c…`, each the parent of the next. Their
   paths are as entry 1429 §2 item 1 found them [relayed]; the dispatch has Claude Code confirm them at act 2.
5. **The guard state on disk** [checked, staged copy]: 83 run, 70 passing, 13 failing, none of the eight among the
   failing, no unclassified guard. Its carriage returns (Windows line ends) do not break §1 check 4's clause: the
   repository's `.gitattributes` sets `* text=auto`, so `git hash-object` normalizes before hashing [reading].
6. **The dispatch agrees with the landing instruction's §1 check 4, §2 and act 2** where it takes them over [checked];
   it drops the research-repository instruction and its two reports from the landing set because they landed in
   `18d87997ce` (entry 1429 §2 item 1) [relayed], and the axis draft is covered by its root `cowork_*.md` clause.
7. **No correction made.** The banner records the check; the status line now reads checked.
8. **Degradation, judged out loud:** no tell from the user's list seen. Nothing ran in the device shell.

## 3. The next step

1. **The regeneration run, by Claude Code**, when the user hands it over (§4). Model for Claude Code:
   `claude-opus-5-5` [reading: a mechanical run of the landing run's kind]. While it runs, nothing is written under
   `records/cowork/handoff/` or `records/cowork/rulings/` (the standing file §2 item 12).
2. **Then a new Cowork sitting verifies the run at the objects**: the three git reference files; each commit of the run
   and its trees down to each changed path, by `gitobj.py`; each regenerated artifact's two blobs, by `blobout.py`,
   where the report names a movement; the report whole; Claude Code's closing message, treated as unverified. It checks
   that the landing commit holds exactly the paths the report lists and that each landed blob equals the file on disk.
3. **Then** entry 1429 §3 item 2, the placement procedure's step 2, the ledger, as written there.

**Carried, for the user, not acted on:** as entry 1424.

## 4. Who does what

1. **THE USER opens ONE NEW Claude Code session** in `C:\s\MS` and pastes this as its first message, exactly:

   ```
   Read and execute `records/cc/instructions/cc_instruction_regeneration_after_admission_statement_2026_12_02.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. **Wait for Claude Code's closing message.** Do not open a Cowork session, and write nothing in the repository, while
   it runs.
3. **When it has finished**, open ONE NEW Cowork session on `C:\s\MS`, with `C:\s\ms-antigravity` also connected, and
   paste this as its first message, exactly, with Claude Code's closing message pasted after it:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_four_hundred_thirty_one.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
