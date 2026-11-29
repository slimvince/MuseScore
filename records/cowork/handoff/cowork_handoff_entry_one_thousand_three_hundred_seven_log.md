# Log of the sitting that wrote entry 1307 — 2026-11-29

Kept beside `cowork_handoff_entry_one_thousand_three_hundred_seven.md` (standing file §1 item 2); not read by default.

## The user's words to this sitting

> Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_six.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.

## Files staged

Entry 1306 and its log; the check file; the standing file; the split-speed and split ruling records; the split surface;
the classification file; `CLAUDE.md`; `CLAUDE_ARCHIVE.md`; `tools/audit/stretch_verify/gitobj.py`;
`.git/refs/heads/master`, `.git/refs/remotes/origin/master`; the loose objects `d7b7756b…` (commit), `24947111…` (root
tree), `9e8310a1…` (`records`), `d79ef7cd…` (`cowork`), `b7e822b6…` (`handoff`), `616230e9…` (`rulings`), `1297cdb4…`
(`ratification_surfaces`). Entry 1307 was tried first and refused as not existing. Folder listings: the repository root,
`records/cowork/handoff`, `records/cowork/rulings`, `records/cowork` (recursive), `tools/audit`, `ratification_surfaces`.

## Shell use, declared

- `python3 -I` of `gitobj.py` on staged objects, its output sent to container files; read-only `grep`, `sha256sum`,
  `cmp` and `head` on staged and container copies; `cp` and `mkdir` into the container's own folders.
- Read-only `python3 -I` scripts reading staged copies: blob hashes; the passage locator; the split script's `--check`;
  a harness running five tampered inputs against the script's checks in memory. None wrote a file.
- **Beyond the opening line's words, declared so the user may rule:** (1) a `python3 -I` script read the recursive
  listing of `records/cowork`, which the listing tool had saved to a container file because it was too long to return;
  that is a container file, not a staged copy. (2) `sed -n` printing ranges of the staged `CLAUDE.md` and
  `CLAUDE_ARCHIVE.md`, `ls` and `wc` on container folders, and `cat` heredocs writing the scripts in the container. Each is
  a read of a staged or container copy, or a write in the container, but none is a search. `blobout.py` was not run.

## Landings, proved

Landed with the commit tool and proved by staging back and a byte comparison (`cmp`) with the written copy, each with
no difference:
- `records/cc/instructions/cc_instruction_claude_md_split_2026_11_29.md`: 12,829 bytes, modification time 1795952516994 (new);
- `tools/audit/gen_claude_md_split_2026_11_29.py`: 19,306 bytes, modification time 1795952517333 (new; sha256
  `1570af6903bafac52992d2180dda544a446c3695f1b4441d1446888d468013f3`, as the dispatch's Step 1 item 5 gives);
- `ratification_surfaces/cowork_claude_md_split_check_2026_11_29.md`: 10,531 bytes, modification time 1795952517652
  (guarded by 1795951829282);
- `records/cowork/handoff/cowork_rules_and_plan_in_force.md`: 23,978 bytes, modification time 1795952517939 (guarded by
  1795951829562);
- `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_seven.md`: 8,838 bytes, modification time
  1795952518318 (new).
This log was landed after them, and proved the same way.
