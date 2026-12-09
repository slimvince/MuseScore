# CC report — the landing run, landing commit a6751007a0

Run of `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md` by Claude Code (model `claude-sonnet-5-5`).
Start commit: `b077755083a57a4c0221c3365dfd74ad0c94f9be`.

## 1. First checks, the pin, the session-start read, the landing set

- Banner (check 0): the latest correction (2026-12-09) is followed by a check (2026-12-09) by another sitting. Held.
- Start time (check 1): `date -Iseconds` printed `2026-12-09T10:14:53+01:00`, exit 0.
- Tip (check 2): `.git/HEAD` read `ref: refs/heads/master`; `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both read `b077755083a57a4c0221c3365dfd74ad0c94f9be` (read with the Read tool; the
  shell guard refuses `cat` on `.git`).
- Check 2a: `python tools/audit/size_cap_check.py` printed `SIZE CAPS: PASS` (CLAUDE.md 174 lines, cap 200;
  `records/cowork/progress.md` 7564 bytes, cap 10000), exit 0. `python tools/audit/upstream_push_disabled_check.py`
  printed `DISABLED: every pushurl of the remote "upstream" is "disabled".`, exit 0.
- Pin (check 3): **declared departure: this file was read before it was pinned** (the opening line orders that read
  first). `git hash-object -w` printed `72ce8cfed5a44a66adeefcb5ec265b4946b853c8`, exit 0; the same hash was printed
  again immediately before staging (equal to the pin).
- Working tree (check 4): `tools/audit/changed_paths.py`, 399 records. Landing set (two paths, both tracked, listed
  as modified): `records/cowork/progress.md`; `reading_pass/academia_question_queue.md`.
  Not a STOP, not landed: `tools/audit/claude_md_finer_archive.json` listed as modified, `git hash-object` printed
  `1df4f20771b6782cbb965c293db4d445bc7ec892` and `git ls-tree <start commit>` printed the same blob, so it is not a
  modification (line-end difference only);
  `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (named in
  check 4). Untracked and expected, not landed: everything under `scratch_artifacts/`; `Claude outputs/`;
  `Codex research inventory/`; `docs/research_papers/desktop.ini`, `polyph9-release/`, `rowe`; the two PDFs under
  `external resarch summary/`; `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. No other path.
  No tracked modification of an act-2 artifact; `changed_paths_establishment.json` was not listed.
  Recorded set of tracked modifications: the two landing-set paths (the finer-archive file is not a modification).
- Session-start read (§2), by the git route, since the guard refuses `Get-Item`; modification time was NOT read
  (declared: a check narrower than the recorded one on the time field). `progress.md` records, on its one line:
  `STATUS.md` 12,041; `DECISIONS.md` 122,453; `nongating_apparatus_rows.json` 178,409.

  | file | `rev-parse <start>:path` = `hash-object path` | blob size | lines ending `\r` (Grep count) | sum | equal to recorded |
  |---|---|---|---|---|---|
  | STATUS.md | `ff151de4e3…` both | 12,041 | 0 | 12,041 | yes, not read |
  | DECISIONS.md | `f12b0e2d20…` both | 121,681 | 772 | 122,453 | yes, not read |
  | tools/audit/nongating_apparatus_rows.json | `f398a27c8c…` both | 175,758 | 2,651 | 178,409 | yes, not read |

  `DEFECT_TYPES.md` was read whole. `progress.md` was read whole (it is 98 lines; the instruction asks for the one
  line, the whole was read to find it). No landed file other than that was read.

## 2. The landing commit and act 2

- Landing commit: `a6751007a0ab2b9b7bc8499d17f9c5fe81820acd`, subject exactly as the instruction gives it, pushed;
  `.git/refs/remotes/origin/master` reads that hash (local ref; GitHub itself not read). `git show --stat` shows
  exactly the two paths, both as modified: `reading_pass/academia_question_queue.md` (65 lines changed),
  `records/cowork/progress.md` (98 lines changed); 118 insertions, 45 deletions.
- Act 2: `changed_paths.py` again, 399 less 2 records: no untracked file under `records/cowork/handoff/`,
  `records/cowork/rulings/`, `ratification_surfaces/`, `reading_pass/`; no axis draft; no root `cowork_*.md`; the
  tracked modifications equal the recorded set less what act 1 landed (none left).
  `gen_status_batch_bound.py --check`: exit 0. `gen_evidence_pin_membership.py --check`: exit 0 (members 8, pinned 6,
  UNRESOLVED 0). No artifact moved; **no regeneration commit was made.**

## 3. Departures and recommendations

- Departures: the pin was taken after the first read (declared above); the session-start read used the git route
  without modification time (declared above); `progress.md` was read whole instead of one line.
- No recommendation is written anywhere in this report.

## 4. Self-check (the five items and `DEFECT_TYPES.md`)

No artifact was regenerated, so no artifact diff exists to re-read. What was checked: the landing commit's stat shows
the two intended paths and no others (`tools/` untouched); the report was re-read against the five items: principles
touched are #14 (one provenance-stamped commit per landing) and #16/#24 (every figure below read at its object, no
comparison made, so no uncertainty bound is needed); conventions: American English, no new labels, no musical term used
outside its sense; every figure cited to its command; file reads went through the file tools except the git-object
queries and the instruction-ordered tools. `DEFECT_TYPES.md`: DT-20 (self-defeating composition) bears on the pin
order and is met by the declared departure; no other type applies.

## 5. Values read at their objects, with the command

Start time, tip, 2a results, pin, hashes, blob sizes: the commands named in §1. `\r` counts: Grep tool, count mode,
pattern `\r$`. Landing commit: `git show --stat a6751007a0`. Origin ref: the Read tool on
`.git/refs/remotes/origin/master`.

## 6. Time

Start `2026-12-09T10:14:53+01:00`; `date -Iseconds` before this report `2026-12-09T10:15:40+01:00`; difference 47 s.
