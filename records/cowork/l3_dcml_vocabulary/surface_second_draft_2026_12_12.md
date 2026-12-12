# Decision surface — the fourth cadence vocabulary at L3, DCML's (the L3 act owed by the ruling of 2026-12-11, 21:05), 2026-12-12

> **STATUS: SECOND DRAFT, NOT READY — NOT TO BE PUT TO THE USER AS IT STANDS.** Reworked from the first fresh reader's
> 18 findings, then checked by a second fresh reader, whose 21 findings are recorded word for word in
> `records/cowork/l3_dcml_vocabulary/surface_second_reader_findings_2026_12_12.md`, none yet worked in. Among those
> confirmed: §2 (e) misstates the other vocabularies' half cadences (Illescas's need the chord before); §1 item 1's
> [checked] claim misses the reference's examples of cadences after a dominant; §0 glosses *pairs matched by place*
> wrongly (a pair needs an arrival and a label); the edit list misses L3 line 801, OQ-L3-2's answer and M-S49 (e)'s
> *"No declared vocabulary is DCML's"*. The paper's p. 67 and p. 77 statements (not yet verified) may return §2 (d)
> and (e) to questions. The text below is the draft as the second reader checked it.
>
> The first draft is kept unchanged at
> `records/cowork/l3_dcml_vocabulary/surface_first_draft_2026_12_12.md`; the first reader's findings, word for word,
> are in `records/cowork/l3_dcml_vocabulary/surface_reader_findings_2026_12_12.md`. What the rework did with each finding
> is in §6.
>
> **Written by:** Cowork, 2026-12-12 (Stockholm), model `claude-opus-5-5`, the session started 15:52 on
> `records/cowork/progress.md` ("Next", item 1). The act is the one the rulings log's entry of 2026-12-11, 21:05 calls
> for: *"L3 is to declare a fourth cadence vocabulary, DCML's, its six types (PAC, IAC, HC, DC, EC, PC) written from
> the DCML reference as functions of L3-S16's features under rules R1 to R6 … The vocabulary's own table and wordings
> are not written by this ruling: they are a further L3 act, with its own surface, ruling and edit list."*
>
> **What is quoted, and at which object.** The L3 specification `cowork_derived_specification_l3_2026_11_08.md` at
> blob `56c07cd70a…` (a *blob* is git's fingerprint of a file's exact content); the measurement-design specification
> `cowork_derived_specification_measurement_design_2026_12_09.md` at blob `139906b4…`; the L2 specification
> `cowork_derived_specification_l2_2026_10_10.md` as it stands at commit `4ee2f51e8a`, the latest commit; the rulings
> log `records/cowork/rulings/cowork_rulings_log.md` at blob `3d63a247…`. The first two and the log were hashed on disk
> and match those blobs [checked: `git hash-object`]. The DCML sources are files of Academia's archive under
> `C:\s\ms-antigravity\academia_chat_2026-12-11\ch5-q2\sources\`, a folder outside git, each pinned by the first 16
> hexadecimal digits of its SHA-256 [checked: `sha256sum` on the staged copies]: the reference
> `q2-dcml-standards-7b85a06-reference.rst` (`e691e74d3f34b238`, read whole), the tutorial
> `q2-dcml-standards-7b85a06-first_phrase.rst` (`3e00498f4a6f693a`, read whole), the corpus README
> `q2-mozart_piano_sonatas-v1.0-cadences-README.md` (`40b9a9dacfc88c83`, read whole), and the paper Hentschel, Neuwirth
> and Rohrmeier 2021, *The Annotated Mozart Sonatas*, TISMIR 4(1), pp. 67 to 80,
> `q2-hentschel-neuwirth-rohrmeier-2021-annotated-mozart-sonatas.pdf` (`1ed99baa4739868a`), read at §3.3 (p. 70) and
> §5.2.1 with Table 3 (p. 75) in text extracted with `pdftotext -layout`, the page numbers read off each page's running
> head. The reference and the tutorial carry no version number; `7b85a06` is the abbreviated documentation commit their
> file names give.
>
> **The form.** One question changes the algorithm as L3's specification defines it and leaves a real choice
> (question 1): every alternative, weighed on the three grounds, a recommendation, the question alone in a later turn.
> Question 2 ratifies the wordings that carry everything into the L3 file. Everything else is derived in §2, with the
> reasoning shown, for you to ratify with question 2 or overrule.
>
> **Labels**, only on claims that carry a decision: [checked] read at the object by this session; [relayed] taken from
> a record this session did not re-read at its own home; [reading] this session's inference, yours to overrule.

## 0. What is being decided, from the beginning

**The layers.** The analysis is built in layers. L2 decides the *harmonic spans*: stretches of music with one chord in
one key. For each span it publishes the key and the chord, the chord in four fields: its *degree* (the scale step of
its root in the span's key, with any alteration, such as ♭VI), its *quality* (major, minor, diminished, augmented, and
the seventh-chord and augmented-sixth qualities), its *figure* (which chord member is in the bass), and its *applied
target* (for an applied chord such as V/V, the degree it is applied to) [checked: the L2 specification, line 56].
L3, above L2, decides where phrases end. Where the last chords of a phrase complete a cadential progression, L3
publishes a *cadential arrival*: the moment the final chord of the cadence begins (statement L3-S10 of the L3 file,
lines 480 to 486). At each arrival L3 publishes the cadence's *features*, the facts a cadence type is defined by
(L3-S16, lines 667 to 675): among them the chords of the last spans, with their bass (feature (2)), and the scale
degree of the highest sounding pitch at the arrival (feature (6)).

**Cadence types as views.** L3 does not pick one theory of cadences. It publishes the type of each cadence under each
*declared vocabulary*, each type a fixed function of the features (L3-S17, lines 715 to 721). Three vocabularies are
declared now: Caplin's (as Sears states it), Aldwell, Schachter and Cadwallader's, and Illescas, Rizo and Iñesta's.
Their tables are at lines 800 to 852. Six rules govern all of them (lines 777 to 799), in plain words:
- **R1.** Every type carries its vocabulary's name (*Caplin: perfect authentic*), because the theories use the same
  names for different things.
- **R2.** A cadence that fits none of a vocabulary's types is published as "none of this vocabulary's types".
- **R3.** Where the source read does not state a case, the type is "type not computable: the source read does not
  state this case". It is never filled in by analogy.
- **R4.** A type that needs the highest sounding pitch is not given in *view (i)* (below). There L3 publishes what the
  chords alone establish, and marks the type that needs the melody as not computable.
- **R5.** Types defined by what the music does instead of arriving, such as an evaded cadence, are not computable
  until open question OQ-L3-5 of the L3 file is answered (the evaded cadence; L3-S16's premise, lines 692 to 695).
- **R6.** Degrees are read in the key of the arrival span, as L2 decides it. In R6's own example, a tonicized IV that
  L2 does not read as a new key is IV.

Beside these, L3-S18 (lines 856 to 872): at a phrase end where no type of a vocabulary applies, that vocabulary's
cadence field reads *no cadence*, which is distinct from *type not computable*. Rule R2's "none of this vocabulary's
types" is this same answer (R2 says so, citing de Clercq's "NC").

**The two views.** Each vocabulary is published twice. *View (i)* reads the chords and their bass only. *View (ii)*
also reads the scale degree of the highest sounding pitch at the arrival. View (ii) is marked *not yet validated*, and
nothing may rest on it until a measurement establishes it (L3-S17's Status, line 741).

**Why a fourth vocabulary.** The measurement grades L3's cadences against human annotations made under DCML's
published annotation standard, whose annotators mark each cadence with one of six labels. Statement M-S48 of the
measurement-design file (lines 3631 to 3688) first pairs L3's arrivals with the annotators' cadence labels by place.
Statement M-S49 (lines 3690 to 3767) then grades the type over those pairs only. You ruled on 2026-12-11 at 21:05 that
the type is compared, label for label, with a DCML vocabulary declared at L3. Until that vocabulary is in the L3 file,
only the place is graded and the types are published beside the pairs as counts (M-S49 (e), lines 3719 to 3751; the
interim rule is its third way, line 3744).

**Two rules of the grading that this surface leans on** [checked: M-S49 (a) and (d), lines 3693 to 3718; the rulings
log, 2026-12-11, 21:08, which ratified (d)'s reading]:
- The type is graded only over pairs matched by place, that is, only where an annotator wrote a cadence label.
- At such a pair, a type L3 declines (*type not computable*) counts as a disagreement in the headline *type share*, and
  so does *none of this vocabulary's types*, a type no DCML label has. Beside the headline, a second share is published
  over the pairs where a type was computed, with the count of declines.

## 1. What the DCML sources say

**The reference** (read whole). Its cadence section (lines 707 to 752) says cadences are marked on the *ultima*, the
final chord, and gives the six types as one table (lines 717 to 731), quoted in full:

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
of a cadential pattern (lines 745 to 752). Elsewhere in the reference [checked: the file read whole]:
- A bare numeral is a triad *"in root position"* (lines 366 to 368); inversions are written as figures (`V6`, `IV64`,
  `V65`). So in DCML's notation `I` means a root-position tonic triad, and `I6` its first inversion.
- *"`I/V` has exactly the same meaning as `V` and, at the end of an authentic cadence should … be the preferred
  solution"* (lines 255 to 257), for a passage that tonicizes V without changing the local key. So the reference
  writes the close of an authentic cadence in V on a chord that is V in the local key. Fleeting tonicizations are to
  be written with applied chords, not with a change of key (lines 226 to 233).
- A chord tone that is missing and not implied is written with `-`: *"pronounced empty fifths `I(-3)`, unclear third
  quality `I(-3)-i(-3)`"* (lines 60 and 662 to 666). A chord without its third is still written with its numeral.
- The word *authentic* occurs outside the table only at line 256, and the reference nowhere says what an authentic
  cadence requires of the chord before the ultima.

**The tutorial** of the same documentation commit: the annotator marks *"a complete or attempted cadence"*, *"Every
time you spot"* one (line 60); *"many phrases end without a cadence"* (lines 26 to 27); of PC, *"usually not applicable
to 18th-c. music"* (line 80). Its chord syntax: *"Uppercase numerals express a major third, lowercase numerals a minor
third"*, and its triad table writes root position with no figure (lines 94 to 115) [checked].

**The corpus paper** (Hentschel, Neuwirth and Rohrmeier 2021), on one DCML corpus, Mozart's piano sonatas, which is one
of the 28 corpora the measurement holds [relayed: Academia's corpus check, `q2-derived-corpus-checks.txt`, lines 2 and
52]. Its §3.3 (p. 70): the cadence labels *"were prepared by the second author independently of, and without
considering, the harmonic annotations"*; harmonic analysis *"was but one component"*, with *"melodic, contrapuntal, and
(hyper)metric information"*; the typology *"is based on recent music theoretical work (e.g., Caplin, 2004; Neuwirth and
Bergé, 2015), operating with five labels"*; authentic and half cadences are the two main types, and deceptive and
evaded cadences are *"strategies for avoiding cadential closure"*; the typology is *"tailored to the classical style"*,
and *"we do not assume plagal and contrapuntal cadences to be genuine cadence types"*. Its §5.2.1 and Table 3 (p. 75)
list the chord labels standing at each cadence label: PAC on `I` (453) or `i` (64); IAC on `I` (62) or `i` (7); HC on
`V` (392), `V6` (3) or `V7` (3); DC on `vi` (25), `viio6/V` (5), `VI` (4), `V43/V` (2), `Ger6` (1) and `vi (6)` (1); EC
on seventeen different chords, among them `I` (32), `I6` (22), `i` (4) and `i6` (2) [checked: the paper]. Read in DCML's
notation, every PAC and IAC of this corpus ends on a root-position tonic, and 24 evaded cadences end on an inverted
one.

**The corpus README** (lines 5 and 14): a cadence label marks the end of the cadence, at the resolution where the final
chord carries a suspension; the five labels are PAC, IAC, HC, DC and EC. It gives no further definition [checked].

**The held corpora** [relayed: Academia's corpus check, lines 1 to 13, not re-run]: 9,662 cadence labels in 28
corpora, PC among them 86 times.

**What the sources leave open** [checked: the four files, read as stated above]:
1. The reference's table classifies cadences the annotator has already judged to be there (*"Every time you spot a
   complete or attempted cadence"*). It does not say what makes a cadence, and says nothing about the chord before the
   ultima, except PC's bass.
2. Read word for word, the definitions overlap. IAC's words fit every close that is not a PAC, one on V or vi
   included. DC's words, *"Ultima not a tonic chord"*, fit a close on V, which is HC's whole definition. PC's words fit
   a close on a tonic chord with 1̂ in the bass (where PAC's or IAC's words also fit) and a close on another chord with
   1̂ in the bass (where DC's words also fit).
3. *"V"* and *"tonic chord"* are not defined further. Whether a chord whose root is 5̂ with a minor third, or with no
   third, counts as V is not said.

## 2. What follows with no real choice left

Each item is a derivation or a reading, ratified together with question 2's wordings. None is put as a question,
because the rules in force or the sources decide it, or because the one alternative is outweighed on every ground
(the decision-surface order, step 2, `docs/rules/conventions.md` lines 311 to 316). Items (d) and (e) were questions in
the first draft; the weighing that settles them is set out in full, so you can overrule it.

- **(a) Where the type is computed.** At L3's published arrivals, as for the other three vocabularies. Whether a phrase
  end has an arrival at all is L3's decision (L3-S10), and a phrase end without one reads *no cadence* under every
  vocabulary (L3-S18). That is how L3 meets the tutorial's *"many phrases end without a cadence"*. The statements read
  do not define when a span *"completes a cadential progression"* (L3-S10; M-S48 (a), lines 3640 to 3641): an open
  point of its own, shared by all four vocabularies, not decided here [checked; reading].
- **(b) The authentic types need a tonic chord at the arrival.** If IAC took its words alone, it would take every
  arrival that is not a PAC, and HC and DC would never be published. DC's definition draws the line at the tonic chord.
  The corpus paper's Table 3 agrees: every PAC and IAC of its corpus ends on I or i [reading, from the table as a
  whole; the paper checked].
- **(c) HC takes the arrival on V, and DC does not.** If DC took an arrival on V, HC would never be published. So DC is
  read as *"the ultima neither a tonic chord nor V"*. Table 3 agrees: no DC of its corpus ends on V [reading, from the
  table as a whole; the paper checked].
- **(d) An inverted tonic at the arrival is IAC, as the reference's words say.** A tonic chord with its bass on 3̂ or 5̂
  is a close whose bass is *"not closing on ^1"*.
  *The alternative weighed:* Caplin's rule that an authentic cadence ends on a root-position tonic, with an inverted
  tonic typed *type not computable* (it may be an evaded cadence, which R5 leaves not computable, or no cadence). For
  it: the corpus paper bases its typology on Caplin 2004; its corpus has no IAC on an inverted tonic and labels 24
  closes on one as evaded; and Sears states Caplin's authentic cadence with the tonic in root position (L3 file, lines
  728 to 730 and 811 to 812).
  *Why it does not remain a choice.* Towards the objective: the type is graded only where an annotator wrote a label,
  and a decline there is a disagreement in the headline share (§0). Where the annotator wrote IAC on an inverted tonic,
  the words agree and the alternative disagrees; where the annotator wrote anything else (the Mozart corpus's EC), both
  disagree. So the alternative never raises the headline share. What it does is move those disagreements from *wrong
  type* to *not computable*, and raise the second share by leaving them out of it. That gain, keeping a difference
  between theories apart from an error of the analysis, is had without changing L3, by a count in the measurement
  (§5) [reading, from M-S49 (a) and (d)]. Towards the principles: the ruling of 21:05 writes the types *"from the DCML
  reference"*, and R3 makes a type not computable only where the source does not state the case. The reference states
  this one. The paper says *"based on … (e.g., Caplin, 2004; …)"* without saying which of Caplin's conditions its
  labels keep, so taking this condition and not others is the filling by analogy R3 forbids (#1, #18). Meta level: the
  same for both; it acts on the analysis (what L3 publishes).
- **(e) Nothing is required of the chord before the arrival, except PC's bass.** At a published arrival the DCML type
  is read off the arrival's chord, its bass and the highest sounding pitch, and for PC alone the bass of the chord
  before.
  *The alternatives weighed:* PAC, IAC and DC also need a dominant (a chord whose root is 5̂) before the arrival; a
  cadence that fails this is either "none of this vocabulary's types" (R2), or "type not computable" (R3). For them:
  the paper's Caplin basis, and its description of deceptive cadences as avoiding a closure, which presupposes a
  cadence aimed at a tonic. The other three vocabularies do require the chord before for their authentic and deceptive
  types, because their sources state it (lines 809 to 848); their half cadences are read off the arrival alone.
  *Why they do not remain a choice.* Towards the objective: at a pair where the annotator wrote a label, "none" is
  always a disagreement, and so is "not computable" in the headline share; the words give a typed answer that agrees
  wherever the annotator's label fits the final chord (a `vii°7 → I` the annotator heard as authentic, say). So both
  alternatives can only lower the headline share. The one thing "none" would add is on the place side: M-S48 (a)
  counts arrivals that every declared vocabulary types as none (lines 3638 to 3640), and under the words DCML never
  does, so that count becomes zero. That is a rule of the measurement, put to you separately (§5). Towards the
  principles: the reference's table types what the annotator has judged to be a cadence; L3's counterpart of that
  judgment is the arrival L3-S10 publishes, the same for every vocabulary. The condition is not in the reference, and
  the paper's *"based on … (e.g., Caplin, 2004)"* does not state it, so either alternative fills it by analogy (R3).
  "Not computable" would also misapply R3, which reaches cases the source does not state; the reference states a type
  for each final chord. Meta level: the same for all three [reading, from M-S49 (a) and (d)].
- **(f) A tonic chord** is a chord whose degree is 1̂, unaltered, in the arrival span's key (R6), of any quality, in any
  inversion, with or without a seventh. The table names no quality, and Table 3 has PAC and IAC on both I and i. A
  chord on 1̂ without its third, which L2 does not publish now but may once its named power-chord increment is
  specified (L2 file, line 292), is a tonic chord too: the reference writes it with the tonic numeral, `I(-3)` [reading;
  the reference, lines 60 and 665].
- **(g) V** is a chord whose degree is 5̂, unaltered, with a major third (major, augmented, or a seventh chord on those
  triads), in any inversion [reading: the upper-case numeral means a major third in the tutorial's syntax; Table 3 has
  HC on `V6` and `V7`]. **Any other chord whose degree is 5̂, unaltered** (a minor third, as v, or no third) is the case
  the sources leave open (§1 item 3): its type is "type not computable: the source read does not state this case" (R3)
  [reading: the reference writes an unclear third as `I(-3)-i(-3)`, leaving the case to the annotator].
- **(h) An applied chord** is typed by its own degree in the arrival span's key (R6). So an arrival on V of V (degree 2̂)
  is not V, and is a DC. Table 3 lists `V43/V` and `viio6/V` among DC endings [reading; the paper checked].
- **(i) The reference's `I/V`.** Under R6, the close the reference calls the end of an authentic cadence in V, written
  `I/V`, is read in the span's key. Where L2 hears that passage as a tonicization of V without a change of key, as the
  reference asks its annotators to write it, the arrival is V, and L3 types it *DCML: HC* where the annotator wrote PAC
  or IAC. R6 is a rule you ratified for every vocabulary, and the ruling of 21:05 writes the types under R1 to R6, so
  this is a consequence, not a choice here. It is a known source of type disagreement, and a count of it in the
  measurement is put to you separately (§5) [reading].
- **(j) "Upper voice"** is read as the highest sounding pitch at the arrival (feature (6)). L3 may read no other upper
  voice: it never names a voice *soprano* or *melody*, and never identifies a structural melody (the rulings beside
  L3-S16, lines 702 and 704) [checked]. So PAC, and the half of IAC that rests on the upper voice, live in view (ii)
  and carry *not yet validated*.
- **(k) "In the bass"** is the bass of L2's chord (feature (2)), the same bass view (i) reads [reading].
- **(l) View (i).** A tonic chord at the arrival with a bass other than 1̂ is *DCML: IAC* in both views, because the
  bass alone settles it. A tonic chord with 1̂ in the bass is published in view (i) as *DCML: authentic, bass on 1̂*,
  with PAC and IAC not computable, because view (i) does not read the highest sounding pitch (R4).
- **(m) EC** is not computable until OQ-L3-5 (R5), as Caplin's evaded cadence already is. That R5 reaches DCML's EC
  is a reading, as M-S49 (e) already labels it (line 3734): the reference defines EC by grouping forward, which no
  feature of L3-S16 holds [reading].
- **(n) A suspended ultima.** The type is read from the arrival span as L2 decides it, with the suspension assigned to
  that span (L2's statement L2-S14, as L3-S10's defense relays it, lines 492 to 493: L2 leaves elaborations as
  assignments to the span they decorate). The type does not change;
  where the label stands is the place's matter (M-S48 (e)).
- **(o) Every arrival gets a type.** With (b) to (h), every chord L2 can publish at an arrival is a tonic chord, V, a
  chord on 5̂ left open, or another chord, so the DCML vocabulary never publishes "none of this vocabulary's types"
  [reading, from L2's four fields, L2 file line 56]. This is the case L3-S18's own premise names: a tradition under
  which *no cadence* never applies at an arrival, *"which is that vocabulary's own view"* (lines 867 to 869).

## 3. Question 1 — which type a cadence takes when PC's words and another type's both fit

**The case.** PC is *"Cadential ending with ^4--^1 in the bass"*. Every such close also fits another type's words: PAC
or IAC if the arrival is a tonic chord (IV → I, iv → i, ii6 → I); DC if it is not (IV → vi6, with 1̂ in the bass as the
third of vi). The reference does not say which wins. The sources say how PC is used: *"accepted but should be used with
caution"*, debated by repertoire (the reference, lines 733 to 737); *"usually not applicable to 18th-c. music"* (the
tutorial, line 80); not a genuine type in the corpus paper's typology, whose corpus has no PC label. In the held
corpora PC stands 86 times among 9,662 labels [relayed]. How often annotators wrote PAC or IAC on a close with 4̂ → 1̂
in the bass onto a tonic chord is not known.

**Algorithm:** yes, as L3's specification defines it: it decides which DCML type L3 publishes at such an arrival. The
measurement side is unaffected beyond reading what L3 publishes.

**A. PC takes every close its words fit**, over PAC, IAC and DC.
- *Towards the objective (#4).* At a matched pair on such a close, agrees wherever the annotator wrote PC and disagrees
  wherever the annotator wrote PAC, IAC or DC. Differs from B only on closes onto a chord that is not a tonic chord, of
  which no count is known [reading].
- *Towards the principles.* Overrides three of the reference's definitions on the overlap: PAC's, IAC's, and DC's
  *"Ultima not a tonic chord"* (#1).
- *Meta level:* acts on the analysis.

**B. PC takes a close onto a tonic chord**, over PAC and IAC; a close onto another chord keeps the type its final chord
gives (DC, or HC, or not computable, by §2).
- *Towards the objective.* As A on closes onto a tonic chord: agrees where the annotator wrote PC, disagrees where the
  annotator wrote PAC or IAC. Given the sources' account of PC as rare and repertoire-bound, the second may be the
  larger set; no count says so [reading].
- *Towards the principles.* Overrides only what must be overridden for PC to be published at all (PAC's and IAC's words
  on the overlap), keeps DC's definition whole, and gives PC its usual sense, a close on the tonic (#1).
- *Meta level:* acts on the analysis.

**C. PC takes a close onto another chord only**; PAC and IAC keep every close onto a tonic chord.
- *Towards the objective.* At a matched pair on a close onto a tonic chord, agrees where the annotator wrote PAC or IAC
  and disagrees where the annotator wrote PC. On a close onto another chord, the reverse of B. No count is known of
  either [reading].
- *Towards the principles.* Keeps PAC's and IAC's words whole and overrides DC's on the overlap. PC would then name
  only closes such as IV → vi6, never a close on the tonic, which is the one case the reference's caution note and the
  tutorial discuss (#1).
- *Meta level:* acts on the analysis.

**D. Not computable wherever PC's words and another type's both fit** (R3 read as covering a case where the source
states two types and not which governs).
- *Towards the objective.* Every matched pair on such a close is a disagreement in the headline share, whatever the
  annotator wrote. PC is never published.
- *Towards the principles.* The most literal use of R3, but it leaves a type the ruling of 21:05 declares with no case
  at all, as R5 leaves EC; for EC that follows from what L3 cannot read, for PC it would follow from this choice alone.
- *Meta level:* acts on the analysis.

**E. PC is never published**: every close keeps the type its final chord gives (PAC or IAC on a tonic chord; DC, HC or
not computable otherwise).
- *Towards the objective.* At a matched pair, agrees wherever the annotator wrote the final chord's type, disagrees
  wherever the annotator wrote PC (at most 86 labels in the held corpora [relayed]). If annotators mostly write PAC or
  IAC on these closes, as the sources' account of PC suggests, E gives the highest share of the five [reading].
- *Towards the principles.* Keeps PAC's, IAC's and DC's words whole and drops PC's: a declared type left empty by
  choice, as in D. It also takes the sources' account of how PC is used as a rule of the vocabulary, which the
  reference states only as advice to annotators (*"use with caution"*).
- *Meta level:* acts on the analysis.

**F. Count first**: before choosing, count in the held corpora how annotators labeled closes with 4̂ → 1̂ in the bass
(onto a tonic chord, and onto another chord), from their own harmony labels; then choose among A to E (#5).
- *Towards the objective.* Would show which of B, C and E agrees most with the annotators.
- *Towards the principles.* Choosing the vocabulary's rule by counting the very labels it is then graded against is a
  fit to the evaluation data: #20 requires a held-out part declared before any fit, and every corpus that writes
  cadence labels is graded, so the count would need a split of the corpora declared first. It also needs a counting
  tool established under #19 before its figure carries load, and a Claude Code run.
- *Meta level:* acts on a measurement tool first, then on the analysis.

**Recommendation: B.** Towards the objective: B and E differ only on closes onto a tonic chord with 4̂ → 1̂ in the bass,
and which agrees more with the annotators is not known; the measurement can show it without choosing the rule from the
graded labels (a count beside the type share, §5), and if E proves the better, that is a finding to reopen this by,
under the rule of 2026-10-07. Towards the principles: B publishes every type the ruling declares, in its stated sense,
and overrides only what must be overridden for PC to exist (#1); C keeps PC alive only outside its usual sense; D and E
empty a declared type; A overrides more than B; F fits the rule to the evaluation data (#20). Meta level: the same for
A to E.

## 4. Question 2 — the wordings that carry the answers into the L3 file

Written for §2 as it stands and question 1 answered B. If you rule otherwise, they are rewritten and put to you again.

**What is algorithm and what is documentation** (as you asked on 2026-10-07). *The algorithm change* is the table and
the definitions in (2): L3 publishes one more cadence-type view at every arrival, in both views. *Documentation only* is
the sentence in (1) and the provenance lines. Nothing else in L3 changes: no unit L3 publishes, no feature, no rule R1
to R6, no existing vocabulary, and not the weights (*masses*) L3 gives its rival readings. No vocabulary becomes
principal (L3-S17 unchanged on that point).

**(1) L3-S17's statement, lines 718 to 721.** The sentence *"**Three cadence vocabularies are declared: Caplin's
typology, as Sears states it; that of Aldwell, Schachter and Cadwallader, *Harmony and Voice Leading* (2011); and that
of Illescas, Rizo and Iñesta (2007, Table 4). Every type of each is computed from L3-S16's features under rules R1 to
R6. The rules and each vocabulary's definitions stand beside this statement.**"* becomes:

> **Four cadence vocabularies are declared: Caplin's typology, as Sears states it; that of Aldwell, Schachter and
> Cadwallader, *Harmony and Voice Leading* (2011); that of Illescas, Rizo and Iñesta (2007, Table 4); and that of the
> DCML annotation standard, as its reference states it. Every type of each is computed from L3-S16's features under
> rules R1 to R6. The rules and each vocabulary's definitions stand beside this statement.**

with the former wording kept after it in the file's *(was: …)* form, and the provenance of this ruling.

**(2) A new block beside L3-S17, after the third vocabulary's table (after line 852):**

> **4. The DCML annotation standard, as its reference states it** (the reference's *Cadence labels*, lines 707 to 752,
> at documentation commit `7b85a06`; the tutorial *The first phrase*, lines 60 and 80, at the same commit). Its types
> are read off the chord at the arrival and, for PC alone, the bass of the last two chords; nothing else is required of
> the chord before the arrival, since the reference's table types what its annotator has judged to be a cadence, and
> L3-S10's arrival is that judgment here [reading]. A *tonic chord* is a chord whose degree is 1̂, unaltered, of any quality, in
> any inversion, with or without a seventh, or without its third [reading: the table names no quality; the reference
> writes a missing third as `I(-3)`]. *V* is a chord whose degree is 5̂, unaltered, with a major third, in any
> inversion, with or without a seventh [reading: an upper-case numeral means a major third in the standard's syntax].
> Degrees are read under R6, so an applied chord is typed by its own degree. *"Upper voice"* is read as the highest
> sounding pitch at the arrival (L3-S16, feature (6)), as L3 reads no other [reading, from the rulings beside L3-S16],
> and *"in the bass"* as the bass of the chord (feature (2)) [reading].
>
> | Type | The arrival | The bass of the last two chords | Top degree (view (ii)) |
> |---|---|---|---|
> | DCML: PC | a tonic chord | 4̂ → 1̂ | — |
> | DCML: PAC | a tonic chord, other than PC | arrival 1̂ | 1̂ |
> | DCML: IAC | a tonic chord, other than PC | arrival other than 1̂ | — |
> | DCML: IAC | the same | arrival 1̂ | other than 1̂ |
> | DCML: HC | V | — | — |
> | DCML: DC | neither a tonic chord nor a chord whose degree is 5̂ | — | — |
> | DCML: EC | not computable (R5) | — | — |
>
> An arrival whose degree is 5̂, unaltered, and that is not V (a minor third, or no third) is *type not computable: the
> source read does not state this case* (R3). Under view (i), a tonic chord with 1̂ in the bass, not reached from 4̂ in the bass, is published
> as *DCML: authentic, bass on 1̂*, with PAC and IAC not computable (R4); an IAC with a bass other than 1̂ is published in
> both views. Every chord L2 publishes falls under one row or under the sentence above, so *none of this vocabulary's
> types* (R2) does not occur at an arrival [reading, from L2's four fields]. That PAC and IAC need a tonic chord, and
> that HC takes V away from DC, are read from the table as a whole [reading]; that an inverted tonic is IAC, and that
> nothing is required of the chord before the arrival, are read from the reference's words, which state no further
> condition, and are ratified with this block; that PC
> takes a close onto a tonic chord from PAC and IAC is the ruling of <date, time> (question 1 of
> `ratification_surfaces/cowork_l3_dcml_cadence_vocabulary_surface_2026_12_12.md`).

## 5. What this act does not decide, and what it changes elsewhere

- **Not decided:** when a span *"completes a cadential progression"* (L3-S10; M-S48 (a)), an open point shared by all
  four vocabularies; the two further vocabularies the L3 file carries as candidates without declaring them, de
  Clercq's and the Kostka and Payne convention (OQ-L3-2's answer, L3 file lines 1659 to 1661 [relayed: M-S49 (e), line
  3731]); OQ-L3-5 (the evaded cadence); establishing view (ii).
- **The measurement-design file, documentation only, in the same edit list:** M-S49 (e)'s status (*"way 1, with way 3
  until it is applied"*) becomes *applied*; M-S49 (c) gains the sentence that DCML's split of PAC from IAC needs view
  (ii) only where the arrival's bass is 1̂.
- **Rules of the measurement this act makes owed, put to you separately after this ruling, each with its own wording
  (they change what the measurement publishes, so they are not documentation):**
  1. M-S48 (a) publishes the count of arrivals that *"every declared vocabulary types as none of this vocabulary's
     types"* (lines 3638 to 3639). Under §2 (o) DCML never does, so that count is zero by construction once DCML is
     declared. The question is whether to count over the other three vocabularies instead.
  2. Counts beside the type share that keep differences between theories apart from errors of the analysis: the
     matched pairs whose arrival is an inverted tonic, by DCML label (§2 (d)); those whose DCML ultima is written as an
     applied chord, such as `I/V` (§2 (i)); and those with 4̂ → 1̂ in the bass, by DCML label (question 1).
- **The standing file** `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, its §3 (*"The algorithm, as
  currently decided"*), gains the ruling once the edit list is applied, as a fix of a status line the record has
  overtaken.

## 6. Check record

- **First fresh reader** (2026-12-12): 18 findings, in
  `records/cowork/l3_dcml_vocabulary/surface_reader_findings_2026_12_12.md`. This rework verified all of them at the
  sources [checked]. What it did with each: 1, the root-position reading of `I`, taken into §1 and §2 (d); (d) weighed in
  full and found not to remain a choice. 2, the paper's §3.3: the first draft's premise (the annotator types by the
  table from the same facts) is dropped, the paper quoted in §1, and §2 (e)'s case rests on the grading rules instead.
  3, *"only ground"*: removed; the other grounds are in §2 (e). 4, the reference outside its cadence section: read
  whole, `I/V` in §2 (i), `I(-3)` in §2 (f) and (g). 5, a chord with no third: the current L2 publishes none (its
  qualities, L2 line 56; the power chord a later increment, line 292), and §2 (f), (g) and (o) now cover it. The reader's
  citation of `V(-3)` at the reference's line 60 does not stand (that line writes `I(-3)`), but the syntax admits it.
  6, the `ii6 → I` example: dropped (its bass moves 4̂ → 1̂, which is question 1's case). 7, *"a second cadence test"*:
  dropped; it holds for the other vocabularies' authentic and deceptive types, not their half cadences (lines 809 to
  848), and §2 (e) says so. 8, C and D of the PC question: weighed in full (question 1, C and D, and E added). 9, count
  first: weighed (question 1, F); for §2 (d) and (e) a count cannot change the ranking, since the alternatives can only
  lower the headline share at matched pairs. 10, a chord whose root is 5̂ over 1̂ after 4̂: B now keeps *the type its
  final chord gives*. 11, *"defined by the final chord alone"*: replaced by §1 item 1's wording. 12, L3-S18: cited in §0,
  §2 (a) and (o). 13, the readings: labeled in §2 and in the block. 14, the version number and the eighth digit:
  removed. 15, M-S49 (e)'s line range: corrected. 16, *"by the standard's own authors"*: removed. 17, the README: read,
  in §1. 18, the terms: explained at first use (*mass*, the third way, OQ-L3-5, L2-S14, the standing file's §3,
  OQ-L3-2's candidates); *"no option changes the inference itself"*: removed.
- **Second fresh reader** (2026-12-12): 21 findings, in
  `records/cowork/l3_dcml_vocabulary/surface_second_reader_findings_2026_12_12.md`, with what was verified and the
  writing session's errors classed. None is yet worked into the text above.
