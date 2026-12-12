# Ratification surface — chapter 5 of the measurement-design specification, its second portion (phrase ends, the cadence and its type, the grouping into sections), with the wordings of the L3 act that OQ-M13's ruling calls for, 2026-12-11

> **STATUS: RATIFICATION SURFACE; RULED: QUESTION 1 "B" (2026-12-11, 21:01, THE RULINGS LOG, WITH THE FALSIFIER
> CLAUSE INCLUDED AS B WORDS IT); QUESTION 2 WAY 1, WITH WAY 3 UNTIL IT IS APPLIED (21:05); QUESTION 3 "A" (21:08), THE PORTION RATIFIED; ALL IN THE RULINGS LOG.** Cowork, 2026-12-11 (Stockholm), model `claude-opus-5-5`,
> the session started 20:34 on `records/cowork/progress.md` ("Next", item 1). What is ruled on is §C5.13 to §C5.18 of
> `cowork_derived_specification_measurement_design_2026_12_09.md` as it stands on disk at blob `4fda88616e…` (a *blob* is
> git's fingerprint of a file's exact content), not yet in git. That is the text the progress file names (blob
> `951baa0868…`) with the changes this session made, listed in part 0. The portion was checked by two fresh readers
> (§C5.18); this surface was checked by a third, whose 21 findings are recorded word for word, each with what was done,
> in `records/cowork/measurement_design_ch5/portion2_surface_reader_findings_2026_12_11.md`. The L3 text quoted below
> is `cowork_derived_specification_l3_2026_11_08.md` at blob `63c57ac07a…`, the same on disk and in the latest commit,
> `e1e3793935` [checked: git object query].
>
> **The form.** All three questions bear on the algorithm as the specification defines it, so all three get the full
> form. They come in later turns, one per turn.
>
> **Labels**, only on claims that carry a decision: [checked] read at the object by this session; [relayed] taken from a
> record this session did not re-read at its own home; [reading] this session's inference, yours to overrule.
>
> **Numbered principles used below** (`CLAUDE.md`): #4, the ultimate (prime) objective, maximum-precision inference;
> #12, no information loss (keep information visible rather than drop it); #15, verify on the full output surface, not
> one figure.

## 0. What is being decided, from the beginning

**The phase and the chapter.** The measurement-design phase writes down how the output of the harmonic analysis is
compared with human analyses, one chapter at a time, each ratified before the next rests on it. Chapters 1 to 4 are
ratified: what counts as ground truth (human annotations only), the rules every measurement shares, how chord root,
Roman numeral and key are graded, and the ceiling (how far two human annotations of the same music agree). Chapter 5
grades the other facts the analysis publishes, in three portions. You ratified the first portion (bass note, quality,
figured bass, and the tones a label marks beyond its chord) at 17:40 today. This surface covers the second portion. The
third (harmonic rhythm, and the calibration of the published uncertainty) is not written.

**Words used below, in plain terms.**
- *L2 and L3.* The analysis has layers. L2 decides the harmonic spans (stretches of one chord in one key), their keys
  and chords. L3, above it, decides where phrases end and begin, publishes the cadence at a phrase end, and groups the
  phrases into sections.
- *Change point, slice.* A change point is a moment where a note starts or stops. A slice is the stretch from one change
  point to the next; a rest is a slice too.
- *Working span.* The stretch of music the analysis is asked to read.
- *Rival, mass.* The analysis publishes its main reading and, beside it, alternative readings (rivals), each with a
  weight (its mass).
- *Cadential arrival, phrase end, elision.* The arrival is where a cadence's final harmony begins; the phrase end can be
  later, for example when that harmony is held for a bar. At an elision one moment both closes a phrase and opens the
  next.
- *DCML, RomanText, When in Rome.* DCML is a published standard for annotating scores, with phrase marks (`}` ends a
  phrase, `{` begins one) and cadence labels (PAC, IAC, HC, DC, EC, PC). RomanText is a plain-text annotation format;
  *When in Rome* is the collection of RomanText annotations we hold. It marks phrase boundaries with `||` and sections
  with `Form:` lines. TAVERN is a set in that collection with two encoders' files per piece; BCMH is a set of chorale
  analyses held in it.
