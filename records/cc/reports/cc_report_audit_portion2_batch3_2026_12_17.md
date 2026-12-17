# CC report — the audit's blind pass over its second portion, run 3 of 9: batch 3 (the joint estimator's adapter and decoder, 355 rows)

**Instruction:** `records/cc/instructions/cc_instruction_audit_portion2_batch3_2026_12_17.md`.
**Model:** Claude Code on Opus (`claude-opus-5-5`). No subagent was used; every verdict and finding was written by this session.
**Outcome:** no STOP. The two tables were written, passed the check script, and were frozen. The self-check ran after the freeze, and no table changed after it.

## 1. Start

- Start time (`date -Iseconds`): `2026-12-17T19:29:20+01:00`.
- Python (`python --version`): `Python 3.14.3`.

## 2. First checks

| # | Check | Result |
|---|---|---|
| 0 | start time and Python version | as in §1 (not a STOP) |
| 1 | the banner records a fresh reader's check | yes: "RECORDED, 2026-12-17" |
| 2 | `git rev-parse HEAD` / `git rev-parse origin/master` / `git log -1 --format=%s` | both `f052af463aa91596467babb9afed0aa5e1c08c8a`; the subject matches. **The start commit is `f052af463aa91596467babb9afed0aa5e1c08c8a`.** |
| 3 | `git hash-object -w` on this instruction | `6f77a9730f69efd60dd65b32b79429e3ba728b9e` |
| 4 | `tools/audit/specaudit/portion2_rows.csv` | `git rev-parse HEAD:<path>` and `git hash-object <path>` both `1a8b205142ffeb1a10b481cba766a1dc2582f888` |
| 4 | `records/cowork/audit_portion2/p2_batch_check.py` | both `4107e606d520f38d239362cfe75707de4a80981f` |
| 5 | `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` | both list nothing (exit 0) |
| 6 | `git ls-files` and `git ls-files -o` on `tools/audit/specaudit/portion2/batch3/` | both exit 0 and list nothing; the second printed the expected warning that the folder could not be opened |
| 7 | check script on an empty folder outside the repository (`C:/tmp/p2b3_check_empty`, made with `mkdir -p`) | exit 2: `p2_batch_check: [Errno 2] No such file or directory: 'C:/tmp/p2b3_check_empty\\verdicts.csv'`. I did not check whether the folder existed before `mkdir -p`; the script found no tables in it, which is what the check needs. |

## 3. The check script

Last line, verbatim:

```
p2 batch 3 check: rows 355 of 355, statements 0 of 0, searches 0, remainder 0, findings 28, problems 0
```

`COUNT` lines, verbatim:

```
COUNT verdict code - 1
COUNT verdict code SURVIVES 67
COUNT verdict constant DEAD 23
COUNT verdict constant ESTABLISHED 42
COUNT verdict constant UNFIT 12
COUNT verdict derived - 15
COUNT verdict derived DUPLICATED 1
COUNT verdict derived PUBLISHED 40
COUNT verdict derived UNCLEAR 4
COUNT verdict premise - 2
COUNT verdict premise ASSUMPTION 8
COUNT verdict premise FACT 123
COUNT verdict premise RULED 16
COUNT verdict premise THEORY 1
COUNT tag_check CONFIRMED 326
COUNT tag_check WRONG:L0 2
COUNT tag_check WRONG:L1 3
COUNT tag_check WRONG:L2 11
COUNT tag_check WRONG:L3 10
COUNT tag_check WRONG:measurement 3
COUNT disagreement BOTH-RIGHT-DIFFERENTLY 1
COUNT disagreement CODE-WRONG 48
COUNT disagreement NONE 306
COUNT finding ABSENT 6
COUNT finding DISAGREEMENT 17
COUNT finding TAG 5
```

**Form corrections made before the freeze, at the script's direction.** The first run reported 7 problems: rows whose only issue was an `ABSENT` finding carried `MISSING` in the `disagreement` column, and the script requires a non-`NONE` disagreement to name a `DISAGREEMENT` finding. Those 7 rows now carry `NONE` and keep their `ABSENT` finding id (`jointdecoder.h:121`, `:124`, `:112`, `:116`; `jointnotationrecord.h:86`; `jointdecoder.cpp:784`, `:838`). Separately, I changed the include row `jointdecoder.h:35` from `CODE-WRONG` to `NONE` and removed its `F-3-1` reference: the include itself agrees with the specification, and the contradicted comment is in `jointtables.h`. F-3-1 is still named at its other rows. No word, tag check or finding text changed in either correction.

