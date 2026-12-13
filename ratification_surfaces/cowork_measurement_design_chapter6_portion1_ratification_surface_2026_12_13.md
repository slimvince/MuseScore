# Ratification surface — chapter 6 of the measurement-design specification, its first portion (five of the inputs routed to the phase), 2026-12-13

> **STATUS: RATIFICATION SURFACE; NOTHING RULED.** Cowork, 2026-12-13 (Stockholm), model `claude-opus-5-5`, the session
> started 18:41 on `records/cowork/progress.md` ("Next", item 1). What is ruled on is the §0 rows 222 to 226 and §C6.1 to
> §C6.5 of `cowork_derived_specification_measurement_design_2026_12_09.md` as it stands on disk at blob `c48d126e98…` (a
> *blob* is git's fingerprint of a file's exact content), not yet in git [checked: `git hash-object` on the device].
> This session changed nothing in that file. §C6.6 there records how fresh readers checked the portion (two read it whole, five read one correction each); it is the
> record of the checking and is not itself ruled on.
>
> **Three kinds of change, named so that no word carries two senses.** *Documentation only*: wording that changes no
> rule. *A rule of the measurement*: a change to how the analysis's output is graded. *An algorithm of the analysis*: a
> change to what the analysis computes or publishes, as its specification defines it.
>
> **The form.** Two questions, neither changing an algorithm of the analysis. Question 1 changes a rule of the
> measurement; it is a real choice that changes no algorithm, so it comes in the short form of the standing file §1 item
> 22 (the rulings log, 2026-12-09, 08:10): each alternative with one line towards the ultimate objective
> (maximum-precision inference, #4), one towards the guiding principles, and one on its meta level (whether it acts on
> the analysis, on a measurement tool or on the project's own governance), with a fourth line on its cost, and a
> recommendation. Question 2 is the ratification, with the question of an eighth reader inside it. They come in later
> turns, one per turn, after you have read this.
>
> **Checked** by one fresh reader before any question is put; its 20 findings are recorded word for word, each with
> what was done, in `records/cowork/measurement_design_ch6/ch6_portion1_surface_reader_findings_2026_12_13.md`.
>
> **Labels**, only on claims that carry a decision: [checked] read at the object by this session; [relayed] taken from
> a record this session did not re-read at its own home; [reading] this session's inference, yours to overrule.
>
> **Principles named below** (`CLAUDE.md`): #1 build only on established fact and published theory; #2 specific research
> over general; #6 one implementation per concern; #9 measure only on accurate corpora; #12 no information loss; #14
> every change ratified as one step; #15 verify the full output, not one value; #17 the premise gate; #19 no measurement
> tool trusted until established; #20 no value graded on data that helped fit it; #24 every value with its uncertainty.

## 0. What is being decided, from the beginning

**The phase and the chapter.** The measurement-design phase writes down how the analysis's output is compared with human
analyses, one chapter at a time, each ratified before the next rests on it. Chapters 1 to 5 are ratified, the last
portion of chapter 5 today at 13:15. Chapter 6 takes the inputs the record has routed to this phase (candidate rules,
groupings, ways of weighing readings, sets of cases, proposals for evaluation). For each it says how the input would be
measured and against which ground truth, using what chapters 1 to 5 define, or why no ground truth exists. **It adopts
nothing.** Each input is measured before anything is adopted, and adopting one into the analysis is a ruling of its own.
The chapter is cut into three portions: this one (five inputs), the comparisons portion (the research compilation's
empirical comparisons, C7 among them), and the voice-leading portion. Two fresh readers read this portion whole, and
five more each read the changes of one correction; at 18:34 today you ruled when it goes to this surface (the rulings
log).

**Documentation and algorithm, stated apart** (your rule of 2026-10-07).
- *What changes an algorithm: nothing.* I read again, statement by statement, whether any of M-S60 to M-S64 changes the
  analysis's algorithm as the specifications define it, and found none; §C6.4 says the same [checked: lines 5995 to
  5997]. M-S60 grades a candidate rule for the principal chord symbol and says adoption is a ruling of its own [checked:
  its (c), lines 5653 to 5658]. M-S61 grades a nested key-area grouping only *"if built"*, and nothing is built
  [checked: its heading, line 5693]. M-S62 is
  dormant until a second inference method is admitted, which is a separate ruling [checked: its (e), lines 5763 to
  5766]. M-S63 is a set of cases for checking measurement tools. M-S64 grades how the analysis handles one kind of
  moment, and its (a) adds no measurement.
