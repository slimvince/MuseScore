# CC report — the audit's second pass over the second portion, run 6 of 9: batch 5 (the function folder) reviewed against the ten REVIEW types, 2026-12-18

Instruction: `records/cc/instructions/cc_instruction_audit_pass2_portion2_run6_2026_12_18.md`. Model: Claude Code on Opus
(`claude-opus-5-5`). No subagent was used; every hit, reading and disposition was written by this session. The pass is
not blind: it read the catalogue, the blind pass's tables, the adjudication and runs 1 to 5.

## 1. Start

- Start time: `2026-12-18T11:48:14+01:00` (from `date -Iseconds` at the first command).
- Python version: `Python 3.14.3` (from `python --version`).

## 2. The first checks (§2), each with its result

1. The banner records a fresh reader's check (RECORDED, 2026-12-18) and the rules added after runs 2, 3 and 5. **Pass.**
2. `git rev-parse HEAD` and `git rev-parse origin/master` both gave `92419953e400537c9056454cab8761ede2edec8a`;
   `git remote -v` showed the push URL of `upstream` as `disabled`. **Pass.**
3. `python tools/audit/size_cap_check.py` printed `records/cowork/progress.md: 6549 bytes, cap 10000: within the cap` and
   `SIZE CAPS: PASS`, exit 0; `python tools/audit/upstream_push_disabled_check.py` printed `DISABLED: every pushurl of the
   remote "upstream" is "disabled".`, exit 0. **Pass.**
4. `git hash-object -w` on this instruction gave `c99c6762e732b953b75acbe794332f9fd38441f6` (git warned that LF will be
   replaced by CRLF in the working copy). **Recorded.**
5. `git hash-object`, one call per path: `records/cowork/progress.md` gave `b6c369841b38d0cc76685214a62fe1cdc467cff7`, as
   the table says; the instruction gave check 4's blob. `tools/audit/changed_paths.py` listed `progress.md` modified and
   the instruction untracked. **Pass.**
