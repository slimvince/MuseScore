# CC instruction — the audit's sizing run: this step's records landed, a new mode of the inventory generator, its extraction checked by hand, 132 files tagged at the code against the framework's layers and the retirement map, a second tagger's sample, the counts, and guard runs at the start and the end

> Written 2026-12-16 by the Cowork session started 01:50 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, **for Claude Code on Opus (`claude-opus-5-5`), effort medium**: the run's substance is the
> taggers' judgment of what each file's code is (the standing file's §1 item 23 gives judgment to Opus); the rules are
> fixed in the taggers' brief and a second tagger measures the result, so medium effort is enough. Every subagent of
> this run runs on the session's model; set no other model. Modeled on the checked pre-audit dispatch
> `records/cc/instructions/cc_instruction_pre_audit_run_2026_12_15.md`, whose run landed.
>
> **What it is for.** The audit (the sixth phase, `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md`
> §3.6) runs by `cowork_audit_protocol.md` P1 to P10. Its next surface, on how the audit is cut and ordered, needs the
> size of the inventory first (`ratification_surfaces/cowork_audit_standing_reads_surface_2026_12_16.md` §1 item 11 and
> the rulings log, 2026-12-16, 01:39, question 2). The existing generator tags files by the layers of July, and those
> tags are authored, not established at the code. This run measures the inventory under tags taken from the
> specifications in force: `FRAMEWORK.md` §5 for the layer, and for the status the retirement map of
> `docs/implementation_roadmap.md` (register entry D-418), against which P9 splits retiring code from surviving code
> before P1's enumeration.
>
> **This run is not a blind pass**, so the withholding script of the ruling of 2026-12-16, 01:39 (question 1) does not
> bind it. Its tag table is the blind first pass's input, so the taggers are given only the brief
> `records/cowork/audit_sizing/tagger_brief_2026_12_16.md` and their files, never the July tag tables,
> `ARCHITECTURE.md`, `DEFECT_TYPES.md`, the open-items files or any record; and each reason names only a charter and the
> code's evidence. The writer and two fresh readers checked the brief and this file against those bars: no barred file
> is opened, and the roadmap lines the taggers read are the map's own. Your own prompts to the subagents are the verbatim texts of acts 3 to 5, with only the paths filled in: add nothing.
>
> **Expectations, written before the run** (§3.6: every audit measurement writes down its expectations first, and a
> surprise is a STOP):
> - the populations and every row count of the new mode are exactly act 2's [checked: the writer's clone, below];
> - the three-file hand check of act 3 finds the extraction's function and branch lines exactly [checked: the writer's
>   own hand check on the clone];
> - the second tagger agrees with the first on the tag of at least 17 of its 20 files, and on the status of at least
>   17 [reading: Cowork's expectation, not measured before];
> - the guard run at the end equals the one at the start [reading: no guard runs `gen_inventory.py` or reads
>   `tools/audit/specaudit/`, by a search of the guard tools' source on the clone; other guards walk the tree, and
>   whether they move was not established].
>
> **Checked before handover by the writer** [checked], on a clone of the central repository at the start commit
> `ba72321172…` (Linux, Python 3.13; the new mode also run on 3.10, 3.11 and 3.12, with byte-equal results): the five
> replacements of `records/cowork/audit_sizing/gen_inventory_specaudit_patch_2026_12_16.md` give blob
> `2bbbf6af4fdf552ac21a7435b672f952299cad39`; the five July modes give the same folders and standard output before and
> after them; the new mode gives every blob and line of act 2; the scripts give act 3's draw and act 3's comparison on the
> writer's hand check; `--tags` and `--second`, run on a made-up table, validate, count, reconcile and compare, and
> refuse an invalid table with exit 2; `gen_evidence_pin_membership.py --check` gives exit 0 with the rulings log and the
> surface as landed. Not reproduced (only the run gives them): the guard runs, the July modes' exit codes on this
> computer, the tagging and the second tagger.
>
> **Checked 2026-12-16 by a fresh reader that wrote none of this file** (a subagent of the writing session, given only
> this file, the brief, the patch file, the scripts and expected files, and their sources, with the clone to run them
> on). It reproduced the patch's blob, the July modes' equality, the new mode's output and blobs, the draw, the
> scripts, the three session-start sums and the evidence-pin check. **Its upheld findings, each corrected:** the patch
> file's banner named an earlier blob (corrected to this file's); the procedure for a faulty tag table could not be
> followed as written (rewritten in act 6 step 1); batches 5 to 7 gave paths below a folder (now written whole); the
> first tagging entered the tree before the second tagger ran (now both enter the tree in act 6 step 2, after a check run in your scratchpad); the taggers' roadmap
> lines carried register and open-items numbers beyond the map (now the map's lines 180 to 187 alone); the brief cited
> §1.1 as putting write-back outside the analysis, which it does not (write-back now has its own tag, `write-back`,
> added to the generator's tag set, so the next surface rules on its scope); rules of the brief's own are now labeled
> so; the map's conditional, shrinking and gate-naming items are given reading rules; the brief says the `CLAUDE.md`
> self-check is not the tagger's; R-9's start condition is restored as act 0 step 3. The surface's count of 256 it
> also found was already corrected. **Changes after the check, not seen by it:** those corrections, which a second
> fresh reader checked (below), and that reader's corrections; and the blob column of §2 check 7, filled from `git hash-object` on the user's
> computer after the files were landed there.
> **Second fresh reader, on the corrections only** (2026-12-16, given the same files): it reproduced the new blob, the
> manifest check, the `write-back` tag in the tool and the brief, the ten batches, the order of acts 4 to 6 and R-9's
> step. **Its upheld findings, each corrected:** a fault the second table can raise (`not tagged in the first table`)
> was not covered, and a sample path could go missing (act 6 step 1 now covers both); a correction tagger of the second
> table could work with the first tagging in the tree (act 6 now keeps both tables in your scratchpad through a check
> run, and puts them in the tree only in step 2); the brief's rules on presets and on priors overlapped (it now gives
> bundled priors to their layer and the choosing to `outside`); `outside` cited §3.3 for configuration in general, and
> the line between `write-back` and L3 for the chord symbol was not drawn (both now written); the R9 rule said more
> than its source. **These corrections were not checked by a third reader.**
>
> The Cowork side writes this file and never runs it, and does not touch it or any file it names while the run is
> going. **Algorithm: none.** A new mode of a measurement tool of the audit, its artifacts, and records; no analysis
> code, specification, test, golden or measured value of the analysis changes. **If any expected result does not
> appear, stop at that step and report it, unless the step itself says what to do instead.** On a stop, never undo a
> commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start and keeps its result. Restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's 16 files in one commit, this file among them. Then checks the evidence pin.
3. **Act 2.** Runs the generator's five July modes, applies five replacements that add the mode `--layer specaudit`,
   runs the July modes again to show they are unchanged, runs the new mode, and commits the tool with its artifacts.
4. **Act 3.** Draws the samples, and has a fresh subagent find by hand the functions and branches of three files, to
   check the extraction on today's code (#19).
5. **Act 4.** Ten fresh subagents tag the 132 files of `src/composing/` outside its `tests/` folder, by the brief,
   each into your scratchpad.
6. **Act 5.** Then one more fresh subagent tags a random sample of 20 of those files, by the same brief.
7. **Act 6.** The two tables enter the tree; the generator validates the tags, counts files and rows per tag and status, reconciles the sums, and
   measures the second tagger's agreement. Committed.
8. **Act 7.** Runs the guard runner again and compares it with act 0. Restores `guard_state.json`; commits nothing.
9. **Act 8.** Writes the report, with the self-check, and lands it.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities. That means no
   `git grep` either, and no `cat` of a scratchpad file: the repository's shell hook refuses it. Use
   `python tools/audit/changed_paths.py` instead of `git status`, in every form.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Never run a tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Run a tool in writing form only where an act names that form: the guard runner;
   `tools/audit/gen_inventory.py` (acts 2 and 6); `tools/audit/gen_evidence_pin_membership.py`, only where act 1 step 3
   says so. Edit no file except as an act says. Edit none of the files act 1 lands.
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
8. **The scripts** are landed by act 1 under `records/cowork/audit_sizing/scripts/` and run from there with
   `python -I`. Each is checked once, in §2 check 7, by its blob. `cmp_guard.py` and `cmp_text.py` are byte for byte the
   pre-audit dispatch's.
9. **Subagents.** Each subagent of acts 3 to 5 is a fresh one (the Agent tool, general-purpose), started with the
   verbatim text the act gives, `<scratchpad>` written as your scratchpad's absolute path. Act 4's ten may run in
   parallel. A subagent's reply is not evidence: what it wrote is read and checked by the act's script.
10. **The self-check of `CLAUDE.md`** for act 2's code is made in act 8, after the tag table is committed in act 6, so
    that nothing this session reads from the defect catalog can reach a tagger's prompt (the ruling of 2026-12-16,
    01:39, question 1, applies that order to the blind passes; this run keeps it).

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
   `.git/refs/remotes/origin/master` both read `ba7232117292794f3250535be9a743b4ae997866`, which is **the start
   commit**. Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_audit_sizing_run_2026_12_16.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The two standing checks**, each in its own call:
   - `python tools/audit/size_cap_check.py; echo "exit:$?"`;
   - `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`.

   Each must exit 0; otherwise STOP and report its whole output.
