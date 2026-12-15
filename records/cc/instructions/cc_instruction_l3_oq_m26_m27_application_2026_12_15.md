# CC instruction — the owed L3 act on OQ-M26 and OQ-M27 (route C): this step's records landed, its edit list applied with the established applier, guard runs at start and end

> Written 2026-12-15 by the Cowork session started about 17:10 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a mechanical run whose results
> are predicted below wherever they have an expected value, so a stronger model would add nothing (R8 of the
> working-method redesign; the rulings log, 2026-12-09, 22:42). It carries out the edit list
> `records/cowork/edit_lists/edit_list_l3_oq_m26_m27_2026_12_15.md` (18 edits to two files; the rulings log,
> 2026-12-15, 17:06, 17:08 and 17:09), and lands the files of this step that are not in git: the rulings log, the
> progress file, the ratification surface, `reading_pass/research_sorting.md`, the list and this file. It follows, act
> for act, the checked dispatch
> `records/cc/instructions/cc_instruction_gathered_specification_fixes_second_run_2026_12_14.md`, whose run landed
> (commits `f978eba6f8` and `7714418649`, report `70537e5271`, verified at the git objects), with these changes: six
> paths landed instead of five, the standing file not among them (it is unchanged on disk); two target files instead of
> three; the expected guard state and the start commit brought up to date.
>
> **Checked before handover** by the writing session: every blob in §2 was computed on the user's computer from the
> files as they stand, after the last of them was written; the applier was run by the Cowork side on copies of the two
> target files outside the repository and gave the results predicted in act 2; `cmp_guard.py` below is byte for byte
> the script of the dispatch named above, its hash `ee0d0089…` recomputed by the writing session;
> `gen_evidence_pin_membership.py --check`, `size_cap_check.py` and `upstream_push_disabled_check.py` were run on the
> user's computer with the files as they stand on disk and gave the results predicted in §2 check 5 and act 1 step 2.
> **Not checked by a fresh reader:** the list's banner says why. The Cowork side writes this file, never runs it, and
> does not touch it or any file it names while it runs.
> **Algorithm:** yes, as L3's specification defines it (the list's H1): edits 1 to 10 amend L3-S28, L3-S30, L3-S32,
> L3-S34 and L3-S35 with ruled wordings; edits 12 to 16 amend rules of the measurement; edits 11, 17 and 18 are
> documentation. This run applies ruled wordings and decides nothing. No code changes. **If any expected result does
> not appear, stop at that step and report it, unless the step itself says what to do instead** (§2 checks 6 and 7,
> act 1 step 2, act 2 step 2, act 3 step 4). On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start, keeps a copy of its result, and restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's files in one commit (6 paths, this file among them), then checks the evidence
   pin, which reads the rulings log, and commits its artifact only if the check finds it moved (not expected).
3. **Act 2.** Applies the edit list (18 edits to the L3 specification and the measurement-design specification) and
   commits the two files.
4. **Act 3.** Runs the guard runner again and compares it with act 0's copy. Equal: commits `guard_state.json` only if
   it differs from the committed one. Not equal: restores it, regenerates nothing, and reports the differences.
5. **Act 4.** Writes the report and lands it.

