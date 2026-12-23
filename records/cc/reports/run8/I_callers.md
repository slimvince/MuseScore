# Piece I: every place that starts an analysis, at the landing `bc23390e63`

Read-only. Method: `git grep` over `src/` and all of `tools/` (including `tools/audit/` and the test folders). C++ was read
in the main tree with the Read and Grep tools. Python tool texts were read as git objects at
`bc23390e63731bb56ef4b878a25749a26bb5fe1f` by scratchpad scripts (`scan_py.py`, `scan_py2.py`, `enclosing.py`, which run
`git show`). No analysis process was run and nothing was written outside this folder. The rows are in `callers.csv` in
this folder (71 rows: 16 production C++ (P), 4 legacy-arm entries (L), 8 batch-tool paths (B), 28 C++ test groups (T),
15 Python launcher groups (Y)).

## 1. What the code does today (facts, each cited in the CSV)

- **No caller can state a span.** Both overloads of `produceNotationRecord` take no span parameter
  (`jointnotationproducer.h:79-80, 87-88`). Every record-arm call decodes the whole score: buildAdapterFacts over every
  staff not excluded, then `decodePiece` once (`jointnotationproducer.cpp:58, 78`). On the record arm, which is the
  default (`composingconfiguration.cpp:178`), **every in-app analysis is a whole-score decode**: the status bar, the
  context menu (note and rest), the context menu's Tune as, Tools > Tune selection, Tools > Add chord symbols / Roman
  numerals / Nashville numbers, and Tools > chord track (implode). The windowing (`analyzeSectionFromRecord`,
  `noteView`) happens only after the decode.
- **Four production call sites produce the record directly** (`notationcomposingbridge.cpp:702` the cache,
  `:1638` annotation emit, `notationtuningbridge.cpp:828` region tuning, `notationimplodebridge.cpp:1421` implode).
  **One** batch-tool path produces it (`batch_analyze.cpp:4141`, `--joint-probe-key-menu`). Five batch-tool paths call
  `decodePiece` directly (`:4481, :4660, :4810, :5084, :5330`).
- **Only the note seam reads the cache.** `noteSeamRecord` is called only from the record arm of
  `analyzeHarmonicContextAtTick` (`notationcomposingbridge.cpp:861`). That arm is reached by the status bar, the context
  menu, Tune as and the unreachable `addAnalyzedHarmonyToSelection` (§3). Annotation emit, region tuning and implode call
  the producer directly and never read the cache, even when it holds the record of the same score state with the same
  excluded staves.
- **The legacy arm already bounded its context by convergence**, before the record arm replaced it. The note's measure
  ±1, grown by one measure each side, up to 8 steps, until two consecutive readings match
  (`notationcomposingbridge.cpp:85-87, 551-561`). Its range actions (annotation, implode, tuning) analyze only
  [start, end), plus the fixed lookahead for Roman numerals.
- **Whole score as an implicit fallback (not an explicit request).** `tuneSelection` and `implodeToChordTrack` take
  [0, score end) whenever the selection is neither a range nor a single note, and that includes nothing selected
  (`notationinteraction.cpp:8806-8809` and `:8769-8772`). Both actions are enabled with no selection: their UI context is
  `UiCtxProjectOpened` (`notationuiactions.cpp:442-453`), and they are registered without the `hasSelection` predicate
  that, for example, `reset` uses (`notationactioncontroller.cpp:406` against `:420-428`). Tune selection then also writes tunings over the whole
  score. Under the 22:27 requirement the whole score is an explicit request only (the batch tool, the gate, select-all).
  These two fallbacks are neither.
- **A fixed context amount on annotation emit:** with Roman numerals, the window runs to the selection end plus
  `kMaxPivotLookaheadRegions * 4 * 480` ticks (`notationcomposingbridge.cpp:1621-1625`; `= 8`,
  `sectionanalyzer.h:114`). That is 8 bars only in 4/4. It is a chosen amount, where D-261 says the amount is
  discovered.

## 2. The three premises of the brief

