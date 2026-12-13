# CC instruction — chapter 6's first portion applied, 2026-12-13: this step's files landed, the evidence pin checked, the edit list applied with the established applier, guard runs at start and end

> Written 2026-12-13 by the Cowork session started 19:14 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a mechanical run whose results
> are predicted below wherever they have an expected value, so a stronger model would add nothing (R8 of the
> working-method redesign; the rulings log, 2026-12-09, 22:42). It carries out the rulings log's entries of 2026-12-13,
> 19:07 and 19:08 (`records/cowork/rulings/cowork_rulings_log.md`): chapter 6's first portion is ratified and M-S64's
> ornament subset takes way (C), entered in the measurement-design specification by the edit list
> `records/cowork/edit_lists/edit_list_measurement_design_chapter6_portion1_2026_12_13.md` (12 edits, one file). It
> also lands the files of this step that are not in git: the specification as it stands before the edits, the rulings
> log, the standing file, the progress file, the portion's ratification surface, the readers' records and diffs of
> `records/cowork/measurement_design_ch6/`, the edit list and this file. It follows, act for act, the checked dispatch
> `records/cc/instructions/cc_instruction_chapter5_portion3_application_2026_12_13.md`, whose run landed (commits
> `2985e2ca4c`, `8dff750700` and the report `7d21ccb16f`), with 31 paths landed instead of 29 and 12 edits instead of 48.
>
> **Checked before handover** by the writing session: every blob in §2 was computed on the user's computer from the
> files as they stand; the applier was run by the Cowork side on a copy of the target file outside the repository and
> gave the results predicted in act 2; `gen_evidence_pin_membership.py --check` exited 0 on the user's computer with the
> rulings log as it stands on disk, its first line `the evidence pin's class membership re-derives`; `cmp_guard.py`
> below is byte for byte the script of the dispatch named above, its hash `ee0d0089…` recomputed by the writing
> session. **Checked by a fresh reader:** the edit list, as its §1 item 7 records. The Cowork side writes this file,
> never runs it, and does not touch it or any file it names while it runs.
> **Algorithm:** none. The edit list writes rules of the measurement as ruled and changes no ratified statement of the
> analysis's algorithm (both entries, *Algorithm*); this run applies the ruled wordings and decides nothing. No code
> changes. **If any expected result does not appear, stop at that step and report it, unless the step itself says what
> to do instead** (§2 check 5, act 1 step 2, act 2 step 1, act 3 step 4). On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start, keeps a copy of its result, and restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's files of this step in one commit (31 paths, this file among them), then checks the
   evidence pin, which reads the rulings log, and commits its artifact only if the check finds it moved.
3. **Act 2.** Applies the edit list (12 edits) to one file with `tools/audit/stretch_verify/apply_edit_list.py` and
   commits it.
4. **Act 3.** Runs the guard runner again and compares it with act 0's copy. Equal: commits `guard_state.json` only if
   it differs from the committed one. Not equal: restores it, regenerates nothing, and reports the differences.
5. **Act 4.** Writes the report and lands it.

