# CC report — the audit's second pass over the second portion, run 9 of 9: batch 8 (the region and section folders, 257 rows) reviewed against the ten REVIEW types, 2026-12-18

Instruction: `records/cc/instructions/cc_instruction_audit_pass2_portion2_run9_2026_12_18.md`. Model: Claude Code on Opus
(`claude-opus-5-5`). No subagent was used; every hit, reading and disposition was written by this session. The pass is
not blind: it read the catalog, the blind pass's tables, the adjudication, run 1 and runs 2 to 8's hits and reports.

## 1. Start

- Start time: `2026-12-18T13:07:14+01:00` (from `date -Iseconds` at the first command).
- Python version: `Python 3.14.3` (from `python --version`).

## 2. The first checks (§2), each with its result

1. The banner records a fresh reader's check (RECORDED, 2026-12-18) and the rules added after runs 2, 3, 5 and 7. **Pass.**
2. `git rev-parse HEAD` and `git rev-parse origin/master` both gave `951c49d63a8780fde7ff7bb5e0a18d82ba2664cd`;
   `git remote -v` showed the push URL of `upstream` as `disabled`. **Pass.**
3. `python tools/audit/size_cap_check.py` printed `records/cowork/progress.md: 7147 bytes, cap 10000: within the cap` and
   `SIZE CAPS: PASS`, exit 0; `python tools/audit/upstream_push_disabled_check.py` printed `DISABLED: every pushurl of the
   remote "upstream" is "disabled".`, exit 0. **Pass.**
4. `git hash-object -w` on this instruction gave `3b64f5fed03def3c7dbea121f49ef447dae5e908` (git warned that LF will be
   replaced by CRLF in the working copy). **Recorded.**
5. `git hash-object`, one call per path, gave `e6c53d17b2cb4b7d97c1959b770c17b56e7a6f0b` (`progress.md`),
   `632493750ed05b65856406719ca159b7f93277ce` (the rulings log) and `e14b28b7ab981dbf19fe5a7444e401e2b226b290` (the
   plan in force), as the table says. `tools/audit/changed_paths.py` listed the three as modified and the instruction as
   untracked. **Pass.**
