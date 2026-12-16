# The adjudication of the first portion's findings (the Opus rewrite), 2026-12-16

> Cowork, Opus. The findings are the rewrite's 79 (`tools/audit/specaudit/rewrite1_portion1/findings.csv`, frozen at
> `4b77b537b6`; report at `2a207b8acc`). Method: `cowork_spec_code_audit_adjudication_method.md` (the arm question
> first, then sort by standard, then class). Arm: `records/cowork/audit_settling/out/settle_reading_c.csv` (reading C,
> ruled 11:17), with ARCHITECTURE.md for the joint arm (production on both surfaces since 2026-07-27). The per-finding
> table is `adjudication_rewrite1_portion1_2026_12_16.csv` beside this file. Nothing here edits code or a frozen table.

## 1. What was checked first

- **The findings hold at the code where checked.** Eight were read at their lines: F-2 (`Note::tpc()` follows the
  concert-pitch display switch, `engraving/dom/note.cpp:700-703, 826-829`), F-4 and F-5 (`buildAdapterFacts` filters
  only grace, duration and excluded staves, and takes every tie-unresolved onset and release as a boundary), F-6 (silent
  stretches dropped), F-7 (measure-0 notes dropped in `Piece::prepare`), F-8 (`beatClass`), F-11 (`priorLogp` keyed on
  the declared mode), F-22 (`rtick2beatType` gives DOWNBEAT at rtick 0). All eight held.
- **The standard.** The L0/L1 specification is RATIFIED (its banner, Rulings 64 to 77), so for this portion the first
  of the three standards applies: where it states the rule, the specification is the authority and the code moves.
  The L2 specification is ratified; the L3 specification is not.

## 2. The sort (79 findings)

| Group | Findings | Outcome |
|---|---|---|
| A. Live code against the ratified specification | 37, and F-30's live part | Class 1 (specification right, code wrong). Into the fix plan; F-27 and F-34 are rows only (no behaviour changes) |
| B. L1's published items not yet built | 23 | Class 1 of the MISSING kind: the ratified L1 surface was never built. Into the fix plan as one item, "build L1's published surface" |
| C. Code reached only through the legacy arm | 8, and part of F-30 | Class 6 (dormant arm). No fix; it retires with the legacy arm (OI-180, R5/R6) |
| D. Tags and outside units (apparatus) | 7 | Rowed, not surfaced (D-438). F-18's three rows go to L2's portion. F-40 is resolved (below) |
| E. Specification silent, or another layer | 3 | F-1 and F-14: decisions never taken (class 5), for the phase-3 inventory. F-33: L3, carried to L3's portion |

**Three corrections to the pass, from the arm question.**

1. **F-23 and F-39 are narrower than written.** The slicer (`changePointSlices`) and `collectNoteChangeTicks` are
   reached only through `analyzeRegions`, so of the "three change-point producers in production" only the joint
   lattice is live (beside the note model's own events). Of the three metric-class homes, two are live (scoreharvest's
   `safeBeatType`, reached through `weightedPcView` from `analyzeSectionFromRecord`, and the joint `beatClass`);
   `isOnBeat` is legacy. This settles the self-check's point 5.
2. **F-28 and F-29's live claims fail.** `detectOnsetSubBoundaries` and `detectBassMovementSubBoundaries` have two
   callers in `src/`: `regionanalyzer.cpp` (legacy) and a wrapper in `notationcomposingbridgehelpers.cpp` that nothing
   calls. The settling table marks them live only through that wrapper (its known limit 2, names outside the module).
3. **F-40 needs no placement.** `NoteModel::extend` is reached only through `analyzeRegions`; reading C leaves it out
   of the audit, so the row list is right not to carry it.

**One caution the fix plan must carry.** The joint adapter's facts are built for parity with the training extraction
(`gen_note_events`, music21's grid), and the fitted tables were learned on them. Every group-A fix in the joint adapter
or the prior (F-4 to F-11, F-24 to F-26, F-32, F-36, F-37) changes the model's inputs, so it moves together with the
extraction and a refit, and is measured, never as a code edit alone.

**One caution about group C.** `collectMarkerTicks` is the only code that reads the notated boundary marks (fermata,
breath, bar lines, tempo, key-signature changes). It is legacy-only, so when the legacy arm retires nothing will read
them; group B's L1 build has to supply them before that.

## 3. The self-check's points

1. **Re-searched by the code's names** (`Volta`, `repeatStart`/`repeatEnd`, `BarLineType`, `Breath`, `Fermata`,
   `TempoText`, `Pedal`, `provisional`, `establish`, `clipped`/`entered`/`loadedStart`) over `src/composing/analysis`
   and the bridges. No published item answers S-40, S-41, S-42, S-52 or S-54. Found besides: `BoundaryCue` in
   `grouping/groupinglayer.h:79` (an enum nothing assigns) and clip marks at consumers (`clippedBySelectionEdge` in the
   chord-slice decoder, legacy, the function resolver and the texture classifier), which are not L1's span edges.
   The ABSENT outcomes stand.
2. **Copied constants:** filed now as one row. Live copies: 480 at `jointfactadapter.cpp:53` and `4*480` at
   `jointdecoder.cpp:40`; the Jaccard 0.25 and the two-quarter gap copies are legacy (R6).
3. **The back-edge** (`jointfactadapter.h:31`, the joint L1 fact types declared in the decoder's header): filed now,
   with F-35 under the fix plan's layering item.
4. **S-9:** LOCATED stands. The adapter passes the key signature through to L2's prior; no L1 output depends on it.
5. Settled above (correction 1).
6. Never-firing branches: for P4's fire counts.
7. Stale comment anchors: one row.
8. The 1,000,000-iteration guard: the verdict stands.
9. F-12 is split in the fix plan into the two staff-predicate redefinitions and the per-consumer re-statements.
10. Three British spellings in the frozen tables: left as frozen; noted.

## 4. What it needs from the user

The sort is mechanical under the ruled method, except three points, put on the decision surface:
(1) adopt the sort and its routes; (2) F-1 and F-14 go to the phase-3 inventory of decisions never taken; (3) F-2, the
transposed-display spelling, is a live wrong input for any transposing part shown transposed: keep it in the fix
plan's order (after the audit) or fix it now as a one-off.

Next after the ruling: P8's second pass (the catalogue) and P4's fire counts for the portion.
