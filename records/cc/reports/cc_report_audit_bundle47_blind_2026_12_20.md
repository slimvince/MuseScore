# Report: the audit's blind pass over portions 4 to 7 (thirty parallel batches), 2026-12-20

Run by Claude Code under `records/cc/instructions/cc_instruction_audit_bundle47_blind_2026_12_20.md`. No STOP ended the
run. This report is written after the freeze and changes no verdict. Every hash and count below was read where the
tool named beside it reported it.

## 1. Start

- Start time (`date -Iseconds`): `2026-12-20T03:13:13+01:00`.
- Python version (`python --version`): `Python 3.14.3`.

## 2. The first checks, in order

| # | Check | Result |
|---|---|---|
| 1 | Banner records a fresh reader's check | Present. Passed. |
| 2 | `git rev-parse HEAD`, `git rev-parse origin/master`, `git log -1 --format=%s` | Both `c4a3ad6ec30143fe00506cca3ddc2348ed70b25c`, subject `report: P4 fire counts over the audit's third portion, 2026-12-19`. Passed. **Start commit: `c4a3ad6ec30143fe00506cca3ddc2348ed70b25c`.** |
| 3 | `git hash-object -w` on this instruction | `9b66b22d721b248182592fc20b1dd312af6a6d8b` |
| 4 | `git hash-object` on act 1's three files, each in its own call | `bundle47_rows.py` `bdc79dbbe00da3e29e0d290adc524e8a92e86f81`; `bundle47_check.py` `6f8922e006e93c1a5ce1bf2a60813961a1393b13`; `expected_bundle47_rows_stdout_2026_12_20.txt` `55c61e46eecbaa750dfc82387ceae7cbb24427a4`. All three match. Passed. |
| 5 | `git ls-files -m -- src/ tools/`; `git ls-files -o --exclude-standard -- src/` | The first lists one path, `tools/audit/claude_md_finer_archive.json` (not opened, not staged). The second lists nothing. Passed. |
| 6 | `git ls-files -- tools/audit/specaudit/bundle47/`; `git ls-files -o -- tools/audit/specaudit/bundle47/`; `git ls-files -o -- tools/audit/specaudit/bundle47_rows.csv` | All exit 0 and list nothing. Passed. |

## 3. Act 1: the row list

`python -I records/cowork/audit_bundle47/scripts/bundle47_rows.py tools/audit/specaudit/bundle47_rows.csv` exited 0.
Its output, saved outside the repository:

```
portions 4 to 7: rows 7070; dropped as not members 10
  portion 4: rows 446 (A 439, gap 7); files 11, units 12
    batches: 4.1: 207, 4.2: 239
  portion 5: rows 700 (A 579, gap 1, outside 103, moved 17); files 17, units 28
    batches: 5.1: 324, 5.2: 304, 5.3: 72
  portion 6: rows 1134 (A 638, gap 245, outside 186, moved 65); files 37, units 45
    batches: 6.1: 212, 6.2: 160, 6.3: 205, 6.4: 317, 6.5: 240
  portion 7: rows 4790 (A 58, moved 184, B 4539, B-file 9); files 61, units 657
    batches: 7.1: 242, 7.2: 320, 7.3: 305, 7.4: 303, 7.5: 192, 7.6: 259, 7.7: 319, 7.8: 264, 7.9: 247, 7.10: 319, 7.11: 272, 7.12: 270, 7.13: 248, 7.14: 316, 7.15: 317, 7.16: 227, 7.17: 266, 7.18: 104
  measurement tools 46 files, 4539 rows; outside units 34; accepted second-pass routes 3, rows 165, 3, 2
reconciliation: ok
```

- `git hash-object --path records/cowork/audit_bundle47/expected_bundle47_rows_stdout_2026_12_20.txt <saved output>`:
  `55c61e46eecbaa750dfc82387ceae7cbb24427a4`, which matches.
- `git hash-object tools/audit/specaudit/bundle47_rows.csv`: `c35d34efe01d922978e872b0ab85fb85baa392ec`, which matches.
- Act 1 commit: `70e9a54d549152ce5640c2489eb403a93800f033`, pushed. `git rev-parse HEAD` and `origin/master` agree.
- The check script run on an empty folder outside the repository (`--batch 4.1`) exited 2. Its error line named
  `verdicts.csv`.

## 4. Act 3: each batch's check, verbatim, grouped by portion

All thirty checks ran with `python -I records/cowork/audit_bundle47/bundle47_check.py --repo . --commit HEAD --batch B
--out tools/audit/specaudit/bundle47/B`, ten shell calls at a time (04:14 to 04:16). Each exited 0 with `problems 0`
on its first run, so no act 3 subagent was started and no batch had a second writer. Batch 6.3's own subagent had
fixed one form problem before it returned. Below are the `COUNT` lines and the last line of each run, as printed.

### Portion 4

```
== 4.1
COUNT verdict code - 12
COUNT verdict code SURVIVES 4
COUNT verdict constant - 71
COUNT verdict constant DEAD 2
COUNT verdict derived - 42
COUNT verdict derived PUBLISHED 2
COUNT verdict premise - 73
COUNT verdict premise FACT 1
COUNT tag_check CONFIRMED 9
COUNT tag_check WRONG:L1 11
COUNT tag_check WRONG:L2 14
COUNT tag_check WRONG:L3 2
COUNT tag_check WRONG:outside 86
COUNT tag_check WRONG:write-back 85
COUNT disagreement CODE-WRONG 2
COUNT disagreement NONE 205
COUNT finding ABSENT 1
COUNT finding DISAGREEMENT 2
COUNT finding OUTSIDE-UNIT 8
COUNT finding TAG 5
bundle47 batch 4.1 check: rows 207 of 207, statements 0 of 0, searches 0, remainder 0, findings 16, problems 0
== 4.2
COUNT verdict code SURVIVES 23
COUNT verdict constant - 129
COUNT verdict constant DEAD 16
COUNT verdict derived DUPLICATED 2
COUNT verdict derived PUBLISHED 41
COUNT verdict derived UNCLEAR 3
COUNT verdict premise ASSUMPTION 5
COUNT verdict premise FACT 16
COUNT verdict premise RULED 4
COUNT tag_check CONFIRMED 110
COUNT tag_check WRONG:outside 129
COUNT disagreement CODE-WRONG 25
COUNT disagreement NONE 214
COUNT finding DISAGREEMENT 7
COUNT finding TAG 1
bundle47 batch 4.2 check: rows 239 of 239, statements 0 of 0, searches 0, remainder 0, findings 8, problems 0
== 4.S
COUNT outcome ABSENT 17
COUNT outcome LOCATED 4
COUNT outcome NOT-CODE 6
COUNT finding ABSENT 6
COUNT finding DISAGREEMENT 7
bundle47 batch 4.S check: rows 0 of 0, statements 27 of 27, searches 25, remainder 396, findings 13, problems 0
```

### Portion 5

```
== 5.1
COUNT verdict code SURVIVES 7
COUNT verdict constant DEAD 36
COUNT verdict constant ESTABLISHED 65
COUNT verdict constant UNFIT 8
COUNT verdict derived PUBLISHED 5
COUNT verdict premise ASSUMPTION 152
COUNT verdict premise FACT 15
COUNT verdict premise RULED 36
COUNT tag_check CONFIRMED 324
COUNT disagreement BOTH-RIGHT-DIFFERENTLY 1
COUNT disagreement CODE-WRONG 172
COUNT disagreement NONE 151
COUNT finding DISAGREEMENT 15
bundle47 batch 5.1 check: rows 324 of 324, statements 0 of 0, searches 0, remainder 0, findings 15, problems 0
== 5.2
COUNT verdict code SURVIVES 24
COUNT verdict constant DEAD 99
COUNT verdict constant ESTABLISHED 25
COUNT verdict constant UNFIT 1
COUNT verdict derived DUPLICATED 6
COUNT verdict derived PUBLISHED 10
COUNT verdict premise ASSUMPTION 4
COUNT verdict premise FACT 135
COUNT tag_check CONFIRMED 304
COUNT disagreement CODE-WRONG 42
COUNT disagreement NONE 262
COUNT finding DISAGREEMENT 17
bundle47 batch 5.2 check: rows 304 of 304, statements 0 of 0, searches 0, remainder 0, findings 17, problems 0
== 5.3
COUNT verdict code SURVIVES 10
COUNT verdict constant ESTABLISHED 3
COUNT verdict premise - 2
COUNT verdict premise ASSUMPTION 4
COUNT verdict premise FACT 51
COUNT verdict premise RULED 2
COUNT tag_check CONFIRMED 70
COUNT tag_check WRONG:outside 2
COUNT disagreement CODE-WRONG 14
COUNT disagreement NONE 58
COUNT finding DISAGREEMENT 12
COUNT finding OUTSIDE-UNIT 1
COUNT finding TAG 1
bundle47 batch 5.3 check: rows 72 of 72, statements 0 of 0, searches 0, remainder 0, findings 14, problems 0
```

### Portion 6

```
== 6.1
COUNT verdict code RETIRES(R1) 15
COUNT verdict code SURVIVES 50
COUNT verdict constant DEAD 21
COUNT verdict constant ESTABLISHED 1
COUNT verdict derived PUBLISHED 18
COUNT verdict premise ASSUMPTION 4
COUNT verdict premise FACT 103
COUNT tag_check CONFIRMED 212
COUNT disagreement CODE-WRONG 6
COUNT disagreement NONE 206
COUNT finding DISAGREEMENT 4
bundle47 batch 6.1 check: rows 212 of 212, statements 0 of 0, searches 0, remainder 0, findings 4, problems 0
== 6.2
COUNT verdict code SURVIVES 143
COUNT verdict constant DEAD 7
COUNT verdict constant UNFIT 5
COUNT verdict derived PUBLISHED 3
COUNT verdict premise FACT 2
COUNT tag_check CONFIRMED 160
COUNT disagreement CODE-WRONG 55
COUNT disagreement NONE 105
COUNT finding DISAGREEMENT 5
bundle47 batch 6.2 check: rows 160 of 160, statements 0 of 0, searches 0, remainder 0, findings 5, problems 0
== 6.3
COUNT verdict code SURVIVES 149
COUNT verdict derived PUBLISHED 56
COUNT tag_check CONFIRMED 205
COUNT disagreement CODE-WRONG 24
COUNT disagreement NONE 181
COUNT finding DISAGREEMENT 2
bundle47 batch 6.3 check: rows 205 of 205, statements 0 of 0, searches 0, remainder 0, findings 2, problems 0
== 6.4
COUNT verdict code SURVIVES 191
COUNT verdict constant DEAD 3
COUNT verdict constant ESTABLISHED 80
COUNT verdict constant UNFIT 1
COUNT verdict derived PUBLISHED 28
COUNT verdict premise ASSUMPTION 3
COUNT verdict premise FACT 11
COUNT tag_check CONFIRMED 317
COUNT disagreement CODE-WRONG 21
COUNT disagreement NONE 296
COUNT finding DISAGREEMENT 5
bundle47 batch 6.4 check: rows 317 of 317, statements 0 of 0, searches 0, remainder 0, findings 5, problems 0
== 6.5
COUNT verdict code SURVIVES 23
COUNT verdict constant - 2
COUNT verdict constant DEAD 20
COUNT verdict constant ESTABLISHED 29
COUNT verdict constant UNFIT 5
COUNT verdict derived PUBLISHED 4
COUNT verdict premise ASSUMPTION 58
COUNT verdict premise FACT 99
COUNT tag_check CONFIRMED 238
COUNT tag_check WRONG:L2 1
COUNT tag_check WRONG:write-back 1
COUNT disagreement CODE-WRONG 14
COUNT disagreement NONE 226
COUNT finding DISAGREEMENT 7
COUNT finding TAG 2
bundle47 batch 6.5 check: rows 240 of 240, statements 0 of 0, searches 0, remainder 0, findings 9, problems 0
```

### Portion 7

```
== 7.S
COUNT outcome ABSENT 37
COUNT outcome LOCATED 7
COUNT outcome NOT-CODE 7
COUNT outcome PARTIAL 23
COUNT finding ABSENT 55
COUNT finding DISAGREEMENT 24
bundle47 batch 7.S check: rows 0 of 0, statements 74 of 74, searches 53, remainder 553, findings 79, problems 0
== 7.1
COUNT verdict code SURVIVES 10
COUNT verdict constant DEAD 156
COUNT verdict constant ESTABLISHED 17
COUNT verdict constant UNFIT 4
COUNT verdict derived PUBLISHED 48
COUNT verdict derived UNCLEAR 1
COUNT verdict premise FACT 6
COUNT tag_check ADD:L2 2
COUNT tag_check CONFIRMED 240
COUNT disagreement CODE-WRONG 5
COUNT disagreement NONE 237
COUNT finding DISAGREEMENT 4
COUNT finding OUTSIDE-UNIT 1
COUNT finding TAG 1
bundle47 batch 7.1 check: rows 242 of 242, statements 0 of 0, searches 0, remainder 0, findings 6, problems 0
== 7.2
COUNT verdict code RETIRES(R10) 1
COUNT verdict code SURVIVES 27
COUNT verdict constant ESTABLISHED 66
COUNT verdict constant UNFIT 9
COUNT verdict derived DUPLICATED 4
COUNT verdict derived PUBLISHED 69
COUNT verdict derived UNCLEAR 10
COUNT verdict premise ASSUMPTION 21
COUNT verdict premise FACT 100
COUNT verdict premise RULED 13
COUNT tag_check CONFIRMED 320
COUNT disagreement CODE-WRONG 28
COUNT disagreement NONE 292
COUNT finding ABSENT 3
COUNT finding DISAGREEMENT 10
bundle47 batch 7.2 check: rows 320 of 320, statements 0 of 0, searches 0, remainder 0, findings 13, problems 0
== 7.3
COUNT verdict code SURVIVES 37
COUNT verdict constant DEAD 5
COUNT verdict constant ESTABLISHED 25
COUNT verdict constant UNFIT 38
COUNT verdict premise ASSUMPTION 7
COUNT verdict premise FACT 193
COUNT tag_check CONFIRMED 305
COUNT disagreement CODE-WRONG 6
COUNT disagreement NONE 299
COUNT finding DISAGREEMENT 3
bundle47 batch 7.3 check: rows 305 of 305, statements 0 of 0, searches 0, remainder 0, findings 3, problems 0
== 7.4
COUNT verdict code SURVIVES 13
COUNT verdict constant DEAD 5
COUNT verdict constant ESTABLISHED 27
COUNT verdict constant UNFIT 38
COUNT verdict premise ASSUMPTION 3
COUNT verdict premise FACT 217
COUNT tag_check CONFIRMED 303
COUNT disagreement CODE-WRONG 25
COUNT disagreement NONE 278
COUNT finding DISAGREEMENT 4
bundle47 batch 7.4 check: rows 303 of 303, statements 0 of 0, searches 0, remainder 0, findings 4, problems 0
== 7.5
COUNT verdict code SURVIVES 12
COUNT verdict constant DEAD 1
COUNT verdict constant ESTABLISHED 21
COUNT verdict constant UNFIT 18
COUNT verdict premise ASSUMPTION 6
COUNT verdict premise FACT 134
COUNT tag_check CONFIRMED 192
COUNT disagreement CODE-WRONG 15
COUNT disagreement NONE 177
COUNT finding ABSENT 1
COUNT finding DISAGREEMENT 5
bundle47 batch 7.5 check: rows 192 of 192, statements 0 of 0, searches 0, remainder 0, findings 6, problems 0
== 7.6
COUNT verdict code SURVIVES 25
COUNT verdict constant DEAD 1
COUNT verdict constant ESTABLISHED 13
COUNT verdict constant UNFIT 10
COUNT verdict derived PUBLISHED 6
COUNT verdict premise ASSUMPTION 9
COUNT verdict premise FACT 194
COUNT verdict premise RULED 1
COUNT tag_check CONFIRMED 259
COUNT disagreement BOTH-RIGHT-DIFFERENTLY 3
COUNT disagreement CODE-WRONG 17
COUNT disagreement NONE 239
COUNT finding ABSENT 1
COUNT finding DISAGREEMENT 8
bundle47 batch 7.6 check: rows 259 of 259, statements 0 of 0, searches 0, remainder 0, findings 9, problems 0
== 7.7
COUNT verdict code RETIRES(R10) 6
COUNT verdict code SURVIVES 63
COUNT verdict constant ESTABLISHED 26
COUNT verdict constant UNFIT 18
COUNT verdict derived PUBLISHED 13
COUNT verdict premise ASSUMPTION 11
COUNT verdict premise FACT 170
COUNT verdict premise RULED 12
COUNT tag_check CONFIRMED 319
COUNT disagreement CODE-WRONG 29
COUNT disagreement NONE 290
COUNT finding ABSENT 2
COUNT finding DISAGREEMENT 10
bundle47 batch 7.7 check: rows 319 of 319, statements 0 of 0, searches 0, remainder 0, findings 12, problems 0
== 7.8
COUNT verdict code SURVIVES 54
COUNT verdict constant DEAD 1
COUNT verdict constant ESTABLISHED 21
COUNT verdict constant UNFIT 21
COUNT verdict derived PUBLISHED 17
COUNT verdict premise ASSUMPTION 5
COUNT verdict premise FACT 145
COUNT tag_check CONFIRMED 264
COUNT disagreement BOTH-RIGHT-DIFFERENTLY 4
COUNT disagreement CODE-WRONG 15
COUNT disagreement NONE 245
COUNT finding ABSENT 2
COUNT finding DISAGREEMENT 7
bundle47 batch 7.8 check: rows 264 of 264, statements 0 of 0, searches 0, remainder 0, findings 9, problems 0
== 7.9
COUNT verdict code SURVIVES 46
COUNT verdict constant ESTABLISHED 19
COUNT verdict constant UNFIT 8
COUNT verdict derived PUBLISHED 35
COUNT verdict premise ASSUMPTION 11
COUNT verdict premise FACT 127
COUNT verdict premise RULED 1
COUNT tag_check CONFIRMED 247
COUNT disagreement CODE-WRONG 46
COUNT disagreement NONE 201
COUNT finding ABSENT 3
COUNT finding DISAGREEMENT 9
bundle47 batch 7.9 check: rows 247 of 247, statements 0 of 0, searches 0, remainder 0, findings 12, problems 0
== 7.10
COUNT verdict code SURVIVES 49
COUNT verdict constant DEAD 1
COUNT verdict constant ESTABLISHED 21
COUNT verdict constant UNFIT 6
COUNT verdict derived DUPLICATED 5
COUNT verdict derived PUBLISHED 28
COUNT verdict premise ASSUMPTION 23
COUNT verdict premise FACT 179
COUNT verdict premise RULED 7
COUNT tag_check CONFIRMED 319
COUNT disagreement CODE-WRONG 43
COUNT disagreement MISSING 9
COUNT disagreement NONE 267
COUNT finding ABSENT 3
COUNT finding DISAGREEMENT 22
bundle47 batch 7.10 check: rows 319 of 319, statements 0 of 0, searches 0, remainder 0, findings 25, problems 0
== 7.11
COUNT verdict code SURVIVES 52
COUNT verdict constant ESTABLISHED 54
COUNT verdict constant UNFIT 16
COUNT verdict derived DUPLICATED 2
COUNT verdict derived PUBLISHED 16
COUNT verdict premise ASSUMPTION 26
COUNT verdict premise FACT 95
COUNT verdict premise RULED 11
COUNT tag_check CONFIRMED 272
COUNT disagreement CODE-WRONG 32
COUNT disagreement NONE 240
COUNT finding ABSENT 3
COUNT finding DISAGREEMENT 9
bundle47 batch 7.11 check: rows 272 of 272, statements 0 of 0, searches 0, remainder 0, findings 12, problems 0
== 7.12
COUNT verdict code SURVIVES 49
COUNT verdict constant ESTABLISHED 25
COUNT verdict constant UNFIT 36
COUNT verdict derived PUBLISHED 10
COUNT verdict premise ASSUMPTION 14
COUNT verdict premise FACT 134
COUNT verdict premise RULED 2
COUNT tag_check CONFIRMED 270
COUNT disagreement CODE-WRONG 23
COUNT disagreement NONE 244
COUNT disagreement SPEC-WRONG 3
COUNT finding ABSENT 3
COUNT finding DISAGREEMENT 9
bundle47 batch 7.12 check: rows 270 of 270, statements 0 of 0, searches 0, remainder 0, findings 12, problems 0
== 7.13
COUNT verdict code SURVIVES 58
COUNT verdict constant ESTABLISHED 15
COUNT verdict constant UNFIT 23
COUNT verdict derived PUBLISHED 4
COUNT verdict premise ASSUMPTION 28
COUNT verdict premise FACT 119
COUNT verdict premise RULED 1
COUNT tag_check CONFIRMED 248
COUNT disagreement BOTH-RIGHT-DIFFERENTLY 2
COUNT disagreement CODE-WRONG 26
COUNT disagreement NONE 220
COUNT finding ABSENT 1
COUNT finding DISAGREEMENT 10
bundle47 batch 7.13 check: rows 248 of 248, statements 0 of 0, searches 0, remainder 0, findings 11, problems 0
== 7.14
COUNT verdict code SURVIVES 93
COUNT verdict constant ESTABLISHED 27
COUNT verdict constant UNFIT 23
COUNT verdict derived PUBLISHED 4
COUNT verdict premise ASSUMPTION 7
COUNT verdict premise FACT 157
COUNT verdict premise RULED 5
COUNT tag_check CONFIRMED 316
COUNT disagreement CODE-WRONG 39
COUNT disagreement NONE 277
COUNT finding ABSENT 1
COUNT finding DISAGREEMENT 12
bundle47 batch 7.14 check: rows 316 of 316, statements 0 of 0, searches 0, remainder 0, findings 13, problems 0
== 7.15
COUNT verdict code SURVIVES 76
COUNT verdict constant DEAD 1
COUNT verdict constant ESTABLISHED 97
COUNT verdict constant UNFIT 29
COUNT verdict derived PUBLISHED 1
COUNT verdict premise ASSUMPTION 9
COUNT verdict premise FACT 104
COUNT tag_check CONFIRMED 317
COUNT disagreement CODE-WRONG 17
COUNT disagreement NONE 300
COUNT finding DISAGREEMENT 5
bundle47 batch 7.15 check: rows 317 of 317, statements 0 of 0, searches 0, remainder 0, findings 5, problems 0
== 7.16
COUNT verdict code SURVIVES 75
COUNT verdict constant DEAD 6
COUNT verdict constant ESTABLISHED 116
COUNT verdict constant UNFIT 3
COUNT verdict derived DUPLICATED 2
COUNT verdict derived PUBLISHED 7
COUNT verdict premise FACT 16
COUNT verdict premise RULED 2
COUNT tag_check CONFIRMED 227
COUNT disagreement CODE-WRONG 20
COUNT disagreement MISSING 3
COUNT disagreement NONE 204
COUNT finding DISAGREEMENT 10
bundle47 batch 7.16 check: rows 227 of 227, statements 0 of 0, searches 0, remainder 0, findings 10, problems 0
== 7.17
COUNT verdict code SURVIVES 106
COUNT verdict constant DEAD 6
COUNT verdict constant ESTABLISHED 123
COUNT verdict derived PUBLISHED 8
COUNT verdict premise FACT 23
COUNT tag_check CONFIRMED 266
COUNT disagreement BOTH-RIGHT-DIFFERENTLY 1
COUNT disagreement CODE-WRONG 52
COUNT disagreement NONE 213
COUNT finding DISAGREEMENT 10
bundle47 batch 7.17 check: rows 266 of 266, statements 0 of 0, searches 0, remainder 0, findings 10, problems 0
== 7.18
COUNT verdict code SURVIVES 22
COUNT verdict constant ESTABLISHED 12
COUNT verdict constant UNFIT 7
COUNT verdict derived PUBLISHED 4
COUNT verdict premise ASSUMPTION 17
COUNT verdict premise FACT 38
COUNT verdict premise RULED 4
COUNT tag_check CONFIRMED 104
COUNT disagreement CODE-WRONG 28
COUNT disagreement NONE 76
COUNT finding ABSENT 4
COUNT finding DISAGREEMENT 7
bundle47 batch 7.18 check: rows 104 of 104, statements 0 of 0, searches 0, remainder 0, findings 11, problems 0
```

