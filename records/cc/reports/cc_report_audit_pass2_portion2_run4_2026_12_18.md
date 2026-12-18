# CC report — the audit's second pass over the second portion, run 4 of 9: batch 3 (the joint adapter and decoder) reviewed against the ten REVIEW types, 2026-12-18

Instruction: `records/cc/instructions/cc_instruction_audit_pass2_portion2_run4_2026_12_18.md`. Model: Claude Code on Opus
(`claude-opus-5-5`). No subagent was used; every hit, reading and disposition was written by this session. The pass is
not blind: it read the catalogue, the blind pass's tables, the adjudication and runs 1 and 3.

## 1. Start

- Start time: `2026-12-18T11:00:05+01:00` (from `date -Iseconds` at the first command).
- Python version: `Python 3.14.3` (from `python --version`).

## 2. The first checks (§2), each with its result

1. The banner records a fresh reader's check (RECORDED, 2026-12-18), and the rules added after runs 2 and 3. **Pass.**
2. `git rev-parse HEAD` and `git rev-parse origin/master` both gave `1bc731a199722aed0f4aaf19bbc6701075eb27cc`;
   `git remote -v` showed the push URL of `upstream` as `disabled`. **Pass.**
3. `python tools/audit/size_cap_check.py` printed `records/cowork/progress.md: 7441 bytes, cap 10000: within the cap` and
   `SIZE CAPS: PASS`, exit 0; `python tools/audit/upstream_push_disabled_check.py` printed `DISABLED: every pushurl of the
   remote "upstream" is "disabled".`, exit 0. **Pass.**
4. `git hash-object -w` on this instruction gave `3cdd4bac9b0fde9725ea88d029aa8997c9f67f5a` (git warned that LF will be
   replaced by CRLF in the working copy). **Recorded.**
5. `git hash-object`, one call per path: `records/cowork/progress.md` gave `1755795fc5cf5e444c10e6dd24431e23f969d60a`, as
   the table says; the instruction gave check 4's blob. `tools/audit/changed_paths.py` listed `progress.md` as modified
   and the instruction as untracked. **Pass.**
