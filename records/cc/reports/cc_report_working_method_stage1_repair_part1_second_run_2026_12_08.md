# CC report — the working method's stage 1, repair part 1, second run: STOPPED at act 2

> Run 2026-12-08 by Claude Code (`claude-opus-5-5`), executing
> `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_2026_12_08.md`.
> **Algorithm: none.** Nothing here changes the analysis. **The run stopped at act 2.** In the baseline run Q-B1, one
> run that passed in the first run's Q-B1 now fails: `gen_period_stratum_split.py --check`. Act 2 says to stop here,
> and S1 stands. Acts 3 to 7 were not started, so nothing needed undoing. Commits: S1 (the three Cowork files) and this
> report.

## 1. First checks

- **Start time:** 2026-12-08T17:12:52+01:00.
- **The tip:** `.git/HEAD` read `ref: refs/heads/master`. `refs/heads/master` and `refs/remotes/origin/master` both
  read `4d7ae28d30b34f9fb91cf5a5b0e0eb4731fd8e4b`, as required.
- **Pin of this dispatch:** `cc5d2a37d5dc4fd6f27e62566a82821ef014d691`.
- **Session-start read:** all three files are unchanged since the start commit, so none was read:

  | File | Blob at start commit = working tree | Blob size | Lines ending in CR | Sum | Expected |
  |---|---|---|---|---|---|
  | `STATUS.md` | `ff151de4e3ada8c213dc080e794438a093c357c1` | 12,041 | 0 | 12,041 | 12,041 |
  | `DECISIONS.md` | `262c97c150468dd674368ff5b53ebc98ac5762d0` | 119,831 | 772 | 120,603 | 120,603 |
  | `tools/audit/nongating_apparatus_rows.json` | `f398a27c8c380a1914e74898a9d627b75380a2ed` | 175,758 | 2,651 | 178,409 | 178,409 |

- **Working tree:** `changed_paths.py` listed 400 records, as expected (the first run's 397 plus the three files of
  act 1). I ran each of the sixteen hashes in §2 check 6 in its own call, and each printed the value the table gives.
  I also hashed the six act-4 tools one call each, and all six were at their "Before" blobs. The permitted exception
  `tools/audit/claude_md_finer_archive.json` is modified, with working tree and start commit both at
  `1df4f20771b6782cbb965c293db4d445bc7ec892`. No entry was in the STOP class. Nothing new was listed against the first
  run's report §1.

## 2. Commits

| Name | Commit | `--stat` |
|---|---|---|
| S1 | `ec5ff71d63cb49db636ee6744fa0914e3af1846a` | `…_second_run_2026_12_08.md` added, 278 lines; `…_second_run_edit_list_2026_12_08.md` added, 30 lines; `records/cowork/progress.md` modified, 86 lines changed; 3 files, 358 insertions, 36 deletions |
| S2, S3, S4, S5 | **not made** | the run stopped at act 2 |
| report | this file | this file only |

Before S1, `changed_paths.py --staged` listed exactly the three paths. The push was verified: `refs/heads/master` and
`refs/remotes/origin/master` both held `ec5ff71d63…`.

## 3. Act 2 — Q-B1 against the first run's Q-B1: the STOP

Q-B1's `guard_state.json` blob is `4dc911cd5c73ba7e2c32df1931a75b08c8d7afc0`. The first run's Q-B1 (and the probe's
P-B1) is `a3826f08aff1c5e9c745551fbb5ac3e6cd75c60c`. I compared the two run by run, keyed by tool and arguments, on
`exit_code`, `verdict`, `stdout` and `stderr`. There are 78 runs in both, no run is missing or added, and **exactly one
run differs:**

| Run | First run's Q-B1 | This Q-B1 | Output now |
|---|---|---|---|
| `gen_period_stratum_split.py --check` | 0 PASS | 1 FAIL | `FAIL: re-derivation differs from the committed artifact: C:\s\MS\tools\audit\period_stratum_split.json` |

