# The Cowork side's adjudication of the second pass over the second portion (L2), 2026-12-18

> Cowork, Opus (`claude-opus-5-5`). The pass: nine runs, ruled 2026-12-17 22:52. Run 1 (the sweep) landing
> `4ed6fa6a6e`, freeze `39ec07dbef`, report `de211aee5a`; runs 2 to 9 over batches 1 to 8, last report `af59513131`
> (run 2's first issue stopped at a first check, report `d6c3813b67`). Per-hit table beside this file:
> `pass2_adjudication_portion2_2026_12_18.csv` (412 hits: hit, type, address, arm, covered_by, proposed class, group,
> route). Nothing here edits a frozen table.
>
> **RULED 2026-12-18, 12:31, "as recommended"** to the four questions of §10 (the rulings log, that entry).

## 1. At the objects

Each run's tables were re-checked on a clone of the central repository at its freeze commit with the landed
`p2_pass2_check.py`; every count line matches the run's own and every run has 0 problems:

| Run | Batch | Rows | Hits (new) | Verdict disagreements |
|---|---|---|---|---|
| 1 | all (mechanical types) | 2,643 | 44 (24) | 4 |
| 2 | 1 | 381 | 61 (17) | 0 |
| 3 | 2 | 376 | 40 (18) | 2 |
| 4 | 3 | 355 | 63 (30) | 11 |
| 5 | 4 | 421 | 21 (8) | 0 |
| 6 | 5 | 367 | 53 (30) | 0 |
| 7 | 6 | 273 | 48 (24) | 0 |
| 8 | 7 | 213 | 39 (24) | 0 |
| 9 | 8 | 257 | 43 (31) | 2 |
| | | | **412 (206)** | **19** |

Read at the code for this record: `jointdecoder.cpp:39` (`kKeyPruneTopK = 6`) and the header's "ratified top-K key
prune (K=6, as committed)" (`jointdecoder.h:162-163`); `jointadapter.cpp:36` (`kAlpha = 1.0`, `// glt.ALPHA`);
`sectionrecordadapter.cpp:63-80` (both exposure gaps, each commented "NOT a fit", matched to the firing rate of a
legacy hand-set bar). All hold as the runs state.

## 2. The 19 verdict disagreements, and the error estimate

- **8 owed by the adjudication's §4, item 2** (run 4: the zero-weight cadence constants, 7 ESTABLISHED, the window's 4
  UNFIT). Already counted as blind-pass errors at the adjudication.
- **4 settled by reach the blind pass could not read** (run 1: four decode-result fields UNCLEAR to TRAPPED, once the
  batch tool was read). UNCLEAR was the right word for what that pass could see; not counted as errors.
- **7 new blind-pass errors:** two premises given no ground that the generator or fit tool grounds (H-3-19, H-4-6,
  ASSUMPTION to FACT); one premise written UNCLEAR, a word premises do not take (H-3-36, to FACT); four constants called
  ESTABLISHED on a citation the pass did not open (H-4-1 `kAlpha`, H-4-13 `K=6`, H-9-1 and H-9-2 the exposure gaps, all
  to UNFIT). On the exposure gaps: matching the firing rate of a hand-set bar transfers the bar's lack of a fit, so
  UNFIT is right.

**Error estimate for the portion's verdicts:** 15 wrong of 2,643 (0.6%; Wilson upper bound 0.9%), against the 5%
threshold. The verdicts stand, corrected by the 19 lines of the runs' `disagreements.csv`.

## 3. The 206 new hits, by the routes ruled 2026-12-17 22:49

| Group | Hits | Route |
|---|---|---|
| A. Production code against the ratified L2 (class 1) | 35 | Into the fix plan |
| E. Comments the production code contradicts (class 1) | 15 | Comment rows, corrected with their code |
| C1. Legacy arm only (class 6) | 77 | No fix; retires with the legacy arm, after its harvest |
| C2. No production caller (class 6) | 34 | No fix while unwired; owed before any wiring |
| D. The audit's own apparatus | 21 | Rowed, not surfaced (D-438), except the inventory gap below |
| F. Specification silent, or both right (classes 5 and 4) | 13 | The phase-3 inventory |
| G. Illusory, a verdict correction only (class 7) | 11 | No action beyond §2 |

