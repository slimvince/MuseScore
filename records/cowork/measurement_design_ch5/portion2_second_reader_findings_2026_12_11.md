# The second fresh reader's findings on the corrections to chapter 5's second portion, 2026-12-11

> Written by the Cowork session started 18:44 on 2026-12-11 (`claude-opus-5-5`). The report below is the second fresh
> reader's (a subagent given only §C5.13 to §C5.18 as corrected, the first reader's findings, the answers file and the
> sources, reading by the Read tool only), set down as it returned it. It is model output and untrusted until each
> finding is checked at its object. None is answered yet; where they stand: §C5.18 of
> `cowork_derived_specification_measurement_design_2026_12_09.md`. Line numbers in it refer to the specification file
> as landed at blob `f348a73243…`.

---

**Second-reader check of the corrections in §C5.13 to §C5.18**

I read the artifact from line 3310 to the end, both findings files, and every source at the line ranges or pages the corrections cite. I also read the whole of `analysis_B.txt`, not only lines 1 to 40, and both census TSVs. I did not re-read M-S10, M-S15, M-S16, M-S19 or OQ-L3-11.

## Findings, most serious first

**1. M-S47's premise and OQ-M13 do not answer the reader's main argument, and they overstate the case for the "onset" reading.**
- **What L3 says at an elision.** L3-S11 (lines 515–516) gives the arrival span to the phrase it opens. L3-S10's falsifier (line 505) forbids an arrival after the phrase end.
- **What that does to the onset reading.** Under the artifact's own reading, a "last moment" is a stretch between change points (false-negative path 2). The closing phrase's last moment is then the stretch *before* the arrival, so its onset is *earlier* than the arrival, and the falsifier fires at every elision. Only the end reading gives L3-S11's single position.
- **So three sentences are wrong or overstated:**
  - "At an elision the two readings give one instant" (lines 3524, 3779) is wrong.
  - "The coincidence is possible only if the phrase end is the onset" (3518) is overstated. It also needs the closing rest to lie outside the phrase.
  - "This is the reading L3's own text gives" (3514) is overstated. L3-S10's defense (lines 491–494) describes where the exemplars' *signs* stand ("The cadence label stands at the arrival … the phrase-end sign a bar later"), not which instant L3 publishes. And L3-S8 (379–381), with "a partition … whose boundaries are positions", leans towards the end reading.
- **The answers file never addresses the falsifier and the elision.** Finding 1 is therefore answered only in part.
- **"Changes no L3 decision" is not safe.** §C5.13 (3359–3361) and OQ-M13 (3780) say this. But choosing the onset needs an L3 rule for elided ends, which is at least an amendment to L3's text and possibly to what it publishes.
- **Fix:** state the conflict at elisions in the premise and in OQ-M13; drop "only if" and "the reading L3's own text gives"; put OQ-M13 as an L3 question; withdraw "Nothing else here bears on L2 or L3" until it is answered.

**2. TAVERN: M-S50 (f) and §C5.13 (3410–3420) go further than the evidence.**
- **"Not sections" (M-S50 (f), 3719) and "names a phrase, not a section" (3419) are too absolute.** The format paper (p. 5) lists "numbered variations in variations form ('Variation N')" as section labels. In K025, *Theme a* and each *Variation N a* also open a theme or a variation. *Fix:* say the lines mark phrase files, the first of each theme or variation also opening a section; then either keep those as section beginnings or leave them out and say so.
- **"Every `Form:` line opens a block … whose last line ends in `||`" (3412) is false for the last block.** *Variation 7 a2* (m138–m144) has no `||`, in both files.
- **The K025 check can be widened.** I read all of `analysis_B.txt`: the `Form:` lines and `||` match `analysis.txt` at every measure, while the chords differ (m2, m4, m10 …). "In the part read" can go for K025.
- **Not yet used, from the census:**
  - In `Variations_and_Grounds`, 2,205 of 2,206 `||` end a measure line. So TAVERN's `||` sit at barlines. M-S47's exact and one-beat values against them may measure where the conversion cut the phrases, not where the annotators placed them. Check this before reading those values.
  - 2,298 `Form:` lines is roughly twice the paper's 1,060 phrases (p. 731) plus the 4 other files. This is corroboration beyond one pair [reading].
  - Academia's MD5-Q3-C45 ("two independent phrase segmentations") is contradicted by the held conversion. Record that.