6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` listed nothing; both `git ls-files` calls on
   `tools/audit/specaudit/pass2_portion2/run6/` listed nothing (the folder did not exist; git warned it could not open
   it). **Pass.**
7. The check script on an empty scratchpad folder printed `missing table catalog.csv in …` and exited 2. **Pass.**

No STOP fired.

## 3. The commits

- **The landing commit (act 1):** `fde6ffee02cf080e0466b0f1b91b744dd78933a7`, exactly the two paths of check 5, each
  staged by its own path (`git diff --cached --stat` showed those two and no other file). Pushed; refs agreed.
- **The freeze commit (act 5):** `9362d30444c244101e329a7655ba7e2d278043b3`, exactly the three tables in
  `tools/audit/specaudit/pass2_portion2/run6/` (`git diff --cached --name-status` showed three `A` lines). Pushed; refs
  agreed.

## 4. The check script's last line, verbatim

```
p2 pass2 run 6: catalogue 10 of 27, rows 367 of 367, hits 53 (new 30), patterns 0, remainder 0, disagreements 0, problems 0
```

It exited 0 on its first run. A British spelling was then found and corrected, and the script was run again: it exited
0 with the same line. It printed the same line when run again after the freeze commit.

## 5. Per REVIEW type

The batch's families, from the blind pass's `COUNT verdict` lines (its report §2): 141 premise rows, 66 constants, 99
derived facts, 61 code rows. As in runs 3 to 5, a type is answered by family only where its shape cannot occur in a
row's family: DT-1 concerns premise rows, DT-2 constants, and DT-6 cannot occur in a constant, which derives nothing.
The eight rows the blind pass sent to write-back were reviewed with the rest.

| Type | Read at the code | Answered by family | Hits | New | Covered |
|---|---|---|---|---|---|
| DT-1 | 141 (premise) | 226 | 0 | 0 | 0 |
| DT-2 | 66 (constants) | 301 | 3 | 2 | 1 |
| DT-6 | 301 (derived, code, premise) | 66 | 5 | 4 | 1 |
| DT-8 | 367 | 0 | 3 | 2 | 1 |
| DT-9 | 367 | 0 | 8 | 4 | 4 |
| DT-10 | 367 | 0 | 3 | 3 | 0 |
| DT-17 | 367 | 0 | 3 | 2 | 1 |
| DT-19 | 367 | 0 | 4 | 1 | 3 |
| DT-21 | 367 | 0 | 4 | 2 | 2 |
| DT-22 | 367 | 0 | 11 | 2 | 9 |

**Instances of run 1's MECHANICAL types met in review** (no `catalog.csv` line; the check allows them):

| Type | Hits | New | Covered |
|---|---|---|---|
| DT-3 | 3 (H-6-45, H-6-46, H-6-47) | 3 | 0 |
| DT-12 | 1 (H-6-48) | 1 | 0 |
| DT-27 | 5 (H-6-44, H-6-49 to H-6-52) | 4 | 1 (F-5-4) |

**How the covered hits were matched**, as in runs 2 to 5. Each finding of the blind pass that states an instance of a
catalogue type on a batch-5 row was written as a hit covered by it, on the first row in `verdicts.csv` order that names
it, with its other places in `where`. All 21 findings of batch 5 are written:

- DT-22: F-5-1, F-5-3, F-5-5, F-5-6, F-5-7, F-5-13, F-5-14, F-5-15 and F-5-20.
- DT-9: F-5-2, F-5-8, F-5-17 and F-5-19. F-5-19 follows run 3's precedent for F-2-17 (scores published as masses).
- DT-2: F-5-12. DT-8: F-5-16. DT-6: F-5-9. DT-17: F-5-18. DT-19: F-5-11 (the include of the L3 cadence header).
- F-5-10 three times: once as a DT-21 agreement, and twice as a DT-19 co-location, once per file.
- DT-21: F-5-21.
- DT-27: F-5-4, third part only (the labeler's claim to match the formatter). Its first two parts are run 1's H-1-30
  (§9).

The blind pass's own self-check owed four points, now filed:

- the DT-8 comparison at `functionresolver.cpp:468` (H-6-9);
- the 0.01 copy at `paramoverride.cpp:369` (H-6-45);
- `normPc` (H-6-5);
- `kUpper` and `kLower` to write-back (H-6-30).

Its unequal treatment of the six pick confidences is answered by H-6-1, whose places include them.

**Production reach, checked at the code.** Inside `src/`, the batch's dormant units are called only by other files of
the function folder and by tests: a Grep for `resolveCarriedReadings`, `tryOverride`, `modulationRecompute`,
`classifyRelationalLabel`, `emitAppliedLabel`, `labelTonicizations` and the three stream queries finds no other file. In
the batch tool they are reached only by three diagnostics, `--dump-l5`, `--dump-tonicization` and `--dump-fullspine`:

- `writeL5Json`, `batch_analyze.cpp:1254-1289`;
- `writeTonicizationJson`, `:1190-1213`;
- `runFullSpine`, `:3283`, `:3321` and `:3397`.

None of these lies in the joint diagnostics at `batch_analyze.cpp:5215-5243`, which return before them. So every
DEAD verdict of the dormant units holds. The legacy competition's constants are read only by units the settle table
gives `exempt` (`applyHarmonicFunction`, `applyStepBonusGuard`, the bonus functions), so their DEAD verdicts hold too.

## 6. Every NEW hit, with its proposed class

| Hit | Type | Row or place | What | Arm | Class |
|---|---|---|---|---|---|
| H-6-2 | DT-2 | `functionresolver.h:272` | The extension bound of 8 slices and the backstop of 4 rounds, set by hand, no fit record. | unreached | 6 |
| H-6-3 | DT-2 | `harmonicfunctionlayer.h:125` | kWSeq, kWDim, kWStepOut, the 0.01 slack and the 0.75 threshold set by hand; only kWStepIn has a fit record. | legacy-only | 6 |
| H-6-5 | DT-6 | `functionresolver.cpp:36` | `normPc` re-implements `normalizePc`. | unreached | 6 |
| H-6-6 | DT-6 | `functionresolver.h:123` | `FunctionSlice.chord` and `.chosen`: the chord carried twice, filled separately. | unreached | 6 |
| H-6-7 | DT-6 | `functionresolver.h:124` | `FunctionSlice.committed` and `.decision`: the commit carried twice, filled separately. | unreached | 6 |
| H-6-8 | DT-6 | `functionprogression.h:197` | The bonus arithmetic typed again; the copies drifted (half-diminished leading-tone chord). | legacy-only | 6 |
| H-6-9 | DT-8 | `functionresolver.cpp:468` | A plausibility margin against a bar built from a [0, 1] confidence. | unreached | 6 |
| H-6-10 | DT-8 | `functionresolver.h:176` | `functionConfidence` holds seeds, vote sums, scores and margins; `functionoutput` sums it as one margin. | unreached | 6 |
| H-6-16 | DT-9 | `functionresolver.cpp:251` | A cadence's tonic vote taken for any chord with that root, anywhere in the region (relative pair as key tonics). | unreached | 6 |
| H-6-17 | DT-9 | `functionresolver.cpp:203` | readingA's bass taken for the slice's bass; readings carry their own bass candidates. | unreached | 6 |
| H-6-18 | DT-9 | `functionrelationallabel.h:135` | The whole sounding mask taken for the chord's tones in the applied tests. | unreached | 6 |
| H-6-19 | DT-9 | `functionrelationallabel.cpp:194` | Failing every earlier label taken for borrowing from the parallel mode. | unreached | 6 |
| H-6-20 | DT-10 | `functionresolver.cpp:609` | The edge-only claim of the extending resolver, broken by region-wide cadence votes. | unreached | 6 |
| H-6-21 | DT-10 | `harmonicfunctionlayer.h:25`, `:49` | The single-winner-selection claim; the slice decoder selects too. | legacy-only | 6 |
| H-6-23 | DT-17 | `functionrelationallabel.cpp:123` | The augmented sixth "held uncertain" without spelling: no code holds it. | unreached | 6 |
| H-6-24 | DT-17 | `functionprogression.h:242` | The cadential-motion clause and the cadence-anchored fallback, promised for Step 2, never coded. | unreached | 6 |
| H-6-28 | DT-19 | `harmonicfunctionlayer.cpp:26` | The L2 competition's file also carries the fitter's override registration. | legacy-only | 6 |
| H-6-30 | DT-21 | `tonicizationlabeler.cpp:59` | Tag: `kUpper`, `kLower` and `makeResult` to write-back. | unreached | APPARATUS |
| H-6-31 | DT-21 | `harmonicfunctionlayer.cpp:26` | Tag: the `paramoverride.h` include to measurement. | legacy-only | APPARATUS |
| H-6-42 | DT-22 | `functionresolver.cpp:576` | A fourth context stop (a committed next slice) the header's three stops do not name. | unreached | 6 |
| H-6-43 | DT-22 | `harmonicfunctionlayer.h:135` | The legacy competition's three-reading cap, with no cut-off or withheld mass (L2-S42). | legacy-only | 6 |
| H-6-45 | DT-3 | `harmonicfunctionlayer.h:129` | The 0.01 slack typed three times. | legacy-only | 6 |
| H-6-46 | DT-3 | `functionrelationallabel.cpp:159` | The major key's triad qualities typed beside their derivation. | unreached | 6 |
| H-6-47 | DT-3 | `tonicizationlabeler.cpp:59` | The numeral tables typed four times (three in the formatter). | unreached | 6 |
| H-6-48 | DT-12 | `tools/param_manifest.json:310` and seven more | Stale `site` anchors into this batch's rows. | legacy-only | APPARATUS |
| H-6-49 | DT-27 | `functionprogression.h:71`, `:220` | `isMetricallyStrong` said to mirror `phraseboundaryview`'s rule; it does not. | unreached | 6 |
| H-6-50 | DT-27 | `harmonicfunctionlayer.h:120`, `:313`, `.cpp:230`, `:233` | The legacy competition's values and call site called production. | legacy-only | 6 |
| H-6-51 | DT-27 | `functionrelationallabel.h:39` | "One formatter for every numeral string"; the labeler builds its own. | unreached | 6 |
| H-6-52 | DT-27 | `tonicizationlabeler.h:97` | `keySignatureFifths` called the notated signature; writers pass the resolved key's fifths. | unreached | 6 |
| H-6-53 | DT-10 | `harmonicfunctionlayer.h:111`, `.cpp:38` | "The loader is the only writer"; the batch tool writes two constants per preset. | legacy-only | 6 |

Classes follow the adjudication and runs 1 to 5:

- class 6 for an instance on the legacy arm or on code no production path reaches (groups C1 and C2);
- APPARATUS for the two tag routes and for the manifest's anchors, a tool file.

No hit is on live code.

## 7. Verdict disagreements

**0 disagreements over 367 rows** (the check script's count line). No hit of this run changes a row's verdict:

- Every DEAD verdict was confirmed at its readers (§5).
- The DUPLICATED verdicts on `FunctionSlice.chord` and `.committed` stand; H-6-6 and H-6-7 give them hits.
- The copies (H-6-45 to H-6-47) change no verdict, by the ruling of 2026-12-16, 20:39.
- The tag disagreements are not verdicts (§8).
- The batch has no UNCLEAR row to settle.

## 8. Tag disagreements, counted apart

**Two hits, covering four rows:**

- **H-6-30** (`CONFIRMED -> WRONG:write-back`), three rows:
  - `tonicizationlabeler.cpp:59:literals:1` and `:60:literals:1`. These are the sizes of `kUpper` and `kLower`, tables
    read only to build the label's text. The blind pass's report (§6, point 3) reads them the same way.
  - `functionrelationallabel.cpp:44:functions:1` (`makeResult`). It builds the formatter's input, and the degree it
    computes reaches nothing but the rendered text.
- **H-6-31** (`CONFIRMED -> WRONG:measurement`), one row: `harmonicfunctionlayer.cpp:26:crosslayer:1`. This is the
  include of `paramoverride.h` for the fitter's registration, the reading F-6-5 and F-8-6 gave the same include in three
  other files.

**Agreements written as hits:** H-6-29 (F-5-10, eight rows to write-back) and H-6-32 (F-5-21, the L3-tagged modulation
unit).

## 9. Run-1 hits left out as repeats, and other repeats

- **H-1-30** (DT-26): the "nothing in src/ calls it" comments at `forwardoverride.h:65` and `functionprogression.h:41`,
  F-5-4's first two parts. The same comment stands in `functionresolver.h:77` and `functionrelationallabel.h:87`. Their
  byte-identity claims hold, because no caller is production. No verdict change.
- **H-1-44** (DT-27): `functionrelationallabel.h:62` and `:164`, production said to label through the dormant labeler. No
  verdict change.
- Runs 2 to 5 hold no hit on a batch-5 row. Run 2's H-2-30, H-2-31 and H-2-32 name places in `harmonicfunctionlayer.cpp`,
  but they sit on batch-1 rows and are other mechanisms than this run's hits.

## 10. The owed items, and what was found

- **Owed particularly to batch 5:** none (the instruction's act 3).
- **The §4, item 5 filing for batch 5.**
  - Missed comment findings: H-6-49, H-6-50, H-6-51, H-6-52, and H-6-21 and H-6-53 (the two filed under DT-10).
  - Stale anchors: none in the batch's files (a Grep for `file:line` anchors in the six files found none, and run 1
    resolved every reference in them). The stale anchors into the batch's rows are in `tools/param_manifest.json`
    (H-6-48).

## 11. New problem types proposed

No new type. Two earlier proposals gain instances:

1. **Run 5's "claimed identity true only on part of its domain"**: H-6-49 (`isMetricallyStrong` said to mirror a rule it
   departs from) and H-6-51 (one formatter said to produce every string). Both were filed under DT-27 by the
   instruction's gloss.
2. **Run 1's "divergent redundant fields"**: H-6-6 (`FunctionSlice.chord` and `.chosen`) and H-6-7 (`.committed` and
   `.decision`), each pair filled separately by its writer. Both were filed under DT-6, the blind pass's DUPLICATED
   reading, as the nearest catalogue type.

`DEFECT_TYPES.md` is not edited.

## 12. What would go to open-items rows

This run writes no row. These are the matters a row would carry:

1. **Class 6, no fix while unwired or retiring with the legacy arm.** Every NEW hit except the three APPARATUS hits.
   The adjudication's caution (2) applies: the function folder must not be wired as it stands.
2. **The audit's apparatus:**
   - H-6-30 and H-6-31, the tag routes.
   - H-6-48, the manifest's stale anchors. The manifest also gives the G6 constants `consuming_path` "both" with
     `applyHarmonicFunction` as "production" (`tools/param_manifest.json:312`, `:317`, `:322`, `:327`, `:332`); under
     the settlement that code is legacy-only.
   - **Settle-table points (rule 8's gaps).** The table settles `keyScale`, `labelTonicizations`,
     `TonicizationRegionInput`, `AppliedKind`, `TonicizationLabel`, `RelationalRole`, `RelationalLabelInput` and
     `RelationalLabel` live through `classifyRelationalLabel@batch_analyze.cpp:1289`. That call lies inside
     `writeL5Json`, which `writeJson` reaches only under `--dump-l5`, a diagnostic (unreached under reading C).
   - The table also settles the `functionprogression` licensing predicates and the `functionoutput` units exempt
     through the same `writeL5Json <- writeJson` chain. Rule 8 then gives them legacy-only (H-6-8, H-6-35), while the
     traced reach is the diagnostic alone.
   - The table has no unit for any function of `functionresolver` or `forwardoverride`, for `isMetricallyStrong`,
     `prevailingHarmonyIndex` or `establishedNextFunctionIndex`, or for `classifyRelationalLabel`, `emitAppliedLabel`
     and the `try*` functions. Their arms were traced.
3. **For P4's counts (DT-7, read at the code):**
   - The B bound of `isCutDecision` cannot fire at its default `maxForwardExtendBeats = 0`.
   - `forwardRecompute`'s re-entrancy refusal (`forwardoverride.cpp:74`) has no nested caller.
   - The symmetric-rotation cadence pin (`functionresolver.cpp:326-339`).
4. **Met in other files, for their runs:**
   - The formatter's own three copies of the numeral tables (`chordsymbolformatter.cpp:466-467`, `:492-493`,
     `:937-938`), write-back.
   - The slice decoder's copy of the vertical score formula beside `DiagnosticOracleCell::verticalScore`
     (`chordslicedecoder.cpp:46-55`).
   - In the batch tool's `--dump-l5` path, `batch_analyze.cpp:1286` keeps a note's spelling only when `tpc >= 0`. That
     drops the flat-side spellings, which `spellingview.h:76-79` warns are negative.
   - `batch_analyze.cpp:5321-5322` says the per-carrier writes set `kWStepIn` to its initializer value 0.10. The
     initializer has been 0.125 since 2.2e (`harmonicfunctionlayer.h:127`).

## 13. The self-check (act 6)

Done after the freeze commit. I re-read `docs/rules/self_check.md` and the committed tables (`git show --stat` listed
exactly the three tables; the check script, run again at the freeze, printed the same count line). I re-read the claims
of the NEW hits against the code. **No table was changed.**

1. **Rule 3, kept with these departures.**
   - The shell ran `date -Iseconds` and `python --version` for §1's values, `mkdir -p` for check 7's empty folder, and
     `tail -1` on the piped output of the check script's post-freeze run. None of these read a repository file.
   - A `git status` and a `wc` were refused by a hook (register entry D-253) and returned nothing.
     `tools/audit/changed_paths.py`, Read and Grep were used instead.
2. **"One plain sentence" not kept.** Rule 8 asks a hit whose arm was traced to say so, so most texts end with an "Arm:"
   sentence. H-6-1, H-6-9 and H-6-10 carry two sentences of substance.
3. **A wording that says more than the code.** H-6-9 calls the plausibility margin a quantity "with no upper bound". It
   is bounded by the sum of the three weights, 3.0 at their defaults. The weights are hand-set parameters, so the scale
   has no fixed bound. Now: read "on the scale of the hand-set weights, at most 3.0 at the defaults". The hit stands:
   the bar is still built by adding a [0, 1] confidence to 1.0.
4. **Examples traced by reading, not run.** The ii° to viio/III case of H-6-18 was traced through `labelTonicizations`,
   `emitAppliedLabel` and the formatter's applied branch (`chordsymbolformatter.cpp:909-959`). So was the open mark of
   H-6-20, through `resolveAbstained`'s relative-pair rule. Neither was run, and no test was written.
5. **Type and arm choices made by judgment:**
   - F-5-2, F-5-8, F-5-17 and F-5-19 were written as DT-9 and F-5-11 as DT-19, each a finding that DT-22 also fits.
   - H-6-49, H-6-51 and H-6-52 are DT-27 by the instruction's gloss (a comment the code contradicts). None states an arm.
   - H-6-21 and H-6-53 were filed as DT-10, not DT-27, because each comment asserts that something cannot change.
   - H-6-48's arm is `legacy-only`, after the constants its first anchors concern. `none` is the other reading, because
     all its places are in a tool file.
   - H-6-53 was added in the sweep of the working notes, before the check and before the freeze. It is numbered last,
     out of type order, so that the earlier hits' cross-references stand.
6. **Judged not hits, and why:**
   - `forwardRecompute` does not check that the triggering decision is closed (`forwardoverride.h:131-132`). That is a
     caller's precondition the function cannot know, not a behavior it states of itself.
   - `degreeFunctionalBias` is said never to act as a gate (`functionresolver.h:229-231`). It is consulted only after
     every other rule of a kind has failed, so it does not gate a reading other evidence would select.
   - The resolved reading's "it does not replace the chord identity" (`functionresolver.h:165`) holds for the caller,
     whose input slice keeps `chosen`.
   - Unread input fields (`ResolverKey.tonicPc`, `TonicizationRegionInput.startTick`, `endTick`, `keyIsMajor`) are
     readable and P2's preserved verdict. They are not DT-5.
   - The headers' "Architectural Layer 5" is the older numbering, as run 5 noted for the key folder. No type covers it.
7. **Checked and found in order:**
   - No source file, test, golden, specification, catalogue or record was edited; `src/` has no change.
   - The repository changes are the two landing records, the three frozen tables and this report.
   - The tables carry no measured value.
   - A search of the three tables for common British forms found one, "licence" in H-6-35. It was corrected to
     "license" before the freeze and the check was run again.

## 14. Files read, departures from §2, and the conditions of the session

- **Read as §2 lists:**
  - The boot reads: `CLAUDE.md` (loaded by the harness) and `STATUS.md`.
  - The instruction, `docs/rules/bash_rules.md` and `docs/rules/self_check.md`, all before act 3.
  - The protocol and catalogue: `cowork_audit_protocol.md` lines 1-176, `DEFECT_TYPES.md` whole, and
    `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2.
  - `cowork_spec_code_audit_adjudication_method.md` §2 to §5.
  - Run 1: its `catalog.csv`, `hits.csv` and report.
  - The blind pass for batch 5: `verdicts.csv` whole (all 367 rows), `findings.csv` and its report. The other batches'
    findings were read by Grep for the function folder's names, and at their lines: batch 1 (F-1-20 to F-1-25),
    batch 6 (F-6-4, F-6-5, F-6-7 to F-6-17), batch 7 (F-7-6) and batch 8 (F-8-6).
  - The adjudication `.md` whole and its batch-5 lines of the `.csv`.
  - The rulings log's entries of 2026-12-16 from 11:17 to 20:39, and of 2026-12-17, 22:49 and 22:52.
  - `portion2_rows.csv` at the batch's rows (by Grep: all 367 tagged L2) and `tag_table.csv` at the function folder,
    `paramoverride`, `chordslicedecoder`, `spellingview` and `functioncadence`.
  - `settle_reading_c.csv` at the function folder.
  - `tools/param_manifest.json` lines 305-399, and by Grep.
  - `tools/batch_analyze.cpp`: lines 1181-1220, 1240-1314, 1405-1444, 2945-2989, 3236-3325 and 5160-5249, 5318-5362, and
    by Grep.
  - The twelve batch files, whole.
