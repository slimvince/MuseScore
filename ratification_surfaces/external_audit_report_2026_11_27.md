# External audit of the MuseScore Arranger specifications

**Keep the layer decomposition. Resolve the meaning of rival probabilities and reconcile the published layer contracts before using these documents to judge the code.** The distinction between what is written on the page, what L2 infers jointly, and what L3 can derive from that inference is workable. Jointly choosing chord spans and chord labels also has a published precedent. The immediate obstacle is that two engineers could follow the specifications, agree on the chords, and still produce incompatible harmonic-rhythm counts, cadence classifications, and probabilities. Several of those differences can already be settled on paper. [Masada & Bunescu, *Chord Recognition in Symbolic Music*](https://arxiv.org/abs/1810.10002)

**One status correction matters for this audit.** The framework and L0/L1 are ratified. **L2 is also ratified face by face**, including L2-S1 through L2-S49 and the surrounding sections. Its October 13–14 banner expressly supersedes the earlier “NOT RATIFIED” banner. The joint whole-architecture review is still ahead. L3’s banner says the file as a whole is unratified, while identifying particular wordings ratified as written. The November rulings it quotes also settle individual decisions. I have treated changes already ordered but missing at their destination as pending application work. [L2 status banner](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:18) · [L3 status banner](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:3)

## Findings that block implementation of a specified output

**1. L3 cannot calculate changes of root from the input L3-S31 says is sufficient.**  
*Correctness · Algorithm · Blocks implementation of the exact expected counts by class.*

L3-S31 says the expected count of boundaries “of each class” is “computable from L2’s per-span marginals alone.” A marginal here is the probability of one span and its reading, summed over the whole readings containing it. Summing the probabilities of spans starting at a position does give the probability of a boundary there. A **root change**, however, depends on the roots on both sides together. [L3-S30 and S31](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:1062) · [L2-S40](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:1687)

Consider these two possible distributions. Within each row, the two readings are equally likely. Slash notation gives the bass note.

| Possible distribution | Reading 1 | Reading 2 | Expected number of root changes |
|---|---|---|---:|
| A | C → C/E | G → G/B | 0 |
| B | C → G/B | G → C/E | 1 |

The left-span probabilities are identical in A and B. So are the right-span probabilities. Every transition is a valid boundary under L2-S14 because at least the figure changes. No calculation using those individual span probabilities can distinguish 0 from 1. **Use individual span probabilities for unclassified boundaries. For counts by class, specify the joint probability of the two adjacent readings, or report what the published whole readings establish and how much probability remains unaccounted for.** This is a counterexample to a settled statement, separate from the open question of fitting weights.

**2. L2 defines how to rank readings more precisely than how to assign their probabilities.**  
*Completeness · Algorithm · Blocks implementation of reproducible mass values.*

L2-S31 defines an additive candidate score. L2-S35 says it is “normalised over whole readings,” and L2-S38 fits the weights to the graded measure. A sum of probabilities equal to one does not specify how to turn an arbitrary additive score into those probabilities. Even under the natural reading that probability is proportional to the exponential of the score, multiplying the scores by a positive constant preserves the winning reading while changing the masses. If the fitting measure rewards only the winning label, it cannot distinguish such scales. The difference matters because L2-S42 uses mass for publication and L2-S22 uses it to decide whether to read more music. [L2-S31](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:1282) · [L2-S35](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:1470) · [L2-S38](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:1586)

A related issue is already **recorded, expressly unsettled**, beside L2-S36. Proving that a reading cannot win permits omitting it from a search for the winner. It can still contribute to the probability of a chord. The cited segmental model distinguishes finding its best sequence from computing the sum used to obtain probabilities. Specify the score-to-mass rule, how its scale is fixed, and what a shortcut must preserve for **each** published quantity. A short example with a known winner and known masses would settle more than a further general instruction to normalise. The runtime question, OQ-L2-8, can remain a build measurement. [L2-S36 and its recorded qualification](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:1493) · [Masada & Bunescu, §2](https://arxiv.org/abs/1810.10002)

**3. The current L1 publication omits three facts that L3 has been instructed to consume.**  
*Coherence · Documentation only for applying the decisions already made · Blocks implementation against the two documents as written.*

Ratified S-50 opens “L1 publishes exactly.” It includes the **lowest** sounding pitch at each slice. L3’s answered questions also require the **highest** sounding pitch at each slice, the **spelled intervals above the lowest pitch** at each slice, and a **restatement relation** between stretches of notes. The consumers are identifiable: cadence feature 6, continuo-grain figured bass, and thematic-return evidence. S-49’s unspelled intervals at cue slices cannot supply the continuo output. L3-S39 also bars L3 from constructing the missing L1 facts itself. [L1 S-49 and S-50](C:/s/MS/cowork_derived_specification_l0_l1_2026_09_03.md:1423) · [L3 §4, OQ-L3-4, 5 and 7](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:1409)

Apply the three rulings at S-50 and update the framework’s boundary table. For the restatement relation, distinguish the settled choice of producer from the unestablished similarity measure. The same pass should show the direct L0 inputs to L2 and L3. L3-S37 already explains why L3 reads the written key signature directly for figured bass despite the missing table row. The framework’s rule is about **which published facts** a layer may read. It permits some inputs to skip a layer. [Framework §5, boundary contracts](C:/s/MS/FRAMEWORK.md:526) · [L3-S37](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:1239)

**4. Several musical outputs still require a convention that affects the answer.**  
*Completeness · Algorithm · Blocks implementation of the affected outputs.*

| Where | Decision still needed | Consequence and suggested check |
|---|---|---|
| L2-S21, L3-S2, **OQ-L3-1 open** | Which pitch does an unaltered VI or VII denote in composite minor? | In C minor, a disagreement over VII moves a computed root between B♭ and B♮. Define the reference at L2, where the degree is produced. Check ordinary and applied chords against named pitch spellings. [L3-S2](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:160) |
| L3-S17, **OQ-L3-2 answered in part** | The user settled that no cadence vocabulary has priority. The answer explicitly leaves “which vocabularies are declared, and each one’s definitions” undecided. | Two implementations can publish different types from identical musical features. Give the first supported vocabulary its source, required features, and worked disagreements. [L3 §4](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:1378) |
| L2-S46, **marked unsettled beside the statement** | Repeat-junction contributions are “combined by a declared rule.” Which rule? | Summing one contribution per pass or averaging across passes changes the influence of a repeated passage. Work one first- and second-ending example through both alternatives. The choice of notated order itself has been settled. [L2-S46](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:1985) |
| L3-S28, **acknowledged in its status field** | Does a held bass under moving upper parts carry one continuo figure or a succession? | A 4–3 resolution above one held bass distinguishes the outputs immediately. Specify attachment position and duration, with the expected figures. OQ-L3-7 settled that the output exists and who supplies its intervals. [L3-S28](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:1006) |

**5. The set of possible section groupings needs a definition before its probabilities are meaningful.**  
*Completeness · Algorithm · Blocks implementation of a reproducible section distribution.*

L3-S22 permits sections “to any depth,” with each level tiling the parent. L3-S35 requires a normalised distribution over the resulting readings. On my reading, the words admit a parent containing a single child with exactly its extent. Repeating that construction gives arbitrarily many descriptions of one unchanged division of the music. An engineer who assumes that every subdivision must introduce a boundary gets a different set of rivals from one who permits coincident levels. Fitted weights alone do not define which descriptions count as distinct. Specify whether equal-extent nesting is meaningful, including when two formal names apply to the same stretch. Give the admissible readings for a one-phrase passage and a two-phrase passage. This is distinct from OQ-L3-11 on weight values. [L3-S22 and its depth ruling](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:807) · [L3-S35](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:1191)

## Findings that would cause wrong results or wrong acceptance decisions

**6. The framework would reject a principal chord symbol that L3 correctly publishes.**  
*Coherence · Documentation only if the L3 rule is retained · Would cause wrong results in the code audit.*

Framework B6 says the committed reading “carries the greatest mass.” L3-S6 expressly keeps the symbol of L2’s principal reading “even where a merged rival carries more mass.” Suppose the best whole reading has mass .40 and yields C, while two readings of mass .31 and .29 both yield Am on the same stretch. L3’s principal symbol is C. Am has mass .60. B6 would fail this correct application of S6. L3-S35 creates a related distinction between the best phrase reading given the principal harmony and its probability across alternative harmonies. Scope B6 to the choice actually maximised and name the probability being ordered. This preserves a coherent principal analysis while letting the user see when several rivals support the same alternative. [Framework B6](C:/s/MS/FRAMEWORK.md:961) · [L3-S6](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:279) · [L3-S35](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:1191)

**7. L3’s merging instruction can count the same reading twice. Its cadence rule also needs to say what event the mass describes.**  
*Correctness · Algorithm · Would cause wrong results.*

L3-S6 names each “span-rival, rival object and whole reading,” then takes “the sum of theirs.” L2-S40 defines a span’s mass to include the whole readings that contain it. If the span already has mass .60, including a listed whole reading of mass .25 that contains it cannot raise its mass to .85. L3-S34 supplies the better rule for this case: use span marginals for a single-span fact. Keep links to the whole readings as explanations, without adding their mass again. [L3-S6](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:279) · [L3-S34](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:1168)

There is a musical counterpart. Even with one certain harmonic reading, L3 may put a phrase end at a given position with probability .60. If the cadence at that end is certainly authentic, its type **given the end** has mass 1, while an authentic cadence **occurring there** has mass .60. L3-S19 acknowledges rival phrase ends, but its computational instruction emphasises L2’s rival objects. Use S35’s phrase probabilities explicitly and name which of these two questions the published cadence mass answers. A fixture with certain harmony and uncertain phrasing isolates this issue. [L3-S19](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:726) · [L3-S35](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:1191)

**8. The bass alone cannot establish a vocabulary’s perfect/imperfect authentic distinction where the melody defines it.**  
*Correctness · Algorithm · Would cause wrong results.*

L3-S17 requires each declared vocabulary to publish a split “on the bass-derived inversion alone,” plus another using the highest sounding pitch. Consider two root-position V–I closes in C major. The first ends with C in the melody, the second with E. The bass and inversions agree. In the Classical account used by Sears, Caplin and McAdams, the melodic distinction can change PAC to IAC. The document rightly avoids calling the highest sounding note the structural melody, and rightly marks the second view unvalidated. The first view has a more basic limit: its inputs cannot separate this pair. Publish what the harmony establishes, such as “root-position authentic progression.” For a vocabulary that requires melodic closure, identify when its subtype is supported or undetermined. Test a lead below a higher accompanying note as well as the simple soprano case. [L3-S16 and S17](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:617) · [Sears, Caplin & McAdams, *Perceiving the Classical Cadence*](https://www.mcgill.ca/mpcl/files/mpcl/sears_2014_musperc.pdf)

**9. V⁶ → V⁶₅ is misclassified as a figure-only change.**  
*Correctness · Documentation only if the existing chord fields are honoured · Would cause wrong results in harmonic-rhythm counts if the example is followed.*

L2-S14 gives “V6 to V65” as a change of figure alone. L3-S30 repeats it to explain its counts. In C major, the first chord is G–B–D over B. The second adds F and is a dominant seventh over the same B. Both are in first inversion. L2 distinguishes major-triad and dominant-seventh qualities, so at least **quality** changes. Whether the encoded figure also changes depends on whether that field stores the bass member or the full figured-bass symbol, a distinction worth making explicit here. Use V → V⁶ as the figure-only example and retain V⁶ → V⁶₅ to test the added seventh. [L2-S14](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:629) · [L3-S30](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:1062) · [Hutchinson, *Figured Bass Inversion Symbols*](https://musictheory.pugetsound.edu/mt21c/FiguredBassInversionSymbols.html)

**10. Three ratified L0/L1 tests can give an engineer the opposite answer from the associated rule.**  
*Testability · Documentation only where the governing rule is retained · Would cause wrong acceptance decisions.*

| Where | Conflict | Suggested acceptance example |
|---|---|---|
| S-41 | The current rule requires a positioned list covering marks “whether or not” they coincide with change points. Its falsifier still permits “the list being empty” when every mark coincides with one. | Put a fermata at a change point. Require one positioned mark and a flag referencing it. [S-41](C:/s/MS/cowork_derived_specification_l0_l1_2026_09_03.md:1178) |
| S-9 and S-43 | S-9’s falsifier rejects a change in **any** L1 output when the key signature is replaced with pitches held fixed. S-43 requires a changed-signature flag. S-6 already supplies the positions of signature changes separately from their values. | Test changing signature values while preserving change positions, then adding a new change position. Only the latter should alter the corresponding change evidence. [S-9](C:/s/MS/cowork_derived_specification_l0_l1_2026_09_03.md:415) · [S-43](C:/s/MS/cowork_derived_specification_l0_l1_2026_09_03.md:1228) |
| S-10 and S-13 | “Overlapping same-voice durations” trigger a defect, yet S-13 expressly permits one notated voice to carry a chord. Read per note, S-10 flags an ordinary keyboard triad. | Show a three-note chord in one voice beside two improperly overlapping successive rhythmic events. Identify exactly which object’s duration is being checked. [S-10](C:/s/MS/cowork_derived_specification_l0_l1_2026_09_03.md:435) · [S-13](C:/s/MS/cowork_derived_specification_l0_l1_2026_09_03.md:491) |

**11. The framework and L1 define different fourth-and-seventh cadence cues.**  
*Coherence · Documentation only if ratified S-47 governs · Would cause wrong results.*

The framework says “the sounding **together** of the fourth and seventh degrees.” S-47 and its ruling specify a “presence test” over the approach window. In C major, F can end before B begins. S-47 then fires even though the pair never sounds together. Its own ii–V–I falsifier expressly allows the fourth to come from ii and the seventh from V. Bring the charter into line with the ruled cue and test successive presence separately from simultaneous presence. The window length is a genuine open measurement, OQ-10/OQ-L2-12. It does not resolve this difference in meaning. [Framework §5, L1](C:/s/MS/FRAMEWORK.md:333) · [L1 S-47](C:/s/MS/cowork_derived_specification_l0_l1_2026_09_03.md:1361)

## Findings that would limit precision

**12. A stable answer after one context enlargement can conceal decisive music just beyond it.**  
*Precision · Algorithm · Would limit precision.*

L2-S22 stops when the in-selection publication “is the same after an enlargement as before it.” L2-S48 also requires independence from enlargement step size. A repeated or neutral passage can leave the answer unchanged on a short step, while a larger step reaches a cadence that resolves the key. Re-running on the same final loaded span tests reproducibility. It does not establish that two step sizes select equally informative final spans. The qualification beside S48 already recognises this problem. Give the existing step-size measurement a decisive example of this kind and specify what result reopens the stopping rule. Apply the corresponding check to L3’s section reading, where a distant thematic return may be the separating evidence. [L2-S22](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:924) · [L2-S48](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:2067) · [L3-S40](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:1307)

**13. “A real harmony change can never be missed” is stronger than the change-point construction proves.**  
*Precision · Algorithm if candidate positions are broadened after measurement · Would limit precision.*

The framework proves coverage of eligible **note onsets and releases**. It does not establish coverage of analysts’ harmonic boundaries. S-26 supplies a revealing case: a bar line inside tied notes can appear in the positioned marks list without creating a change point. An analyst who places a functional reinterpretation there has chosen a time L2 cannot express. I have not established how often that happens. Narrow the claim now and use OQ-L2-1’s closure measurement to count unreachable **positions** separately from unreachable chord labels. Preserve exact note timing whichever candidate rule wins. [Framework §5, L1](C:/s/MS/FRAMEWORK.md:368) · [L1 S-26](C:/s/MS/cowork_derived_specification_l0_l1_2026_09_03.md:782) · [L2-S2](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:162)

**14. Chordal keyboard notation can remove the very evidence needed to distinguish a suspension from a chord tone.**  
*Precision · Algorithm if measurement supports a change · Would limit precision.*

L2-S24 says that where a notated voice carries several pitches, it “has no published successor for a given note.” OQ-L2-9 is **answered**: the elaboration term is deliberately inactive there. The framework’s observation that voice membership is given applies to an engraved voice slot. One slot can contain several moving notes. My suggested measurement is a matched pair of engravings of the same passage, one with separate voice slots and one with a chordal slot. Compare assignments, inversions, and chord boundaries. This would show how much harmonic accuracy depends on an engraving choice. OQ-L2-13’s indirect grading through chord labels cannot reveal a wrong assignment when the chord itself stays right. [L0/L1 S-13](C:/s/MS/cowork_derived_specification_l0_l1_2026_09_03.md:491) · [L2-S24](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:1035) · [L2 §4, assignment evidence](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:2318)

**15. The planned measurements need to distinguish an unavailable answer, a wrong preferred answer, and a defensible alternative.**  
*Testability · Algorithm through the fitting objective · Would limit precision.*

L2-S2 asks whether the annotated reading is reachable. L2-S38 fits to “the graded measure” and accepts recorded variants. L3-S14 requires held-out phrase annotations. These are deliberately open matters, especially OQ-L2-1, OQ-L2-3, OQ-L2-13 and OQ-L3-11/12. They have different consequences. A modal label excluded by the first vocabulary cannot be recovered by fitting. A reachable modulation ranked second is a ranking error under one grading convention. A tonicization preferred by another analyst may be defensible. And a correct chord label supplies little evidence that the notes inside it received the right elaboration labels. Published work comparing local-key, modulation and tonicization annotations gives an empirical reason to retain those distinctions. [L2 §4](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:2153) · [L3-S14](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:544) · [Nápoles López et al., *On Local Keys, Modulations, and Tonicizations*](https://napulen.github.io/media/modulation_tonicization/napoles20local.pdf)

Before fitting, define what constitutes a match for each published result, keep alternative analyses of the same piece in the same data split, and report candidate coverage beside accuracy. For cadence, report phrase-end detection separately from type accuracy at a supplied end and from the end-to-end result. Otherwise a correct cadence classifier can look weak because the phrase model placed the end incorrectly, or look strong because it was only tested at known ends. The same separation would let the project test L2’s already-recorded comparison of adjacent-pair, longer-sequence and hierarchical evidence without changing several grading conventions at once. [L2-S31 and its recorded comparison](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:1282) · [L3-S15](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:580)

## Minor finding on the writing

**16. The current rule is often harder to find than the reason an earlier rule was changed.**  
*Other · Documentation only · Minor in individual passages, recurrent across the set.*

L2’s operative ratification appears after a paragraph saying “Nothing in this file is ratified.” L3-S8’s status still calls the no-cue phrase-end question open, while OQ-L3-3 gives the user’s answer. L3-S40 similarly ends its main statement by asking whether L3 may request more music, a question answered in the same file. A reader who stops at the statement can implement the historical position. Phrases such as “put under load,” “at the object,” and “the ninth surface” also require process knowledge that a music-theory reader should not need to understand a cadence rule. [L2 banner](C:/s/MS/cowork_derived_specification_l2_2026_10_10.md:3) · [L3-S8](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:350) · [L3 §4](C:/s/MS/cowork_derived_specification_l3_2026_11_08.md:1378)

Preserve the decision history. Give each statement one immediately visible current wording, current status, and acceptance example, with a reference to the ruling. Put former wording, comparison-row identifiers, session narrative, and the reasons for each edit in a clearly marked history section or companion record. Keep warranted absolutes such as “no slice has zero length,” for which there is a construction and a test. Qualify claims about what music or analysts can do. This would shorten the material both a human and an implementing model must read while retaining the evidence needed to challenge a decision. [L1 S-30](C:/s/MS/cowork_derived_specification_l0_l1_2026_09_03.md:890)

## Verdict on each document

| Document | Verdict |
|---|---|
| **FRAMEWORK.md — ratified** | A sound basis for assigning responsibility. Keep the joint L2 decision, the distinction between cues and cadence types, and the separation of analysis from grading. Reconcile B6 and the boundary table before using §10 as an acceptance standard. |
| **L0/L1 — ratified** | Closest to buildable. Exact positions, half-open slices, tie handling, and witnesses give an engineer observable behaviour. Correct the conflicting tests and apply the L3-driven additions to S-50. Keep explicit the remaining input cases, particularly tremolo, ossia, missing transposition and cross-staff identity. |
| **L2 — ratified face by face** | The object being inferred and the main dependencies are clear. Its probability calculation, repeat-junction rule and minor-degree convention still allow materially different implementations. Vocabulary coverage, indirect assignment grading and exact-search cost remain declared measurement dependencies. |
| **L3 — whole file unratified, with individual decisions and wordings ratified** | The distinction between phrase end and cadential arrival, the separate figured-bass outputs, and named cadence vocabularies are worth retaining. The probability arithmetic, cadence subtype definitions and section grouping need further work before the file can govern a code audit. |

## Five things I would fix first

1. **Settle the probability contract with worked numbers.** Cover the best whole reading, an individual span, two adjacent spans, a merged chord symbol, and a cadence at an uncertain phrase end. Use those examples to reconcile B6, L2-S35/S36/S40 and L3-S6/S19/S31/S34/S35.
2. **Finish the producer–consumer reconciliation.** Start with L1’s three ruled additions. For each, identify where it is published, what its consumer receives, and what happens while a required measurement is outstanding.
3. **Settle the musical conventions that change a published label.** Start with VI/VII in minor, a genuine figure-only change, and the first cadence vocabulary’s treatment of melodic closure. These can be checked by a musician on a few bars.
4. **Define the admissible readings where an engineer still has to invent them.** Start with coincident section levels, repeat-junction contributions and the figures over a held bass. Each has a small example that distinguishes plausible interpretations.
5. **Enter measurement design with separate questions for coverage, ranking, and annotation disagreement.** Identify which material can support fitting, which has independent note-role or phrase labels, and which comparisons can only be reported provisionally. Preserve the project’s planned ordering: these definitions can precede the audit of existing code.

## Scope and limits

I checked the four status banners, the framework’s terms, layer charters, boundary contracts, selected design decisions and behavioural tests, the layer statement inventories and open-question sections, and the detailed statements, amendments and added L3 rulings cited above. I did not read each historical amendment line by line, audit the framework appendices or optional `CLAUDE.md` governance section, or independently trace each ruling to its original sitting. I used no outgoing specification as authority.

This was a read-only document audit. I did not inspect or run project code, change repository files, reproduce corpus results, or verify score exemplars against their source files. The numerical examples are counterexamples to specification claims. They establish which outputs the stated inputs can determine. The frequency of those cases in the intended repertoire, the achievable accuracy, and the cost of exact inference remain unmeasured here.