| Premise | Verdict | Evidence |
|---|---|---|
| Run 1's cache is dropped on every edit, undo and redo | **Verified from code**, with the limit the code itself records | Subscription to `Score::changesChannel` resets the record (`notationcomposingbridge.cpp:735-737`). `Score::endCmd` sends on that channel for every command that is neither empty nor rolled back (`cmd.cpp:444-446`). `Score::undoRedo` always sends (`cmd.cpp:397`), and it is the path undo, redo and undoRedoToIndex take (`notationundostack.cpp:53, 75, 95-98`). The recorded limit: an edit made with no command open, or with the stack locked, is sent on no channel (comment `:659-663`). Pinned by T20 (edit, undo, redo, undo-then-new-edit). |
| It is bypassed while a command is open | **Verified from code** | `if (!stack \|\| stack->hasActiveCommand()) return produceFresh();` (`:709-712`). `hasActiveCommand` is `m_activeCommand != nullptr` (`undo.h:275`), set by `Score::startCmd` → `beginMacro` (`cmd.cpp:365`, `undo.cpp:305`). `NotationInteraction::startEdit` → `prepareChanges` → `startCmd` (`notationinteraction.cpp:330-335`, `notationundostack.cpp:106-117`). Pinned by T20 `OpenCommandProducesOnEveryQueryAndStoresNothing`. |
| Which callers read it | **Established** | Status bar (P08), context menu on a note (P09) and on a rest (P10): these read it. Tune as (P11) and `addAnalyzedHarmonyToSelection` (P12) reach it only inside an open command, so they always bypass it. No other production caller. |
| Does any caller analyze the whole score more than once for one user action? | **Yes, in flows; per single action only through P12, which is unreachable** | See §3. |

## 3. Repeated whole-score decodes for one user action or flow (record arm)