The summary moves with it: passing 64 → 63, failing 14 → 15, and the failing list gains that run. No other field
differs. `guard_state.json` was restored afterwards. Under act 2's rule (a run that passes there and fails here: STOP,
S1 stands), the run stopped. `rehome.py`, `shape_check.py`, `value_check.py` and the three expected-value files were
not written, because the stop comes first.

## 4. Why it fails: line endings on disk, not any change in git

This was a read-only look, with no writing-mode run and no file changed.

- **None of the tool's inputs changed in git.** `gen_period_stratum_split.py` reads
  `tools/audit/doc_change_candidates.json`, `tools/audit/doc_change_candidates_hunks.jsonl` and
  `tools/audit/specification_document_set.json`. Between `b1403bcadb` (the first run's start) and S1, `git diff --stat`
  shows only the six `records/` files of R1, the first report and S1. All three inputs are untouched.
- **The tool records a SHA-256 of the raw bytes of `specification_document_set.json`**
  (`★_the_widened_screen_population` → `the_document_set` → `sha256` = `b65a3932…`). That value is the SHA-256 of the
  committed blob, which has LF endings: `git cat-file -p <HEAD blob> | sha256sum` prints `b65a3932…`.
- **The working-tree copy now has CRLF endings** (the Grep tool counts 2,644 lines ending in a carriage return).
  `core.autocrlf` is `true` in this repository. The first run's undo was `git restore --source=HEAD --staged
  --worktree` over 22 files, and it wrote them back through that conversion. The blob is identical, so
  `git hash-object` and `changed_paths.py` see nothing. But the bytes on disk differ, so the recorded SHA-256 no longer
  matches and `--check` fails.
- **What else the undo left in CRLF.** Lines ending in a carriage return in the working tree now:
  `backbone_decisions.json` 22,560; `claude_md_rule_triage.json` 743; `rulings_sort_classification.json` 9,433;
  `specification_document_set.json` 2,644; `evidence_pin_membership.json` 700. `guard_state.json` has 1,849, restored by
  both runs. The JSON artifacts the undo did not touch (`session_start_read_size.json`, `defense_share.json`,
  `period_stratum_split.json`, `derivation_boot_pack.json`) have 0. The six tools and `gen_derivation_boot_pack.py` have
  0 (they were restored too, so the `.py` files evidently do not get converted). The markdown group files and the
  rulings-sort surface are CRLF whether or not they were restored, so that is their standing state. Among the 78 guard
  runs, only `gen_period_stratum_split.py` is affected: no other run differs.
- **Why it matters for this dispatch, beyond the stop.** The dispatch expects `exp_period.txt` to hold the new
  `FILE_SHA256` of `specification_document_set.json` once act 4 step g regenerates it. The generator would write LF and
  remove the problem for that file. But the baseline would still not be the first run's, and act 2 forbids going on.
  Any later dispatch that compares or hashes raw bytes of the five restored JSON files should expect CRLF in the
  working tree until they are regenerated or checked out again in LF.

**What would clear it, for the Cowork side to decide (not done here):** for example, rewrite the five restored JSON
artifacts in their committed LF form, so the blob is unchanged and the bytes match the committed ones. Or accept the
flip as a known baseline difference in the next dispatch. Any future undo that runs through `git restore` will cause
the same thing again while `core.autocrlf=true`.

## 5. State left

`changed_paths.py` after the stop lists 397 records. The only tracked modification is
`tools/audit/claude_md_finer_archive.json`, the permitted exception. `guard_state.json` stands at its committed blob,
but in CRLF on disk.

## 6. Self-check

Against `docs/rules/self_check.md`: what this run leaves on disk is S1 (three files the Cowork side wrote, landed
unchanged at the blobs the dispatch gives) and this report. No tool was edited, no artifact was regenerated, no
undo was needed. The scratchpad comparison script read only the two guard-state copies in the scratchpad. The CRLF
counts were taken with the Grep tool, and the one SHA-256 was taken from a git object named by hash.
