# CC instruction — THE APPLICATION RUN, RESUMED: land the Cowork side's files, apply the coherence review's two edit lists in turn, regenerate what the run makes stale, report, run the guards

> **STATUS: WRITTEN AND CHECKED BY TOOL 2026-12-08** by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_eight.md`, whose handoff entry is
> **1589**, model `claude-opus-5-5`, under Ruling 1 (4) of
> `records/cowork/rulings/cowork_rulings_2026_12_07_leaner_working_method_sitting.md` (mechanical checks by tool by the
> writing sitting). It is the instruction of 2026-12-07
> (`records/cc/instructions/cc_instruction_coherence_review_application_run_2026_12_07.md`, committed in `723030840c…`)
> corrected after its run stopped at act 2 (d) (report
> `records/cc/reports/cc_report_coherence_review_application_run_stopped_2026_12_07.md`, commit `297b1c6add…`). What
> was corrected, and how it was checked, is in entry 1589 §2. Run by Claude Code once, when the user hands it over; the
> Cowork side never runs it. **If any expected result does not appear, stop at that step and report it.**

## 0. What this file is

**What it carries out.** Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_joint_ratification_sitting.md`
ratified the five specification files as the two edit lists leave them, and says the files reach those blobs only when
one Claude Code run applies both lists. This is that run. The two lists, already in git:
- **List 1:** `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md` (63 edits);
- **List 2:** `records/cowork/edit_lists/edit_list_coherence_review_second_2026_12_07.md` (61 edits), written against
  the files as list 1 leaves them.

Each list's §0 is its header (H1, H3, H4, H5, H7, H8, as the lighter applier-run instruction defines them). **The
lists' banners still read "NOT READY TO RUN"; that is overtaken and is not a STOP.** What they waited for is done: the
applier's extension (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`)
was made in commit `64af623557…` and verified by the Cowork sitting whose entry is 1587; the joint ratification is the
ruling above. The banners are not edited by this run.

**Two invocations, two application commits** — list 1, then list 2 — so that each commit carries its own list's H7
subject and its own H4 blobs. Neither list is read as prose by you.

**What the stopped run already did, and what this run therefore does not do again.** It committed the landing
(`723030840c4015ca3199edd4ffcf4a5f6d4c992f`: the earlier instruction, entries 1587 and 1588 with their logs, and the
standing file) and its report (`297b1c6add5c08c645990c0c8cdfac6249a23bcc`), and changed nothing else. Neither edit list
was applied; the five specification files are at list 1's H4 start blobs.

**What was wrong in the earlier instruction, and is corrected here.** Its act 2 ran eight tools with `--check` and, on
exit 1, their writing form. Three of the eight — `tools/audit/gen_l0_l1_outgoing_population.py`,
`tools/audit/gen_l3_outgoing_population.py` and `tools/audit/gen_per_session_reading.py` — are **retired** at the start
commit: `tools/audit/guard_state.json` lists each under `historical_records` → `tools` with `retired_invocation`
`--check`, and each one's reason says its artifact stays on disk as committed (#12). The guard does not run them, and
running their writing form would overwrite a frozen record. **This run does not run any of the three, in any form**, and
does not run any tool that `guard_state.json` lists under `historical_records`. The stopped run's act 2 (a) to (c) gave
0; they are run again here because the tip has moved.

**Why it still lands first.** The four files this run lands (this file, entry 1589 with its log, and the standing
file) go into git before the application commits, so that every commit after act 1 has a committed record of the
instruction it ran under.

**What the application makes stale — established by the writing side from the tools' code, and still checked by
you at the objects (act 6 and act 8).** The writing side of 2026-12-07 searched every Python file at the top of
`tools/audit/`, the passing guards of `tools/audit/decisions/`, `tools/open_items_split_check.py` and
`tools/notation_seams/gen_callpath_facts.py` for the five specification files' names and for walks of the tree, and 58
committed artifacts at the top of `tools/audit/` (the outgoing populations, the boot-pack manifest and the guard state
among them) for the five names (entry 1588 §2 item 3). Of the tools the guard runs and passes at the start commit, two
read `FRAMEWORK.md` and none reads the other four; one tool the guard does not run walks the whole tree:
- `tools/audit/gen_derivation_boot_pack.py` takes `FRAMEWORK.md` §5 and §9 by four heading anchors and removes three
  passages by anchor, each anchor required exactly once. All its subjects are frozen, so its manifest describes the
  frozen pack directories, not a re-render. On copies of the files as both lists leave them, the four headings and the
  three anchors each still occur exactly once, and each removed passage is byte-identical to the start. **Expected:
  unchanged, `--check` 0.**
