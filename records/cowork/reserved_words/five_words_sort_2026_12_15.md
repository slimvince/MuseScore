# The five chosen words sorted whole: every bare use of *sharpen*, *register*, *tie*, *flat* and *instrument*

> Cowork, 2026-12-15, the session started 19:40 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, at `refs/heads/master` = `8f4c24d687…`. Ruled by the rulings log's entry of 2026-12-15, 19:26
> (the sample's choice, A): each chosen word's bare uses in the six specification files, Appendix B of `FRAMEWORK.md`
> left out, are sorted whole, and each non-musical use outside a kept former wording or a quotation gets its
> qualified wording. **Algorithm: none.** Documentation only: this file says which words of the specifications would
> be edited, and how; no method or algorithm is changed. The method currently decided is the one the standing file's
> section 3 states [relayed: the rulings log, 2026-12-15, 19:26]. This file is the input to the gathered list; it
> edits nothing.

## How the list was made

**The uses.** `remaining_words_count.py` (beside this file, unchanged) was run once over the six staged copies, with
`--appendix-b-line 1913 --sample 1000 20261215`, and the rows of the five words kept. With 1000 at least each word's
pool, the draw is the whole pool (the script's line 163). The six staged copies hash equal to their blobs in the tree
of `8f4c24d687…` [checked: the script's printed hashes against `git rev-parse` at the current commit, and
`git hash-object` on the device files], the same blobs the sample read, so line 1913 still opens Appendix B. The pools
hold 5, 53, 99, 12 and 17 bare uses, 186 in all, as the sample's table says [checked].

**The sorting.** The codes are the sample's (`remaining_words_sample_2026_12_15.md`, *"What was drawn, and how it was
sorted"*): **M**, the musical sense, which the bare word carries; **V**, the verb *to measure* (none of the five words
has a V use); **N**, a non-musical sense the convention says must be qualified. An N use inside a kept former wording
(*"(was: …)"*) is marked **F**, and one inside quotation marks (a ruling's or a source's words) is marked **Q**; such
a use is not edited. A mention of the word itself (the convention restated in a file's banner) is sorted M. One reader
(this sitting) read every use in the text around it; a short helper script reported, for each use, the quotation
marks open before it in its paragraph, an open *(was: …)*, and the line introducing a `>` block, and every use it
flagged was read again. Every row, with its file, line, codes and wording, is in `five_words_sort_2026_12_15.tsv`
beside this file.

**Judgment calls a second reader might sort differently:**
- Rows 2128 and 2129 (L3 line 1882, *register* twice): sorted N, to be edited. They stand in a `>` block under a line
  naming Ruling 2 of `cowork_rulings_2026_11_03_l3_key_areas_sitting.md`, but their sentence (*"As that record
  states, …"*) is not in that ruling file [checked: `git grep` at the current commit for *As that record states* and
  *own route* finds nothing there], so they are taken as the specification's own words.
- Rows 2124, 2125, 2127, 2131 and 2136 (L3 `>` blocks under a line naming a ruling): sorted Q [checked: a phrase
  of each found in the ruling file named by `git grep` at the current commit]. Rows 2130, 2132, 2133, 2134 and 2135
  (L3 `>` blocks introduced as a ratification surface's text, *"as … states it after the check"*, lines 2017 and
  2282): sorted Q [reading: not searched in the surfaces].
- Row 2040 (L2 line 1762, *"only breaks ties"*): sorted Q. It is D-383's words inside a quoted ruling; the helper's
  quotation-mark count misses a quotation nested in a quotation, so the reading decides.
- Row 2144 (the measurement-design file's line 75): sorted N, to be edited. It stands in that file's own `>` banner.
- *tie* in a fact about the notated tie (*tie decision*, row 1999; *tie republication*, row 2002; *tie boundary*, row
  2033): sorted M.
- Row 2071 (the axis file's line 1228, *"(was: "ties them")"*, in the sense *links*): sorted N, F.
- Row 2637 (*the strengths there are flat*): given the convention's *featureless*; a reader might instead put it to
  the user with rows 2630, 2634 and 2639.

## The result

| Word | Bare uses | M | N | of N, in a quotation (Q) | of N, in a former wording (F) | To edit | of these, the convention's wording | of these, put to the user | The sample's estimate of N (range) |
|---|---|---|---|---|---|---|---|---|---|
| *sharpen* | 5 | 0 | 5 | 0 | 0 | 5 | 0 | 5 | 5 (5 to 5) |
| *register* | 53 | 7 | 46 | 20 | 1 | 25 | 0 | 25 | 42 (26 to 50) |
| *tie* | 99 | 59 | 40 | 5 | 4 | 31 | 20 | 11 | 59 (31 to 82) |
| *flat* | 12 | 5 | 7 | 2 | 0 | 5 | 2 | 3 | 6 (3 to 9) |
| *instrument* | 17 | 10 | 7 | 0 | 0 | 7 | 7 | 0 | 7 (3 to 12) |
| **All five** | **186** | **81** | **105** | **27** | **5** | **73** | **29** | **44** | 119 (68 to 158) |

Each word's count of N lies inside the sample's range for it.

**The senses found** [reading]:
- *sharpen*: *made more precise* in four uses, and *made stronger* in one (row 2624, a ground given stronger
  evidence). The convention gives no qualified form.
- *register*: of the 25 uses to edit, 16 mean `DECISIONS.md` (*register entry D-479*, *register status*, *the
  register's route*; five of the 16 by reading); 8 mean the research folder's list of sources, which `FRAMEWORK.md`
  itself calls the *citation register* (line 1840); and 1 is a verb, *never registers as a tonic arrival* (line
  1299). The convention names only *the open-items register*, which no use here means alone.
- *tie*: two senses. The act of choosing between equal readings (its flag, its rule, its order), for which the
  convention gives *tie-break*; and the equality itself (*exact ties are rare*, *two readings tie*), for which it gives
  nothing. A ruled precedent for the second: the axis file's former wording at line 878, *"two notes would tie"*,
  became *"two notes would reach the same points"* (Ruling 1 of the axis ratification surface 3).
- *flat*: a profile with no peaks, where the convention's *featureless* fits (rows 2637, 2638); and three senses it
  does not fit: *unnested* (row 2630, against a recursive grammar), *absent* (row 2634, a gradient across the three
  metrical levels), and *read as one level* (row 2639, an annotation whose levels are pooled).
- *instrument*: each of its seven non-musical uses means a measurement tool, except at `FRAMEWORK.md` line 1544, the
  order of reading as the guard, where the convention's *check* fits.

## The edits

Each row gives the text as it stands in its line and the text it would become. *Remark* says where the change
reaches a neighboring line or depends on a reading. Rows 2042 and 2043 are one phrase (*On ties: a tie* becomes *On
tie-breaks: a tie-break*).

**sharpen, the wording put to the user** (5):

| Row | File and line | Now | Becomes | Remark |
|---|---|---|---|---|
| 2623 | FRAMEWORK 317 | relevant sharpens the harmonic analysis | relevant makes the harmonic analysis more precise |  |
| 2624 | FRAMEWORK 538 | its ground is sharpened:** | its ground is strengthened:** |  |
| 2625 | L0/L1 428 | Given (charter), sharpened. | Given (charter), refined. |  |
| 2626 | L0/L1 509 | Given (charter), sharpened. | Given (charter), refined. |  |
| 2627 | L0/L1 1698 | proxy hazard, sharpened. | proxy hazard, refined. |  |

**register, the wording put to the user** (25):

| Row | File and line | Now | Becomes | Remark |
|---|---|---|---|---|
| 2095 | FRAMEWORK 1299 | never registers as a tonic | never counts as a tonic | a verb; the convention names no qualified form |
| 2096 | FRAMEWORK 1511 | source in the register is not | source in the citation register is not |  |
| 2097 | FRAMEWORK 1512 | paper in the register whose | paper in the citation register whose |  |
| 2098 | FRAMEWORK 1514 | The register marks that row | The citation register marks that row |  |
| 2099 | FRAMEWORK 1515 | against the register's rows | against the citation register's rows |  |
| 2100 | FRAMEWORK 1517 | Consequence for the register: | Consequence for the citation register: |  |
| 2101 | FRAMEWORK 1549 | a one-line register entry | a one-line decisions-register entry | [reading]: the text does not name the file |
| 2102 | FRAMEWORK 1630 | either register, | the decisions register, the open-items register, | [reading]: the text does not name the two |
| 2103 | FRAMEWORK 1723 | But the register records | But the decisions register records |  |
| 2104 | FRAMEWORK 1840 | citation register stated | citation register stated | already qualified: stands as written if *citation register* is approved |
| 2105 | FRAMEWORK 1840 | the register consequence | the citation-register consequence |  |
| 2106 | FRAMEWORK 1895 | two register | two citation-register | [reading], not established: the research folder's files are not in git; the line after begins *files in the research folder* |
| 2107 | FRAMEWORK 1900 | two registers by targeted read | the decisions register and the open-items register by targeted read | [reading]: the text does not name the two |
| 2108 | L0/L1 865 | to the register's route | to the decisions register's route | [reading]: the text does not name the file |
| 2110 | L0/L1 971 | into any register. | into the decisions register or the open-items register. | [reading]: the text does not name them |
| 2128 | L3 1882 | its register status | its decisions-register status |  |
| 2129 | L3 1882 | for the register's own route | for the decisions register's own route |  |
| 2138 | voice-leading axis 467 | **Register entry D-479 | **Decisions-register entry D-479 |  |
| 2139 | voice-leading axis 575 | register entry D-479's per-voice | decisions-register entry D-479's per-voice |  |
| 2140 | voice-leading axis 712 | Register entry D-479, | Decisions-register entry D-479, |  |
| 2141 | voice-leading axis 766 | its register entries | its decisions-register entries |  |
| 2142 | voice-leading axis 1061 | Register entry D-389 | Decisions-register entry D-389 |  |
| 2143 | voice-leading axis 1092 | Register entry **D-408** | Decisions-register entry **D-408** |  |
| 2144 | measurement design 75 | their register rows | their decisions-register rows |  |
| 2145 | measurement design 772 | D-352's register row | D-352's decisions-register row |  |

**tie, the convention's wording** (20):

| Row | File and line | Now | Becomes | Remark |
|---|---|---|---|---|
| 1983 | FRAMEWORK 576 | the **tie flag** | the **tie-break flag** |  |
| 1985 | FRAMEWORK 1166 | full tie breaking is enabled | full tie-breaking is enabled |  |
| 2041 | L2 1980 | and the tie is flagged | and the tie-break is flagged |  |
| 2042 | L2 1981 | On ties: a tie | On tie-breaks: a tie | with 2043, *On tie-breaks: a tie-break* |
| 2043 | L2 1981 | ties: a tie | ties: a tie-break | with 2042 |
| 2044 | L2 1985 | flagged tie with a named rule | flagged tie-break with a named rule |  |
| 2045 | L2 1988 | Derived, for ties. | Derived, for tie-breaks. |  |
| 2048 | L2 1991 | and the tie flag carries | and the tie-break flag carries |  |
| 2050 | L2 1993 | or if the tie is not flagged | or if the tie-break is not flagged |  |
| 2052 | L2 2001 | — the tie order, | — the tie-break order, |  |
| 2054 | L2 2084 | L2-S42; the tie flag | L2-S42; the tie-break flag |  |
| 2055 | L2 2084 | the named tie rule | the named tie-break rule |  |
| 2058 | L2 2238 | L2-S43's tie rule | L2-S43's tie-break rule |  |
| 2060 | L3 1515 | tie is flagged.** | tie-break is flagged.** | the line before ends *and the* |
| 2061 | L3 1516 | A tie broken by evaluation order | A tie-break by evaluation order |  |
| 2062 | L3 1518 | inherit L2's tie flag | inherit L2's tie-break flag |  |
| 2065 | L3 1525 | or the tie is not flagged | or the tie-break is not flagged |  |
| 2066 | L3 1654 | tie order removes | tie-break order removes | the line before ends *L3-S36's* |
| 2073 | measurement design 2918 | ties going to the annotation's order | tie-breaks going to the annotation's order |  |
| 2076 | measurement design 4181 | the tie order beside L2-S43 | the tie-break order beside L2-S43 |  |

**tie, the wording put to the user** (11):

| Row | File and line | Now | Becomes | Remark |
|---|---|---|---|---|
| 1984 | FRAMEWORK 1016 | Exact score ties between candidate readings are real | Exactly equal candidate scores between candidate readings are real |  |
| 1986 | FRAMEWORK 1711 | Exact score ties are real | Exactly equal candidate scores are real |  |
| 2046 | L2 1990 | Exact ties are rare. | Exact equalities are rare. |  |
| 2047 | L2 1991 | Ties are then common | Equalities are then common | the same sentence takes 2048's *tie-break flag* |
| 2049 | L2 1992 | at an exact tie. | at an exact equality. |  |
| 2059 | L3 1513 | two L3 readings tie to the precision | two L3 readings are equal to the precision |  |
| 2063 | L3 1522 | Exact ties are rare. | Exact equalities are rare. |  |
| 2064 | L3 1524 | at an exact tie. | at an exact equality. |  |
| 2072 | measurement design 1378 | a tie that remains is broken by an order | an equality that remains is resolved by an order |  |
| 2074 | measurement design 3272 | the matching leaves a tie | the matching leaves an equality | the line after begins *between the two* |
| 2075 | measurement design 3570 | a tie that remains is broken by the order | an equality that remains is resolved by the order |  |

**flat, the convention's wording** (2):

| Row | File and line | Now | Becomes | Remark |
|---|---|---|---|---|
| 2637 | voice-leading axis 672 | the strengths there are flat and | the strengths there are featureless and |  |
| 2638 | voice-leading axis 675 | a flat profile. | a featureless profile. |  |

**flat, the wording put to the user** (3):

| Row | File and line | Now | Becomes | Remark |
|---|---|---|---|---|
| 2630 | FRAMEWORK 1307 | a flat sequence cannot | an unnested sequence cannot | the unnested sense; *featureless* would change the meaning |
| 2634 | L2 612 | flat (continuous Baroque textures) | absent (continuous Baroque textures) | the line before ends *a repertoire whose gradient is* |
| 2639 | measurement design 3596 | the annotation is read flat and | the annotation is read as one level and | the one-level sense; *featureless* would change the meaning |

**instrument, the convention's wording** (7):

| Row | File and line | Now | Becomes | Remark |
|---|---|---|---|---|
| 3 | FRAMEWORK 197 | **C-7 — An instrument is trusted | **C-7 — A measurement tool is trusted |  |
| 4 | FRAMEWORK 1429 | the unestablished instrument C-7 forbids | the unestablished measurement tool C-7 forbids |  |
| 5 | FRAMEWORK 1544 | instrument, and the record | check, and the record | the line before ends *The order is the* |
| 7 | L2 192 | is itself an instrument applies | is itself a measurement tool applies |  |
| 13 | L3 600 | Ground truth is itself an instrument [RULED | Ground truth is itself a measurement tool [RULED |  |
| 14 | L3 1414 | An instrument or recorded value is | A measurement tool or recorded value is |  |
| 16 | measurement design 4241 | (e) An instrument or recorded value | (e) A measurement tool or recorded value |  |

## Found while sorting, not acted on

1. **`FRAMEWORK.md`'s banner names a phrase §10 does not hold.** Lines 81 to 83 say the bare word means a violin
   *"except in §10 where the measurement sense is written out in full as measurement instrument"*. §10 (lines 1338 to
   1432) holds no such phrase and holds a bare non-musical use at line 1429 (row 4) [checked: in the staged copy the
   phrase *measurement instrument*, searched line by line, stands only at line 83]. The exception describes no line
   of §10, before or after row 4's edit: a staleness fix for the gathered list.
2. **The counting script knows one qualifier for *register*.** `QUALIFIERS` in `remaining_words_count.py` holds only
   *open-items*, so *the decisions register* and *the citation register*, written with a space, still count as bare
   (the hyphenated *decisions-register* counts as joined) [checked: the script run over the wordings above].
   `added_text_check.py` imports the same list. If the user approves those two forms, the list gains *decisions* and
   *citation*: a tool fix for the dispatch, beside Owed items 14 and 17.
3. **Which file some uses of *register* mean is a reading.** The files `FRAMEWORK.md` line 1895 calls *two register
   files in the research folder* are not in git [checked: `git ls-tree` of the current commit, names holding
   *register*], so which two they are is not established; and the tree holds other files whose names end in
   *register*, besides `DECISIONS.md` and `OPEN_ITEMS.md` (`cowork_candidate_lever_register.md`,
   `cowork_product_tool_register.md`), so *either register* (line 1630) and *two registers* (line 1900) are read as
   those two. Rows 2101, 2102, 2106, 2107, 2108 and 2110 carry the reading in their remark.

## What goes to the user

**Algorithm: none.** Every question below only chooses wording in the specifications.

The 29 uses with the convention's wording need no further ruling (the rulings log, 2026-12-15, 19:26). The 44
others were four wording questions, one per word, put one per turn; each was answered *yes* (the rulings log,
2026-12-15, 19:54, 19:56, 19:56 and 19:57), so the tables above stand as ruled:
1. *register* (25 uses): *the decisions register* (and, before a noun, *decisions-register*, as L2 line 781 and the
   measurement-design file's line 75 already write it); *the citation register* (`FRAMEWORK.md`'s own name, line
   1840); *counts as* for the verb at line 1299.
2. *tie*, the equality (11 uses): *equality* for the noun and *are equal* for the verb;
   *exactly equal candidate scores* for `FRAMEWORK.md`'s *exact score ties*.
3. *sharpen* (5 uses): *makes … more precise* (line 317), *strengthened* (line 538), and *refined* for the three
   label-like uses (L0/L1 lines 428, 509 and 1698), as answered on 2026-12-15 at 19:56 (the rulings log).
4. *flat* (3 uses): *unnested*, *absent*, *read as one level*.
