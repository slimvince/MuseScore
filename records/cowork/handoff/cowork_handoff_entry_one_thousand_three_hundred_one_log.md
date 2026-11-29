# Log of the sitting that wrote entry 1301 — 2026-11-29

Kept beside the entry under the standing file §1 item 2; not read by default.

## The user's words to this sitting

> Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, writing only in the container; nothing else in any shell, not even to read that file or to prove a landing: stage it and use the file tools.

## Files staged

`records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred.md`; an attempt to stage
`…_one_thousand_three_hundred_one.md`, which did not exist; `records/cowork/handoff/cowork_rules_and_plan_in_force.md`;
`ratification_surfaces/cowork_claude_md_split_classification_2026_11_29.md` (twice: before the edit, and back after the
landing); `STATUS.md`; `DECISIONS.md`; `tools/audit/nongating_apparatus_rows.json`; `CLAUDE.md`;
`tools/audit/defense_share.json`.

## Declared shell use

- `grep` on the staged `defense_share.json`, to find the marked clauses' first lines.
- `grep -n -F` on the staged `CLAUDE.md`, to check that each run used as a passage end occurs once.
- `diff` between the edited staged classification file and the copy written for the commit, read-only, before
  committing.
- One `python3 -I -c` reading `defense_share.json` was attempted and refused by the environment's permission check. It
  was outside the opening line, which allows only `gitobj.py` and `blobout.py` to be run with Python, and it should not
  have been attempted. `grep` and the file tool were used instead.
- No shell was used to read the handoff entry or to prove the landing.
