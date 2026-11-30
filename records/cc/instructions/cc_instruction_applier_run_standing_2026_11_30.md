# CC instruction — THE STANDING APPLIER RUN: land the writing side's files, apply ONE edit list with the established applier, verify, report; the same file for every applier run

> **STATUS: WRITTEN 2026-11-30, NOT CHECKED.** Written by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_twenty_nine.md`, whose handoff entry is 1330.
> A different Cowork sitting checks this file before any run, and records its check here, naming its own handoff entry.
> Executed by Claude Code when the user hands it over (D-252); the Cowork side never runs it. **If any expected result
> does not appear, stop at that step and report it. Do not continue to the next one.**
>
> **CHECKED 2026-11-30** by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_thirty.md`, whose handoff entry is **1331**
> (`records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_thirty_one.md`). That sitting wrote neither
> this file nor the first edit list. Nothing above is replaced. Checked for coherence, completeness, correctness and
> words that claim too much, against the pilot dispatch (`records/cc/instructions/cc_instruction_pilot_applier_l3_cadence_mass_2026_11_28.md`,
> §0 to §2 and §4 to §6), the four orders as the standing file §5 gives them, the protocol's five self-check items (read
> at `cowork_audit_protocol.md`, *The writing side runs the standing self-check too*, which match §0 (ii) item for
> item), and the applier's code at the start commit. Found to hold at the objects: the usage and exit codes (§2 item
> 5); the guard baseline (the working-tree `tools/audit/guard_state.json` equals its start-commit blob `e824dc01…`,
> summary run 83, passing 70, failing 13, `unclassified_candidates` empty); `tools/audit/claude_md_finer_archive.json`
> equals `1df4f207…` once its line endings are normalized, as git hashes it here, so §1 check 5's exception for it
> holds. Corrected, each marked at its place (#12): §1 check 5, the *H6's path missing* item (it contradicted the next
> item on the tracked modification); §2 item 4 (the diff is read in act 5, not act 6); act 5 (c) gained a check for
> temporary files left behind. The writing side's self-check, recorded: principles #6, #14, #15, #16, #19 and #23
> touched, conforming; the conventions held; every figure here cited to its object; working-tree content read through
> staged copies and the file tools; no comparison of measured quantities, so #24 does not arise.

## 0. What this file is

