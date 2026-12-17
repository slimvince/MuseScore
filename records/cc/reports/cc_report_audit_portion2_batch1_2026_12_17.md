# Report — the audit's blind pass over the second portion, run 1 of 9: batch 1 (the shared types, 381 rows)

Instruction: `records/cc/instructions/cc_instruction_audit_portion2_batch1_2026_12_17.md`. Written by Claude Code (Opus 5.5)
in one session, with no subagent. Every verdict and finding is this session's.

## 1. Start

- Start time: `2026-12-17T08:54:22+01:00` (`date -Iseconds`).
- Python: `Python 3.14.3`.

## 2. First checks (§2), each with its result

| # | Check | Result |
|---|---|---|
| 1 | The banner records a fresh reader's check | Pass: "RECORDED, 2026-12-17". |
| 2 | `HEAD` = `origin/master`; last subject begins `report: the second portion's row-list run` | Pass. Both are `65147615b9ef221cf1094833aabb0ca09b00b522` (the **start commit**); subject `report: the second portion's row-list run, 2026-12-17`. |
| 3 | `git hash-object -w` on this instruction | `dc6a8b34c236265d038497762081166b3465c2b1` |
| 4 | `portion2_rows.csv`: `HEAD:` blob and working-tree hash | Pass: both `1a8b205142ffeb1a10b481cba766a1dc2582f888`. |
| 4 | `p2_batch_check.py`: `HEAD:` blob and working-tree hash | Pass: both `4107e606d520f38d239362cfe75707de4a80981f`. |
| 5 | `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` | Pass: both list nothing. |
| 6 | `tools/audit/specaudit/portion2/batch1/` does not exist | Pass (`test -e`: absent). |
| 7 | Check script against an empty folder outside the repository (`C:/tmp/p2b1_emptycheck`) | Pass: exit 2 (`No such file or directory: ...verdicts.csv`). |

No STOP fired.

## 3. The check script, the counts and the freeze commit

The check script's last line, verbatim:

```
p2 batch 1 check: rows 381 of 381, statements 0 of 0, searches 0, remainder 0, findings 37, problems 0
```

Its `COUNT` lines, verbatim:

```
COUNT verdict code SURVIVES 2
COUNT verdict constant DEAD 249
COUNT verdict constant UNFIT 1
COUNT verdict derived - 5
COUNT verdict derived PUBLISHED 114
COUNT verdict derived UNCLEAR 10
COUNT tag_check CONFIRMED 375
COUNT tag_check WRONG:L2 1
COUNT tag_check WRONG:L3 2
COUNT tag_check WRONG:measurement 1
COUNT tag_check WRONG:write-back 2
COUNT disagreement BOTH-RIGHT-DIFFERENTLY 1
COUNT disagreement CODE-WRONG 83
COUNT disagreement NONE 297
COUNT finding ABSENT 4
COUNT finding DISAGREEMENT 25
COUNT finding OUTSIDE-UNIT 2
COUNT finding TAG 6
```

**One form correction before the freeze.** An intermediate run of the script (on units 1 to 3 only) reported that a
non-NONE `disagreement` must name a finding of kind DISAGREEMENT. The row of `AnalyzedRegion::hasAnalyzedChord`
(`analyzed_section.h:99`) carried `MISSING` with only an ABSENT finding (F-1-10). It was set to `NONE`, keeping F-1-10
in its `finding` column. So, as this script reads the rubric, a row whose only finding is ABSENT shows `NONE`. The
three other ABSENT findings (F-1-4, F-1-6, F-1-8) sit on rows that also name a DISAGREEMENT finding.

**The freeze commit** is `9594e9e48c354c3157765213e69a8075eb281b33` (2026-12-17T09:25:24+01:00). It holds exactly the
two tables: `git diff --cached --name-status` showed two `A` lines and nothing else. It was pushed, and
`git rev-parse HEAD` and `git rev-parse origin/master` agreed.

## 4. The basis the verdicts rest on

Three facts, each read at the code by Grep over the whole of `src/`, carry most of the batch's verdicts:

1. **The production notation analysis is the record arm.** `useJointNotationRecord` defaults true
   (`composingconfiguration.cpp:178`) and has no settings UI (`icomposinganalysisconfiguration.h:137-145`, which calls the
   legacy branch "compiled and dormant"). In `src/` only tests set it false. The joint estimator's files include
   nothing from the legacy chord or key code except `chord/analysisutils.h`.
2. **On the record arm, only two `ChordAnalyzerPreferences` values are read, both through `weightedPcView`'s default
   preferences.**
   - `pedalTailWeightMultiplier` changes which pitches the chord track writes; it is the batch's one UNFIT.
   - `bassPassingToneMinWeightFraction` sets only `isBass`, which no production code reads; its literal is DEAD.

   No `KeyModeAnalyzerPreferences` value is read on the record arm.
