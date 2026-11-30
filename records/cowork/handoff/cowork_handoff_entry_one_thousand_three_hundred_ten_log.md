# Log of the sitting that wrote entry 1310 — 2026-11-29

**The user's words to this sitting:** the opening instruction (entry 1309 §4 step 2's line); "B" (13:10, given before
the check turn).

**Staged:**
- entry 1309 and its log;
- the standing file;
- entries 1260 and 1254;
- the two git reference files;
- the reading-list surface and its ruling record, the split surface, the first-applier-run surface and its ruling
  record;
- the L2 and L3 comparison reading files (searched, not read whole);
- the L2 face (a) surface (its opening);
- the L2 granularity and L3 route ruling records;
- the L3 derived specification (structure and section sizes only);
- the L3 application dispatch (searched only);
- this sitting's own surface, staged back to prove its landing.

**Listed:** the repository root, `records/cowork/handoff/` (searched as a saved result), `tools/audit/`,
`ratification_surfaces/`, `records/cowork/rulings/`. `STATUS.md`, `DECISIONS.md`, the gating JSON and `CLAUDE.md` were
compared by size and modification time; all were equal, so none was read in full.

**Shell, declared:**
- container: read-only `grep`, `sed -n`, `wc`, `cut` and `cat` on staged copies; a read-only `python3 -I` reading a
  staged listing and a staged copy; `cp` of the staged standing file into the container's outputs folder; `cmp` of each
  landed file against its staged-back copy.
- **Departure:** one `echo noop` run through the device shell (device_bash), outside the opening line, by mistake. It
  read and wrote nothing.

Every file was written in the container and landed with the commit tool, and each landing was proved by staging it back
and comparing. No git on the device, widget, task list, subagent, memory write or web access.
