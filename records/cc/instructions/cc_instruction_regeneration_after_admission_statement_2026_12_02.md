# CC instruction — THE REGENERATION RUN: land the Cowork side's writing-side files, then bring the six derived files the admission-statement application left out of date back into agreement with the tree

> **STATUS: WRITTEN 2026-12-02, CHECKED 2026-12-02 (the line below).** Written by the Cowork sitting whose handoff entry
> is 1430. Run by Claude Code once, when the user hands it over; the Cowork side never runs it. A Cowork sitting that did
> not write it checks it and adds one line below, naming its own handoff entry; a later correction gets one line here and
> a check after it, by the same rule. The history of each is kept in the handoff entry named, not here. **If any expected
> result does not appear, stop at that step and report it.**
>
> **Checked 2026-12-02** by the Cowork sitting whose handoff entry is 1431, which wrote no part of this file: at the
> eight tools' `main` and the lines it names, at the landing instruction's §1 check 4, §2 and act 2, at the four commits
> it names by full hash, and at `tools/audit/guard_state.json` on disk; no correction made.

## 0. What this file is

**Why it is needed.** The application commit `30754a4635de07e95ffab0f84644e4f9a99216e9` changed `CLAUDE.md`,
`FRAMEWORK.md` and `cowork_derived_specification_l2_2026_10_10.md`. The applier run's end-state guard run then found six
guards failing that had passed at `f16ecec683f008919580f34ce5a2cee09c6e37ea`: `gen_per_session_reading.py` (exit 2),
and `gen_session_start_read_size.py`, `gen_defense_share.py`, `gen_l3_outgoing_population.py`,
`gen_specification_document_set.py` and `gen_l0_l1_outgoing_population.py` (exit 1). That result was not committed, as
the applier instruction orders, so the six are known from Claude Code's closing message alone; this run establishes
them at the objects. Both route-C runs (the landing run and the lighter applier run) check four of these artifacts in
their act 2 and stop on an exit 2 or on a movement their own landing commit did not cause, so the six are brought back
into agreement before either runs again.