6. **The session-start values.** For each of `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call:
   - `git rev-parse ba72321172:<path>` and `git hash-object <path>` must print the same blob;
   - `git cat-file -s <that blob>` gives its size;
   - the Grep tool, in count mode, with the pattern `\r$`, gives the lines ending in a carriage return.

   The size plus that count must equal 12041, 122453 and 178752 respectively. If all hold, none is read. Otherwise read
   the one that differs in full and report it; that is not a STOP.
7. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list. In the table, `as/` stands for
   `records/cowork/audit_sizing/` and `sc/` for `records/cowork/audit_sizing/scripts/`. Write the full path in every
   command.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `b3baeb5b6d01f24275021ec226ccc8d447e04d5b` | modified |
   | `records/cowork/progress.md` | `f07bb8834026f2baf51dc722cdfb85f01f28c55d` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `4529c622232d5eb16748b9905408590cc21dd92b` | modified |
   | `ratification_surfaces/cowork_audit_standing_reads_surface_2026_12_16.md` | `50e13b41285312156452596560c1029056dde1cb` | untracked |
   | `as/gen_inventory_specaudit_patch_2026_12_16.md` | `7fc0e343a24835d10a7ea2976291fa15a5393b28` | untracked |
   | `as/tagger_brief_2026_12_16.md` | `3d8a5823dc86f8ad3f682b6d2cdf304ff8eeda7b` | untracked |
   | `as/expected_specaudit_self_check_stdout_2026_12_16.txt` | `42b7f37d3314e9b8e68efae7f3edf1a2aac1482f` | untracked |
   | `as/expected_draw_2026_12_16.txt` | `c9db716732f61b988b505f96951984708ecb6c78` | untracked |
   | `sc/cmp_guard.py` | `ee0d0089cc41b0085657d42c91c9d65b3c664eff` | untracked |
   | `sc/cmp_text.py` | `1d5322a4a36d198ec1ea6f7964446e36ba6cca63` | untracked |
   | `sc/cmp_manifest.py` | `61dde41df3516bf5dff07846ffa16dd50d7f749c` | untracked |
   | `sc/cmp_modes.py` | `ed39ba7e57f34a9a7b9887a3cfe00d69829a1804` | untracked |
   | `sc/cmp_handcheck.py` | `f05c655349a0a4067c68e44353d96f6ee7e59085` | untracked |
   | `sc/draw.py` | `7af180166b7a5cd3e3daeb2c2c3bc7e568016e38` | untracked |
   | `sc/merge_tags.py` | `30b3f5b12a2fc4b00bd31614e5ccd39d51ad46a0` | untracked |
   | `records/cc/instructions/cc_instruction_audit_sizing_run_2026_12_16.md` (this file) | the pin of check 4 | untracked |

   Also, each in its own call: `git rev-parse ba72321172:<path>` and `git hash-object <path>` both print the blob
   shown, and `changed_paths.py` does not list the path:

   | Path | Blob at the start commit and on disk |
   |---|---|
   | `tools/audit/gen_inventory.py` (act 2) | `953f83be1a800e9f39ba158726115360011b4cc8` |
   | `FRAMEWORK.md` (read by the taggers) | `9d594e954d911989d6fcbc7f29b48d019da3d754` |
   | `docs/implementation_roadmap.md` (read by the taggers) | `f54f8fd261c82440fb0b6792e8220ab469313e0f` |
   | `tools/audit/guard_state.json` | `7f520974fb0a98e9a114ea143fd82ad224be352c` |
   | `tools/audit/evidence_pin_membership.json` | `1c0f9fd7608db138b15a68ab3c7f92d53229697b` |

   - **STOP class:**
     - any tracked modification other than the three *modified* rows above and
       `tools/audit/claude_md_finer_archive.json`;
     - that archive file at a blob other than `1df4f20771b6782cbb965c293db4d445bc7ec892`;
     - any blob above that differs;
     - any untracked file under `records/cowork/`, `records/cc/reports/`, `ratification_surfaces/`, `reading_pass/`,
       `open_items/`, `decisions/` or `tools/audit/` that is not in the table, other than a file under a
       `__pycache__/` folder, the four report files git ignores (below) and the `.mscx` file of rule 7;
     - any untracked file under `records/cc/instructions/` other than this file and the `-1.md` file of rule 7;
     - the folder `tools/audit/specaudit/` present.
   - **Listed, not landed, not a STOP:** `records/cc/reports/cc_e2d_architecture_review_report.md`,
     `cc_e2d_investigation_report.md`, `cc_e2d_v3c_investigation_report.md` and `cc_foundation_stage0_report.md`, if
     `changed_paths.py` lists them at all; and every other untracked path (under `scratch_artifacts/`,
     `Claude outputs/`, `Codex research inventory/`, `docs/research_papers/`, `external resarch summary/`, and the
     rest). Report their number; it has no expected value.
8. **Python.** `python -c "import sys; print(sys.version)"; echo "exit:$?"`. Report the version. The new mode gave
   byte-equal results on 3.10 to 3.13; on another version, go on and say so in the report.

## 3. The acts, in order

**Act 0 — the guard run at the start (nothing committed).**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_s_out.txt" 2>&1; echo "exit:$?"` (timeout 600000
   ms): exit 0. Copy the result to `<scratchpad>/guard_s.json`: first `git hash-object -w tools/audit/guard_state.json`,
   then `git cat-file -p <that hash> > "<scratchpad>/guard_s.json"`. Record that hash as **the start-run blob**. Then
   restore `guard_state.json` by rule 6. Read its `summary` with the Grep tool and report it. If
   `tools/audit/changed_paths_establishment.json` is now listed as modified, report it and never stage it.