6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` listed nothing; both `git ls-files` calls on
   `tools/audit/specaudit/pass2_portion2/run9/` listed nothing (git warned it could not open the folder). **Pass.**
7. The check script on an empty scratchpad folder printed `missing table catalog.csv in …` and exited 2. **Pass.**

No STOP fired. A hook refused one `git status` (register entry D-253); `changed_paths.py` was used instead.

## 3. The commits

- **The landing commit (act 1):** `eefd5ca591a11d6f51562b01b7dca23e84efa731`, exactly the four paths of check 5, each staged
  by its own path (`git diff --cached --stat` showed those four and no other; `changed_paths.py --commit` lists `A` for the
  instruction and `M` for the other three). Pushed; refs agreed.
- **The freeze commit (act 5):** `8488a5a29e8409b41869cd239c8fb31bccd8f280`, exactly the three tables in
  `tools/audit/specaudit/pass2_portion2/run9/` (`git diff --cached --name-status` and `changed_paths.py --commit` show three
  `A` lines). Pushed; refs agreed.

## 4. The check script's last line, verbatim

```
p2 pass2 run 9: catalogue 10 of 27, rows 257 of 257, hits 43 (new 31), patterns 0, remainder 0, disagreements 2, problems 0
```

It exited 0 on its first run over the finished tables and printed the same line when run again at the freeze commit.

## 5. Per REVIEW type

The batch's families, from the blind pass's `COUNT verdict` lines (its report §4): 38 premise rows, 104 constants, 99
derived facts (three routed to measurement, verdict `-`), 16 code rows. As in runs 3 to 8, a type is answered by family
only where its shape cannot occur in a row's family: DT-1 concerns premise rows, DT-2 constants, and DT-6 cannot occur in
a constant. The three routed rows were reviewed with the rest.

| Type | Read at the code | Answered by family | Hits | New | Covered |
|---|---|---|---|---|---|
| DT-1 | 38 (premise) | 219 | 0 | 0 | 0 |
| DT-2 | 104 (constants) | 153 | 7 | 7 | 0 |
| DT-6 | 153 (derived, code, premise) | 104 | 2 | 1 | 1 |
| DT-8 | 257 | 0 | 2 | 2 | 0 |
| DT-9 | 257 | 0 | 3 | 2 | 1 |
| DT-10 | 257 | 0 | 2 | 2 | 0 |
| DT-17 | 257 | 0 | 0 | 0 | 0 |
| DT-19 | 257 | 0 | 1 | 1 | 0 |
| DT-21 | 257 | 0 | 6 | 4 | 2 |
| DT-22 | 257 | 0 | 4 | 1 | 3 |

**Instances of run 1's MECHANICAL types met in review** (no `catalog.csv` line; the check allows them):

| Type | Hits | New | Covered |
|---|---|---|---|
| DT-12 | 3 (H-9-28 to H-9-30) | 3 | 0 |
| DT-26 | 2 (H-9-31, H-9-32) | 2 | 0 |
| DT-27 | 11 (H-9-33 to H-9-43) | 6 | 5 (F-8-14, F-8-7, F-8-9, F-8-10, F-9-29) |

**How the covered hits were matched**, as in runs 2 to 8: each finding of batch 8 that states an instance of a catalog
type is written as a hit covered by it, on the first row in `verdicts.csv` order that names it, with its other places in
`where`. Eleven of batch 8's 14 findings are written: F-8-1 (H-9-12), F-8-2 (H-9-24), F-8-4 (H-9-8), F-8-5 (H-9-22),
F-8-6 (H-9-23), F-8-7 (H-9-34), F-8-9 (H-9-35), F-8-10 (H-9-36), F-8-12 (H-9-25), F-8-13 (H-9-26), F-8-14 (H-9-33). The
other three are run 1's hits (§9). Batch 9's findings have no rows; where one states an instance in a batch-8 file and no
earlier run wrote it, it is written here (F-9-29, H-9-37) or named beside a batch-8 finding (F-9-26, F-9-35). Where an
earlier run already wrote another batch's finding with places in these files, it is not written again (§9), as run 8 did.

**Production reach, checked at the code.** The arms rest on the settle table and, where it fails, on a trace (rule 8):

- The table has **no unit in `sectionrecordadapter.cpp`**. Traced: `analyzeSectionFromRecord` is called by the three
  bridges on the record arm (`notationcomposingbridge.cpp:1502`, `notationimplodebridge.cpp:1426`, `notationtuningbridge.cpp:783`)
  and `regionFromRecordSegment` also by the note seam (`notationcomposingbridge.cpp:600`), so every unit of the file is live.
- `applyTonicPriorToSparseChord`, `diatonicTriadShapeForDegree` and `distinctPitchClassCount` (sparsechordrefinement) are
  settled live through the notation pass-through `notationcomposingbridgehelpers.cpp:114`, which nothing calls. Traced,
  all three are reached only from `analyzeRegions` or exempt units: legacy-only.
- `diatonicDegreeForRootPc` is settled live through the same uncalled pass-through, but it is live anyway: the implode
  pivot block (`notationimplodebridge.cpp:1035`) and `detectPivotChords` (`sectioncadencedetection.cpp:242`, `:251`), run
  by `emitHarmonicAnnotations` (`notationcomposingbridge.cpp:1111`).
- `JkdTemplate` is settled live by a file-scope witness; rule 8 makes `jointkeydecision.*` legacy-only.
- The table has no unit for the static registration `s_registerSectionParams` (`sectionanalyzer.cpp:69`); it runs at static
  initialization, so H-9-23 takes `live`.

## 6. Every NEW hit, with its proposed class

| Hit | Type | Row or place | What | Arm | Class |
|---|---|---|---|---|---|
| H-9-1 | DT-2 | `sectionrecordadapter.cpp:70` | `kAssertiveKeyExposureGap` rate-matched to the hand-set legacy 0.8 bar, no held-out data, "not a fit": UNFIT. | live | 1 |
| H-9-2 | DT-2 | `sectionrecordadapter.cpp:80` | `kTentativeKeyExposureGap` rate-matched to the hand-set legacy 0.5 bar: UNFIT. | live | 1 |
| H-9-3 | DT-2 | `regionanalyzer.cpp:67` | The legacy region path's hand-set thresholds (Pass 2 minimum, Pass 2b cap, coalescing, fallback 0.5, sparse cut). | legacy-only | 6 |
| H-9-4 | DT-2 | `cadencekeyanchor.cpp:115` | The cadence-vote weights, swept by hand on one corpus. | legacy-only | 6 |
| H-9-5 | DT-2 | `localmodulationdetector.cpp:47` | The establishment length 5 and pitch tolerance 2, provisional. | legacy-only | 6 |
| H-9-6 | DT-2 | `jointkeydecision.h:142` to `:149` | The joint key decision's eight soft weights and rank decay, provisional. | legacy-only | 6 |
| H-9-7 | DT-2 | `sectionanalyzer.cpp:84` | The legacy exposure bars 0.5 and 0.8 and the annotate bar 0.8, never fitted. | legacy-only | 6 |
| H-9-9 | DT-6 | `sparsechordrefinement.cpp:92` | `distinctPitchClassCount` written twice line for line, and inline four more times. | legacy-only | 6 |
| H-9-10 | DT-8 | `sectionanalyzer.cpp:809` | `KeyArea::confidence` holds a [0,1] sigmoid or a nats gap by arm. | live | 1 |
| H-9-11 | DT-8 | `harmonicrhythm.h:119` | `keyConfidence`, documented as the sequence margin, holds the emission sigmoid on the J-key path. | legacy-only | 6 |
| H-9-13 | DT-9 | `sectionrecordadapter.cpp:248` | The root taken for the bass when nothing is attacked at the first event; bass spelling unset; rivals have none. | live | 1 |
| H-9-14 | DT-9 | `sectionanalyzer.cpp:422` | The legacy gap inference takes the root for the bass pitch class, the spelling from the real bass. | legacy-only | 6 |
| H-9-15 | DT-10 | `regionanalyzer.cpp:411` | The 0.5 re-key fallback "cannot expose a key", but it lands on the tentative bar. | legacy-only | 6 |
| H-9-16 | DT-10 | `cadencekeyanchor.h:156` | The Picardy correction "never flips a true major"; one minor cadence to the tonic flips it. | legacy-only | 6 |
| H-9-17 | DT-19 | `sectionrecordadapter.cpp:40` | The L2 record adapter includes and calls L3's key-area grouping. | live | 1 |
| H-9-18 | DT-21 | `sectionrecordadapter.cpp:183` and 8 rows | Tag: the chord-symbol read-off (spelled root, bass): ADD:L3. | live | APPARATUS |
| H-9-19 | DT-21 | `sectionrecordadapter.cpp:70` and 6 rows | Tag: the exposure gate and the signature read-off: ADD:L3. | live | APPARATUS |
| H-9-20 | DT-21 | `sectionrecordadapter.cpp:40` and 2 rows | Tag: includes serving the key-area grouping: ADD:L3. | live | APPARATUS |
| H-9-21 | DT-21 | `sparsechordrefinement.h:36` and 7 rows | Tag: `diatonicDegreeForRootPc` serving the pivot labels: ADD:L3. | live | APPARATUS |
| H-9-27 | DT-22 | `regionanalyzer.cpp:421`, `jointkeydecision.cpp:266` | The J-key path reads the declared mode tag and weights it 1.0, against L2-S17. | legacy-only | 6 |
| H-9-28 | DT-12 | `tools/param_manifest.json:405` | The manifest's row for `kAnnotateKeyConfidenceThreshold`: stale line, readers that do not read it, "production". | legacy-only | APPARATUS |
| H-9-29 | DT-12 | `cadencekeyanchor.h:34`, `sectionanalyzer.cpp:25` | `detectCadences` placed in `sectionanalyzer.cpp`; it was lifted into `sectioncadencedetection.cpp`. | legacy-only | 6 |
| H-9-30 | DT-12 | `sectionrecordadapter.h:76` | "CSV row 37", a reference naming no file. | live | 1 |
| H-9-31 | DT-26 | `harmonicrhythm.h:117` | "has NO consumer"; the batch tool's diagnostics read both fields. | legacy-only | 6 |
| H-9-32 | DT-26 | `regionanalyzer.cpp:847` | "batch leaves it at -1"; the batch tool sets 1. | legacy-only | 6 |
| H-9-38 | DT-27 | `jointkeydecision.h:212`, `regionanalyzer.cpp:52`, `:378` and more | The J-key wiring and the legacy pipeline it changes called production. | legacy-only | 6 |
| H-9-39 | DT-27 | `jointkeydecision.h:206`, `regionanalyzer.cpp:1481` | The wiring said to re-emit the chord; it changes the key only. | legacy-only | 6 |
| H-9-40 | DT-27 | `harmonicrhythm.h:117` | "the live analyzeRegions key path". | legacy-only | 6 |
| H-9-41 | DT-27 | `harmonicrhythm.h:71` | `HarmonicRegion` said to be produced by `analyzeHarmonicRhythm` and read by the chord-track population. | live | 1 |
| H-9-42 | DT-27 | `sectionanalyzer.h:26`, `:56`, `sectionanalyzer.cpp:192` | `analyzeSection` called the canonical entry point of the pipeline. | legacy-only | 6 |
| H-9-43 | DT-27 | `verdicts.csv:81` | The blind pass's consumers cell files `detectPivotChords`'s reads under legacy. | live | APPARATUS |

Classes follow the adjudication and runs 1 to 8:

- class 1 for an instance on live code;
- class 6 for an instance on the legacy arm or on code no production path reaches (groups C1 and C2);
- APPARATUS for a tag route (run 5's H-5-9 precedent), a manifest row, and a cell of the blind pass's table.

H-9-1 and H-9-2 sit on the record arm's exposure gates, which F-8-1 (class 1) already says should not gate a content-score
gap at all; their fix moves with F-8-1's.

## 7. Verdict disagreements

| Row | Blind pass | This pass | Type | Hit |
|---|---|---|---|---|
| `sectionrecordadapter.cpp:70:literals:1` (`kAssertiveKeyExposureGap`) | ESTABLISHED | UNFIT | DT-2 | H-9-1 |
| `sectionrecordadapter.cpp:80:literals:1` (`kTentativeKeyExposureGap`) | ESTABLISHED | UNFIT | DT-2 | H-9-2 |

**2 disagreements over 257 rows** (the check script's count line). Both are one reading. The blind pass gave ESTABLISHED
on a citation it did not open (`tools/notation_seams/exposure_constants.json`, its reason says "cited, not opened").
Opened now, the artifact holds the values verbatim. Its selection rule (`:8`) picks the gap whose duration-weighted
firing rate over 327 legacy regions matches a legacy bar's, with no held-out data. The matched bars, 0.8 and 0.5, are set
by hand: the manifest lists the 0.8 as still to be fitted with no license (`tools/param_manifest.json:408`), and has no row
for the 0.5. The comments at `sectionrecordadapter.cpp:66` and `:78` say the values are "NOT a fit". A value matched to an
unestablished bar is DT-2's "tuned-against-a-broken-instrument", and nothing else fixes it. This is the reading run 4 gave
`kAlpha` and the key-prune size (H-4-1, H-4-13).

**No other hit changes a verdict.**

- The DEAD constants under H-9-3 to H-9-7 have no production reader, which this run confirmed.
- The copy H-9-9 follows the ruling of 2026-12-16, 20:39.
- H-9-13's row (`:248`) stays FACT: the condition tests whether the list is empty. The defect is in the fallback at `:252`.
- The comment and tag hits change no word.

**The pass's verdict disagreements over all 2,643 rows: 19.** By run, read from the committed `disagreements.csv`: run 1, 4;
run 2, 0; run 3, 2; run 4, 11; runs 5 to 8, 0 each; run 9, 2. Runs 1 to 8 were read with `git show HEAD:<path>` piped
into `python -c`, and run 9 from this run's table.

## 8. Tag disagreements, counted apart

**The adjudication's §4, item 3 (ADD:L3), four hits covering 27 rows**, one per mechanism:

- H-9-18, the chord-symbol read-off, 9 rows: `sectionrecordadapter.cpp:183`, `:194`, `:208`, `:38`, `:45`, `:235`, `:242`,
  `:248`, `:253`.
- H-9-19, the exposure gate and the signature read-off, 7 rows: `:70`, `:80`, `:272`, and at `:302` the three branches
  and the literal.
- H-9-20, the key-area grouping's includes, 3 rows: `sectionrecordadapter.cpp:40`, `sectionanalyzer.cpp:30`, `:55`.
- H-9-21, `diatonicDegreeForRootPc` and the rows that serve it, 8 rows: `sparsechordrefinement.h:36`, `:42`,
  `sparsechordrefinement.cpp:23`, `:28`, `:109`, `:112`, and the branch and literal at `:115`.

H-9-19 follows the adjudication's §3, which routes "exposure gates" to L3. F-1-14 and F-1-15, the TAG findings on the fields
these rows set, call those fields write-back instead. The two routes disagree; ADD keeps the rows in L2 either way, which
H-9-1 and H-9-2 need.

**Other tag disagreements: none.** The two tag findings agree with the code, written as agreements: H-9-22 (F-8-5) and
H-9-23 (F-8-6). No routed row is brought back. The blind pass's report §7.7 noted that `tag_table.csv` tags the record
adapter "mixed L0,L3" and the unit table tags its units L2. H-9-18 to H-9-20 answer that point row by row.

## 9. Run-1 hits left out as repeats, and other repeats

**Run 1**, none implying a verdict change:

- H-1-4 (DT-3, the chord templates; `jointkeydecision.cpp:73`).
- H-1-5 (DT-3, the numeral map; `sectionrecordadapter.cpp:96`).
- H-1-7 (DT-3, the 0.8 bar stored twice; the §4, item 5 filing).
- H-1-8 (DT-4, `applyTonicPriorToSparseChord`'s overwrite; covers F-8-13). Run 1 gave it `live` by the table; traced now
  (H-9-26), the function is legacy-only.
- H-1-9 (DT-4, the sparse refinements' quality and degree writes).
- H-1-10 (DT-4, the key stabilization; `sectionanalyzer.cpp:146-147`).
- H-1-12 (DT-5, the augmented sixth shown as Major; covers **F-8-3**, which is therefore not written again).
- H-1-19 (DT-12, `sectionanalyzer.h:84`).
- H-1-20 (DT-12, `regionanalyzer.cpp:536`, `:817`).
- H-1-21 (DT-12, `jointkeydecision.cpp:69`).
- H-1-26 (DT-16, metric strength re-read; `regionanalyzer.cpp:982`, `:1170`, `:1365`).
- H-1-28 (DT-16, `regionanalyzer.cpp:422`).
- H-1-29 (DT-26, covers **F-8-8**).
- H-1-38 (DT-27, covers **F-8-11**).
- H-1-40 (DT-27, the region analyzer's reach-back-off configuration called production). It misses one place of its own
  mechanism: `regionanalyzer.h:180-181` ("production whole-score build").
- H-1-42 (DT-27, `sectionanalyzer.h:69`, `:71`; the blind pass's point on `:67-73`).

**Runs 2 to 8, hits whose places lie in these files, not written again:**

- Run 2: H-2-2, H-2-3, H-2-4, H-2-6, H-2-7, H-2-8, H-2-19 and H-2-20 (F-1-3, F-1-4, F-1-5, F-1-7, F-1-10, F-1-13,
  F-1-17), H-2-39 and H-2-57. H-2-4 also states F-9-25, and H-2-19 also states F-9-38.
- Run 3: H-3-11, H-3-15.
- Run 4: H-4-17, H-4-34, H-4-35 and H-4-50. H-4-50 states that the adapter's "sounding" bass is the lowest attacked note,
  which the adapter's own comments at `sectionrecordadapter.cpp:192` and `:244-245` repeat.
- Run 5: H-5-3.
- Run 6: H-6-46.
- Run 7: H-7-8, H-7-13, H-7-14, H-7-28, H-7-29, H-7-43.
- Run 8: H-8-6, H-8-8, H-8-13, H-8-32, H-8-38, H-8-39.

Run 2's H-2-10, H-2-13 and H-2-16 wrote batch 8's F-8-4, F-8-7 and F-8-14 on batch-1 rows. This run writes them again on
their batch-8 rows (H-9-8, H-9-34, H-9-33), as run 8 did with its own findings.

## 10. The owed items, and what was found

- **The adjudication's §4, item 3:** §8 above. There are four hits covering 27 rows. Two of the blind pass's named points
  are answered: its report §7.6 (`sectionrecordadapter.cpp:40`, H-9-20 and the DT-19 hit H-9-17) and §7.7 (the record
  adapter's rows, H-9-18 and H-9-19).
- **The §4, item 5 filing** (the blind pass's report §7):
  - The comments wrongly describing legacy code as live:
    - `regionanalyzer.h:81-84` and `:96`: H-1-40. Its `:180-181` is a missed place of H-1-40 (§9).
    - `jointkeydecision.h:212-213`: H-9-38.
    - `harmonicrhythm.h:116-117`: H-9-40.
    - `sectionanalyzer.h:67-73`: H-1-42.
    - Met besides: H-9-39, H-9-41, H-9-42.
  - The function copied verbatim between two files: H-9-9.
  - The 0.8 threshold stored as two constants: run 1's H-1-7.
  - `kJkdTemplates` said to equal a Python tool's table: run 1's H-1-4 and H-1-21.
  - The consumers cell partly wrong (`sparsechordrefinement.cpp:109`): H-9-43.
  - The hand-typed measurement values (its point 4): DT-11 is NOT-APPLICABLE in run 1's catalog, so these are not in the
    table:
    - `sectionrecordadapter.cpp:65`, `:76`;
    - `cadencekeyanchor.cpp:114`;
    - `localmodulationdetector.cpp:40-41`;
    - `jointkeydecision.h:43-49`;
    - `regionanalyzer.h:144`.

    `exposure_constants.json` was opened for H-9-1 and holds the two gap values verbatim.
  - The fields with no reader (its point 5): no DT-5 hit. The `ChordTemporalExtensions` fields are carried, legacy, and
    stated by F-1-9 and F-8-14.
  - Its point 10: `applyTonicPriorToSparseChord`'s overwrite is H-1-8; the declared-mode hint is H-9-27.
  - Missed comment findings filed besides:
    - DT-27: H-9-37 (F-9-29).
    - DT-12: H-9-28 to H-9-30.
    - DT-26: H-9-31, H-9-32.
    - DT-10: H-9-15, H-9-16.

## 11. New problem types proposed

No new type. **Run 1's "divergent redundant fields"** gains instances, filed under DT-9, the catalog type nearest:

- H-9-13 (live): the record adapter's bass pitch class falls back to the root while the bass spelling stays unset, and the
  rivals carry a bass pitch class with no spelling. Run 7 left these for this run.
- H-9-14 (legacy): the gap inference.

`DEFECT_TYPES.md` is not edited.

## 12. What would go to open-items rows

This run writes no row. These are the matters a row would carry:

1. **Class 1, live:**
   - H-9-1 and H-9-2: the exposure gaps, UNFIT; they fall with F-8-1's fix.
   - H-9-13: the bass fallback.
   - H-9-10: `KeyArea::confidence` on two scales.
   - H-9-17: the adapter calling L3's grouping; a move, no behavior change.
   - H-9-30 and H-9-41: comments.
2. **Class 6, no fix while the legacy arm stands:** every other NEW hit but the apparatus ones.
3. **The audit's apparatus:**
   - The tag routes H-9-18 to H-9-21, and the disagreement between the adjudication's §3 and F-1-14 and F-1-15 on where
     the exposure gate belongs (§8).
   - H-9-28 (the manifest row).
   - H-9-43 (the blind pass's cell).
   - The settle-table gaps of §5.
   - `tools/param_manifest.json:22` still defines production as the legacy competition at `regionanalyzer.cpp` (runs 7 and 8
     noted it).
4. **For P4's counts (DT-7, read at the code):**
   - The J-key wiring never runs in production, and the joint re-key's 0.5 fallback only under it.
   - The Picardy flip (`cadencekeyanchor.cpp:178`).
   - `analyzeRegions`' Pass 1 sparse retry (`regionanalyzer.cpp:1075`).
   - `keyAxisGap`'s null-gap branch, which its comment measured at 0 segments.
5. **Met outside this batch's files.** Run 9 is the last run, so these go to the Cowork side:
   - `notationimplodebridge.cpp:119` compares the record arm's nats gap with the [0,1] mode-name setting; its comment
     (`:101-106`) says the comparison is inert there, since every record-arm mode is Ionian or Aeolian.
   - `collectionMask` (`analysisutils.h:96-115`) gives the minor collection as natural minor plus the raised seventh only,
     where L2-S21 keeps the raised sixth too. It is read here only by legacy code.
   - `hasAssertiveKeyConfidence`'s comment (`sectioncadencedetection.cpp:52-55`) calls the 0.8 sigmoid gate the sigmoid's
     "production role"; its one caller is legacy.

## 13. The self-check (act 6)

Done after the freeze commit. I re-read `docs/rules/self_check.md` and the committed tables. `changed_paths.py --commit`
on the freeze lists exactly the three tables, and the check script, run at the freeze, printed the same count line. I also
re-read the claims of the NEW hits at the code. **No table was changed.**

1. **Rule 3, kept with these departures.**
   - The shell ran `date -Iseconds` and `python --version` for §1, and `mkdir -p` for check 7's folder. It ran `tail -1`
     on the piped output of the check script's run at the freeze.
   - The committed findings of batches 1 to 9 and the hits of runs 2 to 8 were written by `git show <ref>:<path>` into
     files in the scratchpad. `python -I` then read those copies, read-only, with a script in the scratchpad (`fb8.py`) and
     with `python -c`. This is the reading rule 3 allows, done through a scratchpad copy rather than a pipe; no working-tree
     file was read by the shell.
   - The tables were written by a scratchpad script (`gen_run9.py`) given the output folder as its argument.
   - The hooks refused a `git status`, a `wc` on repository files, and a `python -c` whose code named a repository path.
     The refused calls returned nothing.
2. **Judgments a reader may weigh differently.**
   - H-9-1 and H-9-2 turn on whether a rate-match to an unfitted bar establishes a value. I read it as not, with run 4's
     precedent and the comments' own "NOT a fit".
   - H-9-19 follows the adjudication's §3 over F-1-14 and F-1-15 (§8).
   - H-9-23 takes `live` from the static registration that runs in every build, though what it registers is read only on
     the legacy arm.
   - H-9-17 is DT-19 by the blind pass's own suggestion, though no L3 fact reaches L2's decision.
   - H-9-29 takes its arm from its first place (legacy-only), though its second place is a live file's header.
3. **Judged not hits, and why.**
   - `jointkeydecision.h:57-59` gives the coupled core as "the measured ~13.5%". That figure is the founding instance of
     DT-9 in the catalog. As a statement of where the coupling term is added it is a structural count and true, so no hit
     was written.
   - `regionanalyzer.cpp:383-385` claims the J-key input stream reproduces the batch tool's `--dump-joint-key` construction
     byte for byte. The batch side (`batch_analyze.cpp:1076-1127`) builds from its own region struct; the two were not
     compared field by field. **Not established.**
   - `sectionanalyzer.cpp:80-81` says no consumer compares a nats gap to a [0,1] literal. It holds for literals; the one
     setting that is compared is in §12, point 5.
   - The insulation claims at `regionanalyzer.cpp:906-908` (the retry is a no-op wherever Pass 1 yields regions) and
     `jointkeydecision.h:68-72` (the production echo is never read) hold at the code.
   - `harmonicrhythm.h:90`'s "confidence contract" resolves to `cowork_confidence_contract.md`.
4. **"One plain sentence" not kept.** Rule 8 asks a traced arm to be said, so every text ends with an "Arm:" sentence,
   and several carry two sentences of substance.
5. **Checked and found in order.**
   - No source file, test, golden, specification, catalog or record was edited; `git ls-files -m -- src/` and `-o` list
     nothing.
   - The repository changes are the four landing records, the three frozen tables and this report.
   - The tables carry no measured value of the analysis. H-9-1 names the pool size, 327, and the bars, read from the
     artifact.
   - A Grep of the three tables for common British forms found none.

## 14. Files read, departures from §2, and the conditions of the session

- **Read as §2 lists:**
  - `CLAUDE.md` (loaded by the harness) and `STATUS.md`.
  - The instruction, `docs/rules/bash_rules.md` and `docs/rules/self_check.md`, before act 3.
  - `cowork_audit_protocol.md` lines 1-176, `DEFECT_TYPES.md` whole, and `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2.
  - `cowork_spec_code_audit_adjudication_method.md` §2 to §5.
  - Run 1's `catalog.csv`, `hits.csv` and report.
  - The blind pass for batch 8: `verdicts.csv` whole (257 rows), `findings.csv` and its report.
  - The other batches' findings, by a scratchpad script over committed copies.
  - The adjudication `.md` whole and its batch-8 lines of the `.csv`.
  - The rulings log's entries of 2026-12-16, 13:07 (both) and 20:39, of 2026-12-17, 22:49 and 22:52, and of
    2026-12-18, 12:04.
  - `portion2_rows.csv` at the batch's rows.
  - `settle_reading_c.csv` at the batch's files.
  - `tools/param_manifest.json` at lines 1-30 and 400-411, and by Grep.
  - `tools/batch_analyze.cpp` at lines 585-604 and 1060-1129, and by Grep.
  - The 15 batch files whole.
