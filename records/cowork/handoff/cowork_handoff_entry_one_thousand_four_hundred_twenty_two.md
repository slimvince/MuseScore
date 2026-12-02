# Cowork handoff entry 1422 — 2026-12-02 — RESEARCH REPOSITORY RULED AND ITS INSTRUCTION WRITTEN (NOT CHECKED); §5 QUESTIONS 1 AND 2 RULED; THE INSTRUCTION'S CHECK IS NEXT

**The current entry point.** Entry 1421 stands as written; this entry takes over from it. The rules and the plan in force
are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. The user's words and the files staged are in the log
beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means
this sitting's inference.

## 1. State

- **Session-start values** [checked at the folder listing; equal to entry 1421 §1]: `STATUS.md` 12,041 /
  1795856653795; `DECISIONS.md` 120,603 / 1794081137207.
- **The connected folders:** `C:\s\MS` and `C:\s\ms-antigravity`.
- **Git** [checked: `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master` staged and read]:
  `master` and `origin/master` at `9a3a154692a474bd6c10f03fb58bf200d1ddd52a`.
- **Written by this sitting, not yet in git**, each landed with the commit tool and proved by staging back and comparing
  SHA-1 [checked]:
  - `records/cowork/rulings/cowork_rulings_2026_12_02_research_protection_sitting.md` (6,234 bytes; SHA-1
    `052529520623fba0d8b82ec7047dd6860324ddb5`): Rulings 1 to 3;
  - `records/cc/instructions/cc_instruction_research_repository_2026_12_02.md` (9,880 bytes; SHA-1
    `26bab4a9cde0d904aaf8fad8d2592b901d6e683e`): **written, NOT CHECKED, NOT RUN**;
  - `cowork_research_placement_procedure_2026_12_02.md` (repository root), corrected in place: step 1 now established;
    §5 questions 1 and 2 marked ruled; §6's first bullet removed;
  - `records/cowork/handoff/cowork_rules_and_plan_in_force.md`: one Done line added, the Next line replaced, one input
    added for the measurement-design phase;
  - this entry and its log.
  The sizes and SHA-1 of the procedure, the plan file and this entry are in the log. The files entries 1418 to 1421 list are still not in git
  either. The next landing run takes them all.
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The research folder is not under version control** [checked: a recursive listing of `C:\s\ms-antigravity` holds
   no `.git` and no `.gitignore`; 1,259 files, about 1.1 GB; one file over 50 MB, `temp_pdfs/large_dump.txt`,
   347,203,956 bytes; 331 PDFs in `external_documents`]. `C:\s` also holds `MS-core-api`, `MS-llm-triage`,
   `hncs-emulation` and `reading_pass` (names only; not connected).
2. **Ruling 1, "C"**: the research stays in `C:\s\ms-antigravity` as its own private GitHub repository
   `https://github.com/slimvince/ms-antigravity` (created empty by the user), everything tracked, papers and extracts
   included, except `temp_pdfs/large_dump.txt`. Option B (move into `C:\s\MS`) was weighed against the facts that the
   central repository is recorded in `CLAUDE.md` as the user's fork of MuseScore, that GitHub makes a fork of a public
   repository public with no way to change it (GitHub's documentation, searched this sitting), and that a move would
   make every `C:\s\ms-antigravity` reference stale. Whether `slimvince/MuseScore` is a GitHub fork was not checked on
   GitHub itself.
3. **The instruction for Ruling 1** is written. It is pinned to the analysis repository's tip `9a3a154692…`, commits
   and pushes nothing in `C:\s\MS`, sets `core.autocrlf false` in the new repository, runs `add`, `commit` and `push`
   through PowerShell `Start-Process` (the stall-detector rule of `CLAUDE.md`), and proves the result by the tracked
   file count, `git status --porcelain --ignored` and `git ls-remote`. Its report lands with the next landing run.
4. **Ruling 2, "A"** (§5 question 1): the admission statement is to be written, with three guards (one entry, several
   methods or building blocks admitted; every reading carries its method's name; masses compared only within one method
   until question 2 is ruled), and a note at L2-S35, S36, S38 and S40 that they govern our current method [checked:
   each statement read at `cowork_derived_specification_l2_2026_10_10.md`]. Changes the algorithm as the specification
   defines it. **The wording is not yet drafted;** it is shown to the user before it is written. Where in
   `FRAMEWORK.md` it belongs is not established.
5. **Ruling 3, "4"** (§5 question 2): side by side until a measurement decides; three rival routes onto the
   measurement-design list; every future combination converts through a fitted, declared map (rule U3 of
   `cowork_confidence_contract.md` [checked]) and accounts for shared evidence. Documentation only.
6. **Degradation, judged out loud:** no tell seen in this sitting. It stops here because the instruction must be checked
   by a sitting that did not write it, and because §5 questions 3 to 5 and the wording draft do not fit with that check
   in this sitting.

## 3. The next step

1. **Check the research-repository instruction** at the objects:
   `records/cc/instructions/cc_instruction_research_repository_2026_12_02.md`. In particular, check that its §1 check 2
   still holds (the analysis repository's tip), that its commands are right for Git Bash and PowerShell on this machine,
   that its expected results follow (the count N, the one ignored line), and that its footprint statement matches what
   its acts touch. Correct it where needed, and add the check line to its banner naming this sitting's successor entry.
   Then that sitting, and only that sitting, tells the user to hand it to Claude Code, with the longer opening line
   (the user's rule of 2026-10-26). **The user must not run Antigravity or edit `C:\s\ms-antigravity` while it runs**
   [reading]. After Claude Code returns, verify its report and the remote at the objects.
   **Reading:** the instruction whole; Ruling 1 of the research-protection record; `CLAUDE.md`'s bash-rules section.
2. **Then the placement procedure's §5 questions 3, 4 and 5**, one per turn, each as a decision surface in text with the
   choice question in a later turn. Question 4 (the separate workflow's purpose, asked at 16:21 and unanswered): read
   `docs/llm_triage_design.md` first; `C:\s\MS-llm-triage` exists and may bear on it [reading; not opened].
3. **Then the admission statement's wording** (Ruling 2), drafted and shown to the user before it is written, with
   Ruling 3's two rules beside it.
4. **Then the procedure's step 2, the ledger** (entry 1421 §3 item 2).
5. Carried: entry 1421 §3 items 3 to 5.

**Carried, for the user, not acted on:** as entry 1418.

## 4. Who does what

1. **THE USER opens ONE NEW Cowork session** on `C:\s\MS`, with `C:\s\ms-antigravity` also connected, and pastes this
   as its first message, exactly:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_four_hundred_twenty_two.md: do the first step of its §3 and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

2. **Nothing goes to Claude Code from this sitting.** The research-repository instruction is not to be run until the
   next sitting has checked it and says so.

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
