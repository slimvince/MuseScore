# CC instruction — the gathered specification edits of 2026-12-14, first run: this step's files landed, the MP-3 list and the first gathered list applied with the established applier, the eleven checking records moved out of the measurement-design specification, guard runs at start and end

> Written 2026-12-14 by the Cowork session started 16:58 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a mechanical run whose results
> are predicted below wherever they have an expected value, so a stronger model would add nothing (R8 of the
> working-method redesign; the rulings log, 2026-12-09, 22:42). It carries out: the MP-3 edit list
> `records/cowork/edit_lists/edit_list_axis_mp3_picker_threshold_2026_12_14.md` (the rulings log, 2026-12-14, 13:29
> and 13:46; 4 edits, one file; **its Edit 2 changes the algorithm as the voice-leading axis specification defines
> it**); the first gathered list `records/cowork/edit_lists/edit_list_gathered_specification_fixes_first_2026_12_14.md`
> (3 documentation edits, two files); and the move ruled 2026-12-14, 16:56 (the rulings log), by the script
> `records/cowork/edit_lists/move_checking_records_out_of_measurement_design_2026_12_14.py`. It also lands the files of
> this step that are not in git: the rulings log, the standing file, the progress file, `docs/rules/conventions.md`,
> `CLAUDE.md`, the first gathered list, the move script and this file. It follows, act for act, the checked dispatch
> `records/cc/instructions/cc_instruction_chapter6_portion3_application_2026_12_14.md`, whose run landed (commits
> `8838d640f0`, `330984ac72`, `f7483ee3ca` and the report `cc777dede6`), with these changes: two edit lists applied in
> turn instead of one; the move as an act of its own; eight paths landed instead of six; and the evidence pin expected
> to re-derive at once (act 1 step 2).
>
> **Checked before handover** by the writing session: every blob in §2 was computed on the user's computer from the
> files as they stand, after the last of them was written; the applier was run by the Cowork side on copies of the
> three target files outside the repository, the MP-3 list first, and gave the results predicted in acts 2 and 3; the
> comparison script below was run on the first gathered list and exited 0 with the output predicted in act 3; the move
> script was run on a copy of the measurement-design file at the first list's expected blob, in a copy of the folders
> `records/cowork/measurement_design_ch4/` to `ch6/`, and gave the output predicted in act 4, and a second run on the
> result refused with exit 1, writing nothing; `gen_evidence_pin_membership.py --check` exited **0** on the user's
> computer with the rulings log as it stands on disk; `size_cap_check.py` and `upstream_push_disabled_check.py` exited
> 0 there; `cmp_guard.py` and `prove_split.py` below are byte for byte the scripts of the dispatch named above, their
> hashes `ee0d0089…` and `9a8fddbf…` recomputed by the writing session. **Not checked by a fresh reader:** the first
> gathered list's banner says why; the MP-3 list was checked by its writing session. The Cowork side writes this
> file, never runs it, and does not touch it or any file it names while it runs.
> **Algorithm:** the MP-3 list's Edit 2 changes the algorithm as the voice-leading axis specification defines it, as
> ruled and worded by the user (13:29 and 13:46); everything else is documentation. This run applies ruled wordings and
> a ruled move and decides nothing. No code changes. **If any expected result does not appear, stop at that step and
> report it, unless the step itself says what to do instead** (§2 checks 6 and 7, act 1 step 2, acts 2 to 4 step 2 or
> 3, act 5 step 4). On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start, keeps a copy of its result, and restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's files in one commit (8 paths, this file among them), then checks the evidence
   pin, which reads the rulings log, and commits its artifact only if the check finds it moved (not expected).
3. **Act 2.** Applies the MP-3 list (4 edits, the voice-leading axis specification) and commits that file.
4. **Act 3.** Applies the first gathered list (3 edits, the measurement-design and L2 specifications), proves with a
   comparison script that its Edit 2 changes no word, and commits the two files.
