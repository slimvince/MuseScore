# Ruling record — 2026-12-07 — the coherence review, group C, item 10, finding 4, part (i)

> **STATUS: RULING RECORD.** Cowork, 2026-12-07 (Stockholm), the sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_forty_seven.md`, model `claude-opus-5-5`. An
> interim carrier, landed in git by the next Claude Code dispatch's first act (the P-4 clause). **No act of this sitting
> is a commit.** The current commit was not read by this sitting.

## 0. What was put, and in what form

The decision surface
`ratification_surfaces/cowork_coherence_review_group_c_item_10_finding_4_part_i_surface_2026_12_07.md` was written,
checked as a pass of its own, landed (proved by staging back and comparing SHA-256), and delivered whole as one turn's
final response, asking nothing. After the user's "continue" (12:45), the one question was put in plain text with no
widget, stating that the derivation adds to the algorithm as the specifications define it, that nothing decided before
changes, and what the currently decided method is.

## 1. Ruling 1 — part (i), which pitch a sixth or seventh degree names in minor: the derivation of the surface's §3 ratified ("ratified", 12:46)

**As ruled:** the surface's §3, with the five sites of its §5:
1. In a minor tonality, L2's degree field counts its scale steps on the natural-minor collection, the collection of the
   tonality's key signature. In C minor, `VII` is B♭ and `VI` is A♭.
2. A raised sixth or seventh degree carries the alteration ♯ (`#vio` is A, `#viio` is B in C minor); it is a form of
   the minor mode, not a change of tonality (L2-S21).
3. An applied chord's target is read as a temporary tonic in the mode of its own quality, major for a major chord and
   minor for a minor one (`#viio6/iv` is E, `viio/VII` is A in C minor). A target that is neither a major nor a minor
   chord is not settled by this ruling.
4. The documentation sites: the L2 file's §0 Chord row, its Degree sentence (the word *"chromatic"* dropped and the
   minor-mode reference stated) and its Applied target sentence (one clause added); the L3 file's IC-L2 cut, the row
   *"Chord, as L2 decides it"*, brought into line; L3-S2's Status and its Premise's false-negative path replaced by
   pointers to this ruling, and its Falsifier gaining the decision rule the surface gives; OQ-L3-1 marked ANSWERED with
   this ruling quoted.

The surface's words govern. **Algorithmic change, decided:** L2's degree field gains its reference collection in minor,
and the applied target its mode, both left undefined by the record. Nothing decided before is overturned. **Documentation:**
the five sites above, each with its former wording kept, written into the L2 and L3 files by the edit list at the
coherence review's joint ratification.

**The currently decided method before this ruling, as stated with the question:** L2's degree is *"the scale step of the
chord's root relative to the span's tonality, with any chromatic alteration"*; L2-S21 lets the sixth and seventh be
raised or not; L3-S2 computes the root from the tonic, the degree's interval and the alteration, and was open on the
minor-mode reading (OQ-L3-1).

**Grounds as put:** towards the objective, a degree and its alteration name one root in a given tonality, with no
dependence on the quality field, so rival readings that differ only in quality do not also differ in root; towards the
principles, L3-S2 as ruled (one reference collection), L2-S21 as ruled (raising is the change), #1 (RomanText's named
*flat* setting and, as read, the DCML labels' practice), #6 (defined once, at L2), #12 (each corpus's labels are a
function of the three fields); meta level, L2's and L3's own specifications.

**Declined:** the quality-dependent reading (RomanText's *quality* and *cautionary* settings), which fails L3-S2's
premise; and the raised-step-as-standard reading (RomanText's *sharp* setting), which fails L2-S21's wording (the
surface's §3).

## 2. Not ruled, and routed

The surface's finding about the project's grading tool (`tools/dcml_parser.py`, `_compute_root_pc`, which by its own
comment roots a minor-key `#viio` on the tonic) was stated as not part of the question and is **not ruled here**. It is
routed to the next Claude Code dispatch as an open-items row with a read-only check (the surface's §3; the standing file
§6, Owed).

## 3. What this record closes, and what it leaves

**Closes:** finding 4's part (i) and OQ-L3-1. **Leaves:** finding 4's part (ii), which cadence vocabularies are declared,
with each one's definitions (OQ-L3-2 as answered in part; L3-S17), to a later sitting; and the case of an applied
target that is neither a major nor a minor chord.
