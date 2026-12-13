# The sixth fresh reader's findings on chapter 5's third portion (the fifth correction), 2026-12-13

> Recorded word for word by the Cowork session started 08:58 on 2026-12-13 (`claude-opus-5-5`). The reader was a fresh
> subagent (`claude-opus-5-5`, Read tool only), given: the diff of the fifth correction
> (`portion3_fifth_correction_diff_2026_12_13.diff` beside this file, blob `04ab5e0a74…`, against the specification's
> blob `aaa1ea26d0…`); the fifth reader's findings file (blob `5c5804d329…`) and its answers file (blob
> `4198ea1dc4…`), both outside git and checked by `git hash-object` on the device; the specification at blob
> `61dde553cf…` at the passages §C5.24's paragraph *Whether a sixth reader is needed* lists (M-S52 whole, with the
> passages where the fifth correction derives a rule named by line: (a)'s rule for a label readable on some of its
> values only and its sentence on an edge of the counted duration at a no-harmony stretch's edge, (b)'s *Silent spans*,
> (c)'s exception, (d) (A), (e)'s establishment; M-S58 (h); M-S59 (b) and (c); OQ-M27; §C5.24's choices and its last
> paragraphs; §C5.19's paragraph *What the fifth reader's corrections changed*) and at the objects they cite (§0,
> M-S13, M-S16, M-S23, M-S24, M-S25, M-S30, M-S33, M-S38, M-S47, M-S51, M-S53, M-S54, given at approximate line numbers
> from `HEAD`, and any other cited statement it chose to locate); the L3 specification (blob `6b1d31e333…`) at L3-S4,
> L3-S5 (iii), L3-S30 and the head of L3-S31; the L2 specification (blob `508b4e0d5d…`) at §0 lines 45 to 65 and L2-S44
> with the rulings and notes beside it (lines 2022 to 2077); the L0/L1 specification (blob `b69421c1d6…`) at S-35
> (line 1019); the ten conventions (`docs/rules/gate_and_preset_policy.md`, blob `7442723431…`, lines 175 to 313);
> `FRAMEWORK.md` §8.7 (blob `7f10864529…`, lines 1021 to 1062). Every staged copy was checked equal to its blob. It was
> asked the five checks in the words of the headings of the fourth reader's report, *The five checks, in short* (that
> file, lines 162 to 191): each correction against its answer; the derived rules; additions beyond the answers;
> overstatement; change of algorithm. Two line ranges in the brief were wrong: §C5.24's last paragraphs were given as
> "about 5292 to 5365" (an estimate, not read; corrected to 5239 to 5310 by a message while the reader ran), and
> §C5.19's paragraph as 4063 to 4068 (the reader found it at 4070 to 4083). Its line numbers refer to the specification
> at blob `61dde553cf…`. The report follows, unedited (only the harness's two-space indentation of every line removed).

Line numbers are those of the specification as it now stands, unless another file is named. Anything marked "(my inference)" is my own reasoning and is not stated by a source.

Note on the brief: §C5.19's paragraph *What the fifth reader's corrections changed* stands at lines 4070 to 4083, not 4063 to 4068. I used the corrected range for §C5.24's last paragraphs (5239 to 5310).

## Findings, most serious first

**1. Under way (A), the new sentence about a chord at a no-harmony stretch's edges says it "shows on the chord axes only". That is too wide: an analysis that carries one chord through the stretch lacks both of the ground truth's boundaries in the values for all boundaries, and choice (4)'s cost does not name this.** Stands at a derived rule. This is the one departure from answer 1 that §C5.24 names.
- *Where:* M-S52 (d) (A), 4233 to 4235. Choice (4), 5114 to 5120. §C5.24, 5255 to 5258.
- *What is wrong:* (A) says: "at the stretch's edges, where no class is read on either side, a chord the analysis publishes there instead of a silent span shows on the chord axes only, by M-S16 (a)". Take a case (my inference). The annotation writes `I`, then `@none` over sounding music, then `I`. The analysis publishes I over the whole passage, with no boundary at the stretch's edges. The ground truth then has two boundaries (4220 to 4221) and the analysis has none. That is a difference in the boundary ratio and in the bar-count share for all boundaries. The bar-count share is a value that can stop a fit (M-S59 (b), 4780 to 4783). The sentence holds only where the analysis has a boundary at both edges. Choice (4)'s cost names only "the analysis's changes of harmony over sounding no-harmony music". The missing boundaries, where the analysis carries a chord through, are not named.
- *Suggested fix:* In (A), write that a chord the analysis publishes over the stretch shows on the chord axes (M-S16 (a)), and also in the values for all boundaries wherever the analysis has no boundary at an edge of the stretch. Add the same case to choice (4)'s cost under (A).

**2. Under way (A), a silent span's edge in the analysis's output removes the ground truth's change classes at the same position ("on either side"). So the analysis's output decides which ground-truth classes are graded. That is the reverse of M-S16 (d)'s asymmetry, and the text neither weighs it nor names it as a reading or a departure.** Stands at a derived rule.
- *Where:* (A), 4222 to 4226. (b), 4206 to 4207. Choice (4), 5117 to 5120. Compared with: M-S16 (b), (d) and its defense (801 to 802, 807 to 810, 819 to 822), and M-S25 (c) (1300 to 1301).
- *What is wrong:* (A) says: "at a boundary of the analysis at a silent span's edge ((b)), the five classes are not read, on either side". Take a case (my inference). The annotation carries `I` across a rest, then writes `V`. The analysis publishes I, then a silent span over the rest, then V, with the silent span ending where V begins. The ground truth's I to V boundary then loses its *root* class because of what the analysis published. Ratified M-S16 (d) is "asymmetric on purpose": an analysis output the measurement cannot map is a disagreement, "Without the asymmetry, an analysis could raise its figure by emitting labels the comparison cannot read". M-S25 (c) also counts an analysis augmented sixth against a ground-truth chord as a disagreement; it does not remove the ground truth's value. The sentence on what (A) gives up ("across a silent span, is counted per class on neither side") names the effect, but not that it runs against M-S16 (d). In the agreeing case finding 1 was about (silent span over a no-harmony label), the ground truth's side has no class anyway, so removing classes on the ground truth's side is needed only where the ground truth has a chord-to-chord boundary (my inference).
- *Suggested fix:* Limit "on either side" at an analysis silent-span edge, so that it does not remove the classes of a ground-truth boundary between two chord labels. Or name the effect as a departure from M-S16 (d), with its reason, and add it to choice (4).

**3. Finding 1's rule is limited to way (A), but the reason it gives (OQ-M27 unanswered) applies just as much under way (B), where per-class values at silent-span edges still depend on the classes L3-S30 does not state.** Stands at a derived rule (the scope added beyond the answers).
- *Where:* (b), 4206 to 4208. §C5.24, 5289 to 5290. OQ-M27, 4909 to 4910.
- *What is wrong:* (A) withholds the classes "until OQ-M27 is answered". Under (B), (b) still has a silent-span boundary enter "each per-class value by the classes L3-S30 publishes with it". Under (B), silent spans outside no-harmony stretches stay in the counted duration, for example where the annotation carries a chord across a rest. There, whether the analysis's boundary from silence to V carries *root* is decided by the unstated L3 rule, not by the analysis's reading. So the per-class bar-count share can differ by construction under (B) as well (my inference). §C5.24 justifies the limit only by "as answer 1 scopes it".
- *Suggested fix:* Either read no class at silent-span edges under both ways until OQ-M27 is answered, or state why (B) can read them, and add the dependence to choice (4)'s cost under (B).

**4. For a label readable on some of its values only, the reason given for matching the analysis's boundaries by exact position does not hold for the per-bar values. An analysis boundary displaced within the bar then shows a per-class difference by construction.** Stands at a derived rule (finding 4 (ii)).
- *Where:* M-S52 (a), 4171 to 4176. Compared with: M-S53 (a), (b), (e) (4328 to 4337, 4352 to 4353).
- *What is wrong:* The text says the analysis's boundaries are matched "at the same positions as the label's edges, since the per-bar values read boundaries at their positions". The boundary ratio and the bar-count share count boundaries per piece and per bar, not by position within the bar, and M-S53 (e) says "None of them grades where in time a boundary stands at a grain finer than the bar". Take a case (my inference). A label whose root cannot be read begins on beat 1, and the analysis's boundary is on beat 2 of the same bar. The analysis's boundary keeps *root*, and the ground truth's label start does not carry it. The per-class bar-count share for *root* then differs in that bar. Where no readable value differs, the label start is no boundary at all, and the analysis's boundary still counts in the values for all boundaries. Both differences come from the placement within the bar, which M-S53 says it does not grade. Answer 4 gave this as its reason for not taking the reader's wider form, "in the bars holding those edges".
- *Suggested fix:* Take the reader's form (in the bars holding the label's edges) for the per-bar values. Or keep exact positions and name the difference within the bar as a cost, with the count of such bars published.

