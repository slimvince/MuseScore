# V2: second paths and whole-score work (run 13, HEAD af57ada27c)

Method: reading of the committed files at af57ada27c along the status bar's request, from notationaccessibility.cpp to the engraving
lookups; the guard, its exceptions and its mutant results; a search for raw score reads (V2/rx.py, which applies the guard's own
pattern in Python). No build and no test was run.

## First kind

**1. The guard's source check claims more than it tests (commit G). Small repair, no revert. No fault in the analysis itself.**
Claims: commit message, "a new place that walks the score is seen without being listed"; joint_passage_guard_tests.cpp:498-499, "the
files a passage request runs in may reach a measure or a segment in no other way"; passageguard.h:27-29 says the same.
- a. The pattern (joint_passage_guard_tests.cpp:512) does not match a walk by `score->first()` and `mb->next()` (MeasureBase),
  `score->systems()`, `score->crMeasure(n)`, `spannerMap().map()`, `nextChordRest()` or `findCR()`. A whole-score walk
  `for (mb = score->first(); mb; mb = mb->next())` in jointfactadapter.cpp would pass this test, and the recorder would not see it.
  Checked by applying the pattern to such lines. None of the scanned files has such a walk today: the only unmatched reads are
  the two sigmap loops, the spanner lookup, and the marks reader's walk inside one measure, and all four record themselves by hand.
- b. The file list (:503-510) leaves out files the request runs in. scoreharvest/metricweights.cpp:92 calls `sc->tick2measure`
  directly, reached from jointfactadapter.cpp:398; it is seen only because :397 records it by hand. Also not scanned:
  regiontonecollector.h/.cpp (staffIsEligible, pedalTails), notationcomposingbridge.cpp, notationaccessibility.cpp.
- Mutants 1 to 3 (G2/mut.py) all walk through the shared reads, so they do not show the hole.
Repair: add those forms to the pattern; scan metricweights.cpp's request function, or route its lookup through nm::measureAt; narrow
the two comments; name in the report the reads still visible only by listing (G item 2 asks for this): sigmap loops, spanner lookup,
key-signature lookups, the beat lookup, ties, the marks reader's segments.

## No second path on the present analysis
- Chord track and regions: both take tones from recordTones, over the record's notes (notationimplodebridge.cpp:644,
  sectionrecordadapter.cpp:416). collectRegionTones runs only on the old arm (:645).
- Pedal tail: one function, pedalTails, used by both arms. Pedal windows: the marks reader on the present path;
  buildPedalWindowIndex only from weightedPcView (old analysis, run 14).
- One note model for each fact build (jointfactadapter.cpp:590); readMarksOnly builds none.
- Status bar text: the existing buildNoteContextFromRecord; the whole-score request is gone from harmonicAnnotation's present arm.

## No whole-score work found on the status bar's request, with these parts the guard cannot see or allows
- Spanner index: findOverlapping (notatedmarks.cpp:365) rebuilds the index from every line of the score when it is marked changed
  (spannermap.cpp, update). It is marked when a line is added, removed, moved or resized. Layout asks the same index, so it is
  normally rebuilt before the click; I did not measure that. MuseScore's own code; the report should name it.
- Time-signature map: every entry is read by scoreFactsOf (:414) and again by buildGrid (:165), and buildGrid runs again in
  barStartTick for each side of each growth step. So about 4 passes a step, not the instruction's "one per meter change".
  TheExceptionsCounted pins 2 for a single request only. Cost follows meter changes, not bars.
- Staff lists: loops over all staves, not bars. tick2measure is an index lookup (measurebase.cpp, measureByTick), not a walk.
- measureAfter and segmentAfter look at one element past the limit and do not record it. At most one step.

## Exceptions against their rules
- Pedal: `lookBack` (jointfactadapter.cpp:589) lives to the end of buildAdapterFacts, so a later lookup before the bar before, for
  example in eventMeasures (:668), would count as a pedal read and be allowed under a pedal. Wider than its rule; no such read
  found. Repair: end its scope after soundingNotes (:592).
- PointLookup records are skipped (passageguard.h:308); they count only if the read also went through a shared read. See 1b.
- Ties back and ahead, line ends, score ends, meter entries: each is limited to the tick its rule names. Ties ahead are also
  limited in number. Mutants 4 to 8, 13, 14 and 17 fail as they should.

## Second kind
1. The status bar reads music it never uses. `sounding` is read only by recordTones, which the status bar does not call, yet each
   growth step reads back up to 4 whole notes for a pedal and looks up the beat of each onset on pedaled staves. Allowed by W2 1b;
   a request that wants no tones could leave it out.
2. Every growth step rebuilds its note model over the whole widened span, so inner bars are read again at each step (up to 17
   models). "One request builds one note model" (6b51c75e5d) is true for each step, not for a click. Older design; say so in the report.
3. recordTones scans the record's notes from the first one for every region (sectionrecordadapter.cpp:332), while pedalTails starts by
   binary search. On a whole-score record the work grows with regions times notes.
4. NotationAccessibility keeps the last text and its note (m_harmonicInfo), to read once per change. It is dropped on another
   selection or a score change, but not on a change of the status bar's settings: with the same note selected the old text stays,
   where before the next notification refreshed it. For V3, and for the report beside "stores nothing".
5. Copies left: regiontoneprimitives.cpp soundingAt repeats countsAsSounding's test (old analysis); staffIsEligible and isChordTrackStaff
   exist in regiontonecollector.h and notationanalysisinternal.h (older than this run).
6. Tests: joint_boundedspan_step_tests.cpp:310-338 keeps its own, looser bound (the whole bar after, not its downbeat) and does not
   judge shared reads. It is the only guard case with a bar split into two measures (jp_irregular); passageguard.h's cases have none
   by name. Check to run: expectInside over jp_irregular's events, by bars and by sounding-set changes.

## Known, not counted
The old analysis behind its switch (collectRegionTones, collectSoundingAt, regionanalyzer, sectionanalyzer: whole-score note models; run
14). The whole-score record for the chord track (notationimplodebridge.cpp:1423), annotation (notationcomposingbridge.cpp:1673), tuning
(notationtuningbridge.cpp:828) and the context menu through noteSeamRecord (notationcomposingbridge.cpp:705) (step 2).