The 206 covered hits restate findings already sorted on 2026-12-17. **Group A in brief:** reference tables typed
again instead of read from one source (the scales, the collections, the chord templates, the numeral-to-degree map,
the four cadence feature names, the span cap, 480 ticks); the chord root derived twice (pitch class and spelling) and
the record assembly re-deriving the decoder's family and bass role; two load failures reported as success
(`buildTables`, `selectedWeights`); the posterior slice re-scoring readings the decode never admits (rivals the app
shows); the note-events loader not stopping on a corpus whose ticks per quarter is not 480; the even-division arm the
ratified rule forbids; `K=6`, `kAlpha` and the exposure gaps unfitted; the key-area confidence holding two scales;
the bass pitch class falling back to the root while its spelling stays empty; L2's record adapter calling L3's
key-area grouping; L2's chord header declaring the write-back's formatters; and four user-visible notation-bridge
faults (the pivot lookahead assuming four quarters per region, a tuplet-ending selection writing past its last note,
the enclosing key area promised to the status bar and menu and never filled, the pickup bar's first note classed as a
downbeat). As before, every group-A change inside the joint estimator moves with the extraction and a refit.

## 4. Tags

- **Accepted:** run 2's H-2-23 (the two `bounds()` maps, their range literals and `ParameterBound`'s fields, 165 rows:
  an optimizer's search ranges read only by a test) to measurement, as the parameter-override registry went; run 6's
  routes (`kUpper`, `kLower`, `makeResult` to write-back; the `paramoverride.h` include to measurement); the `ADD:L3`
  marks of runs 3, 4, 5 and 9 (27 rows in run 9, owed by §4, item 3).
- **Not accepted:** run 3's and run 4's routes of the identity weights, the disk loader and `FittedAdapter::load` to
  measurement. They rest on reading C's "diagnostic options are tests"; the adjudication's §1 (ruled 22:49) counts the
  batch tool's joint diagnostics as production. The rows stay L2.
- **For the user:** nine rows of the mixed record units that the adjudication's §3 sent to L3. Its own clarification
  for mixed rows (a mixed row whose code answers to its own charters is `CONFIRMED`), applied evenly, keeps them in
  this portion as `CONFIRMED` (run 4). Recommended: `CONFIRMED`, in this portion.

## 5. The inventory generator's gap (apparatus with a consequence)

Three runs found rows missing from the inventory: a class or struct whose opening brace is on the next line (MuseScore's
own style) gets no field rows (H-3-40); members with brace initializers get none (H-2-61); multi-line declarations get
none (run 4's self-check). A rough count over the portion's 72 files: 12 such classes holding about 52 members (for
example `JointTables` 15, `FittedAdapter` 10, `ChordSliceDecoder` 9, `LabelClass` 6), plus the 4 brace-initialized fields
and about 11 declarations: **some 65 rows, about 2.5% of the portion,** and the first portion is likely touched too.
Rule 3 (an enumeration is complete only over the whole tree it answers for) bars certifying a portion with a known
hole. **Recommended:** one small run fixes the generator, reconciles its output against a compiler's list of record
members (run 2's proposed DT-26 signature), and lists and audits the missing rows of the first two portions (verdict,
then the review types), before this portion's P4 run.

**Measured after the ruling (2026-12-18).** The fix (`tools/audit/gen_inventory.py`, `extract_fields_and_decls`) was
reconciled against a compiler's list (libclang 18 over the 68 headers of population A, with empty stubs for missing
includes, as the settling step did): every field statement the compiler lists (1,218) is a row, and every function
declaration, two defaulted destructors aside (`= default`, which the compiler counts as definitions). The forms the
first version missed: a brace on a later line than the type's name; a one-line struct; brace initializers and array
bounds; a field whose type has parentheses inside template brackets (`std::function`); a field or declaration over
several lines; several trailing qualifiers (`const override`); operators; a default argument `= {}`. Thirty-seven
rows the first version gave are statements, not members or declarations (calls inside inline bodies, `using`
aliases, one-line definitions, a declaration's second line); 15 are rows of the first two portions, listed in
`scripts/gap_rows.py`; their verdicts are void (apparatus, no fix). The rows missed outside the exempt code: **21 of the
first portion, 65 of the second, 273 of later portions** (`tools/audit/specaudit/gap_rows.csv`); 105 more fall in
exempt code. The run audits the 86 of the first two portions; the 273 go to their portions. The inventory's committed
outputs and the caller scan, which use the same function, are regenerated at portion 3's opening.

## 6. New problem types proposed by the runs

Recommended for the catalogue as DT-28 to DT-31: **divergent redundant fields** (one fact in two fields written from
different sources; run 1, with instances in runs 1 and 9); **one parameter, two roles** (one value read as different
quantities by two consumers; run 2); **a grader's convention adopted as a model rule** (run 4, the augmented sixth's
root); **a claimed identity true only in part** (a comment saying two computations agree exactly; run 5, with
instances in runs 6, 7 and 8). And three widenings: DT-23 (silent failure) to analysis code (runs 3 and 4); DT-26's
signature to an independent parse (run 2, §5 above); DT-27's and DT-2's signatures to the comments' named units and
certifying words (runs 1 and 4).