2. `git cat-file -p 7f520974fb0a98e9a114ea143fd82ad224be352c > "<scratchpad>/guard_committed.json"; echo "exit:$?"`,
   then, after act 1 has landed the scripts, in act 1 step 4: the comparison with the committed state.
3. **R-9's condition** (the tools a landing reads pass at the start). With the Grep tool on
   `<scratchpad>/guard_s.json`, find the runs of `tools/audit/gen_status_batch_bound.py` and
   `tools/audit/gen_evidence_pin_membership.py`. Each must have `"exit_code": 0`. Otherwise STOP before act 1, and
   report each such run's whole output.

**Act 1 — land the Cowork side's files, then check the evidence pin.**

1. Stage exactly the 16 paths of the first table in §2 check 7, each file by its own full path (never a folder), in
   one `git add` naming them all. Then
   `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`, read: exactly
   those 16. Commit with the subject
   `record: the Cowork side's files of the audit's sizing run: progress file, standing file, rulings log of 2026-12-16, the audit's standing-reads surface, the generator patch, the taggers' brief, expected outputs and scripts, and this dispatch`.
   Push and verify. Put `git show --stat HEAD` into a scratchpad file: 3 modified, 13 added, nothing else.
   **Commit Z1.**
2. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
   **expected exit 0**, the output's first line `the evidence pin's class membership re-derives` [checked: the
   writer's clone]. Exit 2: STOP. Exit 0: skip step 3 and commit nothing.
3. **Only on exit 1** (not expected; report it): run the writing form once,
   `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_write.txt" 2>&1; echo "exit:$?"`. Then run
   `--check` again into `<scratchpad>/pin_check2.txt`: it must exit 0, with the same first line; otherwise STOP.
   Read `git diff -- tools/audit/evidence_pin_membership.json` (into a scratchpad file) and report every added and
   removed line. Stage that file alone; `changed_paths.py --staged` must list that path alone. Commit with the subject
   `record: evidence_pin_membership.json regenerated after the records of the audit's sizing run entered the tree in <Z1's short hash>`.
   Push and verify. **Commit Z1b.**