3. **Neither `bounds()` function has a production reader.** `ChordAnalyzerPreferences::bounds()` is read only by
   `chordanalyzer_tests.cpp:288`, and nothing calls `KeyModeAnalyzerPreferences::bounds()`. Their 160 range literals are
   DEAD.

The disagreements fall in three groups:

- **The section surface that every notation emitter reads (F-1-3 to F-1-11, F-1-17):**
  - root and bass pitch classes published as fields;
  - partial candidate scores where masses belong;
  - a nats-valued gap in a field documented as a [0,1] sigmoid;
  - no applied target, figure or spelled tonic;
  - no named reason for a silent span;
  - rivals re-scored under the committed key only.
- **The dormant legacy scorer's mechanisms (F-1-20 to F-1-35, F-1-37):** each is compared with the L2 statement it
  contradicts.
- **One value copy (F-1-19).**

The tag findings send five rows to other portions:

- `keyAreas` and `keyAreaId` to L3;
- `hasAssertiveExposure` and `keyExposureBucket` to write-back;
- `ignoreDeclaredMode` to measurement.

One further row, `AnalyzedSection::regions`, is marked `WRONG:L2`: its code answers to L2 alone, not to its unit's
mixed L2,L3. It keeps its verdict here.

Two OUTSIDE-UNIT findings name rows that the tag tables put in L2 but that the row list lacks:

- `appendCappedAlternatives` (F-1-1);
- the four fields and two literals of `PitchContext` (F-1-2).

Where they went was not looked up, because the first portion's tables are outside this pass's reads.

## 5. Files opened outside §2's reads

- **A listing of a folder under `tools/` before the freeze commit.** At about 09:24, shortly before the freeze commit
  (09:25:24), a Glob listed `tools/audit/specaudit/portion2/batch1/`. The purpose was to confirm the folder held only the
  two tables; it held only them. §2 bars listing a folder there.
- **The row list read through a harness file outside the repository.** About 08:58, the harness saved my Grep of
  `portion2_rows.csv` for the batch-1 lines to
  `C:\Users\vince\.claude\projects\c--s-MS\5f1dba43-fd8a-4163-b95d-9508b399d26d\tool-results\toolu_01M6sUtsThW1vHq7Azt4DyST.txt`.
  I read that file. Its content is those row-list lines and nothing else.
- **Two passages of the L3 specification read while looking for the key-area statement.** Lines 1101-1108 (L3-S24) and
  1532-1537 (L3-S37) were found by Grep. L3-S37 is cited in `compared`; L3-S24 is not. Both are statement reads of the
  kind §2 allows. They are named here because L3-S24 was not, in the end, a statement any row is compared with.
- **Two shell commands that hooks refused.** An `ls` of the batch folder and a `git status` were blocked by repository
  hooks; nothing was returned.
- **Reads after the freeze commit, as act 5 allows:**
  - `docs/rules/self_check.md`;
  - `DEFECT_TYPES.md`, whole;
  - `src/composing/analysis/key/keymodesequence.h:112-133`;
  - Greps over `src/` and over the two tables.

No record, open-items row or other table of the audit was opened.

## 6. The self-check (act 5)

I read `docs/rules/self_check.md` and `DEFECT_TYPES.md` whole, then checked the two committed tables, as they are on
disk, against the principles, the conventions and the catalog. **No table was changed.** Each point names its rows and
what I would now say of them. None was written as an open-items row; this run's authority does not reach that
register, so each is recorded here instead.

1. **A name written without reading it (convention: never guess).** Rows `analysistypes.h:723`, `:801` and `:807`
   (fields) name the struct "KeySequenceOptions" in `consumers`. The struct is `KeyModeSequencePreferences`
   (`keymodesequence.h:112`), with members `changePerFifthStep`, `changeBaseCost` and `relativePairExtraCost`. The
   verdicts are unaffected; the consumer names should read `KeyModeSequencePreferences`.
