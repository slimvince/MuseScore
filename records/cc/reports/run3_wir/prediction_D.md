# Piece D — prediction (#17b), written before any change or measurement, 2026-12-22

## What D changes (planned)

1. `tools/dcml_parser.py`: one public helper placed directly after `wir_transposition_offset`,
   `wir_transposed_pc(stem, pc) -> int` = `(pc + wir_transposition_offset(stem)) % 12`. Chosen
   over a helper that rewrites a music21 parse because all three music21 readers read only pitch
   classes from the parse (key tonic pc + mode; root pc; chord-tone pc set). Mode is unchanged by
   a transposition. `dcml_parser` stays free of music21.
2. `tools/cc_layer3_keymode_baseline.py`: `:531` reads through `dcml.load_wir_regions`;
   `m21_local_index` takes the stem and applies the helper to the music21 key tonic pc (cache
   keyed by path and stem).
3. `tools/cc_layer4_chord_baseline.py`: `m21_chordtone_index` takes the stem and applies the helper
   to the music21 root pc and to every chord-tone pc (cache keyed by path and stem).
4. `tools/compare_when_in_rome.py`: `parse_analysis` gains an optional `stem` and applies the helper
   to the root pc when one is given. Its own `main` never reads a Bach chorale (its index takes only
   folders with a `score.mxl`; the chorale folders hold `remote.json`), so its own output cannot
   move. The only caller that reads chorales is `tools/compare_bach_wir.py` (it imports
   `parse_analysis`), which must pass the stem: that file is not named in the brief (flagged).
5. A new test file under `tools/tests/`.

## Expected effect (quantitative)

- **a8:** no output file changes (every a8 output byte-identical to `G0/a8_start`). D does not
  touch `load_wir_regions` or anything a8 reads.
- **Python suite:** the start counts plus D's new tests; nothing else changes.
- **Only the 12 transposed stems move**, in every script below. Every figure of every other stem
  is identical.
- **`cc_layer3_keymode_baseline.py` (default Increment-B mode, baroque and jazz):**
  - Unchanged on every split: `pieces`, `aligned`, `scorable`, `our_keyfail`,
    `our_keyfail_legacy`, `gt_keyfail`, `stable`, `concur`, `concur_known`, `m21_missing`,
    `unamb`, `amb`, `dur_unamb`, the coverage and music21 lines. (Both sources shift by the same
    offset, so stability and two-parser concurrence are unchanged.)
  - Up: `unamb_full` and `dur_unamb_full`, and `amb_top1`; down by the same region total:
    `amb_in_top2` + `amb_neither` (and possibly `amb_flagged`). Direction: up on the full match.
    Magnitude on the `all` split, per preset: `unamb_full + amb_top1` rises by about 150 regions
    (range 50 to 400), roughly the 12 stems' scorable regions where our key equals the WiR key
    shifted by the offset. The `test` split moves only if one or more of the 12 stems fall in it.
  - The SANITY line (`legacy` stable full-match) rises by a similar count (its stable total
    unchanged).
  - The `--legacy-audit`, `--characterize` and `--decompose` modes do not move (they already read
    through `load_wir_regions` and do not use the music21 index).
- **`cc_layer4_chord_baseline.py` (baroque and jazz, decoder vs per-region baseline):**
  - Coverage, `aligned`, `gt_present`, `scorable`, `our_rootfail`, `gt_rootfail`, `slices`,
    `notes` unchanged.
  - Root match up (both per-region baseline and decoder) on the splits holding the 12 stems:
    about 25 regions per stem that ours roots correctly, i.e. a rise of roughly 150 to 300 matches
    on the `all` split per preset; the duration-weighted line up by well under one point on `all`.
  - Membership: `gt_ct` and `ct_tp` up, `gt_nct`, `ct_fp`, `nct_fn` down, on the 12 stems only;
    the printed report shows only the `test` split, so it moves only if a transposed stem is there.
- **`compare_bach_wir.py` (through `compare_when_in_rome.parse_analysis`):** `Total WIR annotations`,
  `matched`, `no_match` unchanged; `Root agree` up by roughly the 12 stems' annotations our analysis
  roots correctly (about 200 to 400 annotations), all on the 12 stems.
- **`compare_when_in_rome.py` own run:** byte-identical output (no Bach chorale is in its index).