- *Whole label.* The full Roman-numeral label (key, applied target, degree, quality, inversion), whose agreement share
  L2's weights are fitted to.
- *The widening of M-S20 (b).* Ratified with the first portion: every agreement value of chapter 5 that carries an
  uncertainty range can stop the adoption of newly fitted weights if it falls beyond that range.

**What the second portion says, in five plain sentences** (statements M-S47 to M-S51):
1. *Phrase ends and beginnings* (M-S47) are graded as points in time, not as stretches: each of the analysis's phrase
   ends is paired with at most one of the annotator's, nearest first, at three tolerances (exactly, within a beat,
   within a bar); the values are precision and recall, with the signed distance of each pair beside them. Against DCML,
   ends and beginnings are graded apart. Against RomanText, whose `||` does not say whether it ends or begins a phrase,
   only recall is computed, as *RomanText boundary recall*.
2. *The cadence's place* (M-S48): the analysis's cadential arrivals are paired with DCML's cadence labels the same way.
   No held RomanText annotation carries a cadence the measurement can read.
3. *The cadence's type* (M-S49) is graded over the pairs matched by place: the share whose types agree, and beside it a
   share with perfect and imperfect authentic cadences merged. **Which of the analysis's types is compared with DCML's
   is question 2.**
4. *Sections* (M-S50) are graded against RomanText's `Form:` lines, by recall within the bar the line names, within
   one bar, and within three bars. Section names are not graded until L3's naming scheme is chosen.
5. *Where these values stand* (M-S51): they are graded on test pieces only; under the widening they can stop the
   adoption of fitted weights; no held pair of annotations gives a measured ceiling for any of them, so each carries the
   declared bound.

**What the checks changed.** The first reader returned 15 findings: 13 upheld, 2 in part. The second returned 9, all
upheld. The main one was that L3's text did not fix which instant it publishes as a phrase end, and that at an elision
neither possible reading agreed with L3 as written. You ruled that question, OQ-M13, at 19:32 today: the start of the
phrase's last slice; at an elision, the elided position. **The exact words that write this into L3's specification
are question 1.** The second reader also found that the two TAVERN encoders' files share one division into phrases
made by the dataset itself, so their agreement there is not agreement between annotators. That is why M-S51 claims no
TAVERN ceiling, and why M-S50 (f) is a reading put to you in question 3.

**Changes this session made to the specification**, to text that has never been in git and so is rewritten in place
(your rule of 2026-11-27): the status of the second portion in the chapter banner, §C5.13 and §C5.18, which had fallen
behind; a sentence in M-S47's false-negative path and a new open question, OQ-M18, on a rest after a phrase's last
chord (explained under question 1); on this surface's reader's findings, M-S47 (a) (the last phrase end, worded for a
piece that ends with a stretch outside any phrase), M-S49 (e) (Caplin's deceptive cadence qualified; the interim under
way 1 made the same as way 3), and a new open question, OQ-M19 (L3's phrase-length term; see question 1's facts).

### First: the part that is documentation only

The five statements as definitions of what is measured (each agreement value they define can stop the adoption of
fitted weights through the widening, which is the part that bears on the algorithm); the new terms of §C5.13
(*phrase-end position*, *phrase-beginning position*, *RomanText boundary recall*, *cadence place*, *type share*,
*authentic-merged type share*, *right place, wrong type*, *section beginning*), to be moved to the file's term list,
§0, when applied; the open questions OQ-M14 to OQ-M19; the comparison with today's measurement tools (§C5.16) and its
one audit question (§C5.17: whether the two existing tools that grade the earlier pipeline's phrase and cadence stages
may stay as diagnostics); the census script and its two outputs; and the records of the three reader checks. Two
rewordings inside question 1's act (L3-S8 and L3-S9) are documentation only too. None of this changes a running
measurement tool, gate or committed reference now.

### Second: what bears on the algorithm

