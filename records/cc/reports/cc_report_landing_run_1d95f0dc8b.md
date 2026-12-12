# Report — the landing run of 1d95f0dc8b, STOPPED at act 2 (movement not admitted)

Instruction: `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Model `claude-sonnet-5-5`.

## 1. §1 results, pin, session-start read, landing set

- Banner: the last correction (2026-12-09) is followed by a check by a different sitting. Holds.
- Start time `date -Iseconds`: 2026-12-12T19:02:56+01:00.
- Tip: `.git/HEAD` = `ref: refs/heads/master`; `refs/heads/master` and `refs/remotes/origin/master` both
  `190fd4570c7ca83e82c66cb39948dbf8223446e1` (the start commit), read with the Read tool (the guard refuses `cat`).
- Check 2a: `size_cap_check.py` exit 0 (CLAUDE.md 174 of 200 lines; progress.md 9915 of 10000 bytes);
  `upstream_push_disabled_check.py` exit 0 (pushurl `disabled`).
- Pin: `git hash-object -w` on the instruction gave `72ce8cfed5a44a66adeefcb5ec265b4946b853c8`. **Declared departure:**
  the file was read before it was pinned (the user's opening line orders the read first); the hash was equal when
  taken again before staging.
- Working tree (`changed_paths.py`): 404 records. Landing set (3 paths, all modified):
  `reading_pass/research_sorting.md`, `records/cowork/handoff/cowork_rules_and_plan_in_force.md`,
  `records/cowork/progress.md`. No untracked file under `records/cowork/handoff/`, `records/cowork/rulings/`,
  `ratification_surfaces/` or `reading_pass/`; no root `cowork_*.md`; rulings log and bibliography files not modified;
  this file not modified.
- Not landed, not a STOP: `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`
  (named by check 4); the expected untracked paths (`scratch_artifacts/`, `Claude outputs/`,
  `Codex research inventory/`, `docs/research_papers/{desktop.ini,polyph9-release/,rowe}`, the two PDFs under
  `external resarch summary/`, `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`).
  `tools/audit/claude_md_finer_archive.json`: `git hash-object` = `1df4f20771…` = the blob at the start commit
  (`git ls-tree`), so not a modification (line-end difference only); never staged.
- §2 session-start read, by the route of entry 1425 (blob equality, blob size + CR count = recorded size), against the
  values on `progress.md`'s one line: `STATUS.md` 12,041 + 0 = 12,041 (equal, not read); `DECISIONS.md`
  121,681 + 772 = 122,453 (equal, not read); `nongating_apparatus_rows.json` 175,758 + 2,651 = 178,409 (equal, not
  read). Each file's working-tree blob equals its blob at the start commit. Modification time not read (declared:
  narrower than the recorded check on that field). `DEFECT_TYPES.md` read whole.

## 2. The landing and act 2

- Landing commit: `1d95f0dc8b3a5a7908139b92a1c6ac2937a32a4a`, subject as ordered, pushed; `origin/master` read equal to
  it. `git show --stat`: exactly the three paths, each as modified (297 insertions, 59 deletions).
- Act 2, changed paths again: no untracked file left in the watched folders; tracked modification =
  `claude_md_finer_archive.json` alone (the recorded set less what act 1 landed).
- `gen_status_batch_bound.py --check`: exit 0.
- `gen_evidence_pin_membership.py --check`: **exit 1** ("does not re-derive"). Writing form run (exit 0), second
  `--check` exit 0. `git diff 1d95f0dc8b -- tools/audit/evidence_pin_membership.json`: one hunk, one added field —
  under route A's table, the surface `cowork_measurement_design_granularity_surface_2026_12_09.md` gains the ruling
  record `records/cowork/rulings/cowork_rulings_log.md`.
- **Cause, and why it is not admitted.** The generator reads only the tool `.py` files and the ruling records in
  `records/cowork/rulings/` (`gen_evidence_pin_membership.py`, `walk_tools`, `ruling_records`). None of the three landed
  paths is one of them. The rulings log was last changed by `48949408fd` (before the start commit), and the artifact
  was last changed before that; so the artifact was already stale at the start commit and the landing did not move it.
  §3 act 2 admits a movement only where every moved field is caused by a path the landing commit added or modified.
  Not admitted. §5: STOP.

## 3. Departures, state left, recommendation

- Departures: the pin-after-read order (declared above); the run stopped at act 2 and did not do acts 2's
  regeneration commit, or act 4 (the end-state guard run). Act 3 (this report) is written as §4 item 7 orders for a stop.
- **State left:** `tools/audit/evidence_pin_membership.json` is rewritten in the working tree and not staged or
  committed (the instruction says to restore nothing that is committed; the rewrite is not a commit). Nothing else was
  changed. No recommendation is written anywhere in this report.

## 4. Self-check (CLAUDE.md last section, order (ii))

Re-read: this report and the one-hunk diff of the rewritten artifact. Principles touched: #16 (figures stamped to the
commit and command named), #19 (the establishment check run, not assumed), #12 (nothing dropped; the rewrite kept
uncommitted, not discarded), #13 (the surprise surfaced as a STOP). Conventions: American English, no new labels, no
hand-transcribed measurement figures other than the sizes quoted from their commands. `DEFECT_TYPES.md` read; DT-12
(a stale generated artifact against its inputs) is the nearest shape; nothing else found.

## 5. Values read at their objects

Sizes and hashes: `git cat-file -s`, `git hash-object`, `git rev-parse <start commit>:<path>`; CR counts: Grep count
of `\r$`; tip and remote refs: Read tool on the ref files; landing commit: `git show --stat 1d95f0dc8b`; the movement:
`git diff 1d95f0dc8b -- tools/audit/evidence_pin_membership.json`; the rulings log's last change: `git log` on that
path.

## 6. Times

Start 2026-12-12T19:02:56+01:00; `date -Iseconds` before this report 2026-12-12T19:04:09+01:00; difference 1 minute 13 seconds.
