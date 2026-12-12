# Decision surface — the fourth cadence vocabulary at L3, DCML's (the L3 act owed by the ruling of 2026-12-11, 21:05), 2026-12-12

> **STATUS: DRAFT, NOT READY — NOT TO BE PUT TO THE USER AS IT STANDS.** A fresh reader's 18 findings are recorded
> word for word in `records/cowork/l3_dcml_vocabulary/surface_reader_findings_2026_12_12.md`, none yet worked in.
> Three, confirmed at the sources by the writing session, change question 1 and §2 (d): in DCML notation `I` is root
> position, so the paper's Table 3 puts every IAC on a root-position tonic; the paper's cadence labels were made without
> the harmonic labels and guided by melodic, contrapuntal and metric information too; and the reference (lines 255 to
> 257) calls `I/V`, a chord that is V in the local key, the preferred close of an authentic cadence, which meets R6.
> The text below is the draft as the reader checked it.
>
> **Drafted as: DECISION SURFACE, NOT YET RULED.** Cowork, 2026-12-12 (Stockholm), model `claude-opus-5-5`, the session
> started 10:07 on `records/cowork/progress.md` ("Next", item 1). It writes the act the rulings log's entry of
> 2026-12-11, 21:05 calls for: *"L3 is to declare a fourth cadence vocabulary, DCML's, its six types (PAC, IAC, HC, DC,
> EC, PC) written from the DCML reference as functions of L3-S16's features under rules R1 to R6 … The vocabulary's own
> table and wordings are not written by this ruling: they are a further L3 act, with its own surface, ruling and edit
> list."*
>
> **What is quoted, and at which object.** The L3 specification is `cowork_derived_specification_l3_2026_11_08.md` at
> blob `56c07cd70a…` (a *blob* is git's fingerprint of a file's exact content), the same on disk and at the latest
> commit `4ee2f51e8a`; the measurement-design specification is `cowork_derived_specification_measurement_design_2026_12_09.md`
> at blob `139906b4…`, likewise [checked: git object query]. The DCML sources are files of Academia's archive under
> `C:\s\ms-antigravity\academia_chat_2026-12-11\ch5-q2\sources\`, a folder not in that repository's git, so each is
> pinned by the first 16 hexadecimal digits of its SHA-256: the reference `q2-dcml-standards-7b85a06-reference.rst`
> (`e691e74d3f34b238`), the tutorial `q2-dcml-standards-7b85a06-first_phrase.rst` (`3e00498f4a6f693a`), and the paper
> Hentschel, Neuwirth and Rohrmeier 2021, *The Annotated Mozart Sonatas*, TISMIR 4(1), pp. 67 to 80,
> `q2-hentschel-neuwirth-rohrmeier-2021-annotated-mozart-sonatas.pdf` (`1ed99baa4739868a`) [checked: `sha256sum` on the
> staged copies].
>
> **The form.** Questions 1 and 2 change the algorithm as L3's specification defines it (what L3 publishes), so they get
> the full form: every alternative, weighed on the three grounds, a recommendation, and the question alone in a later
> turn, one per turn. Question 3 ratifies the wordings that carry the answers into the L3 file. Question 2 arises only
> if question 1 is answered A.
>
> **Labels**, only on claims that carry a decision: [checked] read at the object by this session; [relayed] taken from
> a record this session did not re-read at its own home; [reading] this session's inference, yours to overrule.

## 0. What is being decided, from the beginning

**The layers.** The analysis has layers. L2 decides the harmonic spans (stretches of one chord in one key), with each
span's key and chord. L3, above it, decides where phrases end. Where the last chords of a phrase complete a cadential
progression, L3 publishes a *cadential arrival*: the moment the final chord of the cadence begins (L3-S10, lines 480 to
486). At each arrival L3 publishes the cadence's *features*, the facts a cadence type is defined by (L3-S16, lines 667
to 675): among them the chords of the last spans with their bass (feature (2)), and the scale degree of the highest
sounding pitch at the arrival (feature (6)).

**Cadence types as views.** L3 does not pick one theory of cadences. It publishes the type of each cadence under each
*declared vocabulary*, each type a fixed function of the features (L3-S17, lines 715 to 721). Three are declared now:
Caplin's (as Sears states it), Aldwell, Schachter and Cadwallader's, and Illescas, Rizo and Iñesta's; their tables are
at lines 800 to 852. Six rules govern all of them (lines 777 to 799), in plain words:
- **R1.** Every type carries its vocabulary's name (*Caplin: perfect authentic*), because the theories use the same
  names for different things.
- **R2.** A cadence that fits none of a vocabulary's types is published as "none of this vocabulary's types".
- **R3.** Where the source read does not state a case, the type is "type not computable: the source read does not state
  this case". It is never filled in by analogy.
- **R4.** A type that needs the highest sounding pitch is not given in *view (i)* (below): there L3 publishes what the
  chords alone establish, and the melody-dependent type as not computable.
- **R5.** Types defined by what the music does instead of arriving (an evaded cadence) are not computable for now.
- **R6.** Degrees are read in the key of the arrival span, as L2 decides it.

**The two views.** Each vocabulary is published twice. *View (i)* reads the chords and their bass only. *View (ii)*
also reads the scale degree of the highest sounding pitch at the arrival. View (ii) is marked *not yet validated*, and
nothing may rest on it until a measurement establishes it (L3-S17's Status, line 741).

**Why a fourth vocabulary.** The measurement grades L3's cadences against human DCML annotations (DCML is a published
annotation standard; its annotators mark each cadence with one of six labels). It first pairs L3's arrivals with the
annotators' cadence labels by place (statement M-S48 of the measurement-design file). Then, over those pairs only, it
grades the type (M-S49). You ruled on 2026-12-11 at 21:05 that the type is compared by identity with a DCML vocabulary
declared at L3. Until that vocabulary is in the L3 file, only the place is graded and the types are counted beside the
pairs (M-S49 (e), lines 3719 to 3735).

## 1. What the DCML sources say

**The reference** (*Cadence labels*, lines 707 to 752) says that cadences are marked on the *ultima* (the final chord),
and gives the whole definition of the six types as one table (lines 717 to 731), quoted in full:

| Label | Cadence type | Usage |
|---|---|---|
| PAC | Perfect authentic cadence | Bass and upper voice closing on ^1 |
| IAC | Imperfect authentic cadence | Bass or upper voice not closing on ^1 |
| HC | Half cadence | Closing on V |
| DC | Deceptive cadence | Ultima not a tonic chord |
| EC | Evaded cadence | Cadential goal is cut off from the previous progression and groups forward |
| PC | Plagal cadence | Cadential ending with ^4--^1 in the bass |

Beside it: PC *"is accepted but should be used with caution"*, being debated for some repertoires (lines 733 to 737);
a suspended ultima is labeled at its completion (lines 739 to 741); and a cadence label is repeated at every repetition
of a cadential pattern (lines 745 to 752) [checked].

**The tutorial** of the same documentation version says the annotator marks *"a complete or attempted cadence"* (line
60), that *"many phrases end without a cadence"* (lines 26 to 27), and of PC: *"usually not applicable to 18th-c.
music"* (line 80). Its chord syntax says *"Uppercase numerals express a major third, lowercase numerals a minor third"*,
with inversions and sevenths written as figures after the numeral (`V6`, `V7`, `V65`; lines 94 to 152) [checked].

**The DCML corpus paper** (Hentschel, Neuwirth and Rohrmeier 2021), by the standard's own authors, on one DCML corpus:
the cadence typology *"is based on recent music theoretical work (e.g., Caplin, 2004; Neuwirth and Bergé, 2015)"*, is
*"tailored to the classical style"*, and *"we do not assume plagal and contrapuntal cadences to be genuine cadence
types"* (§3.3, p. 70). Its Table 3 (p. 75) lists the chords the annotators' cadences end on: PAC on I (453) or i (64);
IAC on I (62) or i (7); HC on V (392), V6 (3) or V7 (3); DC most often on vi, and also on `viio6/V`, VI, `V43/V`, a
German sixth and `vi(6)` [checked: the paper, read in the staged copy].

**What the sources leave open** [checked: the three files, at the lines given]:
1. Except for PC, every type is defined by the final chord alone. Nothing is said about the chord before it, not even
   for the *authentic* or *deceptive* types, and the reference never defines *authentic*.
2. Read word for word, the definitions overlap. IAC's words, *"Bass or upper voice not closing on ^1"*, fit every
   cadence that is not a PAC, a V or a vi included. DC's words, *"Ultima not a tonic chord"*, fit an ultima on V, which
   is HC's whole definition. PC's words fit a close on the tonic chord in root position (PAC's or IAC's words) and a
   close on another chord with scale degree 1 in the bass (DC's words).
3. *"V"* and *"tonic chord"* are not defined further. Neither is whether a chord on scale degree 5 with a minor third
   counts as V.

## 2. What follows from the rules and the sources, with no choice left

Each item below is a derivation or a reading, ratified together with question 3's wordings. None is put as a question,
because the rules already in force or the sources decide it (the decision-surface order, step 2,
`docs/rules/conventions.md` lines 311 to 316). You can overrule any of them.

- **(a) Where the type is computed.** At L3's published arrivals, as for the other three vocabularies. Whether a cadence
  is there at all is L3's decision (L3-S10) and is graded as the cadence's place (M-S48), not by any vocabulary. The
  tutorial's *"many phrases end without a cadence"* is therefore met by L3-S10, not by the DCML table. The statements
  read do not define when L3's span *"completes a cadential progression"* (M-S48 (a), lines 3640 to 3641). That is an
  open point of its own and is not decided here [checked; reading].
- **(b) The authentic types need a tonic chord at the arrival.** If IAC took its words alone, it would take every arrival
  that is not a PAC, and HC and DC would never be published. DC's own definition draws the line at the tonic chord, and
  the corpus paper's Table 3 has every PAC and IAC ending on I or i. So PAC and IAC apply only where the arrival is a
  tonic chord [reading, from the table as a whole].
- **(c) HC takes the arrival on V, and DC does not.** If DC took an arrival on V, HC would never be published. So DC is
  read as *"the ultima neither a tonic chord nor V"* [reading, from the table as a whole].
- **(d) A tonic chord** is a chord whose root is scale degree 1 in the arrival span's key (R6), with a major or a minor
  third, in any inversion, with or without a seventh. That IAC's bass can be other than scale degree 1 means an
  inverted tonic is a tonic chord [reading; the paper's Table 3: PAC and IAC on I and i].
- **(e) V** is a chord whose root is scale degree 5, with a major third, in any inversion, with or without a seventh
  [reading: the upper-case numeral means a major third in the tutorial's syntax; the paper's Table 3 has HC on V6 and
  V7]. **A chord on scale degree 5 with a minor third** is the case the sources leave open (§1 item 3), so its type is
  "type not computable: the source read does not state this case" (R3).
- **(f) An applied chord** is typed by its own root in the arrival span's key, as R6 says. So an ultima on V of V (root
  scale degree 2) is not V, and is a DC [reading; the paper's Table 3 lists `V43/V` and `viio6/V` among DC endings].
- **(g) "Upper voice"** is read as the highest sounding pitch at the arrival (feature (6)). L3 may read no other upper
  voice: it never names a voice *soprano* or *melody*, and never identifies a structural melody (the rulings beside
  L3-S16, lines 702 and 704) [checked]. So PAC, and the half of IAC that rests on the upper voice, live in view (ii) and
  carry *not yet validated*.
- **(h) "In the bass"** is the bass of L2's chord (feature (2)), the same bass view (i) reads [reading].
- **(i) View (i).** A tonic chord at the arrival with a bass other than scale degree 1 is *DCML: IAC* in both views,
  because the bass alone settles it. A tonic chord with scale degree 1 in the bass is published in view (i) as *DCML:
  authentic, bass on 1̂*, with PAC and IAC not computable, because view (i) does not read the highest sounding pitch
  (R4).
- **(j) EC** is not computable until OQ-L3-5 (R5), as Caplin's evaded cadence already is.
- **(k) A suspended ultima.** The type is read from the arrival span as L2 decides it, with the suspension assigned to
  that span (L2-S14). The type does not change; where the label stands is the place's matter (M-S48 (e)).

## 3. Question 1 — what the authentic and deceptive types require of the chord before the arrival

**The case.** At an arrival L3 has published, the final chord is a tonic chord, but the chord before it is not a
dominant: say vii°7 → I, or ii6 → I where the bass does not move from scale degree 4. Or the final chord is vi after
something other than a dominant. The DCML reference's words type these by the final chord alone (PAC or IAC; DC).
The names *authentic* and *deceptive* suggest a dominant before the arrival, as in Caplin's theory, but the reference
does not say so.

**Algorithm:** yes, as L3's specification defines it. It decides which type L3 publishes under the DCML vocabulary.
The measurement side is unaffected beyond reading what L3 publishes.

**A. The final chord decides (the reference's words as they stand).** At a published arrival, the DCML type is read off
the arrival's chord, its bass and the highest sounding pitch, and, for PC alone, the bass of the chord before.
- *Towards the objective (#4).* The type exists to grade L3's typing against DCML annotators' labels, over the cadences
  both sides placed (M-S49 (a)). At such a pair the annotator has already judged a cadence to be there, and has chosen
  among the six by the reference's table. A reproduces that step from the same facts, so a type disagreement means L3's
  chord, bass or highest pitch differs from the annotator's. The type is a published view; nothing in the analysis
  reads it back, so no option changes the inference itself [reading].
- *Towards the principles.* #1 and R3: A uses only what the reference states. #6: whether a cadence is there stays one
  decision, L3-S10's. R1 is what keeps A apart from the other vocabularies: where Caplin's vocabulary types V6 → I as
  none, *DCML: PAC* can stand beside it, and the difference is one of theory, published as such [checked: Caplin's
  table, lines 809 to 820].
- *Meta level:* acts on the analysis (what L3 publishes).
- *Against A.* DCML's annotators may in practice call a cadence authentic only after a dominant, which the table does
  not say. Under A, L3 would then type a cadence PAC or IAC where the annotator either wrote nothing (counted under the
  place, M-S48) or wrote another label (a type disagreement). How often the second happens is not known [reading].

**B. A dominant before the arrival, otherwise "none".** PAC, IAC and DC also need a dominant (root on scale degree 5) as
the chord before the arrival; a cadence that fits by its final chord but not by the chord before is "none of this
vocabulary's types" (R2).
- *Towards the objective.* On a pair where the annotator wrote PAC or IAC over a final chord that matches, B publishes
  none whenever L3's chord before is not a dominant, which counts as a disagreement (M-S49 (d)) though the final chord
  agrees. B adds a second test of "is this a cadence" inside one vocabulary, beside L3-S10's own [reading].
- *Towards the principles.* #1 and R3: the condition is not in the reference. Its only ground is the corpus paper's
  *"based on … Caplin, 2004"*, which does not say which of Caplin's conditions the labels keep. The reference itself
  departs from Caplin on IAC: its *"Bass … not closing on ^1"* admits an inverted tonic, which Caplin's root-position
  rule excludes (lines 806 to 816). So the link cannot be taken whole, and taking only a part of it is the filling by
  analogy R3 forbids [checked; reading]. #6: a second cadence test.
- *Meta level:* acts on the analysis.

**C. A dominant before the arrival, otherwise not computable.** As B, but the cases that fail the condition are "type
not computable: the source read does not state this case" (R3).
- *Towards the objective.* As B: a decline at a matched pair counts as a disagreement on the headline share
  (M-S49 (d)).
- *Towards the principles.* C treats the names *authentic* and *deceptive* as a statement of a condition, then declines
  the cases the condition leaves out. But the reference states a type for each of those cases by its final chord, so R3
  (*"where the source read does not state a case"*) does not reach them [reading].
- *Meta level:* acts on the analysis.

**Recommendation: A.** Towards the objective: it reproduces the step the annotator takes on a cadence both sides placed,
and leaves "is there a cadence" to the one place that decides it. Towards the principles: it rests on the reference's
words only (#1, R3) and keeps one cadence test (#6). Meta level: the same for all three. If the paper's Caplin link is
later found to bind the labels, that is a finding against A to be measured, not assumed (the rule of 2026-10-07).

## 4. Question 2 — which type a cadence takes when PC's words and another type's both fit (asked only if question 1 is A)

**The case.** Under A, every cadence that fits PC (scale degree 4 in the bass, then scale degree 1) also fits another
type's words: PAC or IAC if the final chord is a tonic chord, DC if it is not (say IV → vi6). If the other type always
won, PC would never be published, so PC must win at least somewhere [reading, as §2 (b) and (c)].

**Algorithm:** yes, as L3's specification defines it.

**A. PC takes every cadence its words fit**, over PAC, IAC and DC.
- *Towards the objective.* Differs from B only where the final chord is not a tonic chord over a bass moving from scale
  degree 4 to 1. Such cadences are rare, as far as can be told without counting [reading, not counted].
- *Towards the principles.* Lets the bass rule override three of the reference's definitions: PAC's, IAC's, and DC's
  *"Ultima not a tonic chord"* (#1).
- *Meta level:* acts on the analysis.

**B. PC takes a cadence on the tonic chord only**, over PAC and IAC; a cadence on any other chord stays DC.
- *Towards the objective.* As A, apart from those rare cases.
- *Towards the principles.* Overrides only what must be overridden for PC to be published at all (PAC's and IAC's
  words), and keeps DC's definition, a statement about the final chord, without exception apart from §2 (c) (#1). It
  also gives PC its usual sense, a close on the tonic.
- *Meta level:* acts on the analysis.

**C. PC takes a cadence on another chord only**; PAC and IAC keep the tonic chord. PC would then never name a close on
the tonic, which is the one case the reference's caution note and the paper discuss. Listed for completeness.

**D. Not computable wherever two types' words fit** (R3 read as covering the overlap). Every PC case is such an overlap,
so PC would never be published. This empties a type the ruling of 21:05 declares, so it is excluded by §2's own
derivation, not offered as a choice.

**Recommendation: B.** Towards the objective: the same as A to within a rare case. Towards the principles: it departs
least from the reference's words (#1). Meta level: the same.

## 5. Question 3 — the wordings that carry the answers into the L3 file

Written for the recommended answers (question 1 A, question 2 B). If you rule otherwise, they are rewritten and put to
you again. Documentation and algorithm, separated as you asked on 2026-10-07: **the algorithm change** is the table in
(2), one more cadence-type view published at every arrival, in both views. **Documentation only** is the sentence in
(1) and its provenance. Nothing else in L3 changes: no unit, feature, rule R1 to R6, existing vocabulary or mass. No
vocabulary becomes principal (L3-S17 unchanged on that point).

**(1) L3-S17's statement, lines 718 to 721.** The sentence *"**Three cadence vocabularies are declared: Caplin's
typology, as Sears states it; that of Aldwell, Schachter and Cadwallader, *Harmony and Voice Leading* (2011); and that
of Illescas, Rizo and Iñesta (2007, Table 4). Every type of each is computed from L3-S16's features under rules R1 to
R6. The rules and each vocabulary's definitions stand beside this statement.**"* becomes:

> **Four cadence vocabularies are declared: Caplin's typology, as Sears states it; that of Aldwell, Schachter and
> Cadwallader, *Harmony and Voice Leading* (2011); that of Illescas, Rizo and Iñesta (2007, Table 4); and that of the
> DCML annotation standard, as its reference states it (documentation version 2.3.0). Every type of each is computed
> from L3-S16's features under rules R1 to R6. The rules and each vocabulary's definitions stand beside this
> statement.**

with the former wording kept after it in the file's *(was: …)* form, and the provenance of this ruling.

**(2) A new block beside L3-S17, after the third vocabulary's table (after line 852):**

> **4. The DCML annotation standard, as its reference states it** (documentation version 2.3.0, documentation commit
> `7b85a06b…`, *Cadence labels*; the reference, lines 707 to 752). Its types are defined by the chord at the arrival
> and, for PC alone, by the bass of the last two chords; nothing else is required of the chord before the arrival. A
> *tonic chord* is a chord whose root is 1̂, with a major or a minor third, in any inversion, with or without a seventh;
> *V* is a chord whose root is 5̂, with a major third, in any inversion, with or without a seventh. Degrees are read
> under R6, so an applied chord is typed by its own root. *"Upper voice"* is read as the highest sounding pitch at the
> arrival (L3-S16, feature (6)), and *"in the bass"* as the bass of the chord (feature (2)).
>
> | Type | The arrival | The bass of the last two chords | Top degree (view (ii)) |
> |---|---|---|---|
> | DCML: PC | a tonic chord | 4̂ → 1̂ | — |
> | DCML: PAC | a tonic chord, other than PC | arrival 1̂ | 1̂ |
> | DCML: IAC | a tonic chord, other than PC | arrival other than 1̂ | — |
> | DCML: IAC | the same | arrival 1̂ | other than 1̂ |
> | DCML: HC | V | — | — |
> | DCML: DC | neither a tonic chord nor a chord whose root is 5̂ | — | — |
> | DCML: EC | not computable (R5) | — | — |
>
> An arrival whose root is 5̂ with a minor third is *type not computable: the source read does not state this case*
> (R3). Under view (i), a tonic chord with 1̂ in the bass, not reached from 4̂ in the bass, is published as *DCML:
> authentic, bass on 1̂*, with PAC and IAC not computable (R4); an IAC with a bass other than 1̂ is published in both
> views. These types cover every chord at an arrival, so *none of this vocabulary's types* (R2) does not occur. That
> PAC and IAC need a tonic chord, and that HC takes V away from DC, are read from the table as a whole; that nothing is
> required of the chord before the arrival, and that PC takes a close on the tonic from PAC and IAC, are the rulings of
> <date, time> (questions 1 and 2 of `ratification_surfaces/cowork_l3_dcml_cadence_vocabulary_surface_2026_12_12.md`).

## 6. What this act does not decide, and what it changes elsewhere

- **Not decided:** when a span *"completes a cadential progression"* (L3-S10; M-S48 (a)), an open point shared by all
  four vocabularies; OQ-L3-2's two carried candidates; OQ-L3-5 (the evaded cadence); establishing view (ii).
- **The measurement-design file, documentation only, in the same edit list:** M-S49 (e)'s status (*"way 3 until it is
  applied"*) becomes *applied*; M-S49 (c) gains the sentence that DCML's split of PAC from IAC needs view (ii) only where
  the arrival's bass is 1̂.
- **A consequence for the measurement, found while writing, not decided here:** M-S48 (a) publishes the count of
  arrivals that *"every declared vocabulary types as none of this vocabulary's types"* (lines 3638 to 3639). Under the
  table above DCML never types an arrival as none, so once it is declared that count is zero by construction and stops
  saying anything. Whether to count over the other three vocabularies instead is a rule of the measurement, put to you
  separately after this ruling, with its own wording.
- **The standing file's section 3** gains the ruling, as a staleness fix after the edit list is applied.

## 7. Check record

Checked by one fresh reader on 2026-12-12; its findings, word for word, with what the writing session verified, are in
`records/cowork/l3_dcml_vocabulary/surface_reader_findings_2026_12_12.md`. None is yet worked into the text above.