**5. M-S59 (c)'s new cost, and the remedy in choice (5), name only a compared-side label readable on no value. A compared-side label readable on some values only also makes the ceiling's boundaries differ from the analysis's.** Stands at a derived rule.
- *Where:* M-S59 (c), 4815 to 4821. Choice (5), 5125 to 5130.
- *What is wrong:* Under the symmetric rule, a compared-side label readable on some values only removes its unreadable classes at its edges from the ceiling's per-class values. It also removes its start from the values for all boundaries where no readable value differs (M-S52 (a), 4171 to 4176). The analysis's figure, formed against the reference side, keeps both (my inference). So the two figures differ in which boundaries are counted, not only in "different counted durations". The remedy ("the compared side's unreadable stretches left out there too") does not reach this case.
- *Suggested fix:* Add the partly readable case to the cost in M-S59 (c) and choice (5), and to the remedy: the same classes are not read in the analysis's values at those positions.

**6. M-S58 (h) now says "four things present on the analysis's side only". The fifth correction's own rule for a label readable on some values only makes a fifth.** Stands at a derived rule (the addition beyond the answers).
- *Where:* M-S58 (h), 4702 to 4714.
- *What is wrong:* L3-S31's expected count per class includes the analysis's mass for classes that M-S52 (a) does not read at a partly readable label's edges. Its count of all boundaries includes the mass of an analysis boundary there that carries only those classes. The ground truth's count leaves both out (my inference). (h) also still publishes the ground truth's count "without M-S52 (b)'s and (c)'s exclusions", which names neither (a)'s new exclusions nor (d) (A)'s.
- *Suggested fix:* Add the partly readable label as a fifth thing, or replace the number with "these things". Extend the sentence on exclusions to M-S52 (a) and (d) (A), or say why they are not included.

