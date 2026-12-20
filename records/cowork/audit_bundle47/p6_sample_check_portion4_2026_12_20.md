# P6 check of portion 4's sample (120 rows), 2026-12-20

> Cowork adjudication worker, piece `p4`. Sample: `p6_sample_portion4.txt` (120 addresses: 47 in batch 4.1, 73 in 4.2).
> Each row was read at its code against the dispatch's §4 definitions. The table is `p6_p4.csv`.

**Disagreements: 0 of 120. Wilson 95% upper bound: 3.1%** (0/120, z = 1.96), the same as the third portion. The verdicts
stand.

What the sample holds, and how it was checked:
- **80 rows with verdict `-` (tag routing).** Each unit's routing was checked at the code and its callers:
  - 35 rows `textureclassifierreference.h` and 18 rows `textureclassifier.*` go to outside. Texture is off the axis
    (Shape-8), and the only readers are tests and `--dump-vl`, which is not a joint diagnostic
    (`batch_analyze.cpp:5503`).
  - 21 rows `chordvoicing.cpp` go to write-back. The production reader is the chord staff
    (`notationimplodebridge.cpp:1109, 1244`), and the code voices no sounding notes.
  - 4 rows of `melodic()` go to L2. NoteRec.ap and dp are read only by L2's emission (`jointdecoder.cpp:301`).
  - 2 include rows of `phraseboundaryview.cpp` go to L1. They serve only `collectMarkerTicks`.
- **40 rows with a word.**
  - DEAD on literals: tests and `--dump-vl` only. A definitional value (12, 2, 13) is still DEAD by reach, as §4
    orders.
  - SURVIVES: R1 to R10 name no voice-leading code. Callers were traced (Grep): tests, `--dump-vl`, and
    `textureclassifier.cpp:151`. `computeIntervalProfilesPerVoice` has none.
  - The premise words were read at `voiceleadingprofiles.cpp:47-140, 166-195` and `voicelinearview.cpp:33-90`:
    - FACT on count cases and guards;
    - RULED on PW-2's both-static drop and pre-onset skip;
    - ASSUMPTION on the study's step bound, single-onset drop and eligibility filter.
  - PUBLISHED and UNCLEAR on the view and profile fields were read against their writers and readers.

Soft points that do not change a word:
- The two `phraseboundaryview.h` declarations (rows h:143, h:151) begin their reasons "legacy arm only:". Their callers
  are actually the default-off joint key wiring, `--dump-fullspine` and three diagnostic options on the default pipeline.
  SURVIVES is right either way.
- `voiceleadingprofiles.h:99` (PUBLISHED) beside `h:126` (UNCLEAR) is the inconsistency self-check 4.2 point 2 names.
  Both readings are defensible for fields whose only non-test reader is the off-axis classifier, so I count no
  disagreement.
