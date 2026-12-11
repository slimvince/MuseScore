# Edit list — chapter 4's adopted wordings written into chapters 1 and 3 of the measurement-design specification, its terms moved to §0, with staleness fixes and four owed fixes

> **STATUS: WRITTEN and CHECKED 2026-12-11** by the Cowork session started 12:44 on `records/cowork/progress.md`
> ("Next", item 1), model `claude-opus-5-5`. **Checked by tool** by the writing session (§1 item 1): every current text
> was cut by script from the file it edits and occurs once; every ruled new text was cut by script from §C4.1 and §C4.3
> of the specification and re-wrapped, with the clause labels written in the chapters' form, its words compared by
> script with the ruled text; the established applier,
> `tools/audit/stretch_verify/apply_edit_list.py`, run on copies of the four files outside the repository, gave H5 and
> H4's expected blobs. **Checked by a fresh reader** (a separate agent given this file, the Claude Code instruction, the
> rulings log's entries of 2026-12-09, 21:55 and 2026-12-11, 12:31 to 12:45, the specification before and after the
> edits, OI-179's detail file after them, lines 138 to 146 of the guiding principles and the standing file's §2):
> its findings were checked at the files and applied: the banner's algorithm sentence (Edit 13) put in the
> rulings log's terms; act numbers and the guard commit's condition corrected in §1; the statuses of chapter 4's
> statements (Edits 14 to 21) and two sentences of §C4.3's note (Edit 9) added as staleness fixes; Edit 25's
> *"two different readings"* made *"two separately made readings"*; §1 items 3 and 5 corrected. Not adopted: changing
> the *Source class* of M-S3 and M-S28 (a source class names where a statement comes from, which the amendments do not
> change [reading]); and the bare *score* it asked about in OQ-L2-29's line, which reads *whole-reading score*
> there, qualified as the conventions require. The Edits as listed here were applied again on copies after these
> corrections and gave H5. It runs under
> `records/cc/instructions/cc_instruction_chapter4_application_2026_12_11.md`, not under the standing lighter
> applier-run instruction (that instruction's act 2 still names tools the guard now holds as historical records, and
> it does not yet carry the regeneration rule: the standing file §2 items 4 and 8, §4 Owed item 6).
>
> **Labels.** **[checked]** read or run at the object by this session; **[relayed]** taken from a record not re-read at
> its home; **[reading]** this session's inference, the user's to correct.

## 0. The run's header (route C: H1, H3, H4, a short H5, H7, H8)

