# CC instruction — the gathered specification edits of 2026-12-14, second run: this step's records landed, the second gathered list applied with the established applier, guard runs at start and end

> Written 2026-12-14 by the Cowork session started 21:37 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a mechanical run whose results
> are predicted below wherever they have an expected value, so a stronger model would add nothing (R8 of the
> working-method redesign; the rulings log, 2026-12-09, 22:42). It carries out the second gathered list
> `records/cowork/edit_lists/edit_list_gathered_specification_fixes_second_2026_12_14.md` (29 documentation edits,
> three files; the rulings log, 2026-12-14, 21:24, 21:30, 21:40 and 21:42), and lands the files of this step that are
> not in git: the rulings log, the standing file, the progress file, the list and this file. It follows, act for act,
> the checked dispatch `records/cc/instructions/cc_instruction_gathered_specification_fixes_first_run_2026_12_14.md`,
> whose run landed (commits `257e3212d8` to `5853143317` and the report `2a059a730b`, verified at the git objects), with
> these changes: one edit list instead of two; no comparison script and no move; five paths landed instead of eight;
> `CLAUDE.md` and `docs/rules/conventions.md` not touched.
>
> **Checked before handover** by the writing session: every blob in §2 was computed on the user's computer from the
> files as they stand, after the last of them was written; the applier was run by the Cowork side on copies of the
> three target files outside the repository and gave the results predicted in act 2; `cmp_guard.py` below is byte for
> byte the script of the dispatch named above, its hash `ee0d0089…` recomputed by the writing session;
> `gen_evidence_pin_membership.py --check`, `size_cap_check.py` and `upstream_push_disabled_check.py` were run on the
> user's computer with the files as they stand on disk and gave the results predicted in §2 check 5 and act 1 step 2.
> **Not checked by a fresh reader:** the list's banner says why. The Cowork side writes this file, never runs it, and
> does not touch it or any file it names while it runs.
> **Algorithm:** none. Every edit is documentation. This run applies ruled wordings and staleness fixes and decides
> nothing. No code changes. **If any expected result does not appear, stop at that step and report it, unless the step
> itself says what to do instead** (§2 checks 6 and 7, act 1 step 2, act 2 step 2, act 3 step 4). On a stop, never undo
> a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start, keeps a copy of its result, and restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's files in one commit (5 paths, this file among them), then checks the evidence
   pin, which reads the rulings log, and commits its artifact only if the check finds it moved (not expected).
3. **Act 2.** Applies the second gathered list (29 edits to `FRAMEWORK.md`, the L2 specification and the
   measurement-design specification) and commits the three files.
4. **Act 3.** Runs the guard runner again and compares it with act 0's copy. Equal: commits `guard_state.json` only if
   it differs from the committed one. Not equal: restores it, regenerates nothing, and reports the differences.
5. **Act 4.** Writes the report and lands it.

**What the run can make stale** [reading]: the targets are specification text. No commit has changed
`tools/audit/guard_state.json` since `5853143317` [checked by the writing session: `git log -1` on that path at the
start commit names `5853143317`, and its blob there equals the blob on disk, `e8b05d8fd8…`]. This is the first gathered run to edit `FRAMEWORK.md`: Edits 4 to 8 fall in
its §5 (L0 and L2 blocks), §9 (DP-O, DP-P) and §14.1. Four live guard runs belong to tools that name `FRAMEWORK.md`
[checked: `git grep` over `tools/audit/` at the start commit; a tool reaching the file under another spelling would
not be found]: `gen_withheld_family_reading.py --subject l2 --check` and `--subject l3
--check` locate the L2 and L3 question sentences, which no edit touches [checked at the tool and the edits];
`gen_derivation_boot_pack.py --check`, whose charter member renders §5 and §9, has stayed passing through the
`FRAMEWORK.md` edits of 2026-12-08 and 2026-12-11 (commits `bf49da3cc6`, `010ad22011`, `c3c0a8efbe`) [reading: from
`git log`; the tool records the L2 subject as spent, the others not read]; `gen_status_batch_bound.py --check` names the file only in a
comment [checked]. **Expected: act 3 equals act 0, except possibly in the stderr of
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
   `.git/refs/remotes/origin/master` both read `2a059a730b8d31e21703e0a0407dddeccec5dc6f` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_gathered_specification_fixes_second_run_2026_12_14.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The two standing checks** (R10 and R9; the rulings log, 2026-12-09, 08:09 and 08:05), each in its own call:
   `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`. Each must exit 0; otherwise STOP and report
   its whole output.