## 5. Act 4: the freeze commit

Exactly the 64 tables of the thirty folders were committed: 30 findings tables, 28 verdict tables, and the
statements, searches and remainder tables of 4.S and 7.S. Freeze commit: **`0e3ad0b416b378ed2aae486752b493d676740d5f`**,
pushed 04:16:03. `git rev-parse HEAD` and `origin/master` agree.

## 6. The subagents' notes (act 2): files opened outside §2's reads, text loaded unasked

These are what each subagent returned, in the order they came back. The Agent tool loaded the user's auto-memory index
(`MEMORY.md`) into every subagent without being asked. Every subagent says it did not act on it, and the session gave
it to none of them. Several subagents also met a PreToolUse hook that refused shell `head`, `tail` or `wc` on their
own scratch output; the hook's message cited CLAUDE.md's conventions and register entry D-253. Each row ends with the
batch's check last line as the subagent returned it, matching act 3 above.

**Wave 1**
- **5.3**: no reads outside §2. `rows 72 of 72, findings 14, problems 0`.
- **4.S**: Grepped `tag_table.csv` and `unit_tag_table.csv` for the tags of units its searches met. §2 allows those
  tables for rule 2's tag check only, so this went beyond that use. Read a few lines of `tools/batch_analyze.cpp`. Did
  not read `STATUS.md`. `statements 27 of 27, searches 25, remainder 396, findings 13, problems 0`.
- **6.2**: read `tools/notation_seams/README.md` and `exposure_constants.json` (borderline: under `tools/` outside
  `tools/audit/`). Observations: the getter `onsetBoundaryThreshold()` at `composingconfiguration.cpp:532` has no row,
  and the tag table counts 144 functions where the batch has 143. Self-check 6.3 below explains why. Also,
  `tools/notation_seams/partition_completeness.json:84` records `useJointNotationRecord` default false, but the code
  registers true. `rows 160 of 160, findings 5, problems 0`.
- **6.3**: its own first check run showed one problem: a disagreement of NONE beside a named finding. It fixed that
  before returning and changed no verdict word. `rows 205 of 205, findings 2, problems 0`.
- **6.1**: no reads outside §2. `rows 212 of 212, findings 4, problems 0`.
- **4.1**: judged 185 rows to other portions: `chordvoicing.cpp` 85 to write-back, `textureclassifier` 86 to outside,
  melodic 14 to L2, 11 includes to L1, 2 declarations to L3. The check script refuses DISAGREEMENT on a row whose
  verdict is `-`, so two contradicted comments (`chordvoicing.cpp:223-224`, `chordanalyzer.h:846`) sit in the text of
  TAG finding F-4.1-1. Eight OUTSIDE-UNIT findings (phraseboundaryview units). `rows 207 of 207, findings 16, problems 0`.
- **4.2**: 129 rows of `textureclassifierreference.h` tagged WRONG:outside. `rows 239 of 239, findings 8, problems 0`.
- **5.2**: no reads outside §2. `rows 304 of 304, findings 17, problems 0`.
- **5.1**: no reads outside §2. `rows 324 of 324, findings 15, problems 0`.
- **7.S**: at about 03:23, one Grep over `tools/` used the glob `*.py` instead of `!tools/audit/**`. Its output
  included one line of `tools/audit/gen_specification_document_set.py:180`, which was not opened or acted on. Some
  Grep output went to a tool-results file that was not opened. `statements 74 of 74, searches 53, remainder 553,
  findings 79, problems 0`.

**Wave 2**
- **7.8**: read lines 1 to 40 of `tools/robust_stop/corpus_transposition_offsets.json` (a tool data file under
  `tools/`). `rows 264 of 264, findings 9, problems 0`.
- **7.4**: no reads outside §2. It flags two of its own judgments: print-precision literals UNFIT, and `baseBar=1.0e9`
  ESTABLISHED on the code's own bound. `rows 303 of 303, findings 4, problems 0`.
- **7.3**: once read its own check output with shell `grep`, `head` and `tail` (a breach of §1 item 3), then switched
  to Read. Read its own persisted Grep tool-results file. Did not read `bash_rules.md`. Row-list oddity: the rows at
  `batch_analyze.cpp:741` (`locateMeasureByTick`) and `:1289` (`classifyRelationalLabel`) are marked function
  definitions but are calls. `rows 305 of 305, findings 3, problems 0`.
- **7.7**: once used shell `grep`, `head` and `wc` on its own check output (a breach of §1 item 3). Greps over `tools/`
  returned lines from history and snapshot text under `tools/` outside `tools/audit/`: `tools/robust_stop/**`,
  `tools/calibration_maps/**` (including `SNAPSHOT_NOTE.md`) and `tools/tests/fixtures/README.md`. Flags its own
  judgment that the report code of `characterise_bir_false.py` RETIRES(R10). `rows 319 of 319, findings 12, problems 0`.
- **7.5**: one Grep under `tools/` used the glob `!tools/audit/**/*.{py}` with type py instead of `!tools/audit/**`.
  No hit under `tools/audit/` came back. `rows 192 of 192, findings 6, problems 0`.
- **6.5**: no reads outside §2. Two TAG rows with verdict `-`: F-6.5-7 goes to L2, F-6.5-8 to write-back.
  `rows 240 of 240, findings 9, problems 0`.
- **7.6**: its first Grep under `tools/` used the absolute path `c:\s\MS\tools` with the glob `!tools/audit/**`, so
  the exclusion may not have applied. No hit under `tools/audit/` came back. The contradicted comments in
  `batch_analyze.cpp` `main` (360, 5321-5323, 4891) are noted only in row reasons, because rows outside the design
  must carry NONE. `rows 259 of 259, findings 9, problems 0`.
- **7.1**: read `tools/joint_estimator/gen_note_events.py` 232-251 and Grepped `tools/param_manifest.json` (both
  allowed). Grepped `unit_tag_table.csv` and `tag_table.csv` with a search rooted at `tools/audit/specaudit/` and
  limited by glob to those two files; §1 item 3 does not list Grep for that use. `rows 242 of 242, findings 6,
  problems 0`.
- **7.2**: one Grep over `tools/` used the glob `*.py` instead of `!tools/audit/**` and returned one line of
  `tools/audit/hardening_battery.py:93` (time not recorded). One Grep rooted at the repository root with the glob
  `{src/**,tools/*.py,tools/tests/**}` (nothing under `tools/audit/` was searched). The hook blocked a shell `wc -l` on
  `tools/batch_analyze.cpp`. `rows 320 of 320, findings 13, problems 0`.
- **6.4**: no reads outside §2. `rows 317 of 317, findings 5, problems 0`.

**Wave 3**
- **7.18**: one Grep for `modulationRecompute\(` rooted at the repository root (file names only, none opened). It
  returned names outside the allowed paths: `records/cc/reports/cc_engage_c3_measurement_report.md`,
  `records/cc/reports/cc_phase5c_step4_report.md` and `scratch_artifacts/batch_analyze.both.bak`. The subagent wrote
  "two" but listed three. Time not recorded. `rows 104 of 104, findings 11, problems 0`.
- **7.9**: no reads outside §2. `rows 247 of 247, findings 12, problems 0`.
- **7.17**: read test fixtures (`tools/tests/fixtures/rn/probe_rn.harmonies.tsv`, `probe_rn.ours.json`,
  `align/contract.ours.json`), Grepped `tools/snapshot_sources_manifest.json` and Globbed `tools/tests/fixtures/**`.
  All are test data under `tools/` outside `tools/audit/`. `rows 266 of 266, findings 10, problems 0`.
- **7.13**: no reads outside §2. Its verdict lines are not in row-list order, which §4 asks for and the check does not
  enforce. The order is `music21_batch.py`, `producer_key_modes.py`, `param_manifest.json`, `oracle_root_metric.py`,
  `open_items_split_check.py`. `rows 248 of 248, findings 11, problems 0`.
- **7.12**: no reads outside §2. Made one `git ls-files` call to see which report files are tracked. The hook refused
  one read-only `python -c` on its own tables. `rows 270 of 270, findings 12, problems 0`.
- **7.15**: at about 03:59:03, one file-names-only Grep rooted at the repository root (globs txt, cmake, yml, yaml,
  bat, ps1) returned the names `records/cowork/audit_sizing/expected_specaudit_self_check_stdout_2026_12_16.txt` (not
  opened) and `tools/CMakeLists.txt` (lines 40-63 read, allowed). One shell `date`. A persisted Grep result showed a
  preview of the first line of `tools/fit_ledgers/stage5_2_2c_sweep.jsonl`. `rows 317 of 317, findings 5, problems 0`.
- **7.16**: no reads outside §2. `rows 227 of 227, findings 10, problems 0`.
- **7.14**: no reads outside §2. Tried a shell `wc -c` on two JSON data files; the hook blocked it and nothing ran.
  `rows 316 of 316, findings 13, problems 0`.
- **7.11**: no reads outside §2. Grep hits showed lines from `tools/REPRODUCIBILITY.md` and
  `tools/calibration_maps/snapshot_2026-07-13_pre_oi132_oi144/SNAPSHOT_NOTE.md`, neither opened.
  `rows 272 of 272, findings 12, problems 0`.
- **7.10**: no reads outside §2. The hook refused one shell `head` on a scratch file. `rows 319 of 319, findings 25,
  problems 0`.

No subagent reported a STOP.

## 7. Act 5: the thirty self-checks, by batch

The brief was the instruction's act 5 brief, word for word. Waves 2 and 3, the 6.4 retry included, also carried one
added line: "(Repository: c:\s\MS. Read files with the Read and Grep tools, not shell text utilities. You need no web
access.)". Wave 1 carried a similar line without the last sentence.

**No verdict was changed after the freeze commit.** What the self-checks found is recorded here and nowhere else.
Several self-checks marked points they would send to an open-items row. This run's authority does not reach that
register, so those points are listed here and no row was written.

### 7.1 Points that recur across batches, or that bear on more than one batch

The session collected these from the batch sections below. The batch sections hold each self-check's own wording, in
condensed form.

