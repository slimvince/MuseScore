# Ratification surface — chapter 6 of the measurement-design specification, its voice-leading portion, 2026-12-14

> **STATUS: RATIFICATION SURFACE; NOTHING RULED.** Cowork, 2026-12-14 (Stockholm), model `claude-opus-5-5`, the session
> started 14:20 on `records/cowork/progress.md` ("Next", item 1). What is ruled on is four rows of §0 (the
> specification's table of term definitions, lines 249 to 252: *with-and-without comparison*, *chordal-voice duration*,
> *listed departure*, *stage position*) and §C6.13 to §C6.17 (lines 6870 to 7862) of
> `cowork_derived_specification_measurement_design_2026_12_09.md` as it stands on disk at blob `fca4139a3d…` (a *blob*
> is git's fingerprint of a file's exact content), not yet in git [checked: `git hash-object` on the device, this
> session]. §C6.18 (lines 7864 to 8167) records how the portion was checked; it is the record of the checking and is not
> itself ruled on. This session changed nothing in that file.
>
> **Three kinds of change, named so that no word carries two senses.** *Documentation only*: wording that changes no
> rule. *A rule of the measurement*: a change to how the analysis's output is graded. *An algorithm of the analysis*: a
> change to what the analysis computes or publishes, as its specification defines it.
>
> **The form.** Four questions, one per turn, each put alone in a later turn after you have read this: question 1,
> OQ-M32 (whether the two lists' classes may grade L2's assignments); question 2, whether the identification of the
> schema entries counts as not having failed (the last reader's T6); question 3, whether fifteen annotation files, each
> one schema in one movement, enter the schema precision (the last reader's T9); question 4, whether to ratify the
> portion, as settled by 1 to 3.
>
> **Checked** by one fresh reader before any question is put. Its 24 findings were answered at the objects; 23 were
> upheld and corrected here, and one (22, a possible missing alternative) was upheld as an added alternative D under
> question 1. The findings and answers are recorded in
> `records/cowork/measurement_design_ch6/ch6_portion3_surface_reader_findings_2026_12_14.md`. The other
> points the progress file lists for this surface are set out in §3 with the reason each needs no question now.
>
> **Labels**, only on claims that carry a decision: [checked] read at the object named, by this session; [relayed] taken
> from a record this session did not re-read at its own home; [reading] this session's inference, yours to overrule.
>
> **Principles named below** (`CLAUDE.md`): #6 one implementation per concern; #12 no information loss; #13 surface a
> surprise as a STOP before building around it; #14 every behavior change ratified by you as one revertible step; #15
> verify on the full output surface; #16 every measurement stamped and its inputs pinned; #19 no measurement
> tool, corpus, gate or recorded figure trusted until established; #20 no value graded on data that helped fit it; #21
> the accuracy of ground truth is itself measured; #24 every figure carries its uncertainty.

## 0. What is being decided, from the beginning

**The phase and the chapter.** The measurement-design phase writes down how the analysis's output is compared with
human analyses, one chapter at a time, each ratified before the next rests on it. Chapters 1 to 5 are ratified.
Chapter 6 takes the inputs the record has routed to this phase and, for each, says how it would be measured and against
which ground truth, or why none is held. **It adopts nothing.** Its first portion was ratified 2026-12-13 at 19:08, its
comparisons portion at 21:40. This is the third and last portion: the five inputs that concern voice leading.

**Words used below, in plain terms.**
- *The voice-leading axis.* A specification beside the spine of layers (`cowork_derived_specification_voice_leading_axis_2026_12_02.md`)
  that publishes facts about voices: melodic-phrase boundaries in one voice (MP-1 to MP-6), stock-pattern (schema)
  instances (SP-1 to SP-6), relative motion and vertical intervals between voices (PW-1 to PW-4), and voicing (VC-1,
  VC-2). Some of these facts no layer reads yet.
- *L1, L2, L3.* Layers of the analysis. L1 reads the notes and the notated meter; L2 decides the harmonic spans with
  their keys and chords, and which notes are chord tones and which are elaborations; L3 decides phrases, cadences and
  sections.
- *Candidate.* A method or input the record names for this phase, not part of the analysis. Admitting one is a ruling
  of its own.
- *Fit, development and test pieces* (M-S19). Pieces are split by work: fitted values are fitted on fit pieces,
  choices are made on development pieces, and the test pieces are graded once.
- *Listed departure.* One instance of consecutive fifths or octaves in a Bach chorale, as one of two published lists
  gives it: Dahn's web page (54 instances, three classes: fermata, non-structural, structural) or Fitsioris and Conklin's
  Table 2 (18 passages, 15 kept by the authors, six types such as passing tone, neighbor tone, fermata).
- *The interim ruling on OQ-L2-13.* Your ruling of 2026-10-05 that L2's chord-tone and elaboration assignments are
  learned and graded *"only through the chord labels"* until a collection marking chord tones and elaborations note by
  note, independently of the chord labels, is found or commissioned [relayed: M-S44 (f), line 2964, checked there at the
  L2 specification]. On 2026-12-11 at 17:39 you widened its grading half to RomanText's `Pedal:` lines, its rule for the
  fit unchanged [checked: the rulings log, that entry].
- *The DCML schema annotations.* A published dataset of schema instances in the 54 movements of Mozart's piano sonatas,
  which the project holds as a clone at commit `76f810a1a5…` (*the pin*: the one commit the clone holds, at which every
  count below is taken). The paper that publishes it counts 244 instances in its Table 1, in twenty subtypes; the clone
  holds 273 entries at the pin. The annotations are kept as one file per schema per movement (*an annotation file*).
- *The identification.* The way §C6.13 picks out the 244 of the 273 entries read as the paper's: the authors' own code,
  in its saved run, printed thirty warnings naming entries its check excluded; a script of ours matched 29 of those
  warnings to one clone entry each; the clone less those 29 holds as many entries as Table 1 in every one of its twenty
  subtypes. Those 244 are graded; the 29 are *not admitted*. That the 244 are the paper's entries is read, not shown
  [relayed: §C6.13, lines 6931 to 6954].
- *Stage position.* A schema instance is a run of stages, each a group of notes. The stage position is where a stage
  starts: for an annotated instance, the earliest onset of the notes its stage selects; for one the analysis finds,
  the start of the window that stage occupies (one of the four §0 terms).
- *M-S10's bound.* Until the accuracy of a ground truth is measured, every agreement reported against it carries that
  fact as a declared bound beside the value [checked: M-S10, lines 528 to 529].
- *VL-C; row 13's taxonomy.* Two candidate texture classifiers: VL-C, the outgoing design's own classifier into four
  fitted classes; row 13's taxonomy, a published scheme of groups of parts per bar with roles of melody, rhythm and
  harmony.
- *Block (D)'s caveat.* A passage of today's gate policy (`docs/rules/gate_and_preset_policy.md`, block (D)) that
  sorts some chord-root failures by their cause.
- *First kind, second kind* (your ruling of 2026-12-13, 21:23). A reader's finding is of the first kind if its
  correction changes what is graded, by which value, on which pieces, or what is adopted; of the second kind otherwise.
- *The analysis's reading.* What the analysis concludes about the music (its chords, keys, phrases). Kept apart from
  the label [reading], which marks an inference of this session.
- *Derived, ratified, landed.* A statement is *derived* when written and checked but not yet ruled on by you;
  *ratified* when you have ruled it; a file is *landed* when Claude Code has committed it to git.

**Documentation and algorithm, stated apart** (your rule of 2026-10-07).
- *What changes an algorithm of the analysis: nothing on this surface.* Each statement says how a candidate input or an
  unread fact would be graded or checked; none adopts an input, changes a *Consumes* line or removes a fact, and an
  adoption is a ruling of its own [checked: §C6.16, its closing paragraph, lines 7803 to 7806]. None of the four
  questions changes an algorithm (each says so in §1).
- *One ruled algorithm change stands beside this portion, not on this surface.* MP-3 (c), Simple Picker's threshold,
  amended to the first author's code (your rulings of 13:29 and 13:46 today). It changes the algorithm as the axis
  specification defines it once its edit list
  `records/cowork/edit_lists/edit_list_axis_mp3_picker_threshold_2026_12_14.md` is applied; it is not applied yet. M-S74
  (b) reads MP-3 (c) as amended [checked: M-S74 (b), lines 7529 to 7538].
- *What is a rule of the measurement or documentation only: everything the portion writes.* No statement changes a
  running measurement tool, gate, committed reference or ruled convention [reading: from the statements as read];
  §C6.16's opening note says the same of its own items for running tools, gates and committed references [checked:
  lines 7738 to 7739].
- *The currently decided method* (the standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §3
  [checked]): the five specification files at the blobs of commit `f1787735cb…`, the L3 file since at its blob
  `6b1d31e333…` of commit `38b4829e8b…`, read with the rulings named there. In plain terms for this portion: L2 decides
  the harmonic spans with their chords and keys, and which notes are chord tones or elaborations, reading L1's per-voice
  relations as evidence for elaborations (L2-S24); L3 decides phrases, cadences and sections. Of the axis facts M-S71
  (a) lists, only the per-voice profiles are read by a layer (L3) [relayed: M-S71 (a), line 7225]; M-S74 (a) names six
  facts no layer reads. MP-3
  stands at its wording ratified 2026-12-06 until the edit list above is applied. Nothing on this surface changes any of
  this.

**What the portion says, statement by statement** (§C6.14).
1. *M-S70, the textbook's four-part rules and voicing positions* (Aldwell, Schachter and Cadwallader; candidates for
   PW-3 (b) and VC-2 (b)). The rules are graded by **recall** of the listed departures in Bach's chorales, per list and
   per class, with uncertainty ranges resampled by chorale, or by work where several chorales are movements of one
   work; **no precision**, since neither list claims to be complete.
   The two lists are never pooled. A listed departure is graded only where the score file graded actually holds it.
   **Class agreement** (whether the analysis's own facts put a found departure in the list's class: an elaboration in
   L2 against *non-chord tone*, an L3 phrase end against *fermata*) is not formed while the interim ruling on OQ-L2-13
   stands unwidened; that is question 1. Injected violations check the rules' computation and grade nothing. Rules no
   list reaches (crossing, spacing, doubling, the two resolutions) are graded by no value until a human record is found
   (OQ-M34). The voicing positions follow from VC-1 by definition: checked on hand-worked slices, no ground truth held
   (OQ-M30 for outside four voices).