6. **The session-start values** (ruling 2 of 2026-11-27): for `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call: `git rev-parse 2a059a730b:<path>` and
   `git hash-object <path>` must print the same blob; `git cat-file -s <that blob>` gives its size; the Grep tool, in
   count mode, with the pattern `\r$` on the file gives the lines ending in a carriage return; the size plus that count
   must equal 12041, 122453 and 178409 respectively (the list's H3). All holding: none is read. Otherwise read the one
   that differs in full and report it; not a STOP. Declare that this route does not read modification times.
7. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cowork/rulings/cowork_rulings_log.md` | `8119281d6ee6db0ee121204bc250fd4792ec8e21` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `de1121f81ca97137463cb702bca2f27dc6a3858b` | modified |
   | `records/cowork/progress.md` | `066ac9a9dd04cb604abb5f19041a1fbb9dfc2d82` | modified |
   | `records/cowork/edit_lists/edit_list_gathered_specification_fixes_second_2026_12_14.md` | `185be990cdc4a0918afaa5cd1452f58c657b7508` | untracked |
   | `records/cc/instructions/cc_instruction_gathered_specification_fixes_second_run_2026_12_14.md` (this file) | the pin of check 4 | untracked |

   Also, each in its own call: `git rev-parse 2a059a730b:<path>` and `git hash-object <path>` both print the blob
   shown, and `changed_paths.py` does not list the path:

   | Path | Blob at the start commit and on disk |
   |---|---|
   | `FRAMEWORK.md` (target, act 2) | `7f10864529a37e189f8b149fc76d58713c5d695f` |
   | `cowork_derived_specification_l2_2026_10_10.md` (target, act 2) | `dc40e5cf7e312939f944d45737db2c7c89928507` |
   | `cowork_derived_specification_measurement_design_2026_12_09.md` (target, act 2) | `51abfc3fc9db709df58a335983d519687a963ad9` |
   | `tools/audit/guard_state.json` | `e8b05d8fd852ecf65f28621482c20e7345359a0d` |
   | `tools/audit/evidence_pin_membership.json` | `1c0f9fd7608db138b15a68ab3c7f92d53229697b` |
   | `tools/audit/stretch_verify/apply_edit_list.py` | `03821fa3e2b5da524c17707bf609aa3dbe1fa69f` |

   - **STOP class:** any tracked modification other than the *modified* rows above and
     `tools/audit/claude_md_finer_archive.json`; that archive file at a blob other than
     `1df4f20771b6782cbb965c293db4d445bc7ec892`; any blob above that differs; any untracked file under
     `records/cowork/`, `records/cc/reports/`, `ratification_surfaces/` or `reading_pass/` not in the table, other than
     a `__pycache__/` folder (rule 7) and the four report files git ignores (below); any untracked file under
     `records/cc/instructions/` other than this file and the `-1.md` file of rule 7 (untracked, never touched, not a
     STOP).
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
3. `git cat-file -p e8b05d8fd852ecf65f28621482c20e7345359a0d > "<scratchpad>/guard_committed.json"; echo "exit:$?"`
   (the start commit's `guard_state.json`), then
   `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_committed.json" "<scratchpad>/guard_s.json" > "<scratchpad>/cmp_s.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. **For the report only, not a STOP:** the start run's differences from the committed state.

**Act 1 — land the Cowork side's files, then check the evidence pin.**

1. Stage exactly the 5 paths of the first table in §2 check 7, each file by its own full path (never a folder), in one
   `git add` naming them all. `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`,
   read: exactly those 5. Commit, subject `record: the Cowork side's files of the gathered specification edits' second run: rulings log of 2026-12-14 (21:24 to 21:42), standing file, progress file, the second gathered list and this dispatch`.
   Push and verify. `git show --stat HEAD` into a scratchpad file: 3 modified, 2 added, nothing else. **Commit Z1.**
2. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
   **expected exit 0**, the output's first line `the evidence pin's class membership re-derives` (the writing
   session's run on the rulings log as it stands on disk). Exit 2: STOP. Exit 0: skip step 3 and commit nothing.
3. **Only on exit 1** (not expected; report it): run the writing form once,
   `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_write.txt" 2>&1; echo "exit:$?"`, then
   `--check` again into `<scratchpad>/pin_check2.txt`: it must exit 0, with the first line `the evidence pin's class
   membership re-derives`; otherwise STOP. Read `git diff -- tools/audit/evidence_pin_membership.json` (into a
   scratchpad file) and report every added and removed line. Stage that file alone; `changed_paths.py --staged`: that
   path alone. Commit, subject `record: evidence_pin_membership.json regenerated after the rulings log's entries of
   2026-12-14 entered the tree in <Z1's short hash>`. Push and verify. **Commit Z1b.**

**Act 2 — apply the second gathered list.** Each command in its own call.

1. `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_gathered_specification_fixes_second_2026_12_14.md . "<scratchpad>/apply_report.json" > "<scratchpad>/apply_out.txt" 2>&1; echo "exit:$?"`:
   **exit 0**. Read the output: its last line `outcome applied`, the line before it
   `checks C1=True C2=True C3=True C4=True`, 29 edit lines, numbered 1 to 29, each with `occurrences 1`, at these
   lines in turn: 3493, 3507, 3516, 393, 614, 1309, 1322, 1576, 1722, 985, 990, 3480, 3500, 3519, 207, 3906, 4153,
   4270, 4281, 4306, 4310, 4323, 4337, 4591, 4687, 5458, 56, 3409, 3224; and three file lines whose *after* parts read:

   | File | After: blob, bytes, line feeds |
   |---|---|
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `fc48147d97a7c53332d967cbb79b8a15da55247e` 709815 6792 |
   | `FRAMEWORK.md` | `76a468411dae40702db19790e0fdb21432c4a3b8` 207797 2630 |
   | `cowork_derived_specification_l2_2026_10_10.md` | `0040d3818771c6a4b7072fd82482aa716b2fe13a` 260485 2778 |

   With the Read tool on `<scratchpad>/apply_report.json`: its `combined` field is empty. Then `git hash-object` on
   each of the three files: the blobs above.
2. **Any miss in step 1, or exit other than 0:**
   `git restore --source=HEAD --staged --worktree FRAMEWORK.md cowork_derived_specification_l2_2026_10_10.md cowork_derived_specification_measurement_design_2026_12_09.md`,
   confirm with `changed_paths.py` and with the Glob tool that no file named `*.apply_edit_list.tmp` is left beside
   any of them, then skip to act 3.
3. Stage exactly those three files; `changed_paths.py --staged` into a scratchpad file: those three. Commit, subject
   exactly the list's H7: `spec: gathered fixes of 2026-12-14, second list: three stale L3 citations, six claims narrowed to their papers, n-hat degrees, mean log mass, an applied chord's degree, M-S48 (a)'s two mismatches, side A and side B (rulings of 2026-12-14, 21:24 to 21:42; documentation only)`.
   Push and verify. `git show --stat HEAD`: the three files, modified, nothing else. **Commit Z2.**

**Act 3 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does (`git hash-object -w`, then `git cat-file -p`)
   and record **the end-run blob**. Copy only: do not restore `guard_state.json` in this step.
2. `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool.
3. **If it exits 0** (one line ending `differences 0`, the end-run blob equal to the start-run blob) and the end-run
   blob is not `e8b05d8fd852ecf65f28621482c20e7345359a0d`: stage `tools/audit/guard_state.json` alone, subject
   `record: guard state after the gathered specification edits' second run, 2026-12-14`, push, verify,
   `git show --stat`: that path alone (**Commit Z3**). If it exits 0 and the blob equals that one, restore by rule 6
   and commit nothing.
4. **If it does not exit 0:** restore by rule 6, commit nothing, and put in the report, tool by tool, the full stdout
   and stderr of every run that differs, from the two scratchpad copies, and for each whether it passed or failed in
   each copy. Where a difference is the stderr of `tools/audit/gen_retirement_caller_check.py --check`, say whether
   the two stderr texts are equal once the case of the drive letter is ignored, by reading both at their lines in the
   two copies (no script). **A check that passes in act 0 and fails in act 3 is a STOP for the report's first line**
   (the run is over; nothing is undone): name it and give its whole output.

**Act 4 — the report**, `records/cc/reports/cc_report_gathered_specification_fixes_second_run_2026_12_14.md`, plain
English: the first checks (each value read, with the command); act 0's summary and its comparison with the committed
state; each commit with its `--stat`; the evidence-pin check's exit and first line; the applier's output (outcome,
checks, the edit lines, the file lines, the combined field); act 3's comparison output and blobs; the number of
untracked paths left; and the self-check: the diff of Z2 for each of its three files
(`git diff <parent> <commit> -- <file> > "<scratchpad>/diff_<n>.txt"`, read, not copied into the report), each re-read
against `docs/rules/self_check.md`, `docs/rules/conventions.md` and `DEFECT_TYPES.md` read whole, with the five items of
§1's order (ii). A finding is recorded for the Cowork side, not fixed. Keep commit and blob hashes out of the report's
last 25 non-empty lines (the filing-convention guard reads a document's closing lines for a hash beside words of the
kind *removed* or *retired*). Stage the report alone, subject
`report: the gathered specification edits' second run, 2026-12-14`, push, verify.

Your closing message says in short: which commits landed; the evidence-pin check's exit and whether Z1b landed;
whether the applier gave every expected result; whether act 3 equalled act 0 and whether `guard_state.json` was
committed; and, on a stop, at which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register, open-items status or tool, decides no algorithm and ratifies
nothing. It judges no edit; it reports what the applier did. It lands
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` and `records/cowork/progress.md` as they stand on disk and
does not edit them. It does not re-aim the decisions register's anchors (the standing file's Owed item 18). It runs no
tool's writing form except the guard runner, the applier, and the evidence-pin tool on act 1 step 3's branch, and
regenerates no other artifact. It does not run the standing landing run or the standing lighter applier run.
