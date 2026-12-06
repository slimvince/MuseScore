# Log beside cowork handoff entry 1514 — 2026-12-06

**The user's opening message to this sitting** (16:44): the message entry 1513 §4 item 1 gives, verbatim, with its
addendum and its change to the procedure.

**Files staged:** entry 1513 and its log; entries 1512 and 1506; the standing file; the four tools in
`reading_pass/tools/`; the sorting and the ledger; Codex's `group_4_summaries.md`; Astra's `distinct_new_items.md`;
`FRAMEWORK.md`, the four derived specifications and the seed file; `reading_pass/axis_slice_reading_progress.md`; the
155 paths `part_check.py stage-list` printed, in four calls; the five research files of the part; then, after each
landing, `part_check.py`, the sorting and the ledger again, to prove them. `STATUS.md` and `DECISIONS.md` were compared
by listing (size and modification time) and not staged.

**Shell use:** none on the device. In the container: `part_check.py` run with `python3 -I` on staged copies
(`stage-list`, `files`, `search`, `rows`, `run`, and `run` again for the negative test); `gen_research_ledger.py` and
`gen_spec_index.py` with `python3 -I`; short `python3 -I` scripts to edit copies of `part_check.py`, the sorting and the
standing file, and to summarise the search output; `sed`, `grep`, `awk`, `diff`, `wc`, `cat`, `sha256sum`.

**Landed with the commit tool:** `reading_pass/tools/part_check.py` (`c644b351…`), proved by staging back and
comparing SHA-256; then `reading_pass/research_sorting.md` (`ba96585d…`) and `reading_pass/research_ledger.md`
(`193f8e82…`), proved the same way and by a fresh ledger run; then the standing file, entry 1514 and this log.
