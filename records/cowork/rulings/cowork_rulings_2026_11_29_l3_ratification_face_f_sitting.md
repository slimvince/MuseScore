# Ruling record — 2026-11-29 — the L3 ratification act, face (f), the harmonic rhythm (L3-S30 and L3-S31)

> **STATUS: RULING RECORD.** Cowork, 2026-11-29 (Stockholm), the sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_eighteen.md`. An interim carrier, landed in git
> by the next Claude Code dispatch's first act (the P-4 clause). **No act of this sitting is a commit.**
> `refs/heads/master` and `refs/remotes/origin/master` both read `500e20b16ac6836f1f396835c6ad62cf71ff707d` [checked].

## 0. What was put, and in what form

The decision surface `ratification_surfaces/cowork_l3_ratification_face_f_surface_2026_11_29.md` was delivered whole by
the sitting booted on entry 1317, with no question, and checked by it in the next turn, with fourteen corrections marked
in place, none of which touches a recommendation or an alternative. This sitting read the checked surface whole without
re-checking it, and re-read at the L3 file the lines each question quotes. The questions are put one per turn, in plain
text with no widget, each stating whether it only files documentation or also changes the algorithm, and the currently
decided method.

## 1. Ruling 1 — L3-S30 ratified as derived, with two parts held out ("yes", 21:50)

**As ruled:** L3-S30 of `cowork_derived_specification_l3_2026_11_08.md` (lines 1062–1092) is ratified as derived, every
field (statement, Defense, Source class, Status, Premise, Falsifier) as the file carries it, **apart from two parts**:
- the series of span durations where a harmonic span crosses a phrase unit's edge (the surface §4), put as question 2;
- the Defense sentence at lines 1075–1076, *"Exemplar 1 bar 4 writes `V6 V65`, a figure-only change, where exemplar 2
  writes one `V6/5` [FACT at the files; L2-S14]."* It stays as written, unratified, and goes with audit finding 9 to the
  whole-architecture coherence review (entry 1254 §2 item 3), which corrects it with L2-S14's example.

**Documentation only; no algorithmic change.**

**The currently decided method, as stated with the question:** for each bar and each phrase unit, L3 lists L2's
harmonic boundaries inside it, by reference and not by copy, each with its metric strength from L1 and the classes of
what changed across it (root, quality, figure, applied target, tonality); each bar also gets a count of boundaries per
class; each phrase unit also gets a series of span durations; no separate root-and-quality grouping is published (Ruling
1 of `records/cowork/rulings/cowork_rulings_2026_11_03_l3_harmonic_rhythm_sitting.md`).

**Grounds as put:** no ruling fixed its wording and no record puts an alternative to the rest of it. Towards the
objective: nothing L2 or L3 decides changes. Towards the principles: D-100's reference-not-copy rule applied as ruled;
the held sentence is not ratified because L2's own §0 (line 54) lists the seventh-chord qualities under quality, so on
L2's fields `V6 V65` changes quality as well as figure [reading]. Meta level: the specification's own text.

## 1b. Ruling 2 — L3-S30: span durations at a phrase unit's edge, alternative P ("yes", 21:51)

**As ruled:** L3-S30's fourth sentence, *"Per phrase unit it adds the series of its span durations in beats of the
notated meter."*, is amended to: *"Per phrase unit it adds the series of the durations, in beats of the notated meter,
of the parts of L2's spans that lie inside it; where a span runs past the unit's edge, its part inside the unit is given
and marked as cut at that edge."* Its Falsifier's decision rule gains *"or if a phrase unit's durations do not add up to
its length"*, and its *Not falsified by* gains *"a first or last duration shorter than its span, marked as cut at the
unit's edge"*. The former wordings are kept beside them (#12).

**Algorithmic change, decided:** the per-phrase-unit series gains a defined value in the case where a harmonic span
crosses the unit's edge, which the derived text left undefined. Nothing decided before is overturned. **Documentation:**
L3-S30's statement and Falsifier as above; the edit goes by the applier route with the act's other amendments.

**The source of the gap:** Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_08_l3_chord_span_pair_group_sitting.md`,
written into the L3 file at line 1822 [checked]: *"Harmonic spans and phrase units cut across each other: a phrase end
may fall inside a harmonic span of L2's reading, and a harmonic span may end inside a phrase unit."* No audit finding
names the gap [relayed from the checked surface §4].