2. *M-S71, the per-moment coupling of axis facts to the spine.* A fact a layer could read without a cycle is admitted
   only by a **with-and-without comparison**: two versions of the analysis that differ in that one fact, both fitted on
   the same fit pieces, the choice made on development pieces, both graded once on the same test pieces, paired. The
   test values decide whether the candidate goes to you for adoption or comes to you as a STOP. The values are those
   that grade the analysis's reading at that layer. Only values that would
   stop the adoption of L2's fitted weights can stop it. No effect size is taken from the literature; none was found.
3. *M-S72, stream inference.* Graded by what it does to the analysis's reading: a with-and-without comparison in which
   a stream method supplies links to a note's stream neighbors where L2 lacks them, or where the stream's neighbor
   differs from the voice's, values formed over the *chordal-voice
   duration* (where a voice sounds chords) and over a solo-writing corpus (the DCML Bach solo pieces). The streams'
   own agreement with an annotation of heard lines is a diagnostic only, with no ceiling (OQ-M31). A method that infers
   its own harmony is not compared here. MP-5's highest-note rival is compared the same way once its input exists.
4. *M-S73, texture.* A texture judgment is admitted only by M-S71's comparison. VL-C's classes are named by no human
   annotation and are not graded against one; row 13's taxonomy has no held annotation (OQ-M33); the held per-bar
   texture annotation of nine Mozart movements grades only a classifier of its own syntax, beside a trivial baseline,
   with no ceiling.
