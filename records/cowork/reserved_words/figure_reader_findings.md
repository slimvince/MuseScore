# Reader check of the "figur" inventory

Checked: `records/cowork/reserved_words/figure_inventory_reader_view.txt` (690 lines) and `figure_inventory_sorted.tsv` (commit line `70537e52715a3f0f95234c34bebb8a503518c493`), against the eleven documents as uploaded. For every one of the 690 rows, the full line in the .tsv is identical to the line at that number in the uploaded document, and the token at the stated column is the stated token. The reader view and the .tsv agree on id, sense, file and line for all 690 rows.

## 1. Rows I would sort differently

Each of these is a place where the text talks about a name or a phrase, not about a figure. Nine of them were sorted by the automatic rule R-FB ("followed by bass"), which cannot see that the phrase is being quoted or that the text asks what the phrase means.

| id | file:line | given | I would give | reason |
|---|---|---|---|---|
| F0106 | cowork_derived_specification_l0_l1_2026_09_03.md:411 | musical | word-named | "carried beside L0 as annotation of a named kind ("composer's figures")": the quoted words are the name given to the kind. |
| F0117 | cowork_derived_specification_l0_l1_2026_09_03.md:1784 | musical | word-named | "annotation of a named kind, *composer's figures*": as with F0106, the italic words are the kind's name. |
| F0283 | cowork_derived_specification_l3_2026_11_08.md:1264 | musical (R-FB) | word-named | "part of what the charter's *figured bass* means": the sentence asks what the charter's phrase means. |
| F0286 | cowork_derived_specification_l3_2026_11_08.md:1266 | musical (R-FB) | word-named | "the list names *"the figured bass"* without a grain": this quotes the list's wording. |
| F0287 | cowork_derived_specification_l3_2026_11_08.md:1266 | musical (R-FB) | word-named | This is the former wording of F0283, quoted after "(was:", and it has the same "what the charter's *figured bass* means". |
| F0315 | cowork_derived_specification_l3_2026_11_08.md:1770 | musical (R-FB) | word-named | "whether the charter's *figured bass* means the continuo grain at all": the question is about the phrase's meaning. |
| F0497 | cowork_derived_specification_measurement_design_2026_12_09.md:2236 | musical | word-named | "**Terms this portion adds** ...: *written figures* (M-S42)": a list of the names of terms, and no figure is spoken of. |
| F0498 | cowork_derived_specification_measurement_design_2026_12_09.md:2236 | musical | word-named | "*figure stretch*" appears in the same list of term names. |
| F0499 | cowork_derived_specification_measurement_design_2026_12_09.md:2236 | musical | word-named | "*spelled figure share*" appears in the same list of term names. |
| F0500 | cowork_derived_specification_measurement_design_2026_12_09.md:2237 | musical | word-named | "*figure-number share* (M-S43)" appears in the same list of term names. |
| F0607 | cowork_derived_specification_measurement_design_2026_12_09.md:2548 | musical (R-FB) | word-named | "a search of ... `docs/` for *thoroughbass*, *BCFB*, *Bach_chorale_FB* and *figured bass*": the phrase is a search string. |
| F0612 | cowork_derived_specification_measurement_design_2026_12_09.md:2565 | musical (R-FB) | word-named | "Where today's design says "figured bass" it means the label's own figures": the passage is about what the quoted phrase means. |
| F0614 | cowork_derived_specification_measurement_design_2026_12_09.md:2566 | musical (R-FB) | word-named | "the parenthesized DCML changes it calls *"figured-bass tokens"*": this quotes a tool's name for something that is not figured bass. |
| F0615 | cowork_derived_specification_measurement_design_2026_12_09.md:2567 | musical (R-FB) | word-named | "the precision-metric design's last step, "L4 — figured bass", is a sub-split of `partial` by inversion figure": this quotes a step's title in order to say what the title really covers. |
| F0640 | cowork_derived_specification_measurement_design_2026_12_09.md:3065 | musical (R-FB) | word-named | "removes the parenthesized tokens it calls *"figured-bass tokens"*": this quotes the tool's name, as F0614 does. |
| F0660 | cowork_derived_specification_measurement_design_2026_12_09.md:4089 | musical | word-named | "a change the analysis classes as *figure*": the italic word is the class label. The same label is sorted word-named at F0346 (line 197) and F0656 (line 3944), "*figure* for the inversion". |

## 2. Rows I find doubtful but would not change

- **F0031** (docs/rules/conventions.md:56, word-named), with **F0032** (:56, musical, R-FIG) and **F0034** (:71, musical, R-FIG). The entry reads "*figure* (a reported figure vs figuration)", and line 71 reads "*figure* (figuration; the other is *number* / *value*)". Inside these sense notes, "a reported figure" is sorted word-named, but "figuration" is sorted by its sense (musical). The two are handled differently. The inventory's own note on F0031 already points at this. I leave all three as they are because deciding them is one rule: are the words that spell out a sense inside a sense note uses or mentions? It is not a per-row error.
- **Headwords of glossary tables, all sorted musical:** F0046 (FRAMEWORK.md:99, "| **Figure** | A chord's inversion ... |"), F0075 (FRAMEWORK.md:1990, the same entry), F0121 (l2:56, "**Figure**: which chord member is in the bass"), F0171 and F0172 (l3:60, "**figure** (which chord member is in the bass ...)", current and former wording), F0175 (l3:74, "| **Figured bass** | In this file: ..."), and F0334, F0337, F0340, F0344 (measurement design:179 to 182, "**written figures**", "**figure stretch**", "**spelled figure share**", "**figure-number share**").
  - The artifact's own definition of word-named gives "a passage that defines what the word means" as its example, and a glossary entry is such a passage. Meanwhile, the sentence-form definitions at l2:41 (F0119) and l3:46 (F0167) are sorted word-named.
  - Against that, every glossary table is treated the same way, so this is again one rule-level choice: does a glossary headword count as the word named? Each row is consistent with the others under the reading the sorter chose.
