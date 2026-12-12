# Answers to the second fresh reader's findings on chapter 5's second portion, 2026-12-11

> Written by the Cowork session started 19:01 on 2026-12-11 (`claude-opus-5-5`), on `records/cowork/progress.md`
> ("Next", item 1). The findings stand word for word in `portion2_second_reader_findings_2026_12_11.md` beside this
> file. Each answer names the object it was checked at; the corrections stand in §C5.13 to §C5.18 of
> `cowork_derived_specification_measurement_design_2026_12_09.md`, rewritten in place (the text has never been in git).

1. **Upheld.** Read: the L3 specification's terms table (lines 57 and 70: a slice is the half-open stretch between
   consecutive change points; a phrase end is *"the last moment of a phrase as L3 decides it, given as a position in the
   record (a change point or span edge)"*), §1 item 2 (lines 119 to 123), L3-S8 (lines 378 to 382), L3-S10 with its
   defense and falsifier (lines 479 to 508), L3-S11 (lines 514 to 535). At an elision the closing phrase's unit ends at
   the elided position (L3-S11 gives the arrival span to the next phrase), so under the onset reading its last slice
   begins earlier, the arrival lies after the phrase end (L3-S10's falsifier) and the span sounding in that slice is
   the one before the arrival. The earlier claim that the two readings give one instant at an elision was wrong. The
   reader's claim that only the end reading gives L3-S11's position holds, but the end reading is not free either: for
   exemplar 1 (bars 11 and 12) the arrival must be the start of the span sounding in the slice that ends at the phrase
   end, which at an elision is the span before the arrival, so L3-S11 stands there as its own rule; and L3-S10's
   defense sentence that exemplar 3's arrival and phrase end *"coincide"* becomes wrong. So neither reading agrees with
   all of L3 as written, and either answer is an L3 act. M-S47's premise rewritten (both readings and what each
   needs), §C5.13's paragraph on documentation and algorithm given a fourth point, OQ-M13 rewritten.
2. **Upheld.** Read: both K025 files whole; the census row for `Variations_and_Grounds` (2,206 `||`, 2,205 ending a
   measure line; 2,298 `Form:` lines in 58 files); the TAVERN paper, printed pp. 730 and 731 (1,060 phrases; the third
   annotator sided with one interpretation; the adjudicated version joined with the note data); the format paper, p. 5
   (*"numbered variations in variations form ('Variation N')"* among the `Form:` examples); MD5-Q3-C45's row. The two
   files agree on all 24 `Form:` lines and 23 `||`; the last block (m138 to m144) has none. §C5.13's TAVERN paragraph
   corrected; M-S47 (b): the exact and one-beat values against the conversion's barline `||` not read as the
   annotators' placing until OQ-M7; M-S50 (f): the first `Form:` line naming the theme or a variation read as a section
   beginning, the others as phrases [reading, listed for ratification]. MD5-Q3-C45 is recorded as not borne out by the
   held conversion of K025 (one shared division), not as contradicted: the paper says the published version is
   adjudicated. Whether a block's last chord at beat 2.5 is the next phrase's upbeat is a reading.
3. **Upheld.** Read: `docs/rules/gate_and_preset_policy.md` lines 208 to 218 and 234 to 242. Convention 4's ground is
   stated for both axes; no type-specific reason was found. M-S49 (d) now says the root axis's form for the headline is
   a reading listed for ratification, and that the key axis's form is published beside it in any case.
4. **Upheld.** The status lines of M-S47 to M-S51.
5. **Upheld.** Read: M-S10 (lines 457 to 464), M-S15 (a) to (c) (lines 741 to 752), M-S33 (a) (lines 1776 to 1783).
   M-S47 (c): `analysis.txt` named here as M-S33 (a) requires, `analysis_B.txt` graded on its own (M-S15 (c)); for the
   sonatas held in DCML and RomanText, each file is the named one for the value its marks enter; BPS not read by M-S47.
   The ungrounded sentence on M-S15 (a) is replaced: the acceptable share, defined over moments, is not extended to
   positions here [reading].
6. **Upheld.** Read: MD5-Q2-C74 and MD5-Q3-C74 and C32 at their rows; the clone's `HEAD`, `aa7539f1cf` (git object
   query). Q3-C74 at `1c61fe41…` equals the census's `||` counts, so the commit does not explain Q2-C74's 557, 75 and
   1,662, which counted `||` with a space on each side; the commit stays a candidate cause of the `Form:` difference
   only [reading].
7. **Upheld.** M-S47 (c) (entry per file, values pooled over a corpus's entering files), (f) and (h); M-S48's heading
   aligned.
8. **Upheld.** M-S47 (a): *"at the piece's start instant or its end instant"*, with what the onset reading does at the
   last phrase end.
9. **Upheld, all four points.** L3 specification line 842 (Illescas's subdominant half cadence closes on II, IV, iv, VI
   or vi) in M-S49 (e) 2; MD5-Q3-C22's row (*"mostly popular music"*) in M-S47's defense; L3 lines 781 to 790 (R3 to
   R5) now [checked] in M-S49 (d); M-S50 (c): a measure taken as half-open, so a boundary on a barline lies in the
   measure that begins there [reading].

**Also done, under the user's rule of 2026-11-27 (an unlanded file is rewritten in place):** the former wordings kept
in §C5.13 to §C5.18 by the two earlier sessions are removed; the findings records and the first answers record hold
what was corrected. §C5.18 is rewritten as a short account of both checks.

**Still owed before any figure rests on these statements** (unchanged, for a Claude Code census run): the `||` and
`Form:` positions of all 27 TAVERN pairs compared between the two files, with the two classes of `Form:` line counted;
`||` per source in `Early_Choral` (BCMH apart); the census stamped with the clone's commit; the `Tests` folder left out.
