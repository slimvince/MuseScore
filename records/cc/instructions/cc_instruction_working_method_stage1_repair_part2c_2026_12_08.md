# CC instruction — the working method's stage 1, repair part 2c: three notes at the moved session-start clauses, then the swap of `CLAUDE.md` and the standing file

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", items 1 and 2), model
> `claude-opus-5-5`, after verifying part 2b at the loose git objects. **Checked before handover, on container copies
> of the files as they stand on disk at the current commit `6e03268cd8`:** the edit list was applied by
> `tools/audit/stretch_verify/apply_edit_list.py` and gave the blobs in act 3; none of the three notes names a file,
> and none matches any wording the prune check or its recognizer flags (searched against every pattern of
> `gen_claude_md_prune_backlog.py`, `gen_governing_surface_spans.py` and `prune_at_amendment_lint.py`, and against
> every document name the delegation bar grades); the two files the swap brings in are, normalized to line feeds, the
> blobs of act 4; and `cmp_2c.py` passed on a simulated trial run and failed on four altered copies of it (another run
> changed, a changed check line, a changed exit code, a changed summary) and on a run equal to the baseline. The
> prediction of every guard run rests on the probe's trial swap (§0). The Cowork side writes this file and never runs
> it. **Algorithm: none.** Nothing here changes the analysis. **If any expected result does not appear, stop at that
> step and report it.** On a stop, never undo a commit.

## 0. What this run does, in plain words

This is the last part of repair part 2 (see `records/cowork/progress.md`; parts 2a and 2b landed, commits
`cd9e8f4906` to `6e03268cd8`). It does two things, in one commit:

1. **Three one-line notes** at the session-start clauses that moved unchanged to `docs/rules/` (edit list, act 3).
   Each says that the core standing instructions of 2026-12-08 do not carry that clause, and that the core says when
   the file is read: at rule (a) of `docs/rules/open_items_register.md`, and at the "Always read these two files"
   list and the six-span block of `docs/rules/build_and_test.md`. Each note is added at the end of an existing line,
   so no line of either file moves (the register's home checks cite lines in the first file).
2. **The swap** (act 4), as the probe did it: `CLAUDE_core_draft_2026_12_08.md` becomes `CLAUDE.md`, and
   `records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md` becomes
   `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, each by `git mv -f`. The two drafts are then gone; the
   long files' last versions stay in git.

**What the guards are predicted to do.** The probe
(`records/cc/reports/cc_report_working_method_stage1_check_probe_2026_12_08.md` §6) tried this exact swap, with the
same two blobs, and found nineteen runs that moved. Repair part 1 and parts 2a and 2b pointed every one of them at
`docs/rules/`, retired two, or (the register's home checks) took it off `CLAUDE.md` through the re-home; the prune
check is the one whose output still follows `CLAUDE.md`. So the prediction is: **every run equal to the baseline
except the prune check, whose first line becomes the core's figures**, `hits 0 (backlog 0, breach 0), near misses 1,
pointers 0` (as the probe measured the core). None of the 67 tools the guard runner runs names the standing file,
and in the probe's trial swap no run moved through it. The notes change no guard result: no
note carries a file name (the delegation bar and the reading re-pack count lines naming documents) or a flagged
wording (the prune check), and no line moves. **The evidence pin is not touched:** no ruling record lands, and it
reads no file this run changes. The guard classification does not change (no verdict moves); it is checked, not
regenerated.

The earlier instruction files, named below by these names:

- **the first dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md`;
- **the fourth dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fourth_run_2026_12_08.md`;
- **the fifth dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fifth_run_2026_12_08.md`;
- **the 2b report:** `records/cc/reports/cc_report_working_method_stage1_repair_part2b_2026_12_08.md`.

## 1. Rules for every act

Rules 1 to 5 of the first dispatch (§1), rules 6 and 7 of the fourth dispatch (§1), and rule 8 of the fifth dispatch
apply, with two changes. **(1) The JSON files of rule 6 are only `tools/audit/guard_state.json`.** **(2) The undo
of rule 6, wherever a step after act 2 says "undo and STOP", is this one command**, which also brings back the two
drafts the swap removes:

```
git restore --source=HEAD --staged --worktree CLAUDE.md CLAUDE_core_draft_2026_12_08.md records/cowork/handoff/cowork_rules_and_plan_in_force.md records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md docs/rules/open_items_register.md docs/rules/build_and_test.md; echo "exit:$?"
```

followed by `git hash-object` on each of the six paths, each in its own call, each giving its blob in §2 check 6, and
`changed_paths.py` showing no tracked modification but the permitted archive file and nothing staged. Read the three
sections with the Read tool before act 1.

**`CLAUDE.md` changes under this session in act 4.** It was loaded as project memory at the start; this session keeps
working under the file as it was loaded. Do not read `CLAUDE.md` after act 4 except by `git hash-object`.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. **`CLAUDE.md`** is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `6e03268cd8dcadcf59744ff57741518fbd48bdc6` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_working_method_stage1_repair_part2c_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start read:** exactly as §2 check 5 of
   `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`, with `<the start commit>` =
   `6e03268cd8…` and the expected sums `STATUS.md` **12,041**, `DECISIONS.md` **122,453**,
   `tools/audit/nongating_apparatus_rows.json` **178,409** (as in the 2b report §1).
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object` on each path below, **each in its own call**:

   | Path | Blob | Status in `changed_paths.py` |
   |---|---|---|
   | `records/cowork/progress.md` | the file now on disk; no expected value (written after the start commit) | modified |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part2c_edit_list_2026_12_08.md` | `b5a07e935c8a7edd66dd84faf7909f754c60d094` | untracked |
   | `CLAUDE.md` | `60d00376c00d133e2b673982aacf8f95e48f4093` | unchanged |
   | `CLAUDE_core_draft_2026_12_08.md` | `492f5d865de3d49648e2bbe3dcc98e6ac0132161` | unchanged (tracked) |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `92c9db179a129f41ca57cfdb9051da0c2b684348` | unchanged |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md` | `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525` | unchanged (tracked) |
   | `docs/rules/open_items_register.md` | `3e9270b54fb2647327733f55aa63b6d8165c8480` | unchanged |
   | `docs/rules/build_and_test.md` | `81178dc52e78f5e31c770ae34bfb334ed9d38dd2` | unchanged |
   | `tools/audit/guard_state.json` | `ca1131870e2198c29746494f243e2ad2260f96cc` | unchanged |
   | `tools/audit/guard_classification.json` | `83b849c06ba6020578ef32d7821fea7689711845` | unchanged |
   | `tools/audit/prune_at_amendment_lint.py` | `9d944b45e57b36f89ff148340f9ad3e327670214` | unchanged |
   | `tools/audit/claude_md_rule_triage.py` | `f4ca68d647f986796f4f0cea62bd86b298e0ff2b` | unchanged |

   Count with the Grep tool in count mode (pattern `\r$`): `guard_state.json` **0**; the two `docs/rules/` files
   **0** each; `CLAUDE_core_draft_2026_12_08.md` **174**; the rewrite **207**.

   - **STOP class:** as §2 check 6 of the first dispatch, except: the allowed untracked or modified files under
     `records/` are `progress.md` (modified), this file and its edit list (untracked), and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (untracked:
     not landed, not a stop). No tracked modification under `tools/` is allowed except the permitted exception
     `tools/audit/claude_md_finer_archive.json` (working tree and start commit both
     `1df4f20771b6782cbb965c293db4d445bc7ec892`).
   - **Listed, not landed, not a stop:** anything else. List it only if it differs from the 2b report §2 (397 records
     after X2; **400 expected here**: `progress.md`, this file and its edit list added).

## 3. The acts, in order

**Act 1 — land the three Cowork files.** Stage exactly `records/cowork/progress.md`, this file and its edit list.
`changed_paths.py --staged`: exactly those three. Commit, subject `record: progress.md and the stage-1 repair, part 2c,
with its edit list`. Push and verify. `git show --stat`: `progress.md` modified, the other two added, nothing else.
**Commit Y1.** `changed_paths.py`: 397 records, the only tracked modification the permitted archive file.

**Act 2 — the baseline (Q-B1), and the two scripts.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_qb1_out.txt" 2>&1; echo "exit:$?"`: exit 0. Copy the
   result to `<scratchpad>/guard_qb1.json` (`git hash-object -w`, then `git cat-file -p`), then restore
   `guard_state.json` by rule 7. **Expected: Q-B1 is the blob `ca1131870e2198c29746494f243e2ad2260f96cc`** (the 2b end
   state; Y1 adds no ruling record, so nothing moves). If it differs, compare it run by run with
   `git cat-file -p ca1131870e2198c29746494f243e2ad2260f96cc`. A longer stderr list for
   `gen_filing_convention_application.py --check` (FAIL in both) naming only files landed in Y1: list it, not a stop
   (Q-B1 stays the baseline). Any other difference: STOP, listing the differences (Y1 stands).
2. Write with the Write tool, exactly, the two files below.

`<scratchpad>/exp_lint_stdout.txt` (exactly these nineteen lines; only the first differs from the baseline; the names
longer than twenty characters are not padded):

```
  CLAUDE.md            hits  0 (backlog 0, breach 0), near misses  1, pointers   0  <= enrolled scope
  docs/rules/autonomous_operation.md hits  0 (backlog 0, breach 0), near misses  0, pointers   0  <= enrolled scope
  docs/rules/bash_rules.md hits  0 (backlog 0, breach 0), near misses  1, pointers   0  <= enrolled scope
  docs/rules/build_and_test.md hits  0 (backlog 0, breach 0), near misses  0, pointers   0  <= enrolled scope
  docs/rules/conventions.md hits  2 (backlog 2, breach 0), near misses  2, pointers   0  <= enrolled scope
  docs/rules/decisions_register.md hits  0 (backlog 0, breach 0), near misses  1, pointers   0  <= enrolled scope
  docs/rules/gate_and_preset_policy.md hits  0 (backlog 0, breach 0), near misses  0, pointers   3  <= enrolled scope
  docs/rules/guiding_principles.md hits  0 (backlog 0, breach 0), near misses  0, pointers   3  <= enrolled scope
  docs/rules/local_patches.md hits  0 (backlog 0, breach 0), near misses  0, pointers   0  <= enrolled scope
  docs/rules/open_items_register.md hits  1 (backlog 1, breach 0), near misses  0, pointers   2  <= enrolled scope
  docs/rules/project_context.md hits  0 (backlog 0, breach 0), near misses  0, pointers   0  <= enrolled scope
  docs/rules/score_corpora.md hits  0 (backlog 0, breach 0), near misses  0, pointers   0  <= enrolled scope
  docs/rules/scoring_model_rules.md hits  0 (backlog 0, breach 0), near misses  0, pointers   0  <= enrolled scope
  docs/rules/self_check.md hits  0 (backlog 0, breach 0), near misses  0, pointers   0  <= enrolled scope
  OPEN_ITEMS.md        hits  2 (backlog 2, breach 0), near misses  4, pointers 134
  DECISIONS.md         hits  0 (backlog 0, breach 0), near misses  2, pointers   0
  STATUS.md            hits  0 (backlog 0, breach 0), near misses  1, pointers   2
  BUILD_AND_TEST.md    hits  0 (backlog 0, breach 0), near misses  0, pointers   8
  CLAUDE.md: PASS — 0 breach(es) in the enrolled scope
```

`<scratchpad>/cmp_2c.py` (it passes only if the second guard state differs from the first exactly in the prune
check's output, which must equal the nineteen lines above):

```python
import sys, json
# python cmp_2c.py <Q-B1 guard_state> <Q-B2 guard_state> <exp_lint_stdout.txt>
a = json.load(open(sys.argv[1], encoding="utf-8")); b = json.load(open(sys.argv[2], encoding="utf-8"))
exp = open(sys.argv[3], encoding="utf-8").read().split("\n")[:-1]
LINT = ("tools/audit/prune_at_amendment_lint.py", ("--check",))
bad = []
def key(r): return (r["tool"], tuple(r["args"]))
if [key(r) for r in a["runs"]] != [key(r) for r in b["runs"]]: bad.append(("run list", "differs"))
else:
    for x, y in zip(a["runs"], b["runs"]):
        if key(x) == LINT:
            want = dict(x); want["stdout"] = exp
            if y != want: bad.append(("lint run", [k for k in y if y.get(k) != want.get(k)]))
            if x["stdout"] == exp: bad.append(("lint run", "Q-B1 already equal to the expected lines"))
        elif x != y:
            bad.append(("run differs", key(x)))
for k in a:
    if k != "runs" and a[k] != b[k]: bad.append(("top level", k))
if list(a) != list(b): bad.append(("top-level keys", list(b)))
for x in bad: print("BAD", x)
s = b["summary"]
print("runs", len(a["runs"]), "->", len(b["runs"]), "summary", s["run"], s["passing"], s["failing"], s["historical_records"], "bad", len(bad))
sys.exit(1 if bad else 0)
```

**Act 3 — the three notes (nothing committed yet).** `python -I tools/audit/stretch_verify/apply_edit_list.py
records/cc/instructions/cc_instruction_working_method_stage1_repair_part2c_edit_list_2026_12_08.md .
"<scratchpad>/apply_report.json"; echo "exit:$?"`. **Expected:** exit 0, outcome `applied`, C1 to C4 true, 3 edits,
none combined, each one line to one line, at lines 29, 8 and 28, and these files, each also confirmed by
`git hash-object` in its own call, and each with Grep count 0 for `\r$`; otherwise undo and STOP:

| File | Before | After |
|---|---|---|
| `docs/rules/open_items_register.md` | `3e9270b5…` (12,989 bytes, 148 LF) | `37746e6cf8a91e02846f6f9ac29c1dd3b353123c` (13,140, 148 LF) |
| `docs/rules/build_and_test.md` | `81178dc5…` (6,020, 91 LF) | `7102cf55c96800025c1f0af0d53d5c75633df835` (6,357, 91 LF) |

**Act 4 — the swap (nothing committed yet).** Each in its own call:

1. `git mv -f CLAUDE_core_draft_2026_12_08.md CLAUDE.md; echo "exit:$?"`: exit 0.
2. `git mv -f records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md records/cowork/handoff/cowork_rules_and_plan_in_force.md; echo "exit:$?"`:
   exit 0.
3. `git hash-object CLAUDE.md; echo "exit:$?"`: `492f5d865de3d49648e2bbe3dcc98e6ac0132161`.
4. `git hash-object records/cowork/handoff/cowork_rules_and_plan_in_force.md; echo "exit:$?"`:
   `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525`.
5. With the Glob tool: `CLAUDE_core_draft_2026_12_08.md` and
   `records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md` are not found.
6. `changed_paths.py --staged` (into a scratchpad file): the two swaps and nothing else, in whatever form the tool
   reports a move (the two drafts gone, `CLAUDE.md` and the standing file changed). `changed_paths.py`: besides
   those, the tracked modifications are the two `docs/rules/` files and the archive file.

Any miss: undo and STOP.

**Act 5 — the trial run (Q-B2) (nothing committed yet).**

1. Run the guard runner into `guard_qb2_out.txt`: exit 0. Copy `guard_state.json` to `<scratchpad>/guard_qb2.json`,
   then restore it by rule 7.
2. `python "<scratchpad>/cmp_2c.py" "<scratchpad>/guard_qb1.json" "<scratchpad>/guard_qb2.json"
   "<scratchpad>/exp_lint_stdout.txt"; echo "exit:$?"`: **exit 0**, last line `runs 76 -> 76 summary 76 63 13 27
   bad 0`. In plain words: every run is equal in exit code, verdict, stdout and stderr, except the prune check, whose
   output is the nineteen lines above, its `CLAUDE.md` line now the core's.
3. `python tools/audit/gen_guard_classification.py --check > "<scratchpad>/gc_check.txt" 2>&1; echo "exit:$?"`:
   **exit 0, one line `the guard classification re-derives`.**

Any miss in act 5: undo and STOP, and list the differences tool by tool (the full stdout and stderr of every run that
differs, from the two scratchpad copies).

**Act 6 — commit, then the end-state run.** Push and verify after each commit.

- **Y2** `rules: the core CLAUDE.md and the present-state standing file swapped in, with three notes at the moved
  session-start clauses` — `git add docs/rules/open_items_register.md docs/rules/build_and_test.md; echo "exit:$?"`
  (the swaps are already staged), then `changed_paths.py --staged`: exactly the six paths of the undo in §1, then
  commit. `git show --stat`: those six paths and nothing else (a move printed in the `{… => …}` form is the same).

`changed_paths.py`: no tracked modification left but the archive file. Then run the guard runner once more (Q-B3):
`git hash-object tools/audit/guard_state.json` must equal the Q-B2 blob, and a run-by-run comparison with Q-B2 must
show no difference. If all holds:

- **Y3** `record: guard state after the stage-1 repair, part 2c` — `tools/audit/guard_state.json`.

If not: restore it by rule 7, list the differences, commit nothing further except the report.

**Act 7 — the report**, `records/cc/reports/cc_report_working_method_stage1_repair_part2c_2026_12_08.md`, plain
English: the first checks (with the Grep counts); each commit and its `--stat`; Q-B1's blob; the applier report
(per-file lines, checks, edit lines); act 4 step by step; act 5 steps 2 and 3; Q-B2 against Q-B3; and the self-check
(the Y2 diff of the two `docs/rules/` files re-read against `docs/rules/self_check.md`; the two swapped files are
checked by blob only). Stage it alone, subject `report: the working method's stage-1 repair, part 2c`, push, verify.

Your closing message says in short: which commits landed; whether Q-B1 equalled the 2b end state; whether the edit
list and the swap gave the predicted blobs; whether `cmp_2c.py` passed; whether the classification re-derived;
whether Q-B3 equalled Q-B2; and, on a stop, at which step and why.

## 4. What this run does not do

It changes no specification, no analysis code, no register and no tool. It edits no `docs/rules/` file except
through the edit list, and changes `CLAUDE.md` and the standing file only by the two moves of act 4; it edits neither
swapped-in file. It regenerates nothing except the guard state: not the evidence pin, not the guard classification,
not `prune_at_amendment_lint.json`, `phase1p_delegation_bar.json` or `home_classification.json`. It does not
`git add` `tools/audit/claude_md_finer_archive.json`.