- **F0659** (measurement design:3950, musical): "the *root* and *figure* classes are not read". The italic word names a change class, as at F0346 and F0656 (word-named). Here, though, the class is referred to rather than its name being given, so I read it as a use. Even so, it sits close to F0660.
- **Code and file identifiers, sorted musical:**
  - `<FiguredBass>` element: F0225 (l3:1172), F0302 (l3:1285), F0306 (l3:1294).
  - The DCML event `FiguredBass`: F0535 (measurement design:2418).
  - `<figured-bass>` element: F0533 (:2417).
  - The parts of the hyphenated PDF file name `q4-ju-et-al-2020-figured-bass-annotation-ismir.pdf`: F0521 (:2399), F0546 (:2435), F0570 (:2478).
  - These name an element type or a file, not a figure. Musical is defensible because each name denotes thoroughbass figures. The point bears on check (a) below, where the same word inside underscore-joined file names was left out of the inventory.
- **F0625** (measurement design:2645, musical, flagged uncertain in the inventory): "file list and figure counts". I checked line 2653, which names the count the rework added: "a figure holding 9, 11 or 13 written after a numeral". So these are counts of written label figures, and musical is right. I list it here only because the inventory flags it. The flag can be cleared.

## 3. Checks (a) and (b)

**(a) Missing occurrences.** I counted every case-insensitive "figur" that is not preceded by a letter, in each of the eleven files, and compared the count with the inventory's rows for that file. I also matched them position by position (line and column).

| file | in file | in inventory |
|---|---|---|
| CLAUDE.md | 5 | 5 |
| ARCHITECTURE.md | 24 | 24 |
| FRAMEWORK.md | 56 | 55 |
| cowork_derived_specification_l0_l1_2026_09_03.md | 21 | 18 |
| cowork_derived_specification_l2_2026_10_10.md | 47 | 47 |
| cowork_derived_specification_l3_2026_11_08.md | 175 | 163 |
| cowork_derived_specification_voice_leading_axis_2026_12_02.md | 3 | 3 |
| cowork_derived_specification_measurement_design_2026_12_09.md | 361 | 359 |
| docs/rules/conventions.md | 5 | 5 |
| docs/rules/gate_and_preset_policy.md | 6 | 6 |
| docs/rules/guiding_principles.md | 5 | 5 |
| **total** | **708** | **690** |

The 18 that are not in the inventory all sit inside file names joined by underscores. The inventory's search evidently treated the underscore as part of a word, so it did not count these.

- `cowork_rulings_2026_11_03_l3_figured_bass_sitting.md`, 16 times:
  - FRAMEWORK.md:452
  - l0_l1:1472, 1542, 1593
  - l3:74 (column 443), 1169 (col. 305), 1180, 1209, 1234, 1244 (col. 471), 1257 (col. 135), 1259 (col. 258), 1263, 1266 (col. 393), 1275 (col. 377), 1772
- `census_figures_2026_12_11.tsv`, twice: measurement design:2223 and 2392.

Under a search that treats the underscore as part of a word, the per-file counts match the inventory exactly. Whether these 18 should be in it is a scope question. The inventory does include the same word inside hyphen-joined file names (F0521, F0546, F0570), so the two kinds of file name are handled differently.

Outside the stated scope, but noted:
- "unfigured" appears 10 times (l3:1150 once; measurement design:2457, 2462, 2464 twice, 2466, 2470, 2471 and 2524). It does not begin with "figur", so the definition excludes it, but it is the same musical word.
- Every "configur…" was correctly left out: 66 in ARCHITECTURE.md, 2 in the voice-leading file, 1 in the measurement design file, and 1 in the gate policy.

**(b) Double counting.** None. All 690 ids are unique, and no two rows share the same file, line and column. A few rows repeat text that also appears elsewhere, but each one is a separate occurrence in the documents, not the same occurrence counted twice:
- CLAUDE.md repeats five principles from guiding_principles.md.
- Measurement design:449 quotes the gate policy (F0347 and F0039).
- Measurement design:5421 quotes its own M-S18 (F0682 and F0386).
- Several "(was: ...)" former wordings repeat the current text, for example F0287 and F0283.
- The identical "(e) The span figure" lines are at l3:1181, 1210 and 1235.

## 4. Confirmation

I read all 690 rows. I confirmed 651 as sorted correctly. I would sort 16 differently (section 1). I list 23 in section 2 and would leave them unchanged: 22 are doubtful, and one is F0625, which turns out to be right on checking.
