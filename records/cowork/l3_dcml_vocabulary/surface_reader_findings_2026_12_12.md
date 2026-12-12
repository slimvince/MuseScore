# The fresh reader's findings on the draft DCML-vocabulary surface, 2026-12-12

> The draft: `ratification_surfaces/cowork_l3_dcml_cadence_vocabulary_surface_2026_12_12.md`, written by the Cowork
> session started 10:07 on 2026-12-12 (`claude-opus-5-5`). Checked by one fresh reader (a subagent given only the
> draft, its sources at the lines cited, and `docs/rules/conventions.md` lines 296 to 358). Its findings are below word
> for word, then what the writing session verified and how it classes its own errors. **None is yet worked into the
> draft.** Sources as cited in the draft: the L3 file at blob `56c07cd70a…`; the measurement-design file at blob
> `139906b4…`; under `C:\s\ms-antigravity\academia_chat_2026-12-11\ch5-q2\sources\`, the reference
> `q2-dcml-standards-7b85a06-reference.rst` (SHA-256 prefix `e691e74d3f34b238`), the tutorial
> `q2-dcml-standards-7b85a06-first_phrase.rst` (`3e00498f4a6f693a`) and the Mozart paper
> `q2-hentschel-neuwirth-rohrmeier-2021-annotated-mozart-sonatas.pdf` (`1ed99baa4739868a`), read as text extracted with
> `pdftotext -layout` (the reader's line numbers for the paper are lines of that text).

## 1. The findings, word for word

Findings, most consequential first. Unless a finding says otherwise, line numbers refer to the source named in it.

1. **§1 "PAC and IAC on I (62) or i (7)", §2 (d) "an inverted tonic is a tonic chord [reading; the paper's Table 3: PAC and IAC on I and i]", §3 B "The reference itself departs from Caplin on IAC … admits an inverted tonic".** In DCML notation, `I` means root position and `I6` means first inversion (tutorial lines 98 and 108). Table 3 (paper lines 643–675) puts all 69 IACs on root-position I or i, while EC has 22 on `I6`. So the table cited does not support (d). In this corpus it is evidence that the annotators kept Caplin's root-position rule, which bears directly on question 1 and on §2 (i) ("a tonic chord … bass other than 1̂ is DCML: IAC"). It is not weighed anywhere. (d) therefore has a real alternative and is not a derivation with no choice left (conventions lines 308–316).

2. **§3, recommendation A: "the annotator … has chosen among the six by the reference's table. A reproduces that step from the same facts."** The paper (lines 232–238) says the cadence labels were made "independently of, and without considering, the harmonic annotations". It also says informal harmonic analysis was "but one component", alongside "melodic, contrapuntal, and (hyper)metric information". The typology is "based on … Caplin, 2004" with "five labels" (lines 240–242). The premise of A's case towards the objective is not what the source says. The [reading] label does not cover a claim the source contradicts.

3. **§3 B: "Its only ground is the corpus paper's 'based on … Caplin, 2004'".** The word "only" goes too far. The paper also calls DC and EC "strategies for avoiding cadential closure" (lines 244–246), and the tutorial says "complete or attempted cadence" (line 60). The Table 3 evidence in finding 1 is a further ground.

4. **§1 "the whole definition of the six types as one table"; §1 item 1 "the reference never defines *authentic*"; §1 "What the sources leave open [checked: the three files]".** The reference outside lines 707–752 bears on this. Lines 255–257: "`I/V` has exactly the same meaning as `V` and, at the end of an authentic cadence should … be the preferred solution". So the source does state an authentic cadence that closes on a chord that is V in the local key. Under §2 (e)/(f) and the §5 table, that chord is typed HC. Lines 60 and 665: the reference writes an empty-fifth tonic as `I(-3)`. The "[checked]" covers only the cadence section.

5. **§5 (2): "These types cover every chord at an arrival, so *none of this vocabulary's types* (R2) does not occur"; §6: "zero by construction".** This is false as written, because tonic chord and V are defined by "a major or a minor third":
   - A chord whose root is 5̂ and that has no third (`V(-3)`, reference line 60) is not V, not the minor-third case, and is excluded from DC ("nor a chord whose root is 5̂"). It is left untyped.
   - A chord whose root is 1̂ and that has no third (`I(-3)`) goes to DC.

   This holds if L2 can publish a chord without a third. The surface does not establish whether it can.

6. **§3 case: "ii6 → I where the bass does not move from scale degree 4".** ii6's bass is scale degree 4. ii6 → I in root position moves the bass 4 → 1, which is PC under §5, not an example of question 1's case. The sentence contradicts itself.

7. **§3 A/B and the recommendation: "#6: a second cadence test" / "keeps one cadence test (#6)".** All three declared vocabularies already define their types by penultimate → arrival (L3 lines 809–848). Under the surface's argument they would all be "second cadence tests", so the #6 argument does not separate A from B.

8. **§4 C ("Listed for completeness") and D ("excluded … not offered as a choice").** Neither is weighed on the three grounds, as conventions lines 317–326 require for all alternatives. D's exclusion ("empties a type the ruling … declares") is no stronger than the treatment of EC, which is also always not computable. The paper (lines 251–252) and the tutorial (line 80) both discount PC. So D is a real alternative.

9. **Question 1, completeness.** One alternative is missing: count first, in the held DCML corpora that carry both harmony and cadence labels, how often PAC/IAC/DC stand after a chord that is not a dominant. A's own "Against" says "How often … is not known", principle #5 applies, and the recommendation defers this to a later measurement.

10. **§4 B: "a cadence on any other chord stays DC".** By the §5 table, a chord whose root is 5̂ over 1̂ in the bass after 4̂ in the bass is HC, not DC. §1 item 2 also leaves this case out of "PC's words fit".

11. **§1 item 1: "Except for PC, every type is defined by the final chord alone".** This is false for EC ("cut off from the previous progression and groups forward"). PAC and IAC are defined by bass and upper voice, not by the chord.

12. **§2 (a) and the whole surface.** L3-S18 (L3 lines 856–872), the "no cadence" statement at phrase ends, is never cited, although "many phrases end without a cadence" is attributed to L3-S10 alone.

13. **§2 (j).** That R5 reaches DCML's EC is a reading (M-S49 (e), measurement-design line 3734, labels it [reading]). The surface states it unlabeled. §5 (2)'s closing sentence names only two readings; the definitions of tonic chord and V, minor v as not computable, applied chords, and "upper voice" read as the highest sounding pitch are written into the L3 block with no [reading] mark. The L3 file's own practice marks such readings (lines 803 and 836).

14. **§5 (2): "documentation version 2.3.0", "commit `7b85a06b…`".** Neither staged file carries a version number. The file names give only `7b85a06`, so the eighth digit and the version cannot be checked against the named sources.

15. **§0: "M-S49 (e), lines 3719 to 3735".** Way 3 itself is at line 3744, outside that range.

16. **§1: "by the standard's own authors".** No source read establishes the paper's authors as the standard's authors.

17. **Not checked by the surface.** The paper points readers to "the README file" for more on the typology (line 254). A file `q2-mozart_piano_sonatas-v1.0-cadences-README.md` sits in the same sources folder and was not consulted. I did not read it either.

18. **Wording.**
   - Unexplained project terms: "mass" (§5 intro, a non-musical word, unqualified), "way 3" (§6), "staleness fix", "the standing file's section 3", "OQ-L3-2's two carried candidates", "L2-S14", and "OQ-L3-5" at its first use in §2 (j).
   - §3 A: "no option changes the inference itself" is an absolute, labeled [reading], that empties the ground towards the objective.
   - No British spellings found.

**Sections and checks with no finding:**
- Correct: the quotations of the reference table, its note and lines 739–752; the tutorial lines 26–27, 60, 80 and 96; the paper's §3.3 quotations and page; the Table 3 counts and page; the §5 (1) quotation of L3 lines 718–721; L3-S10, S16 and S17 line numbers; lines 702/704 for (g); the Caplin "V6 → I is none" claim (lines 809–820); M-S48 (a) lines 3638–3641.
- Coherent, read word for word: IAC's words are exactly the complement of PAC's; DC's words cover V; every PC case overlaps PAC/IAC or DC.
- The §5 table matches recommendations A and B and §2, apart from findings 5 and 10.

## 2. What the writing session verified, and what it did

- **Findings 1, 2 and 4 confirmed at the sources** [checked]: the tutorial's triad table (lines 105 to 115) writes root position with no figure, so Table 3's `I` and `i` are root position and its 69 IACs all end on a root-position tonic (the paper, p. 75); the paper's §3.3 (p. 70) says the cadence labels *"were prepared by the second author independently of, and without considering, the harmonic annotations"*, with *"melodic, contrapuntal, and (hyper)metric information"*; the reference, lines 255 to 257, says `I/V` *"at the end of an authentic cadence should … be the preferred solution"*.
- **Finding 17:** the README was read by the writing session before the draft was written (its lines 1 to 15): it names the five labels and says a label marks the cadence's end, at the resolution of a suspension; it gives no further definition of the types. The draft did not record that it was read.
- **The rest are not yet verified** by the writing session and go to the session that reworks the draft.
- **What follows for the rework** [reading]: question 1 gains at least two real alternatives (Caplin's root-position rule as the paper's corpus shows it; count first in the held DCML corpora, #5), and loses the premise of A's case; a new question arises where the reference's `I/V` meets R6 (degrees read in the arrival span's key as L2 decides it), since under R6 the close the reference calls authentic would be typed HC; §2 (d) becomes a question; question 2's C and D are weighed in full.

## 3. The writing session's errors, classed

1. Read DCML's `I` as "a tonic chord in any position" against the tutorial's own definition, and cited Table 3 for it — **a defined term glossed** (a degradation tell).
2. Labeled [checked] the claims that the reference gives *"the whole definition"* and *"never defines authentic"*, having read only its cadence section — **an assertion about something not examined** (a degradation tell).
3. Stated a premise of question 1's recommendation (the annotator types by the table) that the paper it had open contradicts — a misreading of a source, from not reading §3.3's opening sentences.
4. Wrote an example (ii6 → I) that contradicts its own case — a slip.
5. Wrote *"only ground"* — an absolute wider than what established it.

Two of the seven tells of the ruling of 2026-08-15 have appeared (errors 1 and 2), so the session hands over at this stop.