**What the application can make stale** [reading]: the target file is specification text. No commit has changed
`tools/audit/guard_state.json` since `864f9863be`, which is older than the runs of `2985e2ca4c` and `8dff750700` that
last changed the target file [checked: `git log` on both paths, by the writing session]. **Expected: act 3 equals act
0.** Earlier instructions predicted a possible difference in the stderr of
`tools/audit/gen_retirement_caller_check.py --check` (the case of the drive letter in its traceback's file paths,
`c:\\s\\MS` against `C:\\s\\MS`); if it appears, it is handled as act 3 step 4 says.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities (no `git grep` either).
   Use `python tools/audit/changed_paths.py` instead of `git status`.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Never run a tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Run no tool in writing form except the guard runner, the applier in act 2, and
   `tools/audit/gen_evidence_pin_membership.py` only where act 1 step 3 says so. Edit no tool.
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
   `.git/refs/remotes/origin/master` both read `7d21ccb16f04f378ac1d78741184ee8a2b9e982b` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_chapter6_portion1_application_2026_12_13.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start values** (ruling 2 of 2026-11-27): for `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call: `git rev-parse 7d21ccb16f:<path>` and
   `git hash-object <path>` must print the same blob; `git cat-file -s <that blob>` gives its size; the Grep tool, in
   count mode, with the pattern `\r$` on the file gives the lines ending in a carriage return; the size plus that count
   must equal 12041, 122453 and 178409 respectively (the edit list's H3). All holding: none is read. Otherwise read the
   one that differs in full and report it; not a STOP. Declare that this route does not read modification times.
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list (it may list the folder
   `records/cowork/measurement_design_ch6/` by its untracked files or as one entry; its 24 files are hashed one by one).

   | Path | Blob on disk | Status |
   |---|---|---|
   | `cowork_derived_specification_measurement_design_2026_12_09.md` (the target file) | `c48d126e9810839cab3b143a52feab9321406731` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `591b39a9eabdff52188af592f93f3d7b93d0a619` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `41882c2170d4b454985f0afec39cdd6087144b56` | modified |
   | `records/cowork/progress.md` | `0b10e26b150ebd4b2c337d3e8e2222795c938d58` | modified |
   | `ratification_surfaces/cowork_measurement_design_chapter6_portion1_ratification_surface_2026_12_13.md` | `0805ad5243078a05fa9e17054d209c69e4821921` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_as_checked_by_the_reader_2026_12_13.md` | `a12cda5b697f90d85836fe96036fc49f7491c3d8` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_as_checked_by_the_second_reader_2026_12_13.md` | `bd3bd01abd66223af518a0e038c56855b55e209a` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_as_checked_by_the_third_reader_2026_12_13.md` | `6341dd2a7ea87b4c1103febacf5c556241cd974a` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_fifth_reader_diff_2026_12_13.txt` | `9d9e64a3473f9dd71179422f9814ade8c8bdc410` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_fifth_reader_findings_2026_12_13.md` | `e44a116b3fbd0c6f4ddd9e766151b5fbcd42f528` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_fifth_reader_findings_answers_2026_12_13.md` | `c07c06e3acf6855cfc2b037365f6e96240b01517` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_fourth_reader_diff_2026_12_13.txt` | `c03ce85c3fed7e471f4505d1b5bec52da83b10e6` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_fourth_reader_findings_2026_12_13.md` | `c765009cd813d83b521aed870ed573f4b9dd2964` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_fourth_reader_findings_answers_2026_12_13.md` | `e4c511f16248e63dac811a3ba0eb4d43a470715e` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_reader_findings_2026_12_13.md` | `219c0f3a48fef57a9806b3ae12558bea6d3dbbea` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_reader_findings_answers_2026_12_13.md` | `72620b74d2306663dcfaa806261f2542283adfd3` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_second_reader_findings_2026_12_13.md` | `2d1e59522cbcd0b70eb8e1dd2d3e20edec15b07e` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_second_reader_findings_answers_2026_12_13.md` | `34e95e692440834320937d4e916d9694a0382893` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_seventh_reader_diff_2026_12_13.txt` | `b67ec0af33d2fa512072ac2ed59f429278db00fa` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_seventh_reader_findings_2026_12_13.md` | `03bb334855dba8026fc5e1f24ad42c26baaa2032` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_seventh_reader_findings_answers_2026_12_13.md` | `185a5c3a1b0efaa2eb81e52aec1f9f990317b50f` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_seventh_reader_measurement_diff_2026_12_13.txt` | `079e88b97fa04f5b83ec91d63ee4ae50c2d76350` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_sixth_reader_diff_2026_12_13.txt` | `3b7f74976be73a3435956cea50686653e419ad6c` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_sixth_reader_findings_2026_12_13.md` | `8f785558cc92b4d69bcd47613fd510de5b9790fb` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_sixth_reader_findings_answers_2026_12_13.md` | `28b274c95dba6c27b5463e0bd067fdf541db373a` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_surface_reader_findings_2026_12_13.md` | `2f92b231699b0121867465f2ce969dfc85f471b5` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_third_reader_diff_2026_12_13.txt` | `67404fc9dfb0e7e5124906434680536d2e89e679` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_third_reader_findings_2026_12_13.md` | `e1eca345f686e5742f341236adb9e2bd1e29ec48` | untracked |
   | `records/cowork/measurement_design_ch6/ch6_portion1_third_reader_findings_answers_2026_12_13.md` | `0a983123b57c9f544da64c760a7cfd93dafaad1f` | untracked |
   | `records/cowork/edit_lists/edit_list_measurement_design_chapter6_portion1_2026_12_13.md` | `d9c57d9de9358f34dd67b196e2d75b8110eea471` | untracked |
   | `records/cc/instructions/cc_instruction_chapter6_portion1_application_2026_12_13.md` (this file) | the pin of check 4 | untracked |

   Also, each in its own call: `git rev-parse 7d21ccb16f:tools/audit/guard_state.json` and
   `git hash-object tools/audit/guard_state.json` both print `54c3099978c6a0fe48601c4d710b703543b8160a`, and
   `git rev-parse 7d21ccb16f:tools/audit/evidence_pin_membership.json` and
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
   read. **For the report only, not a STOP:** the start run's differences from the committed state.

**Act 1 — land the Cowork side's files, then check the evidence pin.**

1. Stage exactly the 31 paths of the table in §2 check 6, each file by its own full path (never a folder), in one
   `git add` naming them all. `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`,
   read: exactly those 31. Commit, subject `record: the Cowork side's files of chapter 6's first portion: the
   specification before its edit list, rulings log, standing file, progress file, surface and its reader's record, the
   readers' records and diffs, edit list and dispatch of 2026-12-13`. Push and verify. `git show --stat HEAD` into a
   scratchpad file: 4 modified, 27 added, nothing else. **Commit Z1.**
2. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
   expected **exit 0**, the output's first line `the evidence pin's class membership re-derives`. Exit 2: STOP.
3. **Only on exit 1** (the owed branch, not expected): run the writing form once,
   `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_write.txt" 2>&1; echo "exit:$?"`, then
   `--check` again into `<scratchpad>/pin_check2.txt`: it must exit 0, otherwise STOP. Read
   `git diff -- tools/audit/evidence_pin_membership.json` (into a scratchpad file) and report every added and removed
   line. Stage that file alone; `changed_paths.py --staged`: that path alone. Commit, subject `record:
   evidence_pin_membership.json regenerated after the rulings log's entries of 2026-12-13 entered the tree in <Z1's
   short hash>`. Push and verify. **Commit Z1b.** On exit 0 in step 2, skip this step and commit nothing.

**Act 2 — apply the edit list.** Each command in its own call.

1. `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_measurement_design_chapter6_portion1_2026_12_13.md . "<scratchpad>/apply_report.json" > "<scratchpad>/apply_out.txt" 2>&1; echo "exit:$?"`:
   **exit 0**. Read the output: its last line `outcome applied`, the line before it
   `checks C1=True C2=True C3=True C4=True`, 12 edit lines each with `occurrences 1`, and one file line whose *after*
   part reads:

   | File | After: blob, bytes, line feeds |
   |---|---|
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `133f00f9fdc7466ddde56164627ad5d46d87ae61` 648441 6297 |

   With the Grep tool on `<scratchpad>/apply_report.json`: `"combined": []`. Then `git hash-object` on the file: the
   blob above. **Any miss in this step, or exit other than 0:**
   `git restore --source=HEAD --staged --worktree cowork_derived_specification_measurement_design_2026_12_09.md`,
   confirm with `changed_paths.py` and with the Glob tool that no file named `*.apply_edit_list.tmp` is left beside it,
   then skip to act 3.
2. Stage exactly that file; `changed_paths.py --staged` into a scratchpad file: that one. Commit, subject exactly the
   edit list's H7: `spec: chapter 6's first portion applied: the rulings of 2026-12-13, 19:07 and 19:08 written into the
   measurement-design specification, ways (A) and (B) of M-S64 (b) removed with former wordings kept`. Push and verify.
   `git show --stat HEAD`: the one file, modified, nothing else. **Commit Z2.**

**Act 3 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does (`git hash-object -w`, then `git cat-file -p`)
   and record **the end-run blob**. Copy only: do not restore `guard_state.json` in this step.
2. `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read.
3. **If it exits 0** (one line ending `differences 0`, the end-run blob equal to the start-run blob) and the end-run
   blob is not `54c3099978c6a0fe48601c4d710b703543b8160a`: stage `tools/audit/guard_state.json` alone, subject
   `record: guard state after chapter 6's first portion was applied, 2026-12-13`, push, verify, `git show --stat`:
   that path alone (**Commit Z3**). If it exits 0 and the blob equals that one, restore by rule 6 and commit nothing.
4. **If it does not exit 0:** restore by rule 6, commit nothing, and put in the report, tool by tool, the full stdout
   and stderr of every run that differs, from the two scratchpad copies. Where the one difference is the stderr of
   `tools/audit/gen_retirement_caller_check.py --check`, say whether the two stderr texts are equal once the case of the
   drive letter is ignored, by reading both at their lines in the two copies (no script). If act 1 step 3 ran, the
   evidence-pin run may differ as well; report it. Not a STOP.

**Act 4 — the report**, `records/cc/reports/cc_report_chapter6_portion1_application_2026_12_13.md`, plain English:
the first checks (each value read, with the command); act 0's summary and its comparison with the committed state;
each commit with its `--stat`; the evidence-pin check's exit and first line; the applier's output (outcome, checks,
the file line); act 3's comparison output and blobs; the number of untracked paths left; and the self-check: the diff
of Z2 (`git diff <Z1 or Z1b> <Z2> -- cowork_derived_specification_measurement_design_2026_12_09.md > "<scratchpad>/z2_diff.txt"`,
read, not copied into the report) re-read against `docs/rules/self_check.md`, `docs/rules/conventions.md` and
`DEFECT_TYPES.md` read whole, with the five items of §1's order (ii). A finding is recorded for the Cowork side, not
fixed. Keep commit and blob hashes out of the report's last 25 non-empty lines (the filing-convention guard reads a
document's closing lines for a hash beside words of the kind *removed* or *retired*). Stage the report alone, subject
`report: chapter 6's first portion application, 2026-12-13`, push, verify.

Your closing message says in short: which commits landed; whether the evidence-pin check exited 0; whether the applier
gave every expected result; whether act 3 equalled act 0 and whether `guard_state.json` was committed; and, on a stop,
at which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register, open-items status or tool, decides no algorithm and ratifies
nothing. It judges no edit; it reports what the applier did. It lands
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` as it stands on disk and does not edit it. It runs no tool's
writing form except the guard runner, the applier, and the evidence-pin tool on act 1 step 3's branch only, and
regenerates no other artifact. It does not run the standing landing run or the standing lighter applier run.