4. **Act 0's comparison, for the report only, not a STOP:**
   `python -I records/cowork/audit_sizing/scripts/cmp_guard.py "<scratchpad>/guard_committed.json" "<scratchpad>/guard_s.json" > "<scratchpad>/cmp_s.txt" 2>&1; echo "exit:$?"`,
   read: every difference from the committed state, tool by tool, with each run's exit in both. Expected [reading]: no
   difference, since the committed state is the pre-audit run's end run on this computer and only its report has been
   committed since; the stderr of `gen_retirement_caller_check.py --check` has differed between guard runs only in the
   letter case of the drive letter.

**Act 2 — the generator's new mode** (`records/cowork/audit_sizing/gen_inventory_specaudit_patch_2026_12_16.md`).
Each command and each edit in its own call. `L` below takes the five values `l1l2`, `l3`, `l4`, `l5` and `oi199`, one
call each.

1. **The July modes before the patch.**
   `python tools/audit/gen_inventory.py --layer L --out-dir "<scratchpad>/old_L" > "<scratchpad>/old_L.txt" 2> "<scratchpad>/old_L.err"; echo "exit:$?"`.
   Record each exit code; there is no expected value.
2. **The five replacements.** Read the patch file whole. Each replacement there is given as *Current text* and *New
   text*, each between two lines `~~~`. Apply each with the Edit tool to `tools/audit/gen_inventory.py`, in the order
   given, `old_string` the current text and `new_string` the new text, exactly as the file gives them, without the
   `~~~` lines. Each `old_string` occurs once; otherwise STOP. Add no carriage return. Then
   `git hash-object tools/audit/gen_inventory.py; echo "exit:$?"`: `2bbbf6af4fdf552ac21a7435b672f952299cad39`. Any
   other blob: undo with `git cat-file -p HEAD:tools/audit/gen_inventory.py > tools/audit/gen_inventory.py`, then
   `git add tools/audit/gen_inventory.py`, and STOP.
3. **The July modes after the patch.** For each L:
   `python tools/audit/gen_inventory.py --layer L --out-dir "<scratchpad>/new_L" > "<scratchpad>/new_L.txt" 2> "<scratchpad>/new_L.err"; echo "exit:$?"`:
   the same exit code as step 1. Then
   `python -I records/cowork/audit_sizing/scripts/cmp_modes.py "<scratchpad>/old_L" "<scratchpad>/new_L"; echo "exit:$?"`:
   exit 0, `differences 0`; and
   `python -I records/cowork/audit_sizing/scripts/cmp_text.py "<scratchpad>/new_L.txt" "<scratchpad>/old_L.txt"; echo "exit:$?"`:
   `equal`. Anything else: undo as step 2 says, and STOP. On the writer's clone, every mode's folder and output were
   equal before and after the patch [checked].