6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` listed nothing; both `git ls-files` calls on
   `tools/audit/specaudit/pass2_portion2/run4/` listed nothing (the folder did not exist; git warned it could not open
   it). **Pass.**
7. The check script on an empty scratchpad folder printed `missing table catalog.csv in …` and exited 2. **Pass.**

No STOP fired. One shell command was refused by a hook (register entry D-253): a `git status`;
`tools/audit/changed_paths.py` was used instead.

## 3. The commits

- **The landing commit (act 1):** `27a3275d3ba3a06e55ee2016004d35bf7b92a821`, exactly the two paths of check 5, each
  staged by its own path (`git diff --cached --stat` showed those two and no other file). Pushed; refs agreed.
- **The freeze commit (act 5):** `82f802671fa0333d009e4b7a47a79c231ccea311`, exactly the three tables in
  `tools/audit/specaudit/pass2_portion2/run4/` (`git diff --cached --name-status` showed three `A` lines). Pushed; refs
  agreed.

## 4. The check script's last line, verbatim

```
p2 pass2 run 4: catalogue 10 of 27, rows 355 of 355, hits 63 (new 30), patterns 0, remainder 0, disagreements 11, problems 0
```

It exited 0 on the first run over the finished tables, and again when run after the freeze commit.

## 5. Per REVIEW type

The batch's families, from the blind pass's `COUNT verdict` lines (its report §3): 150 premise rows, 77 constants, 60
derived facts, 68 code rows. As in run 3, a type is answered by family only where its shape cannot occur in a row's
family: DT-1 concerns premise rows, DT-2 constants, and DT-6 cannot occur in a constant, which derives nothing.

| Type | Read at the code | Answered by family | Hits | New | Covered |
|---|---|---|---|---|---|
| DT-1 | 150 (premise) | 205 | 2 | 2 | 0 |
| DT-2 | 77 (constants) | 278 | 13 | 12 | 1 |
| DT-6 | 278 (derived, code, premise) | 77 | 3 | 3 | 0 |
| DT-8 | 355 | 0 | 3 | 0 | 3 |
| DT-9 | 355 | 0 | 4 | 2 | 2 |
| DT-10 | 355 | 0 | 0 | 0 | 0 |
| DT-17 | 355 | 0 | 8 | 2 | 6 |
| DT-19 | 355 | 0 | 2 | 0 | 2 |
| DT-21 | 355 | 0 | 8 | 3 | 5 |
| DT-22 | 355 | 0 | 13 | 1 | 12 |

**Instances of run 1's MECHANICAL types met in review** (no `catalog.csv` line; the check allows them):

| Type | Hits | New | Covered |
|---|---|---|---|
| DT-3 | 2 (H-4-16, H-4-59) | 2 | 0 |
| DT-12 | 1 (H-4-23) | 1 | 0 |
| DT-27 | 4 (H-4-33, H-4-50, H-4-57, H-4-60) | 2 | 2 (F-3-1; F-3-1 with F-2-21) |

How the covered hits were matched, as in runs 2 and 3: every finding of the blind pass that states an instance of a
catalogue type on a batch-3 row was written as a hit covered by it, on the first row in `verdicts.csv` order that names
it (or, for a second mechanism of one finding, on that mechanism's row), its other places in `where`; where a batch-2
finding states the same mechanism it is named beside (F-2-1, F-2-2, F-2-3, F-2-4, F-2-5, F-2-6, F-2-8, F-2-9, F-2-13,
F-2-14, F-2-15, F-2-17, F-2-21, F-2-24). F-3-15 is written twice, as two types (the cue computed inside L2, H-4-10,
DT-19; the cue term on against L2-S37's ruling, H-4-24, DT-22), and F-3-5 and F-3-16 each twice (a DT-22 and a DT-8; a
DT-2 and a DT-8). Findings not written as hits: F-3-17 (class 4, both right; no catalogue instance), F-3-24 (its eleven
rows, recorded by the adjudication's §4, item 1), and F-3-1's places that are run 1's or run 3's hits (§9).

DT-10 found no instance. The insulation claims read: the slice is computed after the decode and leaves it unchanged
(`jointdecoder.h:127-130`; the shared chord cache memoizes a pure function, so the unnamed path is harmless); the record
never re-decodes and never reads the score (`jointnotationrecord.h:49-51`, true at the code); the emission sum's
iteration order (`jointadapter.cpp:46-50`, which names its own false-negative path); the cadence features' independence
of the mode (`jointdecoder.cpp:354-355`, true: the leading tone is eleven semitones above the tonic in both modes); and
the producer's empty exclusion set (`jointnotationproducer.h:70-73`, which names the batch path).

## 6. Every NEW hit, with its proposed class

| Hit | Type | Row or place | What | Arm | Class |
|---|---|---|---|---|---|
| H-4-1 | DT-2 | `jointadapter.cpp:36` | The smoothing constant 1.0: the cited rule fixes no value; the pre-fit gates make smoothing constants fitted. UNFIT. | live | 1 |
| H-4-2 | DT-17 | `jointadapter.cpp:97` | The mode marginal loads under any schema (absent key empty, non-number 0.0) with `loaded` true. | live | 5 |
| H-4-3 | DT-21 | `jointadapter.cpp:133` and 3 more rows | Tag: `FittedAdapter::load`, reached only by tests and three batch diagnostics, to measurement. | live | APPARATUS |
| H-4-4 | DT-22 | `jointadapter.cpp:247` | An even-division leftover arm, which §5's ratified rule forbids; no caller selects it. | live | 1 |
| H-4-6 | DT-1 | `jointadapter.cpp:337` (branch) | The two-fifths band cut is the generator's declared cell definition: FACT, not ASSUMPTION. | live | 7 |
| H-4-7 | DT-2 | `jointadapter.cpp:337` (literal) | The cut's value is hand-chosen in the generator; UNFIT stands, no finding recorded it. | live | 5 |
| H-4-13 | DT-2 | `jointdecoder.cpp:39` | K=6 rested on an unopened "ratified"; §5 names no K, OI-226 records no basis. UNFIT; the header is false. | live | 1 |
| H-4-14 | DT-2 | `jointdecoder.cpp:40` (4) | Owed: read on the production path; S-48 makes the window UNESTABLISHED; quarters, not beats. UNFIT. | live | 1 |
| H-4-15 | DT-2 | `jointdecoder.cpp:40` (480) | Owed: the pinned 480 ticks per quarter. ESTABLISHED. | live | 7 |
| H-4-16 | DT-3 | `jointdecoder.cpp:40` (480) | 480 typed bare here, named `kTicksPerQuarter` in the fact adapter, typed again in the batch tool. | live | 1 |
| H-4-17 | DT-6 | `jointdecoder.cpp:49` | `popcount` written four times (decoder, two legacy copies, the batch tool). | live | 1 |
| H-4-19 | DT-1 | `jointdecoder.cpp:196` | The augmented sixth's tonic root matches the grader's parse of "It6" as I; Ger65 and Fr43 get no root. ASSUMPTION stands. | live | 5 |
| H-4-23 | DT-12 | `jointdecoder.cpp:355` | Cites `probe_decoder._cadence_fired`, which does not exist. | live | 1 |
| H-4-25 to H-4-30 | DT-2 | `jointdecoder.cpp:359`, `:360`, `:382` (two), `:392`, `:393` | Owed: read on the production path; each fixed by a definition. ESTABLISHED. | live | 7 |
| H-4-35 | DT-9 | `jointdecoder.cpp:466` | The slice's rivals include readings the decode's admission refuses, shown as alternatives. | live | 1 |
| H-4-37 | DT-2 | `jointdecoder.cpp:638` | The 100000 radix makes two spans share a cache key at 100000 events or more, silently. | live | 5 |
| H-4-43 | DT-21 | `jointdecoder.h:82` and 8 more rows | Tag: the chord root serves L2's admission and L3's published root: ADD:L3. | live | APPARATUS |
| H-4-48 | DT-17 | `jointdecoder.h:175` | The loader drops the Python reference's STOP on a ticks-per-quarter mismatch. | live | 1 |
| H-4-50 | DT-27 | `jointnotationrecord.h:71` | "lowest-sounding pc" for a field filled from the lowest onsetting note, read live as the bass. | live | 1 |
| H-4-52 | DT-21 | `jointnotationrecord.h:87` and 8 more rows | Tag: nine mixed-unit rows that answer to L3, a charter of their own: WRONG:L3 to CONFIRMED. | live | APPARATUS |
| H-4-58 | DT-6 | `jointnotationproducer.cpp:41`, `:49` | The embedded tables parsed twice per call (the batch tool repeats it). | live | 1 |
| H-4-59 | DT-3 | `jointnotationproducer.cpp:57` | The span cap typed as a bare 4 at six call sites. | live | 1 |
| H-4-60 | DT-27 | `jointnotationproducer.h:48` | Says `--joint-inference` uses `assembleNotationRecord`; it does not. | live | 1 |
| H-4-62 | DT-9 | `jointnotationrecord.cpp:195` | The provenance block is read from constants, not from the adapter that produced the reading. | live | 5 |
| H-4-63 | DT-6 | `jointnotationrecord.cpp:236` | The seventh family and first bass role derived three times (decoder, record, batch tool). | live | 1 |

Classes follow the adjudication and runs 1 and 3. Class 1 is production code against a ruled standard: principle 6 for
the duplicates and copies, the factorization's §5 for H-4-4, H-4-13 and H-4-1, S-48 for H-4-14, the code's own reference
or header for H-4-23, H-4-48, H-4-50 and H-4-60, and L2-S40 for H-4-35. Class 5 is where no specification statement or
decision fixes what the code does (error handling, a radix, the band's value, a rootless chord's root, provenance with a
non-production adapter). Class 7 is a verdict correction where the code is sound and the gap was a reading gap.

## 7. Verdict disagreements

| Row | Blind pass | This pass | Type | Hit |
|---|---|---|---|---|
| `jointadapter.cpp:36:literals:1` (`kAlpha`) | ESTABLISHED | UNFIT | DT-2 | H-4-1 |
| `jointadapter.cpp:337:branches:1` (the key-change band) | ASSUMPTION | FACT | DT-1 | H-4-6 |
| `jointdecoder.cpp:39:literals:1` (`kKeyPruneTopK`) | ESTABLISHED | UNFIT | DT-2 | H-4-13 |
| `jointdecoder.cpp:40:literals:1` (the window's 4) | DEAD | UNFIT | DT-2 | H-4-14 |
| `jointdecoder.cpp:40:literals:2` (the window's 480) | DEAD | ESTABLISHED | DT-2 | H-4-15 |
| `jointdecoder.cpp:359:literals:1` (the fourth, 5) | DEAD | ESTABLISHED | DT-2 | H-4-25 |
| `jointdecoder.cpp:360:literals:1` (the fifth, 7) | DEAD | ESTABLISHED | DT-2 | H-4-26 |
| `jointdecoder.cpp:382:literals:1` (metric class 2) | DEAD | ESTABLISHED | DT-2 | H-4-27 |
| `jointdecoder.cpp:382:literals:2` (metric class 3) | DEAD | ESTABLISHED | DT-2 | H-4-28 |
| `jointdecoder.cpp:392:literals:1` (slot 2) | DEAD | ESTABLISHED | DT-2 | H-4-29 |
| `jointdecoder.cpp:393:literals:1` (slot 3) | DEAD | ESTABLISHED | DT-2 | H-4-30 |

**11 disagreements over 355 rows** (the check script's count line). Eight are the adjudication's owed words (§10); three
are this run's own:

- **H-4-1.** The blind pass wrote "cited, not opened" for `glt.ALPHA`. Opened: the factorization's §5 (option 2a)
  apportions in proportion to frequency and names no constant; `cowork_prefit_gates.md` ratifies one declared α per
  table (its budget rule, line 72) and lists the smoothing constants among the choices fitted inside the training folds
  (its protocol item 3, line 40); `gen_label_tables.py:70` declares 1.0, with no fit.
- **H-4-6.** As run 3's H-3-36: the condition is the cell definition of the table the code reads, written by the same cut
  and declared at `gen_label_tables.py:248` and `:1291`. The literal's UNFIT (H-4-7) is unchanged.
- **H-4-13.** The blind pass wrote "cited, not opened" for "the ratified top-K key prune (K=6, as committed)"
  (`jointdecoder.h:162-163`). The factorization's §5 names no K and reserves another prune (a fitted-mass neighborhood
  on the circle of fifths); `open_items/OI-226.md` records the top-6 prune as entering production with no ratified basis;
  `probe_decoder.py:1018-1028` gives the value as a speed measure for the Python decoder.

## 8. Tag disagreements, counted apart

**Three hits, covering 22 rows:**

- **H-4-3** (4 rows: `jointadapter.cpp:133`, `:140`, `:147`, `:153`): `CONFIRMED -> WRONG:measurement`. The filesystem
  adapter loader; callers are three test files and three batch diagnostics (`batch_analyze.cpp:3978`, `:4121`, `:4533`).
  The precedents are run 3's H-3-35 and F-3-27.
- **H-4-43** (9 rows: `jointdecoder.h:82`, `:95`; `jointdecoder.cpp:187`, `:190`, `:193`, `:196`, `:199`, `:215`,
  `:219`): `CONFIRMED -> ADD:L3`, by the adjudication's §4, item 3. The chord root feeds L2's root-present admission and
  is the root the record publishes and spells in the chord symbol.
- **H-4-52** (9 rows: `jointnotationrecord.h:87`, `:90`, `:91`, `:93`, `:95`, `:97`, `:99`, `:100`, `:153`):
  `WRONG:L3 -> CONFIRMED`. These are rows of the mixed units `RecordSegment` and `NotationRecord` (charters L2 and L3)
  whose code answers to L3. The adjudication's clarification of §4, item 1 (a mixed row whose code answers to its own
  charters is CONFIRMED) was applied there only to the eleven WRONG:L2 rows; applied evenly it reaches these nine too.
  **A tension to rule on:** the adjudication's §3 adopted F-3-25's route of these rows to L3's portion. Under the
  clarification they stay in this portion as CONFIRMED. `SegmentSummary.rootPc` (`jointdecoder.h:115`), in a unit tagged
  L2 alone, keeps WRONG:L3.

**Agreements written as hits:** H-4-41 (F-3-23, three L1 rows), H-4-49 (F-3-27, three measurement rows), H-4-55 (F-3-26,
two L0 rows, L0 not being a charter of the mixed unit). **The two placements' tags** (no rows, not counted here):
`produceNotationRecord` outside to L2 (H-4-56, F-9-39); `assembleNotationRecord` L3 to mixed (L2, L3) (H-4-61, F-9-40).

## 9. Run-1 hits left out as repeats, and other repeats

- **H-1-13, H-1-14, H-1-15, H-1-16** (`jointdecoder.h:124`, `:123`, `:120`, `:122`; DT-5): left out. Their four verdict
  changes (UNCLEAR to TRAPPED) are already in run 1's `disagreements.csv` and are not repeated. H-4-47 (DT-17, F-3-21)
  sits on `:124` for another type and changes no verdict.
- **H-1-12** (`jointnotationrecord.h:101`, DT-5, the augmented-sixth sub-type the write-back never reads): left out; no
  verdict change. H-4-54 (DT-9) sits on the same row for another type.
- **H-1-32** (`jointadapter.h:41`) and **H-1-33** (`jointdecoder.h:43`): F-3-1's DORMANT comments, left out.
- **Run 3's hits, left out as repeats on the same reasoning:** H-3-4 (the cadence feature names typed again at
  `jointadapter.cpp:125` and `jointdecoder.cpp:678-679`); H-3-20 (the chord root derived twice, its places including
  `chromaticRootPc`, `jointdecoder.cpp:196`), which is the blind pass's DUPLICATED verdict on `jointdecoder.h:82`;
  H-3-38 and H-1-35 (F-3-1's places in `jointtables.h`, a batch-2 file).

## 10. The owed items, and what was found

- **The eight zero-weight constants** (the adjudication's §4, item 2): each is read on the production path. The cadence
  term is on (`cad_leading_tone` 0.0171, `jointembeddedartifacts.cpp:139`), and `cadenceFired` computes all four
  features at every boundary; the features these constants feed weigh 0.0. Words given:
  - `:40` literal 1 (4): UNFIT. S-48 of the L0/L1 specification (lines 1421-1449) calls the window's value UNESTABLISHED
    and four beats a provisional stand-in, and the code counts four quarters.
  - `:40` literal 2 (480): ESTABLISHED, the pinned tick resolution.
  - `:359` (5) and `:360` (7): ESTABLISHED, the intervals of a fourth and a fifth.
  - `:382` (2 and 3): ESTABLISHED, the metric-class codes, which the fact adapter names `MC_OTHER_TACTUS` and
    `MC_SUB_TACTUS`.
  - `:392` and `:393` (slots 2 and 3): ESTABLISHED, fixed by the feature order of the names array.

  Each is a DT-2 hit of its own row, with its line in `disagreements.csv`.
- **The two placements** (the adjudication's §3, rule 2), reviewed as if their lines were rows; not counted among the
  355:

  | Function | Code verdict | Deciding literals | Tag I would write | Hits |
  |---|---|---|---|---|
  | `produceNotationRecord` (`jointnotationproducer.cpp:32`, `:63`; declarations `jointnotationproducer.h:74`, `:82`) | SURVIVES | `4`, the span cap (`:57`): **UNFIT** (L2-S7 sets the cap no shorter than the longest annotated span; no fit and no ruling, OI-226) | L2 | H-4-56, H-4-57, H-4-58, H-4-59, H-4-60; places in H-4-12 (`:57`) and H-4-47 (`:59`) |
  | `assembleNotationRecord` (`jointnotationrecord.cpp:176`; declaration `jointnotationrecord.h:161`) | SURVIVES | `0`, the signature reference when none is notated (`:201`): **ESTABLISHED** (no signature is zero fifths); `4`, the seventh family (`:236`): **ESTABLISHED** (a seventh chord has four factors) | mixed (L2, L3) | H-4-61, H-4-62, H-4-63; places in H-4-43 (`:218`, `:231`), H-4-47 (`:205`), H-4-53 (`:249`, `:251`), H-4-54 (`:254`) |

  Both survive because the retirement map names no joint-estimator code and both are on the in-app record path.
- **Already recorded, not repeated:** run 3's eleven WRONG:L2 rows (H-4-52 concerns nine other rows).
- **The §4, item 5 filing for batch 3.** Missed comment findings are H-4-50 (`jointnotationrecord.h:71`), H-4-60
  (`jointnotationproducer.h:48`) and the false "ratified" at `jointdecoder.h:162-163` (inside H-4-13). F-3-1's remaining
  places are H-4-33 (`jointdecoder.h:156`) and H-4-57 (`jointnotationproducer.cpp:40`). The stale reference is H-4-23
  (`_cadence_fired`). Every other reference in the five files and the two placements resolves: the factorization
  (§3, §5), the notation output-surface contract (§1, §2, §3.1 to §3.6), `cowork_notation_adoption_increment.md`, and in
  the Python `FittedAdapter`, `_safe_log`, `_ROLE_TO_FIGURES`, `_first_present`, `Vocabulary`,
  `CHROMATIC_COMPLETION_KEYS`, `_PC_KEYNAME`, `weighted_content`, `score_segment_content`, `cadence_at`,
  `_fermata_cadence_ctx`, `_segment_posterior`, `decode_piece`, `chromatic_root_pc`, `glt.ALPHA`, `LOG0_FLOOR`,
  `gen_note_tables._MC_INV` and `_MV_INV`, and `gen_fermata_boundary.event_ferm_ctx_flags`.
- **Run 3's §12, point 7** (the missing-factor term weighted by the `emission` weight): read against the factorization's
  §2, which puts the missing-template-tone penalty *inside* `P_emit`, normalized per event of segment length. The code's
  `f.missing * w.get("emission")` (`jointdecoder.cpp:348`) and its per-event factor (`:326`) agree; no hit.
- **The blind pass's own self-check points for batch 3** (its report §6): point 2 is the owed item above; point 3 (the
  numeral's edge) is inside H-4-53; point 4 (the mixed-row reading) is H-4-52; point 6's mappings are the covered hits;
  point 7 (the double load) is H-4-58; point 8 (`jointweights.h:35-37`) is run 3's H-3-7. Point 5 (no declaration rows
  for multi-line declarations) was not filed; see §13, point 4.

## 11. New problem types proposed

1. **A grader's convention adopted as a model rule.** The model takes a rule from the grading instrument's parsing, so
   the instrument's artifact becomes a premise of the inference, and the grade can no longer see it. Instance: H-4-19.
   The augmented sixth's root is the tonic because the grader's regular expression reads "It6" as degree I
   (`dcml_parser.py:133`); that root then gates admission and is published. Distinct from DT-9 (a proxy read for a
   target) and DT-1 (an unchecked premise): here the premise was checked, against the instrument and not against the
   music. Signature: for every model convention whose comment says it matches the grader or the ground truth, trace the
   grader's code for it and classify it as a musical rule or a parse.
2. **Not a new type: a sharper signature for DT-2.** A comment that certifies a constant as ratified, established or
   fitted is a provenance stamp; H-4-13's stamp is false. Proposed: grep comments for those words beside constants and
   check each against the decisions register and the fit records.
3. **Not a new type: more instances for run 3's proposal to widen DT-23 to analysis code:** H-4-2 (a marginal of any
   schema loads) and H-4-48 (a STOP the reference makes, not ported). Both are filed under DT-17.

These are proposals; `DEFECT_TYPES.md` is not edited.

## 12. What would go to open-items rows

This run writes no row. These are the matters a row would carry:

1. **Production, NEW:**
   - H-4-13 and H-4-1: the key-prune size and the smoothing constant; H-4-13 joins OI-226.
   - H-4-14: the cadence window.
   - H-4-4: the even-division arm.
   - H-4-35: the slice's rivals, inconsistent with the decode's admission.
   - H-4-48: the loader's missing STOP.
   - H-4-2: the marginal schema.
   - The duplicates and copies: H-4-16, H-4-17, H-4-58, H-4-59, H-4-63.
   - The comments: H-4-23, H-4-50, H-4-60.
   - H-4-62: provenance.
   - H-4-37: the radix.

   They move with the extraction and refit where they touch the model (the adjudication's caution (1)).
2. **The eleven verdict corrections**, for the audit's error estimate (P6).
3. **The audit's apparatus:**
   - The tag routes H-4-3, H-4-43 and H-4-52, and the tension of §8 between the adjudication's §3 route for F-3-25 and
     its own clarification of mixed rows.
   - The inventory's missing declaration rows for multi-line declarations (the blind pass's point 5; unfiled here, §13,
     point 4).
4. **For the inventory of decisions never taken (class 5):** H-4-19 (a rootless chromatic chord's root), H-4-7 (the band
   cut), H-4-2, H-4-37, H-4-62.
5. **For P4's counts (DT-7, read at the code):**
   - The even arm (`jointadapter.cpp:247`, never fires).
   - The radix collision (`jointdecoder.cpp:638`, unreached below 100000 events).
   - The three zero-weight cadence features (computed at every boundary, adding 0.0).
   - The backtrack's defensive `break` (`jointdecoder.cpp:863`).
   - The record's fallback `classFromKey` (`jointnotationrecord.cpp:221`, unreachable while every class key comes from
     the vocabulary).
6. **Met in other files, for their runs:**
   - `sectionrecordadapter.cpp:252` gives the chord's bass as the root when nothing onsets at the segment's first event,
     so a held bass becomes the root.
   - `jointnotationrecord.cpp:79` and `:137` re-implement `normalizePc` by hand.
   - The fact adapter's comment (`jointfactadapter.cpp:51-52`) says the module STOPs on a tick mismatch, which the C++
     does not do (the other half of H-4-48).
   - The batch tool's `--joint-inference` writer (outside every batch, production by rule 8) re-derives the numeral, the
     quality and the symbol instead of reading the record (H-4-60, H-4-63).

## 13. The self-check (act 6)

Done after the freeze commit, by re-reading `docs/rules/self_check.md`, the three committed tables (`git show --stat`
listed exactly them; the check script, run again at the freeze, printed the same count line) and the code behind the
claims they rest on. **No table was changed.**

1. **Rule 3, kept with these departures.** The shell ran `date -Iseconds` and `python --version` for §1's values,
   `mkdir -p` to make check 7's empty folder, and `tail -1` on the piped output of the check script's post-freeze run.
   None of these read a repository file. One Grep over `portion2_rows.csv` returned more than the harness shows inline,
   and the harness saved it outside the repository. That file was not opened; the rows were read by narrower Greps.
2. **"One plain sentence" not kept.** Rule 8 asks every hit whose unit the settle table lacks, or whose witness is a
   collision, to say how its arm was traced, so most texts end with an "Arm:" sentence. The tag hits open with the tag
   sentence act 3, item 4 requires.
3. **Type choices made by judgment:**
   - H-4-32 (the fit rule) is DT-8 and could be read as DT-9.
   - H-4-50 is DT-27 under the instruction's gloss (a comment the code contradicts) rather than an arm word, and could be
     DT-9.
   - H-4-13 holds the false "ratified" comment inside a DT-2 hit rather than as a separate comment hit.
   - H-4-2 and H-4-48 are DT-17 because DT-23 is not available (§11, point 3).
   - H-4-40 writes the decoder file's co-location as DT-19 on two TAG findings, as run 3 did with H-3-31.
4. **Instances met and not filed:**
   - The blind pass's self-check point 5: the inventory has no declaration row for eleven multi-line declarations
     (`load`, `loadEmbedded`, `priorTerms`, `emissionLogp`, `bassLogp`, `katzQuery`, `apportion`, `firstPresentDist`,
     `computePosteriorSlice`, `segmentContentScore`, `decodePiece`). This is a DT-26 apparatus instance of run 3's
     H-3-40 shape (under `tools/audit/`, so a hit). It was neither checked at `gen_inventory.py` nor filed.
   - The relation-cell premise at `jointadapter.cpp:243` (ASSUMPTION) was read; whether a pooled relation bucket can
     serve more than one queried cell was not settled, so no hit; its ASSUMPTION stands.
5. **H-4-16's places.** The 480 is also MuseScore's `Constants::DIVISION` (`src/engraving/types/constants.h:105`, read
   after the freeze). H-4-16 names the fact adapter's constant and the batch tool, not that definition.
6. **Checked after the freeze, and held:**
   - H-4-19's grader function is the one the When-in-Rome path calls (`parse_rntxt_file`, `dcml_parser.py:579`).
   - H-4-17's legacy copy at `regiontoneprimitives.cpp:288` lies inside `detectOnsetSubBoundaries` (lines 280-370),
     legacy-only by rule 8.
   - The texts' line citations were read at the code while writing (the check script resolved every `where` place).
7. **Arms.** All 63 hits are `live`. The traced chains run through `decodePiece` and `produceNotationRecord` to the
   notation bridges. For H-4-3 and H-4-48 they run through the batch tool's joint diagnostic options, which rule 8 counts
   as production. The settle table's witnesses for `chromaticRootPc`, `ChordInfo`, `ChordCache::get` and
   `FittedAdapter::weights` are name collisions (`setupConnections`, `load@appmenumodel.cpp:62`); the texts say so.
8. **Checked and found in order:**
   - No source file, test, golden, specification, catalogue or record was edited; `src/` has no change.
   - The repository changes are the two landing records, the three frozen tables and this report.
   - The tables carry no measured value. They carry only the weights the embedded artifact states
     (`jointembeddedartifacts.cpp:139`), read at the artifact.
   - A search of the three tables for common British forms found none.

## 14. Files read, departures from §2, and the conditions of the session

- **Read as §2 lists:**
  - The boot reads: `CLAUDE.md` (loaded by the harness) and `STATUS.md` (its head, lines 1-80).
  - The instruction, `docs/rules/bash_rules.md` and `docs/rules/self_check.md` (both before act 3).
  - The catalogue and protocol: `cowork_audit_protocol.md` lines 1-176, `DEFECT_TYPES.md` whole,
    `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2, and `cowork_spec_code_audit_adjudication_method.md`.
  - Run 1: its `catalog.csv`, `hits.csv`, `disagreements.csv` and report.
  - The blind pass's batch-3 tables: `verdicts.csv` (all 355 rows) and `findings.csv`, with its report.
  - The adjudication `.md` and its batch-3 and F-9-39/F-9-40 lines of the `.csv`.
  - The rulings log's entries of 2026-12-16, 11:17 to 20:39, and of 2026-12-17, 22:49 and 22:52.
  - `portion2_rows.csv` at the batch's files, and `settle_reading_c.csv` at the batch's units.
  - `tools/param_manifest.json`, by Grep: no joint-estimator constant.
  - `tools/batch_analyze.cpp`: by Grep at the joint callers, and lines 4700-4819 and 5205-5249.
  - The five batch files and the two placements' files whole.
  - From the specifications: S-48 of the L0/L1 specification, and L2-S24 and L2-S25 by Grep.
