# CC report — the landing run, landing commit 76374a32a1

Instruction: `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md` (banner: checked 2026-12-09 by a Cowork
sitting other than the writer of the latest correction). Model: Sonnet 5.5. Written by Claude Code.

## 1. First checks, session-start read, landing set

- Check 0 (banner): the last entry is "Checked 2026-12-09" after "Corrected 2026-12-09", by a different sitting. Holds.
- Check 1: start time `2026-12-09T09:35:19+01:00` (`date -Iseconds`, exit 0).
- Check 2: `.git/HEAD` = `ref: refs/heads/master`; `refs/heads/master` and `refs/remotes/origin/master` both
  `ef0440729f15bbe2577b40223bed4846f67192c5` (the start commit; read with the Read tool).
- Check 2a: `size_cap_check.py` exit 0 (CLAUDE.md 174 lines, cap 200; progress.md 5711 bytes, cap 10000; PASS).
  `upstream_push_disabled_check.py` exit 0 (every pushurl of "upstream" is "disabled").
- Check 3, the pin: **departure declared: this file was read (Read tool) before it was pinned.** `git hash-object -w`
  printed `72ce8cfed5a44a66adeefcb5ec265b4946b853c8`; hashed again immediately before staging, equal.
- Check 4: `changed_paths.py` exit 0, 401 records. The landing set (4 paths):
  1. `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (modified)
  2. `records/cowork/progress.md` (modified)
  3. `records/cowork/rulings/cowork_rulings_log.md` (modified)
  4. `ratification_surfaces/cowork_measurement_design_standing_reads_surface_2026_12_09.md` (untracked)
  Not landed: `tools/audit/claude_md_finer_archive.json` listed as modified; its `git hash-object` and the start
  commit's `git ls-tree` entry both read `1df4f20771b6782cbb965c293db4d445bc7ec892`, so it is not a modification (content
  equal). Not a STOP, expected, not landed: `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`;
  `Claude outputs/`; `Codex research inventory/`; `docs/research_papers/desktop.ini`, `polyph9-release/`, `rowe`; the two
  PDFs under `external resarch summary/`; `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`;
  `scratch_artifacts/*`. Other untracked paths: none. `changed_paths_establishment.json`: not listed.
  The set of tracked modifications recorded at start: the three landing-set files above and the archive file (equal).
- Session-start read (the git route of §2, since the guard refuses `Get-Item`; modification time NOT read, a check
  narrower than the recorded one on that field): `progress.md` records `STATUS.md` 12,041; `DECISIONS.md` 122,453;
  `nongating_apparatus_rows.json` 178,409. Each file: `git rev-parse <start>:<path>` equals `git hash-object <path>`
  (`ff151de4e3…`, `f12b0e2d20…`, `f398a27c8c…`); blob size by `git cat-file -s` plus the Grep count of `\r$` lines:
  12,041 + 0 = 12,041; 121,681 + 772 = 122,453; 175,758 + 2,651 = 178,409. All equal; none read. `DEFECT_TYPES.md` read whole.

## 2. Commits and act 2

- Landing commit: `76374a32a1eeac3e80dd87956032749b39812f37`, subject as the instruction gives it. Pushed;
  `refs/remotes/origin/master` equals it; `git show --stat` shows exactly the landing set (3 modified, 1 added;
  308 insertions, 40 deletions).
- Act 2: `changed_paths.py` again: no untracked file under `records/cowork/handoff/`, `records/cowork/rulings/`,
  `ratification_surfaces/` or `reading_pass/`, no axis draft, no root `cowork_*.md`; tracked modifications = the recorded
  set less what act 1 landed (the archive file, equal to its blob).
  - `gen_status_batch_bound.py --check`: exit 0.
  - `gen_evidence_pin_membership.py --check`: exit 1 (STALE). Writing form run, exit 0; second `--check` exit 0.
    Diff against the landing commit (`gen_evidence_pin_membership_diff.txt` in the scratchpad): one field moved,
    the member list of `cowork_phase_definition_surface_2026_08_15.md` gains
    `records/cowork/rulings/cowork_rulings_log.md`. Cause: the landing commit's added lines of the rulings log
    (diff lines 22 and 32 of `git diff -U0 ef0440729f 76374a32a1`) name that surface. Admitted.
  - Regeneration commit: `76f3a67d0d99a7a2f571482be6c2a163b17f59a4`, subject as given, pushed, verified, `git show --stat`
    shows that artifact alone (2 insertions, 1 deletion).

## 3. Departures

One, declared in §1: the pin was taken after the read (the instruction's own declared-departure form). Every other step
ran as written. No recommendation is written anywhere in this report.

## 4. Self-check (order (ii), the five items, and `DEFECT_TYPES.md`)

Re-read: the full diff of `evidence_pin_membership.json` (one line added, one comma added; see §2) and this report.
Principles: no code or specification changed; #10, #16 (hash and commit stamps cited), #19 (each check ran at an object).
Conventions: American English; no self-invented labels; no non-musical term used in a musical sense. Numbers: each cited
to its command in §5 (D-431). File-tools rule (D-253): repository files read with the Read and Grep tools; shell used
for git, the sanctioned tools and `date`. Uncertainty (#24): no comparison of measured quantities was made; the size
comparison is exact integer equality. `DEFECT_TYPES.md`: no row applies to what was found; the stale artifact is the
expected effect of the landing (DT-12-shaped, resolved by regeneration).

## 5. Values read at their objects

Hashes and sizes: `git hash-object`, `git rev-parse`, `git cat-file -s`, `git ls-tree`. Refs: Read tool on
`.git/refs/...`. Counts: Grep `\r$`. Path sets: `changed_paths.py`. Commit contents: `git show --stat`. Check results:
the named tools' exit codes.

## 6. Times

Start `2026-12-09T09:35:19+01:00`; `date -Iseconds` before this report `2026-12-09T09:36:18+01:00`; difference 59 s.
