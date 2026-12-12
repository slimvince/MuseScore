# Decision surface — the fourth cadence vocabulary at L3, DCML's (the L3 act owed by the ruling of 2026-12-11, 21:05), 2026-12-12

> **STATUS: FOURTH DRAFT, NOT READY — NOT TO BE PUT TO THE USER AS IT STANDS.** Checked by a fourth fresh reader, whose
> 11 findings are recorded word for word in
> `records/cowork/l3_dcml_vocabulary/surface_fourth_reader_findings_2026_12_12.md`, none yet worked in. The reader
> found no misquoted source text. Its main findings: §2's "basis" claims more than the three rules it cites say, and
> §2 (d), (f), (g) and (j) are readings with real alternatives, not decided by rules in force; (g) rests on an
> unchecked point about L2 and misdescribes reference lines 247 to 257; the new block (§5.1 (3)) is silent where the
> penultimate chord or feature (6) is missing; question 1 omits the tutorial's own statement against PC in
> 18th-century music; question 2 lacks a middle alternative. The text below is the draft as that reader checked it
> (its "S" line numbers are eight lower than this file's lines from here on, the banner having grown by eight lines).
>
> **Written by:** Cowork, the session started 16:40 on 2026-12-12 (Stockholm), model `claude-fable-5-2`, on
> `records/cowork/progress.md` ("Next", item 1). Written new against the sources, not as a repair of the third draft.
> The three earlier drafts (two `claude-opus-5-5` sessions) and their three readers' findings are kept under
> `records/cowork/l3_dcml_vocabulary/`. What this draft does with the third reader's 16 findings is in §7.
>
> **The act** is the one the rulings log's entry of 2026-12-11, 21:05 calls for: *"L3 is to declare a fourth cadence
> vocabulary, DCML's, its six types (PAC, IAC, HC, DC, EC, PC) written from the DCML reference as functions of L3-S16's
> features under rules R1 to R6 … The vocabulary's own table and wordings are not written by this ruling: they are a
> further L3 act, with its own surface, ruling and edit list."* [checked: the log, lines 2368 to 2373]
>
> **What is quoted, and at which object.** Five files of the repository, each hashed on disk by this session and equal
> to its blob at the latest commit `4ee2f51e8a` [checked: `git hash-object`, `git rev-parse`] (a *blob* is git's
> fingerprint of a file's exact content): the L3 specification `cowork_derived_specification_l3_2026_11_08.md`
> (`56c07cd70a…`); the measurement-design specification `cowork_derived_specification_measurement_design_2026_12_09.md`
> (`139906b4…`); the L2 specification `cowork_derived_specification_l2_2026_10_10.md` (`508b4e0d…`); the rulings log
> `records/cowork/rulings/cowork_rulings_log.md` (`3d63a247…`); `docs/rules/conventions.md` (`f6981483…`). Five files of
> the external research archive under `C:\s\ms-antigravity\academia_chat_2026-12-11\ch5-q2\sources\` (outside git;
> *Academia* is the records' name for the external research assistant that gathered them), each pinned by the first 16
> hexadecimal digits of its SHA-256, recomputed by this session on the staged copies [checked]: the DCML reference
> `q2-dcml-standards-7b85a06-reference.rst` (`e691e74d3f34b238`, read whole); the DCML tutorial
> `q2-dcml-standards-7b85a06-first_phrase.rst` (`3e00498f4a6f693a`, lines 1 to 125 read); the corpus README
> `q2-mozart_piano_sonatas-v1.0-cadences-README.md` (`40b9a9dacfc88c83`, read whole); Academia's corpus check
> `q2-derived-corpus-checks.txt` (`94ca6326e788d44d`, read whole; its counts not re-run); and the paper Hentschel,
> Neuwirth and Rohrmeier 2021, *The Annotated Mozart Sonatas: Score, Harmony, and Cadence*, *Transactions of the
> International Society for Music Information Retrieval* 4(1), pp. 67 to 80
> (`q2-hentschel-neuwirth-rohrmeier-2021-annotated-mozart-sonatas.pdf`, `1ed99baa4739868a`), read at the lines named
> below in text extracted with `pdftotext -layout` version 24.02.0; its page numbers are the third reader's reading of
> the running heads [relayed].
>
> **DCML** is the Digital and Cognitive Musicology Lab, whose published annotation standard (a *reference* and a
> *tutorial*) the graded corpora are written in. The two files state no version number themselves; `7b85a06` is the
> documentation commit in their file names. The measurement-design glossary (line 126) calls the same commit
> *documentation version 2.3.0*, which this session did not check.
>
> **Labels**, on claims that carry a decision: [checked] read at the object by this session; [relayed] taken from a
> record or a reader's report without re-reading the object; [reading] this session's inference, yours to overrule.
>
> **Principles cited by number** (`CLAUDE.md`): #1, build only on established fact and theory; #4, the long-term goal
> of maximum-precision inference; #5, investigate when facts may be scarce; #12, no information loss; #17 (d), a
> stand-in for a quantity is itself a premise to be stated; #19, a measurement tool or recorded figure is trusted only
> once positively established; #20, no value is graded on data that helped fit it.
>
> **The form.** Three questions, each put alone in a later turn. Question 1 (§3) and question 2 (§4) each change the
> algorithm as L3's specification defines it and leave a real choice. Question 3 (§5) ratifies the wordings, with the
> readings of §2 that they carry. §2 holds what the rules in force already decide; it is shown with its reasoning so
> that you can overrule any of it.

## 0. What is being decided, from the beginning

**The layers.** The analysis is built in layers. L2 decides the *harmonic spans*: stretches of music that carry one
key and one chord. It publishes each chord in four fields [checked: L2 specification, line 56]: the *degree*, the
scale step of the chord's root in the span's key, with any alteration (♭II, ♯IV); the *quality* (major, minor,
diminished, augmented, and the seventh-chord and augmented-sixth qualities); the *figure*, which chord member is in
the bass; and the *applied target*, for an applied chord such as V/V the degree it is applied to. L3, above L2,
decides where phrases end. Where the L2 span sounding at a phrase end *"completes a cadential progression"*, L3
publishes a *cadential arrival*, the start of that span (statement L3-S10, L3 specification lines 480 to 486). At each
arrival L3 publishes the cadence's *features* (L3-S16, lines 667 to 675). Two of them matter here: feature (2), the
chords of the last spans, normally the final and the penultimate, each with L2's four fields; and feature (6), the
scale degree of the highest sounding pitch at the arrival.

In this surface a Roman numeral (I, V, vi) names a chord by its degree, and a number with a caret (1̂, 4̂) names the
scale degree of one note, the bass note or the highest pitch.

**Cadence types as views.** L3 does not pick one theory of cadences. Under each *declared vocabulary* it publishes the
cadence's type, each type a fixed function of the features, and no vocabulary is principal (L3-S17, lines 715 to 721).
Three are declared now: Caplin's typology as Sears's 2016 thesis states it; that of Aldwell, Schachter and
Cadwallader's textbook; and that of Illescas, Rizo and Iñesta's 2007 paper. Their tables stand at lines 800 to 852. Six
rules govern every declared vocabulary (lines 777 to 799) [checked]:
- **R1.** Every type carries its vocabulary's name (*Caplin: perfect authentic*).
- **R2.** A cadence that matches no type of a vocabulary is published as *none of this vocabulary's types*.
- **R3.** Where the source read does not state a case, the type is *type not computable: the source read does not
  state this case*, and is never filled by analogy.
- **R4.** In *view (i)* (below), a type whose definition needs the highest pitch is published as what the chords
  establish, with the type that needs the melody marked *type not computable*.
- **R5.** Types defined by what the music does instead of arriving (Caplin's evaded and abandoned cadences) are *type
  not computable* *"until OQ-L3-5"* (see §6, item 2, on that condition).
- **R6.** Degrees are read in the key of the arrival span, as L2 decides it. R6's own example: *"a tonicized IV that
  L2 does not read as a new key is IV"*.

Beside them, L3-S18 (lines 856 to 872): at a phrase end where no type of a vocabulary applies, that vocabulary's
cadence field reads *no cadence*, which is distinct from *type not computable*.

**The two views.** Each vocabulary publishes its perfect/imperfect split twice. *View (i)* reads the chords and their
bass only. *View (ii)* also reads feature (6), the highest pitch. View (ii) is marked *not yet validated*: nothing may
rest on it until a measurement establishes it. The split is *"computable wherever its features carry values; type not
computable only where a feature is missing"* (L3-S17's Status, line 741) [checked].

**Why a fourth vocabulary.** The measurement grades L3's cadences against human annotations written under DCML's
standard, whose reference gives six cadence labels: PAC, IAC, HC, DC, EC and PC. The three declared vocabularies
define their types differently from DCML. You ruled on 2026-12-11 at 21:05 that the type is compared, label for
label, with a DCML vocabulary declared at L3 (*"way 1"*), and that until it is declared only the cadence's place is
graded and the types are published as counts (*"way 3"*).

**How the type is graded** [checked: measurement-design specification, statements M-S48 and M-S49, lines 3631 to
3767]:
- M-S48 pairs L3's arrivals with the annotators' cadence labels by place. A *matched pair* is an arrival and a label
  within a fixed tolerance of each other. An arrival with no label near it, or a label with no arrival near it, is a
  miss of place and never reaches the type.
- M-S49 (a): the *type share* is the matched pairs whose types agree, over all matched pairs.
- M-S49 (b): *"The DCML type is the label as the reference defines it"*, and it quotes as the definitions the six
  lines of the reference's table that §1 quotes below.
- M-S49 (c): beside the type share stands the *authentic-merged type share*, the same comparison with PAC and IAC
  read as one authentic type, because their split needs view (ii).
- M-S49 (d): at a matched pair, *type not computable* and *none of this vocabulary's types* both count as a
  disagreement. Beside each share, the share over the matched pairs where a type was computed is also published, with
  the count of declines.

## 1. What the DCML sources say

**The reference.** Cadences *"are marked on the ultima"*, the final chord, *"with one of the following labels"*
(lines 710 to 711), and the labels are given as one table (lines 717 to 731), quoted in full:

| Label | Cadence type | Usage |
|---|---|---|
| PAC | Perfect authentic cadence | Bass and upper voice closing on ^1 |
| IAC | Imperfect authentic cadence | Bass or upper voice not closing on ^1 |
| HC | Half cadence | Closing on V |
| DC | Deceptive cadence | Ultima not a tonic chord |
| EC | Evaded cadence | Cadential goal is cut off from the previous progression and groups forward |
| PC | Plagal cadence | Cadential ending with ^4--^1 in the bass |

Around it [checked, at the lines named]:
- PC *"is accepted but should be used with caution. It remains debated for which repertoires plagal cadences
  constitute an appropriate analytical category"* (lines 735 to 737).
- A suspended ultima is labeled at its completion (lines 739 to 741). A cadence label is repeated at every repetition
  of a cadential pattern (lines 748 to 752).
- Chord syntax: a single numeral is a major (upper case) or minor (lower case) triad in root position (lines 366 to
  368); the triad and seventh-chord tables (lines 391 to 443) write the major and augmented triads and the dominant,
  augmented-minor, major and augmented-major seventh chords in upper case, and the others in lower case.
- Tonicization. A slash writes a chord in relation to another degree without changing the key (lines 323 to 327). A
  brief tonicization is kept in slash notation over several chords, as in `iio65/vi V7/vi i/vi`, where *"the final
  `i/vi` is equivalent to `vi` but better conveys the tonicization"*; a change of key is written *"only when the music
  genuinely stays in the new key"* (lines 226 to 233). And: *"`I/V` has exactly the same meaning as `V` and, at the end
  of an authentic cadence should should be the preferred solution"* (lines 255 to 257; the doubled word is the
  source's).
- The reference does not say what makes a cadence, and does not define *authentic*, *deceptive*, *plagal*, *tonic
  chord* or *upper voice*. The word *authentic* occurs outside the table once, in the `I/V` sentence.

**The tutorial** (same documentation commit) [checked: lines 26 to 27, 60 to 81, 96]: *"Every time you spot a
complete or attempted cadence, please mark its ultima with one of these five cadence labels"*, followed by the same
table with six rows; its PC line adds *"(usually not applicable to 18th-c. music)"*; *"many phrases end without a
cadence"*; *"Uppercase numerals express a major third, lowercase numerals a minor third"*.

**The corpus paper** (Hentschel, Neuwirth and Rohrmeier 2021), on one DCML corpus, Mozart's piano sonatas [checked:
the paper's text at the lines named]:
- p. 67 (text lines 50 to 54): the chord and phrase labels *"follow the DCML harmonic annotation standard, whereas the
  cadence labels are based on the typology and definitions by Caplin (2004) and Rohrmeier and Neuwirth (2015)"*.
- p. 70 (lines 232 to 254): the cadence labels were made *"independently of, and without considering, the harmonic
  annotations"*; the typology operates *"with five labels"*; *"we do not assume plagal and contrapuntal cadences to be
  genuine cadence types"*.
- p. 77 (lines 783 to 795): the typology *"depends on many more criteria than those explained above"*, which annotators
  *"likely apply … implicitly"* and which are *"difficult to define or enumerate … beforehand"*.
- p. 75, Table 3 (lines 636 to 685), the chord labels standing at each cadence label: PAC on `I` or `i`; IAC on `I`
  (62) or `i` (7); HC on `V`, `V6` or `V7`; DC on `vi`, `viio6/V`, `VI`, `V43/V`, `Ger6` and `vi (6)`; EC on
  seventeen different chords, `I6` (22) and `i6` (2) among them. So in that corpus no authentic label stands on an
  inverted tonic. **No reading in this surface rests on Table 3**: the corpus is one the measurement grades, and a rule
  of the vocabulary chosen from its counts would be fitted to the data it is graded on (#20).

**The corpus README** (lines 5 and 14) lists five labels and gives no definitions [checked].

**The counts held** [checked: Academia's corpus check, lines 2 to 13; the check itself not re-run]: 9,662 cadence
labels in the 28 corpora of the Distant Listening Corpus file (version 3.2), the Mozart sonatas among them: PAC 4,667,
HC 2,614, IAC 1,616, EC 279, DC 195, PC 86, and 205 half cadences with a suffix (`HC.SIM` and three others), which
M-S49 (b) reads as HC.

**What this leaves open.** (1) The table gives labels to cadences its annotator has already spotted; when a
progression is a cadence, it does not say. (2) Read word for word, the six *Usage* lines overlap: a close on V fits
HC's line, DC's line (*"not a tonic chord"*) and IAC's line (the bass is not on 1̂); a close with 4̂ then 1̂ in the bass
fits PC's line and also PAC's, IAC's or DC's. (3) The reference and the Mozart paper do not describe one typology:
the reference has six labels and its IAC line takes a bass that is not on 1̂; the paper has five, follows Caplin, and
has no authentic label on an inverted tonic.

## 2. What the rules in force already decide

**The basis.** The six types are defined by the six *Usage* lines, and by nothing the reference does not state. Three
things in force say so: the ruling of 21:05 writes the types *"from the DCML reference"*; M-S49 (b), which you
ratified on 2026-12-11 at 21:08, says the DCML type *"is the label as the reference defines it"* and quotes the six
*Usage* lines as the definitions; and R3 forbids filling a case the source does not state. So the names in the *Cadence
type* column (*authentic*, *deceptive*, *plagal*), which the reference does not define, add no condition, and neither
does the Mozart paper's typology, which is another source about one corpus. This basis does not lean on any count,
ruled or not.

**What the type share can and cannot show** (#17 (d)). The objective (#4) for this vocabulary is that the type L3
publishes is the label DCML's standard gives the cadence. The type share checks that against what annotators wrote.
It stands in for the objective only as far as the annotators followed the reference, and §1 shows that for the Mozart
corpus they followed a typology that differs from it. A disagreement that comes from that difference will sit in the
type share beside L3's own errors [reading].

**A dependency every item shares.** The DCML type is given at L3's arrivals. L3-S10 publishes an arrival where a span
*"completes a cadential progression"*, and no statement read defines when it does (M-S48 (a) says the same, lines 3640
to 3641) [checked]. That point is open for all four vocabularies and is not decided here. It weighs most on DCML's:
the other three answer *none* or *not computable* where the chords before the arrival do not fit, while the DCML
vocabulary below types every arrival by its final chord.

- **(a) Where the type is given.** At L3's published arrivals. Every DCML type is read off the arrival's chord, so at a
  phrase end with no arrival no DCML type applies and the DCML field reads *no cadence* (L3-S18). That meets the
  tutorial's *"many phrases end without a cadence"*. Nothing is said here about the other three vocabularies.
- **(b) PAC and IAC are given only on a tonic chord; HC on V; DC on any other chord** [reading]. Read word for word
  the lines overlap (§1). They are read here so that each of the four labels keeps cases and no arrival gets two: DC's
  line draws the line at the tonic chord, so PAC and IAC lie on the tonic-chord side of it; HC's line, the narrower
  one, takes the close on V away from DC's. The alternative, reading each line alone, would leave HC and DC without
  cases of their own.
- **(c) A tonic chord at the arrival with its bass on another degree than 1̂ (an inverted tonic) is IAC.** IAC's line
  says so: the bass is *"not closing on ^1"*. M-S49 (e), ratified, already reads it so: *"DCML's IAC covers a bass
  not closing on ^1"* (line 3725) [checked]. *The alternative:* follow the Mozart paper's Caplin-based typology, in
  which an authentic cadence ends on a root-position tonic, and publish *type not computable* on an inverted tonic.
  It takes the definition from another source than the one the ruling names, and R3 allows *not computable* only
  where the source read does not state the case; the reference states this one. *The consequence you should see:*
  where annotators followed the paper's typology, an arrival on an inverted tonic will be typed *DCML: IAC* against a
  label of EC or against no label. The alternative would not mend that: *not computable* is a disagreement at every
  matched pair, whatever the annotator wrote (M-S49 (d)).
- **(d) Nothing is required of the chord before the arrival, except PC's bass.** No *Usage* line names the chord
  before, except PC's. *The alternative:* read *authentic* and *deceptive* as terms of art and require a dominant
  before the arrival for PAC, IAC and DC, publishing *none* or *not computable* otherwise. It adds a condition the
  reference does not state (R3, and the basis above), and it would decide a second time, inside one vocabulary,
  whether the chords before make a cadence, which is L3-S10's decision for every vocabulary [reading]. *The
  consequences you should see:* an arrival on I reached from vi, with bass and highest pitch on 1̂, is *DCML: PAC*,
  where Illescas's table calls the progression plagal (L3 line 846); an arrival on ii is *DCML: DC*. Whether such
  arrivals are published at all hangs on L3-S10's open criterion (the dependency above). The three places where the
  reference writes out the chords of a cadence each have a dominant before the tonic (lines 229 to 231, 329, 630 to
  631); they are examples and state no requirement.
- **(e) A tonic chord** is a chord whose degree is I, unaltered, with no applied target, of any quality, on any bass:
  the chords the standard writes with the numeral I or i [reading, from the chord syntax, lines 366 to 368 and 391 to
  443]. A chord on the first degree that L2 publishes as applied to another degree (V7/IV) is not a tonic chord; the
  standard writes it as a secondary dominant (lines 452 to 456).
- **(f) V** is a chord whose degree is V, unaltered, with no applied target, whose quality has a major third (the
  major and augmented triads and the seventh chords built on them), on any bass: the chords the standard writes with
  the upper-case numeral V [reading, from the same lines and the tutorial's line 96]. So a close on a minor chord on
  the fifth degree (v) is not *"Closing on V"* and is DC by (b). The reference's `I(-3)`, a chord whose third is
  missing and not implied (lines 662 to 666), has no counterpart among the qualities L2 publishes (L2 line 56), so
  nothing is written for it.
- **(g) Tonicized degrees and applied chords follow R6.** DCML has three ways to write a passage that leans on
  another degree: applied chords, slash notation over several chords (`I/V`, `i/vi`), and a change of key. L2 has two:
  an applied target, or a new key for the span. R6, which the ruling of 21:05 applies to this vocabulary by name,
  reads degrees in the key L2 decides, and its own example, the tonicized IV, is a case of this kind. So an arrival that a DCML annotator would
  write `I/V` at the end of an authentic cadence is a tonic chord where L2 reads the key of V for the span, and is V,
  typed *DCML: HC*, where L2 keeps the home key. A chord with an applied target at the arrival (`V/vi`) is neither a
  tonic chord nor V, and is typed *DCML: DC*. *The alternatives:* type an arrival authentic when the chord before is
  applied to it, or type an applied chord by its own numeral (`V/vi` as HC). Neither is stated by the reference as a
  rule, which leaves the choice between `V` and `I/V` to the annotator's judgment of the wider passage (lines 247 to
  257), and R6 as ruled
  reads the degree in L2's key; the first would also retype every half cadence that is approached through V/V
  [reading; that approach is standard harmony, no source read for it]. *The consequence you should see:* where the
  annotator wrote a slash-notation tonic with an authentic label and L2 keeps the home key, the types disagree, and
  the cause is the difference between DCML's three ways and L2's two, not the cadence [reading].
- **(h) "Upper voice"** is read as the highest sounding pitch at the arrival (feature (6)). L3 reads no other upper
  voice: it never names a voice *soprano* or *melody* and never identifies a structural melody (the rulings beside
  L3-S16, lines 702 and 704) [checked]. So the split of PAC from IAC on a tonic chord with its bass on 1̂ lives in
  view (ii) and carries *not yet validated*. Where the highest pitch at the arrival is itself a suspension that
  resolves to 1̂, feature (6) reads the suspended pitch and view (ii) gives IAC, while the annotator, who labels at the
  completion, may have heard the upper voice close on 1̂; that is feature (6)'s matter, shared by every vocabulary
  [reading].
- **(i) "In the bass"** is the bass note of L2's chord, which follows from its degree, quality and figure; for PC the
  chord before the arrival is feature (2)'s penultimate chord [reading].
- **(j) View (i).** A tonic chord whose bass is not on 1̂ is *DCML: IAC* in both views: the bass alone meets IAC's
  line, no feature it needs is missing, and L3-S17's Status allows *not computable* only where one is. A tonic chord
  with its bass on 1̂ is published in view (i) as *DCML: authentic, bass on 1̂*, with PAC and IAC *type not computable:
  view (i) does not read the highest sounding pitch* (R4), the form Caplin's table uses (*authentic, root position*,
  line 819). L3-S17 also carries the ruled sentence that where a vocabulary's definition of perfect and imperfect
  *"needs the melody"*, view (i) *"never publishes it as that vocabulary's perfect or imperfect type"* (line 716). It
  is read here case by case: under DCML's lines the split needs the melody only where the bass is on 1̂ [reading; if
  you read that sentence as barring *DCML: IAC* from view (i) altogether, say so].
- **(k) EC is not computable.** Its line, *"groups forward"*, defines it by what follows the arrival, which is R5's
  kind of type and which no feature of L3-S16 holds [reading]; M-S49 (e) says the same, that EC *"is no more
  computable from L3-S16's features than an evaded cadence is under rule R5"* (lines 3733 to 3734, itself labeled a
  reading) [checked]. So EC is never published, and an arrival that an annotator labeled EC is typed by its chord and
  disagrees.
- **(l) *None of this vocabulary's types* does not occur at an arrival.** By (b), every chord L2 publishes at an
  arrival is a tonic chord, V, or another chord [reading, from L2's four fields]. Where the arrival's chord field
  carries a named reason instead of a chord (L2-S44's *"silent"*, L2 lines 2022 to 2026), a feature is missing and the
  type is *not computable* (L3-S17's Status).
- **(m) A suspended ultima.** The type is read from the arrival span as L2 decides it, the suspension being an
  assignment to that span (L3-S10's defense, lines 492 to 493, which relays L2's statement L2-S14). Where the label stands in time against the arrival is
  M-S48 (e)'s matter (the place), not the type's.

## 3. Question 1 — a close with 4̂ then 1̂ in the bass: PC, or the type its final chord gives?

**The case.** PC's line is *"Cadential ending with ^4--^1 in the bass"*. Every such close also fits another line:
PAC's or IAC's if the arrival is a tonic chord (IV to I, iv to i, ii6 to I), DC's if it is another chord (IV to vi6).
It cannot be V, which has no 1̂ to put in the bass. The reference does not say which line governs. What the sources
say of PC: *"accepted but should be used with caution"*, debated by repertoire (the reference); *"usually not
applicable to 18th-c. music"*, and *"five cadence labels"* over a table of six (the tutorial); not a genuine type in
the Mozart paper's typology. PC stands 86 times among the 9,662 labels counted. How annotators labeled other closes
with 4̂ then 1̂ in the bass is not known. This is unlike the overlap of HC and DC in §2 (b), where the other reading
would empty a label that stands 2,614 times: a PC that is rare or empty is something the sources themselves
contemplate.

**Algorithm:** yes, as L3's specification defines it: the answer decides which DCML type L3 publishes at such an
arrival. Under G it also changes a rule of the measurement.

**A. PC wherever its line fits**, over PAC, IAC and DC.
- *Towards the objective (#4).* Publishes the label the reference's narrower line gives. At matched pairs it agrees
  where the annotator wrote PC and disagrees where the annotator wrote PAC, IAC or DC on such a close; the first
  count is at most 86, the second is not known.
- *Towards the principles (R3; M-S49 (b)).* Applies PC's line whole, as §2 (b) applies HC's line over DC's. The
  precedence is a reading; the reference does not state it.
- *Meta level:* acts on the analysis.

**B. PC only onto a tonic chord**; a close onto another chord stays DC.
- *Towards the objective.* As A, except on closes onto another chord than a tonic (IV to vi6), where it gives DC. No
  count of such closes is known.
- *Towards the principles.* Adds a condition, a tonic chord at the arrival, that PC's line does not state (R3).
- *Meta level:* acts on the analysis.

**C. PC only onto another chord than a tonic**; PAC and IAC keep every close onto a tonic chord.
- *Towards the objective.* On closes onto a tonic chord it gives PAC or IAC, so it disagrees wherever the annotator
  wrote PC there.
- *Towards the principles.* Adds the opposite condition, also unstated (R3), and leaves PC with closes such as IV to
  vi6 only.
- *Meta level:* acts on the analysis.

**D. Type not computable wherever PC's line and another both fit** (R3 read as covering a precedence the source does
not state).
- *Towards the objective.* Every matched pair on such a close is a disagreement (M-S49 (d)), whatever the annotator
  wrote. PC is never published.
- *Towards the principles.* Sets no precedence. But §2 (b) settles the same kind of overlap, for HC and DC, by
  reading; applied there too, this reading of R3 would make every close on V not computable [reading].
- *Meta level:* acts on the analysis.

**E. PC is never published**; every close keeps the type its final chord gives.
- *Towards the objective.* Agrees where the annotator wrote the final chord's type; disagrees at every PC label, at
  most 86.
- *Towards the principles.* Turns the sources' advice to annotators (*"with caution"*, *"usually not applicable to
  18th-c. music"*) into a rule, and leaves unwritten one of the six types the ruling of 21:05 names.
- *Meta level:* acts on the analysis.

**F. Count first**: count in the corpora how annotators labeled closes with 4̂ then 1̂ in the bass, from their own
chord labels, then choose (#5).
- *Towards the objective.* Would show which answer agrees most with the annotators. But a rule chosen that way is
  fitted to the labels, and the type share would then partly measure the fit instead of L3 [reading].
- *Towards the principles (#20, #19).* Lawful only with a held-out part of the corpora declared before counting, and a
  counting tool established before its figure carries load; a Claude Code run. Until then way 3 holds.
- *Meta level:* acts on a measurement tool first, then on the analysis.

**G. Both types published where both fit** (*DCML: PC and IAC*).
- *Towards the objective.* Under M-S49 as ratified a pair of types equals no label, so every such pair disagrees. It
  agrees only under a new grading rule that credits either type, which raises a share by answering twice.
- *Towards the principles (#12).* Loses nothing the source states and sets no precedence; needs a change to M-S49, a
  ratified statement, and departs from the tutorial's one label per cadence.
- *Meta level:* acts on the analysis and on the measurement's grading rule.

**H. PC onto a tonic chord unless the chord before is a dominant** (V or a chord on the seventh degree: V42 to I,
viio43 to I); then the close keeps PAC or IAC. A narrower form names the chords allowed before instead (IV, iv, ii); the two
differ only on rarer chords with 4̂ in the bass, such as ♭II6.
- *Towards the objective.* Differs from B only where a dominant with 4̂ in the bass moves to a bass on 1̂. V42 regularly
  resolves to I6, bass on 3̂, so such closes are irregular [reading: standard harmony, no source read]; no count is
  known.
- *Towards the principles.* Puts a condition on the chord before that the reference does not state, against R3 and
  against §2 (d).
- *Meta level:* acts on the analysis.

**Recommendation: A.**
- *Towards the objective.* Only A, B and H can agree with the PC labels the annotators wrote on closes onto a tonic
  chord; C, D and E cannot, and G cannot under the ratified grading. Whether more pairs are lost where annotators
  wrote another label on such a close is not known, and no fact read says so. Among A, B and H the differences lie on
  cases with no known count.
- *Towards the principles.* A is PC's line as the reference writes it, read the way §2 (b) reads HC's. B, C and H
  each add a condition the reference does not state. D uses R3 here in a way §2 (b) does not use it. E leaves out a
  type the ruling names. F fits the vocabulary to the labels it is graded on unless a held-out part is declared
  first. G changes a ratified grading rule.
- *Meta level.* A to E and H act on the analysis only; F acts on a measurement tool first; G also on the grading.
- The three earlier drafts recommended B. Their grounds were that other theories put a plagal cadence on a tonic
  chord, which reads another theory's condition into DCML's line, and that B *"keeps DC's definition whole"*, which
  HC's precedence over DC in §2 (b) does not do either. If a later measurement gives reason to think another option
  agrees better, your ruling of 2026-10-07 opens it for investigation (`docs/rules/conventions.md`, lines 327 to 334);
  a change made from the graded labels would then need a held-out part declared first (#20).

## 4. Question 2 — do the DCML types also become evidence for section boundaries?

**The case.** L3 decides sections as well as phrases. Statement L3-S23 lists the evidence for a section boundary, each
kind *"entering as fitted terms"*, that is, with weights fitted to data. Its kind (ii) is *"the type of the cadence
closing the preceding phrase under each declared vocabulary, in view (i), and in view (ii) only once a measurement
establishes it"* (lines 1000 to 1006) [checked]. So once DCML's vocabulary is declared, its view (i) types (PC, IAC on
an inverted tonic, *authentic, bass on 1̂*, HC, DC) enter section-boundary evidence without any further word. The
ruling of 21:05 described the algorithm change as *"L3 will publish one more cadence-type view"* and did not name this
consequence; the three earlier drafts missed it and the third reader found it.

**Algorithm:** yes under both options, as L3's specification defines it. Under X the evidence for section boundaries
gains terms; under Y, L3-S23 (ii), a ratified statement, is amended.

**X. L3-S23 (ii) applies as written**: DCML's view (i) types enter as fitted terms, like the other three
vocabularies'.
- *Towards the objective (#4).* Whether these types help find section boundaries is not known. Under X the fit decides
  it: every weight is fitted and stands as not established until measured (L3-S23's *Source class* and *Status*, lines
  1026 to 1028; OQ-L3-11 is the L3 file's open question on those weights) [checked].
- *Towards the principles (L3-S17; #12).* Treats every declared vocabulary alike, as *"no vocabulary is principal"*
  has it, and changes no ratified statement.
- *Meta level:* acts on the analysis.

**Y. DCML's vocabulary is declared for publication and grading only**: L3-S23 (ii) is amended to read *"under each
declared vocabulary other than DCML's"*.
- *Towards the objective.* DCML's view (i) types are computed from the same features as the other vocabularies' and
  largely repeat them (*authentic, bass on 1̂* beside Caplin's *authentic, root position*; HC beside the half
  cadences), so they add terms to a fit for little new evidence [reading]. Under Y that is decided by judgment; under
  X by the fit, which must declare its budget of terms before fitting (#20).
- *Towards the principles.* Makes a declared vocabulary of a second kind and amends a ratified statement, with no
  measured reason (your ruling of 2026-10-07: an asserted benefit by itself overrides nothing).
- *Meta level:* acts on the analysis.

**Recommendation: X.** Towards the objective, X leaves the value of the evidence to measurement and Y settles it by
assertion. Towards the principles, X is the text in force and keeps the vocabularies equal; Y needs an amendment that
nothing measured calls for. Meta level: the same for both. The case for Y is real but small: fewer terms in a later
fit.

## 5. Question 3 — the wordings

Written for §2 as it stands, question 1 answered A and question 2 answered X. If you rule otherwise, they are
rewritten and put to you again. An *edit list* is the file that names each place to change, its present text and its
new text; Claude Code applies it by tool and it is then verified at the files. The sites were found by search, not by
reading: `git grep` on the latest commit, over the five specification files, `FRAMEWORK.md`, `ARCHITECTURE.md` and the
standing file (`records/cowork/handoff/cowork_rules_and_plan_in_force.md`, which states the rules and the plan in
force), for *declared vocabular*, *cadence vocabular*, *vocabularies*, *three cadence*, *three declared*, *fourth
cadence*, *fourth declared* and *DCML vocabulary*; and over the L3 and measurement-design files also for *all three*,
*the three*, *other two*, *each declared*, *every declared*, *evaded*, *OQ-L3-5* and *none of this vocabulary*
[checked]. The first three patterns also occur in older design documents, register files and the frozen copies under
`tools/audit/derivation_boot_pack/`; those are not edited [reading]. Each changed sentence keeps its former wording
after it in the files' *(was: …)* form, with this ruling as provenance.

**The currently decided method, which this act extends:** three declared cadence vocabularies, each type a function
of L3-S16's features under R1 to R6, their tables beside L3-S17; the cadence's type graded against DCML's labels by
place only, the types published as counts (M-S49 (e), way 3), until a DCML vocabulary is declared.

### 5.1 Changes to the algorithm of the analysis (L3)

**(1) L3-S17's statement, lines 718 to 721.** *"**Three cadence vocabularies are declared: Caplin's typology, as Sears
states it; that of Aldwell, Schachter and Cadwallader, *Harmony and Voice Leading* (2011); and that of Illescas, Rizo
and Iñesta (2007, Table 4).**"* becomes *"**Four cadence vocabularies are declared: Caplin's typology, as Sears states
it; that of Aldwell, Schachter and Cadwallader, *Harmony and Voice Leading* (2011); that of Illescas, Rizo and Iñesta
(2007, Table 4); and that of the DCML annotation standard, as its reference states it.**"* The two sentences after it
stay.

**(2) The opening sentence of the tables beside L3-S17, line 801.** *"**L3 declares three cadence vocabularies, each
type a function of L3-S16's features under rules R1 to R6, as the tables below give them.**"* becomes the same with
*"four"* for *"three"*.

**(3) A new entry beside L3-S17, after line 852**, as an entry of its own (*Beside L3-S17 (the rulings log, <date,
time>)*), not inside the block that carries the ruling of 2026-12-07:

> **4. The DCML annotation standard, as its reference states it** (the reference's *Cadence labels*, lines 707 to 752,
> its chord syntax, lines 366 to 368, 391 to 443 and 452 to 456, and its slash notation, lines 226 to 257 and 323 to
> 327; the tutorial *The first phrase*, lines 60 to 81 and 96; both at documentation commit `7b85a06`). The six types are defined by the six lines of the *Usage* column of
> the reference's table, as M-S49 (b) of the measurement-design specification quotes them. The names in its *Cadence
> type* column, which the reference does not define, add no condition (R3). The types are read off the arrival's chord
> and its bass; PAC and IAC also off the scale degree of the highest sounding pitch at the arrival (L3-S16, feature
> (6)), which is how *"upper voice"* is read, L3 reading no other [reading]; PC also off the bass of the penultimate
> chord (feature (2)). Nothing else is required of the chord before the arrival: the reference's table labels what its
> annotator has judged a cadence, and here that judgment is L3-S10's arrival [reading].
>
> A *tonic chord* is a chord whose degree is I, unaltered, with no applied target, of any quality, on any bass: the
> chords the standard writes with the numeral I or i [reading]. *V* is a chord whose degree is V, unaltered, with no
> applied target, whose quality has a major third, on any bass: the chords the standard writes with the upper-case
> numeral V [reading]. Degrees are read under R6: a chord the standard would write as the tonic of a tonicized degree
> (`I/V`, `i/vi`) is a tonic chord only where L2 reads that degree's key as the span's, and a chord with an applied
> target is neither a tonic chord nor V [reading].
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
> Under view (i), a tonic chord with its bass on 1̂, where PC does not apply, is published as *DCML: authentic, bass on
> 1̂*, with PAC and IAC *type not computable: view (i) does not read the highest sounding pitch* (R4). PC, HC, DC and
> the IAC of a tonic chord whose bass is not on 1̂ are published alike in both views: for that IAC the bass alone meets
> the reference's line, so the split does not need the melody there [reading of L3-S17's sentence on view (i)]. Every
> chord L2 publishes at an arrival falls under one of the rows PC to DC, so *none of this vocabulary's types* (R2) does
> not occur at an arrival; where the arrival's chord field carries a named reason instead of a chord, the type is *not
> computable*. EC is never published. At a phrase end with no arrival the field reads *no cadence* (L3-S18). That PAC
> and IAC need a tonic chord, and that HC takes the close on V from DC, are read from the six lines together
> [reading]; that PC takes every close its line fits is the ruling of <date, time> (question 1 of
> `ratification_surfaces/cowork_l3_dcml_cadence_vocabulary_surface_2026_12_12.md`).

**(4) No text changes at L3-S23 (ii)** (question 2, X). Its words *"each declared vocabulary"* now take in DCML's.
This is an algorithm consequence carried by (1), and the ruling's record names it.

### 5.2 Changes to rules of the measurement (not the analysis's algorithm; they change what is graded or published)

**(5) M-S49 (c), measurement-design lines 3702 to 3707**, gains after *"so it is graded on the merged share only."*:
*"Under the DCML vocabulary view (i) publishes the split only where the bass alone settles it (a tonic chord whose
bass is not on ^1 is *DCML: IAC*); where the bass is on ^1 it publishes *DCML: authentic, bass on ^1*, which the merged
share reads as the authentic type, so DCML's view (i) is likewise graded on the merged share only."* Without it no
rule says how DCML's view (i) is graded, and M-S49 (d) would count each such pair as a decline.

**(6) M-S48 (a), lines 3638 to 3639.** *"an arrival that every declared vocabulary types as *none of this
vocabulary's types* (L3-S18)"* becomes *"an arrival that Caplin's, Aldwell, Schachter and Cadwallader's and Illescas,
Rizo and Iñesta's vocabularies all type as *none of this vocabulary's types* (L3-S18); the DCML vocabulary gives a
type at every arrival and is left out of this count"*. Unchanged, the count would be zero by construction and the
mismatch it was ratified to show would be lost (#12).

### 5.3 Documentation only (statements that describe the above are brought up to date; no rule changes)

**(7) OQ-L3-2's answer, L3 lines 1656 to 1658.** *"L3 declares three cadence vocabularies … and Illescas, Rizo and
Iñesta 2007, Table 4."* becomes the same with *"four"* for *"three"*, the *"and"* before *"Illescas"* dropped, and *";
and the DCML annotation standard, as its reference states it"* added after *"Table 4"*. (OQ-L3-2 is the L3 file's
answered question on whether one vocabulary is principal.)

**(8) OQ-L3-17, L3 line 1768.** *"L3-S17 declares three cadence vocabularies and makes none principal"* becomes the
same with *"four"*. (OQ-L3-17 is the L3 file's open question on an order of closure strength among cadence types.)

**(9) The entry beside L3-S17 that places six older rows, L3 lines 767 to 776**, gains a paragraph after its *Placed*
paragraph, which speaks of *"all three declared vocabularies"*: *"*Placed for the DCML vocabulary (the rulings log,
<date, time>):* Row 7.109, the half cadence, is a type (*DCML: HC*). Row 7.110 (i), an inverted or seventh dominant as
a half cadence, holds: *V* takes in every bass and the seventh. Row 7.111, the Phrygian, is no type of its own; the
case is published as *DCML: HC*. Row 7.113, the deceptive, is a type (*DCML: DC*), defined by the arrival's chord
alone. Row 7.114 (i), the plagal, is a type (*DCML: PC*), defined by the bass. Row 7.97 (i), no seventh required,
holds."* The rows are taken as the existing paragraph describes them [relayed]; their own texts were not read.

**(10) M-S49 (e), measurement-design lines 3719 to 3721.** *"**Ruled: way 1, with way 3 until it is applied (the
rulings log, 2026-12-11, 21:05).** No declared vocabulary is DCML's."* becomes *"**Ruled: way 1, with way 3 until it
is applied (the rulings log, 2026-12-11, 21:05); applied by the L3 act ruled <date, time>, which declares the DCML
vocabulary beside L3-S17.** Before that act no declared vocabulary was DCML's."* M-S49's *Status* (line 3762) gains *";
applied (<date, time>)"*.

**(11) Chapter 5's second-portion preamble, measurement-design lines 3377 to 3379.** *"adds a fourth declared cadence
vocabulary at L3, DCML's: an L3 act, changing what L3 publishes, by its own surface, ruling and edit list, not yet
written; until it is applied, way 3 holds."* becomes *"adds a fourth declared cadence vocabulary at L3, DCML's: an L3
act, changing what L3 publishes, ruled <date, time> on its own surface and entered by its own edit list."*

**(12) The same preamble, lines 3403 to 3404.** *"under three declared vocabularies, none principal: Caplin's
typology as Sears states it; Aldwell, Schachter and Cadwallader (2011); and Illescas, Rizo and Iñesta (2007)."* becomes
*"under four declared vocabularies, none principal: Caplin's typology as Sears states it; Aldwell, Schachter and
Cadwallader (2011); Illescas, Rizo and Iñesta (2007); and the DCML annotation standard."*

**(13) The standing file** `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, §3, line 172: *"a fourth
cadence vocabulary, DCML's, to be declared at L3 by an act of its own, not yet worded"* is brought up to date once the
edit list is applied.

Left as they are, after reading: the glossary's *type share* (line 190), which is conditional and stays true; M-S49
(e)'s account of the three ways (lines 3728 to 3744), which is the record of the choice; `FRAMEWORK.md` lines 234 and
638 (*"each declared cadence vocabulary"*), which name no number.

## 6. What this act does not decide, and what was found

1. **Not decided:** when a span *"completes a cadential progression"* (L3-S10), open for all four vocabularies;
   establishing view (ii); the two vocabularies the L3 file carries without declaring them, de Clercq's and the
   convention attributed to Kostka and Payne (L3 lines 1659 to 1661) [checked].
2. **Found, not fixed: R5's waiting condition is overtaken in the L3 file.** R5 holds the evaded types not computable
   *"until OQ-L3-5"*. OQ-L3-5 is the L3 file's question on *thematic parallelism* (a relation saying that a stretch
   restates an earlier one), and the file marks it answered by a ruling record of 2026-11-03: L1, the layer below L2,
   publishes that relation (lines 15 and 1683 to 1690) [checked]. No statement read says how an evaded type is computed from it. So the types stay not
   computable for want of a rule, while R5's words name a condition already met. R5 is a ruled rule of the algorithm,
   so this is not fixed here as a stale line; it is carried to you as an open point of the L3 file.
3. **Offered, not put:** a breakdown of the *right place, wrong type* pairs by the two types (L3's and the
   annotator's). It would show how much of the disagreement comes from §2 (c), (d) and (g). M-S49 (a) publishes only
   their count. Nothing in this surface depends on it.
4. **Not checked:** the glossary's *documentation version 2.3.0*; whether the commit of the Mozart corpus that
   Academia's check counted (528 PAC and 82 EC, its line 82, where the paper's Table 3 has 517 and 81) is the version
   the measurement holds.

## 7. Check record

- **Three earlier drafts and their readers** (2026-12-12): 18, 21 and 16 findings, word for word in
  `records/cowork/l3_dcml_vocabulary/` (`surface_reader_findings`, `surface_second_reader_findings`,
  `surface_third_reader_findings`, each `_2026_12_12.md`).
- **The third reader's 16 findings, and what this draft does with each.** The reasoning findings 3, 4, 5, 6, 7, 10 and
  14 were verified by this session at the objects they cite.
  1. L3-S23 (ii): confirmed; put as question 2 and named in §5.1 (4).
  2. The missed sites: all four confirmed and entered, §5 (8), (9), (11) and (12); the sites are now found by search.
  3. The items that leaned on a count not yet ruled: confirmed. §2 (c), (d) and (g) no longer lean on any count; they
     rest on the ruling of 21:05, M-S49 (b) and (e), R3 and R6. The count is §6 item 3, offered only.
  4. `I/V`: re-judged from the reference's lines 226 to 257. The reference separates `V` from `I/V` by the annotator's
     chord label, so it does not give two types to one of its own cases; the overlap arises in L2's two ways, and R6
     decides it (§2 (g)).
  5. Table 3 used as evidence while option F was rejected on #20: confirmed. No reading rests on Table 3 now (§1), and
     option F is stated as lawful with a held-out part.
  6. The chord before the arrival kept out of §2 but used in question 1: confirmed. Question 1 no longer uses another
     theory's condition, and the recommendation changes from B to A. The consequences of §2 (d) are stated. The
     objective is no longer equated with the type share (§2, on #17 (d)).
  7. View (i): its grading is §5.2 (5); L3-S17's sentence at line 716 is quoted and read in §2 (j).
  8. OQ-L3-5: confirmed; §6 item 2.
  9. L3-S18's premise misread: confirmed; the claim is gone (§2 (l)).
  10. The missing alternative: added as H; V42 and the chords on the seventh degree are named.
  11. The two absolutes: gone with the old recommendation.
  12. The missing third: confirmed at reference lines 662 to 666; nothing is written for it now (§2 (f)).
  13. *"28 corpora the measurement holds"*: corrected to the 28 corpora of the Distant Listening Corpus file; the corpus
      check's prefix is in the banner.
  14. §2 (a) settling more than this act: confirmed against M-S48 (a); (a) now speaks of DCML only.
  15. Identifiers: each is explained where it first stands; chord degrees are written as Roman numerals, carets are
      kept for the degree of one note.
  16. The two citations at L2 line 56 and line 292: the first is now cited for the four fields only, the second is
      dropped; the new block is an entry of its own (§5.1 (3)).
- **Fourth fresh reader** (2026-12-12): 11 findings, in
  `records/cowork/l3_dcml_vocabulary/surface_fourth_reader_findings_2026_12_12.md`; none worked in.
