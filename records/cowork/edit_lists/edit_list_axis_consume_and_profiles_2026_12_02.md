# Edit list — the voice-leading axis's *Consumes* line and L0 row, the L1 list's staleness fix, and the per-voice profiles L3 reads from the axis (2026-12-02)

> **STATUS: WRITTEN 2026-12-02, CHECKED 2026-12-02 (the line below). READY TO RUN after the landing run.** (was:
> "WRITTEN 2026-12-02, NOT CHECKED. NOT READY TO RUN.") Cowork, 2026-12-02 (Stockholm), the sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_four_hundred_twelve.md`, whose handoff entry is **1413**.
> Run under `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md` (route C). **Claude Code does
> not run this file** until a Cowork sitting that wrote none of it records its check here, naming its own handoff entry
> (that instruction, §1 check 0). The landing run comes first (that instruction, §0).
>
> **Checked 2026-12-02** by the Cowork sitting whose handoff entry is **1414**, which wrote no part of this file, at the
> objects: H4's two start blobs are in the tree of the start commit `a0aa2d0ac9e72bbec30b5ed1cab50b46a4679563` (both
> `.git/refs/heads/master` and `.git/refs/remotes/origin/master`), read by `gitobj.py`, and equal the staged files; an
> independent replay of the nine edits over container copies found each current text once and gave H4's two after-blobs,
> sizes and line-feed counts; the new words of Edits 1 to 9 equal P1 to P8 of the wordings surface (Edits 5 and 6 also
> the consume-line record's words, the bullet form declared at §1 item 3), and every amendment note lands after the
> last existing note at its place; the count table maps every ruled part to an edit and every edit to a part; no claim
> in §0 or §1 is wider than what was checked. No correction made.

## 0. The run's header (route C: H1, H3, H4, a short H5, H7, H8)

- **H1. The rulings this list carries out.** Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_02_axis_consume_line_sitting.md` (the user's word "A": the second-axis
  section's *Consumes* line and the boundary table's row L0 → voice-leading axis, both in the ruled words; with it,
  shown and not asked under the user's rule of 2026-09-22, the L1 *Publishes* list's staleness fix). Ruling 1 of
  `records/cowork/rulings/cowork_rulings_2026_12_02_melodic_phrase_surface_sitting.md` (the user's word "D": L3's *Consumes* line names the axis's per-voice profiles; L3-S42 (i) amended; a note at
  L3 on D-479's two halves; the coherence review told this one fact is settled). The words of every edit not ruled as
  words in those records, and of every amendment note: Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_02_edit_list_wordings_sitting.md` (the user's word "yes", ratifying
  `ratification_surfaces/cowork_edit_list_wordings_surface_2026_12_02.md` P1 to P8). **What the list does to the
  algorithm:** the consume-line ruling changes none; the melodic-phrase ruling leaves the decided arithmetic unchanged
  and changes where L3's per-voice input comes from (it reads the axis's profiles instead of computing them), as its
  record says. This list writes those rulings into two specification files and changes no code.
- **H3. The three session-start values (ruling 2 of 2026-11-27):**
  - `STATUS.md`: 12,041 bytes, modification time 1795856653795;
  - `DECISIONS.md`: 120,603 bytes, modification time 1794081137207;
  - `tools/audit/nongating_apparatus_rows.json`: 178,066 bytes, modification time 1788814584416.
- **H4. The files the edits change, each with its blob at the start and its expected blob after the edits**
  [checked: each start blob is the staged working-tree file hashed as a git blob, and equals the after-blob that
  `records/cowork/edit_lists/edit_list_l3_act_second_2026_11_30.md` H4 gives for the same file; each expected blob from a
  read-only replay of this list's nine edits over container copies; the start commit's trees were not read — §1 check 5
  of the instruction checks them]:
  - `FRAMEWORK.md`: at the start `5a7bf96e353597e182b6b495f744f2b5a0de3d4e` (170,858 bytes, 2,262 line feeds); after
    the edits `a5d0dc266cc844114d07695ab4fbe08eae53b477` (175,199 bytes, 2,307 line feeds).
  - `cowork_derived_specification_l3_2026_11_08.md`: at the start `c22cedeb255003a56794228cf54aa2ae33e4b8ea` (245,260
    bytes, 2,219 line feeds); after the edits `dc6dde0b115daa5506583189ad449f5f55f82ca3` (246,665 bytes, 2,228 line
    feeds).
  - No other file. The applier's report must show exactly these two files changed.
- **H5. The applier's expected output:** exit 0; outcome `applied`; checks C1 to C4 all `true`; every edit found once
  (occurrence count 1); nine edits.
- **H7. The application commit's subject:** `spec: the voice-leading axis's Consumes line and L0 row, the L1 list's
  staleness fix, and L3 reading the axis's per-voice profiles (rulings of 2026-12-02)`.
- **H8. One-off acts:** NO.

## 1. How the texts are given, and what this side chose — declared

1. Each edit's current text is found once in its file, as it stands after the earlier edits to that file (the
   applier's rule); edits are in file order. Where a current text includes a neighbouring line, that line is repeated
   unchanged in the new text, only to make the place unique.
2. **The words.** P5's *Consumes* line and P6's row are the consume-line record's words unchanged. Every other new word
   is the ratification surface's P1 to P8 as the user ratified them ("yes", 12:39). Nothing is authored here.
3. **Layout chosen by this side, declared:** P5's *Consumes* line is written as a bullet, the form the three harmonic
   layers use (the surface says so at P5); the amendment notes and the new sentences are wrapped to the files'
   width, and P7's *(was: …)* mark stands on one line, as the L3 file writes such marks. Wrapping changes no word.
4. **What is quoted of the rulings:** nothing beyond what the new texts carry; the notes name the records instead.
5. **The count table** — each numbered amendment to an edit:
   - consume-line Ruling 1, the *Consumes* line → Edit 5; the table row → Edits 6 and 7; the L1 staleness fix → Edits 1
     and 2;
   - melodic-phrase Ruling 1, item 2 (L3-S42 (i)) → Edit 8; item 2 (the note on D-479's halves) → Edit 9; item 3 (L3's
     *Consumes* line) → Edits 3 and 4; item 3 (the coherence review told) → Edits 4 and 9;
   - the surface's P1 → Edit 1; P2 → 2; P3 → 3; P4 → 4; P5 → 5; P6 → 6 and 7; P7 → 8; P8 → 9.

## 2. The edits

### Edit 1 — P1 (staleness fix of Ruling 1 of the consume-line record): L1's *Publishes* list gains the per-voice relations and the chordal count

**File:** `FRAMEWORK.md`

Current text:

````
  - per slice, the **spelled intervals** above its lowest sounding pitch (Ruling 1 of the 2026-11-03
    figured-bass record);
  - per change point, its **metric strength class**;
````

New text:

````
  - per slice, the **spelled intervals** above its lowest sounding pitch (Ruling 1 of the 2026-11-03
    figured-bass record);
  - per onset change point and per notated voice, the **per-voice relations** — the silence before the onset in that
    voice, the time since that voice's preceding attack, and the spelled melodic interval from that voice's preceding
    note — and the **chordal count**, how many pitches that voice sounds at that onset, each with its witnesses
    (Rulings 49 and 61 of the L0/L1 ratification act, written beside S-39 of the L0/L1 specification);
  - per change point, its **metric strength class**;
````

### Edit 2 — P2: the amendment note for P1, after the last amendment note under L1

**File:** `FRAMEWORK.md`

Current text:

````
the approach."* — the list's seven bullets, in order.
````

New text:

````
the approach."* — the list's seven bullets, in order.

**★ AMENDED ON THE USER'S RULING OF 2026-12-02, A STALENESS FIX SHOWN AND NOT ASKED, WITH THE FORMER WORDING PRESERVED
IN PLACE (#12.)** With Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_02_axis_consume_line_sitting.md`,
under the user's rule of 2026-09-22, with the wording ratified by Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_02_edit_list_wordings_sitting.md`, written by the applier run on
`records/cowork/edit_lists/edit_list_axis_consume_and_profiles_2026_12_02.md`. The list gains the per-voice relations
and the chordal count, which the ratified L0/L1 specification records as published by L1 beside its S-39. **THE FORMER
WORDING WAS:** the list as it stands above without the bullet on the per-voice relations; nothing else in it was
removed or reworded.
````

### Edit 3 — P3 (Ruling 1 of the melodic-phrase record): L3's *Consumes* line gains its closing sentence

**File:** `FRAMEWORK.md`

Current text:

````
2026-11-06 catalog-key record).
- **Publishes:**
````

New text:

````
2026-11-06 catalog-key record). It also reads, across the spine ↔ voice-leading axis row, one fact the axis
  publishes: the three weight-free per-voice local-change profiles — of the pitch interval, the time since the
  preceding attack and the silence before the onset, each normalised over the voice's working span — as fitted terms,
  in place of computing them; it keeps its own weights, its own eligibility of voices, its own sum over voices into the
  texture strength and its own phrase decision (Ruling 1 of the 2026-12-02 melodic-phrase record).
