# The adjudication of the second portion's findings (L2), 2026-12-17

> Cowork, Opus, the session started 07:14. The findings are the blind pass's 212: 172 from runs 1 to 8
> (`tools/audit/specaudit/portion2/batch1/` to `batch8/findings.csv`) and 40 from run 9 (`batch9/`), all frozen and
> re-checked on the clone with 0 problems. Method: `cowork_spec_code_audit_adjudication_method.md` (the arm question
> first, then sort by standard, then class). Arm: reading C (`records/cowork/audit_settling/out/settle_reading_c.csv`)
> and, new here, the batch tool's own source, read for the first time in this portion (§1). The per-finding table is
> `adjudication_portion2_2026_12_17.csv` beside this file. Nothing here edits code or a frozen table.

## 1. The arm question, settled at the batch tool

Every run was barred from `tools/` and said which verdicts rested on what the batch tool reaches. Read now
(`tools/batch_analyze.cpp` at `0fc996936a`):

- **`--joint-inference`** (`main` 5603-5618) calls `runJointInference` (4776), which calls only the joint module:
  `buildAdapterFacts`, `decodePiece`, `JointTables::loadEmbedded`, `FittedAdapter::loadEmbedded`, `selectedWeights`,
  and the render helpers `jointRenderRn`, `jointOursQuality`, `jointChordSymbol`.
- **The joint diagnostic options** (5215-5243) call only the joint module too, but two of them use
  `identityWeights()` and `FittedAdapter::load` / `JointTables::load` from an artifact folder, and three use
  `loadPiecesFromNoteEvents`.
- **Everything else** in the function folder, the slice decoder, the key decoder, `decideJointKey` and the cadence
  anchor is reached from the batch tool only through `writeJson` on the default pipeline (`--dump-joint-key`,
  `writeL5Json`, `writeTonicizationJson`, `classifyRelationalLabel` at 1289), or through other diagnostics. That is
  the legacy arm or the tests by the ruled definition.

**So the passes' reach claims hold, with one exception:** run 2's DEAD on the identity weights. `jointweights.cpp:36`,
`:51`, `:58` and `jointweights.h:45` are read on a production path (the two joint diagnostics) and are fixed by
definition (the identity 1.0; the list of thirteen names): **ESTABLISHED**, recorded here as corrections (the frozen
table is not edited). `:44` stays DEAD (both writers set all thirteen names, so the default is never read). One of the
four fell in the P6 sample, which now reads 1 in 120 (Wilson upper bound 4.6%, still under 5%: the verdicts stand).
Run 9's two places marked `batch tool reach unchecked:` are both the slice decoder, which no production path reaches.

## 2. The sort (212 findings)

| Group | Findings | Outcome |
|---|---|---|
| A. Production code against the ratified L2 specification | 70 | Class 1. Into the fix plan |
| B. L2's published reading not built | 24 | Class 1 (MISSING). Into the fix plan as one item |
| C1. Legacy arm only | 39 | Class 6. No fix; retires with the legacy arm (OI-180, R5/R6) |
| C2. No production caller (function folder, chord-slice decoder) | 29 | Class 6. No fix while unwired; owed before any wiring |
| D. Tags and outside units (apparatus) | 33 | Rowed, not surfaced (D-438) |
| E. Comments the production code contradicts | 13 | Class 1, rows only (no behaviour change) |
| F. Both right, differently | 4 | Class 4: not adjudicable by the audit; phase-3 inventory |

**The standard.** The L2 specification is ratified face by face (its banner, 2026-10-13 and 14), so for groups A, B
and E the first standard applies: the specification states the rule and the code moves.

**Group A in brief.** The production joint estimator departs from the ratified L2 in its core: a tonality of 24
pitch-class keys with a fixed spelling map (L2-S1, S6); chord membership on unspelled pitch classes and a member always
a chord tone (S10, S23); German and French sixths given the Italian sixth's members, and no root for the Neapolitan
(S4); applied chains of depth two unreachable (S5); candidates cut before scoring (six keys per span, root present,
four events per span; S2, S3, S7, S10, S36); the declared-mode tag read with weight 1.0 (S17); cadence cues computed
inside L2 (S37, S47); content scores published as confidence and as rivals' weights (S40, S45); the root pitch class
and spelling published as fields (S27); the bass read from the lowest attacked note (S28); the write-back turning an
augmented sixth into Major and dropping the degree's alteration and target. Duplicates are kept as separate rows and
cross-named in the table.

