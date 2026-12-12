# Decision surface — the fourth cadence vocabulary at L3, DCML's (the L3 act owed by the ruling of 2026-12-11, 21:05), 2026-12-12

> **STATUS: THIRD DRAFT, NOT READY — NOT TO BE PUT TO THE USER AS IT STANDS.** Checked by a third fresh reader, whose
> 16 findings are recorded word for word in
> `records/cowork/l3_dcml_vocabulary/surface_third_reader_findings_2026_12_12.md`, none yet worked in. Among those
> confirmed: a declared DCML vocabulary also becomes section-boundary evidence through L3-S23 (ii), an algorithm
> consequence §4 does not name; the edit list misses four sites; OQ-L3-5 is answered and is not about the evaded
> cadence; (o) misreads L3-S18's premise. That file's §2 judges it likely that §2 (d), (e) and (i) are real choices.
> The text below is the draft as the third reader checked it.
> Reworked from the second fresh reader's 21 findings (word for word in
> `records/cowork/l3_dcml_vocabulary/surface_second_reader_findings_2026_12_12.md`). What the rework did with each is in
> §6. The second draft is kept unchanged at `records/cowork/l3_dcml_vocabulary/surface_second_draft_2026_12_12.md`
> (the second reader's line numbers are lines of that file); the first draft at
> `records/cowork/l3_dcml_vocabulary/surface_first_draft_2026_12_12.md`; the first reader's findings at
> `records/cowork/l3_dcml_vocabulary/surface_reader_findings_2026_12_12.md`.
>
> **Written by:** Cowork, 2026-12-12 (Stockholm), model `claude-opus-5-5`; the first and second drafts by the session
> started 15:52, this draft by the session started 16:15, both on `records/cowork/progress.md` ("Next", item 1). The act
> is the one the rulings log's entry of 2026-12-11, 21:05 calls for: *"L3 is to declare a fourth cadence vocabulary,
> DCML's, its six types (PAC, IAC, HC, DC, EC, PC) written from the DCML reference as functions of L3-S16's features
> under rules R1 to R6 … The vocabulary's own table and wordings are not written by this ruling: they are a further L3
> act, with its own surface, ruling and edit list."*
>
> **What is quoted, and at which object.** The L3 specification `cowork_derived_specification_l3_2026_11_08.md` at
> blob `56c07cd70a…` (a *blob* is git's fingerprint of a file's exact content); the measurement-design specification
> `cowork_derived_specification_measurement_design_2026_12_09.md` at blob `139906b4…`; the L2 specification
> `cowork_derived_specification_l2_2026_10_10.md` at blob `508b4e0d…`, the blob it has at commit `4ee2f51e8a`, the
> latest commit; the rulings log `records/cowork/rulings/cowork_rulings_log.md` at blob `3d63a247…`;
> `docs/rules/conventions.md` at blob `f6981483…`. All five were hashed on disk by this session and match [checked:
> `git hash-object`, `git rev-parse`]. The DCML sources are files of the external research archive under
> `C:\s\ms-antigravity\academia_chat_2026-12-11\ch5-q2\sources\`, a folder outside git. *Academia* is the name the
> records give the external research assistant that gathered them. Each is pinned by the first 16 hexadecimal digits of
> its SHA-256: the reference `q2-dcml-standards-7b85a06-reference.rst` (`e691e74d3f34b238`), the tutorial
> `q2-dcml-standards-7b85a06-first_phrase.rst` (`3e00498f4a6f693a`), the corpus README
> `q2-mozart_piano_sonatas-v1.0-cadences-README.md` (`40b9a9dacfc88c83`), Academia's corpus check
> `q2-derived-corpus-checks.txt`, and the paper Hentschel, Neuwirth and Rohrmeier 2021, *The Annotated Mozart Sonatas:
> Score, Harmony, and Cadence*, in *Transactions of the International Society for Music Information Retrieval* 4(1),
> pp. 67 to 80, `q2-hentschel-neuwirth-rohrmeier-2021-annotated-mozart-sonatas.pdf` (`1ed99baa4739868a`, re-hashed by
> this session). The paper is read in text extracted with `pdftotext -layout` (version 24.02.0), each page number read
> off its running head; the line numbers given for it are lines of that text.
>
> **DCML** is the Digital and Cognitive Musicology Lab, whose published annotation standard (the *reference*, with a
> *tutorial*) the measured corpora are written in. The reference and the tutorial carry no version number; `7b85a06` is
> the abbreviated documentation commit their file names give.
>
> **The form.** One question changes the algorithm as L3's specification defines it and leaves a real choice
> (question 1): every alternative, weighed on the three grounds, a recommendation, the question alone in a later turn.
> Question 2 ratifies the wordings that carry everything into the L3 file and the measurement-design file. Everything
> else is derived in §2, with the reasoning shown, for you to ratify with question 2 or overrule.
>
> **Labels**, only on claims that carry a decision: [checked] read at the object by this session; [relayed] taken from
> a record this session did not re-read at its own home; [reading] this session's inference, yours to overrule.
>
> **Principles cited by number** (`CLAUDE.md`): #1, build only on established fact and theory; #4, the long-term goal of
> maximum-precision inference; #5, investigate when facts may be scarce; #7, keep each method in the layer it belongs
> to; #12, no information loss; #18, no design may rest on a checkable but unchecked causal claim; #19, a measurement
> tool, corpus, gate or recorded figure is trusted only once positively established; #20, no value is graded on data
> that helped fit it.

## 0. What is being decided, from the beginning

**The layers.** The analysis is built in layers. L2 decides the *harmonic spans*: stretches of music with one chord in
one key. For each span it publishes the key and the chord, the chord in four fields: its *degree* (the scale step of
its root in the span's key, with any alteration, such as ♭VI), its *quality* (major, minor, diminished, augmented, and
the seventh-chord and augmented-sixth qualities), its *figure* (which chord member is in the bass), and its *applied
target* (for an applied chord such as V/V, the degree it is applied to). The degree is always the degree of the chord's
own root: V/V in C major has degree 2̂ and applied target V [checked: the L2 specification, line 56]. L3, above L2,
decides where phrases end. Where the last chords of a phrase complete a cadential progression, L3 publishes a
*cadential arrival*: the moment the final chord of the cadence begins (statement L3-S10 of the L3 file, lines 480 to
486). At each arrival L3 publishes the cadence's *features*, the facts a cadence type is defined by (L3-S16, lines 667
to 675): among them the chords of the last spans, with their bass (feature (2)), and the scale degree of the highest
sounding pitch at the arrival (feature (6)).

**Cadence types as views.** L3 does not pick one theory of cadences. It publishes the type of each cadence under each
*declared vocabulary*, each type a fixed function of the features (L3-S17, lines 715 to 721). Three vocabularies are
declared now: Caplin's (as Sears states it), Aldwell, Schachter and Cadwallader's, and Illescas, Rizo and Iñesta's.
Their tables are at lines 800 to 852. Six rules govern all of them (lines 777 to 799), in plain words:
- **R1.** Every type carries its vocabulary's name (*Caplin: perfect authentic*), because the theories use the same
  names for different things.
- **R2.** A cadence that fits none of a vocabulary's types is published as "none of this vocabulary's types". R2's own
  ground is that de Clercq's "NC" (no cadence) is this answer under another name.
- **R3.** Where the source read does not state a case, the type is "type not computable: the source read does not
  state this case". It is never filled in by analogy.
- **R4.** A type that needs the highest sounding pitch is not given in *view (i)* (below). There L3 publishes what the
  chords alone establish, and marks the type that needs the melody as not computable.
- **R5.** Types defined by what the music does instead of arriving, such as an evaded cadence, are not computable
  until open question OQ-L3-5 of the L3 file is answered (the evaded cadence; L3-S16's premise, lines 692 to 695).
- **R6.** Degrees are read in the key of the arrival span, as L2 decides it. In R6's own example, a tonicized IV that
  L2 does not read as a new key is IV.

Beside these, L3-S18 (lines 856 to 872): at a phrase end where no type of a vocabulary applies, that vocabulary's
cadence field reads *no cadence*, which is distinct from *type not computable*. L3-S18 cites the same "NC" of de
Clercq's, so R2's answer and L3-S18's *no cadence* are linked through it.

**The two views.** Each vocabulary is published twice. *View (i)* reads the chords and their bass only. *View (ii)*
also reads the scale degree of the highest sounding pitch at the arrival. View (ii) is marked *not yet validated*, and
nothing may rest on it until a measurement establishes it (L3-S17's Status, line 741).

**Why a fourth vocabulary.** The measurement grades L3's cadences against human annotations written under DCML's
standard. Its reference gives six cadence labels in one table (PAC, IAC, HC, DC, EC, PC); its tutorial tells the
annotator to use *"one of these five cadence labels"* and then lists the same six, PC among them (§1). The held
corpora also write four suffixed half cadences (`HC.SIM`, `HC.CON`, `HC.PHR`, `HC.TEN`, 205 labels), which the
measurement reads as HC and counts apart (M-S49 (b), lines 3699 to 3701). Statement M-S48 of the measurement-design
file (lines 3631 to 3688) first pairs L3's arrivals with the annotators' cadence labels by place: a *matched pair* is
an L3 arrival and an annotator's label that stand within the tolerance of each other. Statement M-S49 (lines 3690 to
3767) then grades the type over those pairs only. You ruled on 2026-12-11 at 21:05 that the type is compared, label for
label, with a DCML vocabulary declared at L3. Until that vocabulary is in the L3 file, only the place is graded and the
types are published beside the pairs as counts (M-S49 (e), lines 3719 to 3751; this interim rule is its third way, line
3744).

**Two rules of the grading that this surface leans on** [checked: M-S49 (a) and (d), lines 3693 to 3718; the rulings
log, 2026-12-11, 21:08, which ratified (d)'s reading]:
- The type is graded only over matched pairs. An arrival with no label near it, and a label with no arrival near it,
  are graded by M-S48 as misses of place, and never reach the type.
- At a matched pair, a type L3 declines (*type not computable*) counts as a disagreement in the headline *type share*,
  and so does *none of this vocabulary's types*, which no DCML label is. Beside the headline, a second share is
  published over the matched pairs where a type was computed, with the count of declines.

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
of a cadential pattern (lines 745 to 752). Elsewhere in the reference [checked: at the lines named]:
- Its chord syntax: *"Upper case = major triad, lower case = minor triad"* (line 41). Its triad and seventh-chord tables
  (lines 391 to 440) write every chord with the numeral of its root: upper case for a major or augmented triad and for
  the dominant-seventh, augmented-minor-seventh, major-seventh and augmented-major-seventh chords; lower case for the
  others. A bare numeral is a triad *"in root position"* (lines 366 to 368); inversions are written as figures (`V6`,
  `IV64`, `V65`). So in DCML's notation `I` means a root-position tonic triad, and `I6` its first inversion.
- A chord tone that is missing and not implied is written with `-`: *"pronounced empty fifths `I(-3)`, unclear third
  quality `I(-3)-i(-3)`"* (lines 60 and 662 to 666). A chord without its third keeps its upper-case numeral.
- A dominant seventh chord on another degree, followed by its tonic, *"should be annotated as a secondary dominant
  instead"* (lines 452 to 456): an applied chord is not written with the numeral of its root.
- *"`I/V` has exactly the same meaning as `V` and, at the end of an authentic cadence should … be the preferred
  solution"* (lines 255 to 257; the source doubles *"should"*), for a passage that tonicizes V without changing the
  local key. Fleeting tonicizations are written with applied chords, not with a change of key (lines 226 to 233).
- The reference gives cadences with a dominant before the tonic as examples: a cadential movement that *"reads as
  `V7 - i`"* (lines 229 to 231); *"`… viio7/V V7 i` designates a cadence"* (line 329); a *cadenza doppia*, *"`V7 V(64)
  V(4) V` followed by `I` or `i`"* (lines 630 to 631). None is stated as a requirement; the word *authentic* occurs
  outside the table only at line 256.

**The tutorial** of the same documentation commit: the annotator marks *"a complete or attempted cadence"*, *"Every
time you spot"* one, *"with one of these five cadence labels"* (line 60), and its table then lists six, PC last;
*"many phrases end without a cadence"* (lines 26 to 27); of PC, *"usually not applicable to 18th-c. music"* (line 80).
Its chord syntax: *"Uppercase numerals express a major third, lowercase numerals a minor third"* (line 96), and its
triad table writes root position with no figure (lines 94 to 115) [checked].

**The corpus paper** (Hentschel, Neuwirth and Rohrmeier 2021), on one DCML corpus, Mozart's piano sonatas, which is one
of the 28 corpora the measurement holds [relayed: Academia's corpus check, lines 2 and 52] [checked: the paper, at the
pages named]:
- p. 67 (text lines 50 to 54): the chord and phrase labels *"follow the DCML harmonic annotation standard"*, *"whereas
  the cadence labels are based on the typology and definitions by Caplin (2004) and Rohrmeier and Neuwirth (2015)"*.
- p. 70, §3.3 (lines 232 to 254): the cadence labels *"were prepared by the second author independently of, and without
  considering, the harmonic annotations"*; harmonic analysis *"was but one component"*, with *"melodic, contrapuntal,
  and (hyper)metric information"*; the typology *"is based on recent music theoretical work (e.g., Caplin, 2004;
  Neuwirth and Bergé, 2015), operating with five labels"*; authentic and half cadences are the two main types, and
  deceptive and evaded cadences *"strategies for avoiding cadential closure"*; the typology is *"tailored to the
  classical style"* and *"we do not assume plagal and contrapuntal cadences to be genuine cadence types"*; for more
  detail the reader is sent to *"the README file"*.
- p. 75, §5.2.1 and Table 3 (lines 640 to 685): the chord labels standing at each cadence label: PAC on `I` (453) or
  `i` (64); IAC on `I` (62) or `i` (7); HC on `V` (392), `V6` (3) or `V7` (3); DC on `vi` (25), `viio6/V` (5), `VI`
  (4), `V43/V` (2), `Ger6` (1) and `vi (6)` (1); EC on seventeen different chords, among them `I` (32), `I6` (22), `i`
  (4) and `i6` (2). The text reads the table so: authentic cadences *"invariably end on tonic chords"*, half cadences
  on dominant chords, deceptive cadences *"on chords that have scale degree 6 as a bass note"*, and *"46.9% of ECs
  resemble authentic cadences in that they end on a root-position tonic"*; the share of first-inversion tonic endings
  among evaded cadences is *"largely in keeping with prior theoretical expectations"*. Read in DCML's notation, every
  PAC and IAC of the paper's corpus ends on a root-position tonic, and 24 evaded cadences end on an inverted one.
- p. 77 (lines 783 to 795): the cadence typology *"depends on many more criteria than those explained above … including
  voice-leading, (hyper)meter, and form"*; annotators *"trained in the outlined 'Caplinian' tradition likely apply these
  criteria implicitly"*, and such criteria are *"difficult to define or enumerate … beforehand"*.

Table 3 describes the paper's version of the corpus. Academia's corpus check counts, in the corpus's repository at a
later commit (`main@5337257`, its line 82), 528 PAC and 82 EC where Table 3 has 517 and 81 [checked: the check's line
82]; whether that commit is the version the measurement holds is not established here.

**The corpus README** (lines 5 and 14): a cadence label marks the end of the cadence, at the resolution where the final
chord carries a suspension; the five labels are PAC, IAC, HC, DC and EC. It gives no further definition [checked].
Whether it is *"the README file"* the paper points to is not established: it is the README of the corpus's cadences
folder, and it holds none of the typology detail the paper sends the reader there for.

**The held corpora** [relayed: Academia's corpus check, lines 1 to 13, not re-run]: 9,662 cadence labels in 28
corpora, PC among them 86 times, the four suffixed half cadences 205 times.

**What the sources leave open** [checked: the files, read as stated above]:
1. The reference's table classifies cadences the annotator has already judged to be there (*"Every time you spot a
   complete or attempted cadence"*). It does not say what makes a cadence. Of the chord before the ultima it states
   nothing as a requirement, except PC's bass; its examples of cadences all have a dominant there.
2. Read word for word, the definitions overlap. IAC's words fit every close that is not a PAC, one on V or vi
   included. DC's words, *"Ultima not a tonic chord"*, fit a close on V, which is HC's whole definition. PC's words fit
   a close on a tonic chord with 1̂ in the bass (where PAC's or IAC's words also fit) and a close on another chord with
   1̂ in the bass (where DC's words also fit). The reference's own `I/V` sentence calls a close on V the end of an
   authentic cadence, while HC is *"Closing on V"*.
3. *"Tonic chord"* is not defined further. *"V"* is a numeral of the standard's syntax, upper case.
4. The reference and the paper do not describe one typology: the reference keeps PC, the paper does not count plagal
   cadences as genuine, and its typology is based on Caplin's, whose authentic cadence needs root-position dominant and
   tonic (L3 file, lines 728 to 730), while the reference's IAC words take any close whose bass is not on 1̂.

## 2. What follows with no real choice left

Each item is a derivation or a reading, ratified together with question 2's wordings. None is put as a question,
because the rules in force or the sources decide it (the decision-surface order, steps 1 and 2,
`docs/rules/conventions.md` lines 308 to 316). Where an alternative was weighed, the weighing is set out in full, so you
can overrule it.

**A dependency every item below shares.** The DCML vocabulary types what L3 publishes as an arrival. L3-S10 publishes
an arrival only where a span *"completes a cadential progression"*, and the statements read do not define when it does
(L3-S10; M-S48 (a), lines 3640 to 3641) [checked]. That point is shared by all four vocabularies and is not decided
here. Its weight is greater for DCML than for the other three: they require a stated chord before the arrival for most
of their types, and where the chords do not fit they answer "none of this vocabulary's types" or "type not computable",
while the DCML vocabulary written below gives a type at every arrival (item (o)). If L3-S10's criterion proves permissive, a phrase ending on ii with an arrival
there is typed *DCML: DC* [reading].

- **(a) Where the type is computed.** At L3's published arrivals, as for the other three vocabularies. A phrase end
  without an arrival reads *no cadence* under every vocabulary (L3-S18). That is how L3 meets the tutorial's *"many
  phrases end without a cadence"* [reading].
- **(b) The authentic types need a tonic chord at the arrival.** If IAC took its words alone, it would take every
  arrival that is not a PAC, and HC and DC would never be published. DC's definition draws the line at the tonic chord.
  The corpus paper agrees: authentic cadences *"invariably end on tonic chords"* (p. 75) [reading, from the table as a
  whole; the paper checked].
- **(c) HC takes the arrival on V, and DC does not.** If DC took an arrival on V, HC would never be published. So DC is
  read as *"the ultima neither a tonic chord nor V"*. Table 3 agrees: no DC of its corpus ends on V [reading, from the
  table as a whole; the paper checked].
- **(d) An inverted tonic at the arrival is IAC, as the reference's words say.** A tonic chord with its bass on 3̂ or 5̂
  is a close whose bass is *"not closing on ^1"*.
  *The alternative weighed:* Caplin's rule that an authentic cadence ends on a root-position tonic, an inverted tonic
  being typed *type not computable* (it may be an evaded cadence, which R5 leaves not computable, or no cadence).
  *The case for it, in full:* the corpus paper states that its cadence labels *"are based on the typology and
  definitions by Caplin (2004) and Rohrmeier and Neuwirth (2015)"* (p. 67); it describes evaded cadences that *"resemble
  authentic cadences in that they end on a root-position tonic"* (p. 75), so it takes the root-position tonic as the
  authentic ending; its corpus has no IAC on an inverted tonic and labels 24 closes on one as evaded; it says its
  annotators, trained in the *"Caplinian"* tradition, apply further criteria implicitly (p. 77); and Sears states
  Caplin's authentic cadence with the tonic in root position (L3 file, lines 728 to 730 and 811 to 812). Towards the
  objective, it serves the reason the ruling of 21:05 gives for declaring a DCML vocabulary at all, keeping differences
  between theories apart from errors of the analysis (measurement-design lines 3748 to 3750), and does so inside what L3
  publishes. It raises the second share, the one over the matched pairs where a type was computed, by taking those
  pairs out of it.
  *Why it does not remain a choice.* Towards the objective (#4, through M-S49 (a) and (d)): the alternative never
  raises the headline type share. Where the annotator wrote IAC on an inverted tonic, the words agree and the
  alternative disagrees; where the annotator wrote anything else (the paper's EC), both disagree. Its gain on the second
  share is information the measurement can publish without changing L3: the count of matched pairs whose arrival is an
  inverted tonic, by DCML label, from which the second share without them follows (§5, item 2). That count is not yet
  ruled; it is put to you separately, and if you decline it, the gain is not had and this item should be reopened.
  Towards the principles (#1, #18; R3; the ruling of 21:05): the ruling writes the types *"from the DCML reference"*,
  and R3 makes a type not computable only where the source read does not state the case. The reference states this
  case, in IAC's words. The paper is a description of one of the 28 corpora, written about a typology that is not the
  reference's (§1, item 4 of what the sources leave open); taking its Caplin condition into a vocabulary the ruling
  writes from the reference would replace the ruling's source with another. If the paper is the better account of how
  the annotators of all the corpora label, that is a reason to suspect the words disagree with them, and under your
  ruling of 2026-10-07 (the ultimate objective outranks a design rule, acting through measured evidence;
  `docs/rules/conventions.md` lines 327 to 334) the count above is how it is measured and the item reopened.
  Meta level: the same for both; each acts on the analysis (what L3 publishes) [reading].
- **(e) Nothing is required of the chord before the arrival, except PC's bass.** At a published arrival the DCML type
  is read off the arrival's chord, its bass and the highest sounding pitch, and for PC alone the bass of the chord
  before.
  *The alternatives weighed:* PAC, IAC and DC also need a dominant (a chord whose root is 5̂) before the arrival; a
  cadence that fails this is either "none of this vocabulary's types" (R2), or "type not computable" (R3).
  *The case for them, in full:* the paper's Caplin basis (p. 67), its description of deceptive and evaded cadences as
  avoiding a closure (p. 70), which presupposes a cadence aimed at a tonic, and its statement that the typology rests on
  further criteria, voice-leading among them (p. 77); the reference's examples of cadences, which all have a dominant
  before the tonic (§1); and the other three vocabularies, which all read the chord before for some types: Caplin's for
  his authentic and deceptive types (his half cadence and dominant arrival are read off the arrival alone, lines 811 to
  815), Aldwell, Schachter and Cadwallader's for every type but the half cadence (lines 826 to 831, the Phrygian half
  cadence being IV6 → V), and Illescas's for every type (line 838: *"Read on the penultimate chord's and the arrival's
  degrees"*, lines 843 to 848). "Type not computable" would also raise the second share, by taking those pairs out of
  it; "none" would feed M-S48 (a)'s count of arrivals that every vocabulary types as none (lines 3638 to 3640).
  *Why they do not remain a choice.* Towards the objective (#4, through M-S49 (a) and (d)): at a matched pair, "none"
  is always a disagreement, and so is "not computable" in the headline share; the words give a typed answer that agrees
  wherever the annotator's label fits the final chord (a `viio7 → I` the annotator heard as authentic, say). So both
  alternatives can only lower the headline share. The second share's gain is again information the measurement can
  publish without changing L3: the matched pairs counted by the degree of the chord before the arrival and by DCML label
  (§5, item 2). Towards the principles (#1, #7, #18; R3; the ruling of 21:05): the reference states a type for each
  final chord and states no condition on the chord before; its examples are examples, and the paper says the further
  criteria are applied implicitly and are *"difficult to define or enumerate"*. Either alternative writes into the
  vocabulary a condition its source does not state, which R3 forbids. Whether the chords before make a cadence at all is
  the question L3-S10 answers for every vocabulary (the dependency above); answering it a second time inside one
  vocabulary would put a decision of the arrival's layer into a view of it (#7). "Not computable" would in addition
  misapply R3, which reaches cases the source does not state. Meta level: the same for all three; each acts on the
  analysis [reading].
- **(f) A tonic chord** is a chord whose degree is 1̂, unaltered, in the arrival span's key (R6), with no applied target,
  of any quality, in any inversion: every chord the standard writes with the numeral I or i, its seventh chords and the
  empty fifth `I(-3)` included [reading: the reference names a chord by the numeral of its root, lines 41 and 391 to
  440, and writes a missing third as `I(-3)`, lines 60 and 665; Table 3 has PAC and IAC on both I and i]. A chord whose
  root is 1̂ but that L2 publishes as applied to another degree (V7/IV) is not a tonic chord, as the reference writes it
  as a secondary dominant (lines 452 to 456). L2 publishes no chord without its third now; it may once its named
  power-chord increment is specified (L2 file, line 292).
- **(g) V** is a chord whose degree is 5̂, unaltered, with no applied target, and a major third or no third: every chord
  the standard writes with the numeral V, as `V`, `V7`, `V+` or `V(-3)`, in any inversion [reading: upper case means a
  major third, the tutorial line 96 and the reference line 41; the empty fifth keeps its upper-case numeral, lines 60
  and 665; Table 3 has HC on `V6` and `V7`]. A chord on 5̂ with a minor third (v, v7) is written lower case, is not V,
  and is not a tonic chord, so it is DC by (c) [reading]. (f) and (g) read a missing third the same way, from the same
  lines.
- **(h) An applied chord** is typed by its own degree in the arrival span's key (R6), and is neither a tonic chord nor V
  by (f) and (g). So an arrival on V of V (degree 2̂) is a DC. Table 3 lists `V43/V` and `viio6/V` among DC endings
  [reading; the paper checked].
- **(i) The reference's `I/V`.** The reference states two types for a close on V: HC is *"Closing on V"*, and its
  `I/V` sentence calls such a close, written `I/V` in a passage that tonicizes V without a change of key, the end of an
  authentic cadence.
  *The alternatives weighed:* an arrival on V reached from an applied chord of V (feature (2) carries the chord
  before's applied target, L2 line 56) typed authentic, or typed not computable.
  *Why they do not remain a choice.* Towards the objective (#4, through M-S49 (a)): an applied chord of V before a half
  cadence on V is a common approach, so typing every such arrival authentic would disagree wherever the annotator wrote
  HC; in the paper's corpus no PAC or IAC stands on `I/V` (Table 3 lists none), while 392 HCs stand on `V` [reading;
  the paper checked]. "Not computable" disagrees at every such pair in the headline share. Neither is shown to raise the
  share, and the count in §5, item 2 (matched pairs whose DCML ultima is written as an applied chord, such as `I/V`)
  measures it. Towards the principles (R6; #7): whether a passage tonicizes V or moves to the key of V is L2's decision,
  and R6, ruled for every vocabulary, reads the arrival's degree in the key L2 decides. The ruling of 21:05 writes the
  types under R1 to R6. So the arrival is V, and *DCML: HC*, wherever L2 keeps the key; where L2 reads a new key, it is a
  tonic chord. Meta level: the same for all three [reading].
- **(j) "Upper voice"** is read as the highest sounding pitch at the arrival (feature (6)). L3 may read no other upper
  voice: it never names a voice *soprano* or *melody*, and never identifies a structural melody (the rulings beside
  L3-S16, lines 702 and 704) [checked]. So PAC, and the half of IAC that rests on the upper voice, live in view (ii)
  and carry *not yet validated*.
- **(k) "In the bass"** is the bass of L2's chord (feature (2)), the same bass view (i) reads [reading].
- **(l) View (i).** A tonic chord at the arrival with a bass other than 1̂ is *DCML: IAC* in both views, because the
  bass alone settles it. A tonic chord with 1̂ in the bass, not reached from 4̂ in the bass, is published in view (i) as
  *DCML: authentic, bass on 1̂*, with PAC and IAC not computable, because view (i) does not read the highest sounding
  pitch (R4).
- **(m) EC** is not computable until OQ-L3-5 (R5), as Caplin's evaded cadence already is. That R5 reaches DCML's EC
  is a reading, as M-S49 (e) already labels it (line 3734): the reference defines EC by grouping forward, which no
  feature of L3-S16 holds [reading].
- **(n) A suspended ultima.** The type is read from the arrival span as L2 decides it, with the suspension assigned to
  that span (L2's statement L2-S14, as L3-S10's defense relays it, lines 492 to 493: L2 leaves elaborations as
  assignments to the span they decorate). The type does not change. Where the label stands in time against the arrival
  is graded under M-S48 (e), not here.
- **(o) No arrival is typed "none of this vocabulary's types".** By (b) to (h), every chord L2 can publish at an arrival
  is a tonic chord, V, or another chord, so every arrival is typed PAC, IAC, PC, HC or DC by its chord [reading, from
  L2's four fields, L2 file line 56]. EC, which R5 leaves not computable, is therefore never published: an arrival that
  is in fact an evaded cadence is typed by its chord like any other, and at a pair where the annotator wrote EC that is
  a disagreement. Publishing *type not computable* instead at arrivals that may be evaded (an inverted tonic, say) is
  the alternative weighed in (d) [reading]. A span whose chord field carries the named reason *"silent"* (L2-S44,
  L2 file lines 2022 to 2026) has no final chord, so it cannot complete a cadential progression and carries no arrival
  [reading]. This is the case L3-S18's own premise names: a tradition under which *no cadence* never applies at an
  arrival, *"which is that vocabulary's own view"* (lines 867 to 869).

## 3. Question 1 — which type a cadence takes when PC's words and another type's both fit

**The case.** PC is *"Cadential ending with ^4--^1 in the bass"*. Every such close also fits another type's words: PAC
or IAC if the arrival is a tonic chord (IV → I, iv → i, ii6 → I); DC if it is not. With 1̂ in the bass at the arrival,
a chord that is not a tonic chord cannot be V or any other chord on 5̂, since 1̂ is not a member of them; it is a chord
such as vi6 or IV64, so the other type there is always DC. The reference does not say which type wins. What the sources
say of PC: *"accepted but should be used with caution"*, debated by repertoire (the reference, lines 733 to 737);
*"usually not applicable to 18th-c. music"*, and the tutorial's *"one of these five cadence labels"* followed by six,
PC last (the tutorial, lines 60 and 80); not a genuine type in the corpus paper's typology, whose corpus has no PC
label. In the held corpora PC stands 86 times among 9,662 labels [relayed]. How often annotators wrote PAC, IAC or DC
on a close with 4̂ → 1̂ in the bass is not known.

**A reading that bears on every option** [reading]: none of the theories the sources name types a close reached from
IV in the bass by 4̂ → 1̂ as authentic. Caplin, on whom the paper bases its labels, requires a root-position dominant
before the tonic (L3 file, lines 728 to 730), and has no plagal type (line 775); Aldwell, Schachter and Cadwallader's
plagal cadence is IV → I (line 830), and Illescas's → I or i (line 846). An annotator trained in any of them who hears a
cadence on such a close writes PC, or writes no label. A label of PAC or IAC there would follow the DCML words alone.

**Algorithm:** yes, as L3's specification defines it: it decides which DCML type L3 publishes at such an arrival. The
measurement side is unaffected beyond reading what L3 publishes, except under G, which needs a grading rule.

**A. PC takes every close its words fit**, over PAC, IAC and DC.
- *Towards the objective (#4, through M-S49 (a)).* At a matched pair on such a close, agrees wherever the annotator
  wrote PC and disagrees wherever the annotator wrote PAC, IAC or DC. Differs from B only on closes onto a chord that
  is not a tonic chord (IV → vi6), of which no count is known, and on which none of the named theories places a
  deceptive cadence, since each defines it after a dominant (lines 815, 831 and 845) [reading].
- *Towards the principles (#1, R3).* Sets a precedence the reference does not state, over three of its definitions on
  the overlap: PAC's, IAC's and DC's.
- *Meta level:* acts on the analysis.

**B. PC takes a close onto a tonic chord**, over PAC and IAC; a close onto another chord keeps DC.
- *Towards the objective (#4, through M-S49 (a)).* On closes onto a tonic chord, agrees where the annotator wrote PC,
  disagrees where the annotator wrote PAC or IAC; by the reading above, an annotator who labels such a close at all
  writes PC [reading]. On closes onto another chord, as E.
- *Towards the principles (#1, R3).* Sets a precedence the reference does not state, over two of its definitions on
  the overlap, PAC's and IAC's, and keeps DC's whole.
- *Meta level:* acts on the analysis.

**C. PC takes a close onto another chord only**; PAC and IAC keep every close onto a tonic chord.
- *Towards the objective (#4, through M-S49 (a)).* On closes onto a tonic chord, agrees where the annotator wrote PAC
  or IAC and disagrees where the annotator wrote PC; by the reading above, the second is the case wherever a label
  stands. On closes onto another chord, as A.
- *Towards the principles (#1, R3).* Sets a precedence the reference does not state, over one of its definitions,
  DC's, and keeps PAC's and IAC's whole. PC would name only closes such as IV → vi6.
- *Meta level:* acts on the analysis.

**D. Not computable wherever PC's words and another type's both fit** (R3 read as covering a case where the source
states two types and not which governs).
- *Towards the objective (#4, through M-S49 (a) and (d)).* Every matched pair on such a close is a disagreement in the
  headline share, whatever the annotator wrote, so D is lower than each of A, B, C and E wherever their typed answer
  agrees. PC is never published.
- *Towards the principles (#1, R3).* Sets no precedence the source does not state: the most literal use of R3. It
  leaves PC, a type the ruling of 21:05 declares, with no case at all, as R5 leaves EC; for EC that follows from what
  L3 cannot read, for PC from this choice alone.
- *Meta level:* acts on the analysis.

**E. PC is never published**: every close keeps the type its final chord gives (PAC or IAC on a tonic chord; DC
otherwise).
- *Towards the objective (#4, through M-S49 (a)).* Agrees wherever the annotator wrote the final chord's type,
  disagrees wherever the annotator wrote PC (at most 86 labels in the held corpora [relayed]). On closes onto a tonic
  chord, as C; on closes onto another chord, as B.
- *Towards the principles (#1, R3).* Keeps PAC's, IAC's and DC's words whole and drops PC's: a declared type left empty
  by choice, as in D. It takes the sources' account of how PC is used (*"use with caution"*, *"usually not applicable to
  18th-c. music"*) as a rule of the vocabulary, which the sources state only as advice to annotators.
- *Meta level:* acts on the analysis.

**F. Count first**: before choosing, count in the held corpora how annotators labeled closes with 4̂ → 1̂ in the bass
(onto a tonic chord, and onto another chord), from their own harmony labels; then choose among the others (#5).
- *Towards the objective (#4).* Would show which typed answer agrees most with the annotators.
- *Towards the principles (#20, #19).* Choosing the vocabulary's rule by counting the very labels it is then graded
  against is a fit to the evaluation data: #20 requires a held-out part declared before any fit, and every corpus that
  writes cadence labels is graded, so the count would need a split of the corpora declared first. It also needs a
  counting tool established under #19 before its figure carries load, and a Claude Code run.
- *Meta level:* acts on a measurement tool first, then on the analysis.

**G. Both types are published where both fit**, the overlap named (*DCML: PC and IAC*, *DCML: PC and DC*).
- *Towards the objective (#4, through M-S49 (a)).* Under M-S49 as ratified, which compares types by identity, a pair
  of types equals no single label, so every such pair is a disagreement, as under D. It agrees with the annotator only
  under a new grading rule crediting either type, which raises the share by answering twice; that is the ground
  convention 4 of the measurement states against raising a share by declining (measurement-design lines 3710 to 3713),
  applied to answering more than once [reading].
- *Towards the principles (#12, R3).* Loses nothing the source states and sets no precedence (#12, no information
  loss). It departs from the tutorial's *"one of these … cadence labels"*, under which a cadence carries one label, and
  needs a change to M-S49, a ratified statement.
- *Meta level:* acts on the analysis and on the measurement's grading rule.

**Recommendation: B.** Towards the objective: every option but D and G gives a typed answer, and among those B is the
one that publishes PC where the reading above says an annotator who labels the close writes it, on the tonic; C and E
give PAC or IAC there, which no named theory supports, and A differs from B only on closes onto another chord, where
neither PC nor DC is supported by the named theories and no count is known. D and G lose every such pair under the
ratified grading. Whether B or another typed option agrees more is measured by the count beside the type share (§5,
item 2), and a finding that it does not reopens this under your ruling of 2026-10-07. Towards the principles: A, B, C
and E each set a precedence the reference does not state; B's keeps DC's definition whole and publishes every type the
ruling of 21:05 declares; D keeps R3 to the letter at the cost of emptying PC; E empties PC by choice; F fits the rule
to the evaluation data (#20); G needs a change to a ratified grading statement. Meta level: the same for A to E; F also
acts on a measurement tool, G also on the grading.

## 4. Question 2 — the wordings that carry the answers into the L3 file and the measurement-design file

Written for §2 as it stands and question 1 answered B. If you rule otherwise, they are rewritten and put to you again.
An *edit list* is the file that names each place to change, its present text and its new text, which Claude Code
applies by tool and which is then verified at the files.

**What is algorithm and what is documentation** (as you asked on 2026-10-07).
- *The algorithm change:* the declaring sentence in (1), the block in (2), and the sentence at (3): L3 declares a fourth
  vocabulary and publishes one more cadence-type view at every arrival, in both views. Nothing else in the algorithm
  changes: no unit L3 publishes, no feature, no rule R1 to R6, no existing vocabulary's table, and not the weights
  (*masses*) L3 gives its rival readings. No vocabulary becomes principal (L3-S17 unchanged on that point).
- *Documentation only:* (4) to (6), which bring statements that describe the declared vocabularies, or the
  measurement's status, up to date with (1) to (3); and the provenance lines.

The currently decided method, which this act extends: three declared vocabularies, each type a function of L3-S16's
features under R1 to R6, their tables beside L3-S17 (lines 777 to 852); the type graded against DCML's labels only by
place until a DCML vocabulary is declared (M-S49 (e), the third way).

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
> with its chord syntax, lines 41, 60, 366 to 368, 391 to 440, 452 to 456 and 662 to 666, at documentation commit
> `7b85a06`; the tutorial *The first phrase*, lines 60, 80 and 96, at the same commit). Its types are read off the
> arrival's chord, the chord's bass and, for PAC and IAC, the highest sounding pitch at the arrival (feature (6)); for
> PC also the bass of the chord before. Nothing else is required of the chord before the arrival: the reference's table
> types what its annotator has judged to be a cadence, and L3-S10's arrival is that judgment here, so the vocabulary
> gives a type wherever L3-S10 publishes an arrival [reading]. A *tonic chord* is a chord whose degree is 1̂, unaltered,
> with no applied target, of any quality, in any inversion: every chord the standard writes with the numeral I or i,
> its seventh chords and the empty fifth `I(-3)` included [reading: the standard names a chord by its root's numeral and
> writes a missing third with `-`]. *V* is a chord whose degree is 5̂, unaltered, with no applied target, and a major
> third or no third, in any inversion: every chord the standard writes with the numeral V [reading: an upper-case
> numeral means a major third in the standard's syntax]. Degrees are read under R6, so an applied chord is typed by its
> own degree and is neither a tonic chord nor V. *"Upper voice"* is read as the highest sounding pitch at the arrival
> (L3-S16, feature (6)), as L3 reads no other [reading, from the rulings beside L3-S16], and *"in the bass"* as the bass
> of the chord (feature (2)) [reading].
>
> | Type | The arrival | The bass of the last two chords | Top degree (view (ii)) |
> |---|---|---|---|
> | DCML: PC | a tonic chord | 4̂ → 1̂ | — |
> | DCML: PAC | a tonic chord, other than PC | arrival 1̂ | 1̂ |
> | DCML: IAC | a tonic chord, other than PC | arrival other than 1̂ | — |
> | DCML: IAC | the same | arrival 1̂ | other than 1̂ |
> | DCML: HC | V | — | — |
> | DCML: DC | neither a tonic chord nor V | — | — |
> | DCML: EC | not computable (R5) | — | — |
>
> Under view (i), a tonic chord with 1̂ in the bass, not reached from 4̂ in the bass, is published as *DCML: authentic,
> bass on 1̂*, with PAC and IAC not computable (R4); PC, an IAC with a bass other than 1̂, HC and DC are published in
> both views. Every chord L2 publishes at an arrival falls under one of the rows PC to DC, so *none of this
> vocabulary's types* (R2) does not occur at an arrival, and EC, not computable by R5, is never published [reading, from
> L2's four fields]. That PAC and IAC need a tonic chord, and that HC takes V
> away from DC, are read from the table as a whole [reading]; that an inverted tonic is IAC, and that nothing is
> required of the chord before the arrival, are read from the reference's words, which state no further condition, and
> are ratified with this block; that PC takes a close onto a tonic chord from PAC and IAC is the ruling of <date, time>
> (question 1 of `ratification_surfaces/cowork_l3_dcml_cadence_vocabulary_surface_2026_12_12.md`).

**(3) The block's opening sentence beside L3-S17, line 801.** *"**L3 declares three cadence vocabularies, each type a
function of L3-S16's features under rules R1 to R6, as the tables below give them.**"* becomes *"**L3 declares four
cadence vocabularies, each type a function of L3-S16's features under rules R1 to R6, as the tables below give
them.**"*, with the former wording kept in the *(was: …)* form.

**(4) OQ-L3-2's answer, lines 1656 to 1658** (documentation only). *"L3 declares three cadence vocabularies, each type
a function of L3-S16's features under rules R1 to R6: Caplin's typology, as Sears states it; Aldwell, Schachter and
Cadwallader, *Harmony and Voice Leading*, 2011; and Illescas, Rizo and Iñesta 2007, Table 4. Each one's definitions
stand beside L3-S17."* becomes the same with *"four"* for *"three"*, and *"; and the DCML annotation standard, as its
reference states it"* added after *"Table 4"* (the *"and"* before *"Illescas"* dropped), with a provenance line. The
*"Carried, not declared"* sentence after it stays.

**(5) M-S49 (e), measurement-design lines 3719 to 3721** (documentation only). *"**Ruled: way 1, with way 3 until it is
applied (the rulings log, 2026-12-11, 21:05).** No declared vocabulary is DCML's."* becomes *"**Ruled: way 1, with way
3 until it is applied (the rulings log, 2026-12-11, 21:05); applied by the L3 act ruled <date, time>, which declares
the DCML vocabulary beside L3-S17.** Before that act no declared vocabulary was DCML's."*, and the rest of the
paragraph reads as the reasons the way was chosen. M-S49's *Status* (line 3762) gains *"; applied (<date, time>)"*. M-S49
(c) gains the sentence *"Under the DCML vocabulary the split of PAC from IAC needs view (ii) only where the arrival's
bass is on 1̂."*

**(6) The standing file** `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, its §3 (*"The algorithm, as
currently decided"*), gains the ruling once the edit list is applied, as a fix of a status line the record has
overtaken.

## 5. What this act does not decide, and what it makes owed

- **Not decided:** when a span *"completes a cadential progression"* (L3-S10; M-S48 (a)), an open point shared by all
  four vocabularies, on which the DCML vocabulary leans hardest (§2, the dependency); the two further vocabularies the
  L3 file carries as candidates without declaring them, de Clercq's and the inverted-dominant convention attributed to
  Kostka and Payne (OQ-L3-2's answer, L3 file lines 1659 to 1661) [checked]; OQ-L3-5 (the evaded cadence);
  establishing view (ii).
- **Rules of the measurement this act makes owed, put to you separately after this ruling, each with its own wording
  (they change what the measurement publishes, so they are not documentation):**
  1. M-S48 (a) publishes the count of arrivals that *"every declared vocabulary types as none of this vocabulary's
     types"* (lines 3638 to 3639). Under §2 (o) DCML never does, so that count is zero by construction once DCML is
     declared. The question is whether to count over the other three vocabularies instead.
  2. Counts beside the type share that keep differences between theories apart from errors of the analysis, each by
     DCML label: the matched pairs whose arrival is an inverted tonic (§2 (d)); the matched pairs by the degree of the
     chord before the arrival (§2 (e)); those whose DCML ultima is written as an applied chord, such as `I/V` (§2 (i));
     and those with 4̂ → 1̂ in the bass, onto a tonic chord and onto another chord (question 1). Items (d), (e) and (i)
     of §2, and question 1's recommendation, rely on these counts to be reopened by measurement; if they are declined,
     those items should be reopened at once.

## 6. Check record

- **First fresh reader** (2026-12-12): 18 findings, in
  `records/cowork/l3_dcml_vocabulary/surface_reader_findings_2026_12_12.md`, all verified at the sources and worked into
  the second draft; what was done with each is in the second draft's §6.
- **Second fresh reader** (2026-12-12): 21 findings, in
  `records/cowork/l3_dcml_vocabulary/surface_second_reader_findings_2026_12_12.md`. This draft's session verified the
  ones the second draft's session had not: the paper's p. 67, p. 75 and p. 77 statements, L3 lines 1656 to 1658, L2
  lines 2022 to 2026, the reference's line 41 and seventh-chord table, the tutorial's lines 60 and 96, and the corpus
  check's line 82 [checked]; the reasoning findings by re-reading the second draft against those objects. What this
  draft does with each:
  1. The other vocabularies' half cadences: §2 (e) now states which of their types read the chord before, Illescas's
     for every type and the Phrygian half cadence included.
  2. B's *"least override"* and *"usual sense"*: both removed. Question 1 is re-weighed on what each option overrides
     and on a reading of what annotators trained in the named theories write, citing L3 lines 728 to 730, 775, 830 and
     846; the recommendation, still B, now rests on the objective ground, and its principles ground no longer claims B
     overrides least.
  3. (d) *"outweighed on every ground"*: removed; the paper's p. 67, p. 75 and p. 77 statements are quoted in §1 and
     set out as the case for the alternative; the alternative's gains (the second share, the ruling's own reason) are
     named; the decision now rests on the principles ground, the ruling of 21:05 naming the reference as the source,
     with the objective ground a tie on the headline and the second share's gain had through a count not yet ruled,
     which is said.
  4. The [checked] claim that the reference says nothing about the chord before: replaced by §1's account of its
     examples, and §1 item 1 of what the sources leave open now says *nothing as a requirement*.
  5. (f) against (g) on a missing third, and the minor-third chord on 5̂: both now read by the standard's numeral; a
     chord on 5̂ without its third is V, a chord on 5̂ with a minor third is DC by (c). The *type not computable* row for
     a 5̂ chord that is not V is gone, and with it the contradiction with (e)'s use of R3.
  6. The edit list: L3 line 801 (item (3)), OQ-L3-2's answer (item (4)) and M-S49 (e)'s *"No declared vocabulary is
     DCML's"* (item (5)) added; the declaring sentence moved to the algorithm part; *"Nothing else in L3 changes"*
     narrowed to what the algorithm does not change.
  7. Applied chords on 1̂: excluded from the tonic chord in (f) and the block, citing the reference's lines 452 to 456;
     *"with or without a seventh"* now rests on the standard writing seventh chords with their root's numeral.
  8. `I/V`: §2 (i) now states that the reference gives two types for a close on V, and weighs typing it authentic or not
     computable against HC, with Table 3's evidence.
  9. The dependency on L3-S10's undefined criterion: stated once, before §2's items, with its example, and in §5.
  10. The second share under (e)'s "not computable": named in (e)'s case and answered by a count in §5.
  11. The block's first sentence: now names the highest sounding pitch for PAC and IAC.
  12. E's *"highest share of the five"*: removed; E is compared with B and C on each kind of close.
  13. Option G, both types published, added and weighed; the tutorial's *"five"* with six rows quoted in §0, §1 and
     question 1's case.
  14. *Pairs matched by place*: §0 now defines a matched pair as an arrival and a label within tolerance of each other.
  15. The labels the annotators use: §0 now gives the reference's six, the tutorial's *"five"*, and the four suffixed
     half cadences with M-S49 (b)'s treatment of them.
  16. (o): retitled to what it claims; the silent chord field of L2-S44 is considered.
  17. The README: §1 now says it is not established that the staged README is the one the paper points to.
  18. Table 3: §1 now says it describes the paper's version, with the corpus check's later counts.
  19. B's outcomes on a close onto another chord: only DC can occur, as question 1's case now says.
  20. The block's readings are labeled; R2's link to *no cadence* is stated as running through de Clercq's "NC".
  21. Plain words: DCML, Academia, the journal's name, the principle numbers, *edit list* and the ruling of 2026-10-07
     are explained; *"the place's matter"* is reworded; each option's objective ground names #4 and the statement it
     works through; the ellipsis in the `I/V` quotation is explained.
- **Third fresh reader:** not yet run.
