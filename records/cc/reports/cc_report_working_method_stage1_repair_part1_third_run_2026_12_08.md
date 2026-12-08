# CC report — the working method's stage 1, repair part 1, third run: STOPPED at act 1b

> Run 2026-12-08 by Claude Code (`claude-opus-5-5`), executing
> `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_third_run_2026_12_08.md`.
> **Algorithm: none.** Nothing here changes the analysis. **The run stopped at act 1b.** The six JSON files were
> written back from their committed blobs: every carriage return is gone and every file hashes to its committed blob.
> But `changed_paths.py` now lists those six files as tracked modifications (403 records, not 397). Act 1b says to stop
> there. T1 stands. Nothing needs undoing, because the six files hold their committed blobs. Acts 2 to 7 were not
> started. Commits: T1 (the two Cowork files) and this report.

## 1. First checks

- **Start time:** 2026-12-08T17:32:31+01:00.
- **The tip:** `.git/HEAD` read `ref: refs/heads/master`. `refs/heads/master` and `refs/remotes/origin/master` both
  read `73b7ab67b245b15ad22c000d9400c12bccbfb95b`, as required.
- **Pin of this dispatch:** `f71b2b71d7c0ff4f58d2b8685238d89d40aa0e58`.
- **Session-start read:** all three files are unchanged since the start commit, so none was read:

  | File | Blob at start commit = working tree | Blob size | Lines ending in CR | Sum | Expected |
  |---|---|---|---|---|---|
  | `STATUS.md` | `ff151de4e3ada8c213dc080e794438a093c357c1` | 12,041 | 0 | 12,041 | 12,041 |
  | `DECISIONS.md` | `262c97c150468dd674368ff5b53ebc98ac5762d0` | 119,831 | 772 | 120,603 | 120,603 |
  | `tools/audit/nongating_apparatus_rows.json` | `f398a27c8c380a1914e74898a9d627b75380a2ed` | 175,758 | 2,651 | 178,409 | 178,409 |

- **Working tree:** `changed_paths.py` listed 399 records, as expected (the second run's 397 plus `progress.md` and
  this dispatch). I ran each of the twenty hashes in §2 check 6 in its own call. `progress.md` hashed to
  `08e6fa0bc8b97c6594799bf3b03800721e16399f` (no expected value), and each of the other nineteen printed the value the
  table gives. I also hashed the six act-4 tools one call each, and all six were at their "Before" blobs. The permitted
  exception `tools/audit/claude_md_finer_archive.json` is modified, with working tree and start commit both at
  `1df4f20771b6782cbb965c293db4d445bc7ec892`. No entry was in the STOP class. Nothing new was listed against the second
  run's report §5.

## 2. Commits

| Name | Commit | `--stat` |
|---|---|---|
| T1 | `6d81c047764fbd46f01def6ef09c9b56f37cf1d7` | `…_third_run_2026_12_08.md` added, 169 lines; `records/cowork/progress.md` modified, 74 lines changed; 2 files, 207 insertions, 36 deletions |
| T2, T3, T4, T5 | **not made** | the run stopped at act 1b |
| report | this file | this file only |

Before T1, `changed_paths.py --staged` listed exactly the two paths. The push was verified: `refs/heads/master` and
`refs/remotes/origin/master` both held `6d81c04776…`.

## 3. Act 1b — the six files back to their committed bytes

**Lines ending in a carriage return (Grep tool, count mode, pattern `\r$`), before and after:**

| File | Before | Expected before | After |
|---|---|---|---|
| `tools/audit/decisions/backbone_decisions.json` | 22,560 | 22,560 | 0 |
| `tools/audit/claude_md_rule_triage.json` | 743 | 743 | 0 |
| `tools/audit/specification_document_set.json` | 2,644 | 2,644 | 0 |
| `tools/audit/rulings_sort_classification.json` | 9,433 | 9,433 | 0 |
| `tools/audit/evidence_pin_membership.json` | 700 | 700 | 0 |
| `tools/audit/session_start_read_size.json` | 0 | 0 | 0 |
| `tools/audit/defense_share.json` | 0 | 0 | 0 |
| `tools/audit/derivation_boot_pack.json` | 0 | 0 | 0 |
| `tools/audit/period_stratum_split.json` | 0 | 0 | 0 |
| `tools/audit/guard_state.json` | 1,849 | 1,849 | 0 |