**The currently decided method** is the one the standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
§3 states [checked]: the five specification files at the blobs of commit `f1787735cb…` (with documentation-only lines
added since), read with your rulings on M-S26, M-S28 (f) as amended and the first portion's widening of M-S20 (b);
and, by the rulings log's entry of 2026-12-11, 19:32 [checked], with OQ-M13. For phrases and cadences that means: L3
decides a partition of the music into phrases and the stretches between them (L3-S8, L3-S12); it publishes a phrase end
and a cadential arrival as two positions (L3-S10), an elided boundary as one position (L3-S11), a cadence only at a
phrase end (L3-S15), and the cadence's type under three declared vocabularies, none principal (L3-S17).

Three things here reach the algorithm as the specification defines it:
- *Question 1*, the L3 act. Your ruling of 19:32 fixed the instant; question 1 adopts the words that put it into L3's
  text. In the ruling's words, it *"changes no unit L3 decides, no candidate set, no rival or mass, and no arrival
  L3-S10's defense places"*. Both alternatives give the same instant.
- *Question 2*, M-S49 (e). Its first way would add a fourth cadence vocabulary to what L3 publishes, an L3 act of its
  own; its other ways change nothing in L3.
- *Question 3*, the ratification. Under the widening ruled at 17:40, this portion's agreement values join the values
  whose fall beyond their uncertainty stops the adoption of L2's fitted weights; they add nothing to what the fit aims
  at. M-S51 (a) also applies chapter 2's rule that no value is graded on a piece that helped fit it to L3's own phrase
  and section weights; M-S19 (a), ratified, already names every fitted value [reading].

## 1. Question 1: the wordings of OQ-M13's L3 act

**The ruling this carries out** (the rulings log, 2026-12-11, 19:32): *"L3 publishes as a phrase end the onset of the
phrase's last slice (L3's terms table: a slice is the half-open stretch between consecutive change points); at an
elided boundary (L3-S11) the closing phrase's end is the elided position, which is also the arrival of its cadence and
the beginning of the next phrase. […] The L3 act this calls for amends L3's terms table (the* Phrase end *entry), L3-S10
(its first two sentences) and L3-S11 (the added rule); its exact wordings are not adopted by this ruling and are to be
put to the user with the ratification of chapter 5's second portion, […]. Optional, documentation only, to be put with
it: L3-S8's* "candidate phrase ends" *read as candidate unit boundaries."* That decision is made and is not reopened.
What is decided now is only the words.

**The current L3 text** [checked: the L3 file at blob `63c57ac07a…`]:
- Terms table, line 70: *"**Phrase end** — The last moment of a phrase as L3 decides it, given as a position in the
  record (a change point or span edge)."*