- `tools/audit/gen_withheld_family_reading.py` reads `FRAMEWORK.md` from a pinned git blob, not the working tree.
  **Expected: unchanged.**
- `tools/audit/check_reference_map.py` is a point-in-time check of a 2026-09-16 report against the working tree as it
  then stood; it is not run by the guard and has no `--check`. **Not run here, on purpose.**
- Evidence besides the code: the application commit `30754a4635…` of 2026-12-02 changed `FRAMEWORK.md` and the L2 file
  (with `CLAUDE.md`), and every artifact it left out of date moved only by `CLAUDE.md` or by a landing
  (`records/cc/reports/cc_report_regeneration_run_a6826368d5.md` §3).
So the writing side expects the application to make **no** derived file stale. Act 6 checks that, and act 9 regenerates
anything it finds, under the admission rule stated there.

**What this file does NOT do.** It ratifies nothing and decides no algorithm. No file is changed except those this
file names. No `src/` edit, no golden, no test, nothing under `tools/corpus/` or `tools/robust_stop/`, no measurement of
the analysis, no decisions-register entry, no open-items row, no recommendation anywhere. The edit lists' content is
not judged by you; you report what the applier did. Every tool is run, never edited.

**Four orders from `cowork_audit_protocol.md`, carried because this run does not read it:** (i) this file is pinned with
`git hash-object -w` and proven unmoved before act 1; (ii) the report's self-check covers all five items: the guiding
principles touched and conformance; the conventions (American English, no self-invented labels, music-theory words in
their musical sense only, every non-musical use qualified); every number and premise cited to its object (D-431); the
file-tools rule (D-253); uncertainty on any comparison (#24); (iii) every number in the report is read at its object in
this session, with the command or tool named beside it, and nothing is copied from this file as a result; (iv) this
file runs only if its banner records its check.

**ON ANY STOP: restore nothing that is committed.** Report the STOP, what stands on disk and what is committed.
A file a writing form rewrote and that is not committed is restored with `git restore <path>` and reported, as act 9
already orders.

## 1. First checks — before any other act

Every shell command carries `; echo "exit:$?"` (`CLAUDE.md`, the bash-rules section, Rule 1). Output that may be long
goes to a file in your session scratchpad, read with the Read tool (Rule 2).

0. **The banner** must record a check. It does (above). Missing: STOP.
1. **The start time.** `date -Iseconds; echo "exit:$?"`.
2. **The tip.** Read with the Read tool: `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `297b1c6add5c08c645990c0c8cdfac6249a23bcc`, recorded as **the start
   commit**. Anything else: STOP.
3. **The pin.** Declare that you read this file before pinning it; then
   `git hash-object -w records/cc/instructions/cc_instruction_coherence_review_application_run_resumed_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
4. **The working tree.** `python tools/audit/changed_paths.py > "<your scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`
   (the sanctioned enumeration; the guard refuses `git status`), read with the Read tool, not piped, and no repository
   path inside a `python -c` string.
   - **The landing set, exactly these four**, each listed as stated, each with `git hash-object <path>; echo "exit:$?"`
     printing the blob given (blank: no expected value; record it):
     - this file, untracked — blank (it is pinned at check 3);
     - `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_nine.md`, untracked —
       `97353d059d8e86ffd868f29b524ba802eb3c012a`;
     - `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_nine_log.md`, untracked — blank;
     - `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, modified — `dce65155112d6fd8a1a5b68f25f3dfa588d57f89`.
     A file missing, listed otherwise, or at another blob: STOP.
   - **STOP class:** any other untracked or modified file under `records/cowork/handoff/`, `records/cowork/rulings/`,
     `records/cowork/edit_lists/` or `ratification_surfaces/`; any untracked or modified file under
     `records/cc/instructions/` other than this file (the instruction of 2026-12-07 is committed; listed at all, it is a
     STOP), except
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (untracked;
     not landed, not touched, not a STOP); any untracked file under `records/cc/reports/`; any of the five specification
     files listed as modified; any tracked modification under `tools/` other than the two named next.
   - **Not a modification, after its test:** `tools/audit/claude_md_finer_archive.json` may be listed; `git hash-object`
     on it must print `1df4f20771b6782cbb965c293db4d445bc7ec892` and `git ls-tree <the start commit> --
     tools/audit/claude_md_finer_archive.json; echo "exit:$?"` the same blob; otherwise STOP.
     `tools/audit/changed_paths_establishment.json` may be listed: report it, never stage it.
   - **Listed, not landed, not a STOP:** untracked paths under `scratch_artifacts/`, `Claude outputs/`,
     `Codex research inventory/`, `docs/research_papers/polyph9-release/`; `docs/research_papers/desktop.ini`;
     `docs/research_papers/rowe`; the two PDFs under `external resarch summary/`;
     `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. (The stopped run found exactly these, with the
     one tracked modification `tools/audit/claude_md_finer_archive.json`, report §2.) List any other path in the report; it is not
     landed and not a STOP unless the STOP class names it. **Record the set of tracked modifications.**
5. **The two edit lists**, each command in its own call: `git rev-parse <the start commit>:<path>; echo "exit:$?"` and
   `git hash-object <path>; echo "exit:$?"` must both print, for list 1, `e5c63f2dd18ed5931374844882d14105109af570`, and
   for list 2, `c9de7201a254003834528b43ca1d1eb4563003e8`. Then read each list's §0 with the Read tool (the section
   headed `## 0. The run's header`), and nothing else of it. List 1's H4 start blobs and list 2's H4 expected blobs are
   the ones §3 acts 3 and 4 use. Anything else: STOP.
