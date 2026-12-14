# CC instruction — chapter 6's voice-leading portion applied, 2026-12-14: this step's files landed, the evidence pin checked, the edit list applied with the established applier and its split proved, guard runs at start and end

> Written 2026-12-14 by the Cowork session started 15:59 on `records/cowork/progress.md` ("Next", item 3), model
> `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a mechanical run whose results
> are predicted below wherever they have an expected value, so a stronger model would add nothing (R8 of the
> working-method redesign; the rulings log, 2026-12-09, 22:42). It carries out the rulings log's entries of 2026-12-14,
> 15:26 to 15:57 (`records/cowork/rulings/cowork_rulings_log.md`): chapter 6's voice-leading portion is ratified, its
> adopted wordings and the split of two passages entered in the measurement-design and L2 specifications by the edit
> list `records/cowork/edit_lists/edit_list_measurement_design_chapter6_portion3_2026_12_14.md` (29 edits, two files).
> It also lands the files of this step that are not in git: the rulings log, the standing file, the progress file, the
> wordings adopted at 15:51, the edit list and this file. It follows, act for act, the checked dispatch
> `records/cc/instructions/cc_instruction_chapter6_portion2_application_2026_12_13.md`, whose run landed (commits
> `8052ee558f`, `c89e22d009` and the report `19188cb578`), with three changes: the two standing checks of
> `records/cc/instructions/cc_instruction_landing_chapter6_portion3_records_2026_12_14.md` (§2 check 5 here); two target
> files instead of one; and a comparison script in act 2 proving that the split changes no word (the ruling of 15:57).
>
> **Checked before handover** by the writing session: every blob in §2 was computed on the user's computer from the
> files as they stand, after the last of them was written; the applier was run by the Cowork side on copies of the two
> target files outside the repository and gave the results predicted in act 2; the comparison script below was run on
> the edit list and exited 0 with the output predicted in act 2; `gen_evidence_pin_membership.py --check` exited **1**
> on the user's computer with the rulings log as it stands on disk (`STALE vs the derivation: evidence_pin_membership.json
> does not re-derive`), so act 1 step 3's branch is expected; `size_cap_check.py` and `upstream_push_disabled_check.py`
> exited 0 there; `cmp_guard.py` below is byte for byte the script of the dispatch named above, its hash `ee0d0089…`
> recomputed by the writing session. **Not checked by a fresh reader:** the edit list's banner says why. The Cowork
> side writes this file, never runs it, and does not touch it or any file it names while it runs.
> **Algorithm:** none. The edit list enters rules of the measurement and documentation, and changes no ratified
> statement of the analysis's algorithm (each entry's *Algorithm*); this run applies the ruled wordings and decides
> nothing. No code changes. **If any expected result does not appear, stop at that step and report it, unless the step
> itself says what to do instead** (§2 check 7, act 1 steps 2 and 3, act 2 steps 2 and 3, act 3 step 4). On a stop,
> never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start, keeps a copy of its result, and restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's files of this step in one commit (6 paths, this file among them), then checks the
   evidence pin, which reads the rulings log, and commits its artifact only if the check finds it moved (expected).
3. **Act 2.** Applies the edit list (29 edits) to two files with `tools/audit/stretch_verify/apply_edit_list.py`, proves
   with a comparison script that ten of the edits change no word, and commits the two files.
4. **Act 3.** Runs the guard runner again and compares it with act 0's copy. Equal: commits `guard_state.json` only if
   it differs from the committed one. Not equal: restores it, regenerates nothing, and reports the differences.
5. **Act 4.** Writes the report and lands it.

**What the application can make stale** [reading]: the two target files are specification text. No commit has changed
`tools/audit/guard_state.json` since `864f9863be` (2026-12-12) [checked: its blob at the current commit equals the
blob on disk, `54c3099978…`, by the writing session]. **Expected: act 3 equals act 0, except possibly in one run.** The
last two runs found the stderr of `tools/audit/gen_retirement_caller_check.py --check` (a standing `KeyError`) differing
between guard runs only in the case of the drive letter in its traceback's file paths (`c:\\s\\MS` against
`C:\\s\\MS`); if it appears, it is handled as act 3 step 4 says.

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
   `.git/refs/remotes/origin/master` both read `167d436227025397c916de4e08514ac26aff245e` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_chapter6_portion3_application_2026_12_14.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The two standing checks** (R10 and R9; the rulings log, 2026-12-09, 08:09 and 08:05), each in its own call:
   `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`. Each must exit 0; otherwise STOP and report
   its whole output.
6. **The session-start values** (ruling 2 of 2026-11-27): for `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call: `git rev-parse 167d436227:<path>` and
   `git hash-object <path>` must print the same blob; `git cat-file -s <that blob>` gives its size; the Grep tool, in
   count mode, with the pattern `\r$` on the file gives the lines ending in a carriage return; the size plus that count
   must equal 12041, 122453 and 178409 respectively (the edit list's H3). All holding: none is read. Otherwise read the
   one that differs in full and report it; not a STOP. Declare that this route does not read modification times.
7. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cowork/rulings/cowork_rulings_log.md` | `3ea6a07f1127d67a3a5f9c8ab058b3e6cf8583a7` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `7fc6c05bf8fbe9ce1bf502a1ed65c3d36da26c2a` | modified |
   | `records/cowork/progress.md` | `11cfd70d2b9f76ac2873a6799f92c91929d59209` | modified |
   | `records/cowork/measurement_design_ch6/ch6_portion3_ratification_wordings_2026_12_14.md` | `54f995556417641007061b1ada361830fbdb6e98` | untracked |
   | `records/cowork/edit_lists/edit_list_measurement_design_chapter6_portion3_2026_12_14.md` | `66d7192e3e0452dcedaa6b053ac465ed0ff6c71c` | untracked |
   | `records/cc/instructions/cc_instruction_chapter6_portion3_application_2026_12_14.md` (this file) | the pin of check 4 | untracked |

   Also, each in its own call: `git rev-parse 167d436227:<path>` and `git hash-object <path>` both print the blob shown,
   and `changed_paths.py` does not list the path:

   | Path | Blob at the start commit and on disk |
   |---|---|
   | `cowork_derived_specification_measurement_design_2026_12_09.md` (target) | `fca4139a3de9b75efc4440361aa4b406fd8a1bc3` |
   | `cowork_derived_specification_l2_2026_10_10.md` (target) | `508b4e0d5d2b9979dec482c33aee4ccbe360c02f` |
   | `tools/audit/guard_state.json` | `54c3099978c6a0fe48601c4d710b703543b8160a` |
   | `tools/audit/evidence_pin_membership.json` | `caff59929450d13a171d4817bd956af158367bdc` |
   | `tools/audit/stretch_verify/apply_edit_list.py` | `03821fa3e2b5da524c17707bf609aa3dbe1fa69f` |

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

1. Stage exactly the 6 paths of the first table in §2 check 7, each file by its own full path (never a folder), in one
   `git add` naming them all. `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`,
   read: exactly those 6. Commit, subject `record: the Cowork side's files of chapter 6's voice-leading portion's ratification: rulings log, standing file, progress file, the wordings adopted at 15:51, edit list and dispatch of 2026-12-14`. Push and verify. `git show --stat HEAD` into a
   scratchpad file: 3 modified, 3 added, nothing else. **Commit Z1.**
2. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
   **expected exit 1**, the output's first line `STALE vs the derivation: evidence_pin_membership.json does not
   re-derive` (the writing session's run before landing). Exit 2: STOP. Exit 0: report it, skip step 3 and commit
   nothing.
3. **On exit 1** (the owed branch, expected): run the writing form once,
   `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_write.txt" 2>&1; echo "exit:$?"`, then
   `--check` again into `<scratchpad>/pin_check2.txt`: it must exit 0, with the first line `the evidence pin's class
   membership re-derives`; otherwise STOP. Read `git diff -- tools/audit/evidence_pin_membership.json` (into a
   scratchpad file) and report every added and removed line; it has no expected value. Stage that file alone;
   `changed_paths.py --staged`: that path alone. Commit, subject `record: evidence_pin_membership.json regenerated after
   the rulings log's entries of 2026-12-14 entered the tree in <Z1's short hash>`. Push and verify. **Commit Z1b.**

**Act 2 — apply the edit list and prove the split.** Each command in its own call.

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

2. `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_measurement_design_chapter6_portion3_2026_12_14.md . "<scratchpad>/apply_report.json" > "<scratchpad>/apply_out.txt" 2>&1; echo "exit:$?"`:
   **exit 0**. Read the output: its last line `outcome applied`, the line before it
   `checks C1=True C2=True C3=True C4=True`, 29 edit lines each with `occurrences 1`, and two file lines whose *after*
   parts read:

   | File | After: blob, bytes, line feeds |
   |---|---|
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `66abc12865c53259d8a590fa5cdd00b70418796a` 850895 8181 |
   | `cowork_derived_specification_l2_2026_10_10.md` | `c80bbd25c4cabccaa2d0710ed7f1d3c3a642384d` 260259 2777 |

   With the Read tool on `<scratchpad>/apply_report.json`: its `combined` field holds one change, the edit numbers 3
   and 8 (Edit 8 splits a line inside Edit 3's new text; the edit list's §1 item 6). Then `git hash-object` on each of
   the two files: the blobs above. **Any miss in this step, or exit other than 0:**
   `git restore --source=HEAD --staged --worktree cowork_derived_specification_measurement_design_2026_12_09.md cowork_derived_specification_l2_2026_10_10.md`,
   confirm with `changed_paths.py` and with the Glob tool that no file named `*.apply_edit_list.tmp` is left beside
   either, then skip to act 3.
3. `python -I "<scratchpad>/prove_split.py" records/cowork/edit_lists/edit_list_measurement_design_chapter6_portion3_2026_12_14.md 4 5 6 7 8 9 10 11 12 21 > "<scratchpad>/prove_out.txt" 2>&1; echo "exit:$?"`:
   **exit 0**, read with the Read tool: ten lines `edit <n> items <k> words <w> equal True`, with `items 0` for
   edits 4 to 12 and `items 12` for edit 21, and the last line `edits 10 unequal or refused 0`. **Otherwise:** restore
   the two files as step 2 says, commit nothing, and skip to act 3.
4. Stage exactly those two files; `changed_paths.py --staged` into a scratchpad file: those two. Commit, subject
   exactly the edit list's H7: `spec: chapter 6's voice-leading portion applied: the rulings of 2026-12-14, 15:26 to 15:57 written into the measurement-design and L2 specifications, the portion's status lines and the banner's clause made ratified, the banner's former wordings removed, two passages split with words unchanged`.
   Push and verify. `git show --stat HEAD`: the two files, modified, nothing else. **Commit Z2.**

**Act 3 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does (`git hash-object -w`, then `git cat-file -p`)
   and record **the end-run blob**. Copy only: do not restore `guard_state.json` in this step.
2. `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool.
3. **If it exits 0** (one line ending `differences 0`, the end-run blob equal to the start-run blob) and the end-run
   blob is not `54c3099978c6a0fe48601c4d710b703543b8160a`: stage `tools/audit/guard_state.json` alone, subject
   `record: guard state after chapter 6's voice-leading portion was applied, 2026-12-14`, push, verify,
   `git show --stat`: that path alone (**Commit Z3**). If it exits 0 and the blob equals that one, restore by rule 6
   and commit nothing.
4. **If it does not exit 0:** restore by rule 6, commit nothing, and put in the report, tool by tool, the full stdout
   and stderr of every run that differs, from the two scratchpad copies. Where the one difference is the stderr of
   `tools/audit/gen_retirement_caller_check.py --check`, say whether the two stderr texts are equal once the case of the
   drive letter is ignored, by reading both at their lines in the two copies (no script). If act 1 step 3 ran, the
   evidence-pin run may differ as well; report it. Not a STOP.

**Act 4 — the report**, `records/cc/reports/cc_report_chapter6_portion3_application_2026_12_14.md`, plain English:
the first checks (each value read, with the command); act 0's summary and its comparison with the committed state;
each commit with its `--stat`; the evidence-pin check's exits and first lines, and on act 1 step 3's branch the lines
the regeneration added and removed; the applier's output (outcome, checks, the two file lines, the combined change);
the comparison script's output; act 3's comparison output and blobs; the number of untracked paths left; and the
self-check: the diff of Z2 for each of the two files
(`git diff <Z1 or Z1b> <Z2> -- <file> > "<scratchpad>/z2_diff_<n>.txt"`, read, not copied into the report) re-read
against `docs/rules/self_check.md`, `docs/rules/conventions.md` and `DEFECT_TYPES.md` read whole, with the five items
of §1's order (ii). A finding is recorded for the Cowork side, not fixed. Keep commit and blob hashes out of the
report's last 25 non-empty lines (the filing-convention guard reads a document's closing lines for a hash beside words
of the kind *removed* or *retired*). Stage the report alone, subject
`report: chapter 6's voice-leading portion application, 2026-12-14`, push, verify.

Your closing message says in short: which commits landed; the evidence-pin check's exits and whether Z1b landed;
whether the applier and the comparison script gave every expected result; whether act 3 equalled act 0 and whether
`guard_state.json` was committed; and, on a stop, at which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register, open-items status or tool, decides no algorithm and ratifies
nothing. It judges no edit; it reports what the applier and the comparison script did. It lands
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` and `records/cowork/progress.md` as they stand on disk and
does not edit them. It does not apply the MP-3 edit list
(`records/cowork/edit_lists/edit_list_axis_mp3_picker_threshold_2026_12_14.md`), which waits for the next gathered
specification-edit run. It runs no tool's writing form except the guard runner, the applier, and the evidence-pin tool
on act 1 step 3's branch, and regenerates no other artifact. It does not run the standing landing run or the standing
lighter applier run.