5. *M-S74, the six axis facts no layer reads.* Each is declared dormant with its future reader named, and checked or
   graded before a reader rests on it. Melodic-phrase boundaries: computation checked by hand-worked cases first, then
   graded against the phrase marks of Bach's solo pieces written in one notated voice (the Essen folk songs published
   beside, deciding nothing). Stock-pattern instances: graded against the 244 admitted DCML schema entries by stage
   positions and M-S47's matching. Relative motion, vertical intervals and voicing: checked by hand-worked cases. The
   stand-in (*not analysed*): checked by its coverage.

**Four terms defined, and values formed: a departure, named.** The granularity surface ruled on 2026-12-09 says
chapter 6 *"only assigns metrics the earlier chapters define"* (its item 3). This portion does more, as the two earlier
portions did and as you ratified for both: it defines the four §0 terms named in the banner, and it forms values no
earlier chapter defines: M-S70 (c)'s recall of listed departures and class agreement, M-S71 (e)'s values over the
duration where the two versions differ, M-S72 (b)'s values over the chordal-voice duration and over the duration of
differing stream links, M-S72 (d)'s link and note-assignment values, M-S73 (d)'s per-element value with its two
baselines, and M-S74 (b)'s boundary values and (c)'s instance and stage values [checked: §C6.13, lines 7000 to 7008].
Ratifying the portion accepts the departure.

**Open questions handed on** (§C6.15; the next number becomes OQ-M35).
- *OQ-M30:* whether an annotation of the voicing positions outside four-voice writing is found or commissioned and
  published, so that it could be ground truth.
- *OQ-M31:* whether the released Telemann fantasias (voices annotated note by note) are acquired as the reference for
  M-S72's stream diagnostic.
- *OQ-M32:* question 1 below. If you answer it, it is settled, not handed on.
- *OQ-M33:* whether Le and others' published annotation of row 13's texture taxonomy (24 symphony movements) is acquired.
- *OQ-M34:* whether a published human record of the other rules' departures exists; a question for Academia.

**The comparison with today's measurement design** (§C6.16, seven items) is findings for you; it changes nothing
running. In short: most of the portion has no counterpart today; the gate policy names a *"voice-leading-aware"* fix
for a root ambiguity but measures no gain from it; block (D)'s caveat sorts some root failures to voice leading with no
figure; the gate's chorales are the most homophonic slice, where stream and texture gains would hardly show; whether
today's `bach_suites` is the Bach solo corpus is not established; transposed editions hide no listed departure; no
style preset conditions the analysis's reading on texture.

**Audit questions set aside** (§C6.17): four, each from §C6.16 or the outgoing voice-leading design: whether block
(D)'s sorting of root failures can inform M-S71's prediction; whether `bach_suites` is the Bach solo corpus; whether the
outgoing design's texture-classifier reproduction is a check of computation or a result; whether its counts of the held
annotations reproduce on the clones, and what its *"244 at the paper snapshot"* names. §C6.17 also records one
correction already made: M-S70 (f) and OQ-M30 no longer ask for an annotation *"made by this project"*, which would be a
self-annotation (M-S1; convention 1 (iii)).

## 1. The four questions

Each question is put alone, in a later turn, in the order given. Question 4 ratifies the portion as questions 1 to 3
leave it.

### Question 1 — OQ-M32: may the two lists' classes grade L2's chord-tone and elaboration assignments?

