# Spot-check of the research sorting (step 7 of the placement procedure), 2026-12-09

> **What this is.** Step 7 of `cowork_research_placement_procedure_2026_12_02.md`: a sitting that did not do the
> sorting re-checks a sample of placements in `reading_pass/research_sorting.md` against the research text. Done by the
> Cowork sitting started on `records/cowork/progress.md` ("Next", item 1) on 2026-12-09, model `claude-opus-5-5`,
> which did none of the sorting. **Procedure only: nothing here changes a sorting row, a specification text or an
> algorithm.** [checked] read at the object by this sitting; [relayed] the fresh reader's finding, not re-read here.

## 1. What was established before the check [checked]

1. **Coverage.** `reading_pass/research_ledger.md`'s coverage section (generated 2026-12-06): 573 research files listed,
   17 indexed, 556 sorted, 0 not yet covered. The research repository's `.git/index` on disk hashes to the SHA-256 the
   ledger records (`94a2b90d…`), so the tracked file set has not changed since. The 375 ledger identifiers and the 375
   identifiers of the sorting file's placement rows are the same set (441 rows).
2. **Step 7 had not been done.** No mention of a spot-check or of step 7 in the sorting file, the ruling records of
   2026-12-02 to 2026-12-08, the rulings log, or handoff entries 1432 to 1591 and their logs (searched by text).
3. **No sorted row is yet written into a specification.** No ledger identifier occurs in `FRAMEWORK.md` or the L0/L1,
   L2, L3 or voice-leading specification; the coherence review's two edit lists name none (their "L2-10" to "L2-18"
   are their own row numbers; "ledger C1, C2, C7" in `FRAMEWORK.md` and the L2 file is the older evidence ledger). The
   measurement-design specification cites N-120, N-185, N-187, N-192, N-197 and N-210 in its own derivation.
