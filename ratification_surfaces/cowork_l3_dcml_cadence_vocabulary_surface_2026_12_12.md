# Decision surface — the fourth cadence vocabulary at L3, DCML's (the L3 act owed by the ruling of 2026-12-11, 21:05), 2026-12-12

> **STATUS: RULED, 2026-12-12, 17:45 (the rulings log, that entry): question 1, A; question 2, A; question 3, A;
> question 4, X; question 5 read as ratified by the same words (the entry says how). The text below is the fifth
> draft as it was put to the user (SHA-256 prefix `5922aeb021c228c1` before this status paragraph was added); nothing
> else in it was changed. The edit list is not yet written.** Written by Cowork, the session started 17:16 on 2026-12-12
> (Stockholm), model `claude-fable-5-2`, as the rework of the fourth draft from the fourth fresh reader's findings
> (`records/cowork/l3_dcml_vocabulary/surface_fourth_reader_findings_2026_12_12.md`, its §3, eight items). No fifth
> reader has read it: the user gave no ruling on the method, so the course the previous session proposed is followed,
> and the user's ruling is what settles a reading. The four earlier drafts and the four readers' findings are kept
> under `records/cowork/l3_dcml_vocabulary/` (the fourth draft as `surface_fourth_draft_2026_12_12.md`, SHA-256 prefix
> `678207d67afad485`). What was done with each of the fourth reader's findings is in §9.
>
> **What this draft changes in kind.** The four earlier drafts said that rules already in force decide how the DCML
> reference is to be read, and each of four readers refused that. This draft does not say it. The reference gives one
> line per cadence label and does not define *tonic chord* or *upper voice*, nor the type names beside the lines, so
> the vocabulary is a set of readings. Each reading is named. Where this session judged that a reading has an
> alternative with a ground in the sources, it is a question to you.
>
> **The objects.** Five files of the repository, each hashed on disk by this session and equal to its blob at the
> latest commit `4ee2f51e8a` [checked: `git hash-object`, `git rev-parse`]: the L3 specification
> `cowork_derived_specification_l3_2026_11_08.md` (`56c07cd70a…`); the measurement-design specification
> `cowork_derived_specification_measurement_design_2026_12_09.md` (`139906b4…`); the L2 specification
> `cowork_derived_specification_l2_2026_10_10.md` (`508b4e0d…`); the rulings log
> `records/cowork/rulings/cowork_rulings_log.md` (`3d63a247…`); `docs/rules/conventions.md` (`f6981483…`). Three files
> of the external research archive under `C:\s\ms-antigravity\academia_chat_2026-12-11\ch5-q2\sources\` (outside git),
> each with the first 16 hexadecimal digits of its SHA-256 as recomputed by this session: the DCML reference
> `q2-dcml-standards-7b85a06-reference.rst` (`e691e74d3f34b238`; this session read lines 215 to 334, 360 to 459 and
> 620 to 759); the DCML tutorial `q2-dcml-standards-7b85a06-first_phrase.rst` (`3e00498f4a6f693a`; lines 20 to 101);
> the corpus check `q2-derived-corpus-checks.txt` (`94ca6326e788d44d`; lines 1 to 16; its counts not re-run). The paper
> on the Mozart corpus (Hentschel, Neuwirth and Rohrmeier 2021) was not opened by this session; what is said of it is
> taken from the fourth draft, whose quotations the fourth reader confirmed at the paper's text [relayed].
>
> **Labels** on claims that carry a decision: [checked] read at the object by this session; [relayed] taken from a
> record or a reader's report without re-reading the object; [reading] this session's inference, yours to overrule.
>
> **The form.** Five questions, each put alone in a later turn. Questions 1 to 4 each decide part of the algorithm as
> L3's specification defines it. Question 5 ratifies the wordings and, by name, the readings of §2.2.

## 0. What is being decided, from the beginning

**The layers.** The analysis is built in layers. L2 decides the *harmonic spans*: stretches of music that carry one
key and one chord. It publishes each chord in four fields [checked: L2 specification, line 56]. The *degree* is the
scale step of the chord's root, with any alteration (♭II, ♯IV). The *quality* is major, minor, diminished or
augmented, or one of the seventh-chord and augmented-sixth qualities. The *figure* says which chord member is in the
bass. The *applied target* is filled for an applied chord such as V/V (the dominant of the dominant): it names the
degree the chord is applied to, and that target is read as a temporary tonic, so that the degree of an applied chord
is counted in the temporary key of its target [checked: L2 line 56; L3 specification, lines 1640 to 1641].

L3, the layer above, decides where phrases end. Where the L2 span sounding at a phrase end *"completes a cadential
progression"*, L3 publishes a *cadential arrival*, the start of that span (statement L3-S10 of the L3 specification,
lines 480 to 486). At each arrival L3 publishes the cadence's *features* (statement L3-S16, lines 667 to 675). Two
matter here: feature (2), the chords of the last spans, *"normally the final, the penultimate and, where present, the
pre-dominant span, each with L2's four fields"*; and feature (6), *"the scale degree of the highest sounding pitch at
the arrival"*.

In this surface a Roman numeral (I, V, vi) names a chord by its degree, and a number with a caret (1̂, 4̂) names the
scale degree of one note. `I/V` is DCML's way of writing a chord of degree I applied to V.

**Cadence types as views.** L3 does not pick one theory of cadences. Under each *declared vocabulary* it publishes
the cadence's type, and *"every type of the declared vocabularies is a deterministic function of L3-S16's features"*
(statement L3-S17, lines 716 to 717). No vocabulary is principal. Three are declared now: Caplin's typology as
Sears's 2016 thesis states it; that of Aldwell, Schachter and Cadwallader's textbook; and that of Illescas, Rizo and
Iñesta's 2007 paper. Their tables stand at lines 806 to 852. Six rules, ruled on 2026-12-07, govern every declared
vocabulary (lines 778 to 799) [checked]:
- **R1.** Every type carries its vocabulary's name (*Caplin: perfect authentic*).
- **R2.** A cadence that matches no type of a vocabulary is published as *none of this vocabulary's types*.
- **R3.** *"Where the source read does not state a case, the type is 'type not computable: the source read does not
  state this case', and is never filled by analogy."*
- **R4.** In *view (i)* (below), a type whose definition needs the highest pitch is published as what the chords
  establish, with the type that needs the melody marked *type not computable*.
- **R5.** *"Types defined by what the music does instead of arriving (Caplin's evaded and abandoned cadences) are
  type not computable until OQ-L3-5"* (OQ-L3-5 is an open question of the L3 file; see §8 item 2).
- **R6.** *"Degrees are read in the arrival span's tonality, as L2 decides it (L3-S16, feature (2)). So a tonicized IV
  that L2 does not read as a new key is IV, which is how de Clercq hears his subdominant stop."*

Beside them stands statement L3-S18 (lines 856 to 858): at a phrase end where no type of a vocabulary applies, that
vocabulary's cadence field reads *no cadence*, which is distinct from *type not computable*.

**The two views.** Each vocabulary publishes its split of perfect from imperfect twice. *View (i)* reads the chords
and their bass only. *View (ii)* also reads feature (6), the highest pitch, and is marked *not yet validated*: nothing
may rest on it until a measurement establishes it (L3-S17's *Status* field, line 741).

**Why a fourth vocabulary.** The measurement grades L3's cadences against human annotations written under the
annotation standard of the Digital and Cognitive Musicology Lab (DCML). Its reference gives six cadence labels: PAC,
IAC, HC, DC, EC and PC. The three declared vocabularies define their types differently from DCML. You ruled on
2026-12-11 at 21:05 (*"1"*): *"L3 is to declare a fourth cadence vocabulary, DCML's, its six types (PAC, IAC, HC, DC,
EC, PC) written from the DCML reference as functions of L3-S16's features under rules R1 to R6 … The vocabulary's own
table and wordings are not written by this ruling: they are a further L3 act, with its own surface, ruling and edit
list."* [checked: the rulings log, lines 2368 to 2373]. This surface is for that further act. Until it is applied,
only the cadence's place is graded and the types are published as counts.

**How the type is graded** [checked: measurement-design specification, statements M-S48 and M-S49, lines 3631 to
3767]. M-S48 pairs L3's arrivals with the annotators' cadence labels by place, at three fixed tolerances. A *matched
pair* is an arrival and a label that fall within the tolerance of each other. An arrival with no label near it, or a
label with no arrival near it, is a miss of place and never reaches the type. M-S49 then gives the *type share*: the
matched pairs whose types agree, over all matched pairs. Beside it stands the *authentic-merged type share*, the same
comparison with PAC and IAC read as one authentic type, because their split needs view (ii). At a matched pair, an
answer of *type not computable* or of *none of this vocabulary's types* counts as a disagreement (M-S49 (d)). Where
view (i) publishes no split of perfect from imperfect, it is graded on the merged share only (M-S49 (c), said there
of two of the three declared vocabularies).

## 1. What the DCML sources say

**The reference.** *"Cadences are marked on the ultima with one of the following labels"* (lines 710 to 711; the
*ultima* is the final chord of the cadence). The labels are given as one table (lines 717 to 731), quoted in full
[checked]:

| Label | Cadence type | Usage |
|---|---|---|
| PAC | Perfect authentic cadence | Bass and upper voice closing on ^1 |
| IAC | Imperfect authentic cadence | Bass or upper voice not closing on ^1 |
| HC | Half cadence | Closing on V |
| DC | Deceptive cadence | Ultima not a tonic chord |
| EC | Evaded cadence | Cadential goal is cut off from the previous progression and groups forward |
| PC | Plagal cadence | Cadential ending with ^4--^1 in the bass |

Around the table [checked, at the lines named]:
- On PC: *"The `PC` label is accepted but should be used with caution. It remains debated for which repertoires
  plagal cadences constitute an appropriate analytical category. When in doubt, consult your reviewer."* (lines 735
  to 737).
- A suspended ultima is labeled at its completion (lines 739 to 741). A cadence label is repeated at every repetition
  of a cadential pattern (lines 748 to 752).
- Chord syntax. A single numeral is a major triad (upper case) or a minor triad (lower case) in root position (lines
  366 to 368). The triad and seventh-chord tables (lines 391 to 443) write in upper case the major and augmented
  triads and the dominant, augmented-minor, major and augmented-major seventh chords, and the others in lower case.
- Applied chords and tonicization. A slash writes a chord in relation to another degree without changing the key
  (lines 323 to 327). On a brief tonicization: *"we prefer continuing with the slash notation over several chords
  rather than changing the local key. For example, `iio65/vi V7/vi i/vi` keeps the passage visually grouped as a
  fleeting modulation context, and the cadential movement reads as `V7 - i` (the final `i/vi` is equivalent to `vi`
  but better conveys the tonicization)."* (lines 226 to 232). And, on an example that tonicizes V and returns: *"`I/V`
  has exactly the same meaning as `V` and, at the end of an authentic cadence should should be the preferred
  solution."* (lines 255 to 257; the doubled word is the source's).
- The reference does not say what makes a progression a cadence. It does not define *authentic*, *deceptive*,
  *plagal*, *tonic chord* or *upper voice* [relayed: the fourth reader, who read the reference whole; this session
  read the ranges named in the banner and found no definition in them].

**The tutorial** (same documentation commit) [checked: lines 26 to 27, 60 to 81, 96]. *"Every time you spot a complete
or attempted cadence, please mark its ultima with one of these five cadence labels"*; a table of six rows follows,
worded as the reference's except in two of its lines: EC's by a hyphen, and PC's, which reads *"cadential ending with
^4 - ^1 in the bass (usually not applicable to 18th-c. music)"*. Also: *"many phrases end without a cadence"*, and *"Uppercase
numerals express a major third, lowercase numerals a minor third"*.

**The paper on one DCML corpus**, Mozart's piano sonatas (Hentschel, Neuwirth and Rohrmeier 2021) [relayed, see the
banner]. Its cadence labels *"are based on the typology and definitions by Caplin (2004) and Rohrmeier and Neuwirth
(2015)"*; that typology works *"with five labels"* and does not take plagal cadences as a type; in the paper's table
of chords under each cadence label, no authentic label stands on an inverted tonic chord. So for that corpus the
annotators followed a typology that differs from the reference's table. No reading below is chosen from that table
of chords: the corpus is one the measurement grades, and a rule chosen from its counts would be fitted to the data
it is graded on (principle #20: no value is graded on data that helped fit it).

**The label counts held** [checked: the corpus check, lines 2 to 13; the check itself not re-run]: 9,662 cadence
labels in the 28 corpora of the Distant Listening Corpus file (version 3.2): PAC 4,667; HC 2,614; IAC 1,616; EC 279;
DC 195; PC 86; and 205 half cadences with a suffix (`HC.SIM` and three others), which M-S49 (b) reads as HC.

**What this leaves open.** (1) The table gives labels to cadences its annotator has already spotted; it does not say
when a progression is a cadence. (2) Read word for word, the six lines overlap: a close on V fits HC's line, DC's
line (*"not a tonic chord"*) and IAC's line (the bass is not on 1̂); a close with 4̂ then 1̂ in the bass fits PC's
line and also PAC's, IAC's or DC's. (3) The lines speak of the final chord; the type names beside them (*authentic*,
*deceptive*, *plagal*) are words that harmony textbooks use for a pair of chords, and the reference does not define
them.

## 2. The vocabulary as a set of readings

**What the type share can and cannot show** (principle #17 (d): a stand-in for a quantity is itself a premise to be
stated). The aim for this vocabulary is that the type L3 publishes is the label the DCML standard gives the cadence.
The type share checks that against what annotators wrote. It stands in for the aim only as far as the annotators
followed the reference, and §1 shows that for the Mozart corpus they followed another typology. A disagreement that
comes from that difference sits in the type share beside L3's own errors [reading].

**A dependency every item shares.** The DCML type is given at L3's arrivals. L3-S10 publishes an arrival where a span
*"completes a cadential progression"*, and no statement read defines when it does; M-S48 (a) says the same (lines
3640 to 3641) [checked]. That point is open for all four vocabularies and is not decided here.

### 2.1 Settled by statements and rulings already in force

- **(a) Where the type is given.** At L3's published arrivals. At a phrase end with no arrival the DCML field reads
  *no cadence* (L3-S18). That meets the tutorial's *"many phrases end without a cadence"*.
- **(c) A tonic chord at the arrival with its bass on another degree than 1̂ (an inverted tonic) is IAC.** IAC's line
  says the bass is *"not closing on ^1"*, and M-S49 (e), which you ratified on 2026-12-11 at 21:08, reads it so:
  *"DCML's IAC covers a bass not closing on ^1"* (measurement-design line 3725) [checked]. *The consequence you
  should see:* in the Mozart corpus, where annotators followed a typology that puts an authentic cadence on a
  root-position tonic, such an arrival will be typed *DCML: IAC* against a label of EC or against no label.
- **(h) "Upper voice"** is the highest sounding pitch at the arrival (feature (6)). L3 reads no other upper voice:
  the rulings beside L3-S16 publish that pitch *"under that name and never as soprano or melody"*, and *"L3 never
  attempts to identify a structural melody among the voices"* (lines 702 and 704) [checked]. So the split of PAC from
  IAC on a tonic chord with its bass on 1̂ lives in view (ii) and carries *not yet validated*.
- **(i) "In the bass"** is L3's defined term *structural bass*: *"The chord member L2's figure names as the bass of a
  span … not necessarily the lowest pitch sounding at any slice of the span"* (L3 terms table, line 61) [checked]. So
  DCML's *bass* is read as the chord's bass, while its *upper voice* is read as a sounding pitch. For PC, *"^4--^1 in
  the bass"* is read as the basses of the last two chords, the penultimate and the final of feature (2) [reading].
- **(k) EC is not computable and is never published.** Its line, *"groups forward"*, defines it by what follows the
  arrival. M-S49 (e), ratified, says EC *"is no more computable from L3-S16's features than an evaded cadence is
  under rule R5"* (lines 3733 to 3734, labeled there as a reading) [checked]. An arrival that an annotator labeled EC
  is therefore typed by its chord and disagrees.
- **(m) A suspended ultima.** The type is read from the arrival span as L2 decides it; L2 treats the suspension as an
  elaboration inside that span (L3-S10's defense, lines 492 to 493). Where the label stands in time is a matter of
  place (M-S48 (e)), not of type.

### 2.2 Readings proposed without a question of their own, each with its alternative

These are readings, not derivations. Each is given with the alternative seen and what that alternative would change.
They are put together, without a question each, because this session judged that none of the alternatives has a
ground in the sources. You ratify them by name in question 5, and you can take any of them out and have it put as a
question.

- **Reading 1: the six *Usage* lines are the definitions.** The ruling of 21:05 says the types are written *"from the
  DCML reference"*, and the *Usage* column is where the reference says when a label applies. Whether the names in the
  *Cadence type* column add anything is question 1.
- **Reading 2: one type per arrival, divided so that every label keeps cases.** PAC and IAC are given only on a tonic
  chord; HC on V; DC on any other chord. DC's line draws the line at the tonic chord, so PAC and IAC lie on the
  tonic-chord side of it; HC's line takes the close on V away from DC's. That L3 gives one type per arrival follows
  from L3-S17's *"deterministic function"*, and M-S49 compares one type with one label. *The alternative:* treat every
  overlap as a case the source does not state (R3). Then every close on V, which fits three lines, is *type not
  computable*, and HC and DC keep no cases. No other alternative was seen.
- **Reading 3: a *tonic chord*** is a chord whose degree is I, unaltered, of any quality, on any bass: the chords
  the standard writes with the numeral I or i (reference lines 366 to 368 and 391 to 443). *The alternative:* only the
  major and minor triads on the first degree; a tonic with an added seventh would then be DC. The reference gives no
  ground for the narrower form. (Whether a chord with an applied target can be a tonic chord is question 2.)
- **Reading 4: *V*** is a chord whose degree is V, unaltered, whose quality has a major third, with or without a
  seventh, on any bass: the chords the standard writes with the upper-case numeral V (the same lines; the tutorial's
  line 96). *The consequence:* a close on a minor chord on the fifth degree (v) is not *"Closing on V"* and is DC.
  *The alternative:* read *V* in HC's line as naming the degree only, so that a close on minor v is HC. It departs
  from the meaning the reference itself gives the upper-case numeral. How often such closes occur is not known.
- **Reading 5: in view (i) no DCML type is published as PAC or IAC.** L3-S17 carries this ruled sentence (line 716):
  *"Where a vocabulary's own definition of perfect and imperfect needs the melody, view (i) publishes what the
  bass-derived inversion establishes (for example, a root-position authentic progression) and gives that
  vocabulary's perfect/imperfect subtype as type not computable … It never publishes it as that vocabulary's perfect
  or imperfect type."* DCML's definitions name the upper voice. So in view (i) a tonic chord at the arrival is
  published as *DCML: authentic, bass on 1̂* or as *DCML: authentic, bass not on 1̂*, after the form of Caplin's
  *authentic, root position* (line 819). Both names are coined in this act; the reference has neither. In view (ii)
  the second is *DCML: IAC*. *The alternative,* which the fourth draft took: publish *DCML: IAC* in view (i) for the
  inverted tonic, because there the bass alone settles it and L3-S17's *Status* says a type is *not computable* *"only
  where a feature is missing"* (line 741). That needs an exception written into the ruled sentence at line 716. The
  two ways publish the same two groups of arrivals under different names, and they change no measured value: under
  edit (4) of §7.2 view (i) is graded on the merged share only, where both names count as authentic. So the ruled
  sentence is followed as it stands.
- **Reading 6: the answers outside the six types.** *None of this vocabulary's types* (R2) is never the answer at an
  arrival under the recommended answer to question 1, because every chord L2 publishes is a tonic chord, V, or
  another chord. *Type not computable* is the answer where a feature the type needs is missing (L3-S17's *Status*,
  line 741): the arrival's own chord, the penultimate chord's bass where the type depends on it, or feature (6) in
  view (ii). The exact cases are in the block of §7.1.

## 3. Question 1 — do the type names put a condition on the chords before the arrival?

**The case.** The *Usage* lines of PAC, IAC, HC and DC speak of the final chord only. The names beside them are
*perfect authentic*, *imperfect authentic*, *half* and *deceptive cadence*. In harmony textbooks an authentic cadence
is a dominant moving to the tonic, and a deceptive cadence is a dominant moving to a chord that takes the tonic's
place [standard harmony; no source fetched for it]. The reference defines neither word. Our own three declared
vocabularies do define most of their types by the chord before: Caplin's perfect authentic is *"V in root position →
I in root position"* (L3 line 811), Aldwell, Schachter and Cadwallader's deceptive is *"V → VI"* (line 831). Two of
them define their half cadence by the arrival alone (lines 813 and 828) [checked].

**Algorithm:** yes under every answer, as L3's specification defines it: the answer decides which DCML type L3
publishes at an arrival whose penultimate chord is not a dominant.

**A. Nothing is required of the chords before the arrival** (PC's bass aside, question 3). The type is read off the
final chord, its bass and, in view (ii), the highest pitch.
- *What it means in cases.* An arrival on I reached from vi, with bass and highest pitch on 1̂, is *DCML: PAC*, where
  Illescas's table calls that progression plagal (L3 line 846). An arrival on ii is *DCML: DC*. Whether L3 publishes
  an arrival at such places at all hangs on L3-S10's open criterion (§2).
- *Towards the objective (#4, maximum-precision inference; here, that L3's DCML type is the label the standard
  gives).* At a matched pair it agrees with the annotator wherever the final chord, bass and highest pitch agree. It
  does not check that the approach was a dominant: where an annotator would withhold an authentic label for that
  reason and write another label, A disagrees. How often that happens is not known.
- *Towards the principles.* It uses only what the source states (R3, *"never filled by analogy"*; #1, build only on
  established fact and theory). The judgment that a progression is a cadence stays in one place, L3-S10, for all four
  vocabularies (#6, one path per concern).
- *Meta level:* acts on the analysis.

**B. A dominant is required before the arrival for PAC, IAC and DC**; without one the answer is *none of this
vocabulary's types* (R2).
- *What it needs.* A definition of which chords count as a dominant and in which inversions. The reference gives
  none. It would be taken from general harmony (the chords on V and on the leading tone, in any inversion) [no source
  fetched], and that is the very point on which the sources we have read disagree: Caplin requires root position,
  Illescas reads V and vii alone (L3 lines 811, 843 to 844).
- *Towards the objective.* It is closer to what the names mean in textbooks, and it would withhold a type where the
  approach is not a dominant. At a matched pair it disagrees wherever L2 did not read a dominant before the arrival,
  whether L2 or the annotator is the one who is right, because *none* counts as a disagreement (M-S49 (d)). No count
  is known.
- *Towards the principles.* It adds a condition the source read does not state, defined from a source not read
  (against R3 and #1). It decides inside one vocabulary a second time whether the chords before make a cadence; the
  three declared tables do the same, each from its own source's words.
- *Meta level:* acts on the analysis.
- *A variant:* the same condition with *type not computable: the source read does not state this case* (R3) in place
  of *none*. It is graded the same and differs only in what L3 publishes and how the declines are counted by reason.

**C. Take the definitions from the Mozart paper's typology** (Caplin's, as the paper applies it) instead of the
reference's table.
- *Towards the objective.* It would match the Mozart corpus's labels more closely [reading]; nothing read says the
  other 27 corpora follow that typology.
- *Towards the principles.* The ruling of 21:05 names the DCML reference as the source. The paper itself says its
  typology *"depends on many more criteria than those explained"* and that they are *"difficult to define or
  enumerate"* [relayed], so the definition could not be written from it (R3). Caplin's typology is already a declared
  vocabulary.
- *Meta level:* acts on the analysis.

**Recommendation: A.**
- *Towards the objective.* A gives a type at every arrival whose features carry values. It disagrees with the
  annotator where the final chord, bass or highest pitch is read differently, or where the annotator's label rests on
  the approach. B and its variant add disagreements wherever
  L2's penultimate chord is not a dominant, including where L2 is the one in error. Which of the two effects is larger
  is not known, and a count from the graded labels could not lawfully choose between them without a held-out part
  (#20).
- *Towards the principles.* A is the only answer written from the reference alone. B needs a definition from a
  source not read; C needs a source other than the one you named.
- *Meta level.* The same for all three.
- *What A costs, said plainly.* Under A the DCML vocabulary cannot tell an authentic approach from any other, and it
  can never help to define when a span *"completes a cadential progression"*, because it gives a type at every
  arrival. If a later measurement gives reason to think B agrees better, your ruling of 2026-10-07 opens it for
  investigation (`docs/rules/conventions.md`, lines 328 to 334).

## 4. Question 2 — an arrival on a chord with an applied target

**The case.** DCML has three ways to write a passage that leans on another degree: a change of key; applied chords
(`V7/V`); and slash notation kept through the tonic of the tonicized degree (`I/V`, `i/vi`). The reference reads a
cadence inside such a passage in the tonicized degree's terms: in `iio65/vi V7/vi i/vi` *"the cadential movement
reads as `V7 - i`"*, and *"`I/V` … at the end of an authentic cadence should should be the preferred solution"*
(§1). So under the standard an annotator who hears an authentic cadence onto a tonicized V writes the chord `I/V`
and, with it, an authentic label.

L2 has two ways: a new key for the span, or an applied target. Statement L2-S18 admits both readings of such a place
as rivals (*"V/V in C against V in G … Both readings are admitted"*, L2 lines 806 to 809) [checked]. **Whether L2 can
publish a chord of degree I with an applied target (DCML's `I/V`) is not stated in the places read.** This session
read the statements of the L2 file that define the applied target: the terms table (line 56), L2-S1 (lines 124 to
129), L2-S4 and its rulings (243 to 322), L2-S5 (326 to 342), L2-S14 (661 to 664), L2-S18 (806 to 847) and L2-S27
(1231 to 1249) [checked; found by `git grep` on the latest commit for *applied*, *tonici*, *secondary dominant*,
*new tonality* and *I/V*; eight further lines that the search returned, four of them using *applied* in its
everyday sense, were seen in the search output only]. None says which chords may carry an applied target. One passage
names *"which chords may be applied and how deep"* as part of the admitted chord vocabulary, in a proposal that is
not ruled (lines 1665 to 1666). L2-S18's defense records that one of the published analyses the L2 file cites as
exemplars writes `I/III` (lines 822 to 823). So the answer below has to hold whether or not L2 publishes such chords,
and the open point is carried to you (§8 item 3).

R6, which the ruling of 21:05 applies to this vocabulary by name, is quoted in §0. Its example calls a tonicized IV
that L2 keeps in the old key *IV*. It does not say whether L2 wrote that chord as IV or as I/IV.

**Algorithm:** yes under every answer, as L3's specification defines it: the answer decides the DCML type at an
arrival whose chord carries an applied target.

**A. An applied chord is read in the temporary key of its target**, which is how L2 already counts its degree (§0).
A chord of degree I is a tonic chord and a chord of degree V with a major third is V, with or without an applied
target; the scale degrees of the bass and of the highest pitch are counted in the same temporary key. So an arrival
L2 publishes as `I/V` is *DCML: PAC* or *IAC*, and one it publishes as `V/vi` is *DCML: HC*.
- *Towards the objective.* It gives the type the reference's own remarks imply for its own notation. Where L2
  publishes at the arrival the same chord label the annotator wrote, the type can agree. Where L2 instead writes
  plain V in the old key and the annotator wrote `I/V` with an authentic label, the types disagree, and the cause is
  the two spellings, not the cadence [reading].
- *Towards the principles.* It is written from the source read (#1; the ruling of 21:05, *"from the DCML
  reference"*). It takes L2's four fields as L2 publishes them and revises nothing of L2's. Against it: read to the
  letter, R6's example gives the other answer for a tonicized degree kept in the old key. A therefore adds, for this
  vocabulary only, a sentence on how R6 applies to a chord with an applied target. That is an addition to a ruled
  rule and is yours to make.
- *Meta level:* acts on the analysis.

**B. An applied chord is read by its place in the span's key**, as R6's example reads the tonicized IV. A chord of
degree I applied to a target is the target's chord (`I/V` is V, as the reference says the two have *"exactly the
same meaning"*); every other chord with an applied target is neither a tonic chord nor V. So `I/V` is *DCML: HC*,
`i/vi` is *DCML: DC*, and `V/vi` is *DCML: DC*.
- *Towards the objective.* The same type results whether L2 writes `I/V` or `V`. But where L2 publishes exactly the
  chord the annotator wrote at the end of an authentic cadence, `I/V`, B gives HC against the annotator's authentic
  label, by construction.
- *Towards the principles.* R6 as its example reads; nothing is added to a ruled rule. It follows half of the
  reference's sentence (*"the same meaning"*) and not the other half (*"at the end of an authentic cadence"*).
- *Meta level:* acts on the analysis.

**C. Every chord with an applied target is neither a tonic chord nor V** (the fourth draft's reading). `I/V` is then
*DCML: DC* while plain V at the same place is *DCML: HC*.
- *Towards the objective.* Two spellings the reference calls the same get two types, and neither is the type the
  reference implies. C differs from B at `I/V` only, where B at least gives the type of the chord the reference calls
  its equal.
- *Towards the principles.* No source read supports it; it was a reading of R6 that the third and fourth readers
  refused.
- *Meta level:* acts on the analysis.

**D. Read the chord before:** an arrival on a degree is typed as a tonic of that degree when the chord before it is
applied to it.
- *Towards the objective.* It would give an authentic type where the annotator wrote one and L2 kept plain V. It would
  also give an authentic type to every half cadence that is approached through V/V, a common approach [standard
  harmony; no source fetched], against the annotator's HC.
- *Towards the principles.* It puts a condition on the chord before that the reference does not state as a rule (R3),
  and it is at odds with answer A of question 1.
- *Meta level:* acts on the analysis.

**Recommendation: A.**
- *Towards the objective.* Under A, L3's type can agree with the annotator's when L2 and the annotator write the
  same applied chord at the arrival. B and C give a fixed disagreement there. D can agree there too, and pays for it
  with authentic types at ordinary half cadences.
- *Towards the principles.* A follows the source you named, on a case that source speaks to directly, and takes L2's
  fields as they are. Its price is the added sentence beside R6. B keeps R6 untouched at the cost of typing the
  reference's own example against the reference.
- *Meta level.* The same for all four.
- *What stays open under A.* If L2 never publishes degree I with an applied target, A's first clause never applies
  and A differs from B only on other applied chords at an arrival (`V/vi`: HC under A, DC under B).

## 5. Question 3 — a close with 4̂ then 1̂ in the bass: PC, or the type its final chord gives?

**The case.** PC's line is *"Cadential ending with ^4--^1 in the bass"*. Every such close also fits another line:
PAC's or IAC's if the arrival is a tonic chord (IV to I, iv to i, ii6 to I), DC's if it is another chord (IV to vi6).
It cannot be V, which has no 1̂ among its notes. The reference does not say which line governs. What the sources say
of PC is quoted in §1: *"accepted but should be used with caution"*; *"usually not applicable to 18th-c. music"*;
*"five cadence labels"* over a table of six; and the Mozart paper does not take plagal cadences as a type.

One count is used below and is named for what it is: PC stands 86 times among the 9,662 labels of the corpora the
type share is graded on. It is used only to size the question (under one label in a hundred), not to choose the
rule; the recommendation is the same without it.

**Algorithm:** yes, as L3's specification defines it: the answer decides which DCML type L3 publishes at such an
arrival. Under E it also changes a rule of the measurement.

**A. PC wherever its line fits**, before PAC, IAC and DC.
- *Towards the objective.* At matched pairs it agrees where the annotator wrote PC and disagrees where the annotator
  wrote the final chord's label on such a close. The tutorial's *"usually not applicable to 18th-c. music"* is a
  statement of the standard that bears on this: in that repertoire annotators are told that such an ending usually
  does not get PC. It does not say what the ending gets. If it gets no cadence label, the type share is untouched
  (there is no matched pair). If it gets the final chord's label, A disagrees there. Which of the two annotators did
  is not known.
- *Towards the principles.* It writes PC's line as the reference states it, and the ruling of 21:05 names PC among
  the six types to be written. The precedence over the other lines is a reading (R3 would otherwise apply, as in D).
- *Meta level:* acts on the analysis.

**B. PC is never published**; every close keeps the type its final chord gives.
- *Towards the objective.* It agrees where the annotator wrote the final chord's label and disagrees at every PC
  label (at most 86). If annotators in 18th-century music wrote the final chord's label on such closes, B agrees
  with them there and A does not.
- *Towards the principles.* It turns the sources' advice to annotators (*"with caution"*, *"usually not applicable"*)
  into a rule of *never*, which the sources do not state, and it leaves unwritten one of the six types the ruling
  names. EC is already unwritten, for want of a feature; PC would be unwritten by choice.
- *Meta level:* acts on the analysis.

**C. A, narrowed by a condition the reference does not state.** Four forms were seen:
(C1) PC only onto a tonic chord, a close onto another chord staying DC (the first three drafts' recommendation);
(C2) PC unless bass and highest pitch both close on 1̂, where the close stays PAC;
(C3) PC unless the chord before is a dominant with 4̂ in the bass (V in third inversion, or the leading-tone seventh
chord in second inversion), a form that can be added to A or to C1;
(C4) PC only onto another chord than a tonic.
- *Towards the objective.* Each differs from A on a class of closes for which no count is known. C1 differs on
  closes such as IV to vi6; C2 on plagal closes with 1̂ on top; C3 on irregular resolutions of a dominant; C4 gives up
  every PC label that stands on a tonic chord.
- *Towards the principles.* Each adds a condition the source read does not state (R3). C1 and C3 take the condition
  from other theories of the plagal cadence; C3 also reads the chord before, at odds with answer A of question 1.
- *Meta level:* acts on the analysis.

**D. Type not computable wherever PC's line and another both fit** (R3 read as covering a precedence the source does
not state).
- *Towards the objective.* Every matched pair on such a close is a disagreement (M-S49 (d)), whatever the annotator
  wrote. PC is never published.
- *Towards the principles.* It sets no precedence. But reading 2 of §2.2 settles the same kind of overlap, for HC and
  DC, by reading; R3 applied in this way there would leave every close on V not computable.
- *Meta level:* acts on the analysis.

**E. Both types published where both fit** (*DCML: PC and IAC*).
- *Towards the objective.* Under M-S49 as ratified a pair of types equals no label, so every such pair disagrees. It
  agrees only under a new grading rule that credits either type, which raises a share by answering twice.
- *Towards the principles.* It loses nothing the source states (#12, no information loss) and sets no precedence. It
  needs a change to M-S49, a ratified statement, and it departs from the tutorial's one label per cadence.
- *Meta level:* acts on the analysis and on the measurement's grading rule.

**F. Count first:** count in the corpora how annotators labeled closes with 4̂ then 1̂ in the bass, from their own
chord labels, then choose (#5, gather facts when unsure).
- *Towards the objective.* It would show which answer agrees most with the annotators. A rule chosen that way is
  fitted to the labels, and the type share would then partly measure the fit [reading].
- *Towards the principles (#20, #19).* Lawful only with a held-out part of the corpora declared before counting, and
  a counting tool established before its figure carries load. It needs a Claude Code run, and the type stays ungraded
  until then.
- *Meta level:* acts on a measurement tool first, then on the analysis.

**Recommendation: A.**
- *Towards the objective.* The choice that matters is between A and B, and it turns on a fact not known: what
  annotators wrote on such closes when they did not write PC. Where they wrote nothing, A loses nothing. The stakes
  are small either way: PC is under one label in a hundred.
- *Towards the principles.* A is PC's line as the reference writes it, and the ruling names PC as a type to be
  written. B makes a rule of advice. Each form of C adds an unstated condition. D uses R3 in a way reading 2 does
  not. E changes a ratified grading rule. F is the right course only if the question were worth a held-out count and
  a tool, and at this size it is not [reading].
- *Meta level.* A to D act on the analysis only; E also on the grading; F on a measurement tool first.
- If the measured type share later gives reason to think B agrees better, your ruling of 2026-10-07 opens it for
  investigation, with a held-out part declared first (#20).

## 6. Question 4 — do the DCML types also become evidence for section boundaries?

**The case.** L3 decides sections as well as phrases. Statement L3-S23 lists the evidence for a section boundary in
four families, *"each entering as fitted terms"*, that is, with weights fitted to data. Its family (ii) is *"the type
of the cadence closing the preceding phrase under each declared vocabulary, in view (i), and in view (ii) only once a
measurement establishes it"* (lines 1000 to 1006) [checked]. So once DCML's vocabulary is declared, its view (i)
types (PC, *authentic, bass on 1̂*, *authentic, bass not on 1̂*, HC, DC) enter the evidence for section boundaries
without any further word. The ruling of 21:05 described the change as *"L3 will publish one more cadence-type view …
no existing type, rule or feature changes"* (rulings log, lines 2376 to 2377) and did not name this consequence. The
third reader found it.

**Algorithm:** yes under every answer, as L3's specification defines it. Under X the evidence for section boundaries
gains terms; under Y and Z, L3-S23 (ii), a ratified statement, is amended.

**X. L3-S23 (ii) applies as written.** DCML's view (i) types enter as fitted terms, like the other three
vocabularies'.
- *Towards the objective (#4).* Whether these types help find section boundaries is not known. Under X the fit
  decides it; every weight stands as not established until measured (L3-S23's *Source class* and *Status* fields,
  lines 1026 to 1028) [checked].
- *Towards the principles.* It treats every declared vocabulary alike, as *"no vocabulary is principal"* has it, and
  changes no ratified statement.
- *Meta level:* acts on the analysis.

**Y. DCML's vocabulary is declared for publication and grading only.** L3-S23 (ii) is amended to read *"under each
declared vocabulary other than DCML's"*.
- *Towards the objective.* DCML's view (i) types are computed from the same features as the other vocabularies' and
  partly repeat them, so they add terms to a fit for little new evidence [reading]. Under Y that is settled by
  judgment, not by the fit.
- *Towards the principles.* It makes a declared vocabulary of a second kind and amends a ratified statement with no
  measured reason (your ruling of 2026-10-07: *"An asserted benefit by itself overrides nothing"*,
  `docs/rules/conventions.md`, line 334).
- *Meta level:* acts on the analysis.

**Z. DCML's types enter as candidate terms**, admitted only if a held-out measurement repays them. The L3 file has
this form already for another term: *"enters as a candidate term admitted only if a held-out measurement repays it"*
(line 470, beside statement L3-S9) [checked].
- *Towards the objective.* It keeps the terms out of the fit until they are shown to help, and loses nothing if they
  do.
- *Towards the principles.* It decides by measurement, which Y does not. It still amends L3-S23 (ii) and still sets
  DCML's vocabulary apart from the other three, whose types overlap one another in the same way and enter without
  that test.
- *Meta level:* acts on the analysis.

**Recommendation: X.**
- *Towards the objective.* X and Z both leave the value of the evidence to measurement; Y settles it by assertion.
  The concern behind Y and Z, terms that repeat one another, is real for all four vocabularies, not for DCML's
  alone, and belongs to the fit of the weights, which is an open question of the L3 file already (OQ-L3-11) and must
  declare its number of terms before fitting (#20).
- *Towards the principles.* X is the text in force and keeps the vocabularies equal. Y and Z each need an amendment
  that nothing measured calls for.
- *Meta level.* The same for all three.

## 7. Question 5 — the wordings, and the readings of §2.2 by name

Written for answers A, A, A and X to questions 1 to 4. If you rule otherwise on any of them, the wordings are
rewritten and put to you again. An *edit list* is the file that names each place to change, with its present text
and its new text; Claude Code applies it by tool and it is then verified at the files. The places were found by
search (`git grep` on the latest commit over the five specification files, `FRAMEWORK.md`, `ARCHITECTURE.md` and the
standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, which states the rules and the plan in
force), for *declared vocabular*, *cadence vocabular*, *three cadence*, *three declared*, *fourth cadence*, *DCML
vocabulary*, and in the L3 and measurement-design files also *all three*, *the three*, *other two*, *each declared*,
*every declared* and *none of this vocabulary* on lines that also name a vocabulary, a cadence or a type [checked;
the fourth draft's wider search, which also took the bare word *vocabularies*, found the same places, relayed]. Each
changed sentence keeps its former wording after it in the files' *(was: …)* form, with this ruling as provenance.

**The currently decided method, which this act extends:** three declared cadence vocabularies, each type a function
of L3-S16's features under R1 to R6, their tables beside L3-S17; the cadence graded against DCML's labels by place
only, the types published as counts, until a DCML vocabulary is declared (M-S49 (e)).

By ratifying question 5 you also ratify, by name, readings 1 to 6 of §2.2 and the reading in §2.1 (i) of *"^4--^1 in
the bass"*.

### 7.1 Changes to the algorithm of the analysis (L3)

**(1) L3-S17's statement, lines 718 to 720.** The sentence *"Three cadence vocabularies are declared: Caplin's
typology, as Sears states it; that of Aldwell, Schachter and Cadwallader, *Harmony and Voice Leading* (2011); and
that of Illescas, Rizo and Iñesta (2007, Table 4)."* becomes *"Four cadence vocabularies are declared: Caplin's
typology, as Sears states it; that of Aldwell, Schachter and Cadwallader, *Harmony and Voice Leading* (2011); that of
Illescas, Rizo and Iñesta (2007, Table 4); and that of the DCML annotation standard, as its reference states it."*
(It stands inside a bold run that opens before it and closes two sentences later, at line 721; the bold marks stay
where they are.)

**(2) A new entry beside L3-S17, after line 852**, as an entry of its own (*Beside L3-S17 (the rulings log, <date,
time>)*), not inside the block that carries the ruling of 2026-12-07:

> **4. The DCML annotation standard, as its reference states it** (documentation commit `7b85a06`: the reference's
> *Cadence labels*, lines 707 to 752; its chord syntax, lines 366 to 368 and 391 to 456; its slash notation, lines 226
> to 257 and 323 to 327; the tutorial *The first phrase*, lines 60 to 81 and 96).
>
> The reference gives each label one line of *Usage*, and does not define *tonic chord*, *upper voice* or the type
> names beside the lines: PAC, *"Bass and upper voice
> closing on ^1"*; IAC, *"Bass or upper voice not closing on ^1"*; HC, *"Closing on V"*; DC, *"Ultima not a tonic
> chord"*; EC, *"Cadential goal is cut off from the previous progression and groups forward"*; PC, *"Cadential ending
> with ^4--^1 in the bass"*. The types below are those six lines as read by the ruling named above. Each of the
> following is a reading ratified there, not a statement of the reference:
> - The *ultima* is L3-S10's cadential arrival. The names in the reference's *Cadence type* column (*authentic*,
>   *deceptive*, *plagal*), which the reference does not define, add no condition: nothing is required of the chords
>   before the arrival, except by PC's line.
> - A *tonic chord* is a chord whose degree is I, unaltered, of any quality, on any bass. *V* is a chord whose degree
>   is V, unaltered, whose quality has a major third, with or without a seventh, on any bass.
> - A chord with an applied target is read in the temporary key of its target, in which L2 counts its degree: `I/V`
>   is a tonic chord and `V/vi` is V, as the reference reads its own slash notation (its lines 229 to 232 and 255 to
>   257). This is how rule R6 applies in this vocabulary to a chord with an applied target. Where the target is neither
>   a major nor a minor chord, so that its temporary key is not settled (OQ-L3-1's answer, item 3), the type is *type
>   not computable*.
> - The *bass* is the structural bass of L2's chord. The *upper voice* is the highest sounding pitch at the arrival
>   (L3-S16, feature (6)), L3 reading no other. Their scale degrees, and that of the penultimate chord's bass, are
>   counted in the key in which the arrival chord's degree is counted.
> - Where two lines fit one arrival, PAC and IAC are given only on a tonic chord, HC takes the close on V from DC,
>   and PC takes every close its line fits.
>
> | Type | The arrival's chord | The bass | Top degree (view (ii)) |
> |---|---|---|---|
> | DCML: PC | any | 4̂ under the penultimate chord, then 1̂ at the arrival | — |
> | DCML: PAC | a tonic chord, where PC does not apply | 1̂ | 1̂ |
> | DCML: IAC | a tonic chord, where PC does not apply | 1̂ | other than 1̂ |
> | DCML: IAC | a tonic chord | other than 1̂ | — |
> | DCML: HC | V | — | — |
> | DCML: DC | neither a tonic chord nor V, where PC does not apply | — | — |
> | DCML: EC | not computable (R5) | — | — |
>
> Under view (i) no type is published as PAC or IAC (L3-S17's sentence on view (i); R4): a tonic chord at the arrival,
> where PC does not apply, is published as *DCML: authentic, bass on 1̂* or as *DCML: authentic, bass not on 1̂*,
> names coined for this vocabulary after Caplin's *authentic, root position*. PC, HC and DC are published alike in
> both views.
>
> *Type not computable*, with its reason, is the answer in these cases (L3-S17's Status): the arrival's chord field
> carries a named reason instead of a chord; the arrival's bass is on 1̂ and feature (2) holds no penultimate chord,
> or the penultimate chord field carries a named reason, so that PC can be neither given nor excluded; in view (ii),
> feature (6) carries a named reason at a tonic chord whose bass is on 1̂ and PC does not apply. *None of this
> vocabulary's types* (R2) is never the answer at an arrival: every chord L2 publishes falls under one of the rows PC
> to DC. EC is never published. At a phrase end with no arrival the field reads *no cadence* (L3-S18).

**(3) No text changes at L3-S23 (ii)** (question 4, X). Its words *"each declared vocabulary"* now take in DCML's.
This is an algorithm consequence carried by (1), and the ruling's record names it.

### 7.2 Changes to rules of the measurement (not the analysis's algorithm; they change what is graded or counted)

**(4) M-S49 (c), measurement-design lines 3705 to 3706**, gains after *"so it is graded on the merged share only."*:
*"Under the DCML vocabulary view (i) publishes a tonic chord at the arrival as *DCML: authentic, bass on ^1* or
*DCML: authentic, bass not on ^1*, which the merged share reads as the authentic type; DCML's view (i) is graded on
the merged share only."* Without it no rule says how DCML's view (i) is graded.

**(5) M-S48 (a), lines 3638 to 3639.** *"an arrival that every declared vocabulary types as *none of this
vocabulary's types* (L3-S18)"* becomes *"an arrival that Caplin's, Aldwell, Schachter and Cadwallader's and Illescas,
Rizo and Iñesta's vocabularies all type as *none of this vocabulary's types* (L3-S18); the DCML vocabulary never
gives that answer at an arrival and is left out of this count"*. Unchanged, the count would be zero by construction,
and the mismatch it was ratified to show would be lost (#12).

### 7.3 Documentation only (statements that describe the above are brought up to date; no rule changes)

**(6) The opening of the tables beside L3-S17, lines 801 to 804.** The sentence *"L3 declares three cadence
vocabularies, each type a function of L3-S16's features under rules R1 to R6, as the tables below give them."*
stands under the ruling of 2026-12-07, which declared three, and is left as it is. After *"Two further candidates are
carried, not declared (OQ-L3-2)."* is added: *"(Added, the rulings log, <date, time>: a fourth vocabulary, DCML's, is
declared since; its entry stands after the three tables.)"*

**(7) OQ-L3-2's answer, L3 lines 1656 to 1658** (OQ-L3-2 is the L3 file's answered question on whether one
vocabulary is principal). The sentence of 2026-12-07 beginning *"L3 declares three cadence vocabularies"* is left as
it is, for the same reason. After *"Each one's definitions stand beside L3-S17."* is added: *"(Added, the rulings log,
<date, time>: a fourth is declared, that of the DCML annotation standard, as its reference states it; its definitions
stand beside L3-S17.)"*

**(8) OQ-L3-17, L3 lines 1768 to 1769** (the L3 file's open question on an order of closure strength among cadence
types). *"L3-S17 declares three cadence vocabularies and makes none principal"* becomes the same with *"four"*.

**(9) The entry beside L3-S17 that places six rows, L3 lines 767 to 776.** A *row* is one statement of the project's
older design documents, as the comparison file sets it beside the L3 derivation; these six were adopted as types or
rules *"of the declared vocabularies; each wording written from its source when that vocabulary
is declared"*. The existing paragraph places them for *"all three declared vocabularies"* under the ruling of
2026-12-07 and is left as it is. After it is added: *"*Placed for the DCML vocabulary (the rulings log, <date,
time>):* Row 7.109, the half cadence, is a type (*DCML: HC*). Row 7.110 (i), an inverted or seventh dominant as a half
cadence, holds: *V* takes in every bass and the seventh. Row 7.111, the Phrygian, is no type of its own; the case is
published as *DCML: HC*. Row 7.113, the deceptive, describes a dominant that arrives on the submediant; that case is
*DCML: DC*, and *DCML: DC* is wider, being defined by the arrival's chord alone. Row 7.114 (i), the plagal, describes
a subdominant-family chord moving to the tonic; it is *DCML: PC* only where the bass moves from 4̂ to 1̂, PC being
defined by the bass. Row 7.97 (i), no seventh required for an authentic cadence, holds: nothing is required of the
chord before the arrival."* [checked: the six rows read at `ratification_surfaces/cowork_comparison_l3_reading.md`,
lines 4868 to 4882 and 5116 to 5226.]

**(10) M-S49 (e), measurement-design lines 3719 to 3721.** *"**Ruled: way 1, with way 3 until it is applied (the
rulings log, 2026-12-11, 21:05).** No declared vocabulary is DCML's."* becomes *"**Ruled: way 1, with way 3 until it
is applied (the rulings log, 2026-12-11, 21:05); applied by the L3 act ruled <date, time>, which declares the DCML
vocabulary beside L3-S17.** Before that act no declared vocabulary was DCML's."* M-S49's *Status* field (line 3762)
gains *"; applied (<date, time>)"*.

**(11) Chapter 5's second-portion preamble, measurement-design lines 3377 to 3379.** *"adds a fourth declared cadence
vocabulary at L3, DCML's: an L3 act, changing what L3 publishes, by its own surface, ruling and edit list, not yet
written; until it is applied, way 3 holds."* becomes *"adds a fourth declared cadence vocabulary at L3, DCML's: an L3
act, changing what L3 publishes, ruled <date, time> on its own surface and entered by its own edit list."*

**(12) The same preamble, lines 3403 to 3404.** *"under three declared vocabularies, none principal: Caplin's
typology as Sears states it; Aldwell, Schachter and Cadwallader (2011); and Illescas, Rizo and Iñesta (2007)."*
becomes *"under four declared vocabularies, none principal: Caplin's typology as Sears states it; Aldwell, Schachter
and Cadwallader (2011); Illescas, Rizo and Iñesta (2007); and the DCML annotation standard."*

**(13) The standing file**, §3, lines 172 to 173. *"21:05, a fourth cadence vocabulary, DCML's, to be declared at L3
by an act of its own, not yet worded."* becomes *"21:05, a fourth cadence vocabulary, DCML's, declared at L3 by the
act ruled <date, time> and entered by its edit list in commit `<hash>`."* The sentence before it, which names the L3
file's decided text by its blob, and the plan's line 199 (*"next, the DCML cadence vocabulary for L3"*) are brought
up to date in the same run, once the commit exists.

Left as they are, after reading: the glossary's *type share* (measurement-design line 190), which is conditional and
stays true; M-S49 (e)'s account of the three ways (lines 3728 to 3744), which is the record of the choice;
`FRAMEWORK.md` lines 234 and 638 (*"each declared cadence vocabulary"*), which name no number; the standing file's
line 159, which describes the rulings of 2026-12-07. (The two `FRAMEWORK.md` lines and the standing file's lines 159
and 199 were seen in the search output only.)

## 8. What this act does not decide, and what was found

1. **Not decided:** when a span *"completes a cadential progression"* (L3-S10), open for all four vocabularies;
   establishing view (ii); the two vocabularies the L3 file carries without declaring them, de Clercq's and the
   convention attributed to Kostka and Payne (L3 lines 1659 to 1661) [checked].
2. **Found, not fixed: R5's waiting condition is overtaken in the L3 file.** R5 holds the evaded types not computable
   *"until OQ-L3-5"*. OQ-L3-5 is the L3 file's question on *thematic parallelism* (a relation saying that a stretch
   restates an earlier one), and the file marks it answered since 2026-11-03: L1, the layer below L2, publishes that
   relation (lines 15 and 1683 to 1690) [checked]. No statement read says how an evaded type is then computed. R5 is a
   ruled rule of the algorithm, so this is carried to you as an open point of the L3 file, not fixed as a stale line.
3. **Found, not fixed: the places read in the L2 file do not say which chords may carry an applied target**
   (question 2, where the places are listed). In particular they do not say whether L2 can publish degree I applied
   to a target (`I/V`), or publishes that chord as the target's own (`V`). If it can, L2 has two ways to publish one chord in one key, and nothing read says what
   separates them. An open point of the L2 file, for you.
4. **Found, documentation only:** the L2 terms table (line 56) gives the degree as *"the scale step of the chord's
   root relative to the span's tonality"*, while for an applied chord the degree is counted against the target as a
   temporary tonic (the same line; L3 lines 1640 to 1641). To the next gathered specification-edit list.
5. **Found, not fixed:** the files do not keep *none of this vocabulary's types* (R2) and *no cadence* (L3-S18)
   clearly apart. The measurement-design file writes *"no cadence (none of this vocabulary's types, rule R2)"* (lines
   3407 to 3408) and cites L3-S18 for *none* (line 3639); R2 and L3-S18's defense each claim de Clercq's *NC* (L3
   lines 786 and 861). The new block is consistent with either reading. An open point of the L3 file, for you.
6. **Offered, not put:** a breakdown of the *right place, wrong type* pairs by the two types (L3's and the
   annotator's) and by L2's spelling of the arrival chord. It would show how much of the disagreement comes from
   §2.1 (c) and from questions 1 and 2. M-S49 (a) publishes only their count. Nothing here depends on it.
7. **Not checked:** the measurement-design glossary's *documentation version 2.3.0* for commit `7b85a06` (line 126);
   whether the Mozart corpus version that the corpus check counted is the one the measurement holds; the reference
   outside the ranges named in the banner; the paper.

## 9. Check record

- **The four earlier drafts and their readers** (2026-12-12): 18, 21, 16 and 11 findings, word for word in the four
  findings files under `records/cowork/l3_dcml_vocabulary/`.
- **The fourth reader's 11 findings, and what this draft does with each.**
  1. The basis claimed more than the rules say: accepted. No rule is said to decide the readings; §2.2 names them.
  2. Item (g): accepted on all four points. It is question 2; the reference's lines 243 to 257 are quoted for what
     they say; the L2 point was read at the L2 file and found open (§8 item 3); L2's degree is given in one sense
     (§0).
  3. The block's missing cases: written in (§7.1 (2), last paragraph); the heading of the old item (d) and edit (9)
     now agree with the table; the block quotes the six lines itself.
  4. View (i) against line 716: the ruled sentence is followed (reading 5), so no contradiction is left in the file;
     that no measured value changes is stated.
  5. Question 3 (PC): the tutorial's statement is weighed under A; the count 86 is named as a count from the graded
     corpora; the analogy with HC and DC is dropped; PC yielding to PAC is form C2; the dominant condition is form C3
     of A and of C1; the recommendation was made again.
  6. Question 4: the middle alternative Z is added; *families* is used.
  7. Item (d): it is question 1; the ground that it would *"decide a second time"* is given under B with the
     admission that the three tables do the same; the overstatement about the three tables is corrected.
  8. Edit (6) of the fourth draft (now (5)) says *never gives that answer*; the silent span is no longer the example;
     the two outputs *none* and *no cadence* are §8 item 5.
  9. The edit list: rows read (9); the sentences of 2026-12-07 are left and dated additions made ((6), (7), (9));
     the bold run and line ranges of the old (1) and (2) corrected; (13) has a wording.
  10. Smaller points: the fourth example is no longer counted; the tutorial's table is described; the claims about
      version numbers and about L3-S16's features are dropped or cited; *structural bass* is cited; minor v has its
      alternative; `ii` in the old option H is gone with the narrower form; *three tolerances*.
  11. Plain words: each identifier is explained where it first stands; the coined names are said to be coined.
- **This session's own check of this draft** is recorded in the handover file `records/cowork/progress.md` when the
  session closes.
