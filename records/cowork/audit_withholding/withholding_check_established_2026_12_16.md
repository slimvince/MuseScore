# The withholding check of a blind pass's dispatch, checked once against a hand check (#19)

> Cowork, 2026-12-16, the session started 12:22 (Stockholm) on `records/cowork/progress.md` ("Next", item 2), model
> `claude-opus-5-5`, at `refs/heads/master` = `8448d7d714…`. **Algorithm: none.** A tool that checks a dispatch's
> text and required reads; it decides nothing.

## What was checked

`withholding_check.py` beside this file (blob `3a4b9fb0fe…`, after the corrections of the second and third rounds below), with its requirements file
`withholding_requirements.tsv` (blob `062171f82b…`), written under the rulings log, 2026-12-16, 01:39, question 1 (A):
before a blind pass is released, a script cross-checks the dispatch's required reads and its body against every
withholding requirement (P5, DT-20). Its docstring says what it checks and what it does not.

**The requirements file is the writer's reading** [reading] of what the first pass is denied: the catalog (P8); the
open-items index and detail files (ruling (1)); the earlier findings in the ledger, the findings candidates and the
reports under `records/cc/reports/` (P5); the progress file, the standing file, the rulings log and the standing-reads
surface, which name suspects or hold the list carried to the audit (the standing-reads surface, question 1, its facts;
its §1 item 13). Token patterns: the catalog's and the open-items identifiers, and the names and identifiers of the
carried list. Review words: *suspect*, *known defect*, *prior finding*, *defect type*. The writer of each blind
dispatch reads this file and adds what that pass withholds.

**One choice of strictness, declared.** A withheld path *named* in a dispatch before its freeze marker is a conflict,
even where it is named only as provenance (a banner's *"written on `records/cowork/progress.md`"*). A blind dispatch
puts such names after its freeze marker, or leaves them out.

## The hand check, on three texts

Each text was read by hand first, the expected rows written down, and the script run after, on the clone of the
central repository at `8448d7d714…` (files read from the git objects).

1. **The boot alone** (`hand/empty_dispatch.md`: a one-line dispatch naming nothing, so the required reads are
   `CLAUDE.md` alone, blob `31925e319e…`). By hand, `CLAUDE.md` read whole (177 lines): no identifier of the catalog or
   of the open-items register and no carried name; four pointers to withheld paths: line 116 (the standing file),
   line 122 (`OPEN_ITEMS.md`), line 176 (`DEFECT_TYPES.md` and `OPEN_ITEMS.md`). The script: the same four `POINTER`
   rows, no conflict, exit 0.
2. **A constructed dispatch** (`hand/constructed_dispatch.md`, blob `64c846afeb…`), with planted conflicts, a path not
   in the tree, a Windows path, near misses (`DT-20x`, `STATUS-9`) and a freeze heading. By hand: required reads 5
   (`CLAUDE.md`, `docs/rules/self_check.md`, `cowork_audit_protocol.md`, `tools/audit/specaudit/portion1_rows.csv`,
   `tools/dcml_parser.py`); `CONFLICT-READ` 4 (`DEFECT_TYPES.md`; `open_items/` and `open_items/OI-1.md`; the report
   named with backslashes); `CONFLICT-TOKEN` 7 in the dispatch (`dcml_parser`, `_compute_root_pc`, `OI-385`, `DT-23`,
   `OI-1`, `OI-3851`, `S-9`; not `DT-20x`, not `STATUS-9`); `REVIEW` 3 (*suspect*, *Known defects*, *prior
   finding*); `AFTER-FREEZE` 2; the path not in the tree not printed. The script: the same rows, exit 1. *The hand
   list numbered the dispatch's lines one too high from line 5 on (a miscount of the blank lines); the script's
   numbers were checked against the file and are right. Every row's content matched.*
3. **The first portion's dispatch** (`records/cc/instructions/cc_instruction_audit_portion1_run_2026_12_16.md`, at its
   pin `076dd2483e…`), lines 1 to 30 and 446 to 474 read by hand. By hand: lines 446 to 474 name two withheld paths,
   the report under `records/cc/reports/` (line 448) and `DEFECT_TYPES.md` (line 467), and nothing else withheld.
   Lines 1 to 30: none found by hand. The script: those two, and in lines 1 to 30 one more, `records/cowork/progress.md`
   at line 3, **which the hand reading missed**; re-read, line 3 names it. The script's rows in both ranges are right.