**What the run can make stale** [reading]: the targets are specification text. No live guard tool names either target
file: under `tools/audit/` at the start commit, the only tool source that names a `cowork_derived_specification_` file
is `gen_derivation_boot_pack.py`, and it names the L2 file only [checked: `git grep` at the start commit; a tool
reaching the files under another spelling, or by a folder listing, would not be found]; no line of `DECISIONS.md` or
of `tools/audit/decisions/` names either file [checked: the same]. The figure run of 2026-12-15 edited both files at
many lines, and its end run differed from its start run only in two runs that read other files (commit `8429246182`,
*"as predicted"*) [relayed]. **Expected: act 3 equals act 0, except possibly in the stderr of
`tools/audit/gen_retirement_caller_check.py --check`**, which has differed between guard runs only in the case of the
drive letter (a standing finding); any other difference is handled as act 3 step 4 says.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities (no `git grep` either, and
   no `cat` of a scratchpad file: the repository's shell hook refuses it). Use `python tools/audit/changed_paths.py`
   instead of `git status`.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Never run a tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Run no tool in writing form except the guard runner, the applier in act 2, and
   `tools/audit/gen_evidence_pin_membership.py` only where act 1 step 3 says so. Edit no tool and no file this run
   lands.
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
   `.git/refs/remotes/origin/master` both read `e72d1a1b12dd2e08de3f5e73e4dc046cd1e3c93a` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_l3_oq_m26_m27_application_2026_12_15.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The two standing checks** (R10 and R9; the rulings log, 2026-12-09, 08:09 and 08:05), each in its own call:
   `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`. Each must exit 0; otherwise STOP and report
   its whole output.
6. **The session-start values** (ruling 2 of 2026-11-27): for `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call: `git rev-parse e72d1a1b12:<path>` and
   `git hash-object <path>` must print the same blob; `git cat-file -s <that blob>` gives its size; the Grep tool, in
   count mode, with the pattern `\r$` on the file gives the lines ending in a carriage return; the size plus that count
   must equal 12041, 122453 and 178409 respectively (the list's H3). All holding: none is read. Otherwise read the one
   that differs in full and report it; not a STOP. Declare that this route does not read modification times.
7. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cowork/rulings/cowork_rulings_log.md` | `f5e8d0ee5f28ed7ac8ad089cfde084c48d41528b` | modified |
   | `records/cowork/progress.md` | `407454af8bf4a0f0987507b3f13dd9bc48df71fb` | modified |
   | `reading_pass/research_sorting.md` | `4f55b6d67985e55b4ad3ff59088f5baf50e8f139` | modified |
   | `ratification_surfaces/cowork_l3_oq_m26_m27_surface_2026_12_15.md` | `2aff804a7ca4fbbdce7dc9793790e9d333c7588a` | untracked |
   | `records/cowork/edit_lists/edit_list_l3_oq_m26_m27_2026_12_15.md` | `c1863ee3a4c044422d12a286f970f84aa8ee0ea7` | untracked |
   | `records/cc/instructions/cc_instruction_l3_oq_m26_m27_application_2026_12_15.md` (this file) | the pin of check 4 | untracked |

   Also, each in its own call: `git rev-parse e72d1a1b12:<path>` and `git hash-object <path>` both print the blob
   shown, and `changed_paths.py` does not list the path:

   | Path | Blob at the start commit and on disk |
   |---|---|
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (not landed by this run) | `f01e9705d0fa79ce14708c21e3c4dad24ba641fa` |
   | `cowork_derived_specification_l3_2026_11_08.md` (target, act 2) | `782e8290aad600ca5d726b44c7c515703659f0e0` |
   | `cowork_derived_specification_measurement_design_2026_12_09.md` (target, act 2) | `d47c4f2c929f9b7676478fc27007a9a00e2d92e8` |
   | `tools/audit/guard_state.json` | `56c9c5706d79a4ae3bc5cf21ffff0595d07b3048` |
   | `tools/audit/evidence_pin_membership.json` | `1c0f9fd7608db138b15a68ab3c7f92d53229697b` |
   | `tools/audit/stretch_verify/apply_edit_list.py` | `03821fa3e2b5da524c17707bf609aa3dbe1fa69f` |

   - **STOP class:** any tracked modification other than the *modified* rows above and
     `tools/audit/claude_md_finer_archive.json`; that archive file at a blob other than
     `1df4f20771b6782cbb965c293db4d445bc7ec892`; any blob above that differs; any untracked file under
     `records/cowork/`, `records/cc/reports/`, `ratification_surfaces/` or `reading_pass/` not in the table, other than
     a file under a `__pycache__/` folder (rule 7; one is expected under `records/cowork/measurement_design_ch5/`) and
     the four report files git ignores (below); any untracked file under `records/cc/instructions/` other than this
     file and the `-1.md` file of rule 7 (untracked, never touched, not a STOP).
   - **Listed, not landed, not a STOP:** `records/cc/reports/cc_e2d_architecture_review_report.md`,
     `cc_e2d_investigation_report.md`, `cc_e2d_v3c_investigation_report.md` (ignored by `.gitignore` line 116) and
     `cc_foundation_stage0_report.md` (ignored by `.git/info/exclude` line 20), if `changed_paths.py` lists them at
     all; and every other untracked path (under `scratch_artifacts/`, `Claude outputs/`,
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
3. `git cat-file -p 56c9c5706d79a4ae3bc5cf21ffff0595d07b3048 > "<scratchpad>/guard_committed.json"; echo "exit:$?"`
   (the start commit's `guard_state.json`), then
   `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_committed.json" "<scratchpad>/guard_s.json" > "<scratchpad>/cmp_s.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. **For the report only, not a STOP:** the start run's differences from the committed state.

**Act 1 — land the Cowork side's files, then check the evidence pin.**

1. Stage exactly the 6 paths of the first table in §2 check 7, each file by its own full path (never a folder), in one
   `git add` naming them all. `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`,
   read: exactly those 6. Commit, subject `record: the Cowork side's files of the owed L3 act on OQ-M26 and OQ-M27: rulings log of 2026-12-15 (17:06 to 17:09), progress file, the surface, research_sorting.md, the edit list and this dispatch`.
   Push and verify. `git show --stat HEAD` into a scratchpad file: 3 modified, 3 added, nothing else. **Commit Z1.**
2. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
   **expected exit 0**, the output's first line `the evidence pin's class membership re-derives` (the writing
   session's run on the rulings log as it stands on disk). Exit 2: STOP. Exit 0: skip step 3 and commit nothing.
3. **Only on exit 1** (not expected; report it): run the writing form once,
   `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_write.txt" 2>&1; echo "exit:$?"`, then
   `--check` again into `<scratchpad>/pin_check2.txt`: it must exit 0, with the first line `the evidence pin's class
   membership re-derives`; otherwise STOP. Read `git diff -- tools/audit/evidence_pin_membership.json` (into a
   scratchpad file) and report every added and removed line. Stage that file alone; `changed_paths.py --staged`: that
   path alone. Commit, subject `record: evidence_pin_membership.json regenerated after the rulings log's entries of
   2026-12-15 entered the tree in <Z1's short hash>`. Push and verify. **Commit Z1b.**

**Act 2 — apply the edit list.** Each command in its own call.

1. `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_l3_oq_m26_m27_2026_12_15.md . "<scratchpad>/apply_report.json" > "<scratchpad>/apply_out.txt" 2>&1; echo "exit:$?"`:
   **exit 0**. Read the output: its last line `outcome applied`, the line before it
   `checks C1=True C2=True C3=True C4=True`, 18 edit lines, numbered 1 to 18, each with `occurrences 1`, at these
   lines in turn: 1458, 1472, 1485, 1426, 1451, 1240, 1275, 1391, 1306, 1333, 3956, 3957, 3964, 4211, 4455, 4487, 4703,
   4707; and two file lines whose *after* parts read:

   | File | After: blob, bytes, line feeds |
   |---|---|
   | `cowork_derived_specification_l3_2026_11_08.md` | `b4462a8d62cbeabb7cae4b9ea372a00451876016` 291191 2526 |
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `9a42c2a6d0223fc16992c3488b892cd7be84f69d` 710502 6777 |

   With the Read tool on `<scratchpad>/apply_report.json`: its `combined` field is empty. Then `git hash-object` on
   each of the two files: the blobs above.
2. **Any miss in step 1, or exit other than 0:**
   `git restore --source=HEAD --staged --worktree cowork_derived_specification_l3_2026_11_08.md cowork_derived_specification_measurement_design_2026_12_09.md`,
   confirm with `changed_paths.py` and with the Glob tool that no file named `*.apply_edit_list.tmp` is left beside
   either of them, then skip to act 3.
3. Stage exactly those two files; `changed_paths.py --staged` into a scratchpad file: those two. Commit, subject
   exactly the list's H7: `spec: the owed L3 act on OQ-M26 and OQ-M27: a remainder beside each of an L3 rival's two masses, mass one on the continuo-grain figure, the change classes at a silent span's edge, and the rules of the measurement that follow (rulings of 2026-12-15, 17:06, 17:08 and 17:09)`.
   Push and verify. `git show --stat HEAD`: the two files, modified, nothing else. **Commit Z2.**

**Act 3 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does (`git hash-object -w`, then `git cat-file -p`)
   and record **the end-run blob**. Copy only: do not restore `guard_state.json` in this step.
2. `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool.
3. **If it exits 0** (one line ending `differences 0`, the end-run blob equal to the start-run blob) and the end-run
   blob is not `56c9c5706d79a4ae3bc5cf21ffff0595d07b3048`: stage `tools/audit/guard_state.json` alone, subject
   `record: guard state after the owed L3 act's edit list, 2026-12-15`, push, verify, `git show --stat`: that path
   alone (**Commit Z3**). If it exits 0 and the blob equals that one, restore by rule 6 and commit nothing.
4. **If it does not exit 0:** restore by rule 6, commit nothing, and put in the report, tool by tool, the full stdout
   and stderr of every run that differs, from the two scratchpad copies, and for each whether it passed or failed in
   each copy. Where a difference is the stderr of `tools/audit/gen_retirement_caller_check.py --check`, say whether
   the two stderr texts are equal once the case of the drive letter is ignored, by reading both at their lines in the
   two copies (no script). **A check that passes in act 0 and fails in act 3 is a STOP for the report's first line**
   (the run is over; nothing is undone): name it and give its whole output.

**Act 4 — the report**, `records/cc/reports/cc_report_l3_oq_m26_m27_application_2026_12_15.md`, plain English: the
first checks (each value read, with the command); act 0's summary and its comparison with the committed state; each
commit with its `--stat`; the evidence-pin check's exit and first line; the applier's output (outcome, checks, the edit
lines, the file lines, the combined field); act 3's comparison output and blobs; the number of untracked paths left;
and the self-check: the diff of Z2 for each of its two files (`git diff <parent> <commit> -- <file> >
"<scratchpad>/diff_<n>.txt"`, read, not copied into the report), each re-read against `docs/rules/self_check.md`,
`docs/rules/conventions.md` and `DEFECT_TYPES.md` read whole, with the five items of §1's order (ii). A finding is
recorded for the Cowork side, not fixed. Keep commit and blob hashes out of the report's last 25 non-empty lines (the
filing-convention guard reads a document's closing lines for a hash beside words of the kind *removed* or *retired*).
Stage the report alone, subject `report: the owed L3 act's edit list, 2026-12-15`, push, verify.

Your closing message says in short: which commits landed; the evidence-pin check's exit and whether Z1b landed;
whether the applier gave every expected result; whether act 3 equalled act 0 and whether `guard_state.json` was
committed; and, on a stop, at which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register, open-items status or tool, and ratifies nothing; the algorithm
change it enters is the user's, ruled at the times named. It judges no edit; it reports what the applier did. It lands
`records/cowork/progress.md` as it stands on disk and does not edit it; it does not touch
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`, which the Cowork side brings up to date after verifying
this run (the list's §3). It does not re-aim the decisions register's anchors or quotes (the standing file's Owed items
18 and 20). It runs no tool's writing form except the guard runner, the applier, and the evidence-pin tool on act 1
step 3's branch, and regenerates no other artifact. It does not run the standing landing run or the standing lighter
applier run.
