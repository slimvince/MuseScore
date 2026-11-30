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
>
> **CORRECTED 2026-11-30 FOR A RERUN, NOT YET CHECKED.** Corrected by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_forty_four.md`, whose handoff entry is
> **1345**; that sitting did not write or check this file before. **The check of entry 1331 above covers this file as
> it stood before this correction, not the corrected file.** A Cowork sitting other than 1345 checks the corrections
> and records its check below this record, naming its own handoff entry; §1 check 0, as corrected, refuses to run
> without that later check. Why: the first run (entry 1332) landed this file and its edit list, so both are now
> TRACKED, and a rerun on a landed edit list was not provided for: §0 and §1 checks 0 and 5 found the edit list only as
> an untracked file, and act 7 would have written the rerun's report over the first run's tracked report. Corrected,
> each marked at its place, the former wording kept (#12): §0 (*Which edit list a run applies*), §1 check 0, §1 check
> 5's first item, act 7, §4 item 11, and act 8's orientation note. Nothing else changed. Checked against the tip
> `5c57d177…` and found to hold unchanged [checked]: the applier is `d86ac8ab…` in the start commit's tree and in the
> working tree, the blob entry 1331 checked §2 item 5's usage against;
> the guard baseline (the working-tree `tools/audit/guard_state.json` hashes to its start-commit blob `db6c7f54…`:
> run 83, passing 70, failing 13, `unclassified_candidates` empty, none of act 3's six tools among the failing, and
> `gen_status_batch_bound.py --check` recorded as passing); `tools/audit/claude_md_finer_archive.json` is
> `1df4f207…` in the start commit's tree, so §1 check 5's exception still holds; and the list of untracked paths
> earlier sessions reported and did not land is the one the split-staleness repair's third run reported
> (`records/cc/reports/cc_report_split_staleness_repair_third_run_2026_11_30.md` §1, check 5).
>
> **CHECKED AFTER THE CORRECTION, 2026-11-30**, by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_forty_five.md`, whose handoff entry is
> **1346** (`records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_forty_six.md`). That sitting did not
> write this file, its first check, or the correction of entry 1345. This is the check §1 check 0, as corrected, asks
> for. Nothing above is replaced, and **nothing in this file was changed by this check** apart from this record.
> Checked for coherence, completeness, correctness and words that claim too much, against the tip and its objects
> [checked]: `.git/HEAD` reads `ref: refs/heads/master`, and master and origin/master both read `5c57d177…`; the commit,
> its root tree and the trees down to the four record folders, `records/cc/reports`, `ratification_surfaces`,
> `tools/audit` and `tools/audit/stretch_verify` were read by `gitobj.py`, each hash recomputed. At those objects: this
> file is `2ea96098…` and the edit list `80908521…`, both tracked, so the corrected finding rule of §0 and §1 checks 0
> and 5 is the one that finds the edit list (the folder holds it and the pilot's list, both tracked, and only it differs
> from its blob); the first run's report is tracked (`bbcb06a9…`) and no `…_run_2.md` exists, so act 7's new rule
> applies as the edit list's H7 note says; the applier, the README and `rebuild.py` are `d86ac8ab…`, `678727e2…` and
> `d994c92f…` in the tree and on disk; `tools/audit/guard_state.json` is `db6c7f54…` in the tree and on disk (run 83,
> passing 70, failing 13, `unclassified_candidates` empty, none of act 3's six tools among the thirteen failing); and
> `tools/audit/claude_md_finer_archive.json` is `1df4f207…` in the tree, which the working-tree file gives once its
> line endings are normalized. The untracked paths in `records/cc/instructions/` are only the excepted duplicate. Each
> correction was read against the text it replaced and against the others: the finding rule, the rule for a check after
> a correction, the rerun report name in act 7 and §4 item 11, and act 8's orientation note agree with each other and
> with the edit list's corrected header. **Not checked here:** the list of untracked paths earlier sessions reported
> (§1 check 5, second item) was not compared again with the repair's third-run report; whether the repository's guard
> admits `git diff --name-only` on a folder (§1 check 0 has its fallback). **A bound, stated [reading]:** no guard in
> the guard state names `tools/audit/stretch_verify/`, but whether a passing guard reads that folder in some other way,
> and so turns red when act 4 removes `rebuild.py`, was not searched; act 8 reports such a result and does not commit
> it, and it is not a STOP. The writing side's self-check, recorded: principles #6, #12, #14, #15, #19 touched,
> conforming; the conventions held, no new label; every figure here read at its object; working-tree content read
> through staged copies and the file tools; no comparison of measured quantities, so #24 does not arise.
>
> **CORRECTED 2026-11-30, NOT YET CHECKED.** Corrected by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_forty_nine.md`, whose handoff entry is
> **1350**; that sitting did not write or check this file before, and it wrote part 3 of the second L3-act edit list.
> **The checks above cover this file as it stood before this correction, not the corrected file.** A Cowork sitting
> other than 1350, and other than the writers of the second edit list, checks the correction and records its check
> below this record, naming its own handoff entry; §1 check 0 refuses to run without that later check. Why: the
> repository's guard refuses act 5's working-tree `git diff -- <file>`, which has no commit in it, and the first
> list's second run took the diff with the commit act 5 starts from as a declared departure (its report,
> `records/cc/reports/cc_report_applier_run_edit_list_l3_act_first_surface_9_2026_11_30_run_2.md`, §6 item 2;
> entry 1347 §2 item 4 (a)) [checked at the report]. What changed: act 5's last item, marked at its place, the former
> wording kept (#12). Nothing else changed. A staleness fix under the user's rule of 2026-09-22.
>
> **THE CORRECTION OF ENTRY 1350 IS CHECKED, AND THIS FILE IS CORRECTED AGAIN, NOT YET CHECKED (2026-11-30).** By the
> Cowork sitting booted on `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_fifty.md`, whose
> handoff entry is **1351**; that sitting wrote no part of this file, of its corrections, or of the second L3-act edit
> list. **The check of entry 1350's correction, found to hold** [checked]: act 5's diff now names the commit act 5
> starts from, read at `.git/refs/heads/master`, which is the form the first list's second run took as its declared
> departure (its report §6 item 2, read at the object); the `git rev-parse` before it proves each H4 file at that commit
> is H4's start blob, so the diff compares the start blob with the applied file, as the former command meant to; for the
> second list that commit is act 4's, whose one-off acts touch no H4 file. **The new correction, act 5's last item**
> [checked]: the diff was to show the edits *"at the line numbers H5 gives"*. H5 records each edit's line after the
> EARLIER-NUMBERED edits to its file, which is a line of the diff only when the edits stand in file order, as the
> first list's did. The second list's do not (its §1 item 6), and a read-only replay of its sixty edits shows that for
> 46 of them H5's line equals neither the start-file line nor the final-file line. Read literally, the item would have
> stopped a correct run. So the diff is now read at the lines the header gives for it (the second list's new H5a), and
> at H5's lines only where the edits stand in file order. Marked at its place, the former words kept (#12). Nothing else
> in this file changed. **Because this is a correction, §1 check 0 refuses to run until a Cowork sitting other than
> 1351, and other than the writers of the second edit list, checks it and records its check below this record, naming
> its own handoff entry.** Self-check: principles #12, #14, #15 and #19 touched, conforming; no new label; every figure
> here read at its object or produced by the replay named; working-tree content read through staged copies and the file
> tools; no comparison of measured quantities, so #24 does not arise.
>
> **NOTE, SAME SITTING (1351), 2026-11-30, ON THE USER'S WORD OF 16:07.** This sitting finished its check of the second
> L3-act edit list (that list's banner). Nothing in this file changed by this note. **Before any run on this file, the
> user has ordered a decision surface on a lighter applier route** (entry 1351 §3); its ruling may replace or reduce
> this file. Until then, the correction above still needs its check by another sitting, and §1 check 0 still refuses to
> run without it.

>
> **CORRECTED 2026-11-30 ON THE USER'S RULING "E", NOT YET CHECKED.** By the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_fifty_one.md`, whose handoff entry is
> **1352**; that sitting wrote no part of this file before. The ruling (`records/cowork/rulings/cowork_rulings_2026_11_30_lighter_applier_route_sitting.md`;
> surface `ratification_surfaces/cowork_lighter_applier_route_surface_2026_11_30.md`, alternative E) runs the second
> L3-act edit list under this file with act 5's line-by-line diff reading dropped; later runs go by a lighter
> instruction still to be written. Changed, each marked at its place, the former wording kept (#12): act 5's last item
> (the diff is read whole and reported, not compared with header lines and not a STOP) and §5's act-5 stop item. Nothing
> else changed. **The checks above cover this file before this correction.** §1 check 0 refuses to run until a Cowork
> sitting other than 1352 checks this correction and entry 1351's, and records its check below this record, naming its
> own handoff entry.
>
> **CHECKED AFTER THE CORRECTIONS OF ENTRIES 1351 AND 1352, 2026-11-30.** By the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_fifty_two.md`, whose handoff entry is
> **1353** (`records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_fifty_three.md`). That sitting
> wrote no part of this file, of its corrections, or of the second L3-act edit list. This is the check §1 check 0 asks
> for after the latest correction. Nothing above is replaced, and **nothing in this file was changed by this check**
> apart from this record. **Found to hold** [checked], against Ruling 1 (a) and (b) of
> `records/cowork/rulings/cowork_rulings_2026_11_30_lighter_applier_route_sitting.md`: act 5's last item now keeps the
> check that each H4 file is at H4's start blob at the commit act 5 starts from, takes the diff with that commit, reads
> it whole and writes its added and removed lines into the report (§4 item 4 already asks for them), and no longer
> compares it with the header's lines or stops on it; the two superseded sentences are marked in place and kept, and
> they are exactly the two before the mark; the hash checks of (a) and (b) and the enumeration of (c) stay STOPs, as the
> ruling keeps them. §5's act-5 item matches act 5, its former end kept. §2 item 4 and §4 item 8 do not contradict the
> change: they read the diff, and neither compares it with header lines. Entry 1351's correction (reading the diff at
> H5a's lines) is superseded by this one and needs no check as an expected value; H5a was nonetheless reproduced by a
> read-only replay, as orientation for the verifying sitting (the edit list's banner). The edit list's own check is
> recorded in its banner, with `<N>` for H6 named there as 1353. Self-check: principles #12, #14, #15 and #19 touched,
> conforming; no new label; working-tree content read through staged copies and the file tools; no comparison of
> measured quantities, so #24 does not arise.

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
stays UNTRACKED until the run that applies it lands it. So **the run's edit list is the one file under
`records/cowork/edit_lists/` at the run's start that is either untracked or, for a rerun on an edit list an earlier run
already landed, tracked and modified** (its header corrected for the rerun, and its banner carrying the check of that
correction). None, or more than one such file: STOP (§1 checks 0 and 5). Below, *the edit list* is that file and *the
header* is its §0. *(★ Corrected 2026-11-30 by the sitting whose handoff entry is 1345, for the rerun of the first
edit list. Former wording, kept (#12): "So **the run's edit list is the one untracked file under
`records/cowork/edit_lists/` at the run's start.** None, or more than one: STOP (§1 check 5).")*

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
   that sitting's handoff entry; **and where the banner records a correction, it must record a check made after the
   latest correction, by a sitting other than that correction's writer, naming its handoff entry.** Then find the edit
   list: list `records/cowork/edit_lists/` with the file tools, and run
   `git ls-files records/cowork/edit_lists/ > "<your scratchpad>/edit_lists_tracked.txt"; echo "exit:$?"` and
   `git diff --name-only -- records/cowork/edit_lists/ > "<your scratchpad>/edit_lists_modified.txt"; echo "exit:$?"`,
   each read with the Read tool. The edit list is the one file that is either listed by the file tools and not by
   `git ls-files` (untracked), or listed by `git diff --name-only` (tracked and modified); none, or more than one such
   file: STOP. Read its banner and its §0 (the header) with the Read tool, and nothing else of it yet; its banner must
   record the same kind of check, by the same rule for a correction. Either banner missing a check it needs: STOP and
   report; do nothing else. Check 5 confirms the same file by the sanctioned enumeration. *(If the guard refuses
   `git ls-files` or `git diff --name-only`, run check 5's enumeration here instead, find the file there, and declare
   it.)* *(★ Corrected 2026-11-30 by the sitting whose handoff entry is 1345: the rule for a correction, and the
   tracked-and-modified case with its `git diff --name-only` command, were added. Former wording, kept (#12), from
   "Then find" to the end of the item before this note: "Then find the edit list: list `records/cowork/edit_lists/`
   with the file tools, and run `git ls-files records/cowork/edit_lists/ > "<your scratchpad>/edit_lists_tracked.txt";
   echo "exit:$?"`, read with the Read tool; the edit list is the one file listed by the first and not by the second
   (none, or more than one: STOP). Read its banner and its §0 (the header) with the Read tool, and nothing else of it
   yet; its banner must record the same kind of check. Either banner missing its check: STOP and report; do nothing
   else. Check 5 confirms the same file by the sanctioned enumeration. *(If the guard refuses `git ls-files`, run check
   5's enumeration here instead, find the file there, and declare it.)*")*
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
   - **Exactly one file under `records/cowork/edit_lists/` that is untracked or listed as a tracked modification**, and
     it must be the edit list the header's own H6 names. None, more than one, or a different name: STOP. *(★ Corrected
     2026-11-30 by the sitting whose handoff entry is 1345, for a rerun on a landed edit list. Former wording, kept
     (#12): "**Exactly one untracked file under `records/cowork/edit_lists/`**, and it must be the edit list the
     header's own H6 names. None, more than one, or a different name: STOP.")*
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
   - Then read `.git/refs/heads/master` with the Read tool: that is the commit act 5 starts from (act 4's commit, or
     act 3's, or the landing commit). For each H4 file, `git rev-parse <that commit>:<path>; echo "exit:$?"` must print
     H4's start blob. Then, with the commit's full hash as read,
     `git diff <that commit> -- <each H4 file> > "<your scratchpad>/run/apply_diff.txt"; echo "exit:$?"` and read it
     whole with the Read tool. It must show only the edits' insertions and replacements, at the lines the header gives
     for the diff (its H5a where it has one; otherwise H5's lines, which then equal them because the edits stand in file
     order), and nothing else. Anything other than expected in (b), (c) or the diff: STOP. **★ THE TWO SENTENCES BEFORE
     THIS MARK ARE NOT IN FORCE (corrected 2026-11-30 by the sitting whose handoff entry is 1352, on the user's ruling
     "E" recorded in `records/cowork/rulings/cowork_rulings_2026_11_30_lighter_applier_route_sitting.md`). In their
     place: the diff is read whole and its added and removed lines go into the report (§4 item 4) for the verifying
     sitting; it is not compared with the header's lines and is not a STOP. Anything other than expected in (b) or (c):
     STOP.** Why: once each changed file hashes to H4's expected blob, the diff reading adds nothing, because that blob
     came from a replay a second sitting checked. *(★ Corrected 2026-11-30 by
     the checking sitting whose handoff entry is 1351: H5's line is an edit's line after the earlier-numbered edits, which
     for an edit list not in file order is neither side of the diff. Former words, kept (#12): "at the line numbers H5
     gives, and nothing else.")* *(★ Corrected 2026-11-30 by the
     sitting whose handoff entry is 1350: the repository's guard refuses a working-tree `git diff` with no commit in
     it. Former wording, kept (#12): "Then `git diff -- <each H4 file> > "<your scratchpad>/run/apply_diff.txt"; echo
     "exit:$?"` and read it whole with the Read tool. It must show only the edits' insertions and replacements at the
     line numbers H5 gives, and nothing else. Anything other than expected in (b), (c) or the diff: STOP.")*
6. **Commit the application.** Stage exactly H4's files, by name. Subject: H7's, exactly. PUSH; verify at
   `.git/refs/remotes/origin/master`; `git show --stat <the new tip>; echo "exit:$?"` must show exactly H4's files,
   modified. This is **the application commit**.
7. **Write and commit the report**, `records/cc/reports/cc_report_applier_run_<the edit list's file name without .md>.md`,
   carrying §4 items 1 to 10. Stage it alone, subject exactly
   `report: the applier run on <the edit list's file name>`. PUSH; verify; `git show --stat` must show that path alone.
   **If that report path is already tracked** (an earlier run on the same edit list wrote it; `git ls-files <that
   path>` prints it), the report is instead
   `records/cc/reports/cc_report_applier_run_<the edit list's file name without .md>_run_<n>.md`, with `<n>` the smallest
   number from 2 up for which no such file exists, and the subject is
   `report: the applier run on <the edit list's file name>, run <n>`; the earlier report is never written over, and
   `git show --stat` must show the new path alone, added. *(★ Added 2026-11-30 by the sitting whose handoff entry is
   1345, for the rerun of the first edit list, whose first report is tracked. Nothing was replaced.)*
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
   not as an expected value.)* *(Added 2026-11-30 by the sitting whose handoff entry is 1345, also for orientation
   only: at the rerun's start commit `5c57d177…` the file is the blob `db6c7f54…`, with the same summary, run 83,
   passing 70, failing 13, the thirteen failing tools being those the repair's third run reported for the earlier
   blob `e824dc01…`, and `unclassified_candidates` empty; it was rewritten by the
   split-staleness repair's regeneration commit `9e2295d303`.)*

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
    and push; nothing else is committed. *(★ Added 2026-11-30 by the sitting whose handoff entry is 1345:)* the report's
    path and name follow act 7, including its rule for a path already tracked; in that case the subject is
    `report: the applier run on <the edit list's file name>, run <n>, stopped as the report says`.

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
  or from H4's expected blob; or (c) shows a file it should not; *(★ corrected 2026-11-30 by the sitting whose handoff
  entry is 1352, on the ruling "E": the diff is no longer a STOP (act 5). Former wording of this item's end, kept (#12):
  "(c) shows a file it should not; or the diff shows anything besides the edits;")*
- a push cannot be verified at `.git/refs/remotes/origin/master`;
- this file seems to conflict with `CLAUDE.md`, with the header, or with itself on anything not settled here.

**Not a STOP:** an end-state guard result other than expected at act 8 (reported, the artifact not committed); an
untracked file under `ratification_surfaces/` that H6 does not name (reported, not landed).

*Correction provenance (the second correction): Cowork, 2026-11-30 (Stockholm), the sitting booted on entry 1349 (its handoff
entry 1350), under the user's rule of 2026-09-22 that staleness is fixed without asking. Objects read: this file whole;
entry 1347 whole; the first list's second run's report at §4 to §7.*

*Correction provenance: Cowork, 2026-11-30 (Stockholm), the sitting booted on entry 1344 (its handoff entry 1345),
under the standing file of ruling 3 of 2026-11-27, §6 item 2, and the user's rule of 2026-09-22 that staleness is fixed
without asking. Objects read: this file whole; the first edit list whole; entries 1332 and 1344; the first run's report
(§1 to §5) and the repair's third run report; the tip's commit and trees by `gitobj.py`; the working-tree files named in
the banner's correction record, through staged copies.*

*Provenance: Cowork, 2026-11-30 (Stockholm), the sitting booted on entry 1329, under Ruling 1 of the 2026-11-30 cut record
("D"). Written from the pilot dispatch (`records/cc/instructions/cc_instruction_pilot_applier_l3_cadence_mass_2026_11_28.md`,
§0 to §2 and §4 to §6), the reading-list surface §2.2, the standing file §2, §3 and §5, entry 1262 §2 item 2 (the four
orders), and the applier's code and docstring as read at the start commit.*
