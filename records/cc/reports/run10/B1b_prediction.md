# B1-2: prediction (written before any change, build or analysis; not edited afterwards)

Base `5cda119f32`, worktree `C:/w10/B1b`. Read so far: the instruction, the code at the base, the first B1 agent's
prediction, B2's prediction and findings, run 9's check (c), and run 9's request files.

## What I will change

- `jointfactadapter.h/.cpp`: an overload of `buildAdapterFacts` that takes an `AnalysisSpan`. With a tick range it reads
  the published notes (`NoteModel::build(score, start, end)`) of the bars that hold the range, plus the bar before and the
  notes that begin exactly at the end of the last bar; builds the event lattice and the approach/departure marks from
  those notes by the present code; then cuts the result to the events overlapping the range by `subPieceOfEvents`, the
  same cut the sub-piece construction uses. The whole-score read keeps its code path.
- `jointnotationproducer.cpp/.h`: the tick range uses that read. The sub-piece construction from the whole facts stays
  as a function the batch tool (growth, facts, `"subpiece"`) calls.
- `tools/batch_analyze.cpp`: product mode accepts `"construction": "reader"`; a mode that compares the two constructions'
  fields per span, without a decode.
- `tools/test_batch_analyze_span_product.py`: the refusal of `"reader"` replaced by a run of it.
- New tests in `src/composing/tests/`.

## Premises

| # | Premise | State |
|---|---|---|
| Q1 | A notated note's published length stays inside its bar, so everything that sounds in a bar begins in it, and a part's neighbor that touches a note (the only neighbor `ap`/`dp` can see: a gap gives "none") begins in the bar that ends or contains the tick before the note, or begins exactly at the note's end | unverified for damaged imports (a voice longer than its bar); the reason is that a chord belongs to one bar. The field comparison on whole scores tests it |
| Q2 | Bar numbers, beats, meter, signature and declared mode come from the bars' layout only, not from notes | verified: `buildGrid`, `buildEventMeasMap`, the meter loop and the `keySigEvent` read in `jointfactadapter.cpp` |
| Q3 | `prepare()` of the cut piece reads nothing outside it, so equal events and notes give equal prepared fields, the three edge fields included | verified: `jointdecoder.cpp:93-183` |
| Q4 | Notes with equal onset, part and pitch (two voices in unison on one part) are ordered by `std::sort`, which is not stable, so their order may depend on how many notes were read | verified by reading (`jointfactadapter.cpp:443-469`); how often it matters is unverified |
| Q5 | `NoteModel::build(score, a, b)` still walks every segment of the score and keeps the overlapping notes | verified: `note_model.cpp`, `rebuildForLoadedSpan` (its "Phase 1a" comment). That file is not in B1's list, so this walk stays |
| Q6 | Most of the whole read's time on a large score is not that walk but the event lattice (events x notes) and the per-part neighbor search (notes squared) | verified as code structure, unverified as time |
| Q7 | The loop's own read (`produceBoundedNotationRecord`) stays a whole read, once per growth | verified: `jointboundedspan.cpp:317-326`; not in B1's list |

## What I expect

1. **Field parity:** 0 differing values in every field, the three edge fields included, on the 20 chorales (one voice per
   part, so Q4 does not arise). On the 10 DCML movements the only differences I expect come from Q4: in 2 to 6 of the 10,
   some spans hold unison notes in another order, which shows in the notes' order and, rarely, in an `ap` or `dp`
   (another length is picked for the unison neighbor). Everything else 0. If Q1 fails somewhere, events or notes at a
   bar line differ, and I would see it in `start`/`end`.
2. **Readings:** 0 differing readings on the chorales; on the DCML movements 0 to 3 differing (selection, setting)
   answers, all from Q4, if any `ap`/`dp` differs.
3. **Whole-score requests:** outputs byte-identical to `act4/B2-1`'s build on every file compared.
4. **Time (under my own load):** on `holst_planets`, 7.9 s for five steps becomes 2 to 3 s: one whole read by the loop
   (1.5 s), 0.5 s of analysis, and five walks of 0.05 to 0.2 s. On scores whose read is 0.1 s or less the change is small.
5. **A deliberately too small window** (without the bar before) gives differences in `ap`, so the comparison can see one.

By the brief's rule the patch is committed only with 0 differences outside the edge fields and 0 differing readings; with
expectation 1 as it stands, a held outcome is possible, and Q4 would be its cause.