- **H1. The rulings this list carries out.** The rulings log `records/cowork/rulings/cowork_rulings_log.md`, entries of
  2026-12-11: 12:31 (M-S3 (e) as amended, "A"), 12:33 (M-S28 (f) as amended, "B") and 12:39 (chapter 4 ratified, "A";
  with it the amended wordings of §C4.3 adopted for chapters 1 and 3, §0's row *pivot*, the last sentence of M-S30 (a),
  and the move of §C4.1's terms to §0), with the correction of 12:45 (six terms, not five). Edits 1, 3, 5, 6 and 7 carry
  those words. The other edits are documentation only: two pointers (§1 item 3), staleness fixes the application makes
  due (the user's rule of 2026-09-22; the leaner method's point (2); §1 item 4), and four fixes owed by
  `records/cowork/progress.md` "Next" item 2 (§1 item 5). **What the list does to the algorithm:** Edit 3 writes in
  M-S28 (f) as amended, which bears on the algorithm as the specification defines it through M-S20 (a) (ruled
  2026-12-11, 12:33); the list decides nothing further, and no ratified wording of the analysis changes. Every other
  edit changes no algorithm. It changes no code.
- **H3. The three session-start values (ruling 2 of 2026-11-27)** [checked: read on the device 2026-12-11]:
  - `STATUS.md`: 12,041 bytes, modification time 1795856653795;
  - `DECISIONS.md`: 122,453 bytes, modification time 1796750283922;
  - `tools/audit/nongating_apparatus_rows.json`: 178,409 bytes, modification time 1796597307743.
- **H4. The files the edits change, each with its blob at the start and its expected blob after the edits**
  [checked by tool: start blobs by `git hash-object` on the device; the specification file is not yet in git and is
  landed unchanged by the run's act 1, the other three equal their blobs at `027dad960f`; expected blobs from the
  applier's run on copies]:
  - `cowork_derived_specification_measurement_design_2026_12_09.md` (Edits 1 to 21): at the start `02c1f27d5ea4efaac3eed125c20d8d4036a39f1c` (211,303 bytes, 2,170 line feeds);
    after the edits `5afe1cc853322e4cb1f32e4f6fbcf2e57b0cd0e2` (214,018 bytes, 2,190 line feeds).
  - `cowork_derived_specification_l2_2026_10_10.md` (Edits 22 and 24): at the start `6336cf991168715a73b8de8692b6a51949c34eb2` (259,444 bytes, 2,769 line feeds);
    after the edits `5cf0097e66f750595f2f1c44ed82be1919200588` (259,448 bytes, 2,769 line feeds).
  - `cowork_derived_specification_l3_2026_11_08.md` (Edit 23): at the start `b005e549e9083ef76525b8d5d6c3337a5d90a23c` (278,038 bytes, 2,433 line feeds);
    after the edits `63c57ac07ae838b6acc1de05f6c3e2dbf81b7e2d` (278,038 bytes, 2,433 line feeds).
  - `open_items/OI-179.md` (Edit 25): at the start `cf19ab05ca26e97cc808f24ee38e8fd33af695eb` (26,315 bytes, 330 line feeds);
    after the edits `af100ffb85cb38afd763f350d172b7f0cb752ca1` (27,143 bytes, 341 line feeds).
  - No other file. The applier's report must show exactly these four files changed.
- **H5. The applier's expected output:** exit 0; outcome `applied`; checks C1 to C4 all `true`; 25 edits, every current text found once in its turn
  (occurrence count 1); `combined` empty [checked by tool: the run on copies named in the banner].
- **H7. The application commit's subject:** `spec: chapter 4's adopted wordings written into chapters 1 and 3 of the
  measurement-design specification and its terms moved to §0, with staleness fixes there and in the L2 and L3 files and
  a dated note on OI-179 (rulings of 2026-12-11)`.
- **H8. One-off acts:** NO.

## 1. How the edits were made, and what this side chose — declared

1. **Generated, not retyped** [checked by tool]. A script of this session's read the four files as staged from the
   device and cut every current text from the file it edits; each occurs exactly once in its turn. The new texts of
   Edits 1, 3, 5, 6 and 7 were cut from §C4.3 and §C4.1 of the specification and re-wrapped to the file's line width,
   with code spans and statement names (such as `M-S3 (e)`) kept on one line; the script compared each, with white
   space normalized, with the ruled text. One change of layout, no word changed: §C4.3 writes the clause labels as
   *"(e) Version."* and *"(f) Pivots."* in italics whole; chapters 1 and 3 write their clauses as `(e) *Version.*`, so
   the labels are written in the chapters' form.
2. **The ruled edits.** Edit 1: M-S3 (e) in chapter 1, §C4.3's amended wording. Edit 3: M-S28 (f) in chapter 3, the
   same. Edit 5: M-S30 (a)'s last sentence, §C4.3's "Two wordings that follow", (2). Edit 6: §0's row *pivot*, the
   same, (1). Edit 7: the six rows of §C4.1 added at the end of §0's table, word for word.
3. **Two pointers, authored (Edits 2 and 4).** §C4.3 gives each amended clause a *Defense, added* bullet, a *Former
   wording, kept* bullet and an *Algorithm* bullet. The defense bullets read *"as checked above"*, meaning §C4.3's own
   check paragraph, so they cannot be carried into chapters 1 and 3 word for word. Each statement's *Defense* instead
   gains one sentence sending the reader to §C4.3, which keeps all three (M-S3's at the end of its *Defense*, M-S28's at
   the end of its part (f)). The former wordings are not copied into chapters 1 and 3: §C4.3 keeps them, and history is
   kept in git (the leaner method's point (3)), where the file stands from the run's act 1, before any edit.
4. **Staleness fixes, authored (Edits 8 to 21)**, documentation only (the user's rule of 2026-09-22; the leaner
   method's point (2)). Edit 8: §C4.1's table, moved, replaced by a pointer to §0 naming the six terms. Edits 9 and 10:
   §C4.3's note and chapter 4's status say the wordings are now applied, and the note's two sentences on the wordings
   as first ratified are put in the past. Edit 11: §C4.5 item 7 said found item (g) (OI-179's row overstating
   Dilemmadata's count) was owed to this list; it now names the dated note of Edit 25. Edit 12: the file's status said
   *"chapters 4 to 6 are not written"*; the banner's chain of former wordings is not extended, history being in git.
   Edit 13: the file's banner said **"It changes no algorithm of the analysis."** without the two rulings that bear on
   the algorithm through M-S20 (a): 2026-12-09, 21:55 (M-S26) and 2026-12-11, 12:33 (M-S28 (f)) [checked at the
   rulings log]; the added sentence states both in the log's terms, *"bear on the algorithm as the specification
   defines it"*, as chapter 4's banner already does. Edits 14 to 21: chapter 4's statements still read *"Status.
   Proposed"*; ratified, they read *Settled*, as chapters 1 to 3 do (for example M-S3, *"Settled, except OQ-M1"*)
   [checked at the file]; M-S34's status, already *Settled*, is untouched, and every qualifier after the word is kept.
5. **The fixes owed by `records/cowork/progress.md` "Next" item 2.**
   - (a) Edit 22: the L2 file has 37 open questions, `OQ-L2-1` to `OQ-L2-37`, of which five carry ★ (`OQ-L2-2`, 4, 5,
     8, 16), as the line already lists [checked by tool: the list heads counted at the file].
   - (b) Edit 23: the L3 file has 17, five ★ [checked by tool, the same way].
   - (d) Edit 24: OQ-L2-29's bare noun *measure* in the gauging sense becomes *measurement*
     (`docs/rules/conventions.md` lines 64 and 65) [checked at the file]. The same line's *whole-reading score* is
     qualified, as the conventions require of the numerical sense, and is left.
   - (f) Edit 25: OI-179's detail file gets a dated note; the row itself is not edited, because
     `tools/open_items_split_check.py` (its check (c)) requires a row present at the 2026-07-26 split to stay byte for
     byte [checked at the tool's docstring], and the file's own line invites dated notes. The note's figures are
     chapter 4's, checked there at the paper [relayed]. **The principle #21 half of found item (g) is not edited:**
     `docs/rules/guiding_principles.md` says at lines 143 and 144 that Dilemmadata *"identifies dual-annotated pieces
     and computes nothing"*; the file holds no "84" and names Dilemmadata again only at line 189, with no number
     [checked by search of the file]. Of the pieces the paper's two source meta-corpora share, at most 29 carry two
     separately made readings, so the sentence holds, and the progress file's record that #21 says 84 was mistaken
     [reading].
   - (c) **Not in this list, flagged:** British spellings. They stand in every specification file this session
     searched (for example *normalised*, *realisation*, *favours*), some in quoted titles of published work, whose
     spelling must stay; each site needs a judgment, and whether OI-229 (the reserved-word cleanup) covers spelling is
     not checked. "The lines Z2 inserted" could not be located: the record uses *Z2* for commits of more than one chain.
     Carried.
   - (e) `tools/audit/guard_state.json`: the run's act 3 regenerates it and commits it only if the end run equals the
     start run and differs from the committed blob; otherwise it is restored and the differences are reported.
6. **Not in this list:** the standing file and `records/cowork/progress.md`, which the Cowork side rewrote in place and
   the run lands; the evidence folder `records/cowork/measurement_design_ch4/`, landed by the run.

## 2. The edits

### Edit 1 — M-S3 (e), chapter 1: the amended wording (the rulings log, 2026-12-11, 12:31, "A"; §C4.3)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- (e) *Version.* A DCML annotation is read under the standard version its corpus declares for that piece. Where the
  declaration is missing, or is known not to certify the syntax actually used, the reading rule is pinned for that
  corpus before any measurement and stated with it. A RomanText annotation's reading of the sixth and seventh degrees
  in minor, and of the `||` mark, is pinned the same way.
````

New text:

````
- (e) *Version.* A DCML annotation is read under the standard version its corpus declares for that piece. Where the
  declaration is missing, or is known not to certify the syntax actually used, the reading rule is pinned for that
  corpus before any measurement and stated with it. A RomanText annotation's reading of the sixth and seventh degrees in
  minor, and of the `||` mark, is pinned the same way, and where a corpus holds annotations from several sources (*When
  in Rome* does), it is pinned per source, the source being the one M-S9 (d)'s provenance record names, and checked at
  that source's files before any measurement. Unless a source's pinned rule says otherwise, `||` is read by its place in
  the line: between two numerals with no beat token between them, the second preceded by the new key's token, it belongs
  to a pivot (M-S28 (f)); before a beat token, or at the end of a measure's line, it marks a phrase boundary and changes
  no label, span or key. At any other place (between two numerals with no key token, or opening a line before a key
  token or a numeral), the source's pinned rule states the reading.
````

### Edit 2 — M-S3's *Defense*: a pointer to §C4.3 for the amended (e) (documentation only, this list's §1 item 3)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  stated like any other component of it (#16, #19).
````

New text:

````
  stated like any other component of it (#16, #19).
  (e) as amended on 2026-12-11, 12:31 (the rulings log, "A"): its added defense, its former wording and what it does to
  the algorithm stand in §C4.3.
````

### Edit 3 — M-S28 (f), chapter 3: the amended wording (the rulings log, 2026-12-11, 12:33, "B"; §C4.3)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- (f) *Pivots.* Where the reading pinned for a corpus reads `||` as a pivot, as the *When in Rome* guide does (one chord
  written in both keys, the prevailing key's numeral first [checked: `when-in-rome-1c61fe4-syntax.md` line 96]; the 2019
  paper reads `||` otherwise, M-S3 (e)), the ground-truth change is taken to lie at the pivot's span: a change of the
  analysis at either edge of that span, within the tolerance, matches it. On the local-key share (M-S27) the pivot's
  span
  is added to the contested moments of M-S15 (a), a named widening of that list: the acceptable share credits either
  key. The RomanText guide does not say which key is main, so under M-S15 (d) the measurement names the new key in
  advance [reading: chosen so that the strict shares of the two standards place a change alike, the DCML standard
  placing
  it "as early as consistently possible"; the prevailing key, written first, is the alternative].
````

New text:

````
- (f) *Pivots.* A pivot is one chord written in two keys at once: two numerals with no beat token between them, the
  second preceded by the new key's token (`b4 vi C: ii`), with or without `||` between the two numerals (`I || f: III`)
  (M-S3 (e)). Both numerals hold the one span of that chord; the second has no onset or duration of its own. The first
  is read in the prevailing key and the second in the new key, which holds from the pivot's span on. The ground-truth
  change is taken to lie at the pivot's span: a change of the analysis at either edge of that span, within the
  tolerance, matches it. On every share on which the pivot's two readings differ, the local-key share (M-S27) and the
  whole label (M-S14, M-S24) among them, the pivot's span is added to the contested moments of M-S15 (a), a named
  widening of that list: the acceptable share credits either of the two written readings, each with its own key. Neither
  the RomanText paper nor the *When in Rome* guide says which key is main, so under M-S15 (d) the measurement names the
  new key in advance [reading: chosen so that the strict shares of the two standards place a change alike, the DCML
  standard placing it "as early as consistently possible"; the prevailing key, written first, is the alternative]. A
  reader that keeps the prevailing key on the pivot and starts the new key at the next chord, as music21 does, places
  every pivot one span later; it is not used for the local-key column until it has been shown to give this rule's values
  (M-S23 (c)).
````

### Edit 4 — M-S28's *Defense*: a pointer to §C4.3 for the amended (f) (documentation only, this list's §1 item 3)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  every pivot one chord later (MD3-Q3-C3, Academia's inference): the pivot is a case M-S23 (c) covers. (g) MD3-Q3-C23
````

New text:

````
  every pivot one chord later (MD3-Q3-C3, Academia's inference): the pivot is a case M-S23 (c) covers. (f) as
  amended on 2026-12-11, 12:33 (the rulings log, "B"): its added defense, its former wording and what it does to the
  algorithm stand in §C4.3. (g) MD3-Q3-C23
````

### Edit 5 — M-S30 (a), chapter 3: its last sentence (the rulings log, 2026-12-11, 12:39, "A"; §C4.3, "Two wordings that follow", (2))

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  chapter 5's. OQ-L2-7's second case, a restatement after a phrase end, follows the same rule once `||` is read under
  the
  version pinned for the corpus (M-S3 (e)).
````

New text:

````
  chapter 5's. OQ-L2-7's second case, a restatement after a phrase end, follows the same rule once `||` is read as
  M-S3 (e) pins it.
````

### Edit 6 — §0, the row *pivot* (the rulings log, 2026-12-11, 12:39, "A"; §C4.3, "Two wordings that follow", (1))

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
| **pivot** | A chord the annotation writes in two keys at once, RomanText's `\|\|` (statement M-S28 (f)). |
````

New text:

````
| **pivot** | A chord the annotation writes in two keys at once: in RomanText two numerals with no beat token between them (statement M-S28 (f)). |
````

### Edit 7 — §0: the six rows of terms of §C4.1, moved in their words (the rulings log, 2026-12-11, 12:39, "A", with its correction of 12:45)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
| **change point, slice, working span** | Terms of `FRAMEWORK.md` and the L0/L1 specification, used in their sense there; statement M-S22 uses them only as the observables of B1 and B8 name them. |
````

New text:

````
| **change point, slice, working span** | Terms of `FRAMEWORK.md` and the L0/L1 specification, used in their sense there; statement M-S22 uses them only as the observables of B1 and B8 name them. |
| **pair** | Two human annotations of the same piece, each meeting M-S9, graded against each other (M-S32). |
| **reference side, compared side** | In a pair, the annotation in the place of the ground truth, and the annotation in the place of the analysis (M-S33). |
| **true annotator agreement** | Agreement between two annotators who worked independently under one standard (M-S32 (c)). |
| **between-tradition agreement** | Agreement between two annotations made under different standards or by different projects, whose independence is unknown or absent (M-S32 (c)). |
| **source** | Within a corpus that mixes origins, the origin M-S9 (d)'s provenance record names for an annotation (for example, in *When in Rome*: native, converted from DCML, translated from BCMH, converted from TAVERN). |
| **phrase boundary** | RomanText's `\|\|` where it does not belong to a pivot (M-S3 (e) as amended, §C4.3). |
````

### Edit 8 — §C4.1: the moved table replaced by a pointer (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
**Terms this chapter adds** (moved to §0 by the edit list that follows the ratification):

| Term | Meaning in this chapter |
|---|---|
| **pair** | Two human annotations of the same piece, each meeting M-S9, graded against each other (M-S32). |
| **reference side, compared side** | In a pair, the annotation in the place of the ground truth, and the annotation in the place of the analysis (M-S33). |
| **true annotator agreement** | Agreement between two annotators who worked independently under one standard (M-S32 (c)). |
| **between-tradition agreement** | Agreement between two annotations made under different standards or by different projects, whose independence is unknown or absent (M-S32 (c)). |
| **source** | Within a corpus that mixes origins, the origin M-S9 (d)'s provenance record names for an annotation (for example, in *When in Rome*: native, converted from DCML, translated from BCMH, converted from TAVERN). |
| **phrase boundary** | RomanText's `\|\|` where it does not belong to a pivot (M-S3 (e) as amended, §C4.3). |
````

New text:

````
**Terms this chapter adds** stand in §0, moved there in their words by the edit list
`records/cowork/edit_lists/edit_list_measurement_design_chapter4_2026_12_11.md`: *pair*; *reference side, compared side*; *true annotator
agreement*; *between-tradition agreement*; *source*; *phrase boundary*.
````

### Edit 9 — §C4.3: its note on application, and the note's two sentences on the first ratified wordings put in the past (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
Not applied: chapters 1 and 3 stand as ratified until chapter 4 is. Finding 2 of the desk simulation
(`desk_simulation_2026_12_11.md` §5): in the five *When in Rome* chorale files it read, `||` marks a phrase end, and
pivots are written as two numerals side by side (`b3 I A: V`), once with `||` between them (005 m8); M-S28 (f) as
ratified does not fire on the side-by-side form, and M-S3 (e) pins the reading per corpus while *When in Rome* mixes
sources.*
````

New text:

````
Applied to chapters 1 and 3 and to §0 by the edit list
`records/cowork/edit_lists/edit_list_measurement_design_chapter4_2026_12_11.md`. Finding 2 of the desk simulation
(`desk_simulation_2026_12_11.md` §5): in the five *When in Rome* chorale files it read, `||` marks a phrase end, and
pivots are written as two numerals side by side (`b3 I A: V`), once with `||` between them (005 m8); M-S28 (f) as
first ratified did not fire on the side-by-side form, and M-S3 (e) as first ratified pinned the reading per corpus
while *When in Rome* mixes sources.*
````

### Edit 10 — Chapter 4's status: the application done (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
§C4.3's wordings and the move of §C4.1's terms to §0 enter
> the ratified chapters by edit list.**
````

New text:

````
§C4.3's wordings and the move of §C4.1's terms to §0 entered
> the ratified chapters by the edit list
> `records/cowork/edit_lists/edit_list_measurement_design_chapter4_2026_12_11.md`.**
````

### Edit 11 — §C4.5 item 7: found item (g) now corrected (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
   test pieces were removed, of which at most 29 are two readings (found item (g) of `progress.md`, owed to the edit
   list).
````

New text:

````
   test pieces were removed, of which at most 29 are two readings (found item (g) of `progress.md`; OI-179's detail
   file given a dated correction by the edit list
   `records/cowork/edit_lists/edit_list_measurement_design_chapter4_2026_12_11.md`).
````

### Edit 12 — The file's status: chapter 4 ratified (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
`ratification_surfaces/cowork_measurement_design_chapter3_ratification_surface_2026_12_09.md`); chapters 4 to 6 are not
> written.**
````

New text:

````
`ratification_surfaces/cowork_measurement_design_chapter3_ratification_surface_2026_12_09.md`). Chapter 4 (the
> ceiling) is RATIFIED by the user, 2026-12-11, 12:39, with the rulings of 11:30, 12:31, 12:33 and 12:38 (the same log;
> surface `ratification_surfaces/cowork_measurement_design_chapter4_ratification_surface_2026_12_11.md`); chapters 5
> and 6 are not written.**
````

### Edit 13 — The file's banner: the two rules that bear on the algorithm through M-S20 (a) (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
> standard is. **It changes no algorithm of the analysis.** The analysis method
````

New text:

````
> standard is. **It changes no algorithm of the analysis.** Two of its rules bear on the algorithm as the specification
> defines it, through M-S20 (a), which fits L2's combination weights to the acceptable share of the whole label: M-S26,
> at cadential six-fours (the rulings log, 2026-12-09, 21:55), and M-S28 (f) as amended, at a human pivot chord
> (2026-12-11, 12:33); neither changes a ratified wording of the analysis. The analysis method
````

### Edit 14 — M-S31's *Status*: settled, the chapter being ratified (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- *Source class.* Derived from #21 and chapters 2 and 3.
- *Status.* Proposed.
````

New text:

````
- *Source class.* Derived from #21 and chapters 2 and 3.
- *Status.* Settled.
````

### Edit 15 — M-S32's *Status*: settled, the chapter being ratified (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  A class recorded per pair keeps that distinction on the face of every figure (#24, second paragraph).
- *Source class.* Derived.
- *Status.* Proposed.
````

New text:

````
  A class recorded per pair keeps that distinction on the face of every figure (#24, second paragraph).
- *Source class.* Derived.
- *Status.* Settled.
````

### Edit 16 — M-S33's *Status*: settled, the chapter being ratified (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- *Source class.* Derived from M-S10, M-S13, M-S15 and M-S28.
- *Status.* Proposed; (a)'s choice of reference is a reading.
````

New text:

````
- *Source class.* Derived from M-S10, M-S13, M-S15 and M-S28.
- *Status.* Settled; (a)'s choice of reference is a reading.
````

### Edit 17 — M-S35's *Status*: settled, the chapter being ratified (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  measurement, applies to BCMH's spines, which M-S3 (e) as ratified does not name.
- *Source class.* Derived.
- *Status.* Proposed.
````

New text:

````
  measurement, applies to BCMH's spines, which M-S3 (e) as ratified does not name.
- *Source class.* Derived.
- *Status.* Settled.
````

### Edit 18 — M-S36's *Status*: settled, the chapter being ratified (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- *Source class.* Ruled (the rulings of 10:40 and 10:41) for (c); derived for the remainder.
- *Status.* Proposed; (c) as ruled.
````

New text:

````
- *Source class.* Ruled (the rulings of 10:40 and 10:41) for (c); derived for the remainder.
- *Status.* Settled; (c) as ruled.
````

### Edit 19 — M-S37's *Status*: settled, the chapter being ratified (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- *Source class.* Derived from #24.
- *Status.* Proposed.
````

New text:

````
- *Source class.* Derived from #24.
- *Status.* Settled.
````

### Edit 20 — M-S38's *Status*: settled, the chapter being ratified (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- *Source class.* Derived from #21 and M-S18.
- *Status.* Proposed.
````

New text:

````
- *Source class.* Derived from #21 and M-S18.
- *Status.* Settled.
````

### Edit 21 — M-S39's *Status*: settled, the chapter being ratified (staleness fix, this list's §1 item 4)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- *Source class.* Derived.
- *Status.* Proposed. OQ-M5 answered as to how; its values are measurements, not yet made.
````

New text:

````
- *Source class.* Derived.
- *Status.* Settled. OQ-M5 answered as to how; its values are measurements, not yet made.
````

### Edit 22 — The L2 file: the count of its open questions (owed fix (a), progress.md "Next" item 2)

**File:** `cowork_derived_specification_l2_2026_10_10.md`

Current text:

````
**Questions the session would put to the user, counted from the ★ marks above: 5 of 18**
````

New text:

````
**Questions the session would put to the user, counted from the ★ marks above: 5 of 37**
````

### Edit 23 — The L3 file: the count of its open questions (owed fix (b), progress.md "Next" item 2)

**File:** `cowork_derived_specification_l3_2026_11_08.md`

Current text:

````
**Questions for the user, counted from the ★ marks: 5 of 15**
````

New text:

````
**Questions for the user, counted from the ★ marks: 5 of 17**
````

### Edit 24 — The L2 file, OQ-L2-29: the bare noun *measure* (owed fix (d), progress.md "Next" item 2)

**File:** `cowork_derived_specification_l2_2026_10_10.md`

Current text:

````
  defined measure, since every note bears on the whole-reading score.
````

New text:

````
  defined measurement, since every note bears on the whole-reading score.
````

### Edit 25 — OI-179's detail file: a dated note correcting the row's Dilemmadata count (owed fix (f), found item (g); this list's §1 item 5)

**File:** `open_items/OI-179.md`

Current text:

````
in the note above is unmoved and its validation is still owed. The row's status does not move:
**OPEN**, and it **GATES** as an establishment obligation under #19, which D-438's starred clause
makes gating whatever its subject.
````

New text:

````
in the note above is unmoved and its validation is still owed. The row's status does not move:
**OPEN**, and it **GATES** as an establishment obligation under #19, which D-438's starred clause
makes gating whatever its subject.

---

**Dated note — 2026-12-11 (Cowork, edit list
`records/cowork/edit_lists/edit_list_measurement_design_chapter4_2026_12_11.md`), a correction of the row's Dilemmadata
clause.** The row says Dilemmadata *"names 84 dual-annotated pieces"*. Its paper reports 99 pieces common to its two
source meta-corpora, 70 of them the Annotated Beethoven Corpus held identically in both, and 84 kept after 15 were
removed as test pieces; so at most 29 of the 84 carry two separately made readings [relayed:
`cowork_derived_specification_measurement_design_2026_12_09.md` M-S32 (d) 5, checked there at
`hentschel-et-al-2026-dilemmadata-arxiv-v1.pdf`, Figure 1's caption and §2.3]. The row above is kept verbatim, as the
register check requires of a row present at the split (`tools/open_items_split_check.py`); its status does not move.
````

