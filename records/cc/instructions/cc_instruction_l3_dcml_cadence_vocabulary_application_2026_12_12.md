# CC instruction — the DCML cadence vocabulary declared at L3, 2026-12-12: this step's files landed, the edit list applied with the established applier, guard runs at start and end

> Written 2026-12-12 by the Cowork session started about 17:50 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a mechanical run whose results
> are predicted below wherever they have an expected value. It carries out the rulings log's entry of 2026-12-12, 17:45
> (`records/cowork/rulings/cowork_rulings_log.md`): the DCML cadence vocabulary enters the L3 specification and the
> measurement-design specification by the edit list
> `records/cowork/edit_lists/edit_list_l3_dcml_cadence_vocabulary_2026_12_12.md`. It follows, act for act, the checked
> dispatch `records/cc/instructions/cc_instruction_chapter5_portion2_census_placement_2026_12_12.md`, whose run landed
> without a stop, with two target files instead of one and 13 paths landed instead of 7.
>
> **Checked before handover** by the writing session: every blob in §2 was computed on the user's computer from the
> files as they stand; the applier was run by the Cowork side on copies of the two target files outside the repository
> and gave the results predicted in act 2; `cmp_guard.py` below is byte for byte the script of the dispatch named
> above, its hash `ee0d0089…` recomputed by the writing session. The Cowork side writes this file, never runs it, and
> does not touch it or any file it names while it runs. **Algorithm:** the edit list changes L3's algorithm as its
> specification defines it (a fourth declared cadence vocabulary, one more cadence-type view) and two rules of the
> measurement, as ruled at 17:45; this run applies the ruled wordings and decides nothing. No code changes.
> **If any expected result does not appear, stop at that step and report it, unless the step itself says what to do
> instead** (§2 check 5, act 2 step 1, act 3 steps 3 and 4). On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start, keeps a copy of its result, and restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's files of this step in one commit (13 paths, this file among them).
3. **Act 2.** Applies the edit list (12 edits) to two files with `tools/audit/stretch_verify/apply_edit_list.py` and
   commits them.
4. **Act 3.** Runs the guard runner again and compares it with act 0's copy. Equal: commits `guard_state.json` only if
   it differs from the committed one. Not equal: restores it, regenerates nothing, and reports the differences.
5. **Act 4.** Writes the report and lands it.

