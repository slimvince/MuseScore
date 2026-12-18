# CC report — the audit's second pass over the second portion, run 8 of 9: batch 7 (the engraving bridge, harmony, score-harvest and outside units) reviewed against the ten REVIEW types, 2026-12-18

Instruction: `records/cc/instructions/cc_instruction_audit_pass2_portion2_run8_2026_12_18.md`. Model: Claude Code on Opus
(`claude-opus-5-5`). No subagent was used; every hit, reading and disposition was written by this session. The pass is
not blind: it read the catalog, the blind pass's tables, the adjudication and runs 1 and 7, and searched the other
runs' hits.

## 1. Start

- Start time: `2026-12-18T12:40:41+01:00` (from `date -Iseconds` at the first command).
- Python version: `Python 3.14.3` (from `python --version`).

## 2. The first checks (§2), each with its result

1. The banner records a fresh reader's check (RECORDED, 2026-12-18) and the rules added after runs 2, 3, 5 and 7. **Pass.**
2. `git rev-parse HEAD` and `git rev-parse origin/master` both gave `6af706b926a33202ea2b2415957a943301835d90`;
   `git remote -v` showed the push URL of `upstream` as `disabled`. **Pass.**
3. `python tools/audit/size_cap_check.py` printed `records/cowork/progress.md: 6689 bytes, cap 10000: within the cap` and
   `SIZE CAPS: PASS`, exit 0; `python tools/audit/upstream_push_disabled_check.py` printed `DISABLED: every pushurl of the
   remote "upstream" is "disabled".`, exit 0. **Pass.**
4. `git hash-object -w` on this instruction gave `ffa4801c52d923a180b13dec3fe3c07fdcb4cadf` (git warned that LF will be
   replaced by CRLF in the working copy). **Recorded.**
5. `git hash-object records/cowork/progress.md` gave `d69574a154af10bb779c042c83819a506ca50f8f`, as the table says; the
   instruction gave check 4's blob. `git ls-files -m` listed `progress.md` as modified and `git ls-files -o` listed the
   instruction as untracked. **Pass.**