**The passage it is about** (OQ-M32, lines 7708 to 7711 [checked]): *"Whether the grading half of the interim ruling on
OQ-L2-13 is widened to the classes of the two lists of listed departures, as it was widened to RomanText's `Pedal:`
lines (M-S44 (f)), so that class agreement can be formed; it grades L2's assignment of chord tones and elaborations
against a class written outside any chord label. The user's to rule. Needed before class agreement is formed; the
recall per class does not need it."* And M-S70 (c), lines 7153 to 7156 [checked]: *"While the interim ruling on
OQ-L2-13 stands, class agreement is not formed"*.

**What is at stake, plainly.** When the rules find a listed departure, each list also says what kind it is: Dahn's
*non-structural* (it vanishes when non-chord tones are removed), Fitsioris and Conklin's *passing tone* or *neighbor
tone*, both lists' *fermata* (across a phrase end). Class agreement asks whether the analysis agrees: did L2 call one of
the four notes an elaboration, did L3 put a phrase end there. That grades L2's assignments against a human judgment
written outside any chord label, which the interim ruling does not allow unless you widen it, as you did for
RomanText's `Pedal:` lines [reading: M-S70 (c), line 7153]. The recall of the rules is formed either way. The lists
hold some tens of departures in all (Dahn 54 with six more apart, Fitsioris and Conklin 15 kept) [relayed: M-S70 (b),
lines 7126 to 7133], so any value is small and its range wide (#24). Neither list's accuracy is measured by anything in
this portion [reading], so every value against them carries M-S10's bound (#21) [checked: M-S10, lines 528 to 529].
The fermata class differs from the other two: it compares a listed departure with L3's phrase ends, not with L2's
assignments, and the bar in M-S70 (c) is stated for L2's assignments [checked: M-S70 (c), lines 7149 to 7156].

**Which kind of change?** A rule of the measurement, and documentation. No algorithm of the analysis changes: the
interim's rule for the fit (*"any counted table touching chord tones and elaborations is counted from roles derived from
the chord labels"*) is unchanged under every alternative, and OQ-L2-13 itself stays open. The ruling of 2026-12-11,
17:39 states this for the `Pedal:` widening [checked: the rulings log, that entry]; that it holds here too is
[reading]. The currently decided method is as stated in §0.

#### A — widen the interim's grading half to the two lists' classes

Class agreement is formed as M-S70 (c) defines it, by a map from the analysis's facts to each list's classes declared
and pinned before the measurement runs. OQ-M32 is settled. Owed by the edit list: M-S70's heading, (c), *Defense* and
*Falsifier* reworded to drop *"once OQ-M32 allows it"* and the bar; OQ-M32 marked settled; and, as for the `Pedal:`
widening, one sentence beneath OQ-L2-13 in the L2 specification recording the widening, its rule for the fit
unchanged. The exact wordings are written and put to you before the edit list (standing file §2 item 5).
- *Towards the objective:* the departures are the place in M-S70 where a human judgment about chord tones and
  elaborations meets the analysis note by note; class agreement is what makes M-S70 grade the analysis's own decisions
  and not only the rules' computation [reading: from M-S70's *Defense*, lines 7196 to 7199, checked].
