# CC instruction — the working method's stage 1, repair part 2b: the delegation bar, the reading re-pack and the prune check read `CLAUDE.md`'s ruled text in `docs/rules` (no swap)

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", items 1 and 2), model
> `claude-opus-5-5`, after verifying part 2a at the loose git objects. **Checked before handover, on container copies
> of the files as they stand on disk at the current commit `09214b695a`:** the edit list was applied by
> `tools/audit/stretch_verify/apply_edit_list.py` and gave the blobs in act 3, and each edited tool compiles; for every
> home document the delegation bar grades and for every document the reading re-pack has read, the number of lines
> naming it is the same in `CLAUDE.md` as in the thirteen `docs/rules/` files together; the prune check's scan,
> re-implemented in a read-only script that reproduces its committed `CLAUDE.md` figures (3 hits, all pre-rule backlog,
> 4 near misses, 8 pointers) and the core's (0, 1, 0), gives the same totals over the thirteen files, with no breach;
> the prediction script of act 4 gave the blob there; and `cmp_2b.py` passed on a simulated trial run and failed on
> four altered copies of it (another run changed, a changed check line, a changed count, a changed exit code). The
> readers of every file this run changes were searched for in every `.py` under `tools/audit/`; the result is in §0.
> The Cowork side writes this file and never runs it. **Algorithm: none.** Nothing here changes the analysis. **If any
> expected result does not appear, stop at that step and report it.** On a stop, never undo a commit.

## 0. What this run does, in plain words

Repair part 2 is split in three (see `records/cowork/progress.md`). Part 2a landed (commits `cd9e8f4906` to
`09214b695a`). This run, **2b**, points the remaining checks that read `CLAUDE.md`'s ruled text at the `docs/rules/`
files that text was moved to unchanged, so that the swap in part 2c does not change what they read. It touches no
register and swaps nothing.

