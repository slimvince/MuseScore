# Decision surface — how the `CLAUDE.md` split of ruling 4 of 2026-11-27 is to be done, given the earlier rulings on the same subject (2026-11-29; CHECKED §7; NOT YET DELIVERED)

> **What this is.** A decision surface for the user, written by the Cowork sitting booted on handoff entry 1297 before
> any dispatch for the split is written. It is owed because the split, as the record now carries it, meets standing
> rulings of August and September 2026 on the same subject that no handoff entry from 1260 to 1297 names [checked by
> search of entries 1259 to 1296]. A dispatch written without this would settle silently what those rulings left open.
> **[checked]** means read at the object by this sitting; **[relayed]** means taken from a record not re-read at its own
> object; **[reading]** means this sitting's inference, open to the user's overruling.
>
> **Documentation and working procedure only. No algorithm is defined, decided or changed.** The currently decided L3
> method is as `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §4 gives it. Nothing here changes it.

---

## 1. The facts

**1. Ruling 4 of 2026-11-27, as the record carries it** (entry 1260 §0 item 4 [checked]): *"Each span's operative rules
are split from their defences. The rules stay in `CLAUDE.md` and in the session-start read; the defences move, word for
word, to a companion file read when a rule is challenged or its scope is unclear. A move, not a copy. The largest act;
comes last; needs a dispatch Claude Code executes."* Its place in the order was ruled on 2026-11-28 ("2b"): after the
pilot and the standing file, before the first later applier run (Ruling 2 of
`records/cowork/rulings/cowork_rulings_2026_11_28_reading_list_sitting.md` [checked]). Both preconditions are met (the
standing file §6 item 1 [checked]).

Later records gloss *defences* as *"the reasons and histories"* (the reading-list surface of 2026-11-28 §1 item 5; the
standing file §6 item 1 [checked at both]). **That gloss is the writing side's, not ruling 4's own words** [checked: not
in entry 1260 §0 item 4].

**2. 2026-08-17 — the first split of `CLAUDE.md`, already carried out**
(`records/cowork/rulings/cowork_rulings_2026_08_17_governing_surface_split.md`, Rulings 1 and 3 [checked]):
- Superseded or self-declared historical passages, **preserved former wordings**, and passages marked as **declined
  alternatives or accepted costs** were ruled to move, word for word, to an archive companion, with a dated pointer left
  at the site. `CLAUDE.md`'s companion is `CLAUDE_ARCHIVE.md` (14,876 bytes today [checked at the listing]); the pointers
  read *"★ ARCHIVED <date> → `CLAUDE_ARCHIVE.md`: <n> line(s), <class>, opening …"* [checked in `CLAUDE.md`].
- **The defence class was kept narrow:** only spans with an explicit declined-alternative or accepted-cost marker. In
  its words: *"a rule's PURPOSE is operative and stays at site."*
- **Operative rule text stays, and so does every passage in doubt** (the doubt default).
- **One companion per governing file**; per-class companions were declined.
- **The executing dispatch reads every span it moves** rather than trusting its class.

Many former wordings and histories are still in `CLAUDE.md` today, for example *"THE FORMER WORDING WAS:"* under
principle #21 [checked]. [reading: these were left by the doubt default, or written after 2026-08-17.]

**3. 2026-09-08 to 2026-09-11 — the defence arc, closed without moving anything**
- **Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_09_08_defense_satellite_sitting.md`** [checked]: a rule's
  defence MAY stand in a separate file behind a POINTER at the rule's place; the rule does not move. With it, the user's
  own addition: `CLAUDE.md` tells a session that intends to CHANGE a rule to read that file first. That record also gives
  a reading, stated and **not ruled**, that a defence is only what the convention of 2026-08-01 names — *"the published
  research or algorithm adopted, the measurement that decided it, or the constraint that forced it"* — and that a caveat
  bounding how a rule or a value is read is operative, not a defence [paraphrase of its reading (ii)].
- **The extent ruling** of `records/cowork/rulings/cowork_rulings_2026_09_08_extent_rule_sitting.md` [checked], whose
  unit was later replaced by authored end anchors (`cowork_defense_clause_ends_2026_09_08.md` [relayed through the
  2026-09-11 record §3]).
- **The close**, `records/cowork/rulings/cowork_rulings_2026_09_11_satellite_arc_close.md` [checked]: the user chose (C),
  *"ok, go with c. If needed in the future we can revisit this."* Option (A), moving the thirty-four explicitly marked
  defence clauses, was declined. Option (B), first finding the unmarked defences by a second hand pass, was declined
  *"for now"*. The ground recorded for (C) was that the boot was not then a binding limit (its §2 item 4). Ruling 1's
  permission stands, unused. That record's own reading, not ruled: the note to an amending session becomes owed in the
  same act that creates the first such file.