**3. M-S49 (d) answers finding 9 only in part.** The reason given for using the root axis's form ("a type share, like a root share, is raised by declining more often") applies equally to the key axis. Convention 4's ground at lines 212–215 covers both axes, which differ only in how they handle a decline. *Fix:* give a reason specific to the type, or say plainly that the choice is a reading.

**4. Stale status lines.** M-S47 to M-S51 still read "Derived; not checked; not ratified" (3512, 3594, 3680, 3730, 3771). The banner says they were checked by one fresh reader. Fix in place.

**5. M-S47 (c), "Which annotation", answers finding 10 only in part.**
- It names `analysis.txt` for TAVERN only. The Mozart and Beethoven sonatas are held in DCML and in RomanText, and Beethoven also in BPS. It does not say whether both annotations are graded, each for its own value, or which one M-S10 names.
- M-S33 (a) does not name `analysis.txt`; it only requires naming "per pair". So "as M-S33 (a) names" should read "named here, as M-S33 (a) requires".
- "M-S15 (a)'s contested moments do not apply to positions" is asserted with no ground given.

**6. §C5.13, the candidate cause of the count differences (3407–3408).** MD5-Q2-C74 and MD5-Q3-C74 were both counted at `1c61fe4`. Q3-C74 matches the census exactly (4,758 in 559 of 1,663), so the commit cannot explain 557 against 559. Q2-C74 counted `" || "` with spaces, over 1,662 files, so the counting method is the candidate there. The commit stays a candidate for the `Form:` difference only.

**7. Wording in M-S47 (c) and its neighbours.**
- "File by file, never over a corpus as a whole" reads as contradicting "per corpus" two sentences earlier. Say: entry is decided per file, and values are pooled over a corpus's entering files.
- (f) and (h) still say "corpora that write …". Align them with the file-level entry.

**8. M-S47 (a): "a position at the first or the last moment of the piece" is ambiguous.** Under the onset reading, the analysis's final phrase end *is* at the last moment and would be dropped, while the false-negative path assumes the final `}` is counted. *Fix:* "at the piece's start or end instant".

**9. Minor points.**
- M-S49 (e) 2: Illescas's subdominant half cadence closes on II, IV, iv, VI or vi (L3 line 842), not on IV alone.
- M-S47's defense: MD5-Q3-C22 is "mostly popular music".
- M-S49 (d): R3–R5 can now be marked [checked]. L3 lines 781–790 confirm they are the reasons a type is not computable.
- M-S50 (c): the distance of a boundary that falls on the barline itself is undefined.

## Confirmed

- **L3 quotations** are exact: the terms table (line 70), §1 item 2, L3-S8, L3-S10 with its defense, L3-S11, L3-S12, L3-S14, L3-S15, L3-S17's tables and R1–R6, L3-S18, and OQ-L3-2's answer.
- **M-S49 (c)'s correction on Illescas** is right (lines 832–833). So are the readings in M-S49 (e): Caplin's deceptive cadence on V–I6, and the condition at lines 1653–1655 being stated for the two carried candidates only.
- **DCML reference** lines 683–699, 717–731, 739–743 and 745–752 are quoted correctly, and they mark no section.
- **TAVERN paper:** "on their own", the third annotator's adjudication (p. 730), and "Each file in the dataset represents one phrase" (p. 731) are quoted correctly. Both K025 headers read "Automated conversion and checks by Mark Gotham".
- **Format paper, p. 5:** the `Form:`, `||` and `Note:` quotations and the repeat shorthand are correct.
- **Census figures:** 12 corpora with no cadence label; 32 of 68 (`bach_solo`); 50 of 55 (`chopin_mazurkas`); 1,465 / 456 / 27; 4,429 backslash rows; 27 pairs both writing `||`; the 2 files under `Tests`.
- **Conventions:** 4 (lines 208–218) and 6 (234–242) are cited correctly.
- **Academia's claims:** C6 is one study; C17 is about structure boundaries; C26's sparsity reason; C69's 964 ABC marks.
- **Algorithm changes:** nothing beyond the three declared points, apart from OQ-M13 in finding 1.