## 4. The freeze commit

`2a07bf7dbb661baa62e16038e34749cce1b6f08c`: `audit: the blind pass over the second portion, run 3 of 9, batch 3 (the joint estimator's adapter and decoder, 355 rows), frozen before the self-check`. It contains exactly `tools/audit/specaudit/portion2/batch3/verdicts.csv` and `…/findings.csv` (`git show --stat`: 2 files, 385 insertions). After the push, `git rev-parse HEAD` and `git rev-parse origin/master` both gave `2a07bf7dbb661baa62e16038e34749cce1b6f08c`.

## 5. Files opened outside §2's reads

- **None opened under `tools/` or `records/` before the freeze**, apart from the instruction itself and the row list. The row list was read through Read (its first 3 lines) and Grep. Grep's output for the batch-3 rows was too large to show inline, so the harness saved it to a file outside the repository (`C:\Users\vince\.claude\projects\c--s-MS\986a5615-38b3-44f4-9d5b-1cef232260e2\tool-results\toolu_01QjP8hVAWXMq9iHNUr45SCd.txt`), and I read that file. Its content is the row list's 355 batch-3 lines and nothing else.
- I tried one `python -c` that named the row list's path. A hook denied it, so nothing was read that way.
- **Declared, not opened by me:** at session start the harness put my auto-memory index (`MEMORY.md` under the user's `.claude` folder) into context, beside `CLAUDE.md`. Its lines name earlier work on the legacy analyzer and on the joint key path. None of them names a finding of this portion's runs or of the audit's first portion, as far as the index lines show.
- The three tag tables (`tag_table.csv`, `unit_tag_table.csv`, `outside_unit_tag_table.csv`) were not read. No unit outside the portion came up whose code answers to L2, so no OUTSIDE-UNIT finding needed them.
- **After the freeze**, as act 5 directs: `docs/rules/self_check.md`, `DEFECT_TYPES.md` (whole), and `src/composing/analysis/joint/jointrender.cpp` (to check an edge claim, §6 item 3).

## 6. The self-check (act 5): what it finds, row by row. No table was changed.

I re-read both tables whole as committed and checked them against the principles, the conventions and `DEFECT_TYPES.md`.

1. **Convention, American English.** `findings.csv` F-3-20 writes "neighbouring". It should read "neighboring". No other British spelling was found by Grep over both tables.
2. **Eight `DEAD` constants whose reasons meet a different test from DEAD's.** The rows are `jointdecoder.cpp:40:literals:1` and `:2`, `:359`, `:360`, `:382:literals:1` and `:2`, `:392`, `:393`. DEAD's test is that no path to a production output reads the constant. Each of these is read on the production path, because the cadence term is on (cad_leading_tone is 0.0171). What I showed is weaker: each feeds only a cadence feature whose selected weight is 0.0, so no production output depends on it. What I would now say:
   - `ESTABLISHED`, fixed by definition, for 5 (the fourth), 7 (the fifth), the metric-class codes 2 and 3, the slot indices 2 and 3, and 480 (MuseScore's ticks per quarter).
   - For 4 (the four-beat window): `ESTABLISHED` as S-48's declared stand-in. Note that S-48 itself calls the value UNESTABLISHED, and that the code counts four quarters, not four beats.
   - This is left for adjudication.
3. **An edge claim written without its read.** `jointnotationrecord.h:98` (romanNumeral) says in its edges column: "an empty first event gives a root-position figure". I wrote that without reading `jointRenderRn`. Read after the freeze (`jointrender.cpp:59-88`): the claim is true for a triad. For a seventh chord an unknown bass role gives no figure at all, so the numeral prints with no seventh figure. That sharpens F-3-10 and does not reverse it.
4. **The tag reading used for the 24 mixed rows.** I read "a row whose code answers to the layers of its charters" literally: a mixed row is `CONFIRMED` only when its own code answers to both L2 and L3. Under that reading:
   - 2 rows are CONFIRMED: `RecordSegment.romanNumeral` and `NotationRecord.segments`.
   - 11 rows are `WRONG:L2` (TAG finding F-3-24), and they keep their verdicts.
   - The rest go to L3 or L0 (F-3-25, F-3-26).
   - The other reading, `CONFIRMED` whenever the row's one layer is among its charters, would move the 11 `WRONG:L2` rows and the L3 rows to `CONFIRMED`. Which reading the rule intends is for adjudication.
5. **The inventory has no declaration rows for multi-line declarations.** The missing ones:
   - in `jointadapter.h`: `load`, `loadEmbedded`, `priorTerms`, `emissionLogp`, `bassLogp`, `katzQuery`, `apportion` and `firstPresentDist`;
   - in `jointdecoder.h`: `computePosteriorSlice`, `segmentContentScore` and `decodePiece`.

   Every one of them has a `functions` row at its definition, so no code went without a verdict. It does suggest the generator matches declarations line by line. That is a completeness point for the inventory's owner (rule 3), not for this run.
6. **`DEFECT_TYPES.md` against the findings** (the catalog was withheld until now):
   - F-3-1 is **DT-27** (wrong-arm comment). Two of its places, `jointdecoder.h:43` and `jointadapter.h:41`, are DT-27's own founding instances, so the blind pass found them again. `jointtables.h:29` and `:44`, `jointdecoder.h:156` and `jointnotationproducer.cpp:40` are not among DT-27's founding instances.
   - F-3-2, F-3-4, F-3-5, F-3-10, F-3-11, F-3-14, F-3-15, F-3-18, F-3-19, F-3-22 and F-3-28 have the shape of **DT-22**: a built mechanism that contradicts a fixed rule of the ratified specification.
   - The `UNFIT` constants and F-3-16 are **DT-2**.
   - `ChordInfo.root` (`DUPLICATED`) is **DT-6**.
   - F-3-3, F-3-8, F-3-9, F-3-13 and F-3-20 are **DT-17** (specified behavior never coded).
   - F-3-21 has the shape of **DT-23** (a failure with no surfacing), but in product code rather than in a measurement tool, which DT-23's wording does not reach.
   - F-3-12 also touches **DT-8**: a content-score gap is used as a key confidence.
   - No catalog type names an intermediate scoring quantity that crosses a layer boundary to consumers (L2-S45). I propose that as a candidate new type for whoever keeps the catalog. This run's authority does not reach the catalog, so it is not entered.
   - F-3-23 to F-3-26 are **DT-21** (a tag naming the wrong layer). The mixed `NotationRecord` and `RecordSegment` types, which carry L0, L2 and L3 facts together, are the co-location half of **DT-19**.
7. **Principle 6, observed outside the batch.** The production producer loads the embedded tables twice: once for the vocabulary (`jointnotationproducer.cpp:41`) and once inside `FittedAdapter::loadEmbedded` (`:49`). It is recorded only in the consumers column of `jointadapter.h:67`. The producer is not a row of this batch, so it is noted here and has no finding.
8. **A stale comment met while reading, not contradicted.** `jointweights.h:35-37` says the weights "are applied at the factor call sites in the decoder (a later commit)". They are applied now, so "a later commit" is stale, but the code does not contradict the claim. No finding.
9. **Things the self-check would send to an open-items row** (this run writes none):
   - F-3-1, F-3-2, F-3-4, F-3-12, F-3-15, F-3-21 and F-3-28, as the findings with production effect;
   - items 1, 2 and 4 above, as corrections or rulings on this run's own table.

## 7. The findings in brief (full text in `findings.csv`)

- **F-3-1** DISAGREEMENT CODE-WRONG: comments that call the decoder, adapter and tables DORMANT, or call segmentContentScore a diagnostic, although all of them are on the in-app record path.
- **F-3-2** DISAGREEMENT CODE-WRONG: the file's declared-mode tag is read into the prior, against L2-S17. In the production tables the signature prior leans only when a mode is declared.
- **F-3-3** ABSENT: the lean at notated signature changes is missing.
- **F-3-4** DISAGREEMENT CODE-WRONG: candidates are refused unless their root is sounding (ROOT-PRESENT), against L2-S10.
- **F-3-5** DISAGREEMENT CODE-WRONG: admission rules that no ruling names: segCap 4, MEMBER-OVERLAP, FIT, the top-6 key prune and the signature-major keep (L2-S2, L2-S7).
- **F-3-6** DISAGREEMENT CODE-WRONG: 24 unspelled keys instead of 42 spelled tonics (L2-S6).
- **F-3-7** DISAGREEMENT CODE-WRONG: chord membership is unspelled (L2-S10, L2-S32).
- **F-3-8** ABSENT: no assignments or elaboration relations.
- **F-3-9** ABSENT: the figure is never decided (the vocabulary is inversion-free).
- **F-3-10** DISAGREEMENT CODE-WRONG: the Roman numeral's figure comes from the first event's bass by a fixed rule (L2-S28).
- **F-3-11** DISAGREEMENT CODE-WRONG: identical adjacent spans are admitted (L2-S14).
- **F-3-12** DISAGREEMENT CODE-WRONG: partial candidate scores are published and used by consumers as confidences (L2-S45).
- **F-3-13** ABSENT: no masses, marginals, boundary rivals, whole readings, cut-off or tie flag.
- **F-3-14** DISAGREEMENT CODE-WRONG: the decoder's output carries the root pitch class (L2-S27).
- **F-3-15** DISAGREEMENT CODE-WRONG: a cadence-cue term, computed inside L2 and on in production (L2-S37, L2-S47, S-46).
- **F-3-16** DISAGREEMENT CODE-WRONG: hand-set floors inside the terms (L2-S38).
- **F-3-17** DISAGREEMENT BOTH-RIGHT-DIFFERENTLY: the key transition uses the counted table that is a candidate under OQ-L2-3, where L2-S34 (i) names a published tonal space.
- **F-3-18** DISAGREEMENT CODE-WRONG: an entry term instead of a progression across a key change.
- **F-3-19** DISAGREEMENT CODE-WRONG: the vocabulary is drawn from the tables, and the three augmented sixths are collapsed into one class (L2-S4).
- **F-3-20** ABSENT: silences are covered by no segment (L2-S44).
- **F-3-21** ABSENT: a failed decode is published as an empty record with no reason.
- **F-3-22** DISAGREEMENT CODE-WRONG: the bass term reads the lowest onsetting note rather than the lowest sounding pitch (L2-S28).
- **F-3-23** TAG: the three rows moved from portion 1 answer to L1. Their tag check is `WRONG:L1` as §3 prescribes, their verdict `-`.
- **F-3-24** TAG: mixed rows whose code answers to L2 alone.
- **F-3-25** TAG: rows that answer to L3.
- **F-3-26** TAG: input echoes that answer to L0.
- **F-3-27** TAG: the corpus loader's includes and declaration answer to measurement.
- **F-3-28** DISAGREEMENT CODE-WRONG: two-level applied chains are unmappable, so V7/IV/III is inadmissible (L2-S5, L2-S3).

The four `UNCLEAR` rows (`DecodeResult.stem`, `totalScore`, `nEvents`, `complete`) are unclear only because the batch tool's `--joint-inference` branch lies under `tools/`, which §2 bars. Reading that branch would settle them.

## 8. Act 7's blobs, checked before this report

| Path | `git hash-object` | Instruction's blob | Match |
|---|---|---|---|
| `records/cowork/progress.md` | `6282307bc597b7634be30fe5d4a47b8bc7ac9762` | `6282307bc597b7634be30fe5d4a47b8bc7ac9762` | yes |
| `records/cowork/audit_portion2/withholding_settlement_batch2_2026_12_17.md` | `3e609aed07b4e092c15b56792f4bed9b3b15f225` | `3e609aed07b4e092c15b56792f4bed9b3b15f225` | yes |
| `records/cc/instructions/cc_instruction_audit_portion2_batch3_2026_12_17.md` | `6f77a9730f69efd60dd65b32b79429e3ba728b9e` | first check 3's blob, `6f77a9730f69efd60dd65b32b79429e3ba728b9e` | yes |

## 9. What did not happen

- No statement of the L2 specification was located in the code; that is run 9's job.
- No branch fire rate was counted.
- Nothing was built, tested or measured.
- No source file, test, golden, tool, specification or record was edited. `STATUS.md` was not updated.
- No open-items row and no decisions-register entry was written. `DEFECT_TYPES.md` was not edited, although §6 item 6 proposes a candidate type.
- No table was changed after the freeze.
- The three waiting records were not opened. Act 7 lands them after this report.
