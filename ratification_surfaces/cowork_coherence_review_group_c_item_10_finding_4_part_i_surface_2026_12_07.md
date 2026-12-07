# The coherence review, group C, item 10, finding 4, part (i) — which pitch a sixth or seventh degree names in minor, 2026-12-07

> **STATUS: RULED 2026-12-07** — §3, with the five sites of §5, ratified by Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_4_part_i_sitting.md`; the
> record's words govern. The grading-tool finding of §3 was not part of the question and is routed, not ruled.
> *Former status line, kept:* **STATUS: DECISION SURFACE, nothing ruled.** Written by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_forty_seven.md`, model `claude-opus-5-5`.
> Asked for by that entry's §3 item 1 and the standing file's *Next* line
> (`records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6), which leave finding 4's parts (i) and (ii) for one
> surface or a split by convention. **This surface takes part (i) only.** Capacity was judged out loud before the
> research reads: part (ii), the declared cadence vocabularies, needs each vocabulary's definitions written from several
> papers read at the source, and a worked table of disagreements; part (i) needs the numeral conventions of the two
> grading corpora and the exemplars. Both in one sitting would risk a surface written short of room. (ii) goes to a later
> sitting.
>
> **Labels.** **[checked]** read at the object by this sitting; **[relayed]** taken from a record this sitting did not
> re-read at its home; **[reading]** this sitting's inference, yours to overrule.
>
> **Documentation and algorithm.** **This part changes the algorithm as the specifications define it, by defining
> something the record leaves undefined; it overturns nothing already decided.** It fixes which collection L2's degree
> field counts its scale steps on in a minor tonality, and how the tonality of an applied chord's target is read. The
> root L3 computes from the degree follows from that. It also brings documentation into line (§5 lists every site).
>
> **The currently decided method, on this subject** [checked at the files, through
> `reading_pass/tools/gen_spec_index.py`]: L2's chord has four fields; its **degree** is *"the scale step of the
> chord's root relative to the span's tonality, with any chromatic alteration, such as ♭II or ♯IV"* (the L2 file's §0,
> the Chord row, line 54; cut into the L3 file as IC-L2). L2-S21: *"The minor mode is one mode whose sixth and seventh
> degrees may each be raised or not."* L3-S2 computes the root as *"the span's spelled tonic transposed by the diatonic
> interval of the degree, with the degree's alteration applied"*, resolves an applied chain from its far end with the
> target's root *"taken as a temporary tonic"*, and is **open** on *"how a degree numeral in the minor mode reads the
> sixth and seventh degrees (OQ-L3-1)"*. On the whole method: `FRAMEWORK.md` §5 with the derived specifications as
> ratified, L3-S30's one Defense sentence on `V6 V65` held out, and today's rulings on groups A and B, item 9, findings
> 2 and 13 and finding 4's parts (iii) and (iv), all to be written into the files by an edit list at the joint
> ratification [relayed from entry 1547 §2 and the standing file §4].

---

## 1. The words used, explained once

- **Degree**: the number of the scale step on which a chord's root stands, counted from the tonic of the span's
  tonality (I to VII). It is one of the four fields of L2's chord; **quality** (major, minor, diminished and so on) is a
  separate field, and so is the **applied target**.
- **Alteration**: a sharp or flat written before the degree, raising or lowering the step it names by a semitone.
- **Reference collection**: the seven pitches the degrees I to VII are counted on. In major it is the major scale. In
  minor the question of this surface is which one: the **natural minor** (in C minor: C D E♭ F G A♭ B♭, the pitches of
  the key signature), or a collection with the sixth or seventh raised (A♮, B♮).
- **Applied chord**: a chord read against a degree other than the tonic, written with a slash, as `V/V` or `#viio6/iv`.
  The degree after the slash is its **target**.
- **The grading corpora**: the human analyses the project measures against: *When in Rome*, in the RomanText format,
  and the DCML corpora, in the DCML standard (`CLAUDE.md`, gate block (A), the ground-truth convention).
- **The audit**: the external audit of 2026-11-27, `ratification_surfaces/external_audit_report_2026_11_27.md`.

## 2. What the record and the sources hold

1. **The audit's finding 4, its first row** (report line 42) [checked]: *"Which pitch does an unaltered VI or VII denote
   in composite minor?"* Its consequence: *"In C minor, a disagreement over VII moves a computed root between B♭ and
   B♮."* Its suggested check: *"Define the reference at L2, where the degree is produced. Check ordinary and applied
   chords against named pitch spellings."* The finding is classed *Completeness · Algorithm* (report line 38).
2. **OQ-L3-1 as written** [checked, the L3 file, lines 1467 to 1471]: IC-L2 §0 and L2-S21 *"Neither says which form an
   unaltered VI or VII names"*; *"A root computed under the wrong convention is a semitone off."*
3. **L3-S2's premise** [checked, the L3 file, line 200]: *"L2's degree field, with its alteration, names one scale step
   against one reference collection."* Its statement computes the root from the tonic, the degree's interval and the
   alteration, and from nothing else. The statement was ruled *"Stands as derived"* (Ruling 1 of
   `records/cowork/rulings/cowork_rulings_2026_11_03_l3_chord_symbol_sitting.md`, quoted at the L3 file, line 215).
4. **L2-S21's wording** [checked, the L2 file, line 902]: the sixth and seventh degrees *"may each be raised or not"*,
   and a reading in minor *"may use either form of each without a change of tonality"*. The raised form is the one
   named as a change from the other.
5. **The RomanText format** (Tymoczko, Gotham, Cuthbert and Ariza 2019, ISMIR; held as
   `C:\s\ms-antigravity\external_documents\romantext-research-136.pdf`) [checked at the paper]. Its p. 4: *"In minor,
   scale degrees 6 and 7 are variable depending on whether the melodic or natural minor collection is used."* It gives
   the examples *"a: VII refers to G-B-D while a: viio refers to G#-B-D"* and *"a: VI is F-A-C while a: vio is
   F#-A-C"*: the step's pitch is decided by the chord's quality. Its p. 3 names four settings a file may declare for
   this, as its *"Minor Sixth / Minor Seventh"* tag: *"‘quality’ (major chords are on flattened degrees, minor or
   diminished on raised degrees), ‘cautionary’ (default: same as quality, but # and b can used to leave off ambiguity),
   ‘sharp’ (raised degrees are standard; lowered degrees require b), and ‘flat’ (lowered degrees are standard)"*.
6. **The When in Rome paper** (Gotham, Micchi, Nápoles López and Sailor 2023, TISMIR) [checked by search for *minor*,
   *natural*, *seventh*]: no statement of the minor-mode convention was found in it.
7. **The DCML standard.** Neither DCML paper held states the minor-mode convention in words [checked by search: Neuwirth
   et al. 2018, the Annotated Beethoven Corpus; Hentschel, Neuwirth and Rohrmeier 2021, the Annotated Mozart Sonatas].
   The standard's own document (the Mozart paper's footnote 15) is not held and was not read. **Its labels show the
   practice** [checked at the Mozart paper]: its Table 1 gives *"#vii"* as an example of a chordal root and *"#viio/ii"*
   as an example of an applied chord; its Table 3 lists the evaded cadences ending on `#viio43/ii`, `#viio65/ii`,
   `#viio43/vi`, `#viio64` and `#viio43`, and the deceptive cadences ending on `viio6/V`. Read with a major home key,
   as the targets ii and vi suggest, the sharp appears on the leading-tone chord of a minor target (ii and vi are minor
   chords in major) and not on that of a major target (V); `#viio64` and `#viio43`, with no target, would need it only
   in a minor key. The paper does not give those labels' keys, so this is a reading [reading]. It is what a
   natural-minor reference requires, where the raised seventh must be written; it is also what RomanText's *cautionary*
   setting permits, where the sharp is optional.
