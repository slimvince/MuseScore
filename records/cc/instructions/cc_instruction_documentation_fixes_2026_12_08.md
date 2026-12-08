# CC instruction — documentation-only fixes, 2026-12-08: three remarks in `docs/rules/` and the convention findings in the five specification files

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`. **Checked before handover, on container copies of the files as they stand on disk at the current
> commit `eaa57030ce`** (each equal, as a git blob, to the "before" blob named in act 2): the edit list was applied by
> `tools/audit/stretch_verify/apply_edit_list.py` and gave the blobs of act 2; `cmp_df.py` passed on the 2c end-state
> guard state compared with itself and failed on three altered copies (a changed run other than the boot pack, a
> changed verdict, a changed summary). The Cowork side writes this file and never runs it. **Algorithm: none.** Every
> edit is documentation only. **If any expected result does not appear, stop at that step and report it.** On a stop,
> never undo a commit.

## 0. What this run does, in plain words

1. Lands three Cowork files: `records/cowork/progress.md`, this file and its edit list.
2. Applies the edit list: 18 one-for-one word changes, no line added or removed, in seven files. Edits 1 to 3 change
   *Note* to *Remark* in the three remarks part 2c added to `docs/rules/`. Edits 4 to 18 fix the American-spelling and
   reserved-word findings the coherence-review application run reported in text it added to the five specification
   files.
3. Runs the guard runner once as a trial before committing, and once after. **Predicted:** every run equal to the 2c
   end state (`tools/audit/guard_state.json` at the start commit, blob `678e004f…`) in exit code, verdict, stdout and
   stderr, except possibly the stdout of `tools/audit/gen_derivation_boot_pack.py --check`, whose informational line
   reports the size of `FRAMEWORK.md` (11 bytes larger after the edits) and sets no exit code. The summary stays
   `76 63 13 27`.

## 1. Rules for every act

Rules 1 to 5 of §1 of `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md`
apply, rule 7 of §1 of `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fourth_run_2026_12_08.md`
(restoring `guard_state.json`) applies, and rule 8 of
`records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fifth_run_2026_12_08.md` applies. Read the
three sections with the Read tool before act 1. **The undo, wherever a step says "undo and STOP"**, is this one
command:

```
git restore --source=HEAD --staged --worktree FRAMEWORK.md cowork_derived_specification_l0_l1_2026_09_03.md cowork_derived_specification_l2_2026_10_10.md cowork_derived_specification_l3_2026_11_08.md cowork_derived_specification_voice_leading_axis_2026_12_02.md docs/rules/open_items_register.md docs/rules/build_and_test.md; echo "exit:$?"
```

then `git hash-object` on each of the seven paths, each in its own call, each giving its "before" blob in act 2, and
`changed_paths.py` (into a scratchpad file) showing no tracked modification but the permitted archive file
`tools/audit/claude_md_finer_archive.json`. Then write the report (act 5) and push it.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. `CLAUDE.md` is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `eaa57030ce9e89f8f398d3c6b6f56c5bad8c26da` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_documentation_fixes_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object` on each path below, each in its own call:

   | Path | Blob | Status in `changed_paths.py` |
   |---|---|---|
   | `records/cowork/progress.md` | no expected value (written after the start commit) | modified |
   | `records/cc/instructions/cc_instruction_documentation_fixes_edit_list_2026_12_08.md` | `936cf4580ee2b8e2504c3b5f09873d5f8f738262` | untracked |
   | `tools/audit/guard_state.json` | `678e004f5445ef9db00c63690bd2b5fb1412b8f3` | unchanged |

   and the seven files of act 2, each at its "before" blob, each unchanged.
   - **STOP class:** any tracked modification other than `progress.md` and the permitted archive file (working tree
     and start commit both `1df4f20771b6782cbb965c293db4d445bc7ec892`); a blob above that differs.
   - **Listed, not landed, not a stop:** any other untracked file. The 2c report §2 counted 397 records after its
     first commit; **400 are expected here** (`progress.md` modified, this file and its edit list untracked). A
     different count is listed in the report, not a stop.