4. **The new mode.**
   `python tools/audit/gen_inventory.py --layer specaudit --self-check > "<scratchpad>/sa_out.txt" 2> "<scratchpad>/sa_err.txt"; echo "exit:$?"`:
   - exit 0;
   - `python -I records/cowork/audit_sizing/scripts/cmp_text.py "<scratchpad>/sa_out.txt" records/cowork/audit_sizing/expected_specaudit_self_check_stdout_2026_12_16.txt; echo "exit:$?"`:
     `equal`. Its first lines, for the report, are:
     ```
     gen_inventory specaudit: populations (files / code files / functions literals branches fields decls crosslayer io):
       A 255 / 191 / 2419 11049 3027 1108 336 591 3
       B 144 / 135 / 1076 3072 5195 142 0 264 702
       C 26 / 26 / 735 513 2183 13 225 479 0
       A outside_tests 132 / 837 3157 2526 1069 308 374 0
       A under_tests 123 / 1582 7892 501 39 28 217 3
     ```
   - `git hash-object` on each file under `tools/audit/specaudit/`, each in its own call:

     | File | Blob |
     |---|---|
     | `file_list.csv` | `e6d54ab5c1854e80dec8981d757440d3e4db9898` |
     | `specaudit_branches.csv` | `3c89405a5b966ab78cd7c4ba32e6496b231cc7d7` |
     | `specaudit_crosslayer.csv` | `70c21b8a2f85f81296fbd352bc08b9cc96032405` |
     | `specaudit_decls.csv` | `7d8fbc3f0f90c6c80331cbc09e159ac151eee6d3` |
     | `specaudit_fields.csv` | `e67b61756017d7777a4d8322947d1e7a6dbc1daf` |
     | `specaudit_functions.csv` | `dd6982366dd469759446f690e54d0c45e5032bc1` |
     | `specaudit_io.csv` | `31c465917c877b360bd21ea3d61d77373067ca00` |
     | `specaudit_literals.csv` | `48ce8ac275680fa1f2bdfa9ff24f821a6dec6295` |

   - `python -I records/cowork/audit_sizing/scripts/cmp_manifest.py tools/audit/specaudit/manifest.json 4ce37e49a28779dcce7d01665d49886b6a15f4b5; echo "exit:$?"`:
     exit 0, `head_commit is the current commit content 4ce37e49a28779dcce7d01665d49886b6a15f4b5`;
   - `sa_err.txt`: report its lines (warnings of Python's parser on some tools' sources; no expected value).

   Any other result: STOP (commit nothing; leave the files for the report).
5. Stage `tools/audit/gen_inventory.py` and the nine files under `tools/audit/specaudit/`, each by its full path.
   `changed_paths.py --staged` must list exactly those ten. Commit with the subject
   `tools: gen_inventory.py --layer specaudit, the inventory of the code audit over every file with no July tag (three populations), with its first artifacts`.
   Push and verify. `git show --stat HEAD`: those ten files, one modified and nine added. **Commit Z2.**

**Act 3 — the samples, and the extraction checked by hand.**

1. `python -I records/cowork/audit_sizing/scripts/draw.py tools/audit/specaudit/file_list.csv > "<scratchpad>/draw.txt" 2>&1; echo "exit:$?"`,
   then `python -I records/cowork/audit_sizing/scripts/cmp_text.py "<scratchpad>/draw.txt" records/cowork/audit_sizing/expected_draw_2026_12_16.txt; echo "exit:$?"`:
   `equal`. Otherwise STOP. Its 20 `sample` lines are act 5's files; its three `handcheck` lines are this act's.
2. Start one fresh subagent with this text, verbatim:

   > Read each of the three files below whole with the Read tool, and nothing else: open no CSV and no other file. For
   > each file, list (a) every named function definition that has a body (free functions, member functions,
   > constructors and destructors; not lambdas), giving the line on which the function's name stands; and (b) every
   > line that holds, outside comments and string or character literals, an `if`, an `else if`, a `switch`, a `case`
   > label or a conditional operator `?`; a line with several of these is listed once. Write a tab-separated file to
   > `<scratchpad>/hand.tsv`, in UTF-8, its first line exactly `file	kind	line` (two tabs), then one line per item:
   > the path as given below, `function` or `branch`, and the line number. Edit no file of the repository. Reply with
   > one line: the number of items you listed for each file.
   >
   > src/composing/analysis/chord/chordvoicing.cpp
   > src/composing/analysis/engravingbridge/spellingview.cpp
   > src/composing/analysis/voiceleading/textureclassifier.cpp

3. `python -I records/cowork/audit_sizing/scripts/cmp_handcheck.py "<scratchpad>/hand.tsv" tools/audit/specaudit/specaudit_functions.csv tools/audit/specaudit/specaudit_branches.csv > "<scratchpad>/handcheck.txt" 2>&1; echo "exit:$?"`,
   read: **expected exit 0**, six lines ending `equal` and a last line `files 3 differences 0` [checked: the writer's
   own hand check gave this]. Any difference: STOP before act 4, and put the whole output in the report; the extraction
   is then not established on today's code, and the Cowork side decides.

**Act 4 — the tagging.** Ten fresh subagents, one per batch below, each started with this text, verbatim, with `N` the
batch's number and the batch's paths after it, one per line, each with `src/composing/` before it:

> You are a tagger for the code audit's sizing run. Read `records/cowork/audit_sizing/tagger_brief_2026_12_16.md`
> whole with the Read tool, and follow it exactly. Write your table to `<scratchpad>/tags_N.tsv`. Read nothing the
> brief does not name, and edit no file of the repository. Reply with one line: the number of files you tagged.
>
> Your files:

The batches (paths below `src/composing/`):

1. `CMakeLists.txt`, `analysis/CMakeLists.txt`, `analyzed_section.h`, `composingconfiguration.cpp`,
   `composingconfiguration.h`, `composingmodule.cpp`, `composingmodule.h`, `icomposinganalysisconfiguration.h`,
   `icomposingchordstaffconfiguration.h`, `icomposingconfiguration.h`, `intonation/CMakeLists.txt`,
   `intonation/equal_temperament.h`, `intonation/just_intonation.h`, `intonation/kirnberger.h`,
   `intonation/pythagorean.h`, `intonation/quarter_comma_meantone.h`, `intonation/tuning_keys.h`,
   `intonation/tuning_registry.cpp`, `intonation/tuning_system.h`, `intonation/tuning_utils.h`,
   `intonation/werckmeister.h` (21 files).