**The rulings it carries out.** Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_28_application_approach_sitting.md`
(the user's word *"1"*): each ruling's edit list is applied by **one applier tool**, each by a short Claude Code run with
a fixed opening line (first checks, land the ruling record, run the applier and the guards, commit and push), each run's
commit verified at the objects by a Cowork sitting before the next edit list is written. The reading-list surface
(`ratification_surfaces/cowork_reading_list_surface_applier_work_2026_11_28.md` §2.2) reads that as **one standing
applier-run instruction**, the same file every run, with what changes from run to run in a **header at the top of each
edit list**. **This file is that instruction.** The applier is `tools/audit/stretch_verify/apply_edit_list.py`,
established by the verification of its pilot (`records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_five.md`
§2).

**Which edit list a run applies.** Every edit list is written by the Cowork side under `records/cowork/edit_lists/` and
stays UNTRACKED until the run that applies it lands it. So **the run's edit list is the one untracked file under
`records/cowork/edit_lists/` at the run's start.** None, or more than one: STOP (§1 check 5). Below, *the edit list* is
that file and *the header* is its §0.

**What a run does.** It lands the writing side's files (act 1); regenerates what the landing turns red (act 3); does the
header's one-off acts if it orders any (act 4); applies the edit list, first to a copy, then to the working tree (act 5);
commits it (act 6); writes and commits its report (act 7); runs the guards (act 8). Every commit is pushed.

**What this file does NOT do.** It ratifies nothing and decides no algorithm. No file is changed except those the header
and the edit list name. No `src/` edit, no golden, no test, nothing under `tools/corpus/` or `tools/robust_stop/`, no
measurement of the analysis, no decisions-register entry and no `D-NNN`, no open-items row, no recommendation anywhere
(not in the report or a commit message). **The edit list's content is not judged by you**: a wrong edit is the Cowork
side's to correct. You report what the applier did.

**Four orders from `cowork_audit_protocol.md`, carried here because this run does not read that protocol** (the standing
file of ruling 3 of 2026-11-27, §5, decided that all four are carried):
- **(i) The pin** (the protocol's standing clause P-2): this file and the edit list are pinned with `git hash-object -w`
  (§1 check 3), and each is proven unmoved before act 1 stages it.
- **(ii) The report's self-check, all five items** (the protocol, *The writing side runs the standing self-check too*):
  the guiding principles touched and conformance; the conventions (American English, no self-invented labels,
  music-theory words in their musical sense only, every non-musical use qualified); every figure and premise cited to its
  object (D-431); the file-tools rule (D-253); and uncertainty on any comparison (#24). §4 item 8.
- **(iii) Figures in the report** (the protocol, *A figure enters a dispatch or a report by CITATION*): every number in
  the report is read at its object in this session, with the command or tool that produced it named beside it; no value
  is copied from this file or the header as a result. §4 item 9.
- **(iv) A waiting instruction runs only if its banner records its check as made** (the protocol's parked-instruction
  rule): §1 check 0.

**ON ANY STOP: restore nothing that is committed.** Report the STOP, what stands on disk and what is committed. Files in
your scratchpad may stay there.

## 1. First checks — before any other act

Every shell command carries `; echo "exit:$?"` (`CLAUDE.md`, the bash-rules section, Rule 1). A command whose output may
be long is redirected to a file in your session scratchpad, and that file is read with the Read tool (Rule 2).

0. **The banners.** This file's banner must record that a Cowork sitting other than its writer has checked it, naming
   that sitting's handoff entry. Then find the edit list: list `records/cowork/edit_lists/` with the file tools, and run
   `git ls-files records/cowork/edit_lists/ > "<your scratchpad>/edit_lists_tracked.txt"; echo "exit:$?"`, read with the
   Read tool; the edit list is the one file listed by the first and not by the second (none, or more than one: STOP).
   Read its banner and its §0 (the header) with the Read tool, and nothing else of it yet; its banner must record the
   same kind of check. Either banner missing its check: STOP and report; do nothing else. Check 5 confirms the same file
   by the sanctioned enumeration. *(If the guard refuses `git ls-files`, run check 5's enumeration here instead, find
   the file there, and declare it.)*
1. **The start time.** `date -Iseconds; echo "exit:$?"`. Record it (§4 item 10).
2. **The tip.** Read with the Read tool: `.git/HEAD` must read `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` must both read the header's expected start commit (H2). Anything else: STOP and
   report what you found. Do not try to find out what moved it.
3. **The pins.** You read this file from the working tree first, so the pin takes its declared-departure route: declare
   in the report that the file was read before it was pinned; then
   `git hash-object -w records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md; echo "exit:$?"`, and the
   same for the edit list. Record both hashes. There is no expected value. Act 1 proves both unmoved before staging.
4. **The target files at the tip.** For each file the header lists under H4, each in its own call:
   `git rev-parse <H2>:<path>; echo "exit:$?"` and `git hash-object <path>; echo "exit:$?"` must both print the start blob
   H4 gives. And, for any file the header's one-off acts name with a start blob, the same two commands must print that
   blob. Anything else: STOP and report.
5. **The working tree.** Enumerate it with `tools/audit/changed_paths.py` (the sanctioned tool; the guard refuses
   `git status`). Write its output to your scratchpad and read it there with the file tools. Do not pipe it to another
   command, and do not put a repository path inside a `python -c` string (the guard refuses it).
   - **Exactly one untracked file under `records/cowork/edit_lists/`**, and it must be the edit list the header's own
     H6 names. None, more than one, or a different name: STOP.
   - **Untracked paths expected: exactly the paths the header's H6 lands**, plus the paths earlier sessions reported and
     did not land (under `scratch_artifacts/`; `Claude outputs/`; `Codex research inventory/`;
     `docs/research_papers/polyph9-release/`; `docs/research_papers/desktop.ini`; `docs/research_papers/rowe`; the two
     PDFs under `external resarch summary/`; `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`; and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`, which is not
     landed, not touched, and not a STOP). List in the report every untracked path outside those.
   - **A STOP: any untracked file under `records/cowork/handoff/`, `records/cowork/rulings/`,
     `records/cowork/edit_lists/` or `records/cc/instructions/` that H6 does not name** (the duplicate just named
     excepted). An untracked file under `ratification_surfaces/` that H6 does not name is reported and not landed; it is
     not a STOP.
   - **H6's path missing** (a path it names as untracked that is not untracked, a path it names that is not present,
     or a tracked modification it names that is not listed as modified): STOP. *(★ Corrected 2026-11-30 by the
     checking sitting, entry 1331: the former wording would have stopped on the tracked modification H6 names, which
     the next item expects. Former wording, kept (#12): "(a path it names that is not untracked, or not present)".)*
   - **Tracked modifications:** a modification H6 names is expected, and is landed by act 1. `tools/audit/claude_md_finer_archive.json`
     may be listed: `git hash-object` on it must print `1df4f20771b6782cbb965c293db4d445bc7ec892`, and
     `git ls-tree <H2> -- tools/audit/claude_md_finer_archive.json; echo "exit:$?"` must show the same blob; if both hold,
     it is not a modification and is not landed. `tools/audit/changed_paths_establishment.json` may be listed too: report
     it, go on, never stage it. **Any tracked modification of a file this run reads or writes, other than one H6 names:
     STOP and report.** Any other tracked modification is movement no act of this run caused: report it, go on; it is
     never staged (the protocol's standing clause P-3, carried here as an order). **Record the set of tracked
     modifications this check finds**; act 2 compares against it.

## 2. What you read, in this order

1. **This file** — your first tool call, alone (the opening line the user gives you says so).
2. **`CLAUDE.md`** is loaded whole into your context at session start as a project memory file. Do not read it again.
   If your context does NOT show `C:\s\MS\CLAUDE.md` as a loaded memory file, STOP and report.
3. **The session-start read, by size and modification time (ruling 2 of 2026-11-27).** List the repository's top folder
   and `tools/audit/` with the file tools and compare each of the three files with the header's H3. A file whose size
   and modification time both equal H3 is not read. A file where either differs is read in full (`DECISIONS.md` in
   ranges of about 150 lines; of the gating answer, only `tools/audit/nongating_apparatus_rows.json` →
   `★_the_live_gating_answer` → `gating_ids`). Report what you found for each. You may read size and modification time
   with PowerShell `Get-Item`; declare it.
4. **The edit list's banner and header** (§1 check 0) and, if H8 says YES, its one-off section. **Its edits are NOT read
   as prose**; the applier reads them. Their effect is read once, as the diff, in act 5 and the self-check. *(★ "act 6"
   corrected to "act 5" 2026-11-30 by the checking sitting, entry 1331: act 5's last item reads the diff.)*
5. **The applier's usage, as established:** `python -I tools/audit/stretch_verify/apply_edit_list.py <edit list> <base folder> <report file>`;
   exit 0 when applied, 2 when refused; the report is JSON (its docstring, *THE REPORT* and *EXIT CODES*). Read the
   docstring only if a result needs it, and say so.
6. **`DEFECT_TYPES.md` whole**, for the self-check (ruling 1A of `records/cowork/rulings/cowork_rulings_2026_11_28_reading_list_sitting.md`).
7. **The guard runner's usage** is given here: `python tools/audit/gen_guard_state.py` runs every guard and writes
   `tools/audit/guard_state.json`; with `--check` it runs every guard and exits 1 on any drift.
8. **Not read:** `cowork_handoff.md` and the protocol's dispatch-protocol section (their rules this run relies on are the
   orders in §0); `BUILD_AND_TEST.md` (nothing is built or tested); the ruling records and handoff entries the run lands;
   the target files beyond what the acts below name.

## 3. The acts, in order

**NO FILE IS EDITED OR CREATED IN THE WORKING TREE UNTIL ACT 1 HAS BEEN COMMITTED, PUSHED AND VERIFIED**, except files in
your session scratchpad.

1. **Land the writing side's files first, in a commit of their own:** exactly the paths H6 names, each by name (never
   `git add` on a folder or with a pattern). **Immediately before staging:** run §1 check 2 again; hash this file and the
   edit list again, each of which must equal its hash from §1 check 3. Any check failing: STOP, nothing staged. Subject:
   H6's, exactly. PUSH; verify at `.git/refs/remotes/origin/master` that it equals the new tip. Then
   `git show --stat <the new tip>; echo "exit:$?"` must show exactly H6's paths, each added except the tracked
   modifications H6 names, which show as modified, and nothing else. This is **the landing commit**.
2. **No untracked file in the landed folders.** Run `tools/audit/changed_paths.py` again, as §1 check 5. It must list no
   untracked path under `records/cowork/handoff/`, `records/cowork/rulings/` or `records/cowork/edit_lists/`, and the
   tracked modifications must be exactly the set §1 check 5 recorded less those act 1 landed. Otherwise: STOP.
3. **The artifacts the landing may turn red.** Run each of these `--check` runs in its own call and record the exit code:
   `tools/audit/gen_status_batch_bound.py`, `tools/audit/gen_evidence_pin_membership.py`,
   `tools/audit/gen_session_start_read_size.py`, `tools/audit/gen_defense_share.py`,
   `tools/audit/gen_l3_outgoing_population.py`, `tools/audit/gen_per_session_reading.py`.
   - **Exit 0:** nothing more for that tool.
   - **Exit 1, for any of them except `gen_status_batch_bound.py`:** the writing run (`python <tool>; echo "exit:$?"`),
     then `--check` again, which must give exit 0. Then
     `git diff <the landing commit> -- <its artifact> > "<your scratchpad>/<tool name>_diff.txt"; echo "exit:$?"`, read
     with the Read tool, and report the movement **by field**. **A movement is admitted only where every moved field is
     caused by a path the landing commit added or modified**; name the path for each. Anything else: STOP.
   - **Exit 1 for `gen_status_batch_bound.py`: STOP; do not run its writing form.**
   - **Exit 2 from any of them, or a second `--check` that fails: STOP.**
   If any artifact was rewritten: stage exactly those artifacts by name, subject exactly
   `record: artifacts regenerated after the applier run's landing commit`, PUSH, verify at
   `.git/refs/remotes/origin/master`, and `git show --stat` must show those artifacts and no other path. If none was
   rewritten, no commit is made here.
4. **The header's one-off acts.** If H8 says NO, there are none: go to act 5. If H8 says YES, do the edit list's one-off
   section exactly as written, in its order, with its checks, commit and push. Its texts are given there in full; you do
   not author any. A STOP there is a STOP of this run.
5. **Apply the edit list.**
   - **(a) To a copy first.** Make a folder `<your scratchpad>/run/R` and copy into it, at the same relative path, each
     file H4 lists, from the working tree. Each copy's `git hash-object` must print H4's start blob. Then
     `python -I tools/audit/stretch_verify/apply_edit_list.py <the edit list> "<your scratchpad>/run/R" "<your scratchpad>/run/copy_report.json" > "<your scratchpad>/run/copy_out.txt" 2>&1; echo "exit:$?"`.
     Read both outputs. Expected: H5 exactly; and each changed copy's `git hash-object` printing H4's expected blob.
     Anything else: STOP; the working tree is not touched.
   - **(b) Then to the working tree**, from the repository's top folder:
     `python -I tools/audit/stretch_verify/apply_edit_list.py <the edit list> . "<your scratchpad>/run/apply_report.json" > "<your scratchpad>/run/apply_out.txt" 2>&1; echo "exit:$?"`.
     Read both outputs. Expected: H5 exactly; the report's file entries equal to (a)'s, before and after; each changed
     file's `git hash-object` printing H4's expected blob.
   - **(c) Whatever the exit code of (b)**, run `tools/audit/changed_paths.py` again as §1 check 5 and record the tracked
     modifications. After an exit 0 they must be exactly H4's files, besides the set act 2 left. After an exit 2 they
     must be that set alone (the applier's docstring, *LIMITS*, names the two cases where a run that is refused can
     still leave files changed); if any H4 file is listed, report it, and restore nothing. **After either exit code,**
     list every untracked path ending `.apply_edit_list.tmp` (*LIMITS* names where such temporary files can be left
     behind); after an exit 0 there must be none; after an exit 2, report each and restore nothing. *(★ Added
     2026-11-30 by the checking sitting, entry 1331, with the third *LIMITS* item it added to the edit list's Change 4.
     Nothing was replaced.)*
   - Then `git diff -- <each H4 file> > "<your scratchpad>/run/apply_diff.txt"; echo "exit:$?"` and read it whole with
     the Read tool. It must show only the edits' insertions and replacements at the line numbers H5 gives, and nothing
     else. Anything other than expected in (b), (c) or the diff: STOP.
6. **Commit the application.** Stage exactly H4's files, by name. Subject: H7's, exactly. PUSH; verify at
   `.git/refs/remotes/origin/master`; `git show --stat <the new tip>; echo "exit:$?"` must show exactly H4's files,
   modified. This is **the application commit**.
7. **Write and commit the report**, `records/cc/reports/cc_report_applier_run_<the edit list's file name without .md>.md`,
   carrying §4 items 1 to 10. Stage it alone, subject exactly
   `report: the applier run on <the edit list's file name>`. PUSH; verify; `git show --stat` must show that path alone.
8. **The end-state guard run, as one further commit.** `python tools/audit/gen_guard_state.py > "<your scratchpad>/guard_out.txt" 2>&1; echo "exit:$?"`.
   Then read `tools/audit/guard_state.json` → `summary` with the Read tool (Grep for `"summary"` first to find its line),
   and `the_population` → `unclassified_candidates`. Compare them with the same fields of the file at the start commit
   (`git show <H2>:tools/audit/guard_state.json > "<your scratchpad>/guard_start.json"; echo "exit:$?"`, read with the
   Read tool). Expected: `run`, `passing`, `failing` and the set of `failing_tools` equal to the start commit's, and
   `unclassified_candidates` empty. If all hold: stage `tools/audit/guard_state.json` alone, subject exactly
   `close: end-state guard run after the applier run on <the edit list's file name>`, PUSH, verify, `git show --stat` must
   show that path alone. If any does not hold: **do not commit it**; `git restore tools/audit/guard_state.json; echo "exit:$?"`,
   and report the difference, tool by tool, in the closing message. *(The writing side read the working-tree file on
   2026-11-30: run 83, passing 70, failing 13, the thirteen failing tools of the pilot's act 11; given for orientation,
   not as an expected value.)*

## 4. What the report states, and the same in your closing message to the user

1. §1's results (checks 0 to 5), each value as printed; the pins and their declared departure; the checks repeated
   immediately before staging act 1; §2 item 3's result for each of the three files.
2. The landing commit by its full hash, verified at the object, and `origin/master` at it; act 2's result; act 3's result
   per tool (exit codes; any movement by field and its cause; the regeneration commit's hash if one was made).
3. Act 4: each one-off act's result as printed, including every negative test's change, exit code, outcome and refusal
   text, and the hashes it orders; the commit's full hash; or "H8: NO".
4. Act 5: the applier's printed output and its report in full, for (a) and for (b) (copy each JSON whole); the hashes;
   (c)'s result; the diff's added and removed lines per file.
5. The application commit by its full hash, verified at the object.
6. Every departure from this file or the header, declared.
7. A sentence saying that no recommendation is written anywhere: in the report or a commit message.
8. **The self-check after the work** (`CLAUDE.md`, its last section, with order (ii) of §0): re-read the diff of every
   file you created or changed in the working tree (the edit list's targets, any regenerated artifact, and any file the
   one-off acts changed) and check it against **all five items** — the guiding principles touched and conformance; the
   conventions (American English, no self-invented labels, music-theory words in their musical sense only, every
   non-musical use qualified); every figure and premise cited to its object (D-431); the file-tools rule (D-253); and
   uncertainty on any comparison (#24) — and against `DEFECT_TYPES.md`. Say, for each file and each item, what you
   checked and what you found. Any violation found is reported, never silently shipped.
9. **Every value in the report is read at its object in this session, with the command or tool that produced it named
   beside it. No value is copied from this file or the header as a result** (order (iii)).
10. **The time.** The start time from §1 check 1, and `date -Iseconds` taken just before the report is written, with the
    difference.
11. **In the closing message only**, after the report's contents: the report commit and the end-state commit by full
    hash, each verified at the object, and `origin/master` at the last; act 8's result. Then, as its last sentence,
    exactly: *"The applier run ends here. The landing, the application, the report and the end-state guard run are
    committed and pushed. Nothing else was done."* If the run stopped earlier, write *"The applier run stopped as the
    report says"* in place of the second sentence. If the report was not yet written at the stop, write it with what was
    done, commit it alone with the subject `report: the applier run on <the edit list's file name>, stopped as the report says`,
    and push; nothing else is committed.

## 5. Stop conditions, gathered in one place

STOP and report at once, and do nothing further except the report of §4 item 11, when:
- this file's banner, or the edit list's, does not record the check by another Cowork sitting (§1 check 0);
- any other check in §1 fails, or a tracked modification or an untracked file §1 check 5 names as a STOP appears;
- `CLAUDE.md` is not in your context as a memory file (§2 item 2);
- a check immediately before staging act 1 fails, or act 1's commit shows a path H6 does not name;
- an untracked path appears in a landed folder at act 2, or the tracked modifications differ;
- at act 3: `gen_status_batch_bound.py` is red, a tool exits 2, a second `--check` fails, or a movement is not admitted;
- a check or an expected result in the one-off section fails (act 4);
- at act 5: the copy run differs from H5 or H4's expected blob; the working-tree run differs from H5, from the copy run
  or from H4's expected blob; (c) shows a file it should not; or the diff shows anything besides the edits;
- a push cannot be verified at `.git/refs/remotes/origin/master`;
- this file seems to conflict with `CLAUDE.md`, with the header, or with itself on anything not settled here.

**Not a STOP:** an end-state guard result other than expected at act 8 (reported, the artifact not committed); an
untracked file under `ratification_surfaces/` that H6 does not name (reported, not landed).

*Provenance: Cowork, 2026-11-30 (Stockholm), the sitting booted on entry 1329, under Ruling 1 of the 2026-11-30 cut record
("D"). Written from the pilot dispatch (`records/cc/instructions/cc_instruction_pilot_applier_l3_cadence_mass_2026_11_28.md`,
§0 to §2 and §4 to §6), the reading-list surface §2.2, the standing file §2, §3 and §5, entry 1262 §2 item 2 (the four
orders), and the applier's code and docstring as read at the start commit.*
