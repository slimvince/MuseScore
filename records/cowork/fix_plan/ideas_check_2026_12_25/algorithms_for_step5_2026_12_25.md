# The algorithms for step 5 of 12, written out

25 December 2026. Material for the design in step 5. Nothing here has been run by us, and nothing is adopted.

**What this is.** Every part of Antigravity's architecture, with its inputs, rule or formula, numbers, output and source. Where the research only names a part, the original paper was used. Where no algorithm exists anywhere, the text says so.

**How it was made.** Four writers worked from the originals. Two others, who had not written them, compared about 1,000 statements with the sources and corrected them. Each part ends with what was checked, what was corrected and what could not be checked.

**Marks.** MISSING: in no source that was read. INFERRED: a step added by the writer, not from a source. Treat every INFERRED passage as a proposal.

**The research's own summaries of papers are not safe to build from.** Several state invented or wrong formulas (among them 057, 059, 060, 063 and 065). The parts say what is wrong.

## The two whole methods that compete with our design

- **P-X0 with P-A0** (part 1). The rules for passing notes are nearly complete. The rest rests on P-A0, where eight of nine scoring terms have no formula. So it cannot be built as a separate program from the text. It can be tried by putting its rules for passing notes on top of our own scoring.
- **P-H0** (part 2). No term has a formula. Its nearest published relative, Uehara 2024, has a formula for every probability, so the trial should be built from that.

## All 38 parts

15 are complete but for numbers or small details, 14 are partly written, 6 have no algorithm to build from, 3 are rules of format.

| Part | What it does | State | Where | Remark |
|---|---|---|---|---|
| L2-01 | A finite set of whole-passage readings | a rule of format, not an algorithm | part 1 |  |
| L2-02 | Key evidence over several passage lengths | complete, only numbers or small details missing | part 3 | Lieck and Rohrmeier |
| L2-03 | Key regions found by cutting the whole piece | complete, only numbers or small details missing | part 3 | Choi; 13 turnaround patterns are not held |
| L2-04a | Filter that admits candidate stretches | complete, only numbers or small details missing | part 2 | a method for text; no musical version is held |
| L2-04b | Search for the best whole passage | complete, only numbers or small details missing | part 1 | for one best path; the sum over readings is only partly written |
| L2-05a | Chord as root, type, bass, extension apart | complete, only numbers or small details missing | part 3 | Jiang 2019; made for sound recordings |
| L2-05b | Rebuilding an allowed chord from its parts | partly written | part 1 | and part 3; the rule for conflicts is missing |
| L2-06 | Checking that the parts of an answer fit together | complete, only numbers or small details missing | part 3 | the frog model; trained weights are not held |
| L2-07 | Cadential 6/4: one event with two descriptions | partly written | part 1 | the exact tests and the weight are missing |
| L2-08 | Ranked rival readings of a passage | a rule of format, not an algorithm | part 1 |  |
| L2-09a | Honest certainty across methods | partly written | part 3 | published formulas are held, none is chosen |
| L2-09b | Rule for showing several methods | partly written | part 3 | the order of the methods is missing |
| L2-10 | User settings turned into leanings | no algorithm exists to build from | part 3 |  |
| L2-11a | Passing notes explained after the choice | complete, only numbers or small details missing | part 1 | as published by Masada and Bunescu, for four kinds of note |
| L2-11b | Passing notes explained during the choice, all ways summed | partly written | part 1 | numbers and three small rules are missing |
| L2-12a | Shared meaning of chord, bass and function names | a rule of format, not an algorithm | part 1 |  |
| L2-12b | Translating other people's labels | partly written | part 1 | no table for any collection |
| L2-13a | Proposing where chords begin (for the grammar) | partly written | part 4 | no formula |
| L2-13b | Proposing chords (for the grammar) | partly written | part 4 | no formula |
| L2-13c | Proposing the bass (for the grammar) | partly written | part 4 | no formula |
| L2-13d | Proposing keys (for the grammar) | partly written | part 4 | no formula |
| L2-14 | Grammar that builds a tree of chords | complete, only numbers or small details missing | part 4 | Granroth-Wilding 2013 and Harasim 2018; the research itself chose no grammar |
| L2-15 | Meter and harmony found together | partly written | part 2 | two published methods; most weights are missing |
| L2-16 | Learned score for a stretch | complete, only numbers or small details missing | part 2 | Harana; one formula is unclear in print |
| L2-17 | From a graph network to a finished reading | no algorithm exists to build from | part 2 |  |
| L2-18 | Form and harmony decided together | no algorithm exists to build from | part 2 |  |
| L2-19a | Usual length of a chord | complete, only numbers or small details missing | part 2 | Uehara 2024; the research itself gives no formula |
| L2-19b | Staying in a key or changing it | complete, only numbers or small details missing | part 2 | Uehara 2024; the research itself gives no formula |
| L2-20a | Rules for roots and ornaments | complete, only numbers or small details missing | part 4 | Temperley, and Temperley and Sleator; no weights printed |
| L2-20b | Rules for Baroque functions | complete, only numbers or small details missing | part 4 | Illescas 2007; 38 rules are not held |
| L2-21 | Separate chord and key steps with a limited search | partly written | part 3 | McLeod and Rohrmeier 2021; the limit of the search is missing |
| P-A0 terms | Support for boundary, meter, key context, chord change, length | partly written | part 1 | eight of nine scoring terms have no formula |
| P-X0 whole | Order of steps, counting, ties, five comparison arms | partly written | part 1 | the note roles are nearly complete; the rest rests on P-A0 |
| P-B0 decision | Held harmony or new one | no algorithm exists to build from | part 3 | the deciding rule is missing |
| Pivot | Pivot chord inside the ranking | no algorithm exists to build from | part 3 | only questions are written |
| Layer 0 | Notes, voices, bass candidates, spellings | complete, only numbers or small details missing | part 4 | published methods for voices and spelling; the research only names them |
| Layer 1 | Beat, accents, possible boundaries, patterns | complete, only numbers or small details missing | part 4 | published methods for grouping; the research only names them |
| Layer 3 | Reduction, phrases, themes | no algorithm exists to build from | part 4 |  |


---

# Part 1 of 4: P-X0 with its reference method P-A0, and nine blocks

File names without a path are in /home/user/ms-antigravity. Short names used for places:

- **PA0** = PHASE6_PA0_C0_BASELINE_CONFIGURATION_REVISION_3_2026_11_23.md
- **NR** = PHASE6_PA0_DETERMINISTIC_NOTE_ROLE_BASELINE_2026_11_19.md
- **FZ** = PHASE6_PX0_CANDIDATE_SPECIFICATION_FROZEN_2026_11_23.md ("Revision 5")
- **R4** = PHASE6_PX0_PROPOSED_METHOD_SPECIFICATION_REVISION_4_DRAFT_2026_11_21.md (still in force for every rule FZ does not change, except the hard-expiry rule, the age caps, the chunk length L, and seam profile S-B; FZ §1.1). R4's own arm R4 is written "arm R4" below.
- **OD** = the PX0_OWNER_DECISION_*.md files

Marks: **MISSING** = not in any source I read. **INFERRED** = my own step, not in a source.

Neither method has ever been run. All numbers inside the worked examples are invented illustrations, as the sources themselves say.

**Order of this file:** P-A0, P-X0, L2-04b, L2-05b, L2-07, L2-11a, L2-11b, L2-12a, L2-12b, L2-01, L2-08, then a list of all missing items for P-X0.

---

### P-A0 Reference method: rank chord readings first, explain notes afterwards

**State:** partial. The structure is complete. The formulas inside eight of the nine scoring terms and all their weights are missing.

**Question it answers:** Which connected chord readings of a passage are best, when note roles play no part in the ranking?

**Inputs** (PA0 §2.1)

1. Layer 0: note IDs, onsets, offsets, spelling alternatives, ties, voices, bass evidence.
2. Layer 1: event boundaries, evidence for boundaries, metric status (which may be uncertain).
3. The chord vocabulary, the transition constraints, and the analytical profile S-A.
4. S = the selected passage. C = the notes the method may inspect. S lies inside C.
5. Harmonic labels only for training, never at analysis time.

**Symbols**

- X = the notes and Layer 1 evidence. H = one complete chord reading of C. It is an unbroken chain of labelled spans.
- z = one consistent choice of spellings, ties and voice links from Layer 0. The catalogue of z is finite.
- o = an "occurrence": the stretch, longer than zero, where one sounding note overlaps one chord span (or one phase of a cadential six-four). A tied note is one note. A re-attacked note is a new note (R4 §1).
- B = the additive log weight of H. p(z) = the notation prior.

**Rule or formula**

*Step 1. Grid and candidate spans* (PA0 §3, §7)

1. Grid = all admitted Layer 1 event boundaries in C, in order, plus the edges of C.
2. A candidate span is any interval between two grid points with length > 0 and at most 16 quarter notes.
3. The unfiltered reference uses all such spans.
4. P-A0 proper keeps only the spans that pass a learned, cautious filter (block L2-04a). This filter is the only difference between the two. Both use one set of weights, fitted once on the unfiltered spans.
5. The filter may not look at role labels, reference labels, or later results.

*Step 2. States* (PA0 §7)

Each span gets these fields:

| Field | Allowed values |
|---|---|
| root | 35 spelled roots: 7 letters × 5 accidentals (bb, b, natural, #, ##) |
| quality | major, minor, diminished, augmented triad; dominant 7, major 7, minor 7, half-diminished 7, fully diminished 7 |
| bass | root position, 6/3, 6/4, 4/2 |
| key | 12 major, 12 minor |
| function | I to VII, plus applied V and V7 to every degree whose diatonic triad is major or minor, except I |
| seam | none, or a licensed cadential six-four with phases 6/4 and 5/3 (see L2-07) |

- Every transition between states is legal. The exclusion list is empty (choice A-3). Unusual moves are only weighted down.
- There is no cap on the age of a span, a phase or a key.
- No "no chord" state is named. MISSING: what to do with silence.
- MISSING: whether function is computed from key and root or is a free field.

*Step 3. Weight of one reading* (PA0 §2.2, §4)

    Weight(H, z | X, C) = exp( B(H, z | X, C) ) * p(z)
    p(z) = u(z) / (sum of u over the catalogue),   u(z) > 0

    B(H, z) = boundary(H) + construction(H,z) + bass(H,z) + tonal_context(H)
            + transition(H) + duration(H) + metric(H) + seam_licence(H,z) + user_prior(H)

p(z) is applied once, outside exp(B). Catalogue rules: z is independent of H, S and roles; duplicate entries are merged; fixed notation has one z with weight 1 (R4 §6.1).

*Step 4. The nine terms and their owners* (PA0 §4)

Each piece of evidence may be used by one term only.

| Term (group in P-X0) | What it scores | What it may not use | Form of the term |
|---|---|---|---|
| boundary (G6) | Preference for placing a chord boundary at a grid point | Metric status, labels, note roles, melodic motion at the phase change of a seam | "Penalty vector". Contents MISSING |
| construction (G4) | Fit of sounding pitches and spellings to the chord: sum over occurrences of b(o,H,z) | Roles, credit for resolution or ornament | Sum is given. b itself MISSING. The example uses −0.5 per quarter note of non-member overlap |
| bass (G5) | Agreement of the sounding bass with proposed root and inversion, plus a preference among inversions | Function in place of bass evidence | "Coefficients and second-inversion penalty". Form MISSING |
| tonal_context (G3) | Local key, its persistence, legal key changes | A hard global key | "Persistence and modulation penalties". Form MISSING |
| transition (G1) | Fit of neighbouring chord/function states | A second boundary reward; the arrival of 5/3 inside a seam, which scores 0 | A matrix. Its index and values MISSING |
| duration (G2) | Preference for span length in quarter notes | Note-role duration, tempo | "Distribution coefficients". Family MISSING |
| metric (G6) | All metric evidence for boundaries and spans | A fixed metre where Layer 1 is unsure | Alignment weights. Form MISSING |
| seam_licence (G7) | A constant L_seam when the yes/no tests of L2-07 pass, else 0 | 4–3 or 6–5 motion, any melodic motion, the arrival of 5/3, any weighted copy of other evidence | Complete. L_seam MISSING |
| user_prior (G8) | User context | – | Fixed at 0 |

p(z) is group G9.

Special rules for a licensed seam (choices A-2 and §7):

- Its bass is judged as root position of V, so it has no second-inversion penalty. This holds only while the licence is valid.
- 6/4 and 5/3 are one span for duration. The phase change costs nothing.

*Step 5. Score, ranking, tail* (PA0 §2.3, §6)

1. Score(H) = sum over z of exp(B(H,z)) * p(z).
2. Readings that are the same on S are grouped and their scores summed (see L2-08). Rank the groups by the sum.
3. Changing S while C stays fixed changes no value of B.
4. Report filter loss, search loss and the unshown share separately. Never treat removed candidates as having weight zero. Without an unfiltered run, the filter loss is reported as "unknown".
5. If no complete chain exists, return `no_complete_reading`.

*Step 6. After ranking:* run L2-11a to explain the notes. It may not change spans, weights, order, ties, slots or tail.

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| maximum span | longest span | 16 quarter notes | declared (PA0 §7) |
| time unit | – | quarter note | declared |
| user_prior | – | 0 | declared |
| filter cut-off and weights | L2-04a | MISSING | to be fitted in training |
| u(z) | notation weights | MISSING | to be frozen with the Layer 0 catalogue |
| weights of boundary, construction, bass, tonal_context, transition, duration, metric | – | MISSING | to be fitted in training |
| L_seam | seam constant | MISSING | to be declared |

MISSING: the fitting method itself (objective, regulariser). A published candidate is in L2-04b.

**Output:** ranked readings on S. Each has spans, chord, root, bass, key, function, seam account, evidence, search status and lost share.

**Hand example in the source** (PA0 §8; invented values)

- 4/4, bar line at time 1. C = [0,3), S = [1,3).
- C3 [0,1) then G3 [1,3). Tenor G3 [0,3). Alto E4 [0,2) then D4. Soprano C5 [0,2) then B4.
- Values: beat 1 = +0.2; non-member = −0.5 per quarter; second inversion = −0.2; I to V = 0; I to I6/4 = −0.5; L_seam = +1.0.

| Reading of [1,3) | Sum | exp |
|---|---|---|
| Seam | +1.0 + 0.2 = +1.2 | 3.320 |
| I6/4 then V | −0.2 − 0.5 + 0.2 = −0.5 | 0.607 |
| V throughout (E4 and C5 are non-members for one quarter each) | −1.0 + 0.2 = −0.8 | 0.449 |

If the soprano goes to E5 instead of B4, the seam falls to +0.7. The reason is pitch fit of the 5/3, not motion. I recomputed the three exponentials.

**Reported result:** none. The acceptance gates for a later test are in PHASE6_FALSIFICATION_AND_INTEGRATION_PROTOCOL.md §6.1: survival of allowed segments and of complete paths ≥ 99% pooled and ≥ 97% in each stratum; loss in F1 and top-1 better than −1.0 percentage point (lower 95% bound); cost of filtering not above the unfiltered run.

**Source:** PA0 §§1–10. **Errors found in the folder's own summary:** none in the formula. Caveat: the author of Revision 3 had reviewed Revision 2, so the review is not independent (PA0 header, §10).

**What must be decided before it can be built for us**

1. The function b(o,H,z), and the form of the other terms.
2. The numbers, and what they are fitted on.
3. The exact yes/no tests of the seam (L2-07).
4. Silence, and chords longer than 16 quarter notes. PA0 §7 makes every transition legal (its exclusion list is empty). INFERRED: in P-A0 a longer chord is therefore read as two or more equal neighbouring spans, each charged as its own span. For P-X0 the sources are unclear: R4 §6.1 says "no self-transition", but that sentence belongs to the chunk rule, which FZ switches off (FZ §1.1, §8).
5. Which combinations of root, quality, bass, key and function are allowed (L2-05b).

---

### P-X0 Rank chord readings while keeping several note roles open

**State:** partial. The role layer is complete except numbers and three small rules: the scale for "step", which chord counts when a resolution falls on a chord change, and which patterns make a dependency. The whole reuses P-A0's B unchanged, and B has missing forms.

**Question it answers:** Does the choice of chords improve if each note's possible roles are weighed during ranking, not after it?

**Inputs:** the same as P-A0. No reference analyses, no observed role labels, no notes beyond C (R4 §1). Plus W (search horizon) and V (number of open expectations allowed).

#### 1. The formula (FZ §3.1)

    Weight(H, z, r | X, C) = exp( B(H,z) ) * p(z) * q(r | H,z) * exp( Delta(H,z,r) )

    q(r | H,z) = product over occurrences o of  share( r_o | row(o,H,z) )
    Delta      = sum over o of I_fit(o)  +  sum over observed relations e of I_rel(e)

- r = one attempted role for every occurrence. r_o = the role tried for occurrence o.
- B and p(z) are exactly P-A0's (decision OD-5, "B-same").
- share = the prior share from the row table in section 4.
- Constraints: a(o) ≥ b(o) and I_rel ≥ 0, so Delta ≥ 0 (FZ §3.3).

#### 2. Candidate spans and state

- Spans, vocabulary, transitions, key and seam states are P-A0's. No age caps (FZ §6.2).
- H covers C without gaps. A role choice never adds, removes or changes a chord candidate.
- An occurrence key = stable note ID + start of its chord span or phase in C. If the true start lies left of C, use a "left edge" marker (R4 §3.1).

#### 3. Melodic terms (FZ §2.1)

- The partner of a note is the next or previous sounding note **in the same linked voice** in z.
- **Step** = one diatonic degree on the declared spelled scale, with direction and octave kept.
- **Leap** = two or more degrees.
- A repeated pitch is neither.
- A chromatic change on the same letter (C to C#) is not a step. Such a note is reported as `unknown`.
- MISSING: which scale is used for the step. It matters for raised 6 and 7 in minor and for augmented seconds. INFERRED simplest reading: count letter names.

#### 4. Which row applies, and the prior shares (FZ §2.2, §2.3; OD-6)

Choose one whole row for each occurrence **before** any role is tried. The choice uses only H, z, C and W. It never uses the outcome of a role. Test in this order:

1. **K5** – the note is the fourth or sixth of the 6/4 phase of a licensed seam. This wins over chord membership.
2. **K1** – attacked, chord member.
3. **K2** – carried over from before, chord member.
4. **K3** – carried over, not a member.
   - *K3 edge* applies if (a) the preparation in the previous chord cannot be seen because of the left edge of C, or (b) no resolution partner can be seen before the right edge cuts a search that is still open. For (b) ignore V but respect W. A known contrary next note, or a window already completed inside C, does not trigger (b).
   - Otherwise *K3 ordinary*.
   - An unreadable end may count as censored, with its own token (R4 §2.2).
5. **K4r** – attacked, not a member, and the same pitch was struck just before it across a real chord boundary, visible in C.
6. **K4** – any other attacked non-member. A re-attack at the left edge with no visible support also goes here.

| Row | Roles that may be tried | Q-equal (primary) | Q-judgement (second run, fixed in advance) |
|---|---|---|---|
| K1 | chord-support, unknown | 1/2 each | .90, .10 |
| K2 | chord-support, pedal, unknown | 1/3 each | .80, .10, .10 |
| K3 ordinary | suspension, retardation, pedal, unknown | 1/4 each | .50, .20, .10, .20 |
| K3 edge | suspension, retardation, pedal, unknown | 1/4 each | .40, .15, .10, .35 |
| K4 | passing, neighbour, anticipation, appoggiatura, unknown | 1/5 each | .25, .25, .10, .15, .25 |
| K4r | passing, neighbour, anticipation, appoggiatura, suspension, retardation, unknown | 1/7 each | .20, .20, .10, .10, .15, .10, .15 |
| K5 | seam-displacement, unknown | 1/2 each | .90, .10 |

- The judgement shares are the project's musical opinion. They are not fitted.
- A fitted version (Q-fitted) is not available, because no independent role labels were found (R4 §8). The estimator sketched there: per row, (count + 1) / (sum of counts + number of roles).

#### 5. The role table, row by row

Sources: FZ §2.1 table and text; R4 §2.1. "Required" relations must hold. "Optional" ones may add credit but can never make the role fail.

| Role | Allowed rows | Required | Optional | Credit |
|---|---|---|---|---|
| chord-support | K1, K2 | nothing. The note is a chord member | – | 0 |
| passing | K4, K4r | step in; step out in the same direction | metrically weak place (recorded, factor 1) | I_fit; approach and departure credit |
| neighbour | K4, K4r | step in; step back to the starting pitch | metrically weak place (recorded, factor 1) | as passing |
| suspension | K3, K4r | preparation (below); then step **down** to a member of the current chord | bass position reported | I_fit; preparation; resolution |
| retardation | K3, K4r | preparation; then step **up** to a chord member | bass position reported | I_fit; preparation; resolution |
| anticipation | K4, K4r | the pitch comes before the chord change and is a member of the following chord. *Held:* the same note's next occurrence. *Repeated:* the next adjacent note at the same pitch when the next chord enters | – | I_fit; arrival credit |
| appoggiatura | K4, K4r | attacked non-member; leap in; step out to a chord member | metric accent (recorded, factor 1) | I_fit; approach; resolution |
| pedal | K2, K3 | the same pitch and note continues from its immediately preceding occurrence across a real change of root or function; at the left edge this may be censored (R4 §2.1). A phase change inside a seam is not enough | bass position reported | a_pedal and I_rel(pedal), both pending |
| seam-displacement | K5 | step **down** to the correct third or fifth of the licensed 5/3, over the same bass | preparation, same test as suspension | preparation; resolution. No I_fit, because the note already fits the surface chord |
| unknown | all | nothing | – | 0. Keeps a record of what was tried |

**Preparation test.**

- *Tied:* the previous occurrence of the same note was a member of the previous chord.
- *Repeated:* a different note, immediately before, with the same spelled pitch and in the linked voice. It ends at the chord boundary and was a member of the previous chord.

**Escape tone** (step in, leap out the other way to a member): checked and written in the record only. It gets no share and no credit, and is reported as `unknown` (OD-4).

**Limits that follow from the table** (INFERRED from the rows; not stated as problems in the source):

- A non-member carried over a chord change cannot be passing, neighbour or anticipation (K3 does not list them).
- An attacked chord member cannot be a pedal (K1).
- Chromatic passing notes on the same letter are never explained.
- "Current chord" for the suspension: if the chord changes at the moment of resolution, the source does not say which chord counts. MISSING. García p. 12, Ex. 1.9 shows such cases, where the bass changes before the suspension resolves.
- A decorated or delayed resolution fails the template (admitted in R4 §2.1).
- The source does not require the neighbours of a passing or neighbour note to be chord members. Masada & Bunescu do (see L2-11a).

#### 6. Fit credit and relation credit (FZ §3.3)

1. b(o,H,z) = the note's plain fit in `construction`. a(o) = its fit as a recognised ornament.
2. I_fit(o) = a(o) − b(o,H,z), only if o is a non-member, its role survives, and **all** required relations are observed. Otherwise 0. This replaces the non-member penalty; it does not add to it.
3. For chord members and `unknown`, a = b, so I_fit = 0.
4. I_rel(e) = log credit for one observed relation: preparation, resolution step, approach, departure, pedal continuity.
5. Metric observations get factor 1 (log 0). The `metric` term of B already owns that evidence.

#### 7. Status of each relation (FZ §3.4; OD-3b)

| Status | When | Effect on the attempted role |
|---|---|---|
| observed | all evidence is inside C | credit is given |
| censored | evidence lies outside C or cannot be read | role survives; credit for observed relations only; no I_fit |
| `not established within the declared search horizon` (`horizon_unreached`) | W ran out first | role fails |
| absent | a contrary event is known, or the whole window was seen without the event | role fails |
| overflow | no free slot among the V slots | role fails |

- The effects are for **required** relations. A failed optional relation earns 0 and does not fail the role.
- **When a role fails:** cancel all its credits, also a preparation already seen. Count it with `unknown`. It keeps its prior share. Its attempted name and statuses stay in the record.
- MISSING: how to know that an edge of C is the true end of the piece. R4 §6.2 says the input must say so; a true end gives `absent`, a cut gives `censored`.

#### 8. Horizon W, slots V, and order of events (FZ §6.1, §6.3; R4 §6.2)

1. W is counted in notated beats from the Layer 1 beat map. Beats add up across metre changes, with fractions. Example unit: a dotted quarter in compound 6/8.
2. For each open expectation look ahead from its start. If a region without usable beats begins before the deadline, use the other clock for the **whole** expectation: count attacks in the same voice. The W-th attack is still in time.
3. A voice that stays silent remains open until the edge of C or the declared end of the piece.
4. A partner exactly at the deadline inside C is in time. A deadline exactly at the right edge of C (which is excluded) is censored.
5. The 5/3 phase of a seam is tracked in H. It uses no slot and no W.
6. At one time point, do these in order:
   1. arrival of the 5/3 phase in H;
   2. observed partners and decisive contrary events; close those roles and free their slots;
   3. expectations whose W has run out;
   4. new expectations, admitted until V is full. Sort key: (start time, kind, canonical note order, occurrence key, position in template, target). Kind order: preparation, resolution, approach, departure/return, arrival, pedal. Canonical note order: onset, staff, voice, pitch, unique ID.
7. Expectations not admitted become `overflow`. No retry. The chord candidate itself does not fail.
8. Facts already known when looking back need no slot. Two identical expectations may share a slot.

#### 9. Doubled voices (FZ §3.5; R4 §3.4)

1. Remove credits of failed roles first.
2. Group surviving relations that have the same: source boundary, target boundary, spelled interval with direction, source and target pitch classes, relation kind, phases, and role.
3. Count one shared piece of evidence once.
4. Divide the log credit by the number of surviving copies in the group.
5. I_fit is not divided. It stays per occurrence.

Check in R4 §A.6: C5–B4 doubled by C4–B3 in ordinary V, with the older R4 shares. P = 2 × (.36×12 + .48×6 + .16) = 14.72. Without grouping it would be 32.

#### 10. Pooling and ranking (FZ §5.3–5.4; R4 §5.1, §5.3; OD-1 = "P2")

- F(h) = sum of exp(B)·p(z) over all (H,z) that show chord reading h on S.
- M(g) = sum of Weight over all derivations in role class g.
- P(h) = sum of M(g) over the classes g under h. P(h)/F(h) = the lift from roles.

Two signatures decide what counts as "the same":

- **Chord signature** (eta): the successive states, phases and intervals on S; whether they continue past the edges; and dependencies the claim needs (licensed seam, named cadence, ii–V–I, pivot). No roles. A plain local V that claims no cadence does not depend on a later I.
- **Role signature** (pi): eta plus, for the K3, K4, K4r and K5 occurrences on S, the occurrence key, the role, and its partners. Also K2, but only when a member pedal spans an observed change of root or function. All other member roles are background record. Failed roles count as `unknown` and make no new class.

Ranking:

1. Rank the chord signatures by P(h).
2. Inside each chord signature rank the role classes by M(g).
3. A tie is reported as a tie. For display order only: higher P, then higher F, then fewest charged chord boundaries in C (of the witness), then canonical order (time, state/role catalogue order, note IDs).
4. The witness is the single derivation with the highest weight. Its weight is not the class mass.
5. The other ranking (P1: rank role classes directly by M) is kept as a diagnostic view.

**Tail mass** at a stated level = 1 − (weight shown / total weight). Never count a chord reading and its own role classes together. Loss from filtering or pruning is reported apart from this.

**Display extent D:** the smallest unbroken interval that contains S and every grid cell that directly proves a claim. Cells: the onset cell of an arrival or resolution; the last cell before and the first after a carry; the target cells. Censored evidence adds nothing. S ⊆ D ⊆ C. Changing S or D changes only the display.

#### 11. Search (R4 §6.3)

No compact recursion exists in the source. It gives a correct but possibly large reference:

    for each complete chord reading H of C (legal spans, no gaps):
      for each z in the catalogue:
        base = exp(B(H,z)) * p(z)
        find the occurrences; fix the row of each (section 4)
        start one branch with weight = base
        walk through the events in time order (section 8):
          at each new occurrence split the branch:
             one branch per role in its row, weight *= share
             record its relations as provisional; open expectations (slots V, clock W)
          settle expectations as they are met, contradicted or time out
        at the end of C, for each branch:
          still-open expectations -> censored (at a declared true end of the piece: absent, R4 §6.2)
          cancel all credits of failed roles
          group doubled relations; add I_fit and I_rel; weight *= exp(Delta)
          add weight to M(role class) and P(chord signature); keep the largest as witness
    rank as in section 10

Alternative in the source: a forward sum over grid time that carries the full record: grid time; z; previous and current state; bass; seam; sounding notes and their earlier membership; earlier notes within W; open attempts with status, time left and slot order; provisional credits; signature records.

- **Merging rule:** two partial histories may be added only if every possible continuation charges them the same. A history with an observed preparation may not merge with one whose preparation failed.
- The source proves only that the search is finite. It gives no cost bound. Any faster version must be checked against full enumeration on small cases.
- `unknown` is always possible, so role choices never remove a chord reading.

INFERRED shortcut, useful for a builder: with H and z fixed, no overflow, no doubled relations, and no preparation or motion used by two notes, roles of different notes are independent. Then

    P-contribution(H,z) = exp(B) * p(z) * product over o of [ sum over r of share(r) * exp(Delta_o(r)) ]

So each note adds one average factor. These exceptions (slots, doubling, shared evidence that is counted once: FZ §3.5, R4 §3.1) couple the notes and need the full walk. INFERRED also: grouping by role class still needs the separate terms.

#### 12. Comparison arms (FZ §5.1–5.2; R4 §5.1–5.2)

| Arm | Weight | What it returns |
|---|---|---|
| R0 | exp(B)·p(z) | chord readings only |
| R1 | same as R0 | copies R0 completely (order, ties, slots), then attaches fixed-rule note explanations (L2-11a). Its adapter `PA0-seam-display-v3` adds a separate seam label for the covered fourth and sixth, and may record `horizon_unreached` |
| R2 | exp(B)·p(z)·exp(Delta(f)) | f = one role per note by a fixed order |
| R3 | exp(B)·p(z)·max over r of exp(Delta(r)) | the single best role set. No shares. On a tie `unknown` comes first |
| R4q | exp(B)·p(z)·q | shares only, Delta = 0. Always gives P = F |
| R4 | exp(B)·p(z)·q·exp(Delta) | the full method |

**The R2 choice f.** Look at the templates allowed by the row, using W, before slots are handed out. A template qualifies if all required relations are observed or censored **and** at least one relation (also an optional preparation) is observed. Take the first that qualifies:

seam-displacement > suspension > retardation > anticipation > pedal > neighbour > passing > appoggiatura.

If none qualifies: chord-support in K1 and K2, else `unknown`. Fix the choice before slots are applied. If it then fails, do not try the next one.

**What each contrast measures** (R4 §7): R1−R0 = explanations change nothing. R2−R0 = role evidence. R3−R2 = way of choosing one role. R4−R3 = sum with shares against one best choice (it cannot separate the two effects). R4q = shares alone.

#### 13. Worked example from the folder

Sources: FZ Annex A; PHASE6_WORKED_COMPARISON_CADENTIAL_SIX_FOUR.md.

**Music.** C major, 4/4, bar line at 1. C = [0,3), S = [1,2). C3 and E4 on [0,1). C5 on [0,2), tied over the bar line. G3 on [1,3). B4 and D4 on [2,3). Link C5 to B4. W = 2 beats, V = 4, one z with p = 1. The sixth over G is left out in this example.

**Invented base values.** Start at 16. Multiply by 1/2 for each charged boundary, for each beat of a non-member, and for each beat of wrong bass. Seam licence × 1.

**Invented role values.** Ornament re-fit × 2, preparation × 1.5, resolution × 2, pedal × 1.

| Reading | Base F | Row of C5 | Average role factor | P-X0 mass |
|---|---|---|---|---|
| A: I, then V on [1,3) | 16·½·½ = 4 | K3 ordinary, 1/4 each | suspension 2·1.5·2 = 6; retardation fails = 1; pedal 1; unknown 1; average 9/4 | 9 |
| B: I, I6/4 on [1,2), V | 16·½·½ = 4 | K2 member | 1 | 4 |
| C: I, seam on [1,3) | 16·½ = 8 | K5, 1/2 each | displacement 1.5·2 = 3; unknown 1; average 2 | 16 |
| D: I on [0,2), then V | 16·½·½ = 4 | K2 member | 1 | 4 |

- **P-A0 order:** C 8; then A, B and D tied at 4.
- **P-X0 order:** C 16; A 9; B and D tied at 4.
- C splits into a displacement class 12 and an unknown class 4.
- B and D each split into a G3-pedal class 4/3 and a pooled class 8/3.
- If C and A are shown, the tail is 8/33 = 24% (my calculation).

All arms on this example. The R4q row is F by rule. R2 and R3 match R4 §A.2, Table A2a. The Q-judgement row is my calculation from the fixed shares.

| Arm | A | B | C | D |
|---|---|---|---|---|
| R0, R1, R4q | 4 | 4 | 8 | 4 |
| R2, R3 | 24 | 4 | 24 | 4 |
| R4, Q-equal | 9 | 4 | 16 | 4 |
| R4, Q-judgement | 14 | 4 | 22.4 | 4 |

So with one fixed or best role (R2, R3), the seam and ordinary V tie. The lead of the seam in arm R4 depends on its base and its larger share.

**Second check in the folder** (PHASE6_WORKED_CHECK_EXCHANGED_UPPER_VOICES.md). Uses the P-A0 example, two moving voices.

| Reading | P-A0 | Direct links (C5–B4, E4–D4) | Exchanged links (C5–D4, E4–B4) |
|---|---|---|---|
| Seam | 3.320 | 3.320 · 2² = 13.280 | 3.320 |
| V | 0.449 | 0.449 · ((3·e^0.5 + 3)/4)² = 1.773 | 0.449 |
| I6/4 then V | 0.607 | 0.607 | 0.607 |

With exchanged links no voice makes the needed step, so nothing is earned.

**Edge check** (R4 §A.3, §A.4, older shares): a right cut just after the preparation gives the seam 8 × (.9×1.5 + .1) = 11.6. Preparation is credited; resolution is not.

#### Parameters of the role layer

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| shares | prior per role | given in section 4 | owner decision OD-6 |
| W | horizon | MISSING (example 2 beats) | to be chosen |
| V | slots | MISSING (example 4) | to be chosen |
| context margin | how far C extends beyond S | MISSING | to be chosen |
| a(o) | ornament fit | MISSING (example factor 2) | parameter file |
| I_rel | preparation, resolution, approach, departure, arrival | MISSING (examples 1.5; 2; 1; 1; 1) | parameter file |
| a_pedal, I_rel(pedal) | pedal | MISSING (example 1) | decision O-1: left pending |
| B weights, u(z), L_seam | from P-A0 | MISSING | see P-A0 |

#### Owner decisions behind the text (all dated 21 or 23 Nov 2026)

| Decision | Result |
|---|---|
| OD-1 | Rank harmonies first, roles inside them (P2) |
| OD-2 | Motion in a cadential six-four earns credit only through roles (S-A). The rejected option S-B gave resolution credit to the seam itself |
| OD-3 | W in notated beats with the same-voice fallback; running out of W is its own status, not "absent" |
| OD-4 | Add appoggiatura and retardation; escape tone only recorded |
| OD-5 | Reuse P-A0's B unchanged |
| OD-6 | Equal shares first; judgement shares as a second run |
| O-1 | Pedal numbers stay open |

**Output:** for each shown reading: chord signature and P; leading role class and M; other relevant classes; tail; evidence, statuses, parameter file, search limits; the diagnostic P1 view. Six protected test cases must be logged (FZ §6.4): different tempo maps for the same notation; the same held note with sparse and dense other voices; a real relation beyond W; an edge before the relation; a known ending without the relation; and a passage without metre.

**Reported result:** none. The comparison (C7) is reserved and has not run. The arithmetic shows only what the rules do.

**Source:** FZ §§1–8 and Annex A; R4 §§1–7 and Annex A; OD files. Reviews: INDEPENDENT_FREEZE_REVIEW (not ready, D-1 to D-5), then INDEPENDENT_FINAL_FREEZE_REVIEW (R-1 to R-4, O-1), then INDEPENDENT_FREEZE_ACCEPTANCE (accepted, small corrections E-1 to E-3). The reviewers were Claude models, not outside experts.

**Errors found in the folder's own summary**

1. The block list (antigravity_blocks_2026_12_25.csv, L2-11b) says all shares are missing. The shares are given, in two versions. Only the weights are missing.
2. PHASE6_FALSIFICATION_AND_INTEGRATION_PROTOCOL.md (table row C7) still says comparison C7 waits for a review of Revision 1. The row is old, and a note at the top of the same file (line 7, 2 December 2026) says so.
3. Not an error, but a trap: R4 still says `expired`. FZ replaced it by `horizon_unreached`. The effect on the weight is the same; only the reported meaning differs.

**What must be decided before it can be built for us**

1. All of P-A0's open points.
2. W, V and the size of C.
3. a(o) and every I_rel, or a way to fit them.
4. The scale used for "step".
5. The chord used when a resolution falls on a chord change.
6. Whether approach and departure notes must be chord members.
7. The list of named patterns (cadence, ii–V–I, pivot) that make a dependency. R4 §5.3 says the profile must declare them. MISSING.
8. Whether equal shares are acceptable. INFERRED concern: every extra failing role lowers the average factor. In K4r one well-supported suspension with factor 6 gives only (6+6)/7 = 1.71.

---

### L2-04b Search for connected readings through a passage

**State:** complete except numbers for one best path. Partial for our needs, because the sum over readings that agree on S, and the n-best list, are not written out.

**Question it answers:** Given allowed spans and their scores, which complete chains of spans are best, and what is their total weight?

**Inputs:** grid points 0..n of C; allowed spans; state set Y; a score for each span and each transition.

**Rule or formula**

Symbols: i = position (event index, 1..n). y = label of the last segment. y' = label before it. l = segment length in events. L = maximum length. f = segment features, w their weights. g = transition features, u their weights. x = the notes.

*A. Best path* (Masada & Bunescu, arXiv version, eq. 9, p. 3; same as Sarawagi & Cohen 2004, eq. 4, p. 3):

    V(i,y) = max over y', 1<=l<=L of  V(i-l, y') + w·f(<i-l+1, i>, y, x) + u·g(y, y', x)
    V(0,y) = 0;   V(j,y) = -infinity for j < 0
    best score = max over y of V(n,y);  store the winning (l,y') and trace back

*B. Total weight* (Sarawagi & Cohen 2004, §2.4):

    alpha(i,y) = sum over d=1..L, y' of  alpha(i-d, y') * exp( W·g(y, y', x, i-d+1, i) )
    alpha(0,y) = 1;  alpha(i,y) = 0 for i < 0;   Z = sum over y of alpha(n,y)

Here W is the weight vector and g the joint features. INFERRED: use one single start node. With alpha(0,y) = 1 for every y, each path is counted once per possible start label if the first transition ignores that label.

*C. Search after filtering* (Zaratiana et al. 2023, §3.1, eq. 10, Algorithms 1 and 2, PDF pp. 4–5):

1. Keep a span if its best label is not "null".
2. Join span s' to s if s' ends before s starts and no kept span lies wholly between them.
3. Add a start and an end node. Take the sum (Algorithm 1) or the maximum (Algorithm 2) along this graph in time order. Cost: O(nodes + edges).
4. INFERRED for music: chords must cover the passage, so join only spans that touch (next start = this end). Otherwise gaps would be allowed.

*D. For P-A0* (INFERRED assembly from PA0 and R4):

1. Position = grid point. Limit = 16 quarter notes, not a number of events.
2. State = root, quality, bass, key, function, seam. First-order transitions are enough for B.
3. Score of a span = construction + bass + duration + metric + boundary + seam_licence. Score of a join = transition + tonal_context.
4. Run B once per z, with p(z).
5. For the total weight of one selected reading h on S: run B while allowing on S only the states and boundaries of h; leave the rest of C free. Repeat per candidate h.
6. Run A for the witness.

MISSING: which candidates h to try in step 5; an n-best rule; any beam; the tie rule inside the search. For ties R4 §5.4 gives fewest charged boundaries, then canonical order.

**If no path reaches the end:** return `no_complete_reading` (PA0 §5.3).

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| L (Masada) | longest segment | 20 events | set by the authors; the same published text says longer training segments were cut to L, and equal neighbours merged after decoding |
| maximum span (P-A0) | – | 16 quarter notes | declared |
| w, u | weights | MISSING for us; learned in the papers | conditional likelihood (Masada); same idea in Sarawagi & Cohen |

**Output:** ranked complete chains with score, total weight and search status, or a no-path result.

**Reported result** (Masada & Bunescu 2019, Table 2; full chord labels, no keys or Roman numerals)

| Music | Event accuracy % | Segment F % |
|---|---|---|
| Bach chorales (BaCh) | 83.2 | 77.5 |
| TAVERN | 78.0 | 64.0 |
| Kostka-Payne excerpts | 73.0 | 53.0 |
| Rock | 70.1 | 55.9 |

Compared system HMPerceptron: 77.2/69.9; 57.0/22.5; 72.9/45.4; 61.3/34.6. Zaratiana's figures are for names in text, not music.

**Source:** external_documents/masada-bunescu-2019.pdf (TISMIR 2(1)) and its arXiv version; Sarawagi & Cohen 2004; Zaratiana et al. 2023; Muis & Lu 2016.

**Errors found in the folder's own summary**

*AUDIT_REPORT_057 (Zaratiana):*
1. It invents a pruning threshold (tau, theta or top-k). The paper keeps a span when its best label is not null.
2. It gives a wrong segment feature (joined, difference and product of the end vectors). The paper sums token vectors (eq. 9).
3. It adds a weight lambda to the loss. The paper adds the two losses plainly (eq. 12).
4. It gives beta in [0.1, 0.3]. The paper tunes it in ]0, 1].
5. It requires spans to touch. The paper allows gaps.
6. It calls the method convex. The paper makes no such claim; it trains BERT.
7. Its results table is wrong. Paper, CoNLL F: CRF 92.75, Semi-CRF 91.42, filtered 93.89. Audit: 91.85, 91.24, 94.35. OntoNotes in the paper: 89.57, 89.34, 91.00.
8. The factor 137 is for decoding only. The overall factor is 6.3 (OntoNotes, against Semi-CRF).
9. Note: the paper's abstract and its own table swap the gains over CRF and Semi-CRF.

*AUDIT_REPORT_002 (Masada):* it gives the weak semi-CRF cost as O(n·L·|Y|²). Muis & Lu give O(n·|Y|² + n·L·|Y|). It also says the TISMIR version is not held; it is.

*antigravity_blocks_2026_12_25.csv, L2-04b:* "limits not chosen". One limit is chosen: 16 quarter notes (PA0 §7).

*SPEC_PROPOSAL_L2_Joint_Engine.md §4.1:* its pseudocode keeps only the maximum, uses an undefined `tau` and undefined scores, and claims linear time. Do not build from it.

**What must be decided before it can be built for us:** grid density and state count; the n-best method; whether filtering is needed at all for short passages; how to handle chords longer than the maximum.

---

### L2-05b Allowed chords: from separate fields to legal chord candidates

**State:** complete except numbers as a published dictionary method for audio. Partial for our vocabulary: the list of field values is given, the rule for conflicts is missing.

**Question it answers:** Which combinations of root, quality, bass and extensions are real chords, and which one fits the separate field estimates best?

**Inputs:** a probability for every value of every field, per time step; a dictionary of allowed chords.

**Rule or formula**

*A. Published method* (Jiang et al. 2019, "Large-vocabulary chord transcription via chord structure decomposition", §3.1–3.3, pp. 645–648)

1. Split each chord C into six parts:
   - c1 = root + triad: N, or 12 roots × {maj, min, sus4, sus2, dim, aug}
   - c2 = bass: {N, 12 pitch classes}
   - c3 = 7th: {N, 7, b7, bb7}
   - c4 = 9th: {N, 9, #9, b9}
   - c5 = 11th: {N, 11, #11}
   - c6 = 13th: {N, 13, b13}. Sixths are written as 13ths.
   - Index of c1 = (TriadIndex − 1) × 12 + RootIndex + 1.
2. A network gives a_k(t,i) = probability of value k for part i at time t.
3. Score a dictionary chord C at time t (eq. 4): phi(C, t) = product over the six parts i of a_{c_i}(t,i).
4. Smooth over time (eqs. 3 and 5): P(C_1..C_T) ∝ phi(C_1,1) × product over t = 2..T of psi(C_{t−1},C_t)·phi(C_t,t), with psi = exp(−d) if the chord changes, else 1.
5. Find the best sequence by Viterbi. Only dictionary chords can appear, so an illegal combination is never produced.
6. Class weight in training (eq. 6): w_k = min( (n_k / max n)^(−gamma), w_max ), with n_k = count of class k.

Dictionary: 25 qualities × 12 roots + N = 301 chords. Qualities: maj, min, aug, dim; maj/3, maj/5, min/b3, min/5; maj7, 7, min7, dim7, hdim7; maj9, 9, min9, 11, 13; sus4, sus2, sus4(b7); maj/2, maj/b7, min/2, min/b7.

*B. The project's own list* (PA0 §7): 35 roots × 9 qualities × inversions, 24 keys, functions I to VII and applied V/V7. PHASE6_PN0_A1_PRIMARY_CONFIGURATION_2026_11_19.md says only that illegal combinations are absent from the lattice. MISSING: the list or rule that says which are illegal.

*C. Rule set to close the gap* (INFERRED, simple music theory; not in the folder):

1. 4/2 only with a seventh chord. This gives 35 × (4×3 + 5×4) = 1120 chord-with-bass states.
2. The bass is the chord note named by the inversion, with its spelling fixed by root and quality.
3. Drop roots whose chord notes would need more than two accidentals.
4. The function must agree with key and root.

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| d | cost of a chord change | 30 | paper §3.2.2, p. 646 |
| gamma, w_max | class weighting | 0.5, 10 in the main system | compared in Table 2 |
| our legality list | – | MISSING | – |

**Output:** legal chord candidates with a score. The block does not estimate the fields itself (PHASE6_INTERNAL_ATOM_INDEX_2026_11_20.md, L2-05b).

**Reported result:** 1217 songs, **audio** of popular music, 5-fold. Table 2:

| (gamma, w_max) | Frame accuracy | Mean class accuracy |
|---|---|---|
| no re-weighting | 0.7719 | 0.3475 |
| (0.3, 10) | 0.7609 | 0.3745 |
| (0.5, 10) | 0.7459 | 0.4022 |
| (0.7, 20) | 0.7146 | 0.3738 |
| (1.0, 20) | 0.6577 | 0.3832 |

**Source:** external_documents/LARGE-VOCABULARY CHORD TRANSCRIPTION VIA CHORD.pdf. Related warning: Nápoles López's 2023 thesis (reading note in reading_pass/extracts) reports §4.2.3 a likely error in augmented-sixth inversions, and §7.3 a rule that forces a tonicisation when a chord is outside the vocabulary. Mark such forced results.

**Errors found in the folder's own summary (AUDIT_REPORT_063):**
1. c1 is given as 25 classes (N, major, minor), 52 outputs in all. The paper's six triad types give 6×12+1 = 73 for c1 alone.
2. "1,186 songs, jazz and pop" is wrong. The paper has 1217 songs.
3. The benchmark table (84.3, 82.1, 70.8, 63.8; +12.5; +15.2%) is not in the paper.
4. The comparison with "Micchi 2017" is not in the paper.
5. The observation function is phi, not psi.

**What must be decided before it can be built for us:** the legality list; augmented sixths, sus chords, ninths and incomplete chords, all outside P-A0's vocabulary; what to show when no allowed chord fits (keep it "unresolved" or force the nearest).

---

### L2-07 Cadential six-four with two descriptions

**State:** partial. The record and the ownership rules are complete. The exact yes/no licence tests and the constant are missing.

**Question it answers:** When may a 6/4 over the dominant bass be read as sounding tonic and working dominant at once?

**Inputs:** chord candidate, bass, metric status, profile, voice links (for reporting only).

**Rule or formula**

*A. The project's rule* (PHASE6_COMMON_HARMONY_FUNCTION_SEAM_ONTOLOGY_AND_MAPPING_2026_11_19.md §3; PA0 §4, §5.1)

1. One chord span with two phases: 6/4, then 5/3 over the dominant bass.
2. Keep both descriptions: surface chord I6/4 and function V.
3. Licence = yes only if the declared profile allows it **and** the surface chord is right **and** the bass is the dominant **and** the metric condition holds. All are yes/no tests.
4. If yes: add L_seam once; judge the bass as root position of V; charge duration once; the phase change is free.
5. If no: the reading may not use the seam benefits.
6. The motion 4–3 and 6–5 earns nothing here. In P-X0 it earns credit only through the role seam-displacement.
7. Report the resolution separately: observed, censored, absent or contested. A missing or cut-off 5/3 does not remove the hypothesis.
8. Always keep three rivals: plain V; the seam; I6/4 followed by V. Never force the seam.

MISSING: the metric test itself (only "metric downbeat" appears, in the example); whether an octave leap in the bass counts as "the same bass"; whether a 6/4 without its sixth is allowed (accepted "for the annex" only, R4 §4); how a 5/3 with added seventh is treated.

*B. Tests that a textbook would support* (Aldwell, Schachter & Cadwallader, 4th ed., Unit 11, printed pp. 181–191). The conditions are theirs. Turning them into yes/no tests is INFERRED.

1. Bass is scale degree 5, usually doubled. The fourth is normally not doubled.
2. The fourth falls by step to the third. The sixth usually falls to the fifth. It may go to the seventh.
3. The 6/4 is metrically stronger than its resolution. In triple time it may stand on beat 2 and resolve on beat 3.
4. The fourth usually enters as a held note or by step, rarely by leap.
5. The chord before is an intermediate harmony or tonic, not a dominant.
6. The bass may leap an octave between 6/4 and 5/3 (Ex. 11-1, 11-6).

Using tests 2 or 4 as licence tests would break the project rule that motion gives no harmonic credit. As yes/no tests they need an owner decision.

*C. Other view* (Temperley 2017, Intégral 31, pp. 4–5): six criteria for calling a 6/4 a harmony, none decisive. This supports keeping the rivals.

**Parameters:** L_seam MISSING (examples +1.0 as log, or factor 1). Metric condition MISSING.

**Output:** span with surface chord, function, phase times, covered notes, resolution status, licence yes/no.

**Reported result:** none. Hand example: see P-X0 section 13.

**Source:** as above, plus FZ §4 and García, "Harmonic analysis in practice", pp. 10–12.

**Errors found in the folder's own summary (AUDIT_REPORT_065, García):**
1. The audit says García "proves" that one label alone creates fatal errors, and "concludes" that a system must hold both. García says on p. 10 only: "Both interpretations can be understood." García gives an advantage and a disadvantage of the V label, and an advantage of the I6/4 label (pp. 10–11).
2. The two-in-one label is the project's own idea, not García's.
3. The half-cadence argument is not on pp. 10–12. The phrase "half cadence" occurs once in the extracted text, about the Phrygian cadence.
4. The audit names Kirnberger, Schenker and Kostka & Payne as schools for this chord. In pp. 10–12 García names only Aldwell & Schachter and Gauldin on this point.

**What must be decided before it can be built for us:** the metric test, bass octave, incomplete 6/4, V7 as goal, other 6/4 types (passing, neighbour, pedal) that must fail the test, and L_seam.

---

### L2-11a Note roles by fixed rules, after ranking

**State:** partial in the project's own text. Complete as published rules (Masada & Bunescu), for four roles.

**Question it answers:** With the chords fixed, what does each note do?

**Inputs:** one finished chord reading, notes with voices, links, metric accents, C.

**Rule or formula**

*A. The project's version* (NR)

1. chord-support: the note fits the span's chord and no more specific motion rule applies.
2. passing or neighbour: a non-member with stepwise voice continuity and a line that goes through or returns. Metre and length are evidence, not law.
3. suspension: held or repeated across a boundary, fits the earlier chord, not the current one, and has the declared resolution. If the resolution lies outside C, say so.
4. anticipation or pedal: only if the chosen neighbouring spans and the voice continuity support it.
5. Otherwise unknown.
6. A supported specific role beats unknown. Equal support gives `ambiguous`.
7. Never delete a note. Never change the ranking.

Record: {note_id, overlap_interval, role, supporting_harmony_span_ids, evidence_features, preparation_or_resolution_note_ids or unavailable, context_status: observed | outside_C | ambiguous | unknown}.

MISSING: the size of "step", the order among specific roles, thresholds. P-X0's arm R2 supplies an order (section 12 above), but only for R2.

*B. Published rules* (Masada & Bunescu, Appendix B, arXiv PDF p. 15)

Symbols: n = the note tested; s = its segment with chord y; n1 = the anchor before; n2 = the anchor after; accent = metrical strength.

**Passing.** All must hold:
1. n1 ends when n starts. n2 starts when n ends.
2. n1 is one scale step below n and n2 one above, or the reverse.
3. n is not longer than n1 or n2.
4. accent(n) is strictly lower than accent(n1).
5. At least one anchor lies in s.
6. n is not in chord y. n1 and n2 are harmonic in their own segments.

**Neighbour.** The same, but n1 and n2 are both one step below or both one step above.

**Suspension.**
1. n is in the first event of s.
2. An anchor m of the same pitch is in the last event of the segment before, tied or struck again (m ends when n starts).
3. n is not longer than m.
4. n is not in y. m is harmonic in the previous chord.
5. No resolution is required. This differs from the project's rule.

**Anticipation.**
1. n is in the last event of s.
2. m, same pitch, is in the first event of the next segment, tied or struck again.
3. n is not longer than m.
4. n is not in y. m is harmonic with all other notes of its event.

**Anchor test when the earlier chord is not yet fixed:** if the event has two or more other notes, at least two must be consonant with the anchor (octave, fifth, third and their inversions). If it has one, that one must be consonant.

Accent values (music21, 4/4): 1.0 beat 1; .5 beat 3; .25 beats 2 and 4; .125 eighths; .0625 sixteenths. The authors call the rules approximations.

**Parameters:** none learned in either version.

**Output:** one role record per occurrence.

**Reported result:** no direct test of the role rules. Metrical accent matters in the full chord system: without it, event accuracy on Bach falls from 83.6 to 77.7 and segment F from 77.6 to 71.2 (Table 5).

**Source:** NR; Masada & Bunescu. **Errors found in the folder's own summary:** none found for this block.

**What must be decided before it can be built for us:** which version; the order when two roles fit; whether a suspension must resolve; pedal, appoggiatura, retardation and chromatic passing notes, which the published rules leave out.

---

### L2-11b Note roles weighed during ranking

**State:** partial: complete except numbers and the three small rules named under P-X0.

**Question it answers:** How much should the possible roles of the notes raise the weight of a chord reading?

**Inputs:** fixed H and z, notes and links in C, row table, shares, W, V, a(o), I_rel.

**Rule or formula:** exactly P-X0 sections 3 to 9:

    role factor(H,z) = sum over role choices r of  q(r | H,z) * exp( Delta(H,z,r) )

1. Fix the row of each occurrence.
2. Split its prior share over the roles in that row.
3. Test each role. Failed roles count as unknown with factor 1 and keep their share.
4. Add I_fit and I_rel for the roles that hold. Divide doubled relations.
5. Multiply the chord weight by the factor. Keep the parts per role for display.

The factor is at least 1, because Delta ≥ 0 and shares sum to 1. In comparison with rivals, a reading can still fall.

**Parameters:** shares given; W, V, a(o), I_rel, pedal values MISSING.

**Output:** role factor, role classes with weights, statuses, provenance.

**Reported result:** none; hand example only (9 against 4; 16 against 8). Hu & Arthur 2021 study whether a note is a chord tone from melodic and rhythmic cues. That motivates the idea but does not test it (PHASE6_WORKED_COMPARISON_CADENTIAL_SIX_FOUR.md, last section).

**Source:** FZ §2–3, §6; R4 §2–3, §6. **Errors found in the folder's own summary:** see P-X0 (shares wrongly listed as missing).

**What must be decided before it can be built for us:** see P-X0, items 2 to 6 and 8.

---

### L2-12a Common record for an analysis

**State:** complete as a record format. There is no algorithm, and none is needed.

**Question it answers:** How is one passage analysis stored so that different methods and sources can be compared?

**Rule or formula** (PHASE6_COMMON_HARMONY_FUNCTION_SEAM_ONTOLOGY_AND_MAPPING_2026_11_19.md §§1–3)

    PassageAnalysis { extent {S, D, C}, spans, source_annotation, ontology_version,
                      mapping_manifest_id, analyst_school, metadata }
    HarmonicSpan    { time_extent, boundary_status, tonal_context, harmonic_construction,
                      bass_inversion, functional_syntax, seam_account,
                      linear_prolongation_account, note_role_links, source_label_links }

1. Seven layers stay separate: A surface notes; B chord construction; C key; D function; E seam; F note role; G source.
2. Every field holds a value, a status and its origin.
3. A value may also be: unannotated, unknown, ambiguous, or a set of alternatives.
4. A pivot chord is one span with two key-and-degree pairs.
5. A cadential six-four is one span with two phases and both descriptions.

**Inputs:** a method's result or a source annotation. **Output:** the record. **Parameters:** none.

**Reported result:** none. **Errors found in the folder's own summary:** none found.

**What must be decided before it can be built for us:** a concrete file format; the exact value list of each field. For chords, keys and functions use P-A0's list.

---

### L2-12b Translating labels of a corpus or tool into the common record

**State:** partial. The procedure is complete. The translation table itself exists for no corpus: MISSING.

**Question it answers:** What does a label from source X mean in our record, and what is lost?

**Inputs:** one corpus in one fixed version, with its label rules.

**Rule or formula** (same file §§4–8)

1. Write one manifest per corpus and version.
2. Give each rule a status, and score accordingly:

| Status | Meaning | Use in scoring |
|---|---|---|
| Exact | one to one | score directly |
| Derived, declared | computed by a stated rule | score, and mark it as derived |
| One-to-many | several meanings | accept a declared set |
| Lossy projection | detail is lost | score only on the coarser level shared by both sides |
| Unsupported | no counterpart | do not score that field; count as coverage |
| Contested | schools disagree | report apart |

3. Freeze the manifest before scoring. Use the same one for both sides.
4. Score each field separately. Give a strict score and an "any permitted reading" score.
5. Never rebuild a detailed label just to score it.
6. Role labels derived from harmony prove nothing about note roles.
7. Report failed translations as coverage, not as errors of the method.
8. Gates: at least 10 worked examples; two reviewers, or a stated limitation; a there-and-back test; a count of unresolved labels; a version lock.

**Parameters:** none. **Output:** translated records and a loss report. **Reported result:** none.

**Source:** as above, §§4–8. PHASE6_HELD_CORPUS_MANIFEST_AUDIT_2026_11_19.md says the field meanings, pairing and mapping of the held DCML Beethoven files still need an audit. **Errors found in the folder's own summary:** none found.

**What must be decided before it can be built for us:** the first corpus; its table for cadential 6/4, augmented sixths, applied chords, pivots and extensions.

---

### L2-01 Joint reading of a whole passage (in brief)

**State:** complete as a contract. It is not a separate algorithm; L2-04b with P-A0 or P-X0 does the work.

**Question it answers:** What must the program return for a selected passage?

**Inputs:** S, C, a list of suitable methods.

**Rule** (USER_RULING_ANALYSIS_SCOPE_AND_ALTERNATIVES_2026_11_18.md §§1–6, 8, 11)

1. Boundaries, keys, chords and functions are decided together for the whole passage, not chord by chord.
2. Return several complete readings. For each: where it differs, its content, rank, confidence, unshown share, search limits, S, D and C.
3. If nothing can be returned, say which case: `no_complete_reading`, `no_eligible_method`, or `all_eligible_methods_failed`. Results outside a method's known range appear only if the user asks.
4. Never compare raw scores of different methods.
5. Later goal only: P(h | x,u) = sum over methods m of P(h | x,m,u) · P(m | x,u). Here h = reading, x = notes, u = user context. MISSING: how to estimate either factor.

**Parameters:** number of readings shown MISSING. **Output:** the ranked list or a named failure. **Reported result:** none.

**Source:** as above. **Errors found in the folder's own summary:** none found.

**What must be decided before it can be built for us:** size of C around S; number of alternatives.

---

### L2-08 Which readings count as the same, and how to show alternatives (in brief)

**State:** complete as a rule for chords on S. The table of musical near-equivalence is not filled in.

**Question it answers:** When are two full readings of C the same answer for S?

**Inputs:** weighted full readings of C, and S.

**Rule** (PHASE6_SELECTION_EQUIVALENCE_AND_BOUNDARY_CASE_2026_11_19.md; R4 §5.3)

1. Cut each reading to S. Keep the labels, boundaries, phases and declared dependencies there.
2. Readings with the same cut form one group.
3. Group weight = sum of members (used by P-A0 and P-X0), or the maximum. State which.
4. Keep the best member as the leading continuation.
5. A pivot keeps both of its key relations in one place.
6. For different groups name the relation: equivalent; adds detail; compatible in part; incompatible; no judgement. "Compatible" does not pass on: A with B and B with C does not give A with C. So do not merge by it.

**Check in the folder:** two continuations with weight 3 each give the same reading on S; a rival has 5. By sum the first wins, 6 to 5. Its best single member has only 3 (PHASE6_ATOMIC_COMPONENT_REGISTRY.md, L2-08, "P2 paper check").

**Parameters:** sum or maximum: sum chosen. **Output:** groups with weight, leading member, alternatives. **Reported result:** none.

**Source:** as above. **Errors found in the folder's own summary:** none found.

**What must be decided before it can be built for us:** which label differences matter to the user (for example V against V7), and the equivalence list for each school.

---

### All missing items for P-X0 in one list

| # | Item | Block |
|---|---|---|
| 1 | Form of b(o,H,z) and of bass, key, transition, duration, metric and boundary terms | P-A0 |
| 2 | Weights of those terms and the way to fit them | P-A0 |
| 3 | L_seam and the metric test | L2-07 |
| 4 | Legality list for chord fields; silence; chords over 16 quarters | L2-05b, P-A0 |
| 5 | Filter threshold | L2-04a |
| 6 | u(z): weights for spelling and voice-link choices | Layer 0 |
| 7 | W, V, size of C | P-X0 |
| 8 | a(o), I_rel, pedal values | L2-11b |
| 9 | Scale for "step"; chord used for a resolution on a chord change; status of anchor notes | L2-11b |
| 10 | Declared patterns that make a dependency | L2-08 |
| 11 | n-best method, beam, fast recursion | L2-04b |

INFERRED: items 1, 2, 3 and 8 are needed before any ranking. Items 5 and 11 can wait if passages are short enough for full enumeration.

### What I did not read, or read only in part

- P-X0 Draft 0, Revision 1 and Revision 3; the annex of Revision 2; the adversarial and Astra reviews; the renewed decision papers for OD-3 and OD-5.
- Earlier P-A0 drafts and part of their reviews.
- García beyond pp. 9–12, except word searches and pp. 80–85.
- Temperley 2017 beyond p. 7.
- Jiang's equations and Table 2 were read from extracted text, not from the page image.

### Checked against the sources

Second reader, 25 December 2026. Papers were read as page images where a formula mattered.

**Checked and right**

1. P-A0: weight formula, the nine terms and what each owns, the map to groups G1–G9, grid, 16-quarter limit, vocabulary (35 roots, 9 qualities, 24 keys), choices A-2 and A-3, grouping on S, the numbers marked pending (PA0 Revision 3).
2. P-A0 example sums: +1.2, −0.5, −0.8, +0.7; weights 3.320, .607, .449.
3. P-X0: weight formula, Delta, prior shares. All seven rows, both versions (Q-equal and Q-judgement), the order of the rows and the edge conditions of K3 (FZ, R4).
4. P-X0: role table, status table, annulment, W and its fallback, V, event order and sort key, pooling of P, F and M, `unknown` always allowed.
5. P-X0: sum over roles inside a reading, then sum over readings equal on S; merging rule; "finite" is all the source proves.
6. P-X0 arms R0–R4 and the order of choice in R2; protocol §6.1 gates (99%, 97%, −1.0 point).
7. P-X0 worked numbers: 9, 4, 16, 4; 12/4; 4/3, 8/3; 14 and 22.4; 8/33; 14.72 against 32; 13.280, 1.773, .607; 11.6; 12/7.
8. Owner decisions, review labels (D-1 to D-5, R-1 to R-4, E-1 to E-3) and the user's scope ruling.
9. L2-04b: Masada and Bunescu eq. 9 (p.3), Appendix B rules (p.15–16), L = 20, Tables 2 and 5; Sarawagi and Cohen eq. 4 (p.3) and the forward sum (p.4); Muis and Lu's cost; Zaratiana eqs 9–14, 19–20; errors listed for AUDIT_REPORT_002 and 057.
10. L2-05b: Jiang eqs 3–6, 25 qualities, 301 classes, 1217 songs, Table 2; errors listed for AUDIT_REPORT_063 (52 outputs, 1,186 songs, invented table).
11. L2-07: seam rule, Aldwell and Schachter Unit 11 tests (p.181–188), Temperley 2017 criteria (p.4–5), García quotations (p.10–12).
12. L2-08, L2-12, L2-01: rules and records; 6 against 5.
13. Claims that something is missing: b(o,H,z), the weights, L_seam, a(o), I_rel, the scale for "step", the metric test, the translation table. I searched the folder and found none of them.
14. SPEC_PROPOSAL §4.1: keeps only the maximum, tau and scores undefined, claims linear time.

**Corrected**

| # | Before | After | Source |
|---|---|---|---|
| 1 | P-A0: a chord over 16 quarters has no legal reading | In P-A0 it can be read as equal neighbouring spans; unclear for P-X0 | PA0 Rev. 3 §7 (Transition Constraints); R4 §6.1; FZ §§1.1, 8 |
| 2 | Per-note shortcut fails only for slots and doubling | It also fails when two notes use one preparation or motion | FZ §3.5; R4 §3.1 |
| 3 | Walk: open expectations at the end are always `censored` | `absent` at a declared true end of the piece | R4 §6.2 |
| 4 | P-X0 role layer "complete except numbers" | Partial: three small rules are missing too | this file, missing list, items 9 and 10 |
| 5 | L2-11b "complete except numbers" | Partial, same reason | same |
| 6 | Protocol row C7 is out of date | It is, but the same file says so at line 7 | PHASE6_FALSIFICATION_AND_INTEGRATION_PROTOCOL.md |
| 7 | Jiang d = 30 from §3.3 | §3.2.2 | Jiang, p.646 |
| 8 | L2-08 check had no exact place | Place added | PHASE6_ATOMIC_COMPONENT_REGISTRY.md, L2-08 |

Rows 1 to 3 change what a builder would write.

**Could not be checked**

- Everything marked INFERRED is reasoning, not a source statement. I checked it only for conflict with the sources.
- The Nápoles López 2023 thesis (§4.2.3, §7.3) was checked against the project's reading note, not the thesis.
- The drafts and reviews listed under "What I did not read" were not all opened here either.

---

# Part 2 of 4: P-H0 (duration-aware reading), P-N0 (neural span reading) and their blocks

Conventions used here.
- "INFERRED" marks my own reasoning. "MISSING" marks something no source in the folder gives.
- "Uehara a" = Uehara 2024, arXiv 2403.04135. "Uehara b" = Uehara 2024, IJMSTA 6(2), 17-37. Equation numbers are the paper's own.
- log is the natural logarithm. "pc" = pitch class, 0..11, C = 0. "mod 12" = remainder on division by 12. "A ++ B" = put two vectors end to end.
- Project files are named by file name. They are in the top folder of the project.

Short view of what exists:

| Part | State |
|---|---|
| P-H0 with PH0-A1 | partial: states and sum of terms fixed; every term's formula and every number missing |
| Uehara a and b (nearest full method) | complete except numbers |
| Uehara and Tojo 2025 (nested version) | name only |
| L2-19a usual chord length | partial in the project; three published forms are usable |
| L2-19b staying in or changing key | partial in the project; one published form is usable |
| P-N0 with PN0-A1 | partial |
| L2-16 Harana | complete except numbers |
| L2-04a span filter | complete except numbers, but for text, not music |
| L2-17 / P-GNN0 | name only in the project; published note-graph networks exist |
| L2-15 / P-M0 | name only in the project; two published methods are described, most weights missing |
| L2-18 / P-J0 | name only |

---

### P-H0 (with PH0-A1) A whole-passage reading that knows how long chords and keys last

**State:** partial. The states, the allowed lengths, the list of score terms and the kind of search are fixed. No term has a formula. No number other than the two length caps exists. The search is named but not written out.

**Question it answers:** Which complete reading (chords, basses, functions, keys, and where each begins and ends) is best for the selected passage, when chord length and key length are scored openly?

**Inputs** (P-H0 section 2; PH0-A1 section 2)
- L0, the notes: note identity, onset, offset, spelling, bass, voice links.
- L1, the time layer: the time grid, one or more metre hypotheses, evidence for or against each boundary.
- S, the passage the user selected. C, the context around it.
- If there is no metre that defines a beat, stop and return `out_of_regime`.

**Rule or formula**

Part A. What the project has fixed.

1. *Build the time points.* e_0 < e_1 < ... < e_m. A point is any note onset or offset, any declared metrical position, and any boundary candidate that L1 kept (PH0-A1 section 2).
2. *Harmonic span.* A span is [e_a, e_b), with a < b. Its length d_H = beat time of e_b minus beat time of e_a. The span may not cross a point that L1 marks as impossible to cross. (INFERRED reading of "L1-impossible boundary": the file does not define the term. It could instead mean that a span may not start or end there.)
3. *Allowed chord lengths.* 0 < d_H <= 16 beats keeps its exact length. More than 16 beats becomes the state LONG_H. LONG_H is allowed; it carries a declared overflow penalty.
4. *Harmonic state of span i.* H_i = {chord construction, bass or inversion, function or seam account, d_H or LONG_H}. Function and seam may not change inside a span. "Seam" is the project's word for a place such as a cadential 6/4 where the sounding chord and its function differ.
5. *Key state of key run j.* K_j = {key and mode, n_H or LONG_K}. n_H = the number of whole harmonic spans in the run. 1 <= n_H <= 8 is exact. More than 8 is LONG_K.
6. *Nesting.* A key may change only where a harmonic span begins. A span never hides a key change.
7. *Score of a complete reading R* (PH0-A1 section 4):

       Score(R) = sum over spans i of
                    [ O(H_i, B_i | L0) + M([e_a, e_b) | L1)
                      + D_H(d_H | H_i) + F(K_j, H_i, B_i, Q_i) ]
                + sum over key runs j of
                    [ D_K(n_H | K_j) + T_K(K_{j-1}, K_j) ]

   B_i = bass account. Q_i = function/seam account. K_j = the key run that contains span i.
8. *Each kind of evidence is counted once* (table in PH0-A1 section 4):

| Term | Owns | Formula |
|---|---|---|
| O | sounding length of each pc, bass evidence, fit of spelling to chord | MISSING |
| M | fit of the span's edges to L1 boundary and metre evidence | MISSING |
| D_H | preference for the chord's length; the overflow charge | MISSING |
| F | legal function in the key; any preference for a seam motion | MISSING |
| D_K | preference for the key run's length; its overflow charge | MISSING |
| T_K | preference for one key following another | MISSING |
| note roles | explained after decoding; adds nothing to the score | (none by design) |

9. *Search.* Exact search for the best k derivations. No beam. Scores rank readings; they are not probabilities.
10. *Output grouping.* Group derivations that agree on the selected passage S. Show each group by its best derivation. If k derivations are too few to prove the group order, report `class_ranking_status: lower_bound_from_k_derivations`.
11. *No path.* Return `no_complete_reading` with diagnostics. Do not relax a limit silently.
12. *Short chords.* Length may lower the score of a short chord. It may not forbid it (P-H0 section 5; PH0-A1 section 7, item 3).
13. *Training.* Supervised fitting to labelled passages. An unsupervised fit (such as Uehara's) counts as a different method (PH0-A1 section 6).

Part B. The search written out. INFERRED from steps 1-9. The project does not give it.

    Symbols
      b, a     time-point indexes, 0..m
      K        key/mode value
      n        key-run counter so far: 1..8, or 9 meaning LONG_K
      H        full chord state (construction, bass, function/seam), without length
      local(a,b,K,H) = O + M + D_H(len(a,b)) + F      (the four span terms)
      best[b][K][n]  = best score of a reading of e_0..e_b whose last key is K,
                       with n spans so far in this key run.
                       D_K of this last run is NOT yet added.

    Start, for the first span [e_0, e_b):
      best[b][K][1] = T_K(start, K) + max over H of local(0,b,K,H)

    Step, for b = 1..m, over all legal a with 0 < a < b:
      stay in key:
        for n = 2..8:
          best[b][K][n] = max over a,H of best[a][K][n-1] + local(a,b,K,H)
        for n = 9 (LONG_K):
          best[b][K][9] = max over a,H and n' in {8,9} of
                          best[a][K][n'] + local(a,b,K,H)
      change key (K' not equal to K):
          best[b][K][1] = max( the start value if the span starts at e_0,
                               max over a,H,K',n' of
                               best[a][K'][n'] + D_K(n'|K') + T_K(K',K)
                               + local(a,b,K,H) )
    End:
      answer = max over K,n of best[m][K][n] + D_K(n|K)

    For k best answers: keep in every cell the k highest scores, each with
    its own back-pointer (a, K', n', rank in that cell, H).
    Trace each of the k final entries back to e_0.

Notes on the recursion, all INFERRED:
- *No term links one chord to the next.* F has only the current span as its argument. Therefore H need not be kept in the cell. This is cheap, but it means V going to I earns nothing for being V going to I. Uehara has a root-to-root term; PH0-A1 has none. The table says F may own "seam motion". That fits the formula if the whole seam (6/4 and 5/3) is one span, as Q_i in PH0-A1 suggests. It does not fit if the seam is two spans. If the previous span is added, the cell becomes best[b][K][n][H] and the step also maximises over H'.
- *Nothing forbids splitting one long chord into two equal neighbours.* The formula lets the same H follow itself. Uehara forbids it. The project must choose.
- *LONG_K.* PH0-A1 section 2 gives overflow a declared penalty or continuation parameter. The cell n = 9 forgets the exact count. So a charge per extra span must be added at each step from n' = 9 to n = 9; only a fixed charge can wait for D_K at the end.
- *The key cap looks too short.* The detailed key lengths stop at 8 chord spans. Most key areas in tonal music hold more chords than that. Nearly all keys would then sit in LONG_K, where the length says nothing further. For contrast, Uehara's limit on key change (0.01 per chord change) means an average run of at least 100 chords (see below).
- *Work.* About (m squared) x (number of keys) x (number of H) for local scores, plus the key-change maximum. The caps do not limit the number of time points, because LONG_H has no upper length. To save time, take the maximum over K',n' at each a once.

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| cap on d_H | longest chord length kept exactly | 16 beats | declared in PH0-A1 section 2, no evidence given |
| cap on n_H | longest key run kept exactly | 8 spans | declared in PH0-A1 section 2, no evidence given |
| overflow for LONG_H, LONG_K | charge and how it grows | MISSING | "declared", not declared anywhere |
| D_H, D_K | length preferences | MISSING, form and values | to be fitted |
| O, M, F, T_K | other terms | MISSING, form and values | to be fitted |
| balance between terms | weights | MISSING | not mentioned |
| k | number of derivations | MISSING | |
| chord, bass, function, key lists | allowed labels | MISSING in these files | they point to the shared ontology file |
| loss, training music, stopping rule | fitting | MISSING | placeholder only (PH0-A1 section 6) |
| ties | which of two equal scores wins | MISSING | |

**Output:** a ranked list of complete readings. Each has its spans, chords, bass, function, keys, and the size of each score term. Also a status and a report of what was limited.

**Reported result:** none. It has not been built or tested.

**Source:** PHASE6_PH0_DURATION_AWARE_HARMONY_SPECIFICATION_2026_11_19.md sections 1-9; PHASE6_PH0_A1_PRIMARY_CONFIGURATION_2026_11_19.md sections 2-8; PHASE6_PN0_PH0_PROMOTION_GATE_REVIEWS_2026_11_19.md (withheld promotion for the grid, the length family and cap, the key-chord link and who owns which evidence).

**Errors found in the folder's own summary:**
- PH0-A1 section 8 says the amendment "closes the specification gaps". It closes the list of names. It does not supply a formula for any term.
- The files do not say whether a seam is one span or two. Only in the second case do the formula and the ownership table disagree about seam motion (above).
- The project's notes on Uehara do not mention four things that matter here: the wrong sign in the inversion table, the missing tonic offset, the ban on repeating a root, and the resulting 16-step limit. All are explained in the next section.

**What must be decided before it can be built for us**
1. The formula of each of the six terms. The nearest usable ones are in the sections below: O from Uehara (6)-(11) or Harana (7) and (11); D_H from L2-19a; D_K and T_K from L2-19b.
2. Whether chord-to-chord motion is scored, and in which term.
3. Whether two equal neighbouring chords are allowed.
4. Whether the key run should be counted in chords, in beats or in bars, and a cap that fits real keys.
5. The overflow rule. INFERRED simple option: beyond the cap, use a constant charge per extra beat. This is the same as a geometric tail.
6. Label lists, labelled training music, loss, k, ties.
7. How notes sounding across a boundary count in O. The files do not say.

---

### P-H0 / Uehara 2024 (a) The nearest published full method: neural hidden semi-Markov model with chord templates

**State:** complete except numbers. Every probability has a formula. Trained values and a few network details are missing. The author names public code (https://github.com/yui-u/harmonic-analysis-chorales); it is not in the folder.

**Question it answers:** Given only the notes, with no analysed examples, which key, root and quality sounds at each step?

**Inputs** (Uehara a, Table 1 p.5 and section 4.1)
- Time is cut into steps of a 16th note. t = 0..L-1.
- x_t = 12 values, each 0 or 1: is this pc sounding in step t? Loudness, note count, spelling, octave and bass are not used by the model.
- The bass is used only afterwards, for the inversion label.

**Rule or formula**

*Symbols.*

| Symbol | Meaning | Range |
|---|---|---|
| m | mode | 0, 1 |
| s | shift (transposition) | 0..11 |
| k | key = 12 m + s | 0..23 |
| r | chord root; 12 = Rest | 0..12 |
| q | chord quality | 0..6 |
| d | steps remaining after this one | 0..15 |
| e_m | learned vector of mode m | 12 numbers |

A chord entered with value d lasts d + 1 steps.

*Step 1. Movement between hidden states* (equations 1-3).

    if d_{t-1} > 0:  k and r stay; d_t = d_{t-1} - 1, with probability 1
    if d_{t-1} = 0:
        key changes:  p(d_t) * p(r_t | k_t) * p(k_t | k_{t-1})
        key stays:    p(d_t) * p(r_t | r_{t-1}, k_t) * p(k_t | k_{t-1})
    first step:       p(d_0) * p(r_0 | k_0) * p(k_0)

While the key stays, a root may not follow itself: "transition probabilities do not include self-transitions" (p.5).

*Step 2. How well a chord explains the notes* (equations 4, 6, 7).

    p(x_t | k, r)  = sum over q of p(x_t | q, r) * p(q | k, r)
    p(x_t | q, r)  = product over the 12 pcs of  mu^x * (1 - mu)^(1 - x)
    mu             = sigmoid(v),   sigmoid(z) = 1 / (1 + e^(-z))
    v              = +w if the pc belongs to the chord, else -w;   w = 5.0

Templates, in semitones above the root (Table 2, p.7):

| M | m | d | 7 | M7 | m7 | d7 |
|---|---|---|---|---|---|---|
| 0 4 7 | 0 3 7 | 0 3 6 | 0 4 7 10 | 0 4 7 11 | 0 3 7 10 | 0 3 6 9 |

For root r, rotate the template up by r. For Rest, v = -w for all pcs. There is no half-diminished seventh and no augmented triad.
INFERRED: sigmoid(5) = 0.9933. A pc that fits costs 0.0067. A pc that does not fit (missing chord tone, or extra note) costs 5.0067. So each mismatch costs 5 in log terms at every step. Missing and extra notes cost the same.

*Step 3. Which quality is usual on which root* (equations 9-12).

    E_m         = W^T e_m, reshaped to a 12 by 12 table
    e_{m,r}     = row r of E_m
    p(q | m,r)  = softmax over q of ( V_r^T e_{m,r} )
                  V_r holds one column per quality: the template v for (q, r)
    e_m         = h_m, where h_m = LSTM(e_{m-1}, h_{m-1})
    p(q | k,r)  = p(q | m, (r - s) mod 12)

softmax over q of z = e^(z_q) divided by the sum of e^(z_q') over all q'. LSTM is a standard recurrent network cell.

*Step 4. Chord length* (equations 13, 14).

    p(d) = softmax over d of v_d,   v_d = 16 learned numbers

It is the same for every root and every key.

*Step 5. Root to root* (equations 15-18).

    p(r_t = j | r_{t-1} = i, m) = softmax over j of v_{j|i,m}
    v_{.|i,m} = MLP( e_m ++ g(i,m) ++ g(j,m) )
    g(r,m)    = sum over q of p(q | m,r) * (template v for q on r)

g is the average template of that root in that mode. MLP is a small network with one hidden layer. For key k, rotate both roots down by s first: p(r_t = 9 | r_{t-1} = 2, k = 14) = p(7 | 0, m = 1). Rest does not rotate.

*Step 6. Key of the piece* (equations 19-27).

    h_t     = LSTM( tanh(W^T x_t), h_{t-1} )
    a_t     = MLP( h_t ++ t/L )
    alpha_t = softmax of a_t over all t
    h_obs   = sum over t of alpha_t * h_t
    p(m)    = softmax over m of ( e_m . h_obs )
    p(s|m)  = softmax over s of MLP( e_m ++ h_obs )
    p(k)    = p(s|m) * p(m)

*Step 7. Key to key* (equation 28).

    p(k_t | k_{t-1}) = 1 - beta            if the key stays
                     = beta * phat(k_t)    if it changes

beta is learned and may not exceed 0.01 (p.11). phat is p(k) "modified so that k_t is not k_{t-1}". INFERRED: phat(k) = p(k) / (1 - p(k_{t-1})). This is used only when a chord ends, so beta is a chance per chord change, not per step.

*Step 8. First root after a key change or at the start* (equations 29-31).

    p(r | m) = softmax over r of MLP( e_m ++ g(r,m) );   rotate by s for key k

*Step 9. Total probability of the notes.* The paper sends the reader to its references [30] and [33] for the details. Those two are not in the folder. The recursion below follows directly from equations 1-5 (INFERRED).

    emit_t(k,r) = p(x_t | k, r)
    move(k',r' -> k,r) = p(k|k') * p(r|k)       if k' is not k
                       = p(k|k) * p(r|r',k)     if k' is k   (0 if r = r')

    alpha_0(k,r,d) = p(d) * p(r|k) * p(k) * emit_0(k,r)
    alpha_t(k,r,d) = emit_t(k,r) *
        [ alpha_{t-1}(k, r, d+1)                      (0 if d = 15)
          + p(d) * sum over k',r' of alpha_{t-1}(k',r',0) * move(k',r' -> k,r) ]
    p(x) = sum over k,r,d of alpha_{L-1}(k,r,d)

Use logarithms and log-sum-exp. There are 24 x 13 x 16 = 4992 states per step. INFERRED: the end formula lets a chord run past the end. To require it to finish, sum only d = 0. The paper does not say which it does.

*Step 10. Training* (section 3.2).
- Loss = average over pieces of -log p(x). No chord labels are used.
- Phase 1: every piece is transposed to no key signature. If the signature is lost, use the transposition with the largest share of pcs {0,2,4,5,7,9,11}. Shift is held at 0. Key change is off.
- Phase 2: original pieces. Shifts and key change are on. Start from the phase 1 values.

*Step 11. Best reading* (section 3.3, equation 32).

    delta: as alpha, but replace the sum and the "+" by max.
    Store which choice won: "continue", or the previous (k', r').
    Trace back from the best final state.
    Then, for every step:  q_t = argmax over q of p(x_t | q, r_t) * p(q | k_t, r_t)

The quality is chosen step by step. It can change inside one root span. Ties: MISSING. Only one reading is produced.

*Step 12. Roman numeral* (Tables 3 and 4, p.12).

    degree number = (r - s) mod 12:
      0 I; 1,2 II; 3,4 III; 5,6 IV; 7 V; 8,9 VI; 10,11 VII
    upper case if the quality has a major third, else lower case

Inversion, from the bass pc. **The paper's header reads (bass - r) mod 12. The entries are right only for (r - bass) mod 12.** Example: C major over E has bass - r = 4, but the table lists 8. Correct table to build from:

| Quality | bass - r = third | bass - r = fifth | bass - r = seventh |
|---|---|---|---|
| M | 4 : 6 | 7 : 6/4 | |
| m | 3 : 6 | 7 : 6/4 | |
| d | 3 : 6 | 6 : 6/4 | |
| 7 | 4 : 6/5 | 7 : 4/3 | 10 : 2 |
| M7 | 4 : 6/5 | 7 : 4/3 | 11 : 2 |
| m7 | 3 : 6/5 | 7 : 4/3 | 10 : 2 |
| d7 | 3 : 6/5 | 6 : 4/3 | 9 : 2 |

Anything else is left as root position.

*Step 13. Finding the tonic of a learned mode* (section 4.5, equations 33-36). The model does not know which pc is the tonic. It is found after training.

    1/a   = 1 / ( sum over d of (d+1) * p(d) )      a = average chord length
    M_m   = (1 - 1/a) * I + (1/a) * [ p(j | i, m) ]
    solve pi = pi * M_m;   tonic = root with the largest pi

INFERRED: the 1/a mixing does not alter pi, since it only slows the same chain. In the paper mode 0 came out as D minor and mode 1 as C major (Figs 4, 5). So the degree formula in step 12 needs the tonic too: degree number = (r - s - tonic_m) mod 12. The paper does not print that. It defends the table by saying that roots 0 and 7 are the most dominant (p.12); that fits its mode 1 (C) but not its mode 0 (D).

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| step | time step | 16th note | set |
| number of modes | | 2 | set (paper b searches for it) |
| w | template sharpness | 5.0 | set |
| N_d | number of lengths | 16 (1 to 16 steps) | set |
| v_d | length preferences | MISSING | learned |
| beta | key change chance | at most 0.01; learned value MISSING | learned |
| learning rate | Adam | 0.001 | section 4.2 |
| passes over the data | | 480 phase 1; 240 phase 2; stop after 80 without gain | section 4.2 |
| batch | | 2 (60 chorales), 8 (371 chorales) | section 4.2 |
| network sizes, hidden-layer function, first LSTM input | | MISSING | |
| how self-transition is removed, how beta is kept below its limit | | MISSING | |
| quality during a Rest | | MISSING | |

**Output:** one key, root, quality and inversion per 16th-note step.

**Reported result:** Bach chorales only. Accuracy per event; pitch names that sound alike are merged.
- 60 chorales, tenfold (Table 5): whole chord 66.8, root 79.2. Supervised semi-CRF 83.2 and 88.9. Rule-based Melisma root 84.3.
- 371 chorales, 17 test pieces (Table 6): key 74.2, whole Roman numeral 61.6, root Roman numeral 66.9.
- Pieces are cut at fermatas, and each piece of music between fermatas is treated alone.
- Known errors: extra chords on passing notes; borrowed chords read as a change of key.

**Source:** Uehara_2024_Neural_HSMM_Chord_Quality_Templates_arXiv_2403.04135.pdf, sections 3-4, Tables 1-6, equations 1-38. Equations were read from the page images.

**Errors found in the folder's own summary:** the numbers agree with the paper. The extracts do not notice:
- the inversion header error (it is in both papers);
- the missing tonic offset;
- the longest-chord limit. INFERRED: a root cannot follow itself, so a chord can last at most 16 steps, which is 4 quarter-note beats on the 16th grid. A longer chord must be broken by another root, a Rest or a key change.

**What must be decided before it can be built for us**
1. Remove the 16-step limit (allow a root to repeat, or add a long state).
2. Add half-diminished, augmented and other needed chords.
3. Use note length and spelling. The model sees neither.
4. Choose one quality per span: add the logs over the span, then choose. INFERRED; it differs from the paper.
5. Give more than one answer: keep k best entries per state.
6. Whether unlabelled training is acceptable. PH0-A1 says it is a different method.

---

### P-H0 / Uehara 2024 (b) What the journal version adds: finding the number of modes

**State:** complete except numbers. The core model is the one above.

**Question it answers:** How many different modes does this body of music need?

**Inputs:** training pieces and development pieces, as step vectors x_t.

**Rule or formula** (section 3.4.2, equations 36, 37)

    L_N = sum over development pieces of -log p(x), with N modes
    I   = (L_{N-1} - L_N) / L_N

1. Start with one mode. Train on the transposed pieces.
2. Hold the number of modes fixed for 16 passes at the start and after each increase.
3. Add a mode. Compute I.
4. Accept it if I >= gamma, and if the cosine similarity between its stationary root distribution (pi of step 13) and that of every accepted mode is below delta. Else stop.
5. Phase 2 (original keys) again starts from one mode. It inherits the recurrent-network values.
6. Fine-tune for up to 240 more passes with the accepted number.

Cosine similarity of vectors A and B = (A . B) / (length of A x length of B).

The grid may be a 16th, a half beat or a beat. Vectors are still 0 or 1.

**Parameters**

| Symbol | Meaning | Value |
|---|---|---|
| gamma | least relative gain | 0.01 or 0.025 (best runs) |
| delta | greatest similarity | 0.8 (best run) |
| hold | passes with fixed number | 16 |
| N_d for the half-beat and beat grids | number of lengths | MISSING (Table 1 still says 0..15) |

**Output:** as paper (a), plus the number of modes.

**Reported result:** 371 Bach chorales, percent.

| Setting | key | root numeral | root numeral and key | whole numeral | whole numeral and key |
|---|---|---|---|---|---|
| 16th, 2 modes | 74.0 | 66.6 | 64.0 | 61.4 | 59.2 |
| half beat, 2 modes | 78.4 | 68.5 | 67.2 | 62.9 | 61.6 |
| beat, 2 modes | 78.9 | 64.8 | 64.3 | 54.4 | 53.9 |
| modes searched, not fine-tuned | 76.5 | 67.1 | 65.3 | 61.8 | 60.0 |
| modes searched, fine-tuned (best) | 79.1 | 69.8 | 67.7 | 64.1 | 62.2 |

(Tables 6 and 7.) The search mostly settled on two modes (Table 8). The 16th figures differ slightly from paper (a). Known errors (p.35): passing notes, borrowed chords, and a final major chord in a minor piece read as a move to the parallel major.

**Source:** Uehara_2024_Automatic_Mode_Recognition_Harmonic_Analysis_IJMSTA.pdf, sections 3.4.2 and 4.

**Errors found in the folder's own summary:** none in the numbers. The paper prints p(x_t | k, r, d) in equation 1, but its text says the notes depend only on k and r.

**What must be decided before it can be built for us:** probably nothing. We know our modes. The useful lesson is that the half-beat grid beat the 16th grid. The author also suggests a different time resolution for keys (p.30).

---

### P-H0 / Uehara and Tojo 2025 The nested version (key above chord)

**State:** name only. The held PDF has two pages. It has no equation, no number, no data split and no label list.

**What it says:** a hierarchical semi-Markov model; an "activation flag" lets the upper layer move only when the lower layer has finished, following Wakabayashi and Miura 2012; tested on Bach's Little Organ Book; "nearly comparable" to AugmentedNet. No figure is given.

**What does exist:** Wakabayashi and Miura 2012 is held and gives the flag method in full. It has no explicit lengths, so lengths are geometric.

Level 1 is the top (key), level D the bottom (chord). A_d[j,i] = move from state j to sibling i at level d. The siblings of i are all children of parent(i), i itself included (p.2), so a state may follow itself. A_d[c,End] = chance that state c finishes its group. pi_d[i] = chance of starting in i. parent(i) = its upper state. B[i,o] = chance that bottom state i gives observation o. (Section 2 p.2; Algorithm 1 p.5.)

    Rule for level d at time t, where the flag says "level d+1 has finished":
      lower level not finished:                stay in the same state
      lower finished, this level not finished: move by A_d
      lower finished, this level finished too: start again by pi_d

    First step:
      ab_1(i) = pi_1[i];    for d = 2..D:  ab_d(i) = ab_{d-1}(parent(i)) * pi_d[i]
    Later steps (downward):
      ab_1(i) = sum over j of ae_1(j at t-1) * A_1[j,i]
      ab_d(i) = ab_{d-1}(parent(i)) * pi_d[i]
                + sum over siblings j (i included) of ae_d(j at t-1) * A_d[j,i]
    Bottom:
      ae_D(i) = ab_D(i) * B[i, o_t]
    Upward, d = D-1..1:
      ae_d(i) = sum over children c of ae_{d+1}(c) * A_{d+1}[c, End]
    End of the piece (p.5, Algorithm 2):
      p(all observations) = sum over i of ae_1(i at T) * A_1[i, End]

ab = "state begins at t". ae = "state ends at t". Work grows as T x N^(D+1), with T steps and N states per level.

INFERRED: put key at level 1 and chord at level 2 and this gives PH0-A1's rule that a key changes only when a chord ends. To add lengths, replace the bottom level with Uehara's remaining-length counter.

**Errors found in the folder's own summary:** none found.
**What must be decided:** nothing can be built from the 2025 paper itself.

---

### L2-19a The usual length of a chord

**State:** partial in the project (no family, no numbers). Complete recipes exist in the literature; fitted values are missing.

**Question it answers:** How much should a reading gain or lose because this chord lasts d beats?

**Inputs:** span length in beats; for some forms the chord itself.

**Rule or formula**

*Project rule:* D_H(d | H). Exact for 0 < d <= 16 beats; LONG_H above. No form is chosen (PH0-A1 section 2; PHASE6_INTERNAL_ATOM_INDEX_2026_11_20.md).

*Form 1. Free table, learned without labels* (Uehara a, equations 13, 14): p(d) = softmax of 16 learned numbers. One table for all chords.

*Form 2. Counted table* (Chen and others 2012, sections 3.1-3.3, p.446-447; audio, one step per beat).

    p(d) = (number of training chords lasting d beats) / (number of training chords)
    one table for all chords;   D = 20 beats is the longest

    a[j,i] = chord-to-chord chance;  b_i(O_s) = fit of chord i to beat s
    pi_i = start chance (all equal)

    delta_t(i) = max over d = 1..D and j not i of
                 delta_{t-d}(j) * a[j,i] * p(d) * product for s = t-d+1..t of b_i(O_s)
    for t <= D also allow one span from the start:
                 pi_i * p(t) * product for s = 1..t of b_i(O_s)
    store the winning previous chord j and length d; trace back from the best end

  Their extras: 0.05 is added to the diagonal of a before normalising, so that the search can recover when a true length has p(d) = 0. But the printed recursion has j not equal to i (p.447), so as printed the diagonal is never used. MISSING: which of the two the program did; b is divided by its largest value for number range. Four clusters of songs by their length histogram (k-means) give four tables; the table with the highest likelihood is chosen per song before decoding.

*Form 3. Geometric* (plain hidden Markov model; also Harana equation 8).

    log p(d) = (d - 1) * log(stay) + log(1 - stay)

  Harana's version adds (v - u) x T[l,l], where u and v are the first and last frame and T[l,l] is the log chance of staying.

*Form 4. Depends on the past* (Korzeniowski and Widmer 2018, equation 2; audio).

    chord changes: P_L(next chord | earlier chords) * P_D(change | past)
    chord stays:   P_D(stay | past)

  P_D comes from a recurrent network with 256 units. Trained values are MISSING.

INFERRED step for our time grid: spans here have unequal lengths and can start off the beat. A table by whole beats does not cover 1.5 beats. Use length classes, or a smooth curve.

**Parameters**

| Symbol | Meaning | Value |
|---|---|---|
| project cap | | 16 beats |
| Uehara N_d | | 16 steps |
| Chen D | | 20 beats |
| Chen diagonal addition | | 0.05 |
| Chen clusters | | 4 |
| any fitted table p(d) | | MISSING in every source read |

**Output:** one number, log p(d), added once per span.

**Reported result**
- Chen (Table 1; pop audio; Uspop / Beatles): length table .8377 / .8352; plain beat model .8365 / .8361; clustered tables .8423 / .8419. The gain is small.
- Korzeniowski (Tables 2, 3; audio): mean log probability of the length model, network -2.014, negative binomial -3.946, geometric or exponential -4.003. Chord accuracy rose from .795 to .805 (major/minor).
- All of this is audio pop or rock, except Uehara. None is evidence for piano or orchestral scores.
- The project registry records from Pauwels 2016 (chapters 5-6) that the benefit depended on the collection. I did not reread Pauwels.

**Source:** as listed; PHASE6_ATOMIC_COMPONENT_REGISTRY.md, L2-19.

**Errors found in the folder's own summary:** none found in what I compared. A warning the registry does get right (Bonafonte): a shortcut that skips span starts is safe only for the single best path, not for summed weights.

**What must be decided before it can be built for us**
1. The family. INFERRED simplest honest choice: a smoothed counted table by length class, from our own labelled scores.
2. Whether it depends on metre, tempo or style. A chord per bar in 3/4 is 3 beats, in 4/4 it is 4.
3. Its weight against the note evidence. INFERRED: one length number per span is small beside note evidence summed over many steps.
4. That M and D_H do not both reward "one chord per bar".
5. The overflow rule.

---

### L2-19b Staying in a key or changing it

**State:** partial in the project (states and place fixed; no formula, no numbers). One published form is complete except its learned value.

**Question it answers:** How much does it cost to leave the present key, and which new key is cheaper?

**Inputs:** the previous key, the present key, the number of chord spans in the present key run.

**Rule or formula**

*Project rule:* D_K(n_H | K) is added when a run ends. T_K(previous, new) is added when a new run starts. Changes only at chord starts. It "does not set duration in beats" (PHASE6_INTERNAL_ATOM_INDEX_2026_11_20.md).

*Form 1. Uehara (a), equation 28.*

    stay:    log(1 - beta)                 once per chord change
    change:  log(beta) + log phat(new key)

  beta <= 0.01. phat depends on how well each key suits the whole piece, not on how near the new key is to the old one.
  INFERRED: a run then has a geometric number of chords. Its average is 1/beta, so at least 100 chords. At beta = 0.01 one change costs 4.6 plus -log phat, against a stay cost of 0.01.
  As D_K and T_K: D_K(n) = (n - 1) x log(1 - beta) + log(beta), and T_K = log phat(new). For the last run leave out log(beta).

*Form 2. Nested model* (Wakabayashi and Miura, above): a free table A_1[old key, new key], used only when the chord level finishes.

**Parameters**

| Symbol | Meaning | Value |
|---|---|---|
| beta | chance of change per chord | limit 0.01; learned value MISSING |
| phat | choice of new key | formula above; its normalisation is INFERRED |
| project cap | | 8 spans, then LONG_K |
| D_K, T_K | | MISSING |

**Output:** a number at each chord start: the charge for staying or changing.

**Reported result:** no separate test of this block. Uehara's key accuracy (Bach chorales) is 74.2 to 79.1 percent. Borrowed chords were still read as key changes.

**Source:** Uehara a, equation 28 and p.11; PH0-A1 sections 3-4.

**Errors found in the folder's own summary:** the cap of 8 spans has no support in the source closest to it (see the P-H0 notes).

**What must be decided before it can be built for us**
1. Whether nearness of keys counts, and by what table. Uehara has none.
2. A cap or a geometric law. INFERRED: the geometric law needs no cap and one number.
3. How to tell a brief tonicization from a change of key. No source here solves it.
4. Whether the count should be in chords. A count in chords depends on how finely the reading splits its chords.

---

### P-N0 (with PN0-A1) A whole-passage reading with a neural network scoring each span

**State:** partial. Only the span score has a published formula (Harana). The rest is named terms.

**Question it answers:** Which complete reading is best when a trained network judges how well each chord fits each span?

**Inputs:** the notes (L0), the time layer (L1), the selected passage S, the context C, and exactly the same admitted spans as method P-A0, including spans off the regular grid.

**Rule or formula** (PN0-A1 sections 2-4)

1. State of span i: Y_i = {K_i key and mode, H_i chord construction, B_i bass, Q_i function or seam}.
2. K_i is copied from the span before, unless a key change is taken. A change is legal only at a span start.
3. Illegal combinations are removed before the search, not repaired afterwards.
4. Score:

       Score(R) = sum over i of
                    [ neural_span(H_i, B_i | L0, L1)
                      + construction_compatibility(H_i | spelling, L0)
                      + context_function_seam(K_i, H_i, B_i, Q_i | L1, C) ]
                + sum over i of transition(K_{i-1}, Q_{i-1} -> K_i, Q_i)

5. Exact search for the k best derivations. No beam, no learned filter.
6. Group by agreement on S. Same status messages as PH0-A1.
7. Note roles are explained afterwards and do not change the ranking.
8. Unmetered music is out of range unless L1 supplies usable spans.

The search, INFERRED (not in the file):

    best[b][Y] = max over admitted spans (a,b) and legal Y' of
                 best[a][Y'] + transition(K',Q' -> K,Q) + local(a,b,Y)
    first span: best[b][Y] = local(0,b,Y)
    end: max over Y of best[end][Y]
    k best: keep k entries per cell, with back-pointers
    saving: only (K,Q) is needed from the previous span, so index the cell by (K,Q)

**Parameters**

| Item | Value |
|---|---|
| neural_span formula | Harana's (next section), but without a bass term and on a different grid |
| construction_compatibility, context_function_seam, transition | MISSING, form and values |
| weights between the terms | MISSING |
| k, labels, longest span, ties | MISSING |
| training loss and music | MISSING ("supervised conditional fitting") |

**Output:** as P-H0.

**Reported result:** none for this method.

**Source:** PHASE6_PN0_NEURAL_SPAN_READING_SPECIFICATION_2026_11_19.md; PHASE6_PN0_A1_PRIMARY_CONFIGURATION_2026_11_19.md; PHASE6_PN0_PH0_PROMOTION_GATE_REVIEWS_2026_11_19.md.

**Errors found in the folder's own summary:** PN0-A1 section 7 says the ambiguity is closed. The formulas are still absent. It also gives neural_span a bass argument; Harana takes the bass only as input and never scores a bass label.

**What must be decided before it can be built for us**
1. How a span that starts off Harana's grid is scored. INFERRED options: cut frames at every onset, or average frames by overlap.
2. How the bass is scored.
3. The three missing formulas and all weights.
4. Unlike PH0-A1, this method has no explicit length term. If Harana's transition term is kept, it brings in a geometric length by the back door. Decide whether to keep it, and do not count key or chord persistence twice.

---

### L2-16 Harana: a neural network that scores whole chord spans

**State:** complete except numbers. One formula is unclear as printed.

**Question it answers:** Which spans and which chord labels best explain the notes, judged span by span?

**Inputs** (section 3.1.1, p.677)
- Frames of 1/8 beat.
- X_n for each frame n: 12 numbers for how long each pc sounds in the frame, normalised; and 12 numbers marking the lowest pc (one 1, the rest 0).
- For training: labelled chords, 12 roots x 10 qualities = 120 labels. The names of the 10 qualities are MISSING.

**Rule or formula**

Symbols: Y = a list of spans. Y_i = (u_i, v_i, l_i) = first frame, last frame, label. H = one of three descriptions of a chord: root (R), quality (Q), pc set (PC). H(l) = that description of label l, as a vector of 0s and 1s. For PC it is the chord template rotated to the root.

1. *Total* (1)-(3):

       S(Y, X) = sum over i of S_i(Y_i, X; Y_{i-1})
       P(Y | X) = e^S(Y,X) / Z(X),   Z = sum of e^S over all segmentations

2. *Frame network* (4):

       E    = MLP( GRU( DenseNet(X) ) )
       DR_n = softmax( FC_R(E_n) );  DQ_n = softmax( FC_Q(E_n) )
       DP_n = sigmoid( FC_PC(E_n) )

   FC = one linear layer. DenseNet: three blocks of convolution over time, with pooling between them. GRU = a recurrent network cell.

3. *Attention over a span* (5), (6). For each description H, with D the frame outputs DR, DQ or DP:

       C_H(Y_i) = sum over frames n = u_i..v_i of
                  [ H(l_i) . D_n / sqrt(dim) ] * D_n

   **Unclear as printed.** The paper calls this scaled dot-product attention, which normally has a softmax over n. Equation 5 prints none. INFERRED effect: without softmax the score grows with span length; with softmax each span gives one vote of limited size, however long it is. Someone with the code can settle this.

4. *Presence score* (7):

       SH = H(l_i) . C_H(Y_i)

5. *Transition score* (8), (9). T[a,b] = log chance that label a in one frame is followed by b in the next, counted from the training labels.

       ST  = T[l_{i-1}, l_i] + (v_i - u_i) * T[l_i, l_i]
       S_i = (sum over the three H of SH) + lambda * ST

6. *Absence score* (10)-(12). Replace the 12 length numbers by 1 minus themselves. Pass them through the network. Form C_H_inact as in step 3.

       ASH = - H(l_i) . C_H_inact(Y_i)
       S_i = sum over H of (SH + ASH) + lambda * ST

   A chord loses when its own notes are strongly absent. The brackets are INFERRED; the paper prints "sum of SH + ASH". Whether the absent pass shares the same network values is not stated.

7. *Training* (13): loss = log Z - S(correct segmentation).

8. *log Z and best path.* The paper refers to Sarawagi and Cohen. Written out (the recursion is in Zaratiana A.3, equations 19, 20):

       A(0) = start
       A(v, l) = log-sum-exp over u <= v and l' of
                 A(u-1, l') + S_i((u,v,l); l')
       log Z = log-sum-exp over l of A(N, l)
       best path: use max in place of log-sum-exp and store (u, l')

   The transition for the first span is MISSING. INFERRED: use 0.

**Parameters**

| Symbol | Meaning | Value |
|---|---|---|
| lambda | weight of transitions | 0.001 (section 4.2) |
| sample length | | 96 frames = 12 beats, aligned to bar lines |
| learning rate / weight decay / dropout | | 0.0001 / 0.01 / 0.2 |
| layer sizes, pooling factor, output grid | | MISSING |
| longest span | | MISSING |
| smoothing of T, treatment of rests, ties, number of passes | | MISSING |

**Output:** one segmentation with chord labels. No key, no inversion, no Roman numeral, no second-best.

**Reported result:** test share of 321 pieces (BPSFH 32, Roman Text 82, Tavern 27, Lopez 180), 2:1 split, transposed to 12 keys for training. Tables 2-4.

| Model | root | quality | major/minor | overall | under | over | overall segmentation |
|---|---|---|---|---|---|---|---|
| Harana | .744 | .743 | .886 | .651 | .722 | .747 | .649 |
| network without spans (CRNN) | .735 | .714 | .865 | .634 | .681 | .738 | .639 |
| frog | .733 | .542 | .815 | .459 | .681 | .724 | .624 |
| rule-based semi-CRF | .684 | .645 | .847 | .600 | .666 | .741 | .625 |
| Harana without span model | .732 | .715 | | .634 | .678 | .740 | .639 |
| Harana without attention | .741 | .738 | | .650 | .716 | .749 | .645 |
| Harana without absence | .743 | .746 | | .643 | .719 | .748 | .650 |

The gain from spans over the plain network is 1.7 points overall. Time grows with the square of the passage length (p.681).

**Source:** yang_cwitkowitz_duan_2023_ismir_harana_neural_semi_crf.pdf, sections 3-5.

**Errors found in the folder's own summary (AUDIT_REPORT_003):**
- It says the time grows with the square of the segment length. The paper says sequence length.
- It marks Harana as best on quality, over-segmentation and overall segmentation. The best there are reduced versions: .746, .749, .650.
- It does not notice the missing softmax.
- It says attention filters out passing notes. That is an interpretation, not a result.
- It gives frog as ISMIR 2017. That slip is in Harana's own reference list. Uehara's reference list gives 2021.

**What must be decided before it can be built for us**
1. Softmax or not. This decides whether long spans are favoured.
2. The output grid after pooling, and spans off that grid.
3. The 10 qualities, or our own list.
4. Longest span allowed.
5. Second-best readings, key and inversion must all be added.

---

### L2-04a Throwing away hopeless spans before the search (filtered semi-CRF)

**State:** complete except numbers, for finding names in text. No musical version exists in the folder.

**Question it answers:** Which spans can be dropped so that the whole-passage search is small and fast?

**Inputs:** token vectors h_1..h_L from a pretrained language network. For music we would need our own vectors.

**Rule or formula** (Zaratiana and others 2023, section 3; A.3 p.14)

*Ordinary search, unfiltered* (19), (20). y = label. K = longest span. phi = span score. T = label-to-label score, with 0 at the start.

    alpha(0, .) = 1
    alpha(m, y) = sum over d = 1..min(K, m) and y' of
                  alpha(m-d, y') * exp( phi(m-d+1, m, y) + T[y', y] )
    Z = sum over y of alpha(L, y)
    best path: max in place of sum. (The paper prints delta(i-d); it must be m-d.)

*Filter* (9), (10).

    local(i, j, l) = w_l . ( h_i + h_{i+1} + ... + h_j )
    for each span (i, j): l* = label with the largest local score, "null" included
    keep (i, j, l*) if l* is not null; else drop the span

One label at most per span. No threshold. No "best n".

*Graph.* Kept spans are the nodes.
- Edge from s' to s if s' ends before s begins and no kept span lies wholly between them.
- start -> s if nothing precedes s. s -> end if nothing follows s.
- The paper's formula for "between" prints i_k* < j_k. Its sentence requires j_k* < i_k. The sentence is right.
- Gaps between spans are allowed. They mean "null".

*Path score* (11).

    S(y) = sum over spans of [ global(s) + T[l_previous, l] ]
    global has the same form as local, with its own w and the same sums of h
    first span: global only;  the edge to the end adds 0

*Training* (12)-(14).

    loss = L_local + L_global        (no weight between them)
    L_local  = cross-entropy of the label of every span; null spans count beta times
    L_global = log Z - S(correct path)
    during training: drop kept spans that overlap no correct span,
                     and add every correct span to the kept set

*Search on the graph* (Algorithms 1, 2). Sort the nodes in time order.

    Z:     a[start] = 1;  a[s] = sum over edges s'->s of a[s'] * exp(edge score)
    best:  b[start] = 0;  b[s] = max over edges of b[s'] + edge score;  trace back

Work grows with the number of nodes plus edges.

**Parameters**

| Symbol | Meaning | Value |
|---|---|---|
| beta | weight of null spans | in (0, 1]; tuned; value MISSING |
| K | longest span | MISSING ("without harming recall on training set") |
| learning rate | | 0.00002 text network; 0.0005 the rest |
| batch / passes | | 8 / at most 15 |

**Output:** a small graph of spans, and the best path.

**Reported result:** text only. F1 on CoNLL / OntoNotes / Arabic ACE (Table 1):
- plain CRF 92.75 / 89.57 / 83.61; semi-CRF 91.42 / 89.34 / 83.60; filtered 93.89 / 91.00 / 84.46.
- Speed against semi-CRF (Table 2): the search alone 18.5, 137 and 33.7 times faster; the whole program 1.8, 6.3 and 2.1 times.

**Source:** zaratiana_2023_filtered_semi_markov_crf.pdf, section 3, Algorithms 1-2, Tables 1-2, appendix A.3.

**Errors found in the folder's own summary (AUDIT_REPORT_057: do not build from it):**
- Span vector given as a joined vector with differences and products. The paper uses a plain sum.
- A threshold and a "top k" rule are invented.
- It requires spans to touch. The paper allows gaps.
- A weight between the losses, a range 0.1-0.3 for beta, and a longest span of 6 are invented.
- The F1 table is not the paper's. The stated gains (2.5 over CRF, 1.1 over semi-CRF) are the wrong way round: on CoNLL, Table 1 gives 1.14 over CRF and 2.47 over semi-CRF. The slip is already in the paper's own abstract; the audit copied it.
- "20 times faster than CRF" is true at most of the search step on one collection.
- "Convex" is not in the paper and is false for a neural network.
- The project's block list says "threshold open". The source has no threshold.

**What must be decided before it can be built for us**
1. A chord reading must cover the passage without gaps. This filter does not ensure that. INFERRED repair: after filtering, check that a path from start to end exists; restore dropped spans until one does.
2. Keep several labels per span. Keeping one label destroys alternative readings.
3. INFERRED safer rule: drop a span and label only if the best complete path through it is more than a margin below the best path overall. That needs a forward and backward best-score pass. The margin must be tested.
4. How loss is measured. PHASE6_C0_FILTER_SURVIVAL_CLARIFICATION_2026_11_26.md gives the check: did a permitted complete reading exist before the filter, and does one exist after it?
5. Our own span features and training labels.

---

### L2-17 / P-GNN0 Turning note-graph network scores into a complete reading

**State:** name only in the project. No operation is written (PHASE6_INTERNAL_ATOM_INDEX_2026_11_20.md, L2-17: "has not yet specified the operation"). Published networks give scores per onset or note. One 2026 paper names a decoder but gives no formulas.

**Question it answers:** How can scores for single notes become whole, consistent readings with alternatives?

**Inputs:** a graph of notes. Features per note: spelling, duration, metrical position (ChordGNN section 3.2).

**Rule or formula: what does exist**

*ChordGNN* (Karystinaios and Widmer 2023, sections 3.2-3.3). on(u) = onset of note u. dur(u) = its length.

1. Edges from the four relations:

       onset:   on(u) = on(v)
       during:  on(u) > on(v)  and  on(u) <= on(v) + dur(v)
       follow:  on(u) + dur(u) = on(v)
       silence: on(u) + dur(u) < on(v), and no note begins between them

2. Message passing (1). N_r(v) = neighbours of v by relation r. R = the set of relations.

       n_r = mean of h_u over u in N_r(v)
       h_{v,r} = ReLU( W_r * (h_v ++ n_r) )
       new h_v = mean over relations r of h_{v,r}

   (The paper writes W without an index for the relation. Separate W per relation is INFERRED from "heterogeneous".)

3. Merge notes with the same onset (2), (3):

       h' = h * W_pool
       g_u = h'_u + sum of h'_v over the other notes v at the same onset
       keep one note per onset; sort by onset

4. The onset row passes through an MLP, then two GRU layers, then one small MLP per task (11 tasks).
5. Loss (4): sum over tasks t of L_t / (2 gamma_t^2) + log(1 + gamma_t^2). gamma_t is learned.
6. Post-processing (3.3.1), trained afterwards: join the raw outputs of all tasks; one bidirectional LSTM layer; then one single-layer MLP per task.

Step 6 smooths. It is not a search. Labels can still contradict each other. There are no spans and no alternatives.

*AnalysisGNN 2025* (section 3.2): each task's raw output is projected to a common size, the tasks attend to each other, and each gets a refined output. Predictions stay per note. No passage search.

*Karystinaios and others 2026* (section 3.5, p.4) names the missing step: note scores are averaged per onset, or combined by a learned vote; then an "onset-level beam-search decoder" combines task scores "with legality checks on reconstructed Roman numerals and transition penalties for abrupt changes in key, degree, or inversion".
MISSING: the formulas, penalties, beam width and legality rules.

*INFERRED bridge, if we wanted one.* Let g_t(c) = log score of component c (key, degree, quality, inversion) at onset t. Span score = sum over the onsets in the span, and over the components, of g_t(c), each weighted by the time to the next onset. Feed this as neural_span into the P-N0 search.

**Parameters**

| Item | Value |
|---|---|
| ChordGNN hidden size / learning rate / weight decay / dropout | 256 / 0.0015 / 0.005 / 0.5 (section 4.2) |
| number of graph layers | MISSING in the parts I read |
| 2026 beam width and penalties | MISSING |

**Output:** labels per onset or note.

**Reported result**
- 2026, Table 4, change in Roman numeral accuracy on the AugmentedNet test set from adding each step: learned vote -0.0013; repeated refinement +0.0092; beam search **-0.0343**; component-first refinement -0.0381; component beam -0.1146. The paper states that these steps do not improve accuracy when nothing is known in advance.
- 2026 base network, Table 1: Roman numeral .576 (AugmentedNet set) and .578 (DLC). ChordGNN with post-processing: .518.
- ChordGNN post-processing helped its own network: 46.2 to 49.1 on Beethoven sonatas and 48.9 to 51.8 on the full set (Table 1).

**Source:** karystinaios-widmer-2023-chordgnn.pdf; karystinaios_2026_prediction_collaboration_interactive_symbolic_roman_numeral.pdf; AnalysisGNN 2025 text.

**Errors found in the folder's own summary:** the short extract for the 2026 paper lists L2-17 as relevant but does not mention that the paper tried this very step and that it lowered accuracy. That is worth recording.

**What must be decided before it can be built for us:** whether to build it at all. The one published test of a similar decoder was negative. But its scores and penalties are not printed, so the test does not settle our case. If built: the bridge formula, the weights, and how independent task scores are kept from counting the same note many times.

---

### L2-15 / P-M0 Finding metre and harmony together

**State:** name only in the project. Two published methods are described in the folder. Both are partial: the steps are clear, but most weights are missing.

**Question it answers:** Where are the strong beats and where do the chords change, when each depends on the other?

**What the project has:** PHASE6_PM0_METER_HARMONY_FEASIBILITY_AUDIT_2026_11_19.md. A joint state J = {metre M_j (beat period, phase, strengths), harmonic spans Y_1..Y_n}. One shared term for boundaries. Three test arms. No formula, no size, no search. It is blocked for lack of annotated music. It is limited to scores that have a metre but where the phase is in doubt.

#### Method 1: Temperley and Sleator 1999 (preference rules)

**Inputs:** notes with onset, offset, pitch. Time in units of 35 ms.

**Rule or formula**

*Metre* (p.12-15, 25).
1. Length of a note = the larger of its duration and its registral gap. Registral gap = time to the next onset within 9 semitones.
2. Note score of a time point = number of onsets there, weighted by length. Exact function MISSING.
3. The main beat (level 2) has an interval from 400 to 1600 ms. For a row of beats B_1, B_2, ...:

       score = sum over n of [ note_score(B_n) * sqrt(B_n - B_{n-1})
                 - c * | (B_n - B_{n-1}) - (B_{n-1} - B_{n-2}) | ]

   c is MISSING. The best row is found by dynamic programming over (last beat, last interval).
   (The single line is INFERRED from the text's separate rules.)
4. Level 3: the same, choosing beats from level 2, with one or two level 2 beats between neighbours.
5. Level 1: divide each main beat in two or three, with a penalty for switching.
6. Level 4: note length is ignored; a bonus favours starting on the first level 3 beat.

*Harmony* (p.16-19).
1. Segments = the beats of the lowest level.
2. For each segment and each root, add the fit of each note. From best to worst: 1, 5, 3, flat 3, flat 7, flat 5, flat 9, then "ornamental". Values MISSING.
3. An ornamental note costs less if a stepwise note follows soon and if it is metrically weak.
4. Changing root costs a penalty, larger on weaker beats.
5. Roots lie on the line of fifths (... F C G D ...). A penalty grows with the distance of the root from the average of recent roots; recent ones weigh more.
6. A further rule chooses note spellings so that nearby notes lie close on the line of fifths (p.16-17). Root and spelling are chosen together.
7. Dynamic programming over a four-dimensional table (p.19; its dimensions are not listed there). For roots alone the state is (segment, root, average position in small ranges): Temperley 2001, p.157-158. 48 roots. States worse than the best by more than a constant are dropped.

   Their worked example (Fig. 5, change penalty 2): the path C G E E A scores 21. I rechecked the sum.

*Joining the two* (p.25). The authors did **not** find an efficient way to search both together. They do three passes:
1. Metre program, main beat and lower levels only (this first step is stated in Temperley 2001, p.46).
2. Harmony program with that limited metre. Keep only the times of chord change ("prechord" events).
3. Metre program again, with an added bonus for strong beats at those times. Then the harmony program again.

**Parameters:** main beat 400-1600 ms; register window 9 semitones; 5 levels; 48 roots. All weights MISSING; they were set by trial and error (p.20).

**Output:** a metrical grid and a row of roots. No quality, no key, no alternatives.

**Reported result:** worked examples only, no accuracy table. (The 2001 book, p.45, gives scores for the metre program alone.)

#### Method 2: Temperley 2009 (a real joint search)

**Inputs:** notes with onset, offset, pitch. Time in units of 50 ms.

**Rule or formula** (JNMR 38(1), 3-18; equations 4, 5)

    P(M, H, S, N) = P(N | M,H,S) * P(H | M) * P(S | M) * P(M)
    find the M, H, S with the largest value

M = metre, H = roots, S = melodic streams (voices), N = notes.

1. *Metre.* Levels 0-3; level 2 is the main beat. The first beat interval favours 600-800 ms. Each later interval depends on the one before. Levels 3 and 2 may each be duple or triple; level 1 only duple.
2. *Harmony.* Roots change only on main beats. The first root is free. Change is likelier on a level 3 beat than on a level 2 beat. A new root a fifth up or down is likely; all others share a low chance.
3. *Notes.* On levels 3 and 2 the chance of an onset depends only on the level. On levels 1 and 0 it depends on whether the stream has a note at the neighbouring stronger beats (p.8). Pitch = nearness to the last pitch x fit to the root, rescaled to add up to 1.
4. *Search.*
   a. Find the streams first, with flat metre and harmony.
   b. For each pair of times (j, i) that could be one main beat, and each root R, find the best lower-level beats by trying them all. Call the score local(j,i,R). Add an ad hoc penalty for a non-chord note not followed by step.
   c. Then, with (k, j) the beat before and R' its root:

          best(j,i,R) = local(j,i,R)
                        * max over k, R' of
                          best(k,j,R') * P(i-j | j-k) * P(R | R')

      The product form is written from the text of p.11-12.
   d. Trace back. Duple and triple division are run separately; the better one wins.
   e. Second pass: try the five options for level 3, each with its own phase score (values MISSING), and redo the harmony for each.

So the main beat and the roots are found together. Level 3 and the streams are not.

**Parameters**

| Item | Value |
|---|---|
| share of beats with a chord change (Table 1) | level 3: 71.5%; level 2: 22.3%; level 1: 2.4% |
| chance of an onset by context (Fig. 4) | neither neighbour .003; note before .01; note after .43; both .37 |
| expected number of streams | 2 |
| remaining tables (50 distributions in all, 42 of them two-valued; p.8) | MISSING |

**Output:** beats, streams, one root per beat. No quality, key, or second answer.

**Reported result** (46 piano excerpts from a harmony textbook):
- main beat right in 37 of 46 (80.4%); the older Melisma program 32 of 46 (69.6%). On performed versions, 14 of 19 for both.
- roots right 78.7%; Melisma 80.8%, but Melisma was given the correct metre.

**Source:** temperley_sleator_1999_cmj_meter_harmony_preference_rules.pdf; temperley_2009_jnmr_unified_probabilistic_polyphonic_analysis.pdf; Temperley 2001 book, p.45-47.

**Errors found in the folder's own summary**
- PHASE6_PM0 audit does not mention Temperley 2009. That is a working joint method and the nearest thing to P-M0. (Another folder file, academia_chat_2026_12_04/co-scientist-outputs/joint-meter-harmony/question-8-evidence.md, does list it.)
- PHASE6_PM0 speaks of an "optimisation" that relates metre and harmony jointly in the 1999 paper. The 1999 authors say they had not found one.
- AUDIT_REPORT_020: lists 7 and 9 where the paper has flat 7 and flat 9; adds "inversely proportional" for a penalty; gives the pass order as metre-harmony-metre-harmony "successfully recovers", where p.25 starts from the harmony program (the 2001 book supports a first partial metre pass); claims all five levels were found, where the paper reports doubts; misreports the German sixth example; says "proves" of a few examples.
- Temperley 2009's Table 2 caption swaps two measures (TD, UD) compared with its own text.

**What must be decided before it can be built for us**
1. Whether we need it. A written score already prints its metre. The case is narrow: hemiola, displaced accents, wrong or missing bar lines.
2. INFERRED cheap version: try each candidate metre (each phase), run the harmony method under each, add the two scores, and rank. This is exact if the candidates are few. The weight between the scores is MISSING.
3. Score time instead of milliseconds. Every constant above is for performed time.
4. Do not reward a chord change on a strong beat in both the metre term and the harmony term.

---

### L2-18 / P-J0 Finding harmony and larger structure together

**State:** name only. No algorithm exists anywhere in the folder.

**Question it answers:** Can phrase structure, form or reduction help choose between chord readings?

**What does exist**
1. PHASE6_PJ0_SOURCE_AND_ANNOTATION_FEASIBILITY_AUDIT_2026_11_19.md: a joint state J = {reading Y, relation tree R}. The relation list, tree depth and search are undecided. No music labelled with both was found. Blocked.
2. PHASE6_FOCUSED_DESIGN_REVIEW_PB0_PJ0_2026_12_02.md: three arms: explain structure afterwards; use fixed cues; search both together. It also gives a useful check:

       sum over trees T of w(H) * p(T | H) = w(H)

   w(H) = score of harmony H. If the tree probabilities add up to 1 for each harmony, adding trees cannot change the order of harmonies. Only a cut-off, a "best tree only" rule, or an unnormalised tree score can.
3. PHASE6_L2_18_PHRASE_AND_FORM_CUE_REVIEW_2026_12_02.md: one small cue that could be tested. For a major-key Classical exposition with known landmarks:

       share(reading) = time in the dominant key / total time,
                        from the start of the second group to a common end point

   Prefer the reading with the larger share. Equal shares give no preference. If a landmark is missing, keep the original order. If the second group was itself found by its key, do not count the key again. The weight is MISSING.
4. Published neighbours: Harasim 2019 (joint tree of harmony and rhythm, equation 6; the chords are given, 75 jazz standards); Foscarin 2023; Marsden 2010 (reductions). None chooses chords from the notes and the structure together.

**Inputs, parameters, output:** MISSING, except as above.

**Reported result:** none.

**Errors found in the folder's own summary:** none found. PHASE6_PJ0_BEETHOVEN_FORM_ANNOTATION_CHECK_2026_12_02.md rightly says that form labels do not supply reductions.

**What must be decided before it can be built for us:** the kind of structure; the labels; where the test music comes from. The fixed cue in item 3 is the only piece that could be tried now, and it needs a weight and form landmarks.

---

### What a builder can take from this part

INFERRED, in order of readiness:
1. The search for P-H0 is written out above and can be coded now with placeholder terms.
2. Usable terms: Uehara's templates (one number, w), a counted chord-length table, and a one-number key-change charge (beta).
3. Three choices change results most: whether chord-to-chord motion counts; whether equal neighbours may touch; how key length is counted.
4. Harana needs its softmax question settled from its code before anyone rebuilds it.
5. The filter should not be copied from AUDIT_REPORT_057.

---

### Checked against the sources

Second reader, 25 December 2026. Papers were read as page images where a formula mattered.

**Checked and right**

1. P-H0 and PH0-A1: states; limits (0 < d_H <= 16 beats or LONG_H; 1 <= n_H <= 8 spans or LONG_K); the six-term score; the ownership table; exact best-k search; `no_complete_reading`; supervised fitting.
2. "No formula for any P-H0 term": I searched the folder and found none.
3. The written-out P-H0 search agrees with the score formula (with the LONG_K line now added).
4. P-N0 and PN0-A1: state, score, support, search, missing items.
5. Uehara (a): equations 1–7 and 9–36, templates (Table 2), w, beta <= 0.01, 16 steps, no root following itself (p.5), training settings, Tables 5–6.
6. **Inversion table: the claim is right.** Paper (a) p.12 and paper (b) p.28 both print the header (bass - r) mod 12, and in both the entries fit (r - bass) mod 12. The corrected table above is right.
7. Uehara (b): equations 2–38, gamma and delta, 16 and 240 passes, Tables 6–8.
8. Uehara and Tojo 2025: two pages, no equations, no figures of accuracy.
9. Harana: equations 1–13 (p.677–679). The span score is as printed. Equation 5 prints no softmax. 96 frames, 321 pieces, Tables 2–4. No code for Harana or Uehara is in the folder. Errors listed for AUDIT_REPORT_003.
10. Filtered semi-CRF: equations, Algorithms 1–2, speeds 18.5, 137, 33.7 and 1.8, 6.3, 2.1. The paper has no threshold.
11. Korzeniowski and Widmer: equation 2, −2.014, −3.946, −4.003, .795 to .805. Chen 2012: the recursion with j not i (p.447), D = 20, Table 1.
12. ChordGNN: four edge rules, equations 1–4, 11 tasks, sizes, Table 1 (46.2 to 49.1; 48.9 to 51.8). The number of graph layers is not printed.
13. Karystinaios 2026: section 3.5 quotation, Table 1 (.576, .578, .518), all five Table 4 changes. The project's extract does not mention the negative result.
14. Temperley and Sleator 1999: 35 ms, 9 semitones, 400–1600 ms, square root, order of fit, 48 roots; Fig. 5 path sums to 21; no joint search found (p.25). Temperley 2001, p.45–46: first pass and "prechord" events.
15. Temperley 2009: equation 4, 50 ms, 600–800 ms, Table 1, Fig. 4, search (p.11–12), 37 and 32 of 46, 14 of 19, 78.7 and 80.8; the swapped caption of Table 2.
16. AUDIT_REPORT_020 errors; the PM0 audit does not mention Temperley 2009.
17. L2-18: the three arms, the sum over trees, the second-group cue without a weight; Harasim 2019 equation 6 and 75 pieces.

**Corrected**

| # | Before | After | Source |
|---|---|---|---|
| 1 | Seam motion always needs the previous span, so formula and table disagree | Only if the seam is two spans | PH0-A1 (H_i, Q_i, ownership table) |
| 2 | LONG_K: no charge while it grows | A charge per extra span must be added at each step | PH0-A1 §2 |
| 3 | Wakabayashi: sum over siblings j | Siblings include i itself | Wakabayashi and Miura, p.2 |
| 4 | Wakabayashi: no end formula | End formula added | same, p.5, Algorithm 2 |
| 5 | Uehara tonic: no word on the paper's own reason | Reason added; it fits mode 1 only | Uehara (a), p.12, Fig. 4 |
| 6 | Chen: 0.05 on the diagonal | Added before normalising; as printed the search never uses it | Chen 2012, p.447 |
| 7 | AUDIT_REPORT_057 gains "wrong" | Swapped, and already swapped in the paper's abstract | Zaratiana, abstract, Table 1 |
| 8 | L2-17 quotation placed in the component registry | It is in the internal atom index | PHASE6_INTERNAL_ATOM_INDEX_2026_11_20.md, line 84 |
| 9 | Temperley and Sleator search over (segment, root, average position) | Spelling rule added; the 1999 table has four dimensions; that state is from the 2001 book | 1999, p.16–19; 2001, p.157–158 |
| 10 | Temperley 2009: every onset depends on neighbours | Only on levels 1 and 0 | p.8 |
| 11 | Temperley 2009: five options for level 3 | Each also has a phase score | p.12 |

Rows 2, 3, 4, 9, 10 and 11 change what a builder would write. Rows 1 and 6 change a choice left open.

**Could not be checked**

- Everything marked INFERRED is reasoning, not a source statement. I checked it only for conflict with the sources.
- Whether Harana's code applies a softmax, and whether Chen's program used the diagonal. No code is held.
- Foscarin 2023 and Marsden 2010 (L2-18) were not opened.
- Pauwels and Bonafonte were checked only through the project's own notes.

---

# Part 3 of 4: Key, chord-label and certainty parts

How to read this file. "p." is the page of the PDF in `external_documents`, or the printed page where that is said. **MISSING** = the source does not give it. **INFERRED** = my own conclusion, not in a source. "AUDIT nnn" = `AUDIT_REPORT_nnn_*.md` in the folder. Folder files are named without their path. Formulas were checked against images of the PDF pages, not only the text extracts.

Overview

| Part | State |
|---|---|
| L2-02 pitch scapes | complete except numbers, as published. Use inside P-A0: name only |
| L2-03 Choi | complete, except the list of 13 turnarounds and some ties |
| L2-05a chord by parts | complete except numbers |
| L2-05b rebuild the chord | partial |
| L2-06 frog model | complete except numbers and trained weights |
| L2-21 / P-MB0 modular search | partial (search settings missing) |
| L2-09a certainty | partial (tests exist, no chosen method; usable formulas are held) |
| L2-09b showing several methods | partial (rule exists, the order is missing) |
| L2-10 user settings | name only |
| Pivot chords in the ranking | partial (questions, no numbers) |
| P-AF, P-AK, P-AP, P-AN | partial, each in a different way |
| P-B0 | partial, not runnable |

---

### L2-02 Pitch scapes: pitch content over every span of time

**State:** complete except numbers (as published). There is no rule in the folder that turns it into a term of P-A0.

**Question it answers:** For every start and end time in a piece, which pitch classes sound and for how long, and which key does that suggest? A second model groups whole pieces by their typical key plan.

**Inputs:** Notes with onset, offset and MIDI pitch. Time in quarter notes. Twelve pitch classes, no spelling.

**Rule or formula**

*A. The scape*
1. Let Tt be the multiset of tones sounding at time t. Doubled pitch classes count each time.
2. Density at t, for pitch class pi in 0..11 (eq. 2, p. 2):
   `delta(pi|t) = (1 / max(1, |Tt|)) * sum over tau in Tt of [tau mod 12 = pi]`
   So each moment shares one unit of weight among its sounding notes. A silent moment gives 0.
3. Scape value for a span ts < te (eq. 3, p. 3):
   `S(pi|ts,te) = ( c + integral from ts to te of delta(pi|t) dt ) / ( te - ts + 12*c )`
   c is a smoothing count added to each pitch class.
4. INFERRED: with rests in the span the twelve values add to less than 1, because the integral is shorter than te - ts. To make a true distribution, divide by their sum, or replace te - ts by the sounding time. The paper does not discuss it.
5. INFERRED, for speed: delta changes only at note onsets and offsets. Keep cumulative integrals at those times. Any span then costs one subtraction.

*B. Key per span (the "key scape", sec. 2.1)*
1. Compare S with a profile for each of 24 major and minor keys. This gives a score per key.
2. `p(k) = softmax(score_k)`.
3. In the plots, hue = tonic, lightness = mode, saturation = how sure the distribution is (entropy).
4. MISSING: the score function (correlation, dot product or other) and the softmax scale. The profiles are cited (Albrecht, Krumhansl, Temperley). Their numbers are not printed in this paper, but the cited papers are in the folder. Albrecht and Shanahan 2013 (Appendix, printed p. 67), from the tonic up in semitones: major .238 .006 .111 .006 .137 .094 .016 .214 .009 .080 .008 .081; minor .220 .006 .104 .123 .019 .103 .012 .214 .062 .022 .061 .052.

*C. Prototype of a group of pieces*
1. T is the piece length. Rescale each span: `tc = (ts+te)/(2T)` (centre), `tw = (te-ts)/T` (width) (eq. 9).
2. `alpha_pi(ts,te) = exp( alphatilde(tc, tw, pi) )` (eq. 8). Alpha holds 12 positive Dirichlet parameters. They are not normalised.
3. `alphatilde(x) = sum over n of theta_n * exp(2*pi_const*i * k_n . x)`, with x = (tc, tw, pi) (eq. 10–11). pi_const is 3.14159...
4. n = (nc, nw, npi), nc in -Nc..Nc, nw in -Nw..Nw, npi in -6..6 (eq. 12).
5. `k_n = ( sigma_c*nc, sigma_w*nw, (npi+tau)/12 )`, `sigma = 1 - 1/(2N)` with N = Nc or Nw (eq. 13). tau in 0..11 is the transposition.
6. Coefficients come in conjugate pairs: theta_(-n) = conjugate(theta_n). The npi = ±6 terms are real. Store a real array of (2Nc+1) x (2Nw+1) x 12.
7. INFERRED: eq. 13 as printed looks like a misprint. (npi+tau)/12 changes the frequency. The text speaks of a phase shift. A true transposition is the phase npi*(pi+tau)/12.
8. Fit of one piece d (eqs. 5, 6, 16): `log p(d|alpha) = average over spans of log Dirichlet( S(ts,te) ; alpha(ts,te) )`.
   In continuous form: `(2/T^2) * double integral over 0 <= ts < te <= T`.
   Here `log Dirichlet(P;a) = logGamma(sum a) - sum logGamma(a_pi) + sum (a_pi - 1)*log P_pi`.
9. Corpus likelihood (eq. 15): `sum over d of log sum over c, tau of p(d|alpha of cluster c moved by tau) * p(c) * p(tau)`. Both priors are uniform.
10. Membership (eq. 17): `p(c,tau|d) proportional to p(d|alpha_c,tau) * p(c) * p(tau)`.
11. Training: gradient descent with Adam on the negative of step 9, divided by the number of pieces.
12. Splitting: fit one cluster. Copy it to two, add tiny noise, and refit with each piece weighted by its membership of the parent. Repeat to depth 3 (8 clusters). Then refit each level without parent weights.

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| c | smoothing count | 1 | chosen by authors |
| grid | time points per piece | 50, giving 50*49/2 = 1225 spans | chosen |
| Nc, Nw | number of Fourier terms | MISSING | – |
| learning rate | Adam | 1e-5 warm start, then 1e-3 | chosen |
| split noise | | 1e-8 | chosen |
| clusters | | up to 8 (depth 3) | chosen |
| start values of theta, stopping rule | | MISSING | – |
| key profiles | | not printed here; held in the cited papers (see B.4) | – |
| key score, softmax scale | | MISSING | – |

**Output:** Scape: 12 numbers per span. Key scape: 24 probabilities per span. Clusters: soft membership and best transposition per piece.

**Reported result:** 155 Baroque MIDI pieces: Bach 84%, Scarlatti 12%, Händel 4%. The first split separates minor from major (77.29 and 77.71 expected pieces). Deeper prototypes resemble plans such as i–III–i and I–V–vi–I. The reading is by eye. No key accuracy was measured.

**Source:** Lieck and Rohrmeier, ISMIR 2020, PDF pp. 2–7. The two extracts in `all_extracted` differ only in headings and page marks. The paper names public code, `pitchscapes`. It is not in the folder.

**Errors found in the folder's own summary (AUDIT 059):**
- It writes the likelihood as an integral of KL divergence with a factor 1/Z. The paper uses a Dirichlet density at each span (eqs. 5–6).
- It makes the prototype a softmax distribution. The paper exponentiates to unnormalised Dirichlet parameters (eq. 8).
- Its density uses a set of notes. The paper uses a multiset, so doublings count.
- It omits the sigma scaling.
- It names Corelli, Vivaldi and Telemann. The corpus is Bach, Händel and Scarlatti.
- "Over 96% home key correct" and "100% separation" are not in the paper.
- Its KL key score and code sketch are its own. They also disagree with each other.

**What must be decided before it can be built for us**
1. Which key profile (tables are held, see B.4) and the score function.
2. Which window lengths around a chord count, and how they are weighted.
3. Whether spelling is kept. The paper's 12 classes merge C-sharp and D-flat.
4. Which term of P-A0 owns this evidence. See P-AK.
5. Only parts A and B are needed for key evidence. Part C describes whole pieces.

---

### L2-03 Choi: cut a jazz chord progression into keys

**State:** complete, except the 13 turnaround patterns and some tie rules.

**Question it answers:** Where does the key change in a chord progression, using as few keys as possible?

**Inputs:** Chord symbols (mostly sevenths) with durations in quarter notes. 4/4. Sections are multiples of four bars. No notes. I6, Im6 and ImMaj7 count as the I chord (p. 52).

**Rule or formula** (printed page numbers)

*Step 1. Beat strength* (Fig. 4, p. 53). Four bars of four beats:
`5 1 2 1 | 3 1 2 1 | 4 1 2 1 | 3 1 2 1`. Larger is stronger.

*Step 2. Group chords into analysis elements (AEs)* (pp. 52–57)
- **Dominant resolution:** a dominant seventh whose root falls a perfect fifth to the next chord. The dominant is on the weaker beat, the target on the stronger.
- **Substitute dominant:** the dominant a tritone away. Its root falls a semitone.
- **Related IIm7:** an m7 chord (or m7b5 for a minor target) whose root is a perfect fourth below the dominant's root. The IIm7 is on the stronger beat, the dominant on the weaker. It may also precede the substitute dominant.
- **Extended dominant:** a chain of dominants, each resolving to the next. It may contain substitutes and related IIm7s.
- **Interpolated dominant:** an inserted substitute dominant that resolves down a semitone. Its target must already belong to a larger structure. That target is either the target of a dominant resolution, or the dominant of a related IIm7 pair, or a later member or the final target of an extended dominant.
- **Turnaround:** a match in a library of 13 patterns. Each pattern implies one or more keys.

Do the grouping in this order. Each pass runs in linear time:
1. Turnarounds, each becoming one AE.
2. Related IIm7 pairs. The dominant may be preceded by an interpolated dominant.
3. Extended dominants. Same allowance.
4. Remaining interpolated dominants.

MISSING: what to do when two matches of one pass overlap.
MISSING: the 13 patterns (Coker 1987, App. D). Two examples are printed. `IIIm7 bIIIm7 IIm7 bII7` is Am7 Abm7 Gm7 Gb7 and implies F major or F minor. `Eb6 Cm7 Fm7 Bb13` implies E-flat major (p. 60).

*Step 3. Category and cost of each AE in each key* (Table 1, p. 59). Lower is better.

| Category | Major key | Minor key | Cost |
|---|---|---|---|
| Root | IMaj7 | Im7 | -6 |
| Diatonic | IIm7, IIIm7, IVMaj7, VIm7, VIIm7b5 | IIm7, bIIIMaj7, IVm7, Vm7, bVIMaj7, bVII7 | -5 |
| Primary dominant | V7 | V7 | -4 |
| Substitute primary dominant | bII7 | bII7 | -3 |
| Secondary dominant | VI7, VII7, I7, II7, III7 | VI7, bVII7, I7, II7, bIII7, IV7 | -2 |
| Substitute secondary dominant | bIII7, bV7, bVI7, IV7, bVII7 | bII7, II7, bV7, bVI7, VII7 | -1 |
| Blues | IV7 | – | 0 |
| Modal interchange | Im7, IIm7b5, bIIIMaj7, IVm7, Vm7, bVIMaj7, bVII7 | – | 0 |
| Diminished | any diminished | any diminished | 0 |
| Unknown | all others | all others | infinity |

Categories of grouped AEs:
- An interpolated dominant takes the category of its target.
- A related-IIm7 pair takes the category of its dominant.
- An extended dominant takes the category of its last member.
- A turnaround costs 0 in a key it implies, and infinity elsewhere. MISSING: whether it counts as Root or as a dominant in the tests of step 5.

Some chords appear in two rows, for example IV7 and bVII7 in major, or bVII7, II7 and bII7 in minor. The tie rule is MISSING. INFERRED: take the lower cost. The choice also matters in step 5, because the two rows can differ on "is a dominant".

*Step 4. Cost of a segment in key k*
`t(k,i,i) = category cost of AE i in key k`
`t(k,i,j) = t(k,i,j-1) + t(k,j,j)`
`d(k,i,j) = t(k,i,j)` if the segment is valid in k (step 5), otherwise infinity.
`dbest(i,j) = min over the 24 keys of d(k,i,j)`. Keep the key that gives it.

*Step 5. When a segment i..j is valid in key k* (pp. 59–64). All four must hold.
- **r:** it contains at least one Root AE.
- **f:** its last AE is not in DOM. DOM is the primary, secondary, substitute primary and substitute secondary dominants.
- **u:** no AE is Unknown.
- **e:** it hides no modulation to a related key. Check every row of Table 2 (p. 62):

| Key k | Related key | Test | Where |
|---|---|---|---|
| major | bIII, bVI | simple | ANY |
| major | Im, IIm, IIIm, IVm, Vm | simple | EP |
| major | IV, VIm | long | ANY |
| major | IV, VIm | short | EP |
| minor | bIII, bVI | simple | ANY |
| minor | IIm, Vm | simple | EP |
| minor | IVm | long | ANY |
| minor | IVm | short | EP |

A run h..l inside the segment, and strictly shorter than it (p. 64), counts as a hidden modulation if, analysed in the related key, all these hold:
- every AE is of an allowed category;
- the duration test is true;
- at least one AE is Root;
- the last AE is not in DOM.

With `dur` = total quarter notes, `rdur` = those of Root AEs, `odur` = the rest:
- **simple:** categories {Root, Primary dominant}; dur >= 8.
- **long:** categories {Root, Diatonic} and all of DOM; dur >= 32 and 4*rdur >= odur.
- **short:** categories {Root, Primary dominant}; dur >= 8 and 2*rdur >= odur and odur > 0.

ANY = the run may lie anywhere. EP = it must touch an end of the segment (h = i or l = j).

Fast check (p. 64). For each key and each Table 2 row, find all maximal runs that pass. Give the AEs of each run one odd number z, and those of each gap one even number, all different. The row is satisfied:
- for ANY, if `z_i = z_j`. This includes a segment that lies wholly inside one maximal run: it stays valid, because its own key could be the related one;
- for EP, if `z_i = z_j`, or both are even.

*Step 6. Best division* (p. 58)
`c_0 = dbest(0,0)`
`c_i = min( dbest(0,i), min over j = 1..i of [ c_(j-1) + dbest(j,i) + M ] )`
Store the best j. Trace back from the last AE.
- M is one constant. It must exceed `-t(k,0,n-1)` for every key. The number of key changes is then made smallest first, and fit decides second. INFERRED: 6n + 1 is always large enough, where n is the number of AEs.
- The distance between keys plays no part.
- Total time is O(n^2). MISSING: rule for equal totals.

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| Table 1 costs | fit of a category | -6 to 0, infinity | trial and error on the test tunes; stable if the ranking is kept |
| M | cost of one key change | any value above the bound | logical bound |
| 8, 32 | shortest hidden modulation, quarter notes | 2 bars, 8 bars | hand-set |
| 4, 2 | limits on odur against rdur | 4, 2 | hand-set |
| turnarounds | pattern library | 13, MISSING | Coker 1987 |

**Output:** One best list of segments with keys, and the AE structure. No probabilities and no second-best list.

**Reported result:** 78 jazz tunes (Coker, App. D), pp. 64–65. 57 match Coker exactly. 13 have the same keys but assign some dominants differently. 5 have more segments, 3 have fewer. **Caveat:** the costs were tuned on the same tunes.

**Source:** Choi, "Jazz Harmonic Analysis as Optimal Tonality Segmentation", Computer Music Journal 35(2), 2011, pp. 49–66.

**Errors found in the folder's own summary (AUDIT 060).** The wrong cost formula, exactly:

| AUDIT 060 says | Choi says |
|---|---|
| Fit cost is 0 for diatonic chords, with positive penalties for secondary, substitute and outside chords | Costs are negative rewards: Root -6, Diatonic -5, V7 -4, down to 0. Unknown is infinite |
| No separate reward for the root chord or V7 | Root and V7 have their own values |
| A key change costs mu + gamma * (distance between keys) | A key change costs one constant M, whatever the keys |
| mu is moderate (2.5 in its code) | M exceeds any possible gain in fit |
| Search over V(j, key) with a maximum segment length of 16 | Recursion c_i holds no key and has no length limit |
| Time O(N * keys^2), elsewhere O(N) | O(n^2) |

It also:
- leaves out all four validity tests and Table 2, without which the method gives different answers;
- calls an interpolated dominant a passing chord;
- claims results for *Giant Steps* and *All the Things You Are*, which the paper never mentions;
- gives wrong bars for *Solar* (paper: C minor 1–2, F 3–6, E-flat 7–9, then D-flat, then C minor);
- does not report the real 57 of 78.

**What must be decided before it can be built for us**
1. Who supplies chords, with uncertainty, from a score.
2. How plain triads map to a table written for sevenths.
3. The turnaround library.
4. Metre other than 4/4, and the 8 and 32 beat limits in it.
5. Classical style. The rules forbid a segment that ends on a dominant, so a half cadence at a key change fails test f.
6. Several answers instead of one. A k-best version of step 6 would be our addition.

---

### L2-05a Jiang: score a chord by its parts

**State:** complete except numbers (weights not in the folder). Audio only.

**Question it answers:** At each moment, how likely is each root, triad, bass, seventh and extension?

**Inputs:** Audio at 22,050 Hz. Constant-Q spectrum: 252 bins, 36 per octave, C1 to C7, hop 512 samples.

**Rule or formula** (printed pp. 645–647)
1. Split each chord label into parts:
   - Triad type {N, maj, min, sus4, sus2, dim, aug}, joined with the root C..B
   - Bass {N, C..B}
   - Seventh {N, 7, b7, bb7}
   - Ninth {N, 9, #9, b9}
   - Eleventh {N, 11, #11}
   - Thirteenth {N, 13, b13}. A sixth is stored as a 13th.
2. Root and triad form one class: `c1 = (triad index - 1)*12 + root index + 1`. "No chord" is class 1 in every part. INFERRED: c1 has 1 + 6*12 = 73 classes, counting triad and root from 1 without N.
3. Network, in order:
   - three conv layers 3x3, 16 channels; max pool 1x3
   - three conv layers 3x3, 32 channels; pool 1x3
   - two conv layers 3x3, 64 channels; pool 1x4
   - two conv layers 3x3, 80 channels, with no padding in frequency
   - batch norm and ReLU after each conv
   - bidirectional LSTM, 96 units each way
   - one linear layer, then six softmax outputs (eq. 1).
4. Training loss (eq. 2): `L = - sum over t, part i, class k of w(i,k) * [k is correct] * log a(t,i,k)`. a is the softmax output.
5. Class weight (eq. 6): `w = min( (n_k / max n)^(-gamma), wmax )`. n_k counts class k in training. Larger gamma lifts rare classes more.

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| gamma, wmax | rebalance | (0,–), (0.3,10), (0.5,10), (0.7,20), (1.0,20) tried | compared in Table 2 |
| learning rate | Adam | 1e-3, divided by 10 after 5 flat epochs, stop below 1e-6 | chosen |
| segment, batch | | 1000 frames (23.2 s), 24 | chosen |
| transposition | extra training data | -5 to +6 semitones | chosen |
| trained weights | | MISSING from folder | – |

**Output:** Six probability lists per frame.

**Reported result:** 1,217 pop, rock and jazz recordings, five folds, 301-chord vocabulary (Table 2). Accuracy per frame / averaged over classes:
- no weighting .7719 / .3475
- (0.3,10) .7609 / .3745
- (0.5,10) .7459 / .4022
- (0.7,20) .7146 / .3738
- (1.0,20) .6577 / .3832

Better rare chords cost overall accuracy. Not tested on scores.

**Source:** Jiang and others, ISMIR 2019, pp. 644–651, file `LARGE-VOCABULARY CHORD TRANSCRIPTION VIA CHORD.pdf`. **Errors found in the folder's own summary (AUDIT 063):**
- It gives the root-triad part 25 classes (major and minor only). The paper has six triad types.
- Its total of 52 outputs is therefore wrong. INFERRED: 73+13+4+4+3+3 = 100.
- Its results table (79.4, 84.3, 63.8 and so on), "+12.5%" and "+15.2%" are not in the paper.
- "1,186 songs" is wrong. The paper has 1,217.
- It omits the class-weight formula.

**What must be decided before it can be built for us**
1. A model that reads scores. Only the idea of parts carries over.
2. Which parts we use. P-A0 needs spelling and function, which Jiang lacks.
3. Training scores, and their licence.

---

### L2-05b Put the chord back together

**State:** partial. The scoring rule is clear. The project's list of legal chords and its tie rule are not settled.

**Question it answers:** Which whole chord do the part scores support, using only legal combinations?

**Inputs:** Part probabilities a(t,i,k) from L2-05a, and a dictionary V of whole chords.

**Rule or formula** (Jiang pp. 646–647)
1. Look up each chord C in V and get its six classes c_1..c_6.
2. Frame score (eq. 4): `phi(C_t) = product over i of a(t, i, c_i)`. In logs, a sum.
3. Change score (eq. 5): `psi = 1` if the chord stays, `exp(-d)` if it changes.
4. Sequence (eq. 3): `P(C|F) proportional to phi(C_1) * product over t > 1 of phi(C_t)*psi(C_(t-1),C_t)`.
5. Find the best sequence over V. INFERRED: with the Viterbi algorithm. `best_t(C) = log phi_t(C) + max( best_(t-1)(C), max over other C' of best_(t-1)(C') - d )`.
6. Conflicting parts need no extra rule. An impossible mixture is not in V, so the best listed chord wins.

For a span i..j in P-A0. INFERRED: add log phi once per span from span-level evidence. Summing over frames gives long spans more weight.

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| d | cost of a chord change per frame | 30 | not explained; suits 23 ms frames, not score spans |
| V, paper test | 25 qualities x 12 roots + N = 301 | listed on p. 648 | chosen |
| V, project | 35 spelled roots, 9 qualities, inversions | P-A0 revision 3, §7 | project choice |
| tie rule | | MISSING | – |

INFERRED size of the project list: triads have 3 positions, sevenths 4. So 35 * (4*3 + 5*4) = 1,120 chords, before key and function.

**Output:** A ranked list of legal chords per span, or one best sequence.

**Reported result:** None apart from L2-05a.

**Source:** As L2-05a, and `PHASE6_PA0_C0_BASELINE_CONFIGURATION_REVISION_3_2026_11_23.md` §7. **Errors:** AUDIT 063 has the product rule and d = 30 right. It calls the parts "independent". Choosing over V makes the final choice joint.

**What must be decided before it can be built for us**
1. Sonorities outside the list: ninths, suspended chords, augmented sixths.
2. The tie rule.
3. Whether function is chosen with the chord or after it.
4. The atom registry splits the duties. L2-05a may not rule on legality. L2-05b may not estimate probabilities.

---

### L2-06 Frog model: make the parts of a Roman numeral agree

**State:** complete except numbers. Trained weights are not in the folder.

**Question it answers:** Given the music and the parts already chosen, how likely is the next part of the Roman numeral?

**Inputs:** Score in frames of a 32nd note. Per frame:
- pitch classes and the bass, as 12+12 values, or with spelling. For spelling the frog paper says 35 elements; Micchi 2020 (printed p. 47) gives 35+35 = 70.
- two flags: start of bar, start of beat.

Output frames are eighth notes, so time is pooled by 4.

**Rule or formula** (ISMIR 2021, printed pp. 445–447)
1. A network f reads the music and gives a vector f(x) of size 64 per output frame.
2. Parts in fixed order: key, tonicisation, degree, quality, inversion, root. Each is one block x_d of n_d classes, one-hot.
3. Music-dependent offsets (eq. 3): `b = sigmoid(theta_v . f(x) + beta_v)`, `c = sigmoid(theta_h . f(x) + beta_h)`.
4. Hidden state (eq. 2, block form): `h_d = sigmoid( W_(<d) . x_(<d) + c )`. x_(<d) joins the parts already chosen. W_(<d) has size n_h by (sum of n_i for i < d).
5. Next part (eq. 1 with softmax): `p(x_d | x_(<d), music) = softmax( V_d . h_d + b_d )`. V_d has size n_d by n_h.
6. Draw x_d from this distribution, append it and go on. The paper says it samples the parts in the given order (pp. 444, 445, 448); it does not mention taking the maximum. MISSING: whether training feeds in the true earlier parts.
7. Loss: sum of the six cross-entropies.

*To score a finished label* (INFERRED, follows from step 5): `log p(label) = sum over the six parts of log p(x_d | x_(<d))`, using the label's own parts as x_(<d). This is what P-AN needs.

*Network f:*
- one dense block, 3 layers, 10 filters of size 7
- two dense blocks, 2 layers, 4 filters of size 3
- pooling (positions MISSING)
- bidirectional GRU, 178 units, dropout 0.2
- a layer of 64.

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| n_h | hidden size | 350 | parameter search |
| learning rate | Adam | 0.003 | parameter search |
| classes | key 24 or 36; quality 10; inversion 4; root 12 or 35 | as shown | design |
| tonicisation and degree classes | | 7 and 7 in the simplest encoding (p. 444 text); with alterations MISSING here, 21 and 21 in Micchi 2020, Fig. 5 | – |
| stopping | | early, under 20 epochs | validation |
| weights | about 389,000 numbers | MISSING from folder | – |

**Output:** Six parts per eighth note, with conditional probabilities.

**Reported result:** 315 scores, 96,450 quarter notes, 45,104 labels, split 80/20.

| Measure | Frog | HT* | CRNN | Larger CRNN |
|---|---|---|---|---|
| Roman numeral without key | 52.1 | 47.6 | 44.9 | 47.1 |
| Roman numeral with key | 50.1 | 41.9 | 40.8 | 43.1 |
| diminished sevenths | 53.3 | 39.1 | 42.4 | – |
| root agrees with the other parts | 99.0 | – | 78.9 | – |

With the true key given, the Roman numeral with key reaches 60.3. **Caveats:** the 20% is also the validation set, so no separate test is reported. Agreement between parts is not correctness. Nothing on calibration.

**Source:** Micchi, Kosta, Medeot and Chanquion, ISMIR 2021, pp. 443–451, file `A DEEP LEARNING METHOD FOR ENFORCING COHERENCE IN.pdf`. Earlier model: Micchi, Gotham and Giraud 2020. **Errors found in the folder's own summary (AUDIT 067):**
- Equations and most figures are right.
- The gain on diminished sevenths is +14.2 over HT* and +10.9 over CRNN, not "+11% over HT*".
- "HT* 50.1 against 41.7" is wrong. 50.1 is the frog's figure.
- The CRNN baseline is Micchi 2020, not Chen and Su.
- "Eliminates" incoherence is too strong: 99.0, not 100.

**What must be decided before it can be built for us**
1. Obtain the authors' weights or train again. Check the licence.
2. Map 10 qualities to our 9 (the extra one is the augmented sixth), and 36 keys to our 24.
3. Turn eighth-note frames into one value per span.
4. How a passage score is made from local terms.

---

### L2-21 / P-MB0 McLeod and Rohrmeier: six small models and one search

**State:** partial. Models, conditions and path score are given. Beam width, layer sizes and tie rules are not.

**Question it answers:** What is the best joint sequence of chord boundaries, chords and keys?

**Inputs:** Notes with spelled pitch, octave, onset, offset and metre. One note list in time order.

**Rule or formula** (printed pp. 436–439)

*Vocabulary.* 1,540 chords = 35 roots * (4 triads * 3 positions + 8 sevenths * 4 positions). The eight sevenths: major, minor and augmented triads, each with a major or minor seventh; and the diminished triad with a minor or diminished seventh. 70 keys = 35 tonics * 2 modes. An applied chord is written as a short key change.

*Six models*
1. **Chord change (CTM):** `ct_i` = chance that a new chord starts at note i. ct_0 = 1. It is 0 if note i has the same onset as the note before.
2. **Chord class (CCM):** probabilities of 1,540 chords for a window of notes, plus two notes of context on each side.
3. **Chord sequence (CSM):** next chord relative to the key. 1,276 classes = 29 fifths steps * 44. Variants: without inversion, 348 = 29*12 (CSM-I); and CSM-T, which ignores inversion like CSM-I and also gives all chords on the same triad (V, V7) one shared output probability (p. 438).
4. **Key change (KTM):** chance that the key changes at this chord.
5. **Next key (KSM):** 58 classes = 29 steps * 2 modes.
6. **First chord (ICM):** counts by mode, with 1/1540 added to each chord.

Network types: CTM is feed-forward, bidirectional LSTM, two feed-forward. CCM is the same with one feed-forward at the end. CSM, KTM and KSM are feed-forward, LSTM, two feed-forward.

*Legal windows.* Notes are ordered by onset, then by rising pitch (p. 436). A window of notes i..j may be one chord if:
1. ct_i >= ctmin
2. ct_(j+1) >= ctmin, unless the piece ends at j
3. ct_k <= ctmax for all i < k <= j
4. onset(j+1) - onset(i) < Cdurmax
5. some legal window ends at i-1, unless i = 0
6. some legal window starts at j+1, unless the piece ends.

Neighbouring chords must differ. Neighbouring windows with the same chord are merged while the total stays under Cdurmax.

*Path score.* A path is a list of chord windows c_0, c_1, ... Its probability is the product over m of (eq. 1):
`P(c_m) = Pct(c_m) * ( Pcc(c_m) * Pkt(c_m) * Pseq(c_m) )^|c_m|`
- |c_m| = number of notes in the window (INFERRED from the text). It keeps long windows from winning just by having fewer factors.
- `Pct = ct_i * ct_(j+1) * product over k = i+1..j of (1 - ct_k)` (eq. 2). ct_(j+1) is dropped for the last chord.
- Pcc = the chord-class probability.
- Pkt = the key-change probability if the key changes, 1 minus it if not. It is 1 for the first chord.
- Pseq (eq. 3): first chord, use ICM. Key changes, `(KSM probability)^alpha`. Otherwise, CSM.
- On a key change, KTM and KSM are run again on the chord in the new key, from the earlier hidden state (pp. 436–437). INFERRED: CSM too; the paper does not say so.

*Search.* Beam search over windows, chords and keys. MISSING: beam width, pruning rule, ties, how a merged window is rescored.

**Parameters**

| Symbol | Value: public data / internal data | How obtained |
|---|---|---|
| "ctmax and ctmin", as printed | 0.3 and 0.4 / 0.35 and 0.55 | tuned on validation |
| Cdurmax | 10 (unit not stated) | same |
| alpha | 30 / 50, the most influential | same |
| learning rate | 0.001, halved after 10 flat epochs, stop after 20 | chosen |
| layer sizes | from 64, 128, 256; chosen sizes MISSING | grid search |
| beam width | MISSING | – |

INFERRED: the names ctmax and ctmin are swapped in print. If ctmax = 0.3 and ctmin = 0.4, a note with ct = 0.35 may neither start a chord nor lie inside one, so no path covers the piece. Use ctmin = 0.3, ctmax = 0.4 (and 0.35, 0.55). Confirm in the authors' code.

**Output:** One best sequence of chords and keys.

**Reported result** (Table 1, p. 439). Best variant, CSM-T. Percentages: root / with type / with inversion / key / all.
- Internal data, 742 pieces: 77.6 / 70.0 / 62.8 / 70.2 / 46.9
- Public data, 201 pieces: 75.4 / 67.8 / 58.1 / 69.4 / 45.9

The earlier system has 29.0 and 42.8 for "all". Split 80/10/10.

**Source:** McLeod and Rohrmeier, ISMIR 2021, pp. 435–442, file `A MODULAR SYSTEM FOR THE HARMONIC ANALYSIS OF MUSICAL.pdf`; card P-MB0 in `PHASE6_PROSPECTIVE_PATH_CARDS_2026_11_19.md`; `PHASE6_HARMONIC_BOUNDARIES_HARANA_AND_MODULAR_SEARCH.md`. Code and models are public. Eight support files of the code are held (`academia_chat_2026_12_09_2/sources/harmonic-inference-b257424-*.py`), but not the search module or the models. **Errors found in the folder's own summary (AUDIT 001):**
- Mostly accurate.
- It gives ctmin/ctmax as 0.3/0.4 without saying that the paper prints the names the other way round.
- It says merging happens after the search. The paper gives no order.

**What must be decided before it can be built for us**
1. Beam width and pruning, from the public code.
2. How to return several readings. A beam holds rivals, but they are often near copies.
3. A key change on an unchanged chord cannot be expressed. Nor can a chord change without an onset.
4. How a short key change becomes our applied-chord label.
5. Calibration. The path score is not a probability of being right.
6. Seam and note-role output. It has none.

---

### L2-09a How sure we are, across methods

**State:** partial. The folder fixes tests to pass. It chooses no method that produces the number. Usable published formulas are held but not adopted.

**Question it answers:** If we say 70%, is the reading right 70% of the time?

**Inputs:** For each passage, each method's readings with scores, grouped into equivalent readings. Expert readings for a tuning set and for a separate test set.

**Rule or formula**

*A. What the project has fixed* (`PHASE6_FALSIFICATION_AND_INTEGRATION_PROTOCOL.md` §§5, 6.3)
1. Probabilities refer to groups of equivalent readings, seen on the user's selection.
2. Fit calibration on tuning data only.
3. Report log loss, Brier score, ECE with adaptive bins, and a reliability plot.
4. Gates: ECE <= 0.05 within a method. For the combination, ECE <= 0.05 overall and <= 0.08 in each stratum.
5. For an addition: `Brier(new) - 1.01*Brier(old) <= 0`, and ECE may rise by at most 0.01. Both limits apply to the upper confidence bound (§6.2), not to the point value.
6. The combination must also bring a gain in top-3 (or top-5) coverage whose lower 95% bound is above 0.
7. Stated goal, not a built method (scope ruling §8): `P(h|x,u) = sum over methods m of P(h|x,m,u) * P(m|x,u)`. h is a reading, x the score, u the user settings.

*B. Formulas held in the folder that could fill the gap*
1. **ECE** (Guo and others 2017, eq. 3): `sum over bins of (n_bin/n) * |accuracy(bin) - mean confidence(bin)|`. 15 equal-width bins in that paper. The project says adaptive bins, but their number is MISSING.
2. **Brier score** (standard definition, not from a folder file): mean over cases of `sum over readings of (p_h - y_h)^2`. y_h is 1 for the correct reading, else 0.
3. **Temperature scaling** (Guo eq. 9): `p = softmax(z/T)`. z are the raw scores. Fit the single T > 0 by log loss on tuning data. The ranking does not change.
4. **The same from probabilities alone** (Xi and McFee 2021, eqs. 3–4): `q_h = p_h^beta / sum of p^beta`, with beta = 1/T. Fit beta by log loss.
5. **Weighted average of methods** (linear pool): `p = sum over m of w_m * p_m`, w_m >= 0, summing to 1. Gneiting and Ranjan 2013 prove (Thm. 3.1c) that averaging calibrated, differing forecasts gives an uncalibrated result, and (Thm. 3.2) that a linear pool cannot repair this by its choice of positive weights. So recalibrate after pooling.
6. **Beta-transformed pool** (Gneiting and Ranjan, eq. 8): `G = B_(a,b)( sum of w_m*F_m )`. B is the beta distribution function. Fit w, a, b by log score. a = b = 1 returns step 5. It suits yes/no events or ordered numbers. Use on a list of readings would need adapting.
7. **Data fusion** (Koops and others 2016, printed pp. 180–181). Per 10 ms sample, repeat to convergence, starting from equal shares:
   - source accuracy `A(S)` = mean probability of the labels S supplied (eq. 1)
   - vote `VS(S) = ln( n*A(S) / (1 - A(S)) )`, n = number of wrong labels (eq. 2)
   - label votes `VC(L)` = sum of VS over sources giving L (eq. 3)
   - `P(L) = exp(VC(L)) / sum over labels of exp(VC)` (eq. 4).

   It lowers the vote of sources that copy each other. That formula is MISSING: the paper refers to Dong and others, not held. The result picks a label. It was not tested as a probability.

*C. INFERRED simplest complete recipe.* No folder file tests it on harmony. It agrees with §9 of `question-7-evidence.md`:
1. Calibrate each method with beta.
2. Pool with weights fitted on tuning data.
3. Fit one more beta to the pooled result.
4. Judge the final result on unseen pieces.

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| T or beta | sharpening | MISSING for us; 0.79 and 1.25 for two audio models | log loss on labelled data |
| w_m | trust in method m | MISSING | to be fitted |
| ECE gates | | 0.05, 0.08, 0.01 | set by the project, not derived |
| number of bins | | 15 in Guo; MISSING for us | – |

**Output:** One probability per group of equivalent readings, or a statement that none is available.

**Reported result**
- Koops: 12 audio systems, 2 x 188 songs, 3.6 to 5.4 points better overlap.
- Xi and McFee, Table 1, error (ECE) of the chord root relative to the key: 23.66% from hard decisions, 4.55% uncalibrated, 3.64% with both calibrated, but **2.21%** with only the key calibrated. Calibrating each part does not guarantee the best combined result.
- No held source calibrates complete harmonic readings from several methods.

**Source:** As named; also `academia_chat_2026_12_04/co-scientist-outputs/calibrated-harmonic-alternatives/question-7-evidence.md`. **Errors and doubts**
- The specifications do not refer to these held papers as candidates for the empty slot.
- Koops's example votes 2.62 and 2.80 do not follow from eq. 2 with n = 23. INFERRED by arithmetic: 3.65 and 4.23 for accuracies 0.625 and 0.75.
- DECIBEL 2021 prints the same family of formulas and stops after five rounds. The evidence file (§11.3) reports that its program adds A(S) itself instead of the logarithm.

**What must be decided before it can be built for us**
1. What counts as "right" when experts disagree: one reading, any accepted reading, or shares of experts.
2. What "none of these" gets. The true reading may be missing from every list.
3. Enough expert-labelled passages, split by piece.
4. Methods sharing notes and training data. Their agreement is not independent proof.
5. The number of bins, and uncertainty bounds for the gates.

---

### L2-09b Showing the readings of several methods

**State:** partial. The rule is written. Its central input, the order of methods, is not.

**Question it answers:** Which reading comes first, and how are the others shown, when methods disagree or cannot be compared?

**Inputs:** Ranked readings per method, each method's stated scope, the selection, and whether a valid calibration exists.

**Rule or formula** (`USER_RULING_ANALYSIS_SCOPE_AND_ALTERNATIVES_2026_11_18.md` §§6, 8; `PHASE6_LEGAL_ASSEMBLY_GRAPH.md` §6; `PHASE6_SELECTION_EQUIVALENCE_AND_BOUNDARY_CASE_2026_11_19.md`)
1. Drop methods whose scope does not fit. If none is left, report `no_eligible_method`.
2. Run the rest. A method with no full reading reports `no_complete_reading`. If all fail, report `all_eligible_methods_failed`.
3. Cut each reading to the selection.
4. Compare readings pair by pair on span ends, chord, bass, key and mode, function, cadence and note roles. Give one of five results:
   - equivalent
   - one adds compatible detail
   - compatible but partial
   - incompatible
   - not comparable.
5. Group only equivalent readings. Silence on a field is not agreement. Compatibility does not pass from A–B and B–C to A–C.
6. If a valid calibration exists (L2-09a), rank the groups together by it.
7. If not, the leading reading is the best complete reading of the first eligible method in a frozen order. Show the others by method, each with its own rank.
8. Never add or compare raw scores of different methods. Never show agreement as confidence.
9. A method used outside its scope appears only if the user asks, and with no confidence figure.

**Parameters**

| Item | Value | How obtained |
|---|---|---|
| order of methods | MISSING | to be set on tuning data |
| number of readings shown | MISSING | – |
| time tolerance for "same span" | MISSING | – |
| table of exact field matches | MISSING | – |
| running order under a time limit | MISSING | – |

**Output:** One leading reading, labelled alternatives, or one of the three failure messages.

**Reported result:** None. This is a project design.

**Source:** As above. **Errors found in the folder's own text:** the ruling (§8) and graph (§6) say equivalent readings merge "as corroboration". The later equivalence file says agreement must not raise confidence. Follow the later file, or have the project owner decide.

**What must be decided before it can be built for us**
1. The order of methods, and whether it varies by style.
2. The matching table and time tolerance.
3. How many readings to show.
4. INFERRED risk: step 5 is not safe if "equivalent" has a time tolerance. A near B and B near C does not make A near C. Use exact matches, or one fixed reference reading per group.

---

### L2-10 User settings as a gentle preference

**State:** name only. No algorithm exists anywhere in the folder.

**What does exist:** Scope ruling §9 gives the rules of conduct:
- settings are soft preferences and never overrule the music;
- the app shows what it inferred, what the user set, how that was translated, the weights, and whether the first reading changed;
- settings are saved with the score, and locked settings are not refreshed.

The P-A0 baseline has a slot, `user_prior`, fixed at exactly 0.0, as has P-X0.

**Question it answers:** How should a user's stated style or key change the ranking?

**Inputs:** MISSING: the list of settings.

**Rule or formula:** MISSING. INFERRED form that fits the existing slot:
1. `user_prior(z) = lambda * sum over settings s of v_s(z)`. z is a labelled span. v_s is a small table value, such as +1 if the span's key equals the user's key. lambda is the strength.
2. Limit the total for a passage to ±C. Otherwise long passages let a mild preference win by repetition.
3. Always rank a second time with lambda = 0, to report whether the first reading changed.

**Parameters:** v_s, lambda and C are all MISSING.

**Output:** A changed ranking plus the disclosure above.

**Reported result:** None.

**Source:** Scope ruling §9; atom registry, L2-10; P-A0 revision 3. **Errors:** none found.

**What must be decided before it can be built for us:** the settings, their translation into numbers, the size and limit, and whether a preference may act per span or once per passage.

---

### Pivot chords inside the ranking

**State:** partial. Musical questions are written. There is no number, output field or effect on the ranking.

**Question it answers:** Does one chord belong to both the old and the new key, and does the music support hearing it so?

**Inputs:** Rival passage readings with key regions, the chord span, spelling, and what comes before and after.

**Rule or formula** (`PHASE6_PIVOT_CHORDS_AND_PASSAGE_READINGS.md`, "Proposed inferential rule, 26 November 2026")
1. Is the old key established, and does the chord take part in it?
2. Does the same span make sense in the new key? Write both numerals. Check the spelling.
3. Does what follows give the chord a part in reaching the new tonic?
4. What establishes the new key?
5. Result: supported, provisional, set aside, or "this method cannot express it".
6. Compare with the rivals: staying in the old key, a brief tonicisation, a direct change, a pivot elsewhere, or a chord reinterpreted later.
7. Keep three claims apart:
   - a joint pivot: one reading, one span, two numerals;
   - a change in time;
   - two competing readings.
8. Count shared evidence once. In A minor – D7 – G, the D7–G motion supports the new key. It may not also be added as separate proof of the pivot (see also `PHASE6_SHARED_EVIDENCE_IN_PASSAGE_RANKING.md`).

**Parameters:** all MISSING: how much evidence is "established", any weight, how far to look ahead.

**Output:** INFERRED minimum record: span, old key and numeral, new key and numeral, supporting events, result from step 5. P-A0 has no such field.

**Reported result:** None.

**Source:** As above. **Errors:** none found.

**What must be decided before it can be built for us**
1. When pivots are found. INFERRED, simplest and changes no ranking: afterwards, by testing the chords next to each key change in the finished readings. A label found so cannot rescue a reading already discarded.
2. If inside the ranking: a state that carries two keys, and a rule against double counting.
3. How a pivot reading shares a place with the same reading without the pivot label.
4. P-N0, P-H0 and P-MB0 cannot express two keys on one span.

---

## Additions to P-A0

What they add to. P-A0 revision 3 scores each labelled span z by `Weight(z) = exp(B(z)) * p(z)` and a passage by the sum of these. B adds nine terms: boundary, construction, bass, tonal_context, transition, duration, metric, seam_licence, user_prior. A span is at most 16 quarter notes. All its numerical weights are still open. **So no addition below can run before P-A0 has its numbers.**

Shared pass mark (protocol): each main measure must gain at least 1.0 percentage point, with a lower 95% bound above 0. Other measures may not fall by 0.5 point or more. Additions may be combined only after each passes alone.

### P-AF Whole chord names instead of parts

**State:** partial.
**Question it answers:** Is a fixed list of whole chords as good as building chords from parts?
**Inputs:** Same as P-A0.
**Rule or formula**
1. Replace L2-05 by one fixed list of whole labels.
2. Keep the same span search (L2-04) and the same output fields.
3. MISSING: how a whole label is scored. INFERRED fair choice: one learned score per label from the same note evidence.
4. MISSING: the table from whole label to root, quality, inversion, key and function.

**Parameters:** the label list and its size: MISSING.
**Output:** Same fields as P-A0.
**Reported result:** None. Planned comparison C1: label accuracy over segments, and function accuracy.
**Source:** `PHASE6_LEGAL_ASSEMBLY_GRAPH.md` table row P-AF; protocol C1. **Errors:** none found.
**What must be decided before it can be built for us:** the list; the score per label; the field table; rare labels with no training examples. INFERRED: if both arms use the same 1,120 chords and the same hand-made evidence, they score identically. The test means something only if scores are learned.

### P-AK Pitch scapes added

**State:** partial.
**Question it answers:** Does pitch content over longer stretches improve key and tonicisation?
**Inputs:** P-A0's inputs, plus S(ts,te) from L2-02, parts A and B.
**Rule or formula**
1. MISSING: the formula that joins them.
2. INFERRED candidate: `scape(z) = sum over windows w of g_w * log p(key of z | S over w)`, added to B, with windows of several lengths centred on the span.
3. MISSING: whether it replaces `tonal_context` or stands beside it.

**Parameters:** window lengths and weights g_w: MISSING. Key profiles: not chosen; tables are held (see L2-02, B.4).
**Output:** P-A0's readings in a new order.
**Reported result:** None. Lieck and Rohrmeier measured no key accuracy. Planned test C2 on Baroque music: joint key and tonicisation accuracy, and top-3 coverage.
**Source:** Assembly graph row P-AK; protocol C2. **Errors:** relies on AUDIT 059, which has the wrong likelihood.
**What must be decided before it can be built for us**
1. The two MISSING rules above.
2. Double counting. The chord's own notes lie inside every window and are already used by `construction`. INFERRED fix: leave the span's own notes out of the window, or replace `tonal_context` outright.
3. INFERRED: a per-span term rewards readings with more spans unless it is weighted by duration.

### P-AP Choi's key regions as suggestions

**State:** partial. The full-score version is blocked in the folder's own words.
**Question it answers:** Do suggested key regions help P-A0?
**Inputs:** Uncertain chords with durations. MISSING: any component that supplies them from a score.
**Rule or formula**
1. Run L2-03 on the supplied chords.
2. Pass its regions to P-A0 as suggestions. P-A0 may reject them. They never fix boundaries.
3. MISSING: how a suggestion enters B. INFERRED candidate: a small bonus if the key of z equals the key of the region covering it.

**Parameters:** size of the bonus, tolerance at region edges: MISSING.
**Output:** P-A0's readings, plus a list of false boundaries.
**Reported result:** None. Test C3. For now, only a diagnostic with chords supplied by hand is allowed.
**Source:** Assembly graph row P-AP and the P-AP rule on proposals below it; protocol C3. **Errors:** relies on AUDIT 060, which has the wrong cost formula.
**What must be decided before it can be built for us**
1. The chord supplier. If P-A0's own chords feed Choi and come back as a bonus, the evidence is counted twice.
2. Choi gives one answer. Several suggestions need a k-best version of step 6 in L2-03.
3. Triads, other metres and classical cadences, as in L2-03.

### P-AN Frog agreement score added

**State:** partial.
**Question it answers:** Does checking that the parts of each label fit together improve the first reading?
**Inputs:** P-A0's retained readings, and the trained model of L2-06.
**Rule or formula**
1. Keep spans, vocabulary and seams fixed.
2. For each retained reading H, compute `N(H) = sum over spans of log p(label)`, by the L2-06 scoring formula.
3. New order by `log Score(H) + mu * N(H)`. INFERRED form: the folder says only that the NADE term is added when ranking again.

**Parameters:** mu: MISSING. Trained weights: MISSING from folder.
**Output:** The same readings in a new order. It cannot bring back a reading P-A0 dropped.
**Reported result:** None for P-AN. The frog's own figures are under L2-06. Test C4: rate of legal combinations, and first-reading accuracy.
**Source:** Assembly graph row P-AN; protocol C4. **Errors:** relies on AUDIT 067, whose equations are right.
**What must be decided before it can be built for us**
1. Weights and their licence, and mu.
2. Eighth-note frames to spans: average, sum or middle frame.
3. Mapping of qualities and keys. MISSING: what an unmappable label gets.
4. INFERRED: P-A0's vocabulary already allows only legal combinations, so "rate of legal combinations" may not be able to improve. First-reading accuracy is then the only real test.
5. The frog has read the same notes. Its term repeats evidence already in B.

---

### P-B0 Proposals, chord parts and frog, without P-A0's span decider

**State:** partial, not runnable. The folder itself marks it incomplete.
**Question it answers:** Can key proposals (L2-03), chord parts (L2-05) and the frog score (L2-06) give full readings without a segmental search?
**Inputs:** Score notes. Choi needs chords, which no part supplies.
**Rule or formula**
1. Propose key regions (L2-03).
2. Score chord parts (L2-05).
3. Score agreement of the parts (L2-06).
4. MISSING: the step that decides whether a harmony is held or a new one begins. Without it there are no spans to label.

What the missing step must respect (review of 2 December):
- Cutting an unchanged harmony in two must not change its value.
- Each attack is counted once, by its own note.
- A note's duration is shared over separate intervals.
- Each melodic link is counted once.
- A dissonance waiting to resolve is carried over a boundary.

*Worked example in the folder* (invented; `PHASE6_PB0_INVENTED_PASSAGE_COMPARISON_2026_12_02.md`). Six beats, four voices, 10 attacks, 24 note-beats.

| Reading | Attacks in the chord | Duration in the chord |
|---|---|---|
| tonic held | 8 of 10 | 21 of 24 |
| I–V–I | 10 of 10 | 23 of 24 |

Raw membership favours I–V–I by two note-beats. The file does not say what two extra chord changes should cost, so it names no winner.

**Parameters:** all MISSING: value of membership, of a resolution, cost of a change.
**Output:** Intended: ranked complete readings. Actual: none.
**Reported result:** None.
**Source:** `PHASE6_LEGAL_ASSEMBLY_GRAPH.md`; the December 2 files. **Errors:** none found.
**What must be decided before it can be built for us**
1. Choose a span decider and give the method a new name, or leave it incomplete.
2. INFERRED: any decider that scores whole spans and searches over them makes it a relative of P-A0. A method worth keeping apart needs a different principle. The folder lists candidates: hidden semi-Markov models (Uehara), networks that mark non-chord tones, and Temperley 1997.
3. The chord supplier for Choi, as in P-AP.

---

## Not read, or not available
- Program repositories of Lieck, Micchi and Choi: not in the folder. Of McLeod's, only eight support files are held, not the search module. Network use was not allowed.
- Dong and others (source-copying formula used by Koops), and Coker 1987 (turnarounds): not held.
- Supplementary material of the Lieck paper: not held.
- DECIBEL: only its data-fusion section was read.

---

## Checked against the sources

The check was done by a second reader on the PDF pages (images for formulas) and the named folder files. Every numbered step, table row, "State" and result line was compared, about 350 items.

**Checked and right**
- L2-02: equations 1–17, prior constant c, time grid, optimiser settings, results, the listed AUDIT 059 errors (ISMIR 2020 paper, PDF pp. 2–6).
- L2-03: Table 1 costs, Fig. 4 beat grid, order of grouping, categories, turnaround cost, recursions, M bound, the four conditions, Table 2, ST tests (8, 32, 4, 2), results, AUDIT 060 errors (pp. 53, 59–65).
- L2-05: equations 3–6, network, training, Table 2, AUDIT 063 errors (pp. 645–649).
- L2-06: equations 1–3, sizes, order of the parts, training settings, results, AUDIT 067 points (pp. 444–449).
- L2-21: window conditions, equations 1–3, parameters, results; the swapped ctmin and ctmax values (pp. 436–441).
- L2-09a: protocol gates; Guo eqs. 3 and 9; Xi and McFee eqs. 3–4 and Table 1; Koops eqs. 1–4 and results; DECIBEL rounds.
- L2-09b, L2-10, pivots, P-AF, P-AK, P-AP, P-AN, P-B0: against the scope ruling, assembly graph, protocol, P-A0 revision 3 and the P-B0 example.
- "Missing" claims confirmed by search of the folder: the 13 turnarounds; pitchscapes, frog and Choi code; the search module of McLeod and Rohrmeier with its beam width; the source-copying formula of Koops (also not in the Koops thesis, §3.2.3).

**Corrected**

| Where | Before | After | Source |
|---|---|---|---|
| L2-03 step 5 (changes the algorithm) | any run inside the segment is a hidden modulation | the run must be strictly shorter than the segment | Choi p. 64 |
| L2-21 CSM-T (changes the algorithm) | triads only in the input | no inversion, and chords on one triad share an output probability | p. 438 |
| L2-21 key change | CSM, KTM, KSM run again | KTM and KSM stated; CSM only INFERRED | pp. 436–437 |
| L2-21 note order | not given | onset, then rising pitch | p. 436 |
| L2-21 results | Table 1 on p. 440 | p. 439 | p. 439 |
| L2-21 code | not in the folder | eight support files held, search module not | `academia_chat_2026_12_09_2/sources/` |
| L2-02 B.4, parameters, P-AK | key profile numbers MISSING | held; Albrecht and Shanahan numbers added | Albrecht and Shanahan 2013, p. 67 |
| L2-06 step 6 | sampling or maximum MISSING | sampling in order | pp. 444, 445, 448 |
| L2-05a vocabulary | p. 647 | p. 648 | p. 648 |
| L2-09a item 5 (gate) | limits on Brier and ECE | limits apply to the upper confidence bound | protocol §6.2 |
| L2-09a linear pool | Thm. 3.2 | Thm. 3.1c, with 3.2 | Gneiting and Ranjan 2013 |

**Could not be checked**
- Anything in code or data that is only on the network: McLeod and Rohrmeier's search settings, Lieck's key score and softmax scale, Micchi's training code, Choi's OCaml code and test data (paper p. 65 gives www.sixthhappiness.ca/jazz-harmonic-analysis).
- Coker 1987, Dong and others, and the Lieck supplement: not held.
- Whether CSM is run again after a key change, and whether frog training feeds in the true earlier parts: the papers do not say.

---

# Part 4 of 4: rules, grammar, and Layers 0, 1 and 3

How to read this file.
- "MISSING" means the source does not give it. "INFERRED" means it is my own reasoning, not the source.
- "Page image checked" means I looked at the page itself. "Text only" means I read extracted text, where signs can be lost.
- Folder = /home/user/ms-antigravity. Papers are in its `external_documents/`, text copies in `all_extracted/`.
- Notation: b = flat, # = sharp, max = largest, argmax = the choice that gives the largest value, sum = add up, x^y = x to the power y, floor = round down, ln = natural logarithm.
- "Dynamic programming" (DP) = work left to right, keep only the best way to reach each state, then trace back.

Contents and state at a glance

| Part | Name | State |
|---|---|---|
| 4.1 | L2-20a / P-T0 folder specification | name only for the four score parts; search and output defined |
| 4.2 | Temperley 1997; Temperley and Sleator 1999; Temperley 2001 (roots) | complete except numbers |
| 4.3 | L2-20b / P-R0 folder specification | name only for all eight rule families |
| 4.4 | Illescas and others 2007 (functions) | complete except numbers and the full 38-rule set |
| 4.5 | L2-13a to L2-13d | partial (contract only, no formula) |
| 4.6 | L2-14 / P-G0 folder record | name only |
| 4.7 | Rohrmeier 2011 grammar | partial (rules complete; no scores, no parser) |
| 4.8 | Granroth-Wilding grammar (2012 paper, 2013 thesis) | complete except numbers (trained counts) |
| 4.9 | Harasim and others 2018 grammar | complete except numbers and the chord-ending table |
| 4.10 | Layer 0 in the folder's design | name only |
| 4.11 | Layer 0 published: voices (Temperley 2001) | complete except numbers |
| 4.12 | Layer 0 published: voices (McLeod and Steedman) | complete |
| 4.13 | Layer 0 published: spelling (ps13) | complete |
| 4.14 | Layer 0 published: spelling (Temperley 2001) | complete except numbers |
| 4.15 | Layer 0: bass | no algorithm beyond "lowest sounding note" |
| 4.16 | Layer 1 in the folder's design | name only (one untested formula, see 4.22) |
| 4.17 | Local boundary model LBDM | complete except small details |
| 4.18 | Pattern method PAT | complete except numbers |
| 4.19 | Grouping rules, Hamanaka and others 2007 | complete except numbers (must be tuned) |
| 4.20 | Phrase grouping, Temperley 2001 | complete except numbers |
| 4.21 | Layer 3 | name only |
| 4.22 | Formulas that stand only in the folder's two specifications | partial, untested |
| 4.23 | List of wrong summaries | |
| 4.24 | Not read | |

---

### 4.1 L2-20a / P-T0: rules for roots and ornaments (folder specification)

**State:** name only for the scores. The state, the search and the output are defined.

**Question it answers:** Which stretches of music have which root, and which notes are ornaments, with a visible reason for each choice?

**Inputs:** Layer 0 notes (spelling, timing, voices where known). Layer 1 beats and possible boundaries.

**Rule or formula**
1. A reading R is a row of spans. Span i has the state Y_i = {root_i, boundary_i, O_i}. O_i = the account of the ornamental notes (section 3).
2. Score(R) = sum over i of [ C(root_i, notes_i | L0) + B(boundary_i | L1) + O(root_i, notes_i, metric_i | L0, L1) ] + sum over i of H(root_{i-1}, root_i | context C) (section 4).
   - C = how well the notes fit the root. B = how good the boundary is. O = cost of the ornaments. H = cost of moving between neighbouring roots.
   - MISSING: a formula or number for each of C, B, O and H.
3. Search: exact top-k DP over a finite set of spans and roots (section 5). Top-k = keep the k best readings. MISSING: k, longest span, list of roots.
4. If no path exists, return `no_complete_reading`.
5. Key, function, chord quality and seam are always reported as "unavailable".

**Parameters**

| Symbol | Meaning | Value |
|---|---|---|
| C, B, O, H | rule tables | MISSING |
| k | number of readings kept | MISSING |
| span cap, root vocabulary, boundary policy, ornament categories, tie/suspension/pedal handling | configuration | MISSING (all listed as unfrozen in section 8) |

**Output:** ranked readings with spans, roots, ornament accounts and a rule trace. Scores are not probabilities.

**Reported result:** none. The file says it is not structurally legal, evidence-qualified, evaluated or implemented.

**Source:** `PHASE6_PT0_TRANSPARENT_ROOT_SPAN_SPECIFICATION_2026_11_19.md` sections 3 to 5 and 8. `PHASE6_PT0_PR0_TRANSPARENT_ROUTE_DISTINCTION_2026_11_19.md` keeps P-T0 and P-R0 apart. `PHASE6_ATOMIC_COMPONENT_REGISTRY.md`, L2-20.

**Errors found / differences from the published method (4.2)**
- H looks only at the neighbouring root. The published rule compares a root with a recency-weighted average of ALL earlier roots. These are different algorithms.
- The published method also chooses the spelling of the notes at the same time (pitch variance rule). The folder's score has no such term.
- The folder specification does not mention the 2001 book, which is held and gives more detail than either article.

**What must be decided before it can be built for us:** take the four rules of 4.2 as C, B, O and H; choose between neighbour-only H and average-based H; set the numbers by fitting them to labelled scores; list the roots; choose k and the longest span.

---

### 4.2 Temperley's root-finding rules (1997, 1999, 2001)

**State:** complete except numbers. None of the three sources prints the weights.

**Question it answers:** Which root governs each moment, and where does the root change?

**Inputs:** notes with pitch and timing, plus a full beat structure. No key signature and no spelling are needed.

**Terms**
- Line of fifths: ... Bb F C G D A E B F# ... Each name is one step from the next. It does not close into a circle.
- TPC (tonal pitch class): a spelled note name placed on that line.
- COG (centre of gravity): a weighted average position on that line.
- Segment: the time between two beats of the lowest beat level, usually about 100 to 300 ms (1999 p.17).
- Chord span: neighbouring segments with the same root.

**Rule or formula**

A. The rules
1. Compatibility rule. Prefer roots so that notes stand in these relations to the root, best first:
   - 1997 (p.51, page image checked): 1, 5, 3, b3, b7, then ornamental.
   - 1999 (p.16, page image checked) and 2001 (p.149): 1, 5, 3, b3, b7, b5, b9, then ornamental. The 2001 book says b5 and b9 are only a little better than ornamental.
2. Harmonic variance rule. Prefer roots close on the line of fifths to nearby roots (1997 p.53; 1999 p.16).
3. Strong-beat rule. Prefer spans that start on strong beats (1997 p.52; 1999 p.17). Beat strength = the time interval of the highest beat level that has a beat there (1997 p.53). With uneven beats: the mean of the intervals to the beats on either side at that level (2001 p.156). A root change off the beat grid is forbidden.
4. Ornamental dissonance rule. A note that is not a chord tone is ornamental. Prefer ornamental notes that are followed closely by a note a half step or whole step away. "Closely" is measured onset to onset (1997 p.54). The 1999 version adds: and that are metrically weak (p.16).
5. Pitch variance rule (this is a spelling rule). Spell nearby notes close together on the line of fifths (1997 p.49; 1999 p.17).

B. The score of one reading (1997 pp.55-56; 1999 pp.17-18; 2001 pp.156-159). Add over all segments:
1. Compatibility: for each note, note length inside the segment x value of its relation to the root. (Positive.)
2. Ornament penalty: for each non-chord note, a penalty that grows with the time to the next note a half or whole step away. It also grows with the strength of the beat at the note's onset.
3. Variance penalty: a function of |position of root - COG of earlier roots|. The COG weights earlier roots by length and by exponential recency (2001). The score is weighted by segment length (2001).
4. Strong-beat penalty: only if the root differs from the previous segment's root. Weaker beat = larger penalty.
5. Pitch variance penalty for the chosen spelling (see 4.14).

INFERRED compact form (the sources give it only in words). s = segment, r_s = its root:
Total = sum over s of [ sum over chord notes n in s of len(n,s) x v(rel(n,r_s)) - sum over other notes of orn(gap(n), beat(n)) - len(s) x w_h x dist(r_s, COG_s) - (r_s not equal r_{s-1}) x sb(beat at s) ] - spelling cost.

C. Limits
- 48 possible roots, that is four turns of the line of fifths (1997 pp.57-58; 1999 p.17).
- The first root (1999) or first note (1997 p.49) must lie in the range F# to Db.

D. Search
1. Simple version, printed with a worked example (1999 pp.18-19, Figure 5, page image checked). comp(s,r) = compatibility of root r in segment s. The change penalty is 2 points.
   - best(1,r) = comp(1,r)
   - best(s,r) = comp(s,r) + max over r' of [ best(s-1,r') - 2 if r' is not r, else best(s-1,r') ]
   - Store the r' that won. Start from the best entry of the last segment and trace back.
2. Full version. The variance rule depends on the whole past, so the state must also hold the COG. 2001: state = (root, bucketed COG of roots, bucketed COG of pitches) x a 12-step window of spellings. For each state keep the best reading so far. 1999 calls this a four-dimensional table and omits the details.
3. Pruning: drop a state if its score is more than a fixed amount below the best state (amount MISSING).
4. Tie-break: MISSING.

Check data for a programmer (Figure 5, compatibility by segment 1 to 5):
C 5 3 1 1 0; C# 0 1 0 0 2; D 2 0 0 2 0; Eb 0 4 0 0 0; E 1 0 5 5 3; F 4 3 2 1 1; F# 0 0 0 0 0; G 3 6 4 2 3; Ab 1 0 2 3 0; A 1 1 2 3 6; Bb 0 1 1 0 2; B 1 0 2 3 0.
I recomputed the table with the recursion above. All 48 printed totals match. The best total is 21. The reading C-G-E-E-A reaches it, but G-G-E-E-A also scores 21. The printed table points to C, so the tie-break is unstated.

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| v(relation) | compatibility values | MISSING, only the order | trial and error (1999 p.20) |
| orn( , ) | ornament penalty | MISSING, only the direction | trial and error |
| w_h, distance function | variance penalty | MISSING | trial and error |
| sb( ) | strong-beat penalty | MISSING, only the direction | trial and error |
| recency decay | half-life of old roots | MISSING | |
| bucket width, pruning amount | search | MISSING | |
| no-change penalty | toy example only | 2 | invented for the example |
| roots | range | 48 | arbitrary (1999 p.17) |

The 1999 paper says the program's C source was published at link.cs.cmu.edu/music-analysis. That code would hold the numbers. It is not in the folder. I did not use the network.

**Beat finder in the 1999 paper** (needed if no beats are given): time in steps of 35 ms; main beat (tactus) interval 400 to 1600 ms; effective note length = larger of its duration and the time to the next onset within nine semitones; irregularity penalty based on | (B_n - B_{n-1}) - (B_{n-1} - B_{n-2}) | for beat times B; note score scaled by the square root of the beat interval; five levels, 0 to 4, tactus = level 2. The 2001 book prints the note score (chapter 2, note 9, p.363): effective length is capped at 1.0; score = square root of (number of notes x their mean effective length), + 0.2 if any note starts there. MISSING: the weight of the irregularity penalty.

**Output:** a root (spelled) for every segment, and a spelling for every note. No chord quality, inversion, key or function.

**Reported result**
- 1997: two examples only (Yankee Doodle, Bach French Suite 5 Gavotte), pp.62-67. Failures: escape tones, anticipations, diminished triads. Bars 18-20 "completely wrong".
- 1999: examples only. No percentage for harmony.
- 2001 pp.162-163: Kostka and Payne corpus. 439.8 of 525.1 bars have the correct root = 83.7 %. Caveats: roots only; about 2 % of labels left out; the same author tuned and tested; changes of harmony often too fast; pedals and escape tones fail.

**Source:** Temperley 1997, Music Perception 15(1):31-68 (PDF page = printed page minus 29; pp.49-56 page images checked). Temperley and Sleator 1999, Computer Music Journal 23(1):10-27 (PDF page = printed minus 9; pp.16-18 page images checked). Temperley 2001 book, text only, pp.149-163.

**Errors found in the folder's own summary** (`AUDIT_REPORT_020*`)
- Section 2.3 lists "Seventh (7)" and "Ninth (9)". The paper has b7 and b9. The flats were lost.
- It says the two-pass solution "successfully recovers" the Schumann case. The paper (p.25) says the authors were "currently exploring" it, but also that it can improve several pieces, the Schumann one included. So this is a small overstatement, not an error.
- It counts five harmony rules. One of them, pitch variance, is a spelling rule.
- It treats metrical weakness as a required filter for ornaments. In the paper it is only a preference.

**What must be decided before it can be built for us:** all numbers (fit them on labelled data, or obtain the C source); extra ornament types (escape tone, anticipation, pedal); whether to add chord quality; use of given spelling (if the score is spelled, rule 5 falls away and the search becomes much smaller).

---

### 4.3 L2-20b / P-R0: rules for Baroque functions (folder specification)

**State:** name only for the rules. The state and the sum are defined.

**Question it answers:** For Baroque tonal music, which key, chord, bass, function and cadence fits each span, with a rule trace?

**Inputs:** Layer 0 spelling and bass. Layer 1 usable metre and boundaries. Music inside the profile.

**Rule or formula**
1. State of span i: Y_i = {K_i key, H_i chord, B_i bass, F_i function, Q_i seam or cadence, L_i linear account, E_i exception}. E_i is one of: ordinary, profile_exception_named, unknown, out_of_profile.
2. Score(R) = sum over i of [ R1_construction(L0,H,B) + R2_span(L1,b_i,b_{i+1}) + R3_tonal(K,H) + R4_function(K,H,B,F) + R6_seam(K,H,B,F,Q) + R7_linear(L0,L1,Y,L) ] + sum over i of [ R5_applied(Y_{i-1},Y_i) + R8_transition(Y_{i-1},Y_i,E_i) ]. b_i = start of span i.
3. What each family may decide (profile section 3):
   - R1: chord by thirds, root spelling, inversion. R2: span edges from beat strength and note change.
   - R3: major and minor keys, with Picardy third and Neapolitan. R4: tonic, subdominant, dominant (T/S/D) and legal orders.
   - R5: applied dominant, one level deep only. R6: cadences and the cadential 6/4; only R6 may reward it.
   - R7: passing, neighbour, suspension, anticipation, pedal, arpeggio. R8: continuity and named exceptions.
4. Exact top-k DP. No path: `no_complete_reading`. Outside the style: `out_of_profile`.

**Parameters:** all rule tables, weights, vocabularies, k and rule order are MISSING (specification section 8).

**Output:** ranked readings with keys, chords, bass, functions, cadences and a rule trace.

**Reported result:** none. Not built, not tested.

**Source:** `PHASE6_PR0_BAROQUE_FUNCTIONAL_PROFILE_2026_11_19.md` sections 2-4; `PHASE6_PR0_BAROQUE_FUNCTIONAL_SPECIFICATION_2026_11_19.md` sections 3-5 and 8.

**Errors found:** none.

**What must be decided before it can be built for us:** every table. 4.4 can fill R3, R4, R6 and part of R7 with published values. INFERRED: 4.4 does not fill R1 bass/inversion, R2 beat strength, R5, the cadential 6/4 or R8.

---

### 4.4 Illescas, Rizo and Inesta 2007: functions by the heaviest path

**State:** complete except numbers and rules named below.

**Question it answers:** Which chord, key and function does each short window have?

**Inputs:** a score with spelled notes, voices, bars, beats, ties. (Voices are needed for the melodic rules.)

**Definitions (p.2, page image checked)**
- rd(n) = duration(n) / duration of the beat.
- ratio(n_i) = [rd(n_i)/rd(n_{i-1})] x [rd(n_i)/rd(n_{i+1})].
- Interval "d.s": d = number of note names, with the direction as its sign; s = semitones in two decimals. Unison 1.00, minor second 2.01, major second 2.02, tritone as fourth 4.06.
- prevI = interval from the previous note. nextI = interval to the next note.
- strong = beat 1 or 3 in quadruple time; only beat 1 in triple time.
- INFERRED problem: the printed formula d = name(n_{i+1}) - name(n_i) + 1 fails for falling steps (E to D gives 0). Use the ordinary signed interval instead.

**Step 1. Melodic rules** (Table 1, p.3). It prints a summary. The text speaks of 38 rules.

| Role | Condition as printed |
|---|---|
| Appoggiatura | strong and prevI = 1.00 and nextI in {-2.01, -2.02, +2.01} |
| Suspension | strong and tied and prevI = 1.00 and nextI in {-2.01, -2.02, +2.01} |
| Passing tone | not strong and ratio <= 1 and [ (prevI falling step and nextI rising step) or (prevI rising step and nextI falling step) ] |
| Neighbour tone | not strong and ratio <= 1 and [ both rising steps, or both falling steps ] |

("step" = 2.01 or 2.02.) The caption adds: a passing tone that starts on a weak beat or sub-beat is also allowed, with low confidence. INFERRED: the last two rows are swapped in print. Same direction is a passing tone. Opposite direction is a neighbour tone. A builder must swap them.
Each rule carries a confidence: sure, high, medium, low. MISSING: which rule has which confidence, and the full set of 38 (it was on the web page grfia.dlsi.ua.es/cm).

**Step 2. Windows and chords** (p.3). Window = the shortest note or rest in the bar. Take ALL notes sounding in the window, ornaments included. Try all orders of the note names. Keep orders where neighbours are a third or a fifth apart. The lowest of the order is the root. Inversion is thrown away.
The marks of step 1 are not used here. They are used after step 7, only to settle notes that stayed ambiguous (sec. 2.6, p.5). The paper leaves a closer link between melody and harmony to later work (p.6).

**Step 3. Keys** (Table 2). A key is possible if all notes of the window belong to it.
- Major: I 0, II 2 (1), III 4, IV 5, V 7, VI 9, VII 11.
- Minor: I 0, II 2 (1), III 3 (4), IV 5, V 7, VI 9 or 8, VII 11 or 10.
- Bracketed: (1) = Neapolitan second degree, (4) = Picardy third.
- INFERRED: a window with a chromatic applied chord may have no key in its home key at all.

**Step 4. Functions** (Table 3): I: T. II: S. III: S, T or D. IV: S. V: D or T. VI: S or T. VII: S or D.
Context rules (p.4): a complete III is D with high confidence when the next chord is T. An incomplete III after D is T. III between T and D is S. VI after T or S is S. VI after D is T.

**Step 5. Graph.** One layer per window. One node per (chord, key, function). An edge joins a node to each node of the next layer. Its weight comes from Table 5 (p.5, page image checked):

| From - to | Weight | From - to | Weight |
|---|---|---|---|
| T-D | 26 | S-D | 100 |
| T-S | 75 | S-T | 145 |
| T-T | 1 | S-S | 1 |
| D-S | -101 | D-D | 1 |

| D-T edge | Weight |
|---|---|
| V triad + minor 7th to I or i | 2500 |
| dim VII triad + minor 7th to I; dim VII triad + dim 7th to i | 2300 |
| V triad + minor 7th to VI or vi | 2100 |
| V triad to I or i | 1900 |
| dim VII triad to I | 1600 |
| III triad + minor 7th to I; aug III triad + major 7th to i | 1550 |
| III triad to I; aug III triad to i | 1500 |
| impossible edge | minus infinity |

Weights were "set empirically". Figure 3 (p.6) also shows minus infinity between two different functions of one unchanged chord and key, and some edges with weight 0. The text does not explain the zeros.

**Step 6. Key change.** Allowed only if a cadence in the new key is found (Table 4):
- Perfect authentic: V to I or i. Imperfect: vii to I, vii dim to i. Interrupted: V to vi or VI.
- Plagal: IV, iv, VI, vi, ii dim or ii to I or i.
- Half cadence on the dominant: T or S to V, v, vii or vii dim. Half cadence on the subdominant: T or S to II, IV, iv, VI or vi.

**Step 7. Search.** best(w,b) = max over a of [ best(w-1,a) + weight(a,b) ]. w = layer, a and b = nodes. best(1,b) = 0 (INFERRED; the start value is not printed). Take the path with the highest sum. A note not in the chosen chord is marked as an ornament.

**Parameters:** weights as above. MISSING: weight of a key-change edge, V triad to VI, tie-break, start value.

**Output:** a chord name, key and function per window; ornament marks.

**Reported result:** six Bach chorales, described in words. In No. 25 only two chords were wrong. Key changes were off by one chord either way. No percentage. Caveats: windows split chords; no inversions; a very small test.

**Source:** Illescas, Rizo, Inesta 2007, "Harmonic, melodic, and functional automatic analysis", 7 pages, pp.2-5 (page images checked).

**Errors found in the folder's own summary** (`AUDIT_REPORT_038*`)
- Calls it a Viterbi "shortest path". The paper takes the path with the highest sum.
- Gives 2500 for "perfect cadences". That is only V with a minor seventh to I. A plain V triad to I is 1900.
- Does not notice the swapped passing and neighbour rows.

**What must be decided before it can be built for us:** the missing weights; the full ornament rules; how to treat applied chords; adding the bass; a longer window than the shortest note, or a cost for staying. INFERRED risk: the weights 1500-2500 swamp all others, so the path will hunt for dominant-tonic pairs. More windows also give more reward, because all weights but one are positive.

---

### 4.5 L2-13a to L2-13d: proposals for the grammar

**State:** partial for each. A contract exists. No formula exists for any of the four.

**Question it answers:** Which spans (a), chords (b), basses (c) and local keys (d) are possible, before any grammar is applied?

**Inputs:** Layer 0 notes, spelling, voices, bass alternatives. Layer 1 beats and boundary alternatives.

**Rule or formula** (section numbers of the L2-13 file)
1. Build the event list (section 3): every onset, offset, tie or continuity change, metric position, bass change, and Layer 1 boundary off the grid.
2. L2-13a, spans: all pairs (start, end) from that list whose length and number of events stay under the caps. Caps MISSING.
3. L2-13b, chords: for each span list chord constructions from a finite vocabulary. Vocabulary and formula MISSING.
4. L2-13c, bass: for each span list bass candidates. Rule MISSING.
5. L2-13d, keys: finite major and minor keys plus "unknown". Rule and context width MISSING.
6. Proposal value: P(span, construction, bass, context) = A_boundary + C_construction + B_bass + K_local_context (section 4). Each term belongs to one owner, so that no fact is rewarded twice. All four terms MISSING.
7. The grammar must not send anything back to this step.

**Parameters:** all MISSING (section 7): duration cap, event cap, vocabularies, thresholds, four factor formulas.

**Output:** RawProposalSet with SpanProposal and TonalRegionProposal entries, each with note identities (section 2). Status words (section 5): available, partial_support, span_support_overflow, out_of_regime, no_eligible_proposal.

**Reported result:** none.

**Source:** `PHASE6_L213_RAW_SCORE_SONORITY_KEY_PROPOSAL_ADAPTER_2026_11_19.md` sections 2-5 and 7; registry entry L2-13.

**Errors found:** the notion that no published grammar starts from notes is too strong. Granroth-Wilding's thesis, held in the folder, feeds a grammar from MIDI notes through a table of weighted chord proposals. See 4.8 part F. That is a published version of L2-13b with fixed half-bar spans.

**What must be decided before it can be built for us:** the four terms. Published stand-ins: spans from 4.17-4.20; chords from 4.8 part F or 4.2; bass = lowest sounding note; keys from 4.8 part F.

---

### 4.6 L2-14 / P-G0: grammar that builds a tree of chords (folder record)

**State:** name only. No grammar is chosen.

**What exists:** `PHASE6_PG0_GRAMMAR_ROUTE_FEASIBILITY_AUDIT_2026_11_19.md` lists what must be bounded (section 4): keys, grammar symbols, number of key changes, depth of the tree, chords per span, and the parsing method. It gives no values. The registry entry L2-14 says it waits for L2-13.

**What must be decided before it can be built for us:** pick one of 4.7, 4.8 or 4.9. INFERRED recommendation: 4.8 is the most complete, because the word list, the rules, the parser, the probability model and an interface to notes are all printed. Its weak points: jazz only, no bass or inversion. 4.7 is closest to common-practice music but has no scores.

---

### 4.7 Rohrmeier 2011: a grammar for tonal harmony

**State:** partial. The rule list is complete. There are no probabilities, no preference numbers and no parser.

**Question it answers:** How does each chord depend on the others, from phrase to chord symbol?

**Inputs:** a row of chord symbols. Output keys follow from the tree.

**Symbols (p.39, page image checked):** phrase level {piece, P}; keys K; regions {TR, SR, DR} = tonic, predominant, dominant region; functions F = {t, s, d, tp, sp, dp, tcp}; scale degrees S = {I ... VII, V/I, ...}; chord symbols O. The suffix p = parallel (relative), tcp = tonic counter-parallel. Every symbol hands its key down unless a rule changes it.

**Rules (pp.39-43, page images checked)**
1. piece[key=x] -> P+ (one or more phrases)
2. P -> TR
3. alternative to 1 and 2: piece -> TR[key=x]
4. TR -> DR t
5. DR -> SR d
6. TR -> TR DR
7. XR -> XR XR, for any region XR (prolongation)
8. TR -> t
9. DR -> d
10. SR -> s
11. t -> tp
12. t -> tcp
13. s -> sp
14. d -> dp
15. X[key=y] -> TR[key=psi(X,y)]. X becomes a new local tonic. psi gives the key whose tonic is the chord X in key y. Example: psi(d, Bb major) = F major. The rule prints "any X in F". The text excludes the tonic. The diminished VII cannot do it, because it has no mode.
16. X[key=y major/minor] -> X[key=y minor/major] (borrowing)
17. X -> D(X) X, for any scale degree X
18. X -> Delta(X) X, for any scale degree X. Delta(X) = the degree a fifth above X inside the scale (modulo 7).
19. D(X) -> V/VI/X or VII/VI/X if X is a diminished triad; otherwise V/X or VII/X.
20. t -> I
21. t -> I IV I
22. s -> IV
23. d -> V or VII
24. tp -> VI in major, III in minor
25. dp -> VII in minor only
26. sp -> II in major; VI or bII in minor. (The Neapolitan is bII.)
27. tcp -> III in major, VI in minor
28. X -> X+ at the surface: a chord may be repeated (text only).

Extra remarks: footnote 4: in minor, psi(sp, .) refers to VI. A voice-leading rule V -> V with 6-5 over 4-3 is mentioned (p.43). Typed rules such as d -> V7 are left to later work (p.43).

**Parameters:** MISSING: any probability, weight, depth limit or preference between trees. The paper says preferences on metre and length will be needed (footnotes 10-11, text only). No parsing method is given. INFERRED: 4.9's chart parser can run it once unary loops (rules 11-16) are limited.

**Output:** a tree of phrases, regions, functions, degrees and chords. INFERRED: usually many trees per input.

**Reported result:** four analyses by hand. No test. Sequences are a known failure (pp.46-47, text only).

**Source:** Rohrmeier 2011, Journal of Mathematics and Music 5:35-53; PDF page = printed minus 34.

**Errors found in the folder's own summary:** `AUDIT_REPORT_006*` rules 4-10 and 20-27 match the paper, including bII. I did not compare its other lines word by word.

**What must be decided before it can be built for us:** a way to rank trees; limits on depth and key changes; links from chord symbols with inversion; what to do with chords outside the rules.

---

### 4.8 Granroth-Wilding: a word-list grammar for jazz chords (2012 paper; 2013 thesis)

**State:** complete except numbers. The trained counts and the training corpus are MISSING. The 2012 paper leaves out the word list. The 2013 thesis, held in the folder, prints it in full.

**Question it answers:** How does each chord resolve, and what path do the roots take through tonal space?

**Inputs:** a row of chord symbols (parts A to E), or MIDI notes with bar lines (part F).

#### A. Categories and word list (thesis Tables 3.1 and 3.2, pp.66-67, page images checked)
- A category has the form start/target or start\target, or just start. Letter = root. Superscript T, D or S = tonic, dominant, subdominant function. "/" looks right for its target, "\" looks left. D|T = either function is accepted.
- Roman numerals are relative to the root of the chord symbol. L(x) = "leftonto": a dominant step to x. R(x) = "rightonto": a plagal step to x. id = no meaning added. <a,b> = a point in tonal space: a = fifths, b = major thirds, relative to the chord root.

| Label | Chord class | Category | Meaning | Example in C |
|---|---|---|---|---|
| Ton | X or Xm | I^T | <0,0> | CM7 = C^T |
| Ton-III | Xm | bVI^T | <0,2> | Em = C^T |
| Ton-bVI | X | III^T | <0,1> | AbM7 = C^T |
| Dom | X7 or Xm7 | I^D / IV^(D or T) | L | G7 |
| Dom-backdoor | X7 or Xm7 | VI^D / II^(D or T) | L | Bb7 |
| Dom-tritone | X7 or Xm7 | bV^D / VII^(D or T) | L | Db7 |
| Dom-bartok | X7 or Xm7 | bIII^D / bVI^(D or T) | L | E7 |
| Subdom | X or Xm | I^S / V^(S or T) | R | F |
| Subdom-bIII | X | VI^S / III^(S or T) | R | Ab |
| Dim-bVII | Xdim | IV^D / bVII^(D or T) | L | Ddim7 |
| Dim-V | Xdim | II^D / V^(D or T) | L | Fdim7 |
| Dim-III | Xdim | VII^D / III^(D or T) | L | Abdim7 |
| Dim-bII | Xdim | bVI^D / bII^(D or T) | L | Bdim7 |
| Pass-I | Xdim | I^T/I^T and I^D/I^D | id | Cdim7, Gdim7 |
| Pass-VI | Xdim | VI^T/VI^T and VI^D/VI^D | id | Adim7, Edim7 |
| Pass-bV | Xdim | bV^T/bV^T and bV^D/bV^D | id | Gbdim7, Dbdim7 |
| Pass-bIII | Xdim | bIII^T/bIII^T and bIII^D/bIII^D | id | Ebdim7, Bbdim7 |
| Aug-bII | X7 | bVI^D / bII^(D or T) | L | Baug |
| Aug-VI | X7 | III^D / VI^(D or T) | L | Ebaug |
| Colour-IVf | X or Xm | V^T / V^T | id | F |
| Colour-IVb | X or Xm | V^T \ V^T | id | F |
| Colour-IIf | X or Xm | bVII^T / bVII^T | id | Dm |
| Colour-IIb | X or Xm | bVII^T \ bVII^T | id | Dm |
| Dom-IVm | Xm | II^D / V^T | L | Fm(6) |

Chord classes: X = {major, M7, 7, aug M7, b5 M7, sus4, sus4 7}. Xm = {m, m7, mM7}. X7 = {7, aug, aug7, major, b5 7, b5, sus4, sus4 7}. Xm7 = {m7, half-dim7, dim7, m, m b5, mM7}. Xdim = {dim7, half-dim7}.

#### B. Six combining rules (pp.63-65)
1. Forward application: X/Y : f, then Y-Z : x -> X-Z : f(x).
2. Backward application: X-Y : x, then Z\Y : f -> X-Z : f(x).
3. Forward composition: X/Y : f, then Y/Z : g -> X/Z : f after g.
4. Backward composition: X\Y : g, then Z\X : f -> Z\Y : f after g.
5. Coordination: X^F/Y : f, then Z^F/Y : g -> X^F/Y : f AND g. F is D for both or S for both. Two unfinished cadences share one resolution.
6. Development: V-W : list l0, then X-Y : list l1 -> V-Y : l0 followed by l1. Two finished passages may always be joined, in any keys.
Function marks must also agree (Y^(D or T) accepts Y^D or Y^T).
Two word-list additions, allowed on single chords only: tonic repeat X^T : f gives X^T/X^T : id; cadence repeat X^F/Y gives X^F/X^F : id.

#### C. From tree to path (Algorithm 1, pp.56-57)
1. end = (0,0). For each item of the meaning list: build its path; shift it to lie as close as possible to `end`; print it; set `end` to its last point.
2. Path of a cadence: start with its tonic. Work from the innermost step outwards. For L put the point first + (1,0) in front. For R put first + (-1,0) in front. For a coordination, build each part (last to first) onto the shared resolution, drop its last point, and put it in front.
3. In equal temperament the same pitch class returns 3 rows up or down, and 4 columns to the right with 1 row down: (x,y) = (x,y+3) = (x+4,y-1) (Figure 3.1, p.49, page image checked). A move of 4 columns alone gives another note. Closeness = |dx| + |dy|.

#### D. Suggesting categories (supertagger, pp.98-102)
1. Hidden state = (schema Sch, root SR). Observed = (chord type CT, chord root CR).
2. Transition = P(Sch_i | Sch_{i-1}) x P( (SR_i - SR_{i-1}) mod 12 | Sch_i ).
3. Emission = P(CT_i | Sch_i) if CR_i = SR_i, else 0.
4. Train by counting on labelled songs. Smooth with Witten-Bell and Katz backoff. Best model: one state of memory, no cut-off on rare counts (Table 5.1: entropy 1.13, accuracy 77.11 %).
5. For each chord take the posterior of each state with the forward-backward method. Give the parser the most likely ones first. If no parse is found, add less likely ones and try again. MISSING: size of each batch and the maximum number of rounds.

#### E. Parser and tree probability (pp.107-116)
1. CKY chart: for each end j from left to right, enter the categories of chord j. For each start i going left and each split point, combine every pair of neighbouring entries by the rules of part B. (The printed loop indices of Algorithm 3 are inconsistent; use the standard method.)
2. Keep one entry per category; add up the probability of different derivations. Do not merge entries whose meanings differ.
3. Node probability: P(leaf or binary | X), then for a leaf P(chord | X), for a pair P(left | X, binary) x P(right | X, binary, left). X = category of the node.
4. Tree probability = product over nodes. For pruning multiply by P(X). All are estimated by counting over the normal-form trees of the corpus, with Witten-Bell smoothing.
5. Beam per span: drop entries below alpha x best; keep at most m.
6. If all fails, use a grammar-free model (HmmPath, pp.116-119). State = (place in the 4 by 3 block, block shift, function). Transition = P(function | previous function) x P(step vector | function). Emission = P(chord root minus place | function) x P(chord type | that difference, function). Decode with Viterbi (best path by DP).

#### F. From MIDI notes (thesis chapter 6, pp.132-139)
1. Cut the music into fixed units (half bars, p.151). Bar lines must be given by a person.
2. Chord finder: state = (key K, chord root CR, chord type CT).
   - Transition = P( (CR_i - K_i), CT_i | (CR_{i-1} - K_{i-1}), CT_{i-1} ) x P(K_i - K_{i-1}). All differences modulo 12.
   - Emission = product over notes n of P( (n - CR) mod 12 | CT ). The key is ignored here.
   - Start: transitions counted from the chord corpus; chord notes get one high value, others a low one (values MISSING). Then retrain without labels on all MIDI files with the EM method.
3. Lattice: for each unit keep all chords whose posterior is above a fixed share of the best (share MISSING; same technique as the beam).
4. Emission of the suggester becomes: sum over lattice chords c of [ P(c | Sch,SR) x posterior(c | notes) ].
5. Join neighbouring equal categories into one longer entry, but keep the short ones. Its value = (product of the parts)^(L(L+1)/2), L = number of parts.
6. Value of a category over the notes = sum over c of [ P(c | Sch,SR) x P(notes | c) ].

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| alpha | relative beam | 0.01 | tried 0.5, 0.1, 0.01, 0.001 on 8 songs |
| m | entries per span | 10 | tried 1, 5, 10, 15, 20 |
| time limit | per song | 5 hours CPU | set |
| probabilities | all | MISSING | counts on 76 songs, 3,084 chords, one annotator |

**Output:** a meaning (nested resolutions), a path in tonal space, a function per chord. No bass, inversion or Roman numeral.

**Reported result** (F = balance of precision and recall; path = edit distance on steps, half cost when only step or function is wrong)
- 2012 paper Table 1, path F and coverage: HmmPath 84.3, 100 %. Grammar alone 80.6, 94.7 %. With suggester 88.3, 98.7 %. With fallback 88.7, 100 %.
- 2013 thesis Table 5.2, better settings: HmmPath 80.98. Grammar 90.50, coverage 97.37 %. With suggester 91.46, coverage 100 %.
- From MIDI (41 files, Table 6.2), path F: no grammar 44.06; grammar, single best chords 58.71 (coverage 92.68 %); grammar, lattice 54.90 (coverage 90.24 %). So the lattice raised precision but lowered F.
- Caveats: jazz only; ten-fold cross-validation; only songs the grammar can parse; one annotator.

**Source:** thesis `granrothwilding_2013_phd_edinburgh_harmonic_analysis_ccg.pdf` (PDF page = printed + 14; pp.66-67 page images checked, the rest text only). 2012 paper `granrothwilding_steedman_2012_icmc_*.pdf` (8 pages, text only). A 2014 author version is held; its Figure 14 also prints a word list. I only skimmed it.

**Errors found in the folder's own summary:** `AUDIT_REPORT_036*` numbers are right for the 2012 paper. It does not use the thesis, which has the word list, higher scores and the MIDI version. The record that published grammars start from given chords is therefore incomplete.

**What must be decided before it can be built for us:** a classical word list (this one has no augmented sixths, no Neapolitan, no cadential 6/4); labelled trees for training; carrying the bass; a better length penalty than step F5 (the author calls it insufficient, pp.148-149).

---

### 4.9 Harasim, Rohrmeier and O'Donnell 2018: a trainable chord grammar

**State:** complete except numbers and the table that turns degrees into chord symbols.

**Question it answers:** What is the most likely tree over a jazz chord row, with rules shared by all keys?

**Inputs:** a row of chords (root + one of: major, M7, 6, 7, minor, m7, half-dim7, dim7, augmented, suspended).

**Rules (pp.155-156, page images checked).** Category = (x, k). x = scale degree, k = key = (r, m), r = tonic pitch class, m = major or minor. Start categories: (I, any key). mu(x,k) = the key of degree x of k; example mu(II, C major) = D minor.
1. Prolong: (x,k) -> (x,k) (x,k), any x.
2. Diatonic preparation: (x,k) -> (x+4 mod 7, k) (x,k), x not IV. Degrees count from 0 here (I = 0), so this is the degree a fifth above.
3. Dominant preparation: (x,k) -> (V, mu(x,k)) (x,k), x not I.
4. Plagal: (I,k) -> (IV,k) (I,k).
5. Modulation: (x,k) -> (I, mu(x,k)).
6. Mode change: (I,(r,major)) <-> (I,(r,minor)).
7. Diatonic substitution: I -> VI in major; I -> III in minor; II -> IV; V -> VII.
8. Dominant substitution: (V,(r,m)) -> (V,(r+i mod 12, m)), i = 3, 6 or 9.
9. Ending rules: category -> chord symbol "according to standard jazz theory", for example V of C major -> G7. The table is MISSING (the paper points to its reference 20).

INFERRED gaps: mu is undefined for diminished degrees. Rule 5 with x = I does nothing. Rules 5, 6 and 8 can loop, so a limit or a fixed-point sum is needed. The paper does not say how loops are handled.

**Probability:** P(tree) = product over nodes of P(rule | category). P is the same for all keys of the same mode.

**Parser (Figure 2, p.154, page image checked).** Each rule A -> B1 ... Bk becomes a chain of states s_i = B1 ... Bi. tran(s_i, B_{i+1}) = s_{i+1}. comp(s) = the set of A completed by s. s0 = empty state. i, j, k = positions.
1. Axiom: [chord_i, i, i+1] for each chord.
2. Introduce edge: from [A,i,j] get [s,i,j] with s = tran(s0,A).
3. Fundamental: from [s,i,j] and [A,j,k] get [s',i,k] with s' = tran(s,A).
4. Complete: from [s,i,j] get [A,i,j] for each A in comp(s).
5. Goal: [A, 1, n+1] with A a start category. n = number of chords.
Order of work and probability bookkeeping: standard; not printed.

**Songs that end before their tonic:** "cyclic parsing" lets a span run from the end back to the start.

**Training (p.155).** Each category's rule probabilities have a Dirichlet prior with pseudo-counts a. Repeat: nu = a + expected number of uses of each rule under the current values. Use random batches of 8 songs (stochastic variational Bayes).

**Parameters:** batch 8. The prior is uniform (p.157). MISSING: the size of a (prior counts), step size, number of rounds, learned probabilities.

**Output:** a tree with a degree and key at each node.

**Reported result:** training set: 394 of 1,173 iRealPro songs have at most 40 chords. 136 (34.52 %) parse normally. 357 (90.61 %) parse cyclically; the models were trained on these 357. Test: only 13 songs labelled by the authors. Share of correct spans: shared-key grammar (PACFG) 45.95 %; key-dependent grammar (PCFG) 39.43 %; both 36.30 % before training; random trees 15.35 %; right-branching trees under 10 %. The error bars in Figure 4 are wide and overlap.

**Source:** ISMIR 2018, pp.152-159.

**Errors found in the folder's own summary** (`AUDIT_REPORT_033*`)
- 39.43 is called a "reduced grammar". It is the key-dependent version of the same grammar.
- 36.30 is called a "baseline (sequential)". It is the same models before training. The paper has no sequence baseline.
- 45.95 is labelled PCFG. It is the PACFG.
- It says several grammar variants were compared, including a Rohrmeier-style one. The paper has one rule set.
- It omits the random and right-branching results and that the test was 13 songs.

**What must be decided before it can be built for us:** the ending table; loop handling; priors; classical rules; how weighted chord proposals enter (INFERRED: replace the axiom's value 1 by the proposal's weight).

---

### 4.10 Layer 0 (notes, voices, spelling, bass) in the folder's design

**State:** name only. The folder defines what Layer 0 must supply. It defines no way to compute it.

**What is defined**
- `PHASE6_BUNDLE_AND_DEPENDENCY_MAP.md` 3.1: supply a note graph; active notes at each event; onset, offset, duration; voice relations; pitch-class and bass evidence; a set of spellings with probability or margin. Layer 0 may not decide root, key or one single spelling.
- `BLIND_SPOTS_AND_DERISKING_SPECIFICATION.md` BS-2: keep P(spelling = F# | note) and P(spelling = Gb | note). No formula.
- Same file, BS-5: three edge types: onset, temporal, bass. No weights. No way to build the melodic line.
- `SPEC_PROPOSAL_L2_Joint_Engine.md`: bass = pitch class of the lowest active voice.
- `ROADMAP_MASTER_SYNTHESIS_AND_DISQUALIFICATION.md` section 2 names "PKSpell / ps13 + GraphMuse note graph" as the winner. A notice in the file withdraws these labels: they are candidates only.

Published algorithms held in the folder that fill the gap follow in 4.11 to 4.14.

---

### 4.11 Layer 0 published: voices by minimum cost (Temperley 2001, chapter 4)

**State:** complete except one number.

**Question it answers:** Which notes belong to the same melodic line?

**Inputs:** notes on a grid: pitch by time segment (lowest beat level). Black square = a sounding note. White square = silence.

**Rule or formula** (pp.97-111)
1. A stream must be contiguous in time, one square wide, and must not cross another. Each note lies wholly in one stream.
2. Cost to minimise = sum of:
   - 1 point per semitone of each movement inside a stream;
   - 20 points per stream;
   - 20 points per second for each white square inside a stream;
   - 20 points per second for each square shared by two streams;
   - a top-voice rule: keep one stream as the top voice; avoid that it ends or moves into an inner voice (p.110; value MISSING). It was added after the fugue test. It helped other music but caused new errors in the fugues.
3. For each segment list the possible analyses: all black squares, plus any subset of the "grey" squares. Grey = white squares just after a note on the same pitch, for as long as the white-square cost stays under 20.
4. DP: for each analysis of segment s keep the cheapest total up to s; compare all analyses of s-1. Trace back.

**Parameters:** 1, 20, 20, 20 as above, by trial and error. Top-voice value MISSING. Tie-break MISSING.

**Output:** a stream number (or two) for each note.

**Reported result** (Table 4.1): Bach WTC I fugues 1 to 4: 22, 16, 116 and 84 errors in total.

**Source:** `all_extracted/Temperley_2001_Cognition_of_Basic_Musical_Structures_extract.txt`, book pp.97-111. **Errors in summary:** none seen.

**What must be decided:** the top-voice number; how many streams at most; textures with chords in one hand.

---

### 4.12 Layer 0 published: voices by note-to-voice probability (McLeod and Steedman)

**State:** complete. All formulas and tuned values are printed. Two formulas need care.

**Question it answers:** To which one-note-at-a-time voice does each new note belong?

**Inputs:** MIDI notes: Num(n) = pitch, On(n) = onset, Off(n) = offset, Dur(n) = duration. Notes with the same onset are handled as one set.

**Rule or formula** (pp.5-8; pp.6-8 page images checked)
1. State S = an ordered list of voices, low to high. Each voice V = its notes in time order. Start: empty.
2. Times are in microseconds (p.5). A note may follow n_i in a voice only if Off(n_i) - On(n_{i+1}) <= Dur(n_i)/2 and Off(n_i) < Off(n_{i+1}).
3. Voice pitch: a weighted average of its l latest notes. In words: each later note weighs twice as much as the one before. As printed (Eq. 4): Pitch(V) = sum for i = 0 to min(l,|V|) of 2^i x Num(n_{|V|-i}) / sum of 2^i. INFERRED misprint: that gives older notes MORE weight, and reads one note too many. Use weights 2^(-i), i = 0 to min(l,|V|)-1.
4. For each new note n choose w: w > 0 = add to voice w; w < 0 = open a new voice at place |w|. No two notes of a set take the same w. |w| is at most |S| + the number of new voices. Work in order of rising |w| (p.6).
5. P(S,n,w) = pitch x gap if w > 0; = s_new if w < 0.
   - pitch = exp( -0.5 x ((Num(n) - Pitch(V_w)) / sigma_p)^2 )
   - gap = max( g, g_min ), g = ln( -(On(n) - Off(last note of V_w)) / sigma_g + 1 ) + 1. INFERRED: if the value inside ln is zero or less, use g_min.
6. order = 1, halved for each true case: |w| > 1 and the voice below, V_{|w|-1}, has pitch above n; 0 < w < |S| and the voice above, V_{w+1}, has pitch below n; -|S| <= w < 0 and V_{|w|} has pitch below n.
7. Transition value = product over the new notes of P x order.
8. Search: Viterbi with a beam. After each note set keep the b best states. For a new voice, try only the places with the highest order value.

**Parameters** (Tables 1 and 2, pp.13-14; grid search; optimised for F)

| Set | l | s_new | sigma_p | g_min | sigma_g |
|---|---|---|---|---|---|
| Inventions | 6 | 1e-9 | 4 | 8e-4 | 127000 |
| Sinfonias | 5 | 4e-8 | 4 | 9e-5 | 127000 |
| WTC I and II | 11 | 5e-10 | 4 | 7e-5 | 224000 |
| Live inventions | 7 | 1e-9 | 4 | 0.01 | 515000 |
| Live WTC | 6 | 3e-8 | 6 | 0.01 | 806000 |

Beam: 10 in training, 25 in testing. Table 2 also has six Haydn rows. Unit of sigma_g: microseconds, because On and Off are defined in microseconds (p.5).

**Output:** voices, each with one note at a time.

**Reported result** (Table 4, F): inventions 0.99, sinfonias 0.97, WTC fugues 0.97, Haydn quartets 0.79, live inventions 0.97, live WTC 0.91. Caveats: trained on other Bach works; weak where voices cross; one note per voice, so it does not suit chordal piano writing.

**Source:** `external_documents/VoiceSeparation.pdf`. **Errors in summary:** no audit checked.

**What must be decided:** how to treat chords in one voice; whether score voices already suffice.

---

### 4.13 Layer 0 published: spelling with ps13 (Meredith 2003, 2006)

**State:** complete. Full pseudocode is printed.

**Question it answers:** Should a note be written F# or Gb?

**Inputs:** notes as (onset, chromatic pitch), sorted by onset then pitch. Chromatic pitch = MIDI number - 21. No key, metre, voices or durations.

**Rule or formula** (2006 manuscript, pp.14-25)
1. chroma c_j = chromatic pitch mod 12, so A = 0, C = 3. "Morph" = letter: A 0, B 1, C 2, D 3, E 4, F 5, G 6. n = number of notes.
2. Constants: MorphInt = [0,1,1,2,2,3,3,4,5,5,6,6]. InitMorph = [0,1,1,2,2,3,4,4,5,5,6,6].
3. First letter: m_0 = InitMorph[c_0].
4. Letter of each possible tonic chroma t = 0..11: T[t] = (m_0 - MorphInt[(c_0 - t) mod 12]) mod 7. It stays fixed for the whole piece.
5. Context of note j: notes max(0, j - Kpre) to min(n, j + Kpost) - 1. count_j[t] = how often chroma t occurs there.
6. Letter that tonic t implies: m(t,j) = (MorphInt[(c_j - t) mod 12] + T[t]) mod 7.
7. Strength of letter m = sum of count_j[t] over all t with m(t,j) = m. Choose the strongest. Tie: lowest number.
8. Stage 2 (optional). Group notes with equal onsets into chords H_0, H_1, ... For each three neighbours H_i, H_{i+1}, H_{i+2}:
   - Neighbour notes: if a note N1 of H_i returns in H_{i+2} (same letter and chroma) and a note N2 of H_{i+1} has the same letter as N1: if N2 is 1 or 2 semitones above, raise its letter by 1; if 1 or 2 below, lower it by 1 (mod 7).
   - Falling passing notes: if N3 in H_{i+2} has letter N1 - 2, and N2 has the letter of N1 or N3, and 0 < (c1 - c2) mod 12 < (c1 - c3) mod 12, set N2's letter to N1 - 1. Do not do it if H_{i+1} already has that letter with another chroma.
   - Rising passing notes: the mirror image, with letter N1 + 1.
9. Octave: o = floor(chromatic pitch / 12). Of o, o+1, o-1 choose the q that makes | (o + chroma/12) - (q + letter/7) | smallest. Letter pitch = letter + 7q.
10. Accidental = chromatic pitch - 12q - [0,2,3,5,7,8,10][letter]. Positive = sharps, negative = flats. Printed octave = q for A and B, q + 1 otherwise.

I ran steps 1-7 on scales. C major and E major came out right. Ab major came out as G# major, because step 3 is an arbitrary start. INFERRED: afterwards move the whole piece by a diminished second if that brings it nearer the key signature, or start from the given spelling.

**Parameters**

| Symbol | Meaning | Value | How obtained |
|---|---|---|---|
| Kpre | notes before | 10 (33 also good) | 2,500 pairs from 1 to 50 tried on 24,000 notes; the best 15 pairs and 2 older ones then tried on all 195,972 notes |
| Kpost | notes from j on | 42 (25 or 23 also good) | same |

**Output:** one name per note. INFERRED: the strengths of step 7 divided by their sum give the "margin" that the folder's Layer 0 asks for. Untested.

**Reported result:** 2003: 99.81 % on Bach WTC I (Kpre 33, Kpost 23 or 25), tuned on the same data. 2006: 99.31 % on 195,972 notes by eight composers (Beethoven lowest, 98.27 %). Without stage 2, and with no later correction: 99.44 %. Adding the later correction (PS1303) gives 99.43 %, with or without stage 2 (Tables 5 and 6, pp.35-36). So stage 1 alone is the best version. Caveat: for each movement the result was also moved up and down a diminished second, and the one closest to the true score was counted (pp.26-27).

**Source:** `external_documents/meredith-2006-ps13-author-manuscript.pdf` (text only; tables on pp.28-29); 2003 text extract. **Errors in summary:** no audit report found by search.

**What must be decided:** only needed where spelling is absent (MIDI). For MusicXML use the written spelling. The later correction phase is printed (Figure 21, pp.32-34) but is not needed.

---

### 4.14 Layer 0 published: spelling by line of fifths (Temperley 2001, chapter 5)

**State:** complete except numbers.

**Question it answers:** the same as 4.13, joined to the harmony search of 4.2.

**Inputs:** notes with timing, and optionally the harmony of 4.2.

**Rule or formula** (pp.125-136)
1. Range: four turns of the line of fifths. Simultaneous notes must fit in a window of 12 steps. One spelling per note.
2. COG = average place of all earlier notes, weighted by length and by exponential recency.
3. Cost = sum of |place of note - COG| + voice-leading penalty.
4. Voice-leading rule: if two notes a half step apart follow each other, and the first is four or more steps from the COG, prefer to place it five steps from the second.
5. Harmony rule: prefer spellings that give good roots.
6. DP with the bucketed COG as state.

**Parameters:** decay, bucket width and weights MISSING.

**Output:** a place on the line of fifths for each note.

**Reported result:** 103 errors in 8,747 notes = 98.8 % right. A fixed spelling gives about 84 %.

**Source:** the 2001 book extract, pp.125-136. **What must be decided:** use 4.13 instead unless the joint search of 4.2 is built.

---

### 4.15 Layer 0: bass

No algorithm exists in the folder for the bass. What exists: "pitch class of the lowest active voice" (`SPEC_PROPOSAL_L2_Joint_Engine.md`), and a "bass" edge type without a formula (BS-5). Not defined: a bass that rests, a broken-chord bass, a pedal, crossing voices. The 2013 thesis of 4.8 left the bass out for this reason (p.133).

---

### 4.16 Layer 1 (beats and boundaries) in the folder's design

**State:** name only. `PHASE6_BUNDLE_AND_DEPENDENCY_MAP.md` 3.2 lists what it must supply: time base, beat and downbeat candidates with confidence, metric weight, boundary features, pattern evidence, and a fallback based on ratios of time gaps. It must keep competing boundaries. It gives no formula. The one formula is in BLIND_SPOTS BS-3 (see 4.22). The roadmap's "winner" PAT + LBDM is a candidate only. Published algorithms: 4.17 to 4.20.

---

### 4.17 LBDM, the local boundary detection model (Cambouropoulos 2001)

**State:** complete except small details.

**Question it answers:** Where does a melody break, judged only by local change?

**Inputs:** one melody (one note at a time). x_i = the i-th interval between neighbouring notes, i = 1..n.

**Rule or formula** (p.2, page image checked)
1. Make three rows of intervals: pitch (semitones), ioi (onset to onset), rest (offset to next onset).
2. Cap large values: a whole note or 3 seconds for ioi and rest; an octave for pitch.
3. Degree of change: r_{i,i+1} = |x_i - x_{i+1}| / (x_i + x_{i+1}). If both are 0, r = 0. All x are zero or positive. The paper allows adding a small value to each x (for example one semitone to pitch).
4. Strength: s_i = x_i x ( r_{i-1,i} + r_{i,i+1} ).
5. Scale each row of s to the range 0 to 1.
6. Total_i = 0.25 pitch + 0.50 ioi + 0.25 rest.
7. Local peaks of Total are boundaries. The default setting did not allow groups of one note (p.2). A boundary at i lies between the two notes of interval i.

**Parameters**

| Symbol | Value | How obtained |
|---|---|---|
| w_pitch, w_ioi, w_rest | 0.25, 0.50, 0.25 | "used in current experiments"; how chosen is not stated |
| caps | whole note or 3 s; octave | given as examples |
| peak threshold | MISSING | varied in the test |
| r at both ends | MISSING. INFERRED: use 0 | |
| way of scaling | MISSING. INFERRED: divide by the largest | |
| small added value for time | MISSING | |

**Output:** a strength between every two notes, and a list of peaks.

**Reported result:** 52 melodies with 498 marked breaks. Default: 567 breaks proposed, 312 right; 63 % found, 45 % of proposals extra. Best tuned setting: 74 % found, 49 % extra. A rule system did better on extras: 69 % found, 31 % extra.

**Source:** `external_documents/local-boundary-detection-model-lbdm-and-its-application.pdf`. Repeated in Cambouropoulos 2006, Appendix 2, pp.266-267.

**Errors found in the folder's own summary:** `AUDIT_REPORT_051*` calls LBDM "zero-parameter". It has three weights, caps and a threshold.

**What must be decided before it can be built for us:** which line to use in many-voiced music (each voice, or the top line), and how to add up voices; a threshold.

---

### 4.18 PAT, the pattern boundary method (Cambouropoulos 2006)

**State:** complete except numbers (text only; the PDF is not held).

**Question it answers:** Where do repeated patterns begin?

**Inputs:** one melody as a row of symbols. T = its length counted in symbols.

**Rule or formula**
1. Encode (pp.253-260): diatonic pitch intervals; or pairs (step/leap symbol, duration ratio). Step/leap symbols: up step, up leap, down step, down leap, same.
2. Find every exact pattern that occurs at least twice. The paper uses Crochemore's method, O(n log n) (Appendix 1): start with the sets of positions that hold the same symbol; split each set by the set of the next position; repeat for length 2, 3, ...; stop when all sets have one member. INFERRED: a plain table of all substrings gives the same result for short melodies.
3. Score each pattern (pp.253-254): f(L,F,DOL) = L^a x F^b / 10^(c x DOL).
   - L = pattern length. F = number of occurrences.
   - DOL = degree of overlap = (T - U)/U. Here T = F x L, and U = number of positions covered by at least one occurrence.
   - The text copy prints "La . Fb/10c . DOL". INFERRED: DOL belongs in the exponent. Otherwise a pattern with no overlap would divide by zero.
4. Profile (Table 1, p.256): start with zeros. For each pattern add its score at the start of each occurrence. (The first version also added at the end. The revised version uses starts only.)
5. Scale to 0 to 1. Local peaks are possible boundaries.
6. Variant (pp.258-260): a third may count as a step or a leap. Take the reading that gives the longer pattern. Drop start-sets contained in larger ones.
7. Joining with LBDM (Further improvements section): "a weighted average of the local boundary and pattern boundary strength profiles". Total = w_L x LBDM + w_P x PAT. Weights MISSING. Peaks of Total guide the cut. The author says better ways should be explored.
8. Long pieces: use a sliding, overlapping window, or change the scoring to favour immediate repetition. No formula for the second.

**Parameters:** a = 1, b = 2, c = 3 (chosen by hand). Window about 10 to 12 s, up to 30 s. MISSING: shortest pattern, peak threshold, w_L, w_P, recency weight.

**Output:** a strength for each note, higher where repeated patterns start.

**Reported result:** about a dozen hand-picked melodies. No percentage. On a Diabelli rondo it gave the 14 breaks that listeners marked, plus one at the very start, and missed the end break. Exact repeats only.

**Source:** Music Perception 23(3):249-268; text `scratch/Cambouropoulos_2006_text.txt`.

**Errors found in the folder's own summary** (`AUDIT_REPORT_051*`)
- Writes the score as L^a F^b / (10^c x DOL). That divides by zero when there is no overlap (INFERRED, see step 3).
- Claims "100 % boundary recall". The end break was missed and one extra was found.
- Describes the diatonic intervals as semitones.
- Its weighted sum of LBDM and PAT IS in the paper, in words. But no weights are given there.

**What must be decided before it can be built for us:** weights, shortest pattern, window, one voice at a time or all.

---

### 4.19 Grouping rules made computable (Hamanaka, Hirata and Tojo 2007)

**State:** complete except numbers. The 15 settings must be tuned for each piece.

**Question it answers:** How does a melody divide into groups within groups?

**Inputs:** one melody. For note i: tau_i = onset as written, eps_i = offset as written, eps^_i = offset as really played, f_i = pitch (semitones), v_i = loudness. Time in quarter notes. If the score has no performance data: played length (eps^_i - tau_i) = 1 x the written length under a slur and 0.8 x it otherwise; loudness = 1 with an accent and 0.8 otherwise. (Page images checked, printed pp.288-293.)

**Rule or formula.** Transition i = between notes i and i+1.
1. rho_i = max(0, tau_{i+1} - eps^_i) (rest). iota_i = tau_{i+1} - tau_i (time gap). eta_i = f_{i+1} - f_i. delta_i = |v_{i+1} - v_i|. beta_i = |iota_{i+1} - iota_i|.
   alpha_i = | (eps_{i+1} - tau_{i+1})/(eps^_{i+1} - tau_{i+1}) - (eps_i - tau_i)/(eps^_i - tau_i) | (change of articulation). (Eq.1-6)
2. Local rules (Eq.7-12), each 0 or 1:
   - D2a from rho, D2b from iota, D3a from |eta|: 1 if the value is larger than both neighbours.
   - D3b from delta, D3c from alpha, D3d from beta: 1 if the value is not 0 and both neighbours are 0.
3. D4 = 1 if the largest of P_rho, P_iota, P_eta, P_delta, P_alpha, P_beta is above T4. P_x = x_i / (x_{i-1} + x_i + x_{i+1}), and 0 if the sum is 0 (Eq.13).
4. Symmetry (Eq.14): D5(i) = 1/(sqrt(2 pi) sigma) x exp( -(tau_i - tau_mid)^2 / (2 sigma^2) ), sigma = sigma^ x length of the group. Printed tau_mid = (eps_end - tau_start)/2. INFERRED misprint: the middle is (tau_start + eps_end)/2.
5. Parallelism (Eq.15): G(m,n,r) = similarity of the passages of r beats starting at beats m and n =
   { O(m,n,r) / (N(m,r) + N(n,r)) x (1 - W_m) + P(m,n,r) / O(m,n,r) x W_m } x r^(W_l).
   - N(m,r) = notes in the passage. O = onsets that coincide. P = matching pitch intervals between neighbouring coinciding notes. L = length in beats.
   - One beat is a quarter note.
   - G = 0 outside 1 <= m,n <= L-r+1 and 1 <= r <= L. MISSING: value when O = 0. INFERRED: use 0.
6. A(i) = sum over n = 1..L and r = 1..L/2 of (Eq.16): G(beat(i),n,r)(1 - W_s) if a passage begins there; G(beat(i)-r, n-r, r) W_s if one ends there; both if both hold; only where N(n) >= 1. D6(i) = A(i) / largest A (Eq.17). INFERRED: leave out n = beat(i); the print does not.
7. B_low(i) = sum over R in {2a,2b,3a,3b,3c,3d,6} of D_R(i) x S_R, divided by its largest value (Eq.19). S_R = strength of rule R.
8. D1(i) = 1 if B_low(i-1) <= B_low(i) >= B_low(i+1) and D1(i-1) = 0 (Eq.18). This avoids very small groups.
9. D_low(i) = 1 if B_low(i) > T_low and D1(i) = 1 (Eq.20). These are the lowest-level breaks.
10. Higher levels (Eq.21-23): inside a group compute B_high like step 7, but with rules 4 and 5 added and scaled inside the group. Split at the largest D_low x B_high. Repeat in both halves while a D_low break remains. Splits are always in two. Tie-break MISSING.

**Parameters** (all tuned by hand per piece; no general values)

| Symbol | Range | Start |
|---|---|---|
| S_R for 9 rules (2a, 2b, 3a-3d, 4, 5, 6) | 0-1, step 0.1 | 0.5 |
| sigma^ | 0.01-0.10, step 0.01 | middle |
| W_m, W_l, W_s, T4, T_low | 0-1, step 0.1 | 0.5 |

**Output:** a tree of groups, always two by two.

**Reported result:** 100 melodies of eight bars. Precision 0.77, recall 0.79. Caveat: about 10 minutes of hand tuning per piece while looking at the right answer. So this is an upper limit, not a fair test. Rule 7 of the theory (stability of the reduction) is not included. One voice only.

**Source:** IPSJ Journal 48(1):284-299; `external_documents/A10383.pdf`.

**Errors found in the folder's own summary** (`AUDIT_REPORT_050*`): repeats the tau_mid misprint without comment. It does report the hand tuning of each piece, but not that the tuner was looking at the right answer, so that the figures are an upper limit.

**What must be decided before it can be built for us:** one fixed set of 15 values learned from other pieces; many voices.

---

### 4.20 Phrase grouping (Temperley 2001, chapter 3)

**State:** complete except numbers (text only).

**Question it answers:** Where do the phrases of a melody end?

**Inputs:** one melody with beats.

**Rule or formula** (pp.68-74)
1. Gap score at a note = (IOI + OOI) / average IOI of all earlier notes. IOI = onset to onset. OOI = offset to next onset.
2. Length penalty = | log2(N) - 3 |. N = notes in the phrase. Best N = 8.
3. Parallel-start penalty if two phrases in a row begin at different places in the bar (level 3); smaller if they differ only at level 4.
4. Total = sum over phrases, each weighted by phrase length: gap score - penalties.
5. DP: best(j) = max over earlier boundary i of [ best(i) + score of the phrase i to j ].

**Parameters:** best length 8 (10 fitted the test songs better). MISSING: weights between the three parts.

**Output:** a list of phrase boundaries.

**Reported result:** 65 Essen folk songs, 257 breaks. First run: 316 proposed, 115 wrong, 56 missed. With best length 10: 66 wrong, 63 missed = 75.5 %. The second figure was tuned on the test songs.

**Source:** 2001 book extract, pp.68-74. **What must be decided:** weights; folk songs differ much from piano music.

---

### 4.21 Layer 3: structure and reduction

**State:** name only. No algorithm of Layer 3 is defined in the folder's design.

**What does exist**
- `PHASE6_BUNDLE_AND_DEPENDENCY_MAP.md` 3.4 and links I-05 to I-07: Layer 3 takes spans, seams, uncertainty and note links from Layer 2. It gives reductions tied to one Layer 2 reading. It may not change the ranking of Layer 2 unseen.
- `ROADMAP_MASTER_SYNTHESIS_AND_DISQUALIFICATION.md` section 2 names, without formulas: "Eisner graph-based neural dependency decoder (Foscarin and others 2023)", "Schenkerian pruning constraints (Marsden 2010)", "APTED tree edit distance (Pawlik and Augsten 2016)" as the measure. Notices of 18 and 26 November 2026 withdraw "winner" status.
- The same file rejects symbolic grammars (rejection 4). The 26 November notice turns that into a historical claim, so 4.7 to 4.9 stay open.
- Second opinion 001 gives wishes, no formulas: start-based pattern weighting, a local window of at most 30 s plus sparse long links, tree distance only for checking.

**What must be decided before it can be built for us:** the kind of tree (chord dependency, or voice-leading reduction), the training trees, and one of the named papers. For chord trees, 4.7 to 4.9 already give rules. I did not extract Foscarin 2023, Marsden 2010 or the tree-distance papers here.

---

### 4.22 Formulas that stand only in the folder's own two specifications

All of these are untested. None has numbers unless shown.

#### A. `SPEC_PROPOSAL_L2_Joint_Engine.md`
**Status:** superseded. The header (19 November 2026) calls it a historical blueprint. It no longer accepts: the single-best pseudocode, hard style exclusions, linear running time, the convexity promise, the performance figures and entropy as calibration. A note of 26 November says the claims of 0 % and 22.4 % lack a test; 22.4 % is withdrawn.

| Id | Formula | Gaps |
|---|---|---|
| A1 state (2.1) | y = <key k, root r, quality q, bass b, function f>; 24 keys, 12 roots, 9 qualities (Maj, Min, Dim, Aug, Dom7, Min7, HalfDim7, FullDim7, Maj7) | No German, French or Italian sixth quality |
| A2 cadence seam (2.2) | score = alpha x Score_acoustic(slice given triad, bass = 5th degree) + (1 - alpha) x Score_syntax(cadence context); alpha between 0.4 and 0.6 | Both scores undefined; origin of alpha not given |
| A3 total (3) | Psi(u,v,y,y') = Phi_emission + Phi_transition(y,y') + Phi_duration(v-u,q) + Phi_syntax. u, v = start and end of the span; y' = state before | Duration and syntax parts undefined; the pseudocode leaves them out |
| A4 emission (3.1) | w1 Purity + w2 Bass + w3 MetricWeight(u) + w4 TriadPrior - w5 PassingPenalty | w1-w5 MISSING. Purity = share of sounding energy on chord tones. Bass = log-likelihood, undefined. TriadPrior = +1.0 for a complete triad or seventh |
| A5 passing-motion penalty (3.1) | PassingPenalty(u,v) = sum over voices j of I( p_j(u-1) -> p_j(u) -> p_j(v) moves by step in the scale ) x (1 - MetricSalience(u)). I = 1 if true, else 0; p_j = pitch of voice j | INFERRED: needs separated voices; p_j(v) lies after the span; it also fires when the note is a chord tone; it only subtracts, it cannot switch off TriadPrior |
| A6 transition (3.2) | w_root T_root(r given r',k) + w_key T_key(k given k', SigFifths, Epoch) + w_func T_func(f given f') | Weights and tables MISSING |
| A7 key change (3.2) | T_key = log P_modal(k given SigFifths) if Baroque and k is SigFifths or SigFifths-1; minus infinity if Classical or Romantic and dist(k, SigFifths) > 4; otherwise TransitionMatrix(k given k') - ModulationPenalty. SigFifths = key signature on the line of fifths | The hard minus infinity is rejected by the header. Numbers MISSING |
| A8 boundary score S_bound(t) | "O(N)" score from onsets, metric weight and LBDM; keep places above tau_prune; then at most 0.15 N^2 spans (or "top 20 %") | No formula. The pseudocode calls it with (u,v), not (t) |
| A9 search | V(v,y) = max over u, y' of [ V(u,y') + Psi(u,v,y,y') ] | INFERRED: fails if no span ends at N or starts at 0; not linear time; the pseudocode forces a seam token |
| A10 training | maximise sum of log P(y* given x; w) - (lambda/2) x sum of w^2; P = exp(sum of w f) / sum over all y of exp(sum of w f) | lambda, features, data MISSING. Standard semi-Markov CRF training |
| A11 uncertainty | H(t) = - sum over y of P log P | Not accepted as calibration |

#### B. `BLIND_SPOTS_AND_DERISKING_SPECIFICATION.md`
**Status:** open. A note of 26 November calls the mechanisms "candidate remedies" whose effect is open. Untested.

| Id | Formula | Gaps |
|---|---|---|
| B1 key over a span (BS-1) | S_integrated(pi given [u,v]) = (1/Duration) x integral from u to v of rho(pi given t) dt. pi = key, rho = pitch-scape key value at time t | Needs a pitch-scape model. The average is clear |
| B2 spelling (BS-2) | keep P(F# given note) and P(Gb given note) | Notation only |
| B3 boundary score (BS-3) | BoundaryScore(i) = w_ioi x abs(IOI_i - IOI_{i+1}) / (IOI_i + IOI_{i+1}) + w_pitch x abs(pitch step_i) + w_pat x PAT_revised(i) | Weights and threshold MISSING. It is NOT the LBDM (4.17): it looks at one side only, does not multiply by the interval, does not scale pitch, has no rest term. INFERRED: with raw semitones a pitch leap will swamp the rest |
| B4 voice-exchange penalty (BS-4) | Words only: penalise root movement when bass and soprano exchange notes by step (10-8 or 6-6) | No formula, no number |
| B5 suspensions (BS-4) | Words only: movements 6-5, 4-3, 7-8 | No formula |
| B6 note graph edges (BS-5) | onset, temporal, bass | No weights, no building rule |

The file also lists 15 test excerpts (among them BWV 846, Chopin op.9 no.2, Schubert D.956, Mozart K.465, Bach BWV 903). The tests were never run.

**INFERRED advice:** replace A8 and B3 by 4.17 + 4.18 + 4.20. Replace A5 by the ornament rule of 4.2 (step to the next note and weak beat), which needs no separated voices. B4 has no published formula among the papers read for this part.

---

### 4.23 Wrong or incomplete summaries, in one list

| Folder file | Problem |
|---|---|
| AUDIT_REPORT_020 (Temperley and Sleator) | b7 and b9 written as 7 and 9; weak-beat preference reported as a filter |
| AUDIT_REPORT_033 (Harasim 2018) | three result rows mislabelled; a sequence baseline that does not exist; grammar variants that were not tested; test size of 13 not given |
| AUDIT_REPORT_036 (Granroth-Wilding 2012) | numbers right; does not use the held thesis with the full word list and the MIDI version |
| AUDIT_REPORT_038 (Illescas) | "shortest path" instead of highest sum; 2500 given too widely; swapped rows not noticed |
| AUDIT_REPORT_050 (Hamanaka) | misprint repeated; hand tuning reported, but not that it was done against the answers |
| AUDIT_REPORT_051 (Cambouropoulos) | PAT formula divides by zero; "100 % recall"; diatonic called semitone; "zero-parameter" LBDM |
| ROADMAP "winner" labels | already withdrawn by the folder's own notices |

Probable misprints in the papers themselves (INFERRED): Illescas Table 1 (passing and neighbour swapped); Hamanaka Eq.14 (tau_mid); McLeod and Steedman Eq.4 (weights reversed); Granroth-Wilding Algorithm 3 (loop indices).

### 4.24 Not read, or not checked

- Not held: the C program of Temperley and Sleator (would give the numbers of 4.2, 4.11, 4.14 and 4.20); the 38 rules of Illescas; the Granroth-Wilding corpus and parser code; the PDF of Cambouropoulos 2006. The PDF of the 2001 Temperley book IS held (`external_documents/epdf.pub_the-cognition-of-basic-musical-structures*.pdf`, PDF page = printed + 18).
- Held but not read for this part: PKSpell, Teodoru and Raphael 2007, Meredith and Wiggins 2005, Harasim 2019, Foscarin 2023, Marsden 2010 (text extract). No file named after the tree-distance papers (Pawlik and Augsten) was found. The 2014 Granroth-Wilding paper was only skimmed.
- Read as text only, page images not checked: the 2001 book; Granroth-Wilding 2012; the thesis apart from pp.66-67; ps13; Rohrmeier after p.43.
- I compared the audits only with the points listed. Other lines in them may also be wrong.

---

### Checked against the sources

The check was done by a second reader on the PDF pages (images where noted) and the named folder files. The numbered steps, table rows, "State" and result lines were compared, about 420 items.

**Checked and right**
- 4.1, 4.3, 4.5, 4.6, 4.10, 4.15, 4.16, 4.21, 4.22: against the P-T0, P-R0, L2-13 and P-G0 files, the bundle map, the roadmap, the joint engine proposal and the blind spots file.
- 4.2: order of the relations, rules, score parts, 48 roots, F# to Db, search (1997 pp.47-66; 1999 pp.12-21, 25; 2001 pp.147-163). Figure 5 was recomputed: all 48 totals match, best 21, and the tie is real. The weights are printed nowhere.
- 4.4: definitions, Tables 1 to 5, the swapped rows, context rules, results (all 7 page images).
- 4.7: rules 1 to 28 (pp.39-44, text). 4.9: all rules, parser, results (pp.153-157; pp.155-156 as images).
- 4.8: all rows of thesis Tables 3.1 and 3.2, the six rules, Algorithm 1, suggester, parser, MIDI formulas, the triangular exponent, beam values, Tables 5.1, 5.2 and 6.2, and Table 1 of the 2012 paper.
- 4.11: costs 1, 20, 20, 20, grey squares, errors in Table 4.1. 4.14: rules and results. 4.20: formula, penalties, results.
- 4.12: Equations 1 to 11 and Tables 1, 2 and 4 (pp.6-8 as images). The weights in Eq.4 are indeed printed in the wrong direction.
- 4.13: Equations 1 to 8, both constant lists, stage 2, octave step, all figures (text). 4.17: all formulas and Table 1 (p.2 as image).
- 4.18: DOL, T = F x L, a = 1, b = 2, c = 3, starts only, weighted average without weights, Diabelli result (text copy).
- 4.19: Equations 1 to 23 (pp.288-293 as images; the Japanese text read by extraction), 15 settings, start values, 0.77 and 0.79, tuning with the answers in view (p.294).
- "Not held" claims confirmed by search: Temperley and Sleator's C program, the 38 rules of Illescas, the Granroth-Wilding corpus and parser, the PDF of Cambouropoulos 2006.
- 4.23: the listed errors in AUDIT 020, 033, 036, 038, 050 and 051, except one (below).

**Corrected**

| Where | Before | After | Source |
|---|---|---|---|
| 4.4 step 2 (changes the algorithm) | leave out notes marked as ornaments | use all sounding notes; the marks only settle doubtful notes at the end | Illescas sec. 2.2 p.3, sec. 2.6 p.5 |
| 4.4 step 5 | no word on two functions of one chord | minus infinity between them; unexplained 0 edges | Fig. 3, p.6 |
| 4.4 step 1 | caption left out | passing tone may start on a weak beat, low confidence | Table 1, p.3 |
| 4.8 C3 (changes the algorithm) | space repeats every 4 columns and 3 rows | (x,y+3) and (x+4,y-1) | thesis Fig. 3.1, p.49 |
| 4.19 inputs (changes the algorithm) | eps = offset, eps^ = offset as written | eps = written offset, eps^ = played offset | Hamanaka pp.288, 293-294 |
| 4.13 result (changes the choice) | 99.44 % without stage 2 and with a later correction | 99.44 % is stage 1 alone; the correction gives 99.43 % | Meredith 2006 Tables 5, 6, pp.35-36 |
| 4.13 test | not said | best of three shifts by a diminished second was counted | pp.26-27 |
| 4.13 tuning | 2,500 pairs | on 24,000 notes, then 17 pairs on all | pp.28-29 |
| 4.12 time unit | not stated, INFERRED | microseconds, stated | p.5 |
| 4.12 step 4 | no limit on w | limit and order of work added | p.6 |
| 4.11 top voice | highest stream holds the top notes | one stream stays the top voice; hurt the fugues | 2001 p.110-111 |
| 4.2 beat finder | weights MISSING | note score printed; only the irregularity weight is missing | 2001 p.363 note 9 |
| 4.2 beat strength | even beats only | rule for uneven beats added | 2001 p.156 |
| 4.2, 4.23 on AUDIT 020 | Schumann success is an error | small overstatement; the paper says it can improve that piece | 1999 p.25 |
| 4.17 | weights by trial; caps set | origin not stated; caps are examples; one-note groups not allowed by default | p.2 |
| 4.18 | pp.255-261, 260-261 | pp.253-260, 258-260 | text copy |
| 4.19 step 5 | beat not defined | quarter note | p.291 |
| 4.9 | training on 394 songs; prior MISSING | on the 357 that parse; uniform prior, size MISSING | pp.156-157 |
| 4.24 | 2001 book as text only; tree-distance papers held | book PDF is held; no such paper found | `external_documents/` |

**Could not be checked**
- All numeric weights of Temperley's programs, the trained counts of Granroth-Wilding and Harasim, and the 38 rules with their confidence levels: not printed in what is held.
- The PAT formula on the page itself: only a text copy is held, which loses the raised signs. The exponent reading stays INFERRED.
- The 2014 Granroth-Wilding paper and the papers listed as unread in 4.24 were not compared.
