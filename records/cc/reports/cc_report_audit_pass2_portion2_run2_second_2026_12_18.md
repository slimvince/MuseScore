# CC report — the audit's second pass over the second portion, run 2 of 9 (second issue): batch 1 reviewed against the ten REVIEW types, 2026-12-18

Instruction: `records/cc/instructions/cc_instruction_audit_pass2_portion2_run2_2026_12_18.md` (the re-issue after the first
issue's STOP). Model: Claude Code on Opus (`claude-opus-5-5`). No subagent was used; every hit, reading and disposition
was written by this session. The pass is not blind: it read the catalogue, the blind pass's tables, the adjudication and
run 1. The first issue's report, `records/cc/reports/cc_report_audit_pass2_portion2_run2_2026_12_18.md`, is left as it is.

## 1. Start

- Start time: `2026-12-18T10:03:20+01:00` (from `date -Iseconds` at the first command).
- Python version: `Python 3.14.3` (from `python --version`).

## 2. The first checks (§2), each with its result

1. The banner records a fresh reader's check (RECORDED, 2026-12-18) and the re-issue note. **Pass.**
2. `git rev-parse HEAD` and `git rev-parse origin/master` both gave `d6c3813b675b8589f34b0e17c4d136ae179b1fa0`;
   `git remote -v` showed the push URL of `upstream` as `disabled`. **Pass.**
3. `python tools/audit/size_cap_check.py` printed `records/cowork/progress.md: 6555 bytes, cap 10000: within the cap` and
   `SIZE CAPS: PASS`, exit 0; `python tools/audit/upstream_push_disabled_check.py` printed `DISABLED: every pushurl of the
   remote "upstream" is "disabled".`, exit 0. **Pass.**
4. `git hash-object -w` on this instruction gave `13d34df530c9e176b945bb041adde15bdf23c99e` (git warned that LF will be
   replaced by CRLF in the working copy). **Recorded.**
5. `git hash-object`, one call per path: `records/cowork/progress.md` gave `5427547cd36a81ff78b66763e851f85c85fb7143`,
   `records/cowork/audit_portion2/p2_pass2_check.py` gave `c69c14918c7d725a1a08df38ea8f792ae0c78e7f`, both as the table
   says; the instruction's blob is check 4's. `tools/audit/changed_paths.py` listed the first two as modified and the
   instruction as untracked. **Pass.**
6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` listed nothing; both `git ls-files` calls on
   `tools/audit/specaudit/pass2_portion2/run2/` listed nothing (the folder did not exist). **Pass.**
7. The check script on an empty scratchpad folder printed `missing table catalog.csv in …` and exited 2. **Pass.**

No STOP fired. Two shell commands were refused by hooks (register entry D-253): a `git status`, and a command that
listed the scratchpad folder through a variable; `tools/audit/changed_paths.py` was used instead and nothing was returned
by the refused commands.

## 3. The commits

- **The landing commit (act 1):** `adec41015809714268e44c53b35400f81a23310b`, exactly the three paths of check 5, each
  staged by its own path (`git diff --cached --stat` showed those three and no other file). Pushed; refs agreed.
- **The freeze commit (act 5):** `5b8407681498121d9a58243c1a08c1ddf97166bc`, exactly the three tables in
  `tools/audit/specaudit/pass2_portion2/run2/` (`git diff --cached --name-status` showed three `A` lines). Pushed; refs
  agreed.

## 4. The check script's last line, verbatim

```
p2 pass2 run 2: catalogue 10 of 27, rows 381 of 381, hits 61 (new 17), patterns 0, remainder 0, disagreements 0, problems 0
```

It exited 0 on the first run over the finished tables, and again when run after the freeze commit.

## 5. Per REVIEW type

The batch's families, from the blind pass's `verdicts.csv`: 250 constants (literals), 129 derived facts (126 fields and 3
includes), 2 code rows (the two `bounds()` functions), no premise row. A type is answered by family only where its shape
cannot occur in a row's family.

| Type | Read at the code | Answered by family | Hits | New | Covered |
|---|---|---|---|---|---|
| DT-1 | 0 | 381 (no premise row) | 0 | 0 | 0 |
| DT-2 | 250 (constants) | 131 (not constants) | 1 | 1 | 0 |
| DT-6 | 131 (derived and code) | 250 (a constant derives nothing) | 2 | 0 | 2 |
| DT-8 | 381 | 0 | 2 | 1 | 1 |
| DT-9 | 381 | 0 | 6 | 2 | 4 |
| DT-10 | 381 | 0 | 2 | 1 | 1 |
| DT-17 | 381 | 0 | 5 | 0 | 5 |
| DT-19 | 381 | 0 | 1 | 0 | 1 |
| DT-21 | 381 | 0 | 7 | 1 | 6 |
| DT-22 | 381 | 0 | 23 | 3 | 20 |

**Instances of run 1's MECHANICAL types met in review** (no `catalog.csv` line; the check allows them):

| Type | Hits | New | Covered |
|---|---|---|---|
| DT-3 | 1 (H-2-22) | 0 | 1 (F-1-19) |
| DT-12 | 3 (H-2-58, H-2-59, H-2-60) | 3 | 0 |
| DT-26 | 1 (H-2-61) | 1 | 0 |
| DT-27 | 7 (H-2-5, H-2-13, H-2-16, H-2-24, H-2-28, H-2-35, H-2-57) | 4 | 3 (F-1-11, F-8-7, F-8-14) |

How the covered hits were matched: every finding of the blind pass that states an instance of a catalogue type on a
batch-1 row, or in a batch-1 file off every row, was written as a hit covered by it, one hit per instance (a finding
spanning several rows is one hit on its first row, the others in `where`). The batch's own findings cover most; six
findings of other batches cover hits here (F-4-10, F-7-1, F-7-4, F-8-4, F-8-7, F-8-14). For DT-27, the instruction's gloss
("a comment the code contradicts") was followed, so three NEW DT-27 hits are comments claiming a use or a reader that
does not exist rather than an arm word (see §11, point 3).

## 6. Every NEW hit, with its proposed class

| Hit | Type | Row or place | What | Arm | Class |
|---|---|---|---|---|---|
| H-2-15 | DT-22 | `analyzed_section.h:128` | The file's design contract bars emitter-only fields from the section; `keyExposureBucket` is read only by the implode chord-track emitter and its own comment says why it is stored there. | live | 4 |
| H-2-23 | DT-21 | `analysistypes.h:108` and 164 more rows | Tag disagreement: ParameterBound's fields, the two `bounds()` maps and their 160 range literals are an optimizer's search ranges no analysis path reads; to measurement. | unreached | APPARATUS |
| H-2-24 | DT-27 | `analysistypes.h:108` (comments at 101, 439, 826, 894, 903) | The comments name optimizers, UI sliders and user preferences as consumers; nothing reads the maps but a test, and no setting exposes the declared-mode penalty or a hysteresis margin. | unreached | 6 |
| H-2-25 | DT-9 | `analysistypes.h:154` | The chord-track voicing writes the tone list as "the actual sounding tones", but it holds only the lowest pitch of each pitch class. | live | 5 |
| H-2-28 | DT-27 | `analysistypes.h:169` (and 174's comment) | "Used by Pass 2 / Pass 3" while both passes read the accumulator; and `distinctMetricPositions` counts onset ticks, not beat onsets. | legacy-only | 6 |
| H-2-32 | DT-22 | `analysistypes.h:245`, 254, 262, 271 | The inversion bonuses' headers say Major or Minor only; since Iter 46 the code also admits Augmented and Half-diminished, and adds a structural-bass condition and, for one bonus, stepwise bass motion. | legacy-only | 6 |
| H-2-33 | DT-10 | `analysistypes.h:287` | "Inert on every code path" omits the override registry, which can raise the four bonuses above the cap. | legacy-only | 6 |
| H-2-35 | DT-27 | `analysistypes.h:338` | "Only used when useRegionalAccumulation is true": nothing reads the field and its detector survives only in comments. | unreached | 6 |
| H-2-36 | DT-2 | `analysistypes.h:344` (literal) | The one constant production reads, `pedalTailWeightMultiplier`, is hand-set with no fit record. | live | 5 |
| H-2-39 | DT-22 | `analysistypes.h:374` | The header says only segmentation lowers the gate to 1; the bridge, the batch tool, the region analyzer's retry and the slice decoder also lower it. | legacy-only | 6 |
| H-2-53 | DT-8 | `analysistypes.h:801` | Hysteresis compares raw key scores of two different windows, a sum over each window's notes. | legacy-only | 6 |
| H-2-55 | DT-9 | `analysistypes.h:807` | `relativeKeyHysteresisMargin` is a whole margin to the resolver and an extra cost to the sequence decoder (2.0 against 4.0 at the defaults). | legacy-only | 6 |
| H-2-57 | DT-27 | `analyzed_section.h:27-30`, 71-74 | The header says the types have no call sites yet and are built by `analyzeSection()`; production builds them from the record and every emitter reads them. | live | 1 |
| H-2-58 | DT-12 | `analysistypes.h:27-29` | Layer labels L1.5, L3 (key) and L4 (chord) that FRAMEWORK §5 no longer has. | live | 1 |
| H-2-59 | DT-12 | `analysistypes.h:480-482` | The struct comment refers to "populated" and "deferred" marks no field carries. | legacy-only | 6 |
| H-2-60 | DT-12 | `tools/param_manifest.json` (21 rows) | Every site and bounds anchor into `analysistypes.h` is 19 lines short. | none | APPARATUS |
| H-2-61 | DT-26 | `tools/audit/gen_inventory.py:1008` | The field pattern misses brace-initialized members, so four `ChordTemporalContext` fields have no row. | none | APPARATUS |

Classes follow the second portion's adjudication and run 1: class 6 for an instance reached only on the legacy arm or by
no production path, class 1 for a comment the production code contradicts (group E), class 5 where no specification
statement or decision fixes what the code does (the chord-track voicing has no write-back charter; the pedal-tail weight
reaches production only through it), class 4 for H-2-15, where the header's contract and the field's own stated reason
(store the threshold result once, principle 6) are two defensible readings.

## 7. Verdict disagreements

**None. 0 disagreements over 381 rows** (the check script's count line). `disagreements.csv` holds its header only.
Every DEAD verdict was checked at its readers: the production units read only `pitch` from the tone list
(`notationimplodebridge.cpp:1083-1085`; `weight`, `isBass` and the accumulation fields are read only in legacy units,
Grep over `src/`), no
`ChordAnalyzerPreferences` or `KeyModeAnalyzerPreferences` member is read on the record arm except the two the tone view
reads, `analyzeHarmonicRhythm` (the onset threshold's setting reader) is settled exempt, and neither `bounds()` map has a
caller but `chordanalyzer_tests.cpp:288` (Grep over `src/` and `tools/batch_analyze.cpp`). The ten UNCLEAR derived rows
stay UNCLEAR: each asks for a ruling on an intended consumer, and the batch tool, read here, settles none (it reads
`AnalyzedRegion::hasAnalyzedChord` only under `--section-level`, `batch_analyze.cpp:621-643`, a diagnostic option the
ruling of 2026-12-16, 11:17 treats as a test; it serializes `simultaneousVoiceCount` and prints `regionMetricWeight` in
dumps; it reads none of the others).

## 8. Tag disagreements, counted apart

**One hit, H-2-23, covering 165 rows** (3 fields, 2 functions, 160 literals of `analysistypes.h`): `CONFIRMED ->
WRONG:measurement`. The six other DT-21 hits agree with the blind pass's TAG findings (F-1-12 to F-1-16, F-1-36). A
near-disagreement not written: `hasAssertiveExposure` (row 115), routed to write-back, is also read by L3's key-area
grouping and cadence and pivot detection; its producer is a presentation constant, so the blind pass's route was kept.

## 9. Run-1 hits left out as repeats, and the owed items

- **H-1-1** (the 21 mode priors held twice, `analysistypes.h:671-695` against `modepriorpresets.h:45`): the DT-3 instance
  on rows 671 to 695 repeats it and is left out. No verdict change follows (the ruling of 2026-12-16, 20:39 keeps such
  verdicts).
- **F-1-17**, moved to class 1 by the adjudication's §2: recorded and not repeated. Its instance appears as H-2-19,
  covered, with no class.
- **F-1-1 and F-1-2**, no placement owed by the adjudication's §3: recorded and not repeated; no hit.
- **The adjudication's §4, item 5 filing for batch 1:** the blind pass's report (§6, point 4) named three missed comment
  findings and one off-row comment. Filed: rows 169 and 174 as H-2-28 (174's voice-count claim is F-7-4's, H-2-29), row
  338 as H-2-35, and the header at lines 24-31 as H-2-58. Stale anchors: every section and file reference in the two batch
  files resolves (`ARCHITECTURE.md` §4.1b and §4.1c, `docs/scoring_model.md` §4's "currently inert" paragraph and section
  11, `docs/decoder_design.md` §9 and §10, `docs/implementation_roadmap.md` 0.6, `docs/unified_analysis_pipeline.md`'s
  "ChordTemporalContext audit (Phase 2)"); the stale anchors into this batch found in the tools, the manifest's, are
  H-2-60.
- **The blind pass's other self-check points for batch 1:** point 5 (the mode-prior copy) is H-1-1; point 6 (two
  beat-type weight maps, `beatTypeToWeight` from the key preferences at `metricweights.cpp:39-53` and
  `regionMetricWeightForBeatType` at `:73-84`) was read and judged not a DT-6 instance: the two are the legacy key path's
  and the tone view's own evidence weights, which L2-S12 lets each term fit for itself, not one fact computed twice;
  point 7 (`temporalExtensions` read by nothing beyond a copy) stays PUBLISHED under P2's rule for a carried fact, as run 1
  treated such fields, its CODE-WRONG F-1-9 unchanged; point 8 (the premise under the DEAD verdicts): the batch tool's
  reach was settled by the adjudication's §1, and a settings file carrying `useJointNotationRecord` false is outside
  production by reading C (the ruling of 2026-12-16, 11:17), so no DT-10 hit was written on the DEAD reasons.

## 10. New problem types proposed

1. **One parameter, two roles.** A single named value read by two consumers as different quantities (H-2-55: a whole
   switching margin to the key resolver, an increment above the base cost to the key sequence decoder), so a fit or an
   override made for one silently retunes the other by a different amount. Distinct from DT-3 (two literals agreeing by
   history): here there is one source and the divergence is in its meaning. It could be read as DT-9; it is proposed
   apart because the signature differs: for every value read by more than one consumer, compare the role each consumer
   gives it (total, increment, threshold, weight).
2. **A sharper DT-26 signature for an inventory pattern.** DT-26's signature checks an enumeration's file scope; H-2-61
   shows the same failure inside the file set, where the pattern itself does not recognize a declaration form. Proposed:
   reconcile every generated population against a second, independent parse (here, a compiler's list of record members)
   and list the difference.

These are proposals; `DEFECT_TYPES.md` is not edited.

## 11. The self-check (act 6)

Done after the freeze commit, by re-reading `docs/rules/self_check.md`, the three committed tables (`git show --stat`
listed exactly them) and the code behind the claims they rest on. **No table was changed.**

1. **Rule 8 read literally gives one wrong-looking arm.** H-2-6 (the rival chords' content scores, F-1-5) carries
   `legacy-only` although the code it concerns is the production record arm: the field's only production reader,
   `buildNoteContextFromRecord` (`notationcomposingbridge.cpp:585-611`), has no unit in
   `settle_reading_c.csv` (nor `analyzeHarmonicContextAtTick`, nor any function of `sectionrecordadapter.cpp`), so the only
   readers the table holds are exempt ones. Run 1 met the same gap (its §9, point 5(b)).
2. **The settling table settles both `bounds()` functions and `ParameterBound(Map)` live through a name collision.** Its
   witness is `bounds@analysistypes.h:834 <- buildAdapterFacts@jointfactadapter.cpp:323`; `buildAdapterFacts` has no call of
   either `bounds()`, only a local vector named `bounds` (`jointfactadapter.cpp:463`). H-2-23 and H-2-24 sit on a field row
   and take `unreached` from its readers (a test only); a hit on the function rows would take `live` from the table.
3. **Type choices made by judgment.** H-2-24, H-2-28 and H-2-35 are filed under DT-27 by the instruction's gloss ("a
   comment the code contradicts"); strictly they are comments claiming a reader or a use that does not exist, which is a
   reach claim in DT-27's sense only loosely. H-2-58 (layer labels) is filed under DT-12 as a reference to a layer
   numbering that no longer resolves; it could equally be read under DT-19, whose signature includes header comments about
   back-edges. H-2-1, H-2-57, H-2-58 and H-2-59 concern comments or includes outside every unit; rule 8 has no clause for a
   comment, so each takes the arm of the code it describes.
4. **Rule 4 not fully kept in one text.** H-2-43 says nothing in `src/` reads the three annotation switches but does not
   name the search; it was a Grep over `src/` and `tools/batch_analyze.cpp`, which finds only their declarations and one
   comment (`analysistypes.h:413`, `:416`, `:419`, `:442`). H-2-13's "no symbol of that name exists in src/" (F-8-7's
   claim) was checked after the freeze by the same Grep: the name appears only in three comments.
5. **Instances met and not filed** (should have been hits; recorded here instead): the comments of both preference
   structs say every value is a compile-time default to be replaced by a settings lookup "once user-preferences
   infrastructure is available" (`analysistypes.h:188-190`, `:598-599`), while the legacy bridges already overwrite the 21
   mode priors from settings (`notationcomposingbridgehelpers.cpp:162-182`, `notationharmonicrhythmbridge.cpp:92-109`) and
   the override registry writes the chord preferences (legacy-only, class 6); a copy of the "Beat-type weights" comment
   block heads the confidence-sigmoid section (`analysistypes.h:762-767`); the dynamic-lookahead and hysteresis comments
   say the logic lives in the bridge or the batch tool (`analysistypes.h:786`, `:799`), while it lives in
   `resolveKeyAndModeRanked` (`keyresolver.cpp:303-326`, `:334-344`), which both call.
6. **Met outside the batch's files** (for the runs that own them): `regionanalyzer.cpp:847-849` says the batch tool
   leaves `pass1MinDistinctPcsForCandidate` at -1, but `batch_analyze.cpp:599` sets it to 1; `chordpostpasses.cpp:259-261`
   says the pedal pass's sigmoid constants are defaults from `ChordAnalyzerPreferences`, which no longer has them;
   `KeyArea::confidence` (`analyzed_section.h:165`, an L3 row) holds on the record arm the largest key-axis gap in nats of
   its regions (`sectionanalyzer.cpp:809-815`) in a field its comment calls a confidence score, with no reader in `src/`
   outside tests; the manifest's `consuming_path` entries still describe the legacy competition as production
   (`tools/param_manifest.json:22`, and the rows for `harmonicBoundaryJaccardThreshold`, `inversionSuspicionMargin` and
   `pedalConfidenceThreshold`), and repeat the header's "all other callers keep 3" (`:279`).
7. **Checked and found in order:** no source file, test, golden, specification, catalogue or record was edited; `src/` has
   no change; the repository changes are the three landing records, the three frozen tables and this report. The tables
   carry no measurement number. A search of the three tables for common British forms found none.

## 12. What would go to open-items rows

This run writes no row. These are the matters a row would carry:

1. **Production, NEW:** H-2-25 and H-2-36 (what the chord track writes from the tone list, and the unfitted pedal-tail
   weight that decides it; class 5, write-back has no charter); H-2-15 (an emitter-only field on the section against its
   header's contract; class 4); H-2-57 and H-2-58 (the two headers' stale claims; class 1, comments only).
2. **Legacy or unreached, NEW, class 6:** H-2-24, H-2-28, H-2-32, H-2-33, H-2-35, H-2-39, H-2-53, H-2-55, H-2-59; retire
   with the legacy arm or stay unwired.
3. **The audit's apparatus:** H-2-23 (165 rows to the measurement portion); H-2-61 (four `ChordTemporalContext` fields with
   no row, and the generator's field pattern behind it, which reaches every header the inventory reads); H-2-60 and §11
   point 6's manifest claims (the fitter's register naming wrong lines and a superseded production path); §11 points 1 and
   2 (the settling table's missing units and its name-collision witness, both of which move rule 8's arm).
4. The two proposed types of §10.

## 13. Files read, departures from §2, and the conditions of the session

- **Read as §2 lists:** `CLAUDE.md` (loaded by the harness) and `STATUS.md`; the instruction; `docs/rules/bash_rules.md`
  and `docs/rules/self_check.md` (both before act 3); `cowork_audit_protocol.md` lines 1-176; `DEFECT_TYPES.md` whole;
  `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2; `cowork_spec_code_audit_adjudication_method.md`; run 1's `catalog.csv` and
  `hits.csv` and its report; the blind pass's batch-1 `verdicts.csv`, `findings.csv` and report, and the `findings.csv` of
  batches 2 to 9; the adjudication `.md` and its batch-1 lines of the `.csv`; the rulings log's entries of 2026-12-16,
  13:07 and 20:39 and of 2026-12-17, 22:49 and 22:52; `portion2_rows.csv`'s batch-1 lines; `settle_reading_c.csv` at the
  units the hits needed; `tools/param_manifest.json` at its G1 to G5 rows; `tools/batch_analyze.cpp` at the readers named
  in §7; both batch files whole; and under `src/` the code each hit cites.
- **Read beyond §2:** the rulings log's entries of 2026-12-16, 09:05 and 11:17 (the arm's definition); FRAMEWORK §5's
  headings; the headings of `ARCHITECTURE.md`, `docs/scoring_model.md` (and its lines 738-755) and
  `docs/decoder_design.md`, and Grep hits in `docs/implementation_roadmap.md` and `docs/unified_analysis_pipeline.md`, to
  resolve the batch files' section anchors; `tools/audit/gen_inventory.py` lines 1000-1040 (H-2-61).
