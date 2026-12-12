# Answers to the fresh reader's findings on chapter 5's second portion, 2026-12-11

> Written by the Cowork session started 18:44 on 2026-12-11 (`claude-opus-5-5`), on `records/cowork/progress.md`
> ("Next", item 1). The findings stand word for word in `portion2_reader_findings_2026_12_11.md` beside this file. Each
> answer names the object it was checked at; the corrections stand in §C5.13 to §C5.18 of
> `cowork_derived_specification_measurement_design_2026_12_09.md`, former wordings kept. Finding 2 was answered by the
> session started 18:14.

1. **Partly upheld.** Read: the L3 specification's terms table (line 70: a phrase end is *"the last moment of a phrase
   as L3 decides it, given as a position in the record (a change point or span edge)"*), §1 item 2 (lines 119 to 123),
   L3-S8 (lines 378 to 382), L3-S10 with its defense (lines 479 to 508), L3-S11 (lines 514 to 535); the DCML reference,
   lines 683 to 699 and 739 to 741. *Upheld:* "constant" was wrong; under the end-of-moment reading the offset from `}`
   varies case to case, and the consequences for M-S47 (a), (b), (h) follow. *Not upheld:* that L3 already fixes the
   instant as the unit's end. L3-S10's defense reads exemplar 3's non-elided `V|HC}` (half note under a fermata, then a
   rest) as arrival and phrase end *"coincide"*, and §1 item 2 says exemplar 3 *"writes both on one chord"*; the span
   sounding at the last moment starts at or before that moment's onset, so outside an elision only the onset reading
   allows the coincidence. L3-S8's *"both span edges"* fits neither reading at both edges. At an elision both readings
   give the same instant. So the question stays open, as OQ-M13, for the user; it changes no L3 decision, only which
   instant names the phrase end [reading]. A further point found here: even at the onset, the last moment may begin
   after the last harmony begins, while `}` stands on a label; the signed offsets show it.
3. **Upheld and widened.** Read: both files of `Variations_and_Grounds/Mozart,_Wolfgang_Amadeus/_/K025` (all of
   `analysis.txt`, lines 1 to 40 of `analysis_B.txt`) and `remote.json`; the TAVERN paper, printed pp. 730 and 731. Every
   `Form:` line opens a block ending in `||`; both encoders' files carry the same `Form:` lines and `||` at the same
   measures in the part read, chords differing; headers *"Automated conversion and checks by Mark Gotham"*; *"Each file in
   the dataset represents one phrase"*. So TAVERN agreement on these marks is one division read twice, not annotator
   agreement; M-S50 leaves the TAVERN conversions out, M-S51 (d) claims no TAVERN ceiling. One pair read: the other 26
   pairs are to be counted before any figure rests on this. The converter's code was not read.
4. **Upheld.** M-S34 C (1) to (3) read (spec lines 1814 to 1831). M-S51 (d) now states each role: none gives a measured
   ceiling; all values carry M-S10's declared bound; OQ-M15 widened.
5. **Upheld.** DCML reference lines 739 to 741; census columns `cad_close_earlier` and `cad_close_later`. M-S48 (d)'s
   second class published as mixed, with distances; the pattern-evidence implication dropped.
6. **Upheld.** M-S48 (a): the analysis's cadence defined as a published arrival; the two mismatches counted.
7. **Upheld.** Census TSVs read (`files_with_cadence`: 32 of 68 for `bach_solo`, 50 of 55 for `chopin_mazurkas`).
   M-S47 (c) and M-S48 (c): entry file by file; beginnings not graded where only the backslash is written; left-out files
   counted.
8. **Upheld.** M-S47 (b): *RomanText boundary recall*, published apart, with a tie rule.
9. **Upheld.** `docs/rules/gate_and_preset_policy.md` lines 208 to 218 and 234 to 242. M-S49 (d): the root axis's form
   stated with its ground; convention 6's share over computed pairs and counts by reason added. That L3-S17's rules R3 to
   R5 are the limits named is relayed from the reader, not re-read.
10. **Upheld.** M-S47 (c): `analysis.txt` named in advance; positions graded strictly (DCML reference lines 683 to 699:
    no alternative phrase mark).
11. **Upheld.** M-S48 (b) and M-S47 (c): rows with no time value left out and counted; repeats pinned per corpus;
    a `||` with no chord on one side; M-S50 (a) and (c): first measure, distance, ties and level defined.
12. **Upheld.** §C5.13: the ABC's 70 files relayed (MD5-Q3-C69); `Form:` in both TAVERN files inferred and read in one
    pair; BCMH's `||` not established (the census has no split by source); MD5-Q2-C74's 557, 75 and 1,662 (read at its
    row) stated beside the census's 559, 73 and 1,663; the census unstamped, `aa7539f1cf` against `1c61fe41…` a
    candidate cause; the census's `Tests` folder (2 files) noted.
13. **Upheld.** A paragraph in §C5.13.
14. **Upheld.** DCML reference lines 724 and 726; L3 specification lines 1653 to 1655. M-S49 (e) corrected.
15. **Upheld** for each point but the banner's, which the reader calls consistent.

**Owed before any figure rests on these statements, for a Claude Code census run:** the `||` and `Form:` positions of
all 27 TAVERN pairs compared between the two files; `||` per source in `Early_Choral` (BCMH's files apart); the census
stamped with the clone's commit; the `Tests` folder left out.