6. **The applier.** `git rev-parse <the start commit>:tools/audit/stretch_verify/apply_edit_list.py; echo "exit:$?"`
   and `git hash-object tools/audit/stretch_verify/apply_edit_list.py; echo "exit:$?"` must both print
   `03821fa3e2b5da524c17707bf609aa3dbe1fa69f`. Otherwise STOP.
7. **The five target files**, each in its own pair of calls: `git rev-parse <the start commit>:<path>; echo "exit:$?"`
   and `git hash-object <path>; echo "exit:$?"` must both print list 1's H4 start blob:
   `FRAMEWORK.md` `ac073d5293ea034edcccfb98068dd419f74ccb64`;
   `cowork_derived_specification_l0_l1_2026_09_03.md` `76460cca53ae30a5fa30d4499b51ead87147a0ee`;
   `cowork_derived_specification_l2_2026_10_10.md` `4649056173649f55758c6f2d320e2771fb65c7bd`;
   `cowork_derived_specification_l3_2026_11_08.md` `dc6dde0b115daa5506583189ad449f5f55f82ca3`;
   `cowork_derived_specification_voice_leading_axis_2026_12_02.md` `fbb84aff7e34c5600e5862d5c94e6006d778c573`.
   Anything else: STOP.

## 2. What you read

1. **This file**, your first tool call, alone.
2. **`CLAUDE.md`** is loaded whole as a project memory file. Do not read it again. If it is not in your context: STOP.
3. **The session-start read (ruling 2 of 2026-11-27)**, by the route the lighter applier-run instruction's §2 item 3
   gives, against list 1's H3 (`STATUS.md` 12,041; `DECISIONS.md` 120,603; `tools/audit/nongating_apparatus_rows.json`
   178,409): for each file, each command in its own call, (1) `git rev-parse <the start commit>:<path>` and
   `git hash-object <path>` print the same blob; (2) `git cat-file -s <that blob>` gives its size; (3) the Grep tool,
   count mode, pattern `\r$`, gives the lines ending in a carriage return; (4) the size plus that count equals H3's.
   All four holding: the file is equal and is not read. Otherwise read it in full (`DECISIONS.md` in ranges of about
   150 lines; of the gating answer only `★_the_live_gating_answer` → `gating_ids`). The route does not read the
   modification time; declare that. Do not route around the guard.
4. **Each edit list's §0** (§1 check 5), and nothing else of either list.
5. **The applier's usage:** `python -I tools/audit/stretch_verify/apply_edit_list.py <edit list> <base folder> <report file>`;
   exit 0 when applied, 2 when refused; the report is JSON with `outcome`, `checks`, `files`, `edits` and `combined`.
   Its docstring is read only if a result needs it; say so.
6. **`DEFECT_TYPES.md` whole**, for the self-check (ruling "1a" of
   `records/cowork/rulings/cowork_rulings_2026_11_28_reading_list_sitting.md`).