**Group B** is L2's published reading itself: spelled tonics, the figure, per-event assignments with their relations,
masses over whole readings with rivals, cut-off and withheld mass, ties, silence with its reason, establishment
status, repeat junctions, the key-signature lean at each signature change, duration in the content term, grace notes
and ornaments as evidence.

**One correction to the pass, from the ratified text.** F-1-17 (windowed publication includes whole segments) was
proposed BOTH-RIGHT; F-9-38 is the same gap, CODE-WRONG. L2-S48 states the publication covers exactly the working span,
so it is class 1 (group A).

**Two cautions the fix plan must carry.** (1) As in the first portion: every group-A or group-B change inside the joint
estimator changes what the fitted tables were counted on, so it moves with the extraction and a refit and is
measured, never as a code edit alone. Groups A and B together amount to rebuilding the estimator to L2's reading, not
to patching it. (2) Group C2's code (the function folder's resolver, relational labels and tonicization, and the
chord-slice decoder) is not on any production path today but carries many of the same departures; it must not be
wired in as it stands.

## 3. Apparatus (group D)

- **Placements owed by rule 2:** F-9-39 (`produceNotationRecord`, tagged outside, fixes L2's span cap and the
  signature it passes) and F-9-40 (`assembleNotationRecord`, tagged L3, carries L2's reading and its rival slice)
  join the portion; their rows are owed in pass 2.
- **No placement owed:** F-1-1 (`appendCappedAlternatives`), F-1-2 (`analysistypes.h` 931-934) and F-6-1
  (`collectionMask`) are settling-exempt (legacy only); F-5-21 (`functionmodulation`) is reached only through the
  unwired function folder.
- **Tags moved to other portions** (27 TAG findings): to L3 (spelled roots, key-signature options, pivot label, key
  areas, exposure gates), to write-back (record pass-throughs, numeral rendering), to measurement (probes, parameter
  overrides, the note-events loader, fan-out counts), and outside (string helpers). Each goes with its rows.

## 4. The runs' self-check points

1. **Run 3's 11 mixed rows written `WRONG:L2`:** under the clarification given from run 4 on (a mixed row whose code
   answers to its own charters is `CONFIRMED`), they read `CONFIRMED`; their verdicts stand. Recorded here.
2. **Run 3's 8 zero-weight constants written DEAD** (`jointdecoder.cpp:40` ×2, `:359`, `:360`, `:382` ×2, `:392`,
   `:393`): read on the production path, so not DEAD; each is a feature threshold or count whose weight is 0.0. Their
   word is owed in pass 2, at the code (ESTABLISHED where a definition fixes it, otherwise UNFIT).
3. **Run 8's rows answering to both L2 and L3 in a non-mixed unit**, written `CONFIRMED`: the tag vocabulary has
   `ADD:L3` for this. Pass 2 writes `ADD:L3` with a TAG finding where the code computes an L3 fact.
4. **Run 9's L2-S8 search not recorded:** its ABSENT outcome agrees with run 2's F-2-6 and run 3's F-3-8 (no
   assignment anywhere); it stands, and the search is owed in pass 2's record.
5. **Names, spellings, missed comment findings, stale anchors:** frozen as written; the missed findings are filed in
   pass 2 with the catalogue (P8).
6. **The auto-memory index loading into blind runs:** declared by every run; no run acted on it; run 4's D-575 point
   traces to a required read (L2 specification line 802).

## 5. What it needs from the user

The sort is mechanical under the ruled method, except three points:
1. Adopt this sort and its routes (recommended).
2. The four class-4 findings (raised vii° in minor; the key-change cost by circle-of-fifths bands, twice; the
   unweighted degree evidence) go to the phase-3 inventory (recommended).
3. Live wrong output a user sees today (an augmented sixth shown as a Major chord, F-8-3 and F-6-11; German and
   French sixths scored with the Italian's notes, F-2-9): keep them in the fix plan's order, after the audit
   (recommended, as the joint-estimator changes need a refit), or fix the write-back mapping now as a one-off.

**Ruled 2026-12-17, 22:49: "As recommended"** (the rulings log): the sort and routes as written; the four class-4
findings to the phase-3 inventory; the augmented-sixth output in the fix plan's order, after the audit.

Next: P8's second pass (the catalogue, the corrections above, the two placements) and P4's fire
counts for the portion.
