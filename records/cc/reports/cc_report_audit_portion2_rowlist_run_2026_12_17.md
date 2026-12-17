# Report — the second portion's row-list run, 2026-12-17

Run of `records/cc/instructions/cc_instruction_audit_portion2_rowlist_run_2026_12_17.md`, by Claude Code on Sonnet
(`claude-sonnet-5-5`), no subagent. Every expected result of the instruction appeared; nothing stopped the run.

## 1. First checks

| Check | Command | Value |
|---|---|---|
| 0. Fresh-reader check recorded in the banner | read the banner | yes, 2026-12-17, with the one change after it named |
| 1. Start time (the run's date) | `date -Iseconds` | 2026-12-17T08:47:26+01:00 |
| 2. Tip | `git rev-parse HEAD`, `git rev-parse origin/master` | both `15693d1622fc1711d9aba7bd1aec767f7fc70ca1` |
| 3. Pin of the instruction file | `git hash-object -w <the instruction>` | `beae20f91265ca655f5daef311159c43004d6d63` |
| 4. Size caps | `size_cap_check.py` | exit 0, PASS |
| 4. Upstream push | `upstream_push_disabled_check.py` | exit 0, DISABLED |
| 5. Session-start blobs | `git rev-parse 15693d1622:<path>` against `git hash-object <path>` | equal for all three: `STATUS.md` `ff151de4e3`, `DECISIONS.md` `f12b0e2d20`, `nongating_apparatus_rows.json` `027987421d` |
| 6. The 8 blobs of the table | `git hash-object` on each path | all 7 expected blobs matched; the eighth is the pin of check 3 |
| 7. Row list absent | Glob on `tools/audit/specaudit/portion2_rows.csv` | no file found |
| 8. Python | `python -c "import sys; print(sys.version)"` | 3.14.3 (tags/v3.14.3:323c59a, Feb 3 2026) MSC v.1944 64 bit |

Working tree at the start: two tracked modifications beyond `tools/audit/claude_md_finer_archive.json` (the two
*modified* rows of the table), and no untracked path under the watched folders outside the table, the two files of rule
5 and the folder `records/cowork/audit_portion2/` (which holds exactly the three table files, read with Glob). The
number of other untracked paths is **410**.

## 2. The commits

**Act 1, the landing commit** `0bef5abf8dc3f7a709230023c21ed98ce6481274`, pushed; `HEAD` and `origin/master` equal.
`--stat`: 8 files changed, 1059 insertions, 47 deletions; 6 `create mode` lines (the two dispatches, the P4 check, the
expected output, the check script, the row-list script). The staged list before the commit was exactly the 8 paths.

**Act 2, the row-list commit** `4c54cc8ad9d83407fba98ca49f7ec77594497ec9`, pushed; `HEAD` and `origin/master` equal.
`--stat`: 1 file changed, 2644 insertions, `create mode` for `tools/audit/specaudit/portion2_rows.csv`.
No `__pycache__/` folder was left under `tools/audit/`.

**Act 3** made no commit (exit 0, see section 4).

## 3. The script's output, verbatim

The script exited 0. Its output, which the comparison against
`records/cowork/audit_portion2/expected_portion2_rows_stdout_2026_12_17.txt` confirmed line by line (printed `True`):

```
second portion: rows 2643 (A-L2 2500, A-mixed 104, outside 36, from-P1 3)
  files 72, units 164
  by kind: branches 560, crosslayer 213, decls 108, fields 378, functions 203, literals 1174, unit 7
  by batch: 1: 381, 2: 376, 3: 355, 4: 421, 5: 367, 6: 273, 7: 213, 8: 257
  outside: units 7 (L2 5, mixed 2)
reconciliation: ok
```

The row list's blob is `1a8b205142ffeb1a10b481cba766a1dc2582f888`, the expected one.

## 4. The evidence-pin check

`python tools/audit/gen_evidence_pin_membership.py --check` exited 0. First line: "the evidence pin's class
membership re-derives". Second line: 7 generated ratification documents, 342 ruling records read. Third line: 8 members,
6 pinned, 0 unresolved. Nothing was regenerated and nothing committed.

## 5. The tree afterwards

413 changed-path records: 1 tracked modification (`tools/audit/claude_md_finer_archive.json`, left unstaged by rule 5)
and 412 untracked paths. Of those, 2 are the files of rule 5 and the other **410** are the same as at the start.

## 6. Two shell commands the repository hook refused

Twice a command I wrote was refused whole by the hook behind register entry D-253 before any part of it ran: once
because it contained `ls` aimed at the row list's path (check 7), once because it contained `cat` aimed at a scratchpad
variable inside a compound line. Both were rerun without those words (check 7 through the Glob tool). No state
changed in between; the first of the two had staged nothing and the second had committed nothing.

## 7. Self-check against `docs/rules/self_check.md` and `docs/rules/conventions.md`

- No analysis code, specification, test, golden, corpus or tool was edited. The only files this run produced are the
  row list, written by the dispatched script, and this report.
- The row list is a generated artifact entering the tree whole and checked at its blob and its six output lines
  (principle 17f: no hand-transcribed numbers). The numbers in section 3 were copied from the script's output file, not
  retyped from the instruction.
- The landed files were checked by blob only and not read as prose (rule 6); no script they carry was run except
  `portion2_rows.py`.
- Staging was by explicit path every time; no `git add -A`, no `commit -a`, no rebase, reset or force push. The
  excluded files of rule 5 stayed out. Each push was verified with both revisions equal.
- The conventions on working-tree reads were kept: file reads through Read, Grep and Glob, the staged and worktree
  lists through `changed_paths.py`. The two refusals of section 6 were my own slips against that convention, caught by
  the hook, with no effect on the result.
- No behavior changed, so principle 14 (a ratified, revertible behavior commit) and the gate policy are not engaged.
  No new open issue arose, so no `OPEN_ITEMS.md` row.
- American English used throughout.

The next run is `records/cc/instructions/cc_instruction_audit_portion2_batch1_2026_12_17.md`, on Opus.