7. **The guard runner:** `python tools/audit/gen_guard_state.py` runs every guard and writes
   `tools/audit/guard_state.json`.
8. **Not read:** the files this run lands, beyond the hashes §1 names; the five specification files, beyond the diff
   act 5 orders; any tool's source, unless a result needs it (say so).

## 3. The acts, in order

**No file is edited or created in the working tree until act 1 is committed, pushed and verified**, except in your
scratchpad.

1. **The landing commit.** Immediately before staging: §1 check 2 again (the same hash), and this file hashed again,
   equal to its pin. Stage exactly the four files of §1 check 4's landing set, each by name (never a folder or a
   pattern). Subject exactly: `record: the Cowork side's files landed before the coherence review's resumed application run`.
   PUSH; verify that `.git/refs/remotes/origin/master` equals the new tip, recorded as **the landing commit**;
   `git show --stat <the landing commit>; echo "exit:$?"` must show exactly the four paths (the standing file modified,
   the other three added).
2. **After the landing.** `tools/audit/changed_paths.py` again as in §1 check 4: no untracked file may remain under
   `records/cowork/handoff/`, nor this file; the tracked modifications must be the recorded set less the standing file;
   otherwise STOP. Then, in this order, each command in its own call. Each of the five is a live guard: the start
   commit's `tools/audit/guard_state.json` → `runs` holds it with arguments `--check`, exit 0, verdict `PASS`, and
   `historical_records` does not name it.
   - **(a)** `python tools/audit/gen_status_batch_bound.py --check; echo "exit:$?"`: must give 0; otherwise STOP.
   - **(b) to (e)**, each with `--check`: (b) `tools/audit/gen_evidence_pin_membership.py`;
     (c) `tools/audit/gen_specification_document_set.py`; (d) `tools/audit/gen_session_start_read_size.py`;
     (e) `tools/audit/gen_defense_share.py`.
     **Not run, in any form:** `gen_l0_l1_outgoing_population.py`, `gen_l3_outgoing_population.py`,
     `gen_per_session_reading.py` (retired; §0). Their artifacts are not regenerated, restored or staged.
     - **Exit 0:** nothing more.
     - **Exit 1:** run the writing form, `python <tool>; echo "exit:$?"`, which must give 0; then `--check` again, which
       must give 0. Then `git diff <the landing commit> -- <its artifact> > "<your scratchpad>/<tool>_diff_landing.txt";
       echo "exit:$?"`, read it, and report the movement by field. **A movement is admitted only where every moved field
       is caused by one of the four paths the landing commit added or modified**; name the path for each field.
       Otherwise STOP.
     - **Exit 2**, or a writing form or second `--check` that does not give 0: STOP.
     - What the writing side expects, a reading and not a substitute for your naming at the diff: (a) to (e) give 0.
       (The stopped run's (a) to (c) gave 0 after a landing of the same kind; (d) and (e) gave 0 in the guard run at
       `ca85dd90c0…`.)
   - **The first regeneration commit.** If any artifact was rewritten, stage exactly those by name, subject exactly
     `record: artifacts regenerated after the landing commit of the coherence review's resumed application run`, PUSH, verify,
     and `git show --stat` must show those artifacts alone. If none was rewritten, no commit here.
3. **Apply list 1.**
   - **(a) To a copy.** Copy each of list 1's five H4 files from the working tree into `<your scratchpad>/run1/R` at the
     same relative path; each copy's `git hash-object` must print list 1's H4 start blob. Then
     `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md "<your scratchpad>/run1/R" "<your scratchpad>/run1/copy_report.json" > "<your scratchpad>/run1/copy_out.txt" 2>&1; echo "exit:$?"`.
     Expected: exit 0; `outcome` `applied`; checks C1 to C4 all `true`; 63 edits, each current text found once in its
     turn; `combined` `[[10, 11, 12], [16, 17, 18], [20, 21], [37, 38, 39]]`; the report's changed files exactly H4's
     five; each changed copy's `git hash-object` printing list 1's H4 expected blob. Anything else: STOP; the working
     tree is not touched.
   - **(b) To the working tree**, from the repository's top folder:
     `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md . "<your scratchpad>/run1/apply_report.json" > "<your scratchpad>/run1/apply_out.txt" 2>&1; echo "exit:$?"`.
     Expected: as (a), the report's file entries equal to (a)'s, each changed file's `git hash-object` printing list
     1's H4 expected blob.
   - **(c) Whatever (b)'s exit code**, `tools/audit/changed_paths.py` again: after exit 0, the tracked modifications are
     exactly the five H4 files besides the set act 2 left; after exit 2, that set alone (the applier's docstring,
     *LIMITS*, names where a refused run can still leave files changed); and no untracked path ending
     `.apply_edit_list.tmp` after exit 0 (after exit 2, report each and restore nothing).
   - **(d) The first application commit.** Stage exactly the five H4 files by name. Subject: list 1's H7, exactly.
     PUSH; verify; `git show --stat` must show exactly the five files, modified. Record it as **the first application
     commit**.
   Anything other than expected in (a), (b) or (c): STOP.
