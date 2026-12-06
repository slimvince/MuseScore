# Log beside cowork handoff entry 1518 — 2026-12-06

**The user's opening message to this sitting** (17:22): the message entry 1517 §4 item 1 gives, verbatim, with its
addendum.

**Folders:** `C:\s\MS` and `C:\s\ms-antigravity`, both connected by the user before the first message.

**Files staged:** entry 1517 and its log; entries 1514, 1515 and 1516 (whole), 1506, 1512 and 1513 (read at their §3
only), 1448 (read at its §3); the standing file (§2 items 27 to 29, the §6 Done lines, the Next line and the provenance
lines read); the three tools in `reading_pass/tools/` that the steps run; the sorting and the ledger; Codex's
`group_4_summaries.md`; Astra's `distinct_new_items.md`; `FRAMEWORK.md` and the four derived specifications; the 156
paths `part_check.py stage-list` printed, in three calls of 50 and a fourth of six; the part's five research files;
after landing, the sorting and the ledger again, to prove them. `STATUS.md` and `DECISIONS.md` were compared by
listing (size and modification time) and not staged.

**Shell use:** none on the device. In the container: `part_check.py` run with `python3 -I` on staged copies
(`stage-list`, `files` twice, `search` once, `rows` twice, `run`); `gen_research_ledger.py` (twice by hand, once for the
baseline and once on the landed sorting) and `gen_spec_index.py` (`search` and `show`) with `python3 -I`; short
`python3 -I` scripts for the lighter-route search, to group the search hits by batch and check their counts, to list
Astra's numbers without a row, and to build the new sorting and the new standing file; `sed`, `awk`, `grep`, `cut`,
`wc`, `cat`, `diff`, `sha256sum`.

**Landed with the commit tool:** `reading_pass/research_sorting.md` and `reading_pass/research_ledger.md` (Batch 26's
first part), then the standing file, this entry and this log, each proved by staging back and comparing SHA-256.
Nothing else on the device was changed.
