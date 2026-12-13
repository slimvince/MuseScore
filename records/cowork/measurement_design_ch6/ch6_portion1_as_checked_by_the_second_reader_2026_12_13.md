# Chapter 6, first portion, as the second fresh reader checked it (2026-12-13)

> Copied by a script from `cowork_derived_specification_measurement_design_2026_12_09.md` at blob `296911113b…` (the
> text the second reader was given: the §0 rows at lines 221 to 225 and lines 5551 to 5964), by the Cowork session
> started 15:02 on 2026-12-13, before it wrote the corrections that answer the second reader's findings
> (`ch6_portion1_second_reader_findings_answers_2026_12_13.md` beside this file). It keeps every wording those
> corrections replaced; the specification carries no former wording of its own for this never-landed text. Line
> numbers in the reader's report refer to the blob; each copied line below starts with its line number there.

## The §0 rows (blob lines 221 to 225)

221: | **decided principal symbol, greatest-mass symbol** | At each moment: the chord symbol read off L2's principal reading (L3-S6, its last sentence); and the candidate rule recorded by Ruling 3 of the L3 ratification act's face (a), in two forms: (1) the chord symbol of the merged chord-symbol rival (L3-S6) that covers the moment and carries the greatest mass, as the ruling words it; (2) the chord symbol with the greatest mass summed over every chord-symbol rival that covers the moment and gives it, as the ruling's ground reaches it (statement M-S60 (a)). |
222: | **differing duration** | For each form of the greatest-mass symbol: the duration over which it and the decided principal symbol differ; a value of the analysis's own output, not an agreement value (statement M-S60 (d)). |
223: | **ornament subset** | Over an annotation: the moments at which two or more distinct tones that the ground truth reads as standing beyond the label's chord, counted by spelled pitch, sound together and the sounding pitches at that moment, read as one sonority, form a chord of the analysis's vocabulary other than the label's chord, *chord* here meaning a root and a quality without the inversion; which tones, and over which annotations, is given three ways (statement M-S64 (b)). The moments of a ground-truth cadential six-four (statement M-S26 (c)) are left out. |
224: | **false-change share** | The duration of the ornament subset on which the analysis's chord (root and quality) is the chord the sonority forms, divided by the duration of the ornament subset (statement M-S64 (c)). |
225: | **matched change set, missed-change share** | The ground truth's boundaries (M-S52 (a)) of the same surface shape as the ornament subset but annotated as a new chord, selected by a rule declared and pinned before the measurement runs; and the duration of their new labels' spans on which the analysis keeps the previous label's chord (root and quality), divided by the duration of those spans (statement M-S64 (d)). |

## Chapter 6 (blob lines 5551 to 5964)