5. **Act 4.** Runs the move script, which moves the text of eleven sections of the measurement-design specification
   into six record files and proves the move byte for byte, and commits the seven files.
6. **Act 5.** Runs the guard runner again and compares it with act 0's copy. Equal: commits `guard_state.json` only if
   it differs from the committed one. Not equal: restores it, regenerates nothing, and reports the differences.
7. **Act 6.** Writes the report and lands it.

**What the run can make stale** [reading]: the targets are specification text, and act 4 adds six tracked files under
`records/cowork/`. No commit has changed `tools/audit/guard_state.json` since `864f9863be` (2026-12-12) [checked: its
blob at the current commit equals the blob on disk, `54c3099978…`, by the writing session]. **Expected: act 5 equals
act 0 except possibly in three places**, each handled as act 5 step 4 says: the stderr of
`tools/audit/gen_retirement_caller_check.py --check`, which has differed between guard runs only in the case of the
drive letter (a standing finding); the two artifact-inventory checks (`gen_artifact_inventory.py --check` and
`gen_artifact_inventory_surface.py --check`, both failing at the start commit), which may read the six new tracked
files; and checks that read `CLAUDE.md` or `docs/rules/conventions.md`, which act 1 commits (run by the writing
session in `--check` form on the working tree, `claude_md_rule_triage.py`, `gen_claude_md_growth.py`,
`gen_governing_surface_split.py --pair CLAUDE.md`, `gen_claude_md_finer_spans.py`, `gen_claude_md_finer_surface.py`,
`prune_at_amendment_lint.py`, `gen_derivation_boot_pack.py` and `gen_governing_surface_spans.py` exited 0;
`gen_governing_surface_readers.py` did not finish within the 60 seconds allowed there).

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities (no `git grep` either, and
   no `cat` of a scratchpad file: the repository's shell hook refuses it). Use `python tools/audit/changed_paths.py`
   instead of `git status`.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Never run a tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Run no tool in writing form except the guard runner, the applier in acts 2 and
   3, the move script in act 4, and `tools/audit/gen_evidence_pin_membership.py` only where act 1 step 3 says so. Edit
   no tool and no file this run lands.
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
   `.git/refs/remotes/origin/master` both read `cc777dede6095fd3553c254ff5b2f68e3efa8a34` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_gathered_specification_fixes_first_run_2026_12_14.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The two standing checks** (R10 and R9; the rulings log, 2026-12-09, 08:09 and 08:05), each in its own call:
   `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`. Each must exit 0; otherwise STOP and report
   its whole output.
6. **The session-start values** (ruling 2 of 2026-11-27): for `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call: `git rev-parse cc777dede6:<path>` and
   `git hash-object <path>` must print the same blob; `git cat-file -s <that blob>` gives its size; the Grep tool, in
   count mode, with the pattern `\r$` on the file gives the lines ending in a carriage return; the size plus that count
   must equal 12041, 122453 and 178409 respectively (the first gathered list's H3). All holding: none is read.
   Otherwise read the one that differs in full and report it; not a STOP. Declare that this route does not read
   modification times.
7. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cowork/rulings/cowork_rulings_log.md` | `257e3316d77247544050bdd302d9a73cf4ad2c8e` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `59284dd62609b06da1aaaf38dce5777589650b9a` | modified |
   | `records/cowork/progress.md` | `1d09637751256db85ac09f52cea28b2be21a211a` | modified |
   | `docs/rules/conventions.md` | `c08bfbc5e8ce50b05a7d445c6c17d14171ed9779` | modified |
   | `CLAUDE.md` | `8d7d00d4930de7762113200ff03674d38f11942e` | modified |
   | `records/cowork/edit_lists/edit_list_gathered_specification_fixes_first_2026_12_14.md` | `380f06e1eb68afc3a05cf58b348c0d841652d0fa` | untracked |
   | `records/cowork/edit_lists/move_checking_records_out_of_measurement_design_2026_12_14.py` | `3602a989261446b082f404082087af49f8fca078` | untracked |
   | `records/cc/instructions/cc_instruction_gathered_specification_fixes_first_run_2026_12_14.md` (this file) | the pin of check 4 | untracked |

   Also, each in its own call: `git rev-parse cc777dede6:<path>` and `git hash-object <path>` both print the blob
   shown, and `changed_paths.py` does not list the path:

   | Path | Blob at the start commit and on disk |
   |---|---|
   | `cowork_derived_specification_voice_leading_axis_2026_12_02.md` (target, act 2) | `81b9b90e6c9708ab1ef67f1644d194c4ae04790b` |
   | `cowork_derived_specification_measurement_design_2026_12_09.md` (target, acts 3 and 4) | `66abc12865c53259d8a590fa5cdd00b70418796a` |
   | `cowork_derived_specification_l2_2026_10_10.md` (target, act 3) | `c80bbd25c4cabccaa2d0710ed7f1d3c3a642384d` |
   | `records/cowork/edit_lists/edit_list_axis_mp3_picker_threshold_2026_12_14.md` | `0465f1af897c0debd2c4549f9874182200395c7a` |
   | `tools/audit/guard_state.json` | `54c3099978c6a0fe48601c4d710b703543b8160a` |
   | `tools/audit/evidence_pin_membership.json` | `1c0f9fd7608db138b15a68ab3c7f92d53229697b` |
   | `tools/audit/stretch_verify/apply_edit_list.py` | `03821fa3e2b5da524c17707bf609aa3dbe1fa69f` |

   Then, with the Glob tool: no folder `records/cowork/measurement_design_ch1/`, `ch2/` or `ch3/` exists, and no file
   matching `records/cowork/measurement_design_ch*/*_fresh_reader_checks_2026_12_14.md` exists. Otherwise STOP.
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

**Act 1 — land the Cowork side's files, then check the evidence pin.**

1. Stage exactly the 8 paths of the first table in §2 check 7, each file by its own full path (never a folder), in one
   `git add` naming them all. `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`,
   read: exactly those 8. Commit, subject `record: the Cowork side's files of the gathered specification edits' first run: rulings log, standing file, progress file, conventions and CLAUDE.md as ruled 2026-12-14, the first gathered list, the move script and this dispatch`.
   Push and verify. `git show --stat HEAD` into a scratchpad file: 5 modified, 3 added, nothing else. **Commit Z1.**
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

**Act 2 — apply the MP-3 list.** Each command in its own call.

1. `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_axis_mp3_picker_threshold_2026_12_14.md . "<scratchpad>/apply_report_mp3.json" > "<scratchpad>/apply_out_mp3.txt" 2>&1; echo "exit:$?"`:
   **exit 0**. Read the output: its last line `outcome applied`, the line before it
   `checks C1=True C2=True C3=True C4=True`, 4 edit lines each with `occurrences 1` (at lines 493, 565, 589 and 608),
   and one file line whose *after* part reads `1c84767508f9ffba5c2688238566f0e9cec5c824 200400 bytes 1592 LF` for
   `cowork_derived_specification_voice_leading_axis_2026_12_02.md`. With the Read tool on
   `<scratchpad>/apply_report_mp3.json`: its `combined` field is empty. Then `git hash-object` on that file: the blob
   above.
2. **Any miss in step 1, or exit other than 0:**
   `git restore --source=HEAD --staged --worktree cowork_derived_specification_voice_leading_axis_2026_12_02.md`,
   confirm with `changed_paths.py` and with the Glob tool that no file named `*.apply_edit_list.tmp` is left beside it,
   then skip to act 5 (acts 3 and 4 are not run).
3. Stage exactly that file; `changed_paths.py --staged` into a scratchpad file: that path alone. Commit, subject
   exactly the MP-3 list's H7: `spec: MP-3 (c) amended: Simple Picker's threshold as the first author's code computes it (the rulings of 2026-12-14, 13:29 and 13:46)`.
   Push and verify. `git show --stat HEAD`: that file, modified, nothing else. **Commit Z2.**

**Act 3 — apply the first gathered list and prove its Edit 2.** Each command in its own call.

1. Write with the Write tool, exactly, `<scratchpad>/prove_split.py` below (it ends with one line feed after its last
   line). `git hash-object "<scratchpad>/prove_split.py"` must print `9a8fddbf5231e2f3105178ff96f9c237e673ce20`;
   otherwise STOP. It reads only the edit list and writes nothing.

```python
import sys, re
# python prove_split.py <edit list> <edit number> ...: exit 0 only if, for each edit named, the new text equals the
# current text once the item numbers the new text adds ("  1. " and on, at a line start) and all line breaks and
# indentation are removed; the numbers must run 1, 2, 3 ... and the current text must hold none
text = open(sys.argv[1], encoding="utf-8").read()
heads = [(m.start(), int(m.group(1))) for m in re.finditer(r"(?m)^### Edit (\d+) — ", text)]
bad = 0
for want in map(int, sys.argv[2:]):
    found = [k for k, (p, n) in enumerate(heads) if n == want]
    if len(found) != 1:
        print("edit", want, "not found once"); bad += 1; continue
    k = found[0]; start = heads[k][0]
    end = heads[k + 1][0] if k + 1 < len(heads) else len(text)
    m = re.search(r"(?m)^## ", text[start:end])
    if m: end = start + m.start()
    blocks = re.findall(r"(?ms)^````\n(.*?)\n````$", text[start:end])
    if len(blocks) != 2:
        print("edit", want, "fenced blocks", len(blocks)); bad += 1; continue
    cur, new = blocks
    if re.search(r"(?m)^  \d+\. ", cur):
        print("edit", want, "current text already holds an item number"); bad += 1; continue
    labels = [int(x) for x in re.findall(r"(?m)^  (\d+)\. ", new)]
    if labels != list(range(1, len(labels) + 1)):
        print("edit", want, "item numbers do not run 1 to n:", labels); bad += 1; continue
    a = re.sub(r"\s+", " ", cur).strip()
    b = re.sub(r"\s+", " ", re.sub(r"(?m)^  \d+\. ", "", new)).strip()
    ok = a == b
    print("edit", want, "items", len(labels), "words", len(a.split(" ")), "equal", ok)
    if not ok: bad += 1
print("edits", len(sys.argv) - 2, "unequal or refused", bad)
sys.exit(1 if bad else 0)
```

2. `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_gathered_specification_fixes_first_2026_12_14.md . "<scratchpad>/apply_report_fixes.json" > "<scratchpad>/apply_out_fixes.txt" 2>&1; echo "exit:$?"`:
   **exit 0**. Read the output: its last line `outcome applied`, the line before it
   `checks C1=True C2=True C3=True C4=True`, 3 edit lines each with `occurrences 1` (at lines 5760, 6862 and 16), and
   two file lines whose *after* parts read:

   | File | After: blob, bytes, line feeds |
   |---|---|
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `16d20a6b0129c49620f11c695a0879f3fb85f71a` 850895 8177 |
   | `cowork_derived_specification_l2_2026_10_10.md` | `dc40e5cf7e312939f944d45737db2c7c89928507` 260262 2777 |

   With the Read tool on `<scratchpad>/apply_report_fixes.json`: its `combined` field is empty. Then `git hash-object`
   on each of the two files: the blobs above. **Any miss in this step, or exit other than 0:**
   `git restore --source=HEAD --staged --worktree cowork_derived_specification_measurement_design_2026_12_09.md cowork_derived_specification_l2_2026_10_10.md`,
   confirm with `changed_paths.py` and with the Glob tool that no file named `*.apply_edit_list.tmp` is left beside
   either, then skip to act 5 (act 4 is not run).
3. `python -I "<scratchpad>/prove_split.py" records/cowork/edit_lists/edit_list_gathered_specification_fixes_first_2026_12_14.md 2 > "<scratchpad>/prove_out.txt" 2>&1; echo "exit:$?"`:
   **exit 0**, read with the Read tool: two lines, `edit 2 items 0 words 2246 equal True` and
   `edits 1 unequal or refused 0`. **Otherwise:** restore the two files as step 2 says, commit nothing, and skip to act
   5.
4. Stage exactly those two files; `changed_paths.py --staged` into a scratchpad file: those two. Commit, subject
   exactly the list's H7: `spec: gathered fixes of 2026-12-14, first list: M-S62 (e)'s line citation brought up to date, the nine paragraphs of §C6.13's split re-wrapped with words unchanged, a bare part in the L2 banner made portion`.
   Push and verify. `git show --stat HEAD`: the two files, modified, nothing else. **Commit Z3.**

**Act 4 — move the eleven checking records out of the measurement-design specification.** Each command in its own
call.

1. `python -I records/cowork/edit_lists/move_checking_records_out_of_measurement_design_2026_12_14.py . 16d20a6b0129c49620f11c695a0879f3fb85f71a > "<scratchpad>/move_out.txt" 2>&1; echo "exit:$?"`:
   **exit 0**. Read the output with the Read tool: eleven lines opening `moved C1.6`, `moved C2.6`, `moved C3.6`,
   `moved C4.6`, `moved C5.6`, `moved C5.12`, `moved C5.18`, `moved C5.24`, `moved C6.6`, `moved C6.12`, `moved C6.18`;
   then `proof: every moved text equal in its record file; the specification rebuilt equals the start bytes`; then
   the lines below; and the last line `outcome moved`.

   | Line opening | Blob, bytes, line feeds |
   |---|---|
   | `specification cowork_derived_specification_measurement_design_2026_12_09.md:` (its *after* part) | `51abfc3fc9db709df58a335983d519687a963ad9` 709479 6790 |
   | `record records/cowork/measurement_design_ch1/ch1_fresh_reader_checks_2026_12_14.md:` | `de78903441d11de2d0990cffc0a37446827e77e0` 3997 39 |
   | `record records/cowork/measurement_design_ch2/ch2_fresh_reader_checks_2026_12_14.md:` | `541be077d29ea4047ae2135546497041e62478f4` 3735 39 |
   | `record records/cowork/measurement_design_ch3/ch3_fresh_reader_checks_2026_12_14.md:` | `afc11ddb7a064e230549b45fb3f1086876e9553c` 4193 42 |
   | `record records/cowork/measurement_design_ch4/ch4_fresh_reader_checks_2026_12_14.md:` | `9bd3685a89d45ac4e15ffe7e56a881cf8629110f` 6608 62 |
   | `record records/cowork/measurement_design_ch5/ch5_fresh_reader_checks_2026_12_14.md:` | `b6b290fefbdd3ec9c60841da0e4bf09f36f62df9` 67202 659 |
   | `record records/cowork/measurement_design_ch6/ch6_fresh_reader_checks_2026_12_14.md:` | `30e0f97ec47aaeca47a08253d81c4c8c978e6a48` 63272 638 |

   Then `git hash-object` on each of the seven files, each in its own call: the blobs above.
2. **Exit 1** (the script refused before writing anything): confirm with `changed_paths.py` that nothing changed
   since Z3, report the script's whole output, and skip to act 5. **Exit 2, or any other miss in step 1:** restore the
   specification with
   `git restore --source=HEAD --staged --worktree cowork_derived_specification_measurement_design_2026_12_09.md`,
   delete each record file the script wrote, by its full path, each in its own `rm` call, then each of the folders
   `records/cowork/measurement_design_ch1/`, `ch2/` and `ch3/` with `rmdir` if it is empty; confirm with
   `changed_paths.py` that nothing is listed beyond what was listed after Z3; report the script's whole output; skip to
   act 5.
3. Stage exactly the seven files, each by its full path; `changed_paths.py --staged` into a scratchpad file: those
   seven, one modified and six added. Commit, subject `spec: the eleven sections recording the fresh-reader checks moved out of the measurement-design specification into one record file per chapter under records/cowork/measurement_design_ch1/ to ch6/, words unchanged, each heading kept with a pointer line (the rulings log, 2026-12-14, 16:56)`.
   Push and verify. `git show --stat HEAD`: the specification modified and the six record files added, nothing else.
   **Commit Z4.**

**Act 5 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does (`git hash-object -w`, then `git cat-file -p`)
   and record **the end-run blob**. Copy only: do not restore `guard_state.json` in this step.
2. `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool.
3. **If it exits 0** (one line ending `differences 0`, the end-run blob equal to the start-run blob) and the end-run
   blob is not `54c3099978c6a0fe48601c4d710b703543b8160a`: stage `tools/audit/guard_state.json` alone, subject
   `record: guard state after the gathered specification edits' first run, 2026-12-14`, push, verify,
   `git show --stat`: that path alone (**Commit Z5**). If it exits 0 and the blob equals that one, restore by rule 6
   and commit nothing.
4. **If it does not exit 0:** restore by rule 6, commit nothing, and put in the report, tool by tool, the full stdout
   and stderr of every run that differs, from the two scratchpad copies, and for each whether it passed or failed in
   each copy. Where a difference is the stderr of `tools/audit/gen_retirement_caller_check.py --check`, say whether
   the two stderr texts are equal once the case of the drive letter is ignored, by reading both at their lines in the
   two copies (no script). **A check that passes in act 0 and fails in act 5 is a STOP for the report's first line**
   (the run is over; nothing is undone): name it and give its whole output.

**Act 6 — the report**, `records/cc/reports/cc_report_gathered_specification_fixes_first_run_2026_12_14.md`, plain
English: the first checks (each value read, with the command); act 0's summary and its comparison with the committed
state; each commit with its `--stat`; the evidence-pin check's exit and first line; the applier's output for each list
(outcome, checks, the file lines, the combined field); the comparison script's output; the move script's whole output;
act 5's comparison output and blobs; the number of untracked paths left; and the self-check: the diff of Z2, of Z3 for
each of its two files, and of Z4 for the specification
(`git diff <parent> <commit> -- <file> > "<scratchpad>/diff_<n>.txt"`, read, not copied into the report), and the
head of each of the six record files read with the Read tool to its first section heading, each re-read against
`docs/rules/self_check.md`, `docs/rules/conventions.md` and `DEFECT_TYPES.md` read whole, with the five items of §1's
order (ii). A finding is recorded for the Cowork side, not fixed. Keep commit and blob hashes out of the report's last
25 non-empty lines (the filing-convention guard reads a document's closing lines for a hash beside words of the kind
*removed* or *retired*). Stage the report alone, subject
`report: the gathered specification edits' first run, 2026-12-14`, push, verify.

Your closing message says in short: which commits landed; the evidence-pin check's exit and whether Z1b landed;
whether the applier, the comparison script and the move script gave every expected result; whether act 5 equalled
act 0 and whether `guard_state.json` was committed; and, on a stop, at which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register, open-items status or tool, decides no algorithm and ratifies
nothing. It judges no edit; it reports what the applier, the comparison script and the move script did. It lands
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`, `records/cowork/progress.md`, `CLAUDE.md` and
`docs/rules/conventions.md` as they stand on disk and does not edit them. It does not change any citation of the moved
sections. It runs no tool's writing form except the guard runner, the applier, the move script, and the evidence-pin
tool on act 1 step 3's branch, and regenerates no other artifact. It does not run the standing landing run or the
standing lighter applier run.
