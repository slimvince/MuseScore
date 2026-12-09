# Decision surface — how the measurement-design phase is cut into chapters of work, and where the ceiling's desk simulation sits, 2026-12-09

> **STATUS: DECISION SURFACE; RULED "B" by the user, 2026-12-09, 09:53 (`records/cowork/rulings/cowork_rulings_log.md`,
> entry of that time).** *Former wording, kept:* "DECISION SURFACE, delivered for reading. Nothing is asked in the turn
> that delivers it; NOT RULED."
> Cowork, 2026-12-09 (Stockholm), the sitting started on `records/cowork/progress.md` ("Next", item 2), model
> `claude-opus-5-5`, which verified the landing commit `76374a32a1` at the git objects. **The short form** of the standing
> file's §1 item 22: no algorithm changes, and you have not named this kind of surface, so each alternative carries one
> line on each of the three grounds, and a recommendation.
>
> **Documentation and algorithm, kept apart.** This surface sets only the order of work: into which chapters the
> measurement-design specification is cut, in what order they are written, and where the desk simulation of the
> ground-truth ceiling sits. **It changes no algorithm, and the question it prepares changes none.** The analysis method
> as currently decided is the one the standing file's §3 states: the five specification files (`FRAMEWORK.md`, the L0/L1,
> L2 and L3 specifications and the voice-leading axis file) at the blobs of the second coherence-review edit list, commit
> `f1787735cb…`. No measurement-design statement exists yet; how the analysis is graded today is in
> `docs/rules/gate_and_preset_policy.md`, which this surface does not change.
>
> **Labels**, only on claims that carry the decision: [checked] read at the object by this sitting; [relayed] taken from a
> record this sitting did not re-read at its own home; [reading] this sitting's inference, yours to overrule.

## 0. What is being decided, from the beginning

**The phase.** Measurement design is the fifth of the six phases you ruled on 2026-08-15. Its job, in plain words: write
down, as a specification, how the output of the harmonic analysis is compared with human analyses, which human analyses
count as the standard, and how good that standard itself is. Its finishing condition: *"the measurement layer's
specifications derived and ratified; the ceiling measurement designed (not necessarily run — its own gates govern)"*
(`ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` §3.5) [checked]. It changes no running
measurement tool, gate or committed reference [checked, same place].

**The ceiling.** Open item OI-179 says nobody has measured how far two human analysts agree on this repertoire, so a
remaining disagreement between our analysis and one analyst cannot yet be told apart from a disagreement between
analysts (principle #21). Its measurement is commissioned for this phase, *"desk simulation first"* (#17 (c): trace the
measurement by hand on three to five real cases before building anything) [checked: `open_items/OI-179.md`, the dated
remarks of 2026-08-09 and 2026-08-12].

**The standing reads are already ruled** (your ruling "A" of 2026-12-09, 09:33, on a different surface; the letters
A, B and C below name this surface's alternatives only): a sitting that writes specification statements reads
the ten ruled grading conventions (lines 175 to 313 of `docs/rules/gate_and_preset_policy.md`) and independent sources
first, writes its statement and its defense, and only then opens today's measurement design and compares [checked: the
rulings log and the standing-reads surface §2 A].

**What this surface decides:** the chapters, their order, and the place of the ceiling's desk simulation. The standing-reads
surface §1 item 10 handed this over [checked].

## 1. What the record already settles, stated so it is not asked again

