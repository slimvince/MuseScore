# Log of the sitting whose handoff entry is 1532 — 2026-12-06

## The user's words

- 21:57 (Stockholm): "Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_thirty_one.md:
  do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first." followed by
  the allowed-tools paragraph of entry 1531 §4.
- 22:09: "continue". 22:09: "yes". 22:10: "yes". 22:12: "yes".

## Files staged

From `C:\s\MS`: entries 1525 and 1531 and 1531's log; the standing file (twice, the second before its update); the axis
file (after each landing, to prove it); surface 5 and its ruling record, as the model; the ruling records of the
part-writing and voicing sitting, the consume-line sitting, the route sitting, surfaces 1 and 2, the next-work sittings of
2026-11-30 and 2026-12-02; the route surface; `FRAMEWORK.md`; the L0/L1 and L3 specifications;
`reading_pass/axis_slice_reading_progress.md`; surface 6 and this sitting's ruling record (to prove them). Directory
listings: the handoff folder, the rulings folder, the repository root, `tools/audit/`.

## Shell use

Container only, on staged copies: read-only searches (`grep`, `sed -n`, `awk`); `python3 -I` scripts building the edit
list as data, dry-running it on a copy of the axis file with each anchor asserted once, deriving the counts, checking
every quotation of the surface against its source, and sweeping for reserved words; `python3 -I` editing copies of the
surface, the axis file, the ruling record and the standing file; `cmp`, `diff`, `sha256sum`. Nothing in the device shell.
Every write to the device by the commit tool, each proved by staging back and comparing SHA-256.
