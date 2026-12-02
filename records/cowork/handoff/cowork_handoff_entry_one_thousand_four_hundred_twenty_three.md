# Cowork handoff entry 1423 — 2026-12-02 — THE RESEARCH REPOSITORY PUSHED AND VERIFIED; §5 QUESTIONS 3, 4 AND 5 RULED; THE ADMISSION STATEMENT'S WORDING IS NEXT

**The current entry point.** Entry 1422 stands as written; this entry takes over from it. The rules and the plan in force
are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. The user's words and the files staged are in the log
beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means
this sitting's inference.

## 1. State

- **Session-start values** [checked at the folder listings]: `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md`
  120,603 / 1794081137207 (both equal to entry 1422 §1); `tools/audit/nongating_apparatus_rows.json` 178,066 /
  1788814584416 (entry 1422 recorded none).
- **The connected folders:** `C:\s\MS` and `C:\s\ms-antigravity`.
- **Git, analysis repository** [checked: `.git/HEAD`, `refs/heads/master`, `refs/remotes/origin/master` staged after
  the run]: `master` and `origin/master` at `9a3a154692a474bd6c10f03fb58bf200d1ddd52a`. Nothing was committed there.
- **Git, research repository** [checked: `.git/HEAD`, `refs/heads/main`, `refs/remotes/origin/main`, `.git/config`,
  `.git/index` and the commit object staged and read]: `C:\s\ms-antigravity` on `main` at
  `8ce517e56fa6b87f7151c21d50586b6301d78eec` (the object hashes to its name; message as ordered; author the user's
  GitHub identity); `origin/main` equal; the index holds 1,259 entries, `.gitignore` among them, `large_dump.txt` not;
  `core.autocrlf false`. What GitHub holds rests on Claude Code's `ls-remote` in its report (`HEAD` and
  `refs/heads/main` at that commit, no other branch) [relayed: the repository is private and this container cannot
  sign in].
- **Written by this sitting, not yet in git**, each landed with the commit tool and proved by staging back and comparing
  SHA-1 [checked]; sizes and SHA-1 in the log:
  - `records/cc/instructions/cc_instruction_research_repository_2026_12_02.md`: checked, corrected twice, banner lines
    added; run;
  - `records/cowork/rulings/cowork_rulings_2026_12_02_principle_six_sitting.md`: Rulings 4 to 6;
  - `cowork_research_placement_procedure_2026_12_02.md`: §5 questions 3, 4 and 5 marked ruled; §6's first bullet
    removed;
  - `records/cowork/handoff/cowork_rules_and_plan_in_force.md`: one Done line added, the Next line replaced;
  - this entry and its log.
- **Written by Claude Code, not yet in git:** `records/cc/reports/cc_report_research_repository_stopped.md` (the first
  run) and `records/cc/reports/cc_report_research_repository_8ce517e56f.md` (the second) [checked: both read]. The files
  entries 1418 to 1422 list are still not in git either. The next landing run takes them all.
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The instruction's first check** found the analysis tip unchanged, the research folder's 1,259 files at most three
   levels deep with no `.git`, `.gitignore`, `.gitattributes` or `.gitmodules` anywhere, and the commit identity global
   (`C:\s\MS\.git\config` sets none). Corrected then: the commit-message file into the new `.git`, time limits for the
   long git acts, a proof that no line-ending attribute applies, the credential in the footprint.
2. **Why the first run stopped** [checked: the guard's own `decide()` run in the container on the instruction's
   commands with Windows path rules, Python 3.13 `ntpath`]: `tools/audit/shell_read_guard.py` treats a `/c/…` path as
   relative, so as inside `C:\s\MS`, and refused `ls /c/s/ms-antigravity`; written `C:/s/ms-antigravity` it is outside
   and admitted, as the guard's `outside_repo` is designed to admit outside paths. `find` is not a guarded utility, so
   Claude Code's statement that checks 5 and 6 were refused was its inference, not the hook's verdict. The first check
   missed act 4's `git status`, which the guard refuses whatever its path; replaced by three `git ls-files` forms. The
   guard's handling of `/c/…` paths is a false-deny on outside paths only; no row is written for it [reading: under #10
   it bears neither on what is built nor on comparability of code with specification]. The Python version on the
   user's machine was not checked.
3. **The second run** passed every check; verified as §1 states. Its two departures (scratchpad paths written out in
   full, because the guard cannot expand a shell variable; `size-pack` 0 because nothing is packed yet) are harmless
   [checked at the report].
4. **Ruling 4** (§5 question 3): the reading of principle #6 beside parallel methods, ratified with the D-100 sharpening
   (each method's named reading is its own fact; a parallel method reads what lower layers publish and does not
   re-derive it; a shared building block is implemented once), written beside the admission statement, with a one-line
   pointer at #6 in `CLAUDE.md`. Documentation only.
5. **Ruling 5** (§5 question 4), after the user's facts of 17:20 on the three things "separate workflow" has meant: a
   development tool giving an independent second opinion; never its own implementation of our inference; the term
   means only this; its design in a new file created when first needed, `docs/llm_triage_design.md` stale background.
   Whether duplicate inference code survives in the batch flow today was not established. Documentation only.
6. **Ruling 6** (§5 question 5), put as settled by derivation: the second opinion reads the score directly; our side
   comes only from the product's one entry. Documentation only.
7. **Degradation, judged out loud:** no tell from the user's list seen. One miss of the checking side (the `git status`
   in the instruction, caught only after the first run) is recorded in item 2. The sitting stops here because the next
   step drafts specification text whose place in `FRAMEWORK.md` is not established, which wants a reading this
   sitting's context is not best placed to carry.

## 3. The next step

1. **Draft the admission statement's wording** (Ruling 2 of
   `records/cowork/rulings/cowork_rulings_2026_12_02_research_protection_sitting.md`: one entry, several methods or
   building blocks admitted; every reading carries its method's name; masses compared only within one method until a
   measurement decides), with Ruling 3's two rules beside it (every future combination converts through a fitted,
   declared map, rule U3 of `cowork_confidence_contract.md`; and accounts for shared evidence), Ruling 4's sentence on
   principle #6, the notes at L2-S35, S36, S38 and S40 that they govern our current method, and the one-line pointer at
   #6 in `CLAUDE.md`. First establish where in `FRAMEWORK.md` the statement belongs (not established). Show every
   wording to the user before anything is written; then the act that writes them goes into an edit list for Claude
   Code under route C (plan §6 step 3) [reading]. Documentation and algorithm are to be separated in the question: the
   admission statement changes the algorithm as the specification defines it; Rulings 3 to 6's texts are documentation
   only.
   **Reading:** the three ruling records named (`…research_protection_sitting.md` §2 and §3,
   `…principle_six_sitting.md` §1); `FRAMEWORK.md`'s table of contents and the section the statement lands in;
   L2-S35, S36, S38, S40 at `cowork_derived_specification_l2_2026_10_10.md`; principle #6 in `CLAUDE.md`.
2. **Then the procedure's step 2, the ledger** (entry 1421 §3 item 2).
3. Carried: entry 1421 §3 items 3 to 5.

**Carried, for the user, not acted on:** as entry 1418; and how `temp_pdfs/large_dump.txt` is backed up, which Ruling 1
left undecided.

## 4. Who does what

1. **THE USER opens ONE NEW Cowork session** on `C:\s\MS`, with `C:\s\ms-antigravity` also connected, and pastes this
   as its first message, exactly:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_four_hundred_twenty_three.md: do the first step of its §3 and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

2. **Nothing goes to Claude Code from this sitting.**

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