1. **One home for the file set.** `tools/audit/claude_md_rule_triage.py` already decides, in
   `is_governing_rules_home()`, that `CLAUDE.md` and the `docs/rules/` files are the same rules (part 1). Beside it,
   edit 1 adds `governing_rules_files()`: the `docs/rules/*.md` files, sorted, as they stand in the tree. The two tools
   below take the set from it (#6).
2. **The delegation bar** (`tools/audit/decisions/gen_phase1p_delegation_bar.py`, which `gen_home_classification.py`
   and `gen_retired_subject_moves.py` import). Its three user-ratified surfaces become `ARCHITECTURE.md`, the thirteen
   `docs/rules/` files, and `cowork_engage_arc_plan.md` (edit 2), and the two live grades whose delegation stood in
   `CLAUDE.md` are located in the file it now stands in (edits 3 and 4: `docs/rules/scoring_model_rules.md` line 8 and
   `docs/rules/guiding_principles.md` line 282, each found exactly once there). The retired grades are history and
   are not touched. **No result moves:** the bar's `--check` and the home classification's `--check` fail now and
   fail after it with the same output (their artifacts were already stale; every population entry whose recorded
   delegation names `CLAUDE.md` — D-278, D-279, D-311, D-321 to D-324 — is already in the classification's list of
   fields that do not re-derive), and `gen_retired_subject_moves.py --check` passes before and after. Neither stale
   artifact is regenerated.
3. **The reading re-pack** (`tools/audit/decisions/gen_reads5_repack.py`) counts the lines naming each read document
   in the same surfaces, imported from the delegation bar rather than from the historical
   `gen_phase1m_measurements.py`, which is not edited (edits 5 and 6). The counts are equal, so its live field does not
   move. One sentence of its artifact said the count reads `CLAUDE.md`; edit 7 adds where `CLAUDE.md`'s lines are now
   counted, and the artifact `tools/audit/decisions/reads5_repack.json` is regenerated: only that sentence changes.
4. **The prune check** (`tools/audit/prune_at_amendment_lint.py`) also scans the thirteen files, cut at `CLAUDE.md`'s
   own finer unit, and counts their breaches in the `CLAUDE.md` scope (edits 8 to 14). Its `--check` writes nothing;
   its output gains one line per file, and it still passes. Its artifact `prune_at_amendment_lint.json` is a report
   that no check reads; it is not regenerated here.
5. **Records the guard state.** The guard classification does not change (no verdict moves); it is checked, not
   regenerated.

**Readers of what this run changes** (every `.py` under `tools/audit/` searched by name):
`claude_md_rule_triage.py` — imported by `gen_retired_subject_moves.py` (the predicate and two tables only) and, after
this run, by the delegation bar and the prune check; `gen_phase1p_delegation_bar.py` — imported by the home
classification, `gen_retired_subject_moves.py`, `gen_specification_document_set.py` (which reads only its
`ARCHITECTURE.md` grades) and, after this run, the re-pack; the other importers (`gen_outstanding_delegations.py`,
`gen_reads4_oi326_application.py`) are on the historical list and are not run; `gen_discard_reach_split.py` reads the
import graph at the commit its artifact names, not the working tree; `reads5_repack.json` — read by
`gen_reads6_yield.py` (historical); `docs/rules/` and `CLAUDE.md` are not edited.

The earlier instruction files, named below by these names:

- **the first dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md`;
- **the fourth dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fourth_run_2026_12_08.md`;
- **the fifth dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fifth_run_2026_12_08.md`;
- **the 2a dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part2a_2026_12_08.md`;
- **the 2a report:** `records/cc/reports/cc_report_working_method_stage1_repair_part2a_2026_12_08.md`.

## 1. Rules for every act

Rules 1 to 5 of the first dispatch (§1), rules 6 and 7 of the fourth dispatch (§1), and rule 8 of the fifth dispatch
apply, with one change: **the JSON files of rule 6 are only `tools/audit/guard_state.json`.**
`tools/audit/decisions/reads5_repack.json` is restored by rule 6's `git restore` alone: carriage-return line ends are
its standing state on disk (577 lines today), as for the markdown files. The tools edited here are restored by rule
6's `git restore`. Read the three sections with the Read tool before act 1.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. **`CLAUDE.md`** is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `09214b695a0a7f1ad73bdceac3a1adb040349969` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_working_method_stage1_repair_part2b_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start read:** exactly as §2 check 5 of
   `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`, with `<the start commit>` =
   `09214b695a…` and the expected sums `STATUS.md` **12,041**, `DECISIONS.md` **122,453**,
   `tools/audit/nongating_apparatus_rows.json` **178,409** (as in the 2a report §1).
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object` on each path below, **each in its own call**:

   | Path | Blob | Status in `changed_paths.py` |
   |---|---|---|
   | `records/cowork/progress.md` | the file now on disk; no expected value (written after the start commit) | modified |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part2b_edit_list_2026_12_08.md` | `d68d1a27d4f609e5afb89a582ac6c8a279786be4` | untracked |
   | `CLAUDE.md` | `60d00376c00d133e2b673982aacf8f95e48f4093` | unchanged |
   | `CLAUDE_core_draft_2026_12_08.md` | `492f5d865de3d49648e2bbe3dcc98e6ac0132161` | unchanged (tracked) |
   | `tools/audit/claude_md_rule_triage.py` | `d035fc5490a71c68453a6ea0e51e4c7efef6aaa4` | unchanged |
   | `tools/audit/decisions/gen_phase1p_delegation_bar.py` | `592d47a1ddc9b78ed2277d8b379e8ec895f46f2b` | unchanged |
   | `tools/audit/decisions/gen_reads5_repack.py` | `1e52d8eebbb40bd2ae6bbe9cceee2fe54551e9e5` | unchanged |
   | `tools/audit/prune_at_amendment_lint.py` | `386176274ea815fdba6ad2aca1c434dce9e4e7d4` | unchanged |
   | `tools/audit/decisions/gen_home_classification.py` | `12f0ce1568ab673df6a16e70d3939c0dea0eb412` | unchanged |
   | `tools/audit/decisions/gen_retired_subject_moves.py` | `83d0256188ab262e89eb160552a59c95870b686c` | unchanged |
   | `tools/audit/decisions/reads5_repack.json` | `a7ac8d1c714943c197c175800600533b54439c47` | unchanged |
   | `tools/audit/decisions/phase1p_delegation_bar.json` | `57ba1b2969f237dc5ceebc13a946a883091b89c1` | unchanged |
   | `tools/audit/guard_state.json` | `0aef6ed0fd117e16506a8744d1415e836faca1ca` | unchanged |
   | `tools/audit/guard_classification.json` | `83b849c06ba6020578ef32d7821fea7689711845` | unchanged |
   | `docs/rules/guiding_principles.md` | `c7068b95b72906bb23f58f37f8353683d9a36504` | unchanged |
   | `docs/rules/scoring_model_rules.md` | `b0d8de40e876aead1d9d70c2f33cfc0d6b3036bf` | unchanged |
   | `docs/rules/conventions.md` | `f6981483dc3a35cbd6d05c22e15a2cf39bcec997` | unchanged |
   | `docs/rules/open_items_register.md` | `3e9270b54fb2647327733f55aa63b6d8165c8480` | unchanged |

   Also list `docs/rules` with the Glob tool (pattern `docs/rules/*.md`): **exactly these thirteen files**:
   `autonomous_operation.md`, `bash_rules.md`, `build_and_test.md`, `conventions.md`, `decisions_register.md`,
   `gate_and_preset_policy.md`, `guiding_principles.md`, `local_patches.md`, `open_items_register.md`,
   `project_context.md`, `score_corpora.md`, `scoring_model_rules.md`, `self_check.md`. Count with the Grep tool in
   count mode (pattern `\r$`): `guard_state.json` **0**, each of the four tools **0**, `reads5_repack.json` **577**.

   - **STOP class:** as §2 check 6 of the first dispatch, except: the allowed untracked or modified files under
     `records/` are `progress.md` (modified), this file and its edit list (untracked), and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (untracked:
     not landed, not a stop). No tracked modification under `tools/` is allowed except the permitted exception
     `tools/audit/claude_md_finer_archive.json` (working tree and start commit both
     `1df4f20771b6782cbb965c293db4d445bc7ec892`).
   - **Listed, not landed, not a stop:** anything else. List it only if it differs from the 2a report §2 (397 records
     after W3; **400 expected here**: `progress.md`, this file and its edit list added).

## 3. The acts, in order

**Act 1 — land the three Cowork files.** Stage exactly `records/cowork/progress.md`, this file and its edit list.
`changed_paths.py --staged`: exactly those three. Commit, subject `record: progress.md and the stage-1 repair, part 2b,
with its edit list`. Push and verify. `git show --stat`: `progress.md` modified, the other two added, nothing else.
**Commit X1.** `changed_paths.py`: 397 records, the only tracked modification the permitted archive file.

**Act 2 — the baseline (Q-B1), and the scripts.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_qb1_out.txt" 2>&1; echo "exit:$?"`: exit 0. Copy the
   result to `<scratchpad>/guard_qb1.json` (`git hash-object -w`, then `git cat-file -p`), then restore
   `guard_state.json` by rule 7. **Expected: Q-B1 is the blob `0aef6ed0fd117e16506a8744d1415e836faca1ca`** (the 2a
   end state; X1 adds no ruling record, so nothing moves). If it differs, compare it run by run with
   `git cat-file -p 0aef6ed0fd117e16506a8744d1415e836faca1ca`. A longer stderr list for
   `gen_filing_convention_application.py --check` (FAIL in both) naming only files landed in X1: list it, not a stop
   (Q-B1 stays the baseline). Any other difference: STOP, listing the differences (X1 stands).
2. Write with the Write tool, exactly, the three files below.

`<scratchpad>/predict_reads5.py`:

```python
import json, sys, hashlib
raw = open(sys.argv[1], encoding='utf-8', newline='').read().replace('\r\n', '\n')
d0 = raw.encode('utf-8'); print('committed-form blob', hashlib.sha1(b'blob %d\0' % len(d0) + d0).hexdigest(), len(d0))
j = json.loads(raw)
assert json.dumps(j, indent=2, ensure_ascii=False) + "\n" == raw, 'roundtrip'
blk = j['why_the_regime_artifact_is_read_and_not_regenerated']
OLD = ("Delegations WRITTEN INTO USER-RATIFIED SURFACES. `named_in_a_user_ratified_surface_"
       "count` counts the lines of `ARCHITECTURE.md`, `CLAUDE.md` and "
       "`cowork_engage_arc_plan.md` that name a document. The user wrote six delegations on "
       "2026-08-03 (the OI-293 write list) and three more on 2026-08-04 (OI-327), and each "
       "one increments that count for the document it names.")