**7. Finding 7's condition (the span on the other side not silent) was carried into (b) and (c), but not into (A) or M-S58 (h).** Stands at a derived rule; minor.
- *Where:* (A), 4222 to 4224. M-S58 (h), 4712. Compared with: (b) 4203 to 4204, (c) 4212 to 4213.
- *What is wrong:* (A) counts "a boundary of the analysis at a silent span's edge" in the values for all boundaries, with no condition. Read literally, a boundary between two silent spans at which L3-S30 publishes a class (for example *tonality*, which L2 leaves to the application) is counted under (A). Where L3-S30 publishes no class there, (c) excludes it. On the ground truth's side, "A label start between two no-harmony labels is not a boundary". The "((b))" pointer may be meant to import the condition, but it does not say so. Whether L2 can publish two adjacent silent spans is not established (my inference: L2-S16 gives every span one tonality, and the tonality of a silent stretch is "Left for the application", L2 file 2075 to 2076).
- *Suggested fix:* Write "at a silent span's edge where the span on the other side is not silent" in (A) and in M-S58 (h).

**8. The rule for a label readable on some values only covers its start, but not the label start that ends it, and "the number of both" is unclear.** Mostly wording, with a small gap in completeness.
- *Where:* M-S52 (a), 4171 to 4176.
- *What is wrong:* The classes are withheld "at its two edges", but the all-boundaries rule speaks only of "Such a label start". The next label's start, which compares a readable label with this one, is not covered (my inference). "the number of both is published" does not say whether it means the starts that are counted or the starts left out.
- *Suggested fix:* Write "a label start at either of its edges", and say what is counted, for example "the number of such label starts left out of the values for all boundaries, and of such analysis boundaries".

