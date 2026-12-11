# Chapter 4 desk simulation — predictions written before any case file was opened

Cowork, 2026-12-11, the session started on `records/cowork/progress.md` ("Who does what" item 1), `claude-opus-5-5`.
Written after a directory listing of the *When in Rome* chorale folders and before any of the files named below was
opened. **Declared:** the listing showed file sizes; folder 004's `analysis.txt` and `analysis_BCMH.txt` are both 567
bytes, so P7 is not blind.

**Cases (rule fixed before opening):** the five lowest-numbered *When in Rome* chorale folders that hold
`analysis_BCMH.txt`: 001, 002, 003, 004, 005. For each: `analysis.txt`, `analysis_BCMH.txt`, `remote.json`, and the
BCMH original of the same chorale under `tools/BCMH_dataset/` (the reduction with its `**harm` spine, and the
unmodified KernScores source).

**What is traced (principle #17 (c)):** chapters 1 to 3's comparison applied to two human annotations of one chorale,
FIRST whether each step fires on the case (control flow), THEN what moves.

| # | Prediction | Kind |
|---|---|---|
| P1 | *When in Rome* folder NNN pairs with BCMH `chorNNN` (one numbering): 5 of 5. | pairing |
| P2 | `analysis_BCMH.txt` repeats the labels of the BCMH `**harm` spine with at most one label different per chorale, in at least 4 of 5. | translation |
| P3 | At least 95 % of the BCMH labels start at a moment where the full chorale has a note onset (the reduction moves no onset). | alignment |
| P4 | `analysis.txt` carries more labels than `analysis_BCMH.txt` in at least 4 of 5; the extra labels sit mostly on passing and neighbor sonorities. | harmonic pace |
| P5 | The two agree on the opening key in 5 of 5; their number of key changes differs in at least 2 of 5. | key, OQ-M5 |
| P6 | Over moments both label, agreement orders root ≥ chord share ≥ whole label (M-S24), the losses mostly inversion and seventh. | components |
| P7 | At least one of the five `analysis.txt` files is identical or nearly identical to its `analysis_BCMH.txt`. Not blind (see above). | independence |
