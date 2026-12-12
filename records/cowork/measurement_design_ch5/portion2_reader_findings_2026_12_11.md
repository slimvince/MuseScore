# The fresh reader's findings on chapter 5's second portion, 2026-12-11

> Written by the Cowork session started 18:14 on 2026-12-11 (`claude-opus-5-5`). The report below is the fresh reader's
> (a subagent given only the artifact, the statements it cites and the sources), set down as it returned it. It is
> model output and untrusted until each finding is checked at its object. Where the findings stand: §C5.18 of
> `cowork_derived_specification_measurement_design_2026_12_09.md` (finding 2 answered; the others not yet).

---

**Findings, most serious first**

1. **M-S47 premise, OQ-M13, (a), (b), (e), (h): the L3 statements already settle which instant a phrase end is, and the "constant offset" claim is wrong.**
   - *What the L3 text says.*
     - L3-S11 (lines 514–517): at an elision, the arrival span belongs to the phrase it opens.
     - L3-S10's falsifier (lines 505–506) forbids an arrival after the phrase end.
     - Together these allow the closing phrase's end to be only the unit's end edge, which is the arrival instant. The "onset of the last moment" reading would put the arrival after the phrase end.
     - L3-S8 (lines 380–381) makes "both span edges" candidate phrase ends. A start edge can be a phrase end only if phrase ends are unit boundaries.
     - So the phrase end is the end edge of the phrase unit. OQ-M13 is answerable from L3 now; it is not an open point for L3.
   - *Consequences.*
     - The premise ("L3's phrase end names the same instant as the DCML `}`") fails for every phrase end that is not elided. DCML puts `}` at the ultima's onset (DCML reference line 688). Exemplar 1 (L3-S10, lines 491–494) has `}` one bar after `V|HC`.
     - The offset is the time from `}` to the end of the unit. That varies from case to case, so "a constant offset of convention" (line 3455) is false. The exact and one-beat values would mostly measure this convention, not the analysis.
     - The (h) elision counts are biased: elided ends coincide, plain ends do not.
     - The edge rule in (a) becomes one-sided: the analysis's final phrase end falls on the piece's last moment and is dropped, while the DCML final `}` at the last chord's onset is counted.
     - The RomanText rule in (b) ("an analysis phrase end at the onset of the last chord before it") never fits, because the analysis's end sits at the `||` itself.
   - *Fix:* answer OQ-M13 from L3-S8, L3-S10 and L3-S11 and delete "constant". Then choose, as an explicit question to the user, what is graded against `}`. Options: the start of the L2 span sounding at the phrase end (the arrival, where one is published); or the analysis's phrase end against the DCML phrase's extent (up to the next `{`). Re-derive (a), (b) and (h) under that choice.

2. **M-S49 (c) is factually wrong for Illescas.** "In every declared vocabulary the perfect/imperfect split needs the degree of the highest sounding pitch … View (i) publishes no split."
   - The L3 file, Illescas table (lines 832–833): "inversion and melody play no part, so every type is computable in view (i)".
   - R1 (line 776): Illescas's *Perfect authentic* needs neither root position nor 1̂, and his *Imperfect* is vii°→I.
   - *Fix:* restrict the sentence to Caplin and to Aldwell, Schachter and Cadwallader. State that Illescas's split is a chord distinction, computable in view (i), and not comparable with DCML's PAC/IAC split; so for Illescas the merged share is the meaningful one, for that different reason.

3. **M-S50 and M-S51 (d): the TAVERN `Form:` lines (and `||`) are probably phrase marks written by the converter, not sections written by the annotators.**
   - M-S32 (b), lines 1708–1711: only *When in Rome*'s conversions of TAVERN are held, headed "Automated conversion"; OQ-M7 requires comparing them with the originals before any figure carries load. M-S51 (d) does not mention this.
   - TAVERN paper, printed p. 731: "Each file in the dataset represents one phrase."
   - The census has 2,298 `Form:` lines in 58 `Variations_and_Grounds` files, about 40 per file. The texts listed in §C5.13 are "Theme a", "Variation 1 b".
   - So agreement on `Form:` may measure the converter or the phrase split, and may repeat the `||` agreement. The 2,298 lines are 71 % of M-S50's ground truth (3,252).
   - *Fix:* check the converted files against the TAVERN originals' file structure. If the lines come from the phrase files, read them as phrase marks (M-S47) and leave them out of M-S50 and out of the section ceiling. At minimum, attach M-S32 (b) and OQ-M7 to M-S51 (d).

4. **M-S51 (d) does not apply M-S34's ruled roles C (1) and C (3).**
   - C (1), the chorales: BCMH writes no `||` (per §C5.13). So `Early_Choral`, which holds 2,366 of the 4,758 `||`, has no chorale ceiling. M-S34's falsifier forbids reading a chorale figure against the TAVERN ceiling.
   - C (3), the sonata pairs (M-S32 (d) 3 and 4): `Piano_Sonatas` holds 599 `Form:` lines in 120 files and 18 `||`. Whether those pairs can give a between-tradition figure for sections or phrases is not addressed.
   - *Fix:* state per role what exists. The chorale `||` values carry M-S10's declared bound. Say whether C (3) applies, with census evidence.

