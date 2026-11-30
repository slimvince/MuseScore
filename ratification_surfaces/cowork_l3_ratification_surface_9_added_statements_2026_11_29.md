# Decision surface — the L3 ratification act, surface 9: the added statements at lines 1496–1822 (key areas, display, span kinds, the chord-span pair), 2026-11-29

> **STATUS: DECISION SURFACE, delivered whole with no question, then CHECKED (§7, four changes marked in place).**
> Cowork, 2026-11-29 (Stockholm), the sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_twenty_two.md`. **It changes no algorithm, and nothing is amended until it is checked and you have seen it.** `refs/heads/master`
> and `refs/remotes/origin/master` both read `500e20b16ac6836f1f396835c6ad62cf71ff707d` [checked].
>
> **Labels.** **[checked]** read at the object by this sitting; **[relayed]** taken from a record this sitting did not
> re-read at its home; **[reading]** this sitting's inference, open to your overruling.

---

## 0. What is being decided, from the beginning

**The L3 ratification act** is your ratification, as a whole, of the derived L3 specification,
`cowork_derived_specification_l3_2026_11_08.md` (the L3 file). On 2026-11-29 you ruled how it is cut into eleven
surfaces (the granularity ruling, "A"). Surfaces 1 to 8 were the eight faces, and all eight are ruled.

**This is surface 9.** It covers the first half of the part of the L3 file headed *Statements added by the L3 family
rulings*. These are not statements the blind derivation wrote. They are wordings that your family rulings of 2026-11-03
to 2026-11-08 added, each block headed by the ruling record that added it. The granularity surface §4 put them on
surfaces of their own, cut where one record ends and the next begins. This surface takes lines 1496–1822 [checked at
the file]:

| Lines | Block | The ruling it carries |
|---|---|---|
| 1496–1504 | Key areas | Rulings 1 and 2 of `records/cowork/rulings/cowork_rulings_2026_11_03_l3_key_areas_sitting.md` |
| 1506–1557 | Display, part A: every display string is made outside the analysis | Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_04_l3_display_sitting.md` |
| 1559–1612 | Display, part B: the tonic / subdominant / dominant summary is no published fact | the same |
| 1614–1633 | Display, part C: L3 is the only producer of the grouping | the same |
| 1635–1662 | Display, part D: nothing L3 publishes is written into the score except by your explicit act | the same |
| 1664–1736 | Span kinds, part A: each kind of span is named by what bounds it | Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_04_l3_span_kinds_sitting.md` |
| 1738–1756 | Span kinds, part B: the music is segmented several ways at once | the same |
| 1758–1816 | Span kinds, part C: for each pair of kinds, whether one nests in the other or the two cut across | the same |
| 1818–1822 | Harmonic spans and phrase units cut across each other | Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_08_l3_chord_span_pair_group_sitting.md` |

The table's last line ends at 1822. The handoff entry's range, 1496–1823, includes the blank line before the next
block's heading, which is surface 10's.

**How such a block is treated** (the granularity surface §2 item 2, and the standing-reads ruling) [checked]: a
wording a ruling fixed is confirmed against the ruling's own words, and only a mismatch becomes a question. A statement
no ruling fixed is put with its derived defense. **Every block on this surface is ruled text.** So the work here is
confirming, and showing anything that has gone stale since the rulings were given.

**The result, in one sentence:** every block is confirmed word for word against its ruling. Two staleness fixes are
shown without a question: one written point in span-kinds part C that later rulings overtook (§3), and one
supersession the key-areas record states that the L3 file never wrote (§4). **No question remains on this surface**
(§6). If you see a choice in either fix that this side does not, say so and it becomes a question.

**The method as currently decided, for the subjects of these blocks** (stated because a ruling question must say
whether it changes it) [checked at the records named]:
- L2 divides the working span into harmonic spans, each with one chord and one tonality, with rivals and their mass.
  L3 publishes phrase units of two kinds that tile the working span. It publishes sections over whole phrase units,
  nested, with no two sections of one reading sharing an extent (face (d) Ruling 3). It publishes key areas, each a
  maximal run of consecutive harmonic spans sharing one tonality in L2's principal reading, with one sequence of key
  areas for each rival whole reading L2 publishes (key-areas Ruling 2).
- A change of tonality may fall inside a phrase unit, and a phrase unit may end without one. A phrase end may fall
  inside a harmonic span (the chord-span pair ruling).