**Why it is a run of its own and not the landing run.** A repair is a dispatch of its own (the standing file
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` §3 item 8 (3)), and the landing instruction says it is not a
repair (its §0). Two of the six tools are not in the landing run's list at all, and three of the six read another's
artifact, so they must run in a fixed order (§3 act 3).

**Why it lands first.** `tools/audit/gen_per_session_reading.py` lists `records/cowork/handoff/` from the disk and
stops, exit 2, on any file there whose name opens `cowork_handoff_entry_` and that no commit added. Untracked handoff
entries and logs are there now. So this run first lands the Cowork side's writing-side files, by the same rules the
landing instruction `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md` uses (§1 check 4 below gives them
in full; that file is **not** read).

**What this file does NOT do.** It changes no specification, no code and no tool, lands no edit list and no applier-run
instruction, ratifies nothing, decides no algorithm, writes no decisions-register entry, no open-items row, no
recommendation. It rewrites only the artifacts §3 act 3 names, and only with their own writing form.

**Orders carried from `cowork_audit_protocol.md`, because this run does not read it:** (i) this file is pinned with
`git hash-object -w` and proven unmoved before act 1; (ii) the report's self-check covers all five items: the
guiding principles touched and conformance; the conventions (American English, no self-invented labels, music-theory
words in their musical sense only, every non-musical use qualified); every number and premise cited to its object
(D-431); the file-tools rule (D-253); uncertainty on any comparison (#24); (iii) every number in the report is read at
its object in this session with the command named; (iv) this file runs only if its banner records its check.

**ON ANY STOP: restore nothing that is committed.**

## 1. First checks

Every shell command carries `; echo "exit:$?"`; long output goes to a scratchpad file read with the Read tool
(`CLAUDE.md`, the bash-rules section).

0. **The banner** must record a check by a Cowork sitting other than its writer (1430), made after its latest correction
   if it records one. Missing: STOP.
1. **The start time.** `date -Iseconds; echo "exit:$?"`.
2. **The tip.** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` read the same hash, and that hash is
   `5c5ec2588c4cbdfe20abad9a283b44189b1bed24`, recorded as **the start commit**. Otherwise STOP.
3. **The pin.** Declare that this file was read before it was pinned; then
   `git hash-object -w records/cc/instructions/cc_instruction_regeneration_after_admission_statement_2026_12_02.md; echo "exit:$?"`.
4. **The working tree.** `python tools/audit/changed_paths.py > "<your scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`
   (the sanctioned enumeration; the guard refuses `git status`), read with the Read tool, not piped, no repository path
   inside a `python -c` string.
   - **The landing set:** every untracked file under `records/cowork/handoff/`, `records/cowork/rulings/` and
     `ratification_surfaces/` (subfolders included); `records/cowork/handoff/cowork_rules_and_plan_in_force.md` if it
     is listed as modified; every untracked file under `reading_pass/` (subfolders included) and every file there
     listed as modified; every file at the repository root whose name begins `cowork_` and ends `.md`, if it is
     untracked or modified; `docs/research_papers/BIBLIOGRAPHY.md` and `docs/research_papers/README.md` if listed as
     modified; and this file, which is untracked. The set must hold this file and at least one file under
     `records/cowork/handoff/`; otherwise STOP.
   - **Any other tracked modification under `records/cowork/handoff/` or `records/cowork/rulings/`:** STOP.
   - **Not landed, not a STOP:** an untracked or modified file under `records/cowork/edit_lists/`; the lighter
     applier-run instruction and the landing-run instruction, untracked or modified;
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`. Any other
     untracked or modified file under `records/cc/instructions/` not in the landing set: STOP.
   - **Untracked paths elsewhere expected:** under `scratch_artifacts/`; `Claude outputs/`; `Codex research inventory/`;
     `docs/research_papers/polyph9-release/`; `docs/research_papers/desktop.ini`; `docs/research_papers/rowe`; the two
     PDFs under `external resarch summary/`; `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. List any
     other in the report; not landed, not a STOP.
   - **Other tracked modifications:** `tools/audit/claude_md_finer_archive.json` may be listed; `git hash-object` on it
     must print `1df4f20771b6782cbb965c293db4d445bc7ec892` and `git ls-tree <the start commit> --
     tools/audit/claude_md_finer_archive.json; echo "exit:$?"` the same blob, and then it is not a modification.
     `tools/audit/guard_state.json` may be listed: `git hash-object` on it and `git ls-tree <the start commit> --
     tools/audit/guard_state.json; echo "exit:$?"` must give the same blob, and then it is not a modification;
     otherwise STOP. `tools/audit/changed_paths_establishment.json` may be listed: report it, never stage it. A tracked
     modification of any artifact §3 act 3 may rewrite: STOP. Any other not in the landing set: report it, never stage
     it. **Record the set of tracked modifications.**

## 2. What you read

This file first, alone. `CLAUDE.md` is loaded as a memory file; not read again; if absent, STOP. `DEFECT_TYPES.md`
whole, for the self-check (ruling "1a" of `records/cowork/rulings/cowork_rulings_2026_11_28_reading_list_sitting.md`).
**The session-start read by size and modification time (ruling 2 of 2026-11-27):** of the handoff entries in the
landing set, read the newest (the highest number) at its §1 only, where it records the sizes of `STATUS.md`,
`DECISIONS.md` and `tools/audit/nongating_apparatus_rows.json`. The file tools report neither size nor modification
time, and the guard refuses PowerShell `Get-Item` on a repository path, so for each of the three files, each command in
its own call: (1) `git rev-parse <the start commit>:<path>; echo "exit:$?"` and `git hash-object <path>; echo "exit:$?"`
must print the same blob; (2) `git cat-file -s <that blob>; echo "exit:$?"` gives the blob's size; (3) the Grep tool, in
count mode, with the pattern `\r$` on the file gives the number of lines that end in a carriage return; (4) the blob's
size plus that count must equal the size that §1 records. All four holding: the file is equal and is not read. Any one
not holding: the file is read in full (`DECISIONS.md` in ranges of about 150 lines; of the gating answer only
`★_the_live_gating_answer` → `gating_ids`). This route does not read the modification time; declare that. Do not route
around the guard. Beyond that one §1, the files this run lands are **not** read, and the six tools are **not** read:
each is run, never edited. The guard runner: `python tools/audit/gen_guard_state.py` runs every guard and writes
`tools/audit/guard_state.json`.

## 3. The acts

1. **The landing commit.** Immediately before staging: §1 check 2 again (the same hash); this file hashed again, equal
   to its pin. Stage exactly the landing set, each path by name (never a folder or a pattern). Subject exactly:
   `record: the Cowork side's writing-side files landed before the regeneration run`.
   PUSH; verify that `.git/refs/remotes/origin/master` equals the new tip, recorded as **the landing commit**;
   `git show --stat <the landing commit>; echo "exit:$?"` must show exactly the landing set: each path that was
   tracked as modified, every other path added.
2. **After the landing.** Run `tools/audit/changed_paths.py` again as in §1 check 4: no untracked file may remain under
   `records/cowork/handoff/`, `records/cowork/rulings/`, `ratification_surfaces/` or `reading_pass/`, nor any
   `cowork_*.md` file at the repository root, nor this file; and the tracked modifications must be the recorded set less
   what act 1 landed; otherwise STOP.
   **The admitted causes.** Run, each in its own call, `git show --stat <hash>; echo "exit:$?"` for
   `163c5d3982f1d603eb7be575a91c8daa1d07fbc9`, `30754a4635de07e95ffab0f84644e4f9a99216e9` and
   `5c5ec2588c4cbdfe20abad9a283b44189b1bed24`. They must show, in that order:
   `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md` and
   `records/cowork/edit_lists/edit_list_admission_statement_2026_12_02.md`; `CLAUDE.md`, `FRAMEWORK.md` and
   `cowork_derived_specification_l2_2026_10_10.md`; and
   `records/cc/reports/cc_report_applier_run_edit_list_admission_statement_2026_12_02.md`. Otherwise STOP. (Where
   `--stat` shortens a long path with `...`, it is matched by its visible end; say so in the report.) **The
   admitted paths** are those six and every path of the landing commit. (Why from `f16ecec683` on: the end-state guard
   run committed there recorded all six tools passing, and these three commits and the landing commit are everything
   since.)
3. **The regeneration, in this order, each command in its own call.** The order is fixed because
   `gen_l0_l1_outgoing_population.py` and `gen_l3_outgoing_population.py` read
   `tools/audit/specification_document_set.json`, and `gen_per_session_reading.py` reads
   `tools/audit/session_start_read_size.json` and builds `gen_defense_share.py`'s measurement itself.
   - **(a)** `python tools/audit/gen_status_batch_bound.py --check; echo "exit:$?"`: must give 0; otherwise STOP.
   - **(b) to (h)**, each with `--check` first: (b) `tools/audit/gen_evidence_pin_membership.py`;
     (c) `tools/audit/gen_specification_document_set.py`; (d) `tools/audit/gen_l0_l1_outgoing_population.py`;
     (e) `tools/audit/gen_l3_outgoing_population.py`; (f) `tools/audit/gen_session_start_read_size.py`;
     (g) `tools/audit/gen_defense_share.py`; (h) `tools/audit/gen_per_session_reading.py`.
     - **Exit 0:** nothing more; report it (for (c) to (h) it means the closing message's report did not hold for that
       tool; not a STOP).
     - **Exit 1:** run the writing form, `python <tool>; echo "exit:$?"`, which must give 0; then `--check` again,
       which must give 0. Then `git diff <the landing commit> -- <its artifact> > "<your scratchpad>/<tool>_diff.txt";
       echo "exit:$?"`, read it, and report the movement by field. **A movement is admitted only where every moved
       field is caused by one of the admitted paths of act 2**; name the path for each field. Otherwise STOP.
     - **Exit 2**, or a writing form or second `--check` that does not give 0: STOP.
     - What this file's writer expects, a reading taken from the tools' code and **not** a substitute for your naming
       at the diff: (c), line numbers and quoted lines located in `CLAUDE.md`, `FRAMEWORK.md` and the L2 file; (d) and
       (e), term hits and their line numbers in those three files; (f), the characters counted for `CLAUDE.md` and the
       totals and movement rows built on them; (g), the denominators and shares built on the same count; (h), the
       imported total and the `CLAUDE.md` sizes and partition, and, from the landing commit, the handoff population's
       count and its three latest entries. (h)'s `--check` gave exit 2 after the application because its imported
       measurement disagreed with the committed `session_start_read_size.json`; after (f) it is expected to give 1.
   - **(i) The re-check.** Run all eight with `--check` again, in the same order, each in its own call: each must give
     0; otherwise STOP.
   - **The regeneration commit.** If any artifact was rewritten, stage exactly those artifacts by name, subject exactly
     `record: derived artifacts regenerated after the application commit 30754a4635 and the landing commit`, PUSH,
     verify, and `git show --stat <the new tip>; echo "exit:$?"` must show those artifacts alone. If none was rewritten,
     no commit here.
4. **The report**, `records/cc/reports/cc_report_regeneration_run_<the first ten characters of the landing commit's hash>.md`,
   carrying §4 items 1 to 6. Stage it alone, subject exactly `report: the regeneration run of <those ten characters>`.
   PUSH; verify; `git show --stat` showing that path alone.
5. **The end-state guard run.** `python tools/audit/gen_guard_state.py > "<your scratchpad>/guard_out.txt" 2>&1; echo "exit:$?"`.
   Read `tools/audit/guard_state.json` → `summary` (Grep for `"summary"` first) and `the_population` →
   `unclassified_candidates`, and the same fields at the start commit (`git show <the start commit>:tools/audit/guard_state.json
   > "<your scratchpad>/guard_start.json"; echo "exit:$?"`). Expected: `run` 83, `passing` 70, `failing` 13, the set of
   `failing_tools` equal to the start commit's, and `unclassified_candidates` empty. If all hold: stage that file alone,
   subject exactly `close: end-state guard run after the regeneration run of <those ten characters>`, PUSH, verify,
   `git show --stat` showing that path alone. If not: do not commit it; `git restore tools/audit/guard_state.json; echo
   "exit:$?"`, and report the difference tool by tool.

## 4. What the report states, and the same in your closing message

1. §1's results as printed; the pin and its declared departure; §2's session-start result for each of the three files;
   the landing set, path by path; every path listed as not landed, with the reason §1 check 4 gives.
2. The landing commit by full hash, verified, and `origin/master` at it; act 2's results, with the three commits' paths
   as shown.
3. Act 3's results per tool, in order: each exit code; for each rewritten artifact, its movement field by field with the
   admitted path that caused it; the re-check's exit codes; the regeneration commit's full hash, verified, if one was
   made.
4. Every departure from this file, declared; a sentence that no recommendation is written anywhere.
5. **The self-check** (`CLAUDE.md`, its last section, with order (ii)): re-read the diff of every artifact you
   regenerated, and the report itself, against the five items and `DEFECT_TYPES.md`; say what you checked and found.
   Every value read at its object in this session, with the command named.
6. The start time and `date -Iseconds` before the report, with the difference.
7. **In the closing message only:** the report commit and the end-state commit by full hash, verified, and
   `origin/master` at the last; act 5's result. Last sentence, exactly: *"The regeneration run ends here. The landing,
   the regeneration, the report and the end-state guard run are committed and pushed. Nothing else was done."* If no
   artifact was rewritten, leave out *"the regeneration, "*. If the end-state result was not committed, write *"The
   landing, the regeneration and the report are committed and pushed; the end-state guard result was not committed, as
   the report says."* as the second sentence. If it stopped, write *"The regeneration run stopped as the report says"*
   in place of the second sentence; if the report was not yet written, write it with what was done, commit it alone with
   the subject `report: the regeneration run of <those ten characters>, stopped as the report says` (or, before any
   landing commit, `report: the regeneration run, stopped before landing as the report says`, at
   `records/cc/reports/cc_report_regeneration_run_stopped_<the start commit's first ten characters>.md`), and push.

## 5. Stop conditions

STOP and do nothing further except §4 item 7 when: the banner lacks its check; any §1 check fails or a file §1 check 4
names as a STOP appears; the landing set lacks this file or a handoff file; `CLAUDE.md` is absent; a check before act 1
fails or act 1's commit shows another path; act 2 finds an untracked file left, a different set of modifications, or the
three commits show other paths; act 3 gives exit 1 from `gen_status_batch_bound.py`, an exit 2 from any tool, a writing
form or second `--check` that does not give 0, a movement not admitted, or a re-check that does not give 0; a push
cannot be verified; this file seems to conflict with `CLAUDE.md` or itself. **Not a STOP:** an end-state guard result
other than expected (reported, not committed); an exit 0 at a tool the closing message named as out of date (reported).
