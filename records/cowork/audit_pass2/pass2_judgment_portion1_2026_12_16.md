# The Cowork side's check of the second pass over the first portion, 2026-12-16

> Cowork, Opus. The pass: `records/cc/instructions/cc_instruction_audit_pass2_portion1_2026_12_16.md`, landing commit
> `9d2396a962`, freeze `6d7a7a7c29`, report `b518af54bb` (`records/cc/reports/cc_report_audit_pass2_portion1_2026_12_16.md`).
> Nothing here edits a frozen table.

## 1. At the objects

- The landing commit holds the six files at the blobs the dispatch pinned (`git rev-parse 9d2396a962:<path>`, all six
  equal). The freeze commit adds the sweep script and the five tables only; the report commit adds the report only.
- The check script re-run on the clone over the freeze commit prints the pass's line:
  `catalogue 26 of 26, rows 293 of 293, hits 87 (new 16), patterns 17, remainder 854, disagreements 4, problems 0`.
- Read at the code: H-9 and H-10 (`kTicksPerQuarter`, `4 * 480`, and the name arrays `kMcName`/`kMvName` at
  `jointdecoder.cpp:40-45`), H-33 (`note_model.cpp:199-206`: a note of zero length at tick 0 fails `release > t0`),
  H-56 (`regiontoneprimitives.cpp:37` includes `chord/chordanalyzer.h` while `regiontonecollector.h:42-45` says the
  back-edge is gone), H-57 (`metricweights.h:42` includes `../key/keymodeanalyzer.h`), and the wrong-arm comments
  (`jointdecoder.h:43`, `jointfactadapter.h:68`, `jointadapter.h:41` say DORMANT; `slicer.h:67` says live). All hold.

## 2. The four disagreements

All four move a constant from ESTABLISHED to UNCLEAR (`jointfactadapter.cpp:53`, `:56` twice, `:58`). P2 gives
UNCLEAR one meaning, *consumer status ambiguous*, in the information-loss sweep, recorded for the user; it is not a
constant word. Each value is fixed by definition (480 is the record's tick unit; the codes are the training
extraction's order), so ESTABLISHED is right by the rubric, and what the pass found, that each is a copy agreeing
with its source only by history, is a DT-3 finding beside the verdict. **Proposed:** the four verdicts stand, the
four hits stand as findings, and the audit's error estimate counts 0 verdict errors from this pass. Because P2 sends
UNCLEAR to the user, this is put to the user.

## 3. The 16 new hits, by the ruled routes (16:35)

| Route | Hits |
|---|---|
| Fix plan, live code against the ratified specification (class 1) | H-9 to H-12 (copies), H-33 (zero-length note at tick 0), H-53 (fact types in the decoder's header), H-57 (scoreharvest includes the key analyzer) |
| Rows only: stale comments in live code (class 2, apparatus) | H-34, H-35, H-87 |
| Retire with the legacy arm, no fix (class 6) | H-13, H-14, H-36, H-56, H-86 |
| The phase-3 inventory of decisions never taken (class 5) | H-7 (the one-million-bar guard) |

## 4. The pass's own points

1. **A new problem type is proposed:** a comment that states the wrong arm (dormant code called live, live code
   called dormant). Four instances in the portion's files. **Put to the user:** add it to the catalogue as DT-27.
2. **"catalogue"** (British) stands in `catalog.csv` and the script, copied from this side's dispatch, which used it.
   The dispatch's fault; noted, not edited (the tables are frozen).
3. **Three references split over two comment lines** are listed in `remainder.csv` as not resolving; they resolve.
   This record corrects them.
4. **328 document-reference candidates were read after the freeze**, against act 3's order. The late reading found
   point 3 only; no hit changes.
5. **Rule 8's two calls:** the two local types in `regiontoneprimitives.cpp` follow their enclosing functions
   (legacy-only), as the pass did. `analyzeSectionFromRecord` is live (it is the root of the live chains in the
   settling table, which lists it as no unit of its own); the pass's reading is right.

## 5. What is left for the portion

P4's fire counts over its 94 branches (a run with a build and a default-OFF counter instrument), then the portion's
certification, the user's.
