# Piece C — prediction (written before any change; #17b)

Piece C of run 7: OI-410, Part B item 2 of the 17:28 surface. One file changes, `tools/wir_placement_check.py`, and
one new test file, `tools/tests/test_wir_placement_check_cause_classes.py`. No worklist rows (the worklist has none
with `piece` = C).

## What I will change

1. **"label newly read"** (check 2). The side worker records, through its own tools dir, (i) its own parse of each
   graded chorale's When in Rome file (`dcml_parser.parse_rntxt_file`: measure, beat, chord_symbol per label) and
   (ii) for every distinct token of those files' measure lines, whether its own parser reads the token as a label
   when it stands alone after a key (`m1 C: <token>`). Check 2 classes a label added after (no label with its key
   before) as "label newly read" when: the before side's parser does not read its token, the after side's does, the
   after side's parse has the token at that measure and beat, and the before dump has no label at the after tick and
   the before parse no label at that measure and beat. A replacement (before label X at tick t absent after, after
   label Y at the same tick and place, Y not read by the before parser and read by the after parser, the before
   parse showing exactly X there and the after parse not X) classes both X and Y "label newly read".
2. **"root changed at an unchanged place"** (check 2's root list): a label with the same key on both sides, at the
   same tick, whose root pitch class differs and whose transposition offset is the same on both sides. (Different
   offsets stay "transposition (T)"; a root change with a moved tick stays UNEXPLAINED.)
3. **`against_run2`**: a chorale's row is classed "label newly read" when every label differing from run 2 is one
   check 2 classed "label newly read" and run 2's entry for it equals the before dump's. A root change moves no tick,
   so it never makes a row there (the comparison is by tick).
4. Check 4 counts both classes as causes (through `cause_class`, as it does the others). The Markdown's check 2
   table gains the two rows and lists every label of either class with both readings.
5. Role `same-placement` keeps "no label may move": a newly read label there stays UNEXPLAINED.

## Expected effect

- **a8: no figure moves** (the checker grades nothing; a8_rebaseline_measure is not touched). **No analysis output,
  no golden, no other tool's recorded figure moves.** The checker's own verdicts move only where a move now has one of
  the two causes:
  - run 6's K1-3 (role placement, before `82924c12e4`, after it + `K1-3.patch`): check 2 and check 4 go from NOT HELD
    to **held**; 8 labels classed "label newly read" (6 added: bwv174.5 m3 b2.0 `N`, m3 b4.0 `N6`; bwv2.6 m2 b4.0
    `N6`; bwv248.35-3 m9 b3.0 `N`; bwv276 m26 b4.5 `N6`; bwv418 m13 b3.0 `N`; 2 replaced: bwv276 m26 b4.5 `VI6`,
    bwv418 m13 b3.0 `IV`); the 5 UNEXPLAINED `against_run2` rows (bwv174.5, bwv2.6, bwv248.35-3, bwv276, bwv418)
    classed "label newly read"; every judged check held → exit 0. Check 3, the replica and every check-5 figure
    unchanged against `K1-3_checks/wir_placement_checks.json`.
  - run 6's K1-4 (role same-placement): 3 labels classed "root changed at an unchanged place" (bwv176.6 1, bwv81.7
    2); checks 2 and 4 → **held**; exit 0. Table unchanged against `K1-4_checks/`.
  - run 5's commit check (`records/cc/reports/run5/checks_C/`): every `held` value unchanged (all held), the table,
    `figures_moving` and check 3 unchanged. Its kept inputs: `S_P/` and `S_WT/` (a8, dumps, hashes) are on disk;
    `wt-P/tools` is not kept (re-created from `2e3337550d`, M's commit, by `git archive`, its four module hashes
    compared with those `side_before.json` records), the after tools re-created from `02c03eda21` likewise. Check 2's
    by-cause counts are expected unchanged (1,955 moved labels; no label of run 5 was added outside the unfolded
    chorales, and I expect no unfolded chorale's second-pass copy to carry a token P's parser skips — if one does,
    it moves from "repeat unfolded" to "label newly read", same verdict, and I report it).
- New tests: 5 (one per class, the replacement, an `against_run2` row, a move with neither cause staying UNEXPLAINED)
  plus one for the side worker's token reading on a stub parser; all fail on the code before (UNEXPLAINED causes, or
  a TypeError/AttributeError for the new helpers and parameter), all pass after. The existing three
  `test_wir_placement_check_*.py` files pass unchanged.