- *Towards the principles:* #12 (human evidence that is held is used, not dropped); #14 (one ratified step); the
  precedent of 17:39 [reading]. The small count and missing agreement are carried as bounds (#21, #24), not as a reason
  to drop the value.
- *Meta level:* a rule of the measurement, acting on what is graded once M-S70 runs.
- *Cost:* a few wordings in one edit list and one sentence in the L2 specification; nothing runs now (M-S70's rule set
  is a candidate, not built).

#### B — do not widen now; OQ-M32 handed on open

M-S70 (c) stands as written: class agreement not formed; the recall per class formed. OQ-M32 waits until M-S70 is
built, when the question can be put with the transcribed lists in hand.
- *Towards the objective:* nothing lost now, since M-S70 runs only once its candidate is proposed; the decision is made
  later with the lists transcribed and their classes read.
- *Towards the principles:* keeps the interim as narrow as it stands until a note-by-note collection is found, which is
  what the interim was for [reading].
- *Meta level:* leaves an open question open.
- *Cost:* none now; a later surface.

#### C — do not widen; class agreement removed from M-S70

M-S70 grades recall only, per list and per class; class agreement and OQ-M32 are removed.
- *Towards the objective:* M-S70 then measures the rules' computation and the choice of domain, and no longer the
  analysis's own decisions at the departures; a held human judgment is left unused.
- *Towards the principles:* contrary to #12 (information dropped, not carried) [reading].
- *Meta level:* a rule of the measurement.
- *Cost:* a few deletions in one edit list.

#### D — form class agreement for the fermata class now; the two classes that grade L2 wait on OQ-M32

Class agreement is formed for the fermata class alone, as the share of found fermata-class departures that cross an
L3 phrase end; the non-structural and structural classes, and Fitsioris and Conklin's elaboration types, wait on OQ-M32,
handed on open.
- *Towards the objective:* little beyond what chapter 5 already grades: M-S47 grades L3's phrase ends against human
  phrase marks over whole pieces, where this would grade them at a few tens of points [reading].
- *Towards the principles:* keeps the interim untouched (as B) while using the part of the lists it does not reach
  (#12).
- *Meta level:* a rule of the measurement.
- *Cost:* the class map and M-S70 (c) reworded to split one class out, the wordings put to you before the edit list.

#### Recommendation: A

The lists' classes are a human judgment, and the interim ruling exists to keep L2's *fit* from roles derived from
chord labels; grading at a few tens of hand-classified points feeds no fit, as the `Pedal:` lines did not, and you
widened for those. B is reasonable if you would rather decide with the lists in hand; it costs nothing now. D splits
off a value that adds little to M-S47. My confidence in A over B is moderate.

### Question 2 — the last reader's T6: has the first route of the identification failed?

**The passage it is about** (§C6.13, lines 6949 to 6952 [checked]): *"The identification is read as not having failed
in the sense of the ruling of 13:29: 29 of the thirty warnings name one pin entry each, the thirtieth names an entry the
pin does not hold, and the kept counts equal Table 1's in all twenty subtypes; so the authors' code is not run on the
pin, and the fallback to all 273 entries is not used [reading; the user's to correct]."*

**What your ruling said** (13:29 today, Decision 3, C [checked: the rulings log]): the entries graded are those that
pass the authors' own check, *"identified first from the saved run's warnings and, if that fails, by running the
authors' code; if neither can be done, all 273 entries at the pin with the bound that up to 29 lie beyond the paper's
count"*.

**What is at stake, plainly.** The authors' code printed thirty warnings in its saved run, on some state of the
annotations that is not recorded and not shown to be the paper's own run. Our script found a clone entry for 29 of them. The thirtieth names a `fonte.2`
entry in K309-3 that the clone does not hold, so the authors' run was not on the clone's state [relayed: §C6.13, lines
6942 to 6946]. The match rests on note IDs: of the 29 notes the warnings print, 17 equal the clone's notes in pitch,
onset and offset, and 12 have their onset shifted, which is read, not established, as a repeat unfolded differently
[relayed: §C6.13, lines 6958 to 6962]. The kept counts equal the paper's table in every subtype. Running the authors'
own check directly on the clone would show which entries fail at the clone itself, without going through the note IDs.

**Which kind of change?** A rule of the measurement (which entries are graded). No algorithm of the analysis changes,
under any alternative.

#### A — not failed: keep the identification as written

The 244 are graded, the 29 not admitted, with the identification's bounds published beside every value (as now).
- *Towards the objective:* the identification agrees with the paper's counts in all twenty subtypes; the graded set is
  the best-supported one held.
- *Towards the principles:* #16 (declared and pinned before the run); its bounds are published (#24). But the 12
  shifted onsets leave the note identity a reading, which #19 would want established [reading].
- *Meta level:* a rule of the measurement.
- *Cost:* none.

#### B — failed: run the authors' code on the clone now

Under the ruling's next route, Claude Code runs the authors' check (their Julia notebook and `classify.jl`) on the
clone at its pin; the entries it keeps are graded; if it cannot be run, all 273 are graded with the bound.
- *Towards the objective:* the graded set comes from the authors' own check at the object graded.
- *Towards the principles:* #19 (established at the object, not inferred from a saved run).
- *Meta level:* a rule of the measurement, acted on now for a measurement that is dormant (M-S74 (c) runs only once a
  reader is proposed for the stock-pattern instances).
- *Cost:* a Claude Code run with a Julia setup now; if the code does not run, the fallback grades all 273 entries, up
  to 29 of them beyond the paper's count, with that bound.

#### C — not failed now; the authors' code run on the clone at the build, before any value of (c) carries load

A as written, plus: at the build, before M-S74 (c) is first measured, the authors' check is run on the clone at the pin
as a check of the identification (#19's reproduce-check); if its kept set differs from the 244, the difference is a
STOP put to you before any value is used (#13); if it cannot be run, the identification stands with its bounds.
- *Towards the objective:* the same graded set now, established at the object before it carries load.
- *Towards the principles:* #19 (established before use, as M-S74 (c) already requires for Academia's census, line
  7594 [checked]); #13 (a difference surfaced, not absorbed).
- *Meta level:* a rule of the measurement.
- *Cost:* nothing now; one step at the build. One sentence added to M-S74 (c) and one to its *Falsifier*, the wordings
  put to you before the edit list.

#### Recommendation: C

The identification is well supported, and the measurement is dormant, so nothing is gained by running the authors'
code today (B); but the note identity of 12 of the 29 notes the warnings print is not established, and the place to
establish it
is before the first value rests on it. A is acceptable if you judge the counts' agreement sufficient. My confidence in
C over A is moderate.

### Question 3 — the last reader's T9: do fifteen annotation files enter the schema precision?

**The passage it is about** (M-S74 (c), lines 7592 to 7597 [checked]): *"Precision for a schema is formed only over
movements for which its annotation holds a file, a missing file not being evidence that a movement holds no instance
(…). A file whose entries are all not admitted is still a file the annotation holds, so its movement enters precision
for that schema; fifteen files at the pin are such (…) [reading; the user's to correct]."*

**What is at stake, plainly.** Precision asks what share of the schema instances the analysis finds are in the
annotation. It is formed only where the annotators looked: a movement with no file for a schema is left out, since no
file is no evidence that the movement holds no instance. Precision is formed schema by schema, so the unit is one
annotation file, one schema in one movement. At the pin, fifteen files hold only entries that are not admitted
(entries among the 29); they lie in twelve movements, three of which carry two such files [relayed: M-S74 (c), lines
7595 to 7597, and the last reader's T9, from the identification's output]. If those files enter, an instance of that
schema the analysis finds in that movement counts as unmatched unless it pairs with one of the not-admitted entries; if
they are left out, nothing of that schema found there counts. The clone keeps a file for a schema in a movement even where it holds
no instance (747 of its 865 files hold none [relayed: the eighth answers file, S7]), which reads as *the annotators
looked here*. But whether the paper's own state of the dataset had these fifteen files is not known: no state of the
history as cloned holds the paper's counts [relayed: §C6.13, lines 6918 to 6921].

**Which kind of change?** A rule of the measurement (on which movements precision is formed). No algorithm of the
analysis changes, under any alternative.

#### A — they enter precision (as written)

- *Towards the objective:* uses the clone's own sign that the schema was looked for in those movements.
- *Towards the principles:* #12 (nothing dropped). Rests on reading a file at the pin as a file of the paper's
  dataset, which is not shown [reading].
- *Meta level:* a rule of the measurement.
- *Cost:* none.

#### B — they are left out, counted and published

- *Towards the objective:* precision only where the publication's admitted entries show the schema was annotated.
- *Towards the principles:* consistent with admitting by the publication; drops the evidence of fifteen files (#12).
- *Meta level:* a rule of the measurement.
- *Cost:* one clause in M-S74 (c) and its *Falsifier*.

#### C — they enter, and precision without them is published beside, never in place

A as written, plus precision without those fifteen files, published beside, so that what they do to the value
is seen; as M-S74 (b) publishes its single-note values beside its full values.
- *Towards the objective:* the headline keeps the clone's evidence, and the effect of the open point is visible.
- *Towards the principles:* #12 and #15 (both read on the full surface); the unestablished reading shown, not hidden.
- *Meta level:* a rule of the measurement.
- *Cost:* one more published value, and one sentence in M-S74 (c) and in its *Falsifier*, the wordings put to you
  before the edit list.

#### Recommendation: C

Neither reading of the fifteen files is established, and publishing the value both ways costs one figure. A is the
plain reading if you prefer no extra value. My confidence in C is moderate.

### Question 4 — ratify chapter 6's voice-leading portion

**Which kind of change?** A ratification of rules of the measurement and documentation. No algorithm of the analysis
changes, no value is added to those that stop the adoption of L2's fitted weights or to what L2's fit aims at, and no
running measurement tool, gate, committed reference or ruled convention changes [reading: from the statements as read,
and §C6.16's closing paragraph]. The currently decided method is as stated in §0.

#### A — ratify the four §0 rows and §C6.13 to §C6.17 as checked, corrected, and settled by questions 1 to 3

With it, named: statements M-S70 to M-S74; the four §0 terms; the values formed and the departure from item 3 of the
granularity surface; OQ-M30, OQ-M31, OQ-M33 and OQ-M34 handed on open (and OQ-M32 as question 1 leaves it), the next
number OQ-M35; §C6.16's comparison as findings for you; §C6.17's correction and its four audit questions; the
corrections of the last reader's T1 to T12 as answered (§2 below); and the rules marked [reading] in §C6.13 to §C6.17, as listed in §2,
as written. §C6.18 and the readers' records in `records/cowork/measurement_design_ch6/` stand as the record of the
checking and are not ruled on.
- *Towards the objective:* each voice-leading input routed to this phase now has a defined way to be graded or
  checked before it is proposed for admission, or the open question that must be settled first (MP-5's rival waits on
  its input; a voicing position outside four voices on OQ-M30), so an admission is judged on a measured difference with
  its uncertainty.
- *Towards the principles:* #14 (one ratified step); #19 and #20 (oracle checks before use, choices on development
  pieces, test values deciding only as stated); #6 (M-S47's matching and M-S71's comparison reused rather than new
  procedures) [reading].
- *Meta level:* a ratification of rules of the measurement; it acts on the measurement, not on the analysis.
- *Cost:* one edit list (status lines, the banner's clause, and the wordings questions 1 to 3 call for) and one Claude
  Code run, landed with the Cowork side's files not yet in git.

#### B — do not ratify

- *Towards the objective:* the measurement-design phase stays open, and nothing is gained unless a defect is named
  that the readers missed.
- *Towards the principles:* right only if a statement is shown to break a principle; none is named here.
- *Meta level:* acts on the governance of the work, not on the measurement.
- *Cost:* the portion stays derived, and a later sitting rereads it.

#### Recommendation: A

Nine readers and one last reader checked the portion; the last reader's twelve findings were all of the second kind as
corrected, and the two that could be read the other way are questions 2 and 3. The portion adopts nothing, and adds
nothing to the values that stop the adoption of L2's fitted weights or to what L2's fit aims at. My confidence is
fairly high.

## 2. What you ratify with question 4, named for your reading

**The last reader's findings, T1 to T12** (`records/cowork/measurement_design_ch6/ch6_portion3_last_reader_findings_2026_12_14.md`,
blob `ae9c7f1dfd…`; answers beside it, blob `a2219c1e57…` [checked: `git hash-object`, this session]). All twelve
upheld and corrected; none of the first kind as corrected [checked: the answers file]:
- *T1:* M-S74 (b) now says that at every strength with two or more earlier strengths MP-3 (c) fixes the threshold's
  form but not how far back the earlier strengths reach; the check's expected answer there is MP-3 (c)'s form over the reach the pinned rule declares.
- *T2:* the run's 244 positives are the entries the authors' check keeps; that they are the paper's 244 is read, not
  shown.
- *T3:* the 29 are *identified with* 29 of the thirty entries the authors' check excluded, not stated as those entries.
- *T4:* *"add no evidence"* narrowed to *"do not show that the 244 are the paper's entries"*.
- *T5:* *"whole history"* narrowed to the history as cloned on 2026-12-14, the 296 commits reachable from its refs.
- *T6:* the identification read as not having failed, written as a reading yours to correct: **question 2**.
- *T7:* §C6.17's audit question (4) and §C6.13's sentence on it reworded beside the history census.
- *T8:* *"29"* used for entries and for notes in adjacent sentences, now told apart.
- *T9:* the five empty stages are all among the 29; an annotation file holding only not-admitted entries enters
  precision, a reading yours to correct: **question 3**.
- *T10:* blobs added for the look-up record and the edit list; the axis-file claim cited at the axis file; the
  archive's full folder; the rulings log added to the derivation paragraph's reads.
- *T11:* the ground of *"admitted"* restated (M-S9 (a) through the publication), and the ruled part no longer labeled a
  reading.
- *T12:* M-S74's *Falsifier* names both bounds of §C6.13; its *Status* names the ruling of 13:22 for the last reader.

**The rules marked [reading] in §C6.13 to §C6.17, ratified as written unless you name one.** These are the readings
that carry a rule, as they stand now; readings of a fact only (what a cited file says) are not listed, nor are §C6.16's
readings, which are findings for you and change nothing running. The readings the earlier answers files added about the
picker's weights and spread (the seventh reader's T4, the eighth's S5 and S6, the ninth's R7 to R10) and about
admitting entries through the publication, by a dated state of the history, or by an analyst named in the repository's
or the annotation's own record (the seventh's T1, the eighth's S2 and S3, the ninth's R2 and R3) were replaced by your rulings of 13:29 and 13:46 and are not in the
text [checked: §C6.18, lines 8144 to 8149, and M-S74 (b) and (c) as read]. Those marked *yours to correct* in the text
are marked so here.
- *§C6.13:* in this portion *annotation*, *label* and *ground truth* also cover a published human record of a fact
  that is not a Roman numeral, M-S1 and M-S9 applied to it. A recall against Fitsioris and Conklin's list is a recall
  over their query's reach, published with that bound (*yours to correct*). Every value against the schema annotations
  carries the bound that they are not shown to be independent of a schema matcher (*yours to correct*). The 244 are
  read as the entries the paper counts (*yours to correct*). Both schema matchings run over admitted and not-admitted
  entries together; an instance of the analysis paired with a not-admitted entry counts in precision neither as matched
  nor as unmatched, and is counted and published (*yours to correct*).
- *§C6.13, reading 1:* a fact that follows from published facts by a definition is checked against hand-worked cases,
  not graded against a human annotation; a fact that needs a decision is graded.
- *§C6.13, reading 2:* a candidate is chosen on development pieces only if the comparison shows a difference beyond
  its range in the direction named before the run; on the test pieces its named gain must hold, and no stopping value
  may fall, for it to go to you for adoption; otherwise it comes to you as a finding and a STOP. This goes beyond M-S20
  (b) and (c), as the text says.
- *M-S70:* the three passages Fitsioris and Conklin question are graded apart and published beside, never in the 15's
  values; the example class map is this statement's own; class agreement not formed while the interim stands (question
  1); the ruling's *"remaining chorales as near-negatives"* read as a count published beside the recall, not a
  denominator; for the rules no list reaches, the absence of a record is not established by a search (OQ-M34); the
  positions follow from VC-1 by definition, with no decision.
- *M-S71:* PW-2's facts could be read by L2 too, without a cycle; one set of stop values for a fact and for a fit; for a
  fact named for L2's key changes the local-key share stops nothing while the whole label and the degree still can
  (*yours to correct*); for L2 the comparison measures what a fact adds beyond the per-voice relations L2 already reads;
  permuting a fact in a fitted version is not used.
- *M-S72:* in the second form of L2-S24's loss the voice's own relations stay read and the stream links enter as a term
  of their own, so the versions differ in the links alone; a method that infers its own harmony is not compared here and
  stands, if at all, as a parallel method behind the one entry (`FRAMEWORK.md` §8.7); the chordal-voice duration reads
  approach as well as departure; the second form is found from no published fact, so it is read by corpus, in a corpus
  of solo writing; the elaboration values are named first; the carried item *"with the heard lines
  annotated"* is narrowed to the diagnostic, the analysis's reading graded against harmony annotations (*yours to correct*).
- *M-S73:* the acyclicity qualification read for L3 as for L2; no annotation names VL-C's classes; the nine annotated
  movements can carry no decision of the comparison on their own.
- *M-S74 (a):* none of the six facts is removed; L3 would read the stock-pattern instances only once they are added to
  M-S71 (a)'s list by a ruling; a consumer of the stand-in is named.
- *M-S74 (b):* the ground truth's boundaries are its phrase beginnings, a phrase end giving none; the piece's first
  beginning is not counted where no phrase end is marked before it; the last phrase gives no boundary at its end; a Bach
  solo movement enters only if written in one notated voice, the single-note movements' values published beside; the
  working spans and the publication that grades a shared position are fixed by one rule pinned before the run that reads
  only where the record starts and ends; in a graded run no request to extend a working span is served, and the
  requests are counted (*yours to correct*); a file enters only if it writes at least one counted phrase beginning, and
  the files and beginnings left out are counted under each rule apart, a beginning both rules leave out counted under
  the first-beginning rule only; a boundary is matched once; MP-3 (c) is read as amended; where MP-3 fixes no answer the
  implementation's rule is declared and pinned before the run, and every value is published as resting on it; in the
  hand-worked check the expected answer there is the pinned rule's, and the check then shows only that the
  implementation computes its declared rule; the Essen values decide nothing; the Bach solo pieces carry the grading a reader may rest on; the phrase marks of a
  texture of several voices do not grade a voice.
- *M-S74 (c):* an annotated stage's notes need not lie in the outer lines SP-4 reads; SP-4's rivals and other readings
  are graded apart; instances are matched one to one with a pair's distance the largest of its stage distances; recall
  over stages has its own matching; the fifteen annotation files holding only not-admitted entries enter precision
  (*yours to correct*; question 3); both
  matchings over admitted and not-admitted entries (*yours to correct*, as in §C6.13).
- *M-S74's Defense:* the future readers named are none of them new architecture; stage positions are matched, extending
  the nearest published practice from an occurrence's two ends to each stage.
- *OQ-M30 and §C6.17:* an annotation made by this project's own people would be a self-annotation; a commissioned
  annotation, published with its source, is not (*yours to correct*); the two lists, transcribed by hand, are converted
  annotations, not self-annotations; convention 6 has nothing to grade in the stand-in.

## 3. Points that need no question now

- *(1) A question about ratified M-S47, not this portion* (the fourth answers file, *Not acted on* [checked]). If a
  DCML file puts its first `{` after an opening upbeat, M-S47 (a) counts that beginning, while the analysis's first
  phrase beginning, at the piece's start instant, is not counted; each such file would leave one ground-truth beginning
  unmatched in M-S47's values. M-S74 (b) avoids this by its own rule. Where the held files put their first `{` is not
  established at any object read, so this is not yet a finding. It is carried for you to place. Proposed, if you
  want it: a read-only check of the held DCML files in a later Claude Code run; if any held file does so, it becomes a
  question about M-S47 [reading].
- *(2) MP-3's other unfixed points* (a question about the axis specification, not this portion). Even as amended, MP-3
  fixes no outcome at a voice's first and last onsets with a strength in a working span, at a strength with fewer than
  two earlier strengths, nor how far back the earlier strengths reach [checked: the rulings log, 13:46; M-S74 (b),
  lines 7524 to 7544]. M-S74 (b) needs no answer: the implementation's rule is declared and pinned before any run and
  every value is published as resting on it. Deciding these in MP-3 would change the algorithm, and would be put on its
  own surface if you want it decided.
- *(3) and (4)* are questions 2 and 3.
- *(5) A departure from the ruled route, by an earlier session* (noted by the last reader). Your ruling of 13:22 named
  Claude Code for fetching the schema repository's history; the session of 12:56 fetched it in its own cloud workspace
  [checked: the last reader's answers file, lines 25 to 28; relayed there from the look-up record, line 7]. Since the
  rulings of 13:29, the census no longer decides which entries are graded; it bears on §C6.17's audit question (4) and
  on what is known of the fifteen files of question 3 [reading: from the last reader's T5, its *Kind* line]. Repeating
  it by Claude Code would cost a run and change nothing graded [reading]. Recorded here for you; no act proposed.
- *Owed elsewhere, not on this surface* (`records/cowork/progress.md`, *State*): the MP-3 edit list and the findings
  listed there go to the next gathered specification-edit run; the L3 gaps OQ-M26 (1), (2) and OQ-M27 are owed as an L3
  act with its own surface, when is yours to place.

## 4. What follows the rulings, and what this surface does not do

After the four rulings: the exact wordings questions 1 to 3 call for (if any) are written and put to you, then one edit
list makes the status lines of M-S70 to M-S74 read *ratified*, the banner's clause on this portion read *ratified* with
its range given as §C6.13 to §C6.17, and enters those wordings. Claude Code applies it and lands the Cowork side's files
not yet in git (the progress file lists them), with the MP-3 edit list where the gathered run takes it. With that,
all three portions of chapter 6 are ratified. This surface changes no file and
writes no specification text.
