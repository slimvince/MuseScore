# Log of the sitting that wrote entry 1306 — 2026-11-29

Kept beside `cowork_handoff_entry_one_thousand_three_hundred_six.md` (standing file §1 item 2); not read by default.

## The user's words to this sitting

> Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_five.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.

## Files staged

Entry 1305 and its log; the split-speed ruling record; the standing file; the classification file; `CLAUDE.md`;
`tools/audit/stretch_verify/` `README.md`, `apply_edit_list.py`, `gitobj.py`, `blobout.py`; the rebuild-transition and
reading-list ruling records; `.git/HEAD`, `.git/refs/heads/master`, `.git/refs/remotes/origin/master`; the loose objects
`d7b7756b…` (commit), `24947111…` (root tree), `1297cdb4…` (`ratification_surfaces` tree), `9e8310a1…` (`records` tree).
Entry 1306 was tried first and refused as not existing.

## Shell use, declared

- Read-only `grep` and `diff` on staged and container copies; `python3 -I` of `gitobj.py` on staged objects; read-only
  `python3 -I` scripts reading a container copy of `CLAUDE.md` (written by this sitting in the container, under
  `/home/claude/check/`); `cp` and `mkdir` into the container's own folders.
- **Beyond the opening line's words, declared so the user may rule:** `cat` of the three staged git reference files,
  `sed -n` printing the head of the staged `gitobj.py`, `ls` of the staged rulings folder, and one `wc -c` on a container
  file. Each is a read of a staged or container copy, but none is a search, which is what the line names. `blobout.py`
  was not run.

## Landings, proved

Landed with the commit tool and proved by staging back and a read-only `diff` against the written copy, each with no
difference:
- `ratification_surfaces/cowork_claude_md_split_check_2026_11_29.md`: 9,898 bytes, modification time 1795951829282 (new);
- `records/cowork/handoff/cowork_rules_and_plan_in_force.md`: 23,358 bytes, modification time 1795951829562 (guarded by
  1795951367112, the time it was staged with);
- `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_six.md`: 8,242 bytes, modification time
  1795951829845 (new).
This log was landed after them, and proved the same way.