## 3. The acts, in order

**Act 1 — land the three Cowork files.** Stage exactly `records/cowork/progress.md`, this file and its edit list.
`changed_paths.py --staged` (into a scratchpad file): exactly those three. Commit, subject `record: progress.md and the
documentation-fixes dispatch of 2026-12-08, with its edit list`. Push and verify. `git show --stat`: `progress.md`
modified, the other two added, nothing else. **Commit Z1.**

**Act 2 — apply the edit list (nothing committed yet).** `python -I tools/audit/stretch_verify/apply_edit_list.py
records/cc/instructions/cc_instruction_documentation_fixes_edit_list_2026_12_08.md . "<scratchpad>/apply_report.json";
echo "exit:$?"`. **Expected:** exit 0, outcome `applied`, C1 to C4 true, 18 edits, none combined, each occurrence
count 1, every edit's line count the same before and after, and exactly these seven files, each also confirmed by
`git hash-object` in its own call, and each with Grep count 0 for `\r$`; otherwise undo and STOP:

| File | Before | After |
|---|---|---|
| `docs/rules/open_items_register.md` | `37746e6cf8a91e02846f6f9ac29c1dd3b353123c` (13,140 bytes, 148 LF) | `93fc4571101a08baa3876309416d0f5289f55165` (13,142, 148 LF) |
| `docs/rules/build_and_test.md` | `7102cf55c96800025c1f0af0d53d5c75633df835` (6,357, 91 LF) | `900534aaf2654884af75a276b3500aef083b9e29` (6,361, 91 LF) |
| `FRAMEWORK.md` | `6590781709ae0f9ccdc256731d43c9bd843a7e47` (202,612, 2,570 LF) | `9089d886297d0030480ef2be978b7a787181f760` (202,623, 2,570 LF) |
| `cowork_derived_specification_l0_l1_2026_09_03.md` | `6fcddfc972357c5ca19e4419cfb901f31f674120` (149,480, 1,793 LF) | `268fd2c7d7d1e00adf9fe011eb24e9bc4d3df3b6` (149,479, 1,793 LF) |
| `cowork_derived_specification_l2_2026_10_10.md` | `1b5e07abab050f06acfc1e61f060d90fcdbaea37` (234,259, 2,515 LF) | `56f161221107d366c90d2e4cea8b39e92b205658` (234,303, 2,515 LF) |
| `cowork_derived_specification_l3_2026_11_08.md` | `3d7c9878a1d98b28bb8a39d78e07bad50ec47a38` (273,841, 2,372 LF) | `1971025450b5b165f223da26eeda47568a5f505f` (273,840, 2,372 LF) |
| `cowork_derived_specification_voice_leading_axis_2026_12_02.md` | `79ec12b0448b2961f351a5d29dda9e2ea0ff82d2` (197,123, 1,550 LF) | `157413fabb74bfafdc7ffe74025fe2afe98a1fc2` (197,130, 1,550 LF) |

**Act 3 — the trial guard run (nothing committed yet).**

1. Write with the Write tool, exactly, `<scratchpad>/cmp_df.py` below; `git hash-object "<scratchpad>/cmp_df.py"`
   must print `36ce30c4783c19078f3487013676aeefad0487fd` (otherwise undo and STOP). It passes only if every run is
   equal to the baseline except, at most, the stdout of the boot-pack check, and the top level (the summary among it)
   is equal.