- **Read beyond §2:**
  - Runs 2 to 5: catalogues and hits by Grep and at their lines, and run 5's report whole.
  - In `src/`:
    - `chordslicedecoder.h` lines 325-414 and `chordslicedecoder.cpp` lines 40-59 and 455-504;
    - `phraseboundaryview.cpp` lines 257-281 and 438-466, and `spellingview.h` lines 36-80;
    - `functionoutput.cpp` lines 100-140;
    - `paramoverride.cpp` lines 355-376;
    - `chordsymbolformatter.cpp` lines 900-959;
    - `sparsechordrefinement.cpp` lines 30-69;
    - `analysistypes.h` at `ChordQuality`;
    - Greps over `src/` for callers, bass candidates and the numeral tables.
- **Not read:**
  - The L0/L1 and L3 specifications.
  - The L2 specification, except L2-S22, L2-S36 and L2-S42, read at their statements. The other L2 statements named in
    the covered hits are those their findings cite, relayed and not re-read.
  - `unit_tag_table.csv` (a Grep found no function-folder unit in it) and `outside_unit_tag_table.csv`.
  - `OPEN_ITEMS.md` and `DECISIONS.md` (no row, no decision).
- **The session's context, declared and not established (principles 18 and 24):** the harness loaded `CLAUDE.md` and the
  user's auto-memory index (`MEMORY.md`, one-line pointers) before the first tool call. No memory file was opened.
  Some index lines name legacy-competition work (Iter 98, Gate R, the wDim rejection); no hit rests on them.

## 15. What did not happen

- No row outside batch 5 was reviewed. The matters of other files are recorded in §12 and not filed.
- No branch's fires were counted (P4 is a separate run). No build, test or measurement of the analysis was run.
- Nothing was changed but the landing records, the three tables and this report: no code, specification, catalogue,
  tool, golden or other record. `STATUS.md` was not updated. No open-items row and no decisions-register entry was
  written.
- No table was changed after the freeze commit; the self-check's points stand here only.
- Nothing was decided or certified. Every class and tag route in the tables is a proposal for the Cowork side. The
  portion's certification waits on runs 7 to 9, P4's run and the user.
- The modified `tools/audit/claude_md_finer_archive.json` and the paths untracked at the start were left alone.