- **Publishes:**
````

### Edit 4 — P4: the amendment note for P3, with the sentence for the coherence review

**File:** `FRAMEWORK.md`

Current text:

````
pivot-label record)."* — the *Consumes* and *Publishes* lines, in order.
````

New text:

````
pivot-label record)."* — the *Consumes* and *Publishes* lines, in order.

**★ AMENDED ON THE USER'S RULING OF 2026-12-02, WITH THE FORMER WORDING PRESERVED IN PLACE (#12.)** Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_02_melodic_phrase_surface_sitting.md`, with the wording ratified by Ruling
1 of `records/cowork/rulings/cowork_rulings_2026_12_02_edit_list_wordings_sitting.md`, written by the applier run on
`records/cowork/edit_lists/edit_list_axis_consume_and_profiles_2026_12_02.md`. **THE FORMER WORDING WAS:** the
*Consumes* line as it stands above without its last sentence, the one beginning *"It also reads, across the spine ↔
voice-leading axis row"*; nothing else in it was removed or reworded. **For the whole-architecture coherence review:**
of the tension it carries — that neither L2's nor L3's *Consumes* line named the axis while the boundary row allows
either direction — this one fact is settled; whether the spine may read any other fact of the axis is not.
````

### Edit 5 — P5 (Ruling 1 of the consume-line record, its words unchanged): the second-axis section gains its *Consumes* line, with its amendment note