2. `analysis/chord/analysisutils.h`, `analysis/chord/chordanalyzer.cpp`, `analysis/chord/chordanalyzer.h`,
   `analysis/chord/chorddiagnose.cpp`, `analysis/chord/chordpostpasses.cpp`, `analysis/chord/chordslicedecoder.cpp`
   (6 files).
3. `analysis/chord/chordslicedecoder.h`, `analysis/chord/chordsymbolformatter.cpp`, `analysis/chord/chordvoicing.cpp`,
   `analysis/chord/keycollectionprobe.cpp`, `analysis/chord/keycollectionprobe.h`, `analysis/chord/postscoringgates.cpp`
   (6 files).
4. `analysis/decode/chordpathdecoder.h`, `analysis/engravingbridge/phraseboundaryview.cpp`,
   `analysis/engravingbridge/phraseboundaryview.h`, `analysis/engravingbridge/regiontonecollector.cpp`,
   `analysis/engravingbridge/regiontonecollector.h`, `analysis/engravingbridge/regiontoneprimitives.cpp`,
   `analysis/engravingbridge/spellingview.cpp`, `analysis/engravingbridge/spellingview.h`,
   `analysis/grouping/groupinglayer.cpp`, `analysis/grouping/groupinglayer.h`, `analysis/harmony/harmonicsegmenter.cpp`,
   `analysis/harmony/harmonicsegmenter.h`, `analysis/notemodel/note_model.cpp`, `analysis/notemodel/note_model.h`,
   `analysis/scoreharvest/metricweights.cpp`, `analysis/scoreharvest/metricweights.h`, `analysis/slicing/slicer.cpp`,
   `analysis/slicing/slicer.h` (18 files).
5. `analysis/function/forwardoverride.cpp`, `analysis/function/forwardoverride.h`,
   `analysis/function/functioncadence.cpp`, `analysis/function/functioncadence.h`,
   `analysis/function/functionmodulation.cpp`, `analysis/function/functionmodulation.h`,
   `analysis/function/functionoutput.cpp`, `analysis/function/functionoutput.h`,
   `analysis/function/functionprogression.cpp`, `analysis/function/functionprogression.h`,
   `analysis/function/functionrelationallabel.cpp`, `analysis/function/functionrelationallabel.h`,
   `analysis/function/functionresolver.cpp`, `analysis/function/functionresolver.h`,
   `analysis/function/functionromannumeral.cpp`, `analysis/function/functionromannumeral.h`,
   `analysis/function/harmonicfunctionlayer.cpp`, `analysis/function/harmonicfunctionlayer.h`,
   `analysis/function/tonicizationlabeler.cpp`, `analysis/function/tonicizationlabeler.h` (20 files).
6. `analysis/joint/jointadapter.cpp`, `analysis/joint/jointadapter.h`, `analysis/joint/jointdecoder.cpp`,
   `analysis/joint/jointdecoder.h`, `analysis/joint/jointembeddedartifacts.cpp`, `analysis/joint/jointembeddedartifacts.h`,
   `analysis/joint/jointfactadapter.cpp`, `analysis/joint/jointfactadapter.h`, `analysis/joint/jointnotationproducer.cpp`,
   `analysis/joint/jointnotationproducer.h`, `analysis/joint/jointnotationrecord.cpp` (11 files).
7. `analysis/joint/jointnotationrecord.h`, `analysis/joint/jointprimitives.cpp`, `analysis/joint/jointprimitives.h`,
   `analysis/joint/jointrender.cpp`, `analysis/joint/jointrender.h`, `analysis/joint/jointtables.cpp`,
   `analysis/joint/jointtables.h`, `analysis/joint/jointweights.cpp`, `analysis/joint/jointweights.h`,
   `analysis/joint/labelclass.cpp`, `analysis/joint/labelclass.h` (11 files).
8. `analysis/key/keymodeanalyzer.cpp`, `analysis/key/keymodeanalyzer.h`, `analysis/key/keymodeformatting.cpp`,
   `analysis/key/keymodesequence.cpp`, `analysis/key/keymodesequence.h`, `analysis/key/keyresolver.cpp`,
   `analysis/key/keyresolver.h`, `analysis/key/modepriorpresets.cpp`, `analysis/key/modepriorpresets.h`,
   `analysis/param/paramoverride.cpp`, `analysis/param/paramoverride.h`,
   `analysis/progression/progressionrecognizer.cpp`, `analysis/progression/progressionrecognizer.h` (13 files).
9. `analysis/region/harmonicrhythm.h`, `analysis/region/regionanalyzer.cpp`, `analysis/region/regionanalyzer.h`,
   `analysis/region/sparsechordrefinement.cpp`, `analysis/region/sparsechordrefinement.h`,
   `analysis/section/cadencekeyanchor.cpp`, `analysis/section/cadencekeyanchor.h`,
   `analysis/section/jointkeydecision.cpp`, `analysis/section/jointkeydecision.h`,
   `analysis/section/localmodulationdetector.cpp`, `analysis/section/localmodulationdetector.h`,
   `analysis/section/sectionanalyzer.cpp`, `analysis/section/sectionanalyzer.h`,
   `analysis/section/sectioncadencedetection.cpp`, `analysis/section/sectionrecordadapter.cpp`,
   `analysis/section/sectionrecordadapter.h` (16 files).