## The second round, after a fresh reader's findings

A fresh reader found that the first round left out the boot's second file: `STATUS.md` says that Claude Code reads it
at the start of every session, and the script neither withheld it nor scanned it. It also found that the freeze
marker could be met early by a heading such as *"before and after the freeze commit"*, that device paths
(`C:\s\MS\…`, `C:/s/MS/…`), a leading `/`, `../` and folders without their closing slash were not recognized, and
that a failing git command ended in a traceback with exit 1. Corrected: `STATUS.md` is a boot read beside `CLAUDE.md`;
the default marker is a heading that begins with *"after the freeze commit"*, and more than one matching line is
refused (exit 2); those path forms are recognized; a git failure exits 2. A path holding a space is still not
recognized (the docstring says so).

Expected rows written by hand first (`hand/expected_second_round.txt`), then the script run:

4. **The boot alone, again.** `STATUS.md` (blob at `8448d7d714…`) read whole by hand, 30 lines: six open-items
   identifiers (`OI-222` at lines 8, 20, 22 and 26, `OI-379` at 28, `OI-205` at 30) and eight pointers to withheld
   paths (line 8: `records/cc/reports/` and the report under it; lines 10, 12, 14, 16 and 18: that report; line 28:
   `OPEN_ITEMS.md`). The script: those 14 rows and `CLAUDE.md`'s four, exit 1.
5. **Path forms** (`hand/forms_dispatch.md`, first as 11 lines, blob `a9f988a3f6…`). By hand: seven withheld paths before the marker
   (lines 3, 4, 5, 6, 7, 8 and 11), one identifier (line 6), nothing for the plain words *docs* and *tools*, and no
   marker (line 10's heading is not one). The script's first run after the corrections printed five of the seven: the
   two device paths (lines 3 and 4) were missed, because the token pattern did not admit a colon. Corrected; the
   second run printed the seven and the identifier, exit 1.
6. **Two markers** (`hand/two_markers_dispatch.md`, blob `63f4cb93b4…`): refused, exit 2, naming lines 3 and 5.

Texts 2 and 3 were run again: their dispatch rows are unchanged, and each now also carries `STATUS.md`'s rows.

## The third round, after a second fresh reader

The second reader found that admitting a colon had cost the `path:line` form: `DEFECT_TYPES.md:32` was no longer
recognized, and the first portion's dispatch, which names its units as `F:src/…:585:…`, fell from 60 required reads
to 42, eighteen source files unscanned. *The second round had compared text 3's dispatch rows, not its required
reads.* Corrected: a colon is admitted only after a drive letter that a slash follows; a letter and a colon before
anything else (a unit's label) is dropped. Two lines were added to `hand/forms_dispatch.md` (now 13 lines, blob
`a4b44a9979…`) with their expected rows written first (`hand/expected_second_round.txt`, its last entry): line 12, two
paths with line numbers, two `CONFLICT-READ` rows; line 13, a unit label, one more required read and no conflict row
of the dispatch. The script printed those. Text 3's required reads were compared as a set with the first round's: the
same 60. Texts 2, 4 and 6 were run again: unchanged.

## What the check found that bears on the first pass

**The boot itself conflicts.** With nothing named, the required reads are `CLAUDE.md` and `STATUS.md`, and
`STATUS.md`'s six occurrences of three identifiers are conflicts (text 4). This is the shape P5 records as its founding failure.


The constructed dispatch makes `cowork_audit_protocol.md` a required read, as a first pass's dispatch will (it is the
audit's method). Its lines 1 to 176, the portion a pass reads, name open-items identifiers nine times (lines 4, 99, 103,
104, 147, 151, 161, 163 and 174; five identifiers: `OI-84`, `OI-199`, `OI-89`, `OI-222`, `OI-272`) and point to `OPEN_ITEMS.md` and
`DEFECT_TYPES.md`. Whether those name suspects of the layers audited, or only the protocol's own history, is for the
writer of the first pass's dispatch to settle (a copy of lines 1 to 176 without them, or a recorded reason they
withhold nothing). The script scans a required read whole, so its 21 further hits past line 176 are listed too.

## How far this reaches

The check is textual: it finds what its requirements file names. A suspect described in words no pattern matches is
not found, so the writer still reads a blind dispatch for P5; the review rows are prompts only. It follows no pointer.
The hand reading is one reader's (this sitting).
