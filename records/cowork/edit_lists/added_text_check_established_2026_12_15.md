# R-1's check script, established once against a hand search (#19)

> Cowork, 2026-12-15, the session started 19:26 on `records/cowork/progress.md` ("Next", item 1 (c)), model
> `claude-opus-5-5`, at `refs/heads/master` = `8f4c24d687…`. **Algorithm: none.** A tool for checking documentation
> text; it decides nothing.

## What was checked

`added_text_check.py` beside this file (blob `d334f415be…`), written under R-1 of the measurement-design phase's
retrospective (the rulings log, 2026-12-15, 18:52; its wording adopted at 19:15). It imports the form rules of
`records/cowork/reserved_words/remaining_words_count.py` (blob `9464b19289…`, not changed) and adds *figure* in its
own process by that script's rule (the singular and the -s form). Its British families are its own; its docstring
lists them.

## The hand search, on two named texts

Each passage was read by hand first, and the script was run on it after.

1. **The L2 specification** (`cowork_derived_specification_l2_2026_10_10.md`, blob `6687e7115f…`, equal to its blob
   at `8f4c24d687…`), lines 1560 to 1590. By hand: no bare reserved word (three *candidate score(s)*, at lines 1567,
   1577 and 1579, are qualified); six British spellings: *normalised* at 1567, 1568 and 1574, *normalisation* at 1569
   and 1585, *modelling* at 1586. The script: the same six, and no reserved-word hit.
2. **The pre-audit cleanup surface** (`ratification_surfaces/cowork_pre_audit_cleanup_surface_2026_12_15.md`, blob
   `75ffb0c7aa…`), lines 23 to 41. By hand: 24 bare uses (line 26: *key*, *note*, *root*, *interval*; line 28:
   *figure*; line 36: ten words; line 38: nine words), *map key* at line 27 qualified, no British spelling. The
   script: the same 24, row for row, and nothing else.

## Two further checks

**The whole L2 file, against a broad search.** Before the hand search, the script was run over the whole L2 file
(blob as above), and its British hits were compared with a broad search by `grep` for tokens ending in -is or -ys
plus a suffix, tokens holding *our*, tokens ending in -tre, -bre, -gre or -vre, tokens with a doubled *l* before -ed,
-ing, -er or -or, and a list of single British words. That search found one British token the script missed,
*mislabelled* (line 467): the doubled-*l* rule matched only from the start of a token. The rule was corrected to
allow letters before the base word. After it, every British token of the broad search was printed; the tokens it found
and the script did not print are American spellings (*premise*, *otherwise*, *raised*, *revise*, *pairwise*,
*compromise*, *rises*, *raises*, *likewise*, *four*, *fourth*, *our*, *source*, *sources*, *called*, *caller*,
*controlled*, *falling*, *filled*, *misspelling*, *respelled*, *respelling*, *spelled*, *spelling*, *telling*,
*unspelled*). The final script prints 522 rows on that file: 449 bare uses of reserved words and 73 British
spellings. (The L2 file's British spellings are older text; no British spelling already in the specifications is
edited, under the discard of 2026-12-14, 21:27 [relayed: the standing file §4, Owed item 11].)

**One constructed line per family and per exemption**, run once:

```
colour unfavourable centre centimetres modelled mislabelled counsellor grey programme catalogue judgement whilst paediatric per cent
organised analyser recognisable analyses crises
precise advise surprise noise raise premise otherwise exercise expertise rise arising promising cruise franchise paradise
contour hour glamour controlled spelled caesura dialogue analysis basis
`colourMap` and `the figure` and figure-ground and the figures and a map key and dynamic programming
```

Expected and printed: every word of line 1 (14 rows); line 2's first three words and *analyses* (marked as possibly
the plural of *analysis*), not *crises*; nothing from lines 3 and 4; from line 5, *colourMap* marked as inside code
and *figures* as a bare reserved word, but not *the figure* (inside code), *figure-ground* (joined), *map key* or
*dynamic programming* (qualified). 20 rows in all.

## How far this reaches

The British families are a fixed list: a British spelling outside them is not printed. The whole-L2 run is what shows
how much they cover, on one file. The hand searches and the broad search are one reader's (this sitting).
