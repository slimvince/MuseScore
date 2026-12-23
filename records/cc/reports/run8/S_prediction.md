# Piece S — prediction (written before any change or measurement; not edited afterwards)

Run 8 of the fix plan, piece S. Worktree `C:/w8/S`, detached at the landing `bc23390e63`.
Written 2026-12-23, after reading the code named below and before writing the patch.

## 1. What I will change

One patch, `S-1.patch`, touching only the two files of S's heading:

- `tools/batch_analyze.cpp`: a diagnostic flag `--span-study <request.json>` (default OFF). It follows the tool's
  convention of positional `<input> <output>` paths instead of `--selections`/`--out`: the call is
  `batch_analyze <score> <out.jsonl> --span-study <request.json>`. The request file names the mode:
  `growth` (the study), `fixed-window` (item 3 (b)'s oracle reproduction), `facts` (item 3 (c)'s dump) and
  `measures` (the adapter's measure table, for the selection generator; no decode). The output is JSON Lines
  (one object per line, flushed per line), so a run cut by the score cap still leaves every finished line.
  It refuses any other output option beside it, reads no preset value, and force-exits like `--joint-inference`.
- `tools/test_batch_analyze_span_study.py` (new): off by default (a `--joint-inference` run without the flag is
  byte-identical to the committed corpus file), refusal when combined, and the documented form of each mode.
  On the code before, `--span-study` is an unknown option (exit 1), so the test fails there.

Beside the patch, in `<scratchpad>/S/` (never in the main tree): the selection generator, the validation
checkers (a)–(e), the table script, and the exact commands for the session.

## 2. What the session will measure with it (act 6) — not me

I run no analysis process: the flag cannot run before the session builds it, and the old binary in
`<scratchpad>/bin/` does not have it. My one-process quota is unused.

## 3. Premises (each marked verified at the code, or unverified)

- **P1 — `produceNotationRecord(const Piece&, sigFifths, declaredMode)` decodes exactly the Piece's events.**
  VERIFIED: `jointnotationproducer.cpp:33-62` loads the embedded tables/vocabulary/adapter, calls
  `decodePiece(piece, …, 4, sigFifths, declaredMode)` and `assembleNotationRecord(piece, r, …)`; `decodePiece`
  takes `N = piece.events.size()` (`jointdecoder.cpp:828`) and reads only `piece`; the record reads only `piece`
  and `r` (`jointnotationrecord.cpp:176-267`). The flag times the producer's three parts apart by making the same
  three calls in the same order (load, `decodePiece`, `assembleNotationRecord`), and checks, per selection on its
  first step, that `produceNotationRecord` itself gives the same segments (`producerParity`), so the mirror is
  proved against the producer rather than assumed.
- **P2 — the slicing mirrors `probe_decoder.sub_piece`.** VERIFIED: `probe_decoder.py:1374-1390` keeps the given
  events (re-indexed), takes the notes of `notes_by_event` of those events (onset in them, measure ≠ 0), keeps
  every tick, measure and covariate, then `prepare()`. The C++ `Piece::prepare` (`jointdecoder.cpp:101-159`)
  assigns notes by onset and excludes measure-0 notes the same way. The flag copies `events[e]` and
  `notes[idx]` for `idx` in `notesByEvent[e]`, in event order then `notesByEvent` order, and calls `prepare()`.
- **P3 — the facts the slicing changes at a span's edges** (VERIFIED by reading; their size is what (c) lists):
  (i) `overlapPcs` (`:161-175`) reads `liveNotes`, which holds only the span's notes: a note sounding into the
  span from before it is absent; (ii) `approachWindowPcs` (`:177-191`), the four beats before an event, likewise;
  and `cadenceAt` returns 0 at the span's first event (`:945-948`, `i <= 0`); (iii) the fermata context
  (`:141-158`): the first event loses a fermata note that ends at its start from before the span, the last event
  loses a fermata note that begins at its end; (iv) the cadence factor's look at the next event (`:622-633`) has
  no next event at the span's last event; (v) the initial-state prior (`priorTerms`, `:1118-1124`) is applied at
  the span's first segment, as if the span began the piece. KEPT, not changed: the adapter's `ap`/`dp`
  (computed on the whole part, `jointfactadapter.cpp:422-443`), `mc`, `lof`, `tied`, `ferm`, measure and beat.
- **P4 — the key signature.** VERIFIED: the adapter reads staff 0's `keySigEvent` at tick 0
  (`jointfactadapter.cpp:358-367`); every span is decoded with that `sigFifths`/`declaredMode` (as OI-206's study
  did with `piece_header`). Per selection the flag writes the distinct key signatures in effect on staff 0 over
  the largest span it reached, and at the score level every key-signature change of staff 0.
- **P5 — the in-selection reading** is read from the record: `spanViewSegments(rec, a, b)`
  (`jointnotationproducer.cpp:88-101`, overlap rule), each segment clipped to the selection `[a, b)`, with
  `tonicPc`, `isMajor`, `classKey` (the stop test compares these with the clipped ticks) and `key`, `rootPc`,
  `quality`, `chordSymbol`, `romanNumeral` beside. `a`/`b` = the start of the selection's first event and the end
  of its last event.
- **P6 — "empty"** = zero segments in the record. VERIFIED equivalent to `DecodeResult::complete == false`:
  `decodePiece` returns before the backtrack, with no segment, when `V[N]` is empty (`jointdecoder.cpp:1172-1176`),
  and the record has one segment per decoded segment. Both are written.
- **P7 — the whole-score reference equals the batch tool's `.ours.json`.** VERIFIED at the code: the joint batch
  path is `buildAdapterFacts` → `decodePiece(fx.piece, …, 4, fx.sigFifths, fx.declaredMode)` →
  `writeJointInferenceJson` (`batch_analyze.cpp:5327-5338`); the flag decodes the same Piece with the same call and
  writes its regions through the same writer, so (a) compares the region lists. Equality itself is (a)'s measurement.
- **P8 — the thread count changes no result.** UNVERIFIED by me (the code's claim, `jointdecoder.h:172-176`, and
  run 7's proof).
- **P9 — the window study's oracle is still the production decode.** PARTLY VERIFIED: it was made with weight
  identity `random07` (`window_study.json:14`), the identity the C++ embeds (`jointembeddedartifacts.cpp:154`);
  `decode_parity_ref.json` is unchanged since its commit `05d2d39df9`; the decoder's changes since are run 7's P4/P5
  (claimed bit-identical) and comment changes (`git log 05d2d39df9..HEAD`). Bit-identity is not re-proved by me.
- **P10 — input parity, the named exclusions for (b)** (named here, before any run, from
  `tools/joint_estimator/input_parity.json`, the union of every divergence class's affected pieces, 26 of 326,
  intersected with the window study's 109 pieces; `<scratchpad>/S/exclusions_named.txt`): **bwv113.8, bwv226.2,
  bwv274, bwv304, bwv324, bwv362, bwv384, bwv409, bwv426, bwv48.3** — 10 pieces, 160 of the 1,485 queries. In
  these the adapter's event measure/beat (which choose the windows and the downbeat queries), metric class,
  anacrusis exclusion or tie differ from `note_events.json`. Any difference on the other 99 pieces (1,325
  queries) is a failure. UNVERIFIED: that `input_parity.json` (instrument commit `1e35415ee0`) still describes
  HEAD's adapter; the adapter changed since in `28f07891be` (concert spelling, OI-389), which act 2 showed leaves the
  352 chorale outputs unchanged.
- **P11 — the signature inputs agree** between the window study (`pd.piece_header`) and the adapter. UNVERIFIED
  per piece (the adapter states it mirrors `read_xml_header`).
- **P12 — the grader's additivity.** VERIFIED by reading: a8 asserts its per-piece variant-(b) buckets equal
  `compare_rn.grid_score_regions` (`a8_rebaseline_measure.py:267-273`); a cell's verdict is fixed by the regions
  active at its start and constant within it, so splitting `union_of_boundaries_cells`' cells at a range's ends and
  keeping the parts inside is exactly additive over a partition. The When in Rome labels carry `abs_tick`
  (OI-390), so the annotation's spans depend on our regions only through `piece_end` (the last label's end) and not
  through the anchors (`compare_analyses.py:751-785`). The restriction calls `union_of_boundaries_cells` (the one
  grid construction, H-7.2-1) and a8's `PieceGrid.add_cell` (the one per-cell verdict), and types neither again.
- **P13 — event measures are non-decreasing in event order.** By reading `jointfactadapter.cpp:239-273` (the map
  sorted by start, base numbers rising with ticks). UNVERIFIED on data; the flag writes `measuresMonotone`.
- **P14 — a8's per-piece figures** for (d): a8 writes no per-piece table; its per-piece figures are its
  variant-(b) root-failing cells per stem (`G0/a8_start/baroque_variant_b_root_fail_cells.txt`, summed per stem)
  and, by its own assertion, `grid_score_regions` per piece. (d) checks both. **bwv244.40**, one of the 20
  chorales, is left out of a8's graded set (OI-405, `wir_left_out_stems`), so (d) runs on 19.

## 4. What I expect the session to find (figures where I can)

Validation (act 6, before the study):
- (a) the reference regions equal `F/start/baroque/<stem>.ours.json`'s on **20 of 20**.
- (b) every query's (key, class) equals the window study's on the **99 non-excluded pieces, 1,325 queries, at
  4, 8 and 16 measures: 3,975 of 3,975**; the 10 named pieces may differ (I expect differences in at most 6 of
  them, all in the 7 decode-critical ones).
- (c) interior facts equal on every span of the 20 chorales; edge differences only at the first event(s)
  (approach window, held notes in the overlap, fermata context) and the last event (fermata context).
- (d) the restriction summed over measures reproduces a8 per piece exactly on **19 of 19**.
- (e) two runs identical without timing fields.

The study (growth from the selection, step 1 measure for (i)/(ii), 2 for (iii); A = two consecutive equal
non-empty readings; B = three):
- (i) chorales: converged under A before reaching the whole score **≥ 90 %** of selections; median extent at A
  **1 measure** each side, 90th percentile **≤ 3**; premature A stops (B extends and the reading then changes)
  **≤ 5 %**; empty decodes **0**; converged reading equal to the whole-score reading by duration **≥ 97 %**
  (tonic), **≥ 95 %** (all three); grew to the whole score **≤ 10 %**; agreement with When in Rome of the
  converged reading within **±1 percentage point** of the whole-score reading's on the same selections.
- (ii) DCML: converged under A **≥ 80 %**; premature stops **5–15 %**; equal to whole by duration **85–95 %**
  (all three), lower on Mozart/Beethoven than on Corelli; median extent **1–2** measures each side, 90th
  percentile **≤ 8**.
- (iii) large scores: on the 13 scores whose whole decode is empty (OI-215), **≥ 60 %** of selections get a
  non-empty converged reading; selections whose span reaches an uncoverable event before converging stay empty
  for every larger span and run to the cap: truncated **10–40 %** in (iii).
- second-step check: converged reading equal at step 1 and step 2 (4 for (iii)) for **≥ 95 %** of the checked
  selections.
- cost (act 7): the converged span's decode **≤ 35 %** of the whole-score decode on chorales and **≤ 5 %** on
  Brandenburg 4 III; the fixed cost (table load ~10 ms + assembly ≈ 1 % of a decode) small beside it.
