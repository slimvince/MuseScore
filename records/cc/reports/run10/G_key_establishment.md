# G-2 — the DCML grader's local-key reading against music21

**Result: established, for what it checks.** `tools/dcml_joint_grade.py` reads every distinct (global key, local key)
pair of the ten DCML corpora to the same tonic and mode as an independent instrument, once that instrument is set to
the DCML rule for the sixth and seventh degrees in minor. No unexplained difference is left; no fix, no patch.

**What this checks:** how the DCML key labels are resolved to a tonic (as a pitch class) and a mode. **What it does not
check:** how our keys are compared with them (the reading of our key string, the verdicts, the placement of the labels
in time), and not the spelling of a tonic, which the grader does not compare.

## The check

- **Data:** the ten corpora of `compare_rn.CROSS_CORPORA`, every row of every table: 327 distinct pairs, 103,085 rows, 13
  pairs with a chained local key (such as `vi/V`).
- **The grader's side:** `annotation_local_key`, then `compare_rn._dcml_key_tonic`, the two calls its verdicts make.
- **The independent side:** music21 9.9.1 `roman.RomanNumeral(localkey, globalkey)`: tonic = the root's pitch class, mode =
  the triad's quality. A chain is read twice, as one figure and link by link from the right; both ways agree.
- **Beside it:** the tables' own `globalkey_is_minor` and `localkey_is_minor` columns.
- **Files:** `key_establish.py` (the script), `key_table.md` (the counts and all differing pairs), `key_establishment.json`
  (every pair).

| Instrument | Equal | Differ |
|---|---|---|
| music21, its default setting (`QUALITY`) | 313 of 327 | 14 pairs, 324 rows |
| music21, `sixthMinor` and `seventhMinor` = `FLAT` | 327 of 327 | 0 |
| the mode, against the tables' own minor flags | 327 of 327 | 0 |

## The 14 differences, explained

All 14 are a lower-case `vi` or `vii` (some with an accidental) read in a minor key, and they are all the pairs of that
form in the data. In each, music21's default is exactly one semitone higher; the mode agrees.

The cause is the convention, not an error. music21's default takes a lower-case `vi` or `vii` in minor as the raised degree
(`vi` in A minor = F sharp minor). The DCML standard counts these degrees on the natural minor scale whatever the
numeral's case (`vi` in A minor = F minor); the measurement specification states this (M-S23 (b)), and it is
`dcml_parser.CONVENTION_DCML`. music21 documents `FLAT` as the same rule ("lowered ^6 is used for the root no matter what"),
and with it nothing differs.

`FLAT` was named in the prediction, before the comparison was run, as the setting expected to match. It was not picked
afterwards to fit.
