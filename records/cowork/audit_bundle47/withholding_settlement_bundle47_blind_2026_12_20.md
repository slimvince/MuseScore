# The withholding check of the blind pass over portions 4 to 7, and how each hit is settled

> Cowork, 2026-12-20, model `claude-opus-5-5`, at `refs/heads/master` = `c4a3ad6ec3…`.
> **Algorithm: none.** Landed by the run's last act, after its freeze; the dispatch does not name it.

## The run

`withholding_check.py` on `records/cc/instructions/cc_instruction_audit_bundle47_blind_2026_12_20.md` at
`c4a3ad6ec3`, with the requirements file of the third portion plus five rows for this pass
(`records/cowork/audit_withholding/withholding_requirements.tsv`, landed with this record): the third portion's
records and tables (`records/cowork/audit_portion3/`, `tools/audit/specaudit/portion3/`, `pass2_portion3/`,
`p4_portion3/`) and the plan of portions 4 to 7 (`records/cowork/audit_plan_portions4to7_2026_12_19.md`). Count line:

`withholding check: required reads 76, freeze marker line 772: ## After the freeze commit, conflicts 210 (read 0,
token 210), pointers 144, review 1, after-freeze 4`

**The dispatch's own text has no conflict.** Its one review row is the word "earlier pass" in §0's description of the
part `moved` (rows an earlier pass found to answer to this portion's layer): it says where the rows come from, never
what was found. After-freeze: `DEFECT_TYPES.md` (the self-checks) and three records of act 7's table. The JSON file under `tools/audit/` that earlier
runs left modified is named only after the freeze; first check 5 describes it without its path.

## The 210 token conflicts

- **The standards and boot reads** (the protocol, the roadmap, `FRAMEWORK.md`, `STATUS.md`, the L0/L1, L2 and L3
  specifications): settled as in the earlier portions' runs: provenance citations and history; the pass opens no record
  they name.
- **The voice-leading axis specification** (10: `S-13`, `D-406`), read at its statements' lines: its own citations
  of the L0/L1 statements and of a register row, part of the standard. §2 now says such citations are provenance.
- **The measurement design** (60). Inside the lines §2 allows: `OI-179` (24, the ceiling chapter's provenance),
  `OQ-M3`, `OQ-M17`, `OQ-M18`, `OQ-M21` (named in ratified statements as the open questions those statements leave);
  they are the standard's own words, and the pass opens nothing they name. Outside those lines, never read: `§C5.22`,
  `§C5.23`, `§C6.16`, `§C6.17`, `OQ-M19` and the token of the parser tool, all in the sections of comparison, open
  questions and questions set aside, which §2 excludes by line.
- **The code** (21): open-items ids in comments of the configuration, the joint adapter and producer, the key presets
  and the notation bridges. The code's own claims; the pass opens no record they name.

## The writer's own reading for P5

- **The parser tool and the root-pitch function** that the standing file names are code of portion 7: the parser is
  one of the 46 measurement tools the ruling of 2026-12-16, 09:05 (question 2) admits. The dispatch names no tool
  file; the row list gives each of the 46 the same standing, and the batches meet the parser as rows among others.
  This cannot be avoided without leaving a ruled file out of the audit.
- **The row script** reads the earlier portions' verdict tables and the settling step's outputs to place the moved
  rows and the units; it is run, not read, and its expected output gives counts only (its second-pass routes by
  count, not by identifier).
- **New against the third portion:** four portions at once in thirty batches, three waves of ten subagents (the user's
  rules of 2026-12-18, 22:28 and 2026-12-19, 22:49); reads under `tools/` outside `tools/audit/`, Grep there with the
  glob `!tools/audit/**`; the measurement design and the axis specification read by line. Method only.

## The fresh readers

A first fresh reader found six points of the first kind, all corrected: the row script's comparison of the earlier
verdict tables' paths failed on Windows (backslashes; a mismatch would have stopped act 1); the glob that was to keep
Grep out of `tools/audit/` did not (now `!tools/audit/**`, tested with ripgrep); Grep on the axis specification and
the measurement design could show their excluded lines (they are now read only by line, from an index of their
statements); batch 7.S could not list the portion's files within the read rules (Grep on the row list is allowed,
with each batch's lines); the measurement tools' tag check and readers were unclear (stated); the part `moved` had
two tag rules (one excepted). Twelve wording points were taken, among them the two-part reading of the dispatch so
that no reader sees past its freeze heading. A second reader checked the corrections and found six more points (a
Glob rule no tool could follow, the default-value rule for tests, the two-part reading's place, line numbers after
the banner's fill, the amended MP-3 (c) lines, a statement-level absence's place), all corrected. The row script was
then run on the device's own files and gave the expected output and row-list blob.