8. **The exemplar** [relayed from L3-S2's Defense and Premise, which mark them FACT at the file; exemplar 3 not opened
   by this sitting]: exemplar 3 (`op01n08a.mscx`) writes `#viio6/iv`, and in C minor writes `viio/VII` and `#viio` in
   the same bar.
9. **The project's grading tool** [checked at `tools/dcml_parser.py`, function `_compute_root_pc`, the comment above
   its minor-mode branch and the branch itself]: it reads both corpora's numerals under the quality setting — an
   upper-case VI or VII on the lowered step, a lower-case vi or vii on the raised one — and then applies a written sharp
   or flat on top. Its comment states the consequence: *"so #vio -> +10, #viio -> +0, matching music21"*, that is,
   `#viio` in a minor key is rooted on the tonic. The comment says this was *"verified against music21
   roman.RomanNumeral"*; this sitting did not check music21 [relayed]. The gate's ground truth reaches it through
   `load_wir_regions` → `parse_rntxt_file` → `_compute_root_pc` [checked at those functions]; the DCML-format reader
   `parse_abc_harmonies_file` uses the same function [checked].

## 3. What follows from the record

**Among the ways the sources read offer, no real choice remains for L2's field. The derivation below is put to you to
ratify or overrule (D-599)** [reading].

