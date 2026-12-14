# CC instruction — the Cowork side's files of chapter 6's voice-leading portion landed and pushed, 2026-12-14: no edit applied, guard runs at start and end

> Written 2026-12-14 by the Cowork session started 14:38 on `records/cowork/progress.md`, model `claude-opus-5-5`,
> **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a mechanical run whose results are predicted below
> wherever they have an expected value, so a stronger model would add nothing (R8 of the working-method redesign; the
> rulings log, 2026-12-09, 22:42). It carries out the user's instruction of 2026-12-14, 14:38 (*"time to let cc commit
> and push"*): it lands the files of this step that are not in git, and pushes. It follows, act for act, the checked
> dispatch `records/cc/instructions/cc_instruction_chapter6_portion2_application_2026_12_13.md`, whose run landed
> (commits `8052ee558f`, `c89e22d009` and the report `19188cb578`), **without its act 2**: no edit list is applied here.
> The MP-3 edit list `records/cowork/edit_lists/edit_list_axis_mp3_picker_threshold_2026_12_14.md` is landed as a file
> only; it is applied by the next gathered specification-edit run, not by this one.
>
> **Checked before handover** by the writing session: every blob in §2 was computed on the user's computer from the
> files as they stand, after the last of them was written; `gen_evidence_pin_membership.py --check` exited 0 on the
> user's computer with the rulings log as it stands on disk, its first line `the evidence pin's class membership
> re-derives`; `size_cap_check.py` and `upstream_push_disabled_check.py` exited 0 there; `cmp_guard.py` below is byte for
> byte the script of the dispatch named above, its hash `ee0d0089…` recomputed by the writing session.
> **Not checked by a fresh reader**: it is the checked dispatch above less one act, with a new table. The Cowork side
> writes this file, never runs it, and does not touch it or any file it names while it runs.
> **Algorithm:** none. This run lands files as they stand and decides nothing. No code changes. **If any expected result
> does not appear, stop at that step and report it, unless the step itself says what to do instead** (§2 check 6, act 1
> step 3, act 3 step 4). On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start, keeps a copy of its result, and restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's files of this step in one commit (49 paths, this file among them), pushes it, then
   checks the evidence pin, which reads the rulings log, and commits its artifact only if the check finds it moved.
3. **Act 3.** Runs the guard runner again and compares it with act 0's copy. Equal: commits `guard_state.json` only if
   it differs from the committed one. Not equal: restores it, regenerates nothing, and reports the differences. (There
   is no act 2; the numbering follows the dispatch named above.)
4. **Act 4.** Writes the report and lands it.

**What the landing can make stale** [reading]: every path landed is a record file; no tool reads the specification text
for its result except through the rulings log, which the evidence-pin check covers. No commit has changed
`tools/audit/guard_state.json` since `864f9863be` (2026-12-12), and the run of the dispatch named above found act 3
equal to act 0 [checked: the blob at the current commit equals the blob on disk, `54c3099978…`, by the writing
session]. **Expected: act 3 equals act 0.** Earlier instructions predicted a possible difference in the stderr of
`tools/audit/gen_retirement_caller_check.py --check` (the case of the drive letter in its traceback's file paths,
`c:\\s\\MS` against `C:\\s\\MS`); if it appears, it is handled as act 3 step 4 says.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities (no `git grep` either, and
   no `cat` of a scratchpad file: the repository's shell hook refuses it). Use `python tools/audit/changed_paths.py`
   instead of `git status`.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Never run a tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Run no tool in writing form except the guard runner and
   `tools/audit/gen_evidence_pin_membership.py` only where act 1 step 3 says so. Edit no tool and no file this run lands.
5. Every push is `git push origin master; echo "exit:$?"`, verified by reading `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` with the Read tool: both must hold the new commit.
6. **Restoring `guard_state.json`**, wherever an act says so, is two calls:
   `git cat-file -p HEAD:tools/audit/guard_state.json > tools/audit/guard_state.json; echo "exit:$?"`, then
   `git add tools/audit/guard_state.json; echo "exit:$?"`. Confirm with the Grep tool that it has no line ending in a
   carriage return, and with `changed_paths.py` that it is not listed. Never `git restore` it.
7. Never stage `tools/audit/claude_md_finer_archive.json`, `tools/audit/changed_paths_establishment.json`, the
   untracked `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`, the
   untracked `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`, anything under a `__pycache__/` folder,
   or anything under `scratch_artifacts/`.

**Four orders from `cowork_audit_protocol.md`, carried because this run does not read it:** (i) this file is pinned
with `git hash-object -w` (§2 check 4) and read from that pin if read again; (ii) the report's self-check covers all
five items: the guiding principles touched and conformance; the conventions (American English, no self-invented
labels, music-theory words in their musical sense only); every number cited to its object; the file-tools rule; the
uncertainty of each comparison (#24; every comparison here is an exact equality); (iii) every number in the report is
read at its object in this session with the command named, never copied from this file; (iv) this file's banner
records its check (above).

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. `CLAUDE.md` is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `19188cb578e728170ba0539a6889aa0c4c3c6573` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_landing_chapter6_portion3_records_2026_12_14.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The two standing checks** (R10 and R9; the rulings log, 2026-12-09, 08:09 and 08:05), each in its own call:
   `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`. Each must exit 0; otherwise STOP and report
   its whole output.
6. **The session-start values** (ruling 2 of 2026-11-27): for `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call: `git rev-parse 19188cb578:<path>` and
   `git hash-object <path>` must print the same blob; `git cat-file -s <that blob>` gives its size; the Grep tool, in
   count mode, with the pattern `\r$` on the file gives the lines ending in a carriage return; the size plus that count
   must equal 12041, 122453 and 178409 respectively. All holding: none is read. Otherwise read the one that differs in
   full and report it; not a STOP. Declare that this route does not read modification times.
7. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list (it may list the folder
   `records/cowork/measurement_design_ch6/` by its untracked files or as one entry; its 39 untracked files are hashed
   one by one; its tracked files, those of the first two portions, are not in this table and must not be listed as
   modified).

   | Path | Blob on disk | Status |
   |---|---|---|
   | `cowork_derived_specification_measurement_design_2026_12_09.md` (the measurement-design specification) | `fca4139a3de9b75efc4440361aa4b406fd8a1bc3` | modified |
   | `reading_pass/academia_question_queue.md` | `37c07c4fdd2643e69983aec84ef4522eda007d68` | modified |
   | `reading_pass/research_sorting.md` | `7b16cce4a40c05a7bef56d0c5a3c4f67048113b6` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `07e44436d560eaf942899e17eea699dbb2d44dc0` | modified |
   | `records/cowork/progress.md` | `7b3da816922ab32c31c09e2bbe2a93f5186caff5` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `4d2f5e05e128d205d39e0b4ce72c2c83dac37797` | modified |
   | `ratification_surfaces/cowork_five_working_method_proposals_check_2026_12_14.md` | `53be86b8af3b10e9628ccccd6709d16c0240d2c0` | untracked |
   | `ratification_surfaces/cowork_measurement_design_chapter6_portion3_ratification_surface_2026_12_14.md` | `3e1e9335403ba6166c00df45554da07445ce6f6e` | untracked |
   | `records/cowork/edit_lists/edit_list_axis_mp3_picker_threshold_2026_12_14.md` | `0465f1af897c0debd2c4549f9874182200395c7a` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_eighth_reader_changes_diff_2026_12_14.txt` | `619ed5f0b31fb5689ef912aef2a17befdc2e69b1` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_eighth_reader_findings_2026_12_14.md` | `4d5bdc9927f59c550c2749009591b0a645e6035a` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_eighth_reader_findings_answers_2026_12_14.md` | `864d568cb4c9ce29cbd138cbb55454a5935b592f` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_fifth_reader_changes_diff_2026_12_14.txt` | `298a26e60e824f12c0fb30e6e9ba6e23903c310b` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_fifth_reader_findings_2026_12_14.md` | `981932f6bb03a745b08e5b721ec48cabdc34d823` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_fifth_reader_findings_answers_2026_12_14.md` | `b42b6d573aee248ad0044b3253a416a0d2d9d918` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_fourth_reader_changes_diff_2026_12_14.txt` | `e20907441ea91334abd8454a6a7c3d788fc085a4` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_fourth_reader_findings_2026_12_14.md` | `2938fcbf863cb04363b6ff9df40608c44b130201` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_fourth_reader_findings_answers_2026_12_14.md` | `468d961d458bf75511c40e76bdf3632d8a030283` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_last_reader_changes_diff_2026_12_14.txt` | `af65bbd731c678fb867b9526e13c04ba4be7458f` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_last_reader_findings_2026_12_14.md` | `ae9c7f1dfdbedd28987dbede8a7f4dbf8f90a2ce` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_last_reader_findings_answers_2026_12_14.md` | `a2219c1e575fa35b1e0577d4e409b3c41593678a` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_lookups_picker_and_schema_history_2026_12_14.md` | `fb185605dce471f3a8ce8638b35b23a919ed634f` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_ninth_reader_changes_diff_2026_12_14.txt` | `eb7fb552af8407a06b8fc4d17474096a51e2b41f` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_ninth_reader_findings_2026_12_14.md` | `4ad10c86e3e3ae44d3f28698d8a2d68b6310cdfd` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_ninth_reader_findings_answers_2026_12_14.md` | `503398619c556d45c324024e666d5557a648ca6b` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_ninth_reader_relayed_command_output_2026_12_14.txt` | `823ed7c340b7860946da61bdda31d04c638e30f8` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_reader_findings_2026_12_14.md` | `ce76ae6099ea29cbfc6b25b03d3d8e863e379c60` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_reader_findings_answers_2026_12_14.md` | `c6963dafc5407f82874c9c173ea30bc4baf6fe2a` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_second_reader_changes_diff_2026_12_14.txt` | `5a511b440bf4693b17902268dc9aa9dcf70136fa` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_second_reader_findings_2026_12_14.md` | `d646ecc5910018cc493c4328442cea7650f5972a` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_second_reader_findings_answers_2026_12_14.md` | `85430008d4e1c7f923677002ff6a3fc20d5c3a92` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_seventh_reader_changes_diff_2026_12_14.txt` | `d460ceb7000e3d5bbc3b70de79c0f473a7aced1c` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_seventh_reader_findings_2026_12_14.md` | `b8d86cf864c369b802f8f862ec6ebb56f4a646e0` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_seventh_reader_findings_answers_2026_12_14.md` | `a29f31759c0906d66b4d6a208d77e9811d25a257` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_sixth_reader_changes_diff_2026_12_14.txt` | `35292393e88374a98d10664007fede44e863455d` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_sixth_reader_findings_2026_12_14.md` | `ab95d907e1d449f696fdcf1aec0db82aa6be0a8b` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_sixth_reader_findings_answers_2026_12_14.md` | `d983354325adeade2ff5defd809313692b462661` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_surface_reader_findings_2026_12_14.md` | `34d24eca278cf2e7aab61c67bdcf4ee58bc26bbe` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_third_reader_changes_diff_2026_12_14.txt` | `01a645e7cd70c155c8fe1d6dbd9d586d9f446703` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_third_reader_findings_2026_12_14.md` | `f86439137331e223e861b00dae4c5f32ec2c937a` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion3_third_reader_findings_answers_2026_12_14.md` | `f5410ca7c5fe476cbb9e4991d2392966c49823f0` | untracked |
   | `records/cowork/measurement_design_ch6/schema_annotation_data_76f810a1a5_doc_Annotation.md` | `503a662cc930832afbbc96da469399d641e0ac54` | untracked |
   | `records/cowork/measurement_design_ch6/schema_annotation_data_76f810a1a5_doc_Internal.md` | `bb1cea71b829eb5371259fb4bf3eb55d2ee2a6d1` | untracked |
   | `records/cowork/measurement_design_ch6/schema_annotation_data_76f810a1a5_manual_manual.tex` | `ce087e16cc2d69c0c9020e3dec9406674018f8f8` | untracked |
   | `records/cowork/measurement_design_ch6/schema_annotation_history_census.py` | `6d6f8a64a08205e44b3ae0ff9ecc7470ceb49ae0` | untracked |
   | `records/cowork/measurement_design_ch6/schema_annotation_history_census_output_2026_12_14.txt` | `5c112046e42ef3b69c2971db70e8ec1db5eee9b4` | untracked |
   | `records/cowork/measurement_design_ch6/schema_pin_check_rejections.py` | `23d7be12713aed2c6eef1feb694b0913676dd465` | untracked |
   | `records/cowork/measurement_design_ch6/schema_pin_check_rejections_output_2026_12_14.txt` | `ee78ff699405aec689ec4ad9541c6e7bd4a32a50` | untracked |
   | `records/cc/instructions/cc_instruction_landing_chapter6_portion3_records_2026_12_14.md` (this file) | the pin of check 4 | untracked |

   Also, each in its own call: `git rev-parse 19188cb578:tools/audit/guard_state.json` and
   `git hash-object tools/audit/guard_state.json` both print `54c3099978c6a0fe48601c4d710b703543b8160a`, and
   `git rev-parse 19188cb578:tools/audit/evidence_pin_membership.json` and
   `git hash-object tools/audit/evidence_pin_membership.json` both print `caff59929450d13a171d4817bd956af158367bdc`.

   - **STOP class:** any tracked modification other than the *modified* rows above and
     `tools/audit/claude_md_finer_archive.json`; that archive file at a blob other than
     `1df4f20771b6782cbb965c293db4d445bc7ec892`; any blob above that differs; any untracked file under
     `records/cowork/`, `records/cc/reports/`, `ratification_surfaces/` or `reading_pass/` not in the table, other than
     a `__pycache__/` folder (rule 7); any untracked file under `records/cc/instructions/` other than this file and the
     `-1.md` file of rule 7 (untracked, never touched, not a STOP).
   - **Listed, not landed, not a STOP:** every other untracked path (under `scratch_artifacts/`, `Claude outputs/`,
     `Codex research inventory/`, `docs/research_papers/`, `external resarch summary/`, the `.mscx` file of rule 7 and
     the rest). Report their number; it has no expected value.