10. `analysis/types/analysistypes.h`, `analysis/vocabulary/harmonicvocabulary.cpp`,
    `analysis/vocabulary/harmonicvocabulary.h`, `analysis/voiceleading/textureclassifier.cpp`,
    `analysis/voiceleading/textureclassifier.h`, `analysis/voiceleading/textureclassifierreference.h`,
    `analysis/voiceleading/voiceleadingprofiles.cpp`, `analysis/voiceleading/voiceleadingprofiles.h`,
    `analysis/voiceleading/voicelinearview.cpp`, `analysis/voiceleading/voicelinearview.h` (10 files).

These are the 132 files of `file_list.csv` with population `A` and `under_tests` `no` [checked: the writer's clone].
The ten tables stay in your scratchpad until act 5's subagent has replied: nothing of the tagging enters the tree
before then (P5: the second tagger has no access to the first tagging). When all ten have replied, check with the Read
tool that each `<scratchpad>/tags_<n>.tsv` exists; a missing table is a STOP.

**Act 5 — the second tagger.** One fresh subagent, started with act 4's text, verbatim, with `N` written as `second`
and its files the 20 paths of act 3's `sample` lines, as they stand there. Start it only after act 4's ten have
replied. When it has replied, check with the Read tool that `<scratchpad>/tags_second.tsv` exists; otherwise STOP.

**Act 6 — the counts, the agreement, and the commit.** Nothing of the tagging enters the tree until step 2, so that a
correction tagger of step 1 never works beside the first tagging (P5).

0. **The two tables merged in your scratchpad**, each command in its own call:
   - `python -I records/cowork/audit_sizing/scripts/merge_tags.py "<scratchpad>/tag_table_input.tsv" "<scratchpad>/tags_1.tsv" "<scratchpad>/tags_2.tsv" "<scratchpad>/tags_3.tsv" "<scratchpad>/tags_4.tsv" "<scratchpad>/tags_5.tsv" "<scratchpad>/tags_6.tsv" "<scratchpad>/tags_7.tsv" "<scratchpad>/tags_8.tsv" "<scratchpad>/tags_9.tsv" "<scratchpad>/tags_10.tsv" > "<scratchpad>/merge1.txt" 2>&1; echo "exit:$?"`:
     exit 0, `tables 10 lines 132 problems 0`;
   - `python -I records/cowork/audit_sizing/scripts/merge_tags.py "<scratchpad>/second_tagger_input.tsv" "<scratchpad>/tags_second.tsv" > "<scratchpad>/merge2.txt" 2>&1; echo "exit:$?"`:
     exit 0, `tables 1 lines 20 problems 0`.

   A problem named: STOP.
1. **The check run, into your scratchpad:**
   `python tools/audit/gen_inventory.py --layer specaudit --out-dir "<scratchpad>/check" --tags "<scratchpad>/tag_table_input.tsv" --second "<scratchpad>/second_tagger_input.tsv" > "<scratchpad>/tags_check.txt" 2> "<scratchpad>/tags_check_err.txt"; echo "exit:$?"`.
   - **Exit 2** (a table is invalid). Each fault is a line of `tags_check_err.txt` beginning `TAG TABLE INVALID:` or
     `SECOND TABLE INVALID:`. The tool reports the first table's faults, and the second's only once the first is
     valid, so this correction may be made once for each table. For each fault, find its file: a fault naming
     `line N` names line N of the merged table it concerns (read that line with the Read tool; its first field is the
     path); a fault beginning `untagged:`, `tagged but not` or `not tagged in the first table:` names the path itself.
     A fault that leads to no path (a missing header): STOP.
     - A path named by `tagged but not a file of population A …` or by `not tagged in the first table:`: remove its
       line from the batch table that holds it, with the Edit tool; it is not re-tagged.
     - Every other path: remove its line, if any, from the batch table that holds it (`<scratchpad>/tags_<n>.tsv` or
       `tags_second.tsv`), with the Edit tool; it is re-tagged.
     - For the second table, also: every `sample` path of act 3's draw that `tags_second.tsv` no longer holds is
       re-tagged.
     - The paths to re-tag go to one fresh subagent per table, started with act 4's text, `N` written as `fix` for the
       first table or `fixsecond` for the second.
     - Then step 0's merge for that table again, with `"<scratchpad>/tags_fix.tsv"` or
       `"<scratchpad>/tags_fixsecond.tsv"` named last (the expected line counts unchanged), and this step again.

     Report every fault and its correction. A third exit 2, or a second for the same table: STOP.
   - **Exit 3** (a sum does not reconcile): STOP; the tool is at fault.
   - **Exit 0:** `tags_check.txt` holds `reconciliation: ok` and a line beginning `second tagger: files 20`.
2. **The tables into the tree, and the same run there.** Each command in its own call:
   - `python -I records/cowork/audit_sizing/scripts/merge_tags.py tools/audit/specaudit/tag_table_input.tsv "<scratchpad>/tag_table_input.tsv"; echo "exit:$?"`:
     `tables 1 lines 132 problems 0`;
   - `python -I records/cowork/audit_sizing/scripts/merge_tags.py tools/audit/specaudit/second_tagger_input.tsv "<scratchpad>/second_tagger_input.tsv"; echo "exit:$?"`:
     `tables 1 lines 20 problems 0`;
   - `python tools/audit/gen_inventory.py --layer specaudit --tags tools/audit/specaudit/tag_table_input.tsv --second tools/audit/specaudit/second_tagger_input.tsv > "<scratchpad>/tags_out.txt" 2> "<scratchpad>/tags_err.txt"; echo "exit:$?"`:
     exit 0;
   - `python -I records/cowork/audit_sizing/scripts/cmp_text.py "<scratchpad>/tags_out.txt" "<scratchpad>/tags_check.txt"; echo "exit:$?"`:
     `equal`. Otherwise STOP.
3. **The agreement against the expectation.** From the line of `tags_out.txt` beginning `second tagger:`: the tag agreements and the status agreements, each of
   20, with their intervals. **Expected: at least 17 each.** If either is lower, that is a STOP for the report's first
   line, but this act still commits (step 5), so that the work is kept for the Cowork side, with the subject's ending
   given there.
4. `changed_paths.py`: under `tools/audit/specaudit/`, `manifest.json` modified and these five untracked:
   `tag_table_input.tsv`, `second_tagger_input.tsv`, `tag_table.csv`, `counts.csv`, `second_tagger_agreement.csv`.
   `git hash-object` on `file_list.csv` and the seven `specaudit_*.csv`: the blobs of act 2 step 4, unchanged.
   Otherwise STOP.
5. Stage those six files by their full paths; `changed_paths.py --staged` lists exactly those six. Commit with the
   subject
   `record: the audit's sizing tags: 132 files tagged at the code against FRAMEWORK.md section 5 and the retirement map, a second tagger's sample of 20, counts per tag and status`,
   adding ` (agreement below the declared expectation: not established)` at its end if step 3 found it so. Push and
   verify. **Commit Z3.**

**Act 7 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000
   ms): exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does, and record **the end-run blob**. Then
   restore `guard_state.json` by rule 6.