**File:** `FRAMEWORK.md`

Current text:

````
had no second axis and placed phrase structure on the spine. Appendix A item 5, change 2.)*
````

New text:

````
had no second axis and placed phrase structure on the spine. Appendix A item 5, change 2.)*

- **Consumes:** L0's notated record, and the spine's published facts across the boundary row. Nothing else. It also
  reads a declared catalogue of the stock outer-voice patterns, as fixed reference knowledge and not input about the
  piece.

**★ AMENDED ON THE USER'S RULING OF 2026-12-02, WITH THE FORMER WORDING PRESERVED IN PLACE (#12.)** Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_02_axis_consume_line_sitting.md` (the wording is that surface's §3 A,
ruled as written), with this note's wording ratified by Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_02_edit_list_wordings_sitting.md`, written by the applier run on
`records/cowork/edit_lists/edit_list_axis_consume_and_profiles_2026_12_02.md`. **THE FORMER WORDING WAS:** the
section's two paragraphs alone, as they stand above; nothing in them was removed or reworded.
````

### Edit 6 — P6 (Ruling 1 of the consume-line record, its words unchanged): the boundary table gains the row L0 → voice-leading axis

**File:** `FRAMEWORK.md`

Current text:

````
| L0 → L3 | The key-signature value; the spellings of the notes L2's facts reference; slurs and dynamics only if measured to help (L3-S9 (iv)) | forward only | — |
| spine ↔
````

New text:

````
| L0 → L3 | The key-signature value; the spellings of the notes L2's facts reference; slurs and dynamics only if measured to help (L3-S9 (iv)) | forward only | — |
| L0 → voice-leading axis | The notated record, whole | forward only | Nothing derived. The axis may not treat the key signature as the tonality. |
| spine ↔
````

### Edit 7 — P6: the amendment note for the row, after the table's existing note

**File:** `FRAMEWORK.md`

Current text:

````
**The contract that carries the most weight, stated plainly:**
````

New text:

````
**★ AMENDED ON THE USER'S RULING OF 2026-12-02, WITH THE FORMER WORDING PRESERVED IN PLACE (#12.)** Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_02_axis_consume_line_sitting.md` (the row is that surface's §3 A, ruled
as written), with this note's wording ratified by Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_02_edit_list_wordings_sitting.md`, written by the applier run on
`records/cowork/edit_lists/edit_list_axis_consume_and_profiles_2026_12_02.md`. **THE FORMER WORDING WAS:** the table
as it stands above without the row *"L0 → voice-leading axis"*; no other row was changed.

**The contract that carries the most weight, stated plainly:**
````

### Edit 8 — P7 (Ruling 1 of the melodic-phrase record): L3-S42 (i)'s last sentence names the one read

**File:** `cowork_derived_specification_l3_2026_11_08.md`

Current text:

````
phrase, which overlaps across voices, is the axis's, and L3 reads no fact of the axis in this
specification. (ii)
````

New text:

````
phrase, which overlaps across voices, is the axis's. L3 reads one fact of the axis: the three weight-free per-voice
local-change profiles the axis publishes for every notated voice, as fitted terms in place of computing them; it reads
no other fact of the axis in this specification. (was: "The accepted melodic phrase, which overlaps across voices, is the axis's, and L3 reads no fact of the axis in this specification."; records/cowork/rulings/cowork_rulings_2026_12_02_melodic_phrase_surface_sitting.md, Ruling 1; wording ratified by records/cowork/rulings/cowork_rulings_2026_12_02_edit_list_wordings_sitting.md, Ruling 1) (ii)
````

### Edit 9 — P8 (Ruling 1 of the melodic-phrase record): a *Beside* note under L3-S42

**File:** `cowork_derived_specification_l3_2026_11_08.md`

Current text:

````
  > L3-S42's premise (lines 1186–1188) is answered — the relation is published by L1, not the axis.
- *Ruled
````

New text:

````
  > L3-S42's premise (lines 1186–1188) is answered — the relation is published by L1, not the axis.
- *Beside L3-S42 (records/cowork/rulings/cowork_rulings_2026_12_02_melodic_phrase_surface_sitting.md, Ruling 1).*
  > L3's evidence terms of the former phrase-boundary primitive's per-voice half — the three weight-free per-voice
  > local-change profiles — are read from the voice-leading axis, which computes and publishes them for every notated
  > voice from L1's facts alone; L3 keeps its own weights, its own eligibility of voices, its own sum over voices into
  > the texture strength and its own phrase decision (L3-S9 (i)). Register entry D-479's texture half is L3's; its
  > per-voice half is the axis's. With this, L3's *Consumes* line names one fact of the axis, so the tension the
  > Defense above quotes from beside L2-S24 is settled for this one fact only; whether the spine may read any other
  > fact of the axis stays with the whole-architecture coherence review.
- *Ruled
````