- *Nothing here adds to the values that stop the adoption of L2's fitted weights, or to what L2's fit aims at.* (The
  portion does say how other fitted values would be graded if they ever exist: a grouping's weights, M-S61 (c), and
  the maps of M-S62 (c).) M-S20 (b) lists the values whose fall stops the adoption of
  L2's fitted weights: chapter 2's values and modulation correctness [checked: lines 982 to 985]. Chapter 5's widening
  of that list reaches *"every agreement value the chapter defines"*, that is chapter 5's own [checked: lines 2304 to
  2307]. M-S64 (f) makes its values diagnostic, *"published beside chapters 2 and 3's shares and never in their place"*
  [checked: lines 5865 to 5867], and the §0 row *differing duration* calls that value one *"of the analysis's own
  output, not an agreement value"* [checked: line 223]. So no value of this portion stops a fit, and nothing is added to
  what L2's fit aims at [reading].
- *What is a rule of the measurement or documentation only: everything the portion writes.* Each statement is a rule
  of the measurement (how an input is to be graded, if and when it exists) or documentation only. No running measurement tool, gate, committed reference or
  ruled convention changes.
- *The currently decided method* (the standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §3
  [checked]): the five specification files at the blobs of commit `f1787735cb…`, the L3 file since at blob
  `6b1d31e333…` of commit `38b4829e8b…`, read with the rulings named there, the measurement-design rulings on M-S26,
  M-S28 (f) and chapter 5 among them. For this portion, in plain terms: L2 decides the harmonic spans with their chords
  and keys and publishes a principal reading with rival readings, each carrying a mass; L2's combination weights are
  fitted to the acceptable share of the whole label (M-S20 (a)), and one fitted divisor turns its candidate scores into
  masses, so the masses M-S60 reads depend on fitted values; L3 publishes, among other facts, a chord symbol at each
  moment read off L2's principal reading (L3-S6), and key areas, each a maximal run of spans sharing one tonality in that
  reading (Ruling 2 of the key-areas record, 2026-11-03). There is one inference method. Nothing on this surface changes
  any of this.

**Words used below, in plain terms.**
- *L1, L2, L3.* Layers of the analysis. L1 reads the notes and the notated meter; L2 decides the harmonic spans
  (stretches of one chord in one key) with their keys and chords; L3 decides phrases, cadences and sections, and
  publishes chord symbols and key areas read off L2.
- *Principal reading, rival, mass.* Beside its main (principal) reading the analysis publishes alternative readings
  (rivals), each with a *mass*, the model's own weight for it. A mass is not calibrated. A *merged chord-symbol rival* is
  L3's grouping of L2's rivals that give the same chord symbol over the same stretch (L3-S6). The *effort setting* is an
  L2 setting stated with its output; below its top setting, summed masses are lower bounds (L3-S6's premise).
- *Chord symbol.* What L3-S6 publishes: the chord's root, quality and bass, without the key or the applied target
  (L3-S5 (iv)).
- *Fit, development and test pieces* (M-S19). Pieces are split by work before anything is fitted: fitted values are
  fitted on fit pieces, choices between alternatives are made on development pieces, and the published values are
  graded once on test pieces, where they decide nothing.
- *Uncertainty range; paired comparison* (M-S18). Each value is published with a range found by resampling; two versions
  compared on the same pieces are compared as a difference with its own range. A difference whose range includes zero is
  not a finding.
- *Ground truth; DCML; RomanText.* The ground truth is the human annotation (chapter 1). DCML is a published annotation
  standard; RomanText is a plain-text format used by the *When in Rome* collection. A *label* is one annotated chord.
- *Marked tone* (M-S45 (a)). A tone a label writes down as replacing a chord member or added to the chord, such as the
  sixth and fourth of DCML `V(64)`, or a RomanText `[add…]`.
- *Global key, local key, applied target.* The DCML standard writes one global key for a piece and a local key that can
  change; RomanText writes no global key. An *applied target* is the chord an applied chord points to (the V in `V/V`).
- *Chord share* (M-S24 (c)): the share of the music, by duration, where the analysis's chord (root, quality and
  inversion) agrees with the label. *Over- and under-segmentation* (M-S13): how far the analysis's spans cut across the
  annotation's, and the reverse.
