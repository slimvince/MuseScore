> Moved here unchanged from `CLAUDE.md` on 2026-12-08 (Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`, stage 1, R1). The text below is
> the section as it stood in `CLAUDE.md`; references in it to "this file" mean the former whole `CLAUDE.md`. Its
> wording governs; the core `CLAUDE.md` only points here.

## The open-items register (user-directed, 2026-07-10; split into index + detail files, user-ratified 2026-07-26)

**The register is `OPEN_ITEMS.md` (the lean INDEX) + `open_items/OI-<n>.md` (one detail file per
item).** The INDEX `OPEN_ITEMS.md` is the ONE home for every discovered-but-unresolved issue and the
**authoritative status surface** (#6 applied to tracking itself — created after a full-repo sweep
found 91 open items scattered across 12 surfaces with 11 status contradictions; split into
index + per-item detail files on 2026-07-26, user-ratified option 1, when the single file grew too
large to render). Each item's full original row (text + source + status) lives verbatim in its
detail file `open_items/OI-<n>.md`, which carries narrative and provenance only and **never a status
of record**. Rules: (a) **read the LIST OF GATING ROW IDENTITIES at session start —
`tools/audit/nongating_apparatus_rows.json` → `★_the_live_gating_answer` → `gating_ids` — and OPEN
THE INDEX `OPEN_ITEMS.md` WHEN YOU NEED A ROW** (and its detail file as needed); **THE GROUNDS
STAND IN THE SAME FILE, at `★_the_live_gating_answer` → `the_gating_rows`, and are OPENED WHEN A
VERDICT IS CHALLENGED — exactly as the INDEX is opened when a row is needed**; **the INDEX remains the
AUTHORITATIVE STATUS SURFACE, and the derived answer is a route to ONE question it answers — which
rows gate — never a second home for status (#6)**; (b) **a stage may not open while a
register item gating it is open**; (c) every newly
discovered issue gets an **index row AND its detail file** **in the same commit** that records the
discovery; (d) every resolution **flips the INDEX row** with provenance (the detail file gains a
dated resolution note, never a status of its own); (e) tracking an owed/deferred/TODO item in
prose only, without a register row, is a doc-sync violation (#10). "Deal with everything
discovered" means: every item has ONE index row, an owning layer, and a blocking gate — fixed at its
#8-correct stage, never silently forgotten. (The byte-level split reconciliation instrument is
`tools/open_items_split_check.py` → `open_items/split_reconciliation.json`.) *(Remark, 2026-12-08: the core standing instructions of that date do not carry rule (a)'s read at session start; the core says when this file is read.)*

*(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M2-1 — history: rule (a) amended 2026-08-17, Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_08_17_session_start_read_sitting.md`, and how it was executed.)*

