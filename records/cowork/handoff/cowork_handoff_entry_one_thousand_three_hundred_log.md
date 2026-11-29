# Log of the sitting that wrote handoff entry 1300 — 2026-11-29 (Stockholm)

Kept beside the entry under the standing file §1 item 2; not read by default.

## The user's words to this sitting

1. (11:30) "Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_two_hundred_and_ninety_nine.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, writing only in the container; nothing else in any shell, not even to read that file or to prove a landing: stage it and use the file tools."

## Files staged

- `records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_nine.md`
- `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred.md` (refused: does not exist, as checked)
- `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
- `ratification_surfaces/cowork_claude_md_split_classification_2026_11_29.md` (at the start, and twice after landing)
- `ratification_surfaces/cowork_claude_md_split_surface_2026_11_29.md`
- `records/cowork/rulings/cowork_rulings_2026_11_29_claude_md_split_sitting.md`
- `CLAUDE.md`
- `STATUS.md`, `DECISIONS.md`, `tools/audit/nongating_apparatus_rows.json` (for size and modification time only)
- `tools/audit/defense_share.json`

## Declared shell use (container only, on staged copies)

- read-only searches with `grep -cF` / `grep -nF` in `CLAUDE.md` and `defense_share.json`;
- `diff` of the staged classification file against the working copy;
- `cmp` of the staged-back copy against the working copy (twice);
- one call of `wc -l` with `sha256sum` was refused by the environment's permission check and not retried.

No shell was used on the device.
