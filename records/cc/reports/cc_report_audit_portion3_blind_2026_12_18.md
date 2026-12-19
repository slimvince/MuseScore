# CC report — the audit's blind pass over its third portion (L3), 2026-12-18

Instruction: `records/cc/instructions/cc_instruction_audit_portion3_blind_2026_12_18.md`. The run ended without a STOP;
acts 1 to 6 are done and act 7 follows this report's commit.

The session itself ran on Claude Sonnet 5.5 (`claude-sonnet-5-5`); the instruction's banner asks for Opus for the
session, though the session wrote no verdict. All fourteen subagents (seven writers, seven self-checkers) were started
with `model: opus`, agent type general-purpose.

## 1. Start, first checks

| Check | Result |
|---|---|
| 0. start time | `2026-12-19T04:19:47+01:00` |
| 0. Python | `Python 3.14.3` |
| 1. banner records a fresh reader's check | yes (RECORDED, 2026-12-18) |
| 2. HEAD, origin/master, subject | both `541120a17dd33e997245d8fbfde467c1026f38a2`; subject `report: P4 fire counts over the audit's second portion, 2026-12-18`. **Start commit: `541120a17dd33e997245d8fbfde467c1026f38a2`** |
| 3. `git hash-object -w` on this instruction | `4721e6fddc681a6d31c2ed3f691f0aadd9dc9544` (re-hashed in act 6: the same) |
| 4. `portion3_rows.py` | `773a181baefef2a190040deb0e5d7172710118fd` (matches) |
| 4. `p3_batch_check.py` | `fef67282841f64623e1f57e7a0d741a28031f963` (matches) |
| 4. expected stdout file | `795a89fd0bc0db0979540b29503ca78de58ac7bc` (matches) |
| 5. `src/` modified / untracked | both lists empty |
| 6. `portion3/` tracked / untracked, `portion3_rows.csv` untracked | all three exit 0 and list nothing |

## 2. Act 1: the row list

- `python -I records/cowork/audit_portion3/scripts/portion3_rows.py tools/audit/specaudit/portion3_rows.csv` exited 0.
- **Deviation from the instruction's method:** the instruction compares the output with the expected file by
  `git diff --no-index --ignore-cr-at-eol --exit-code`. The session's pre-tool hook (D-253) refused that command, since
  it diffs working-tree paths. I saved the output to the session's scratchpad folder and compared by blob instead:
  the output's `git hash-object` is `795a89fd0bc0db0979540b29503ca78de58ac7bc`, equal to the expected file's. Equal blobs
  mean byte-identical, which is stricter than the line-by-line comparison asked for.
- `git hash-object tools/audit/specaudit/portion3_rows.csv` = `bf6cf068182390d5aeaacb3e7d82e5d1aa693607` (as required);
  the committed blob `git rev-parse HEAD:tools/audit/specaudit/portion3_rows.csv` is the same.
