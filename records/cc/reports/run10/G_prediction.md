# G — prediction (written before any change to the grader and before any measurement of its effect)

Read before writing this: the code, the tests, the spec statements named below, and one count of the DCML tables'
labels (`scan.py`): 633 augmented-sixth rows (Ger 359, It 155, Fr 119), Neapolitans written `bII…`, never `N`; 327
distinct (global key, local key) pairs.

## G-1 — what will change

`compare_rn.classify_pair` (the shared per-cell verdict) will read `It…`, `Ger…`, `Fr…` as the three augmented-sixth
classes and `N…` as the lowered second degree `bII`, in one new function in `compare_rn.py`. `split_rn` and
`extract_quality` themselves stay as they are.

| Premise | State |
|---|---|
| `split_rn("It")`, `("It6")`, `("It6/ii")` = None and `extract_quality` of them, `Ger65`, `N6` = `?` are pinned in `test_metric_scripts.py` (rule 1: no pinned value changes), and `joint_estimator/normalize.py` relies on that None | verified, read |
| The joint writer writes `It`, `It/<target>`, `N` with no figure: these classes have no chord factors, so no bass role | verified, `jointrender.cpp`, `jointprimitives.cpp` (`hasRoot` false) |
| The writer's `It` covers the whole family (It, Ger, Fr collapsed to the Italian content) | verified, `probe_decoder.py:980` comment, OI-201 |
| DCML writes `It6`/`Ger6`/`Fr6` in `chord`, with numeral `vii` (It, Ger) or `V` (Fr) applied to V, so its root is #4 (It, Ger) or 2 (Fr) of the key; ours is the key's tonic | verified, tables and `chromaticRootPc` |
| bare `It` = `It6`, `Ger` = `Ger6` = `Ger65`, `Fr` = `Fr6` = `Fr43` | verified for DCML (the tables' `figbass`) and music21 9.9.1 (same pitches) |
| bare `N` = `N6` in RomanText | verified, music21 9.9.1 gives the same pitches |
| When in Rome's `It6` roots on the tonic in `dcml_parser` (its `I` is read as the degree) | unverified by run; read |

**Expected.**
- Because of the root conventions, no `It` of ours can agree in root with a DCML augmented sixth in the same key: every
  such cell is `root_err` today. So parsing alone changes nothing for them; only a rule that compares the class without
  the root would. I expect our `It` duration facing any DCML augmented sixth to be 5 to 25 % of our `It` duration, and
  that facing an Italian sixth of the same target under a third of it: under 0.1 point of all scored duration.
- `N` against `bII6` becomes `exact`; `N` against `bII` stays `partial`. Under 0.1 point.
- a8 can move: When in Rome has `N`/`N6` in 6 chorales and `It6` in 2 labels. Expected: 0 to 10 cells per preset, all
  `partial` to `exact`, no root or key figure moving.
- The new test fails on the code before.

## G-2 — what will be measured

`dcml_joint_grade.annotation_local_key` for every distinct (global key, local key) pair of the ten corpora against
music21 9.9.1's `RomanNumeral(localkey, globalkey)` (tonic = root pitch class, mode = the triad's quality).

| Premise | State |
|---|---|
| DCML reads vi/vii in a minor key on the natural-minor degree whatever the case; music21's default (QUALITY) raises lower-case vi/vii there | verified, `dcml_parser.py:145-165`, M-S23 (b) |
| music21's `Minor67Default.FLAT` is the DCML rule for those degrees | unverified |

**Expected.** With the default setting, differences only where a link is a lower-case vi or vii (with or without an
accidental) read in a minor key, each by exactly one semitone: 5 to 30 pairs. With FLAT, 0 differences. The mode never
differs. No fix, so no G-2 patch.