**9. The fifth correction added two lines to the file's banner, so every line citation inside the file below line 25 is now two lines off. That includes the citation the fifth correction itself wrote.** Wording (staleness).
- *Where:* M-S59 (c) "[checked: lines 1920 to 1922]" (4817), where M-S38 (a) now stands at 1922 to 1924. The same at §C5.24, 5261. M-S59 (c) "[checked: lines 1802 to 1806]" (4811), where M-S33 (c) now stands at 1804 to 1807. M-S59 (b) "lines 3841 to 3845" (4778), where M-S51 (b) now stands at 3843 to 3847. §C5.19's "§0's row at line 169" (4155), where that row now stands at 171.
- *Suggested fix:* Add two to every line citation inside this file that points below line 25, or cite by statement only. Under the standing rule on staleness, this is fixed without asking.

**10. Under (A), the last sentence still publishes the analysis's boundaries at the stretch's edges "per class", where the new rule reads no class.** Wording.
- *Where:* (A), 4235 to 4237.
- *What is wrong:* "Over the stretch are published … the analysis's boundaries at its edges and inside it, per bar and in all, per class". At the edges, (A) now reads no class on either side.
- *Suggested fix:* Say "per class inside it; at its edges, with the classes L3-S30 publishes, as a description", or drop "per class" for the edges.

**11. Smaller wording points.**
- Choice (4), 5120: "under (B) they count in no value of M-S53 or of M-S58 (h)". After the inserted clause on silent spans, "they" can be read as the silent-span boundaries, which under (B) do count outside no-harmony stretches. Suggested fix: write "the analysis's changes of harmony over the stretch count in no value …".
- "on either side" has two senses close together. In (b) at 4193 it means either side of a label start ("the label on either side of it"). In (a) at 4171 and in (A) at 4223 it means the ground truth and the analysis. Suggested fix: write "on both sides of the comparison" where that is meant.
- File banner, 21 to 22: the new "*Former wording of the clause on the third portion, kept*" is followed by a second "*Former wording, kept*". The file's own pattern calls the older one "*Earlier wording*". The chain also shows that the banner once read "not yet checked by a fresh reader" after it had read "checked by a second reader", and how it went backwards is not recorded. Suggested fix: relabel the second as "*Earlier wording, kept*".

**12. Two small departures from the answers' words, not named in §C5.24.** Wording.
- Finding 6: answer 6 says "counted as (a) says, an edge on neither side". The text (4185) and §C5.24 (5275) say "a boundary on neither side". The text's form is the right one (my inference), but the departure is not named.
- Finding 4 (ii): the answer's clause "which M-S52 (a) compares with the ground truth's" was replaced by the answer's reason for not taking the wider form, "since the per-bar values read boundaries at their positions" (4172 to 4173); see finding 4 above.
- Suggested fix: name both in §C5.24's list *Beyond the answers*.

## The five checks, in short