6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` listed nothing; both `git ls-files` calls on
   `tools/audit/specaudit/pass2_portion2/run8/` listed nothing (the folder did not exist; git warned it could not open
   it). **Pass.**
7. The check script on an empty scratchpad folder printed `missing table catalog.csv in …` and exited 2. **Pass.**

No STOP fired.

## 3. The commits

- **The landing commit (act 1):** `28e03e56a3005bb4114e000a97a558e69e06b408`, exactly the two paths of check 5, each staged
  by its own path (`git diff --cached --stat` showed those two and no other file; `tools/audit/changed_paths.py --commit`
  lists `A` for the instruction and `M` for `progress.md`). Pushed; refs agreed.
- **The freeze commit (act 5):** `7f0f8f8137a76c77b1167a418f092b9c168ad7e4`, exactly the three tables in
  `tools/audit/specaudit/pass2_portion2/run8/` (`git diff --cached --name-status` and `changed_paths.py --commit` show three
  `A` lines). Pushed; refs agreed.

## 4. The check script's last line, verbatim

```
p2 pass2 run 8: catalogue 10 of 27, rows 213 of 213, hits 39 (new 24), patterns 0, remainder 0, disagreements 0, problems 0
```

It exited 0 on its first run over the finished tables, and printed the same line when run again at the freeze commit.

## 5. Per REVIEW type

The batch's families, from the blind pass's `COUNT verdict` lines (its report §3): 99 premise rows (one of them routed,
verdict `-`), 54 constants, 35 derived facts, 25 code rows (three routed). As in runs 3 to 7, a type is answered by family
only where its shape cannot occur in a row's family: DT-1 concerns premise rows, DT-2 constants, and DT-6 cannot occur in
a constant. The four rows the blind pass sent to other layers were reviewed with the rest.

| Type | Read at the code | Answered by family | Hits | New | Covered |
|---|---|---|---|---|---|
| DT-1 | 99 (premise) | 114 | 0 | 0 | 0 |
| DT-2 | 54 (constants) | 159 | 4 | 3 | 1 |
| DT-6 | 159 (derived, code, premise) | 54 | 4 | 3 | 1 |
| DT-8 | 213 | 0 | 1 | 0 | 1 |
| DT-9 | 213 | 0 | 6 | 4 | 2 |
| DT-10 | 213 | 0 | 1 | 1 | 0 |
| DT-17 | 213 | 0 | 1 | 1 | 0 |
| DT-19 | 213 | 0 | 1 | 0 | 1 |
| DT-21 | 213 | 0 | 4 | 0 | 4 |
| DT-22 | 213 | 0 | 4 | 1 | 3 |

**Instances of run 1's MECHANICAL types met in review** (no `catalog.csv` line; the check allows them):

| Type | Hits | New | Covered |
|---|---|---|---|
| DT-3 | 2 (H-8-27, H-8-28) | 2 | 0 |
| DT-12 | 1 (H-8-29) | 1 | 0 |
| DT-26 | 5 (H-8-30 to H-8-34) | 4 | 1 (F-7-6) |
| DT-27 | 5 (H-8-35 to H-8-39) | 4 | 1 (F-7-3) |

**How the covered hits were matched**, as in runs 2 to 7. Each finding of the blind pass that states an instance of a
catalog type is written as a hit covered by it, on the first row in `verdicts.csv` order that names it, with its other
places in `where`. Twelve of batch 7's 13 findings are written; F-7-7 is run 1's H-1-39 (§9).

- DT-22: F-7-1 (H-8-23), F-7-11 (H-8-24), F-7-12 (H-8-25).
- DT-21: F-7-8, F-7-9, F-7-10 and F-7-13 (H-8-19 to H-8-22), all agreements.
- DT-2: F-7-5. DT-6: F-7-2. DT-9: F-7-4, and F-7-2's quarter-note grid (H-8-11). DT-19: F-7-1 and F-7-2 together (H-8-18).
- DT-26: F-7-6, after run 1's H-1-29 and run 7's H-7-41 (a header's caller list). DT-27: F-7-3, after run 7's precedent
  for a comment the code contradicts.
- DT-8: H-8-9 is covered by **F-4-3** (batch 4), which states the record arm writing the raw key-axis gap into a field
  documented as [0, 1] and names this file's reader at `notationcomposingbridge.cpp:604`.

**Run 2 met two of these findings first.** Run 2 wrote F-7-1 (as DT-22, H-2-27) and F-7-4 (as DT-9, H-2-29) on rows of
batch 1 (`analysistypes.h`). This run writes them again on their batch-7 rows, as the method above requires; neither
implies a verdict change. Run 2's H-2-25, H-2-26 and H-2-28 also cite `regiontonecollector.cpp` lines; they concern batch-1
rows and are not repeated here.

**Production reach, checked at the code.** The arms rest on the settle table and, where it fails, on a trace (rule 8):

- The two sub-boundary detectors are settled live through notation pass-throughs (`notationcomposingbridgehelpers.cpp:211`
  and `:221`) that nothing in `src/` calls but one test; rule 8 makes them legacy-only.
- `lineOfFifths` is settled live through `classifyRelationalLabel` reached from the batch tool's `writeJson` path
  (`batch_analyze.cpp:1289`), which the adjudication's §1 counts as the legacy arm or the tests; its callers are the slice
  decoder and the function folder, so unreached.
- `qualityToString`'s witness, the batch tool's `writeJson`, cannot call a function in the segmenter's unnamed namespace (a
  name collision); it is exempt anyway.
- `engravingbridge::isChordTrackStaff` is settled live through `addHarmonicAnnotationsToSelection`, which calls the
  notation-side copy (`notationcomposingbridge.cpp:64`): a name collision. It is live anyway, through `staffIsEligible` and
  `weightedPcView` (`regiontonecollector.cpp:110`).
- **The dense-start look-ahead block of `weightedPcView` is reached only from the batch tool's legacy pipeline.** The flag
  is set true at `batch_analyze.cpp:591` (the legacy `analyzeScore`) and in two diagnostics (`:2607`, `:3770`); the
  notation bridge sets it false (`notationharmonicrhythmbridge.cpp:119`; Grep for `excludeLookAheadOnDenseStart` over `src/`
  and the batch tool). The blind pass's reasons on the rows at lines 177 to 206, 220 and 280 say it is reached from
  `analyzeHarmonicRhythm` on the flag-false bridge arms. The arm is legacy-only either way, so their DEAD and ASSUMPTION
  verdicts stand.
- The table has no unit for `buildNoteContextFromRecord`, `analyzeHarmonicContextAtTick`, `analyzeNoteHarmonicContext`,
  `addHarmonicAnnotationsToSelection`, `harmonicAnnotation`, `placedRegionsToTicks`, `sharpFlatSense`, `spanSpelling`,
  `SpanSpelling`, the helpers' pass-throughs of the two detectors and `applyTonicPriorToSparseChord`. Each hit that needed
  one traces it in its text.

## 6. Every NEW hit, with its proposed class

| Hit | Type | Row or place | What | Arm | Class |
|---|---|---|---|---|---|
| H-8-2 | DT-2 | `harmonicsegmenter.h:43` | The legacy segmenter's anchor, gap-fill and head-gap thresholds, tuned on corpora by hand, no manifest row. | legacy-only | 6 |
| H-8-3 | DT-2 | `metricweights.h:57` | The legacy key window's look-back, look-ahead, look-ahead weight, decay and decay step, set by hand. | legacy-only | 6 |
| H-8-4 | DT-2 | `regiontonecollector.cpp:206` | The dense-start count, the onset-turnover threshold, the half-note gaps and the Pass 2b minimum, set by hand. | legacy-only | 6 |
| H-8-6 | DT-6 | `spellingview.cpp:36` | The line-of-fifths position derived again in the joint fact adapter, against the view's "sole place" claim. | live | 1 |
| H-8-7 | DT-6 | `notationcomposingbridge.cpp:1444` | The chord-track and eligibility tests written twice in `src/`, and a third, different chord-track test in the batch tool. | live | 1 |
| H-8-8 | DT-6 | `harmonicsegmenter.cpp:850` and two bridge places | A mode's tonic computed inline with no helper, here and in a dozen more places. | legacy-only | 6 |
| H-8-12 | DT-9 | `metricweights.cpp:70`, `:102` | A pickup measure's first note classed a downbeat: no anacrusis offset. | live | 1 |
| H-8-13 | DT-9 | `notationcomposingbridge.cpp:1483` | A count of lookahead regions turned into ticks at four quarter notes a region. | live | 1 |
| H-8-14 | DT-9 | `notationcomposingbridge.cpp:1430` | A list selection's end taken from the notated duration, so tuplets overshoot. | live | 1 |
| H-8-15 | DT-9 | `metricweights.h:60` | The legacy key window's measure taken as four quarter notes whatever the meter. | legacy-only | 6 |
| H-8-16 | DT-10 | `notationcomposingbridge.cpp:585` | "No in-tree reader" of `temporalExtensions`; the snapshot harness reads it. | live | 1 |
| H-8-17 | DT-17 | `notationcomposingbridge.h:47` | The enclosing key area the header promises to the status bar and menu, never filled on production. | live | 1 |
| H-8-26 | DT-22 | `regiontonecollector.cpp:177` | The dense-start exclusion decides region content by a fixed rule before the chord, against L2-S11. | legacy-only | 6 |
| H-8-27 | DT-3 | `metricweights.h:59` | `SpanWindowWeights` restates `DECAY_RATE` and `LOOKAHEAD_WEIGHT` as literals. | legacy-only | 6 |
| H-8-28 | DT-3 | `harmonicsegmenter.cpp:61` | The chord-quality name table typed in the segmenter and twice in the batch tool. | legacy-only | 6 |
| H-8-29 | DT-12 | `harmonicsegmenter.h:111` | `placedRegionsToTicks` documented against `detectHarmonicBoundariesJaccard`, which no longer exists. | unreached | 6 |
| H-8-31 | DT-26 | `harmonicsegmenter.h:76` | "Both call sites supply their own helpers"; there is one call site. | legacy-only | 6 |
| H-8-32 | DT-26 | `harmonicsegmenter.cpp:709` | "Every other caller keeps the default" distinct-pitch-class gate; three set it themselves. | legacy-only | 6 |
| H-8-33 | DT-26 | `notationcomposingbridgehelpers.cpp:135` | Pass-throughs kept "for existing notation files"; nothing calls one, only a test the other. | unreached | 6 |
| H-8-34 | DT-26 | `metricweights.h:117` | The pedal-window predicate's callers misdescribed. | live | 1 |
| H-8-36 | DT-27 | `spellingview.h:45` | The legacy chord scorer called "the live legacy scorer". | legacy-only | 6 |
| H-8-37 | DT-27 | `notationcomposingbridgehelpers.cpp:153` | Mode priors said to steer the live interface; production reads no mode prior. | legacy-only | 6 |
| H-8-38 | DT-27 | `notationcomposingbridge.cpp:848` | Status-bar results said to be ordered by `analyzeChord`'s score; production orders otherwise. | live | 1 |
| H-8-39 | DT-27 | `notationcomposingbridge.cpp:985` | Three bridge-header comments (result format, regional path, "up to three") that production contradicts. | live | 1 |

Classes follow the adjudication and runs 1 to 7:

- class 1 for an instance on live code (comments, a duplicated derivation, and the three musical-fact proxies, whose
  standard is the music itself);
- class 6 for an instance on the legacy arm or on code no production path reaches (groups C1 and C2).

## 7. Verdict disagreements

**0 disagreements over 213 rows** (the check script's count line). No hit of this run changes a row's verdict:

- **The proxies sit upstream of the rows they touch.** H-8-12's anacrusis error lies in `safeBeatType`, which has no row;
  the FACT rows at `metricweights.cpp:76` to `:81` state the dispatch on the beat type, which holds.
- **H-8-14 leaves its row FACT.** The row's maximum (`notationcomposingbridge.cpp:1430`) is right; the wrong quantity is
  computed at line 1428. The defect is the code's, not the premise's word.
- **The constants keep their words.** H-8-13's row stays UNFIT. The DEAD constants under H-8-2, H-8-3 and H-8-27 have no
  production reader, which this run confirmed.
- **Copies and derivations change no verdict.** H-8-6, H-8-7, H-8-8, H-8-27 and H-8-28 follow the ruling of 2026-12-16,
  20:39, and no row's derived fact is the one derived again: the line-of-fifths position is the function row's output
  (code family, SURVIVES).
- **The five UNCLEAR rows stay UNCLEAR** (`spellingview.h:100` to `:104`, `SpanSpelling`'s fields). Their stated test is
  a ruling on whether a key-spelling term is architecture-intended, which the code cannot settle. The joint decoder
  already has a spelling term built on its own line-of-fifths derivation (H-8-6), which bears on that ruling.

## 8. Tag disagreements, counted apart

**None.** Every row's tag was read again at the code. The four tag findings agree with it, and each is written as an
agreement: H-8-19 to H-8-22 (F-7-9, F-7-10, F-7-13, F-7-8). No routed row is brought back.

The rows I weighed and kept CONFIRMED:

- `weightedPcView` and `collectRegionTones` serve, on production, only the implode voicing (a write-back consumer). Their
  code builds evidence the legacy scorer reads, an L2 concern, and the L1 part is F-7-1's disagreement, not a tag.
- `analyzeHarmonicContextAtTick` selects the arm and calls the producer; unlike `analyzeNoteHarmonicContext` it invokes L2's
  decision, so L2.

## 9. Run-1 hits left out as repeats

None implies a verdict change:

- **H-1-17** (DT-12): `spellingview.h:41`'s stale anchor into `chordslicedecoder.cpp:553`.
- **H-1-18** (DT-12): `harmonicsegmenter.cpp:156` and `:158`'s stale anchors into `regionanalyzer.cpp`.
- **H-1-22** (DT-16): the detectors' raw score walk (F-7-12, F-7-11).
- **H-1-23** (DT-16): `collectPitchContext`'s raw walk (`regiontoneprimitives.cpp:135`, `:183`).
- **H-1-26** (DT-16): metric strength re-read from the score (F-7-2) in four of this batch's files.
- **H-1-27** (DT-16): the segmenter's change points from the score (F-7-11).
- **H-1-39** (DT-27): the bridge's production comments. It covers **F-7-7**, so F-7-7 is not written again. Its places
  `notationcomposingbridge.cpp:1381` and `.h:100` are F-7-7's.
- **H-1-41** (DT-27): `harmonicsegmenter.cpp:155` and `:158`, "now WIRED" and "two live segmenters".

## 10. The owed items, and what was found

- **Owed particularly to batch 7:** none (the instruction's act 3).
- **The §4, item 5 filing for batch 7** (the blind pass's report §6):
  - The wrong-arm comment in `harmonicsegmenter.cpp:152-160` and its anchor: run 1's H-1-41 and H-1-18.
  - The two stale anchors: H-1-18 and H-1-17.
  - The value-copied constant: H-8-27.
  - The chord-track name test written twice: H-8-7, with a third copy found in the batch tool.
  - The confidence field holding two scales: H-8-9, covered by F-4-3.
  - The helpers' comment on the detectors' pass-throughs (its point 7): H-8-33.
  - Its point 9, the `metricweights.h` include of the key analyzer: no DT-19 hit, since both sides are L2 under the
    current charter (in DT-19's `reason`).
- **Missed comment findings filed besides:**
  - DT-27: H-8-36 to H-8-39.
  - DT-26: H-8-31, H-8-32, H-8-34.
  - DT-12: H-8-29.
  - DT-10: H-8-16. DT-17: H-8-17.

## 11. New problem types proposed

No new type. One earlier proposal gains instances: **run 5's "claimed identity true only on part of its domain"**:

- H-8-6, "the sole place" that interprets spelling;
- H-8-5's two "single source" comments on the beat type;
- the comment at `regiontonecollector.cpp:72-75` calling the beat-type weight "single-owned" while the key path keeps a
  second, differently valued map (`beatTypeToWeight`, `analysistypes.h:816-822`). It is weighed in §13, point 5.

`DEFECT_TYPES.md` is not edited.

## 12. What would go to open-items rows

This run writes no row. These are the matters a row would carry:

1. **Class 1, live, with an effect a user can see today:**
   - H-8-13: the Roman-numeral lookahead can miss a pivot where the harmony is slow.
   - H-8-14: annotations can be written past a list selection that ends in a tuplet.
   - H-8-17: the status bar never shows the enclosing key area on production.
2. **Class 1, live, no output effect today:**
   - H-8-12, the anacrusis downbeat (it reaches only `tone.weight`).
   - H-8-6 and H-8-7, duplicated derivations.
   - H-8-16, H-8-34, H-8-38 and H-8-39, comments.
   - H-8-6's copy is inside the joint estimator but changes no value, so the adjudication's caution (1) does not bind it.
3. **Class 6, no fix while unwired or retiring with the legacy arm:** every other NEW hit.
4. **A user setting with no effect on production** (found under H-8-37): the preferences page offers the 21 mode priors.
   Only the legacy key resolver reads them; no file of the joint folder or the record adapter does (Grep for `modePrior`
   over `src/`).
5. **The audit's apparatus:**
   - The settle-table gaps and collisions of §5.
   - The blind pass's reach detail on the dense-start block (§5).
   - `tools/param_manifest.json`'s `production_path_definition` (`:22`) names `harmonicsegmenter.cpp` and the notation
     bridges as production call sites; under the settlement both are legacy (run 7 reported the same note for G1).
6. **For P4's counts (DT-7, read at the code):**
   - No caller outside tests: the notation pass-through `applyTonicPriorToSparseChord` (`notationcomposingbridgehelpers.cpp:114`),
     the notation `detectOnsetSubBoundaries` pass-through, and `placedRegionsToTicks`.
   - Never fires on the record arm: the status bar's key-area branch (`notationcomposingbridge.cpp:922`) and the emitter's
     pedal block.
7. **Met in other batches' files, for their runs:**
   - `regiontonecollector.h:139` says the view walks ChordRest segments; it walks the note model.
   - `regiontonecollector.h:157-161` says `weightedPcView` reproduces `collectRegionTones` exactly; `collectRegionTones` is
     now its wrapper.
   - The live repeats of H-8-8's tonic derivation: `notationimplodebridge.cpp:950` and `:1269`, `notationtuningbridge.cpp:202`
     and `:561`.
   - `harmonicAnnotation` prints the content score after each chord (`notationcomposingbridge.cpp:901`), the status-bar
     reader of F-6-9's proxy beside run 7's H-7-13.
   - British spellings in comments (`normalised` at `regiontonecollector.cpp:72` and `metricweights.h:81`, `:93`; `Analyse`
     at `notationcomposingbridge.h:168`; `honours` at `notationcomposingbridgehelpers.cpp:155`), no catalog type.
   - Unused includes in `regiontonecollector.cpp` (`chord.h`, `chordrest.h`, `note.h`, `analysisutils.h`), as the blind
     pass found; no catalog type.

## 13. The self-check (act 6)

Done after the freeze commit. I re-read `docs/rules/self_check.md` and the committed tables (`git show --stat` and
`changed_paths.py --commit` list exactly the three tables; the check script, run at the freeze, printed the same count line),
and re-read the claims of the NEW hits at the code. **No table was changed.**

1. **Half of H-8-13 is not established.** Its text says a pivot or a cadence near the selection's end can go unseen.
   - The pivot half holds: the confirmation searches up to eight regions past a boundary
     (`sectioncadencedetection.cpp:208-211`), and a window of 32 quarter notes can hold fewer.
   - The cadence half was not read: `detectCadences` was not opened, and a 32-quarter window almost always holds the
     region after the selection.
   - **Now read:** "a pivot near the selection's end can go unseen".
2. **A wording in H-8-32.** It calls `regionanalyzer.cpp:911` a "retry loop". The code is a lambda that re-runs Pass 1 once
   under a relaxed bar when Pass 1 would be empty (`regionanalyzer.cpp:896-911`). **Now read:** "the Pass 1 retry". The
   hit stands.
3. **H-8-9's coverage.** F-3-12 also names `notationcomposingbridge.cpp:604` (the key gap crossing as the note seam's
   confidence); `covered_by` names F-4-3 only, which states the two scales.
4. **Rule 8 by judgment.**
   - H-8-6 takes `live` from its first place, the joint fact adapter's copy, though its row (`lineOfFifths`) is unreached.
   - H-8-8 takes `legacy-only` from this batch's three places, though live repeats exist in other batches' files (§12,
     point 7).
   - H-8-35 and H-8-26 take `legacy-only` from the trace of §5, not from `weightedPcView`'s live unit.
5. **Judged not hits, and why:**
   - The "single-owned" beat-type weight comment (`regiontonecollector.cpp:72-75`) holds for the region map it names. The
     key path's map is a separate, preference-driven scale in batch 1's file. Its hand-set values are F-7-5's and batch 1's.
   - The byte-identity claims for the switch's off position (`notationcomposingbridge.cpp:726`, `:1492`) hold at the early
     returns.
   - The pedal-window search's early break (`regiontonecollector.cpp:121`) holds on the sorted windows
     (`metricweights.cpp:170-177`).
   - The `kFractionDenom` arithmetic (`:1465-1475`) holds.
   - `spanSpelling` and `sharpFlatSense` have no consumer, as the header itself says (Phase B): no DT-17.
   - `harmonicsegmenter.cpp:842`'s "the tonic is the statistically dominant harmony" is a claim about music with no
     citation. It is not a claim about our own code, so it is not DT-1; it is part of F-7-11's head-gap prior.
6. **"One plain sentence" not kept.** Rule 8 asks a traced arm to be said, so every text ends with an "Arm:" sentence.
   H-8-12 and H-8-39 carry two sentences of substance.
7. **Rule 3 and the hooks.**
   - The shell ran `date -Iseconds` and `python --version` for §1 and `mkdir -p` for check 7's folder.
   - It ran `git show <commit>:<path>` piped into `python -c`, read only, in three shell calls, on the blind pass's committed
     `findings.csv` (batches 1 to 9), to match hits to findings. Rule 3 allows this since run 7.
   - The hook refused a `git status` and an `ls`. `changed_paths.py --commit HEAD` refused a ref (exit 1) and was rerun
     with the hash. The refused calls returned nothing.
8. **Checked and found in order:**
   - No source file, test, golden, specification, catalog or record was edited; `git ls-files -m -- src/` lists nothing.
   - The repository changes are the two landing records, the three frozen tables and this report.
   - The tables carry no measured value.
   - A Grep of the three tables for common British forms found none.

## 14. Files read, departures from §2, and the conditions of the session

- **Read as §2 lists:**
  - `CLAUDE.md` (loaded by the harness) and `STATUS.md`.
  - The instruction, `docs/rules/bash_rules.md` and `docs/rules/self_check.md`, before act 3.
  - `cowork_audit_protocol.md` lines 1-176, `DEFECT_TYPES.md` whole, and `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2.
  - `cowork_spec_code_audit_adjudication_method.md` §2 to §5.
  - Run 1's `catalog.csv`, `hits.csv`, `disagreements.csv` and report.
  - The blind pass for batch 7: `verdicts.csv` whole (213 rows), `findings.csv` and its report.
  - The other batches' findings by keyword (§13, point 7).
  - The adjudication `.md` whole and its batch-7 lines of the `.csv`.
  - The rulings log's entries of 2026-12-16, 11:17, both of 13:07 and 20:39, and of 2026-12-17, 22:49 and 22:52.
  - `portion2_rows.csv` at the batch's rows (by Grep).
  - `settle_reading_c.csv` at the batch's files and the units the hits trace (by Grep).
  - `tools/param_manifest.json` at lines 1-40 and 286-299, and by Grep.
  - `tools/batch_analyze.cpp` at lines 356-385, and by Grep.
  - The L2 specification at L2-S7, L2-S11, L2-S12, L2-S38 and L2-S47.
  - The eleven batch files at their rows' regions, `regiontonecollector.cpp`, `spellingview.h`, `spellingview.cpp`,
    `harmonicsegmenter.h`, `metricweights.h` and `metricweights.cpp` whole.
