# Log beside Cowork handoff entry 1334 — 2026-11-30

**The user's words to this sitting** (11:11 Stockholm): "Read and follow
C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_thirty_three.md. Make the device-info call
first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts
gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own
folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and
nothing on the device's disk except through the commit tool: stage files and use the file tools."

**Files staged:** entry 1333, its log, entry 1332, the standing file, the probe; `.git/HEAD` and both `master`
references; the loose objects of the tip commit, its root tree, `records`, `records/cc`, `records/cowork`, `tools`,
`tools/audit` and the four writing-side folders' trees; `gitobj.py`, `blobout.py` and the `stretch_verify` README;
`gen_guard_state.py`, `guard_state.json`, `changed_paths.py`, `gen_claude_md_split_2026_11_29.py`,
`apply_edit_list.py`; the standing applier-run instruction, the first run's report, the pilot dispatch and the pilot's
report. Device listings: the repository root, `tools/audit`, `tools/audit/stretch_verify`, `.git`, the writing-side
folders, `records/cowork` (recursive) and `records/cc/reports`.

**Shell use, declared:** the container shell only — `gitobj.py` with `python3 -I` on staged objects; read-only
`python3 -I` reading staged copies and tool-result files in the container (blob identities, JSON fields, listing
comparisons); `grep`, `sed`, `awk`, `comm`, `cat` on staged copies; `cp` into the container's own folders. No
`device_bash`. Writes only in the container, and to the device only through the commit tool.
