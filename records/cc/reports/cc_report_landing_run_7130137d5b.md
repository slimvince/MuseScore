# CC report — the landing run of 7130137d5b

Run of `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`, model `claude-sonnet-5-5`, 2026-12-09.

## 1. First checks, as printed

- Check 0, the banner: the last correction (2026-12-09) is followed by a check (2026-12-09) by a different sitting. Holds.
- Check 1, start time: `2026-12-09T11:01:36+01:00`.
- Check 2, tip: `.git/HEAD` reads `ref: refs/heads/master`; `refs/heads/master` and `refs/remotes/origin/master` both read
  `7b6f09a3dfc3d57a2713c4b92c2a7d652e0652bc` (read with the Read tool; the shell guard refused `cat` on `.git`). That is the start commit.
- Check 2a: `size_cap_check.py` exit 0 (`CLAUDE.md` 174 lines, cap 200; `progress.md` 7337 bytes, cap 10000; PASS).
  `upstream_push_disabled_check.py` exit 0 (every pushurl of `upstream` is `disabled`).
- Check 3, the pin: declared that the file was read before it was pinned. `git hash-object -w` printed
  `72ce8cfed5a44a66adeefcb5ec265b4946b853c8`; hashed again immediately before staging, the same blob (unmoved).
- Check 4, `changed_paths.py` (400 records at the start):
  - Landing set, all modified: `reading_pass/academia_question_queue.md`, `reading_pass/research_sorting.md`,
    `records/cowork/progress.md`.
  - `tools/audit/claude_md_finer_archive.json` was listed as modified. `git hash-object` printed `1df4f20771b6782cbb965c293db4d445bc7ec892`
    and `git ls-tree` at the start commit gave the same blob, so it is not a modification (line-end difference only).
  - Not landed, not a STOP: `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (untracked; named in §1 check 4).
  - Untracked and expected, not landed: `Claude outputs/`, `Codex research inventory/`, `docs/research_papers/desktop.ini`,
    `docs/research_papers/polyph9-release/`, `docs/research_papers/rowe`, the two PDFs under `external resarch summary/`,
    `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`, and the files and folders under `scratch_artifacts/`. No other untracked path was listed.
  - Set of tracked modifications recorded: the three landing paths (the finer-archive file excluded as above).

Session-start read (§2), by the git route (the file tools report no size), each file against the values `progress.md` records on its one line:

| File | blob equals start commit | blob size | lines ending CR | sum | recorded | verdict |
|---|---|---|---|---|---|---|
| `STATUS.md` | ff151de4e3… = ff151de4e3… | 12,041 | 0 | 12,041 | 12,041 | equal, not read |
| `DECISIONS.md` | f12b0e2d20… = f12b0e2d20… | 121,681 | 772 | 122,453 | 122,453 | equal, not read |
| `tools/audit/nongating_apparatus_rows.json` | f398a27c8c… = f398a27c8c… | 175,758 | 2,651 | 178,409 | 178,409 | equal, not read |

The modification time was not read; this is a check narrower than the recorded one on the time field, as §2 says to declare. `DEFECT_TYPES.md` was read whole. `progress.md` was read in full (it is also the landed file).

## 2. The landing

- Landing commit `7130137d5bb61914712d6111e0bbbd3ec1a1d16e`, subject as the instruction gives it, pushed. `refs/remotes/origin/master` reads that hash. `git show --stat` shows exactly the three landing paths, each modified: `reading_pass/academia_question_queue.md` (19), `reading_pass/research_sorting.md` (98), `records/cowork/progress.md` (105); 160 insertions, 62 deletions.
- Act 2: `changed_paths.py` again: no untracked file under `records/cowork/handoff/`, `records/cowork/rulings/`, `ratification_surfaces/` or `reading_pass/`, none of the axis draft or root `cowork_*.md`; the one tracked modification left is the finer-archive file, the recorded set less what act 1 landed.
  - `gen_status_batch_bound.py --check`: exit 0.
  - `gen_evidence_pin_membership.py --check`: exit 0 (members 8, pinned 6, UNRESOLVED 0).
  - The other four act-2 tools were not run, being listed under `historical_records` in `tools/audit/guard_state.json` (the instruction's act 2 names only these two).
  - No artifact was rewritten; no regeneration commit.

## 3. Departures

None from the instruction. The shell guard refused `cat` on `.git` paths; those were read with the Read tool instead (the guard's route, not a departure from the order). No recommendation is written anywhere in this report.

## 4. Self-check

Re-read: this report against the five items and `DEFECT_TYPES.md`. Principles touched: #16 (stamped to commit hashes), #19 (the two `--check` tools' exit codes read, not assumed), #24 (no comparison drawn; sizes are exact equalities). Conventions: American English; no invented labels. Every number is at its object with the command named in §1 and §2 (D-431). Files read with the file tools; shell used only for git object queries and the sanctioned tools (D-253). No artifact was regenerated, so there is no regenerated diff to re-read; the landing commit's content is the Cowork side's files, which this run does not read, by §2.

## 5. Values read at their objects

Tip hashes: Read tool on `.git/HEAD`, `.git/refs/heads/master`, `.git/refs/remotes/origin/master`. Blob hashes and sizes: `git rev-parse <start>:<path>`, `git hash-object <path>`, `git cat-file -s <blob>`. CR counts: Grep count mode, pattern `\r$`. Exit codes: as printed above. Landing commit contents: `git show --stat 7130137d5b`.

## 6. Times

Start `2026-12-09T11:01:36+01:00`; `date -Iseconds` before this report `2026-12-09T11:02:25+01:00`; difference 49 seconds.