*(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M2-2 — history: rule (a)'s pointer narrowed 2026-08-18, Ruling 3 of `records/cowork/rulings/cowork_rulings_2026_08_17_ninth_return.md`, and what did not change.)*

**★ THE #19 DISTINCTION, WRITTEN AT THE CLAUSE SO A LATER READER CANNOT MISTAKE A NARROWER READ FOR
A WEAKER ESTABLISHMENT.** What establishes the answer is what the GENERATOR proves ON EVERY RUN:
reconciliation in BOTH directions against the INDEX — every gating identity an open row of the
parsed INDEX population, every open row accounted for as gating or non-gating with none in both and
none in neither — every gating row carrying a ground, and a HALT on any row the derivation cannot
place. **Narrowing what a SESSION reads does not weaken what the GENERATOR establishes.** The
grounds are not removed from the artifact, are not made optional, and are not downgraded as
evidence: they stay exactly where the generator writes them, and a session opens them to challenge
a verdict. *Why it is stated here rather than left to be inferred:* a pointer that names less than
it used to reads, at a glance, like a claim that less is proven — and the opposite is the case, the
establishment being the thing that made the narrower pointer admissible at all.

**★ QUALIFICATION OF RULE (b) — THE APPARATUS ROWS ARE DECLARED NON-GATING (user-ruled
2026-08-03).** Rule (b) says a stage may not open while a register item gating it is open; it does
not say every open row gates. **A row whose subject is this project's own tracking and
documentation apparatus gates nothing** — it stays open, it stays owed, and it is worked in
leftover capacity. **The test, so a future row is classifiable without a fresh ruling: does the
row's subject bear on the analysis, its inputs, or an instrument a measurement depends on? IF YES
IT GATES.** The line inside the documentation rows, stated once so the test is mechanical rather
than a matter of taste: **what is owed decides it** — a pointer, an anchor, a label, a banner, a
filing decision or a section boundary is apparatus; a correction to a statement about the analysis
or its build state, or the completion of a specification, GATES, because the phase-1 rule in
Conventions makes specifications COMPLETE and TRUE the thing that precedes everything else. **A row
that is not apparatus, or whose subject its own text does not settle, GATES** — the declaration
only ever removes a wait where the row supports removing it. **★ AN ESTABLISHMENT OBLIGATION (#19)
ALWAYS GATES, WHATEVER ITS SUBJECT** — including one whose subject is the open-items register
itself. *Why that clause is not discretionary:* backgrounding an establishment obligation is how it
never happens, and #19 exists because a thing merely unfalsified is not established. *Why the
qualification at all:* the open-items register is this project's own record-keeping, and a rule that
lets its housekeeping block the work it exists to track inverts what it was created for; the cost of
the error in the other direction is bounded by the default above. The derived set is generated, never
hand-listed — `tools/audit/nongating_apparatus_rows.json` from
`tools/audit/gen_nongating_apparatus_rows.py`, which parses the INDEX itself and stops if any
candidate row lacks a verdict or any verdict names a row the INDEX no longer carries open; no
row identity or count is restated here (#17f, D-431).

**★ AND WHAT SUCH A ROW IS OWED — IT STOPS BEING OWED, WITH A PER-ROW LAPSE RECORD (user-ruled
2026-08-11; the ruling record is `records/cowork/rulings/cowork_rulings_2026_08_11_fifteenth_stop.md`, Ruling 66).** The
declaration above says an apparatus row gates nothing, and then says three things about what such a
row IS: *it stays open, it stays owed, and it is worked in leftover capacity.* **THE SECOND AND
THIRD ARE SUPERSEDED HERE. An apparatus row STAYS OPEN in the open-items register, STOPS GATING ANY
STAGE, and STOPS BEING OWED — it no longer draws leftover capacity.** The first clause is untouched, and so is the
row's status cell: a lapse is not a resolution. **EACH LAPSE IS RECORDED PER ROW, NAMING THE
DERIVATION THAT GRADED IT**, so a later reader sees why the row stopped being owed and can re-open
it by challenging a recorded derivation rather than by rediscovering the issue; **a row with no
named grading DOES NOT LAPSE.** **THE #19 CLAUSE ABOVE IS UNTOUCHED AND IS WHAT BOUNDS THIS ONE:**
an establishment obligation always gates whatever its subject, so it never lapses. *(The former
wording stands in place above (#12) — "it stays open, it stays owed, and it is worked in leftover
capacity" — and was the rule until this date.)* *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M2-3 — reason: the ground for this ruling, the reading declined, the costs the user accepted, and why resolving the rows outright was not available.)* **NO NEW CANONICAL STATUS TOKEN IS CREATED, AND THAT WAS ESTABLISHED
RATHER THAN ASSUMED:** rule (f) below carries a row's OPEN-or-RESOLVED bit and nothing else — its
vocabulary maps every canonical opening to exactly those two values — and a lapsed row is still
OPEN, so *owed* is a DERIVED field of the same cut that already derives gating, and a token would
put one state in two places (#6). The lapse population and every lapse record are derived, never
hand-listed; no row identity or count is restated here (#17f, D-431).

**★ RULE (f) — EVERY INDEX STATUS CELL BEGINS WITH ONE CANONICAL TOKEN (user-ruled 2026-08-09; the
ruling record is `records/cowork/rulings/cowork_rulings_2026_08_09_fifth_stop.md`, Ruling 33).** Rules (a)–(e) above say
how the register is kept. This is the sixth, and it is about the one cell three separate derivations
read. **A row's STATE is carried by the first token of its status cell — the resolved mark at the
head of the cell, or one of the open-state words — and by nothing else.** Two consequences follow
immediately and both are the point of the rule: a cell may **name any other row's resolution
freely**, in words or with the mark, because a mention anywhere after the opening is inert; and a
resolution spelled **only in prose**, with no canonical opening, **is not a state** and will be
counted open until the opening is written.

**The two STOPs that make it a mechanism rather than a convention.** A **lint** reports every
non-canonical opening, and **the ONE index parser** — the single reader every derivation over this
INDEX imports (#6) — **STOPS on a row that does not split into six cells** instead of skipping it.
The vocabulary, the row split and the leading-token test have exactly one home,
`tools/audit/index_status_lint.py`; the vocabulary is **DERIVED from the openings the INDEX
actually uses** rather than invented, and no token or count is restated here (#17f, D-431).

*(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M2-4 — reason: why this rule has a lettered place: the three faces of its one cause, why the parser stops, and the two alternatives declined.)* **`OPEN_ITEMS.md`'s own preamble
carries a POINTER to this rule and is explicitly not its home** (#6).

**★ AND WHAT A DISCARD VERDICT DOES TO A ROW ALREADY ON THE BOOKS — IT IS AN INPUT TO THE
DERIVATION THAT DECIDES GATING, NEVER AN EDIT TO A GATING VERDICT (user-ruled 2026-08-13; the
ruling record is `records/cowork/rulings/cowork_rulings_2026_08_13_seventeenth_stop.md`, Ruling 69).** The worth test at
principle #10 says which findings are DISCARDED, and the ruling that created it says in its own
words that it does not retroactively discard the open population — *"it states the test; what the
test does to rows already on the books is a separate act."* **This is that act, and it was forced
by the first case of the shape: a row that is OPEN, GATES and carries a discard verdict blocks
phase 1 while the test says the work should never be done, and as it stood such a row could never
close.**

**THE RULING. A DISCARD verdict on an already-rowed item is an INPUT to the derivation that decides
gating — never an edit to a gating verdict.** The gate continues to be **DERIVED**, from a
population that now carries discard verdicts among its inputs. The row **STAYS OPEN** — the shape
the lapse rule above already uses — and **DRAWS NO CAPACITY**, which is amended #10's own
consequence. **Ruled as a CLASS and not for the row that forced it**: every later discard on a
gating row would otherwise raise this again as a per-row question.

**★ THE GUARD, WHICH IS NOT AN ADDITION BUT #10's OWN REQUIREMENT.** A discard verdict is
**AUTHORED**, not derived, so feeding it to the cut lets an authored judgment move the gate. **A
discard verdict therefore moves the gate only where it carries its finding, its date and its
reason** — which amended #10 already demands of every discard. **A discard record lacking any of
the three DOES NOT REACH THE CUT**, on the same shape as the lapse rule above under which a row
with no named grading does not lapse.

*Why an input rather than a hand-made correction:* **D-436** reserves to the user the question of
what a derived cut carries, and a hand-removed gate would be the same act as a hand-added one,
which the record forbids. Making the verdict an input keeps the gate derived, and answers the
objection rather than overriding it.

*★ ARCHIVED 2026-08-17 → `CLAUDE_ARCHIVE.md`: 8 line(s), `defense-and-declined-alternatives`, opening "**THE THREE ALTERNATIVES DECLINED, recorded because an exclu…"*

*★ ARCHIVED 2026-08-17 → `CLAUDE_ARCHIVE.md`: 4 line(s), `defense-and-declined-alternatives`, opening "**THE COSTS THE USER ACCEPTED, stated before the ruling and …"*

**★ WHAT IT DOES NOT DO.** It authorizes **NO SWEEP** — it states how a discard verdict is
consumed, not that any row should be discarded. It moves **D-231**'s phases and #8's three-clause
gate not at all. It touches no measured value, no golden, no corpus of scores and nothing under
`tools/robust_stop/`. **It closes no row**: a row that stops gating is still open. The discard
population and every consumed verdict are DERIVED, never hand-listed, and no row identity or count
is restated here (#17f, **D-431**).

**★ RULE (g) — EVERY OPEN ROW SAYS WHAT IT IS, AND THE LIST OF KNOWN BUGS IS GENERATED (proposed to the user
2026-12-25, 11:36; the user, 11:38: "When you feel it is safe to clear the register without loss of useful knowledge - do
so").** The name cell of every open row begins with one mark: a bug, an open choice, work to do, an idea, upkeep of
records, or a part of the old analysis, with its step of the 12-step plan. A bug's detail file carries its text in
plain words. `tools/audit/gen_known_bugs.py` owns the marks and the form of that text, writes `docs/known_bugs.md`,
and with `--check` fails when a mark, a text or the list is missing or stale. Run it with the other register checks.
A finished or replaced row goes word for word to `OPEN_ITEMS_ARCHIVE.md` once its useful parts have a place that is
still read; a short row stays in the index's last section, and its detail file stays where it is.