- L3-S10, lines 479 to 483 (the statement's opening, in bold in the file): *"A phrase end and its cadential arrival are
  published as two positions. The phrase end is the last moment of the phrase as L3 decides it. The cadential arrival is
  the start of the L2 harmonic span that sounds at the phrase's last moment, when that span completes a cadential
  progression. The cadence is aligned to the phrase, never the phrase to the cadence. The arrival lies at or before the
  phrase end, and the two may be bars apart when the final harmony is prolonged."*
- L3-S11, lines 514 to 517: *"An elided phrase boundary is published as one position that is both the arrival of the
  closing phrase's cadence and the beginning of the next phrase. In the partition, the arrival span belongs to the
  phrase it opens, and the closing phrase carries its cadence with an* elided *mark at that position."* Its falsifier,
  lines 533 to 534: observable *"grouping units at an elided cadence"*; *"falsified if the arrival span is owned by both
  units or by neither, or if the closing phrase loses its cadence."*
- L3-S8, lines 380 to 381: *"Every change point and both span edges are candidate phrase ends."* L3-S9, line 419:
  *"The evidence bearing on a phrase end at a candidate position p falls into five families."*

**Documentation or algorithm, kept apart.**
- *Algorithm:* the instant L3 publishes as a phrase end, fixed by your ruling of 19:32. Both alternatives write exactly
  that instant.
- *Documentation:* which words carry it, and where; and the rewordings of L3-S8 and L3-S9, which change no candidate
  set.
- Until the edit list is applied, the decided L3 method is the L3 file at the blob of commit `f1787735cb…` read with the
  19:32 ruling. The edit list keeps each former wording in the L3 file's usual *(was: …)* form.

**The facts.**
- *One word changed from the ruling: "start" for "onset".* L3's terms table defines an onset as the moment a note
  begins (line 57: *"A change point is an onset or release of an eligible event"*), and a slice can begin where a note
  stops, as after a last chord followed by a rest. The wordings below therefore say *"the start of the phrase's last
  slice"*. This is the same instant your ruling named; only the word avoids a defined term's narrower meaning
  [reading].
- *"Last moment"* stands in L3's text in three places: the terms table and L3-S10's second and third sentences
  [checked: a search of the L3 file]. The third places the arrival at the start of the span that *"sounds at the
  phrase's last moment"*. So whatever the act says the phrase end is, that sentence must read the same instant;
  otherwise, at an elision, it would read the span before the arrival, the conflict the second reader found [reading].
- L3-S10's first sentence says the two are published *"as two positions"*, while L3-S11 says an elided boundary *"is
  published as one position"*. The ruling names this sentence for amendment, and both alternatives amend it.
- At an elision, under the ruled instant, the phrase end is the elided position; the span there is the arrival span,
  which begins at that position; so the arrival equals the phrase end, which L3-S10's falsifier allows (*"Not falsified
  by: the arrival and phrase end coinciding"*) [reading, read at the text quoted above]. L3-S10's falsifier also fires
  if *"a phrase end is moved to coincide with an arrival without the phrase model's decision"*; the added sentence of
  L3-S11 below says the elided position is the boundary the phrase model decided, so the rule does not move a phrase
  end of its own accord [reading].
- *L3-S8 and L3-S9.* Under the ruled instant, the positions L3 chooses among are the boundaries between its units; a
  phrase end lies at or before the boundary that closes its phrase. The end edge of the working span can be a unit
  boundary but never a phrase end, since the last slice starts before it. So L3-S8's *"both span edges are candidate
  phrase ends"* would be false at the end edge if left as it is, and L3-S9's *"a phrase end at a candidate position
  p"* names the same idea loosely [reading]. Leaving them unchanged is therefore not a real alternative, and their
  rewording is part of both alternatives below. The 2026-11-02 ruling's quotation below L3-S8 (line 410) stays as the
  record of what was ruled then.
- **A point found while wording the act, recorded as OQ-M18 and not decided here.** IC-L1's S-31 publishes a silence as
  a slice like any other [checked: the L0/L1 specification at the latest commit]. Both the release of a phrase's last
  chord and the next onset are candidate boundaries (L3-S8). So where L3's decided phrase takes in a rest after its last
  chord, the phrase end is the start of the rest, not of the chord. And where L2's main reading publishes that rest as a
  span with the chord field *silent* (L2-S44, one of the two rival readings L2 gives a silence) [checked: the L2
  specification at the latest commit], no main arrival is published there: the main cadence field at that phrase end
  carries *no cadence* with its reason (L3-S18), and a rival cadence is read off L2's other reading, which carries the
  harmony through the rest (L3-S19) [reading]. Exemplar 3's `V|HC}`, which L3-S10's defense cites, is a half note under
  a fermata followed by a rest. The reading you did not choose would have met the same rest, so this does not reopen
  OQ-M13; which unit a trailing rest belongs to is an L3 question for you (OQ-M18).
- **A second point, recorded as OQ-M19 and not decided here.** L3-S9's phrase-length term is *"the distance in bars
  from the preceding phrase end"* [checked: L3 line 427 to 428]. Under the ruled instant that distance runs from the
  start of the previous phrase's last slice, not from the boundary that closed it, so it differs from a phrase's length
  by that slice's length. Whether the term should read the preceding unit boundary instead may change a term of the
  phrase model, so it is an algorithm question for you, not a rewording [reading].

### A — keep the words *"last moment"* and define them as the phrase end

- **Terms table, *Phrase end*:** *"The position in the record at which L3 publishes the end of a phrase as L3 decides
  it: the start of the phrase's last slice (a change point, or the working span's start edge), except at an elided
  phrase boundary, where it is the elided position (L3-S10, L3-S11). Where this file speaks of a phrase's* last
  moment*, it means this position."*