1. **DCML minor-key `vi`/`vii` rooting** (self-checks 7.S point 1, 7.9 C, 7.11 point 5, 7.17 point 15).
   `_compute_root_pc` (`tools/dcml_parser.py:141-159`) applies to DCML numerals the music21 rule that raises a
   lower-case `vi`/`vii` in minor by a semitone. The result is that every DCML `#vii` in minor is rooted on the tonic,
   and every `#vi` in minor is a semitone high. Instances checked: `tools/dcml/ABC/harmonies/n01op18-1_01.harmonies.tsv`
   line 17, and line 157 (`#viio7` in D minor: the root column gives C#, the code gives D). The 7.S self-check's Grep
   found 11,381 rows with a `#vi`/`#vii` numeral across 1,095 harmonies files, not split by mode. Self-check 7.17 notes
   that M-S23 (c) already names this as its "Owed item 7". The blind pass recorded it as F-7.S-27 (7.S) and F-7.11-1
   (7.11). **The 7.S self-check says it would treat this as a STOP under principles 3 and 13, because every DCML root
   figure published so far was graded against these rows.** It is not a STOP of this run: §1 item 5 lets no
   self-check change a verdict. It goes to the Cowork side here.
2. **The row list skips some literals of value 0, 1, 1.0 or ±1** (self-checks 7.6 point 5, 7.10 point 20, 7.12 point
   17, 7.15 point 10, 7.18 point 7; also 7.9 B on the `-1` at `compare_analyses.py:99`). Constants with no row:
   - `c1_reliability.py:64` `SQUASH_K_L3_MARGIN = 1.0`
   - `theta_fit.py:51-52` `CUR_BASE = 1.0`, `CUR_CONF = 1.0`
   - `measure_joint_probe.py:69` `KEY_UNCERTAIN_BAR = 1.0`
   - `mode_grading_adjudication_probe.py:97` (`+1`)
   - `compare_rn.py:318` (`+1`)
   - `stage5_split_registry.json` lines 72, 138 and 140 (1.0, 0.0, and 1/0/0)

   The fault lies in the row list made by act 1's script, not in the batches. This session did not read the script
   (§2), so its rule is not established here.
3. **Augmented sixths and the Neapolitan through the shared parser** (self-checks 7.S, 7.7, 7.9, 7.10, 7.11, 7.12,
   7.13, 7.17, 7.18):
   - A RomanText `It6` matches degree I and is rooted on the tonic (`dcml_parser.py:133`, DT-30's founding instance).
   - `Ger65`, `Fr43`, `N`, `N6`, `NC` and `Cad64` either fail the numeral token or get no root. They are dropped
     silently, or the previous span runs on over them.
   - Self-check 7.11 adds that **DCML tables put the augmented-sixth type in a `special` column the parser never
     reads**: about 1,818 rows in 453 files are rooted by their applied reading and graded in the root share.
   - Self-check 7.11 also notes that `joint_estimator/gen_label_tables.py:135-146` builds the fitted L2 tables from
     these regions.
4. **When in Rome readers that skip the transposition correction** (self-checks 7.10 point 2, 7.11 point 4). About 30
   tools call `parse_rntxt_file` directly instead of `load_wir_regions`. They include `compare_rn.py:839`,
   `run_validation.py:478`, `theta_fit.py:104, 153` and `analyze_inversion_errors.py:165`. That contradicts the
   comments at `dcml_parser.py:647-658`.
5. **Numeral readers that misread their input:**
   - `compare_analyses.py:176` reads `IV`, `iv` and `It6` as `I`/`i`. Self-check 7.9 confirmed this with a one-line
     test run.
   - `compare_rn.py:179` cuts at the first `/`, so `V6/5`, `V4/3`, `ii6/5` and `vii/o7` get the wrong quality
     (self-check 7.10). Its Grep counts 2,307 such tokens in 369 chorale files.
6. **Fit and evaluation separation:**
   - `theta_fit.py:231` lets held-out pieces decide which candidates are admissible (self-check 7.18 point 2).
   - The split registry has held-out pieces with fitted siblings: `bwv244`/`bwv245` (self-check 7.7 point 1), and
     `openscore_lieder` (self-check 7.14 point 5).
7. **A check-script rule that makes a required DISAGREEMENT impossible** (self-check 4.1 point 1). On a row with
   verdict `-`, the check script demands NONE, while §4 asks for a DISAGREEMENT on a contradicted comment. This is a
   DT-20 instance in the instruction.
8. **Points that rest on memory, not on a source, and are unestablished:**
   - Self-check 6.4 point 17: five Kirnberger III values may be about 1.96 cents high.
   - Self-check 7.9 point A6: RomanText beat units in 2/2, 3/2 and 6/8.

   Each self-check says its point must be checked at the source.

### 7.2 What the self-checks read or did beyond their brief (after the freeze)

- **6.2** opened `OPEN_ITEMS.md:122` (OI-180). **7.10** read open-items rows OI-33, OI-144, OI-152 and OI-322. §1 item 2
  says the open-items index is not read in this pass, so both are breaches of it.
- **6.4, first attempt:** asked for permission to use WebFetch. While waiting, the session advised the user to deny
  it; the session recorded no answer. That attempt then ended on an API authentication error ("this login reached its
  time limit") and returned no points. Grep finds no `WebFetch` string in its transcript file. The retry (started
  09:22:33) declares two Greps under `tools/` that returned `tools/audit/` lines. It says it relied on none of them.
- **7.17** ran read-only `git` commands inside `tools/dcml/when_in_rome` to settle F-7.17-9.
- **7.9** ran one `python -I -c` test of a regular expression. Self-check 7.S had a `python -c` refused by the hook.
- **Greps under `tools/` that did not exclude `tools/audit/`** and so showed lines from there: self-checks 4.S, 6.4,
  7.2 (including preview lines of `tools/audit/decisions/backbone_decisions.json` and `decision_candidates.csv`), 7.7,
  and 7.9 (other batches' tables 7.16 and 7.17, and `tools/audit/l5/` records).
- **4.2** read batch 4.1's verdict table, which is another batch's folder.
- **Reads of the instruction past its freeze heading** (allowed after the freeze): 4.2, 5.2, 7.4, 7.5, 7.7, 7.15 and
  7.16.
- **Other reads**, all after the freeze:
  - 4.1: the check script `bundle47_check.py`.
  - 6.3: `settle_reading_c.csv` and `ARCHITECTURE.md`.
  - 7.14: `docs/rules/gate_and_preset_policy.md`.
  - 7.5: the same policy file and tool artifacts.
  - 7.15: `STATUS.md`.
  - 7.S and 7.11: held DCML tables.
  - 7.13: the installed music21 package.
  - Several: tests and fixtures.
- **Memory index:** self-check 7.11 says it was loaded at its start and that it did not act on it. The other
  self-checks did not mention it.

### 7.3 The self-checks, batch by batch

Each section heading gives the batch and its duration as the Agent tool reported it. The points are condensed by the
session from the self-check's return. Each keeps the row or statement it concerns and what the self-check would now
say of it.

#### Batch 4.S (Agent tool: 389303 ms)
Holds: all 25 searches re-run, totals = in_portion + outside, remainder sums match; 11 portion files match row list; every cited line resolves; F-4.S-1,3,5,8,9,11,12,13 hold; F-4.S-6 items 1-5,7 hold; amended MP-3 (c) quoted correctly.
1. F-4.S-6 / MP-2: missing divergence - phraseboundaryview.cpp:319-323 pads each voice's value list with a trailing 0, so localChangeProfile gives the last real interval a right-side change of 1 where MP-2 edge rule (a) gives 0; "matches MP-2 exactly" true of helper only (DT-31). Would add as item (8).
2. F-4.S-6 (6), F-4.S-7, MP-3/MP-6 lines compared with wrong statement: marker spikes added only to texture strength (cpp:435-436), per-voice strengths (361-373) carry no flag, so per-voice half keeps MP-6; forced marker boundaries (cpp:454-456) break L3-S8 (L3 spec line 411). F-4.S-7 belongs against L3-S8/L3-S9 (i). Unit is both voice-leading and L3 (tag question for 4.1).
3. F-4.S-4 / Shape-2, Shape-3, MP-1: melodic() is L2's covariate (L2-S24, L2-S25) - comparison belongs there; divergence stands (whole-part pooling, nearest MIDI pitch). Finding calls source both "L1's notatedNotes" and "L0". "Only reader" incomplete: tools/batch_analyze.cpp:4423 writes ap/dp under --joint-adapter-facts (production), jointdecoder.cpp:944 reads them. Q-4.S-12 pattern cannot find readers of ap/dp (DT-26).
4. Who-reaches claims (DT-26 widened 2026-12-19): no search over batch_analyze.cpp recorded; --dump-fullspine (batch_analyze.cpp:3160, 3167) also calls computePhraseBoundaryProfile, never named; legacy reach only under --dump-cadence-anchor, --dump-modulation, --dump-joint-key (:5655).
5. Q-4.S-13 / F-4.S-2 / SP-1: search used spec names not code names; production computes lowest sounding pc per event (jointdecoder.cpp:117 eventBassPc, EventBassFact.bassPc). Outcome stands but "not published anywhere" should name it.
6. Forbidding statements inconsistent: MP-6, SP-6, Shape-3, Shape-8 LOCATED vacuously at jointnotationrecord.h:134; PW-4, VC-3, MP-4 NOT-CODE though reasons cite searches showing absence (LOCATED's test); forbidding halves of Shape-2 and SP-3 folded into ABSENT.
7. DT-32 superseded layer numbers in comments at cited places, unrecorded: phraseboundaryview.h:26 "Layer 1.5", :67 "Layer 5"; phraseboundaryview.cpp:197 "Layer-2 empty slice"; voicelinearview.h:55 "Layer-1.5"; groupinglayer.h:44 "L1.5".
8. F-4.S-10 misses: single-onset lines dropped (voiceleadingprofiles.cpp:77) so held voice yields no items; PW-2 publishes oblique motion for held note.
9. DT-10: jointKeyWiringEnabled also seeded from env MUSE_JOINT_KEY_WIRING (jointkeydecision.cpp:137-140) and --joint-key-wiring (batch_analyze.cpp:5622); false-negative path not listed; conclusion unchanged.
10. Minor: phraseboundaryview.h:62-66 consumer comment omits --dump-fullspine; Q-4.S-4 pattern lacks word boundary (counts computePhraseBoundaryProfile calls; counts reconcile, purpose overstated); Shape-5..8 written after SP-6, not file order.
Note: one unscoped grep under tools/ printed lines from tools/audit/ (after freeze).

#### Batch 4.1 (Agent tool: 506870 ms)
Read the check script bundle47_check.py (post-freeze), callers, axis spec. Routing calls hold (chordvoicing->write-back, melodic->L2, textureclassifier->outside, marker-scan includes->L1, pickPeaks/phraseBoundaryTicks->L3); maxNormalizeInPlace tests only; changeRatio/localChangeProfile agree MP-2; F-4.1-7 figures and F-4.1-1 pitch figures correct.
1. F-4.1-1 / row 72: contradicted comments (chordvoicing.cpp:223-224, chordanalyzer.h:846) inside a TAG finding whose where lists only cpp:33, cpp:180. Check script makes the §4-required DISAGREEMENT impossible on a '-' row (must be NONE, lines 234-235; NONE row cannot name DISAGREEMENT, 230-231; every non-OUTSIDE-UNIT finding must be named, 322) - DT-20 instance in the instruction, for the report. No write-back batch has chordvoicing.cpp rows; h:846 is in batch 5.1's ClosePositionVoicing unit. Would add both places to where. "7th+13th reaches 76" holds for minor 7th; major 7th reaches 77.
2. Rows 2, 3, 72: "(record arm)" partial - emitImplodedChordTrack runs on both arms (notationimplodebridge.cpp:1431 record, :1443 legacy); row 72 consumers omit pipeline_snapshot_tests (via populateChordTrack 671, 1338, 3308).
3. Edge cells: row 3 Unknown quality yields root alone only without extension flags (108-150); row 39 no omitted-fifth flag exists (OmitsThird chordanalyzer.h:228 only); row 48 half-dim built-in 7th (116) doesn't block added 6th (gets 9 and 10); rows 74, 77, 79 (+78, 83) guards never fire (DT-7) - write-back portion needs it.
4. Rows 87, 88 PUBLISHED wrong readers: regionanalyzer.cpp:433 and batch_analyze.cpp:5656 call phraseBoundaryTicks (read pickedTicks only, L3's half); perVoice read only at cpp:379, tests, count at batch 3492; PUBLISHED stands only on intended consumer (FRAMEWORK §5 axis Publishes, MP-3). Rows 88, 104, 105 call 5656 "default pipeline" without saying gated by three off-by-default options (5655).
5. Row 108 consumers omit batch_analyze.cpp:3160 (--dump-fullspine) (DT-26 widened); header h:62-67 omits too.
6. F-4.1-8 ABSENT/MISSING wrong kind: per-quantity profiles computed (cpp:329-331), normalized (354-356), folded and dropped (368-370) - TRAPPED (DT-5); would make DISAGREEMENT CODE-WRONG.
7. MP-3 (a)-(d) absent, mentioned only inside F-4.1-5; (e) got its own ABSENT; would add ABSENT at row 87 unless 4.S records it.
8. F-4.1-6 wording: MIDI vs spelled overstated (MP-1 takes spelled interval as semitones); real disagreement is source (recomputed from L1 atoms); Shape-2 falsifier applies more squarely; "full change at next-to-last note" only when value > 0.
9. DT-32 unrecorded: phraseboundaryview.h:26, h:68, cpp:197, regionanalyzer.cpp:431.
10. Stale comment regionanalyzer.cpp:431-432 "same fermata-only definition at Step A" - now graded model (Step B, h:68-70).
11. F-4.1-4: fermata part re-reads L1 NoteModel hasFermata (read at jointfactadapter.cpp:418) with looser rule (any staff, cpp:93-97) - DT-6/DT-16 for L1 carry-back; no L1 publisher for breath/caesura/barlines/ritardando.
12. F-4.1-5: function units F:...:257:pickPeaks, F:...:461:phraseBoundaryTicks tagged voice-leading in unit_tag_table.csv (lines 39, 41) answer to L3; where names only header decls; form has no kind for a non-row unit tagged with the portion's layer whose code answers elsewhere (gap in instruction); would add cpp:257, cpp:461.
13. F-4.1-2 / rows 120-121 melodic: step includes repeat (|d|<=2, line 319) vs voiceleadingprofiles.cpp:181-183 (DT-6); re-derives L1's per-voice interval (duplicated derivation unnamed); row 120 contiguity tested on closest note's duration only.
14. Rows 133, 135: hist[0] and repeat are same quantity (voiceleadingprofiles.cpp:181/187/189; reference mean/spread entries 0 and 13 identical); 14, 15 sums of bins; nearest-centroid counts repetition twice (for outside portion).
15. Textureclassifier rows: header h:32-37 "DECIDED BY MEASUREMENT ... ARI 0.791 / accuracy 0.918" is fit-set agreement - M-S73 (b), #20 do not admit (DT-2); floors rows 195-197 same; M-S73 is the statement outside portion should compare; measurement design 4818-4822 back WRONG:outside.
16. Row 161 / h:158-159: margin half of cue never decides (sample count below floor returns early cpp:85-89, conf 0 < 0.0072) - samples-only; header "whole-score selection ... no cue fires" contradicted by cueFires on sparse whole score (weak).

#### Batch 4.2 (Agent tool: 469318 ms)
Read also axis spec, FRAMEWORK §5, retirement map, the instruction, and batch 4.1's verdict table (another batch's folder; post-freeze).
Correct: all cited code lines; arithmetic (dim 13 = dim 0; step = bins 1+2; leap = bins 3..12; bin 11 std smallest); callers (tests + classifySelectionExtending; --dump-vl returns at batch_analyze.cpp:5503; computeIntervalProfilesPerVoice no caller); R1-R10 name no VL code; counts 129/239; agrees with 4.1 on 86 textureclassifier rows; F-4.2-2..8 facts hold; no L1 producer of per-voice relations/chordal count in src/.
1. Rows 152-163, 166, 169-170, 177-198, 236 (interval profile, span motion rates, min-count constants): tag questionable - by F-4.2-1's reasoning texture-feature code; axis Publishes (FRAMEWORK.md:771-778) names none; only reader besides tests/--dump-vl is texture classifier (row 177). Raise for adjudication; MotionEvent, view, reduced line stay on axis.
2. Rows 191-198, 236 PUBLISHED vs 199-201 UNCLEAR: same situation two words; would now say UNCLEAR unless point 1 settles.
3. Findings missing on rows sharing the fact: F-4.2-2 not on 191,193,195,197,198 or branches 155,159,161; F-4.2-2 also missing from motion code (classifyMotion raw pitch differences voiceleadingprofiles.cpp:47-48, :122-126; rows 133,141,174); F-4.2-3, F-4.2-5 on 174 not on 177,179,181,183,185; F-4.2-5 missing row 186; F-4.2-7 missing row 141; locations omit voiceleadingprofiles.h:135.
4. F-4.2-2: missing L1 producer (FRAMEWORK.md:414-417) should be its own ABSENT/MISSING finding carried to L1.
5. Rows 211, 212, 225 + comment voicelinearview.h:94: chordal mark differs in value from L1's definition - code counts notes (grace note at parent tick before main notes, note_model.cpp:232-247; unison doubling counts); comment "more than one member pitch" vs notes.size() - CODE-WRONG finding per §4.
6. Row 212 FACT rests on comments (note_model.h:182, 269); bearing code is note_model.cpp:211-265; verdict stands, citation should change.
7. Rows 155, 159, 161: MP-1 wrong citation (spec 499-500); should cite Shape-2 (b); ASSUMPTION stands.
8. Rows 135, 136: "relative motion" is PW-2's (and Shape-6's) term, not PW-1's.
9. Row 164 edge note backwards (reducedPitchSeq drops onsets keeps single-event lines; reducedOnsetSeries opposite).
10. F-4.2-1: textureclassifier.h:72, 133-135, 141 also reads the reference set (row 128 says so); reference set computed with same top-note reduction and hold as F-4.2-3/5 - fixing code invalidates it silently (DT-31), no cross-reference.
11. Rows 128-130 + reference header lines 4-12, 35 (for portion 6): "ratified", "NOT tuned" certifying stamps (DT-2); defaults are median/5th percentile of fit set; ARI/accuracy self-measured, no held-out split (#20); row 130 "most spans commit" doesn't follow.
12. Row 170 DT-29: kMinMotionEvents both feature minimum (voiceleadingprofiles.cpp:161) and classifier floor default (textureclassifier.h:136).
13. DT-3 in edge notes only: bin count 13 at voiceleadingprofiles.cpp:176, :186, .h:114, textureclassifier.cpp:52; step bound 2 at cpp:182, :183; sizes 20, 4 in reference header. Low weight (test-only).
14. Unrecorded stale wording: voicelinearview.h:55 "Layer-1.5" (DT-32); "FACT layer" voicelinearview.h:27, voiceleadingprofiles.h:27 vs Shape-1 "no layers inside the axis"; headers cite July design cowork_voiceleading_axis_design.md as "Spec" (#10).
15. Rows 167, 239 (#11): computeIntervalProfilesPerVoice untested public code.
16. DT-26 form: most "tests and --dump-vl only" claims don't name search; only row 167 does; re-run, claims hold.
17. Trivia: voiceleading_tests.cpp:457 reads kVlRefMean/kVlRefStd unlisted; F-4.2-4 omits voiceleadingprofiles.cpp:140.

#### Batch 5.1 (Agent tool: 465602 ms)
Confirmed F-5.1-1,2,3,4,5,8,9,12,13,14,15.
A. Missed: (1) rows chordanalyzer.h:845/846:fields: rootless aug sixth (Major, rootPc -1; jointrender.cpp:40, sectionrecordadapter.cpp:241) -> closePositionVoicing screens only Unknown, chordTonePitchClasses gives -1,3,6 -> chord staff bass 47, treble 63, 66 (B major triad) on default path; only symbol guarded (notationimplodebridge.cpp:1168), not notes (:1109-1133); breaks L3-S5 (i); CODE-WRONG. (2) rows 455:functions, 473:branches: status-bar RN from pc -1; It/Fr/Ger+6 block never matches; '' in C/G/D, 'bV' in F; widens F-5.1-4, F-5.1-11. (3) rows 308, 509, 548, 632 (RULED): record HalfDim class {0,3,6} (jointprimitives.cpp:67), record numeral 'ø' no 7 (jointrender.cpp:74-85); formatter writes m7b5/ø7, csfCoreIntervals adds 10 - breaks L3-S3. (4) row 216 and RULED quality rows: ChordQuality from jointOursQuality (grader map: AugSixth->Major, HalfDim->HalfDiminished) - DT-30. (5) rows 108:2, 109:2, 188, 190 (FACT): German Ces/Fes slash bass rejected by csfIsValidBassNoteName (:740, :776), inversion reads root position - breaks L3-S4, DT-23; tests record it (chordsymbolformatter_branch_tests.cpp:39-41). (6) Missed comments: chordanalyzer.h:833 (empty when degree<0, but :831-857 builds chromatic numeral); chordanalyzer.h:807-808 and chordsymbolformatter.cpp:39-42 ("others unchanged" but Ces/Fes); chordanalyzer.h:813 GermanPure mirrors GERMAN_PURE but tpc2name writes es/is (pitchspelling.cpp:300-312) - DT-31. (7) F-5.1-7 misses 'C#5', 'Cb5' (:441), 'Cb13' (:418) (legacy).
B. Widen/correct: (8) F-5.1-10 third parent-map copy chordanalyzer.cpp:1397-1401; scales also kMajScale/kMinScale (jointprimitives.cpp:57-58), keyModeScaleIntervals exists (DT-26). (9) F-5.1-2 common case: D# leading tone of E minor, A# of B minor (viio in E minor 'Ebdim', B/D# 'B/Eb'); comment :129-130 ground false by definition. (10) F-5.1-1 wider: 12-entry tables cannot name E#, B#, double accidentals (E#->F, Ebb->D, Fx->G); row 176 false; row 102 -1 sentinel collides with TPC_F_BB. (11) F-5.1-8 most common case: minor #VII semitone 11 gives 'bio'/'bio7' not '#viio' (row 463:literals:6 saw 'bi'). (12) F-5.1-8/11 reach: context menu inserts numeral (notationactioncontroller.cpp:368-371); pivot labels notationimplodebridge.cpp:1029-1040 further writer. (13) F-5.1-1..3 CODE-WRONG did not weigh L3-S5 "Not falsified by display respelling" and notationcomposingbridge.cpp:1211-1219 ruling; still lean CODE-WRONG; F-5.1-4 should cite L3-S3. (14) F-5.1-6 overreads L2-S4 (floor not ceiling); ground is L3-S3 and L3-S5 (ii). (15) F-5.1-13 where incomplete (chordvoicing.cpp:211, :223-224).
C. Cells: (16) row 24:crosslayer:1 hasExtension at chordanalyzer.h:232, not analysisutils.h. (17) rows 108:3, 109:3, 187:4, 189:4: chordanalyzer_tests.cpp:2410-2453 also uses +1 encoding. (18) row chordanalyzer.h:821:fields:1 batch tool also relies on default spelling (batch_analyze.cpp:1459, 1535, 1752, 1801, 2730, 3436) - DT-26 search should be named.
D. Consistency: (19) F-5.1-10 on 457:literals but not 458:*, 463:*. (20) same survey grounds 144:literals:1 ESTABLISHED and 140:branches:1 ASSUMPTION. (21) rows 63, 65, 108:2, 109:2, 136, 177, 179, 188, 190 FACT on spelling option, but F-5.1-15 shows false on context-menu path.
E. (22) Legacy-only F-5.1-5, F-5.1-7, parts of F-5.1-6 candidates for DISCARDED under #10.
Read post-freeze beyond §2: pitchspelling.*, jointrender.cpp, jointprimitives.cpp, chordvoicing.cpp, bridges, context menu, tests.

#### Batch 5.2 (Agent tool: 442007 ms)
Read the instruction incl. part after the freeze; read L3/L2 statements and FRAMEWORK §3.3 to check citations. 9 of 17 findings hold as written, 6 need text/scope corrected, 2 named too narrowly, ~7 row-level slips.
1. F-5.2-1 (rows 108,109,128,284,300): mechanism right, outcome partly: csfChromaticRoman (chordsymbolformatter.cpp:455-484) returns "" only when no scale degree a semitone away, else wrong-letter numeral (C: V/V, V/ii ""; V7/IV "#VII7"; V/vi "bIV"; V/iii "bI"; A minor: V/V "bIII", V/VI "#II"). Finding's own example V7/IV wrong; row 128 overstated; legacy A harmonic minor subtonic G formats "". Scope: addAnalyzedHarmonyToSelection writes fmt.roman into score (notationinteraction.cpp:8325). DT-29; DT-31 at sectionrecordadapter.cpp:84-87.
2. F-5.2-2 (rows 7,34,108,180): vocabulary has no inversions (jointdecoder.h:97, jointdecoder.cpp:248,260) so rs.inversion always empty; record's numeral takes figure from same first-event bass (jointnotationrecord.cpp:248-251) - disagreement with L2-S28/L3-S4 is at the producer; write-back's share narrower (formatSymbol, nashvilleBassSuffix write slash bass for non-member bass; alternatives get committed bass, sectionrecordadapter.cpp:192).
3. F-5.2-3 (rows 27,130,275,283): aug sixth formats "#VII" major, "" minor; It/Fr/Ger branch :888 fails since root is tonic. Scope understated: root-named symbol written into score at notationcomposingbridge.cpp:1220-1222, notationimplodebridge.cpp:1167-1170, notationinteraction.cpp:8322 (German sixth in C -> "C/G#"). Root cause: record publishes tonic as root (jointnotationrecord.cpp:218,231) - DT-30 founding instance (H-4-19) repeat.
4. F-5.2-5: correct; root upstream (record publishes unnormalized content score, jointdecoder.h:140); DT-29; context menu shows same (notationcontextmenumodel.cpp:91).
5. F-5.2-10: correct; 21-entry parent table thrice (chordsymbolformatter.cpp:799-803, :840-844, chordanalyzer.cpp:1397-1401), scale table twice (:788-796, :457-465) - DT-3, rows 85-94, 118-127 no note; already documented at chordanalyzer.cpp:1389-1396 (OI-168); legacy only, #10 applies.
6. F-5.2-16 counts places wrongly: distinct derivations are record's class target, formatter 909-962, labelTonicizations, emitAppliedLabel's broadened trigger (functionrelationallabel.cpp:252-301).
7. F-5.2-14 names only groupKeyAreas; cadence detection reads same gate (sectioncadencedetection.cpp:90,142,187,215); row 270 CONFIRMED conflicts - should be ADD:<layer>.
8. Row 291 arithmetic wrong (sum 18 > 16-byte buffer; holds 8 digits signed, 9 unsigned); rows 291, 210 carry CODE-WRONG on established literals.
9. Row 141 invokes L2-S27, wrong label (VII7->III shown V7/III) but NONE, no finding.
10. Row 275 omits F-5.2-2, 7, 8.
11. Missed DT-32: functionromannumeral.h:26,59,66; .cpp:32; functionrelationallabel.h:26,83-84,110,114; .cpp:110,226.
12. Missed DT-27: chordsymbolformatter.cpp:901-905, :869-873.
13. Possible missed: keymodeanalyzer.h:111 "[0,1] EMISSION SIGMOID" but record arm writes nats (sectionrecordadapter.cpp:294) - like F-5.2-13; not a row of this batch.
14. Tags rows 188,197,198,258 arguably WRONG:L2 (recompute L2 degree) - adjudication; dormant.
Held: F-5.2-6,7,8,9,11,12,13,15,17; consumer lists and tests-only claims (searched src/ and batch_analyze.cpp).

#### Batch 5.3 (Agent tool: 424558 ms)
14 findings hold; 72 rows, counts match; anchors resolve; no British spelling.
1. Rows 62, 65, 66 (56, 57 unreached): missed DISAGREEMENT CODE-WRONG vs L3-S5 (i), L3-S1 - context menu offers chord symbol and RN for rootless record chord (rootPc -1, sectionrecordadapter.cpp:241, :206): csfPitchClassName names -1 as "B"/"H" (chordsymbolformatter.cpp:59, 192, 748), RN degree from -1 (:837); menu checks only non-empty (notationcontextmenumodel.cpp:93, 110); addAnalyzedHarmony writes it. Chord-staff emitter (notationimplodebridge.cpp:1168) and region path (notationcomposingbridge.cpp:1221) suppress. Frequency not established.
2. F-5.3-9 cites unreached addAnalyzedHarmonyToSelection as production (row 45; no caller in src/ or tools/); region path (notationcomposingbridge.cpp:1207-1209) also writes published numeral - menu disagrees with two writers.
3. F-5.3-7 points to a wrong fix: groupKeyAreas (sectionrecordadapter.cpp:361; sectionanalyzer.cpp:779-803) is confidence-gated smoothing, not Ruling 2 maximal runs (L3 spec line 1882: D-472 superseded); should say no carrier of the key-area fact exists.
4. F-5.3-8 misses third respelling path: tuplet-overlap clearing loop (notationimplodebridge.cpp:739-770) re-creates parts from pitch + key sig (#12, DT-4); emitter could spell from identity.rootTpc/bassTpc (sectionrecordadapter.cpp:242, 253).
5. Row 22 (cpp:359): findTupletOnTrack checks chord staff's own track; comment :707 "If source tracks have a tuplet", var srcTuplet (:358); path fires only on re-implode; cleanup :1333-1342 repairs. Would write contradicted-comment finding at :707 + DT-14 candidate.
6. Row 61 (8346): Harmony removed while iterating segment->annotations() (segment.cpp:899-921, 1438-1446) - UB; same in production addAnalyzedHarmony (notationinteraction.cpp:8234-8239). Row 62: menu items for rest/chord (notationcontextmenumodel.cpp:267-270, 215-221) do nothing (addAnalyzedHarmony returns unless note, :8212-8215). Neither bears on inference (#10 may discard).
7. Row 3 (cpp:94, literal 2): fixed 960 ticks = half-measure only in 4/4, 2/2; should be CODE-WRONG finding at :92 (DT-31); word stands.
8. Row 4 (cpp:94, 480): DT-3, hand copy of Constants::DIVISION read at :98.
9. Rows 7, 8 (cpp:114, 120): DT-8 nats gap vs 0-1 preference (default 0.35, :844-846) - live once modal reading published (:106); comment :104 says "unwired" but it is wired with no effect; row 8 FACT borderline, on its premise ASSUMPTION.
10. Rows 11 (cpp:203), 14 (cpp:242): edges wrong - finishRun never called without active run (:250, :264; empty returns :175-177), guard never fires (DT-7); :242 inactive only at region 0. FACT stands.
11. Row 45 (8256): DT-26 widened search not named; tools/ outside tools/audit/ has only text mentions in tools/notation_seams - claim stands. Missed: test comment notationinteraction_harmony_pinning_tests.cpp:33-35 "THE PRODUCTION FUNCTION" (DT-27), anchor :8258 off by two (DT-12); notationcomposingbridge.h:185-187 "per-note UI path" (DT-27, batch 5.2's unit). F-5.3-12 Roman test skipped (:211).
12. Missed second places: F-5.3-6 repeated at cpp:874-875; F-5.3-5 examples at cpp:929-930 ("C major"/"D Dorian" vs "C maj"/"D Dor").
13. Row 44 / F-5.3-4: header h:44-45 "within the time range" but record decoded over whole score (cpp:1408-1410, 1421).
14. F-5.3-14 overstates L2-S14 ("exactly where" vs "only where"); conclusion holds.
15. F-5.3-1: "main caller" should be "sole caller" (:758, 768, 1127, 1132); unit's L3 half (outside_unit_tag_table.csv:22) borrowed-chord key search (:1229-1310) not named; other written derivations not named: key-relation label (:943-980), pivot search (:999-1061).
16. Row 2: detectCadences import :77 serves only R2 call site (retires with R2); hasAssertiveKeyConfidence import :76 unused. F-5.3-10 cites notationactioncontroller.cpp:363-366 without folder (src/notationscene/internal/).

#### Batch 6.1 (Agent tool: 383978 ms)
A. Findings: (1) F-6.1-1 holds. (2) F-6.1-2 holds but wider: sectionrecordadapter.cpp:344/347 copies spanViewSegments' overlap test and slice bound (comment :337 "the same rule"); differ on empty/inverted window - add DT-6 duplicate and DT-31. (3) F-6.1-3 holds but `where` incomplete: same claim at chordanalyzer.cpp:150-151 and harmonicfunctionlayer.h:112-113 (contradicted by its own 122-124); paramoverride.h:43-48 "PRODUCTION fit surface" while constants read on legacy arm (e.g. notationcomposingbridge.cpp:654-672) - DT-27 candidate. (4) F-6.1-4 conclusion holds, text wrong: tools/batch_analyze.cpp:3678-3679 calls recognizeProgressions under --dump-progressions (non-joint, so no production consumer still holds; DT-26); header "reachable only from its own module + tests" contradicted; "NOT built here" yet progressionrecognizer exists; layer names L5/L6/Layer-5 (harmonicvocabulary.h:45,46,49,98,276; .cpp:334) DT-32 unrecorded.
B. Missed contradicted comments: (5) jointnotationproducer.h:48-49 says chain same as batch_analyze --joint-inference decode + assembleNotationRecord; batch never calls assembleNotationRecord (runJointInference 4776-4813 -> writeJointInferenceJson 4696-4773 computes bass role/RN/symbol itself) - should be CODE-WRONG + DT-31; two code paths for published facts (#9, #10(a)). Also h:72-73 "empty exclude set is the batch/corpus path" false. (6) paramoverride.cpp:93-94 "written only by ..." - resetPostScoringRules (cpp:164) also writes; no consequence, DISCARDED under #10.
C. False consumers/reasons: (7) registerInt/registerBool have no caller anywhere; rows 51,52,109,110 cite nonexistent registration calls; intRegistry/boolRegistry (rows 30,31) always empty; int/bool branches (rows 55,56,85-87) cannot fire (DT-7); rows 57,88,89 say tests reach bool branch - none can (paramoverride_tests.cpp:109-110: 37 globals all doubles). Words stand, reasons wrong. (8) Row 42: tools/stage5_fit_driver.py POST_SCORING_RULES (156-162) is live (used :558, stage5_2_2b_evidence.py:46), 13 names, 4 (GateA, GateF, GateGB, GateGC) not in ruleNameTable (paramoverride.cpp:111-113) so strict loader aborts (cpp:333-335) - DT-3, "must match" comment :153 contradicted.
D. Unsurfaced duplications: (9) segment cap 4 at jointnotationproducer.cpp:57 and batch_analyze.cpp:3998,4172,4315,4581,4805; load chain again 4787-4800 - worth fixing #10(a)(b). (10) 0.01 of kStepBudget derivation thrice (harmonicfunctionlayer.h:129, paramoverride.cpp:369, batch_analyze.cpp:5353) - legacy, maybe DISCARDED. (11) 21 preference-field names twice (cpp:206-228, 235-243). (12) isDiatonicDegree repeats collectionMask degree sets (analysisutils.h:105-106), tests-only. (13) "Tune as %1" built twice (appmenumodel.cpp:163-171, 485-494).
E. (14) Row 19: all four bridges discard rec.error silently (notationcomposingbridge.cpp:735, :1499; notationimplodebridge.cpp:1423; notationtuningbridge.cpp:780) - DT-23 candidate. (15) Rows 23,133,189 scope narrower than DT-26; re-run over src/ and tools/ - hold. (16) Rows 146,147 minor offsets FACT circular - strictly ASSUMPTION or RULED; no production load. (17) Rows 180,182,186,188 ASSUMPTION consistent; enum comments h:236-238 differ slightly - DT-22 candidate, discard. (18) Row 58 reason should say why R1 doesn't retire applyPrefsOverride (fields read in regiontonecollector.cpp). (19) Rows 2-10 call producer "glue" - self-invented label.

#### Batch 6.2 (Agent tool: 391786 ms)
NOTE: this self-check opened OPEN_ITEMS.md:122 (OI-180) - §1 item 2 says the open-items index is not read in this pass. Also read docs/rules/gate_and_preset_policy.md and QML files.
All 160 lines present; F-6.2-1..5 hold; anchors resolve; American English.
1. Row :87:functions:1 publishes says 46 keys; actually 47 (26 + 21 mode priors).
2. Row :887:functions:1 edges: conclusion right, reason insufficient - values show it (out-of-box Lydian prior 0.00, modepriorpresets.cpp:151; no preset has it).
3. Rows :414, :431 leave open tonicAnchoredTuning vs TuningMode::TonicAnchored; settled: different jobs (rootOffset added notationtuningbridge.cpp:827-829, :209, :575 vs drift reference :852/:883); naming hazard only.
4. Row :594 cites OI-180 "not opened"; opened: OPEN_ITEMS.md:122 six-item retirement map, not R1-R10; SURVIVES stays; no DT-13.
5. F-6.2-2: analysistypes.h:336 comment "only used when useRegionalAccumulation is true" for harmonicBoundaryJaccardThreshold - contradicted twice (no reader of setting; field has no analysis reader, only paramoverride.cpp:220, :461); add to where or hand to owning batch.
6. Missed finding: icomposinganalysisconfiguration.h:33-34 says no chord-staff settings, yet modeNameConfidenceThreshold, minimumDisplayDurationBeats, minKeyStabilityBeats (h:113-135) read by notationimplodebridge.cpp:845-851 - should be DISAGREEMENT CODE-WRONG (same as F-6.4-1). Weaker: minimumDisplayDurationBeats comment chord-track only, also notationcomposingbridge.cpp:1472.
7. Rows :363, :368 inferKeyMode: QML reads it (ComposingAnalysisSection.qml:132 checkbox, enables :349-613, ComposingChordStaffSection.qml:135, ComposingStatusBarSection.qml:93); label promises effect code never has - raise beside F-6.2-2.
8. F-6.2-1 substance right (readers notationcomposingbridgehelpers.cpp:162-182, notationharmonicrhythmbridge.cpp:92-112, callers flag-false); missing DT-26 batch_analyze search (tool uses modePriorPresets via --preset; joint path preset-independent at batch_analyze.cpp:4672); could cite gate_and_preset_policy.md:58-59.
9. DT-3 two literals, no finding: 'equal' at :109 copies TuningKeys::EqualTemperament (tuning_keys.h:50); eps :889 and 1e-6 :890; fallbacks 0.35/0.5/8.0 at notationimplodebridge.cpp:846/849/852; 0.5 notationcomposingbridge.cpp:1472; Fraction(1,2) :1040; 0.25 notationharmonicrhythmbridge.cpp:85; "roman" notationimplodebridge.cpp:1184 - to adjudication or OPEN_ITEMS row.
10. Caveat rows :537,:547,:562,:577,:594 "always default" only if key never stored; stored false for :594 sends every bridge to legacy; unchecked.
11. Outside tables: docs/rules/gate_and_preset_policy.md:515-519 allows "a preset-specific threshold override" contradicting FRAMEWORK §3.3 and its own :58-59 - raise separately.
[6.2 cont.] Checked correct: F-6.2-3 (sectionrecordadapter.cpp:291/294, notationimplodebridge.cpp:101-121, exposure_constants.json:18/22; DT-8 instance); F-6.2-4; F-6.2-5; "no setter caller" rows; DEAD clamp bounds; UNFIT reasons.

#### Batch 6.3 (Agent tool: 521989 ms)
Read also settling table settle_reading_c.csv, ARCHITECTURE.md (post-freeze). Row set matches (205: 146 decls, 48 fields, 8 crosslayer, 3 functions); families and tag checks right; anchors resolve; "no caller/subscriber/reader" claims hold. Only British spelling "honours" in F-6.3-2.
1. 21 mode-prior getters, 21 setters, applyModePriorPreset (h:139-222, h:225): "legacy arm only:" opening misused (also reached from preferences page and currentModePriorPreset; settling table marks modePriorIonian live). Would write "SURVIVES; its two analysis readers run only on the legacy arm."
2. Same rows: getters and h:225 carry CODE-WRONG/F-6.3-2, setters NONE though same fact - one treatment for all 43.
3. F-6.3-2 bundles two: (a) legacy-arm preset dependence (resolveKeyAndMode, analyzeHarmonicRhythm, settled exempt, retire with legacy) - candidate discard/defer under #10 (D-003 supports §3.3 reading); (b) on production the mode-prior controls change nothing; comment notationcomposingbridgehelpers.cpp:153-155 "live UI honours..." wrong-arm (DT-27) - worth fixing. Split; drop notationharmonicrhythmbridge.cpp:85 (onsetBoundaryThreshold unsettable; real defect is hard-coded 0.25 fallback, OI-156). "honours" quote or "honors".
4. F-6.3-2 legacy reach list incomplete: tools/batch_analyze.cpp:791 (analyzeScoreNotation, called :5629 under notation dump modes) calls analyzeHarmonicRhythm; batch tool doesn't register composing module (initModules :270-276), config null, no prior read - conclusion stands, call must be named (DT-26).
5. ~20 rows (h:24, 42, 68, 77, 78, 82, 83, 86, 87, 90, 91, 94, 95, 99; fields h:241-245) and F-6.3-1 say only "Grep over src/"; re-run over batch_analyze.cpp and tools/ - conclusions stand; should name both.
6. F-6.3-1 duplicates F-6.2-2, F-6.4-2; F-6.3-2 duplicates F-6.2-1. Same false claim at analysistypes.h:336 and ARCHITECTURE.md:2851-2853 - where omits. No QML binds the property (only tests write it). CODE-WRONG right, worth fixing.
7. inferKeyMode (h:41, h:42) NONE, but checkbox "Analyse for key/mode" (ComposingAnalysisSection.qml:132, enables :349+) turns nothing off - needs finding (DT-7) or DISCARDED record. "Analyse" British (noted).
8. No row for h:81 onsetBoundaryThreshold getter - correct: settling table marks exempt (settle_reading_c.csv:506), generator drops exempt rows. No action. [answers 6.2's observation]
9. DT-3 null-config fallbacks unmentioned: notationimplodebridge.cpp:846/849/852/1184 (0.35, 0.5, 8.0, "roman"), notationcomposingbridge.cpp:1472 (0.5) copy defaults at composingconfiguration.cpp:158/163/168/208 (bears on h:31, 85, 86, 89, 90, 93, 94, 121, composingmodule.cpp:41). Two disagree: tonicAnchoredTuning null config false (notationtuningbridge.cpp:565/803) vs registered true (h:53, 54); unknown tuning key gives Just Intonation not "equal" (notationtuningbridge.cpp:84-92), h:49/50 edge incomplete. Let ride OI-156 or DISCARDED.
10. h:24 reason cites "FRAMEWORK §5 not a layer" but passage (FRAMEWORK.md:793-801) doesn't name settings storage; reword.
11. Range comments not enforced: onset 0.1-0.6 (icomposinganalysisconfiguration.h:107-108; h:82), alternatives 1-3 (:57; h:46) only in edges - should be findings or DISCARDED.
12. Small: composingmodule.cpp:41 omits notationcomposingbridge.cpp:730, notationtuningbridge.cpp:775; h:62 omits notationtuning_tests.cpp:468/471/474; rows h:83, 87, 91, 95, fields h:241-244 "yet" implies unnamed intended consumer.

#### Batch 6.4 (retry, Agent tool: 583186 ms; first attempt ended on authentication error with no points)
Declares: two Greps under tools/ returned hits from tools/audit/ (gen_notation_surface_audit.py, p3_pass2_sweep.py, deciding_act_recovery.json and others); relied on none. Most facts hold incl. F-6.4-1..3 main claims.
1. icomposinganalysisconfiguration.h:27:crosslayer:1 says 43 ...Changed() declarations; Grep gives 42. 2. F-6.4-4 "128/75 gives +25.5": 925.42 c, so +25.4; other figures right.
3. F-6.4-4 wider: tuning_utils.h:52-58 names semitone 8 under Augmented aug fifth and 9 under Diminished dim seventh; one semitone count = one spelling, so chromatic raised root (aug unison) tuned as minor second.
4. tuning_system.h:170:decls:1: comment :131-132 "unambiguous for any pitch incl. chromatic passing tones" contradicted by semitone-6 branch and :135-136 - add to F-6.4-4 (CODE-WRONG).
5. tuning_system.h:189:functions:1, :192:literals:1: default comment :186-187 inverted (0.0 right for absolute tables Kirnberger/Werckmeister, wrong for root-relative Pythagorean/meantone); row :192 reason says so, row :189 takes comment as premise - add :186-187 to F-6.4-5.
6. F-6.4-5 "under tonic anchoring" conflates: root placement switched by bool tonicAnchoredTuning (notationtuningbridge.cpp:565, 575-576, 803, 827-828); TuningMode::TonicAnchored selects anchor reset (:852) vs drift (:883+); applyTuningAtNote never reads tuningMode; TuningMode comment (tuning_system.h:92-95, 104) contradicted even for Just; rows h:67, 68, 73, 74 silent on overlap.
7. modeNameConfidenceThreshold (h:117, 118): on record arm region mode always Ionian/Aeolian (sectionrecordadapter.cpp:151, 291), suffixes identical, no effect (notationimplodebridge.cpp:101-106) - DT-7 shape; comment :113-116 legacy-only (DT-27 candidate); SURVIVES stands, reason change + finding.
8. minimumDisplayDurationBeats (h:125, 126): comment :121-123 chord-track only, also applied to Add-harmony annotations (notationcomposingbridge.cpp:1470-1475) - missed CODE-WRONG candidate.
9. F-6.4-2: analysistypes.h:336 comment contradicted, in text not in where; "(§4.1c)" h:102 names no document (DT-12 candidate); DT-26 search should name src/ and batch_analyze.cpp (ran: no hit, conclusion stands).
10. Legacy-arm rows (onsetBoundaryThreshold h:110, 111; 21 mode-prior rows; applyModePriorPreset h:261) miss tools/batch_analyze.cpp:791 (from :5629) and notationcomposingbridge.cpp:783, 790 (testing path); row h:110 cites notationharmonicrhythmbridge.cpp:118 which only copies local value. Conclusion unchanged.
11. useJointNotationRecord (h:146, 147): retires "at the retirement map" but no R1-R10 names it - DT-13, in reason, no finding; would raise.
12. just_intonation.h literal rows concede "stated convention"/"no read grounds or refutes" = UNFIT test: :105 (45/32 tritone root) UNFIT; :66 (9/8), :74 (9/5), :109 (9/5), weaker :65 (16/15) for adjudication; Pythagorean/meantone same spelling choices.
13. DT-3/#6: rootOffset table (just_intonation.h:98-111) repeats tuningOffset (:63-76) except index 6 (comment :93); rows :98-:110 silent. equal_temperament.h:39:functions:1 "equal" at composingconfiguration.cpp:109 matches TuningKey::EqualTemperament by history (DT-3 candidate; literal is 6.2's).
14. quarter_comma_meantone.h:58:functions:1: wolf fifth and "3 flats to 3 sharps" (comment :48-50) have no counterpart (offsets relative to chord root) - should be CODE-WRONG finding.
15. tuning_system.h:102 "(see backlog_drift_reset.md)" - no such file in repo (DT-12, founding-instance shape); no row covers it.
16. Class comments just_intonation.h:44, pythagorean.h:47, quarter_comma_meantone.h:45 "aug fourth for Major/Augmented" - code uses for every quality but Dim/HalfDim. Minor.
17. kirnberger.h:72, 74, 76, 79, 81 (C#, Eb, F, Ab, Bb) and comment :37-40: FROM MEMORY, not established - Kirnberger III schisma on F#-C# with F-C pure (F 498.0, Bb 996.1, Eb 294.1, Ab 792.2, C# 90.2); if so five values ~1.96 c high; "cited, not opened" correct under brief; adjudication should open source.
18. just_intonation.h:88:functions:1 carries CODE-WRONG/F-6.4-5 but is the one function matching comments - NONE; semitone-6 branches (just_intonation.h:78, pythagorean.h:81, quarter_comma_meantone.h:83) with F-6.4-4 defensible, defect at function rows.
19. h:53, 54 inferKeyMode: "Analyse for key/mode" greys other controls, nothing branches (showKeyModeInStatusBar still honored, notationcomposingbridge.cpp:833) - DT-17 shape; #10 probably DISCARDED, recorded.
20. tuning_system.h:170:decls:1 lists tuneNote (tuning_utils.h:128) as consumer - no caller under src/.
21. icomposingchordstaffconfiguration.h:48:decls:1: unrecognized stored string also written as Roman (notationimplodebridge.cpp:1185-1192), not only when interface absent.
22. h:265 currentModePriorPreset "exactly match" is within 1e-6 (composingconfiguration.cpp:890). Trivial.

#### Batch 6.5 (Agent tool: 420448 ms)
Most rows hold; F-6.5-1, -2, -5, -6, -8, -9 confirmed. Did not run bundle47_check.py (unsure whether it writes into --out).
1. Row notationtuningbridge.cpp:184:branches:1 / F-6.5-3: FreeDrift arm of 184 ternary never runs (only caller 1080 in else of tuningMode==FreeDrift at 1072; DT-7); F-6.5-3 cites dead code; conclusion stands on 1076-1079 (anchor forbids segmentation 1060); row 184 drop CODE-WRONG.
2. Row :1187:branches:1 misses contradicted comment: line 847 "In FreeDrift sustained notes NEVER split" and tuning_system.h:100; only gate is allowSplitSlurOfSustainedEvents (1187; 1184-1186 "In both modes"); FreeDrift tie chains segmented 1059-1060, 1090-1091 - CODE-WRONG at 847, tuning_system.h:100, or widen F-6.5-4.
3. Row :533:unit:1 applyTuningAtNote: Tune-as path ignores anchors and tuning mode (no hasTuningAnchorExpression/tuningMode in 533-743; anchors counted 611, retuned 648-651, split 695-712) - contradicts tuning_system.h:38-41, 46-48, 111-113; F-6.5-3 and rows 611, 639, 692 should name.
4. Row tuning_utils.h:96:branches:1: HalfDiminished (analysistypes.h:145) is seventh quality fixing minor 7th (rows 70, 79 read so); ASSUMPTION stands for Major, Diminished; reason should except HalfDiminished.
5. Rows notationcomposingbridge.cpp:83:literals:1 (WRONG:L2) and :389:literals:1 (CONFIRMED/DEAD) inconsistent; convergence test 509-513 compares key and chord labels - cap bounds chord reading too. Would give 83 CONFIRMED, DEAD, "legacy arm only:", withdraw F-6.5-7 (or name L3). Edge: at cap widest window returned (573 after 558).
6. Row notationcomposingbridge.cpp:64:unit:1 CONFIRMED vs rows 83, 1040 sent to L2/write-back - one unit one answer.
7. Row composingpreferencesmodel.h:40:unit:1: resolveKeyAndMode (notationcomposingbridgehelpers.cpp:157-184) also reads mode priors (legacy fallback from notationcomposingbridge.cpp:638/754); batch_analyze.cpp:188-208 applies preset priors; DT-26 search should be named; conclusion unchanged.
8. Row :479:unit:1: tuning_tests.cpp calls only isTuningAnchorText; not a consumer.
9. Missed contradicted comments: tuning_utils.h:46-50 "scale degree" vs chord member above root (row :60:functions:1); tuning_system.h:46-48 anchor marks note vs every note of chord in voice (row :479); tuning_system.h:109 susceptibility "computed per note" vs no caller (row :512:unit:1).
10. DT-12: notationtuningbridge.cpp:520, notationtuningbridge.h:48 point to backlog_tone_weight.md, not in repository.
11. Duplications unraised: kEpsilonCents twice (569, 813); four-whole-note back limit thrice (667, 884, 1192); staffEligible lambda repeats staffIsEligible (row 602); kEpsilonCents at 813 two roles (rewrite tolerance and drift-text rounding 933; DT-29).
12. F-6.5-4 text names 575, 209 but where omits; rows :209, :575 NONE while 827 carries finding.
13. Rows werckmeister.h:68-79: which pitch at 0 cents is convention; "C deviates 0 by definition" overstates (adjudicate).
14. Rows :184:literals:1, :1147:literals:1 ESTABLISHED "by definition" but anchor convention ASSUMPTION in rows 183, 516, 871 - reason should say fixed only under convention.
15. Edges: row notationinteraction.cpp:8822 addAnalyzedTuning calls apply() even when applyTuningAtNote returns false (8839-8840; tuneSelection rolls back 8815-8819); row tuning_utils.h:25 include redundant (tuning_system.h:32).

#### Batch 7.S (Agent tool: 511775 ms)
Guard blocked python -c on tables; counts reconciled by hand. Read held DCML data (tools/dcml/...).
1. MOST IMPORTANT: F-7.S-27 confirmed in held DCML data and large - _compute_root_pc (tools/dcml_parser.py:150-159) raises lower-case vi/vii in minor by a semitone then applies the sharp: e.g. #viio7/vi in F major (tools/dcml/ABC/harmonies/n01op18-1_01.harmonies.tsv:17) gives root D; file's own root column (8 fifths, C#) gives C#. Every DCML #vii in minor rooted on tonic; every #vi in minor a semitone high. Grep: 11,381 rows with #vi/#vii numeral across 1,095 harmonies files (not split by mode). Comment line 141 checks rule against music21 not DCML (M-S23 (c); DT-2/DT-30). Self-check would treat as STOP under #3/#13: every DCML root figure published so far graded against these rows.
2. Missed M-S16 (d): compare_rn.py:458-462 unparseable numeral + roots agree -> 'partial'; a8 counts partial as RN agreement (DT-15); DCML It6 same (root as tonic). Should be DISAGREEMENT CODE-WRONG.
3. Missed M-S17 convention 4 in music21-filtered tools: three_way_classify returns no_dcml when our root missing (compare_analyses.py:499-500); oracle_root_metric docstring (30-32) never charges; run_validation covered count (216) omits. Comment :495 "DCML data not available" contradicted at a place F-7.S-1 cites.
4. F-7.S-13 points at wrong code: compare_analyses.py:274 is align_regions (ours vs music21); DCML counts are compare_ours_vs_dcml_direct (744) and compare_dcml_anchored (804); lines 774-778 count DCML no-root row as our disagreement (breaks M-S16 (d); contradicts docstring 755).
5. F-7.S-28 misses Italian sixth: It/It6 rooted on tonic by regex dcml_parser.py:133 and graded (DT-30 founding); only Ger/Fr fall into unscored_dur.
6. F-7.S-4, F-7.S-52 miss version case: ABC is DCML 1.0.0, phrase mark `\\` (964 marks in 69 files); parse_cadence_phrase_markers keeps it, compare_l6_oracle and c1_reliability read as 2.x {/} - M-S3 (e).
7. Silent drops (DT-23): dcml_parser.py:629-630 except/continue drops WiR folder; dcml_parser.py:679-680 missing offsets file disables transposition correction for 12 pieces (F-7.S-10); c1_reliability.py:299-300 corrupt dump skipped.
8. F-7.S-79 twin: --key-breakdown cross-corpus prints aggregate only (compare_rn.py:1057-1059).
9. F-7.S-51 misses third matcher: c1_reliability boundary row (327-330) any-mark-within-tolerance, not one-to-one.
10. F-7.S-66 and M-S58 "(ABC included)" / "all development beds" wrong for c1_reliability (line 307 skips no-cadence file, 322 no-phrase-mark file) - M-S48 (c)/M-S58 (d) file rule partly carried out, PARTIAL should credit; boundary row doesn't use match_points; F-7.S-54 right for compare_l6_oracle.
11. M-S29 (a) reason misdescribes: key_disagree when degree token differs and quality equal (compare_rn.py:486-489); case difference gives quality_disagree; F-7.S-26, F-7.S-44 imprecise (_same_quality compares whole token). Conclusion holds.
12. F-7.S-3 search Q-7.S-3 `altchord|alt_chord` but TSVs carry `alt_label` (668 files); Grep alt_label over tools/ and src/ 0 hits - conclusion stands; search/name should be corrected (DT-26).
13. Wrong remainder place: Q-7.S-10 line tools/build_score_census_registry.py:49 gives hit count as line; first hit line 10; F-7.S-9 repeats; pin written at line 185 (DT-12).
14. Anchors: F-7.S-22 search_direct.py:589 provenance string, objective at 382-384; F-7.S-54 :62 should be :47 (_OUR_CAD_TO_GT); _gt_cadence_family line 65 returns base on both branches; F-7.S-2 :551 should be :566.
15. F-7.S-7 SPEC-WRONG doubtful - would say CODE-WRONG (modes beyond two from producer departing L2-S6; M-S7 (c) leaves four open; by-the-third rule an ASSUMPTION).
16. M-S65 should be LOCATED not NOT-CODE (prohibition kept; inconsistent with M-S73 (b)).
17. Overlapping pairs: F-7.S-56/F-7.S-58; F-7.S-21/F-7.S-25 - don't count twice.
18. M-S19 (e) left "not read" - capacity budget search could have been run.
19. "Governing tools" (F-7.S-8, -20, -31, M-S28) undefined label.
20. Tables carry superseded layer names (L1.5, L5, L6, Layer-6 tools) unmarked (DT-32; e.g. batch_analyze.cpp:111).
Holds: every search reconciles; 79 finding ids defined, unique, referenced; search ids defined; reason ids match finding column; F-7.S-1, -2, -5, -6, -10, -12, -14, -16, -21, -23, -32, -50, -51, -52, -61, -62, -79 check out. Out-of-order ids (F-7.S-50, -24, Q-7.S-38) DISCARDED under #10.

#### Batch 7.1 (Agent tool: 473161 ms)
1. keycollectionprobe.h:89 comment "chord scorer entered from three places" - many more callers (regionanalyzer.cpp :999, :1208, :1397; harmonicsegmenter.cpp six; sectionanalyzer.cpp:443; chordpostpasses.cpp:246; chorddiagnose.cpp:54; regiontoneprimitives.cpp:507, :565; notationcomposingbridge.cpp:656; chordslicedecoder.cpp:464) - new DISAGREEMENT CODE-WRONG. F-7.1-1 stands.
2. Rows keycollectionprobe.h:93-95 regionCommitCalls: bumped only at regionanalyzer.cpp:991 (Pass-1); Pass-2 commits :1208, :1397 uncounted (store fanout :1262, :1454); comments h:93, regionanalyzer.cpp:988-990 true only in part (DT-31) - new finding.
3. keycollectionprobe.h:52 "all on the live region path" - region path is legacy (record arm notationcomposingbridge.cpp:730-738) - DT-27.
4. Rows chorddiagnose.cpp:23, :24: comment 43-50 "EXACT production pipeline ... byte-identical ... BY CONSTRUCTION" - diagnoseChord stops at gates (:172, :176); commit site then runs refineSparseChordQualityFromKeyContext, applyTonicPriorToSparseChord (regionanalyzer.cpp:1015-1018) which can overwrite quality (sparsechordrefinement.cpp:179, :222); "production" names legacy (DT-27); row 66 repeats - new CODE-WRONG.
5. jointrender.cpp:33 (rows 58, 59): comment "the .ours.json quality string a8/compare_rn grades" - compare_rn grades RN case (:155-189, :478-489), never reads quality; a8 :212 only copies; compare_analyses.py:373-375 compares it (batch 7.9); analyze_inversion_errors.py:353, :374 test for seventh - new CODE-WRONG. F-7.1-2 M-S41 comparison confirmed (jointrender.cpp:36-44, jointprimitives.cpp:64-67).
6. Row 58 / F-7.1-3: ADD:L2 defined for mixed rows; this row tag measurement no charters (bundle47_rows.csv:2338) - adjudicate which check applies; L2-S4 comparison due: HalfDim {0,3,6} published HalfDiminished rendered "m7b5" (sectionrecordadapter.cpp:134); AugSixth published Major no extension (139-145) vs L2-S4 (iv) - DISAGREEMENT for L2.
7. F-7.1-5 with rows 80, 121 in tension (UNCLEAR vs CODE-WRONG); only line 101 says "UI sliders"; checkable defect is DT-3: tunable fields three lists (bounds() :444-466; setter chain paramoverride.cpp:206-228; prefsFieldNames :232-244), diverged over minDistinctPcsForCandidate, preferMinorOverMajorAdd6 - reframe F-7.1-5 as duplication (#6).
8. F-7.1-4 stands; paramoverride.cpp:225 labels minDistinctPcsForCandidate "frozen; read-only rider only" - cite for #10.
9. Row 60 (chordanalyzer.cpp:25) assumes contradicted by its edges and chordanalyzer.cpp:1059-1060.
10. Rows keycollectionprobe.h:112, :117: bumped per candidate (postscoringgates.cpp:496-511, :560-573), not per gate; edges should say.
11. DT-25 rows 3, 60, 70: MU_KEY_COLLECTION_PROBE, MU_KEY_COLLECTION_SIGMASK_VARIANT change batch_analyze output (second changes diatonicToKey and Gate I/L swaps in any process linking module); not in help, BUILD_AND_TEST.md, REPRODUCIBILITY.md; #16 stamp cannot capture env var.
12. DT-3/DT-23 rows 32-57 note_events.json loader: note_fields/event_fields (gen_note_events.py:420-421) never checked; short array; no pieces -> ok=true empty map; 480 hard-coded jointdecoder.cpp:40, batch_analyze.cpp:4739; ticksPerQuarter read only by joint_decoder_tests.cpp:69.
13. DT-27 paramoverride.h:43-48 (rows 61, 69) "PRODUCTION fit surface". Lower.
14. Rows 78, 79 cite M-S19 (a), (e) but compared reads none; "no tool reads it (Grep)" scope unnamed; confirmed over src/ and tools/.
15. Rows 84-87 UNFIT: reason doesn't consider whether field definition fixes [0,1] (analysistypes.h:198-207) - may be ESTABLISHED.
Confirmed: F-7.1-1, F-7.1-6 (harmonicfunctionlayer.cpp:44-48), DEAD/UNFIT split vs chordanalyzer_tests.cpp:288-298; KeyModeAnalyzerPreferences::bounds() no caller; 61 entries; RawFanoutSummary/fanout rows; ignoreDeclaredMode keyresolver.cpp:242-250; R-map names no SURVIVES unit.

#### Batch 7.2 (Agent tool: 405654 ms)
1. Missed finding: analyze_inversion_errors.py default corpus tools/corpus/baroque is joint arm (manifest "inference_arm": "joint"); joint writer puts alternatives [] and no chordScoreMargin (batch_analyze.cpp:4760); 0 occurrences in 352 .ours.json; line 224 turns None into 0.0 -> every margin "<0.25", Q2 100% "No alternatives", Blocker B 0, Blocker C 100%; validate_corpus_dir at 102 with no arm demand (a8 demands joint). DT-7 + DT-23. Rows 77:functions:1, 254:branches:1, 261, 366, 370, 357, 360, 101:branches:1; F-7.2-10, -11 describe logic default input never reaches.
2. analyze_inversion_errors.py:376 Blocker A never fires: winner quality from qualityToString (batch_analyze.cpp:811-823)/jointOursQuality never gives Dominant7/Major7/Minor7/Diminished7; correction acts only on Major/Minor (postscoringgates.cpp:185-188) -> winner_has_7th always false - DT-7. Comment 348-351 places exemption in chordanalyzer.cpp, actually postscoringgates.cpp:322-332 (DT-12).
3. _infer_quality misreads more: 7#5 (chordsymbolformatter.cpp:341), 7sus, 7sus2 (353, 375) as Dominant7; Maj7#5, Maj7sus as Major7; m9b5, m11b5 (310-312) as Minor; 5, 5b as Major. Row 63:branches:1 should be ASSUMPTION/CODE-WRONG/F-7.2-11; row 59 name Maj7#5, Maj7sus.
4. F-7.2-4, rows a8:430, a8:463 understate: classify_pair returns partial when either RN unparseable and roots agree (compare_rn.py:457-462); M-S16 (d) opposite both ways.
5. Silent drops in analyze_inversion_errors.py no finding: skipped_no_m21, skipped_no_regions counted never printed; WiR parse failure `pass` (168). Rows 141, 145, 153, 164 "counted" wrong. DT-23 + M-S16 (c), (d).
6. Literal verdicts inconsistent: rows 231, 232, 234, 235, 236x2, 280, 298, 316, 317, 320, 333:1, 333:2 ESTABLISHED "cited, not opened: OI-133(c)" but code comment (225-230, 291-297) says values "owe no derivation" -> UNFIT (like rows 70, 40, 8, 12); comment "classify nothing" contradicted by 315-320 (count targetable errors); DT-2.
7. Union-of-boundaries loop copied more than row a8:68 says: mode_grading_adjudication_probe.py:141-157 replica (rows a8:158, a8:226 list it as consumer); gen_wir_alignment_probe.py:96-110 another - at least four places.
8. a8 docstring stale (_our_key_tonic, parse_rntxt_file vs _our_key_ident, load_wir_regions; DT-12); "byte-for-byte" holds only for bucket_dur, scored_dur (262) (DT-31). Rows a8:67-70, a8:262.
9. Row batch_analyze.cpp:130:crosslayer:1 (F-7.2-12): L0/L1 S-15 (Ruling 35) says consumer may not redefine eligibility predicate - static staffIsEligible redefines; header scope policy notationanalysisinternal.h:25-33 broken by include; comment line 360 stale anchor; --joint-inference (5607-5618) never uses excludeStaves - divergence reaches only legacy and diagnostics.
10. Small: row a8:135:branches:1 transposition-by-3 also fires on octatonic (like row 137 F-7.2-13); class (a) rows a8:109, a8:132 pitchClassSet union of onset pcs (batch_analyze.cpp:4726-4730) not sounding set (DT-9); row a8:161 should carry F-7.2-5; row a8:579 build_mapping SURVIVES maps gate row a8:272 retires under R10 - reconcile. Confirmed F-7.2-1, -2, -3, -5, -6, -7, -8, -9, -13; -10, -12 right as far as they go.
Reads: two Greps under tools/ used `!audit/**` instead of `!tools/audit/**`, showed file names under tools/audit/ and preview lines of tools/audit/decisions/backbone_decisions.json and decision_candidates.csv (not opened). Read tools/corpus/baroque/corpus_manifest.json, grepped its .ours.json.

#### Batch 7.3 (Agent tool: 493597 ms)
F-7.3-1, -2, -3 core claims hold; most rows hold.
1. Phrase-end branches (958, 1022, 1095): phraseBoundaryTicks returns computePhraseBoundaryProfile picked set (phraseboundaryview.cpp:98-185, 387-463): fermatas, tempo texts, breath marks, key-sig changes, double/final/repeat barlines (at measure end tick), repeat starts, ritardando arrivals, surface peaks; barline marks and peaks fall on a region start tick so lower_bound marks the following region as phrase end. ASSUMPTION stands; cells should describe real set; comments 390-396, 951-954 "fermatas" contradicted - missing DISAGREEMENT CODE-WRONG; compared should name L0/L1 S-39.
2. Runner-up key (rows 560, 686, 1429, 1497; writeJointKeyJson line 1103): keyRanked[1] from resolver re-run with tool's own previous-key chain (683-687) vs region key hr.keyModeResult (regionanalyzer.cpp:1061) or joint decision under --joint-key-wiring (526); comments line 510 "(== keyRanked[0])" and 671-673 "orchestrator only stores winner" contradicted (HarmonicRegion keyAlternatives regionanalyzer.cpp:552, 1062 ignored). DT-28, DT-6. Differ under --joint-key-wiring; default not established. Missing CODE-WRONG at 510, 671.
3. Rows 660, 712 (cap 3) should not be ESTABLISHED: FQ-6 explains explicitness not value (analyzed_section.h:58-61 "preserved verbatim") -> UNFIT; two literals (DT-3); consumers wrongly list chordScoreMargin (reads alternatives[0] only).
4. F-7.3-1 holds + DT-16; tool includes both headers with correct predicates (122, 130) (#6); line 360 stale anchor (notationcomposingbridge.cpp only `using` at 65; definition notationanalysisinternal.h:71; DT-12); excludeStaves not passed to runJointInference (5615) - joint output untouched; src re-applies staffIsEligible (regionanalyzer.cpp:600, 866; keyresolver.cpp:156) so effects are extra exclusions and reference staff choice.
5. F-7.3-3 stale anchor: line 496 analyzeHarmonicRhythm defined notationharmonicrhythmbridge.cpp:69.
6. Rows 317, 331 false edges: muse::io::suffix lower-cases (muse/framework/global/io/path.cpp:131-134).
7. Rows 768, 720 notation dump: tool registers no IComposingAnalysisConfiguration -> bridge config null (notationharmonicrhythmbridge.cpp:83-113): key priors struct defaults (differ from app on 11 of 21 modes per line 227), onset threshold literal 0.25, --preset ignored; check_parity.py compares preset priors vs struct-default priors.
8. Row 1381 (1.0 uncertain bar): third copy tools/measure_joint_probe.py:69 KEY_UNCERTAIN_BAR (DT-3); no tool reads `uncertain` (c1_reliability.py:209, calibration_fit.py:95 read keySeqMargin, keySigmoid). Verdicts stand.
9. Rows 1689, 1707, 1709 --diagnose-measures: displayed measure numbers not unique (restart at section breaks 454-456; offsets 441) - "measure N" can match two measures.
10. Open-items candidates: row 679 region with no measure dropped silently (DT-23; fire not established); duplications: quality-name mapping thrice (rows 811, 1618; harmonicsegmenter.cpp:63); cadence input/phrase-end build thrice (rows 936, 1004, 1076); inline RN block 1309-1320 retypes makeResult (functionrelationallabel.cpp:44-54) while comment says "not a re-implementation" (DT-31); hand-copied template names (row 1633); three pc-name tables (line 852 flats: "Db" vs productionKey C# major). DT-32: "Layer-1.5" (391), "Layer-3" (512, 1350), "Layer-5" (1230, 1387-1391).
Minor: row 842 pathTaken only normal/fallback (keyresolver.h:74); row 1301 value also reaches combined/combinedBoundary (functionoutput.cpp:123-132), none printed, DEAD stands; rows 1190, 1254 indexing borne out; row 1254 openMark always false (1300); rows 1813, 1817 empty list if top score <= 0 (not established).
Confirmed: cited source lines, caller lines, fmtDouble callers, DEAD rows 150, 517, 1684, 1812, margin/fan-out readers, M-S1 for writeJson, American spelling.

#### Batch 7.4 (Agent tool: 359864 ms)
Read also FRAMEWORK §10.2 (B8) and headings, a few lines of cc_cadence_aggregate_prototype.py and cc_audit_localmodulation_accuracy.py, the whole dispatch incl. after-freeze part.
1. F-7.4-1: M-S22 governs FRAMEWORK §10.2 B1-B9; only covering checks (2317, 2321, 2326) answer B8 (FRAMEWORK.md:1399-1402); determinism (2264), boundary-set (2301, 2308), positive width (2337), constant sonority (2351, 2358, 2366), tie span (2383, 2394) are not B-statements -> those rows `none: outside the measurement design`, NONE; narrow F-7.4-1 to row 2326. (Blind pass could not read §10.2.)
2. F-7.4-1's reading of M-S22 (b) (every violating moment) should be labeled a reading; M-S22 falsifier names only violating pieces.
3. New candidate rows 2317, 2321: covering anchored to first..last eligible boundary; B8 asks whole loaded domain; leading/trailing stretch with no eligible note invisible. CODE-WRONG or BOTH-RIGHT-DIFFERENTLY.
4. Same rows: front()/back() on empty slice vector when >=2 boundaries - UB, the failure the check exists to catch (DT-23) - finding vs M-S22 (b).
5. F-7.4-1 where omits 2351, 2358.
6. F-7.4-3 correction: detectFunctionalCadences admits cadence only where arrival ends a phrase (functioncadence.cpp:220, 295, 352, 400, 444), flag from boundary detector ticks (batch_analyze.cpp:3192-3193) - rests on same wrong object as F-7.4-2.
7. F-7.4-4 out of date: M-S49 (e) way 1 applied 2026-12-12; tool computes no type share, only confusion matrix (compare_l6_oracle.py:46, 163-168); underlying gap is no DCML vocabulary at L3 in src/.
8. Findings attached by proximity: enumerator cases 3000-3007 and default 2999 CODE-WRONG though correct; rows 3468 (comma), 3502 (minorMode) carry findings; 3497 has F-7.4-3 not F-7.4-4 though 3498 writes type. Keep class on 2997, 3123, 3467/3468, 3494-3500; rest NONE.
9. Unconfirmed: boundary field probably includes piece edge ticks (markers added to picked set phraseboundaryview.cpp:454-455; compare_l6_oracle.py:312-314); M-S47 falsifier forbids counting edges.
10. DT-32: tables use L1.5/L4/L5/L6 without marking as tool's names (F-7.4-2/3/4, rows 132, 196, 238, 242); tool comments 2948-2995, 3142-3169, 3211, 3237, 3288, 3364, 3462, 3614 are DT-32 hits.
11. Row 196 "the live home key" for inferLocalKey echoes comments 3150, 5521 "production key path"; nothing in src/composing/analysis/joint/ calls inferLocalKey - DT-27 candidate.
12. Row 3196 DT-6: tool's per-slice filter keeps playing grace notes, decoder drops them (chordslicedecoder.cpp:151).
13. Row 2553 DT-8: runner-up confidence is emission score, keyConfidence a sequence margin.
14. DT-28: region key is local key but keyConfidence is home key's (3561-3562; 3626-3628).
15. Row 2836 DT-17/23: --dump-vl accepts excludeStaves and silently ignores it.
16. Rows 2529, 2750, 3535 (literal 2) DEAD holds on different ground (slices can start at release-only ticks).
17. Row 2465 edge wrong (%.6g keeps two decimals 1000-9999 ms; loss only from 100000); rows 2535, 2538, 2774, 3546 understate. Low.
18. Rows 2647, 2649 ESTABLISHED "cited, not opened" borderline; inconsistent with row 2616 (24 UNFIT) under same header.
19. Row 3318 (1e9) ground cites comment (functionresolver.cpp:463-464) not computation (450, plausibility range).
20. Rows 2786, 3593 (literal 1, 0 for absent) lean UNFIT. Low.
21. compared consistency: runFullSpine phrase/cadence compared with M-S47-49 but region fields (graded by run_bach_preset.py), runChordDecode, runKeyModeDecode marked outside - adjudicate.
Would send 1, 3, 4, 6, 7, 10-12, 21 to an open-items row.

#### Batch 7.5 (Agent tool: 420520 ms)
Read also dispatch instruction, gate_and_preset_policy.md, tools artifacts (decode_parity_ref.json, fit_grading_summary.txt, adoption_measure.py) post-freeze. 192 lines in order; all CONFIRMED; American; citations accurate.
1. Second silent empty-output path (rows 4776, 4804, 4805, 4696; F-7.5-6): decodePiece complete=false no segments when cannot reach last event (jointdecoder.cpp:838-841); runJointInference never reads r.complete - empty region list, exit 0, no stderr; pipeline_snapshot_tests.cpp:2138-2141 says happens when run of no-new-note events longer than seg cap 4. DT-23, tied to F-7.5-3. In-app producer same (jointnotationproducer.cpp:57-59; batch 6.1).
2. F-7.5-2 and rows 4720, 4723, 4761, 4766, 4696: evBass is lowest note attacked at event (jointdecoder.cpp:74-88, 114-117; header 67), not lowest sounding; held bass unseen; disagreement with L3-S4 stronger; row 4761 edge wrong.
3. M-S40 (bass-note share) never compared - bears on rows 4720, 4761, 4766, 4696, 3846, F-7.5-2, -4; F-7.5-4 should cite M-S40; F-7.5-5 could add record computes signature-based key spelling (jointnotationrecord.cpp:225).
4. Print-precision rows 3856, 3859, 3869, 3897 misread fmtDouble (%.*g significant digits; batch_analyze.cpp:171-176); 1.0625 prints 1.062; row 3897 edge false (prints 4e-07). UNFIT stands.
5. F-7.5-3 on parity drivers (3998, 4172, 4315, 4581): reference records "seg_cap": 4 (decode_parity_ref.json) - fixed by reference; drop L2-S7 CODE-WRONG there (DT-3 typed literal). L2-S7 belongs to 4805 and jointnotationproducer.cpp:57. Provenance: seg_cap 4 part of ratified adoption config (gate_and_preset_policy.md:52-58; adoption_measure.py:69; adoption_record.json); measured with, not shown >= longest span; fit_grading_summary.txt:50-51 seg_cap 6 / top-K 12 ahead on every axis (two settings changed at once).
6. F-7.5-6 evidence: probe_run.py:115 grades Python decode; batch grader a8_rebaseline_measure.py:366-368 counts empty piece as empty_ours, reports it (508-511); M-S16 (c) point holds; "326 always extract not checked" overstated (runJointAdapterFacts exits 1 at 4497; runJointDecodeFromAdapter fails overall_pass 4624).
7. F-7.5-1 where lists 3820 but row 3820 NONE - 3820 picks carry-root slice; remove. Grid move by grader measure_joint_probe.py (_dcml_root_by_region); docstring 15-17 "SAME way robust stop is" DT-31; runJointProbe for closed work - #10 discard may apply.
8. #6 duplications prose only: region options thrice; JSON reader four times (3928, 4075, 4255, 4385); selected-weight read thrice; segment comparison twice (4004-4016, 4584-4596); 1e-6 twice; bass-role/seventh derivation repeated from record.
9. DT-27 comment 3911 calls joint estimator "DORMANT" (row 3919 edges).
10. Parity drivers pass with nothing compared (3919, 4066); missing reference piece uncounted (3990, 4165, 4307) - DT-23/DT-26.
11. Row 4739 480 source is jointfactadapter.cpp:53 kTicksPerQuarter, not Constants::DIVISION; three copies with probe_run.py:97 (DT-3).
12. Row 4766: no bass -> bassIsRoot false while bassPitchClass null (DT-28); compare_analyses.bass_is_root_breakdown counts as not-root.
13. Row 4696: constant keyConfidence 1.0 read by compare_analyses.py:104 -> cc_layer3_keymode_baseline.py:472, 803, characterise_bir_false.py:309 - propose finding (#12, M-S17).
14. Row 4247 "always exits 0" - exits 1 on four load failures (4268-4294).
15. Row 3765: tick2segment null when no segment at tick 0 (src/engraving/dom/utils.cpp:176-190); both branches tick 0 (DT-7).
16. Rows 4369, 4372: rounding upstream in round4 (jointfactadapter.cpp:223, 272).
17. DT-11: comment 4654-4656 hand-copies adoption root 77.03, RN 64.12, key-local 78.42 (block 4648-4673 uncovered).

#### Batch 7.6 (Agent tool: 416072 ms)
Nine findings and most rows hold.
1. Rows 119, 129, 149 (batch_analyze.cpp 5421, 5461, 5657): referenceStaffForAnalysis returns 0 when no staff eligible (398-407), so bound test fails only with no staves; edges wrong; actual: key signature read from staff 0, an excluded staff - unrecorded. FACT holds.
2. Row 207 (c1_reliability.py:216, RULED): keyfail from compare_rn._our_key_ident (382-396) also None for unparseable key / mode outside vocabulary - M-S16 (d) says disagreement; propose CODE-WRONG; F-7.6-4 "two causes" really three. Not checked whether any joint-corpus key falls there.
3. Row 117 (5406, ASSUMPTION, no finding): isChordTrackStaff (365-373) drops Harpsichord/Clavichord; analysis test regiontonecollector.h:73-88 (copy notationanalysisinternal.h:50) matches "Chord Track", checks show() and instrument; comment 360 claims match, points to notationcomposingbridge.cpp (now notationanalysisinternal.h:71). DT-16, DT-6, DT-12, DT-31. Reaches legacy/diagnostic paths incl. key-margin and full-spine dumps graded by c1_reliability. Add finding.
4. Row 138 (5544) / F-7.6-2: comments 5540-5543, 5037-5039, 5562-5563, 5584-5585 "identical to how frozen gate corpus was produced"; help 2125-2128 keySigmoid = .ours.json keyConfidence; corpus records inference_arm joint (tools/corpus/baroque/corpus_manifest.json:14) - DT-27; c1_reliability.py docstring line 32 says sigmoid from frozen corpus, code reads key-margin dump (209, 220). F-7.6-2 should name these.
5. ROW LIST GAP: c1_reliability.py:64 SQUASH_K_L3_MARGIN = 1.0 has no row (only line 65); places every L3 margin in bins; calibration_fit.py:105 reads it into committed maps; would be UNFIT; value copy of keymodesequence.h:147 uncertainThreshold = 1.0 (DT-3). Row-list script appears to skip literals of value 1.0 (DT-26) - fault of row list, not batch.
6. Row 110 (5353) and rows 100, 103, 104, 106-108: 0.01 margin thrice (harmonicfunctionlayer.h:129, paramoverride.cpp:361-370, batch_analyze.cpp:5353); 0.70 four times beside analysistypes.h:196; 0.125 twice beside harmonicfunctionlayer.h:127; comment 5296 "== production/global initializer" is DT-3 signature. ESTABLISHED stands.
7. Contradicted tools/ comments/help, edges only: row 27 help 1964 --section-level also passed to runFullSpine (5527); rows 40-41 comment 4891-4894 overrides also passed at 5527, 5592 (DT-10); row 107 comment 5321-5323 0.10 vs 0.125; row 102 comment 5269 Baroque only preferMinorOverMajorAdd6 differs - actually kWStepIn (0.125 vs 0.10).
8. Row 105 (5314): comments 5292-5295, 5315-5320 Default preset "configuration users actually run" - production is joint arm with no chord prefs (4776-4833) (DT-27); premise checkable by Grep (#18).
9. DT-23: rows 114, 127, 131, 133, 135, 137, 139, 141, 143 unchecked std::ofstream - exits 0 having written nothing; at 5551 c1_reliability.py:206 then skips piece silently.
10. Rows 162, 241: marks with no tick dropped (304, 321) uncounted - M-S48 (b), M-S47 (c) ABSENT point; unequal-length lists skipped silently (DT-23).
11. Rows 238, 241 (307, 322): ground is M-S48 (c) (and M-S47 (c)) -> RULED; compared should name M-S48; excluded files not counted.
12. Rows 249-250 (width 78 ESTABLISHED circular) vs 179-180 (rounding 3 UNFIT) - judge alike.
13. Rows 163, 240 argue M-S28 not in compared; 238 omits M-S48; rows 199, 215, 257 carry F-7.6-4 without naming in reason.
14. Row 169 nbins=10: M-S55 (a) fixes declared/pinned count not value 10; reason should say so.
15. Row 159 / docstring 14-15 "self-validated byte-for-byte" covers only bucket and scored durations (a8_rebaseline_measure.py:261-266) (DT-31).
16. Row 167 assumes imprecise (guard fires when x+k negative); rows 2-3 argv vs QCoreApplication::arguments().
17. F-7.6-6: 480 ticks quarter note not M-S28 (d) beat in compound metre; F-7.6-1: 0.0 fill at 256 also breaks M-S17.
18. DT-7 for fire-count: rows 167, 212, 147.
Held: F-7.6-2 (5547-5548), F-7.6-3, -5, -6, -9; rows 93, 144, 86-90, 92, 112, 115, 136, 147, 225.

#### Batch 7.7 (Agent tool: 409824 ms)
Read the dispatch instruction in full; stage5_fit_driver.py, run_bach_preset.py, c1_reliability.py, a8_rebaseline_measure.py, compare_rn.py, compare_analyses.py, dcml_parser.py, conformal_check.py, tests/test_metric_scripts.py. Two Greps over tools/ failed to exclude tools/audit/ (post-freeze). All 12 findings hold; 7 need adding/re-classing; ~15 unrecorded problems.
1. F-7.7-1 holds (stage5_split_registry.json:251-334: bwv244.3, 244.44 held out beside nine fitted bwv244; bwv245.17, 245.28 beside eight); split by stage5_fit_driver.py:208-223 (music21 key, line 194) - belongs in where; no content identification before split (M-S19 (c)).
2. F-7.7-2 holds (calibration_fit.py:246-248); artifact publishes held-out post-map ECE (287-290).
3. F-7.7-3 holds; bigger gap: no capacity budget declared (#20, M-S19 (e)); isotonic parameters grow with data, Platt almost unregularized (C=1e6, line 175) - add ABSENT/MISSING.
4. F-7.7-4 holds + four gaps: mean log mass (M-S55 (e)) absent; direction value opposite sign (c1_reliability.py:122 agreement minus confidence vs M-S55 (d) mass minus agreement), second clause absent; diag_of per-bin rows dropped by fit_row (229-238; DT-5); calibration_fit's copy of c1.measure_l3 loop drops keyfail accumulator (c1_reliability.py:217).
5. F-7.7-5 holds; global_key replaced on first numeral line if C major opening (dcml_parser.py:512, 559-563); fix to hand: a8 cell key_verdict_local (a8_rebaseline_measure.py:194-202).
6. F-7.7-6 holds; probe docstring overclaims (DT-31): lines 25-26 "reduces EXACTLY to a8's b_cls_b_dur" false for 12 transposed editions (a8 uses load_wir_regions, 390) and in default --anchor rebuilt; lines 28-29 per-piece self-check runs only with --anchor own (156; default 420).
7. F-7.7-7 understated: key_agree_committed_pct divides by committed_dur (469, 477) - all keyfail and dcml_keyfail cells in denominator as disagreements; c_key_fail_dur not in summary (460-485) - M-S17 falsifier; dcml_keyfail duration never added (M-S16 (d)); root-declined cell's key verdict dropped (232, 271; DT-15). New CODE-WRONG at cc_eg2_probe.py:469;477; rows 111, 158 reasons wrong.
8. F-7.7-8 re-class: committed-only share allowed (convention 6); missing is convention 4 root share; rebuildable from published fields; should be ABSENT/MISSING; rows 139 (232), 148 (271) ASSUMPTION -> RULED (M-S17 conv 6); probe is DT-15 founding instance (EG-2 -16%).
9. F-7.7-9 holds. 10. F-7.7-10 holds; tests pin "genuine" (test_metric_scripts.py:511, 536) - fix changes them (#11); filter also in a8_rebaseline_measure.py:272-296 batch_gate_cases (DT-6). 11. F-7.7-11 holds (152, 161, 165, 154). 12. F-7.7-12 holds.
13. Uncovered/unreadable duration never published (M-S16 (c),(d)): rows 109, 110, 112, 133, 165, 178 (cc_eg2_probe) - unscored_dur in memory only; row 109 reason wrong; calibration_fit rows 16, 25, 33, 41 same - ABSENT/MISSING owed.
14. Aug sixths and NC via shared parser (M-S25 (c), M-S16 (a)): It6 matches numeral pattern (dcml_parser.py:466-469), root tonic (133), graded; Ger65, Fr43, NC skipped, previous span runs over; rows 28, 42, 110, 157, 179 overclaim.
15. calibration_fit joins margins to regions by start tick (95-99) without same-run check (#18 Class A); collect_l4 uses dump (124); coverage check (339-353) stems only. Row 12.
16. Row 39: missing l4Composite binned at 0.0 (137) - DT-23, against M-S17/M-S54 (a) no-fill.
17. Rows 8-9, 58: fitted map stamps corpus hash (silently ? on failure, DT-23), no tool commit, registry blob, dump stamp (#16).
18. Rows 43, 45, 58: quantity calibrated (squashed L3 margin, L4 composite min of three) not M-S54 (a)'s principal value mass, labeled Class P (273) - finding owed.
19. Copied code (DT-6/DT-3), no finding: rows 12, 28 collect_l3/collect_l4 copy c1_reliability.py:182-271; row 93 merge_runs copy a8_rebaseline_measure.py:473-490; row 147 _accumulate repeats 230-250; row 156 _classify_cell repeats 114-153; row 209 cc_oi125_extrapolation_probe.py:84-104 re-implements _dcml_tick_for though docstring line 14 says "no second tick matcher, #6".
20. Row 235: characterise_bir_false.py:46-47 "keep MANIFEST_SCHEMA_WITH_ARM in sync with run_bach_preset.MANIFEST_SCHEMA" wrong (must stay 2); edges repeat; comment needs finding.
21. Rows 4, 90: cc_eg2_probe calls tools/corpus/<preset> legacy arm (docstring 5-7) but a8_rebaseline_measure.py:76-88 says joint output since OI-178; validate_corpus_dir without expect_arm (197, 331) (DT-27).
22. Rows 181-184: --intersect coverage check never fires (381-382); only_rebuilt/only_legacy always empty though pieces dropped at 337-338 (DT-7).
23. DT-23 sites: calibration_fit 80-81, 89-90, 125-126, 134-135; cc_eg2_probe 174, 183, 209, 218, 347; cc_oi125 61-62, 69-70. Rows 17, 20, 34, 37, 123, 126, 131, 134, 170, 213, 216 FACT no finding.
24. DT-7 harmless: row 221 abs_tick always None on WiR (dcml_parser.py:43-49); row 31.
25. Row 242 reader list omits cc_decomp_measure.py, cc_round2_measure.py, cc_round3_measure.py (DT-26).
26. DT-11 hand figures in docstrings: cc_oi125 20-27; characterise_bir_false line 2 ("22"); cc_eg2_probe 19 ("~63%").
27. Rows 43, 58, 98 reason ids missing from finding column.
28. Row 62 (1e-6) should be NONE keeping F-7.7-2 in finding; row 242 compared mixes none + M-S1; rows 263-272 should read none.

#### Batch 7.8 (Agent tool: 394591 ms)
Anchors and code claims mostly hold; cross-references correct except B.
A. (1) F-7.8-1 holds, rule looser than stated (dcml_parser.py:562: global key set while global_key=='C' and not regions; regions added at end of measure line). (2) F-7.8-3 where cites :480 (unrelated); failing set at :324, :328 (:595-596, :647). (3) F-7.8-5 example wrong on this path: parse_rntxt_file merges unmatched tokens (NC, Ger65, Fr43, N6, Cad64; dcml_parser.py:466) into previous span; dropped cells are matched-but-unrooted numerals; finding stands on those. (4) F-7.8-6: load_wir_regions exceptions folded into NO_WIR (:519-523, bare except) - DT-23. (5) F-7.8-8 BOTH-RIGHT-DIFFERENTLY unsupported - propose CODE-WRONG.
B. (6) :713:branches:1 clean_key_agree_pct_vs_global - F-7.8-1, F-7.8-3 apply; make CODE-WRONG with F-7.8-1, -3, -9. (7) :688, :689, :691 share denominator but name different findings (688 omits F-7.8-7, -1, -3; 689, 691 omit F-7.8-4; 691 omits F-7.8-7). (8) :365:functions:1 reason names F-7.8-1, -3 but finding column empty; :317, :470 name F-7.8-4 in edges with empty finding column.
C. (9) :239:functions:1 c1_reliability.py:162 reuses a8.build_piece_grid, not same loop - evidence this tool could reuse it. (10) :93:crosslayer:1 should compare M-S7 (_our_key_ident maps five dominant-family modes, compare_rn.py:313-319; M-S7 (c) leaves four open) - DISAGREEMENT BRD or SPEC-WRONG. (11) :755/:788: report never stamps WiR annotation corpus (tools/dcml/ untracked, .gitignore:24) - ABSENT MISSING (M-S9 (b), #16). (12) Missing ABSENT M-S27 (b), (d). (13) :484:branches:1 enharmonic cause never fires (DT-7) - name F-7.8-2. (14) :282, :291 NONE defensible; should name M-S17 and why not governing (robust_stop_diff.py:102). (15) :92:crosslayer:1 timeline from our regions (compare_analyses.py:548-617), sensitivity unreported - M-S9 (c) consistency. (16) :462 FACT rests on M-S28 (a) while compared "none"; :173, :447, :488 likewise. (17) check_parity.py:83:branches:1 cites batch_analyze.cpp:1482 (writes number only); numbering at :438-449 (pickup shares number 1; no measure written as 0, :635).
D. (18) DT-6: check_parity.py:52 _find_batch_analyze has 18 other copies in tools/; :93 _run_batch_analyze; :239; :678 cshare repeats share - no finding kind fits. (19) #16: report examples and tie order depend on pool finish order (:640 branches/literals, :800). (20) DT-5: keyconf_pop (:233), pcs (:313) reach no output. (21) Header drift (lines 21-22, 37, 40).

#### Batch 7.9 (Agent tool: 381619 ms)
Read self_check.md, DEFECT_TYPES.md, tables, cited M-S statements, compare_analyses.py lines cited. Ran one `python -I -c` test of the regex at line 176. Declares: one Grep over tools/ with glob `!audit/**` returned lines of other batches' tables (7.16, 7.17) and tools/audit/l5/ records; not used.
A1. compare_analyses.py:176 _RN_BASE_PATTERN lists I{1,3} first: IV, IV7, It6 -> I; iv -> i; #iv -> #i (tested). _rn_base/_rn_base_cased equate I and IV, read It6 as I; inflates rn_agree, rn_agree_pct (both DCML summaries), music21-side full_agree. Comments 174, 186-197 contradicted; no test of _rn_base; It6-as-I = DT-30 founding; dcml_parser.py:133 reads IV right -> two readers disagree (DT-6). New CODE-WRONG finding (rows 42, 44, 63, 74, 139, 143, 149, 157, 159, 168).
A2. Rows 47, 55, 122, 128; comments 229-233, 277-280, 527-529: "either span" rule tested only on largest-overlap partner (293-300, 677-685); e.g. ours [0,100) vs A [-200,45), B [45,55), C [55,300): A wins, 45/100 and 45/245 < 0.5 -> unaligned though B inside; dcml_direct_summarize agree_pct over aligned only (960) - flattering the comment says rule prevents (DT-31, DT-15); docstring 17-19 misstates. CODE-WRONG finding.
A3. F-7.9-8 right only for some callers: via compare_files abstain arrives as -1 (_load_region default line 99; batch_analyze.cpp:1457), guard 499 never fires, graded disagreement (matches M-S17); fires where caller maps negatives to None (oracle_root_metric.py:293; tests/test_oracle_root_metric.py:205-208 "NOT charged") - convention caller-dependent. Unrecorded: music21 no aligned region (1305 passes None) -> DCML-labeled region classed no_dcml; docstring 495 and label 1127 no_dcml_data say "DCML data not available" - false; graded set filtered by music21 alignment (M-S1). Narrow F-7.9-8, add CODE-WRONG.
A4. Rows 140, 145, 150, 158: It6 root tonic (dcml_parser.py:133) graded (M-S25 falsifier); Ger/Fr no root -> dcml_disagree, never excluded/published as class. New ABSENT (MISSING) or DISAGREEMENT for It6.
A5. Rows 45, 46, 139, 149, 159: docstrings 735-740, 797-800, 815-817, 865-866 say rn_agree None when unparseable; _rn_base_cased returns unparsed text (203), compared and counted in rn_scoreable; M-S16 (d) broken for numerals. CODE-WRONG; widen F-7.9-5.
A6. Rows 99, 102, 107: possible unit mismatch: our and DCML table beats quarter-note (batch_analyze.cpp:694, dcml_parser.py:243); RomanText beats as written (dcml_parser.py:556), _dcml_tick_for multiplies by ticks per quarter; if RomanText counts beat unit (half in 2/2, 3/2; dotted quarter 6/8) onsets misplaced (DT-8) - FROM MEMORY, not opened; _infer_ticks_per_beat returns ticks per quarter (misnamed). Check: one WiR chorale in 2/2 or 3/2 by hand. Candidate beside F-7.9-9.
B. Row 69 _matches_alternative lacks unresolved-root and Unknown-quality guards (not "the definition", DT-6). F-7.9-7 stands; classify near-agreement path line 396 unguarded. Rows 68, 153 contradicted docstrings no finding (394, 8, 418 "indices 1-2" vs loop over all, batch writes up to three batch_analyze.cpp:660; 811-813 "no coverage" only zero overlap vs also unplaced spans 827). Row 122 names align_regions duplication, no finding (#6, DT-6). Row 121 RULED edge contradicts M-S3 (a) (two labels one tick both spanned and counted in compare_dcml_anchored; RomanText collapses same-beat, dcml_parser.py:543-567) - finding or UNCLEAR. Row 105 lacks F-7.9-9 (siblings 99, 102, 107 carry). Row 89 edge misstated (Fx: letter stripped, xalt becomes mode; no effect). F-7.9-1 text implies compare_dcml_anchored uses 0.5 threshold - none (811, 833-841); fault is per-row count, largest region stands for span. F-7.9-6 confirmed (keyName "Gmaj" batch_analyze.cpp:826-829 vs "G major" music21_batch.py:177; branch never fires DT-7); comment 387 contradicted; _tonic/_extract_mode read same string differently (DT-6). Music21-only comparisons held to ground-truth statements (F-7.9-6 M-S23, F-7.9-1 align_regions M-S11, F-7.9-2 _rn_matches) - M-S1 puts music21 outside GT; state reading for adjudicator. F-7.9-4 misses 1157, 1158 headers. No literal row for -1 at line 99 (abstain convention; DT-26 candidate). Cap 20 three times (1106, 1112, 1113) DT-3, DISCARDED candidate.
C. F-7.9-2, 3, 5, 9, 10, 11, 12 stand (F-7.9-12 borne out by keymodeformatting.cpp:111-118); reader claims hold; tag checks CONFIRMED; American English OK. Outside batch: dcml_parser.py:141-154 roots lowercase vi/vii in minor a semitone higher; M-S23 (b) DCML counts on natural minor - both DCML comparisons inherit (parser batch's row) [corroborates 7.S self-check point 1].

#### Batch 7.10 (Agent tool: 535290 ms)
NOTE: this self-check read open-items rows OI-33, OI-144, OI-152, OI-322 (and cites OI-123, OI-155) - §1 item 2 says the open-items index is not read in this pass (same as 6.2's). Also read self_check.md, DEFECT_TYPES.md, all rows/findings, two tools whole, dcml_parser.py, compare_analyses.py, batch_analyze.cpp, producer key files, test file, measurement design.
1. Row compare_rn.py:164:functions:1 (extract_quality), branches :195, :203: line 179 cuts suffix at first `/`; RomanText slash also writes inversions and half-dim sign: V6/5, V4/3 -> Maj not Dom7; ii6/5 -> Min not Min7; vii/o7 -> Min. Grep: 2,307 such tokens in 369 Bach chorale analysis.txt (F-7.10-18's [no3]/V9 class has 6). dcml_parser._split_rntxt_applied (483-499) already decides slash meaning (DT-6, #6). Moves key_disagree/quality_disagree split on --wir-bach and a8 bucket_dur (a8 calls classify_pair on same WiR regions). New finding.
2. Row compare_rn.py:815:functions:1 (score_corpus_wir), crosslayer :78: lines 834-839 call find_wir_file, parse_rntxt_file directly, bypass load_wir_regions (715-732) OI-142 correction of 12 transposed chorales; OI-144 named compare_rn --wir-bach raw reader, acceptable for secondary scripts, resolved without routing; row :78 PUBLISHED misses corrected GT published at load_wir_regions not read - two views of GT (#6); tool comment calls it "committed mode".
3. F-7.10-16, rows :375, :290, :350: regex rejection registered as OI-152 (open, deferred by user 2026-07-13, gated on parser's next touch; only Dorb2 occurs at HEAD: 4,080 Jazz ticks, 2,400 Default, 0 Baroque). OI-152 records user's correction: Dorb2 grades as parent key (C minor for D Dorb2), "NOT D minor" - yet _KB_MINOR_MODES holds dorb2 (same-tonic minor); fix F-7.10-16 implies would grade as user rejected. Row :290, F-7.10-14/15 should cite.
4. Rows :288, :290, F-7.10-15: dorb2, loc#2, loc#6, dor#4 can't reach _mode_class via _our_key_tonic either (row :288 says only for ion+, lyd#2); only loc, altdom graded without design mapping; F-7.10-15 overstates.
5. F-7.10-16 also DT-31: tests/test_metric_primitives_l0l1.py:470-489 "COMPLETENESS" call _mode_class directly, pass while six suffixes fail via _our_key_tonic; comment compare_rn.py:251-253 rests on that test.
6. Rows :525, :526 (DUPLICATED), "parity" label line 868: compare_analyses (774-778, 931) counts aligned annotation row with unresolved root as aligned-disagreeing; compare_rn 581 excludes; agreeing counts match, denominators differ (DT-31); row :525 "same denominator" wrong.
7. F-7.10-9, rows :147, :458, :459: only It reaches root-only fallback on annotation side (Ger, Fr, N, Cad64 no root at dcml_parser.py:133, excluded at 445); It gets tonic ("IT6" matches "I") - DT-30 founding; fallback credits tonic-rooted reading vs It6. Narrow, cite DT-30.
8. F-7.10-1, rows compare_omnibook.py:279, :222, :3: search scope narrow (DT-26): writer analyzeScoreJazz deleted under D-067 (69716deead per OI-322); repo-root oak_test*.json, eye_hurricane*.json carry fields; ARCHITECTURE.md:3575-3578 requires preserving fields, 3580-3609 records tool's 18.0% result it can no longer produce; BUILD_AND_TEST.md:472, docs/score_inventory.md:30 list tool. F-7.10-3..6 on never-run path (DT-7) - bears on #10 worth fixing.
9. Rows compare_omnibook.py:147, :148 (literal 6, UNFIT): beat written %.4g (batch_analyze.cpp:171-176, 1483); six-decimal rounding can't match triplet (1.333333 vs 1.333) - CODE-WRONG; row :147 premise false.
10. Row compare_omnibook.py:61: Δ7 test line 70 never fires (line 55 lowercases, 'Δ'.lower() = 'δ') (DT-7); add to F-7.10-4.
11. F-7.10-22, row :837: except Exception: continue (840) = DT-23 pattern OI-123 narrowed in score_piece; sweep missed this site; name DT-23, OI-123.
12. F-7.10-17, row :394: OI-33 enforced key denominator excluding keyfail (a8, robust_stop_diff); OI-155 user's 2026-07-13 ruling - conflict between enforced convention and M-S16 (d), for user, not coding slip.
13. Row compare_rn.py:489 (FACT) "different tonic by definition" fails: degree comparison includes case; dim/half-dim/aug coarse quality ignores case - case-only difference same tonic -> key_disagree; line 478 never compares accidental: ours bVI (in C) vs DCML VI (in c) partial = agreement; add to F-7.10-8; docstring 16-17 misdescribes key_disagree.
14. Row :725 "exact edges" holds on DCML-table path; --wir-bach label starts rebuilt from measure anchors (compare_analyses.py:590-645) - limit claim.
15. F-7.10-21 WiR: find_wir_file pairs by music21 source in annotation's remote.json (dcml_parser.py:602-632); unchecked is that our output came from same file - narrower gap.
16. Rows :628, :634, :640, :773, :780 FACT/NONE but F-7.10-22 describes them - carry it.
17. compare_omnibook.py:317 same pc comparison as :311 (F-7.10-3) but NONE.
18. Row :617 lists partial as disagreement while rn_agree counts agreement - cite F-7.10-8.
19. compare_omnibook.py:379, :380 ESTABLISHED as must equal 377 - one decision three literals (DT-3), record duplication.
20. NO ROW for compare_rn.py:318 (+1 altered-scale parent offset; 314-317 have rows; F-7.10-14 cites 318) - generator recorded nothing (DT-26); would be ESTABLISHED, MISSING, F-7.10-14.
21. NO ROW for CROSS_CORPORA (lines 90-101): decides graded corpora; verbatim copy of rerun_dcml_comparison.py:102-113 (DT-3, #6).
22. Row :70 except Exception: pass DT-23 pattern, no data loss - mark harmless.
23. compare_omnibook.py:173, :199: MusicXML allows decimal divisions/duration; int() raises, stops run; no edge.

#### Batch 7.11 (Agent tool: 613750 ms)
Read self_check.md, DEFECT_TYPES.md, cited M-S (1, 3-5, 9, 11, 16-19, 23-29, 47, 57, amended M-S3 (e), M-S28 (f)), cited code, callers, held DCML tables and WiR chorale files (Grep/Read). Memory index loaded at its start, not acted on. 272 rows, all CONFIRMED.
1. F-7.11-5, rows dcml_parser.py:134:branches:1, :566:branches:1, :42:fields:1: DCML aug sixth numeral column holds applied reading (vii or V, relativeroot V), type (It/Ger/Fr) in `special` column (e.g. ABC/harmonies/n01op18-1_01.harmonies.tsv:137, 272, 397); ~1,818 such rows in 453 files (unfolded copies incl.); only 7 rows put It/Ger/Fr in numeral. Parser never reads special - every DCML aug sixth rooted by applied reading, graded in root share - disagrees with M-S25 (c), no finding. RomanText: chorales spell Fr4/3 (146), Ger6/5 (340), It6/ii (216); NC, Cad64 never occur. Misses Neapolitan: N, N6, Nmaj7 (chorales 058, 194, 197, 262, 332, 360) fail _NUMERAL_TOKEN, dropped silently (M-S24 (a) 4). It6 matches with or without flag. Name DT-30 (dcml_parser.py:133 founding).
2. F-7.11-4, rows :38:fields:1, :562:branches:1: global_key readers understated - search missed getattr(..., "global_key"): a8_rebaseline_measure.py:182 (key verdict), compare_rn.py:413, classify_key_disagreement.py:278, 303 (DT-26 widened); :39:fields:1 local_key misses a8:194, measure_joint_probe.py, gen_label_tables.py:139 etc. Second bug: 'C' as "no key yet" value; chorale 175 opens `m1 C: I b3 vi a: i` -> global key a, wrong even under own first-key rule.
3. Rows conformal_check.py:27:crosslayer:1, :101:functions:1: L3 "correct" = cell["key_verdict"] (calibration_fit.py:100) from a8.build_piece_grid vs WiR global_key (a8:182) - L3 block graded vs derived RomanText global key, M-S5 says no GT; compared M-S19, M-S57 only. Missing M-S5 disagreement.
4. Rows dcml_parser.py:715, :666, :502:functions:1: comments 647-658 and load_wir_regions docstring "every graded consumer loads WiR through this path" - ~30 tools call parse_rntxt_file directly, skip transposition correction for 12 editions, incl. compare_rn.py:839, run_validation.py:478, theta_fit.py:104, 153, analyze_inversion_errors.py:165 - DT-31, #6; DISAGREEMENT CODE-WRONG.
5. F-7.11-1 borne out: n01op18-1_01.harmonies.tsv:157 #viio7 in D minor root column 5 fifths (C#), code gives D - every DCML leading-tone chord in minor rooted on tonic; "RomanText path agrees with M-S23 (b)" overstates: amended M-S3 (e) requires reading pinned per source and checked at source files; code applies one rule to all WiR. [corroborates 7.S self-check point 1]
6. F-7.11-8 settleable: n01op18-1_01.harmonies.tsv lines 7-9 mn_onset 0, 1/4, 1/2 at quarterbeats 18, 19, 20 - whole notes; "1-indexed quarter beat" comments (195-198, 243) wrong; _parse_fraction docstring right.
7. Rows :389:branches:1 (+ :403, :103, :380, :613, :623, :672, :343): silent substitutions/drops DT-23; row 389 reason says contradicts M-S16 (d) yet NONE, no finding; DT-23 founding instance names _resolve_dcml_key->globalkey; OI-123 narrowing added no counter.
8. F-7.11-3: held tables spell alt_label (668 files), not altchord.
9. F-7.11-9 in real data: relativeroot V/vi (Ger6/vi, n01op18-1_01.harmonies.tsv:137, 351) resolved as V only.
10. F-7.11-12: retained fraction is M-S57 (a) coverage coordinate; only convention 6's second quantity absent; weigh M-S57 (b), M-S17 "Where it applies"; second quantity not computable (graded only vs no-harmony spans parser drops, F-7.11-2; chorales no NC); link DT-15.
11. F-7.11-10: tool computes no comparison, prints two point values; cite M-S57 (e).
12. F-7.11-11: selection is stated deliverable (docstring 15-16) - add to where.
13. Reach of F-7.11-2, -3, -5: joint_estimator/gen_label_tables.py:135-146 counts L2 tables from these regions - dropped Neapolitans, variant lines, pivots' first readings missing from fitted tables; worth fixing #10 (a).
14. Row conformal_check.py:36:functions:1 notes duplicate evaluator theta_fit.py:69-82 "for adjudication", no finding id (#6, DT-6); row dcml_parser.py:334:branches:1 tick arithmetic retyped though docstring "reuses the EXACT arithmetic" (DT-31).
15. Row dcml_parser.py:31:literals:1 ESTABLISHED as tick factor; compare_l6_oracle.py:44, compare_progressions_oracle.py:49 use as "± one beat" tolerance (DT-29; M-S28 (d) counts beat by metre).
16. Rows conformal_check.py:32:literals:1-3: comments call correctness targets "coverage" (6, 32) vs M-S57 (a) (DT-8 wording).
17. Row conformal_check.py:133:functions:1: output JSON no corpus hash/tool commit (#16), inputs default C:/tmp/c1.
18. Row inject_m21_rn.py:168:functions:1: --out help "default: same as corpus dir" (175) vs default corpus_m21_xml (189); RATIO = None (35) unused.
19. Row corpus_registry.json:1:file:1: measured values with git_hash "unknown"; docs/rules/score_corpora.md names it companion reference (DT-11, #16).
20. Lines no row carries: module docstring 5-6 "columns mc, beat" stale (DT-12); current_key = 'C' (513) roots numerals before any key token in C (chorale 270 m1 VImaj7); repeated literals agreeing by history (round(...,4) five times, 1001 with 1000.0, paired 3s) (DT-3).
Items 1-7 would be open-items rows; report instead.

#### Batch 7.12 (Agent tool: 366103 ms)
Read self_check.md, DEFECT_TYPES.md, tables, three tools in full, cited code (dcml_parser, compare_rn, compare_analyses, run_bach_preset, a8_rebaseline_measure, oracle_root_metric, producer_key_modes, characterise_bir_false, batch_analyze.cpp, harmonicfunctionlayer.cpp:521, keymodesequence.{h,cpp}), M-S terms, M-S1-18, 25, 27; ran git ls-files, git check-ignore on report paths. Keep F-7.12-1, -2, -5, -7, -8 (scale arithmetic right; Lydian #2 meets criterion but not in set), -9 (a8_rebaseline_measure.py:181-190, compare_rn.py:362-365, 393-396), -11 (a8 add_cell drops same cells; probe-only fix fails its check (a)). F-7.12-1 addition: global_key starts 'C', label before any key token graded vs made-up C major (dcml_parser.py:512, 562).
1. measure_joint_probe.py:172:branches:1: bare except folds WiR load failure into NO_WIR (DT-23, founding shape) - add CODE-WRONG vs M-S16 (c),(d); rows :177, :527 overstate "published as M-S16 (c) asks".
2. Joint probe rows :177, :527, :284, :135: M-S16 (c) asks uncovered duration per piece/corpus; only piece count; F-7.12-12 should cover joint probe too.
3. #6/DT-3/DT-6: mode probe CONFLICT_MODES (92-98) copies compare_rn.py:313-319; _TONIC_RE, _split_key (100-111) copy compare_rn.py:321, :327; rows :66:crosslayer:1, :93-:96:literals:1, :103, :132:functions:1 note in reasons, no finding; reduce_rule_b now = reduce_baseline on five modes. KEY_UNCERTAIN_BAR = 1.0 (joint probe 69) copy of keymodesequence.h:147; rows :270, :371 note, no finding. Open-items candidates.
4. mode_grading_adjudication_probe.py:119:functions:1: docstring 4-9 (two parsers reduce differently), 17-18 (Rule A = oracle_root_metric.parse_our_key) false now (oracle_root_metric.py:129-132 returns compare_rn._our_key_tonic, Rule B) - CODE-WRONG (DT-31 family).
5. measure_fanout.py:109:literals:1, :113: console label "(>2 cap bites)" line 193 wrong, cap is 3 (harmonicfunctionlayer.cpp:521, docstring line 7); NONE rule outside design - report as open-items candidate.
6. #16: git_hash is repo HEAD (run_bach_preset.py:350-356), not build commit (measure_fanout.py:133, 161; joint probe :466); corpus_git_hash identifies none of the scores.
7. F-7.12-10: pct denominator also keeps keyfail (own abstains); M-S16 (d) unmappable = disagreement right, M-S17 declined key excluded; probe doesn't separate - finding and row :275:functions:1 should say.
8. F-7.12-6 maybe ABSENT/MISSING not CODE-WRONG (neither input carries spelling: tonicPc, root pcs; DcmlRegion root_pc). Judgment.
9. F-7.12-4: manifest git_hash = HEAD when manifest written (run_bach_preset.py:643-644); --skip-cpp/--resume not regeneration commit.
10. Absences unraised in mode probe local key: M-S27 (b) tonic alone/mode alone, (d) constant-key reference; M-S13 two segmentation values.
11. Finding columns: joint :345:branches:1 names F-7.12-1 in reason, column only F-7.12-5; in edges only: joint :149 (F-7.12-5), mode :148 (F-7.12-10), :306 (F-7.12-9), :379 (F-7.12-3).
12. measure_joint_probe.py:58:crosslayer:1 "all five modes as M-S7 (c) rules" - M-S7 (c) rules Phrygian dominant only, four open (OQ-M3), as F-7.12-7 says.
13. measure_fanout.py:161:branches:1: cites run_bach_preset.py:617 (per-run report) as manifest stamp, only 644 feeds manifest; edges wrong (stamp read from <corpus-dir>/baroque, follows --corpus-dir, None if missing).
14. measure_fanout.py:44:io:2 "exactly these four fields" - seven per region (batch_analyze.cpp:1417-1424).
15. mode_grading_adjudication_probe.py:141:functions:1 edges "(tonic None)" -> "(tonic, None)".
16. mode_grading_adjudication_probe.py:69:crosslayer:1: validate_corpus_dir without expect_arm (211; characterise_bir_false.py:96-110), either arm passes; payload records neither arm nor manifest.
17. NO ROW (DT-26, literal filter): measure_joint_probe.py:69 KEY_UNCERTAIN_BAR = 1.0 (ESTABLISHED by keymodesequence.h:147, DT-3 copy); mode_grading_adjudication_probe.py:97 altered-scale offset +1 (93-96 have rows) - ESTABLISHED by definition, M-S7 (c) open under F-7.12-7.
18. Shared loader (dcml_parser's batch) reaches both probes: _NUMERAL_TOKEN (466-469) reads It6 as I, root tonic (133); Ger65, Fr43, NC, Cad64 skipped, previous span runs on - grades aug sixth root (vs M-S25 (c)), NC/cadential 6-4 as preceding chord (vs M-S16 (a), M-S3 (b)); find_wir_file pairs by catalog filename (618-628) not content (M-S9 (c)). Rows :59, :68:crosslayer:1, :211:functions:1 compared M-S9 (b) only, M-S25 spelling only.
Items 3, 5, 6, 16, 18 = report instead of open-items.

#### Batch 7.13 (Agent tool: 384023 ms)
Read installed music21 9.9.1 package, .gitignore, git ls-files, dcml_parser.py, compare_rn.py, compare_analyses.py, run_validation.py, gen_term_inventory.py. Confirmed: 21 enumerators analysistypes.h:567-591; keymodeformatting.cpp:112-134; keymodeanalyzer.h:62-71; DIVISION 480 constants.h:105; 78 manifest rows; 12 offsets; three_way_classify no_dcml when our root absent.
1. BIGGEST: "committed" music21 ground truth not in repo - tools/corpus/ ignored (.gitignore:26); only tracked .music21.json is test fixture tools/tests/fixtures/bir_corpus. Row music21_batch.py:308:branches:1 (and :323) "committed corpus (bwv66.6.music21.json exists)" - on disk, not committed; FACT stands on stem lookup, drop "committed"; #16 concern. F-7.13-1, rows :530:functions:1, :551:branches:1: "committed" GT claims have no object; premise at 551 (committed files produced by 9.9.1) has no object.
2. music21_batch.py: F-7.13-1 places omit help strings 541-542, 546-547. Row :530 misses docstring line 33 (default output tools/corpus) vs 540 (C:/tmp/music21_batch_out) - CODE-WRONG. Row :551: comment 82-85 "GT-producing run checks version and REFUSES" - run_validation.py calls process_chorale, run_batch directly (374, 418), default --output tools writes tools/corpus with no version check; 537-539 protection false - finding. Rows :394:functions:1, :453:branches:1: comment 452 "consumers skip the stem loudly" vs oracle_root_metric.load_dir skips silently (170); on chordify failure stale .music21.json not deleted. Row :167:functions:1 _normalize_quality: Chord.quality returns only major/minor/diminished/augmented/other (chord/__init__.py:5789) - 7 of 11 _QUALITY_MAP entries unreachable (DT-7); half-dim seventh written Diminished; other -> Unknown; assumption unestablished. Row :79:literals:1 third copy of 480 tools/joint_estimator/gen_note_events.py:58 (DT-3), unguarded. Rows :131:functions:1, :301/:318:branches:1 #6 edge only: _chorale_reject_reason re-runs _is_bach_chorale's four tests; extension tuple twice + partial third at 347. Line 58 points to nonexistent tools/corpus_m21_xml/ (DT-12), no row.
3. producer_key_modes.py:42:functions:1 edge wrong: `Foo = 3,` regex (\w+)\s*, captures 3; block comments not stripped.
4. param_manifest.json:1:file:1: gen_term_inventory reads also consuming_path, counts.total_rows (706-720) and publishes "OI-23 measured" figures - hand field becomes "measured" (DT-11/DT-2 shape).
5. oracle_root_metric.py: rows :198:functions:1, :204, :205 docstring "end-exclusive edge" fallback - second loop catches only zero/negative length regions; ASSUMPTION no finding, inconsistent with F-7.13-7. F-7.13-7, rows :113, :124, :237: mode abstain = unmappable output, M-S16 (d) disagreement, M-S27 falsifier - cite those; docstring discloses mode_match True so "contradiction" weak; row :124 RULED cites M-S17 (declines), governing is M-S16 (d); line 234 re-decides abstain instead of compare_rn._our_key_ident - row :87:crosslayer:1 "not re-derived" half true (DT-6). F-7.13-8 (row :226) lumps: no covering region (row :221, key '') is decline (M-S17), unparseable key is M-S16 (d). Rows :214:functions:1, :226-:245: five-tier split - local-key share (M-S27/M-S16) or diagnostic outside design undecided; classes of F-7.13-4 (key part), -7, -8 depend. F-7.13-5, -6, -8 also DT-15 (CHARGED falls on no root, empty analysis, unparseable key). Missed M-S25 (c) (rows :88:crosslayer:1, :293): It6 root tonic via dcml_parser._compute_root_pc (133) graded; Ger65/Fr43 dropped uncounted - DT-30 founding site reached. Row :88 edge: _load_transposition_offsets falls back to {} silently (679-680) - 12 transposed editions graded uncorrected (DT-23). Rows :369:functions:1, :386:literals:1: ZeroDivisionError at 386 outside main's try when charged_records 0; --emit-json never written - worth fixing. Row :412:branches:1: two corpus folders same preset name overwrite in JSON (DT-4/DT-23 candidate). Row :159:functions:1 docstring "27 chorales" hand count (DT-11). Lines 63-64 "L3-wiring" DT-32 candidate. Row :285:branches:1 edge "zip stops at shorter" cannot happen.
6. open_items_split_check.py: rows :310:io:1, :249:functions:1: --split-baseline writes committed open_items/split_reconciliation.json; by design now fails, run replaces committed PASS with FAIL - destructive write to committed reference (DT-24 shape), finding. Row :147:branches:1 comment 148 "item's own verbatim row" vs code skips any row line - CODE-WRONG. Rows :156:functions:1, :279:io:1 detail_file_ids copied inline 278-281 (#6/DT-6).
7. Minor: row :355:functions:1 Grep finds only the definition of get_bach_chorale_paths, not "a docstring mention".

#### Batch 7.14 (Agent tool: 558168 ms)
Read self_check.md, DEFECT_TYPES.md, four tools whole, cited code, M-S1-21; also docs/rules/gate_and_preset_policy.md (cites OI-33 from it), roadmap 175-178. Rows match row list; consumer lines resolve (adoption_measure_b, stage5_fit_driver, stage5_2_2c_byteproof, classify_key_disagreement, measure_fanout, measure_joint_probe, test_metric_scripts, characterise_bir_false, test_snapshot_sources, build_score_census_registry); F-7.14-1, -2, -3, -6..-10, -12 code lines as stated (a8 159-164, 435-453; dcml_parser 561-563, 609-620, 715-732; music21_batch 208-242; compare_analyses 440-470; registry 1168, 1861, 1864).
1. F-7.14-1, -2 confirmed; ruled convention in force (gate_and_preset_policy.md 208-212, OI-33) also excludes key abstentions - code contradicts that ruling, not only M-S17; restamp docstring 7-9 calls opposite "OI-33 convention" - add robust_stop_restamp.py:7; live effect smaller (policy 217: production decoder never abstains on key); real wrong today is unreadable-annotation-key duration (M-S16 (d)); worth fixing #10 (b); key share computed twice (diff inline, restamp pct) DT-6.
2. F-7.14-4, -5, rows diff :246, :247: gate policy 145-147 ratifies raw non-increase hard stop, 156-158 records 9600 tripwire - premises RULED not ASSUMPTION; gap between gate in force and M-S18 (c)/M-S21 (b) - BOTH-WRONG; change is gate change under #22; literal :47 stays UNFIT (no derivation).
3. F-7.14-3 confirmed + global_key='C' start (dcml_parser.py:512); home column required by gate convention 3 (203); same class note.
4. F-7.14-11 (run_validation :241, :243) overstated: of 19 non-maj/min suffixes (keymodeformatting.cpp:108-135), 14 melodic/harmonic minor families truly non-diatonic; wrong only for Dor, Phryg, Lyd, Mixolyd, Loc; ground is diatonic collection definition (FACT) not M-S7 (b); borderline #10.
5. F-7.14-12 confirmed + roadmap 175-178 names split field as E2 dev/held-out (intended reader); second instance openscore_lieder held-out (1771) but note 1774 says score half of WiR OpenScore-Lieder subset (dev); per-source split is M-S19 (d) form, defect is overlap under (c).
6. F-7.14-6: run_validation never calls music21 GT; fault is headline not saying agreement is with music21 - wording.
7. ADD: robust_stop_diff docstring 27 exit code depends on (a) alone, 16-25 list (a)-(c); line 291 also fails on coverage shrink/inconsistent reference, 294 label omits consistency - row diff :295 reason wrong; CODE-WRONG.
8. ADD: robust_stop_restamp.py:140 writes "corpus_complete": True unconditionally - contradicts row restamp :83 ("none by hand"), docstring 4-6; DT-11 shape, #17 (f), #15.
9. ADD: restamp 107-111 O-12 rule "enforced mechanically" - checks only folder with manifest.json exists; stale snapshot passes (row :114 edge) - DT-31, #16.
10. ADD DT-24 (run_validation :534, :405, :416, :412): default --output tools -> tools/corpus, folder run_bach_preset copies from (411, 510-514); without --skip-music21 music21_batch rewrites every tools/corpus/*.music21.json (music21_batch.py:461); run_full writes legacy .ours.json there (436, 447); gitignored (.gitignore:26), git can't restore.
11. M-S12: run_validation HTML headline pooled only (286, 288), console 526 mean only; restamp preset block and diff key lines pooled only; row restamp :41 overstates; M-S10, M-S13 bear, no row compared.
12. F-7.14-13 omits restamp's stored values (F-7.14-4 covers only diff); uneven: run_bach_preset :603 carries, :606, :623, :624 not.
13. Rows diff :116, :226 claim parse failures published "with cause" (M-S16 (d)); a8 keeps stems only (506), reasons to stderr (546-547), no duration - partial absence.
14. DT-12 no finding: run_bach_preset.py:56-57 cite batch_analyze.cpp 4917, 5590 (now 4934, 5607); 69 cites 4695 (now 4707); 670 cites line 30 (now 31); diff 25, 43, restamp 13, run_bach_preset 55 cite "CLAUDE.md gate block (A)"/"guardrail (3)" - CLAUDE.md holds neither, both in gate policy; row run_bach_preset :641 FACT grounded on that comment - cite batch_analyze.cpp:4934, 5607.
15. #6 named in reasons, no finding: run_validation five launch helpers (rows :60, :83, :91, :96, :107) copies of run_bach_preset's, drifted (search paths, no offscreen Qt, no extra flags); 120 s timeout and 200-char truncation literals copied (DT-3); _build_html_report (row :274) recomputes agreement_rate, chord_identity_agreement inline (DT-6); agree today.
16. run_bach_preset :496: --diag-out help "Append" (468) but opens 'w' - like F-7.14-10, no finding. 17. run_validation :213 edge is F-7.14-10 consequence, finding column empty. 18. run_bach_preset :131 except Exception: continue no counter (DT-23), only music21_version field. 19. restamp :119 ESTABLISHED exit 2 - definition fixes non-zero not 2; UNFIT or other ground. 20. restamp :49 literal 2 "cited, not opened" - acceptable. 21. Form: run_bach_preset :606, :624 cite F-7.14-7 (M-S11) without M-S11 in compared; :603 F-7.14-13 without M-S18. 22. run_bach_preset :289, :264 docstrings "byte-identical ... (verified)" provenance claims (DT-2 widened, DT-31) dismissed as plumbing. 23. run_bach_preset :107: writer 1448 stamps parameter ("batch"/"notation"/"notation-premerge"; batch_analyze.cpp:541-549); FACT holds, wording.

#### Batch 7.15 (Agent tool: 455236 ms)
Read also dispatch lines 772-823, M-S1, 11-14, 18-20, 24, retirement map, a8_rebaseline_measure.py, robust_stop_restamp.py, stage5_2_2 tools, STATUS.md. Confirmed: 59 registry baseline values equal cited sources (chordanalyzer.cpp, harmonicfunctionlayer.h, postscoringgates.cpp, sectionanalyzer.h, analysistypes.h, batch_analyze.cpp:5296-5353); paramoverride.cpp:73-76, :332; dcml_parser.py:635-651; registry counts 1308-1319; CMakeLists.txt:52-58; constants.h:105; batch_analyze.cpp:1474-1476, 1484-1485; jazz fixture four measures; bwv227.7.xml 66, 83-84, 2370-2399. Five findings sound vs M-S12, 18, 19, 20.
1. F-7.15-3, row stage5_fit_driver.py:329:branches:1: duration comparison at 335 not 336 (DT-12).
2. F-7.15-2, row :552:branches:1: audit mode defaults to fitting pieces, rule-dissolution choice by grading - same gap; row 552 FACT/NONE vs siblings 451, 469, 654 CODE-WRONG F-7.15-2 - give 552 CODE-WRONG F-7.15-2;F-7.15-3, add audit.
3. Row :654 also F-7.15-3 (screen raw deltas no interval); main row :380:functions:1 also F-7.15-4.
4. F-7.15-4 CODE-WRONG rests on M-S20 binding chord-scoring constants (own text: unsettled) - provisional; fit mode lacks M-S20 (b) (every axis on test pieces, STOP when another falls) and M-S19 (e) capacity budget (#20) - ABSENT candidates.
5. F-7.15-1, rows 184, 188: pairing by music21 filename in WiR remote.json (dcml_parser.py:602-628), not catalog number; stands.
6. Rows :278:functions:1, :290:literals:1 "M-S11 kept" not borne out: a8_rebaseline_measure.py:251-255 grades only where both have span; 366-368 drop pieces with no regions; M-S11 graded duration = annotation's whole coverage; objective rises with unanalyzed music (DT-15); registry lets fit move four abstention-type unfrozen settings (117, 145, 147, 148). DISAGREEMENT with M-S11, withdraw "kept".
7. Rows :293:branches:1, :293:literals:1: key share excludes our key abstains (a8:440-443) - rises with abstention (DT-15); different denominator from manifest key_agree_pct (all graded time, robust_stop_restamp.py:46-56; DT-6). Finding owed.
8. DT-24, rows 557, 568, 576, 475, 499, 500: plain audit run (no --resume) deletes/rewrites committed tools/fit_ledgers/stage5_rule_dissolution_audit.jsonl (568-569; git ls-files confirms committed); fit appends to committed stage5_fit_<param>.jsonl with no run id/stamp.
9. Registry rows 69-148 value copies (DT-3), ESTABLISHED at this commit; row 69 "fixture re-checks identity" - fixture compares only full-corpus root share within 0.005; drifted copy not moving root share passes (e.g. kAnnotateKeyConfidenceThreshold) (DT-10).
10. ROW LIST GAP (DT-26, not batch's): registry lines 72, 138, 140 no rows - kOtherToneFactor 1.0, inversionBonusReduction 0.0, preferMinorOverMajorAdd6 1/0/0 per preset; generator seems to skip 0 and 1; checked: equal sources.
11. Rows :620:literals:1-3: fixture reference 66.04, 64.98, 65.93 hand-typed (DT-11); comment 614-619 records it went stale once.
12. Row :196:branches:1: broad except -> "unknown" mode, no counter/print; read_text() Windows code page; missing WiR folder empty split silently (dcml_parser.py:613-616) (DT-23); no effect today.
13. Driver comments contradicted: docstring "NO FIT is performed ... Nothing is adopted" (7-9) vs fit mode; line 60 "38 registered globals", registry 37; 12-15 batch cases "for context", "NOT the live gate" vs fit feasibility (488) requires no new class-(b) case from a8's mapping of legacy batch-gate cases (a8:351-352, 536); R10 says case identity carries over - adjudicate (rows 481, 329, 380).
14. Row :541:branches:1: all feasible worse than baseline -> negative delta, prints "ALREADY-OPTIMAL ... (best feasible = baseline)" - false.
15. Row 412 edges miss kExtraNoteWeightCap 2.0; row 74 inconsistent with 70, 73. Row 216 "fixed by definition" overstated (lower bound only; floor never binds at caller's setting). Rows 238, 231: screen without --resume duplicates baseline/step records. Rows 178, 342: ledger stamp no corpus hash, timestamp constant "unstamped" (#16).
16. Reader lists (DT-26): row 165 omits stage5_2_2b_surface.py:67; row 234 omits 2_2b_surface.py:96-97; row 253 omits 2_2b_evidence.py:260, 2_2b_surface.py:101, 128; row 69 says 2_2c/2_2d import PARAMS - only 2_2b_jointfit.py:45, 2_2b_surface.py:66.
17. status_archive_sweep_check.py:51:branches:1: STATUS.md lines 10-22 begin `*2026-`; check blind to 7 of 8 current entries, would PASS if dropped (DT-26, DT-23) - finding.
18. Rows 94, 95: check 4 never fires (DT-7); row 86 check 2 fires exactly when check 1 does (DT-6); findings missing.
19. Row :56:functions:1: line 107 prints "delta == moved" without checking (DT-31).
20. test_batch_analyze_regressions.py:99:branches:1: E in tenor beat 2 (row right); comments line 70 "alto" (no E in alto m9, xml:1377-1444), lines 6, 139 "beat 1" contradicted; no finding.
21. Rows :91:branches:1, :69:functions:1: accepts E from any part of region overlapping m9 - checks less than name claims (DT-31).
22. Rows :40, :48:branches:1 cite batch_analyze.cpp:855 (key-candidate dump); output written at 1446, source name at 5670.
23. Row :20:functions:1: test runs without --joint-inference, legacy pipeline only (5670 in 5620-5759), arm R1 retires; note for adjudication.

#### Batch 7.16 (Agent tool: 455038 ms)
Read self_check.md, DEFECT_TYPES.md, tables, three test files whole, cited code (compare_rn, compare_analyses, dcml_parser, producer_key_modes, keymodeanalyzer.h, keymodeformatting.cpp, batch_analyze.cpp, analysistypes.h, constants.h), M-S1-9, 11-17, 24, 29, 46, row list lines 6475-6701, dispatch instruction. Literal-to-row mapping correct; anchors resolve; American English.
1. F-7.16-5 (rows 450, 470, 483) overstated: graded path reads mode only after regex ^([A-G])([#b]?)([A-Za-z]+)$ (compare_rn.py:232, 374-376); six of seven rotations (Dorb2 Loc#2 Loc#6 Ion+ Dor#4 Lyd#2) fail, return (None, None) before _mode_class (only caller line 379); only Loc, altDom graded by major-third split; six abstain (F-7.16-2's matter); _KB_MAJOR/MINOR_MODES entries unreachable.
2. MISSED (rows 470, 483): docstring test_metric_primitives_l0l1.py:471 and comment 423-425 "no emittable mode falls through to abstain" contradicted by compare_rn.py:232/374-376 and lines 393-397 pinning two emitted suffixes abstaining; tests check _mode_class not _our_key_tonic (DT-31) - DISAGREEMENT CODE-WRONG.
3. Rows 338, 342: F-7.16-2 wrong - score_regions counts keyfail in kd_ne_global (compare_rn.py:602-604, disagreement as M-S16 (d)); keyparse_fail (591-592) count only; exclusion is a8_rebaseline_measure.py:181-184, 440, not exercised; carry F-7.16-3; F-7.16-2 stands on 375, 389.
4. F-7.16-8 (rows 40, 91) copies incomplete (DT-26): tools/inject_m21_rn.py:34 (batch 7.11), compare_analyses.py:555 (480.0 fallback in _infer_ticks_per_beat, run by these tests); outside admitted tools: check_corelli_tick.py:10, inject_dcml_rn.py:30, inject_dcml_rn_qa.py:30, argparse defaults compare_bach_wir.py:112, compare_when_in_rome.py:237, joint_estimator/probe_run.py:97; gen_note_events.py, probe_decoder.py no rows in row list. Search whole tree.
5. F-7.16-6 (rows 474, 486, 491): MISSING not CODE-WRONG (M-S7 (c) four "cannot yet be stated", OQ-M3); RULED at 474, 486 should say identity of four cited not stated; comment compare_rn.py:296-297 "all five major tonic triad" contradicted (line 272 alt in minor-third group; Lydian augmented tonic triad augmented).
6. F-7.16-3 (row 331): M-S5 (conv 3) gives DCML global key GT, comparing against it not contrary; contradiction is per-pair count (M-S11); local vs global unspecified. Docstring test 10-11 and PieceStats comment compare_rn.py:531 "S1 (=global !=local)" - "!=local" never computed (key_disagree_subtag 410-416), DT-31 finding.
7. F-7.16-7 (rows 86, 89): test pins only skip of `.` row; M-S3 (b) names @none, no test exercises; disagreement rests on parser calling `.` a rest (dcml_parser.py:227) + M-S16 (a); @none part belongs to dcml_parser.py:238 row.
8. F-7.16-9 (row 107): test line 111 asserts "Unknown" among strings qualityToString can return, not emitted over corpus; contradiction with comment "the 8 strings ... none Unknown" (nine); corpus claim unchecked.
9. F-7.16-1 stands; DT-15 instance (no region over annotated time shrinks denominator; gap test pins it).
10. Row 173: comment 174-175 "sum dur fixed by the piece" contradicted by compare_analyses.py:636, compare_rn.py:758-760; test 201-211 gets 480; only split-invariance holds; add F-7.16-1.
11. Row 74 (_fractions) divides by scored_dur - name F-7.16-1.
12. Row 201: comment 202-204 "spans clamped to ours tick extent" false - only last span closed at piece_end; vi [480,960) past 480 (compare_analyses.py:652-657) - CODE-WRONG at test:202; values correct.
13. Row 183 (+ literal rows 186): test cannot detect what name claims (extra edge changes no bucket; _active_index_at skips empty spans compare_rn.py:720; region on existing edge 480); removing e > s filter (739) leaves assertions passing - pins "no crash, no change" (DT-31).
14. Row 193: scored_dur, bucket_dur incremented together (compare_rn.py:765-766), equality by construction; duplicated edge zero-width cell skipped (754); can't fail on double count; reason doesn't follow.
15. Docstring test_metric_primitives_l0l1.py:14 "70 tests in test_metric_scripts.py" stale - 67 def test_ (DT-11/12); no row covers docstrings; finding due.
16. Literal rows 283, 284, 327, 333, 345: values exist only under disputed rules (F-7.16-3, F-7.16-4) - attach finding (as 89, 210, 211 do).
17. Rows at 511: fields row says TPB not producer copy; literal row grounds 480.0 on DIVISION - ground on fixture anchors, else unguarded DT-3 contradicting fields row.
18. Row 455 (count 9): "by definition" holds for third scale degree; under "interval 4 from tonic" (keymodeanalyzer.h:55) Altered, AlteredDomBB7 count too -> 11; name definition.
19. Row 549: docstring "162 firings" hand-copied measurement (low).
Open-items candidates: 2, 12, 13, 14, 15, extra copies in 4, compare_rn.py:296 comment in 5.

#### Batch 7.17 (Agent tool: 397049 ms)
Declares: ran read-only git commands in tools/dcml/when_in_rome (outside brief's reads) to try to settle F-7.17-9; opened tools/tests/fixtures/README.md, dcml_parser.py, run_bach_preset.py (code reads). 266 rows match row list.
1. F-7.17-8 holds only when our root arrives None: load_analysis writes absent root -1 (compare_analyses.py:99), passed on by all callers but oracle_root_metric; characterise_bir_false.py:274 puts decline in music21_dcml_agree (charged) or all_differ, line 283 delta from -1; only oracle_root_metric.py:293-294 maps to None - two tools two treatments (DT-6, DT-15); test feeds None which loader never produces; roots_agree docstring (312-333) contradicted by guard 499-500. Keep CODE-WRONG, widen.
2. F-7.17-7 misreads design on Neapolitan (M-S24 (a): major triad on lowered II; M-S25 (c) excludes aug sixths only); real data: _compute_root_pc (dcml_parser.py:133) gives Ger, Fr, N no root, classify_pair None (compare_rn.py:445), drop silently, no class; It root tonic (DT-30 founding); test D(7,"Ger65") (test_metric_scripts.py:370) not producible by parser. Ger/Fr excluded as M-S25 (c) asks but unpublished and ungraded under M-S24; It on invented tonic; N dropped from root share, never read bII6 (M-S23/M-S24, F-7.17-4).
3. F-7.17-9 BOTH-RIGHT-DIFFERENTLY claims more than its text: clone is depth-1 shallow at aa7539f (2025-05-15), 1c61fe4 absent; manifest records no differences from design's commit; M-S9 (b) met only if aa7539f is latest correction; leave class to adjudication, CODE-WRONG likelier.
4. F-7.17-5 where omits root share compare_rn.py:459, 477, 583; pc comparison allowed, spelled share missing, no surface carries spelling (Region.root_pc, DcmlRegion.root_pc) - ABSENT (MISSING) better.
5. F-7.17-6 where should name compare_rn._dcml_key_tonic, _our_key_tonic (337, 350) (oracle_root_metric.py:101-106 says so).
6. F-7.17-3 more support: oracle_root_metric.py:8 calls music21 "oracle" (M-S1); scoreable count requires music21 root (298).
7. F-7.17-10 weak (tiers sort already-charged root disagreements; AMBIGUOUS takes nothing out); missed sibling: our mode None -> mode_match true (oracle_root_metric.py:234), tonic match moves event out of KEY band; docstring 116-120 "never fabricates mode agreement" contradicted; DT-15.
8. F-7.17-1, F-7.17-4 on music21 rows (TestAlignRegions 93, 98, 103, 109, 114, 123, 128, 132; classify 142, 146) apply GT statements M-S11, M-S23 to music21 comparisons; align_regions feeds characterise_bir_false chord_disagree filter (261, 266); adjudicate.
9. test_oracle_root_metric.py:217:literals:1 ESTABLISHED with "no assertion reads the root" = DEAD (as 59, 66).
10. test_oracle_root_metric.py:123:literals:1: code returns before reading count - DEAD, or ESTABLISHED as order-of-checks guard.
11. test_metric_scripts.py 416:1, 416:2, 428:1, 434:1, 434:2, 435:1 "cited, not opened" README - opened: lines 33-43 matched 9, exact 5, partial 1, key_disagree 1, quality_disagree 1, root_err 1, sum 2, root_aligned 9, root_agree 8, rn_agree 6; ESTABLISHED stands; cite README 33-43 (396-398 are test lines).
12. test_metric_scripts.py:430 (test_root_agree_parity, NONE) pins pair counts (F-7.17-1), pc root (F-7.17-5), rn_agree = exact + partial (inversion-differing as RN agreement, M-S24 (b), F-7.17-4) - CODE-WRONG; row 348 carry F-7.17-5, row 418 F-7.17-1.
13. Rows 389, 183 (NONE): M-S16 (d) excluded duration published with cause - score_regions skips uncounted (compare_rn.py:586-587); no_dcml lumps uncovered (M-S16 (c)) and unreadable (d) - ABSENT owed.
14. classify_pair docstring (compare_rn.py:440-442) None when unparseable; code root-only pair (457-475); our unparseable numeral + matching root = "partial" counted as RN agreement (M-S16 (d)). compare_rn's batch.
15. Row 4 (dcml_parser import, PUBLISHED): _compute_root_pc reads lowercase vi/vii in minor a semitone higher (music21 rule) for DCML (dcml_parser.py:141-159); M-S23 (b): vi in C minor = Ab, code A; #vii gives C; M-S23 (c) names it "Owed item 7"; finding for parser batch or 7.S. [corroborates 7.S self-check point 1]
16. characterise_bir_false.py:278, 301, 348: music21 root/symbol stored/printed as dcml_root, dcml_label, "DCML =" - labels music21 as GT (M-S1); its batch.
Sound: tag checks CONFIRMED; anchors compare_analyses.py:497-511, :689, :708; oracle_root_metric.py:230; run_bach_preset.py:50; kCorpus 11 entries; fixture corpus single stem probe01; R-map names none; British only in identifiers. Open-items candidates: 1, 2, 7, 13, 15.

#### Batch 7.18 (Agent tool: 330484 ms)
Read self_check.md, DEFECT_TYPES.md, both tables, all of tools/theta_fit.py, cited code, M-S9, 11, 12, 16, 18, 19, 21, 25, 27, 28 (+(f)). Eleven findings confirmed in substance.
1. Rows :209:functions:1, :213:branches:1, :85:functions:1 / F-7.18-11: overrides tried forward (functionresolver.cpp:529-531); each fire rewrites prog[i].chord (:490), re-resolves abstained slices after (:491-497); later site's prevChord, committedPlaus, bestPlaus, S read from prog (:403-416) - dropping early fire under stricter candidate can change later S; abstained regions changed by a fire carry l5OverrodeCommit false, gains/harms uncounted. Second unlisted false-negative path (DT-10); widen F-7.18-11 (score_fb, dominates_current treat fires as fixed; independence assumed); bears on F-7.18-2 counts. Observed-C fix exact: candidate above current bar at every C iff bb + cs >= 2 given bb >= 1.
2. Rows :218:functions:1 (fit_fb), :231:branches:1: line 231 calls dominates_current(bb, cs, fires) with fires from both splits, not fit - held-out C decides admissible candidates; row 218 reason "keeps held-out pieces out of the choice, as M-S19 (b) requires" false - new DISAGREEMENT CODE-WRONG vs M-S19 (b), #20.
3. Row :312:literals:1 (round(C, 4)): fmtDouble %.*g 4 significant digits (batch_analyze.cpp:171-176); rounding no-op only for C in [0.1,1); UNFIT not ESTABLISHED. Also row :200:branches:1: S, C at 4 sig. digits, tool's strict S > bar can disagree with engine's double test near bar.
4. Row :112:branches:1: no-harmony case cannot occur via parser - NC, Ger65, Fr43, N6 not matched (dcml_parser.py:466-469), fold into previous span (compare_analyses.py:652-657), fire graded vs preceding chord (M-S16 falsifier); dr.root_pc None only from matched numeral without root. Rewrite edge/reason; record M-S16 (a) disagreement reaching this tool.
5. Rows :126:branches:1, :128:branches:1: "Inherit" arm never applies (DT-7) - override fires only on Commit (functionresolver.cpp:389-391), decision unchanged (batch_analyze.cpp:3298).
6. #6 duplications named in reasons, no finding: row :48:literals:1 SQUASH_K_FA copy of c1_reliability.py:65 (DT-3); row :190:functions:1 bar re-implements overrideBar (forwardoverride.cpp:26-38) (DT-6).
7. CUR_BASE = 1.0, CUR_CONF = 1.0 (lines 51-52) value copies of forwardoverride.h:81-82 - NO ROW (row inventory apparently skips literal 1.0; DT-3, DT-26); CUR_BASE two roles (F-B baseBar, F-A reduced tau line 264; DT-29).
8. Module docstring no row: lines 14-15 hand-copied "E0 968-fires/45-corrections" (DT-11); acceptance test stated, never computed.
9. F-7.18-10 text omits row :55:functions:1's point: registry declares no development pieces (M-S19 (b)); stratified by mode only (stage5_split_registry.json:1308-1319).
10. F-7.18-3: sharper ground M-S28 (h) beside (b), M-S27 (a); mode available both sides (minorMode, _dcml_key_tonic is_major), dropped.
11. F-7.18-2 CODE-WRONG may be strong: M-S20 (a) fixes objective only for L2 weights; flag BOTH-RIGHT-DIFFERENTLY or design gap for adjudication.
12. F-7.18-9: no read-time check on dump folder (no manifest/completeness/arm check like validate_corpus_dir) (DT-2, #9); with F-7.18-5 silent drops, partial/wrong-arm folder gives numbers unwarned.
13. Row :288:functions:1 lists M-S12 in compared; edges say pooled, no per-piece mean; no finding - ABSENT owed or drop M-S12.
14. Rows :91:branches:1, :140:branches:1 cite batch_analyze.cpp:5695 as manifest writer - only a comment; written by run_bach_preset.py (MANIFEST_NAME 40, write 146) (DT-12); conclusion holds.
15. Where columns: F-7.18-10 :226 is best = None, grids 227-228, 266; F-7.18-8 add 240-241 (no theta band computed); F-7.18-7 add docstring 248-250, report note 324-326.
16. British "labelled" rows :202:branches:1, :204:branches:1.
17. F-7.18-1 bites: all 12 transposed editions (corpus_transposition_offsets.json) in stage5_split_registry.json: 11 fitting, 1 held out (bwv145.5).
Points 1, 2, 4, 6, 7, 8 = new findings for adjudication/open-items decision.

## 8. How long the waves took

The session took wave times with `date -Iseconds`. Each batch's duration is the figure the Agent tool reported
(`duration_ms`).

**Act 2 (the blind pass)**

| Wave | Batches | Start | All returned |
|---|---|---|---|
| 1 | 4.S, 7.S, 4.1, 4.2, 5.1, 5.2, 5.3, 6.1, 6.2, 6.3 | 03:13:47 | 03:38:55 |
| 2 | 6.4, 6.5, 7.1 to 7.8 | 03:38:55 | 03:56:21 |
| 3 | 7.9 to 7.18 | 03:56:21 | 04:14:11 |

Batch durations in ms (Agent tool), in the order the batches returned:

- Wave 1: 5.3 529442; 4.S 683729; 6.2 693409; 6.3 739764; 6.1 813590; 4.1 960375; 4.2 1036005; 5.2 1207429;
  5.1 1326032; 7.S 1496926.
- Wave 2: 7.8 770546; 7.4 796138; 7.3 814728; 7.7 811571; 7.5 851750; 6.5 881995; 7.6 907543; 7.1 937421;
  7.2 1026906; 6.4 1036269.
- Wave 3: 7.18 552863; 7.9 645068; 7.17 741896; 7.13 806078; 7.12 836681; 7.15 851950; 7.16 855466; 7.14 884357;
  7.11 956518; 7.10 1058089.

**Act 5 (the self-checks)**

| Wave | Batches | Start | All returned |
|---|---|---|---|
| 1 | 4.S, 7.S, 4.1, 4.2, 5.1, 5.2, 5.3, 6.1, 6.2, 6.3 | 04:16:07 | 04:25:30 |
| 2 | 6.4, 6.5, 7.1 to 7.8 | 04:25:30 | 09:32:20 (see below) |
| 3 | 7.9 to 7.18 | 09:32:20 | 09:42:44 |

Nine of wave 2's ten self-checks returned soon after the wave started. No `date` was taken at their return, and the
longest of the nine took 493597 ms. The first 6.4 self-check ended on the authentication error described in §7.2, and
the session stopped until the user resumed it. The 6.4 self-check was started again alone at 09:22:33, returned
(583186 ms), and wave 2 closed at 09:32:20.

Self-check durations in ms (Agent tool):

- Wave 1: 4.S 389303; 6.1 383978; 6.2 391786; 5.3 424558; 5.2 442007; 5.1 465602; 4.2 469318; 4.1 506870;
  7.S 511775; 6.3 521989.
- Wave 2: 7.4 359864; 7.8 394591; 7.2 405654; 6.5 420448; 7.7 409824; 7.6 416072; 7.5 420520; 7.1 473161;
  7.3 493597; 6.4 (retry) 583186.
- Wave 3: 7.18 330484; 7.12 366103; 7.9 381619; 7.13 384023; 7.17 397049; 7.16 455038; 7.15 455236; 7.10 535290;
  7.14 558168; 7.11 613750.

## 9. The session's own deviations

1. **The instruction was read whole at the start.** At about 03:13 the session read lines 1 to 823 in one Read, so it
   saw the part after "After the freeze commit" (lines 772 to 823) before the freeze. §3 says to read lines 1 to 771
   first and the rest only after act 4's commit. The part read early holds the act 5 to 7 directions and act 7's blob
   table. The session read no file named there before the freeze, and no subagent was given that part.
2. **Text loaded unasked: the user's auto-memory index.** It was loaded into the session at its start, and again when
   the session resumed. The session did not act on it, followed no pointer in it, and gave it to no subagent. It named
   these 46 memory files:
   - `feedback_carry_contract_surprise_stop.md`, `feedback_parallelize_work.md`, `feedback_held_for_cowork.md`,
     `feedback_build_cmd.md`, `feedback_build_dir.md`, `feedback_batch_analyze_windows.md`,
     `feedback_never_stop_long_running.md`, `project_chord_analyzer.md`, `project_hlsd_full_pending_hf.md`,
     `project_layer3_tpc_keymeasure.md`
   - `project_k279_key_regression_diagnosis.md`, `feedback_housekeeping.md`, `backlog_tone_weight.md`,
     `backlog_chord_panel.md`, `feedback_architecture.md`, `feedback_architecture_review.md`,
     `feedback_test_coverage_contextmenu.md`, `backlog_invisible_split.md`, `backlog_chord_track_flag.md`,
     `backlog_tuning_preference.md`
   - `backlog_chord_staff_rename.md`, `backlog_mode_restriction.md`, `backlog_cadence_i18n.md`,
     `backlog_extended_harmonic_functions.md`, `backlog_musicxml_sus_export_bug.md`, `feedback_musescore_sus_naming.md`,
     `backlog_key_mode_inference_improvements.md`, `backlog_drift_reset.md`, `feedback_cc_usage_limit_corruption.md`,
     `project_format_symbol_per_quality_bugs.md`
   - `feedback_ground_truth.md`, `project_ai_assistant_deploy.md`, `project_dcml_baseline_head.md`,
     `project_zero_region_regression.md`, `backlog_iter98_rootcontinuity_sparse.md`,
     `project_iter98_wdim_alpha_rejected.md`, `project_key_detection_baroque_partial_signature.md`,
     `backlog_b1_mmaj7_template.md`, `project_absent_root_guard_rejected.md`, `project_deltaseven_b_mechanism.md`
   - `project_deltaseven_a_mechanism.md`, `reference_bir_metric_scripts.md`, `project_precision_headroom_regrounding.md`,
     `project_functional_residual_oq1.md`, `project_j_key_iii_wiring.md`, `feedback_composing_tests_mscx_fixtures.md`

   The Agent tool loaded the same index into every subagent. The project's `CLAUDE.md` was loaded as usual.
3. **The run was interrupted by the API login error during self-check wave 2.** The session lost its context and was
   continued from a summary. Its notes of every act were kept in files outside the repository, and this report is
   written from those notes and the tools' outputs. The act 6 blob checks were run once before the interruption and
   again before writing; both runs are in §11.
4. **One session-side check was blocked.** A parallel act 3 loop that used `tail` was refused by the hook (D-253), so
   act 3 was re-run as ten separate shell calls per group, as the instruction prescribes.
5. The session did not read `STATUS.md`.

## 10. What did not happen

- No STOP ended the run. No first check failed, the act 1 output and row list matched, and no subagent reported a STOP.
- No act 3 subagent was needed: every check exited 0 with `problems 0` at its first run, so no batch had a second
  writer.
- No verdict was changed after the freeze commit.
- No build, test or measurement ran, and no branch's fires were counted.
- No source file, test, golden, tool, specification or record was edited. The repository changes are act 1's four
  files, the 64 tables, this report, and act 7's landing.
- No open-items row and no decisions-register entry was written. `STATUS.md` was not updated.
- Nothing was ratified.
- `tools/audit/claude_md_finer_archive.json` was not opened or staged. No path that was modified or untracked at the
  start and is not this run's was opened, apart from the reads by self-checks recorded in §7.2.

## 11. Act 7's blobs, checked before this report

Each `git hash-object <path>` ran in its own call, once after 04:25:30 (the exact time was not recorded) and again
after 09:42:44. Both runs gave the same results.

| Path | `git hash-object` | Table | Result |
|---|---|---|---|
| `records/cowork/progress.md` | `f2c240ea862d09a59da1e302f2d4f5d18d63075e` | `f2c240ea862d09a59da1e302f2d4f5d18d63075e` | match |
| `records/cowork/rulings/cowork_rulings_log.md` | `4a3f16917b16da798cc600a3777421e04eaaa2b2` | `4a3f16917b16da798cc600a3777421e04eaaa2b2` | match |
| `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `963da8c9d0178dc36f275779c5f9be3853f39653` | `963da8c9d0178dc36f275779c5f9be3853f39653` | match |
| `records/cowork/audit_withholding/withholding_requirements.tsv` | `7b619bfaad57064e1a2a43b90a5eaa3d1c8b113b` | `7b619bfaad57064e1a2a43b90a5eaa3d1c8b113b` | match |
| `records/cowork/audit_p4/p4_judgment_portion3_2026_12_20.md` | `42f2d640ab6977b99cedfb82a785cfdeab4e17b9` | `42f2d640ab6977b99cedfb82a785cfdeab4e17b9` | match |
| `records/cowork/audit_plan_portions4to7_2026_12_19.md` | `294311d0b8a4a820aa28c5d3c20619d7d6c9be7d` | `294311d0b8a4a820aa28c5d3c20619d7d6c9be7d` | match |
| `records/cowork/audit_bundle47/withholding_settlement_bundle47_blind_2026_12_20.md` | `d957402d6d8a33360363ba1290967407bea1b18c` | `d957402d6d8a33360363ba1290967407bea1b18c` | match |
| `records/cc/instructions/cc_instruction_audit_bundle47_blind_2026_12_20.md` | `9b66b22d721b248182592fc20b1dd312af6a6d8b` | first check 3's blob, `9b66b22d721b248182592fc20b1dd312af6a6d8b` | match |

All eight match. Act 7 stages these eight paths, each by its own path, and nothing else; none of them is opened.