NEW = ("Delegations WRITTEN INTO USER-RATIFIED SURFACES. `named_in_a_user_ratified_surface_"
       "count` counts the lines of `ARCHITECTURE.md`, `CLAUDE.md` and "
       "`cowork_engage_arc_plan.md` that name a document; since 2026-12-08 the lines of "
       "`CLAUDE.md`'s ruled text are counted in the `docs/rules/` files it was moved to "
       "unchanged. The user wrote six delegations on "
       "2026-08-03 (the OI-293 write list) and three more on 2026-08-04 (OI-327), and each "
       "one increments that count for the document it names.")
assert blk['why_it_moved'] == OLD
blk['why_it_moved'] = NEW
t = json.dumps(j, indent=2, ensure_ascii=False) + "\n"
open(sys.argv[2], 'w', encoding='utf-8', newline='').write(t)
d = t.encode('utf-8'); print('reads5 predicted blob', hashlib.sha1(b'blob %d\0' % len(d) + d).hexdigest(), len(d))
```

`<scratchpad>/exp_lint_stdout.txt` (exactly these nineteen lines; the names longer than twenty characters are not
padded):

```
  CLAUDE.md            hits  3 (backlog 3, breach 0), near misses  4, pointers   8  <= enrolled scope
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

`<scratchpad>/cmp_2b.py` (it passes only if the second guard state differs from the first exactly in the prune
check's output, which must equal the nineteen lines above):

```python
import sys, json
# python cmp_2b.py <Q-B1 guard_state> <Q-B2 guard_state> <exp_lint_stdout.txt>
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

**Act 3 — the edit list (nothing committed yet).** `python -I tools/audit/stretch_verify/apply_edit_list.py
records/cc/instructions/cc_instruction_working_method_stage1_repair_part2b_edit_list_2026_12_08.md .
"<scratchpad>/apply_report.json"; echo "exit:$?"`. **Expected:** exit 0, outcome `applied`, C1 to C4 true, 14 edits,
none combined, at lines 647, 93, 150, 225, 104, 157, 231, 42, 91, 139, 192, 261, 271 and 303, and these files, each
also confirmed by `git hash-object` in its own call; otherwise undo and STOP:

| File | Before | After |
|---|---|---|
| `tools/audit/claude_md_rule_triage.py` | `d035fc54…` (63,591 bytes) | `f4ca68d647f986796f4f0cea62bd86b298e0ff2b` (64,202) |
| `tools/audit/decisions/gen_phase1p_delegation_bar.py` | `592d47a1…` (73,531) | `d4d8e6cdde9ab1d5708c12ed7992afd36efaf6e8` (74,049) |
| `tools/audit/decisions/gen_reads5_repack.py` | `1e52d8ee…` (23,303) | `644ba1fe7b889d4a9e681075b9c7716d85b8a5d5` (23,549) |
| `tools/audit/prune_at_amendment_lint.py` | `38617627…` (16,515) | `9d944b45e57b36f89ff148340f9ad3e327670214` (17,788) |

**Act 4 — the re-pack artifact (nothing committed yet).** Each in its own call, each ending `>
"<scratchpad>/<name>.txt" 2>&1; echo "exit:$?"`, the output read with the Read tool; any miss: undo and STOP.

| Step | Command | Expected |
|---|---|---|
| a | `git cat-file -p 09214b695a:tools/audit/decisions/reads5_repack.json > "<scratchpad>/old_reads5.json"` (one call), then `python "<scratchpad>/predict_reads5.py" "<scratchpad>/old_reads5.json" "<scratchpad>/pred_reads5.json"` | exit 0; `committed-form blob a7ac8d1c714943c197c175800600533b54439c47 23087` and `reads5 predicted blob a760144431ab4fc414a351cc9e12aac66addf459 23208` |
| b | `python tools/audit/decisions/gen_reads5_repack.py` | exit 0 |
| c | `git hash-object tools/audit/decisions/reads5_repack.json` | `a760144431ab4fc414a351cc9e12aac66addf459` |
| d | `python tools/audit/decisions/gen_reads5_repack.py --check` | exit 0; `reads5_repack.json re-derives` |
| e | `python tools/audit/changed_paths.py` | the tracked modifications are the four tools, `reads5_repack.json` and the archive file |

**Act 5 — the trial run (Q-B2) (nothing committed yet).**

1. Run the guard runner into `guard_qb2_out.txt`: exit 0. Copy `guard_state.json` to `<scratchpad>/guard_qb2.json`,
   then restore it by rule 7.
2. `python "<scratchpad>/cmp_2b.py" "<scratchpad>/guard_qb1.json" "<scratchpad>/guard_qb2.json"
   "<scratchpad>/exp_lint_stdout.txt"; echo "exit:$?"`: **exit 0**, last line `runs 76 -> 76 summary 76 63 13 27
   bad 0`. In plain words: every run is equal in exit code, verdict, stdout and stderr, except the prune check, whose
   output is the nineteen lines above. The delegation bar and the home classification fail as before with the same
   output; `gen_retired_subject_moves.py` and the re-pack pass as before.
3. `python tools/audit/gen_guard_classification.py --check > "<scratchpad>/gc_check.txt" 2>&1; echo "exit:$?"`:
   **exit 0, one line `the guard classification re-derives`.**

Any miss in act 5: undo and STOP, and list the differences tool by tool.

**Act 6 — commit, then the end-state run.** Each commit names its paths explicitly; push and verify after each; check
each `git show --stat` lists exactly its paths.

- **X2** `tools: the delegation bar, the reading re-pack and the prune check read CLAUDE.md's ruled text in docs/rules`
  — `tools/audit/claude_md_rule_triage.py`, `tools/audit/decisions/gen_phase1p_delegation_bar.py`,
  `tools/audit/decisions/gen_reads5_repack.py`, `tools/audit/prune_at_amendment_lint.py`,
  `tools/audit/decisions/reads5_repack.json`.

`changed_paths.py`: no tracked modification left but the archive file. Then run the guard runner once more (Q-B3):
`git hash-object tools/audit/guard_state.json` must equal the Q-B2 blob, and a run-by-run comparison with Q-B2 must
show no difference. If all holds:

- **X3** `record: guard state after the stage-1 repair, part 2b` — `tools/audit/guard_state.json`.

If not: restore it by rule 7, list the differences, commit nothing further except the report.

**Act 7 — the report**, `records/cc/reports/cc_report_working_method_stage1_repair_part2b_2026_12_08.md`, plain
English: the first checks (with the Glob listing and the Grep counts); each commit and its `--stat`; Q-B1's blob;
the applier report (per-file lines, checks, edit lines); act 4 step by step; act 5 steps 2 and 3; Q-B2 against Q-B3;
and the self-check (the X2 diff of the four tools re-read against `docs/rules/self_check.md`). Stage it alone, subject
`report: the working method's stage-1 repair, part 2b`, push, verify.

Your closing message says in short: which commits landed; whether Q-B1 equalled the 2a end state; whether the
re-pack artifact regenerated to the predicted blob; whether `cmp_2b.py` passed; whether the classification
re-derived; whether Q-B3 equalled Q-B2; and, on a stop, at which step and why.

## 4. What this run does not do

It changes no specification, no analysis code, no register and no `docs/rules/` file. It swaps nothing: `CLAUDE.md`,
the standing file and the two drafts stay as they are. It edits no tool except through the edit list, and regenerates
nothing except `reads5_repack.json` and the guard state. It does not regenerate `phase1p_delegation_bar.json`,
`home_classification.json`, `prune_at_amendment_lint.json` or the guard classification, and it does not run the home
classification or the delegation bar in writing mode. It does not edit `gen_phase1m_measurements.py` or any other
historical tool. It does not `git add` `tools/audit/claude_md_finer_archive.json`.