```python
import sys, json
# python cmp_df.py <baseline guard_state> <trial guard_state>
a = json.load(open(sys.argv[1], encoding="utf-8")); b = json.load(open(sys.argv[2], encoding="utf-8"))
ALLOWED = ("tools/audit/gen_derivation_boot_pack.py", ("--check",))
bad = []; info = []
def key(r): return (r["tool"], tuple(r["args"]))
if [key(r) for r in a["runs"]] != [key(r) for r in b["runs"]]: bad.append(("run list", "differs"))
else:
    for x, y in zip(a["runs"], b["runs"]):
        if x == y: continue
        fields = [k for k in sorted(set(x) | set(y)) if x.get(k) != y.get(k)]
        if key(x) == ALLOWED and set(fields) <= {"stdout"}: info.append((key(x), fields))
        else: bad.append(("run differs", key(x), fields))
for k in sorted(set(a) | set(b)):
    if k != "runs" and a.get(k) != b.get(k): bad.append(("top level", k))
for x in info: print("ALLOWED", x)
for x in bad: print("BAD", x)
s = b["summary"]
print("runs", len(a["runs"]), "->", len(b["runs"]), "summary", s["run"], s["passing"], s["failing"], s["historical_records"], "allowed", len(info), "bad", len(bad))
sys.exit(1 if bad else 0)
```

2. `git cat-file -p 678e004f5445ef9db00c63690bd2b5fb1412b8f3 > "<scratchpad>/guard_base.json"; echo "exit:$?"`.
3. Run the guard runner (`python tools/audit/gen_guard_state.py > "<scratchpad>/guard_t_out.txt" 2>&1; echo
   "exit:$?"`): exit 0. Copy the result to `<scratchpad>/guard_t.json` (`git hash-object -w`, then `git cat-file -p`),
   record its blob, then restore `guard_state.json` by rule 7.
4. `python "<scratchpad>/cmp_df.py" "<scratchpad>/guard_base.json" "<scratchpad>/guard_t.json"; echo "exit:$?"`:
   **exit 0**, last line `runs 76 -> 76 summary 76 63 13 27 allowed 0 bad 0` or `… allowed 1 bad 0`. On `allowed 1`,
   put the boot-pack run's stdout from both copies in the report.

Any miss: undo and STOP, and list the differences tool by tool (the full stdout and stderr of every run that differs,
from the two scratchpad copies).

**Act 4 — commit, then the end-state run.** Push and verify after each commit.

- **Z2** `spec: documentation-only fixes of 2026-12-08 — Remark for Note in three docs/rules remarks; American
  spellings and qualified reserved words in text the coherence review added` —
  `git add` the seven files of act 2 (one command naming them), then `changed_paths.py --staged` (into a scratchpad
  file): exactly those seven, then commit. `git show --stat`: those seven and nothing else, each file's insertions equal to its deletions.

Then run the guard runner once more: its blob must equal the trial blob of act 3 step 3; if not, restore by rule 7 and
list the differences against the trial copy, commit nothing further except the report. If it equals the trial blob
and that blob is not `678e004f…`:

- **Z3** `record: guard state after the documentation fixes of 2026-12-08` — `tools/audit/guard_state.json`.

If it equals `678e004f…`, there is nothing to commit; restore nothing.

**Act 5 — the report**, `records/cc/reports/cc_report_documentation_fixes_2026_12_08.md`, plain English: the first
checks; each commit and its `--stat`; the applier's report (per-file lines, checks, edit lines); act 3's comparison
line (and the boot-pack stdout if it moved); the end-state blob; and the self-check: the Z2 diff of every file re-read
against `docs/rules/self_check.md`, `docs/rules/conventions.md` (the reserved words and American English) and
`DEFECT_TYPES.md` read whole, each number with the tool that printed it, and any uncertainty (#24; every comparison
here is an exact equality). Stage it alone, subject `report: the documentation fixes of 2026-12-08`, push, verify.

Your closing message says in short: which commits landed; whether the applier gave the seven blobs; the
comparison's last line; whether the end-state run equalled the trial; and, on a stop, at which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register or tool, and no specification text beyond the 18 edits. It
regenerates nothing except the guard state. It does not `git add` `tools/audit/claude_md_finer_archive.json`.