| Flow | Whole-score decodes | Repeated on the same score state? |
|---|---|---|
| `addAnalyzedHarmonyToSelection` (OI-401's loop) | N, one per selected (staff, tick), all inside one open command | yes, N−1 repeats. **But no user action reaches this function at the landing**: it is declared in `inotationinteraction.h:258`, implemented, mocked (`notationinteractionmock.h:262`) and replicated by tests, and no `registerAction`, menu item or other caller exists in `src/` (git grep). The actions named "add chord symbols to selection" go to `addHarmonicAnnotationsToSelection` (one decode). |
| Select a note, right-click, choose Tune as | 1 (status bar, cached) + 0 (context menu hit) + 1 (Tune as, bypassed inside its command) + 1 (status-bar refresh after the commit, new state) | **yes**: Tune as decodes again the state the cache already holds. |
| Select a note, then Tools > Tune selection (single note → its measure) | 1 (status bar) + 1 (applyRegionTuning, direct) + 1 (refresh after the commit) | **yes**: the region-tuning decode repeats the cached state (same excluded staves). |
| Select a range, then Tools > Add chord symbols / Roman / Nashville | 1 (direct) | no, as long as no cached record of the same state exists (a range selection takes no status-bar decode: `rangeAccessibilityInfo`, `notationaccessibility.cpp:120-121`) |
| Tools > chord track (implode) | 1 (direct; its excluded staves differ from the status bar's, so its input differs) | no |
| Every edit, undo or redo while one note stays selected (including each note entered in note input, which selects the new note) | 1 per edit (status-bar refresh via `notationChanged`, `notationaccessibility.cpp:48-50`), skipped only when nothing is shown (`:962-971`) | no (a new state each time), but one whole-score decode per keystroke-level edit |

**False-negative path (not established).** Suppose a `selectionChanged` or `notationChanged` notification fires while
a command is open and a single note is selected. The status bar then decodes the whole score per notification and
stores nothing. In the paths I read, the notifications come after `commitChanges`/`endCmd`. That covers
`notationundostack.cpp:57, 79, 103, 144`, `notationinteraction.cpp:337-346`, `drag` (which notifies `dragChanged`, not
`notationChanged`, `:1365`) and `endDrag` (after `apply`). I did not enumerate every `notifyAboutNotationChanged` and
`notifyAboutSelectionChangedIfNeed` site (24 in `notationinteraction.cpp`) against an open command. A counted run would
settle it: `notationRecordProduceCount` across a drag or a note-input sequence.

## 4. Mismatch against D-260 and the 22:27 requirement (span asked vs span analyzed)

All 9 user-reachable in-app actions (P08-P11, P13-P15, counting the three annotation actions as one) analyze the whole
score. What each asks is a note (status bar, context menu, Tune as), a range or a note's extent (annotation emit,
tune selection, implode), or nothing at all (the two fallbacks). D-260 requires the selection, grown for evidence until
convergence. None of the 9 conforms. The batch tool (B01-B08) and its Python launchers (Y rows) analyze the whole score
**on explicit request**, one score per process, so they conform to requirement (1) as the batch tool and the gate.

## 5. Tests

- **Tests that pin how many decodes happen:** 10 tests. These are T20 (six: `NotationNoteSeamRecordCache.*`), T21 (two:
  `NothingShownDoesNotDecode`, `SomethingShownDecodesAsBefore`) and T22 (two: `RecordArmRegionTuningProducesOncePerCall*`),
  all through `notationRecordProduceCount()`. T19 pins legacy window builds. No test pins decodes for Tune as, annotation
  emit, implode or the context menu. No Python test pins decode counts.
- **Tests that decode the whole score while asserting a passage:** the snapshot suite. `MatchesGoldenSnapshot` (11
  scores) makes 3 whole-score joint decodes per score. tickRegional's cached produce and annotation's direct produce
  read the same state with the same (empty) excluded set. Implode's decode is on a fresh copy with two empty staves
  appended and excluded. Yet every assertion lies in the first 16 measures (`kMaxAnalysisMeasures`,
  `pipeline_snapshot_tests.cpp:249`; K279-1 has hundreds of measures, `:247`). `SectionRecordAdapterAnnotation` makes 5
  decodes (chorale 001 three times) and `ImplodeRecordArm` 4, both asserting within 16 measures. The per-test times
  and savings are R's.
- **The test arm depends on the shared flag.** Tests that do not set `useJointNotationRecord` run whatever arm the
  process holds. The notation_tests window-cache tests (T19) require window builds that only the legacy arm makes. So
  at the start lines, the ambient flag in notation_tests is **OFF** there, and T14, T15, T16 and T17's helper run the
  **legacy** arm, not the production one. Several record-arm tests set the flag OFF unconditionally when they finish
  (`notationnoteseam_recordcache_tests.cpp:93`, `notationtuning_tests.cpp:203`, `pipeline_snapshot_tests.cpp:1278,
  1376, 1874`), while the production default is ON (`composingconfiguration.cpp:178`). This is inferred from code and
  the passing suite; I did not observe it at run time.

## 6. Not callers (looked at and excluded)

- `tools/a8_rebaseline_measure.py` (the gate's a8) reads committed outputs and launches nothing (no `subprocess` or
  launcher import at the landing).
- These text-only mentions launch no analysis: `tools/audit/**` data files (`.json`, `.csv`, `.tsv`) and the audit
  generators whose only subprocess is `git` (`gen_artifact_inventory.py`, `gen_inventory.py`, `gen_july_screen.py`,
  `gen_signature_sweep.py`, `l5/gen_harness_dispositions.py`, `specaudit/*_sweep.py`); `tools/notation_seams/*`;
  `tools/joint_estimator/gen_*.py` and `adoption_measure.py` (their own subprocess is `git`; they read driver outputs);
  `tools/compare_analyses.py`, `dcml_parser.py`, `music21_batch.py`, `wir_placement_check.py` (its `Popen` starts its own
  workers on existing a8 output).
- `tools/tests/test_check_parity_launcher.py` and `test_run_validation_launcher.py` mock `subprocess.run` (row Y29).

## 7. Prediction against finding (prediction.md, unedited)

- E1 (10-20 production sites with wrappers; 40-80 with tests; 15-40 Python): 16 P + 4 L production rows; 28 test
  groups covering about 110 call lines; 15 Python groups covering 43 launching files (plus 2 launcher tests that only
  mock). Within range.
- E2 (every production site whole score, none passes a span): **confirmed**. The signature has no span parameter.
- E3 (>80 % of production sites mismatch D-260): **9 of 9 user-reachable actions**.
- E4 (cache dropped on edit, undo, redo; bypassed inside a command): **confirmed**.
- E5 (at least one action decodes the whole score N times inside an open command): the loop exists (P12) but **no
  user action reaches it**. This contradicts OI-401's title ("decodes the whole score once per selected note"), and I
  report it as a surprise (#13). Two real repeats were found instead: Tune as, and Tune selection after a note
  selection, each decode again the state the cache holds.
- E6 (2-6 count-pinning tests): **10**, so above the prediction.
- E7 (legacy arm windowed): **confirmed**. The note seam uses a converging window; the range actions use [start, end).

## 8. What a later build would need (no change made here)

All of it is in `src/` and out of this run's scope. It is recorded per §5 of the instruction.

- A span on the producer's signature.
- The status bar, context menu and Tune as asking for the note's segment.
- Annotation emit, Tune selection and implode asking for their selection, and reading the one cache (or its successor).
- The two implicit whole-score fallbacks replaced by an explicit request.
- The fixed Roman lookahead replaced by convergence.
- A guard test covering the 9 actions above (requirement (1) of 22:27).
