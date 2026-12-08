# Log of handoff entry 1587 — 2026-12-07

The user's opening message gave the line of a resume-tracing task for the second resume dispatch, followed by Claude
Code's closing message from that dispatch's run. The refs showed the run had already happened, so the trace was
overtaken; the user then said "yes" to verifying the run, "yes" to writing the next instruction in this sitting, and,
after this sitting judged its capacity out loud, "yes" to handing that instruction to a new sitting.

Each file landed by this sitting with the commit tool, staged back and compared by SHA-256 (size in bytes):

- `records/cowork/handoff/cowork_rules_and_plan_in_force.md`: 351556, `35ea299f9182f0d94d3e10061e86b95d03832e09632a639107df67a21583fb74`
- `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_seven.md`: 9901, `a9946db18dda34739ed0876e21e45581a62b747b11e9d574656d5520b58a6f0a`
- this log: not listed in itself; its staged-back copy was compared with the container copy.

Git objects read on staged copies with `gitobj.py`, each SHA-1 recomputed: the commits `f163efee…`, `9e26a33a…`,
`64af6235…`, `d3a355ea…`, `e10ac4ac…`, `3eeae8a4…` and `ca85dd90…`, their root trees, and every subtree down to each
changed path. Blobs written out with `blobout.py`: `af6fdde9…` (`guard_state.json` at the start), `343bb793…`
(`per_session_reading.json` before `e10ac4ac…`), `fa611610…` (`evidence_pin_membership.json` at the start) and
`d6f87918…` (the applier at the start). Git blob identities computed on staged working-tree files for the thirteen
paths the run committed, each equal to its committed blob as raw bytes.

Run in the container on copies: `test_apply_edit_list.py` against the committed applier and against `d6f87918…`;
`apply_edit_list.py` (committed) on both edit lists in turn over copies of the five specification files.

No device-shell call was made.
