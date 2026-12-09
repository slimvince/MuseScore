# CC report — the landing run of dbe32c3ab6

Run 2026-12-09 from `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Written by Claude Code.

## 1. First checks, as printed

- Check 0, the banner: records "Checked 2026-12-09" by a sitting that wrote no part of the file, made after the latest
  correction (also 2026-12-09). Holds.
- Check 1, start time: `2026-12-09T22:01:37+01:00`.
- Check 2, tip: `.git/HEAD` = `ref: refs/heads/master`; `.git/refs/heads/master` and `.git/refs/remotes/origin/master`
  both `3347b3361341f038c4ee80ff3957a044f652e385`. This is the start commit. (Read with the Read tool; the guard refused
  `cat` on `.git/`.)
- Check 2a: `python tools/audit/size_cap_check.py` exit 0 (CLAUDE.md 174 lines, cap 200; progress.md 6378 bytes, cap
  10000; "SIZE CAPS: PASS"). `python tools/audit/upstream_push_disabled_check.py` exit 0 ("DISABLED: every pushurl of the
  remote "upstream" is "disabled"").
- Check 3, pin: this file was read before it was pinned (declared departure: the file could not be pinned before it was
  read). `git hash-object -w` printed `72ce8cfed5a44a66adeefcb5ec265b4946b853c8`, exit 0; hashed again immediately
  before staging: the same blob, unmoved.
- Check 4, working tree: `changed_paths.py` exit 0, 403 records, output read from the scratchpad file.
  - Landing set (6 paths): see §4 below.
  - `tools/audit/claude_md_finer_archive.json` listed modified; `git hash-object` printed
    `1df4f20771b6782cbb965c293db4d445bc7ec892` and `git ls-tree` at the start commit the same blob, so it is not a
    modification (line ends only).
  - Not landed, not a STOP: `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`.
  - Untracked elsewhere, expected: `scratch_artifacts/` (many files and folders); `Claude outputs/`;
    `Codex research inventory/`; `docs/research_papers/desktop.ini`; `docs/research_papers/polyph9-release/`;
    `docs/research_papers/rowe`; the two PDFs under `external resarch summary/`;
    `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. No other untracked or modified path.
  - Recorded set of tracked modifications: the five landing-set files below (the sixth landing path was untracked) and
    the archive json (not a modification, as above).

## 2. Session-start read (the three files)

Values taken from `records/cowork/progress.md` line 37: `STATUS.md` 12,041; `DECISIONS.md` 122,453;
`tools/audit/nongating_apparatus_rows.json` 178,409. The file tools report no size, so the route of §2 was used, each
command in its own call:

| file | rev-parse = hash-object | `git cat-file -s` | lines ending CR (Grep) | sum | recorded | result |
|---|---|---|---|---|---|---|
| STATUS.md | ff151de4e3… both | 12041 | 0 | 12041 | 12041 | equal, not read |
| DECISIONS.md | f12b0e2d20… both | 121681 | 772 | 122453 | 122453 | equal, not read |
| nongating_apparatus_rows.json | f398a27c8c… both | 175758 | 2651 | 178409 | 178409 | equal, not read |

Declared: this route does not read the modification time, so it is a check narrower than the recorded one on that
field. `DEFECT_TYPES.md` was read whole (DT-1 to DT-26 rows and the notes beneath).

## 3. The landing set, and what was not landed

Landed (landing commit `dbe32c3ab6a8d8726c715bb509c79274f6427d4e`, `git show --stat`: 6 files, 1057 insertions, 46
deletions):

1. `cowork_derived_specification_measurement_design_2026_12_09.md` — modified
2. `ratification_surfaces/cowork_measurement_design_chapter3_ratification_surface_2026_12_09.md` — added
3. `reading_pass/academia_question_queue.md` — modified
4. `reading_pass/research_sorting.md` — modified
5. `records/cowork/progress.md` — modified
6. `records/cowork/rulings/cowork_rulings_log.md` — modified

Not landed: every path in §1 check 4's "not landed" and "untracked elsewhere" lists, for the reasons given there. This
file was not untracked or modified, so it is not in the set.

## 4. Act results

- Act 1: tip and pin re-checked before staging (tip `3347b33613…`, pin equal). Staged the six paths by name; `git diff
  --cached --name-status` showed those six alone. Subject exactly as ordered; pushed; `.git`'s
  `refs/remotes/origin/master` read back as `dbe32c3ab6a8d8726c715bb509c79274f6427d4e`. `git show --stat` shows exactly
  the landing set, tracked ones as modified, the surface added.
- Act 2: `changed_paths.py` again: no untracked file remains under `records/cowork/handoff/`,
  `records/cowork/rulings/`, `ratification_surfaces/` or `reading_pass/`; no axis draft or root `cowork_*.md` file
  listed; the tracked modifications are the recorded set less what act 1 landed (only the archive json, not a
  modification). `gen_status_batch_bound.py --check` exit 0; `gen_evidence_pin_membership.py --check` exit 0 (members 8,
  pinned 6, UNRESOLVED 0). No artifact rewritten, no movement, no regeneration commit. The four tools under
  `historical_records` were not run.

## 5. Departures, and recommendations

- Declared departures: (a) the pre-pin read of this file (above); (b) the shell guard refused `cat` on `.git/` paths, so
  check 2 was read with the Read tool; (c) the modification-time field was not read (above); (d) the commit message
  carries the harness's required co-author trailer after the ordered subject.
- No recommendation is written anywhere.

## 6. Self-check

Re-read the commit's file list and stat against §1 check 4's landing set: six paths, no other. No code, specification
or script was changed by this run, no artifact regenerated, so no diff of a regenerated artifact exists to re-read. The
report was checked against the five items: no guiding principle is touched beyond #16 (the pin) and #19 (artifacts
established by `--check`); American English used; no invented labels or non-musical uses of reserved words; every
number cited to the command that printed it (§7); the file-tools rule (D-253) was followed, the one guard refusal
answered with the Read tool; no comparison carries sampling uncertainty (none made). `DEFECT_TYPES.md` read; no type
found in this run's own acts.

## 7. Values at their objects, with the command

Start commit, tip, hashes: `Read` of the `.git` ref files; `git rev-parse`, `git hash-object`, `git ls-tree`. Sizes:
`git cat-file -s`; CR counts: Grep count mode. Exits: each command's own `echo "exit:$?"`. Start `2026-12-09T22:01:37+01:00`;
`date -Iseconds` before the report `2026-12-09T22:02:28+01:00`; difference 51 seconds.
