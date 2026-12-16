# CC instruction — the audit's caller scan and the layer tagging of the mixed files: this step's records landed, a caller scan added to the inventory generator and run over the whole of src/, checked by hand, the 25 mixed files cut into units and tagged by layer, a second tagger's sample, the counts, and guard runs at the start and the end

> Written 2026-12-16 by the Cowork session started 09:08 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: the audit's mechanical
> batches go to Claude Code with Sonnet (the rulings log, 2026-12-16, 01:39, question 3); the unit taggers' judgment
> is bounded by their brief and measured by a second tagger, so medium effort is enough. Every subagent of this run
> runs on the session's model; set no other model. Modeled on the sizing run's dispatch
> `records/cc/instructions/cc_instruction_audit_sizing_run_2026_12_16.md`, whose run landed.
>
> **What it is for.** The audit's cut was ruled 2026-12-16, 09:05 (the rulings log, six entries;
> `ratification_surfaces/cowork_audit_cut_and_order_surface_2026_12_16.md`). This run does two of its mechanical
> steps. (a) Question 3 (A): the functions outside `src/composing/` that call into the module enter the audit, found by
> a caller scan added to the inventory generator and run over the whole of `src/` (code outside `src/` is not scanned;
> `tools/batch_analyze.cpp`, the one such file that includes the module, is in population B). The scan finds units
> that **name** the module, not resolved calls: a *caller* is a function, or a file's scope, that names something only
> the module defines; a unit that names only names also used or defined outside the module is listed apart as
> *ambiguous-only*, to be read at the code before its portion is cut. It is reconciled as DT-26 requires (the
> scan's pattern over the whole tree, the two sets compared, every hit outside the first scope listed), and checked
> once against a hand count before it carries load (#19). (b) Question 5 (B): the 25 files the sizing run's tag table
> tags `mixed` are tagged by layer at a finer grain, with a second tagger's sample, which is also DT-21's
> re-verification of those files' tags at the code. The grain is the **unit**: each function, each type declared in a
> header, and the rest of a file's scope, so that every row the inventory lists for those files falls in one unit.
> **The scan also serves the settling step of question 1** where it fits [judgment of the writer]: inside the module it
> lists candidate call edges (a line inside a function that names a function defined in the module), the caller list
> that step starts from; which of them run only through the legacy arm is still read at the code by Opus.
>
> **This run is not a blind pass**, so the withholding script of the ruling of 2026-12-16, 01:39 (question 1) does not
> bind it. Its unit tag table is the blind first pass's input, so the unit taggers are given only their brief
> `records/cowork/audit_calls/unit_tagger_brief_2026_12_16.md` (which points into the sizing run's brief) and their
> files, and are barred from the file-level tag table, `ARCHITECTURE.md`, `DEFECT_TYPES.md`, the open-items files and
> every record but those two briefs. Nothing given to them says how their files were tagged before. Your
> own prompts to the subagents are the verbatim texts of acts 4 to 6, with only the paths and units filled in: add
> nothing.
>
> **Expectations, written before the run** (§3.6 of the phase surface: every audit measurement writes down its
> expectations first, and a surprise is a STOP):
> - the five July modes and `--layer specaudit` without `--calls` give the same folders and output before and after
>   the patch, and `--calls` gives act 2's output and blobs exactly [checked: the writer's clone, below];
> - the unit list and the draw are act 3's exactly [checked: the same clone];
> - the hand check of act 4 finds the scan's specific and qualified hits on the three files exactly, each with the
>   function that holds it: 4, 48 and 4 triples of a line, a name and a function [reading for the function column; the
>   lines and names checked by the writer's second route, below];
> - the second tagger agrees with the first on at least 24 of its 30 units [reading: Cowork's expectation, not
>   measured before];
> - the guard run at the end equals the one at the start [reading: so it did in the sizing run, which also landed
>   records and wrote new files under `tools/audit/specaudit/`; whether a guard reads the new tool file was not
>   established].
>
> **Checked before handover by the writer** [checked], on a clone of the central repository at the start commit
> `65c6a95e60…` (Linux, Python 3.13, files compared as git blobs, so with LF line ends as on your computer):
> - the two replacements of `records/cowork/audit_calls/gen_inventory_calls_patch_2026_12_16.md`, parsed from the
>   file and applied, give blob `21a029c16fb1e36cb5832f3b5c6950d399a3a313`;
> - the five July modes and `--layer specaudit --tags … --second …` give the same folders and standard output before
>   and after the patch;
> - `--calls` gives every line and blob of act 2;
> - the scan's 1,107 specific and qualified hits in the 32 reaching files (a line and a name each) are the hits a
>   second route finds, a script that shares no code with the generator (gcc's own comment stripper, a separate literal
>   stripper) given the scan's list of names; of the 4,705 ambiguous hits, that route misses one, on a continuation line
>   of a macro (below). That route checks the blanking and the matching, not the list of names, its classes, the
>   include closure or the function column;
> - `specaudit_units.py --list` gives act 3's output and blob, its every row reconciled against `tag_table.csv`;
>   `--count` and `--second`, run on a made-up table, validate, count, reconcile and compare, and refuse an invalid
>   table with exit 2;
> - the draw and the comparison scripts give act 3's draw and act 4's comparison on the writer's own hand list, and the
>   comparison fails when one pair is taken out.
> Not reproduced (only the run gives them): the guard runs, the evidence-pin check, the July modes on your computer,
> the hand check, the tagging and the second tagger.
>
> **Known limits of the scan, stated and not changed.** (1) The generator's `blank_code` blanks the first line of a
> preprocessor directive and not its continuation lines, so a macro's body is read as code; in today's code that
> touches one ambiguous hit and no specific one [checked: the second route above]. The draw of act 3 takes no file
> with a continuation line. (2) A module type's data members and the module's namespace-scope constants are not names
> of the scan, so a unit that only reads a module type's fields through an object it does not name is not a caller
> (for example `contextsEqual` in `src/notation/tests/notationdecodecache_tests.cpp`, found by the fresh reader). (3)
> A name the module shares with code outside it is ambiguous wherever it stands, so a unit that calls the module only
> through such a name (the configuration's getters and setters, which the preferences model also defines, among them)
> is ambiguous-only, not a caller. (4) The scan's arithmetic lines are identities kept against a slip in the code; the
> comparison DT-26 asks for is the lists it prints (the files reached through a header, population C against the
> direct set, the callers outside C). (5) A function's unit runs from the line of its name to its closing brace, so a
> return type or template line above the name belongs to the file's scope; in today's code that leaves one unit,
> `collectRegionTones` in `src/notation/internal/notationcomposingbridgehelpers.cpp`, ambiguous-only though its return
> type names a module type (found by the second fresh reader). The hand check's function rule copies it. **What the
> hand check of act 4 does not cover:** the include closure, the list of names and their classes (those rest on the
> tool's code, read by the fresh reader, and on the lists printed for the Cowork side's check after the run).
>
> **Checked 2026-12-16 by a fresh reader that wrote none of this file** (a subagent of the writing session, given
> this file, the patch file, the briefs, the unit tool, the scripts and expected files, and the clone to run them on).
> It reproduced the patch's blob, the six modes' equality, the scan's output and blobs, the unit list, the draw, the
> made-up tables' validation, the batches' 233 units and the 13 blobs of §2 check 7's second table. **Its upheld
> findings of the first kind, each corrected:** a name that a file outside the module itself defines (for example
> `staffIsEligible` in `src/notation/internal/notationanalysisinternal.h`) was counted specific, so units that call
> nothing in the module were callers (now ambiguous, and the banner says a caller *names* the module); the hand check
> compared lines and names only and allowed a script (now lines, names and functions, the Read and Write tools only,
> and the banner says what it does not cover); the unit taggers were told their files are *mixed* (removed); a unit
> tagged twice, or a second table not equal to the sample, had no correction route (act 7 step 0). **Its findings of
> the second kind, each corrected:** the scan's identities were called a reconciliation; the caller counts mixed
> functions and file scopes; three limits were not stated (field-only readers, code outside `src/`, the sizing brief's
> sentence on function bodies); *no access* said more than a brief's bar; the hand-check script passed a missing file;
> `git show --stat` cannot show what was added; the units were described less fully than built; §4 said more than the
> guard runner's own run allows.
> **Second fresh reader, on the corrections only:** it reproduced the new blob, the output and blobs, the unit list
> and the draw, and checked that all 139 names the new rule makes ambiguous have a definition or declaration outside
> the module. **Its upheld findings of the first kind, each corrected:** the brief still implied an earlier tagging;
> its Grep rule took away the search for callers under `src/`; the hand-check prompt forbade the Write tool it needs.
> Of the second kind, corrected: the brief's count of changes; act 7's routing of a wrong line count and of the
> sample check's lists (now labelled); limit (5) of the banner (found by it); a code comment's old wording (so the
> generator's blob and the manifest's content hash were redone). Not changed: the hand-check prompt's function rule
> differs from the tool's for a constructor with an initializer list, where no specific hit stands in the drawn files.
> **Third fresh reader, on those corrections only:** all held, and it reproduced the blob, output, blobs and manifest
> hash. It upheld one finding of the first kind: a Grep without a path, from the repository's root, would print lines
> of the earlier tag tables, which name the files' functions [checked at the tables]. Under the standing file §1 item
> 27 no fourth reader ran on the whole: the subject was settled by that look-up and the brief now sets a path for every
> Grep. **One fresh reader then checked that correction only:** it closed the route (nothing under `src/` holds a tag
> table or a tagger's output [relayed]); its upheld finding, corrected: *"one file you may open"* let a tagger search
> the whole roadmap, whose lines assign layers and open items to files of the batches, so a Grep is now set to `src/`
> (code files only, by the glob `*.{cpp,h}`, since a tracked text report under `src/composing/tests/` holds suspicion
> text) or to one of the three files the brief allows under `tools/audit/specaudit/`. That correction went unchecked,
> as the standing rule provides.
> **Changes after the checks, not seen by any reader:** the landing table of §2 check 7, filled from `git hash-object`
> on the user's computer after the files were landed there, and this record.
>
> The Cowork side writes this file and never runs it, and does not touch it or any file it names while the run is
> going. **Algorithm: none.** A new option of a measurement tool of the audit, a new tool that counts tags, their
> artifacts, and records; no analysis code, specification, test, golden or measured value of the analysis changes.
> **If any expected result does not appear, stop at that step and report it, unless the step itself says what to do
> instead.** On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start and keeps its result. Restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's 16 files in one commit, this file among them. Then checks the evidence pin.
3. **Act 2.** Runs the generator's five July modes and its specaudit mode, applies two replacements that add the
   option `--calls`, runs the same modes again to show they are unchanged, runs the caller scan, and commits the tool
   with its artifacts.
4. **Act 3.** Writes the unit list of the 25 mixed files, and draws the hand check's three files and the second
   tagger's 30 units.
5. **Act 4.** A fresh subagent finds by hand the scan's hits in three files, to check the scan on today's code (#19).
6. **Act 5.** Six fresh subagents tag the 233 units of the 25 mixed files, by the brief, each into your scratchpad.
7. **Act 6.** Then one more fresh subagent tags the 30 drawn units, by the same brief.
8. **Act 7.** The two tables enter the tree; the unit tool validates the tags, counts rows per tag, reconciles the
   sums, compares each file's units with its file-level tag, and measures the second tagger's agreement. Committed.
9. **Act 8.** Runs the guard runner again and compares it with act 0. Restores `guard_state.json`; commits nothing.
10. **Act 9.** Writes the report, with the self-check, and lands it.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities. That means no
   `git grep` either, and no `cat` of a scratchpad file: the repository's shell hook refuses it. Use
   `python tools/audit/changed_paths.py` instead of `git status`, in every form.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Never run a tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Run a tool in writing form only where an act names that form: the guard runner;
   `tools/audit/gen_inventory.py` (act 2); `tools/audit/specaudit_units.py` (acts 3 and 7);
   `tools/audit/gen_evidence_pin_membership.py`, only where act 1 step 3 says so. Edit no file except as an act says.
   Edit none of the files act 1 lands.
5. Every push is `git push origin master; echo "exit:$?"`. Verify it by reading `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` with the Read tool: both must hold the new commit.
6. **Restoring `guard_state.json`**, wherever an act says so, is two calls:
   - `git cat-file -p HEAD:tools/audit/guard_state.json > tools/audit/guard_state.json; echo "exit:$?"`;
   - `git add tools/audit/guard_state.json; echo "exit:$?"`.

   Confirm with the Grep tool that the file has no line ending in a carriage return, and with `changed_paths.py` that
   it is not listed. Never `git restore` it.
7. Never stage any of these:
   - `tools/audit/claude_md_finer_archive.json`;
   - `tools/audit/changed_paths_establishment.json`;
   - the untracked `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`;
   - the untracked `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`;
   - anything under a `__pycache__/` folder, or under `scratch_artifacts/` or `docs/research_papers/`.
8. **The scripts.** This run's own are landed by act 1 under `records/cowork/audit_calls/scripts/`; the sizing run's
   `cmp_guard.py`, `cmp_text.py`, `cmp_modes.py` and `cmp_manifest.py` are used where they stand, under
   `records/cowork/audit_sizing/scripts/` (in the tree since commit `d180a9c1bc…`, the sizing run's act 1). All are
   run with `python -I`. This run's are checked once, in §2 check 7, by their blobs; the sizing run's by theirs in
   the same check.
9. **Subagents.** Each subagent of acts 4 to 6 is a fresh one (the Agent tool, general-purpose), started with the
   verbatim text the act gives, `<scratchpad>` written as your scratchpad's absolute path. Act 5's six may run in
   parallel. A subagent's reply is not evidence: what it wrote is read and checked by the act's script.
10. **The self-check of `CLAUDE.md`** for act 2's code and the unit tool is made in act 9, after the unit tag table is
    committed in act 7, so that nothing this session reads from the defect catalog can reach a tagger's prompt (the
    ruling of 2026-12-16, 01:39, question 1, applies that order to the blind passes; this run keeps it).

**Four orders from `cowork_audit_protocol.md`, carried because this run does not read it:**
- (i) this file is pinned with `git hash-object -w` (§2 check 4), and is read from that pin if read again;
- (ii) the report's self-check covers all five items: the guiding principles touched, and conformance; the conventions
  (American English, no self-invented labels, music-theory words in their musical sense only); every number cited to
  its object; the file-tools rule; the uncertainty of each comparison (#24);
- (iii) every number in the report is read at its object in this session with the command named, never copied from
  this file;
- (iv) this file's banner records its check (§2 check 0).

## 2. First checks, before any act

0. **The check of this file.** Read its banner. It must record a check by a fresh reader that wrote none of this file,
   and say which changes, if any, came after that check. Otherwise STOP, before any other act.
1. **This file** is your first tool call, read alone. `CLAUDE.md` is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`. Its date part (`YYYY-MM-DD`) is **the run's date**.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`. `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `65c6a95e600bcc8c7d2fe582df0bcf7cb5907294`, which is **the start
   commit**. Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_audit_calls_and_units_run_2026_12_16.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The two standing checks**, each in its own call:
   - `python tools/audit/size_cap_check.py; echo "exit:$?"`;
   - `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`.

   Each must exit 0; otherwise STOP and report its whole output.
6. **The session-start values.** For each of `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call:
   - `git rev-parse 65c6a95e60:<path>` and `git hash-object <path>` must print the same blob;
   - `git cat-file -s <that blob>` gives its size;
   - the Grep tool, in count mode, with the pattern `\r$`, gives the lines ending in a carriage return.

   The size plus that count must equal 12041, 122453 and 178752 respectively. If all hold, none is read. Otherwise read
   the one that differs in full and report it; that is not a STOP.
7. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list. In the table, `ac/` stands for
   `records/cowork/audit_calls/` and `sc/` for `records/cowork/audit_calls/scripts/`. Write the full path in every
   command.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cowork/progress.md` | `0c5768d4077a92522ed1a1e159b0f968599c46b3` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `a39dbe5b1d7501cda499ce28be7f1190404078a5` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `fe518de7619dea4f6613b52206bee6f7ed806ff4` | modified |
   | `ratification_surfaces/cowork_audit_cut_and_order_surface_2026_12_16.md` | `279ec2798edf0e411bf40d5595ef6d4aa7966cd1` | untracked |
   | `records/cowork/audit_sizing/cut_surface_fresh_reader_findings_2026_12_16.md` | `e9ed829170e267f901b4c5eaaf0f9d0c91a57a2c` | untracked |
   | `ac/gen_inventory_calls_patch_2026_12_16.md` | `9391ed32ad6c9fe4700011774c620e25c8336d20` | untracked |
   | `ac/unit_tagger_brief_2026_12_16.md` | `a8a4df0c2464ad225cd8178a6a65c59ebb2b109d` | untracked |
   | `ac/expected_calls_stdout_2026_12_16.txt` | `556c89a80af11f25d2b1e6b523546bc0352b0b81` | untracked |
   | `ac/expected_units_stdout_2026_12_16.txt` | `8865e8cd1bff90e66dcf2dec9e9cd1c962c7f26e` | untracked |
   | `ac/expected_draw_2026_12_16.txt` | `f16c7ad2cb98b1b7ab27c0a17b5b42fca614cc39` | untracked |
   | `sc/draw.py` | `cf8baa132fd36bfef1cba3d2f3274ee4af475527` | untracked |
   | `sc/cmp_calls_handcheck.py` | `d239282e2e63c985822e567506a706277d88fc75` | untracked |
   | `sc/merge_units.py` | `0baea2778b0cc76e55e1fb3018d50d14620a0e63` | untracked |
   | `sc/cmp_sample.py` | `3fee2ce9f0b1296f0a110b5c9078dc2f4a00fb7d` | untracked |
   | `tools/audit/specaudit_units.py` | `a9b908f238c002bda8be73e43474c0aa900396f8` | untracked |
   | `records/cc/instructions/cc_instruction_audit_calls_and_units_run_2026_12_16.md` (this file) | the pin of check 4 | untracked |

   Also, each in its own call: `git rev-parse 65c6a95e60:<path>` and `git hash-object <path>` both print the blob
   shown, and `changed_paths.py` does not list the path:

   | Path | Blob at the start commit and on disk |
   |---|---|
   | `tools/audit/gen_inventory.py` (act 2) | `2bbbf6af4fdf552ac21a7435b672f952299cad39` |
   | `FRAMEWORK.md` (read by the taggers) | `9d594e954d911989d6fcbc7f29b48d019da3d754` |
   | `records/cowork/audit_sizing/tagger_brief_2026_12_16.md` (read by the taggers) | `3d8a5823dc86f8ad3f682b6d2cdf304ff8eeda7b` |
   | `tools/audit/specaudit/tag_table.csv` (read by the unit tool) | `64742efbb0185beefa086594b26da7039776fcc9` |
   | `tools/audit/specaudit/manifest.json` | `f96cfba38da11894472d67a359765d9b38da7617` |
   | `tools/audit/specaudit/tag_table_input.tsv` (act 2, mode `sa`) | `5289e97c17e9ecb2d3553c0be7a71c4e1888ac54` |
   | `tools/audit/specaudit/second_tagger_input.tsv` (act 2, mode `sa`) | `bb8866d3b16e7ee02c303d8e967ccb79beb0f322` |
   | `tools/audit/guard_state.json` | `7f520974fb0a98e9a114ea143fd82ad224be352c` |
   | `tools/audit/evidence_pin_membership.json` | `1c0f9fd7608db138b15a68ab3c7f92d53229697b` |
   | `records/cowork/audit_sizing/scripts/cmp_guard.py` | `ee0d0089cc41b0085657d42c91c9d65b3c664eff` |
   | `records/cowork/audit_sizing/scripts/cmp_text.py` | `1d5322a4a36d198ec1ea6f7964446e36ba6cca63` |
   | `records/cowork/audit_sizing/scripts/cmp_modes.py` | `ed39ba7e57f34a9a7b9887a3cfe00d69829a1804` |
   | `records/cowork/audit_sizing/scripts/cmp_manifest.py` | `61dde41df3516bf5dff07846ffa16dd50d7f749c` |

   - **STOP class:**
     - any tracked modification other than the *modified* rows of the first table and
       `tools/audit/claude_md_finer_archive.json`;
     - that archive file at a blob other than `1df4f20771b6782cbb965c293db4d445bc7ec892`;
     - any blob above that differs;
     - any untracked file under `records/cowork/`, `records/cc/reports/`, `ratification_surfaces/`, `reading_pass/`,
       `open_items/`, `decisions/` or `tools/audit/` that is not in the first table, other than a file under a
       `__pycache__/` folder, the four report files git ignores (below) and the `.mscx` file of rule 7;
     - any untracked file under `records/cc/instructions/` other than this file and the `-1.md` file of rule 7;
     - any file under `tools/audit/specaudit/` whose name begins `calls_` or `unit`, or the file
       `tools/audit/specaudit/units.tsv`.
   - **Listed, not landed, not a STOP:** `records/cc/reports/cc_e2d_architecture_review_report.md`,
     `cc_e2d_investigation_report.md`, `cc_e2d_v3c_investigation_report.md` and `cc_foundation_stage0_report.md`, if
     `changed_paths.py` lists them at all; and every other untracked path (under `scratch_artifacts/`,
     `Claude outputs/`, `Codex research inventory/`, `docs/research_papers/`, `external resarch summary/`, and the
     rest). Report their number; it has no expected value.
8. **Python.** `python -c "import sys; print(sys.version)"; echo "exit:$?"`. Report the version. The writer ran
   Python 3.13; the sizing run ran 3.14.3 and every output equaled its expected blob. On any version, go on and say
   which in the report.

## 3. The acts, in order

**Act 0 — the guard run at the start (nothing committed).**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_s_out.txt" 2>&1; echo "exit:$?"` (timeout 600000
   ms): exit 0. Copy the result to `<scratchpad>/guard_s.json`: first `git hash-object -w tools/audit/guard_state.json`,
   then `git cat-file -p <that hash> > "<scratchpad>/guard_s.json"`. Record that hash as **the start-run blob**. Then
   restore `guard_state.json` by rule 6. Read its `summary` with the Grep tool and report it. If
   `tools/audit/changed_paths_establishment.json` is now listed as modified, report it and never stage it.
2. `git cat-file -p 7f520974fb0a98e9a114ea143fd82ad224be352c > "<scratchpad>/guard_committed.json"; echo "exit:$?"`.
3. **R-9's condition** (the tools a landing reads pass at the start). With the Grep tool on
   `<scratchpad>/guard_s.json`, find the runs of `tools/audit/gen_status_batch_bound.py` and
   `tools/audit/gen_evidence_pin_membership.py`. Each must have `"exit_code": 0`. Otherwise STOP before act 1, and
   report each such run's whole output.

**Act 1 — land the Cowork side's files, then check the evidence pin.**

1. Stage exactly the 16 paths of the first table in §2 check 7, each file by its own full path (never a folder), in
   one `git add` naming them all. Then
   `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`, read: exactly
   those 16. Commit with the subject
   `record: the Cowork side's files of the caller scan and unit tagging run: progress file, standing file, rulings log of 2026-12-16, the audit's cut-and-order surface and its readers' findings, the generator patch, the unit tool and its brief, expected outputs and scripts, and this dispatch`.
   Push and verify. Put `git show --stat --summary HEAD` into a scratchpad file: 16 files, of them 13 with a
   `create mode` line, nothing else.
   **Commit Z1.**
2. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
   **expected exit 0**, the output's first line `the evidence pin's class membership re-derives` [checked: the
   writer's worktree at the start commit with this step's rulings log, surface, patched generator and new tool in
   place].
   Exit 2: STOP. Exit 0: skip step 3 and commit nothing.
3. **Only on exit 1** (not expected; report it): run the writing form once,
   `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_write.txt" 2>&1; echo "exit:$?"`. Then run
   `--check` again into `<scratchpad>/pin_check2.txt`: it must exit 0, with the same first line; otherwise STOP.
   Read `git diff -- tools/audit/evidence_pin_membership.json` (into a scratchpad file) and report every added and
   removed line. Stage that file alone; `changed_paths.py --staged` must list that path alone. Commit with the subject
   `record: evidence_pin_membership.json regenerated after the records of the caller scan and unit tagging run entered the tree in <Z1's short hash>`.
   Push and verify. **Commit Z1b.**
4. **Act 0's comparison, for the report only, not a STOP:**
   `python -I records/cowork/audit_sizing/scripts/cmp_guard.py "<scratchpad>/guard_committed.json" "<scratchpad>/guard_s.json" > "<scratchpad>/cmp_s.txt" 2>&1; echo "exit:$?"`,
   read: every difference from the committed state, tool by tool, with each run's exit in both. Expected [reading]: no
   difference, as in the sizing run, whose end run equaled the committed state; the stderr of
   `gen_retirement_caller_check.py --check` has differed between guard runs only in the letter case of the drive letter.

**Act 2 — the caller scan** (`records/cowork/audit_calls/gen_inventory_calls_patch_2026_12_16.md`). Each command and
each edit in its own call. `L` below takes the six values `l1l2`, `l3`, `l4`, `l5`, `oi199` and `sa`, one call each;
for the first five the command's mode is `--layer L`, and for `sa` it is
`--layer specaudit --tags tools/audit/specaudit/tag_table_input.tsv --second tools/audit/specaudit/second_tagger_input.tsv`
(written below as `<mode of L>`).

1. **The modes before the patch.**
   `python tools/audit/gen_inventory.py <mode of L> --out-dir "<scratchpad>/old_L" > "<scratchpad>/old_L.txt" 2> "<scratchpad>/old_L.err"; echo "exit:$?"`.
   Record each exit code; there is no expected value.
2. **The two replacements.** Read the patch file whole. Each replacement there is given as *Current text* and *New
   text*, each between two lines `~~~`. Apply each with the Edit tool to `tools/audit/gen_inventory.py`, in the order
   given, `old_string` the current text and `new_string` the new text, exactly as the file gives them, without the
   `~~~` lines. Each `old_string` occurs once; otherwise STOP. Add no carriage return. Then
   `git hash-object tools/audit/gen_inventory.py; echo "exit:$?"`: `21a029c16fb1e36cb5832f3b5c6950d399a3a313`. Any
   other blob: undo with `git cat-file -p HEAD:tools/audit/gen_inventory.py > tools/audit/gen_inventory.py`, then
   `git add tools/audit/gen_inventory.py`, and STOP.
3. **The modes after the patch.** For each L:
   `python tools/audit/gen_inventory.py <mode of L> --out-dir "<scratchpad>/new_L" > "<scratchpad>/new_L.txt" 2> "<scratchpad>/new_L.err"; echo "exit:$?"`:
   the same exit code as step 1. Then
   `python -I records/cowork/audit_sizing/scripts/cmp_modes.py "<scratchpad>/old_L" "<scratchpad>/new_L"; echo "exit:$?"`:
   exit 0, `differences 0`; and
   `python -I records/cowork/audit_sizing/scripts/cmp_text.py "<scratchpad>/new_L.txt" "<scratchpad>/old_L.txt"; echo "exit:$?"`:
   `equal`. Anything else: undo as step 2 says, and STOP. On the writer's clone, every mode's folder and output were
   equal before and after the patch [checked].
4. **The caller scan.**
   `python tools/audit/gen_inventory.py --layer specaudit --calls > "<scratchpad>/calls_out.txt" 2> "<scratchpad>/calls_err.txt"; echo "exit:$?"`
   (it reads every C++ file under `src/`; allow it several minutes):
   - exit 0;
   - `python -I records/cowork/audit_sizing/scripts/cmp_text.py "<scratchpad>/calls_out.txt" records/cowork/audit_calls/expected_calls_stdout_2026_12_16.txt; echo "exit:$?"`:
     `equal`. Its first lines, for the report, are:
     ```
     gen_inventory specaudit --calls: src files read 2615
       reaching the module: 32 (direct 26, through a header 6); population C 26, of them direct 26
     ```
   - `git hash-object` on each of these files under `tools/audit/specaudit/`, each in its own call:

     | File | Blob |
     |---|---|
     | `calls_callers.csv` | `2b36779b75642c23ea1ae93ac96ca934f99aafc8` |
     | `calls_files.csv` | `652d0942e0fdaf47fc425e0f30b660187c723dfd` |
     | `calls_hits.csv` | `b94fc33c2ab5ef10fb5a119feacdcdddbc264d71` |
     | `calls_module_edges.csv` | `91909f336d0fda70996b279deffb277c535956b4` |
     | `calls_names.csv` | `3a6f53e3f38a67ef5188bf61b654015787451055` |

   - `python -I records/cowork/audit_sizing/scripts/cmp_manifest.py tools/audit/specaudit/calls_manifest.json 74b0e9fe3a6e97275cd05480954046490ca101dc; echo "exit:$?"`:
     exit 0, `head_commit is the current commit content 74b0e9fe3a6e97275cd05480954046490ca101dc`;
   - `calls_err.txt`: empty on the writer's clone; report its lines, if any.
   - `changed_paths.py`: under `tools/audit/specaudit/`, exactly the six `calls_` files untracked and nothing
     modified (the option writes no other artifact).

   Any other result: STOP (commit nothing; leave the files for the report).
5. Stage `tools/audit/gen_inventory.py` and the six `calls_` files under `tools/audit/specaudit/`, each by its full
   path. `changed_paths.py --staged` must list exactly those seven. Commit with the subject
   `tools: gen_inventory.py --layer specaudit --calls, the caller scan over the whole of src/ (include closure, the module's specific names, DT-26's reconciliation, candidate call edges inside the module), with its first artifacts`.
   Push and verify. `git show --stat --summary HEAD`: those seven files, six of them with a `create mode` line.
   **Commit Z2.**

**Act 3 — the unit list, and the draws.**

1. `python tools/audit/specaudit_units.py --list tools/audit/specaudit/units.tsv > "<scratchpad>/units_out.txt" 2>&1; echo "exit:$?"`:
   exit 0; then
   `python -I records/cowork/audit_sizing/scripts/cmp_text.py "<scratchpad>/units_out.txt" records/cowork/audit_calls/expected_units_stdout_2026_12_16.txt; echo "exit:$?"`:
   `equal`; and `git hash-object tools/audit/specaudit/units.tsv; echo "exit:$?"`:
   `3288b91aa63a9282c5b9d7fad1e4735c4f109fd4`. Otherwise STOP. Its first line, for the report:
   `specaudit_units: mixed files 25, units 233 (file-scope 25, function 162, type 46)`.
2. `python -I records/cowork/audit_calls/scripts/draw.py tools/audit/specaudit/calls_files.csv tools/audit/specaudit/units.tsv > "<scratchpad>/draw.txt" 2>&1; echo "exit:$?"`,
   then `python -I records/cowork/audit_sizing/scripts/cmp_text.py "<scratchpad>/draw.txt" records/cowork/audit_calls/expected_draw_2026_12_16.txt; echo "exit:$?"`:
   `equal`. Otherwise STOP. Its three `handcheck` lines are act 4's files; its 30 `sample` lines are act 6's units.

**Act 4 — the caller scan checked by hand.** Start one fresh subagent with this text, verbatim:

> This is a check by hand: use only the Read tool to read, and the Write tool once to write `<scratchpad>/hand.tsv`;
> run no command and no script. Read
> `tools/audit/specaudit/calls_names.csv` whole. The names on its lines whose `class` column is `specific` are the
> names you look for. Then read each of the three files below whole, and nothing else: open no other CSV and no other
> file. For each file, list every line number and name such that, on that line, outside comments, outside string and
> character literals, and outside preprocessor directive lines (lines whose first non-blank character is `#`): (a) an
> identifier stands that is exactly one of those names (the whole identifier, in the letter case given), or (b) the
> word `composing` stands followed by `::` (list it with the name `composing`). A name that stands twice on one line
> is listed once for that line. With each, give the function that holds the line: the innermost function definition
> with a body whose lines (from the line of its name to the line of its closing brace) hold it, named by the
> identifier just before the `(` of its parameter list (for `Type::name(...)`, `name`; a lambda is not a function
> here); or `<file-scope>` when no function holds the line. Write a tab-separated file to `<scratchpad>/hand.tsv`, in
> UTF-8, its first line exactly `file	line	name	function` (three tabs), then one line per item: the path as given
> below, the line number, the name, and the function. Edit no file of the repository. Reply with one line: the number
> of lines you listed for each file.
>
> src/notation/internal/notationanalysisinternal.h
> src/notation/internal/notationcomposingbridgehelpers.cpp
> src/notation/internal/notationtuningbridge.h

Then
`python -I records/cowork/audit_calls/scripts/cmp_calls_handcheck.py "<scratchpad>/hand.tsv" tools/audit/specaudit/calls_hits.csv "<scratchpad>/draw.txt" > "<scratchpad>/handcheck.txt" 2>&1; echo "exit:$?"`,
read: **expected exit 0**, three lines ending `equal` (4, 48 and 4 triples) and a last line `files 3 differences 0`
[checked for lines and names: the writer's second route, a script, not a hand list; the function column is the
tool's]. Any difference: STOP before act 5, and put the whole output in the report; the scan is then not established
on today's code, and the Cowork side decides.

**Act 5 — the unit tagging.** Six fresh subagents, one per batch below, each started with this text, verbatim, with `N`
the batch's number and the batch's paths after it, one per line, each with `src/composing/` before it:

> You are a unit tagger for the code audit. Read
> `records/cowork/audit_calls/unit_tagger_brief_2026_12_16.md` whole with the Read tool, and follow it exactly. Write
> your table to `<scratchpad>/units_N.tsv`. Read nothing the brief does not name, and edit no file of the repository.
> Reply with one line: the number of units you tagged.
>
> Your files:

The batches (paths below `src/composing/`; the number of units in brackets):

1. `analysis/joint/jointprimitives.cpp`, `analysis/joint/jointprimitives.h` (48).
2. `analysis/chord/chordanalyzer.h`, `analyzed_section.h`, `analysis/joint/jointnotationrecord.h`,
   `analysis/joint/jointrender.cpp`, `analysis/joint/jointrender.h` (48).
3. `analysis/joint/jointdecoder.cpp`, `analysis/joint/jointdecoder.h`, `analysis/joint/jointfactadapter.cpp`,
   `analysis/joint/jointfactadapter.h` (47).
4. `analysis/region/regionanalyzer.cpp`, `analysis/harmony/harmonicsegmenter.cpp` (21).
5. `analysis/key/keyresolver.cpp`, `analysis/key/keyresolver.h`, `analysis/engravingbridge/regiontoneprimitives.cpp`,
   `analysis/engravingbridge/regiontonecollector.h` (24).
6. `analysis/engravingbridge/phraseboundaryview.cpp`, `analysis/engravingbridge/phraseboundaryview.h`,
   `analysis/section/sectionrecordadapter.cpp`, `analysis/section/sectionrecordadapter.h`,
   `analysis/section/sectionanalyzer.cpp`, `analysis/section/sectionanalyzer.h`,
   `analysis/scoreharvest/metricweights.cpp`, `analysis/scoreharvest/metricweights.h` (45).

These are the 25 files of `tools/audit/specaudit/tag_table.csv` with the tag `mixed`, and their 233 units
[checked: the writer's clone]. The six tables stay in your scratchpad until act 6's subagent has replied: nothing of
the tagging enters the tree before then (P5: the second tagger is barred from the first tagging, by its brief). When
all six have
replied, check with the Read tool that each `<scratchpad>/units_<n>.tsv` exists; a missing table is a STOP.

**Act 6 — the second tagger.** One fresh subagent, started with act 5's text, verbatim, with `N` written as `second`,
and with its last line `Your units:` in place of `Your files:`, followed by the 30 units of act 3's `sample` lines, one
per line, as they stand there (without the word `sample`). Start it only after act 5's six have replied. When it has
replied, check with the Read tool that `<scratchpad>/units_second.tsv` exists; otherwise STOP.

**Act 7 — the counts, the agreement, and the commit.** Nothing of the tagging enters the tree until step 2, so that a
correction tagger of step 1 works with the first tagging out of the tree (P5); its brief bars it from the tables in
your scratchpad.

0. **The two tables merged in your scratchpad**, each command in its own call:
   - `python -I records/cowork/audit_calls/scripts/merge_units.py "<scratchpad>/unit_tag_table_input.tsv" "<scratchpad>/units_1.tsv" "<scratchpad>/units_2.tsv" "<scratchpad>/units_3.tsv" "<scratchpad>/units_4.tsv" "<scratchpad>/units_5.tsv" "<scratchpad>/units_6.tsv" > "<scratchpad>/merge1.txt" 2>&1; echo "exit:$?"`:
     exit 0, `tables 6 lines 233 problems 0`;
   - `python -I records/cowork/audit_calls/scripts/merge_units.py "<scratchpad>/unit_second_input.tsv" "<scratchpad>/units_second.tsv" > "<scratchpad>/merge2.txt" 2>&1; echo "exit:$?"`:
     exit 0, `tables 1 lines 30 problems 0`;
   - `python -I records/cowork/audit_calls/scripts/cmp_sample.py "<scratchpad>/unit_second_input.tsv" "<scratchpad>/draw.txt" > "<scratchpad>/sample_check.txt" 2>&1; echo "exit:$?"`:
     exit 0, `table 30 sample 30 missing 0 extra 0`.

   A missing header: STOP. Any other problem, or a merge line count other than 233 (first table) or 30 (second),
   goes to step 1's correction, for the table it concerns, whatever step 1's
   check run then exits with:
   - `twice: X` (the merge kept the last line of unit X): every line of X is removed from the batch tables that hold
     it, and X is re-tagged;
   - the sample check's units listed after `missing:` are re-tagged for the second table, and those listed after
     `extra:` have their lines removed from `units_second.tsv` and are not re-tagged.
1. **The check run, into your scratchpad:**
   `python tools/audit/specaudit_units.py --count "<scratchpad>/unit_tag_table_input.tsv" --second "<scratchpad>/unit_second_input.tsv" --out-dir "<scratchpad>/check" > "<scratchpad>/units_check.txt" 2> "<scratchpad>/units_check_err.txt"; echo "exit:$?"`.
   - **Exit 2** (a table is invalid), or a problem of step 0. Each fault is a line of `units_check_err.txt` beginning
     `UNIT TABLE INVALID:` or
     `SECOND UNIT TABLE INVALID:`. The tool reports the first table's faults, and the second's only once the first is
     valid, so this correction may be made once for each table. For each fault, find its unit: a fault naming
     `line N` names line N of the merged table it concerns (read that line with the Read tool; its first field is the
     unit); a fault beginning `untagged:` names the unit itself.
     - A line whose unit is `not a unit of the list`: remove that line from the batch table that holds it, with the
       Edit tool; it is not re-tagged (a unit it was meant for is named `untagged` and is re-tagged).
     - Every other unit named: remove its line, if any, from the batch table that holds it
       (`<scratchpad>/units_<n>.tsv` or `units_second.tsv`), with the Edit tool; it is re-tagged.
     - Step 0's problems as step 0 says.
     - For the second table, also: every `sample` unit of act 3's draw that `units_second.tsv` no longer holds is
       re-tagged, and every unit it holds that is not a `sample` unit is removed and not re-tagged.
     - The units to re-tag go to one fresh subagent per table, started with act 6's text, `N` written as `fix` for the
       first table or `fixsecond` for the second, its units after `Your units:`.
     - Then step 0's merge for that table again, with `"<scratchpad>/units_fix.tsv"` or
       `"<scratchpad>/units_fixsecond.tsv"` named last (the expected line counts unchanged), step 0's sample check
       again for the second table, and this step again.

     Report every fault and its correction. A third round of correction, or a second for the same table: STOP.
   - **Exit 3** (a sum does not reconcile): STOP; the tool is at fault.
   - **Exit 0:** `units_check.txt` holds `reconciliation: ok` and a line beginning `second tagger: units 30`.
2. **The tables into the tree, and the same run there.** Each command in its own call:
   - `python -I records/cowork/audit_calls/scripts/merge_units.py tools/audit/specaudit/unit_tag_table_input.tsv "<scratchpad>/unit_tag_table_input.tsv"; echo "exit:$?"`:
     `tables 1 lines 233 problems 0`;
   - `python -I records/cowork/audit_calls/scripts/merge_units.py tools/audit/specaudit/unit_second_input.tsv "<scratchpad>/unit_second_input.tsv"; echo "exit:$?"`:
     `tables 1 lines 30 problems 0`;
   - `python tools/audit/specaudit_units.py --count tools/audit/specaudit/unit_tag_table_input.tsv --second tools/audit/specaudit/unit_second_input.tsv > "<scratchpad>/units_count.txt" 2> "<scratchpad>/units_count_err.txt"; echo "exit:$?"`:
     exit 0;
   - `python -I records/cowork/audit_sizing/scripts/cmp_text.py "<scratchpad>/units_count.txt" "<scratchpad>/units_check.txt"; echo "exit:$?"`:
     `equal`. Otherwise STOP.
3. **The agreement against the expectation.** From the line of `units_count.txt` beginning `second tagger:`: the
   agreements of 30, with their interval. **Expected: at least 24.** If lower, that is a STOP for the report's first
   line, but this act still commits (step 5), so that the work is kept for the Cowork side, with the subject's ending
   given there.
4. `changed_paths.py`: under `tools/audit/specaudit/`, nothing modified, and these seven untracked: `units.tsv`,
   `unit_tag_table_input.tsv`, `unit_second_input.tsv`, `unit_tag_table.csv`, `unit_counts.csv`,
   `unit_file_check.csv`, `unit_second_agreement.csv`. `git hash-object` on `units.tsv`: the blob of act 3 step 1,
   unchanged. Otherwise STOP.
5. Stage those seven files by their full paths; `changed_paths.py --staged` lists exactly those seven. Commit with the
   subject
   `record: the audit's unit tags: the 25 mixed files cut into 233 units and tagged by layer at the code, a second tagger's sample of 30, rows per tag, and each file's units against its file-level tag`,
   adding ` (agreement below the declared expectation: not established)` at its end if step 3 found it so. Push and
   verify. **Commit Z3.**

**Act 8 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000
   ms): exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does, and record **the end-run blob**. Then
   restore `guard_state.json` by rule 6.
2. `python -I records/cowork/audit_sizing/scripts/cmp_guard.py "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read. **Expected: exit 0**, a last line ending `differences 0`. Commit nothing, whatever it shows. If it differs,
   put in the report the whole output and, tool by tool, the full stdout and stderr of every run that differs, from the
   two scratchpad copies, and whether each passed or failed in each. **A check that passes in act 0 and fails in act 8
   is a STOP for the report's first line** (the run is over; nothing is undone): name it and give its whole output.

**Act 9 — the report**, `records/cc/reports/cc_report_audit_calls_and_units_run_2026_12_16.md`, in plain English. It
holds:
- the first checks, each value read with its command, and the Python version;
- act 0's summary and its comparison with the committed state;
- each commit with its `--stat`;
- the evidence-pin check's exit and first line;
- act 2: the six modes' exit codes before and after, each comparison's line, `calls_out.txt` whole, each blob, the
  manifest check's line, and `calls_err.txt`'s lines;
- act 3: `units_out.txt` whole, the blob, and the draw's comparison;
- act 4: the subagent's one-line reply, and `handcheck.txt` whole, and the banner's sentence on what the hand check
  does not cover;
- acts 5 and 6: each subagent's one-line reply;
- act 7: each merge's and the sample check's line, each exit, every fault and correction if any, and
  `units_count.txt` whole (it holds the units and rows per tag, how many files' units equal their file-level tag, the
  reconciliation and the agreement with its interval); the files whose units do not equal their file-level tag, read
  from `tools/audit/specaudit/unit_file_check.csv`, each with its two charter lists (not the reasons); and the units
  on which the two taggers disagree, read from `tools/audit/specaudit/unit_second_agreement.csv`, each with both tags
  (not the reasons);
- act 8's comparison output and blobs;
- the number of untracked paths left;
- **for the next Cowork sitting:** that this run changes none of the three session-start comparison files, read with
  `git diff --stat <the start commit> HEAD -- STATUS.md DECISIONS.md tools/audit/nongating_apparatus_rows.json`, which
  must print nothing;
- the self-check, made now that Z3 is committed (rule 10): the diff of Z2 and of the new tool as landed in Z1, each
  into a scratchpad file (`git diff <parent> <commit> -- <file>`), read but not copied into the report, each re-read
  against `docs/rules/self_check.md`, `docs/rules/conventions.md` and `DEFECT_TYPES.md` read whole, with the five items
  of §1's order (ii).

A finding is recorded for the Cowork side, not fixed. Do not copy any tagger's reasons into the report: the tables are
in the tree. Keep commit and blob hashes out of the report's last 25 non-empty lines: the filing-convention guard reads
a document's closing lines for a hash beside words of the kind *removed* or *retired*. Stage the report alone, with the
subject `report: the audit's caller scan and unit tagging run, <the run's date>`. Push and verify.

Your closing message says in short:
- which commits landed;
- the evidence-pin check's exit, and whether Z1b landed;
- whether the six modes were unchanged and the caller scan gave every expected result;
- the hand check's last line;
- the second tagger's agreement, and whether it met the expectation;
- how many of the 25 files' units equal their file-level tag;
- whether act 8 equaled act 0;
- on a stop, at which step and why.

## 4. What this run does not do

- It changes no analysis code, test, golden, corpus or specification, decides no algorithm, and ratifies nothing.
- It gives no verdict on any row and counts no fire rate (P4). The retirement caller check runs only inside the
  guard runner's own runs, as its `--check`.
- It does not settle which code P9 leaves out (question 1's settling step is Opus's, after this run), and it does not
  cut the first portion.
- It does not tag population B or C, nor the files the sizing run tagged with one charter.
- It lands the progress file, the standing file, the rulings log, the surface and the findings file as they stand on
  disk, and edits none of them.
- It runs no tool's writing form except those rule 4 names, and regenerates no other artifact.
- It does not run the standing landing run or the standing lighter applier run.
