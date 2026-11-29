# Log of the sitting that wrote entry 1303 — 2026-11-29

Kept beside `cowork_handoff_entry_one_thousand_three_hundred_three.md` (the standing file §1 item 2). Not read by default.

## The user's words to this sitting

> Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_two.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, writing only in the container; nothing else in any shell, not even to read that file or to prove a landing: stage it and use the file tools.

No other words from the user in this sitting.

## Files staged

Entry 1302; entry 1303 (refused as not existing); `records/cowork/handoff/cowork_rules_and_plan_in_force.md`;
`ratification_surfaces/cowork_claude_md_split_classification_2026_11_29.md` (twice: before the edit, and back after
landing); `STATUS.md`; `DECISIONS.md`; `tools/audit/nongating_apparatus_rows.json`; `CLAUDE.md`;
`tools/audit/defense_share.json`. `STATUS.md`, `DECISIONS.md` and the gating answer were staged for their size and
modification time only and not read.

## Declared shell use (container only, on staged copies, writing nothing outside the container)

- `grep -n` on `CLAUDE.md` for the bullet starts and headings of section 5; `grep -nF` for the uniqueness of every run
  used as an end.
- Three `python3 -I -c` one-liners that only load `defense_share.json` and print its clauses' line fields. They are
  read-only searches of a staged copy, but they are not the two established scripts and not a plain search utility, so
  they are declared here for the user to judge against the opening line [reading: within "read-only searches"].
- `diff` of the written classification file against the staged original (before landing) and against the staged-back
  copy (after landing); `wc -c -l` on the written copy; one `sleep 2` before the second diff.
- The two files of this entry and the classification file were written with the file tool, not the shell.