- **L3-S10, first sentence:** *"A phrase end and its cadential arrival are published as two positions, which may
  coincide; at an elided boundary they are the one position of L3-S11."*
- **L3-S10, second sentence:** *"The phrase end is the start of the last slice of the phrase as L3 decides it, except at
  an elided boundary, where it is the elided position (L3-S11). The phrase's last moment, wherever this file uses the
  words, is its phrase end."* The third sentence stands, and now reads that instant.
- **L3-S11, added after its last sentence:** *"That position, the boundary the phrase model decided, is also the closing
  phrase's end (L3-S10), not the start of that phrase's last slice."*
- **L3-S11's falsifier**, so that the added rule can be checked like the rest of the statement [reading]: the observable
  becomes *"grouping units and published phrase ends at an elided cadence"*, and the decision rule gains *"…, or if, in
  a reading that marks the boundary elided, the closing phrase's end is published at any position other than the elided
  one."* (The ruling names only the added rule; this goes beyond it. If you want the act kept to the ruled places, the
  falsifier stays as it is, and nothing else depends on it.)
- **L3-S8:** *"Every change point and both span edges are candidate boundaries of the partition's units, and the end of
  each phrase is fixed by the boundary that closes it, as L3-S10 states."*
- **L3-S9, its opening:** *"The evidence bearing on a candidate unit boundary at position p, and so on the end of the
  phrase that boundary would close (L3-S10), falls into five families."*

