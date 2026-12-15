# R-8's count: the nineteen remaining reserved words in the six specification files

> Cowork, 2026-12-15, the session started 19:01 on `records/cowork/progress.md` ("Next", item 1 (a)), model
> `claude-opus-5-5`, at `refs/heads/master` = `8f4c24d687…`. Ruled by R-8, alternative B, of
> `cowork_measurement_design_phase_retrospective_2026_12_15.md` (the rulings log, 2026-12-15, 18:52): each remaining
> word of the OI-229 cleanup is counted in the six specification files before any further word is chosen. **The
> counts are unsorted by sense:** a bare use may be musical (and conformant) or not. **Algorithm: none.** This file
> counts; it decides nothing.

**What was counted.** The nineteen words of the known-collisions list (`docs/rules/conventions.md` lines 50 to 59)
other than *figure*, by `remaining_words_count.py` beside this file, over the six files at the blobs below (staged
copies, each hashed equal to its blob in the tree of `8f4c24d687…`). A use is *bare* unless it is inside an inline
code span, joined to another word by a hyphen, underscore, slash or dot, or directly qualified by a qualifier
`conventions.md` lines 61 to 76 names (*candidate/content/total score*, *map/cache/lookup key*, *operating mode*,
*open-items register*, *dynamic programming*). Forms counted: each word and its -s form; for *sharpen*, also -ed,
-ing and -ings. Other inflections (*scored*, *measured*, *rooted*, ...) are not counted. The script's docstring
states each rule. Appendix B of `FRAMEWORK.md` (its line 1913 to the end), which is never edited, has its own column
and is left out of the total.

**Checked once against hand counts (#19).** *tie* in the L3 file: 8 bare and 1 joined (*near-tie*, line 264), equal
token for token to the script's per-token view. *score* in the voice-leading axis file: 7 bare and 2 qualified
(*candidate score*, lines 86 and 809), equal token for token. The code-span rule was not exercised by either check.

Blobs counted:
- `FRAMEWORK.md`: `f5d7f5bbd6…`
- `cowork_derived_specification_l0_l1_2026_09_03.md`: `6a36d8a886…`
- `cowork_derived_specification_l2_2026_10_10.md`: `6687e7115f…`
- `cowork_derived_specification_l3_2026_11_08.md`: `b4462a8d62…`
- `cowork_derived_specification_voice_leading_axis_2026_12_02.md`: `73afcd8cfd…`
- `cowork_derived_specification_measurement_design_2026_12_09.md`: `9a42c2a6d0…`

Table 1. Bare uses per word and file, unsorted by sense.

| Word | FRAMEWORK (outside App. B) | FRAMEWORK App. B | L0/L1 | L2 | L3 | voice-leading axis | measurement design | Total (App. B left out) |
|---|---|---|---|---|---|---|---|---|
| *instrument* | 5 | 0 | 1 | 6 | 2 | 1 | 2 | 17 |
| *score* | 40 | 18 | 37 | 41 | 19 | 7 | 102 | 246 |
| *key* | 29 | 10 | 24 | 45 | 64 | 19 | 419 | 600 |
| *measure* | 10 | 10 | 4 | 14 | 5 | 4 | 82 | 119 |
| *stem* | 1 | 0 | 13 | 0 | 0 | 0 | 3 | 17 |
| *note* | 65 | 25 | 197 | 98 | 72 | 133 | 269 | 834 |
| *mode* | 6 | 2 | 4 | 48 | 11 | 5 | 71 | 145 |
| *tie* | 8 | 1 | 52 | 20 | 8 | 5 | 6 | 99 |
| *dynamic* | 1 | 1 | 9 | 1 | 5 | 1 | 0 | 17 |
| *register* | 13 | 7 | 6 | 9 | 14 | 7 | 4 | 53 |
| *beat* | 10 | 5 | 41 | 11 | 24 | 8 | 53 | 147 |
| *scale* | 12 | 3 | 0 | 11 | 16 | 13 | 15 | 67 |
| *interval* | 12 | 3 | 20 | 11 | 41 | 80 | 62 | 226 |
| *resolution* | 5 | 1 | 6 | 6 | 8 | 3 | 7 | 35 |
| *sharpen* | 2 | 1 | 3 | 0 | 0 | 0 | 0 | 5 |
| *flat* | 3 | 1 | 0 | 6 | 0 | 2 | 1 | 12 |
| *root* | 18 | 12 | 2 | 45 | 61 | 0 | 171 | 297 |
| *part* | 15 | 4 | 25 | 27 | 79 | 64 | 58 | 268 |
| *rest* | 27 | 8 | 38 | 16 | 19 | 38 | 40 | 178 |
| **All nineteen** | **282** | **112** | **482** | **415** | **448** | **390** | **1365** | **3382** |

Table 2. The tokens not counted as bare, all six files together (Appendix B included).

| Word | Inside code | Joined | Qualified | Bare | All tokens |
|---|---|---|---|---|---|
| *instrument* | 0 | 0 | 0 | 17 | 17 |
| *score* | 7 | 11 | 69 | 264 | 351 |
| *key* | 14 | 136 | 0 | 610 | 760 |
| *measure* | 3 | 8 | 0 | 129 | 140 |
| *stem* | 0 | 0 | 0 | 17 | 17 |
| *note* | 19 | 98 | 0 | 859 | 976 |
| *mode* | 4 | 19 | 0 | 147 | 170 |
| *tie* | 2 | 16 | 0 | 100 | 118 |
| *dynamic* | 0 | 0 | 1 | 18 | 19 |
| *register* | 1 | 6 | 0 | 60 | 67 |
| *beat* | 1 | 9 | 0 | 152 | 162 |
| *scale* | 0 | 12 | 0 | 70 | 82 |
| *interval* | 0 | 1 | 0 | 229 | 230 |
| *resolution* | 0 | 4 | 0 | 36 | 40 |
| *sharpen* | 0 | 0 | 0 | 6 | 6 |
| *flat* | 0 | 3 | 0 | 13 | 16 |
| *root* | 0 | 23 | 0 | 309 | 332 |
| *part* | 20 | 132 | 0 | 272 | 424 |
| *rest* | 2 | 11 | 0 | 186 | 199 |