**Declined:** Q, the whole span (counts a span in two units, and restates the extent of L2's spans, against L3-S30's
ratified *"It does not republish the segmentation"*); R, only spans wholly inside (the series loses part of the unit,
#12).

**The currently decided method before this ruling, as stated with the question:** each phrase unit gets "the series of
its span durations", the case of a span crossing the unit's edge undefined; the rest of L3-S30 as Ruling 1 ratified it.

## 1c. Ruling 3 — L3-S31 and audit finding 1, alternative A ("yes", 21:52)

**As ruled:** L3-S31 is amended, its former wordings kept beside each change (#12):
- *Statement:* "L3-S31. The harmonic rhythm's uncertainty is read off L2's boundary rivals. The expected count of
  boundaries in a bar is the sum, over the change points in it, of the mass of L2 readings that place a boundary there;
  that sum is computable from L2's per-span marginals alone. The expected count of boundaries of each class is the same
  sum taken over the readings that place a boundary of that class there. A class is read off the two spans on either
  side of the boundary together, so that sum is computed from the rival form that covers both, rival objects or ranked
  whole readings, and the mass they do not cover is published as unaccounted (L3-S34). The distribution of counts needs
  the whole readings and rival objects (L3-S34). L2 reads none of it."
- *Defense, one sentence added after its second:* "A boundary's class is not computable from the marginals: it depends
  on the readings of both adjacent spans jointly, and two distributions with the same per-span marginals can give
  different expected counts by class [THEORY — elementary probability; the counterexample of the external audit's
  finding 1]."
- *Premise, its last sentence:* "Their mass is published per span (L2-S42), and the expected counts carry it as
  unaccounted, with, for counts by class, the mass beyond the ranked list."
- *Falsifier, its decision rule:* "falsified if the expected count of boundaries differs from the sum of boundary
  marginals; if an expected count by class, or a count distribution, is formed from per-span marginals where a covering
  rival object or whole reading exists; or if L2 reads the record." *Not falsified by:* "expected counts that are not
  integers; a large unaccounted mass on a count by class."

**Algorithmic change, decided:** the expected counts by class are computed from the covering multi-span forms, with
unaccounted mass, not from per-span marginals; one figure is added per bar, the expected count of boundaries of any
class. Nothing ruled before is overturned; ruled L3-S34 (Ruling 2 of
`records/cowork/rulings/cowork_rulings_2026_11_03_l3_mass_and_status_sitting.md`, its text re-read at the L3 file, lines
1168–1188) is applied. **Documentation:** L3-S31's statement, Defense, Premise and Falsifier as above; the edit goes by
the applier route with the act's other amendments.

**Ground:** audit finding 1 (`ratification_surfaces/external_audit_report_2026_11_27.md`, lines 9–21, re-read) and its
counterexample, checked by hand by the surface's sitting: per-span marginals give the count of boundaries of any class
correctly and cannot give a count by class.

**Declined:** B, counts by class only (leaves the uncertainty of the boundary list's length unstated, though L3-S31's
Defense gives the route to it); C, L2 to publish the joint probabilities of adjacent spans (changes ratified L2, not this
act's; would go to the whole-architecture coherence review); D, left as derived (keeps a refuted sentence, against ruled
L3-S34 and #1).

**Closes:** the part of audit finding 1 that lies in L3-S31's own text. Finding 1 is also on face (g)'s list (entry 1254
§2 item 2); what face (g) does with it is face (g)'s.

**The currently decided method before this ruling, as stated with the question:** L3-S31 as derived, every expected
count by class taken from per-span marginals; L3-S30 as Rulings 1 and 2 left it.

## 2. Confirmed without a question, and shown

- The ruling beside L3-S30 (line 1090) against Ruling 1 of the harmonic-rhythm record, and that record's §2 (e)
  quotation at its two places (lines 1092 and 1117), found word for word (the surface §2) [relayed from the checked
  surface].

## 3. What this record does NOT do

It edits no tracked file, writes no dispatch and no edit list, and allocates no decisions-register identity.

*Provenance: Cowork, 2026-11-29 (Stockholm). The user's words: "yes" (question 1); "yes" (question 2); "yes" (question 3).*
