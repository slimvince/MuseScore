# Decision surface: what the ceiling of the measurement design is measured on (statement M-S34)

> Cowork, 2026-12-11 (Stockholm), `claude-opus-5-5`, the sitting started 11:13 on `records/cowork/progress.md`
> ("Next", item 4), at `refs/heads/master` = `027dad960f`. Put to the user in chat the same day. The choice question is
> put in a separate, later message, after this surface has been read.

## What this decision does, and what it does not do

**It decides a part of the measurement method. It changes no algorithm of the analysis.** It is filed as a statement
of the measurement-design specification (`cowork_derived_specification_measurement_design_2026_12_09.md`, chapter 4,
statement M-S34) and nothing else. The analysis's method as currently decided is unchanged: the five specification
files at the blobs of commit `f1787735cb…` (the standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
§3). In short, that method reads each stretch of a piece as spans, each with a key (a spelled tonic, major or a minor
whose sixth and seventh degrees vary) and a chord (degree, quality, inversion and any applied target), publishes the
most likely reading with its rivals beside it, and declines nothing over sounding music.

## The question, from the start

The analysis is graded by how closely it agrees with a published human analysis of the same music. But two trained
people analysing the same piece do not agree everywhere either. How far they agree is the "ceiling": principle #21
requires it to be measured, per kind of value (root, key, chord label and so on), because without it nobody can tell
whether a remaining disagreement between the analysis and the human analysis is an error of the analysis or just the
latitude two humans would also show. No published study gives this figure for Roman-numeral or key analysis of
Baroque or classical scores (register entry D-474), so it has to be measured here.

To measure it, the measurement needs pieces analysed twice, by two people. A count made this morning of the folders
of *When in Rome* (the collection of analyses the project holds) found these, after setting aside files whose own
heading names a computer as co-author:

1. **TAVERN: 27 sets of themes and variations for piano by Mozart (10) and Beethoven (17).** Each set was analysed by
   two of three music-theory doctoral students who had all taught the same textbook method in one curriculum. The
   paper says they worked independently; a third settled their disagreements, and both individual analyses were
   published. No agreement figure was published. This is two people, one method, working apart: the quantity
   principle #21 asks for. But it is classical piano music, not the Bach chorales, and the project holds only *When in
   Rome*'s automatic conversion of these files, not the originals.
2. **The Bach chorales: 100 chorales with *When in Rome*'s own analysis and the BCMH analysis.** Both are human. But
   they come from two different projects with different habits, BCMH was written on a simplified version of each
   chorale and by one person, and nobody knows whether one was made with the other in view. So their agreement stands
   in for annotator agreement; it is not that quantity itself (a proxy, recorded as an assumption on open item OI-179
   in August, with a prediction that it overstates disagreement). This is the music the analysis is graded on.
3. **The Mozart piano sonatas: 51 movements with a DCML analysis and Dmitri Tymoczko's own analysis.** Two projects,
   independence unknown, classical piano music.
4. **The Beethoven piano sonatas: 21 movements with a BPS analysis and a DCML analysis.** Two projects, independence
   unknown, classical piano music.

(Dilemmadata, named in the record as holding 84 doubly analysed pieces, is not held as data; its paper says 70 of its
99 overlapping pieces are one analysis held in both of its sources, so at most 29 are two readings.)

## The alternatives

**A. Measure the ceiling on TAVERN only.** The chorale figures are read against two people's agreement on classical
piano variations, stated as measured on other music.
- *Towards the prime objective (maximum-precision inference):* gives the right quantity, two independent people,
  so it does not mix in differences between two projects' habits. But nothing is measured on the chorales, where the
  analysis is graded, so a remaining disagreement on the chorales is read against a figure from different music, whose
  difficulty and textures differ.
- *Towards the principles:* meets #21's "annotator agreement" in kind and #24 if the repertoire difference is declared.
  Rests on the converted files until the originals are compared (#19).
- *Cost:* the smallest of the three; one set of pairs.

**B. Measure the ceiling on the chorale pairs only.** The chorale figures are read against the agreement of the two
chorale analyses, stated as agreement between two projects with unknown independence.
- *Towards the prime objective:* measured on the right music. But it is the stand-in, not the quantity, and the record
  predicts it shows more disagreement than two people would: read as a ceiling, it would make the analysis look closer
  to the limit than it is, and so could lead to accepting errors that are the analysis's own. Nothing measured would
  show how large that effect is.
- *Towards the principles:* on the music #21 is about; but the August proxy premise says its validation is owed before
  it carries load (#17 (d)), and B has no route to that validation.
- *Cost:* one set of pairs, plus reading BCMH's own original files and aligning its simplified texture with the score
  (statement M-S35 proposes the plain rule: each label stays where it is written, and the coincidence of onsets is
  counted on all 100 chorales first).

**C. Measure all three kinds, each in a fixed role, none standing in for another (proposed).** (1) The chorale pairs
give the chorales' ceiling, stated as in B. (2) TAVERN gives true agreement of two people on classical piano music,
published as its own figure. (3) The Mozart and Beethoven sonata pairs, two projects each on classical piano music, are
measured the same way; set beside TAVERN, they show by how much agreement between two projects falls short of
agreement between two people on that kind of music. That shortfall is published to help read the chorale figure; it
is never subtracted from or added to it.
- *Towards the prime objective:* the only alternative that measures the size of the stand-in's distortion at all, so a
  remaining disagreement on the chorales can be read with some measured sense of how much of the chorale ceiling is
  project difference rather than human latitude. Its limit, stated plainly: the sonatas are different pieces from the
  variations, and both differ from the chorales, so this brackets the effect; it does not validate the chorale figure.
- *Towards the principles:* keeps every figure as what it is (#24 with each pair's conditions on its face, statement
  M-S37); gives the proxy premise the one measured input the record can supply; works towards #21 on both music and
  quantity.
- *Cost:* the largest: four sets of pairs instead of one, each with its own provenance and reading to pin before it is
  graded (each annotation read from its original where the project holds it, statement M-S9 (e), otherwise from *When in
  Rome*'s copy; whether DCML's and BPS's originals are held here was not checked for this surface).

## What stays the same whichever is chosen

Statements M-S31 to M-S33 and M-S35 to M-S39 of chapter 4 hold under all three: the ceiling is measured by the same
rules that grade the analysis; both annotations must be human with their origin recorded; no passage is left out for
looking wrong (the ruling of 10:40 today), and a known error is corrected only in our copy of the file, case by case
(10:41); every figure carries its interval and its pair's conditions; a remaining disagreement inside the ceiling is
called "not distinguishable from human disagreement", never "irreducible". The chapter also proposes amended wordings of
two ratified statements (how RomanText's `||` mark and its pivot chords are read); they do not depend on this choice and
come to the chapter's ratification.

*Provenance:* the census `records/cowork/measurement_design_ch4/census_dual_annotations_2026_12_11_summary.txt`; the
headers of one folder of each kind, read at the local *When in Rome* clone `aa7539f1cf`; the TAVERN paper p. 731 and the
Dilemmadata paper §2.3, read at the PDFs; OI-179's detail file, notes of 2026-08-12.