- **Read beyond §2:**
  - Run 7's three tables and report; run 2's `hits.csv` lines 26-31; run 5's `hits.csv` line 9.
  - In `src/`:
    - `regiontonecollector.h` 55-259; `notationanalysisinternal.h` 30-99;
    - `sectionrecordadapter.cpp` 170-219; `jointfactadapter.cpp` 50-89 and 395-414;
    - `regionanalyzer.cpp` 858-873, 895-914, 1090-1099 and 1290-1297;
    - `pitchspelling.h`, `sig.cpp` 50-89, `measure.cpp` 3440-3459 and `durationelement.h` by Grep;
    - `pipeline_snapshot_tests.cpp` 495-524;
    - and Greps over `src/` and `tools/batch_analyze.cpp` for the callers and readers each hit names.
- **Not read:**
  - The L0/L1 and L3 specifications. F-7-12's S-23 and F-7-10's and F-7-13's L3 statements are relayed from the findings.
  - `tag_table.csv`, `unit_tag_table.csv` and `outside_unit_tag_table.csv`. Every row carries its tag in the row list, and no
    hit needed the file tags.
  - The adjudication method's §1 and §6, `OPEN_ITEMS.md` and `DECISIONS.md` (no row, no decision).
  - The legacy functions of `notationcomposingbridge.cpp` (lines 85-575), beyond the lines the hits cite.
- **The session's context, declared and not established (principles 18 and 24):** the harness loaded `CLAUDE.md` and the
  user's auto-memory index (`MEMORY.md`, one-line pointers) before the first tool call. No memory file was opened. One
  index line, `backlog_chord_track_flag.md` (replace name-based chord-track detection), touches H-8-7. That hit rests on the
  code: the two definitions, the batch tool's third, and `notationanalysisinternal.h:48-49`, which calls the detection
  temporary.

## 15. What did not happen

- No row outside batch 7 was reviewed. The matters of other files are recorded in §12 and not filed.
- No branch's fires were counted (P4 is a separate run). No build, test or measurement of the analysis was run.
- Nothing was changed but the landing records, the three tables and this report: no code, specification, catalog, tool,
  golden or other record. `STATUS.md` was not updated. No open-items row and no decisions-register entry was written.
- No table was changed after the freeze commit; the self-check's points stand here only.
- Nothing was decided or certified. Every class and tag reading in the tables is a proposal for the Cowork side. The
  portion's certification waits on run 9, P4's run and the user.
- The modified `tools/audit/claude_md_finer_archive.json` and the paths untracked at the start were left alone.