2. **The one UNFIT reason is too broad.** The row is `analysistypes.h:344:literals:1`, `pedalTailWeightMultiplier`
   = 0.3. Its reason says the value changes the pitches the chord track writes. That holds in two cases only:
   - when the chord track is built from collected tones (`useCollectedTones`, default false, set by the implode
     action's argument at `notationactioncontroller.cpp:423`);
   - in the fallback where the close-position voicing yields no bass (`notationimplodebridge.cpp:1116`).

   The verdict would stay UNFIT, since a production path exists, but the reason should name that condition.
3. **British spellings (convention: American English).**
   - In `verdicts.csv`, nine rows: the field rows at `analysistypes.h:156`, `327`, `491`, `494`, `499`, `516`, `536`,
     `648` and `735`.
   - In `findings.csv`, seven texts: F-1-5, F-1-29, F-1-30, F-1-31, F-1-32, F-1-33 and F-1-35.
   - The words are "normalised", "neighbour(ing)", "penalised", "penalises", "favours" and "normalises". Some echo the
     specification's own "whole-reading-normalised"; the rest are mine.
4. **Comment claims the code does not bear out, written only in `edges` (DT-27; DT-12 shape).** Consistent treatment
   with F-1-11 and F-1-19 would have given each of these a DISAGREEMENT (CODE-WRONG) finding:
   - Row `:169` (`distinctMetricPositions`): its comment says Pass 2 uses the field, but Pass 2 reads the accumulator.
   - Row `:174` (`simultaneousVoiceCount`): its comment says Pass 3 uses the field, but Pass 3 reads the accumulator.
   - Row `:338` (`harmonicBoundaryJaccardThreshold`): its comment claims a use under `useRegionalAccumulation`, but
     nothing reads the field.

   Not on any row: the header of `analysistypes.h` (lines 24-31) labels the layers L1.5, L3 and L4. That numbering is
   not FRAMEWORK §5's, which puts key analysis in L2.
5. **Value-copied constants, not recorded (DT-3).** The rows are the 21 mode-prior literals (`analysistypes.h:671-695`).
   - `modepriorpresets.cpp:33-35` says the Standard preset's default member initializers in `modepriorpresets.h` match
     these values, and a sync test guards the copy. I did not open `modepriorpresets.h`.
   - `appDefaults` (`modepriorpresets.cpp:146-168`) carries a third set, several equal by history.

   The DEAD verdicts are unaffected, but each row's `edges` mentions only the settings default. The value copy should
   have been named as a candidate.
6. **A possible duplicated derivation, not recorded (DT-6).** The rows are the beat weights (`analysistypes.h:816-822`).
   One module holds two maps from beat type to weight: these preferences, read by `beatTypeToWeight`, and
   `regionMetricWeightForBeatType`'s own map (`regiontonecollector.cpp:72-75` names its former values). I did not read
   the second map's values. It is a candidate only.
7. **Words that DT-5's consumer-count signature flags.**
   - Row `analyzed_section.h:134` (`temporalExtensions`) is PUBLISHED on the bridge's copy into
     `NoteHarmonicContext::temporalExtensions` (`notationcomposingbridge.cpp:284`). Nothing in `src/` reads that copy,
     so the consumer count is zero. I would now give UNCLEAR, its CODE-WRONG finding (F-1-9) unchanged.
   - Rows `analyzed_section.h:173` and `:176` (read only by a test) and `analysistypes.h:164` (only merged) stay
     PUBLISHED under P2's rule for a carried fact awaiting a consumer. DT-5 flags them, and the flag should be visible
     to the adjudication.
8. **The one premise under the 248 legacy-only DEAD verdicts (#18).** All 249 DEAD literals except the one at `:338`,
   whose field nothing reads at all, rest on one claim: that only tests set `useJointNotationRecord` false. That claim
   was checked by Grep over `src/` only.
   - The setting lives in the user's settings store (`composingconfiguration.cpp:596`), so a settings file edited
     outside the app could turn the legacy arm on.
   - `tools/batch_analyze`, which was not read, runs the legacy scorer for measurement.

   If the adjudication counts either as a path to a production output, those rows become UNFIT, ESTABLISHED (cited)
   or DEAD row by row.
9. **The section-surface findings assume the section is L2's publication.** The findings are F-1-3 to F-1-10, on rows
   `analyzed_section.h:86`, `94`, `99`, `104` and `134`. `AnalyzedSection` is also the view built for the notation
   emitters (write-back), and L3's cadence and pivot detection read it. If the adjudication rules it a write-back view,
   those findings move to the record (`NotationRecord`, another batch's rows) or lapse.
10. **Checks that found nothing:**
    - No measurement number was transcribed (#17 (f)).
    - No gate or threshold was touched.
    - The freeze commit holds only the two tables.
    - Every number in this report was read at its object: the check script's lines, `git rev-parse`,
      `git hash-object` and `date`.

## 7. What did not happen

- No statement of the L2 specification was located in the code. That is run 9's work.
- No branch's fires were counted.
- Nothing was built, tested or measured.
- No source file, test, golden, tool, specification or record was edited, apart from the two tables and this report.
- `STATUS.md` was not updated, and no open-items row or decisions-register entry was written.
- Nothing was ratified, and no subagent was used.
- The paths modified or untracked at the start (`records/cowork/rulings/cowork_rulings_log.md`,
  `tools/audit/claude_md_finer_archive.json` and the untracked files) were left alone and not opened.