- **An earlier hand classification exists**: `cowork_claude_md_live_rule_classification_2026_09_08.md`, a reading put to
  the user, not ruled, made against a 162,259-byte `CLAUDE.md` [checked at its opening]. It may serve the classification
  pass as a starting point; it is not a ruled classification and the file has changed since.

**[reading]** Ruling 4 is the user's revisit that the 2026-09-11 close left open to him. It does not say whether it
widens the 2026-08-17 narrow defence class or keeps it.

**4. What is measured now** (`tools/audit/defense_share.json`, 33,229 bytes, written 2026-11-28 09:05 UTC [checked: its
totals]). The six session-start spans hold **105,441** characters; the thirty-four explicitly marked defence clauses hold
**12,957**, **12.29 %**. The artifact states this is a **lower bound**: unmarked defences are not counted and their size
is unmeasured. It does not measure histories. So the standing file's note that the reading-list surface did not measure
the share is right about that surface; a lower bound exists elsewhere.

**5. `CLAUDE.md` today** (170,510 bytes, staged from the device [checked]). The convention *"EVERY DESIGN DECISION CARRIES
ITS DEFENSE AT ITS HOME"* carries no amendment allowing a defence to stand elsewhere, and the word *satellite* does not
occur in the file in any case [checked by search]. The membership block's heading names *"SIX SPANS AT SESSION START,
EIGHT READ ONLY WHEN THE SESSION'S WORK TOUCHES THEM"* [checked]; those are spans of `CLAUDE.md` itself, not other files.

