# CC instruction — THE LIGHTER APPLIER RUN (route C): land one edit list with any ruling records and surfaces not yet in git, apply it with the established applier, report, run the guards; the same file for every applier run

> **STATUS: WRITTEN 2026-11-30, CHECKED 2026-11-30 (the line below).** Written by the Cowork sitting whose handoff entry is 1355. Run by Claude
> Code when the user hands it over; the Cowork side never runs it. A Cowork sitting that did not write it checks it and
> adds one line below, naming its own handoff entry; where this file is corrected later, the correction gets one line
> here and a check after it, by the same rule. The history of each check and correction is kept in the handoff entry
> named, not here. **If any expected result does not appear, stop at that step and report it.**
>
> **Checked 2026-11-30** by the Cowork sitting whose handoff entry is 1356, which wrote no part of this file: at the
> tools, the applier's usage and the guard state it names; no correction made.
>
> **Corrected 2026-12-02** by the Cowork sitting whose handoff entry is 1418: §2 item 3's permission to use `Get-Item`,
> which the shell guard refuses, replaced by the route the applier run of 2026-12-02 used. NOT YET CHECKED.
>
> **Checked and corrected 2026-12-02** by the Cowork sitting whose handoff entry is 1425, which wrote no earlier part of
> this file: entry 1418's correction holds in its ground (the guard lists `get-item` among the PowerShell reading
> commands it refuses on a repository path, and the applier run's report records that refusal), but it gave the goal
> and not the route it said it gave: the working-tree size differs from the blob size by the carriage returns, so
> *"its size equals H3's"* could not be shown as written. §2 item 3 now gives the four steps that run used, with the
> former wordings kept at the place. **Not yet checked; the run waits for a check by a Cowork sitting other than 1418
> and 1425 (§1 check 0).**
>
> **Checked 2026-12-02** by the Cowork sitting whose handoff entry is 1426, which wrote no part of this file and made
> neither correction: §2 item 3 as entry 1425 corrected it gives, step for step, the route the applier run's report
> records (`records/cc/reports/cc_report_applier_run_edit_list_axis_consume_and_profiles_2026_12_02.md` §1, the
> session-start read, and §6 item 2): blob equality by `git rev-parse` and `git hash-object`, the blob's size by
> `git cat-file -s`, carriage returns counted with the Grep tool on `\r$`, their sum compared with H3's size, the
> modification time not read and declared. The guard lists `get-item` among the PowerShell reading commands it refuses
> (`tools/audit/shell_read_guard.py`, `POWERSHELL_UTILITIES`) and exempts `git cat-file` given an explicit hash
> (`GIT_OBJECT_READ`), so step (2) is a route the guard admits. Against this file's committed blob `c05d6b22f8…`, it
> differs only by the banner paragraphs of entries 1418 and 1425 and by §2 item 3. One wording noted, not corrected:
> step (1)'s *"the file's content equals the start commit's"* holds with line ends normalized as git normalizes
> them, which steps (3) and (4) account for; what the run does and concludes does not change with it. No correction
> made.
>
> **Corrected 2026-12-15** by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 1) at 20:14, for
> the standing file's Owed item 6 and §2 items 4 and 8, and its Owed item 15 carried to the end-state act here. The
> former wordings are in git, in the blob this file had before the correction (`384d2eafa2…`), and are not marked at
> their places. Five changes: (1) act 5a, the user's ruling 2 of 2026-12-02, 23:50, which orders this file changed to
> say it before its next use (Owed item 6): what the application commit makes stale is regenerated and committed in
> this run; a movement is admitted where a file this run's commits changed caused it, so that a one-off act's change
> is not taken for an unexplained one; §4 item 5 and §5 follow. (2) Act 7 gains the branch Owed item 15 names for the
> landing run's act 4, the same defect in the end-state act here: where the end-state guard run reproduces the
> committed `tools/audit/guard_state.json`, nothing is committed; §4 item 10 gains a second form of the closing
> sentence for an act 7 that commits nothing. (3) Act 2 runs only the two of its six tools that are live guard checks; the other four
> stand under `historical_records` in `tools/audit/guard_state.json` at commit `8f4c24d687` (§2 item 8; the landing run
> made the same change on 2026-12-09). (4) §0's reason for the untracked-handoff STOP follows (3): the tool it named is
> one of the four; the STOP is kept as the order of work. (5) §1 check 0 no longer asks a check to name a handoff
> entry, which `progress.md` replaced (R3); it names the sitting. **Not yet checked; the run waits for a check by a
> Cowork sitting other than the one that made this correction (§1 check 0).**
>
> **Checked and corrected 2026-12-15** by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 1)
> at 20:28, which wrote none of this file's earlier text: against the blob this file had before the correction of 20:14
> (`384d2eafa2…`), the file differs only at the places that correction names. Act 5a quotes ruling 2 of 2026-12-02,
> 23:50 as it stands at the standing file's blob in commit `b741be90cc`, lines 135 and 136, and carries out the
> standing file's §2 item 4 and Owed item 6; act 7 and §4 item 10 agree with Owed item 15. At `8f4c24d687`,
> `tools/audit/guard_state.json` lists the four tools taken out of act 2 under `historical_records` → `tools`, runs the
> two kept, both passing, and gives `failing_tools` as tool and arguments together; `gen_cluster_dispositions.py` runs
> there with three sets of arguments and fails with `--verify` alone, so act 5a's *"taken by tool and arguments
> together"* is needed. One correction, at act 5a's bound and §4 item 5: the ruling reaches *"every derived measurement
> file"* the application makes stale, and act 5a finds staleness only through the guards the runner runs; the bound
> now says so. The former wording is in this file's blob `d68c5f7aa8…`. **Not yet checked; the run waits for a check
> by a Cowork sitting other than the two that corrected it on 2026-12-15 (§1 check 0).**
>
> **Checked 2026-12-15** by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 1) at 20:36,
> which wrote none of this file's earlier text: against the blob this file had before the correction of 20:28
> (`d68c5f7aa8…`), the file differs only at its banner, act 5a's bound and §4 item 5 [checked: `git diff` of the two
> blobs]. Act 5a finds a newly failing guard only by comparing `summary` → `failing_tools` of the `guard_state.json`
> that `gen_guard_state.py` writes with the start commit's (its step (a)); the bound's added sentence says that, and
> §4 item 5 follows it. Ruling 2's *"every derived measurement file"* stands at the standing file's blob in commit
> `b741be90cc`, line 136. At `8f4c24d687`, `tools/audit/guard_state.json` lists under `historical_records` → `tools`
> the four tools act 2 dropped (`gen_session_start_read_size.py`, `gen_defense_share.py`,
> `gen_l3_outgoing_population.py`, `gen_per_session_reading.py`, as named in act 2 at commit `13bda7563c`), runs the
> two kept with exit 0, gives 13 `failing_tools` by tool and arguments, and runs `gen_cluster_dispositions.py` with
> `--verify` (exit 1), `--check` and `--producible` (exit 0 each) [checked]. No correction; the run's §1 check 0 is
> met for this file.

