# CC report — the landing run of e14fdd300e

Run of `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md` by Claude Code (`claude-sonnet-5-5`), 2026-12-09.
The start commit is `d1c4378fbfc647e5af53a4ab83ed81a09c3d4bf2`.

## 1. First checks and reads

- **Banner (check 0):** the latest correction (2026-12-09) is followed by a check (2026-12-09) by a Cowork sitting that wrote no part of the file. Holds.
- **Start time (check 1):** `date -Iseconds` printed `2026-12-09T09:57:48+01:00`; exit 0.
- **Tip (check 2):** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and `.git/refs/remotes/origin/master` both read `d1c4378fbfc647e5af53a4ab83ed81a09c3d4bf2` (read with the Read tool, because the guard refused `cat`).
- **Check 2a:** `python tools/audit/size_cap_check.py` printed `SIZE CAPS: PASS` (`CLAUDE.md` 174 lines, cap 200; `progress.md` 6273 bytes, cap 10000), exit 0. `python tools/audit/upstream_push_disabled_check.py` printed `DISABLED: every pushurl of the remote "upstream" is "disabled".`, exit 0.
- **Pin (check 3):** I declare that I read this instruction file before pinning it (the order of the file's own §1 check 3). `git hash-object -w` printed `72ce8cfed5a44a66adeefcb5ec265b4946b853c8`, exit 0. Before act 1 it hashed to the same value.
- **Working tree (check 4):** `python tools/audit/changed_paths.py` gave 401 records. Classification:
  - **Landing set (4):** `ratification_surfaces/cowork_measurement_design_granularity_surface_2026_12_09.md` (untracked, added); `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, `records/cowork/progress.md` and `records/cowork/rulings/cowork_rulings_log.md` (each modified).
  - **Not landed, not a STOP:** `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`.
  - **Expected elsewhere, not landed:** `scratch_artifacts/` (all entries), `Claude outputs/`, `Codex research inventory/`, `docs/research_papers/desktop.ini`, `docs/research_papers/polyph9-release/`, `docs/research_papers/rowe`, the two PDFs under `external resarch summary/`, `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. No unlisted untracked path was found.
  - **Tracked modification `tools/audit/claude_md_finer_archive.json`:** `git hash-object` printed `1df4f20771b6782cbb965c293db4d445bc7ec892` and `git ls-tree` at the start commit printed the same blob, so it is not a modification. `changed_paths_establishment.json` was not listed. No act-2 artifact was modified.
- **Session-start read (§2):** `progress.md` records `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409. Each file's blob equals the start commit's (`git rev-parse` and `git hash-object` agree: `ff151de4e3…`, `f12b0e2d20…`, `f398a27c8c…`). Blob sizes by `git cat-file -s` plus counts of lines ending in a carriage return (Grep): 12041 + 0 = 12,041; 121681 + 772 = 122,453; 175758 + 2651 = 178,409. All three are equal and were not read. The modification time was not read; that is a check narrower than the recorded one on the time field. `DEFECT_TYPES.md` was read whole.

## 2. The landing and act 2

- **Landing commit:** `e14fdd300e837a9619d83e0a969db24cee498cca`, subject exactly as the file gives. Before staging, the tip and the pin were re-read and equal. `git diff --cached --name-status` showed exactly the landing set (1 A, 3 M). Push exit 0; `.git/refs/remotes/origin/master` reads `e14fdd300e837a9619d83e0a969db24cee498cca`. `git show --stat` shows the four paths (235 insertions, 35 deletions).
- **Act 2:** `changed_paths.py` run again: no untracked file remains under the four folders, no `cowork_*.md` at the root; the tracked modifications are `tools/audit/claude_md_finer_archive.json` alone, which is the recorded set less what act 1 landed (the recorded set was blob-equal to the start commit, as above). `gen_status_batch_bound.py --check`: exit 0. `gen_evidence_pin_membership.py --check`: exit 0 (members 8, pinned 6, UNRESOLVED 0). No artifact was rewritten; there is no regeneration commit. No tool listed under `historical_records` in `guard_state.json` was run.

## 3. Departures

None. Read and run only through the routes the file names. No recommendation is written anywhere in this report.

## 4. Self-check (principles, conventions, D-431, D-253, #24, `DEFECT_TYPES.md`)

I re-read the diff of the landing commit (`git show --stat`) and this report. No code, specification or artifact was changed; no artifact was regenerated, so there is no artifact diff to re-read. Every figure here is at its object, with the command named (§5). The shell was used only for read-only git object queries and the named audit tools; working-tree content was read with the file tools (D-253). American English holds. No self-invented labels. The comparisons in §1 are exact integer equalities, so #24 adds no uncertainty. I found no violation and no `DEFECT_TYPES.md` signature.

## 5. Values at their objects

Tip and refs: Read tool on the three ref files. Hashes: `git hash-object`, `git rev-parse`, `git ls-tree`. Sizes: `git cat-file -s`; carriage-return counts: Grep count with `\r$`. Tree: `tools/audit/changed_paths.py`. Landing: `git rev-parse HEAD`, `git show --stat e14fdd300e`, Read tool on `refs/remotes/origin/master`. Checks: the four named audit tools, exit codes as printed.

## 6. Times

Start `2026-12-09T09:57:48+01:00`. `date -Iseconds` before this report: `2026-12-09T09:58:36+01:00`. Difference: 48 seconds.