**6. Why the cut matters more now.** Every Claude Code session loads the whole `CLAUDE.md` (the reading-list surface §1
item 3 [checked]), and the work now runs as many short Claude Code runs, so any cut is paid back on every run [reading,
the ground that surface's recommendation gave for "2b"]. What the cut saves per run, net of the pointers it leaves, is
not measured.

---

## 2. What follows from the record and is not put as a question

Derived; the user may overrule any of them in a word.

1. **Histories move under the 2026-08-17 ruling, whatever is decided below.** Former wordings kept in place, and passages
   that declare themselves historical or superseded, are classes already ruled to move. The split carries out that ruling
   where its wave left them. [reading: the doubt default still keeps any passage whose class is in doubt]
2. **The companion is `CLAUDE_ARCHIVE.md`**, by the 2026-08-17 rule of one companion per governing file, with pointers in
   its established form. It gains ruling 4's read condition. [reading]
3. **The read condition is both rulings together:** the companion is read when a session intends to change a rule
   (2026-09-08) and when a rule is challenged or its scope is unclear (ruling 4). Neither withdraws the other.
4. **The note and the amended convention are written in the same act** as the move: the 2026-08-01 convention is
   amended at its own place to say a defence may stand in the companion behind a pointer, and the membership block states
   the companion's condition as a conditional read of another file. [reading]
5. **What stays in `CLAUDE.md`:** every rule; every statement of a rule's scope and of what it does not do; every caveat a
   session acts on; every passage in doubt; and a short stamp with each rule naming its date and ruling record, so a
   reader can still find where it was ruled. [reading for the stamp]
6. **The dispatch reads every passage it moves** (2026-08-17 Ruling 1).
7. **Ruling 5 of 2026-11-27** (revisit the standing reads before a new kind of work) is met for the split by this
   surface: the split run reads its dispatch, has `CLAUDE.md` loaded, makes its session-start read under ruling 2, and
   reads `DEFECT_TYPES.md` whole for its self-check, as the applier runs do (Ruling 1 "1a" of 2026-11-28, extended here).
   [reading]

---

## 3. The two questions

### Question 1 — beyond the histories, which reasons move

**Alternative 1A — the narrow reasons, keeping the 2026-08-17 line that a rule's purpose stays.** What moves, besides the
histories of §2 item 1: declined alternatives, accepted costs, and the research, measurement or constraint that decided
a rule, with their evidence and founding instances. A sentence that says what the rule is FOR stays with the rule.
- *Towards the objective* (maximum-precision inference, #4): indirect, through a smaller load on every Claude Code run;
  the cut is unmeasured, at least the marked 12,957 characters less pointers, plus the histories.
- *Towards the principles:* it keeps the line the user ruled on 2026-08-17 and the 2026-08-01 convention's own list. A
  session applying a rule keeps its purpose in view, which is the protection against working from memory (D-112). It
  needs a hand pass over the six spans for the unmarked reasons (the September option (B)).
- *Meta level:* governance apparatus.

**Alternative 1B — all reasons, purpose included.** As 1A, and the sentences that give a rule's purpose (the *"Why:"*
passages) move too, leaving the rule, its scope, its limits and its caveats.
- *Towards the objective:* the largest cut on every run, unmeasured.
- *Towards the principles:* it overrules the 2026-08-17 line on purpose. A session applying a rule at its edge would have
  to open the companion to see what the rule is for; ruling 4's condition *"its scope is unclear"* sends it there, so the
  routing exists, but the reading moves from the boot into a judgment each session makes.
- *Meta level:* the same single hand pass as 1A.

**Alternative 1C — only the thirty-four marked clauses, besides the histories.** Mechanical; no new hand pass for the
reasons.
- *Towards the objective:* the smallest cut, at most 12.29 % of the six spans before pointers, plus the histories.
- *Towards the principles:* the marked clauses are already located with authored ends.
- *Meta level:* the least apparatus. It is the September option (A), declined then on a ground that may have changed
  (§1 item 6).

**Recommendation: 1A.** Towards the objective, it takes the histories and every reason except purpose out of the boot,
which is the bulk of what ruling 4 names, while keeping a session able to apply a rule without leaving the file. Towards
the principles, it keeps the line the user drew on 2026-08-17 and does not ask a session to judge, before reading, whether
a rule's purpose matters to its case. On meta level it costs the same hand pass as 1B. 1C leaves the unmarked reasons in
place.

### Question 2 — who checks the hand classification before Claude Code moves the text

**Alternative 2A — a second Cowork sitting that did not write it checks it**, passage by passage, against the agreed
definition and the doubt default; the user is not asked per passage. The text moves word for word, in one revertible
commit, and the dispatch reads every passage it moves.
- *Towards the objective:* the quicker route to the cut. *Towards the principles:* the check is independent of the
  writer, as for every dispatch. *Meta level:* one extra sitting.

**Alternative 2B — the user reads the classification and rules it** as a reading file before the dispatch is written.
- *Towards the objective:* slower. *Towards the principles:* the strongest check on what leaves the boot. *Meta level:*
  puts a long reading file about the apparatus to him.

**Recommendation: 2A.** No words are lost and the commit can be reverted. A live passage moved by mistake would leave the
boot until found; the doubt default, the independent check and the dispatch's own reading of each passage guard against
that. A classification over about 105,000 characters is a heavy read to put to him.

---

## 4. How the work would run after the rulings [reading]

1. **Classification sittings (Cowork):** the six spans classified passage by passage, written as one file, span by span
   across sittings where capacity needs it.
2. **A check sitting** (question 2).
3. **The dispatch sitting:** writes the Claude Code dispatch from the checked classification — the exact current text of
   each passage, found once; its place in the companion; the pointer; the note; the amended convention; the membership
   line — and establishes at the objects which untracked writing-side files its first act lands.
4. **A sitting that did not write the dispatch checks it**; only that sitting tells the user to hand it to Claude Code.
   Then a sitting verifies the commit at the objects.

## 5. What this surface does NOT do

It writes no dispatch, moves no text and edits no tracked document. It allocates no decisions-register identity: rule
(c) of the register is suspended, and `cowork_register_rule_c_suspension_2026_08_28.md` is the route.

## 6. The questions, to be put one per turn after this surface has been read

1. Beyond the histories, which reasons move: 1A, 1B or 1C?
2. Who checks the classification: 2A or 2B?

## 7. The sitting's own check, run as a turn of its own before delivery

Coherence, completeness, correctness and words that claim too much, each claim compared with its object. Corrections made
(not yet delivered, so no former wording is kept):
1. **Material, completeness:** the 2026-08-17 ruling record had not been read. It already rules that histories and marked
   declined alternatives and costs move to `CLAUDE_ARCHIVE.md`, that a rule's purpose stays, and that each governing file
   has one companion. Question 1 is rebuilt on it (histories now derived, §2 item 1; the question is about purpose), the
   companion is derived (§2 item 2), and the recommendation moved from 1B to 1A.
2. The note's timing was stated as the 2026-09-11 record's statement; it is that record's reading, not ruled.
3. The narrow definition was attributed to D-195 and the September reading as if ruled; reading (ii) is labelled not
   ruled, and the paraphrase is marked as one.
4. "The user's ground for (C)" became the ground recorded for (C); "the ground ruling 2 '2b' placed the split on" is
   labelled as the reading-list surface's reasoning.
5. The companion was called a "ninth conditional read" in the membership block; that block counts spans of `CLAUDE.md`,
   so the companion is now a conditional read of another file.
6. The stamp was grounded on #14, which concerns behaviour changes; it is now grounded on being able to find where a rule
   was ruled, and labelled a reading.
7. Claims too wide: "still reads as it did on 2026-08-01" (unchecked) became "carries no amendment"; "nothing measures the
   histories" became "it does not measure histories"; "the only alternative whose cut is large enough to matter" removed;
   "nothing is lost by a wrong call" narrowed to what is and is not lost; the standing file's point about the share is now
   stated as right about the surface it names.
8. Added: the 2026-09-08 live-rule classification as a possible starting point; the 2026-08-17 safeguard that the dispatch
   reads every passage it moves.

Re-checked and standing: ruling 4's quotation; the dates and words of the three September records; 12,957, 105,441 and
12.29 at the artifact; the artifact's time from its modification time; `CLAUDE.md`'s size and the absence of
*satellite* (case-insensitive); the membership heading at its lines.
