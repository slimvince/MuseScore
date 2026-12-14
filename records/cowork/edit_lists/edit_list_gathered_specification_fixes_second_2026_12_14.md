# Edit list — gathered specification fixes of 2026-12-14, second list: three stale L3 citations, six claims narrowed to their papers, *n̂* for degrees, *mean log mass*, an applied chord's degree, M-S48 (a)'s two mismatches, *side A* and *side B*

> **STATUS: WRITTEN and CHECKED 2026-12-14** by the Cowork sessions started 20:51, 21:04 and 21:37 on
> `records/cowork/progress.md` (model `claude-opus-5-5`). **Checked by tool** by the session started 21:37: every
> current text was cut by script, as whole lines, from the files at the H4 start blobs (staged copies, their blobs equal
> on the device by `git hash-object` and at the current commit `2a059a730b…` by `git rev-parse`); the established
> applier, `tools/audit/stretch_verify/apply_edit_list.py` (blob `03821fa3e2…`, equal on disk and at the current
> commit), run on copies of the three files outside the repository with all 29 edits, found each current text once in
> its turn and gave H5 and H4's expected values. **Not given to a fresh reader**, and why [reading]: Edits 4 to 11
> and 27 to 29 are wordings the user adopted as written after each was put to him in full (the rulings log,
> 2026-12-14, 21:24, 21:40 and 21:42); Edits 15 to 26 carry out the rename he ruled (21:30), with the sentence on the
> published name that ruling quoted (Edit 19), Edit 17 taking the research's own words, put to his correction after the
> ruling; Edits 1 to 3 and 12 to 14 are staleness fixes set by the object they point to (checked at the L3 file, §1
> items 1 and 10). **Not yet given to a run.** It runs under
> `records/cc/instructions/cc_instruction_gathered_specification_fixes_second_run_2026_12_14.md`.
>
> **Labels.** **[checked]** read or run at the object by this session; **[relayed]** taken from a record not re-read at
> its home; **[reading]** this session's inference, the user's to correct.

## 0. The run's header (route C: H1, H3, H4, a short H5, H7, H8)