**Check 1: each correction against its answer.** Answers 1 to 10 are each carried out at the right place: M-S52 (a), (b), (c), (d) (A), (e); M-S59 (c); choices (4) and (5); OQ-M27; §C5.19's paragraph on the fourth reader. Mostly they are in the answers' words, or close to them. The named departure (answer 1's sentence on sounding no-harmony music) is named, but its replacement is too wide (finding 1). The relayed label of answer 8 was raised to checked, and this is named; I confirmed M-S54 (a) at 4407 to 4409. There are two small departures that are not named (finding 12).

**Check 2: the derived rules.** Sound in the main lines. Withholding the classes at no-harmony and silent edges does remove the by-construction difference the fifth reader found in the agreeing case. Open points: the replacement sentence and choice (4)'s cost (finding 1); the reverse asymmetry at silent edges (finding 2); the limit to way (A) (finding 3); placement within the bar for partly readable labels (finding 4); the partly readable case missing from M-S59 (c)'s cost and remedy (finding 5) and from M-S58 (h) (finding 6); adjacent silent spans under (A) (finding 7); the label start that ends a partly readable label (finding 8). M-S52 (e)'s oracle cross-check is consistent with S-35 (L0/L1 file 1019 to 1023) and #19. OQ-M27 agrees with (b) and (A).

**Check 3: additions beyond the answers.** Each item in the list at 5286 to 5295 is present in the diff. Carrying finding 7's condition into (b) is justified. The limit to way (A) is given no reason of its own (finding 3). M-S58 (h)'s fourth thing is justified, but the list is incomplete (finding 6). I found no change in the diff that neither an answer nor that list covers, apart from the two small departures in finding 12.

**Check 4: overstatement.** "shows on the chord axes only" (finding 1). "four things" (finding 6). The new "[checked: lines 1920 to 1922]" is two lines off on landing (finding 9). Counts that match: 10 findings, all upheld, with finding 8's second point and finding 10 in part; six at derived rules; 9, 5 and 6 across the last three rounds; "three of the six (4, 7 and 9)" with the answers file's four explained. These quotations match their objects word for word: "Left for the application, not ruled" (L2 file 2075); L3-S5 (iii) "no root" (L3 file 277 to 278); M-S38 (a) "on the same pieces, with the same reference side and the same crediting" (1922 to 1923); M-S33 (c)'s asymmetry (1806 to 1807).

**Check 5: change of algorithm.** No correction changes an algorithm of the analysis, and none edits the text of a ratified statement. The departure from M-S33 (c) and its cost under M-S38 (a) are named and go to choice (5). Keeping a partly readable label in the counted duration is named as a reading of M-S16 (d). Not named: under (A), an analysis silent-span edge removes ground-truth classes, which runs against ratified M-S16 (d)'s asymmetry (finding 2).

## What I read
- The fifth correction's diff: whole, lines 1 to 418.
- The fifth reader's findings: whole, lines 1 to 160.
- The answers to them: whole, lines 1 to 143.
- The specification: 1 to 30 (banner); 115 to 189 (§0); 786 to 875 (end of M-S15, M-S16, M-S17, M-S18 (a) to (d)); 1180 to 1339 (M-S23, M-S24, M-S25, the head of M-S26); 1789 to 1818 (M-S33); 1915 to 1929 (M-S38 (a) to (c)); 3836 to 3849 (M-S51 (a) to (c)); 3973 to 4072 (§C5.19's status to the head of the fifth reader's paragraph; the rest of that paragraph read in the diff); 4130 to 4435 (end of §C5.19, M-S52 whole, M-S53 whole, M-S54 (a) to the head of (d)); 4665 to 4859 (M-S58 whole, M-S59 whole); 4880 to 4914 (OQ-M23 end to OQ-M27); 5090 to 5134 (the choices); 5195 to 5311 (§C5.24 to the end of the file).
- L3 specification: 271 to 280 (L3-S5); 1297 to 1336 (L3-S30, the head of L3-S31).
- L2 specification: 45 to 65 (§0); 2020 to 2077 (L2-S44 with its rulings and notes).
- L0/L1 specification: 1015 to 1039 (S-35).
- `docs/rules/gate_and_preset_policy.md`: 175 to 199 (convention 1).
- Not read: `FRAMEWORK.md` §8.7 (the fifth correction does not change the passage citing it); M-S13; M-S30 (a); M-S47; the rest of the conventions beyond line 199.