- *Cadential six-four* (M-S26): the DCML `V(64)` before a cadence; ratified M-S26 (d) credits the analysis's tonic chord in
  second inversion there as one of L2-S29's two readings [relayed: M-S64 (b)].
- *Academia.* The outside research assistant whose deliveries are routed into `reading_pass/research_sorting.md`.
- *An annotation that meets M-S9.* One that passes chapter 1's tests for being usable as ground truth.
- *Ceiling pair* (chapter 4). A piece held with two human annotations; one is set in the analysis's place to measure how
  far humans differ.
- *Convention 9* (`docs/rules/gate_and_preset_policy.md` lines 272 to 285). Whatever decides where the music changes key
  is graded on whether its key changes are right (M-S28), never on the overall agreement share.
- *L2-S29's two readings.* L2's specification allows a cadential six-four to be read either way named above.
- *Derived, ratified, landed.* A statement is *derived* when written and checked but not yet ruled on by you; *ratified*
  when you have ruled it; a file is *landed* when Claude Code has committed it to git.

**What the portion says, one input at a time** (statements M-S60 to M-S64).
1. *The greatest-mass chord symbol* (M-S60). Ruling 3 of the L3 ratification act's face (a) recorded, as a candidate,
   choosing the principal chord symbol by greatest mass rather than reading it off L2's principal reading, and barred
   adopting it before it is measured. The candidate is graded in two rules: (1) as the ruling words it, the single
   merged rival with the greatest mass; (2) as its ground reaches it, the symbol with the greatest mass summed over
   every rival that gives it at that moment. Each, and the decided symbol, is graded on the chord's components against
   the ground truth; the three versions are compared pairwise; the choice is made on development pieces; and beside
   each pair the duration on which its two symbols differ is published, with the chord share of both over it.
2. *The nested, weighed key-area grouping* (M-S61). Whether a coarser view of key areas would help is read off values
   chapters 3 and 5 already publish: whether the analysis changes key more often than the annotators, how precise its
   key changes are, and how long it changes key where the annotation writes an applied chord. If a grouping is ever
   built, its innermost level is graded as a local key; its outermost level against the DCML global key, its own key
   changes not graded since the global key has none; a level between is not graded, since no held annotation writes
   one.
3. *The three routes for weighing readings of different inference methods* (M-S62): fit a combination; calibrate each
   method, then combine; or show them side by side. Chosen among on development pieces, graded once on test pieces.
   Dormant until a second method is admitted.
4. *Batch 36's key-scope set* (M-S63): twelve passages where a *When in Rome* and a DCML analysis of the same score agree
   on the chord and differ on its local key. Used as worked cases for checking the measurement tool that reads labels
   and for M-S29 (c)'s values (on moments where one side writes an applied chord and the other a change of key), once each is reproduced at copies we hold; no rate is taken from it, and it is not a
   ceiling pair.
5. *Simultaneous tones standing beyond the chord that spell another chord* (M-S64); the moments are called the
   *ornament subset* (the §0 row 224), whatever kind of tone stands beyond the chord. Where two or more tones that the annotation treats as
   standing beyond its chord sound together and all the sounding pitches spell another chord, the analysis may wrongly
   change chord. The *false-change share* measures how often it does; the *missed-change share*, over matched passages
   where the annotation does write a new chord, measures the opposite error. Boundaries the analysis places itself are
   already graded by M-S13 (sorting row N-177). Which tones count as standing beyond the chord is question 1.

**The five terms and three restricted values, ratified with the portion** (§C6.1; the §0 rows 222 to 226).
- *Two sets:* the *ornament subset* (the moments of item 5 above) and the *matched change set* (the annotation's
  boundaries of the same shape where the annotation writes a new chord).
- *Two more terms in the §0 row 222,* ratified with the rows: the *decided principal symbol* (read off L2's principal
  reading) and the *greatest-mass symbol* (in its two rules).
- *Three values:* the *differing duration* (for each pair M-S60 compares, where their two symbols differ), the
  *false-change share* and the *missed-change share*.
- *Three restricted values:* the chord share of each version over its pair's differing duration (M-S60 (d)); the chord
  share over the ornament subset; and the over-segmentation over the annotation's spans that hold any moment of that
  subset (M-S64 (c)).