5. **M-S48 (d): the second class mixes cases the standard itself prescribes with repetitions of a cadential schema.**
   - When the ultima is suspended, the label marks its completion while `}` marks the structural position (DCML reference lines 739–741; MD5-Q3-C62, "on beat 1"). Those labels land in the "other" class, with `}` earlier.
   - A prolonged dominant (exemplar 1 bars 11–12, L3-S10) has `}` later.
   - The census has 1,465 earlier and 456 later, with medians of 1 to 4 quarter notes in most corpora. Most of the class may be these cases, not schema repetitions.
   - *Fix:* split the class by distance to the nearest `}` (for example, within the same harmony or within one bar against farther), or say plainly that it is mixed. Drop the implication that its misses are mainly pattern evidence.

6. **M-S48 (a): what counts as the analysis's cadence is not pinned.**
   - L3-S10 publishes an arrival "when that span completes a cadential progression". The statements read do not define that criterion.
   - L3-S18 and R2 publish "none of this vocabulary's types" per vocabulary.
   - Two mismatches are possible:
     - An arrival that every vocabulary types as "none" (for example V4/2→I6 under Aldwell, Schachter and Cadwallader, line 827) still counts as a cadence's place.
     - A vocabulary type at a phrase end with no arrival (Illescas's subdominant half cadence, I→IV) has a type but no place.
   - *Fix:* define the analysis's cadence for M-S48 as "arrival published" and publish counts of both mismatches. Or put the definition to L3 as an open question.

7. **M-S47 (f) and M-S48 (c): unclear which pieces enter precision; beginnings against backslash-only corpora undefined.**
   - Corpus level or file level? In the census, `bach_solo` has cadence labels in only 32 of 68 files (192 labels against 400 `}`). Also: `chopin_mazurkas` 50 of 55, `bartok_bagatelles` 11 of 14, `rachmaninoff_piano` 20 of 22, `poulenc` 2 of 3, `corelli` 148 of 149, `grieg_lyric_pieces` 65 of 66.
   - Read at corpus level, the analysis's arrivals in unlabelled files become false positives.
   - Phrase beginnings against the 9 backslash-only corpora (4,429 rows), which have no beginning mark, are not excluded.
   - *When in Rome* files with no `||` (1,104 of 1,663) or no `Form:` line: not said whether they enter the resampling units, the per-bar companion or the coverage count (convention 5).
   - *Fix:* define entry at file level for each value, and exclude beginnings where only the backslash mark is written.

8. **M-S47 (b) and (c): a RomanText `||` hit has no defined value to go into.** (c) grades ends and beginnings apart, but a `||` is matched by "an end or a beginning, whichever is nearer". There is also no tie rule.
   - *Fix:* publish a separate "RomanText boundary recall", and state the tie rule.

9. **M-S49 (d): declining is graded by half of convention 4, and convention 6 is left out.**
   - Convention 4 has two treatments (gate_and_preset_policy.md lines 208–218): on the root axis a decline is a disagreement; on the key axis it is left out of the denominator with its duration published. M-S49 takes the root form without saying why the type is root-like.
   - Convention 6 (lines 234–242; M-S17's second sentence) asks for accuracy over the cases answered. It is not addressed.
   - Many "type not computable" values are limits of a vocabulary, not declines by the analysis: R3 (inverted V→I under Aldwell, Schachter and Cadwallader), R4 (view (i)), R5 (evaded).
   - *Fix:* beside the share, publish the type share over pairs where a type was computed, and the not-computable counts by reason.

10. **M-S47 and M-S50 against M-S10 and M-S15.** For the TAVERN pieces held with two annotators' files (and any other piece with two annotations), nothing says which annotation is named in advance (M-S10; M-S33 (a) "named in advance per pair"). Nor does it say whether acceptable crediting (M-S15 (b), (c)) applies to positions. The defense only says what M-S15 does not credit.
    - *Fix:* state both.

11. **Cases the rules leave undefined:**
    - 27 cadence labels with an empty time column (census `cad_no_qb`) cannot be placed, yet (b) takes "every DCML cadence label". Phrase-mark rows with no time value are the same case. *Fix:* leave them out and count them, as M-S16 (d) does for unreadable labels.
    - RomanText's repeat shorthand `m3-4 = m1-2` (format paper p. 5): do copied measures carry `||` and `Form:`?
    - A `||` next to `NC`, or with no chord on one side.
    - Written repeats: say that M-S9 (c) and M-S11's premise govern.
    - M-S50 (c): "nearest first" is undefined when the ground-truth position is a whole measure.
    - M-S50 (c): "the level at which each match falls" is ambiguous, because an outer section's boundary is a boundary at every inner level (L3-S22).
    - M-S50 (a): "first measure" against an anacrusis (`m0`), and its wider exclusion than M-S47 (a)'s "first moment".

12. **§C5.13 claims the named census does not establish:**
    - "BCMH's 100 files write no `||`": the *When in Rome* census script and TSV have no per-source split.
    - "all 70 ABC movements": the census counts rows, not files. This is Academia's MD5-Q3-C69 and should be marked [relayed].
    - "`Form:` lines in both files" for the 27 pairs: inferred from 58 of 58 `Variations_and_Grounds` files having one. True, but say so.
    - The census TSVs carry no clone commit (#16). M-S32 records the clone at `aa7539f1cf`, while §0 names `1c61fe41…`. That is a candidate cause of the "not traced" 3,252 against 3,262 difference.
    - MD5-Q2-C74 (75 files, 557 with `||`) differs from the census's 73 and 559 and is not mentioned.

13. **No documentation-versus-algorithm statement for this portion.** The chapter banner's paragraph covers the first portion only.
    - M-S49 (e) option 1 changes what L3 publishes.
    - M-S51 (b), through the widening, bears on which L2 weights are adopted.
    - M-S51 (a) applies M-S19's split by work to L3's fit, which L3-S14 states as "held out by piece". M-S19 (a) covers that, but it should be declared, as M-S19 (d) does for L2.
    - Nothing else changes L2 or L3.
    - *Fix:* add a paragraph to §C5.13 separating the two.

14. **M-S49 (e): readings stated as fact.**
    - Option 2 says Illescas's *Subdominant half cadence* "meets none" of DCML's types. But DCML's DC is "Ultima not a tonic chord" (reference line 726), which literally covers an arrival on IV.
    - Option 1 says the DCML reference meets "the condition OQ-L3-2 sets". That condition (L3 lines 1653–1655) is stated for the two carried candidates only, so extending it to DCML is a reading.
    - DCML defines PAC and IAC by the "upper voice". L3 reads that only as the highest sounding pitch (view (ii), *not yet validated*), and EC ("groups forward") is not computable, like R5. Option 1 therefore does not remove the dependence on view (ii); the defense of "Proposed: 1" should say so.

15. **Minor wording and overstatement:**
    - M-S47 (a) says "the Essen-based studies"; MD5-Q3-C6 is one study.
    - M-S47 Defense: Hernandez-Olivan and Beltran grade structure boundaries, not phrase boundaries; C22 is popular-music sections.
    - M-S49 Defense says "for sparsity" for C30; only C26 gives that reason.
    - M-S48 premise uses "acceptable values"; the defined term is "acceptable share" (M-S15).
    - M-S51 (a) says section weights are fitted on phrase boundaries citing L3-S14; that statement covers the phrase model only (section boundaries per OQ-L3-11).
    - M-S50 "one bar" means the adjacent measure, which differs from M-S47's one-bar distance.
    - §C5.16 item 2 says the detector's types were "named after DCML's"; that is a reading.
    - Head banner says "DERIVED and NOT RATIFIED", while §C5.13 says "NOT CHECKED" as well. This is consistent, just terser.

**Confirmed**
- **DCML census (recomputed sums):** 40 folders and 1,308 files; 28 corpora with cadence labels; 9,662 labels in 921 files; 89 without a chord; 7,714 + 1,465 + 456 + 27 = 9,662. Phrase marks: 11,613 `}`, 11,493 `{`, 2,895 `}{`, in 31 corpora; `jc_bach_sonatas` 3 backslash rows; 9 corpora with 4,429 backslash rows. 12 corpora without cadence labels. 205 HC-suffix labels, only in `couperin_concerts`. These match MD5-Q2-C23, C65 and MD5-Q3-C69 (8,718 + 2,895 and 8,598 + 2,895).
- ***When in Rome* census:** 4,758 `||`, 559 files, 3,278 / 1,383 / 92 / 5; 3,252 `Form:` lines in 338 files; 73 `Note:` lines; 27 of 27 pairs.
- **DCML reference:** lines 683–693, 697–699, 717–731, 739–743 and 745–752; all quotations exact; no section mark. Tutorial line 60 quotation exact.
- **Sources:** RomanText paper p. 5, all three quotations. Rodríguez-López printed p. 54. Hernandez-Olivan and Beltran p. 6.
- **Conventions:** lines 208–218 as cited; §C5.16 item 3's reading of convention 10.
- **Today's tool:** `compare_l6_oracle.py` lines 7–14, 21–27, 46–63, 88–116 and 304–308 as described. `compare_progressions_oracle.py` was not available to me, so not confirmed.
- **L3 citations correct** (apart from findings 1, 2 and 6): L3-S8, S10, S11, S12, S13, S15, S16, S17 with its tables and R1–R6, S18, S19, S20, S22, S24, OQ-L3-12.
- **Ratified statements correctly cited:** M-S28 (b), (d), (e); M-S26 (d); M-S19 (a); M-S46 (c)'s "permitted, not required"; M-S34 C.
- **Academia claim IDs checked against their rows:** Q3 C1, C6–C8, C10, C11, C14, C21–C24, C27, C30, C31, C32, C47, C51, C60, C62, C65, C67–C69, C71, C74, C76–C78. Q2 C1, C5, C6, C9–C15, C25–C31, C33, C36, C37, C40, C62, C65, C70, C75.