- L3 publishes structured facts and no display strings. It publishes no tonic / subdominant / dominant summary, and
  writes nothing into the score. A display turns published facts into text (display Ruling 1).
- When L3 asks for more music, L0, L1 and L2 run over the enlarged span, and L3 still publishes only over its own
  working span (face (h) Ruling 1).

## 1. The terms this surface uses

| Term | Meaning here |
|---|---|
| **added block** | one block under the L3 file's heading *Statements added by the L3 family rulings*, headed by the ruling record that added it |
| **confirmed** | the block's text was compared with its ruling's own words and they match, so nothing is put to you |
| **staleness fix** | a correction to a passage that a later ruling has overtaken, made without a question under your rule of 2026-09-22 (staleness and apparent errors are fixed without asking; this does not reach a verdict, a measured value or a finding) |
| **the new route** | how amendments of the L3 file are made: one edit list per family, applied by `tools/audit/stretch_verify/apply_edit_list.py` in a short Claude Code run (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_28_application_approach_sitting.md`) |

## 2. Confirmed against the rulings: no mismatch

**How each was confirmed** [checked]. The display and span-kinds rulings each say that every part stands *"as the
surface states it after the check"*. So for those seven parts, the L3 file's quotation was compared, line by line, with
the part's section in its surface: `ratification_surfaces/cowork_l3_tier3_display_surface_2026_11_04.md` §2 to §5, and
`ratification_surfaces/cowork_l3_tier3_span_kinds_surface_2026_11_04.md` §2 to §4. For the other lines, the ruled
sentence was compared with the ruling record. This was done with a read-only script over the staged copies.

- **Each of the seven quoted parts is the surface's section exactly**, character for character, from its heading to
  the last line before the next section's heading. Nothing is left out at either end.
- **Each of the seven *In short* lines** is the display or span-kinds record's §1 bullet for that part, word for word
  once line breaks are set aside.
- **The key-areas block** quotes Ruling 1 (K1) and Ruling 2 (K2) word for word (the record §2 and §2b).
- **The chord-span pair block** quotes the one sentence the record's Ruling 1 orders added *"beside part C's other
  pairs"*, word for word. It sits directly after span-kinds part C, as that ruling directs.
- **The headings and framing lines** the application wrote around the quotations (each block's heading, and lines such
  as *"Part A, as … states it after the check:"*) were checked by reading: each names the right record, ruling and
  part. *(Added at the check: the script compared only the quoted text, so the framing lines were not covered by
  "word for word".)*

**What the blocks cite, still standing** [checked at `DECISIONS.md`]: D-028 (the span typology; line 258), D-100 (one
fact, one home; line 267), D-335 (the summary is a derived read-out; line 435) and D-295 (every inferred object
displayable; line 509) are all LIVE at the same lines the surfaces cite. The `CLAUDE.md` standard display part B
quotes, from *How a decision surface is written* step 4, still says, in today's `CLAUDE.md`, that a design rule holds
while there is no reason to suspect that breaking it would improve the inference. *(Corrected at the check: formerly
"is unchanged in substance by today's `CLAUDE.md` split", which claimed a comparison with the former text that was
not made; only the present text was read.)*

**One citation that has since become checkable.** Display part C cites the charter's L3 *Publishes* list as
**[relayed]**. That list now stands in `FRAMEWORK.md` §5, L3 (lines 493–497), and it names the phrase and section
grouping and the key areas. The key areas were added on 2026-11-28 by the application act, with the former wording
kept [checked]. So part C's ground holds at the charter. The quoted surface is ruled text and is not edited for this;
it is noted here only.

**Read against the eight faces ruled since these blocks were added** [checked at the face rulings named; the
conclusion is this side's reading where marked]:
- **Face (f) Ruling 2** has a phrase unit's series of span durations list the parts of L2's spans inside it, marking a
  part cut at the unit's edge. This agrees with the chord-span pair block (a harmonic span may cross a phrase end).
- **Face (g) Ruling 1** composes with L3's phrase readings the mass of a view read *at a position an L3 decision fixes*.
  A key area is read off L2's principal reading alone and *"decides nothing beyond L2's reading"* (K2). So face (g)
  Ruling 1 does not reach key areas, and nothing in the key-areas block conflicts with it [reading].
- **Face (c)** rules what view (i) publishes of a cadence's type. Display part A only says that translating a cadence
  label into words is a display's task. The two agree.
- **Face (h) Ruling 1** adds the enlarged span over which L0, L1 and L2 publish when L3 asks for more music. Span-kinds
  part A lists the two kinds L3 reads but does not decide, the harmonic span and the working span. Part C's closing
  paragraph calls L2's reading one *"for the working span"*. Since face (h), L3 also reads L2's publication over the
  enlarged span, as evidence, so part A's list of what L3 reads may now be one kind short, and part C's sentence holds
  only for what L3 publishes over [reading]. This is the same matter as the glossary's *working span* against face
  (h)'s two spans, which is already carried to surface 11. These two passages go with it there as pointers, not as a
  question here [reading]. *(Corrected at the check: formerly "Neither is wrong as a statement of what L3 publishes
  over", which set part A, a list of what L3 reads, against the wrong measure.)*

**Bounds the blocks state about themselves, unchanged:** display part D found no register entry on its subject, and
did not search the `decisions/` group files. Span-kinds part A's weak point 6, on whether bare *span* is written out in
full each time, leaves that to editing. Neither is reopened here.

## 3. A staleness fix, shown without a question: span-kinds part C, points 2 and 5

**What has gone stale** [checked]:
- **Point 2** (the L3 file lines 1783–1785) quotes L3-S22's body as it stood: *"Each section is a run of consecutive
  units, sections at one level tile the level above"*. Face (d) Ruling 3 replaced that body with: *"each section is a
  run of consecutive units; a section either contains no smaller section or is tiled by two or more sections lying
  directly inside it, so that one branch of the nesting may go deeper than another; the top level covers the working
  span; and no two sections of one reading have the same extent."* Face (d)'s record carried this to surface 9 (its §2).
- **Point 5** (lines 1797–1801), and the last clause of part C's *In short* line, say the relation of harmonic spans and
  phrase units is *"OPEN"* and *"NOT decided by this ruling"*, and that the specification states it *"once item 14
  places it"*. Item 14 has since placed it: chord-span pair Ruling 1 of 2026-11-08, the next block, says the two kinds
  cut across each other.

**Why the relation point 2 states still holds.** Under the new body each section is still a run of consecutive units,
and a section that has smaller sections is tiled by them. So phrase units still nest in sections, and sections in
sections. Only the quoted words are former words [reading, from the two wordings].

**The fix.** The quoted part is ruled text, so its words are not changed (#12). One note is added after part C's
*In short* line (after line 1816, before the chord-span pair block), worded:

> - *Staleness note (the L3 ratification act, surface 9, 2026-11-29).* Point 2 above quotes L3-S22's former body,
>   *"sections at one level tile the level above"*. Since face (d) Ruling 3 of 2026-11-29, L3-S22 reads that a section
>   either contains no smaller section or is tiled by two or more sections lying directly inside it. Phrase units still
>   nest in sections, and sections in sections, under both wordings. Point 5, and the clause of the ruling above that
>   leaves the relation of harmonic spans and phrase units undecided, are overtaken: chord-span pair Ruling 1 of
>   2026-11-08, the next block, places it.

**Documentation only.** It changes no algorithm. Both rulings it points to are already in force. It goes by the new
route with the act's other amendments.

## 4. A staleness fix, shown without a question: the key-areas block does not state what K2 decided against

**What is missing** [checked]. The key-areas record's Ruling 2 says, under *Documentation*: *"D-472 decided against by
this ruling, its register status settled at the ratification act, not edited at its home."* D-472 (`DECISIONS.md` line
466, LIVE, 2026-08-04 · user, home `ARCHITECTURE.md`) is the smoothing rule for key areas that you declined as
alternative B. The L3 file's key-areas block quotes Rulings 1 and 2 and says nothing of D-472. A search of the L3 file
for *D-472* finds nothing [checked].

**What the file already does in the same case.** The supersessions your other L3 rulings stated are written into the
L3 file beside the statement they bear on, each opening *"What this supersedes, stated exactly:"*. A search finds three
such lines: D-478, D-481 and D-477 beside L3-S8 (line 383), D-458 beside L3-S12 (line 524), and D-455 beside L3-S15
(line 607). Face (b) confirmed the first two and face (c) the third [checked at those faces' surfaces, lines 72, 76 and
86]. The key-areas record put its supersession in other words, and the application did not write it. On this side's
reading that is the only difference [reading]. *(Corrected at the check: formerly "Two other supersessions … D-458 …
and D-455", which missed the line at 383.)*

**Why this is a fix and not a question.** The decision is already yours: under K2, D-472 is decided against. Writing it
beside the block records that decision. It does not make one, so your rule of 2026-09-22 covers it. What the record
leaves to this act is the register status. The only value consistent with K2 is "decided against by key-areas Ruling 2
of 2026-11-03" [reading].

**The fix.** One line is added after the key-areas block (after line 1504), in the form of D-458's line:

> - *Beside K2 (records/cowork/rulings/cowork_rulings_2026_11_03_l3_key_areas_sitting.md, Ruling 2).*
>   > **What this supersedes, stated exactly:** **D-472** — key areas are not formed by its smoothing pass; a key area
>   > closes at every change of tonality in L2's principal reading. As that record states, D-472 is not edited at its
>   > home (`ARCHITECTURE.md`); its register status, decided against by Ruling 2, is for the register's own route.

**The register itself is not edited by this act.** No session edits the register's rendered files by hand (register
rule (d)). The ruling records of November say the register cannot take a new entry while
`cowork_register_rule_c_suspension_2026_08_28.md` is the route [relayed through the display, span-kinds and
chord-span pair records §3]. Whether that suspension still stands was not established by this sitting. So the change of
D-472's status is recorded here and in the ruling record, and joins whatever list the register's route keeps.

**Documentation only.** It changes no algorithm, because K2 already decided how key areas are formed. It goes by the
new route.

## 5. What surface 9 does not carry, and where it goes

- **Surface 10** takes the architecture-rules blocks (parts A to F) and the four short blocks (lines 1824–2043).
- **Surface 11** (the closing surface) takes, beside what earlier faces sent it: the glossary's *working span* against
  face (h)'s two spans, with span-kinds part A's list of the kinds L3 reads and part C's closing paragraph as pointers
  (§2 above); §0's term *Section* against L3-S22's units (from face (d)); and the *Notes*, with the display-list fix
  for Row 3.5 (iii)'s remainder.
- **The key-areas record's later route.** K2's grounds name a nested, weighed key-area grouping as the later route
  *"if the coarser view proves useful — a question opened by measurement, not decided"* [checked at that record §2b].
  It is not in the L3 file and is not a statement. It belongs to the measurement-design phase, beside the measurement
  question face (a) Ruling 3 already placed there. It is noted here so that it is not lost [reading].

## 6. The question that will follow, after this surface is checked

**None.** Every block on this surface is ruled text, confirmed word for word (§2). The two fixes (§3, §4) record rulings
already in force. Under step 2 of *How a decision surface is written*, where no real choice remains no decision surface
is owed and nothing is put to you as a choice. After the check, the ruling record notes the confirmations and the two
fixes shown, and the act moves to surface 10. **If you disagree with either fix, or see a choice in it, that is your
overruling, and it then becomes a question.**

## 7. The check, run in the next turn

The surface was checked for coherence, completeness, correctness and absolutes, each claim at its object. Four changes,
marked in place: (1) the headings and framing lines added to what was confirmed, by reading (§2); (2) the `CLAUDE.md`
step 4 claim narrowed to the present text (§2); (3) the face (h) reading of span-kinds parts A and C corrected (§2);
(4) the supersession lines counted as three, not two (§4). None touches a fix's wording or the result that no question
remains. Checked and found to hold: the line ranges in §0 and §3 (1783–1785, 1797–1801, 1816, 1504, 1822, and 1823
blank); no *D-472* anywhere in the L3 file; D-472's row (line 466, LIVE, home `ARCHITECTURE.md`); the charter lines
493–497 and their 2026-11-28 amendment; face (d)'s record carrying point 2 to this surface (its §2).

## 8. What this surface does NOT do

It edits no tracked file, writes no edit list or dispatch, and allocates or changes no decisions-register entry. It
changes no algorithm. It does not open surface 10, and it amends neither L2, the charter nor any ruling record.

---

*Provenance: Cowork, 2026-11-29 (Stockholm), the sitting booted on entry 1322. Read at the object: the L3 file at lines
1490–1829 and by search; the granularity surface §1 to §4; the four family ruling records named in §0, at their
rulings (the key-areas record at §2 to §4); face (d)'s ruling record whole; the two tier-3 surfaces, at the parts
quoted; the eight face surfaces, at their pointers to the added blocks; `DECISIONS.md` at the five rows named;
`FRAMEWORK.md` §5, L3; the register suspension file. The word-for-word comparisons were run with a read-only
`python3 -I` script over the staged copies.*