Ratings:
- *Towards the ultimate objective (#4):* writes the ruled instant into L3 so a build cannot pick another one.
- *Towards the guiding principles:* stays within the places the ruling names, except the falsifier; but it keeps an
  ordinary phrase, *"last moment"*, and gives it a special meaning, which a reader may still take in its everyday sense,
  the kind of word your rule of 2026-08-17 says to fix at the word.
- *Meta level:* carries out a ruling.
- *Cost:* two definition sentences (terms table and L3-S10) that later readers have to know about.

### B — as A, but also reword L3-S10's third sentence, so *"last moment"* leaves L3's text

- **Terms table, *Phrase end*:** as A, without its last sentence.
- **L3-S10, first sentence:** as A.
- **L3-S10, second sentence:** *"The phrase end is the start of the last slice of the phrase as L3 decides it, except at
  an elided boundary, where it is the elided position (L3-S11)."*
- **L3-S10, third sentence:** *"…the start of the L2 harmonic span that sounds at the phrase's last moment, when that
  span completes a cadential progression"* becomes *"…the start of the L2 harmonic span that sounds at the phrase end,
  when that span completes a cadential progression."*
- **L3-S11, its falsifier, L3-S8 and L3-S9:** as A.

Ratings:
- *Towards the ultimate objective (#4):* as A.
- *Towards the guiding principles:* one name for one instant, *phrase end*, everywhere; no ordinary word with a special
  meaning left behind. It rewords one sentence (L3-S10's third) the ruling did not list; that sentence's meaning is the
  one A also gives it.
- *Meta level:* carries out a ruling, with one more sentence reworded.
- *Cost:* one more edit in the edit list.

### Recommendation: B

Both write the same instant. B removes the ambiguous words instead of defining them, which is what your rule on
precision asks; the extra sentence carries no meaning A does not also give it.

## 2. Question 2: which of the analysis's cadence types is compared with DCML's (M-S49 (e))

**The passage ruled on** (M-S49 (e)): *"Which of the analysis's types is compared. **Proposed [reading]; a choice for
the user at ratification.** No declared vocabulary is DCML's."* It then gives three ways, set out below, and proposes
the first, with the third until the first is applied.

**Documentation or algorithm, kept apart.**
- *Algorithm:* way 1 adds to what L3 publishes: a fourth cadence vocabulary, DCML's, beside the three L3 declares now
  (Caplin's typology as Sears states it; Aldwell, Schachter and Cadwallader's; Illescas, Rizo and Iñesta's). That is an
  L3 act needing its own wordings, ruling and edit list later; this surface does not word it. Ways 2 and 3 change
  nothing in L3.
- *Documentation:* under every way, how the measurement compares types, and what it publishes until the comparison can
  be made.
- Whichever you choose, a type share, once it exists, is an agreement value, so under the widening it can stop the
  adoption of fitted weights.

**The facts.**
- DCML's six types, as its reference defines them [relayed: M-S49 (b), read at the reference by the deriving session]:
  PAC, *"Bass and upper voice closing on ^1"*; IAC, *"Bass or upper voice not closing on ^1"*; HC, *"Closing on V"*; DC,
  *"Ultima not a tonic chord"*; EC, *"Cadential goal is cut off from the previous progression and groups forward"*; PC,
  *"Cadential ending with ^4--^1 in the bass"*.
- L3 computes each type in two views: view (i) reads the chords and the inversion their bass gives, not the melody; view (ii) also reads the scale degree
  of the highest sounding pitch at the arrival, and is marked *not yet validated* (L3-S17). Six rules, R1 to R6, govern
  how every vocabulary's types are computed; R4 makes a type that needs the melody *type not computable* in view (i), and
  R5 does the same for types defined by what the music does instead of arriving, such as Caplin's evaded cadence.
- The declared vocabularies differ from DCML's on cases that occur [checked: L3-S17's tables and rules]. In Caplin's
  table a close on an inverted tonic after a root-position dominant is deceptive in view (ii) when the top degree is ^1
  or ^3, *none* with another top degree, and *type not computable* in view (i); DCML calls it an IAC. Illescas's
  *Perfect authentic* needs neither root position nor ^1. DCML's PC is defined by the bass, Aldwell, Schachter and
  Cadwallader's plagal by the chords.
- L3's rule for declaring a vocabulary: one is declared only when its source has been read (OQ-L3-2's answer, which
  states it for two named candidates; read here as a rule for any vocabulary) [checked: L3 lines 1653 to 1655;
  reading]. The DCML reference is a source read and saved for this chapter.
- Under way 1 two DCML distinctions still cannot be fully computed [reading, finding 14 of §C5.18]: PAC against IAC rests
  on the *"upper voice"*, which L3 reads only in view (ii); and EC's *"groups forward"* is no more computable from L3's
  cadence features than Caplin's evaded cadence is. So the authentic-merged share stays the value that does not depend
  on view (ii).
- The measurement may not compute DCML's types from L3's features itself: a derived fact is published once, by the layer
  that produces it, and no rule of the measurement supplies a value the analysis did not publish (`CLAUDE.md`'s
  corollaries; M-S17) [reading].
- How many DCML cadence labels of each type the held corpora carry is not counted (the census counts labels, not
  types), so no size is given for how much each way reaches.

### 1 — declare a DCML vocabulary at L3, and compare types by identity (proposed)
- *Towards the ultimate objective (#4):* a type disagreement then comes from L3's features and rules, or from how the
  DCML definitions are written as rules over those features (the upper voice read in view (ii), for example), and not
  from a difference between theories; of the three ways, it brings a disagreement closest to an error of the analysis.
- *Towards the guiding principles:* the type is computed once, at L3, as the corollaries require; R1 to R6 apply to it
  as to the other three; it meets L3's own rule for declaring a vocabulary.
- *Meta level:* acts on what L3 publishes (one more view).
- *Cost:* a further L3 act (a table of six types written from the DCML reference under R1 to R6, a surface, a ruling,
  an edit list), and one more view to build. Until it is applied, way 3 holds.

### 2 — map each declared vocabulary's types onto DCML's six, by a fixed table in this file
- *Towards the ultimate objective (#4):* gives a type share now, per vocabulary, but each disagreement mixes the
  analysis's errors with differences between theories (Caplin's deceptive on V–I6 with ^1 or ^3 on top, which DCML calls
  an IAC), and no figure separates the two.
- *Towards the guiding principles:* no L3 change; the table is fixed before any result is seen. Some placements are
  themselves readings (Illescas's *Subdominant half cadence* falls under DCML's DC by its words, not under its HC),
  written in the table and published with the figures.
- *Meta level:* acts on the measurement only.
- *Cost:* the table; a type that straddles two DCML types (Illescas's *Perfect authentic*) graded on the merged share
  only.

### 3 — grade the place only, and publish the types beside each matched pair as counts, with no type share
- *Towards the ultimate objective (#4):* nothing about the type is graded; a fit that worsens types is not seen by any
  type value.
- *Towards the guiding principles:* adds nothing built on a rule of ours; keeps the counts visible (#12).
- *Meta level:* acts on the measurement only.
- *Cost:* no type value until 1 or 2 is chosen later.

### Recommendation: 1, with 3 until 1 is applied
Of the three ways, only 1 removes differences between theories from a type disagreement. 2 would give a number now
whose meaning cannot be separated into errors and theory. 3 is what is published meanwhile under 1 (M-S49 (e), as
corrected by this session to say so in both places).

## 3. Question 3: ratify chapter 5's second portion

**What is ratified.** §C5.13 to §C5.18 as checked and corrected, with questions 1 and 2 as you rule them, and the named
points below, which are ratified with the portion and not asked apart.

**Whether the widening of M-S20 (b) reaches this portion's values (M-S51 (b)) — stated, not asked.** The widening, as
you ratified it at 17:40, covers *"every agreement value of chapter 5 that carries an uncertainty range"* [checked: the
rulings log, 17:40]. So it already reaches this portion's agreement values; no choice remains here. They are: the
precision and recall of phrase ends and of beginnings, RomanText boundary recall, the precision and recall of the
cadence's place, the type shares once they exist, and section recall. Distances, positions per bar, elision counts and
classes are reported and stop nothing.

**Four readings that carry a decision**, each marked [reading] in the specification:
- *M-S47 (b), the RomanText matching rule and the TAVERN caution.* A `||` is one boundary. It is matched by the
  analysis's phrase end at the start of the last chord before it, or by a phrase beginning at the start of the first
  chord after it, whichever is nearer within the tolerance, and only once; at equal distances the phrase end is taken.
  In the TAVERN files the `||` stand at barlines where the dataset cut its phrase files, so their exact and one-beat
  values are published with a warning that they may measure the cut, not the annotators' placing, until an open
  question (OQ-M7: comparing *When in Rome*'s conversion with TAVERN's originals) is answered.
- *M-S47 (c), which annotation is graded per value.* For the 27 TAVERN pairs, `analysis.txt` is the named annotation and
  `analysis_B.txt` is graded on its own beside it. For the Mozart and Beethoven sonatas held both in DCML and in
  RomanText, the DCML file gives the values of ends and beginnings and the RomanText file gives RomanText boundary
  recall. Positions are graded strictly: chapter 2's acceptable share, which credits alternative readings, is defined
  over moments and is not extended to positions.
- *M-S49 (d), which form of the type share heads it.* A matched pair where the analysis gives no type (*type not
  computable*, or *none of this vocabulary's types*) is counted as a disagreement in the headline share (the form the
  chord-root grading uses). Beside it is published the share over the pairs where a type was computed, with the count of
  declines (the form the key grading uses), so both forms' values are published whichever heads.
- *M-S50 (f), TAVERN's `Form:` lines.* The first `Form:` line naming the theme or a given variation (*Theme a*,
  *Variation 1 a*) is read as a section beginning; the others (*Theme b*, *Variation 1 a2*) name phrases and enter no
  section value. This rests on one pair read whole (Mozart's K025); the other 26 pairs are to be counted by Claude Code
  before any figure rests on it (part 4).

**Also ratified with the portion, as readings the specification marks:** the piece's own first and last instants are
not counted as boundaries (M-S47 (a)); DCML's older backslash mark is read as a phrase end with no beginning, pinned per
corpus (M-S47 (b)); a file enters a value only if it writes at least one mark of that kind, the left-out files counted
(M-S47 (c), M-S48 (c)); repeats are pinned per corpus before any measurement (M-S47 (c)); a DCML file is read as
marking every phrase end and every cadence its annotator hears, so precision is computed against DCML only, and
RomanText's `||` and `Form:` lines are read as permitted, not required, so recall only, with the analysis's phrase ends
and section boundaries per bar published beside each recall (M-S47 (f), M-S48 (c), M-S50 (c)); a cadence at a
suspended final chord is not shifted, the offsets showing it (M-S48 (e)); a DCML type suffix (`HC.SIM` and three others,
written only in Couperin's *Concerts*) is read as the type before the dot, the suffixes counted (M-S49 (b)); a `Form:`
line before the piece's first bar is not counted, a bar is taken as including its opening barline and not its closing
one, and the analysis's section levels are matched pooled with each match's level published (M-S50 (a), (c)); values
are published per source and per folder of *When in Rome* (M-S50 (e)); L3's own phrase and section weights are fitted
on training pieces only (M-S51 (a)).

**Carried, not decided here:** OQ-M14 (whether a cadential six-four's other reading is credited for the cadence's
place), OQ-M15 (a ceiling for this portion's values), OQ-M16 (the mapping of `Form:` texts onto L3's section names),
OQ-M17 (what L3's phrase and section weights are fitted to), OQ-M18 (which unit a trailing rest belongs to), OQ-M19
(where L3's phrase-length term is measured from); the audit question of §C5.17; and the census owed in part 4.

**Documentation or algorithm.** It files the portion as documentation (part 0, "First"). Through the widening already
ratified, its agreement values can change which fitted weights are adopted. No ratified statement of the analysis's
algorithm changes under this question itself; the L3 act of question 1, and under way 1 the L3 act of question 2, are
decided in those questions.

### A — ratify as corrected, with the named points and readings
- *Towards the ultimate objective (#4):* the phrase-end, cadence-place and section-boundary values (and the type values
  once they exist) are graded before a fit is adopted, and a fit whose fall in one of them exceeds its uncertainty range
  can be stopped.
- *Towards the guiding principles:* #15 (the whole output watched); #12 (the left-out files and the marks that cannot be placed counted and
  published); three reader checks recorded.
- *Meta level:* closes a design step.
- *Cost:* more values to compute for each fitted model; a fitted model can be stopped more often.

### C — ratify all but M-S50 (f), holding the TAVERN `Form:` reading until all 27 pairs are counted
- *Towards the ultimate objective (#4):* nothing measured is gained or lost now: under A no figure is computed before
  the count either.
- *Towards the guiding principles:* the reading would rest on all 27 pairs, not one, when ratified.
- *Meta level:* reopens part of the step.
- *Cost:* one more ratification question after the census run.

### D — do not ratify
- *Towards the ultimate objective (#4):* delays chapter 5's third portion.
- *Towards the guiding principles:* only if a statement is found unsound.
- *Meta level:* reopens the step.
- *Cost:* at least one sitting.

(There is no option B: an earlier draft offered ratifying with the widening not reaching these values, which would have
reopened your ruling of 17:40.)

### Recommendation: A
The checks are done and every finding was settled at its object. M-S50 (f) already says no figure rests on it until the
27 pairs are counted, so C would only add a question.

## 4. What is owed after the rulings, and what this surface does NOT do

**Owed:** an edit list that applies the rulings (the L3 act of question 1 and the move of this portion's terms to §0),
and one Claude Code run that lands the portion's files and the rulings log, applies the list, and runs the census owed
before any figure rests on M-S47 to M-S51: the `||` and `Form:` positions compared between the two files of all 27
TAVERN pairs, with the two classes of `Form:` line counted; `||` per source in the chorales folder (BCMH apart); the
census stamped with the commit of the *When in Rome* copy it read; that copy's `Tests` folder left out.

**It does not:** change any running measurement tool, gate or committed reference; change any ruling of chapters 1 to 4
or of the first portion; reopen OQ-M13; word the DCML vocabulary that way 1 of question 2 would declare; or decide
OQ-M14 to OQ-M19. Nothing here is landed in git; the files land with the next Claude Code run, after the rulings are
applied.