- *Not ratified as wording:* the rule that selects the matched change set. It is declared and pinned at the
  measurement's build, before the measurement runs, and the ratification ratifies that requirement [reading: §C6.1].
- *A departure, named.* §1 item 3 of the granularity surface of 2026-12-09 says chapter 6 *"only assigns metrics the
  earlier chapters define"*; this portion defines five terms, so it does more. That item's rule, that nothing rests on an
  unratified earlier statement, still holds: each term is built from the analysis's output or chapter 1's ground truth
  and published under chapter 2's rules [reading: §C6.1]. Ratifying the portion accepts the departure.

**The rules marked [reading] in §C6.1 to §C6.5, ratified as written unless you name one.** The main ones:
- M-S60 (a): rule (2) is what choosing to maximize the expected duration with the symbol right gives; how the candidate
  draws its stretches and settles equal masses is its build's, not the measurement's.
- M-S60 (c) and (d): the third pair, rule (1) against rule (2), so that a choice can be made where both differ from the
  decided symbol; its differing duration lies within the other two taken together, not necessarily within either
  alone; and the segmentation values can differ outside a pair's differing duration.
- M-S61 (c) and (d), with §C6.5: an outermost level's own key changes are not graded, the global key having none; its
  agreement with the global key never judges a change of the analysis that decides where that level changes key
  (convention 9); the held standards write no level
  between global and local key; conventions 2, 4 and 8 bind a nested level as they bind every key value.
- M-S62 (d) and its defense: the duration on which methods agree shows how agreement between methods goes with agreement
  with the ground truth; route (3) is compared through its best single method.
- M-S63 (d): no rate taken from a narrowly selected set.
- M-S64: N-177 met by M-S13 ((a)); *chord* meaning root and quality without the inversion, and *spell* meaning the
  sounding spelled pitch classes are exactly the chord's members ((b)); the example of a matched passage's shape ((d)); the sense
  of Academia's *surface enrichment* (defense); and the path by which way (C) can widen the subset (premise).

**Whether your ruling of 18:34 is met: read item by item, it is not; read together, it is. Question 2 puts this to
you.** The ruling sends the portion here once no upheld finding changes what a measurement statement says, and it lists
what counts item by item: *"a statement's heading, lettered clauses, defense, premise, false-negative path or falsifier,
a §0 row, or §C6.1 to §C6.5"* [checked: the rulings log, lines 2638 to 2640]. The seventh reader returned five findings,
M1 to M5, all upheld by the sitting that answered them; the reader classed M2, M3 and M5 as wording only, and M4 as
changing a measurement statement, adding that no rule of the file as a whole changes. Two corrections changed what a
lettered clause says:
- *M4* added to M-S61 (c) the sentence that an outermost level's own key changes are not graded, the global key having
  none. §C6.5 already stated the same rule before the correction [checked: lines 6004 to 6008].
- *M1* replaced a false claim in M-S60 (d)'s bracket (that the third pair's differing duration lies *"wholly within
  neither"* of the other two, false where one lies within the other) with *"not necessarily within either one alone"*.
  The reader classed it as wording; the answers file lists M1 and M4 as *"Rules this file derived"* [checked: its lines
  72 to 73].
The answering sitting read the test as met because what the statements say *taken together* did not change, M4's rule
standing already in §C6.5 [relayed: the answers file, M4]. That *together* reading is that sitting's, not words of your
ruling, and it does not cover M1. Item by item, both M1 and M4 change what a lettered clause says, and the ruling would
send these two corrections to an eighth reader before ratification.

**Points that need no question now.**
- *No open question is handed on* (§C6.3). The matched set's rule and which of BS-4 (a)'s three excerpts (BWV 40.8, a
  Corelli suspension chain, the opening of K. 545) we hold are settled at the measurement's build, before it runs. The
  next open-question number stays OQ-M28.
- *The comparison with today's measurement design* (§C6.4, six items) is findings for you; it changes nothing running.
- *One question for the audit phase* (§C6.4 item 3, §C6.5): whether caveat (D) of `docs/rules/gate_and_preset_policy.md`,
  which books the note-identical key disagreements (relative major and minor, tonicization against modulation) as work
  left to the analysis, stands once the ceiling's key-change values (M-S39) are measured.