## 3. The acts, in order

**Act 0 — the guard run at the start (nothing committed).**

1. Write with the Write tool, exactly, `<scratchpad>/cmp_guard.py` below (it ends with one line feed after its last
   line). `git hash-object "<scratchpad>/cmp_guard.py"` must print `ee0d0089cc41b0085657d42c91c9d65b3c664eff`; otherwise
   STOP.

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

2. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_s_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy the result to `<scratchpad>/guard_s.json` (`git hash-object -w tools/audit/guard_state.json`, then
   `git cat-file -p <that hash> > "<scratchpad>/guard_s.json"`), record its blob as **the start-run blob**, then restore
   `guard_state.json` by rule 6. Read its `summary` with the Grep tool and report it. If
   `tools/audit/changed_paths_establishment.json` is now listed as modified, report it and never stage it.
3. `git cat-file -p 54c3099978c6a0fe48601c4d710b703543b8160a > "<scratchpad>/guard_committed.json"; echo "exit:$?"`
   (the start commit's `guard_state.json`), then
   `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_committed.json" "<scratchpad>/guard_s.json" > "<scratchpad>/cmp_s.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. **For the report only, not a STOP:** the start run's differences from the committed state.

**Act 1 — land the Cowork side's files, push, then check the evidence pin.**

1. Before staging, `.git/refs/heads/master` read again: still the start commit; and
   `git hash-object records/cc/instructions/cc_instruction_landing_chapter6_portion3_records_2026_12_14.md` equal to the
   pin of §2 check 4. Otherwise STOP.
2. Stage exactly the 49 paths of the table in §2 check 7, each file by its own full path (never a folder), in one
   `git add` naming them all. `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`,
   read: exactly those 49. Commit, subject `record: the Cowork side's files of chapter 6's voice-leading portion: the specification as it stands, rulings log, standing file, progress file, reading-pass files, ratification surface and its reader's record, the readers' records and diffs, the schema look-ups, the MP-3 edit list, the check of five working-method proposals and this dispatch, 2026-12-14`.
   Push and verify. `git show --stat HEAD` into a scratchpad file: 6 modified, 43 added, nothing else. **Commit Z1.**
3. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
   expected **exit 0**, the output's first line `the evidence pin's class membership re-derives`. Exit 2: STOP.
   **Only on exit 1** (not expected): run the writing form once,
   `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_write.txt" 2>&1; echo "exit:$?"`, then
   `--check` again into `<scratchpad>/pin_check2.txt`: it must exit 0, otherwise STOP. Read
   `git diff -- tools/audit/evidence_pin_membership.json` (into a scratchpad file) and report every added and removed
   line. Stage that file alone; `changed_paths.py --staged`: that path alone. Commit, subject `record:
   evidence_pin_membership.json regenerated after the rulings log's entries of 2026-12-14 entered the tree in <Z1's
   short hash>`. Push and verify. **Commit Z1b.** On exit 0, commit nothing in this step.

**Act 3 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does (`git hash-object -w`, then `git cat-file -p`)
   and record **the end-run blob**. Copy only: do not restore `guard_state.json` in this step.
2. `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool.
3. **If it exits 0** (one line ending `differences 0`, the end-run blob equal to the start-run blob) and the end-run
   blob is not `54c3099978c6a0fe48601c4d710b703543b8160a`: stage `tools/audit/guard_state.json` alone, subject
   `record: guard state after the Cowork side's files of chapter 6's voice-leading portion were landed, 2026-12-14`,
   push, verify, `git show --stat`: that path alone (**Commit Z3**). If it exits 0 and the blob equals that one, restore
   by rule 6 and commit nothing.
4. **If it does not exit 0:** restore by rule 6, commit nothing, and put in the report, tool by tool, the full stdout
   and stderr of every run that differs, from the two scratchpad copies. Where the one difference is the stderr of
   `tools/audit/gen_retirement_caller_check.py --check`, say whether the two stderr texts are equal once the case of the
   drive letter is ignored, by reading both at their lines in the two copies (no script). If act 1 step 3 wrote the
   evidence pin, that run may differ as well; report it. Not a STOP.

**Act 4 — the report**, `records/cc/reports/cc_report_landing_chapter6_portion3_records_2026_12_14.md`, plain
English: the first checks (each value read, with the command); act 0's summary and its comparison with the committed
state; each commit with its `--stat`; the evidence-pin check's exit and first line; act 3's comparison output and
blobs; the number of untracked paths left; and the self-check of the report itself against the five items of §1's
order (ii). A finding is recorded for the Cowork side, not fixed. Keep commit and blob hashes out of the report's last
25 non-empty lines (the filing-convention guard reads a document's closing lines for a hash beside words of the kind
*removed* or *retired*). Stage the report alone, subject `report: the Cowork side's files of chapter 6's voice-leading
portion landed, 2026-12-14`, push, verify.

Your closing message says in short: which commits landed, by full hash; that `origin/master` holds the last; whether
the evidence-pin check exited 0; whether act 3 equalled act 0 and whether `guard_state.json` was committed; and, on a
stop, at which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register, open-items status, specification or tool, applies no edit list,
decides no algorithm and ratifies nothing. It lands `records/cowork/handoff/cowork_rules_and_plan_in_force.md`,
`records/cowork/progress.md`, the rulings log and the measurement-design specification as they stand on disk and does
not edit them. It runs no tool's writing form except the guard runner and the evidence-pin tool on act 1 step 3's
branch only, and regenerates no other artifact. It does not run the standing landing run or the standing lighter
applier run.