The sources read offer three ways of fixing a minor-key degree, which RomanText's four settings name: the step decided
by the chord's quality (*quality*, and *cautionary* as its default form); the raised step as standard, the lowered one
written with ♭ (*sharp*); and the lowered step as standard, the raised one written with ♯ (*flat*, which is the
natural-minor reference and, as read in §2 item 7, the practice DCML's labels show).

- **The quality-dependent reading fails L3-S2 as ruled.** It makes the step a degree names depend on the quality field:
  the same degree VII with no alteration would be B♭ under a major quality and B♮ under a diminished one. L3-S2's
  premise says the degree *"with its alteration, names one scale step against one reference collection"*, and its
  statement computes the root from the degree and the alteration without the quality. Under the quality reading two of
  L2's rival readings that differ only in quality would also differ in root, which L3-S2's computation would not show.
- **The raised-step-as-standard reading fails L2-S21's wording.** L2-S21 says the sixth and seventh *"may each be
  raised or not"*: the unraised form is the base and the raised form is the change. Counting on the raised collection
  turns the subtonic and the lowered sixth, which are the base, into altered steps.
- **The natural-minor reference fits both, and the evidence read.** The degree names a step of the natural minor (the
  key signature's collection); a raised sixth or seventh carries the alteration ♯; the root is then the tonic, the
  degree's interval and the alteration, as L3-S2 computes it. It is the practice the DCML labels show as read (§2 item 7) and
  the one exemplar 3's `#viio` and `#viio6/iv` show (§2 item 8).

**What the word "chromatic" in the Chord row then misstates.** The row says *"with any chromatic alteration"*. A raised
seventh in minor is not chromatic: L2-S21 makes it a form of the minor mode, used *"without a change of tonality"*. So
the row's wording is brought into line: the alteration is relative to the reference collection, whatever its musical
status.

**Applied chords.** L3-S2 takes the target's root *"as a temporary tonic"* but does not say in which mode, and under a
natural-minor reference the mode decides the third, sixth and seventh steps. The labels read (§2 items 7 and 8) give it
[reading]:
the target's mode is the target chord's own quality, major for a major chord and minor for a minor one. `#viio6/iv`
needs the sharp because iv is minor; `viio6/V` needs none because V is major. A target that is neither a major nor a
minor chord is **not settled here** [reading: no label read has one].

**The worked check the audit asks for** [the pitches worked by hand, each from the definition above; C minor, whose
natural collection is C D E♭ F G A♭ B♭]:

| Label | Degree, alteration, quality | Reference read | Root | Chord |
|---|---|---|---|---|
| `VI` | VI, none, major | step 6 of C minor | A♭ | A♭ C E♭ |
| `#vio` | VI, ♯, diminished | step 6 raised | A | A C E♭ |
| `VII` | VII, none, major | step 7 of C minor | B♭ | B♭ D F |
| `#viio` | VII, ♯, diminished | step 7 raised | B | B D F |
| `viio/VII` | VII of the target VII (B♭, major) | step 7 of B♭ major | A | A C E♭ |
| `#viio6/iv` | VII, ♯, of the target iv (F, minor) | step 7 of F minor, raised | E | E G B♭, E♮ the leading tone of F |
| `V7/IV/III` (L3-S2's falsifier) | III = E♭ (major); IV of E♭ = A♭ (major); V of A♭ | — | E♭ | E♭ G B♭ D♭ |

Under the quality reading, `VII` and `VI` give the same roots, but a degree VII field with no alteration and a
diminished quality gives B, not B♭; under the raised-standard reading, `VII` with no alteration gives B. Both are the
semitone the audit names.

**The grading corpora are a view, not a choice for L2** [reading]. Whatever L2's field holds, the label each corpus
writes is a fixed function of degree, alteration and quality: (VII, ♯, diminished) is `#viio` in the DCML practice and
`viio` (or `#viio`) under RomanText's default. Converting between them is the grading tool's work and needs no change
to L2. It does bear on that tool, which is the next point.

**A finding about the grading tool, not decided here** [reading; #3, #13 and #19]. Under the tool's own comment (§2 item
9), a minor-key `#viio` is rooted on the tonic. In the DCML labels read and in exemplar 3, `#viio` is the leading-tone
chord, a semitone lower; under RomanText's stated default (*cautionary*) it is the leading-tone chord too. So wherever
a measured ground-truth file writes a sharp before a lower-case vi or vii in a minor key, the tool's root would be a
semitone off, unless music21 is right and both corpora mean what the tool reads. This sitting did not establish whether
any measured file writes such a label, nor what music21 does. **This surface does not fix the tool, re-measure anything
or row the issue itself**: it records the finding so that the next Claude Code dispatch carries an open-items row for
it, with a read-only check (how music21 roots `#viio` in a minor key under each of the four settings, and whether any
file under the gate's ground truth writes `#vi` or `#vii` in lower case in a minor key), its gating place left to the
derivation. It is a measurement-tool question and stands apart from the ruling asked here.

## 4. Rated, as the decision-surface rules require

**The natural-minor reference, the raised step written with ♯, the target's mode its own quality.**
- *Towards the ultimate objective* (maximum-precision inference): a degree and its alteration name one root in a given
  tonality, with no dependence on the quality field, so rival readings that differ only in quality are not also made
  to differ in root. Its labels follow the practice the DCML labels read show (§2 item 7).
- *Towards the guiding principles:* L3-S2 as ruled (one reference collection; the root from degree and alteration);
  L2-S21 as ruled (raising is the change); #1 (the convention is a named setting of the RomanText format and, as read, the
  practice of a human-annotated corpus's labels, not invented); #6 (the convention is defined once, at L2 where the degree is
  produced, as the audit suggests, and L3 reads it); #12 (nothing is lost: each corpus's labels are a function of the
  three fields); #19 (the grading tool's convention is named as unestablished rather than assumed).
- *Meta level:* acts on L2's and L3's own specifications; the grading-tool finding is about a measurement tool and is
  only routed.

## 5. What a ruling here would change, and where

By an edit list at the joint ratification, as for the earlier parts, each with the former wording kept beside it (#12);
the exact wording is fixed in that edit list. These are this sitting's proposals.

- **Algorithm:** L2's degree field in a minor tonality counts on the natural-minor collection, a raised sixth or seventh
  carrying ♯; an applied chord's target is read in the mode of its own quality. Nothing decided before is overturned.
- **Documentation**, five sites:
  1. The L2 file's §0, the Chord row, the **Degree** sentence becomes:
     > *the scale step of the chord's root relative to the span's tonality, with any alteration, such as ♭II or ♯IV.
     > In a minor tonality the steps are counted on the natural-minor collection, the collection of the tonality's key
     > signature; a raised sixth or seventh degree carries the alteration ♯ (as ♯VI or ♯VII), and is a form of the
     > minor mode, not a change of tonality (L2-S21).*
  2. The same row, the **Applied target** sentence, one clause added: *"each target is read as a temporary tonic in the
     mode of its own quality, major for a major chord and minor for a minor one."*
  3. The L3 file's IC-L2 cut (its §0, the row *"Chord, as L2 decides it"*, line 56) brought into line with 1 and 2 by
     the same edit list.
  4. L3-S2's Status: *"**Open** on one input: how a degree numeral in the minor mode reads the sixth and seventh degrees
     (OQ-L3-1)"* replaced by a pointer to the ruling; its Premise's false-negative path likewise; its Falsifier gains
     one decision rule: *"or if, in C minor, the root of `VII` is not B♭, of `#viio` not B, of `viio/VII` not A, or of
     `#viio6/iv` not E."*
  5. OQ-L3-1 marked ANSWERED with the ruling quoted, as the other answered questions are.

## 6. The question, in a later turn

Ratify the derivation of §3 (the natural-minor reference, the raised sixth and seventh written with ♯, an applied
chord's target read in the mode of its own quality; the five sites of §5), or overrule it. The grading-tool finding of
§3 is not part of the question.

## 7. What this surface does not do

It decides nothing. It edits no specification, writes no edit list or dispatch, rows no open item, measures nothing,
and allocates no decisions-register identity. It takes none of part (ii), which goes to a later sitting. It did not
open exemplar 3 or the DCML standard's own document, and it did not check music21.

## 8. The check of this surface, run after writing as a pass of its own

Run after writing, as a pass of its own, for coherence, completeness, correctness and words wider than their ground.
Every passage quoted was matched by a container script against the file cited: the audit report, the L2 and L3 files,
the RomanText paper's extracted text, the Mozart sonatas paper's extracted text (each label) and `tools/dcml_parser.py`;
all were found. The specification lines were opened through `reading_pass/tools/gen_spec_index.py`; the paper pages by
page-wise extraction. The pitches of §3's table were worked by hand from the stated definition and re-checked once. The
proposed wordings are this sitting's own and are in no file. Found and corrected before landing:
- The audit's first row of finding 4 was cited to report line 40; it is at line 42. Corrected.
- L3-S2's ruling line was cited as line 216; it is line 215. Corrected.
- §2 item 7 read the Mozart labels as being in major home keys without saying the paper does not give their keys; now
  said, and labelled a reading.
- *"No real choice remains among the ways of defining L2's field"* claimed more than this sitting looked at; now limited
  to the ways the sources read offer.
- §4's *"a root error cannot enter through the degree's convention"* and *"Its labels match one of the two grading
  corpora directly"* were wider than their ground (the DCML practice is read from labels, not from the standard's own
  document); both narrowed.
- Two places where the DCML practice or the target's mode rested on the labels read without a label now carry one.
None of these is a degradation tell as the ruling of 2026-08-15 lists them: two are citation slips, the rest
overstatements of the kind the check exists to catch; each was caught before landing, and none is a summary cited in
place of a source, a count never derived, or a claim revised across messages resting on the previous version.
