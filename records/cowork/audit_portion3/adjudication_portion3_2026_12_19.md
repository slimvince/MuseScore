# The adjudication of the third portion's findings (L3), 2026-12-19

> Cowork, Opus. The findings are the blind pass's 162 (`tools/audit/specaudit/portion3/batch1/` to `batch7/findings.csv`,
> frozen at `47e48b8360`, re-checked on the clone with 0 problems). P6 read 0 in 120 (Wilson upper bound 3.1%), so the
> verdicts stand (`p6_sample_check_portion3_2026_12_19.md`). Method: `cowork_spec_code_audit_adjudication_method.md`
> (the arm question first, then the standard, then the class). Arm: reading C and the batch-tool reading of the second
> portion's adjudication §1. The per-finding table is `adjudication_portion3_2026_12_19.csv` beside this file. Nothing
> here edits code or a frozen table.

## 1. The arm question

Production reaches L3 in three places only: the joint module's render and record code (`jointrender`,
`jointnotationrecord`, the spelling helpers in `jointprimitives`, `jointdecoder`'s chord cache); the section folder's
record arm (`sectionrecordadapter`, `groupKeyAreas` on both arms, `detectCadences`, `detectPivotChords`) and the
scale-degree helper behind the pivot labels; and the two notation emitters (`notationcomposingbridge.cpp`,
`notationimplodebridge.cpp`). The vocabulary, progression, function-cadence, function-modulation, function-output and
grouping code has no production caller (tests and diagnostics only, by the ruled definition). No finding is on the
legacy arm alone, so group C1 is empty.

## 2. The standard

The L3 specification went through the L3 ratification act face by face (2026-11-29, its banner) and its held-out
sentence was ratified on 2026-12-07. The first standard applies to every statement the findings cite: the
specification states the rule and the code moves. No finding is both-right-differently, so group F is empty.

## 3. The sort (162 findings)

| Group | Findings | Outcome |
|---|---|---|
| A. Production code against the ratified L3 specification | 45 | Class 1. Into the fix plan |
| B. L3's published reading not built | 49 | Class 1 (MISSING). Into the fix plan as the L3 build |
| C2. No production caller | 51 | Class 6. No fix while unwired; owed before any wiring; harvest |
| D. Tags and outside units | 5 | Rowed, not surfaced (D-438) |
| E. Comments the production code contradicts | 12 | Class 1, rows only |

**Group A in ten clusters** (the table's `cluster` column; duplicates across batches kept as rows and cross-named):
1. An augmented sixth is given the framework tonic as its root, so the app writes a chord symbol such as "CAugSixth",
   and its quality goes out as Major (F-3-1, F-6-4, F-7-8, F-3-20; comments F-3-2, F-6-5, F-7-9).
2. The chord symbol's root is named from a fixed pitch-class table (C♯ in A major is written D♭), while the record
   computes the spelled root beside it (F-3-3, F-6-6, F-7-4, F-3-19, F-3-16).
3. The chord symbol's bass is the lowest note of the segment's first event, the same for every rival (F-6-7, F-7-3,
   F-3-5, F-3-9). Also a second-portion finding on L2's side.
4. In minor, an unaltered vi or vii is read as the raised degree (F-3-17, F-7-6, F-6-21).
5. Cadences are labeled at any matching chord pair in the selection, not at a phrase end, under one undeclared
   vocabulary, and placed at the preparatory chord when the arrival is past the selection (F-6-8, F-7-19, F-7-22,
   F-6-9, F-7-21).
6. Pivot labels: two detectors with different rules, both gated on L2's exposure gap, with a fixed look-ahead
   (F-6-10, F-7-11, F-6-12, F-6-16).
7. The implode emitter makes its own L3 decisions: key runs, re-cut spans, a "borrowed from" key, and a key-relation
   label that calls C major to E minor "the dominant key" (F-6-13, F-6-14, F-6-15, F-6-20).
8. Rivals are L2's content scores under the committed key, not chord-symbol rivals with mass, and L3 code reads L2's
   scoring (F-6-22, F-7-2, F-7-40, F-3-22, F-6-2).
9. A half-diminished triad is written m7b5, a seventh chord the reading did not name (F-7-7).
10. Key areas computed twice with two definitions (F-3-15, F-6-1).
The rest stand alone: F-3-4, F-3-11, F-3-13, F-3-21, F-6-11, F-6-23, F-7-41, F-7-42.

**Group B** is most of L3: no phrase reading, phrase-end evidence, elision or tiling (L3-S8 to S14); no cadence
features, "no cadence" field or cadence rivals (S16, S18 to S20); no sections or form functions (S22 to S24); no
figured bass (S25 to S28); no harmonic-rhythm record (S30, S31); no mass, status or ties on any L3 item (S32 to S36);
no chord-symbol rivals, silent spans or applied chains of depth two (S1, S2, S5, S6); no truncation marks (S40).
Production publishes only the chord symbol, the Roman numeral, cadence labels, pivot labels and key areas. Several B
items wait on L2 first: L2 publishes no rivals or marginals (second portion, group B), so L3 cannot read them.

**Group C2** is the dormant vocabulary, progression, function-cadence and grouping code. It carries many of the same
departures (cadence tonic votes, phrase units from picked peaks, a 480-tick alignment window, hand-set weights) and
must not be wired in as it stands.

**Group D.** F-1-7 (the suggest query) goes outside; F-2-20, F-2-21 (the tonicization arbiter) and F-3-6
(`recordAugSixthSubType`) go to L2; F-6-24 (the implode emitter's key-run unit) is L3 work in write-back code.

## 4. The P6 readings and the self-checks

- **Fields only tests write.** Batches 1 and 5 call them PUBLISHED, batch 4 UNCLEAR. Proposed: UNCLEAR, since no
  production code writes them; pass 2 brings batches 1 and 5 into line. No error-rate effect (all class 6).
- **Display-sigil conditions ASSUMPTION; the suggest query WRONG:outside.** Accepted as written.
- **The seven self-checks' 129 points** change no verdict. Their missed findings and wording errors are owed to pass 2
  (each batch's run reads its batch's points first), as in the second portion. The main ones: a second chord-symbol
  formatter in each bridge (DT-6); `kMaxPivotLookaheadRegions` read as both a region count and a bar count (DT-29);
  further wrong-arm comments (DT-27); F-7-6's premise about L2's "VII" unchecked.

## 5. Cautions for the fix plan

1. Group A cluster 3 and part of 8 sit on L2's side too; they move with the L2 rebuild.
2. Group B is a build, not a patch, and its rival and mass items need L2's rivals first. Order: L2 rebuild, then L3.
3. Harvest: the group C2 code and the settling-exempt L3 units get their yes/no next (ruling 2026-12-18 12:04),
   including the phrase-boundary surface-cue model carried from the second portion.
