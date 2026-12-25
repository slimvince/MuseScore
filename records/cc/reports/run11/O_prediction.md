# O: prediction (written before any change or measurement)

Base `1d0daf1587fdc24d57932df064c9601e22e9141a` (the landing with P's two patches).

## What I will change

1. `AdapterFacts` gets one fact: whether the request starts in the score's first measure. `buildAdapterFacts` already looks
   up the measure at the request's start tick and the score's first measure, so the fact is a comparison of the two, with
   no new read. A whole-score request always starts there.
2. `decodePiece` gets one argument, whether the opening prior applies, true by default: the callers that decode a whole
   piece (the batch tool, the growth mode, the tests) are not among O's files and keep their meaning. False: the initial
   segment's term is the start score and the entry term, without the signature and declared-mode terms.
3. The producer hands the fact to the decoder for a request on a score.
4. The candidate rule that always keeps the notated signature's major key (`candidateKeys`) is not the prior and stays.

## Premises

| Premise | Status |
|---|---|
| D-450: the prior conditions the initial key state only, "sets the starting key state and is not applied again", except at a notated change (OI-94, not part of O) | verified: `ARCHITECTURE.md` lines 447 to 456 |
| `priorTerms` is read in one place, the initial segment of `decodePiece` | verified: `git grep` over `src/` and `tools/batch_analyze.cpp` |
| The posterior slices, the modal reading and the spelling do not hold the prior; the last two read the signature as a spelling reference only | verified: `jointnotationrecord.cpp`, `computePosteriorSlice` |
| Every path through a decode has exactly one initial segment, so leaving the terms out changes only which starting key is preferred | verified: `jointdecoder.cpp`, branch (a) |
| Passing "no signature" instead would not be the same: with a declared mode `priorLogp` still gives a term from that mode's table | verified: `jointadapter.cpp` 284 to 325 |
| The weights of the two terms are the largest of the vector (about 1.0 against 0.17 for a note's pitch) | declared mode 1.0 verified in the embedded weights; the prior's own not yet read |
| Nothing in MuseScore asks for a tick range, so no user-visible reading moves | verified: `git grep "AnalysisSpan::ticks"`: the growth loop and tests only |

## What I expect

- **Whole-score outputs:** no byte changes (joint, legacy, facts mode; 20 chorales and 10 movements).
- **The new test on the code before:** the passage's key follows a contrary opening signature, so it fails; after, the reading
  is the same under every opening signature. For a passage that starts in bar 1 the signature still matters, before and after.
- **Guard:** no place reads more; the lookups are the same.
- **Pinned tests:** `RangeRecordCoversOnlyItsSpan...` fails for the ranges from bar 3 and bar 6 or stays equal by luck where the
  prior changes no key; the product test against the growth mode fails at (5, 6), perhaps at (2, 2), at the steps that do not reach the start.
- **Readings (item 4), run 9's draw, selections starting after the first measure, stop test A, limit 32:**
  - step 0's reading changes in about 20 % of the selections (10 to 35 %), more in the movements than in the chorales;
  - the settled answer changes in about 6 % (2 to 12 %); fewer than at step 0, because growth often reaches the start of a chorale or
    enough music to fix the key;
  - most changes are of key (tonic or mode) with the chord's root kept: at least 70 % of the changed answers;
  - against the human analysis: local key agreement on the changed answers better more often than worse (the prior pulls to the opening
    key where the music has moved), over all selections between 0 and +1.5 points; root agreement within 0.3 points either way.
