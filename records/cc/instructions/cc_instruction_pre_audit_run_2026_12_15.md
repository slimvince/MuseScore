# CC instruction — the one Claude Code run before the audit: this step's records landed, three tool fixes, the third gathered list's 86 documentation edits, what they make stale regenerated, item 7's check and row OI-385, item 8's test, and guard runs at the start and the end

> Written 2026-12-15 by the Cowork session started 22:00 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a mechanical run whose
> results are predicted below wherever they have an expected value, so a stronger model would add nothing (R8 of the
> working-method redesign; the rulings log, 2026-12-09, 22:42). It is the run the standing file's §4 item 3 calls
> *the coming Claude Code run*, assembled from the three portions under `records/cowork/pre_audit_run/`
> (`tool_fixes_2026_12_15.md`, `decisions_register_acts_2026_12_15.md`,
> `item7_row_cluster_g_landing_2026_12_15.md`) and modeled act for act on the checked *figure* dispatch
> `records/cc/instructions/cc_instruction_reserved_word_figure_run_2026_12_15.md`, whose run landed and was verified
> at the git objects. It is self-contained (the second portion's §1): the corrections made to the two route C
> instructions on 2026-12-15 enter it as acts of its own. Owed item 6's rule, that the run regenerates and commits
> what its own edits make stale, is act 4; Owed item 15's branch, that an end guard run reproducing the committed
> file commits nothing, is act 7 step 3. R-9's check, that the tools a landing reads pass at the start, is act 0
> step 4.
>
> **What it carries out**, each placed in this run by R-4's placement list
> (`records/cowork/edit_lists/placement_list_owed_and_report_findings_2026_12_15.md`): the landing of this step's 35
> files (act 1); Owed item 14 (A) and (B), Owed item 17 (A) and (B), and the five words' record's finding 2 (act 2);
> the third gathered list, `records/cowork/edit_lists/edit_list_gathered_specification_fixes_third_2026_12_15.md`,
> 86 documentation edits to 12 files (act 3), which carries Owed items 20 and 21; Owed item 18's re-aim and the
> regeneration of everything the edits and the re-aim make stale (act 4); Owed item 7's check and row (act 5); Owed
> item 8's test (act 6); cluster G of the placement list's §2 (act 0).
>
> **Three corrections to the portions, made in assembling them** (each from a run on the clone named below, except
> (c)):
> (a) **Item 7's portion, §3 steps 3, 5 and 6**, carried Task 7 of the dispatch of 2026-12-06 whole, so it ran
> `tools/audit/gen_session_start_read_size.py` and committed `tools/audit/session_start_read_size.json`. At
> `8f4c24d687` that tool stands under `historical_records` in `tools/audit/guard_state.json`, so it is never run (the
> standing file §2 item 8) [checked]. Dropped here: act 5 commits five paths, not six.
> (b) **The second portion's §5** found that 2 of the 19 decisions-register guards move. The rebuild of the whole run
> found three more guards, outside that set, that the edits and the re-aim turn red, each because it copies quotes or
> home coordinates from the decisions register's data file:
> `tools/audit/claude_md_rule_triage.py --check`, `tools/audit/gen_rulings_sort.py --check` and
> `tools/audit/gen_derivation_boot_pack.py --check` [checked: the clone]. Each is regenerated in act 4 step 9, in
> that order, because the boot pack reads the rulings sort's artifact: regenerated before the rulings sort, the boot
> pack goes red again. `gen_rulings_sort.py` also writes the generated ratification surface
> `ratification_surfaces/cowork_rulings_sort_surface_2026_08_16.md`; four of its *Recorded at* coordinates move with
> the re-aim, and nothing else in it moves. That tool is not pinned (`gen_evidence_pin_membership.py --check` prints
> it as *"NOT PINNED — a record states the commit; the pin is not applied"*), so the surface is meant to re-derive.
> Coordinates only: documentation.
> (c) **Task 7 step 4's `git status --porcelain`** is replaced by `tools/audit/changed_paths.py` (rule 2 below).
>
> **Checked before handover** by the writing session [checked]. Every blob in §2 was computed on the user's computer
> from the files as they stand, after the last of them was written, except this file's own (the pin of §2 check 4).
> `size_cap_check.py` and `upstream_push_disabled_check.py` were run in the device shell on the files as they stand,
> with the progress file as landed, and gave §2 check 5's results.
> **The whole run, acts 0 to 7, was rebuilt** by the writing session in its own workspace (Linux, Python 3.13, git
> 2.43), on a clone of the central repository at the start commit with its full commit history (file contents
> fetched as needed). It used `core.autocrlf true`, and gave carriage returns to the 288 files that `git ls-files --eol`
> shows as `w/crlf` on the user's computer at the top level and under `docs/`, `records/`, `decisions/`, `open_items/`,
> `ratification_surfaces/`, `reading_pass/`, `tools/audit/` and `tools/` itself; the 21 files that list shows as
> `w/mixed` kept line feeds only. It copied in this step's files from the
> user's computer, and with them the untracked `-1.md` instruction and `.mscx` file of rule 7. On that clone,
> every value of acts 1 to 5 and act 7 that has an expected value was given, with these exceptions:
> - item 7's check (act 5 step 2) could not run its Parts B and C, because the corpora are not in the repository; its
>   expected file was made on the user's computer by the portion's writer, and the rebuild carried it forward as the
>   output;
> - act 2 step 2's run on the repository's own configuration: the clone has no `upstream` remote. The tool-fixes
>   portion ran the fixed check on this computer's configuration (its §2);
> - item 8's test is Windows-only;
> - the row's date was taken as `2026-12-16`, so the blobs of `OPEN_ITEMS.md` and `open_items/OI-385.md` are not
>   predicted. `open_items/register_check.json` and `tools/audit/nongating_apparatus_rows.json` do not hold the date
>   [checked], so their blobs are predicted.
>
> **How far the rebuild reaches** [checked]. The clone's start guard run reproduced the committed guard state
> (`56c9c5706d…`) exactly on 63 of its 76 runs. These 13 runs differed: `local_patches_check.py` (both runs),
> `guard_armed_check.py`, `shell_read_guard.py --establish --check`, `output_encoding.py --establish --check`,
> `changed_paths.py --establish`, `corpus_arm_stamp.py` (both runs), `instrument_arm_declaration_effect.py --check`,
> `gen_artifact_inventory_surface.py --check`, the stderr of `gen_retirement_caller_check.py --check`,
> `open_items_split_check.py` and `notation_seams/gen_callpath_facts.py --check`. Their causes were not established
> here. The *figure* dispatch's banner gives causes for the eight of them its own rebuild shared (no `muse`
> submodule, no corpus, a path spelled another way) [relayed]. Of the 13, only `open_items_split_check.py` and
> `gen_retirement_caller_check.py` moved between the clone's start and end runs, and both moves are predicted: the
> first in a line that carries no path, the second by its end run's fields. Whether the other 11 read a file the run
> changes was not established; on this computer, act 7 compares them like every other run. Between the clone's start
> and end runs, exactly the seven runs that act 7 predicts moved, and no other run moved. The last end run was made
> after the last regeneration, and it gave the start run's summary. Two earlier end runs on the clone found the two
> misses that correction (b) names: the first found the triage and the rulings sort red, and the second found the boot
> pack red again after it had been regenerated before the rulings sort.
> **Checked 2026-12-15 from 23:04 by a Cowork sitting that wrote none of this file** (`claude-opus-5-5`, on the progress
> file's "Next", item 1), after the writer's last change and after this sitting's own one change (below); this record
> is the file's latest change. It checked the three portions with it, and the third list's Edit 10 as the ruling of
> 2026-12-15, 21:36 moved it. **Found at the objects** [checked]:
> - every blob of §2 check 7 on the computer, and every start blob there at `8f4c24d687`; the untracked files under
>   the folders the STOP class names are exactly the table's, the `-1.md` file and the four ignored reports;
> - the six scripts of rule 8, cut from this file and the two portions, at the hashes given;
> - act 3: the applier run again on copies of the twelve files gives H4's blobs, C1 to C4 `True`, `combined` empty,
>   `cmp_apply3.py`'s `edits 86 edit lines 86 mismatches 0`, and Z3's 131 insertions and 95 deletions;
> - Edit 10: R-5's paragraph is the surface's word for word, and line 253 is the last line of the list item that holds
>   the rule of line 158, the next line blank;
> - act 2: the first portion's five replacements, each found once, give the three blobs and Z2's 21 and 5 lines; the
>   test gives `copies 13 disagreements 0` on the fixed check and 3 on the current one; the fixed retirement caller
>   check, patched in memory on the computer, gives exactly the exit code, stdout and empty stderr of
>   `cmp_predicted.py`'s END;
> - act 4 steps 1 to 5 on copies: `re-aimed 5 coordinates` (the four judgments at line 19 are all on the heading *"The
>   stages (in principle order)"*, which Edit 15 moves to line 24); step 2's 15 lines exactly; the backbone's blob and
>   the six group files' blobs of step 5; `DECISIONS.md` and the other 13 group files unchanged; Z4's 43 and 43 lines;
> - correction (b): the rulings-sort surface prints a coordinate only for entries with a section of their own, and of
>   the 14 re-aimed entries only the four named have one; it prints each entry's restatement, not its quote. The
>   rulings sort's JSON holds 22 of the fields that move (14 `home`, 8 `the_home_it_names`), the triage five `home`
>   fields, the boot pack the quotes of D-180 and D-182 twice each and two `means` fields: Z5's 37 and 37 lines;
> - act 7: every line `cmp_predicted.py` expects to leave a run's stdout stands in the committed guard state at the
>   line it gives, and the retirement caller check's committed run is exit 1 with no stdout;
> - act 5 against Task 7 of the 2026-12-06 dispatch: its five checks before the row less the one historical tool, its
>   steps 7 and 8 with the counts moved, its step 9 dropped as correction (a) says; item 7's check prints no path, and
>   no DCML corpus name is a prefix of another, so its order cannot change on Windows.
>
> **Not reproduced** (only the run gives them): the guard runs of acts 0 and 7 on the computer, item 7's check on the
> computer's Python and music21, and item 8's test. **Nothing in this file or the portions was found wrong.** **The one
> change:** the progress file was rewritten by this sitting to hand over, so its row in §2 check 7 carries its new
> blob. The Cowork side writes this file and never runs it, and does not touch it or any file it names while the run is
> going.
> **Algorithm: none.** Every edit is documentation, or a fix to a tool of the working method, or a record. No statement
> of the analysis's algorithm and no measured value of it changes. **If any expected result does not appear, stop at
> that step and report it, unless the step itself says what to do instead.** On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start. Compares its result with the committed state, for the report.
   Then restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's 35 files in one commit, this file among them. Then checks the evidence pin.
3. **Act 2.** Makes three tool fixes, tests them and commits them.
4. **Act 3.** Applies the third gathered list (86 edits to 12 files) with the established applier and commits the 12
   files.
5. **Act 4.** Regenerates what the edits make stale, in two commits:
   - re-aims five coordinates and 14 home anchors in the decisions register's data file, regenerates the register, and
     commits the data file and six group files;
   - regenerates the CLAUDE.md rule triage, the rulings sort with its surface, and the derivation boot pack, and
     commits those four files.
6. **Act 5.** Runs item 7's read-only check, rows OI-385 with its detail file, and commits.
7. **Act 6.** Runs item 8's one test and records its result.
8. **Act 7.** Runs the guard runner again and compares it with act 0. If it moved exactly as predicted, commits
   `guard_state.json`.
9. **Act 8.** Writes the report and lands it.

**What act 7 will show** [checked: the rebuild]. Seven runs move between act 0 and act 7, and nothing else moves:
- `register_lint.py` counts 385 row identities, not 384;
- `gen_nongating_apparatus_rows.py --check` counts 249 open rows, not 248;
- `open_items_split_check.py` counts 385 index items, 385 detail files and 185 rows after the baseline;
- `decisions/reaim_home_anchors.py --check` prints `anchors drifted: 0` instead of five drifted anchors;
- `decisions/gen_cluster_dispositions.py --verify`, failing at both ends, finds 473 of 477 quotes and 467 of 467 line
  numbers;
- `gen_derivation_boot_pack.py --check`, passing at both ends, prints other render lengths;
- `gen_retirement_caller_check.py --check` fails with its own STOP, exit 2, instead of a traceback, exit 1.

The summary does not move: the 13 failing guards fail at both ends. Act 7 commits the end run's guard state.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities. That means no
   `git grep` either, and no `cat` of a scratchpad file: the repository's shell hook refuses it. Use
   `python tools/audit/changed_paths.py` instead of `git status`, in every form.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Never run a tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form; `tools/audit/gen_session_start_read_size.py` is one of them. Run a tool in
   writing form only where an act names that form:
   - the guard runner;
   - the applier (act 3);
   - `tools/audit/decisions/reaim_home_anchors.py`, `tools/audit/decisions/gen_decisions_register.py`,
     `tools/audit/claude_md_rule_triage.py`, `tools/audit/gen_rulings_sort.py` and
     `tools/audit/gen_derivation_boot_pack.py` (act 4);
   - `tools/audit/gen_nongating_apparatus_rows.py` (act 5);
   - `tools/audit/gen_evidence_pin_membership.py`, only where act 1 step 3 says so.

   `tools/open_items_split_check.py` rewrites `open_items/register_check.json` whenever it runs, which is expected.
   Edit no file except as an act says. Edit none of the files act 1 lands, except
   `records/cowork/reserved_words/remaining_words_count.py` in act 2 and
   `records/cowork/handoff/cowork_rules_and_plan_in_force.md` through the applier in act 3.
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
8. **The scripts below** are each written with the Write tool, exactly as shown, into `<scratchpad>`, each ending
   with one line feed after its last line. Check each with `git hash-object "<scratchpad>/<name>"; echo "exit:$?"`
   against the hash given; a different hash is a STOP. The scripts are `cmp_guard.py`, `cmp_text.py`,
   `test_upstream.py`, `cmp_apply3.py`, `engage_reaim.py` and `cmp_predicted.py`. Each of the six is shown in this
   file, except `test_upstream.py` and `engage_reaim.py`: their text is in the landed portions (act 2 step 3 and act 4
   step 1), and is copied from there exactly.

**Four orders from `cowork_audit_protocol.md`, carried because this run does not read it:**
- (i) this file is pinned with `git hash-object -w` (§2 check 4), and is read from that pin if read again;
- (ii) the report's self-check covers all five items:
  - the guiding principles touched, and conformance;
  - the conventions (American English, no self-invented labels, music-theory words in their musical sense only);
  - every number cited to its object;
  - the file-tools rule;
  - the uncertainty of each comparison (#24; every comparison here is an exact equality);
- (iii) every number in the report is read at its object in this session with the command named, never copied from
  this file;
- (iv) this file's banner records its check (§2 check 0).

**Two scripts used in several acts.** `cmp_guard.py` is byte for byte the *figure* dispatch's (hash
`ee0d0089cc41b0085657d42c91c9d65b3c664eff`):

```python
import sys, json
# python cmp_guard.py <start guard_state> <end guard_state>: exit 0 only if every run and every top-level field is equal
a = json.load(open(sys.argv[1], encoding="utf-8")); b = json.load(open(sys.argv[2], encoding="utf-8"))
def key(r): return (r["tool"], tuple(r["args"]))
bad = []
if [key(r) for r in a["runs"]] != [key(r) for r in b["runs"]]: bad.append(("run list", "differs"))
else:
    for x, y in zip(a["runs"], b["runs"]):
        if x != y: bad.append(("run differs", key(x), [k for k in sorted(set(x) | set(y)) if x.get(k) != y.get(k)]))
for k in sorted(set(a) | set(b)):
    if k != "runs" and a.get(k) != b.get(k): bad.append(("top level", k))
for x in bad: print("DIFF", x)
s = b["summary"]
print("runs", len(a["runs"]), "->", len(b["runs"]), "summary", s["run"], s["passing"], s["failing"], s["historical_records"], "differences", len(bad))
sys.exit(1 if bad else 0)
```

`cmp_text.py` (hash `1d5322a4a36d198ec1ea6f7964446e36ba6cca63`):

```python
import sys
# python -I cmp_text.py <file> <expected file>: exit 0 only if the two files are equal once carriage returns are removed
a = open(sys.argv[1], "rb").read().replace(b"\r", b""); b = open(sys.argv[2], "rb").read().replace(b"\r", b"")
print("equal" if a == b else "DIFFER"); sys.exit(a != b)
```

## 2. First checks, before any act

0. **The check of this file.** Read its banner. It must record a check by a Cowork sitting that wrote none of this
   file, made after this file's latest correction if it records one. Otherwise STOP, before any other act.
1. **This file** is your first tool call, read alone. `CLAUDE.md` is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`. Its date part (`YYYY-MM-DD`) is **the run's date**.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`. `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `8f4c24d687ec12b15764d6c774f321b7c673d82d`, which is **the start
   commit**. Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_pre_audit_run_2026_12_15.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The two standing checks** (R10 and R9; the rulings log, 2026-12-09, 08:09 and 08:05), each in its own call:
   - `python tools/audit/size_cap_check.py; echo "exit:$?"`;
   - `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`.

   Each must exit 0; otherwise STOP and report its whole output.
6. **The session-start values** (ruling 2 of 2026-11-27). For each of `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call:
   - `git rev-parse 8f4c24d687:<path>` and `git hash-object <path>` must print the same blob;
   - `git cat-file -s <that blob>` gives its size;
   - the Grep tool, in count mode, with the pattern `\r$`, gives the lines ending in a carriage return.

   The size plus that count must equal 12041, 122453 and 178409 respectively (the list's H3). If all hold, none is
   read. Otherwise read the one that differs in full and report it; that is not a STOP. Declare that this route does
   not read modification times.
7. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list. In the table, `md/` stands for
   `records/cowork/measurement_design_retrospective/`, `el/` for `records/cowork/edit_lists/`, `rw/` for
   `records/cowork/reserved_words/` and `pa/` for `records/cowork/pre_audit_run/`. Write the full path in every
   command.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md` | `e11f641eca64dffc8a5cad1928711a6a09bcc5cb` | modified |
   | `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md` | `09a0d80a4f3878665c1b597c7ea85e44729cd85e` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `639d30e92101c9101e2408540a9273feea417229` | modified |
   | `records/cowork/progress.md` | `6228bef167758c5bf4799379bbc6f2570d23924a` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `d6fbe6bbf9659ac2b7e551bf7ebe175188341d9c` | modified |
   | `cowork_measurement_design_phase_retrospective_2026_12_15.md` | `2715cc7b23dfff0a89cb9f3870f0b0d31f2c3953` | untracked |
   | `ratification_surfaces/cowork_measurement_design_close_surface_2026_12_15.md` | `975f0b4a96b201012f213bfb455861b416fc7972` | untracked |
   | `ratification_surfaces/cowork_pre_audit_cleanup_surface_2026_12_15.md` | `75ffb0c7aa64223ab4f24822dd645c67d2ea13d5` | untracked |
   | `md/extract_i_rulings_user_words.py` | `29e145cd7ea7491b89a347078272756396186f68` | untracked |
   | `md/extract_i_rulings_user_words.txt` | `0ab0f863581fe81e45b0b11d60a408cf57690690` | untracked |
   | `md/extract_ii_progress_errors.py` | `08a0ad86f0a9d4566a5840c3606f7792e442520a` | untracked |
   | `md/extract_ii_progress_errors.txt` | `684e5759d446c1761661affd984cd16d37e0a8f0` | untracked |
   | `md/extract_iii_iv.py` | `fc1e9247720b1f9f214083f265483502af61d308` | untracked |
   | `md/extract_iii_report_stops_findings.txt` | `ef45b568943aa329b4a6f4b262c987bb41620276` | untracked |
   | `md/extract_iv_set_aside_lines.txt` | `52034475eddecffc9d25828735f0c0892d8602d4` | untracked |
   | `md/sources_commit.txt` | `9dde00918eaa8f4776595b39bdb1d964eef0423e` | untracked |
   | `md/sources_progress_versions.txt` | `cefc2079b3cba315d8eea450137038ba99a7e3cf` | untracked |
   | `md/sources_reports.txt` | `7eaf67588472ebe62b377720fffce28fda729137` | untracked |
   | `md/sources_surfaces.txt` | `7ff49d5b4df58803e6654ae0ef1ca1cd711e9163` | untracked |
   | `el/added_text_check.py` | `d334f415be9047e38ed9c82d91b1adca190bd4a4` | untracked |
   | `el/added_text_check_established_2026_12_15.md` | `272a6eb8e7fa7bca8b2a8d28e39dc4c5f3444999` | untracked |
   | `el/edit_list_gathered_specification_fixes_third_2026_12_15.md` | `54112ebad39f4e56f1fc19132b5a9f548662b63f` | untracked |
   | `el/placement_list_owed_and_report_findings_2026_12_15.md` | `85a6e997d2e92fa5d0c4bf9fa7844a5c6db6a90f` | untracked |
   | `rw/five_words_sort_2026_12_15.md` | `a09778a6cda9741050c19744c0d267cc8c52b459` | untracked |
   | `rw/five_words_sort_2026_12_15.tsv` | `69c94e22b911d81a267c8926a9ae9a352c4b5538` | untracked |
   | `rw/remaining_words_count.py` | `9464b19289c9de45eadd42b23b4885d0cd333479` | untracked |
   | `rw/remaining_words_count_2026_12_15.md` | `21ae2a21f57433cf7b9281902e22d34e4899b143` | untracked |
   | `rw/remaining_words_sample_2026_12_15.md` | `906beb2d90b67f5435c9cbe53c922062deca4462` | untracked |
   | `rw/remaining_words_sample_2026_12_15.tsv` | `655b90442c582474e4cf912d7bf5607ba7b42010` | untracked |
   | `pa/decisions_register_acts_2026_12_15.md` | `c7aee5cec730b78d62420aaada2bc2377e961810` | untracked |
   | `pa/item7_minor_sharp_check.py` | `dc0e32c6b4f20913c5514389e4041049a3608256` | untracked |
   | `pa/item7_minor_sharp_check_expected.txt` | `7ba0ec1f7f0e2e3687f111558d6b9b1a29b71cb1` | untracked |
   | `pa/item7_row_cluster_g_landing_2026_12_15.md` | `130694e28e5411c516e4d7575d0865f8bf03bd00` | untracked |
   | `pa/tool_fixes_2026_12_15.md` | `6ce7ca9bbf211f76201b4913c4c8c4c481526fc9` | untracked |
   | `records/cc/instructions/cc_instruction_pre_audit_run_2026_12_15.md` (this file) | the pin of check 4 | untracked |

   Also, each in its own call: `git rev-parse 8f4c24d687:<path>` and `git hash-object <path>` both print the blob
   shown, and `changed_paths.py` does not list the path:

   | Path | Blob at the start commit and on disk |
   |---|---|
   | `CLAUDE.md` (act 3) | `01c0d5bc0a79ed2c9c98f60c7c734da2e4539c8b` |
   | `FRAMEWORK.md` (act 3) | `f5d7f5bbd690223a5aa4c6c008e1dbed9bf6ca68` |
   | `cowork_derived_specification_l0_l1_2026_09_03.md` (act 3) | `6a36d8a8869e91a8891b799b06c5cb6cbb336f92` |
   | `cowork_derived_specification_l2_2026_10_10.md` (act 3) | `6687e7115ff4ab587586404e54bdb86287b0852e` |
   | `cowork_derived_specification_l3_2026_11_08.md` (act 3) | `b4462a8d62cbeabb7cae4b9ea372a00451876016` |
   | `cowork_derived_specification_measurement_design_2026_12_09.md` (act 3) | `9a42c2a6d0223fc16992c3488b892cd7be84f69d` |
   | `cowork_derived_specification_voice_leading_axis_2026_12_02.md` (act 3) | `73afcd8cfdb9cac0527cf04e1e1e6a3b5f48dbf3` |
   | `cowork_engage_arc_plan.md` (act 3) | `6042b06414c69d798a62fdddcd76737ff9f1b598` |
   | `docs/rules/bash_rules.md` (act 3) | `f900b6ea4dc6804e99ed90866bb04d7fc427dfec` |
   | `docs/rules/conventions.md` (act 3) | `c08bfbc5e8ce50b05a7d445c6c17d14171ed9779` |
   | `tools/audit/decisions/backbone_decisions.json` (acts 3 and 4) | `c0b0c9844c2b9b6bb64ca12b377d81cd37e7185f` |
   | `tools/audit/upstream_push_disabled_check.py` (act 2) | `fde352d6afc12ae1d5e01321086692ae9ae48138` |
   | `tools/audit/gen_retirement_caller_check.py` (act 2) | `84c12ab4aeb6b48af587020733a215d766a24714` |
   | `tools/audit/size_cap_check.py` (not changed) | `34187c664efb528afc4f4794543c814a08f5c18b` |
   | `DECISIONS.md` (act 4, rewritten unchanged) | `f12b0e2d209ad80da26d715209682f1b80897a56` |
   | `decisions/group_A.md` (act 4) | `b061680b88ca85cb457a891d745f9de9cf4fcde2` |
   | `decisions/group_C.md` (act 4) | `64af18d7b162059fcd68e5e3469822fea844a7f4` |
   | `decisions/group_I.md` (act 4) | `8c8cb09873880863d1fed3a2acb0f9478440e8cb` |
   | `decisions/group_J.md` (act 4) | `20df17a1f6a90f1a82e3ea49ce564be27453630d` |
   | `decisions/group_S.md` (act 4) | `6913666234bad27f8a1830add476093f24c032c8` |
   | `decisions/group_T.md` (act 4) | `657a83836a119d37fb44ded17bf45270ddb98b57` |
   | `tools/audit/claude_md_rule_triage.json` (act 4) | `6da651ae13cfea2b2418cbbc21b9df6600f148b7` |
   | `tools/audit/rulings_sort_classification.json` (act 4) | `cfb380b7041c6a35d3e8010f9cd76e68c229f85e` |
   | `ratification_surfaces/cowork_rulings_sort_surface_2026_08_16.md` (act 4) | `64a1b4a138e05c65b33e9adbad3c00270564ec78` |
   | `tools/audit/derivation_boot_pack.json` (act 4) | `cd7cef28cdee41d2ac7b1e44d8f4b961b3c88906` |
   | `tools/audit/specification_document_set.json` (not changed) | `7a14264a859eb5f4e67c48d2dda3e24e3846daeb` |
   | `tools/audit/period_stratum_split.json` (not changed) | `dbf90012da8a800b961effb70fc8142a994c62b6` |
   | `OPEN_ITEMS.md` (act 5) | `2c33f0203323e611ab07c0a0e54aa0f7bdc1d712` |
   | `open_items/register_check.json` (act 5) | `3535b75fe7d0e07853675a2fa2ef2fb67a020e3a` |
   | `tools/audit/nongating_apparatus_rows.json` (act 5) | `f398a27c8c380a1914e74898a9d627b75380a2ed` |
   | `tools/audit/guard_state.json` | `56c9c5706d79a4ae3bc5cf21ffff0595d07b3048` |
   | `tools/audit/evidence_pin_membership.json` | `1c0f9fd7608db138b15a68ab3c7f92d53229697b` |
   | `tools/audit/stretch_verify/apply_edit_list.py` | `03821fa3e2b5da524c17707bf609aa3dbe1fa69f` |
   | `tools/audit/stretch_verify/blobhash.py` | `fb45e467cc3ffb57004c7accaf86dc80e0e36ae5` |

   - **STOP class:**
     - any tracked modification other than the *modified* rows above and `tools/audit/claude_md_finer_archive.json`;
     - that archive file at a blob other than `1df4f20771b6782cbb965c293db4d445bc7ec892`;
     - any blob above that differs;
     - any untracked file under `records/cowork/`, `records/cc/reports/`, `ratification_surfaces/`, `reading_pass/`,
       `open_items/` or `decisions/` that is not in the table, other than a file under a `__pycache__/` folder and
       the four report files git ignores (below);
     - any untracked file under `records/cc/instructions/` other than this file and the `-1.md` file of rule 7;
     - `open_items/OI-385.md` present.
   - **Listed, not landed, not a STOP:** `records/cc/reports/cc_e2d_architecture_review_report.md`,
     `cc_e2d_investigation_report.md`, `cc_e2d_v3c_investigation_report.md` and `cc_foundation_stage0_report.md`, if
     `changed_paths.py` lists them at all; and every other untracked path (under `scratch_artifacts/`,
     `Claude outputs/`, `Codex research inventory/`, `docs/research_papers/`, `external resarch summary/`, the `.mscx`
     file of rule 7, and the rest). Report their number; it has no expected value.
8. **music21.** `python -I -c "import music21; print(music21.__version__)"; echo "exit:$?"`. Report the version. If
   it exits other than 0, run it once without `-I` and report both. If neither imports music21, act 5 step 2 will
   stop; say so here and go on.

## 3. The acts, in order

**Act 0 — the guard run at the start (cluster G; nothing committed).**

1. Write `<scratchpad>/cmp_guard.py` (§1) by rule 8.
2. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_s_out.txt" 2>&1; echo "exit:$?"` (timeout 600000
   ms): exit 0. Copy the result to `<scratchpad>/guard_s.json`: first `git hash-object -w tools/audit/guard_state.json`,
   then `git cat-file -p <that hash> > "<scratchpad>/guard_s.json"`. Record that hash as **the start-run blob**. Then
   restore `guard_state.json` by rule 6. Read its `summary` with the Grep tool and report it. If
   `tools/audit/changed_paths_establishment.json` is now listed as modified, report it and never stage it.
3. `git cat-file -p 56c9c5706d79a4ae3bc5cf21ffff0595d07b3048 > "<scratchpad>/guard_committed.json"; echo "exit:$?"`
   (the start commit's `guard_state.json`), then
   `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_committed.json" "<scratchpad>/guard_s.json" > "<scratchpad>/cmp_s.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. **For the report only, not a STOP** (the placement list's cluster G): every difference
   from the committed state, tool by tool, with each run's exit in both. Expected [reading]: no difference, since the
   committed state is the *figure* run's end run on this computer, and nothing tracked has changed since. One
   exception is possible: the stderr of `gen_retirement_caller_check.py --check` has differed between guard runs only
   in the letter case of the drive letter (Owed item 17 (B)).
4. **R-9's condition** (the landing instruction's §1 check 5, carried). With the Grep tool on
   `<scratchpad>/guard_s.json`, find the runs of `tools/audit/gen_status_batch_bound.py` and
   `tools/audit/gen_evidence_pin_membership.py`. Each must have `"exit_code": 0`. Otherwise STOP before act 1, and
   report each such run's whole output.

**Act 1 — land the Cowork side's files, then check the evidence pin.**

1. Stage exactly the 35 paths of the first table in §2 check 7, each file by its own full path (never a folder), in
   one `git add` naming them all. Then
   `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`, read: exactly
   those 35. Commit with the subject
   `record: the Cowork side's files of the pre-audit run: rulings log, standing file, progress file, the two route C instructions as corrected, the retrospective with its surfaces and sources, the third gathered list, the placement list, the reserved-words and edit-list scripts and records, the three portions and item 7's check, and this dispatch`.
   Push and verify. Put `git show --stat HEAD` into a scratchpad file: 5 modified, 30 added, nothing else.
   **Commit Z1.**
2. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
   **expected exit 0**, the output's first line `the evidence pin's class membership re-derives` [checked: the
   rebuild]. Exit 2: STOP. Exit 0: skip step 3 and commit nothing.
3. **Only on exit 1** (not expected; report it): run the writing form once,
   `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_write.txt" 2>&1; echo "exit:$?"`. Then run
   `--check` again into `<scratchpad>/pin_check2.txt`: it must exit 0, with the first line
   `the evidence pin's class membership re-derives`; otherwise STOP. Read
   `git diff -- tools/audit/evidence_pin_membership.json` (into a scratchpad file) and report every added and removed
   line. Stage that file alone; `changed_paths.py --staged` must list that path alone. Commit with the subject
   `record: evidence_pin_membership.json regenerated after the rulings log's entries of 2026-12-15 entered the tree in <Z1's short hash>`.
   Push and verify. **Commit Z1b.**

**Act 2 — the tool fixes** (`records/cowork/pre_audit_run/tool_fixes_2026_12_15.md`; Owed items 14 and 17, the five
words' record's finding 2). Read that file's §2, §3 and §4. Each replacement there is given as *Current text* and
*New text*, each between two lines `~~~`. Each command and each edit goes in its own call.

1. **The five replacements**, with the Edit tool, `old_string` the current text and `new_string` the new text,
   exactly as the file gives them, without the `~~~` lines:
   - §2: two replacements in `tools/audit/upstream_push_disabled_check.py` (the code, then the docstring);
   - §3: two in `tools/audit/gen_retirement_caller_check.py` (the code, then the docstring);
   - §4: one in `records/cowork/reserved_words/remaining_words_count.py`.

   Each `old_string` occurs once; otherwise STOP. Add no carriage return. Then `git hash-object` on each file:
   `33ac32ceb6c7e0925b74e1dbd5273b67adafc407`, `38ea9f63fec8b95ebe8fdb04d2f324ec0d6145dd` and
   `d083f570b9a9bd63ea109163292ddaa19100cc4f` respectively. Any other blob: undo that file with
   `git cat-file -p HEAD:<path> > <path>`, then `git add <path>`, for all three, and STOP.
2. `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`: exit 0, on the repository's own
   configuration. `python tools/audit/size_cap_check.py; echo "exit:$?"`: exit 0.
3. **Item 14 (A)'s test.** Write `<scratchpad>/test_upstream.py` by rule 8, from the Python block of the tool-fixes
   file's §2 (the block after *"The test script below writes 13 configuration copies"*). Its hash must be
   `78dc4cf12d5d505060a9cd792430a19245f74d8c`. Then
   `python -I "<scratchpad>/test_upstream.py" tools/audit/upstream_push_disabled_check.py "<scratchpad>/upstream_copies" > "<scratchpad>/test_upstream_out.txt" 2>&1; echo "exit:$?"`,
   read: exit 0, 13 rows each ending `agree`, and a last line `copies 13 disagreements 0`. Any `DISAGREE`: STOP. The
   rebuild gave exactly this [checked]. On this computer, the git that answers is the computer's own; report its
   version (`git --version`).
4. **Item 17's fix, run.**
   `python tools/audit/gen_retirement_caller_check.py --check > "<scratchpad>/rcc_out.txt" 2> "<scratchpad>/rcc_err.txt"; echo "exit:$?"`:
   - **exit 2**;
   - in `rcc_out.txt`, 44 lines, the first beginning
     `STOP: 43 member(s) of the live population have no base name in the tracked tree at b6134f41ff721fecfa319a663393cc6ec3c29415`,
     the second `  EMPIRICAL_FINDINGS_LEDGER.md`;
   - `rcc_err.txt` empty (the Read tool reports no content).

   Any other result: STOP. The tool still fails, by design, until its artifact is measured again; that measurement
   is carried to the audit (the tool-fixes file §3).
5. Stage exactly those three files. `changed_paths.py --staged` must list those three. Commit with the subject
   `tools: upstream push check reads an entry on a section's header line, retirement caller check names unmeasurable members as a STOP, counting script qualifies the decisions and citation registers (Owed items 14 and 17, the five words' finding 2)`.
   Push and verify. `git show --stat HEAD`: those three files, `3 files changed, 21 insertions(+), 5 deletions(-)`.
   **Commit Z2.**

**Act 3 — the third gathered list.** Each command in its own call.

1. Write `<scratchpad>/cmp_apply3.py` below by rule 8; its hash must be `dab43ca1967ade651c7b3dbb757bf08f88fe1741`.

```python
import sys, re
# python -I cmp_apply3.py <edit list> <applier output>: exit 0 only if the output has one edit line per edit of the list,
# in order, each with the edit's number, the file its **File:** line names (directly or "as Edit N"), and occurrences 1
H = re.compile(r"^### Edit (\d+) — ")
F = re.compile(r"^\*\*File:\*\* (?:`([^`]+)`|as Edit (\d+))\s*$")
A = re.compile(r"^edit (\d+)\s+(\S+)\s+lines \d+ -> \d+\s+occurrences (\d+)\s+at line \d+")
files, heads, cur = {}, [], None
for l in open(sys.argv[1], encoding="utf-8"):
    m = H.match(l)
    if m: cur = m.group(1); continue
    m = F.match(l)
    if m and cur is not None:
        files[cur] = m.group(1) or files[m.group(2)]; heads.append((cur, files[cur])); cur = None
edits = [m.groups() for m in (A.match(l) for l in open(sys.argv[2], encoding="utf-8")) if m]
bad = [(h, e) for h, e in zip(heads, edits) if (h[0], h[1]) != (e[0], e[1]) or e[2] != "1"]
for x in bad: print("MISMATCH", x)
print("edits", len(heads), "edit lines", len(edits), "mismatches", len(bad))
sys.exit(1 if bad or len(heads) != len(edits) else 0)
```

2. Each of the twelve target files must hold no carriage return:
   `python -I tools/audit/stretch_verify/blobhash.py <path>; echo "exit:$?"` on each prints `noCR` and the start blob
   of the list's H4. Any `CR`: STOP (the list has no one-off act for it).
3. `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_gathered_specification_fixes_third_2026_12_15.md . "<scratchpad>/apply_report.json" > "<scratchpad>/apply_out.txt" 2>&1; echo "exit:$?"`:
   **exit 0**. Read the output:
   - its last line `outcome applied`;
   - the line before it `checks C1=True C2=True C3=True C4=True`;
   - twelve file lines whose *after* parts give the blobs, bytes and line feeds of the list's H4, each H4 file once.

   Then `python -I "<scratchpad>/cmp_apply3.py" records/cowork/edit_lists/edit_list_gathered_specification_fixes_third_2026_12_15.md "<scratchpad>/apply_out.txt" > "<scratchpad>/cmp_apply_out.txt" 2>&1; echo "exit:$?"`:
   exit 0, one line `edits 86 edit lines 86 mismatches 0`. With the Read tool on `<scratchpad>/apply_report.json`:
   its `combined` field is empty. Then `git hash-object` on each of the twelve files: the H4 blobs after the edits.
4. **Any miss in step 3, or an exit other than 0:**
   `git restore --source=HEAD --staged --worktree CLAUDE.md FRAMEWORK.md cowork_derived_specification_l0_l1_2026_09_03.md cowork_derived_specification_l2_2026_10_10.md cowork_derived_specification_l3_2026_11_08.md cowork_derived_specification_measurement_design_2026_12_09.md cowork_derived_specification_voice_leading_axis_2026_12_02.md cowork_engage_arc_plan.md docs/rules/bash_rules.md docs/rules/conventions.md records/cowork/handoff/cowork_rules_and_plan_in_force.md tools/audit/decisions/backbone_decisions.json`.
   Confirm with `changed_paths.py`, and with the Glob tool that no file named `*.apply_edit_list.tmp` is left beside any
   of them. Then skip acts 4 and 5 and go to act 6.
5. Stage exactly those twelve files; `changed_paths.py --staged` into a scratchpad file must list those twelve. Commit
   with the subject exactly the list's H7:
   `docs: gathered fixes of 2026-12-15, third list: five decisions-register quotes, M-S52 (b), the retrospective's six rule wordings, a chapter 6 staleness fix, FRAMEWORK.md's banner, and the five words sharpen, register, tie, flat and instrument (rulings of 2026-12-15, 19:15 to 19:57; documentation only)`.
   Push and verify. `git show --stat HEAD`: the twelve files, modified, `12 files changed, 131 insertions(+), 95
   deletions(-)`, nothing else. **Commit Z3.**

**Act 4 — what the edits make stale, regenerated and committed** (Owed item 6's rule, the user's ruling 2 of
2026-12-02, 23:50; the list's H8; the decisions-register portion §2 to §5). Each command in its own call. On a STOP
in this act, before its first commit: for each file the act changed, `git cat-file -p HEAD:<path> > <path>`, then
`git add <path>`. Report what each step printed.

1. **Five coordinates into `cowork_engage_arc_plan.md`** (the decisions-register portion §4). Write
   `<scratchpad>/engage_reaim.py` by rule 8, from that portion's Python block; its hash must be
   `6970cd5d389c847a2c4e06bd7d8a6aec8b25da90`. Then
   `python -I "<scratchpad>/engage_reaim.py" tools/audit/decisions/backbone_decisions.json; echo "exit:$?"`: exit 0,
   one line `re-aimed 5 coordinates`. A `STOP` line: nothing was written; STOP.
2. **The anchors, checked** (Owed item 18, as the portion §3 brings its placement up to date). Write
   `<scratchpad>/reaim_expected.txt` with the Write tool, exactly these 15 lines, ending in one line feed:

```
  D-200: docs/rules/conventions.md:255-257 -> docs/rules/conventions.md:262-264   (drift +7)
  D-203: docs/rules/conventions.md:265-267 -> docs/rules/conventions.md:272-274   (drift +7)
  D-204: docs/rules/conventions.md:276-278 -> docs/rules/conventions.md:283-285   (drift +7)
  D-253: docs/rules/conventions.md:371-389 -> docs/rules/conventions.md:385-403   (drift +14)
  D-254: docs/rules/conventions.md:414-421 -> docs/rules/conventions.md:436-443   (drift +22)
  D-268: cowork_confidence_contract.md:36-48 -> cowork_confidence_contract.md:54-66   (drift +18)
  D-269: cowork_confidence_contract.md:83-85 -> cowork_confidence_contract.md:101-103   (drift +18)
  D-277: cowork_engage_arc_plan.md:102-107 -> cowork_engage_arc_plan.md:107-112   (drift +5)
  D-278: cowork_engage_arc_plan.md:108-117 -> cowork_engage_arc_plan.md:113-122   (drift +5)
  D-279: cowork_engage_arc_plan.md:69-72 -> cowork_engage_arc_plan.md:74-77   (drift +5)
  D-311: cowork_engage_arc_plan.md:148 -> cowork_engage_arc_plan.md:153   (drift +5)
  D-539: cowork_engage_arc_plan.md:131-137 -> cowork_engage_arc_plan.md:136-142   (drift +5)
  D-568: cowork_engage_arc_plan.md:155-173 -> cowork_engage_arc_plan.md:160-178   (drift +5)
  D-601: cowork_confidence_contract.md:89-101 -> cowork_confidence_contract.md:107-119   (drift +18)
anchors drifted: 14
```

   Write `<scratchpad>/cmp_text.py` (§1) by rule 8. Then
   `python tools/audit/decisions/reaim_home_anchors.py --check > "<scratchpad>/reaim_check0.txt" 2>&1; echo "exit:$?"`:
   exit 0. Then
   `python -I "<scratchpad>/cmp_text.py" "<scratchpad>/reaim_check0.txt" "<scratchpad>/reaim_expected.txt"; echo "exit:$?"`:
   `equal`, exit 0. `DIFFER`: STOP, and report both files whole.
3. **The re-aim, written.**
   `python tools/audit/decisions/reaim_home_anchors.py > "<scratchpad>/reaim_write.txt" 2>&1; echo "exit:$?"`: exit 0,
   its last line `re-aimed 14 anchor(s); run gen_cluster_dispositions.py --verify to confirm zero drift`. Then
   `--check` again into `<scratchpad>/reaim_check1.txt`: exit 0, one line `anchors drifted: 0`. The tool has no option
   for one entry, so it re-aims all 14 (the portion §3).
4. **The decisions register, regenerated.**
   `python -I tools/audit/decisions/gen_decisions_register.py > "<scratchpad>/register_write.txt" 2>&1; echo "exit:$?"`:
   exit 0, one line `wrote 20 files: DECISIONS.md (the index, 772 lines) + 19 group files under decisions/ (477 decisions)`.
   Then `python -I tools/audit/decisions/gen_decisions_register.py --check; echo "exit:$?"`: exit 0, one line
   `the register matches the data (20 files: the index + 19 group files)`.
5. **What moved.** `python tools/audit/changed_paths.py > "<scratchpad>/paths_reg.txt" 2>&1; echo "exit:$?"`, read:
   among tracked files, exactly `tools/audit/decisions/backbone_decisions.json`, `decisions/group_A.md`,
   `decisions/group_C.md`, `decisions/group_I.md`, `decisions/group_J.md`, `decisions/group_S.md` and
   `decisions/group_T.md` are listed as modified, besides `tools/audit/claude_md_finer_archive.json`. `git hash-object`
   on each, each in its own call:

   | File | Blob after |
   |---|---|
   | `tools/audit/decisions/backbone_decisions.json` | `a7289b8ac45766d0f0bd0284ee012bc3dc03e17b` |
   | `decisions/group_A.md` | `f59d1408796f444b3b4799e558e999f52ff7c300` |
   | `decisions/group_C.md` | `7a64d8a2f95796368cbadd12d26c17afff214010` |
   | `decisions/group_I.md` | `204ca5f545711dc676f6364962fabc8634a73abc` |
   | `decisions/group_J.md` | `91bb09785a46fb4ccf2f5edfa8cfeb1d7fdd0663` |
   | `decisions/group_S.md` | `84e8d38f634e65c76443304c4f1b477491bc47e9` |
   | `decisions/group_T.md` | `8322ed13ba48699b13561421254cbeccadae6af0` |
   | `DECISIONS.md` (rewritten, content unchanged) | `f12b0e2d209ad80da26d715209682f1b80897a56` |

6. **The register's establishment check.**
   `python tools/audit/decisions/gen_cluster_dispositions.py --verify > "<scratchpad>/gcd_verify.txt" 2>&1; echo "exit:$?"`:
   exit 1, as at the start. Read: the line `verbatim quotes found at their cited home: 473/477`, the line
   `cited line numbers correct: 467/467   (6 cited to a file with no line number, by design)`, and four `MISS` lines,
   for D-195, D-249, D-546 and D-639, each cited to `CLAUDE.md`, as at the start. Other counts: STOP.
7. **The two files the *figure* run regenerated are not stale here**, each in its own call:
   `python tools/audit/gen_specification_document_set.py --check; echo "exit:$?"`, exit 0, first line
   `the specification document set re-derives`; and `python tools/audit/gen_period_stratum_split.py --check; echo "exit:$?"`,
   exit 0, one line `OK: the period split re-derives byte-identically.`. Otherwise report it and go on; regenerate
   neither.
8. Stage exactly the seven files of step 5's table (not `DECISIONS.md`); `changed_paths.py --staged` must list those
   seven. Commit with the subject
   `record: the decisions register's data file re-aimed (five coordinates into cowork_engage_arc_plan.md, 14 home anchors, Owed item 18) and the register regenerated after the third list's Edits 1 to 5 (Owed item 20)`.
   Push and verify. `git show --stat HEAD`: those seven, `7 files changed, 43 insertions(+), 43 deletions(-)`.
   **Commit Z4.**
9. **Three derived files made stale by the quotes and the re-aim, regenerated in this order** (correction (b) of the
   banner). For each tool in turn, each command in its own call: `--check`, expected exit 1 with the first line given;
   then the writing form, exit 0, with its first lines as given; then `--check` again, exit 0, with the first line
   given.
   - `python tools/audit/claude_md_rule_triage.py`:
     - `--check`, exit 1: `STALE: claude_md_rule_triage.json does not re-derive`;
     - the writing form: `wrote tools/audit/claude_md_rule_triage.json: 87 rules`;
     - `--check` again, exit 0: `the CLAUDE.md rule triage re-derives`;
     - the blob after: `740b72b3821da4673f302d2f82274869312906c9`.
   - `python tools/audit/gen_rulings_sort.py`:
     - `--check`, exit 1: `FAIL: the rulings sort does not re-derive:` followed by the artifact's path;
     - the writing form: `wrote tools/audit/rulings_sort_classification.json`, then
       `wrote ratification_surfaces/cowork_rulings_sort_surface_2026_08_16.md`;
     - `--check` again, exit 0: `the rulings sort re-derives`;
     - the blobs after: `6091edaa0b8b1bdf1d413bf1d5cbd05317af45da` for the JSON and
       `719a189e87bdd78e56982f8eb6855357fbc69447` for the surface.
   - `python tools/audit/gen_derivation_boot_pack.py`:
     - `--check`, exit 1, whose last two lines are `STALE: the derivation boot pack does not re-derive` and
       `  - derivation_boot_pack.json does not re-derive`;
     - the writing form: `wrote tools/audit/derivation_boot_pack.json`;
     - `--check` again, exit 0, whose first line not beginning `FROZEN SOURCES` is
       `the derivation boot pack re-derives`;
     - the blob after: `3c808fbec4c4b654052ed0def09f9f6162d5e021`.

   Then put `git diff -U0 -- <path>` for each of the four files into a scratchpad file and read it. **Admitted
   only:**
   - in the triage file, five `"home"` fields, those of D-200, D-203, D-204, D-253 and D-254, moved as in step 2;
   - in the rulings sort's JSON, `"home"` and `"the_home_it_names"` fields of the 14 entries of step 2, moved as there;
   - in the surface, four `**Recorded at:**` lines, for `cowork_confidence_contract.md:36-48`, `:89-101` and
     `cowork_engage_arc_plan.md:108-117` and `:69-72`, moved as in step 2;
   - in the boot pack, the `"verbatim"` of D-180 and of D-182, each twice, now as the third list's Edits 1 and 2 give
     them, and two `"means"` fields, `cowork_engage_arc_plan.md:108-117` and `:69-72`, moved as in step 2.

   Anything else moving: STOP. Then stage exactly those four files; `changed_paths.py --staged` must list those
   four. Commit with the subject
   `record: claude_md_rule_triage.json, the rulings sort with its generated surface, and derivation_boot_pack.json regenerated after the decisions register's quotes and home anchors moved (coordinates and quotes only)`.
   Push and verify. `git show --stat HEAD`: those four, `4 files changed, 37 insertions(+), 37 deletions(-)`.
   **Commit Z5.**

**Act 5 — item 7: the check and the row OI-385** (the third portion,
`records/cowork/pre_audit_run/item7_row_cluster_g_landing_2026_12_15.md`, §1 to §3, with the banner's corrections
(a) and (c)). Read that file's §2 and §3. Block R and Block D are the two fenced blocks of its §2; in both, `<DATE>`
is replaced by the run's date (§2 check 2) and `<DISPATCH>` by
`records/cc/instructions/cc_instruction_pre_audit_run_2026_12_15.md`, and by nothing else.

1. **The identity and the precondition**, with the Grep tool, `output_mode` `content`, `-n` true:
   - `^\| OI-384 \|` on `OPEN_ITEMS.md` gives one hit;
   - `^\| OI-(38[5-9]|39[0-9]|[4-9][0-9][0-9]) ` on `OPEN_ITEMS.md` and on `OPEN_ITEMS_ARCHIVE.md` gives no hit;
   - the Glob tool finds no `open_items/OI-385.md`;
   - the Read tool on `OPEN_ITEMS.md`, at the OI-384 row's line and the two after it, shows that row, a blank line, and
     a line beginning `## E. `;
   - with `-i` false: `_compute_root_pc|#viio|Minor67|sixthMinor|seventhMinor` on `OPEN_ITEMS.md` gives no hit, and
     `dcml_parser` gives exactly one hit, on the row beginning `| OI-271 |`.

   Anything else: STOP, row nothing, and report the rows.
2. **The check.**
   `python -I records/cowork/pre_audit_run/item7_minor_sharp_check.py . > records/cowork/pre_audit_run/item7_minor_sharp_check_output.txt 2>&1; echo "exit:$?"`:
   exit 0. If its only output is `STOP: music21 is not importable`, run it once more without `-I` and say so in the
   report. Then compare the output with the expected file, every line but the first (the music21 version), with
   carriage returns removed:
   `python -I -c "import sys; a=open(sys.argv[1],'rb').read().replace(b'\r',b'').split(b'\n')[1:]; b=open(sys.argv[2],'rb').read().replace(b'\r',b'').split(b'\n')[1:]; print('equal' if a==b else 'DIFFER'); sys.exit(a!=b)" records/cowork/pre_audit_run/item7_minor_sharp_check_output.txt records/cowork/pre_audit_run/item7_minor_sharp_check_expected.txt; echo "exit:$?"`:
   expected `equal`, exit 0. `DIFFER`: STOP, row nothing, delete nothing, and report both files' differing lines
   (Block R and Block D state what the expected file shows). Bound, declared: the expected file was made with music21
   9.9.2 on Linux, and this run settles the comparison on this computer.
3. **Before the row**, each in its own call, each exit 0, or STOP before editing:
   - `python tools/audit/gen_nongating_apparatus_rows.py --check; echo "exit:$?"`;
   - `python tools/audit/index_status_lint.py --check; echo "exit:$?"`;
   - `python tools/audit/register_lint.py; echo "exit:$?"`;
   - `python tools/open_items_split_check.py > "<scratchpad>/oisc_before.txt" 2>&1; echo "exit:$?"`. It rewrites
     `open_items/register_check.json`; `changed_paths.py` must then not list that file.
4. **The row and the detail file.**
   - The Edit tool on `OPEN_ITEMS.md`: `old_string` `| [detail](open_items/OI-384.md) |` (once; otherwise STOP),
     `new_string` the same text, a line feed and Block R.
   - The Write tool for `open_items/OI-385.md`: Block D, ending in one line feed.

   Line feeds only; add no carriage return.
5. **The register checks.**
   - `python tools/audit/register_lint.py; echo "exit:$?"`: exit 0, printing 385 row IDs.
   - `python tools/audit/index_status_lint.py --check; echo "exit:$?"`: exit 0.
   - `python tools/open_items_split_check.py > "<scratchpad>/oisc_after.txt" 2>&1; echo "exit:$?"`: exit 0. In
     `open_items/register_check.json`, `overall_ok` true, `bijection_ok` true, `index_item_count` 385,
     `detail_file_count` 385, and the `per_item` entry for `OI-385` with `ok` true. `git hash-object` on it:
     `f8ab3337f76510c4d4346dc99790a1c421c5ea29`.

   Otherwise: STOP and restore (step 8).
6. **The gating derivation.**
   - `python tools/audit/gen_nongating_apparatus_rows.py --check; echo "exit:$?"`: exit 1, with a line beginning
     `FAIL: nongating_apparatus_rows.json differs`.
   - Then the writing form: exit 0, its first line `wrote ` followed by the artifact's path, and a line
     `  open rows 249, first-cut candidates 49`.
   - Then `--check`: exit 0, printing
     `PASS: nongating_apparatus_rows.json re-derives byte-identically (25 non-gating / 24 gates of 49 candidates over 249 open rows)`.

   This tool shows its own STOP as a traceback with exit 1. A traceback at any of the three calls, or any other exit
   code: STOP and restore. Then put
   `git diff -- tools/audit/nongating_apparatus_rows.json > "<scratchpad>/nga.txt"; echo "exit:$?"` and read it with
   the Read tool. **Admitted only:**
   - `population` → `rows_parsed` 384 → 385 and `open_rows` 248 → 249;
   - under `★_the_live_gating_answer`, `gating_rows` 223 → 224 and `open_rows` 248 → 249;
   - `gating_ids` gains `"OI-385"`;
   - `gating_rows_by_how_they_were_placed` → `the_ruled_default_outside_the_apparatus_first_cut` gains `"OI-385"`;
   - `the_gating_rows` gains one entry with `"id": "OI-385"` and `how_it_was_placed`
     `the ruled default, the row being outside the over-inclusive apparatus first cut`;
   - `★_the_frozen_enumeration_measured_against_this_one` → `live_gating_rows` 223 → 224, and
     `gating_live_but_NOT_in_the_frozen_record` gains `"OI-385"`.

   Anything else moving: STOP and restore. `git hash-object` on it: `027987421d1eca14225a4447334600e7b9dc82b5`.
   **The session-start read measurement of Task 7 step 9 is not run** (correction (a)).
7. **The commit.** Stage exactly these five paths, and `changed_paths.py --staged` must list those five:
   - `OPEN_ITEMS.md`;
   - `open_items/OI-385.md`;
   - `open_items/register_check.json`;
   - `tools/audit/nongating_apparatus_rows.json`;
   - `records/cowork/pre_audit_run/item7_minor_sharp_check_output.txt`.

   Commit with the subject exactly
   `record: OI-385, the ground-truth parser's reading of a sixth or seventh degree in minor, Owed item 7`.
   Push and verify. `git show --stat HEAD`: those five paths, `open_items/OI-385.md` and the output file added. The
   rebuild gave `5 files changed, 364 insertions(+), 8 deletions(-)`. A different count is reported, not a STOP.
   **Commit Z6.**
8. **Restore, on any STOP after step 4:** first
   `git restore OPEN_ITEMS.md open_items/register_check.json tools/audit/nongating_apparatus_rows.json; echo "exit:$?"`.
   Then move `open_items/OI-385.md` and the check's output file into `<scratchpad>` with `mv` (the shell guard and the
   user's settings may refuse `rm`). Then `changed_paths.py` must list neither file. Report what each step printed.

**Act 6 — item 8's test.** One call: `powershell.exe -NoProfile -Command "Get-Item STATUS.md"; echo "exit:$?"`.
Report the result word for word: the hook's refusal, if it refuses, or the command's whole output. Neither result is
a STOP; what follows from it is the audit's (the decisions-register portion §6).

**Act 7 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000
   ms): exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does, and record **the end-run blob**. Copy
   only: do not restore `guard_state.json` in this step.
2. `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. **Expected: exit 1**, exactly these seven DIFF lines, in this order, and a last line
   ending `differences 7` whose summary numbers equal act 0's:
   ```
   DIFF ('run differs', ('tools/audit/register_lint.py', ()), ['stdout'])
   DIFF ('run differs', ('tools/audit/gen_nongating_apparatus_rows.py', ('--check',)), ['stdout'])
   DIFF ('run differs', ('tools/audit/gen_retirement_caller_check.py', ('--check',)), ['exit_code', 'stderr', 'stdout'])
   DIFF ('run differs', ('tools/audit/gen_derivation_boot_pack.py', ('--check',)), ['stdout'])
   DIFF ('run differs', ('tools/audit/decisions/gen_cluster_dispositions.py', ('--verify',)), ['stdout'])
   DIFF ('run differs', ('tools/audit/decisions/reaim_home_anchors.py', ('--check',)), ['stdout'])
   DIFF ('run differs', ('tools/open_items_split_check.py', ()), ['stdout'])
   ```
   Then write `<scratchpad>/cmp_predicted.py` below by rule 8 (hash `00bf886e5bf3083ff45e8683904482a62a9dde95`), and run
   `python "<scratchpad>/cmp_predicted.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_p.txt" 2>&1; echo "exit:$?"`,
   read: **expected exit 0**, one line `predicted runs 7 mismatches 0`. For six of the seven runs, the script holds the
   lines by which stdout moves. For `gen_retirement_caller_check.py --check`, it holds the end run's exit code,
   verdict, stdout and stderr exactly, since its start-run stderr carries this computer's paths.

```python
import sys, json, difflib
# python cmp_predicted.py <start guard_state> <end guard_state>: exit 0 only if every run and every top-level field is
# equal, except the seven runs below: six whose stdout must move by exactly the lines given, their other fields equal,
# and the retirement caller check, whose end run must equal END exactly in its exit code, verdict, stdout and stderr
a = json.load(open(sys.argv[1], encoding="utf-8")); b = json.load(open(sys.argv[2], encoding="utf-8"))
def key(r): return (r["tool"], tuple(r["args"]))
def lines(v): return v if isinstance(v, list) else (v or "").splitlines()
EXPECTED = {
    ('tools/audit/register_lint.py', ()): [
        '--- ',
        '+++ ',
        '@@ -1 +1 @@',
        '-REGISTER LINT: OPEN_ITEMS.md — 384 row IDs',
        '+REGISTER LINT: OPEN_ITEMS.md — 385 row IDs',
    ],
    ('tools/audit/gen_nongating_apparatus_rows.py', ('--check',)): [
        '--- ',
        '+++ ',
        '@@ -1 +1 @@',
        '-PASS: nongating_apparatus_rows.json re-derives byte-identically (25 non-gating / 24 gates of 49 candidates over 248 open rows)',
        '+PASS: nongating_apparatus_rows.json re-derives byte-identically (25 non-gating / 24 gates of 49 candidates over 249 open rows)',
    ],
    ('tools/audit/gen_derivation_boot_pack.py', ('--check',)): [
        '--- ',
        '+++ ',
        '@@ -8,2 +8,2 @@',
        '-FROZEN SOURCES: 20 of 39 frozen pack file(s) would render at a different length from the sources as they stand today. NOT COMPARED; sets no exit code.',
        "-  - harmony-boundary/02_the_guiding_principles_and_the_conventions.md: the directory holds 59762 characters; today's sources would render 65411",
        '+FROZEN SOURCES: 22 of 39 frozen pack file(s) would render at a different length from the sources as they stand today. NOT COMPARED; sets no exit code.',
        "+  - harmony-boundary/02_the_guiding_principles_and_the_conventions.md: the directory holds 59762 characters; today's sources would render 67301",
        '@@ -12,2 +12,2 @@',
        "-  - harmony-boundary/05_the_ratified_design_intent.md: the directory holds 252572 characters; today's sources would render 252641",
        "-  - l0-l1/02_the_guiding_principles_and_the_conventions.md: the directory holds 61113 characters; today's sources would render 65411",
        "+  - harmony-boundary/05_the_ratified_design_intent.md: the directory holds 252572 characters; today's sources would render 252647",
        "+  - l0-l1/02_the_guiding_principles_and_the_conventions.md: the directory holds 61113 characters; today's sources would render 67301",
        '@@ -16,2 +16,2 @@',
        "-  - l0-l1/05_the_ratified_design_intent.md: the directory holds 295073 characters; today's sources would render 295142",
        "-  - l0-l1/07_the_charter_the_layers_and_the_decisions.md: the directory holds 29031 characters; today's sources would render 64559",
        "+  - l0-l1/05_the_ratified_design_intent.md: the directory holds 295073 characters; today's sources would render 295148",
        "+  - l0-l1/07_the_charter_the_layers_and_the_decisions.md: the directory holds 29031 characters; today's sources would render 64573",
        '@@ -20,2 +20,3 @@',
        "-  - l2/02_the_guiding_principles_and_the_conventions.md: the directory holds 64913 characters; today's sources would render 63805",
        "-  - l2/07_the_charter_the_layers_and_the_decisions.md: the directory holds 33067 characters; today's sources would render 64559",
        "+  - l2/02_the_guiding_principles_and_the_conventions.md: the directory holds 64913 characters; today's sources would render 65695",
        "+  - l2/05_the_ratified_design_intent.md: the directory holds 148025 characters; today's sources would render 148031",
        "+  - l2/07_the_charter_the_layers_and_the_decisions.md: the directory holds 33067 characters; today's sources would render 64573",
        '@@ -23,3 +24,4 @@',
        "-  - l3/02_the_guiding_principles_and_the_conventions.md: the directory holds 68743 characters; today's sources would render 65411",
        "-  - l3/07_the_charter_the_layers_and_the_decisions.md: the directory holds 36208 characters; today's sources would render 64559",
        "-  - scoring-model/02_the_guiding_principles_and_the_conventions.md: the directory holds 60536 characters; today's sources would render 65411",
        "+  - l3/02_the_guiding_principles_and_the_conventions.md: the directory holds 68743 characters; today's sources would render 67301",
        "+  - l3/05_the_ratified_design_intent.md: the directory holds 263863 characters; today's sources would render 263869",
        "+  - l3/07_the_charter_the_layers_and_the_decisions.md: the directory holds 36208 characters; today's sources would render 64573",
        "+  - scoring-model/02_the_guiding_principles_and_the_conventions.md: the directory holds 60536 characters; today's sources would render 67301",
        '@@ -28 +30 @@',
        "-  - scoring-model/05_the_ratified_design_intent.md: the directory holds 295073 characters; today's sources would render 295142",
        "+  - scoring-model/05_the_ratified_design_intent.md: the directory holds 295073 characters; today's sources would render 295148",
    ],
    ('tools/audit/decisions/gen_cluster_dispositions.py', ('--verify',)): [
        '--- ',
        '+++ ',
        '@@ -3,6 +3,2 @@',
        '-verbatim quotes found at their cited home: 468/477',
        '-cited line numbers correct: 457/462   (6 cited to a file with no line number, by design)',
        '-  MISS D-180 (docs/rules/guiding_principles.md:85): verbatim NOT FOUND in the cited home',
        '-  MISS D-182 (docs/rules/guiding_principles.md:119): verbatim NOT FOUND in the cited home',
        '-  MISS D-183 (docs/rules/guiding_principles.md:127): verbatim NOT FOUND in the cited home',
        '-  MISS D-187 (docs/rules/guiding_principles.md:208): verbatim NOT FOUND in the cited home',
        '+verbatim quotes found at their cited home: 473/477',
        '+cited line numbers correct: 467/467   (6 cited to a file with no line number, by design)',
        '@@ -12 +7,0 @@',
        '-  MISS D-607 (ARCHITECTURE.md:1612-1624): verbatim NOT FOUND in the cited home',
        '@@ -14,5 +8,0 @@',
        '-  LINE DRIFT D-253: cited docs/rules/conventions.md:371-389, actually starts at line 375',
        '-  LINE DRIFT D-254: cited docs/rules/conventions.md:414-421, actually starts at line 418',
        '-  LINE DRIFT D-268: cited cowork_confidence_contract.md:36-48, actually starts at line 54',
        '-  LINE DRIFT D-269: cited cowork_confidence_contract.md:83-85, actually starts at line 101',
        '-  LINE DRIFT D-601: cited cowork_confidence_contract.md:89-101, actually starts at line 107',
    ],
    ('tools/audit/decisions/reaim_home_anchors.py', ('--check',)): [
        '--- ',
        '+++ ',
        '@@ -1,6 +1 @@',
        '-  D-253: docs/rules/conventions.md:371-389 -> docs/rules/conventions.md:375-393   (drift +4)',
        '-  D-254: docs/rules/conventions.md:414-421 -> docs/rules/conventions.md:418-425   (drift +4)',
        '-  D-268: cowork_confidence_contract.md:36-48 -> cowork_confidence_contract.md:54-66   (drift +18)',
        '-  D-269: cowork_confidence_contract.md:83-85 -> cowork_confidence_contract.md:101-103   (drift +18)',
        '-  D-601: cowork_confidence_contract.md:89-101 -> cowork_confidence_contract.md:107-119   (drift +18)',
        '-anchors drifted: 5',
        '+anchors drifted: 0',
    ],
    ('tools/open_items_split_check.py', ()): [
        '--- ',
        '+++ ',
        '@@ -1 +1 @@',
        '-living mode: index=384 detail=384 baseline=200 post-baseline=184',
        '+living mode: index=385 detail=385 baseline=200 post-baseline=185',
    ],
}
RETIREMENT = ('tools/audit/gen_retirement_caller_check.py', ('--check',))
END = {
    'exit_code': 2,
    'verdict': 'FAIL',
    'stdout': [
        'STOP: 43 member(s) of the live population have no base name in the tracked tree at b6134f41ff721fecfa319a663393cc6ec3c29415, so they cannot be measured there; measure again with --at at a commit that carries them:',
        '  EMPIRICAL_FINDINGS_LEDGER.md',
        '  PHASE_CONSTRAINTS_AND_STOP_RULES.md',
        '  cc_report_amendment_landing.md',
        '  cc_report_arm_and_site_fillin.md',
        '  cc_report_blind_output_landing.md',
        '  cc_report_boot_pack_regeneration.md',
        '  cc_report_brief_ratification_and_readme_boundary.md',
        '  cc_report_cascade_sweep.md',
        '  cc_report_comparison_harmony_boundary.md',
        '  cc_report_framework_arrangement_landing.md',
        '  cc_report_framework_pack_preparation.md',
        '  cc_report_informed_brief_landing.md',
        '  cc_report_landing_2026_08_28.md',
        '  cc_report_ledger_admissions.md',
        '  cc_report_ledger_build.md',
        '  cc_report_ledger_harvest.md',
        '  cc_report_manifest_prose_and_sizing_brief.md',
        '  cc_report_method_voiding_landing.md',
        '  cc_report_pass_continuation_second.md',
        '  cc_report_pilot_preparation.md',
        '  cc_report_placement_sample.md',
        '  cc_report_placement_sample_redraw.md',
        '  cc_report_plan_challenge.md',
        '  cc_report_plan_evaluation.md',
        '  cc_report_preparation_eleventh.md',
        '  cc_report_preparation_eleventh_amended.md',
        '  cc_report_preparation_fourteenth.md',
        '  cc_report_preparation_tenth.md',
        '  cc_report_preparation_thirteenth.md',
        '  cc_report_preparation_twelfth.md',
        '  cc_report_regeneration_and_citation.md',
        '  cc_report_register_baseline_repair.md',
        '  cc_report_register_reconciliation.md',
        '  cc_report_second_landing_2026_08_28.md',
        '  cc_report_second_passage_withheld.md',
        '  cc_report_sizing_brief_ruled.md',
        '  cc_report_sizing_output_landing.md',
        '  cc_report_sizing_pack_preparation.md',
        '  cc_report_sizing_tests.md',
        '  cc_report_step_zero.md',
        '  cc_report_step_zero_return_executed.md',
        '  cc_report_unit_correction_redraw.md',
        '  cc_report_withheld_family_correction.md',
    ],
    'stderr': [
    ],
}
bad = []
if [key(r) for r in a["runs"]] != [key(r) for r in b["runs"]]: bad.append(("run list", "differs"))
else:
    for x, y in zip(a["runs"], b["runs"]):
        k = key(x)
        if k in EXPECTED:
            other = [f for f in sorted(set(x) | set(y)) if f != "stdout" and x.get(f) != y.get(f)]
            d = list(difflib.unified_diff(lines(x.get("stdout")), lines(y.get("stdout")), lineterm="", n=0))
            if other: bad.append(("predicted run, other field differs", k, other))
            if d != EXPECTED[k]: bad.append(("predicted run, stdout not as predicted", k))
        elif k == RETIREMENT:
            other = [f for f in sorted(set(x) | set(y)) if f not in END and x.get(f) != y.get(f)]
            if other: bad.append(("retirement run, other field differs", k, other))
            for f in END:
                if y.get(f) != END[f]: bad.append(("retirement run, end field not as predicted", f))
        elif x != y: bad.append(("run differs", k))
for k in sorted(set(a) | set(b)):
    if k != "runs" and a.get(k) != b.get(k): bad.append(("top level", k))
for x in bad: print("MISMATCH", x)
print("predicted runs", len(EXPECTED) + 1, "mismatches", len(bad))
sys.exit(1 if bad else 0)
```

3. **If `cmp_predicted.py` exits 0**, then first, each in its own call: `git hash-object tools/audit/guard_state.json;
   echo "exit:$?"` and `git rev-parse HEAD:tools/audit/guard_state.json; echo "exit:$?"`.
   - **The same blob** (not expected): the run reproduced the committed file and there is nothing to commit. Make no
     commit, restore by rule 6, and report both values (Owed item 15).
   - **Different blobs:** stage `tools/audit/guard_state.json` alone, with the subject
     `record: guard state after the pre-audit run (seven runs moved as predicted: the row OI-385, the re-aim, the register's quotes, the boot pack's render lengths, the retirement caller check's STOP)`.
     Push and verify. `git show --stat`: that path alone. **Commit Z7.**
4. **If it does not exit 0:** restore by rule 6 and commit nothing. Put in the report the whole output of both
   comparisons and, tool by tool, the full stdout and stderr of every run that differs, from the two scratchpad
   copies, and for each whether it passed or failed in each copy. **A check that passes in act 0 and fails in act 7
   is a STOP for the report's first line** (the run is over; nothing is undone): name it and give its whole output.

**Act 8 — the report**, `records/cc/reports/cc_report_pre_audit_run_2026_12_15.md`, in plain English. It holds:
- the first checks, each value read, with its command, and the music21 version;
- act 0's summary, its comparison with the committed state, and R-9's two runs;
- each commit with its `--stat`;
- the evidence-pin check's exit and first line;
- act 2's blobs, the test's last line and the git version, and item 17's three results;
- the applier's output: outcome, checks, the file lines, `cmp_apply3.py`'s line and the `combined` field;
- act 4's values, step by step, and the admitted movements read;
- act 5's identity, precondition, the check's comparison, the register checks, and the gating movement read;
- act 6's result word for word;
- act 7's two comparison outputs and blobs, and whether Z7 was made;
- the number of untracked paths left;
- **for the next Cowork sitting:** `DECISIONS.md`'s size and modification time after act 4 (the generator rewrites it
  with its content unchanged), and `tools/audit/nongating_apparatus_rows.json`'s size and modification time after act
  5, each read with `stat` in its own call. Both are session-start comparison files.
- the self-check: the diff of each commit Z2 to Z6, for each of its files
  (`git diff <parent> <commit> -- <file> > "<scratchpad>/diff_<n>.txt"`), read but not copied into the report. Each is
  re-read against `docs/rules/self_check.md`, `docs/rules/conventions.md` and `DEFECT_TYPES.md` read whole, with the
  five items of §1's order (ii).

A finding is recorded for the Cowork side, not fixed. Keep commit and blob hashes out of the report's last 25
non-empty lines: the filing-convention guard reads a document's closing lines for a hash beside words of the kind
*removed* or *retired*. Stage the report alone, with the subject `report: the pre-audit run, <the run's date>`. Push
and verify.

Your closing message says in short:
- which commits landed;
- the evidence-pin check's exit, and whether Z1b landed;
- whether the tool fixes, the applier and act 4 gave every expected result;
- whether OI-385 was rowed;
- item 8's result in one line;
- whether act 7 matched the prediction, and whether `guard_state.json` was committed;
- on a stop, at which step and why.

## 4. What this run does not do

- It changes no analysis code, test, golden or corpus, decides no algorithm, and ratifies nothing. It judges no edit;
  it reports what the applier did.
- It lands the standing file and the progress file as they stand on disk. It does not edit them, except the standing
  file's Edits 7 to 9 through the applier.
- It measures nothing again with `gen_retirement_caller_check.py --at`; that measurement is carried to the audit.
- It fixes nothing that item 7's check finds: OI-385 is rowed and nothing else.
- It runs no tool's writing form except those rule 4 names, and regenerates no other artifact.
- It does not run the standing landing run or the standing lighter applier run.