2. `python -I records/cowork/audit_sizing/scripts/cmp_guard.py "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read. **Expected: exit 0**, a last line ending `differences 0`. Commit nothing, whatever it shows. If it differs,
   put in the report the whole output and, tool by tool, the full stdout and stderr of every run that differs, from the
   two scratchpad copies, and whether each passed or failed in each. **A check that passes in act 0 and fails in act 7
   is a STOP for the report's first line** (the run is over; nothing is undone): name it and give its whole output.

**Act 8 — the report**, `records/cc/reports/cc_report_audit_sizing_run_2026_12_16.md`, in plain English. It holds:
- the first checks, each value read with its command, and the Python version;
- act 0's summary and its comparison with the committed state;
- each commit with its `--stat`;
- the evidence-pin check's exit and first line;
- act 2: the July modes' exit codes before and after, each comparison's line, the new mode's first six lines read from
  `sa_out.txt`, each blob, the manifest check's line, and `sa_err.txt`'s lines;
- act 3: the draw's comparison, and `handcheck.txt` whole;
- acts 4 and 5: each merge's line, and each subagent's one-line reply;
- act 6: each exit, every fault and correction if any, `tags_out.txt` whole (it holds the counts per tag and status,
  the reconciliation and the agreement with its intervals), and the files on which the two taggers disagree, read from
  `tools/audit/specaudit/second_tagger_agreement.csv`, each with both tags and both statuses (not the reasons);
- act 7's comparison output and blobs;
- the number of untracked paths left;
- **for the next Cowork sitting:** that this run changes none of the three session-start comparison files, read with
  `git diff --stat <the start commit> HEAD -- STATUS.md DECISIONS.md tools/audit/nongating_apparatus_rows.json`, which
  must print nothing;
- the self-check, made now that Z3 is committed (rule 10): the diff of Z2 and of Z3, each into a scratchpad file
  (`git diff <parent> <commit> -- <file>`), read but not copied into the report, each re-read against
  `docs/rules/self_check.md`, `docs/rules/conventions.md` and `DEFECT_TYPES.md` read whole, with the five items of §1's
  order (ii).

A finding is recorded for the Cowork side, not fixed. Do not copy any tagger's reasons into the report: the tables are
in the tree. Keep commit and blob hashes out of the report's last 25 non-empty lines: the filing-convention guard reads
a document's closing lines for a hash beside words of the kind *removed* or *retired*. Stage the report alone, with the
subject `report: the audit's sizing run, <the run's date>`. Push and verify.

Your closing message says in short:
- which commits landed;
- the evidence-pin check's exit, and whether Z1b landed;
- whether the July modes were unchanged and the new mode gave every expected result;
- the hand check's last line;
- the tag and status agreements of the second tagger, and whether they met the expectation;
- whether act 7 equaled act 0;
- on a stop, at which step and why.

## 4. What this run does not do

- It changes no analysis code, test, golden, corpus or specification, decides no algorithm, and ratifies nothing.
- It gives no verdict on any row, counts no fire rate (P4), and does not run the retirement caller check.
- It does not tag the files under `src/composing/tests/` by judgment (the tool tags them `test`), nor the files of
  populations B and C, which are counted apart so that the next surface can put whether the audit takes them in.
- It lands the progress file, the standing file and the surface as they stand on disk, and edits none of them.
- It runs no tool's writing form except those rule 4 names, and regenerates no other artifact.
- It does not run the standing landing run or the standing lighter applier run.
