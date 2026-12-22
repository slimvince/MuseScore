# Piece T — prediction (#17b), written before any change

Written 2026-12-22, before the worktree was changed. Not edited afterwards.

## What the rule will give (the file's own rule: `_piece_transposition` over the raw parse, frozen corpus, landing's placement)

- bwv226.2, each of Baroque, Jazz, Default: modal offset **3** (our root − When in Rome root, mod 12).
- Coverage fraction **≥ 0.90** on every preset (Cowork's root test: 111 of 112 labels at +3; the aligned-region unit
  counts our regions, not labels, so a few regions may fall on passing/rootless spans and lower it a little).
  Below 0.70 on any preset, or a modal offset other than 3, is a STOP.
- Aligned regions: between 40 and 120 per preset (a chorale of ~112 labels; our segmentation differs by preset), the
  three presets within a few regions of each other.

## Tests

- The new test file adds 2–3 tests; all pass. `tools/tests` goes from 184 to 184 + (the new file's count); no other
  test changes.
- `wir_transposition_offset("bwv226.2")` returns 3 after the change (0 before).
- `_transpose_region` maps a G-major region (root G = 7, global/local key `G`) to root 10 and keys `Bb`.

## Effect on the a8 measurement (for the session's act 5; T makes no measurement of its own)

- Alone at W's parent: only bwv226.2's cells change; root agreement on the chorale figures rises by about 0.3–0.6
  points per preset (one piece of ~326, its ~100 % root-disagree mass becoming mostly agree); key agreement rises
  too for the cells where our key is B-flat major (the global key G becomes Bb).
  No other stem's cells move. The ordinary hard stop passes; the class-(b) root-fail duration falls.
- On top of W: the same direction and about the same size (bwv226.2's placement under W may change its cell grid
  slightly, not its offset).