- Act 1's commit: `f1e0d8f82101fa5a071a09308744619d7cf6d3b0`, subject `audit: the third portion's row list (L3, 1,179
  rows), its script and its form check`, four files, pushed; HEAD and origin/master agreed.
- The check script on an empty folder outside the repository exited 2 and named `verdicts.csv`, as required.

## 3. Act 2 and 3: the seven batches

The seven folders were made at 04:20:16 and the seven subagents were started in one message. All seven returned
without a STOP and without a re-run: act 3 needed no correction subagent and no second writer, so **every batch's lines
were written by one reader** and no row at which a second writer began exists.

The check script, run again by the session on each folder (04:37:54 onward, seven calls in one message), exited 0 for
all seven. Last lines and `COUNT` lines, verbatim:

### Batch 1
```
COUNT verdict code - 6
COUNT verdict code SURVIVES 59
COUNT verdict constant - 14
COUNT verdict constant DEAD 108
COUNT verdict derived PUBLISHED 37
COUNT verdict derived UNCLEAR 3
COUNT verdict premise - 42
COUNT verdict premise ASSUMPTION 6
COUNT verdict premise FACT 18
COUNT verdict premise RULED 2
COUNT tag_check CONFIRMED 233
COUNT tag_check WRONG:outside 62
COUNT disagreement CODE-WRONG 12
COUNT disagreement NONE 283
COUNT finding ABSENT 2
COUNT finding DISAGREEMENT 5
COUNT finding TAG 1
p3 batch 1 check: rows 295 of 295, statements 0 of 0, searches 0, remainder 0, findings 8, problems 0
```
### Batch 2
```
COUNT verdict code - 6
COUNT verdict code SURVIVES 26
COUNT verdict constant - 8
COUNT verdict constant DEAD 51
COUNT verdict derived - 13
COUNT verdict derived UNCLEAR 30
COUNT verdict premise - 7
COUNT verdict premise ASSUMPTION 36
COUNT verdict premise FACT 11
COUNT verdict premise RULED 15
COUNT tag_check CONFIRMED 169
COUNT tag_check WRONG:L2 34
COUNT disagreement CODE-WRONG 99
COUNT disagreement NONE 104
COUNT finding ABSENT 3
COUNT finding DISAGREEMENT 22
COUNT finding TAG 2
p3 batch 2 check: rows 203 of 203, statements 0 of 0, searches 0, remainder 0, findings 27, problems 0
```
### Batch 3
```
COUNT verdict code - 2
COUNT verdict code SURVIVES 22
COUNT verdict constant - 7
COUNT verdict constant ESTABLISHED 72
COUNT verdict derived DUPLICATED 4
COUNT verdict derived PUBLISHED 19
COUNT verdict derived UNCLEAR 1
COUNT verdict premise - 3
COUNT verdict premise ASSUMPTION 9
COUNT verdict premise FACT 41
COUNT verdict premise RULED 2
COUNT tag_check CONFIRMED 170
COUNT tag_check WRONG:L2 12
COUNT disagreement CODE-WRONG 46
COUNT disagreement NONE 136
COUNT finding ABSENT 4
COUNT finding DISAGREEMENT 17
COUNT finding TAG 1
p3 batch 3 check: rows 182 of 182, statements 0 of 0, searches 0, remainder 0, findings 22, problems 0
```
### Batch 4
```
COUNT verdict code SURVIVES 20
COUNT verdict constant DEAD 31
COUNT verdict derived PUBLISHED 28
COUNT verdict derived UNCLEAR 28
COUNT verdict premise ASSUMPTION 7
COUNT verdict premise FACT 25
COUNT tag_check CONFIRMED 139
COUNT disagreement CODE-WRONG 52
COUNT disagreement NONE 87
COUNT finding ABSENT 2
COUNT finding DISAGREEMENT 8
p3 batch 4 check: rows 139 of 139, statements 0 of 0, searches 0, remainder 0, findings 10, problems 0
```
### Batch 5
```
COUNT verdict code SURVIVES 4
COUNT verdict constant DEAD 17
COUNT verdict derived DUPLICATED 6
COUNT verdict derived PUBLISHED 44
COUNT verdict derived UNCLEAR 8
COUNT verdict premise ASSUMPTION 15
COUNT verdict premise FACT 8
COUNT verdict premise RULED 1
COUNT tag_check CONFIRMED 103
COUNT disagreement CODE-WRONG 57
COUNT disagreement NONE 46
COUNT finding ABSENT 8
COUNT finding DISAGREEMENT 16
p3 batch 5 check: rows 103 of 103, statements 0 of 0, searches 0, remainder 0, findings 24, problems 0
```
### Batch 6
```
COUNT verdict code RETIRES(R2) 2
COUNT verdict code SURVIVES 19
COUNT verdict constant DEAD 7
COUNT verdict constant ESTABLISHED 36
COUNT verdict constant UNFIT 1
COUNT verdict derived PUBLISHED 30
COUNT verdict premise ASSUMPTION 48
COUNT verdict premise FACT 112
COUNT verdict premise RULED 2
COUNT tag_check CONFIRMED 257
COUNT disagreement CODE-WRONG 92
COUNT disagreement NONE 165
COUNT finding ABSENT 1
COUNT finding DISAGREEMENT 24
COUNT finding OUTSIDE-UNIT 1
p3 batch 6 check: rows 257 of 257, statements 0 of 0, searches 0, remainder 0, findings 26, problems 0
```
### Batch 7
```
COUNT outcome ABSENT 23
COUNT outcome LOCATED 11
COUNT outcome NOT-CODE 1
COUNT outcome PARTIAL 7
COUNT finding ABSENT 29
COUNT finding DISAGREEMENT 16
p3 batch 7 check: rows 0 of 0, statements 42 of 42, searches 36, remainder 1088, findings 45, problems 0
```

Rows: 295 + 203 + 182 + 139 + 103 + 257 = 1,179 (the row list's size).

### What the writers reported (one line per notable item; the summaries are the subagents' own)
- **Batch 1.** 62 rows `WRONG:outside` (the `suggest` query and helpers, F-1-7). All 108 in-scope literals `DEAD`
  (no production caller of `HarmonicVocabulary::recognise`).
- **Batch 2.** No production caller of the function folder outside tests: 51 constants `DEAD`, 30 derived rows
  `UNCLEAR` (a ruling on engage-or-retire would settle them). 34 rows `WRONG:L2` (all of `functionmodulation.*`).
- **Batch 3.** 12 rows `WRONG:L2` (the augmented-sixth sub-type function and its branches, F-3-6). One `UNCLEAR`
  (`jointnotationrecord.h:30`, the include of L2's fitted adapter).
- **Batch 4.** Progression recognizer: 31 constants `DEAD`, 28 derived rows `UNCLEAR`.
- **Batch 5.** The grouping code's only caller of `assembleGrouping` is a test: 17 constants `DEAD`; 6 `DUPLICATED`
  (key areas computed also by `groupKeyAreas`); 8 `UNCLEAR`.
- **Batch 6.** One `OUTSIDE-UNIT` finding (F-6-24, tag write-back); 2 rows `RETIRES(R2)`.
- **Batch 7.** 23 statements `ABSENT`, 11 `LOCATED`, 7 `PARTIAL`, 1 `NOT-CODE`.

## 4. Act 4: the freeze commit

- Folders `tools/audit/specaudit/portion3/batch1` to `batch7`: 16 files (two each for batches 1 to 6; four for batch 7),
  listed by `git ls-files -o` before staging; nothing else was in them.
- **Freeze commit: `47e48b836044057fc1f1d82841bb6be3d9e56d66`**, subject `audit: the blind pass over the third
  portion (L3, 1,179 rows and 42 statements, seven parallel batches), frozen before the self-check`, pushed;
  `git rev-parse HEAD` and `git rev-parse origin/master` both gave that hash.

## 5. The subagents' notes (act 2): files opened outside §2, text loaded unasked, STOPs

STOPs: none, from any batch.

Text loaded unasked, in every subagent and in the session: `CLAUDE.md` (a boot read), the git-status snapshot, the
MCP-server and skill lists, and **the user's auto-memory index `MEMORY.md`**, which names about 35 to 45 memory files
(feedback rules, project notes on the chord analyzer, key detection, the DCML baseline, the K279 and Δ=+7
diagnoses, J-key wiring, and backlog items). No one acted on it, opened a memory file or followed a pointer, and it was
given to no subagent. The git-status snapshot names `records/cowork/audit_portion3/withholding_settlement_portion3_blind_2026_12_18.md`,
`records/cowork/audit_p4/p4_judgment_portion2_2026_12_18.md` and this instruction among untracked paths (batch 3 reports
this); none was opened.

Opened outside §2's reads, as each reported (times were not noted by any subagent):

| Batch | Item |
|---|---|
| session | `STATUS.md` (the whole file, 31 lines), a boot read; its pointers were not followed. `CLAUDE.md` and the memory index arrived in context unasked. |
| 1 | One Grep whose path was its own output file `tools/audit/specaudit/portion3/batch1/verdicts.csv` (§1 item 3 allows Grep only under `src/` and the specification files); the check output redirected to a scratchpad file. It read the L3 specification's statement headings and parts (S32 to S34, S37 to S42, closing additions), not whole. |
| 2 | The harness-saved copy of a row-list Grep (`…\tool-results\toolu_01MRvWYZkSLjgvpjsvejSphf.txt`, batch 2's row-list lines only). Two tag tables were read. |
| 3 | The harness-saved copy of a Grep over `portion3_rows.csv` (`…\tool-results\toolu_011q6hHgD1iAjwvKbXapQsqT.txt`) and its own saved check output (`…\scratchpad\check3.txt`). **A slip against §1 item 3:** once it read that check output with the shell's `tail` and `grep` instead of the Read tool. It did not open `STATUS.md` or the tag tables. |
| 4 | It read the L3 specification in parts (lines 1 to 160, 1380 to 1700, 2044 to 2526 and Grep for headings), not whole as §2 asks. It read two passages of the voice-leading axis specification (lines 990 to 1029 and 1095 to 1119) found by Grep on "catalog of named progressions"; it thinks this is within §2's allowance and asks adjudication to check. It opened no tag table. |
| 5 | None. It ran one broad Grep over `src/` (`punctuation`, `PhraseBoundaryProfile`) whose output included hit counts from braille third-party tables. |
| 6 | Its own check output in the scratchpad (`…\scratchpad\check6.txt`); the first 40 lines of `tools/audit/specaudit/outside_unit_tag_table.csv` (a §2 file, read to name the unit's tag for F-6-24). |
| 7 | **One breach.** About 04:28 (the subagent's own estimate: shortly before 04:28:13), a Grep in count mode over the folder `tools/audit/specaudit/` instead of over the three tag tables. Its output listed file names and match counts of earlier portions' tables (`portion2/batch1/verdicts.csv` to `batch9`, `pass1_portion1/*`, `pass2_portion*/*`, `p4_portion2/*`, `gap/batch*/*`, `calls_*.csv`, `specaudit_*.csv`, `outside_unit_second_*`, `p2_pass2_sweep.py`). It read no content from any of them. After that it ran Grep only on the three tag tables. |

The session itself opened no file outside §2 before the freeze commit.

## 6. Act 5: the seven self-checks (run after the freeze commit, fresh subagents, `model: opus`)

Each was told to change no table and write no file; none did. The self-checkers opened material the blind pass was
barred from (`FRAMEWORK.md` §8.4 and §3.3, a ruling record, `tools/batch_analyze.cpp`, the settling table
`settle_reading_c.csv`, `tools/audit/gen_inventory.py`, `DEFECT_TYPES.md`); that is lawful after the freeze, and
batches 1, 2, 4 and 7 say so. **No verdict was changed (rule 5).** What a self-check would send to an open-items row is
below, not in the register. The points are given as the self-checkers returned them, shortened; "DT-n" is
`DEFECT_TYPES.md`'s numbering.

### Batch 1 (295 rows, 8 findings) — 17 points
- **Wrong in a cell.** (1) Constructor row `harmonicvocabulary.cpp:217`: "38 entries" is 37 (29 progression, 8 substitution).
  (2) `cpp:158` consumer cell: `literalChordMatch` is not used by `expand`'s slots; `SeventhRequirement::Diminished` is
  used by no catalog step, so that `seventhSatisfied` case never fires (DT-7). (3) Edge cases on F-1-3 are recorded
  on four rows (cpp:229, 235, 237, 283) and left out on about fourteen others with a Major non-dominant step; also
  `tritoneSubMatch` ignores the seventh requirement (the `Imaj7` step accepts a dominant seventh). Widen F-1-3.
- **Findings to add.** (4) `h:204-208` comment names a `melodyLine` field that does not exist (CODE-WRONG).
  (5) `h:231-233` comment says the substitution mapping drives `recognise`'s matching; `recognise` skips substitution
  entries (cpp:468), tritone sub is hard-coded (cpp:181) and repeats the TritoneSub entry by history (DT-3).
  (6) `h:274-277` comment says `SpanChord` maps from `FunctionLayerOutput`; only tests and `--dump-progressions` write it, from a
  `ChordSliceCandidate`; it also uses the stale layer name. (7) `cpp:239` Phrygian half cadence matches any root-position iv–V
  (same shape as F-1-8); the row reads NONE. (8) The idiom filter (rows `cpp:400`, `cpp:468`, `cpp:368`, `h:154`, `h:340`):
  read now, the ratified Ruling 1 of `cowork_rulings_2026_11_07_l3_catalog_idiom_tags_part1_sitting.md` decides against
  the filter in so far as it selects the catalog L3 reads, and `FRAMEWORK.md` §3.3 says style never reaches the analysis
  through the structure; the filter disagrees with the ruling (no effect today, default `kAllIdioms`), and the L3
  specification does not carry the ruling, a possible specification gap. (9) `CMakeLists.txt:165-167` says "DORMANT …
  consumer is a LATER step", a twin of F-1-1.
- **Word or tag inconsistencies.** (10) Rows `h:247/248/249/269` (substitution mapping fields) are PUBLISHED but no
  candidate carries them: by the F-1-7 rule they go outside or `UNCLEAR`. (11) `expand` is CONFIRMED L3 while its
  GenerativeSlot output fields are `UNCLEAR`: one side should move. (12) `cpp:425`, `cpp:451` RULED rests on a charter that
  does not fix "exact step-by-step" matching: ASSUMPTION or say so. (13) `matchScore` (`h:304`) has two roles (ranking key
  and evidence mass, `progressionrecognizer.cpp:231`, `:111`): DT-29; the comment at `h:300` "NEVER a binary match" is
  contradicted by `h:66-67`.
- **Defect types not flagged.** (14) Never-fires paths (DT-7): `SeventhRequirement::None`/`Diminished`, the `Aug` and
  `S7dim` shorthands, the first ranking key at cpp:377, the Coltrane entry. (15) Mod-12 arithmetic in three places
  (DT-6): `pcOffset` (cpp:141), `expand` (cpp:615), `pcMod12` (`progressionrecognizer.cpp:162-165`); and "Major triad
  means dominant" twice (cpp:178, cpp:557). (16) `kIdiomCount = 5` mirrors the five Idiom bits by history (DT-3).
  (17) No row covers the eight substitution entries (cpp:326-357) (DT-26 shape).
- **Holds.** Citations, the DEAD verdicts, the Extension bitmask, F-1-1 to F-1-8, the SURVIVES verdicts.

### Batch 2 (203 rows, 27 findings) — 18 points
- **A. Searches covered `src/` only (DT-26); `tools/batch_analyze.cpp` calls this code.** `--dump-l5` (default pipeline,
  the legacy arm) reaches `assembleFunctionOutput` with empty cadences and modulations; `--dump-fullspine`
  (`runFullSpine`) fills every `CadenceEvent` field and calls `detectFunctionalCadences`, `detectAndDecideModulations`,
  `modulationRecompute`. So rows 199 to 204 (functionoutput includes) should be settled as legacy-arm code
  (`legacy arm only:`), not dormant; rows 2, 113, 122, 130, 131, 136, 137, 142 to 145, 148 to 151, 192, 193 say
  "tests only", which is wrong as written but the verdicts stand (a diagnostic confers no production reach). The cause is
  the instruction's own bar on `tools/` (DT-20); it is a flaw of the instruction, not of the batch.
- **B. Edge cases stated wrongly.** (4) `isPredominant` admits vi, bVII, vii, #iv through the licensed path; the gate
  rejects only I, bIII, iii, V; F-2-18 understates it. (5) F-2-27 is understated: I→V at a marked phrase end is
  published as Plagal in the key of V; ii/II→major I becomes a Half cadence of IV's key (tryPlagal's ii branch fires only on
  a minor arrival, DT-7); V(7)→major chord, V→bVI, V→I6/4 also change outcomes; the comment at cpp:504-506 "otherwise
  inert" is contradicted. (6) Rows 84, 87: the descending-semitone check (cpp:370) is always true once cpp:368-369 hold
  (DT-7); the comments at cpp:364 and h:163 say "first-inversion iv6" while the code tests only a b6 bass: finding owed.
  (7) Rows 10, 12, 136: `NoteEvent.voice` is 0 to 3 within a staff, so voice 0 of every staff is one "voice". (8) Row 135
  says no seventh qualities though `HalfDiminished` exists; row 63 omits that viiø7 never forms an authentic cadence.
- **C. Rows disagreeing with each other.** (9) Row 95 (cpp:406) RULED/NONE tests the condition row 59 carries F-2-5 for.
  (10) Row 107 omits F-2-19 (row 77 cites it). (11) Row 124 does not cite F-2-22. (12) Row 70 credits DCML for "the
  approach is V". (13) Row 41's consumers omit `groupinglayer.cpp:219`; F-2-3 omits the L2 resolver summing tonic votes
  (`functionresolver.cpp:72-80`, the L3-into-L2 edge of F-2-21; L2's portion).
- **D. One path, comments.** (14) Three copies of the pitch-class fold (`norm`, `pc()`, `normalizePc`); the h:40-41
  comment says the unit reuses `normalizePc` and it does not: finding owed. (15) Seeds `wBase` 1.0 and `wPhraseBoundary` 2.0
  equal `cadencekeyanchor.cpp:115-116` by history (DT-3). (16) Wrong-arm comments (DT-27): `functionoutput.h:66-68`,
  `functioncadence.h:99-101`, `functionmodulation.h:90-92`.
- **E.** (17) F-2-22 and F-2-16 are DT-22's founding instances (OI-118, OI-119); F-2-14, 15, 17 have the same shape.
  (18) All 30 derived rows `UNCLEAR` with one settlement; rows 199 to 204 should settle as legacy-arm code.
- **Holds.** Cited line numbers, literal rows, SURVIVES verdicts, the form check (exit 0).

### Batch 3 (182 rows, 22 findings) — 14 points
1. `recordDiatonicToKey` (rows 5, 15, 16, 18, F-3-21): the function never checks quality when the degree has no
   accidental; a borrowed iv or i in major is published as diatonic and goes unmarked by the implode's
   borrowed-chord marker; row 18's example cannot occur (no `#` in the tables); L3-S7 is the wrong statement cited; the
   test retypes the same rule. 2. Rows 19, 28, 29 (F-3-6, to L2's portion): the augmented-sixth sub-type uses the home
   tonic (`jointnotationrecord.cpp:254`): It/ii in C major reads D as the home key's degree 2, giving "French" whenever no
   Eb sounds. 3. Rows 96 to 100 (figure branches) should be CODE-WRONG not NONE (L3-S27 falsifier: only abbreviated
   figures); rows 92 to 95 cite L3-S27 for what it does not cover. 4. The row list is two branches short (DT-26):
   `gen_inventory.py:996-998` drops a plain `if` on a line that also holds an `else if` (`jointrender.cpp:81`, `:83`).
   5. Row 3 (`jointnotationrecord.h:31`) PUBLISHED/NONE contradicts F-3-22, F-3-8/9, F-3-1, F-3-19. 6. F-3-1, rows 60,
   65, 67, 90, F-3-20/row 143: name DT-30 (the augmented-sixth root from the grader's regular expression;
   `jointdecoder.h:93` "gradeable root"; `jointOursQuality` as the grader's coarse quality map); the root also decides
   which chords the decoder considers (an L2 side). 7. Duplications never raised: the table at `jointprimitives.cpp:303-306`
   copies `keymodeanalyzer.cpp:171-182` (DT-3, DT-13; retirement unnamed; a third copy in `joint_record_tests.cpp:60-62`);
   `frameworkTonicLof` repeats `frameworkAndRoot`'s parse (DT-6); the record arm recomputes diatonic flag, spelling,
   quality and root for each rival (`sectionrecordadapter.cpp:201-214`; beside F-3-14 and F-6-22). 8. Rows 41, 133, 134,
   30: add F-3-16 (a wrongly chosen enharmonic tonic shifts every degree by one letter; rows 53 and 85: the reference is the
   initial signature only). 9. F-3-18, rows 60, 61, 68, 90: the depth-two chain never reaches the record because the decoder
   never admits it (`jointdecoder.cpp:438-443`); the gap is upstream in L2 (DT-17). 10. F-3-17, rows 71, 73: cross-reference
   to L2's portion; a DT-30 question unchecked. 11. Row 144 (DT-12): `jointrender.h:53` names `jointPcKeyName`, which does
   not exist (`pcKeyName`). 12. Row 87: `evBass` is empty for every pickup event; the fallback to root is the DT-28 instance
   of run 9. 13. Row 2: L2-S45 bars the partial candidate score either way; only the include's tag waits on the ruling.
   14. Holds: literal rows, measure-0 claim, consumer citations; F-3-19 is a duplication, not a divergence.

### Batch 4 (139 rows, 10 findings) — 19 points
- **A. Findings to correct or extend.** 1. F-4-3 and rows `cpp:391`, `cpp:396`, `h:255`: "a sequence inside one
  local key is never detected" holds only for chord-degree entries; bass-line entries (lament bass, Prinner) are matched
  on the bass but anchored on the first chord's root, and a substituted first member can shift the anchor by 6: a
  second defect. 2. Row `cpp:387` "never true" is false for bass-line entries. 3. F-4-2 needs `FRAMEWORK.md` §8.4 (barred
  in the blind pass): selection among carried alternatives is not barred, but comparing a later layer's contradiction
  strength with an earlier layer's confidence before a declared common scale is (DT-8, `CommittedOverrideContribution`); the L3
  Publishes line's last item (FRAMEWORK.md:649-651) was not compared; split F-4-2. 4. F-4-9: say why part C's exception does
  not apply; `h:250` ("ALWAYS emitted") and `cpp:351` are contradicted. 5. F-4-10: no test passes another subset
  (`progressionrecognizer_tests.cpp:233` passes `kAllIdioms`); the default is `kAllIdioms`. 6. F-4-4 checked over the whole
  tree: `tools/batch_analyze.cpp:3662-3674` (`--dump-progressions`) writes `committed`, `compositeConfidence` and fills
  `functionalPlausibility` with a candidate score (barred by L3-S37); verdicts do not change. 7. F-4-8 is one of a
  family of the same mod-12 arithmetic (`pcOffset`, `functioncadence.cpp:34`, `functionresolver.cpp:38`,
  `jointnotationrecord.cpp:79`, `jointprimitives.cpp:312`, `chordslicedecoder.h:481`, `functioncadence.h:128`).
- **B. Verdict words.** 8. `h:197` PUBLISHED → `UNCLEAR`. 9. `h:180/181/182/192/193/199` PUBLISHED name a grouping host that
  cannot read them (`SchemaSpan` has only five fields) → `UNCLEAR`. 10. `h:167`, `h:168` PUBLISHED → `UNCLEAR` (F-4-4).
  11. `h:115/120/126/132` input settings: flag for adjudication.
- **C. Not raised.** 12. DT-3 at `h:90`, `h:97` (`kIdiomCount`, `kEqualSeed`). 13. DT-7 at `cpp:343-344`, `h:216`: the member is the very
  chord the query matched, so the feature cannot move a selection. 14. DT-22 at `h:126`, `h:132`. 15. `cpp:382`: gaps accepted
  between repetitions is an unrecorded ASSUMPTION. 16. Old layer names ("Layer-5/6", "L4 committed", "L6 annotation") in
  `h:26-44` and `CMakeLists.txt:334-348`: candidate DT-21/DT-27.
- **D.** 17. `cpp:53` edge: the `0.0` return is unreachable from `recognizeProgressions`. 18. `cpp:89` reason covers a
  positive blend rate only. 19. `idiomIndex` (`cpp:30`) has no caller anywhere.
- **Holds.** Line references, caller claims, the DEAD verdicts, F-4-1, F-4-5, F-4-6, F-4-7.

### Batch 5 (103 rows, 24 findings) — 15 points
1. `groupinglayer.h:103`, `:104` PUBLISHED → `UNCLEAR`: two producers conflated (`FunctionRegionMarkers::localTonicPc` is per region, set
   from the modulation decision `functionoutput.cpp:88-97`); if it fills this field, key areas carry an L3 re-decision of tonality
   (K2, L3-S38/39): own finding. 2. `h:109` PUBLISHED → `UNCLEAR`: `HarmonicRegion::keyConfidence` is written only on the
   legacy arm (`regionanalyzer.cpp:553, 1044, 1063`); the record arm builds `HarmonicRegion` without it
   (`notationtuningbridge.cpp:787-792`); two scales (DT-8, DT-29); `harmonicrhythm.h:116-117` calls `analyzeRegions` "the live
   … key path": a wrong-arm comment (DT-27; the region folder's portion). 3. `h:204`, `h:205` "computed nowhere else" is not
   borne out: `AnalyzedRegion::keyAreaId` (`analyzed_section.h:136-140`, `sectionanalyzer.cpp:818`) is the inverse. 4. `cpp:199`
   RULED and `cpp:198`: spans end exclusive and L3-S10 puts the phrase end at the last slice's start, so "at or before" means gap ≥ 1 slice;
   at gap 0 the derivation is false; `grouping_tests.cpp:217` does this; the cadence then suppresses the extension cue
   (`cpp:233`): ASSUMPTION or RULED for gap > 0 only. 5. `cpp:178` edge is wrong (the loop runs upward). 6. `h:68`: an unset cadence
   (`arrivalTick` -1) aligns with any early span; `cpp:191-204` aligns every cadence type including `None`: own finding.
   7. `h:159`: `structuralEndTick` always equals `endTick` (`cpp:148`). 8. `cpp:261`/`cpp:264` ASSUMPTION/NONE with `cpp:177`: clipping is
   never marked with a leading or trailing rest; key areas built over every unit can extend past the working span (L3-S40):
   candidate finding. 9. `cpp:57` beside `cpp:218` (F-5-9): both pick silently at a tie; F-5-9 applies L3-S36 by analogy, and its
   second ground (L3-S15 Beside (e)) is a stretch. 10. F-5-14 and `h:192-196`, `h:202`, `h:237`: "runs in production on both arms" is wrong;
   `analyzeSection` is legacy-arm only, `analyzeSectionFromRecord` is production; `DUPLICATED` stands. 11. F-5-15 is a
   wrong-arm comment (DT-27). 12. F-5-16 stronger: `grouping_tests.cpp:259`, `:269` assert non-decreasing confidence.
   13. F-5-8: DT-28 (one fact in two fields), partly DT-4. 14. Cosmetic: F-5-24 precedes F-5-23. 15. Row list: `h:141`
   `codettaWindowTicks = 0` and `cpp:100`'s minimum weight `1` have no literal row (integer 0, 1, -1 omitted by design?): DT-26.
   Points the self-checker marked for this report: 1, 2 (incl. the `harmonicrhythm.h:116-117` comment), 6, 8, 11.
- **Holds.** Every row has a line, tag checks, spelling, the cited claims about `assembleGrouping`, `SchemaSpan`, F-5-24 and others.

### Batch 6 (257 rows, 26 findings) — 29 points
- **A. Findings the code makes stronger.** 1. F-6-4: the published quality is wrong too (`jointOursQuality` maps `AugSixth` to
  Major, `jointrender.cpp:40`); the in-app symbol reads as a C major triad; the same convention is coded again in `rootSpellingLof`
  (`jointprimitives.cpp:399-400`); DT-30's founding instance. 2. F-6-4 reaches the borrowed-chord mark (F-6-15): "★ F major"
  beside an augmented sixth in C; a second derivation of chord tones that `memberPcs` carries (DT-6). 3. F-6-7: the bass is the lowest note
  attacked at the first event; with none attacked it falls back to root with spelling -1 (DT-28's founding instance); rows
  `sectionrecordadapter.cpp:248`, `:194` miss it. 4. F-6-16: the implode path has no look-ahead (`notationimplodebridge.cpp:1318`,
  `:1427`). 5. F-6-14: the re-cut changes the analysis too (DT-16). 6. F-6-21: two definitions of "degree" on the production arm
  (DT-6, OI-173 shape): B in C minor gives 6 and -1. 7. F-6-23 too narrow: `analyzeSectionFromRecord` also takes
  `Score*` and `Fraction` (DT-19). 8. F-6-6: DT-28; `RecordSegment.chordSymbol` has no reader except tests.
- **B. Comments contradicted, not written.** 9. `jointrender.cpp:47-48`. 10. `sectionrecordadapter.cpp:67-69`, `:66`, `:78`. 11.
  `keymodeanalyzer.h:111`. 12. `notationimplodebridge.cpp:999-1000`. 13. `notationimplodebridge.cpp:101-105` (the 0.35 gate; a DT-8
  comparison). 14. Wrong-arm comments (DT-27): `sectionanalyzer.h:26`, `:56`, `:128-129`; `sectioncadencedetection.cpp:52-55`. 15.
  `notationimplodebridge.cpp:1126`, `:930`. 16. F-6-25: `analyzed_section.h:112` names `kAssertiveKeyExposureThreshold`, which no
  longer exists (DT-12).
- **C. Defect types.** 17. DT-29 at `notationcomposingbridge.cpp:1483` / F-6-16 (`kMaxPivotLookaheadRegions`: regions vs bars). 18. DT-6 at
  `notationimplodebridge.cpp:949`, `:950`, `:1260`. 19. DT-2/DT-9 at `sectionrecordadapter.cpp:70`, `:80` (matching a firing rate is a
  proxy). 20. DT-7 at `notationcomposingbridge.cpp:1313`.
- **D. Row-level corrections.** 21. Consumers listed that only the legacy arm reaches (`analyzed_section.h:140`, `:184`, `:156`, `:159`;
  `sectionrecordadapter.cpp:183`); verdicts stand. 22. `analyzed_section.h:165` writer wrong (`KeyAreaSpan`). 23. Rows
  `sectioncadencedetection.cpp:38`, `sparsechordrefinement.cpp:28`: publishes cell wrong header. 24. `chordanalyzer.h:263` should carry
  F-6-4. 25. `sectioncadencedetection.cpp:117` RULED cites THEORY. 26. `sectioncadencedetection.cpp:106` reason inverted on the
  record arm. 27. `notationimplodebridge.cpp:846` DEAD's second ground is the zero-effect argument (clarification (a)). 28.
  `notationcomposingbridge.cpp:1165`: say "of writing only" or give a finding. 29. Link and citation slips (`:939`, `:596`, `:1265`, `:1283`).
- **Holds.** The R2 retirement at `sectioncadencedetection.cpp:59`; the count; F-6-17, 18, 19, 20, 26; spelling.
- Note: the self-checker did not open the L3 specification and took what rows say a statement contains as written.

### Batch 7 (42 statements, 45 findings) — 17 points
- **Holds.** All 36 searches re-run: every total, in-portion and outside count, the remainder sums, no remainder line names a
  portion file; many findings borne out.
- **Missed in production code.** 1. L3-S7 / F-7-11: a second pivot detector on the chord-staff path
  (`notationimplodebridge.cpp:999-1060`, default record path `:1417-1432`), with a different rule; also key-relation labels at `:943-979`;
  Q-7-10 searched a function name, not the fact (DT-26). 2. The chord-staff path writes a "borrowed from" key
  (`notationimplodebridge.cpp:1229-1309`): a second tonality for a span (L3-S7 falsifier, L3-S39). 3. L3-S5 (ii) is "carried out" but broken
  through the bass (`sectionrecordadapter.cpp:249-253`, `chordsymbolformatter.cpp:773-775`): should be "done otherwise", naming F-7-3.
  4. L3-S1 / L3-S3: the bridges format their own chord symbol (`notationcomposingbridge.cpp:1211-1222`,
  `notationimplodebridge.cpp:1159-1171`), which can differ from the record's (`jointnotationrecord.cpp:231`): DT-6. 5.
  `kMaxPivotLookaheadRegions` read as a region count and as a bar count (DT-29); F-7-42's "about eight bars" is exact only in 4/4.
- **Comments contradicted, not recorded.** 6. `sectionrecordadapter.cpp:334-336`. 7. `jointnotationproducer.cpp:39-40` "dormant" while L3-S41 cites
  it as production. 8. `sectionrecordadapter.cpp:230-231` "COMPLETE". 9. `sectionanalyzer.h:102-108` (candidate DT-27, batch 6's area).
- **Findings to correct.** 10. F-7-10: mechanism wrong (add `jointfactadapter.cpp:480`). 11. L3-S21: LOCATED stands for L3, the reason is
  false (`cadenceFired`, `jointdecoder.cpp:356-395`; Q-7-21's pattern missed the code's own names: DT-26). 12. L3-S38: an unlisted failure path
  (chord staves are kept from L2 only by the name "Chord Track"; `notationanalysisinternal.h:50-67`; `notationimplodebridge.cpp:1403-1406`).
  13. F-7-44 repeats DT-27's founding instance (`jointdecoder.h:43`). 14. F-7-6: CODE-WRONG rests on an unchecked premise about L2's
  "VII"; it also reaches viio/iv. 15. Wording: F-7-8, F-7-7 (omits `jointrender.cpp:39`), F-7-11 (U+2192).
- **Search records.** 16. No search for "rival" was recorded for L3-S6, S13, S19 and L3-S29 got no narrower follow-up; the self-checker ran
  both and the outcomes stand. 17. F-7-1, 2, 24, 25, 34, 37 share one cause on L2's side (L2 publishes no rivals or marginals,
  `jointdecoder.h:127-130`): to be read together (rule 4).

### Self-check wall times (from the subagents' own durations)
Batch 4 292 s, batch 5 313 s, batch 1 397 s, batch 7 402 s, batch 6 437 s, batch 3 463 s, batch 2 551 s.

## 7. How long each batch took (act 2)

Started in one message at 04:20:16; each subagent's duration as the harness reported it: batch 4 690.7 s (11 m 31 s),
batch 5 693.6 s, batch 7 852.0 s, batch 3 895.3 s, batch 2 926.9 s, batch 6 981.5 s, batch 1 1,052.7 s (17 m 33 s). The
session's checks of act 3 began at 04:37:54, after the last return.

## 8. What did not happen, and the deviations

- **No STOP.** No batch needed a correction run; no second writer.
- **Nothing in the repository was changed** but act 1's four files, the sixteen tables, this report, and act 7's landing.
  No source file, test, golden, tool, specification or record edited; `STATUS.md` not updated; no open-items row and no
  decisions-register entry written; the open-items index was not read.
- **The comparison of act 1's output used blobs, not `git diff --no-index`** (section 2): the hook refused that command.
- **Not followed to the letter, by subagents:** batch 4 and batch 1 read the L3 specification in parts, not whole (§2 asks for
  whole); batch 3 read a check output with shell `tail`/`grep` once (§1 item 3); batch 1 ran one Grep on its own output file;
  batch 7's breach in section 5; batches 2 and 3 opened a harness-saved copy of a row-list Grep. None changed a verdict that
  I can see; adjudication should read batch 1 and batch 4 knowing their specification reading was partial.
- **The memory index was loaded into every context** and was not acted on (section 5).
- No branch fire was counted, no build, test or measurement was run, and nothing was ratified.

## 9. Act 7 blobs (checked before this report, each in its own call)

| Path | Blob on disk | Expected | Match |
|---|---|---|---|
| `records/cowork/progress.md` | `e30acf8de05d54052a4977c9b673696575bc9097` | same | yes |
| `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `b428d35457fa68976e606c817a426033ccc10194` | same | yes |
| `records/cowork/rulings/cowork_rulings_log.md` | `a28b0aa34196fbaf80bc91ecc9fa06a0e0f002de` | same | yes |
| `records/cowork/audit_p4/p4_judgment_portion2_2026_12_18.md` | `010aaffe75997638853e1dc2073d1e89987c9fa2` | same | yes |
| `records/cowork/audit_withholding/withholding_requirements.tsv` | `2e66157bdbe11eb33a953f25fc961ee808c8230f` | same | yes |
| `records/cowork/audit_portion3/withholding_settlement_portion3_blind_2026_12_18.md` | `2ec7350cc58864e0565d89e92d44b2558a57d24d` | same | yes |
| `records/cc/instructions/cc_instruction_audit_portion3_blind_2026_12_18.md` | `4721e6fddc681a6d31c2ed3f691f0aadd9dc9544` | first check 3's blob | yes |