5551: ## Chapter 6. The inputs routed to this phase
5552: 
5553: ### C6.1 What this chapter settles, and what it leaves
5554: 
5555: **What the chapter does.** The record routes a number of inputs to the measurement-design phase: candidate rules and
5556: groupings recorded for measurement, routes for weighing readings, research comparisons, sets of cases and proposals for
5557: evaluation. For each, this chapter names the measurement and the ground truth it is to be graded on, drawn from chapters
5558: 1 to 5, or says why none exists (§1 items 2 and 4 of
5559: `ratification_surfaces/cowork_measurement_design_granularity_surface_2026_12_09.md`). It writes no premise ledger for
5560: any input: none of them is built or probed in this phase, so each one's predictions and desk simulation (#17) are
5561: written when its build is in front of it. **Nothing here adopts an input.** Each is measured before anything is adopted
5562: (#18 to #20; the user's rule of 2026-10-07), and an adoption that changes the analysis is a ruling of its own.
5563: 
5564: **The portions.** The chapter is cut into portions, which §1 item 1 of the granularity surface allows without a ruling.
5565: - *The first portion (this one):* five inputs, graded by measurements chapters 1 to 5 define, with five values defined
5566:   here for them (the differing duration; the ornament subset, the false-change share, the matched change set and the
5567:   missed-change share): the greatest-mass chord symbol (M-S60); the nested, weighed key-area grouping (M-S61); the three
5568:   routes for weighing readings of different methods (M-S62); the key-scope set of Batch 36 of
5569:   `reading_pass/research_sorting.md` (M-S63); and the evaluation of simultaneous elaborations proposed in §11 of
5570:   Academia's non-chord-tone report, routed beside the sorting rows BS-4 (a) and N-177 (M-S64).
5571: - *The comparisons portion:* the research compilation's empirical comparisons, C7 among them. Its protocol,
5572:   `C:\s\ms-antigravity\PHASE6_FALSIFICATION_AND_INTEGRATION_PROTOCOL.md`, defines eight comparisons, C0 to C7, each with
5573:   its own endpoints and strata [checked: the protocol's §4 and §6 headings and rows, at the research repository's
5574:   commit `ebc0cf452d…`]; mapping them onto chapters 1 to 5 is a portion's work of its own. The sorting row N-139 (the
5575:   transparent root method against the research's reference method) goes with it.
5576: - *The voice-leading portion:* Aldwell, Schachter and Cadwallader's four-part rules and voicing types; the per-moment
5577:   coupling, that is, whether a fact of the voice-leading axis that a layer could read improves that layer's reading on
5578:   held-out data (Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_a_sitting.md`);
5579:   stream inference, which would infer a line inside a notated voice and type it as a stream, never as a notated voice,
5580:   aimed at the loss L2-S24 declares: no elaboration evidence inside a notated voice that sounds several pitches at once
5581:   (Rulings 2 and 3 of the same record); the outgoing design's texture classifier VL-C and the layer taxonomy that the
5582:   axis's voicing surface of 2026-12-06 calls *row 13's* (its line 208), both candidate methods for a possible texture
5583:   object (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_b_sitting.md`); and the
5584:   axis's six facts no layer reads (the standing file's Owed item 2).
5585: 
5586: **How this portion was derived (the blind-derivation rule, as the rulings log's entry of 2026-12-09, 09:33 applies
5587: it).** Cowork, 2026-12-13, model `claude-opus-5-5`, the deriving sitting started on `records/cowork/progress.md` ("Next",
5588: item 1) at `refs/heads/master` = `7d21ccb16f…`, the file at blob `07be24306d…`. Read before the statements were written:
5589: the ten conventions (`docs/rules/gate_and_preset_policy.md` lines 175 to 313); the reserved-word rules of
5590: `docs/rules/conventions.md` (lines 40 to 95); this file's banner, §0 and the statements cited below at their own lines;
5591: each input's ruling at its home: Ruling 3 of `records/cowork/rulings/cowork_rulings_2026_11_29_l3_ratification_face_a_sitting.md`,
5592: Ruling 2 of `records/cowork/rulings/cowork_rulings_2026_11_03_l3_key_areas_sitting.md`, Ruling 3 of
5593: `records/cowork/rulings/cowork_rulings_2026_12_02_research_protection_sitting.md`; L3-S6 and the key-area rulings as the
5594: L3 specification carries them (its blob `6b1d31e333…`); the research's handover
5595: `C:\s\ms-antigravity\PHASE6_SOFTWARE_PROJECT_HANDOFF_2026_12_02.md`; the sorting rows BS-4 (a) to (d), N-139, N-177 and
5596: Batch 36's two routing rows; and §2 and §11 of `question-4-evidence.md` in
5597: `C:\s\ms-antigravity\academia_chat_2026_12_13\simultaneous-non-chord-tones\`. **Not opened before the statements:** the
5598: rest of `docs/rules/gate_and_preset_policy.md`, `docs/precision_metric_design.md`, and every measuring tool and report.
5599: The comparison with today's measurement design was written after the statements (§C6.4).
5600: 
5601: ### C6.2 The statements of the first portion
5602: 
5603: **M-S60. The greatest-mass chord symbol, recorded as a candidate principal rule, is graded in two forms against the
5604: decided principal symbol by a paired comparison on the chord's components: the choice made on development pieces, the
5605: published difference graded once on test pieces.**
5606: - (a) *What is compared.* At each moment, the decided principal symbol, read off L2's principal reading (L3-S6, its
5607:   last sentence), against the greatest-mass symbol in two forms, each graded. (1) *As the ruling words it:* the symbol of
5608:   the merged chord-symbol rival (L3-S6) that covers the moment and carries the greatest mass (*"the merged symbol with
5609:   the greatest total mass (the largest marginal)"*, Ruling 3). (2) *As the ruling's ground reaches it:* the symbol with
5610:   the greatest mass summed over every chord-symbol rival that covers the moment and gives it. L3-S6 merges rivals only
5611:   where the symbol and the stretch are both the same, so two rivals giving one symbol over different stretches can both
5612:   cover a moment; (1) then takes the larger of them alone, and (2) adds them. Read over duration, as M-S11 grades,
5613:   minimum-risk decoding maximises the expected duration with the symbol right, which is (2)'s quantity [reading]. Where
5614:   M-S54's chord axis and the symbol state the same components, (2)'s summed mass is the chord axis's value mass (M-S54
5615:   (a)), and the duration on which (2) differs from the decided symbol is M-S55 (d)'s duration on that axis, ties aside
5616:   [reading]. Grading moment by moment over duration (M-S11) makes the measurement hold whatever form the candidate's
5617:   build later gives the stretches; how the candidate forms its stretches, and which symbol it keeps where two rivals or
5618:   two summed masses are equal, is the candidate's build, not this file's [reading].
5619: - (b) *What it is graded on.* The chord symbol forgets the tonality and the applied target (L3-S5 (iv)), so each symbol
5620:   is graded on the components it states: the chord share (M-S24 (c)), the root (M-S25), the quality with its
5621:   triad-reduced share beside it (M-S41), and the bass-note share (M-S40), each strict and acceptable (M-S15), with the
5622:   over- and under-segmentation of each sequence (M-S13). The ground truth is chapter 1's.
5623: - (c) *How the two are compared.* Each form against the decided symbol, as two versions on the same pieces (M-S18 (c)):
5624:   each difference resampled as a difference, with its uncertainty range. A difference whose range includes zero is not a
5625:   finding. The masses rest on fitted values (L2's combination weights and the divisor of its score-to-mass rule, M-S19
5626:   (a)), so no version is graded on fit pieces. Adopting the candidate is a choice between arms, so it is made on
5627:   development pieces (M-S19 (b)), as M-S20 (c) makes the choice between its arms; on the test pieces each version is
5628:   graded once and the paired differences are published with their ranges, and that comparison decides nothing. An
5629:   adoption is a ruling of its own (§C6.1); the development-piece values are what it is put on.
5630: - (d) *Published beside.* The differing duration of each form, per corpus, with the chord share of each version over
5631:   it; and the effort setting, with M-S54 (c)'s two withheld masses. The shares counted moment by moment can differ only
5632:   on the differing duration, so the values over it show where a difference in them comes from. The segmentation values
5633:   (M-S13) can differ beyond it: for each annotation span they take the analysis span that overlaps it most, so a symbol
5634:   changed inside the differing duration can change that span for an annotation span reaching beyond it, and the
5635:   uncovered duration then counted may lie outside the differing duration [reading].
5636: - (e) *What is not graded.* That the greatest-mass symbol, where it differs, is not the chord L2 committed is a property
5637:   of the output, the cost Ruling 3 names (*"the principal would lose its coherence with L2's chord"*); the differing
5638:   duration shows its extent, and no ground truth grades it.
5639: - *Defense.* Ruling 3 records the candidate for this phase and bars adopting it before it is measured; its ground is
5640:   that, in expectation under the model's own distribution, the rule maximises the number of symbols right one at a time
5641:   (THEORY, no source fetched, as the ruling states; read over duration, that is (a)'s form (2) [reading]), and against
5642:   it that L2's masses are not calibrated [checked: the record, its §1c]. That ground holds only as far as the masses are
5643:   calibrated; M-S55's reliability table on the chord share shows how far they are, and is read beside this comparison
5644:   [reading]. Below the top effort setting the summed masses are lower bounds (L3-S6's premise [checked]), so the effort
5645:   setting is stated with every value.
5646: - *Source class.* Derived from the ruling and from M-S11, M-S13, M-S15, M-S18, M-S19, M-S24, M-S25, M-S40, M-S41,
5647:   M-S54 and M-S55; M-S20 (c) for where the choice is made.
5648: - *Status.* Derived; checked by a fresh reader and corrected (§C6.6); not ratified.
5649: - *Premise.* The chord-share difference over the differing duration shows which rule better agrees with the annotators.
5650:   **False-negative path:** a differing duration so short that no difference can be seen on the corpus. M-S18 (d)
5651:   computes, on the corpus used, how large a difference can be seen; a comparison below it says so with its values, and
5652:   no decision rests on it.
5653: - *Falsifier.* A version graded on fit pieces; the adoption decided on test-piece values; the two versions compared
5654:   unpaired; one of (a)'s two forms left ungraded; a value published without the differing duration, the effort setting
5655:   and the withheld masses.
5656: 
5657: **M-S61. Whether the coarser view of key areas is useful is measured on the decided key areas by chapters 3 and 5's
5658: key-change values; a nested grouping, if built, is graded level by level against the key levels the annotations
5659: write, and a level no annotation writes is not graded.**
5660: - (a) *The decided key areas need no new measurement.* A key area is a maximal run of spans sharing one tonality in L2's
5661:   principal reading (Ruling 2 of the key-areas record), so its local key and its changes are L2's, graded by M-S27 and
5662:   M-S28.
5663: - (b) *Whether a coarser view would help.* The ruling names the nested, weighed grouping *"as the later route if the
5664:   coarser view proves useful"* [checked: the record, §2b]. The question this measurement answers is whether the decided
5665:   key areas change key more often than the annotators do. It is read off values chapters 3 and 5 already publish: the
5666:   boundary ratio of the tonality class (M-S53 (a)), the number of the analysis's key changes over the ground truth's;
5667:   M-S28's precision of the analysis's key changes, beside their recall, at each tolerance; and M-S29 (c) 3's duration in
5668:   the direction where the analysis changes key and the ground truth writes an applied chord. A ratio above one, low
5669:   precision with high recall, or a long duration in that direction is evidence that a coarser view would agree better;
5670:   none alone decides a build.
5671: - (c) *If a nested grouping is built,* its levels are graded against the two key levels the held annotations write: the
5672:   innermost level as a local-key reading of its own, by M-S27 and M-S28 against the ground truth's local key, and by the
5673:   tonicized-key share (M-S29 (c) 2); the outermost, where the annotation writes a global key (the DCML standard only,
5674:   M-S5), against it. A level between them is graded by neither ((d)). Where a level's areas carry masses, their key
5675:   changes are checked as M-S58 checks events that have a place, with M-S28's matching in place of M-S47's [reading].
5676:   Weights fitted for the grouping are fitted values (M-S19), graded on test pieces.
5677: - (d) *Why a level between the local key and the global key gets no grade.* The held standards write a global key (the
5678:   DCML standard only; RomanText writes none, M-S5), a local key, and applied targets, and no level between [reading:
5679:   from M-S4, M-S5 and the terms table's *local key* and *applied target*]. A level between has no ground truth in the
5680:   held annotations; its areas are published as output only (their number and duration) and not graded, until a held
5681:   annotation writes such a level.
5682: - *Defense.* The ruling leaves the nested grouping *"a question opened by measurement, not decided"*, and the case it
5683:   gives against the decided rule is that *"a weak change of tonality L2 chose still starts a new key area"* [checked:
5684:   the record, §2b]. An excess of the analysis's key changes over the annotators' is what the tonality-class boundary
5685:   ratio counts; precision of key changes also falls with a change to the wrong key at the right place and with a change
5686:   outside the tolerance, neither an excess (M-S28 (b)), so it is read beside the ratio, with M-S29 (c) 3's one
5687:   direction, and (b) needs no metric of its own. (c) grades the innermost and the outermost level each against the one
5688:   annotated level it would stand for; (d) follows from M-S1: no ground truth, no grade.
5689: - *Source class.* Derived from the ruling and from M-S5, M-S27, M-S28, M-S29, M-S53, M-S58 and M-S19.
5690: - *Status.* Derived; checked by a fresh reader and corrected (§C6.6); not ratified.
5691: - *Premise.* An excess of key changes over the annotators' is the analysis's, not the annotators' own latitude.
5692:   **False-negative path:** where annotators themselves differ on modulation against tonicization (M-S6), the excess may
5693:   lie inside their disagreement; the values of (b) are read against the ceiling's key-change values (M-S39) where a
5694:   pair is held, and are not called the analysis's excess where they fall inside it.
5695: - *Falsifier.* A nested level graded against a key level no held annotation writes; (b) read as deciding a build
5696:   without the ceiling's values where a pair is held.
5697: 
5698: **M-S62. The three routes for weighing readings of different methods are chosen among on development pieces and graded
5699: once on the same test pieces, each route's principal readings by chapters 3 and 5 and its masses by chapter 5's
5700: calibration measurement; the measurement is dormant until a second method is admitted.**
5701: - (a) *The routes,* as Ruling 3 of the research-protection record names them: (1) fit a combination of the methods; (2)
5702:   calibrate each method first, then combine; (3) never combine, each method's readings shown side by side [checked: the
5703:   record, §3].
5704: - (b) *What is graded.* For (1) and (2): the combined principal reading on every axis of chapters 3 and 5 that every
5705:   method combined publishes, by those chapters' shares, and the combined masses by M-S54 to M-S57. For (3): each
5706:   method's own values of the same kinds, side by side; set against (1) and (2), the single method chosen on development
5707:   pieces (M-S19 (b)) stands for it. An axis a method does not publish is not graded for that method.
5708: - (c) *Pieces.* The combination's map in (1) and each method's calibration map in (2) are fitted values (Ruling 3's
5709:   *"fitted, declared map"*; a reliability map is a fitted value, M-S59): the split by work and the three kinds of piece
5710:   are declared before any fit (M-S19; #20). The choice among the three routes is made on development pieces (M-S19
5711:   (b)), as M-S20 (c) makes the choice between its arms; on the same test pieces all three are graded once and compared
5712:   paired (M-S18 (c)), and that comparison decides nothing.
5713: - (d) *Shared evidence.* Per axis, the duration on which the methods' principal values agree is published, with each
5714:   method's agreement share over it and over the remaining duration. This shows how far the methods' agreement with each
5715:   other goes with agreement with the ground truth [reading]. It does not check that a combination accounts for the
5716:   evidence the methods share, Ruling 3's second rule; that is the combination's own design premise, checked at its
5717:   build (#17).
5718: - (e) *Dormant, and its trigger.* No second method is admitted: `FRAMEWORK.md` §8.7 lists candidate parallel methods,
5719:   and admitting one is a separate ruling (this file's paragraph before §0 on candidate parallel methods, line 121
5720:   [checked]). Until one is admitted, this measurement has nothing to run on. Meanwhile Ruling 2's third guard stands:
5721:   masses are compared only between readings of one method.
5722: - *Defense.* Ruling 3 sends the three routes *"to be compared on held-out annotated music"* [checked]; chapters 3 and 5
5723:   grade principal readings and masses, and M-S19 is the held-out rule, so no new measurement is needed. (3) has no
5724:   combined reading; comparing it by its best single method keeps all three routes on one footing [reading].
5725: - *Source class.* Derived from the ruling and from M-S18, M-S19, M-S54 to M-S57 and M-S59.
5726: - *Status.* Derived; checked by a fresh reader and corrected (§C6.6); not ratified.
5727: - *Falsifier.* A route graded on pieces any fit used; the choice among routes made on test-piece values; masses of two
5728:   methods compared outside a route under test; an axis graded for a method that does not publish it.
5729: 
5730: **M-S63. The key-scope set of Batch 36 is a set of cases, not a ground truth and not ceiling material: once each record
5731: is reproduced at copies we hold, it serves as cases for the label reader and for M-S29 (c)'s diagnostic values, and no
5732: rate is taken from it.**
5733: - (a) *What it is.* Academia's twelve passages, each one chord read by a *When in Rome* RomanText analysis and a DCML
5734:   annotation of one score that agree on its spelled root, quality and inversion and differ on its local key, each with a
5735:   same-piece control in one key; ten of them in M-S29 (c) 3's class (one side writes an applied chord where the other
5736:   changes key), two outside it [relayed: Batch 36's row, its point (a), worked by that sitting from each example's two
5737:   labels].
5738: - (b) *Not a ground truth beyond its two annotations.* Each annotation is ground truth only as far as it meets M-S9
5739:   (M-S1). The set is not a ceiling pair: the report itself says that distinct credited projects *"do **not** establish
5740:   blind independence"* [relayed: Batch 36], and M-S32 is not shown met.
5741: - (c) *What it serves.* (1) Cases for the measurement tool that reads labels (M-S23): it must read on both sides the
5742:   local key, the applied target and the pivot (M-S28 (f)) as those statements define them. (2) Hand-worked cases for
5743:   M-S29 (c): on each of the ten, the chord share agrees, the tonicized-key share agrees, and the moment falls in (c) 3's
5744:   class in the direction the record gives; the measurement tool's values on them are checked against these hand results
5745:   before its values carry load (#19). (3) Where both annotations of a piece are held and meet M-S9, contested moments
5746:   under M-S15 (a) and M-S56 (b) to (d).
5747: - (d) *No rate.* Twelve passages selected by a narrow rule say nothing about how often such disagreements occur. Nothing
5748:   is counted from the set as a share of any corpus [reading: as the granularity surface reads `FRAMEWORK.md` §10.4 for
5749:   three to five pieces].
5750: - (e) *First, reproduction.* None of the eight DCML and *When in Rome* revisions the set pins is held in our clones
5751:   [relayed: Batch 36, checked there with `git cat-file`]; whether the AugmentedNet corrections it pins for the Beethoven
5752:   analyses are held was not looked for [relayed: the same paragraph]. Each record is reproduced at copies we hold, the
5753:   commits of those copies stamped (#16), before any statement or check rests on it.
5754: - *Defense.* Batch 36 says the set *"could serve as cases for the reader (M-S23 (c)) and for M-S29 (c)'s diagnostic
5755:   values; it is not ground truth beyond what its two annotations are"* (its key-scope row, last sentence), and routes it
5756:   *"for chapter 6 and for the sittings that next take up M-S29 (c), M-S56 and the reader"* (its *What follows*
5757:   paragraph) [checked: `reading_pass/research_sorting.md` at `HEAD`, lines 11314 and 11320 to 11321]; the report
5758:   adjudicates nothing and marks every record *"human review pending"* [relayed]. Cases with known two-sided readings are
5759:   what an oracle check of a measurement tool needs (#19).
5760: - *Source class.* Derived from Batch 36's routing and from M-S1, M-S9, M-S15, M-S23, M-S28, M-S29, M-S32 and M-S56.
5761: - *Status.* Derived; checked by a fresh reader and corrected (§C6.6); not ratified.
5762: - *Falsifier.* A share or count of the set reported as a property of a corpus; a record used before it is reproduced at
5763:   a held copy; the set used as a ceiling pair.
5764: 
5765: **M-S64. Where two or more simultaneous tones that the ground truth reads as standing beyond its chord form another
5766: chord of the vocabulary, the analysis is graded by a false-change share over that ornament subset and a missed-change
5767: share over a matched change set; which tones, and over which annotations, is given three ways; boundaries the analysis
5768: places itself are already graded by M-S13.**
5769: - (a) *N-177 is met by M-S13.* The sorting row asks that boundaries be checked on unsegmented scores, not only labels on
5770:   supplied slices [checked: the row]. The analysis places its own boundaries among L1's change points (L2-S7, L2-S11, as
5771:   the row cites them), and M-S13 grades those boundaries on every piece; no new measurement is needed [reading].
5772: - (b) *The ornament subset.* Over an annotation: the moments at which two or more distinct tones that the ground truth
5773:   reads as standing beyond the label's chord sound together and the sounding pitches, read as one sonority, form a chord
5774:   of the analysis's vocabulary other than the label's chord. In this statement a *chord* is a root and a quality, the
5775:   inversion left out, unlike M-S24's chord [reading: a sonority that differs from the label's chord in its bass alone is
5776:   not another chord]. The tones are counted by spelled pitch, as M-S45 (a) counts marked tones, since the labels mark
5777:   pitches and not voices. Which tones stand beyond the label's chord, and over which annotations, is given three ways;
5778:   the choice is put at this portion's ratification:
5779:   (A) *DCML marked tones only.* The marked tones of a DCML label (M-S45 (a)); a RomanText annotation gives no subset.
5780:   The DCML standard marks replacements and added tones and leaves passing and neighbor notes unmarked by rule, save the
5781:   neighboring motion over one bass note it writes as a change (M-S44 (a)), so simultaneous passing and neighbor tones are
5782:   otherwise outside the subset as a class.
5783:   (B) *Marked tones of either standard.* The marked tones M-S45 (a) reads in a DCML or a RomanText label. RomanText's
5784:   marks are permitted, not required, and the held clone uses them unevenly (M-S44 (b)), so its subset is smaller still;
5785:   values per corpus, as (f) gives them. The class (A) leaves out stays out.
5786:   (C) *Every sounding tone outside the label's chord.* At each moment, the spelled pitches sounding that are not members
5787:   of the label's chord as M-S23 reads it, marked or not, a pedal point the label marks in the bass excepted (M-S46
5788:   grades it); over any annotation that meets M-S9. This reaches the simultaneous passing and neighbor tones that §11 of
5789:   Academia's report names in its items 1 and 3, at the cost of resting on the harmonic pace the annotator chose (M-S44
5790:   (a), *the pace*), and of counting as outside the chord a member the label leaves unwritten [reading].
5791:   The moments of a ground-truth cadential six-four (M-S26 (c)) are left out of the subset under each way: a DCML `V(64)`
5792:   marks the sixth and the fourth as replacing members from above (M-S45 (a)), and with the bass they form the tonic in
5793:   second inversion, which M-S26 (d) credits as one of L2-S29's two readings; counted here, that credited reading would
5794:   be called a false change. Their duration is M-S26's class.
5795: - (c) *False-change share.* The duration of the subset on which the analysis's chord (root and quality, as (b) uses the
5796:   word) is the chord the sonority forms, divided by the subset's duration; with the chord share (M-S24 (c), which counts
5797:   the inversion too) and the over-segmentation (M-S13) over the ground-truth spans that hold the subset beside it.
5798: - (d) *Missed-change share.* Over the matched change set, the ground truth's boundaries (M-S52 (a)) of the same surface
5799:   shape as the subset but annotated as a new chord: the duration of their new labels' spans on which the analysis keeps
5800:   the previous label's chord (root and quality, as in (b)), divided by those spans' duration. The rule that selects the
5801:   matched set is declared and pinned before the measurement runs; it names the surface shape it matches (for example,
5802:   the bass held across the boundary and two or more other tones moving by step into the new chord) [reading: the example
5803:   is this sitting's; the report asks only for matched passages where a similar sonority does form a new harmony].
5804: - (e) *The three excerpts of BS-4 (a)* (BWV 40.8, a Corelli suspension chain, the opening of K. 545) are graded by (c)
5805:   and (d) where a held annotation of the piece meets M-S9 and the way ruled under (b) reads it; where none does, they
5806:   are cases for a desk simulation, and no rate is taken from them. Which of the three is held is not established here.
5807: - (f) *How the values stand.* Diagnostic values, published beside chapters 2 and 3's shares and never in their place,
5808:   each with the subset's and the set's duration and number of works, with their uncertainty ranges (M-S18), on test
5809:   pieces (M-S19), per corpus.
5810: - *Defense.* §11 of Academia's report proposes a test subset of *"two or more overlapping NCTs in different voices"*
5811:   whose sonority *"fits another chord in the output vocabulary"*, matched passages where such a sonority *"does"*
5812:   constitute a new harmony, *"otherwise always retaining the old chord could appear successful"*, and both a *"false
5813:   chord-change rate"* and a *"missed-change rate"* [checked: its items 1, 2 and 7]. A share over duration keeps them in
5814:   M-S11's unit. Of its other items, these are met where this file already rules: item 6, splits by work with
5815:   transpositions kept together (M-S19 (c)); item 5, several annotations with disagreement kept (M-S15, chapter 4) and no
5816:   roles derived from chord labels graded as ground truth (M-S44); item 7's boundary and labeled-span values (M-S13,
5817:   chapters 2 and 3) and its tone precision and recall, by pitch (M-S45 (c)). These are not met [checked: §11, items 3, 4
5818:   and 7]: item 4's note function over time and item 7's correctness of the whole set of simultaneous notes, since no
5819:   held annotation marks each note's role and M-S45 matches by pitch whatever relation the analysis gives (M-S44 (c),
5820:   (d); OQ-M12); and item 3's coverage of kinds of ornament, by which the subset's values are not broken down. Its item
5821:   8, ablations of the analysis's own mechanisms, is a matter for the build, not the measurement. §2 of the same report
5822:   warns that *"a genuine chord change"* needs a stated annotation policy [checked]; here it is that of the annotators
5823:   whose labels the way ruled under (b) reads, each read under M-S3.
5824: - *Source class.* Derived from §11's proposal (Academia's, a proposal and not a result) and from M-S3, M-S9, M-S13, M-S15,
5825:   M-S18, M-S19, M-S23, M-S24, M-S26, M-S44 to M-S46 and M-S52.
5826: - *Status.* Derived; corrected after the comparison (§C6.4 item 6); checked by a fresh reader and corrected (§C6.6);
5827:   not ratified.
5828: - *Premise.* Tones counted by spelled pitch find the ornament subset that voices would find. **False-negative paths:**
5829:   two tones of one spelled pitch in different voices count once, so a sonority they form with a third voice may be
5830:   missed; under (A) and (B), simultaneous passing and neighbor tones are outside the subset as a class, by the
5831:   standards' rule (M-S44 (a)); under (B), a RomanText label that leaves a mark out leaves the tone out. Each makes the
5832:   subset smaller, never larger; the subset's duration is published so that its size is seen. **A path that widens it,
5833:   under (C):** a member of the chord that sounds and that the label leaves unwritten counts as outside the chord, so a
5834:   moment can enter the subset that the annotator heard as the label's chord [reading].
5835: - *Falsifier.* A subset taken from an annotation, or from tones, that the way ruled under (b) does not read; a
5836:   ground-truth cadential six-four counted in the subset; the matched set's rule written after its values are seen;
5837:   either share published in place of a chapter 2 or 3 share.
5838: 
5839: ### C6.3 Open questions the first portion hands on
5840: 
5841: None. What M-S64 (d) and (e) leave open, the matched set's rule and which of BS-4 (a)'s three excerpts is held, is
5842: settled at that measurement's build, before it runs, as those clauses say. Which tones make M-S64's ornament subset,
5843: its (b)'s three ways, is put at this portion's ratification, not handed on. No other question arose that waits on a
5844: later ruling. The next number stays OQ-M28.
5845: 
5846: ### C6.4 Comparison with today's measurement design (written after the statements)
5847: 
5848: *Read for it, after §C6.2 was written: `docs/rules/gate_and_preset_policy.md` outside the conventions passage (its
5849: lines 1 to 174 and 314 to 529), and `docs/precision_metric_design.md` whole, both equal to their blobs at commit
5850: `7d21ccb16f…` [checked: `git hash-object` beside `git rev-parse HEAD:<path>`]; and §C2.4, §C3.4, M-S26 and M-S45 (a) of
5851: this file, the first two so as not to repeat their items. No measuring tool's code was read. Item 6 corrected M-S64;
5852: nothing else read here changed a statement.*
5853: *Each item is a finding for the user, not a change: nothing here changes a running measurement tool, gate or committed
5854: reference.*
5855: 
5856: 1. **M-S60: no candidate principal rule today, and nothing to read one from.** Neither document names rival readings,
5857:    masses per moment, or a second rule for choosing the principal [checked: both documents as read]. Of the joint
5858:    estimator the governing block says *"A commits its MAP path"* (gate policy line 62, said where it reports that the
5859:    key never abstains); the published values are taken from that one committed path [reading]. So the greatest-mass
5860:    symbol has no counterpart today. How two versions are compared today (the hard stop on the whole fixed corpus, with
5861:    no uncertainty range) is §C2.4 item 3, and that the published values may be graded on the chorales the tables were
5862:    counted from is §C2.4 item 5; M-S60 (c) differs from both: paired, with its range, the choice made on development
5863:    pieces and the published difference on test pieces. In agreement as to the root and the bass: grading the chord
5864:    symbol on the components it states, not on the key, rests on the property of the root and bass that the root
5865:    column's caveat names (lines 68 to 82; §C3.4 item 2). The same caveat says the quality and some inversions are
5866:    corrupted by a misread key (lines 71 to 72), so M-S60 (b)'s quality and chord shares can move with the key, though
5867:    the symbol states none [reading].
5868: 2. **M-S61: the two annotated key levels are graded today; key changes are not.** Today publishes a key share against
5869:    the home or global key beside one against the local key (lines 60 to 61 and 320). These are the two levels M-S61
5870:    (c) and (d) grade a nested grouping's outer and inner levels against; in agreement. The values M-S61 (b) reads the
5871:    coarser-view question from, the precision and recall of key changes, are not in today's design (§C3.4 item 8), so
5872:    today's values cannot answer it (the tonality-class boundary ratio, which §C6.6 added to M-S61 (b), was not compared
5873:    here). The draft plans a *"KeyArea span boundary"* to decide whether a passage is an
5874:    applied chord or a local key's own chord (its line 248); under the decided method a key area follows from L2's
5875:    tonalities (Ruling 2 of the key-areas record) and decides no label, and the coarser view is the question M-S61
5876:    measures [reading].
5877: 3. **M-S61's premise and today's caveat (D).** The caveat books *"the **note-identical** key-disagreement class
5878:    (relative major/minor, tonicization-vs-modulation)"* in the small *"function-only"* remainder that reaches Layer 5
5879:    (gate policy lines 478 to 481), that is, as work left to the analysis. M-S61's premise is that a portion of an excess
5880:    of key changes may lie inside the annotators' own latitude (M-S6), and reads it against the ceiling's key-change
5881:    values (M-S39) where a pair is held. The caveat makes no such allowance [checked: lines 470 to 494]. Whether it
5882:    stands once M-S39's values are measured is for the audit (§C6.5).
5883: 4. **M-S62: no weighing of methods today.** Today's design has one inference method. music21 appears in it in other
5884:    roles: as a comparison that may be reported but is never optimized against (draft lines 299 to 302); as a filter on
5885:    cases in two other scripts (draft lines 50 to 53); as an algorithmic second opinion used to filter noise (gate
5886:    policy line 183); as a reading aid where cases are verified at the score (lines 373 and 385); and as the oracle the
5887:    ground-truth parser's roots were checked against (line 422). None of these weighs readings of two inference methods
5888:    [checked: both documents as read, and these lines]. M-S62 is dormant, and there is nothing today that it replaces.
5889: 5. **M-S63: case sets today.** Today's class policy rests on four founding cases verified at the score (lines 385 to
5890:    388), and the superseded batch stop took a set of case identities as the gate itself: *"The **case-identity set, not
5891:    the integer, is the gate**"* (line 442). That stop is historical (block (C)), so no rule of today's governing stop
5892:    rests on a case set [reading]; M-S63 (d) takes no rate from one. Today's recorded check of the label reader is of
5893:    roots, against music21, on the gate cases (§C3.4 item 4); no set of hand-worked cases with both sides' local key,
5894:    applied target and pivot is named. M-S63 (c) (1) supplies such cases; how today's tool reads a pivot is audit
5895:    question A11.
5896: 6. **M-S64: no measure of chords formed by elaborations today; and a correction to M-S64 (b).** Neither document grades
5897:    a chord formed by simultaneous elaborations [checked: both documents as read]. Nearest: caveat (D) books a portion of
5898:    today's root failures as segmentation that over-grabs a passage across two ground-truth chords, its named case
5899:    `bwv10.7@36000` (lines 476 to 477), which is what M-S13's under-segmentation grades; segmentation is not graded today
5900:    (§C2.4 item 2), so N-177's ask has no counterpart today and M-S64 (a) rests on M-S13 alone. The draft's open question
5901:    OQ-L1 on the cadential six-four (its lines 257 to 263; §C3.4 item 5) led to a check of M-S64 against M-S26: a DCML
5902:    `V(64)` marks the sixth and the fourth as replacing members from above (M-S45 (a)), the two sound together, and with
5903:    the bass they form the tonic in second inversion, a chord of the vocabulary other than the label's. As first written,
5904:    (b) put every DCML cadential six-four in the ornament subset, and (c) would then call the analysis's tonic six-four
5905:    there a false change, while M-S26 (d), ruled "A", credits that reading as one of L2-S29's two. (b) and the §0 row
5906:    *ornament subset* now leave M-S26 (c)'s moments out; the source class, status and falsifier name it. The ground of
5907:    the correction is M-S26 and M-S45 in this file, not today's design; no choice remained, since keeping the moments in
5908:    would contradict a ratified statement. *Former wording, kept:* as first written, (b) lacked its last two sentences,
5909:    from *"The moments of a ground-truth cadential six-four"* to *"Their duration is M-S26's class."*, and the §0 row
5910:    lacked its last sentence; the source class did not name M-S26; the status read *"Derived; not yet checked by a fresh
5911:    reader; not ratified."*; the falsifier lacked *"a ground-truth cadential six-four counted in the subset"*. This
5912:    describes the text before the corrections of §C6.6, which
5913:    `records/cowork/measurement_design_ch6/ch6_portion1_as_checked_by_the_reader_2026_12_13.md` keeps whole.
5914: 
5915: **Whether any of M-S60 to M-S64 changes the algorithm as the specification defines it.** None does. Each grades or
5916: withholds an input; none adopts one, and an adoption that changes the analysis is a ruling of its own (§C6.1). The
5917: corrections of item 6 and of §C6.6 change measurements and wordings only.
5918: 
5919: ### C6.5 Audit questions set aside by the first portion
5920: 
5921: None from the conventions passage: the ten conventions state no rule on a candidate principal rule, key areas, the
5922: weighing of methods, case sets or chords formed by elaborations [checked: lines 175 to 313, read before the statements].
5923: One question for the audit, from §C6.4 item 3: whether caveat (D) of `docs/rules/gate_and_preset_policy.md`, which books
5924: the note-identical key disagreement (relative major and minor, tonicization against modulation) as function-only work
5925: reaching Layer 5, stands once the ceiling's key-change values (M-S39) are measured, or must allow that a portion of it
5926: is the annotators' own latitude (M-S6).
5927: 
5928: ### C6.6 The fresh-reader check of the first portion, and where its findings stand
5929: 
5930: A fresh reader was given this portion (§C6.1 to §C6.5 and the §0 rows 221 to 225), the statements and sources it cites
5931: and the ten conventions (the standing file §1 item 24); it could not open the granularity surface or the research
5932: compilation's protocol, neither having been staged for it [relayed: its report]. It returned 19 findings, recorded word
5933: for word in `records/cowork/measurement_design_ch6/ch6_portion1_reader_findings_2026_12_13.md`, on this file at blob
5934: `bb706b7cb7…`. Each was checked at its object by the Cowork session started 14:39 on 2026-12-13 (`claude-opus-5-5`),
5935: the answers in `records/cowork/measurement_design_ch6/ch6_portion1_reader_findings_answers_2026_12_13.md`: all
5936: nineteen upheld, finding 15 with its conclusion standing. The same session wrote the corrections, each as its answer
5937: gives it. The text the reader checked, with every wording these corrections replaced, is kept whole in
5938: `records/cowork/measurement_design_ch6/ch6_portion1_as_checked_by_the_reader_2026_12_13.md`; the statements carry no
5939: former wording of their own for it, since that text was neither ratified nor landed.
5940: - **Finding 1:** M-S60 (a) grades the greatest-mass symbol in two forms, as Ruling 3 words it and as its ground reaches
5941:   it, related to M-S54 (a) and M-S55 (d) [reading]; (d), the defense, the source class, the falsifier and the §0 rows
5942:   *decided principal symbol, greatest-mass symbol* and *differing duration* follow.
5943: - **Finding 2:** M-S60's heading, (c) and falsifier, and M-S62's heading, (c) and falsifier: the choice made on
5944:   development pieces, the test-piece comparison deciding nothing (M-S19 (b), as M-S20 (c)); §C6.4 item 1 follows.
5945: - **Finding 3:** M-S60 (d), where the segmentation values can differ [reading].
5946: - **Findings 4 and 5:** M-S61 (c), (d) and its defense.
5947: - **Finding 6:** M-S61's heading and (b), the tonality-class boundary ratio read beside precision and recall; its
5948:   defense and source class [reading]; §C6.4 item 2 notes that the ratio was not compared there.
5949: - **Findings 7 and 8:** M-S63 (e) and its defense.
5950: - **Finding 9:** M-S64 (b) names M-S45 (a).
5951: - **Findings 10 and 11:** M-S64's heading, (b), (e), premise, falsifier and source class, and the §0 row *ornament
5952:   subset*: the subset given three ways, (A) DCML marked tones only, (B) marked tones of either standard, (C) every
5953:   sounding tone outside the label's chord; §C6.3. The choice is put at this portion's ratification.
5954: - **Finding 12:** M-S64's defense, which of §11's items are met and which are not.
5955: - **Finding 13:** §C6.4 item 6's former-wording sentence.
5956: - **Finding 14:** §C6.1, the first portion's bullet.
5957: - **Findings 15 to 17:** §C6.4's opening and items 4 and 1.
5958: - **Finding 18:** §C6.1's voice-leading bullet; M-S62 (e); *part* in the non-musical sense at §C6.4 items 3 and 6 and
5959:   §C6.5.
5960: - **Finding 19:** M-S64 (b), *chord* as a root and a quality [reading]; (c), (d) and the §0 rows *ornament subset* and
5961:   *matched change set, missed-change share*.
5962: 
5963: **Whether a correction changes the algorithm as the specification defines it.** None does: each changes a measurement
5964: statement, a comparison with today's design or a wording.