4. **Not in the research repository's git:** `academia_chat_2026_12_04`, `academia_chat_2026_12_09` and
   `academia_chat_2026_12_09_2` (none of the index's 1,259 entries is under them); the sources of sorting batches 27 to
   31 have no off-machine copy.

## 2. The sample [checked]

`reading_pass/tools/spot_check_sample_2026_12_09.py`, run on the sorting file at SHA-256 `23d978e792cd142a…` and the
ledger above, draws 33 of the 441 placement rows: one from each of the 22 numbered batches holding placement rows,
drawn with `random.seed(20261209)` from the rows classed "Our current method rules otherwise" or "Alternative path or
building block" where the batch has any, and a second row, from the rest, for each batch of more than 15 rows. Run
twice, the draw is identical. Batches 8, 17, 20 and 26 hold no placement rows. **Batches 27 to 31** (Academia's
answers) route claim rows to statements without a class and were not sampled; their check is a different question.

For each drawn row a packet was built: the row as sorted; the research text at the line the ledger cites (30 lines);
and the text of every statement, open question or section the row names, from the five specification files on disk.
The packets went to a fresh subagent given only them, the procedure's class and path definitions, and the question
(does the class, the path and each destination follow from the two texts; the sorter's reason is a claim, not
evidence). Its output is §3, unchanged except for this file's heading level.

## 3. The fresh reader's verdicts [relayed]

I worked only from the packets, plus these lookups. For P-R0 and P-R0-CBP0, the full profile file `PHASE6_PR0_BAROQUE_FUNCTIONAL_PROFILE_2026_11_19.md` (lines 22 to 65). For NC-10, `FRAMEWORK.md` §3.1 (lines 210 to 220). For N-60, `FRAMEWORK.md` §S4 (b) and DP2 (lines 2089 to 2097 and 2333 to 2336). For N-18, L2-S32 (L2 specification line 1365). For N-92, MP-4 (voice-leading axis specification line 590). For N-99, L3-S23's status line. The answers file `cowork_interface_questions_answers_2026_12_02.md`, which T29 (c) relays through, is not among the uploads. Line numbers below are research-file line numbers unless a specification is named.

| # | Identifier | Verdict | Evidence |
|---|---|---|---|
| 1 | T20 | HOLDS | Line 98: P-X0 sets role shares by hand; L2-S38 fits every weight. That is a decision made differently and not yet measured, so (a) is "our current method rules otherwise". Line 98's "EMPIRICAL: whether fitted shares beat equal ones" supports (b) as measurement input. |
| 2 | T29 | HOLDS (borderline: (c) attaches the research's function field to DP-O only through the comparison file's relay of an answers file that is not available. DP-O's own text asks about a hierarchical reading and names harmonic function only in passing) | Line 122 gives "SAME for the content both have", which supports (a) beside L2-S45. It also says where the root is produced differs (L2-S27), which supports (b). Line 122 says role readings ranked inside one reading are "UNSETTLED on our side", which supports (d) as a new question. |
| 3 | P-R0 | HOLDS (borderline: the destination beside L2-S38 is not supported by the cited lines 92 to 121. It is supported by the profile file's line 40, "Rule priorities or weights are part of the profile configuration") | Line 106 describes a prospective full rule system, "distinct from P-T0", whose value is "Undetermined". That is an alternative path; §8.7 and the measurement list follow. |
| 4 | P-G0 | HOLDS | Line 108 lists a grammar-first route that is not yet ready for comparison, so it is an alternative path under §8.7. DP-O's falsifier, "a tree model beating a matched-capacity sequence model", makes a grammar-first parser bear on DP-O. |
| 5 | L2-21 | HOLDS | Line 50 describes a modular beam search; L2-S36 says "No beam that discards readings on partial candidate scores is admitted". The brief-key-change point behind L2-S5 is stated at `PHASE6_LEGAL_ASSEMBLY_GRAPH.md` line 103, not at line 50, but it is in the research. |
| 6 | L2-18 | HOLDS | Line 47 describes a joint structural and harmonic state; L2-S49 says "L2 consumes nothing L3 publishes". §8.7's paragraph on methods spanning several layers allows such a method as a parallel one. |
| 7 | L2-11a | HOLDS | Line 42 explains note roles for a fixed reading and "Cannot change the ranking". L2-S23 makes assignments "inside the candidate score". |
| 8 | L2-20a | HOLDS (borderline: a root/span/ornament rule scorer could also be read as "rules otherwise" against L2-S27, which decides degree rather than root, or against L2-S38, which fits rather than declares) | Line 75 describes a separate transparent reference method; lines 76 to 77 say it is not to be silently combined with others. A building block under §8.7 follows. |
| 9 | S6 | HOLDS (borderline: (b) attaches to the question whether "Meter is given" binds a parallel method. That question has no home in any specification shown; see I-02) | Line 46 expects an L1 fallback for rubato, unmetered or unstable meter. S-12 publishes "unmetered" and infers nothing. (c) holds because ACoRD and SMD are performance data, outside §3.1's notated record. |
| 10 | S1 | HOLDS | Line 41 names a corpus stratum (BaCh, BCFB, When in Rome Bach) with its question. That is measurement input. |
| 11 | PM-05 | HOLDS (borderline: L2-S19's companion text says L3 publishes the pivot label as a view (L3-S7), which partly meets "two concurrent tonal explanations" outside L2) | Line 44, "Preserve two concurrent tonal explanations in one reading", goes against L2-S16 (one tonality per span) and the answered OQ-L2-5 (a pivot is expressed as rivals). |
| 12 | NC-10 | WRONG PATH | Part (b) asks whether a lead sheet's prescriptive chord symbols may serve as grading material. That is a measurement question: §3.1 already bars chord symbols as input, so the product's inference changes under neither answer. Its path should be "measurement only", not "product, our current method". |
| 13 | BS-2 | WRONG OR MISSING DESTINATION | Line 158 names "Premature enharmonic spelling collapse" at L0 and L2. The text beside L2-S10 leaves an enharmonic allowance at L2 open under OQ-L2-1. So the L2 half is a candidate answer to OQ-L2-1, and OQ-L2-1 is not named. The L0 half against S-14 holds. |
| 14 | I-02 | WRONG OR MISSING DESTINATION | (a) holds: line 24's "may cross a proposed boundary" agrees with L2-S12. (b) attaches to "the question `FRAMEWORK.md` §8.7 leaves open", but §8.7, as amended on 2026-12-07, says its open question is answered. Its conditions (ii) and (iii) speak to a method that needs facts no lower layer publishes. The question has no open home in §8.7. It needs either a new question put to the user, or a reading under §8.7 (ii) and (iii). |
| 15 | OD-3a | HOLDS | Lines 8 to 10 settle an obligation within a horizon in notated beats, with a fallback that counts events in the same voice. L2-S24 reads only the next onset in the same voice, and L2-S33 reads the adjacent span. Neither has a horizon. |
| 16 | P-R0-CBP0 | HOLDS | Lines 7 to 11 describe a bounded Baroque profile, which (a) places as a building block. The profile's R5, "One-depth applied … relation" with "No recursively unbounded tonicisation chains", goes against L2-S5, which says depth two is admitted. |
| 17 | N-104 | HOLDS (borderline: line 30's "consider extending with chord-aware features" is a bare suggestion, thin support for a confirmation) | The text beside L2-S6 requires, for each mode, a "chord-expectation table". The direction agrees. |
| 18 | N-18 | WRONG OR MISSING DESTINATION | Line 245 asks for complete triads as strong soft priors, not hard constraints. L2-S32 already carries coverage of all chord members as a soft cost, "never a requirement", so the row's claim that ours has no such term misses L2-S32. As an alternative path, the row also lacks the declared-parallel-method destination (§8.7) that the class requires. |
| 19 | N-148 | HOLDS (borderline: the tonic-specific profile could also be attached to OQ-L2-3's held-out list of forms for the spelled-degree evidence) | Line 40, "Retain the common rotated profile and the tonic-specific alternative for comparison", is a comparison design. |
| 20 | N-156 | HOLDS | Line 164 records an implementation kept as a possible comparator, with artifact verification pending. That is measurement input. |
| 21 | N-11 | HOLDS | Line 110: "Layer 1 takes period bounds from PAT"; line 114: repetition "enforce[s] metrical period constraints on L1". S-34 and S-38 publish only the notated hierarchy. P-M0 is named as the parallel method. |
| 22 | N-32 | HOLDS | Line 109 restricts boundary evidence from repetition to pattern onsets. OQ-L3-5 item 3 makes "turning repetitions into boundary evidence (including GTTM's start-orientation)" L3's own terms. |
| 23 | N-54 | WRONG CLASS | Lines 75 to 76 propose a representation for the restatement relation's similarity. OQ-L3-5 item 5 leaves that measure unchosen, to be measured. That makes the item a candidate answer to a rule left undeclared, attached where the row already places it. It is not an alternative path: the row names no declared parallel method, and the measure sits inside our current method's L1 relation. |
| 24 | N-171 | HOLDS (borderline: our layers take the notated voice and never recover one, so this protocol may concern only parallel methods) | Line 34, "report whether the musical cue distinguishes (a) … or (b)", and "Compare the written and rival assignments", describe a protocol. That is measurement input. |
| 25 | N-16 | HOLDS (borderline: line 154's order ranks types inside Caplin's one vocabulary, so it may not conflict with L3-S17's "No cadence vocabulary is principal") | Line 154's half cadence as a "genuine structural milestone" agrees with L3-S17's use of Caplin's typology, as Sears states it. |
| 26 | N-60 | HOLDS (borderline: DP2's exclusion rests on Rocher's published ablation, so "unmeasured" fits only in the sense of not measured on our side) | Line 166's chord-pair observations agree with L2-S34 (iii). §S4 (b) excludes Noland and Sandler's order, tonality after chords, by name. |
| 27 | N-74 | HOLDS (borderline: a tree grammar over chords also bears on DP-O, which the P-G0 row carries) | Line 19: "An extension could let a shared rhythmic and structural analysis influence which chord sequence is preferred". That is untested, so an alternative path. Structural grouping feeding chord choice bears on L2-S49. |
| 28 | N-76 | HOLDS | Line 7 describes meter and rotation proposed "from onsets"; line 21 adds "Preserve the distinction between a proposal rejected by the search and an unproposed phase". S-12, and the "Meter is given" that S-12 cites, infer no meter. |
| 29 | N-84 | HOLDS (borderline: L2-S20's falsifier bars a whole-span pitch-class distribution "as its only degree evidence", so whether it reaches a windowed scalar is a reading) | Lines 20 to 21 describe a scalar per window from pitch-class distributions, with no mode label. L2-S6 admits two discrete modes. |
| 30 | N-92 | HOLDS | Line 5, "without equating a phrase ending with a chord change", agrees with L3-S8: phrase ends "cannot be restricted to L2's harmonic boundaries". MP-4 (iii) records row 8's learned per-note labeller as a rival. |
| 31 | N-96 | HOLDS (borderline: line 7's "retain which strategy supplied each alternative" asks for a convention record that no statement shown holds, which could make it a new question) | Line 7 says per-chord distributions give no ordering of complete readings and successive choices need "their connection" carried. L2-S35 normalizes over whole readings, and L2-S41 publishes a rival spanning several spans as one object. |
| 32 | N-99 | WRONG CLASS | Line 5 proposes an alignment that may change parts. L3-S23's status says the relation's extension across several voices is "carried UNSETTLED", and OQ-L3-5 item 5 leaves the measure unchosen. That makes the item a candidate answer to those open points, not an alternative path with a declared parallel method. |
| 33 | N-100 | HOLDS | Lines 5 and 7 describe a succession that "can depend on structural position", which is untested for recognition. L2-S34 (iii) has no condition on position. §8.7, a building block bounded by L2-S49, follows. |

### Count of each verdict

- HOLDS: 27 (packets 1 to 11, 15 to 17, 19 to 22, 24 to 31 and 33; 13 of them marked borderline: packets 2, 3, 8, 9, 11, 17, 19, 24, 25, 26, 27, 29 and 31)
- WRONG CLASS: 2 (packets 23, 32)
- WRONG OR MISSING DESTINATION: 3 (packets 13, 14, 18)
- WRONG PATH: 1 (packet 12)
- CANNOT TELL: 0

### The packets that did not get HOLDS

**Packet 12, NC-10 (WRONG PATH).** The research says the lead-sheet symbols are "prescriptive", and "It therefore cannot test or calibrate harmonic inference". §3.1 already says chord symbols "are comparison material only". The open point is whether these symbols may grade our output, which is a measurement question. The path for (b) should be "measurement only". The measurement-design specification may also be a better owner than `FRAMEWORK.md` §3.1.

**Packet 13, BS-2 (WRONG OR MISSING DESTINATION).** The research names "Premature enharmonic spelling collapse" (line 158). The text beside L2-S10 says "Whether L2 admits an enharmonic allowance for chord-tone membership is decided by … OQ-L2-1". The L2 half is a candidate answer that belongs attached to OQ-L2-1, which the row does not name.

**Packet 14, I-02 (WRONG OR MISSING DESTINATION).** Part (b) is attached to "the question `FRAMEWORK.md` §8.7 leaves open". §8.7 says of its open question that it "is answered by that paragraph". It adds that a parallel method "reads only facts that some layer below its lowest layer publishes". No open question in §8.7 receives the item.

**Packet 18, N-18 (WRONG OR MISSING DESTINATION).** L2-S32 already counts "what belongs and does not sound (coverage)", and says "The coverage part is a cost, never a requirement". The row misses L2-S32. As an alternative path, it also lacks §8.7, the declared-parallel-method destination.

**Packet 23, N-54 (WRONG CLASS).** OQ-L3-5 item 5: "The similarity measure is not chosen here." The research proposes "Coupled Tuples" for exactly that measure. The class should be candidate answer, and the path our current method.

**Packet 32, N-99 (WRONG CLASS).** L3-S23's status: "how that relation extends across several voices is carried UNSETTLED". The item bears on that open point, so the class should be candidate answer, and the path our current method.

## 4. The six failures, checked at their objects by this sitting [checked]

- **NC-10 (b)**: the row's own reason asks whether a lead sheet's prescriptive chord symbols may be grading material,
  a question of the measurement, not of the product's inference (sorting file, Batch 6).
- **BS-2**: L2 file line 521, beside L2-S10: whether L2 admits an enharmonic allowance for chord-tone membership is
  decided by OQ-L2-1; the row does not name OQ-L2-1.
- **I-02 (b)**: `FRAMEWORK.md` line 1038 (§8.7, amended 2026-12-07): the question §8.7 left open "is answered by that
  paragraph". The destination went stale when §8.7 was amended after Batch 9 was sorted.
- **N-18**: L2-S32 (L2 file lines 1365 to 1369) already counts coverage, "a cost, never a requirement"; the row misses it.
- **N-54**: OQ-L3-5 item 5 (L3 file line 1651): "The similarity measure is not chosen here"; the item answers it.
- **N-99**: L3-S23's status (L3 file line 992): the relation's extension across several voices is carried UNSETTLED;
  the item bears on that open point.

The reader also could not check T29 (c) against `cowork_interface_questions_answers_2026_12_02.md`, which was not in
its packets; it is marked borderline, not failed.

## 5. What follows

1. **Under step 7, the six batches go back for re-checking:** Batches 6, 7, 9, 13, 16 and 24, 154 of the 441 rows.
2. **The rate.** 6 failures in 33 rows is 18%, with a 95% interval (Wilson) of about 9% to 34%. Two of the six kinds
   recur across batches: an item that answers a point our specification leaves open classed as an alternative path
   (N-54, N-99), and a missing destination (BS-2, N-18). Rows drawn from the other 16 batches passed, but at this rate
   errors of the same kinds in them are likely [reading]. Whether to re-check only the six batches, as step 7 says, or
   every batch, is not ruled.
3. **Not yet done:** the check of Batches 27 to 31's routing.

*Written 2026-12-09 by the Cowork sitting started on `records/cowork/progress.md`, model `claude-opus-5-5`.*