- **Read beyond §2:**
  - Run 3's report and `hits.csv`.
  - `cowork_joint_estimator_factorization.md` §2 to §5.
  - `cowork_prefit_gates.md` lines 22-79.
  - `open_items/OI-226.md` and `OI-244.md`.
  - The Python, by Grep and at the cited lines: `probe_decoder.py` (lines 355-394, 655-683, 1005-1053, and the reference
    at 1394-1402), `gen_label_tables.py` lines 60-79, and `dcml_parser.py` lines 112-167.
  - `jointfactadapter.cpp` lines 44-57, and `jointprimitives.cpp` lines 575-622.
  - `notationcomposingbridge.cpp`, `sectionrecordadapter.cpp` and `regiontoneprimitives.cpp`, by Grep.
  - `src/engraving/types/constants.h` by Grep, after the freeze.
- **Not read:**
  - The other batches' `findings.csv` whole. The F-2 ids cited were taken from run 3's `hits.csv` and the check script
    validated them.
  - The tag tables beside the row list. Tags were read from `portion2_rows.csv` and checked at the code.
  - The L2 and L3 specifications whole. The covered hits cite the statements their findings cite, and the new hits rest
    on the factorization, S-48, the pre-fit gates and the code.
  - `OPEN_ITEMS.md` and `DECISIONS.md` (no row, no decision; OI-226 was read at its own file).
- **The session's context, declared and not established (principles 18 and 24):** the harness loaded `CLAUDE.md` and the
  user's auto-memory index (`MEMORY.md`, one-line pointers) before the first tool call. No memory file was opened.

## 15. What did not happen

- No row outside batch 3 was reviewed. The matters of other files are recorded in §12 and not filed.
- No branch's fires were counted (P4 is a separate run). No build, test or measurement of the analysis was run.
- Nothing was changed but the landing records, the three tables and this report: no code, specification, catalogue,
  tool, golden or other record. `STATUS.md` was not updated. No open-items row and no decisions-register entry was
  written.
- No table was changed after the freeze commit; the self-check's points stand here only.
- Nothing was decided or certified. Every class, the eleven verdicts and the three tag routes in the tables are
  proposals for the Cowork side. The portion's certification waits on runs 5 to 9, P4's run and the user.
- The modified `tools/audit/claude_md_finer_archive.json` and the paths untracked at the start were left alone.