4. **Apply list 2**, the same four steps under `<your scratchpad>/run2/`, with list 2 and its §0:
   - (a)'s copies must hash to list 2's H4 start blobs (they equal list 1's H4 expected blobs); expected: exit 0;
     `applied`; C1 to C4 `true`; 61 edits, each found once; `combined` `[[9, 22], [25, 29], [26, 30]]`; the five
     changed copies at list 2's H4 expected blobs: `FRAMEWORK.md` `6590781709ae0f9ccdc256731d43c9bd843a7e47`, the L0/L1
     file `6fcddfc972357c5ca19e4419cfb901f31f674120`, the L2 file `1b5e07abab050f06acfc1e61f060d90fcdbaea37`, the L3
     file `3d7c9878a1d98b28bb8a39d78e07bad50ec47a38`, the axis file `79ec12b0448b2961f351a5d29dda9e2ea0ff82d2` (the
     blobs Ruling 2 of the joint-ratification record ratified);
   - (b) and (c) as in act 3;
   - (d) **the second application commit**, subject list 2's H7, exactly; `git show --stat` exactly the five files,
     modified.
   Anything other than expected: STOP.
5. **The diff, for the self-check.** `git diff <the landing commit or the first regeneration commit, whichever is
   later> <the second application commit> -- FRAMEWORK.md cowork_derived_specification_l0_l1_2026_09_03.md
   cowork_derived_specification_l2_2026_10_10.md cowork_derived_specification_l3_2026_11_08.md
   cowork_derived_specification_voice_leading_axis_2026_12_02.md > "<your scratchpad>/apply_diff.txt"; echo "exit:$?"`;
   read it for the self-check (§4 item 7). Its lines are **not** copied into the report: the files' content is fixed
   by H4's blobs, and every new text was checked by tool against its ratified surface before this run (the lists'
   banners). Not a STOP.
6. **What the application made stale.** Run (a) to (e) of act 2 again, in the same order and by the same rules, with
   two differences: a movement is admitted only where every moved field is caused by one of the five specification
   files, changed by the two application commits (name the file and the commit for each field), and the diff is taken
   against the second application commit (`<tool>_diff_application.txt`). Then
   `python tools/audit/gen_derivation_boot_pack.py --check > "<your scratchpad>/bootpack_check.txt" 2>&1; echo "exit:$?"`,
   read the output: expected exit 0 and its last lines naming each frozen subject at its recorded blobs; exit 1 is
   handled by the same rule; exit 2 is a STOP. The writing side expects every one of the six to give 0.
   **The second regeneration commit.** If any artifact was rewritten here, stage exactly those by name, subject exactly
   `record: artifacts regenerated after the coherence review's two application commits`, PUSH, verify, `git show
   --stat` showing those artifacts alone. If none, no commit here.
7. **The report**, `records/cc/reports/cc_report_coherence_review_application_run_resumed_2026_12_08.md`, carrying §4 items 1
   to 9. Stage it alone, subject exactly `report: the coherence review's resumed application run`. PUSH; verify; `git show
   --stat` showing that path alone.
8. **The end-state guard run.** `python tools/audit/gen_guard_state.py > "<your scratchpad>/guard_out.txt" 2>&1; echo "exit:$?"`.
   Read `tools/audit/guard_state.json` → `summary` (Grep for `"summary"` first) and `the_population` →
   `unclassified_candidates`, and the same fields at the start commit (`git show <the start commit>:tools/audit/guard_state.json
   > "<your scratchpad>/guard_start.json"; echo "exit:$?"`). Expected: `run` 78, `passing` 65, `failing` 13, the set of
   `failing_tools` equal to the start commit's, and `unclassified_candidates` empty. If all hold: stage that file alone,
   subject exactly `close: end-state guard run after the coherence review's resumed application run`, PUSH, verify, `git show
   --stat` showing that path alone. Then act 9 does not apply.