- **Read beyond §2:**
  - Run 8's three tables and report; runs 2, 4, 5 and 7's reports at the passages naming these files; runs 2 to 8's hits
    (by script); run 4's H-4-1 and H-4-13; run 7's H-7-8 and H-7-40.
  - `tools/notation_seams/exposure_constants.json`.
  - In `src/`:
    - `analysisutils.h` 91-115; `analyzed_section.h` 155-166;
    - `sectioncadencedetection.cpp` 20-59; `notationimplodebridge.cpp` 80-204; `jointfactadapter.cpp` 470-484;
    - and Greps over `src/` and `tools/batch_analyze.cpp` for the callers and readers each hit names.
- **Not read:**
  - The L2, L0/L1 and L3 specifications. The statements the hits cite (L2-S17, S27, S28, S40, S45, S47, S49; L3-S7) are
    relayed from the findings and the adjudication, which quote them.
  - `tag_table.csv`, `unit_tag_table.csv` and `outside_unit_tag_table.csv`. Every row carries its tag in the row list, and
    the blind pass's report quotes the two tables' disagreement.
  - The adjudication method's §1 and §6, `OPEN_ITEMS.md` and `DECISIONS.md` (no row, no decision).
- **The session's context, declared and not established (principles 18 and 24):** the harness loaded `CLAUDE.md` and the
  user's auto-memory index (`MEMORY.md`, one-line pointers) before the first tool call. No memory file was opened. One
  index line, `project_j_key_iii_wiring.md` ("wires joint key into production"), touches H-9-38. That hit rests on the
  code: the wiring is called only from `analyzeRegions`, settled exempt.

## 15. What did not happen

- No row outside batch 8 was reviewed. The matters of other files are recorded in §12 and not filed.
- No branch's fires were counted (P4 is a separate run). No build, test or measurement of the analysis was run.
- Nothing was changed but the landing records, the three tables and this report: no code, specification, catalog, tool,
  golden or other record. `STATUS.md` was not updated. No open-items row and no decisions-register entry was written.
- No table was changed after the freeze commit; the self-check's points stand here only.
- Nothing was decided or certified. Every class, tag reading and verdict in the tables is a proposal for the Cowork side.
  The portion's certification waits on P4's run and the user.
- The modified `tools/audit/claude_md_finer_archive.json` and the paths untracked at the start were left alone.