## 0. What this file is

**The rulings it carries out.** Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_28_application_approach_sitting.md`
(one applier tool; a short run per edit list: first checks, land the ruling record, run the applier and the guards,
commit and push). Ruling 1 (a) and (c) of `records/cowork/rulings/cowork_rulings_2026_11_30_lighter_applier_route_sitting.md`
(the user's word "E"): a run lands its edit list, every ruling record and ratification surface not yet in git, and a
modified standing instruction if there is one (read here as including this file on its first run, while it is
untracked); the header carries H1, H3, H4, a short H5, H7 and H8; handoff entries,
their logs and the standing file of the Cowork side are landed by a separate landing run
(`records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`). The applier is
`tools/audit/stretch_verify/apply_edit_list.py`, established. The earlier standing instruction,
`records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md`, stays in git as it is and is not used.

**The edit list.** Written by the Cowork side under `records/cowork/edit_lists/`. **The run's edit list is the one file
there that is untracked, or tracked and modified** (a rerun on a landed list: its banner then records a rerun check by a
Cowork sitting, which modifies it). None, or more than one: STOP. *The header* is its §0.

**The header's items.** H1: the rulings the list carries out, for the commit's provenance. H3: the three session-start
values. H4: each file the edits change, with its blob before and its expected blob after. H5: the applier's expected
exit code and outcome (exit 0, `applied`, checks C1 to C4 `true`, every edit found once). H7: the application commit's
subject. H8: one-off acts, YES or NO; if YES, the edit list's one-off section gives them in full.

**Why the run first checks that no handoff entry is untracked.** When this file was written,
`tools/audit/gen_per_session_reading.py` listed `records/cowork/handoff/` from the disk and stopped, exit 2, on any
file there with no commit that added it, so an untracked handoff entry or log turned that guard red. That tool now
stands under `historical_records` in `tools/audit/guard_state.json` and is not run (the standing file §2 item 8). The
check is kept as the order of work: the landing run comes first whenever one exists.

**What this file does NOT do.** It ratifies nothing and decides no algorithm. No file is changed except those this file,
the header and the edit list name. No `src/` edit, no golden, no test, nothing under `tools/corpus/` or
`tools/robust_stop/`, no measurement of the analysis, no decisions-register entry, no open-items row, no recommendation
anywhere. It does not cover a repair: a repair is a dispatch of its own. **The edit list's content is not judged by
you**; you report what the applier did.

**Four orders from `cowork_audit_protocol.md`, carried here because this run does not read that protocol:**
- **(i) The pin:** this file and the edit list are pinned with `git hash-object -w` (§1 check 3) and proven unmoved
  before act 1 stages them.
- **(ii) The report's self-check, all five items:** the guiding principles touched and conformance; the conventions
  (American English, no self-invented labels, music-theory words in their musical sense only, every non-musical use
  qualified); every number and premise cited to its object (D-431); the file-tools rule (D-253); uncertainty on any
  comparison (#24). §4 item 7.
- **(iii) Numbers in the report:** every number is read at its object in this session, with the command or tool named
  beside it; nothing is copied from this file or the header as a result. §4 item 8.
- **(iv) A waiting instruction runs only if its banner records its check as made:** §1 check 0.

**ON ANY STOP: restore nothing that is committed.** Report the STOP, what stands on disk and what is committed.

## 1. First checks — before any other act

Every shell command carries `; echo "exit:$?"` (`CLAUDE.md`, the bash-rules section, Rule 1). A command whose output may
be long is redirected to a file in your session scratchpad and read with the Read tool (Rule 2).

0. **The banners.** This file's banner must record a check by a Cowork sitting other than its writer, naming that
   sitting (by its handoff entry, or by the item of `records/cowork/progress.md` it was started on), made after its
   latest correction if it records one. Then run
   `python tools/audit/changed_paths.py > "<your scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"` (the sanctioned
   enumeration; the guard refuses `git status`) and read the output with the Read tool. Do not pipe it, and do not put a
   repository path inside a `python -c` string. Find the edit list there by §0's rule; read its banner and its §0 with
   the Read tool, and nothing else of it yet. Its banner must record a check by the same rule. Either check missing:
   STOP.
1. **The start time.** `date -Iseconds; echo "exit:$?"`. Record it.
2. **The tip.** Read with the Read tool: `.git/HEAD` must read `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` must read the same hash. Record it as **the start commit**. Anything else: STOP.
3. **The pins.** You read this file before pinning it; declare that in the report. Then
   `git hash-object -w records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md; echo "exit:$?"` and the
   same for the edit list. Record both hashes; there is no expected value.
4. **The working tree, from check 0's output:**
   - **No untracked file under `records/cowork/handoff/`.** Any: STOP, and say in the closing message that the landing
     run comes first (§0).
   - **The edit list**, found by §0's rule.
   - **The landing set:** every untracked file under `records/cowork/rulings/` and under `ratification_surfaces/`
     (subfolders included), each listed in the report; and this file, if it is untracked or modified. The set may be
     empty apart from the edit list.
   - **Under `records/cc/instructions/`:** this file (in the landing set if untracked or modified); the landing-run
     instruction, untracked or modified, is not landed and is not a STOP;
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` is not landed,
     not touched, and not a STOP. Any other untracked or modified file there: STOP.
   - **Any other untracked file under `records/cowork/edit_lists/`:** STOP.
   - **Untracked paths elsewhere expected:** those earlier sessions reported and did not land (under
     `scratch_artifacts/`; `Claude outputs/`; `Codex research inventory/`; `docs/research_papers/polyph9-release/`;
     `docs/research_papers/desktop.ini`; `docs/research_papers/rowe`; the two PDFs under `external resarch summary/`;
     `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`). List every other untracked path in the report;
     it is not landed and not a STOP.
   - **Tracked modifications:** `records/cowork/handoff/cowork_rules_and_plan_in_force.md` may be listed: report it, it
     is not landed (the landing run's), not a STOP. `tools/audit/claude_md_finer_archive.json` may be listed:
     `git hash-object` on it must print `1df4f20771b6782cbb965c293db4d445bc7ec892` and
     `git ls-tree <the start commit> -- tools/audit/claude_md_finer_archive.json; echo "exit:$?"` must show the same
     blob; then it is not a modification. `tools/audit/changed_paths_establishment.json` may be listed: report it, never
     stage it. **Any tracked modification of a file this run reads or writes, other than the edit list and this file:
     STOP.** Any other: report it, go on, never stage it. **Record the set of tracked modifications.**
5. **The target files.** For each file under H4, each in its own call: `git rev-parse <the start commit>:<path>; echo
   "exit:$?"` and `git hash-object <path>; echo "exit:$?"` must both print H4's start blob; and the same for any file the
   one-off section names with a start blob. Anything else: STOP.

## 2. What you read

1. **This file**, your first tool call, alone.
2. **`CLAUDE.md`** is loaded whole as a project memory file. Do not read it again. If it is not in your context: STOP.
3. **The session-start read by size and modification time (ruling 2 of 2026-11-27).** List the repository's top folder
   and `tools/audit/` with the file tools; compare `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json` with H3. A file equal in both is not read. A file that differs is read in
   full (`DECISIONS.md` in ranges of about 150 lines; of the gating answer only `★_the_live_gating_answer` →
   `gating_ids`). Report each. The project's shell guard refuses PowerShell `Get-Item` aimed at a repository path, and
   the file tools report neither size nor modification time. So where size and modification time cannot be read by a
   route the guard admits, use this route, the one the applier run of 2026-12-02 used, for each of the three files, each
   command in its own call: (1) `git rev-parse <the start commit>:<path>; echo "exit:$?"` and `git hash-object <path>;
   echo "exit:$?"` must print the same blob, which shows the file's content equals the start commit's; (2) `git cat-file
   -s <that blob>; echo "exit:$?"` gives the blob's size; (3) the Grep tool, in count mode, with the pattern `\r$` on
   the file gives the number of lines that end in a carriage return (the working tree may keep CRLF line ends where the
   blob has LF ones); (4) the blob's size plus that count must equal H3's size. All four holding: the file is equal and
   is not read. Any one not holding: the file differs and is read in full, as above. This route does not read the
   modification time; declare that, as a check narrower than H3's on the time field. Do not route around the guard.
   *(Corrected 2026-12-02, entry 1425; the wording of entry 1418's correction was: "The project's shell guard refuses
   PowerShell `Get-Item` aimed at a repository path, so where size and modification time cannot be read by a route the
   guard admits, show instead that each file's content equals its blob at the start commit and that its size equals
   H3's; declare it.")* (was: "PowerShell `Get-Item` may be used
   for size and time; declare it.")
4. **The edit list's banner and §0**, and its one-off section if H8 says YES. Its edits are not read as prose; their
   effect is read once, as the diff, in act 4 and the self-check.
5. **The applier's usage:** `python -I tools/audit/stretch_verify/apply_edit_list.py <edit list> <base folder> <report file>`;
   exit 0 when applied, 2 when refused; the report is JSON. Its docstring is read only if a result needs it; say so.
6. **`DEFECT_TYPES.md` whole**, for the self-check (ruling "1a" of
   `records/cowork/rulings/cowork_rulings_2026_11_28_reading_list_sitting.md`).
7. **The guard runner:** `python tools/audit/gen_guard_state.py` runs every guard and writes
   `tools/audit/guard_state.json`.
8. **Not read:** `cowork_handoff.md`, the protocol, `BUILD_AND_TEST.md`, handoff entries, the ruling records and
   surfaces the run lands, the target files beyond what the acts name.

## 3. The acts, in order

**No file is edited or created in the working tree until act 1 is committed, pushed and verified**, except in your
scratchpad.

1. **The landing commit.** Immediately before staging: run §1 check 2 again (the same hash) and hash this file and the
   edit list again (each equal to its pin). Then stage exactly the edit list and the landing set, each by name (never a
   folder or a pattern). Subject exactly: `record: <the edit list's file name> landed for its applier run, with the
   ruling records and surfaces not yet in git`. PUSH; verify that `.git/refs/remotes/origin/master` equals the new tip;
   `git show --stat <the new tip>; echo "exit:$?"` must show exactly those paths and nothing else.
2. **The artifacts the landing may turn red.** Run `tools/audit/changed_paths.py` again as in §1 check 0: no untracked
   file may remain under `records/cowork/rulings/`, `records/cowork/edit_lists/` or `ratification_surfaces/`, and the
   tracked modifications must be the recorded set less what act 1 landed; otherwise STOP. Then run each of these with
   `--check`, each in its own call, and record the exit code: `tools/audit/gen_status_batch_bound.py`,
   `tools/audit/gen_evidence_pin_membership.py`. Never run a tool listed under `historical_records` in
   `tools/audit/guard_state.json`.
   - **Exit 0:** nothing more.
   - **Exit 1, except `gen_status_batch_bound.py`:** run the writing form (`python <tool>; echo "exit:$?"`), then
     `--check` again, which must give 0. Then `git diff <the landing commit> -- <its artifact> > "<your
     scratchpad>/<tool>_diff.txt"; echo "exit:$?"`, read it, and report the movement by field. **A movement is admitted
     only where every moved field is caused by a path the landing commit added or modified**; name it. Otherwise STOP.
   - **Exit 1 from `gen_status_batch_bound.py`, exit 2 from any, or a second `--check` that fails:** STOP.
   If any artifact was rewritten: stage exactly those by name, subject exactly
   `record: artifacts regenerated after the applier run's landing commit`, PUSH, verify, and `git show --stat` must show
   those artifacts alone. Otherwise no commit here.
3. **The one-off acts.** H8 NO: none. H8 YES: do the edit list's one-off section exactly as written, with its checks,
   commit and push. You author no text. A STOP there is a STOP of this run.
4. **Apply the edit list.**
   - **(a) To a copy.** Copy each H4 file from the working tree into `<your scratchpad>/run/R` at the same relative path;
     each copy's `git hash-object` must print H4's start blob. Then
     `python -I tools/audit/stretch_verify/apply_edit_list.py <the edit list> "<your scratchpad>/run/R" "<your scratchpad>/run/copy_report.json" > "<your scratchpad>/run/copy_out.txt" 2>&1; echo "exit:$?"`.
     Expected: H5; each changed copy's `git hash-object` printing H4's expected blob; the report's changed files exactly
     H4's. Anything else: STOP; the working tree is not touched.
   - **(b) To the working tree**, from the repository's top folder:
     `python -I tools/audit/stretch_verify/apply_edit_list.py <the edit list> . "<your scratchpad>/run/apply_report.json" > "<your scratchpad>/run/apply_out.txt" 2>&1; echo "exit:$?"`.
     Expected: H5; the report's file entries equal to (a)'s; each changed file's `git hash-object` printing H4's
     expected blob.
   - **(c) Whatever (b)'s exit code**, run `tools/audit/changed_paths.py` again and record the tracked modifications:
     after exit 0, exactly H4's files besides the set act 2 left; after exit 2, that set alone (the applier's docstring,
     *LIMITS*, names where a refused run can still leave files changed); and list every untracked path ending
     `.apply_edit_list.tmp`: none after exit 0; after exit 2, report each and restore nothing.
   - **(d) The diff, for the report.** Read `.git/refs/heads/master`: the commit this act starts from. For each H4 file,
     `git rev-parse <that commit>:<path>; echo "exit:$?"` must print H4's start blob. Then
     `git diff <that commit> -- <each H4 file> > "<your scratchpad>/run/apply_diff.txt"; echo "exit:$?"`; read it whole
     and write its added and removed lines into the report. It is not compared with header lines and is not a STOP
     (Ruling 1 (a) of the lighter-route record).
   Anything other than expected in (a), (b) or (c), or a start blob in (d) that differs: STOP.
5. **The application commit.** Stage exactly H4's files by name. Subject: H7's, exactly. PUSH; verify;
   `git show --stat` must show exactly H4's files, modified.
5a. **What the application commit makes stale, regenerated and committed in this run** (the user's ruling 2 of
   2026-12-02, 23:50: *"The run that applies an edit list regenerates and commits, in that same run, every derived
   measurement file that its own application commit makes stale. They are no longer left stale for a separate
   regeneration instruction, check sitting and Claude Code run."*; the standing file §2 item 4).
   - **(a) Which guards.** `git show <the start commit>:tools/audit/guard_state.json > "<your
     scratchpad>/guard_start.json"; echo "exit:$?"` (act 7 uses the same file). Then
     `python tools/audit/gen_guard_state.py > "<your scratchpad>/guard_5a.txt" 2>&1; echo "exit:$?"`, and compare
     `tools/audit/guard_state.json` → `summary` → `failing_tools` with the same field in the start commit's copy. A
     guard, taken by tool and arguments together, that fails now and did not fail at the start commit is **newly
     failing**. Then `git restore tools/audit/guard_state.json; echo "exit:$?"`. No guard newly failing: this act ends,
     with no commit.
   - **(b) Each newly failing guard, in turn.** Read the tool's docstring for the form that writes its artifact, and
     nothing else of the tool; where the docstring gives none: STOP. Run `tools/audit/changed_paths.py` as in §1 check
     0, then that form, then `changed_paths.py` again: the files the writing form changed are those listed as modified
     after it and not before it. Run the guard again with the arguments `failing_tools` gives, which must exit 0. For
     each of those files,
     `git diff <the application commit> -- <that file> > "<your scratchpad>/<tool>_5a_diff.txt"; echo "exit:$?"`, read
     it, and report the movement by field. **A movement is admitted only where every moved field is caused by a file
     this run's commits changed, as `git diff --name-only <the start commit> <the application commit>; echo "exit:$?"`
     lists them, or by a file regenerated earlier in this act**; name the cause. Otherwise STOP.
   - **(c) Again, until none is left.** After (b), repeat (a): a guard newly failing now is taken by (b) in turn; a
     guard (b) has already regenerated that fails again: STOP.
   - **(d) The commit.** If any file was rewritten: stage exactly those files by name, subject exactly
     `record: artifacts the application made stale, regenerated in the applier run on <the edit list's file name>`,
     PUSH, verify, and `git show --stat` must show those files alone.
   - **The bound, declared in the report:** a guard that already failed at the start commit is not judged by this
     act, since it fails either way; list each by tool and arguments. The start commit's `guard_state.json` is taken
     as the guards' state at the start commit, as act 7 takes it. This act finds a stale file only through a guard
     that `gen_guard_state.py` runs; a derived file that no such guard checks is outside what it can find.
6. **The report**, `records/cc/reports/cc_report_applier_run_<the edit list's file name without .md>.md`, carrying §4
   items 1 to 9. If that path is already tracked, use `…_run_<n>.md` with `<n>` the smallest number from 2 up not yet
   present, and add `, run <n>` to the subject. Stage it alone, subject exactly
   `report: the applier run on <the edit list's file name>`. PUSH; verify; `git show --stat` must show that path alone.
7. **The end-state guard run.** `python tools/audit/gen_guard_state.py > "<your scratchpad>/guard_out.txt" 2>&1; echo "exit:$?"`.
   Read `tools/audit/guard_state.json` → `summary` (Grep for `"summary"` first) and `the_population` →
   `unclassified_candidates`, and the same fields at the start commit
   (`git show <the start commit>:tools/audit/guard_state.json > "<your scratchpad>/guard_start.json"; echo "exit:$?"`).
   Expected: `run`, `passing`, `failing` and the set of `failing_tools` equal, and `unclassified_candidates` empty. If
   all hold, first, each in its own call: `git hash-object tools/audit/guard_state.json; echo "exit:$?"` and
   `git rev-parse <the report commit>:tools/audit/guard_state.json; echo "exit:$?"`. The same blob: the run reproduced
   the committed file and there is nothing to commit; make no commit and report both values. Different blobs: stage
   `tools/audit/guard_state.json` alone, subject exactly
   `close: end-state guard run after the applier run on <the edit list's file name>`, PUSH, verify, `git show --stat`
   showing that path alone. If not all hold: do not commit it; `git restore tools/audit/guard_state.json; echo
   "exit:$?"`, and report the difference tool by tool.

## 4. What the report states, and the same in your closing message

1. §1's results, each value as printed; the pins and their declared departure; the checks repeated before act 1; §2
   item 3's result for each file; the landing set as found, path by path.
2. The landing commit by full hash, verified, and `origin/master` at it; act 2's results per tool (exit codes; any
   movement by field and its cause; the regeneration commit's hash if one was made).
3. Act 3: each one-off act's result as printed, with every negative test's exit code, outcome and refusal text, and the
   commit's hash; or "H8: NO".
4. Act 4: the applier's printed output and its JSON report whole, for (a) and (b); the hashes; (c)'s result; the diff's
   added and removed lines per file.
5. The application commit by full hash, verified. Act 5a: each newly failing guard by tool and arguments, its writing
   form and every exit code, the movement by field and its cause, and the regeneration commit's hash if one was made;
   or that no guard was newly failing. Its bound: every guard that already failed at the start commit, by tool and
   arguments, and the sentence on derived files that no guard checks, as act 5a gives it.
6. Every departure from this file or the header, declared; and a sentence that no recommendation is written anywhere.
7. **The self-check** (`CLAUDE.md`, its last section, with order (ii)): re-read the diff of every file you created or
   changed (the edit list's targets, any regenerated artifact, any file the one-off acts changed) against all five items
   and `DEFECT_TYPES.md`; say, per file and item, what you checked and found. A violation found is reported.
8. Every value read at its object in this session, with the command or tool named (order (iii)).
9. The start time and `date -Iseconds` taken just before the report, with the difference.
10. **In the closing message only:** the report commit and the end-state commit by full hash, verified (or that act 7
    made no commit), and `origin/master` at the last; act 7's result. Last sentence, exactly: *"The applier run ends
    here. The landing, the application, the report and the end-state guard run are committed and pushed. Nothing else
    was done."* Where act 7 made no commit, for either reason it gives, write *"The landing, the application and the
    report are committed and pushed; the end-state guard run was not committed, for the reason act 7's result gives."*
    in place of the second sentence. If the run
    stopped, write *"The applier run stopped as the report says"* in place of the second sentence; if the report was not
    yet written, write it with what was done, commit it alone with the subject
    `report: the applier run on <the edit list's file name>, stopped as the report says` (with `, run <n>` as act 6
    gives), and push; nothing else is committed.

## 5. Stop conditions

STOP and do nothing further except §4 item 10 when: a banner lacks its check (§1 check 0); an untracked handoff file
exists (§1 check 4); any other check in §1 fails, or a file §1 check 4 names as a STOP appears; `CLAUDE.md` is not in
context; a check before act 1 fails, or act 1's commit shows another path; act 2 finds an untracked file left, a
different set of modifications, `gen_status_batch_bound.py` red, an exit 2, a failing second `--check`, or a movement not
admitted; a check in the one-off section fails; act 4 (a), (b) or (c) differs from what is expected, or a start blob in
(d) differs; act 5a finds a tool whose docstring gives no writing form, a guard that does not exit 0 after its writing
form, a movement not admitted, or a regenerated guard failing again; a push cannot be verified; this file seems to
conflict with `CLAUDE.md`, the header or itself.
**Not a STOP:** an end-state guard result other than expected (reported, not committed); the diff (reported).