- *M-S63's set is reproduced first* (its (e)): none of the eight revisions it pins is held in our clones [relayed:
  Batch 36].
- *Owed elsewhere, not on this surface:* the L3 gaps OQ-M26 (1), OQ-M26 (2) and OQ-M27, owed as an L3 act with its own
  surface (the standing file's Owed item 16, when is yours to place); two wording findings of an earlier
  report (*log score* used before it is introduced; *figure* used in the numerical sense) and finding F1 of
  the chapter 5 run, all for the next gathered specification-edit run.

## 1. Question 1: which tones make M-S64's ornament subset (M-S64 (b))

**Which kind of change?** A rule of the measurement only. No algorithm of the analysis changes, and the values are
diagnostic, so none stops a fit.

**The facts.** The subset is the set of moments at which two or more tones standing beyond the label's chord sound
together and all the sounding pitches spell another chord of the analysis's vocabulary. The sonority test is the same
under each way; the ways differ in which tones count as standing beyond the chord, and so in which moments reach two or
more such tones. The DCML standard marks a tone that replaces a chord member or is added to it, and by rule *"not
ornaments (neighbour notes, passing notes, embellishments)"*, save one neighboring motion over one bass note that it
writes as `I I(64) I`; and what it leaves as an ornament follows the harmonic pace the annotator chose [checked: M-S44
(a), lines 2867 to 2893]. RomanText's marks are permitted, not required, and the held clone uses them unevenly
[relayed: M-S64 (b), citing M-S44 (b)]. Academia's §11, item 1, asks for a test subset of *"two or more overlapping NCTs
in different voices"* whose sonority fits another chord, and item 3 for coverage that includes *"consonant
neighboring/passing chords"* [checked: `question-4-evidence.md` lines 330 and 332]. Under every way the moments of a
ground-truth cadential six-four are left out (M-S26). How many moments each way yields on the held corpora was not
counted.

### A — DCML marked tones only

The tones a DCML label marks; a RomanText annotation gives no subset.
- *Towards the objective:* every tone in the subset is one the annotator marked, which takes in simultaneous suspensions
  and added tones; the unmarked simultaneous passing and neighbor tones that item 3 names are left out, since DCML leaves
  ornaments unmarked by rule. How much of the music that is was not counted.
- *Towards the principles:* the firmest ground for membership, the annotator's own mark (#1); grades the false-change
  error on a narrower slice of the output than C (#15), and gives no values on RomanText corpora.
- *Meta level:* a rule of the measurement; it acts on a measurement tool, not on the analysis.
- *Cost:* marked tones are already read for M-S45.

### B — marked tones of either standard

As A, adding the tones a RomanText label chooses to mark; values per corpus.
- *Towards the objective:* more moments than A, and the same simultaneous passing and neighbor tones left out; the
  RomanText moments follow each corpus's marking habits as much as the music [reading].
- *Towards the principles:* the annotator's mark as ground, as A (#1); one rule over two standards whose marks are
  required in one and optional in the other, so a value's meaning varies with the corpus [reading].
- *Meta level:* a rule of the measurement; it acts on a measurement tool.
- *Cost:* as A; M-S45 (a) reads RomanText's marks too.

### C — every sounding tone outside the label's chord (proposed)

Every sounding spelled pitch that is not a member of the label's chord as M-S23 reads it, marked or not, over any
annotation that meets M-S9; the pedal points M-S46 grades are excepted.
- *Towards the objective:* reaches the unmarked simultaneous passing and neighbor tones as well as the marked ones, on
  both standards. Membership then rests on the label's chord and the pace the annotator chose, the same reading the
  ratified chord share already takes of a label over its span [reading]; a member the label leaves unwritten can bring in
  a moment the annotator heard as the label's chord, and the subset's published duration shows its size.
- *Towards the principles:* follows the specific proposal the statement answers (#2) and grades the widest output
  surface (#15); but membership is the measurement's inference from the label, not the annotator's mark, a weaker ground
  than A's (#1); the widening path is declared in M-S64's premise.
- *Meta level:* a rule of the measurement; it acts on a measurement tool.
- *Cost:* no new reading of labels, as for A and B: the label's chord members are read for the chord share already, and
  the pedal marks for M-S46 [reading]. What C adds is a larger subset to check by hand before the tool's values carry
  load (#19).

### Recommendation: C

The measurement exists to catch the analysis turning a simultaneity of tones beyond the chord into a new chord, and C is
the only way that reaches the simultaneous passing and neighbor tones the DCML standard leaves unmarked. Its looseness is
of a kind the measurement already accepts in the chord share, and the premise names it. My confidence is moderate. A's
case is real: under A every tone in the subset is one the annotator wrote down as replacing or added to a chord member,
so its membership rests on no inference of the measurement's. B mixes the two standards' habits and I do not recommend it. Whichever way you choose, the edit list writes it
into M-S64's heading, (b), the premise, the §0 row *ornament subset* and §C6.3, and removes the ways not chosen and the
clauses that apply only under them, former wordings kept, as was done for M-S52 (d) on chapter 5's third portion
[reading].

## 2. Question 2: ratify chapter 6's first portion

**Which kind of change?** A ratification of rules of the measurement and documentation. No algorithm of the analysis
changes, no value stops a fit, and no running measurement tool, gate, committed reference or ruled convention changes.

### A — ratify the §0 rows 222 to 226 and §C6.1 to §C6.5 as checked and corrected, with the ruling on question 1

With it, named: statements M-S60 to M-S64, M-S64 (b) as question 1 rules it; the five terms and three restricted values,
with the requirement that the matched set's rule be declared and pinned before its measurement runs; the departure from
item 3 of the granularity surface; §C6.3 (no open question handed on); §C6.4's comparison as findings for you; §C6.5's
question for the audit phase; and the rules marked [reading], as written. §C6.6 and the readers' records in
`records/cowork/measurement_design_ch6/` stand as the record of the checking and are not ruled on (the banner). M1's and M4's corrections are ratified as the
answering sitting checked them, without an eighth reader: your ruling of 18:34 is read for this portion as met.
- *Towards the objective:* each input now has a defined way to be measured before anyone proposes adopting it, so the
  candidate rules can be judged on evidence rather than argument.
- *Towards the principles:* #14 (one ratified step); #18 to #20 (nothing adopted unmeasured, choices on development
  pieces, test pieces deciding nothing); it departs from the letter of the 18:34 ruling for two corrections, by your
  ruling now.
- *Meta level:* a ratification of rules of the measurement; it acts on the measurement, not on the analysis.
- *Cost:* one edit list and one Claude Code run, landed with the Cowork side's files not yet in git.

### B — an eighth reader first, on M1's and M4's corrections only, then ratify as A

The ruling of 18:34 read item by item. An eighth fresh reader is given only those two corrections, with what they cite;
the portion comes back for ratification once no upheld finding of it changes what a measurement statement says.
- *Towards the objective:* the same as A once ratified; the two sentences are checked by a reader who did not write them.
- *Towards the principles:* keeps the letter of your ruling of 18:34 (#14's ratified step taken on text checked under
  it); M4's rule already stood in §C6.5, and M1 corrects a property of a published duration, so the check guards little
  [reading].
- *Meta level:* acts on the checking process, the project's governance, more than on the measurement.
- *Cost:* one reader and one answering sitting before this surface's question 2 is put again.

### C — do not ratify

- *Towards the objective:* the comparisons portion waits, and nothing is gained unless a defect is named that the
  readers missed.
- *Towards the principles:* right only if a statement is shown to break a principle; none is named here.
- *Meta level:* acts on the governance of the work, not on the measurement.
- *Cost:* the portion stays derived, and the next sitting rereads it.

### Recommendation: A

Two readers read the portion whole and five read each correction, every finding answered; the one real choice is
question 1; the points still open are named and placed. B's case is that your ruling's words, read item by item, are not
met; I recommend A because M4 repeats a rule §C6.5 already stated and M1 corrects a stated property of a published duration, and under
your instruction of 2026-09-26 I judge a further reader on these two sentences to be checking beyond its worth. My
confidence is moderate.

## 3. What follows the rulings, and what this surface does not do

If question 2 is answered B, the eighth reader comes first and question 2 is put again. After the ratification comes
the edit list: the status lines of M-S60 to M-S64 and the banner's clause on this portion become
*ratified*, and M-S64 (b) takes the way ruled. Claude Code applies it and lands the Cowork side's files not yet in git
(the progress file lists them). Then the comparisons portion of chapter 6. This surface changes no file and writes no
specification text beyond what the questions adopt.