- **H1. What this list carries out.** The items the progress file sent to the second gathered list, each settled at
  its object and, where new words were needed, ruled by the user (§1 items 5 to 14): F1, three citations from M-S49
  into the L3 file brought up to date (Edits 1 to 3, staleness fixes); the standing file's Owed item 4, six claims of
  ours narrowed to what the cited papers state, in `FRAMEWORK.md`'s main text, L2-S38's Defense and the
  measurement-design file (Edits 4 to 11; the rulings log, 2026-12-14, 21:24; Appendix B of `FRAMEWORK.md` is never
  edited); F2, degrees written *n̂* as the L3 file writes them (Edits 12 to 14); *log score* renamed *mean log mass*
  (Edits 15 to 26; 21:30); an applied chord's degree in the L2 terms table (Edit 27; 21:40); M-S48 (a)'s two
  mismatches numbered, and *side A*, *side B* defined (Edits 28 and 29; 21:42). Settled with no edit: F3, *block*,
  British spellings (discarded under #10, 21:27) and *figure* (its own step, 21:32).
  **What the list does to the algorithm:** nothing. Every edit is documentation: what a cited paper found, a line
  number, a symbol, the name of a reported value, a definition brought into line with ratified text elsewhere, and two
  clarifications of what a sentence already says. No statement of the analysis's algorithm or of the measurement's
  rules changes; no code. The method currently decided is the one the standing file's section 3 states.
- **H3. The three session-start values (ruling 2 of 2026-11-27)** [checked: read on the device with `stat` by the
  session started 21:37, 2026-12-14]:
  - `STATUS.md`: 12,041 bytes, modification time 1795856653 (seconds);
  - `DECISIONS.md`: 122,453 bytes, modification time 1796750283 (seconds);
  - `tools/audit/nongating_apparatus_rows.json`: 178,409 bytes, modification time 1796597307 (seconds).
- **H4. The files the edits change, with their blobs at the start and their expected blobs after the edits** [checked
  by tool: the start blobs by `git hash-object` on the device and `git rev-parse` at the current commit
  `2a059a730b…`; the expected blobs from the applier's run on copies]:
  - `cowork_derived_specification_measurement_design_2026_12_09.md` (Edits 1 to 3 and 10 to 26, 28, 29): at the start
    `51abfc3fc9db709df58a335983d519687a963ad9` (709,479 bytes, 6,790 line feeds); after the edits
    `fc48147d97a7c53332d967cbb79b8a15da55247e` (709,815 bytes, 6,792 line feeds).
  - `FRAMEWORK.md` (Edits 4 to 8): at the start `7f10864529a37e189f8b149fc76d58713c5d695f` (207,411 bytes, 2,626 line
    feeds); after the edits `76a468411dae40702db19790e0fdb21432c4a3b8` (207,797 bytes, 2,630 line feeds).
  - `cowork_derived_specification_l2_2026_10_10.md` (Edits 9 and 27): at the start
    `dc40e5cf7e312939f944d45737db2c7c89928507` (260,262 bytes, 2,777 line feeds); after the edits
    `0040d3818771c6a4b7072fd82482aa716b2fe13a` (260,485 bytes, 2,778 line feeds).
  - No other file. The applier's report must show exactly these three files changed.
- **H5. The applier's expected output:** exit 0; outcome `applied`; checks C1 to C4 all `true`; 29 edits, every
  current text found once in its turn (occurrence count 1); `combined` empty [checked by tool: the run on copies named
  in the banner; the line of each edit is in the dispatch].
- **H7. The application commit's subject:** `spec: gathered fixes of 2026-12-14, second list: three stale L3
  citations, six claims narrowed to their papers, n-hat degrees, mean log mass, an applied chord's degree, M-S48 (a)'s
  two mismatches, side A and side B (rulings of 2026-12-14, 21:24 to 21:42; documentation only)`.
- **H8. One-off acts:** NO. The dispatch lands this list and the session's other records first, then applies it.

## 1. How the edits were made, and what this side chose — declared

1. **Edits 1 to 3 are F1** (the progress file at commit `474b2bc358`, bullet *Carried, unchanged*): three citations
   from M-S49 into the L3 specification, `cowork_derived_specification_l3_2026_11_08.md`, made stale by later edits of the L3
   file (its last change is commit `38b4829e8b…`, the DCML vocabulary's act of 2026-12-12, 17:45; which commit moved
   which line was not traced). Staleness fixes,
   documentation only (the user's rule of 2026-09-22; the standing file §1 item 19); no word other than the numbers
   changes. Each was read at the L3 file at `HEAD` with the Read tool [checked]:
   - M-S49 (d) cites lines 787 to 796 for L3-S17's rules R3 to R5; R3 begins at line 796 and R5 ends at line 805. (The
     progress file relayed *"795 to 804"*; that is one line off and is not used.)
   - M-S49 (e) 1 cites lines 1659 to 1661 for the condition that de Clercq's vocabulary and the Kostka and Payne
     convention are declared only when their sources are read; lines 1659 to 1661 now hold an entry beside L3-S42, and
     the condition stands at lines 1720 to 1722, in OQ-L3-2's answer (*"Carried, not declared: ... each is declared
     only when its source is read."*).
   - M-S49 (e) 2 cites line 848 for Illescas, Rizo and Iñesta's *Subdominant half cadence* row; it stands at line 859.
2. **No other citation from the measurement-design file into the L3 file is stale** as far as a statement's first line
   shows: a script found ten lines citing L3 file lines; the seven outside M-S49 (at lines 3838, 3952, 3956, 4210 to
   4211 and 4456 to 4457) name statements whose heading lines at `HEAD` are where they say (L3-S5 at 271, L3-S28 at
   1237, L3-S30 at 1299, L3-S32 at 1371, L3-S34 at 1418, L3-S35 at 1456) [checked]; the inner line numbers of those
   seven were not each re-read.
3. **F3 (no *Defense* line beside L3-S17's DCML entry) is not an edit of this list yet:** the DCML entry (L3 file lines
   864 to 911) carries none, and neither do the two other entries beside L3-S17 at lines 786 and 809 [checked], so
   whether such an entry owes a *Defense* line is a question of the file's form, to be settled before any words are
   written [reading].
4. **The applier on a copy, for Edits 1 to 3 alone** [checked by tool, 2026-12-14]: the established applier (blob
   `03821fa3e2…`), run on a copy of the measurement-design file at `51abfc3fc9…` outside the repository: exit 0, outcome
   `applied`, checks C1 to C4 true, each current text found once, at lines 3493, 3507 and 3516, `combined` empty; the
   copy's blob after the three edits `772854dfbd…` (709,479 bytes, 6,790 line feeds). Not H4's value: the list's other
   edits will change it.

**Items 1 to 10 of the progress file, looked up by the session started 2026-12-14, 21:04** (`claude-opus-5-5`) [checked
unless marked; papers read as text extracted by `pdftotext` from `docs/research_papers/`]:

5. **Item 1 (Owed item 4).** At the papers: Koops and others compare with MIREX datasets that only overlap their own and
   write that the result *"suggests"* tuning to annotators (report pp. 3 and 17 to 20); Och's 12.2 against 19.6 is
   Table 2, the development corpus, and the test corpus gives 11.3 against 17.2 (Table 3); the sentence given to
   Catteau and others is Rocher and others' (§2.2.3, printed p. 143), whose §3.5 (printed p. 145) is also the
   joint-beats-separate result, and the Catteau text holds no such finding (searched); Raphael and Stoddard began
   without voices because MIDI data is often unvoiced and their focus was piano, and propose a voiced model that assumes
   voiced data (§5); Tsushima and others: categories *"often"* match functions *"when the model size is small"* (pp. 2
   and 18), tree models *"at most equivalently and often worse"* (p. 15). **Most places the Owed item names are in
   `FRAMEWORK.md` Appendix B** (§S2, §S3, §S5, DP11, DP15, DP16, §S7), whose banner (lines 1909 to 1926) says it is
   never edited. The main-text counterparts: lines 393 to 394 (voices), 613 to 618 (cost, never a veto), 1303 to 1310
   (DP-O), 1317 to 1321 (DP-P) and 1574 (§14.1); DP-K (1240 to 1249) already carries the narrowing ruled 2026-08-31.
   Also L2-S38's Defense (L2 lines 1721 to 1723), and the measurement-design file's lines 985 to 991, which quote DP-P
   and cite it at lines 1267 to 1271 (now 1317 to 1321). **Wordings adopted as written** (the rulings log, 2026-12-14,
   21:24): Edits 4 to 11.
6. **Item 2 (British spellings).** A pattern search outside quotations (valid American forms such as *analyses* set
   aside) finds about 55 lines in the L2 file, 30 in the L3 file, 20 in the measurement-design file and 35 in
   `FRAMEWORK.md`, some of those in Appendix B [checked by script; the counts are approximate]. **Discarded under #10**
   (the rulings log, 2026-12-14, 21:27): no edit.
7. **Item 3 (*log score*).** On 13 lines of the measurement-design file (207, 3905, 4152, 4269, 4280, 4282, 4305,
   4309, 4322, 4336, 4590, 4686, 5457). The research cited for its form (Korzeniowski and Widmer, line 4308) says
   *average log-probability*. **Ruled A** (the rulings log, 2026-12-14, 21:30): *mean log mass*, Edits 15 to 26. Line
   4152 names the research's value for durations, not M-S55's, and takes *an average log-probability of durations*
   (Edit 17), found after the ruling and put to the user's correction.
8. **Item 4 (*figure*).** 265 lines of the measurement-design file hold *figure* or *figures*, in both senses (*ceiling
   figure*, *written figures*); the split is not sorted. Principles #17 (f), #19 and #24 of `CLAUDE.md` use the word for a value
   (corrected 2026-12-14: first written as #16, #19 and #24). **Ruled C** (the rulings log, 2026-12-14, 21:32): no edit
   here; *figure* is the next word of the OI-229 cleanup, its own step after this list (the standing file's Owed item
   19).
9. **Item 5 (M-S48 (a)).** The clause is lines 3408 to 3412: the DCML sentence stands between the two counted mismatches,
   so *"and a phrase end ..."* can be read as left out of the count. **Wording adopted as written** (the rulings log,
   2026-12-14, 21:42): the two mismatches numbered and the DCML clause placed inside the first, Edit 28.
10. **Item 6 (F2).** Our own text writes *^1* or *^3* on lines 3479, 3499, 3501 and 3518; the L3 file writes *1̂* (17
    lines) and names the type *DCML: authentic, bass on 1̂* (line 902). Lines 3468 to 3470 quote the DCML reference and
    keep *^*. The four lines are written with *n̂*: documentation only, no real choice (Edits 12 to 14).
11. **Item 7 (F3): settled, no edit.** None of the 148 entries placed beside a statement (43 in the L3 file, 105 in the
    L2 file) carries a *Defense* line; each names the ruling record that is its home. The earlier relay that the other
    entries beside L3-S17 carry one does not hold.
12. **Item 8 (*side A*, *side B*).** Side A is the `analysis.txt` files and side B the `analysis_B.txt` files (the
    listing `listing_tavern_pairs_2026_12_12.txt`: eight WoO 66 rows on `analysis.txt`, as line 3230 gives for side
    A) [checked at the listing: 8 WoO 66 rows on `analysis.txt`, 10 on `analysis_B.txt`]. The first use of *side* in
    this sense is line 3223, inside §C5.13, to which line 3582 refers. **Wording adopted as written** (the rulings log,
    2026-12-14, 21:42): the definition at line 3223, Edit 29.
13. **Item 9 (*block*): settled, no edit.** The `||` sense stands on six lines (3207, 3218, 3229, 3230, 3581, 3582) and
    is introduced in plain words at its first use, line 3207 (*"opens a block of measures"*); the other uses are
    *building block* and the gate policy's named blocks.
14. **Item 10 (an applied chord's degree).** The L2 terms table (line 56) counts the degree from the span's tonality;
    for an applied chord it is counted from the target read as a temporary tonic (L3 lines 1699 to 1700; the DCML
    surface's §8 item 4). L3's DCML entry says the same in its own words: a chord with an applied target *"is read in
    the temporary key of its target, in which L2 counts its degree: `I/V` is a tonic chord and `V/vi` is V"* (L3 line
    880). L2-S18 (*"V/V in C against V in G"*) counts it the same way [checked]. Read again at both lines and put to
    the user; **wording adopted as written** (the rulings log, 2026-12-14, 21:40), the example moved beside its clause
    and naming both fields: Edit 27. The cell's next sentence, on the natural-minor collection, is unchanged.
15. **The applier on copies, Edits 1 to 14, again with Edits 15 to 26, and again with Edit 27** [checked by tool,
    2026-12-14; with Edits 15 to 26 the measurement-design copy holds no *log score* and *mean log mass* 12 times; with
    Edit 27, found once at the L2 file's line 56]: the established applier (blob
    `03821fa3e2…`) on copies of `FRAMEWORK.md` (`7f10864529…`), the L2 file (`dc40e5cf7e…`) and the
    measurement-design file (`51abfc3fc9…`) outside the repository: outcome `applied`, C1 to C4 true, each current text
    found once, `combined` empty. Every current text was cut by script as whole lines. After Edits 4 to 6, DP-P stands
    at lines 1320 to 1324 of `FRAMEWORK.md`, as Edit 10 cites [checked at the copy]. The last run, with all 29 edits and
    this header written, gave H4's and H5's values (§0).

## 2. The edits

### Edit 1 — M-S49 (d): the L3 file's lines for rules R3 to R5 brought up to date (documentation only, a staleness fix)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  (L3-S17's rules R3 to R5 [checked: the L3 specification, lines 787 to 796]) and where the analysis declined.
````

New text:

````
  (L3-S17's rules R3 to R5 [checked: the L3 specification, lines 796 to 805]) and where the analysis declined.
````

### Edit 2 — M-S49 (e) 1: the L3 file's lines for the condition on carried vocabularies brought up to date (documentation only, a staleness fix)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
     condition is stated for de Clercq's vocabulary and the Kostka and Payne convention only, L3 specification lines
     1659 to 1661, checked]. Under 1 the type still depends on view (ii): DCML's PAC and IAC are defined by the *"upper
````

New text:

````
     condition is stated for de Clercq's vocabulary and the Kostka and Payne convention only, L3 specification lines
     1720 to 1722, checked]. Under 1 the type still depends on view (ii): DCML's PAC and IAC are defined by the *"upper
````

### Edit 3 — M-S49 (e) 2: the L3 file's line for the *Subdominant half cadence* row brought up to date (documentation only, a staleness fix)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
     cadence*, a close on II, IV, iv, VI or vi [checked: L3 specification line 848]: DCML's HC is *"Closing on V"*, while
````

New text:

````
     cadence*, a close on II, IV, iv, VI or vi [checked: L3 specification line 859]: DCML's HC is *"Closing on V"*, while
````

### Edit 4 — Raphael and Stoddard's voices, at L0 (wording adopted 2026-12-14, 21:24)

**File:** `FRAMEWORK.md`

Current text:

````
- **Voice membership is given.** One reference system proposed a per-voice dependency and could not
  add it, because it would have required voice separation first. [FACT.] Here the voices are in the
  file, so voice-leading evidence is available without a voice-separation stage.
````

New text:

````
- **Voice membership is given.** One reference system began without voices, because MIDI input is often
  unvoiced, and proposed a per-voice model that assumes voiced data, from the source or from an automatic
  voice separation. [FACT.] Here the voices are in the file, so voice-leading evidence is available
  without a voice-separation stage.
````

### Edit 5 — the measured result of Rocher and others given to Catteau and others, at L2's charter (wording adopted 2026-12-14, 21:24)

**File:** `FRAMEWORK.md`

Current text:

````
- **The coupling between tonality and chord is a cost, never a veto.** This is the one place the
  literature reports both signs. One study measured joint estimation beating separate estimation;
  another reports the opposite for its own system — *"an incorrect chord selected may discard the
  correct key (and vice versa) … adding a compatibility between chords and keys has led to a decrease
  of accuracy."* [FACT — both.] The systems differ in how the coupling is expressed: a soft distance
  inside a scored path, against a hard compatibility constraint. **A hard constraint lets one wrong
  answer delete the other question's right one.** Stated generally: a reading-shaped evidence producer
````

New text:

````
- **The coupling between tonality and chord is a cost, never a veto.** This is the one place the
  literature reports both signs, and one study reports both for its own system: estimating chord and key
  jointly beat estimating either alone, and adding a hard compatibility between them lowered the accuracy
  — *"an incorrect chord selected may discard the correct key (and vice versa) … adding a compatibility
  between chords and keys has led to a decrease of accuracy."* [FACT — both.] The two results differ in
  how the coupling is expressed: a soft distance inside a scored path, against a hard compatibility
  constraint. **A hard constraint lets one wrong answer delete the other question's right one.** Stated
  generally: a reading-shaped evidence producer
````

### Edit 6 — DP-O: its sources named, and Tsushima and others' findings as the paper states them (wording adopted 2026-12-14, 21:24)

**File:** `FRAMEWORK.md`

Current text:

````
39.43% for a non-transposition-tied grammar and under 10% for a right-branching baseline. Against it:
tree models are harder to optimise and *often perform no better* than latent-category sequence models of
matched size, and induced categories correspond to textbook harmonic functions only while the models
are small. [FACT — both.] **The decomposition neither adopts a hierarchy nor forecloses one**: what
````

New text:

````
39.43% for a non-transposition-tied grammar and under 10% for a right-branching baseline (Harasim and
colleagues). Against it: tree models are harder to optimize and performed at most as well as, and often
worse than, latent-category sequence models of matched size, and the induced categories often correspond
to textbook harmonic functions when the models are small (Tsushima and colleagues). [FACT — both.] **The
decomposition neither adopts a hierarchy nor forecloses one**: what
````

### Edit 7 — DP-P: Och's held-out pair (wording adopted 2026-12-14, 21:24)

**File:** `FRAMEWORK.md`

Current text:

````
point rather than an implementation detail: fitting combination weights by likelihood was measured at
12.2 against 19.6 on the metric actually wanted, when the weights were instead fitted to that metric.
[FACT.]
````

New text:

````
point rather than an implementation detail: fitting combination weights by likelihood was measured at
11.3 against 17.2 on the metric actually wanted, on test data that helped fit nothing, when the weights
were instead fitted to that metric (12.2 against 19.6 on the data the weights were fitted on). [FACT.]
````

### Edit 8 — §14.1: Koops and others' finding as one study's (wording adopted 2026-12-14, 21:24)

**File:** `FRAMEWORK.md`

Current text:

````
- **The annotation-agreement literature**, for the per-axis ordering of what is decidable; and for the
  finding that automatic systems now score above human-human agreement.
````

New text:

````
- **The annotation-agreement literature**, for the per-axis ordering of what is decidable; and for one
  study of popular-music audio in which the automatic systems it evaluated scored above the
  annotator-pairwise agreement that study measured (DP-K).
````

### Edit 9 — L2-S38's Defense: Och's held-out pair (wording adopted 2026-12-14, 21:24)

**File:** `cowork_derived_specification_l2_2026_10_10.md`

Current text:

````
  likelihood was measured at 12.2 against 19.6 on the wanted metric when the weights were fitted to that
  metric [RULED — charter, DP-P]. The published method is minimum error-rate training over a candidate
````

New text:

````
  likelihood was measured at 11.3 against 17.2 on the wanted metric, on test data that helped fit nothing,
  when the weights were fitted to that metric (12.2 against 19.6 on the data they were fitted on)
  [RULED — charter, DP-P]. The published method is minimum error-rate training over a candidate
````

### Edit 10 — what DP-P cited, made past, with DP-P's present lines (wording adopted 2026-12-14, 21:24)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- *What DP-P's figure is, checked at the paper.* `FRAMEWORK.md` DP-P cites a fit by likelihood *"measured at 12.2
  against 19.6 on the metric actually wanted"* [checked: lines 1267 to 1271]. Those two values are BLEU on Och's
````

New text:

````
- *What DP-P's figure is, checked at the paper.* `FRAMEWORK.md` DP-P cited, before the second gathered list of
  2026-12-14, a fit by likelihood *"measured at 12.2 against 19.6 on the metric actually wanted"* [checked: lines
  1267 to 1271 then; DP-P now stands at lines 1320 to 1324]. Those two values are BLEU on Och's
````

### Edit 11 — the Owed item's state (wording adopted 2026-12-14, 21:24)

**File:** as Edit 10

Current text:

````
  fitted-and-self-measured, which #20 does not admit as a headline; the held-out pair supports the same direction. This
  is the standing file's Owed item 4 (Och's development-corpus figure at DP-P, DP16 and L2-S38), now checked at the
  paper; the wording fix belongs to that item, not to this file.
````

New text:

````
  fitted-and-self-measured, which #20 does not admit as a headline; the held-out pair supports the same direction. This
  was the standing file's Owed item 4 (Och's development-corpus figure at DP-P, DP16 and L2-S38); the second gathered
  list wrote the held-out pair into DP-P and L2-S38.
````

### Edit 12 — M-S49 (c): the published type named as the L3 file names it (item 6 of the progress file; documentation only)

**File:** as Edit 10

Current text:

````
  arrival as *DCML: authentic, bass on ^1* or *DCML: authentic, bass not on ^1*, which the merged share reads as
````

New text:

````
  arrival as *DCML: authentic, bass on 1̂* or *DCML: authentic, bass not on 1̂*, which the merged share reads as
````

### Edit 13 — M-S49 (e): degrees written as the L3 file writes them (item 6 of the progress file; documentation only)

**File:** as Edit 10

Current text:

````
  root-position dominant, L3's table types it deceptive in view (ii) when the top degree is ^1 or ^3, *none* with
  another top degree, and *type not computable* in view (i), by rule R4 [checked: L3 specification, Caplin's table and
  R4]), while DCML's IAC covers a bass not closing on ^1; Illescas's *Perfect authentic* needs neither root position nor ^1 (rule R1's note);
````

New text:

````
  root-position dominant, L3's table types it deceptive in view (ii) when the top degree is 1̂ or 3̂, *none* with
  another top degree, and *type not computable* in view (i), by rule R4 [checked: L3 specification, Caplin's table and
  R4]), while DCML's IAC covers a bass not closing on 1̂; Illescas's *Perfect authentic* needs neither root position nor 1̂ (rule R1's note);
````

### Edit 14 — M-S49 (e) 2: degrees written as the L3 file writes them (item 6 of the progress file; documentation only)

**File:** as Edit 10

Current text:

````
     than the DCML definition gives (Caplin's *Deceptive* on V–I6 with ^1 or ^3 on top, in view (ii), which DCML's definition makes an IAC) [reading], the
````

New text:

````
     than the DCML definition gives (Caplin's *Deceptive* on V–I6 with 1̂ or 3̂ on top, in view (ii), which DCML's definition makes an IAC) [reading], the
````

### Edit 15 — the terms table: *log score* renamed *mean log mass* (the rulings log, 2026-12-14, 21:30; documentation only)

**File:** as Edit 10

Current text:

````
| **log score** | The mean, weighted by duration, of the logarithm of the value mass given to the ground truth's value (under the acceptable outcome, of the mass on the recorded set), formed over the moments where that mass is not zero, the duration of the others being published as a share of its own (statement M-S55 (e)). |
````

New text:

````
| **mean log mass** | The mean, weighted by duration, of the logarithm of the value mass given to the ground truth's value (under the acceptable outcome, of the mass on the recorded set), formed over the moments where that mass is not zero, the duration of the others being published as a share of its own (statement M-S55 (e)). |
````

### Edit 16 — a list of chapter 5's defined terms: *log score* renamed *mean log mass* (the rulings log, 2026-12-14, 21:30; documentation only)

**File:** as Edit 10

Current text:

````
*reliability table*, *calibration gap*, *log score* (M-S55); *mass on the recorded set* (M-S56); *agreement at
````

New text:

````
*reliability table*, *calibration gap*, *mean log mass* (M-S55); *mass on the recorded set* (M-S56); *agreement at
````

### Edit 17 — the research's value for durations named by the research's words: *log score* renamed *mean log mass* (the rulings log, 2026-12-14, 21:30; documentation only)

**File:** as Edit 10

Current text:

````
  [reading: elementary; no source checked for how common]. A log score of durations (MD5-Q5-C19, C21 (c)) would need a
````

New text:

````
  [reading: elementary; no source checked for how common]. An average log-probability of durations (MD5-Q5-C19, C21 (c)) would need a
````

### Edit 18 — M-S55's heading: *log score* renamed *mean log mass* (the rulings log, 2026-12-14, 21:30; documentation only)

**File:** as Edit 10

Current text:

````
calibration gap and a log score.**
````

New text:

````
calibration gap and a mean log mass.**
````

### Edit 19 — M-S55 (e): *log score* renamed *mean log mass* (the rulings log, 2026-12-14, 21:30; documentation only)

**File:** as Edit 10

Current text:

````
- (e) *The log score* is the mean, weighted by duration, of the logarithm of the value mass given to the ground truth's
  value (under the acceptable outcome, of the mass on the recorded set, M-S56 (c)). A moment where that mass is zero has
  no logarithm: the duration of such moments is published as a share of its own, and the log score is formed over the
  other moments and says so.
````

New text:

````
- (e) *The mean log mass* is the mean, weighted by duration, of the logarithm of the value mass given to the ground truth's
  value (under the acceptable outcome, of the mass on the recorded set, M-S56 (c)). A moment where that mass is zero has
  no logarithm: the duration of such moments is published as a share of its own, and the mean log mass is formed over the
  other moments and says so. Published practice calls the same form the average log-probability (the defense below).
````

### Edit 20 — M-S55's defense, (e): *log score* renamed *mean log mass* (the rulings log, 2026-12-14, 21:30; documentation only)

**File:** as Edit 10

Current text:

````
  acceptable readings counting together"* [checked: the entry beside L2-S38]; the log score on test pieces is a related
````

New text:

````
  acceptable readings counting together"* [checked: the entry beside L2-S38]; the mean log mass on test pieces is a related
````

### Edit 21 — M-S55's defense, (e): *log score* renamed *mean log mass* (the rulings log, 2026-12-14, 21:30; documentation only)

**File:** as Edit 10

Current text:

````
  chord duration"*) [checked: Korzeniowski and Widmer 2018, PDF p. 5, §4.3 *Duration Models*]; the log score carries
````

New text:

````
  chord duration"*) [checked: Korzeniowski and Widmer 2018, PDF p. 5, §4.3 *Duration Models*]; the mean log mass carries
````

### Edit 22 — M-S55's falsifier: *log score* renamed *mean log mass* (the rulings log, 2026-12-14, 21:30; documentation only)

**File:** as Edit 10

Current text:

````
  column is not M-S11's share; a log score that leaves out zero-mass moments without publishing their duration; a table
````

New text:

````
  column is not M-S11's share; a mean log mass that leaves out zero-mass moments without publishing their duration; a table
````

### Edit 23 — M-S56: *log score* renamed *mean log mass* (the rulings log, 2026-12-14, 21:30; documentation only)

**File:** as Edit 10

Current text:

````
  the contested duration is published with the mean principal value mass there, and the log score under the acceptable
````

New text:

````
  the contested duration is published with the mean principal value mass there, and the mean log mass under the acceptable
````

### Edit 24 — M-S59: *log score* renamed *mean log mass* (the rulings log, 2026-12-14, 21:30; documentation only)

**File:** as Edit 10

Current text:

````
  the calibration gaps, the log scores, rival recall and the counts are reported beside them and stop nothing [reading:
````

New text:

````
  the calibration gaps, the mean log masses, rival recall and the counts are reported beside them and stop nothing [reading:
````

### Edit 25 — chapter 5's third portion: *log score* renamed *mean log mass* (the rulings log, 2026-12-14, 21:30; documentation only)

**File:** as Edit 10

Current text:

````
  direction, the log score and the two shares of duration it publishes beside them; of M-S56, the two means of (c); of
````

New text:

````
  direction, the mean log mass and the two shares of duration it publishes beside them; of M-S56, the two means of (c); of
````

### Edit 26 — the protocol comparison's calibration row: *log score* renamed *mean log mass* (the rulings log, 2026-12-14, 21:30; documentation only)

**File:** as Edit 10

Current text:

````
| Calibration: negative log-likelihood, Brier score, adaptive-bin calibration error, reliability plot, on passage readings (line 80) | M-S54 to M-S57: per axis and per moment, over duration; the log score, the calibration gap over bins of equal width, the reliability table | Counterpart defined differently: per moment, not per passage; bins of equal width; no Brier score. The protocol's thresholds are not adopted (M-S65 (e)), and calibration values stop nothing (M-S59 (b)) |
````

New text:

````
| Calibration: negative log-likelihood, Brier score, adaptive-bin calibration error, reliability plot, on passage readings (line 80) | M-S54 to M-S57: per axis and per moment, over duration; the mean log mass, the calibration gap over bins of equal width, the reliability table | Counterpart defined differently: per moment, not per passage; bins of equal width; no Brier score. The protocol's thresholds are not adopted (M-S65 (e)), and calibration values stop nothing (M-S59 (b)) |
````

### Edit 27 — the terms table: an applied chord's degree counted in the temporary key of its target (the rulings log, 2026-12-14, 21:40; documentation only)

**File:** as Edit 9

Current text:

````
| **Chord** (as L2 decides it) | Four fields, following the charter. **Degree**: the scale step of the chord's root relative to the span's tonality, with any alteration, such as ♭II or ♯IV. In a minor tonality the steps are counted on the natural-minor collection, the collection of the tonality's key signature; a raised sixth or seventh degree carries the alteration ♯ (as ♯VI or ♯VII), and is a form of the minor mode, not a change of tonality (L2-S21). (was: "the scale step of the chord's root relative to the span's tonality, with any chromatic alteration, such as ♭II or ♯IV."; records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_part_i_sitting.md, Ruling 1; wording ratified by records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md, Ruling 3) **Quality**: major, minor, diminished, augmented, and the seventh-chord and augmented-sixth qualities. **Figure**: which chord member is in the bass (L2-S28). Whether the chord has a seventh is its quality, so a seventh chord's inversion symbol (65, 43, 42) is read off quality and figure together. (was: "which chord member is in the bass, together with the seventh or other added members."; records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_9_sitting.md, Ruling 1; wording ratified by records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md, Ruling 3) **Applied target**: for an applied chord (V/V, viiø7/ii), the degree it is applied to, possibly recursively (V7/IV/III); each target is read as a temporary tonic in the mode of its own quality, major for a major chord and minor for a minor one. (was: "possibly recursively (V7/IV/III)."; records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_part_i_sitting.md, Ruling 1; wording ratified by records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md, Ruling 3) |
````

New text:

````
| **Chord** (as L2 decides it) | Four fields, following the charter. **Degree**: the scale step of the chord's root relative to the span's tonality, or, for a chord with an applied target, relative to the temporary key of its target (so `V/V` has degree V and applied target V), with any alteration, such as ♭II or ♯IV. In a minor tonality the steps are counted on the natural-minor collection, the collection of the tonality's key signature; a raised sixth or seventh degree carries the alteration ♯ (as ♯VI or ♯VII), and is a form of the minor mode, not a change of tonality (L2-S21). (was: "the scale step of the chord's root relative to the span's tonality, with any chromatic alteration, such as ♭II or ♯IV."; records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_part_i_sitting.md, Ruling 1; wording ratified by records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md, Ruling 3) **Quality**: major, minor, diminished, augmented, and the seventh-chord and augmented-sixth qualities. **Figure**: which chord member is in the bass (L2-S28). Whether the chord has a seventh is its quality, so a seventh chord's inversion symbol (65, 43, 42) is read off quality and figure together. (was: "which chord member is in the bass, together with the seventh or other added members."; records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_9_sitting.md, Ruling 1; wording ratified by records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md, Ruling 3) **Applied target**: for an applied chord (V/V, viiø7/ii), the degree it is applied to, possibly recursively (V7/IV/III); each target is read as a temporary tonic in the mode of its own quality, major for a major chord and minor for a minor one. (was: "possibly recursively (V7/IV/III)."; records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_part_i_sitting.md, Ruling 1; wording ratified by records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_edit_list_wordings_sitting.md, Ruling 3) |
````

### Edit 28 — M-S48 (a): the two counted mismatches numbered, the DCML vocabulary's exclusion placed in the first (the rulings log, 2026-12-14, 21:42; documentation only)

**File:** as Edit 10

Current text:

````
  defined as a published arrival. Two mismatches with the types are counted and published, not graded: an arrival that
  Caplin's, Aldwell, Schachter and Cadwallader's and Illescas, Rizo and Iñesta's vocabularies all type as *none of
  this vocabulary's types* (L3-S18); the DCML vocabulary never gives that answer at an arrival and is left out of
  this count, and a phrase end that some vocabulary
  types while no arrival is published there, if L3's rules allow one (finding 6 of §C5.18) [reading: the statements
````

New text:

````
  defined as a published arrival. Two mismatches with the types are counted and published, not graded: (1) an arrival
  that Caplin's, Aldwell, Schachter and Cadwallader's and Illescas, Rizo and Iñesta's vocabularies all type as *none of
  this vocabulary's types* (L3-S18), the DCML vocabulary being left out of this count because it never gives that answer
  at an arrival; and (2) a phrase end that some vocabulary types while no arrival is published there, if L3's rules
  allow one (finding 6 of §C5.18) [reading: the statements
````

### Edit 29 — §C5.13: *side A* and *side B* defined at their first use (the rulings log, 2026-12-14, 21:42; documentation only)

**File:** as Edit 10

Current text:

````
  Table 1, printed p. 729]. Each side writes 1,067 `||` and 1,110 `Form:` lines. In 23 pairs the two files carry the
````

New text:

````
  Table 1, printed p. 729]. Each side, side A the `analysis.txt` files and side B the `analysis_B.txt` files, writes
  1,067 `||` and 1,110 `Form:` lines. In 23 pairs the two files carry the
````
