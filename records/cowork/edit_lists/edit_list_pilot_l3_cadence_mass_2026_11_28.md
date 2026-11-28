# Edit list — the pilot, family 1: the L3 cadence-mass ruling (§L.7 of the L3 application dispatch)

> **STATUS: WRITTEN, NOT CHECKED.** Cowork, 2026-11-28 (Stockholm), the sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_eighty_eight.md`. Written under Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_11_28_pilot_edit_list_source_sitting.md` (alternative B): the new texts
> from the wordings the user ratified at the L3 release, as the L3 application dispatch's §L.7 and its forms section
> carry them; the current texts from the target files at the start commit `e855ff2a38883bc453b3f1c83cb20b9fd89cda05`,
> each found exactly once by this sitting. A different sitting checks it before anything rests on it. The location of
> this file and the format of its header are provisional, the pilot dispatch's to fix.
>
> **CHECKED, ONE POINT OPEN** (★ the sitting booted on entry 1289, 2026-11-28, not this list's writer; nothing above
> replaced). Checked: every current text, found exactly once at its start-commit blob, with the blobs reached from the
> commit through its trees by `gitobj.py` and written out by `blobout.py`; every anchor at the row or statement its edit
> names; every quotation, against the cadence-mass record and the ledger's §L.7, line wraps joined; the count table.
> Corrected in §4: two rendering choices made and not declared (items 6 and 7), and one interaction stated wrongly (Row
> 7.115), the former wording kept there. **Open:** how a line is written on Row 2.9, which is marked WITHHELD. The L3
> application dispatch carries no rule for it, and the point is put to the user (§4, second interaction).
>
> **CHECKED — NOTHING OPEN** (★ the same checking sitting, later the same day; the paragraph above is kept). The
> WITHHELD point is settled by Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_28_withheld_row_line_sitting.md`:
> the line is written as on any row, and the heading's mark is left untouched. Edit 6 stands as written.

## 0. Header (provisional; the pilot dispatch designs the final form)

- **Family ruling record:** `records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md`, Ruling 1
  (L3-S19 ratified as derived; the user's words *"yes, ratified"*). Already in git; nothing to land for it.
- **Ledger entry the words come from:** `records/cc/instructions/cc_instruction_l3_application_2026_11_08.md`, §L.7 (two
  successor amendments; five reading-file lines; charter none; interface contract none), with that dispatch's forms
  (a) and (b-H).
- **Start commit:** `e855ff2a38883bc453b3f1c83cb20b9fd89cda05`.
- **Target files, and the base text each edit applies to:**
  - `cowork_derived_specification_l3_2026_11_08.md` — **does not exist at the start commit.** Its base is the file Task
    1 (a) and (b) of the L3 application dispatch make from `cowork_blind_derivation_l3_2026_10_17.md` at blob
    `c01793f98c51e0267fb0dc7487613ac477cc1fbb`. Edit 1 below lies in the derivation's §3c, which Task 1 (a) carries
    whole, so its current text is the same in the derivation's blob and in the made file. **This sitting found it in
    the derivation's blob.**
  - `ratification_surfaces/cowork_comparison_l3_reading.md` — blob `48e24b2f82f76c57cfd5cd14b86780c567db0f70` at the
    start commit.
- **Expected changed files:** those two only.

## 1. How the texts are given

Each edit gives the file, the **current text** and the **new text**, each in its own fenced block. A block's text is
exactly the lines between its fences, joined by a line feed, **with no line feed after the last line**. Each current
text occurs **exactly once** in its base, as this sitting counted. The blob's content was written to the container by
the established `tools/audit/stretch_verify/blobout.py`, and each block was searched as one literal multi-line pattern
(`grep -zoP` with every line quoted literally and the lines joined by `\n`). A first count with `grep -cF` was wrong,
because that tool splits a multi-line pattern into one pattern per line, and it was discarded. The edit replaces the
one occurrence with the new text. Each new text keeps the current text whole, so every edit is an insertion beside an
unchanged anchor.

## 2. The edits

### Edit 1 — successor, beside L3-S19 (§L.7 amendments 1 and 2; Ruling 1)

**File:** `cowork_derived_specification_l3_2026_11_08.md` (base: see §0).

Current text (the last line of L3-S19's *Falsifier* field):

````
  falsified by:** a rival cadence carrying more mass than the principal.
````

New text:

````
  falsified by:** a rival cadence carrying more mass than the principal.
- *Ruled (records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md, Ruling 1).* Stands as derived. "**Algorithmic (decided against the older documents):** a cadence's mass comes only from the doubt already carried — L2's rival objects and ranked whole readings, and L3's rival phrase ends — never from a product of per-span marginals; mass L2 does not publish is carried as unaccounted. **No cadence type carries a fixed, by-rule lowering of its confidence, and the top note does not nudge the mass.**"
- *Beside L3-S19 (records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md, Ruling 1).* "L2's publication that L3-S19 reads (rival objects, ranked whole readings to a bound, the withheld mass per span) is ruled at Ruling 1 of `cowork_rulings_2026_10_05_l2_rival_publication_sitting.md`."
````

### Edit 2 — reading file, Row 7.112 (ii) (§L.7 table, line 1; Ruling 1)

**File:** `ratification_surfaces/cowork_comparison_l3_reading.md`. The line goes beneath Row 7.112's
`*PROPOSED DISPOSITION.*` paragraph, before the row's closing rule; the anchor is that rule and the next row's heading.

Current text:

````
---

**Row 7.113 — the deceptive cadence.**
````

New text:

````
*RULED DISPOSITION (records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md, Ruling 1).* (ii) **HISTORICAL** — "Recorded as decided against **in so far as they lower confidence by a fixed rule**".

---

**Row 7.113 — the deceptive cadence.**
````

### Edit 3 — reading file, Row 7.114 (ii) (§L.7 table, line 1; Ruling 1)

**File:** as Edit 2. Current text:

````
---

**Row 7.115 — the evaded cadence, at lower confidence by rule.**
````

New text:

````
*RULED DISPOSITION (records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md, Ruling 1).* (ii) **HISTORICAL** — "Recorded as decided against **in so far as they lower confidence by a fixed rule**".

---

**Row 7.115 — the evaded cadence, at lower confidence by rule.**
````

### Edit 4 — reading file, Row 7.115 (ii) (§L.7 table, line 1; Ruling 1)

**File:** as Edit 2. Current text:

````
---

**Row 7.116 — the phrase gate: a candidate only at a phrase boundary, the fermata the chorale marker.**
````

New text:

````
*RULED DISPOSITION (records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md, Ruling 1).* (ii) **HISTORICAL** — "Recorded as decided against **in so far as they lower confidence by a fixed rule**".

---

**Row 7.116 — the phrase gate: a candidate only at a phrase boundary, the fermata the chorale marker.**
````

### Edit 5 — reading file, Row 7.249, its by-rule part (§L.7 table, line 1; Ruling 1)

**File:** as Edit 2. Current text:

````
---

**Row 7.250 — defensible tonicization-versus-modulation disagreements are non-errors.**
````

New text:

````
*RULED DISPOSITION (records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md, Ruling 1).* (by-rule part) **HISTORICAL** — "Recorded as decided against **in so far as they lower confidence by a fixed rule**"; "Row 7.249's forecast — that the half cadence's confidence will tend to come out lower — is not decided against; only its by-rule part is."

---

**Row 7.250 — defensible tonicization-versus-modulation disagreements are non-errors.**
````

### Edit 6 — reading file, Row 2.9, its confidence half (§L.7 table, line 2; Ruling 1)

**File:** as Edit 2. Current text:

````
---

**Row 2.10 — the bass-degree prior a soft prior and tie-breaker only.**
````

New text:

````
*RULED DISPOSITION (records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_mass_sitting.md, Ruling 1).* (confidence half) **HISTORICAL** — "Recorded as decided against **in so far as they lower confidence by a fixed rule**: … and Row 2.9's confidence half ("The top voice may nudge the confidence in a chordal texture"; carried here by Ruling 1 of the 2026-11-03 cadence-type record)".

---

**Row 2.10 — the bass-degree prior a soft prior and tie-breaker only.**
````

## 3. Count table (hand-made here; the pilot generates its own)

| §L.7 item | Edit | Site |
|---|---|---|
| Successor amendment 1 (Ruled, Stands as derived + the *Algorithmic* bullet) | 1 | beneath L3-S19's six fields |
| Successor amendment 2 (Beside L3-S19, the rival-publication sentence) | 1 | the same, after amendment 1 |
| Table line 1: Row 7.112 (ii) | 2 | beneath Row 7.112's proposed-disposition paragraph |
| Table line 1: Row 7.114 (ii) | 3 | beneath Row 7.114's |
| Table line 1: Row 7.115 (ii) | 4 | beneath Row 7.115's |
| Table line 1: Row 7.249, by-rule part | 5 | beneath Row 7.249's |
| Table line 2: Row 2.9, confidence half | 6 | beneath Row 2.9's |
| Charter; interface contract; register | — | none ordered (§L.7) |

Seven ledger items, six edits (amendments 1 and 2 share one site, in ledger order). The ledger's check sum, *"four
DIFFERS rows = 4; Row 2.9's confidence half = 1"*, is met by Edits 2 to 6.

## 4. What the words rest on, and what this side chose — declared, for the comparison

**From the ratified wordings, quoted:**
- every quotation, which comes from the cadence-mass record, read whole by this sitting;
- the sub-item openings *Ruled (…)* and *Beside L3-Sn (…)*, the words *Stands as derived.*, and the line opening
  `*RULED DISPOSITION (<record file>, Ruling N).* **<disposition>** — <placement>.`, which come from the dispatch's
  forms (a), (b) and (b-H).

**Rendering this side chose, because the forms do not fix it.** A difference from the L3 application's result here is
a difference of rendering, to be reported as such, and not a fault of the applier:
1. `<record file>` is written as the record's path from the repository root, without backticks.
2. A quotation is written in straight double quotes, keeping the record's own bold marks inside.
3. A part of a row is named in parentheses before the disposition: `(ii)` where the row's own text numbers its claims;
   `(by-rule part)` for Row 7.249 and `(confidence half)` for Row 2.9, whose texts number no claims. Form (b-H) gives
   only the numbered shape.
4. Row 2.9's quotation takes the record's sentence from *"Recorded as decided against"* to its Row 2.9 clause, with an
   ellipsis over the list of other rows between them.
5. Each reading-file line stands alone between blank lines, after the proposed-disposition paragraph and before the
   row's `---`.
6. Edit 6's inner quotation, *The top voice may nudge the confidence in a chordal texture*, is written as the ledger's
   §L.7 table writes it: in straight double quotes, **without the record's italic marks** around it, nested inside the
   outer straight double quotes. The record writes it `(*"…"*; …)`. *(★ Added by the checking sitting, booted on entry
   1289; item 2 above does not cover it, because it names only the bold marks.)*
7. Edit 5's line ends with the period inside its second quotation, which is the record's own sentence end, and carries
   no period after the closing quote. Edits 2, 3, 4 and 6 end with a period after the closing quote. *(★ Added by the
   checking sitting, booted on entry 1289.)*

**Interactions the comparison must allow for, from the ledger:**
- Rows 2.9 and 7.114 also carry a line from the cadence-type record (§L.6), which comes **before** §L.7 in ledger
  order: Row 2.9 for its perfect/imperfect half and Row 7.114 for its claim (i). Applied alone to the start commit,
  this list puts §L.7's line directly beneath the proposed-disposition paragraph. In the L3 application's result it
  stands after §L.6's line. The comparison is of §L.7's line text, and of its order relative to §L.6's line. **Row
  7.115 gets no line from §L.6.** §L.6 places its claim (i) with no line and lists it in Claude Code's report (the
  dispatch's §L.6 table, the Ruling 3 item c row; §L.11 does not place it again), so §L.7's line is that row's only
  line. *(★ Corrected by the checking sitting, booted on entry 1289. Former wording, kept (#12): "Rows 2.9, 7.114 and
  7.115 also carry a line from the cadence-type record (§L.6), which comes **before** §L.7 in ledger order. Applied
  alone to the start commit, this list puts §L.7's line directly beneath the proposed-disposition paragraph. In the L3
  application's result it stands after §L.6's line. The comparison is of §L.7's line text, and of its order relative to
  §L.6's line.")*
- Row 2.9 is marked *WITHHELD — D-584* at its heading at the start commit. Neither the ledger entry nor its forms say
  how a withheld row's lines are written. **Unsettled.** *(★ The checking sitting, booted on entry 1289, searched the
  whole L3 application dispatch for* WITHHELD*,* D-584 *and* withheld *(any case, leaving out* withheld mass*): no
  rule. The reading file itself defines the mark, at its blob line 408: it records that the statement lies in a home
  withheld from the deriving session's pack. The ledger orders lines on Row 2.9 at §L.6 and §L.7 without any
  exception. Put to the user; nothing settled here.)* **Settled** (★ the same checking sitting, later the same day):
  Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_28_withheld_row_line_sitting.md`, the user's words *"I
  agree woth your recommendation"*. The line is written as on any row, and the heading's *WITHHELD — D-584* is left
  untouched. Edit 6 is unchanged.
- Whether any later ledger entry also writes beneath L3-S19 was not checked. The comparison takes §L.7's two sub-items
  by their text. *(★ Answered by the checking sitting, booted on entry 1289: a search of the whole dispatch for
  L3-S19, not followed by a digit, finds it only at §L.6 (lines 825 and 891, neither of them an amendment) and §L.7,
  and nowhere from Task 0 on. No other entry writes beneath L3-S19.)*

*Provenance: Cowork, 2026-11-28 (Stockholm), the sitting booted on entry 1288, under the user's words "1", "B" and
"Yes" (leave to run `gitobj.py` and then `blobout.py` with `python3 -I` on staged copies). Checked and corrected by the
sitting booted on entry 1289, the same day.*