The six `git cat-file -p HEAD:<path> > <path>` calls each exited 0. HEAD was T1 at that point, and T1 holds the same
blobs as the start commit for these paths.

**`git hash-object` after the rewrite, one call each — every one is the committed blob in §2 check 6:**

| File | Blob |
|---|---|
| `backbone_decisions.json` | `b2ecb8c56c35b097300ca0655c57ce0ef7e6d39d` |
| `claude_md_rule_triage.json` | `0aa2f992be99a69e13b98cd85f63e1a3bba71744` |
| `rulings_sort_classification.json` | `374b0e75b5a132e1fce7a22560444d4d7f9b22cd` |
| `specification_document_set.json` | `fd60fd281dfbb20b5df030f1960f7ab533688661` |
| `evidence_pin_membership.json` | `b4564d238cfdee44e16a9834ae9855c2e858161b` |
| `guard_state.json` | `61b612780acb7e277dc91ddb8777800eb07d055c` |

**The miss, and the STOP.** `changed_paths.py` then listed **403 records, not 397**. The six rewritten files now
appear as tracked modifications (` M`) beside the permitted archive file:

```
 M	tools/audit/claude_md_finer_archive.json
 M	tools/audit/claude_md_rule_triage.json
 M	tools/audit/decisions/backbone_decisions.json
 M	tools/audit/evidence_pin_membership.json
 M	tools/audit/guard_state.json
 M	tools/audit/rulings_sort_classification.json
 M	tools/audit/specification_document_set.json
```

Act 1b requires "no new tracked modification", otherwise STOP with T1 standing. The run stopped here.

## 4. Why: the index caches the CRLF size, and git treats a size mismatch as a change

This was a read-only look. No file was changed and no tool ran in writing mode.

- `changed_paths.py` is `git status --porcelain=v1 -z` (its `ALLOWED` table). It reports what git reports.
- **The content is unchanged.** Each of the six files hashes to its committed blob (table above).
- **The index's cached size is the CRLF size.** `git ls-files --debug tools/audit/specification_document_set.json`
  (which reads index metadata only, not file content) shows `size: 157754`. The blob's size (`git cat-file -s
  fd60fd28…`) is 155,110, and 155,110 + 2,644 carriage returns = 157,754. So the index still holds the size of the
  CRLF file that the earlier `git restore` wrote and stat-recorded.
- **What git does with that (my reading of git's behaviour, not established here at its source code).** When a
  file's size on disk differs from the size cached in its index entry, and that cached size is not zero, git's status
  check reports the file as modified without re-hashing the content. The working file now has the blob's LF length,
  so the sizes differ, and the file is reported ` M` even though its content equals the blob. I checked the size
  arithmetic for one file only. Rather than run the same check on the other five, I am stating it as the likely
  mechanism for all six.
- **Consequence for the dispatch.** The rewrite did what it was for: the bytes on disk are now the committed bytes, so
  the SHA-256 that `gen_period_stratum_split.py` records should match again. That run was not made, because act 2 was
  not reached. But the working-tree enumeration that acts 3, 4 and 7 rely on ("no tracked modification left but the
  permitted archive file") would now also list these six until their index entries are refreshed.

**What would clear it, for the Cowork side to decide (not done here):** for example, `git add` on exactly the six
paths. This stores the same blob (so nothing is staged against HEAD) and records the new LF size in the index, after
which `git status` should no longer list them. Or the next dispatch could expect these six ` M` records at its start
and in its "nothing left" checks. Running `git restore` again would not help: it brings the CRLF bytes back.

## 5. State left

`changed_paths.py` lists 403 records. The tracked modifications are the permitted
`tools/audit/claude_md_finer_archive.json` and the six files above. All six are at their committed blobs, in LF on
disk, with no line ending in a carriage return. None of the ten JSON files of rule 6 has a carriage return.
`guard_state.json` is at its committed blob, `61b61278…`.

## 6. Self-check

Against `docs/rules/self_check.md`, what this run leaves on disk:

- **T1:** the two files the Cowork side wrote, landed unchanged.
- **The six JSON files:** rewritten from their own committed blobs. Each was verified by `git hash-object` (blob
  unchanged) and by the Grep tool (no carriage return).
- **This report.**

No tool was edited, no artifact was regenerated, and no guard run was made. The one index-metadata read
(`git ls-files --debug`) prints stat fields and a path, and no file content. Every count above was taken with the Grep
tool, and every size from a git object named by hash.