- **Not read:** the tag tables beside the row list (`tag_table.csv`, `unit_tag_table.csv`, `outside_unit_tag_table.csv`):
  the tags were read from `portion2_rows.csv` and checked at the code, which DT-21 needed; the L2, L0/L1 and L3
  specifications: no NEW hit rests on a statement (the covered hits cite the statements their findings cite), so none
  was opened; `OPEN_ITEMS.md` and `DECISIONS.md`, since this run writes no row and no decision.
- **The session's context, declared and not established (principles 18 and 24):** the harness loaded `CLAUDE.md` and the
  user's auto-memory index (`MEMORY.md`, one-line pointers) before the first tool call. No memory file was opened.

## 14. What did not happen

- No row outside batch 1 was reviewed; the instances of §11 points 5 and 6 are recorded, not filed.
- No branch's fires were counted (P4 is a separate run). No build, test or measurement of the analysis was run.
- No code, specification, catalogue, tool, golden or record was changed but the landing records, the three tables and
  this report. `STATUS.md` was not updated. No open-items row and no decisions-register entry was written.
- No table was changed after the freeze commit; the self-check's points stand here only.
- Nothing was decided or certified. Every class in `hits.csv` and the one tag route are proposals for the Cowork side;
  the portion's certification waits on runs 3 to 9, P4's run and the user.
- The modified `tools/audit/claude_md_finer_archive.json` and the paths untracked at the start were left alone.