## 7. Points the runs left for routing

H-1-1's text claims a test that does not exist (the hit stands as a copy, its claim does not); eight run-1 hits carry
`live` by a file-scope clause where the code is legacy-only (C1 above); the settle table's name-collision chains (runs
3 and 7) and its missing record-arm units (run 2): apparatus, to be repaired before portion 3's settling; the mode-prior
settings on the preferences page reach only the legacy path (run 8); the implode emitter tests minor keys against the
natural-minor scale, so a chord with the leading tone never counts as in a minor key there
(`notationimplodebridge.cpp`, outside this portion; run 5), into the fix plan with the write-back; the comment
`keycollectionprobe.h:52` (run 7, outside); the "byte-for-byte" claim at `regionanalyzer.cpp:383-385` (run 9,
unchecked, legacy).

## 8. The harvest (ruled 2026-12-18, 12:04)

Done for the first two portions by the thread "Find useful code missing from specs" (2026-12-18, 11:48), the short
list for the sign-off: (1) **a cost on leaving a key in its first two or three chords, fitted from data**, measured
12:06 on the 326 chorales: the annotations almost never end a key after 1 chord (0.8%) or 2 (5%), the live decode makes
637 of 2,265 key areas 1 or 2 segments long and gets them right 22% and 48% of the time, and giving each 1-segment area
the key before it raises key accuracy 77.4% to 78.6% (in-sample); the legacy 5-chord minimum lowers it by about 8 points.
L2-S31 rules such a term out as written: a phase-3 candidate needing a ruling. (2) The learned key-change cost with
its own parallel and relative entries, and (3) raised vii° and vi° in minor: already on the phase-3 list. (4) The
legacy 21-mode detection and style presets: a test bed for adding modes, not the method. (5) The only code that reads
fermatas, breaths, bar lines and tempo changes (`phraseboundaryview.cpp`): reused when L1 is built, before the legacy
code is deleted. (6) The tuplet chord-symbol stacking fix (`harmonicsegmenter.cpp`): into the write-back
specification. Eight other candidates rejected (in that thread).

## 9. What is left for the portion

The inventory-gap run (§5, ruled), P4's fire counts over the portion's branches (a run with a build and the
default-off counter, as in the first portion), then the user's sign-off.

## 10. The questions put to the user (2026-12-18, 12:30)

(1) Adopt this adjudication as written, with the rejection of runs 3 and 4's routes to measurement (§1 counts the joint
diagnostics as production)? (2) Keep the nine mixed record rows in L2 as `CONFIRMED`? (3) Add DT-28 to DT-31 and the
three widenings of §6? (4) Fix the inventory gap before P4 (§5)? Recommended: yes to each. **Ruled 12:31: as
recommended.**