1. **One specification file for the measurement layer, cut into chapters.** The analysis has one specification file per
   layer (L0 and L1 share one), and one home per concern is #6. A chapter is the unit that is derived, compared and ratified; if a chapter's
   surface proves too large to be self-contained, it is split at that chapter without a new ruling, as the L2 and L3
   ratification acts did [reading: carried from the L3 granularity ruling's §2 item 3].
2. **The chapters follow from what the phase's own definition names**, namely metric definitions, grading conventions and
   what-is-ground-truth decisions, plus the ceiling and the inputs the record has routed to this phase [checked: §3.5 and
   the standing file §4, *For the measurement-design phase*]. The cut, with what each chapter covers in plain words:
   - **Chapter 1, the ground truth.** What counts as the standard: the human annotation is the only ground truth
     (convention 1); how an annotation's labels are reconciled with ours (conventions 2 and 8: an exotic mode graded
     against its parent collection's minor; a defensible modal reading the major/minor annotation cannot write is a limit
     of the annotation); which corpora qualify (#9); and that the annotation's own accuracy is a measured quantity (#21),
     measured in chapter 4.
   - **Chapter 2, the common rules of every measurement.** The unit of measurement; how a case the analysis declines to
     answer is counted, and what every reported percentage is taken over (conventions 4, 5 and 6); grading by direction during the rebuild (convention 7); the uncertainty on every reported
     number (#24); held-out data for anything fitted (#20); what the weights of L2's candidate score are fitted to (design
     point DP-P, `FRAMEWORK.md` lines 1267 to 1271); and the observables of the framework's nine behavioral statements B1
     to B9, which need no ground truth (`FRAMEWORK.md` §10.2).
   - **Chapter 3, the chord root, the Roman numeral, and the local key and its mode.** The three axes OI-179 names for
     the ceiling, with conventions 3 (home key and local key both reported), 9 (a modulation finder judged on modulation
     correctness) and 10 (a tonicization label not credited as the annotator's modulated numeral).
   - **Chapter 4, the ceiling measurement (OI-179):** its desk simulation, then its design. Inputs already on the record:
     the When in Rome / DCML analyses against the Bach Chorales Melody-Harmony corpus on the 87 chorales both annotate; the
     two defects any design must handle (that corpus annotates a homorhythmic reduction, a simplified chord-by-chord version of each chorale and not the
     full texture, and its copy here came through a
     machine translation); the proxy premise (agreement between two annotation traditions stands in for agreement between
     annotators, an ASSUMPTION whose validation is owed); and Willingham (2013) and Koops and others (2019) as candidate
     outer bounds, each with the limits handoff entry 1524 §2 item 3 states [checked at OI-179 and entry 1524].
   - **Chapter 5, the other published facts:** the chord's quality and bass note, phrase ends,
     the cadence and its type, the grouping into sections, the figured bass, the harmonic rhythm, and the calibration of
     the published uncertainty; for each, whether any held corpus annotates it.
   - **Chapter 6, the inputs routed to this phase:** seven of the eight items under *For the measurement-design phase*
     in the standing file §4, the eighth being the ceiling of chapter 4 (the greatest-mass merged chord symbol; the nested key-area grouping; the three rival routes for
     weighing readings of different inference methods; Aldwell, Schachter and Cadwallader's four-part rules and voicing
     types; the per-moment coupling of axis facts to the layers, stream inference for L2-S24's declared loss, the
     texture classifier VL-C and row 13's layer taxonomy, which the standing file lists as one entry; the research
     compilation's empirical comparisons, C7 among them; the axis's six facts no layer reads). For each, chapter 6 names
     the metric and the ground truth it will be measured on, from chapters 1 to 5.
   The cut is my reading of the phase's three kinds of content and the routed inputs [reading]; the placement of each of
   the ten conventions is my reading of their wording as the standing-reads surface relays it [relayed].
3. **Each chapter is ratified before the next is derived.** Chapters 2 and 3 rest on chapter 1, chapter 4 on chapters 1 to 3,
   and chapters 5 and 6 on chapters 1 and 2 (a metric is defined against a ground truth; chapter 6 only assigns metrics
   the earlier chapters define). Deriving a later
   chapter on an unratified earlier one would put load on an unchecked premise (#18) and risk redoing it. One sitting may
   derive, compare and put a chapter's surface, as its size allows (the standing file §1 item 5) [reading].
4. **Chapter 6 names a measurement for each input; it does not write each input's full premise ledger.** #17 binds
   *"Before any inference-affecting design is built or probed"*; none of the seven is built or probed in this phase, so
   each one's predictions and desk simulation are written when its build is in front of it (the fix plan). Nothing listed
   is dropped silently: chapter 6 gives each a named metric and ground truth, or says why none exists. The axis's six
   unread facts get a reader named, or are declared dormant with a future reader, as Ruling 1 "A" of the coherence
   review's joint ratification requires [reading, from #17's wording; the six facts' rule checked at the standing file
   §4, Owed item 2].
5. **Literature questions for each chapter go to Academia first**, in its fixed claim format, and each claim is checked at
   the paper before a statement rests on it (the ratified retrospective §3 item 1; the standing file §1 item 15). Chapter
   6's research comparisons need `C:\s\ms-antigravity` connected to that sitting.
6. **Model:** `claude-opus-5-5` for every deriving and ratifying sitting; mechanical work to Claude Code with Sonnet or to
   Codex (the standing file §1 item 23).

## 2. The one choice that remains: where the ceiling's desk simulation sits

**The facts.**
- The record says the ceiling measurement *"opens WITH phase 2, desk simulation first"* (OI-179, 2026-08-09) and that it
  maps to this phase *"desk simulation first, because this is where what-is-ground-truth is decided"* (§3.5) [checked].
  Read alone, that could mean first in the phase.
- #17 (c) asks of a desk simulation first *"does the mechanism FIRE on this case?"* and then *"which term moves, by how
  much?"*. The second question needs a defined unit of measurement and a defined way of counting agreement [checked at
  `CLAUDE.md` #17].
- The alignment convention for the homorhythmic reduction is *"chosen at a desk simulation over three to five pieces with
  its sensitivity reported"* (OI-179, 2026-08-12) [checked]. A rule for lining a reduction up against the full texture is
  a rule about the unit.
- A desk simulation on three to five pieces gives no rate. The framework forbids taking a rate, a count or a proportion
  from its three ground-truth exemplars (`FRAMEWORK.md` §10.4) [checked]; that the same holds for three to five pieces is
  my reading. So the desk simulation's findings are about how the measurement works, not about how far the analysts
  agree [reading].

### A — the desk simulation first, before chapter 1

The chapter 4 sitting's desk simulation runs before any chapter is derived, on a provisional unit and a provisional way of
counting agreement, then chapters 1 to 3 are written, then the ceiling's design.
- *Towards the ultimate objective (#4):* any discovery that the 87-chorale comparison cannot be lined up at all reaches
  chapters 1 to 3 before they are written.
- *Towards the guiding principles:* matches *"desk simulation first"* read as first in the phase; #5 (gather facts when
  they may be scarce). But the provisional unit is an assumption the desk simulation then rests on (#18), and the
  simulation is likely to be redone once chapters 2 and 3 fix the unit [reading].
- *Meta level:* acts on the analysis's measurement.
- *Cost:* a probable second desk simulation [reading].

### B — chapters 1, 2 and 3 first, then the desk simulation and the ceiling's design (chapter 4), then chapters 5 and 6

- *Towards the ultimate objective (#4):* the ceiling is traced and designed on the very unit and agreement rule the
  residual it bounds will be measured on, which is what makes the two comparable, as the commissioned draft proposes
  (OI-179, the remark of 2026-08-09) [relayed: the draft surface itself not opened].
- *Towards the guiding principles:* the desk simulation answers both of #17 (c)'s questions on defined terms, with no
  provisional premise (#18). *"Desk simulation first"* is kept in the sense that it comes before the ceiling is designed
  or built [reading: of the wording].
- *Meta level:* acts on the analysis's measurement.
- *Cost:* one desk simulation. Chapter 1 is written without the desk simulation's findings; since the simulation yields no
  rate, what chapter 1 would lose is a qualitative finding at most [reading].

### C — the whole ceiling (chapter 4) last, after chapters 5 and 6

- *Towards the ultimate objective (#4):* none over B that I can find: chapter 5's facts are not the ceiling's axes.
- *Towards the guiding principles:* as B, but the open item that gates (#19) waits longest.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* as B.

### Recommendation: B

B traces the ceiling on the defined unit, which is the point of measuring a ceiling at all, and does the desk simulation
once. A gains an early qualitative look at the cost of an assumed unit and a likely redo. C delays a gating item for no
gain. The order under B: chapter 1, chapter 2, chapter 3, chapter 4 (desk simulation, then design), chapter 5, chapter 6.

## 3. What this surface does NOT do

It derives no statement, changes no measurement definition, running tool, gate or committed reference, and changes no
algorithm. It edits no tracked file, writes no dispatch, and allocates no decisions-register identity.

*Provenance: Cowork, 2026-12-09 (Stockholm), from the objects named at each label, read through the file tools on staged
copies. No device-shell call was made.*