9. **Only if act 8's result differs.** No tool that the start commit's `guard_state.json` lists under
   `historical_records` is run here in any form. Do not commit `tools/audit/guard_state.json`;
   `git restore tools/audit/guard_state.json; echo "exit:$?"`. For each tool that passed at the start commit and fails
   now: if its failing run's arguments are exactly `--check` and its exit code is 1, run its writing form, then
   `--check` again (must give 0), and take its artifact's diff against the latest commit; the movement is admitted by
   act 6's rule (or act 2's, where a landed path is the cause). If every such tool's movement is admitted: stage exactly
   those artifacts, subject exactly `record: artifacts regenerated after the end-state guard run of the coherence
   review's resumed application run`, PUSH, verify, then run act 8 again once; if it now holds, commit `guard_state.json` as
   act 8 says; if not, restore it and report. Any other case (an exit 2, other arguments, a movement not admitted, a
   tool newly passing, a changed `run` count, or an unclassified candidate): rewrite nothing, `git restore` any
   artifact a writing form changed, and report the difference tool by tool. Then add one section to the report with
   act 9's results, stage the report alone with the subject `report: the coherence review's resumed application run, act 9`,
   push and verify.

## 4. What the report states, and the same in your closing message

1. §1's results, each value as printed; the pin and its declared departure (read before pinned); §2 item 3's result for
   each file; the landing set path by path with its blob; every path listed as not landed, with its reason.
2. The landing commit by full hash, verified, and `origin/master` at it; act 2's exit codes per tool, each movement by
   field with its admitted cause, and the first regeneration commit's full hash if one was made.
3. Acts 3 and 4: for each list, the applier's printed output and its JSON report whole for (a) and (b); every hash;
   (c)'s result; the application commit's full hash, verified.
4. Act 5: that the diff was taken and read, its size in lines, and nothing of its content.
5. Act 6: each exit code; each movement by field with its admitted cause; the boot pack's printed lines; the second
   regeneration commit's full hash if one was made.
6. Every departure from this file or the headers, declared; a sentence that no recommendation is written anywhere.
7. **The self-check** (`CLAUDE.md`, its last section, with order (ii)): re-read the diff of every file you changed (the
   five specification files, from act 5; any regenerated artifact) against all five items and `DEFECT_TYPES.md`; say,
   per file and item, what you checked and found. A violation found is reported, not fixed.
8. Every value read at its object in this session, with the command or tool named (order (iii)).
9. The start time and `date -Iseconds` taken just before the report, with the difference.
10. **In the closing message only:** the report commit and the end-state commit by full hash, verified, and
    `origin/master` at the last; act 8's result, and act 9's if it ran. Last sentence, exactly: *"The application run
    ends here. The landing, the two applications, the report and the end-state guard run are committed and pushed.
    Nothing else was done."* If a regeneration commit was made, name it in the sentence before. If the end-state
    result was not committed, write *"The landing, the two applications and the report are committed and pushed; the
    end-state guard result was not committed, as the report says."* as the second sentence. If the run stopped, write
    *"The application run stopped as the report says"* in place of the second sentence; if the report was not yet
    written, write it with what was done, at
    `records/cc/reports/cc_report_coherence_review_application_run_resumed_stopped_2026_12_08.md` (whether the stop
    came before or after the landing commit), commit it alone with the subject `report: the coherence review's resumed
    application run, stopped as the report says`, and push; nothing else is committed.

## 5. Stop conditions

STOP and do nothing further except §4 item 10 when: the banner lacks its check; any §1 check fails, or a file §1 check 4
names as a STOP appears; `CLAUDE.md` is not in context; a check before act 1 fails or act 1's commit shows another path;
act 2 or act 6 finds an untracked file left, a different set of modifications, `gen_status_batch_bound.py` red, an exit
2, a failing second `--check` or a movement not admitted; acts 3 or 4 differ from what is expected; a push cannot be
verified; this file seems to conflict with `CLAUDE.md`, a header or itself. **Not a STOP:** the lists' banners reading
"NOT READY TO RUN" (§0); an end-state guard result other than expected (act 9).