**What the application can make stale** [reading]: the target files are specification text, and the run of commit
`bc4610c2f1`, which changed the same two files, and the run of commit `c133237f09`, which changed the
measurement-design file, each left the guard state unchanged [relayed for the first from the dispatch named above;
checked for the second: `tools/audit/guard_state.json` at the start commit is the blob `1a675cb9…` that dispatch gave
for its own start commit]. **Expected: act 3 equals act 0.** The
earlier instructions predicted a possible difference in the stderr of `tools/audit/gen_retirement_caller_check.py
--check` (the case of the drive letter in its traceback's file paths, `c:\\s\\MS` against `C:\\s\\MS`); if it appears,
it is handled as act 3 step 4 says.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities (no `git grep` either).
   Use `python tools/audit/changed_paths.py` instead of `git status`.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Never run a tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Run no tool in writing form except the guard runner and the applier in act 2.
   Edit no tool.
5. Every push is `git push origin master; echo "exit:$?"`, verified by reading `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` with the Read tool: both must hold the new commit.
6. **Restoring `guard_state.json`**, wherever an act says so, is two calls:
   `git cat-file -p HEAD:tools/audit/guard_state.json > tools/audit/guard_state.json; echo "exit:$?"`, then
   `git add tools/audit/guard_state.json; echo "exit:$?"`. Confirm with the Grep tool that it has no line ending in a
   carriage return, and with `changed_paths.py` that it is not listed. Never `git restore` it.
7. Never stage `tools/audit/claude_md_finer_archive.json`, `tools/audit/changed_paths_establishment.json`, the
   untracked `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`, the
   untracked `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`, anything under
   `records/cowork/measurement_design_ch5/__pycache__/`, or anything under `scratch_artifacts/`.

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
   `.git/refs/remotes/origin/master` both read `4ee2f51e8a6b067a64deeda225aad39eab196aa1` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_l3_dcml_cadence_vocabulary_application_2026_12_12.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start values** (ruling 2 of 2026-11-27): for `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call: `git rev-parse 4ee2f51e8a:<path>` and
   `git hash-object <path>` must print the same blob; `git cat-file -s <that blob>` gives its size; the Grep tool, in
   count mode, with the pattern `\r$` on the file gives the lines ending in a carriage return; the size plus that count
   must equal 12041, 122453 and 178409 respectively (the edit list's H3). All holding: none is read. Otherwise read the
   one that differs in full and report it; not a STOP. Declare that this route does not read modification times.
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list (it lists the folder
   `records/cowork/l3_dcml_vocabulary/` as one untracked entry; its eight files are hashed one by one).

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cowork/progress.md` | `d484befaab300697af473c0badcb7244d93bfb04` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `8528d4883e5ca4be117648292efa1213feccbb2d` | modified |
   | `ratification_surfaces/cowork_l3_dcml_cadence_vocabulary_surface_2026_12_12.md` | `fc1ac15556113eef37a27ce181fada37719f8c4d` | untracked |
   | `records/cowork/l3_dcml_vocabulary/surface_reader_findings_2026_12_12.md` | `3916140851ff6f8270af777ccb381ad1b7d3bb0f` | untracked |
   | `records/cowork/l3_dcml_vocabulary/surface_first_draft_2026_12_12.md` | `24a775012b51f02fdff96cf84b2fa9925a76143d` | untracked |
   | `records/cowork/l3_dcml_vocabulary/surface_second_draft_2026_12_12.md` | `205c00c28579b95c6ecf8ca76efa731c263fde33` | untracked |
   | `records/cowork/l3_dcml_vocabulary/surface_second_reader_findings_2026_12_12.md` | `6167e52e571d3c5bf55b4b97a6dec4d00744e312` | untracked |
   | `records/cowork/l3_dcml_vocabulary/surface_third_draft_2026_12_12.md` | `152b6f4792f44e8f4d3273682eeab90d1bddcaf4` | untracked |
   | `records/cowork/l3_dcml_vocabulary/surface_third_reader_findings_2026_12_12.md` | `4905dd68604213868fe1563c468aafcf737288f7` | untracked |
   | `records/cowork/l3_dcml_vocabulary/surface_fourth_draft_2026_12_12.md` | `0443fca9a305eafc6f91167a098ebf207a1711d7` | untracked |
   | `records/cowork/l3_dcml_vocabulary/surface_fourth_reader_findings_2026_12_12.md` | `ca7e5b0c9b33f969a61ac79abbeeb8d51496a08e` | untracked |
   | `records/cowork/edit_lists/edit_list_l3_dcml_cadence_vocabulary_2026_12_12.md` | `0c4c10e7bd93beae666fd8770dcc164fefdcc79e` | untracked |
   | `records/cc/instructions/cc_instruction_l3_dcml_cadence_vocabulary_application_2026_12_12.md` (this file) | the pin of check 4 | untracked |

   The target files, `git hash-object` and `git rev-parse 4ee2f51e8a:<path>` in their own calls, both printing:

   | Target file | Blob at the start commit and on disk |
   |---|---|
   | `cowork_derived_specification_l3_2026_11_08.md` | `56c07cd70a52a0a3c2a42f05bf51e96da203dad9` |
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `139906b4009a72038a8b704f650c6a753ec0d5ee` |

   - **STOP class:** any tracked modification other than the *modified* rows above and
     `tools/audit/claude_md_finer_archive.json`; that archive file at a blob other than
     `1df4f20771b6782cbb965c293db4d445bc7ec892`; any blob above that differs; any untracked file under
     `records/cowork/`, `records/cc/reports/`, `ratification_surfaces/` or `reading_pass/` not in the table, other than
     `records/cowork/measurement_design_ch5/__pycache__/` (rule 7); any untracked file under `records/cc/instructions/`
     other than this file and the `-1.md` file of rule 7 (untracked, never touched, not a STOP).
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
3. `git cat-file -p 1a675cb9cdec98641bf9077e651c2a028d77e1d7 > "<scratchpad>/guard_committed.json"; echo "exit:$?"`
   (the start commit's `guard_state.json`), then
   `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_committed.json" "<scratchpad>/guard_s.json" > "<scratchpad>/cmp_s.txt" 2>&1; echo "exit:$?"`,
   read. **For the report only, not a STOP:** the start run's differences from the committed state.

**Act 1 — land the Cowork side's files.** Stage exactly the 13 paths of the table in §2 check 6, the eight files of
`records/cowork/l3_dcml_vocabulary/` each by its own path (never the folder), in one `git add` naming them all.
`python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`, read: exactly
those 13. Commit, subject `record: the Cowork side's files of the DCML cadence vocabulary for L3: surface, its drafts
and readers' findings, rulings log entry, edit list and dispatch of 2026-12-12`. Push and verify. `git show --stat HEAD`
into a scratchpad file: 2 modified, 11 added, nothing else. **Commit Z1.**

**Act 2 — apply the edit list.** Each command in its own call.

1. `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_l3_dcml_cadence_vocabulary_2026_12_12.md . "<scratchpad>/apply_report.json" > "<scratchpad>/apply_out.txt" 2>&1; echo "exit:$?"`:
   **exit 0**. Read the output: its last line `outcome applied`, the line before it
   `checks C1=True C2=True C3=True C4=True`, 12 edit lines each with `occurrences 1`, and two file lines whose *after*
   parts read:

   | File | After: blob, bytes, line feeds |
   |---|---|
   | `cowork_derived_specification_l3_2026_11_08.md` | `6b1d31e333f76f906c5a551cff46c271f6450deb` 286465 2500 |
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `e8e344089ee7a5a39dc9e7913e7e622ec9ea2021` 402585 3966 |

   With the Grep tool on `<scratchpad>/apply_report.json`: `"combined": []`. Then `git hash-object` on each file, in
   its own call: the blobs above. **Any miss in this step, or exit other than 0:**
   `git restore --source=HEAD --staged --worktree cowork_derived_specification_l3_2026_11_08.md cowork_derived_specification_measurement_design_2026_12_09.md`,
   confirm with `changed_paths.py` and with the Glob tool that no file named `*.apply_edit_list.tmp` is left beside
   either, then skip to act 3.
2. Stage exactly those two files; `changed_paths.py --staged` into a scratchpad file: those two. Commit, subject exactly
   the edit list's H7: `spec: the DCML cadence vocabulary declared at L3 as its fourth, two rules of the measurement and
   the descriptions brought up to date (ruling of 2026-12-12, 17:45)`. Push and verify. `git show --stat HEAD`: the two
   files, modified, nothing else. **Commit Z2.**

**Act 3 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does (`git hash-object -w`, then `git cat-file -p`)
   and record **the end-run blob**. Copy only: do not restore `guard_state.json` in this step.
2. `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read.
3. **If it exits 0** (one line ending `differences 0`, the end-run blob equal to the start-run blob) and the end-run
   blob is not `1a675cb9cdec98641bf9077e651c2a028d77e1d7`: stage `tools/audit/guard_state.json` alone, subject
   `record: guard state after the DCML cadence vocabulary was applied, 2026-12-12`, push, verify, `git show --stat`:
   that path alone (**Commit Z3**). If it exits 0 and the blob equals that one, restore by rule 6 and commit nothing.
4. **If it does not exit 0:** restore by rule 6, commit nothing, and put in the report, tool by tool, the full stdout
   and stderr of every run that differs, from the two scratchpad copies. Where the one difference is the stderr of
   `tools/audit/gen_retirement_caller_check.py --check`, say whether the two stderr texts are equal once the case of the
   drive letter is ignored, by reading both at their lines in the two copies (no script). Not a STOP.

**Act 4 — the report**, `records/cc/reports/cc_report_l3_dcml_cadence_vocabulary_application_2026_12_12.md`, plain
English: the first checks (each value read, with the command); act 0's summary and its comparison with the committed
state; each commit with its `--stat`; the applier's output (outcome, checks, the two file lines); act 3's comparison
output and blobs; the number of untracked paths left; and the self-check: the diff of Z2
(`git diff <Z1> <Z2> -- cowork_derived_specification_l3_2026_11_08.md cowork_derived_specification_measurement_design_2026_12_09.md > "<scratchpad>/z2_diff.txt"`,
read, not copied into the report) re-read against `docs/rules/self_check.md`, `docs/rules/conventions.md` and
`DEFECT_TYPES.md` read whole, with the five items of §1's order (ii). A finding is recorded for the Cowork side, not
fixed. Keep commit and blob hashes out of the report's last 25 non-empty lines (the filing-convention guard reads a
document's closing lines for a hash beside words of the kind *removed* or *retired*). Stage the report alone, subject
`report: the DCML cadence vocabulary application, 2026-12-12`, push, verify.

Your closing message says in short: which commits landed; whether the applier gave every expected result; whether act
3 equalled act 0 and whether `guard_state.json` was committed; and, on a stop, at which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register, open-items status or tool, decides no algorithm and ratifies
nothing. It judges no edit; it reports what the applier did. It does not touch
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`: the edit list's §3 is the next Cowork sitting's. It runs no
tool's writing form except the guard runner and the applier, and regenerates no other artifact. It does not run the
standing landing run or the standing lighter applier run.
