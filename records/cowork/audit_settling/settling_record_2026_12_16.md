# The settling step of question 1: which code is reached only through the legacy arm, 2026-12-16

> Written 2026-12-16 by the Cowork session started 10:30 (Stockholm) on `records/cowork/progress.md` ("Next", item 2),
> model `claude-opus-5-5`. It carries out the settling step that the ruling of 2026-12-16, 09:05, question 1 (B)
> requires before the inventory is cut: OI-180's six-item map and the legacy path its dated entry names are left out of the
> audit once it is shown, function by function, that the code is reached only through the legacy arm; a row the step
> cannot settle is audited. **Algorithm: none.** It decides the audit's scope only through the user's answers to
> `ratification_surfaces/cowork_audit_settling_surface_2026_12_16.md`; nothing here is ruled.
> Everything was computed on a clone of the central repository at `2bcb585bb3…` (the tip after the caller-scan run;
> `src/` is unchanged since the start commit `65c6a95e60…` of that run).

## 1. Why the caller scan's edge list could not settle it alone

The scan's `calls_module_edges.csv` is a list of names, not resolved calls. A first graph built on names alone
(the module's names, and by name between the files outside the module) reached the legacy stack from almost every
live function: method names shared by unrelated classes (`decode`, `redecodeRange`, `changeCost`), field names that
equal function names, and common names outside the module (`score`, `find`, `context`) joined everything to
everything. On names alone, 3 module functions came out reached only through the legacy arm [checked: the first
script's run]. So the step uses a compiler-resolved graph inside the module.

## 2. The method

1. **Inside the module, references resolved by clang** (libclang 18.1.1, `scripts/cg_module.py`): every `.cpp` and
   `.h` of `src/composing/` outside `tests/` is parsed; every reference from a function or type definition to a
   module declaration (calls, uses of a function's name, type references, overloaded references) is an edge between
   USRs. The muse framework and Qt headers are not in the repository: each missing include is an empty stub file
   (`scripts/make_stubs.py`), so clang recovers from errors in files that include engraving headers. 1,107
   definitions, 30,413 references. Every function of the inventory's `specaudit_functions.csv` for those files is a
   definition clang found, except 31 rows that are not functions (an initializer list and 30 `idiomSet` table rows)
   [checked: by script; 788 equal by file, name and line, 18 by file and name].
2. **Where clang's tree is incomplete, names fill in.** A name of a module definition standing in a module
   function's lines, on a line where clang recorded no reference to that spelling, becomes an edge to every
   definition of that name, except a field read through an object (a name after `.` or `->` not followed by `(`)
   and except inside a type's body (member declarations are not calls). 502 such edges. Without this step, 440 of
   the scan's 3,535 name edges had no clang reference on their line, and one function (`verticalScore`) came out
   exempt though `candidatesForWindow` calls it at `chordslicedecoder.cpp` line 481, a call clang had not recorded
   [checked].
3. **Virtual calls** reach the same-named method of every class derived from the callee's class.
4. **Outside the module, names** (`scripts/settle2.py`): the 22 reaching non-test files and `tools/batch_analyze.cpp`
   (the one file outside `src/` that includes the module), cut into functions by the generator's own
   `extract_functions`. Edges into the module by every module name (the conservative policy *all*; the policy
   *specific* gives a slightly larger exempt set and is not used). Edges between those files only to functions of
   the bridge files (`notation*bridge*`, `notationanalysisinternal.h`, `batch_analyze.cpp`) whose name nothing
   else outside the module defines.
5. **The legacy arm**, read at the code (`scripts/legacy_segments.tsv`): the flag-false tail of
   `analyzeHarmonicContextAtTick`; the `else` of `if (record)` in `emitHarmonicAnnotations`; the flag-false tails of
   the annotation, implode and tuning entries; the legacy `else` in `emitImplodedChordTrack`; the batch tool's
   default pipeline after the `--joint-inference` return (`main`, lines 5620 to 5759). An edge on those lines is a
   legacy edge. One legacy-only site is not marked, the pedal block (OI-194); a missed site only keeps code live.
   `analyzeHarmonicContextAtTickUncachedForTesting`, which its own comment calls *"NOT the production path"*, is
   treated like test code: it confers no reach and is not the legacy arm.
6. **Production entry points**: every function of a non-bridge file outside the module, every bridge function nothing
   calls, every module virtual method, the module's registration and configuration files, and file-scope
   initializers. Module functions are reached only through callers. **The batch tool's diagnostic options** (lines 5380
   to 5602 of `main`, and `runSliceValidation`, `runKeyModeDecode`, `runChordDecode`, `runReachBackAB`, `runVlDump`,
   `runFullSpine`, `runJointProbe` and the two writers only they call) are the subject of the surface's question 1.
   The joint estimator's own diagnostic options (`main`, lines 5215 to 5243) stay production callers under every
   reading; making them neutral leaves C unchanged [relayed: the fresh reader's run].
7. **Settled:** R_L is everything reachable from the legacy edges over all edges; Live is everything reachable from
   the production entry points over non-legacy edges; *exempt* is R_L minus Live. A unit in neither set is *unreached*: no
   production code reaches it (dormant or test-only code); it is audited.

## 3. The results under the three readings of the diagnostic options

| Reading | The diagnostic options are | Module functions exempt | Module types exempt | Rows of A exempt (of 8,271) |
|---|---|---|---|---|
| strict | production callers | 5 | 0 | 24 |
| **C** | neither production nor the legacy arm | **203** | **95** | **2,735** |
| wide | the legacy arm | 304 | 168 | 3,739 |

[checked: `settle2.py` and `rows.py` on the clone, policy *all*.] Under C, 549 module units are reached from the legacy
arm; 251 of them are also reached in production and stay in the audit; 204 module units are unreached. Every
production path of the joint estimator is live: `produceNotationRecord`, `assembleNotationRecord`, `decodePiece`,
`analyzeSectionFromRecord`. The core of the legacy path is exempt: `analyzeHarmonicRhythm`, `analyzeChord`,
`analyzeRegions`, `analyzeSection`, `findTemporalContext`, the segmenter's `greedyExpandSegmentation` and `fillGap`,
`applyPostScoringGates` with `promoteToWinner`, `analyzeKeyMode`, `resolveKeyAndModeRanked`, the key-mode decoder's
`changeCost`. Outside the module, 45 units are exempt (24 in the batch tool, one of them a spurious unit `locateMeasureByTick` at
lines 741 to 742 inside `convertNotationRegion`; 21 in the notation bridges), 12 of them
caller units of the scan (41 branches, 20 literals). The exempt rows by the files' tags: L2 2,240, mixed units 250,
L3 87, L1 85, voice-leading 44, L0 13, write-back 10, measurement 4, outside 2; by the files' statuses: `unclear`
1,435, `survives` 1,019, `retires` 157, `partly retires` 124. No file is exempt whole (its include lines stay).
The per-unit result is `out/settle_reading_c.csv` (each with the chain that reaches it); the per-row result is
`out/rows_settled_reading_c.csv`.

**Under strict**, P9 leaves out almost nothing: the legacy stack is held live by the diagnostic options, which run it
(`runFullSpine` calls `analyzeScore`; `runChordDecode` runs `analyzeChord` through the chord-slice decoder).
**Under wide**, P9 also leaves out the dormant code only the diagnostic options run — the isolated L3 key-mode and L4
chord-slice decoders, the function layer's cadence, progression and grouping code — which is not the legacy path
OI-180's dated entry names, of which the six-item map names only a few pieces.

## 4. The check by hand (#19)

Fifteen exempt module functions under C were drawn with seed 1216 (`scripts/handcheck.py`), and every reference to
each name in `src/` and `tools/batch_analyze.cpp` outside tests was found with `git grep -w` (a route that shares no
code with clang) and placed in its enclosing function. **Every reference lies in an exempt function, in a legacy
segment, in a comment or a declaration, or belongs to a different function of the same name** (`cofDistance` in
`jointprimitives.cpp` beside the one in `keymodesequence.cpp`; `distinctPitchClassCount` in
`sparsechordrefinement.cpp` beside the one in `sectionanalyzer.cpp`), or lies in `redecodeRange`, which nothing
calls [checked: `out/handcheck_reading_c.txt`]. The five functions exempt under strict (`diagnoseChord`,
`writeCounters`, `collectSoundingAt`, `forceChordTrackQualityFromKeyContext`, `setJointKeyWiringEnabled`) were each
checked the same way, all five. The check does not cover operators (`operator==` of `KeyState` is exempt on clang's reference alone)
or reachability through framework callbacks (a module function called by Qt or the framework other than through a
virtual method would be missed, and would come out exempt or unreached).

## 5. Known limits

(1) Clang's tree is incomplete in files that include engraving headers; names fill in, so an edge is added, never
lost, except where a call is written without its name (an operator, an implicit conversion, a destructor).
(2) Outside the module the graph is by name, so liveness is over-counted there, which can only shrink the exempt set.
(3) The legacy segments were read at the code by the writer; a segment missed makes code live, never exempt.
(4) Test code confers no liveness and is not an entry point.
(5) Rows on a file's scope (include lines, namespace-scope constants) are never exempt.

## 6. What was found on the way (errors, classed)

The first graph counted every module function with a caller as an entry point, so the legacy stack came out live; the
fallback first drew edges from member declarations inside class bodies. Both were found by the writer's own reading
of the witness chains before any result was used, and corrected. Neither is one of the seven tells.

## 7. The fresh reader's check, and the answers

One fresh subagent, given this record, the surface, the scripts, the outputs and the clone, re-ran every reading and
reproduced every number. It drew its own sample (14 functions and 6 types, seed 777) and grepped all 331 exempt
names over every non-test `.cpp`, `.h`, `.qml` and `.js` file: no production caller was missed, every exempt type is
named only in exempt or unreached code, the module has no `Q_INVOKABLE` method, and its `std::function` slots are
filled inside exempt code. It found all seven legacy segments true at the code.
- **First kind, upheld:** the surface called C *"the ruling's own test"*; the ruling's literal test, with its clause
  *"a row the step cannot settle is audited"*, points to strict, and C is a reading (the diagnostic options treated
  like tests). Corrected: the surface now says so and gives C's cost as the rows it leaves out on that reading.
- **First kind, upheld:** the test-only A/B helper was made a legacy source though the ruling does not name it.
  Corrected: it is neutral like tests (`run_c.sh`, `run_strict.sh`, `run_wide.sh`); one bridge unit changes, so 45
  units outside the module are exempt; nothing in the module changes.
- **Second kind, corrected:** 22 reaching non-test files, not 26; the joint diagnostic options named (§2.6); the
  spurious batch unit named (§3); the run scripts for strict and wide added; the caller units' count in the surface
  (56 outside tests, 99 in tests); this section, which the surface cited before it existed.
- **Second kind, recorded and not changed:** in `settle2.py`, a virtual method that the legacy arm also reaches is
  never an entry point; a call through a pure-virtual interface points to a declaration with no definition and is
  dropped by both clang and the name fallback; file scopes outside the module are never entry points. None changes a
  result at this commit (every such caller is exempt today); a later run must close them before it is reused.
The corrections were not checked by a second reader: they are the reader's own two settlements and text fixes.
