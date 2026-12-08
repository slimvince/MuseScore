> Moved here unchanged from `CLAUDE.md` on 2026-12-08 (Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`, stage 1, R1). The text below is
> the section as it stood in `CLAUDE.md`; references in it to "this file" mean the former whole `CLAUDE.md`. Its
> wording governs; the core `CLAUDE.md` only points here.

## The decisions register (shape user-ratified 2026-07-28; content + living surface 2026-08-02)

**The register is `DECISIONS.md` (the lean INDEX) + `decisions/group_<X>.md` (full entries: the
verbatim decision, plain restatement, why, status, home, provenance).** It records WHAT WAS
DECIDED and its STATUS, nothing else — non-conformance is tracked in `OPEN_ITEMS.md` as ordinary
rows pointing back at the decision violated. Rules: (a) **read the INDEX `DECISIONS.md` at
session start** (open group files as needed); (b) a dispatch, design or report touching a
decision's subject CITES its register entry; (c) **a new ratification, shelving or falsification
gets its register entry (data + regenerated files) IN the commit that records it**; (d) the
register is a GENERATED surface — change `tools/audit/decisions/backbone_decisions.json` and
regenerate (`gen_decisions_register.py`; its `--check` and `gen_cluster_dispositions.py
--verify` guard drift, quote fidelity and reference resolution), never hand-edit the rendered
files; (e) a decision belongs, wherever possible, in the OWNING LAYER'S SPECIFICATION — the
register is the index and pointer, never a substitute home; (f) an entry whose subject is the
LEGACY surface (the dormant pipeline awaiting deletion) is explicitly marked LEGACY — a reader
must never mistake a ruling about soon-deleted code for one about the live solution (user,
2026-08-02); (g) a RATIFIED CONTRACT DOCUMENT the owning `ARCHITECTURE.md` section points to is
a proper home (the fifth home case, user-ratified 2026-08-02 at OI-268 — the pointer, never a
copy, is what a missing delegation owes); the document's ratification is the user's directly OR
TRANSITIVE — a user-ratified surface explicitly delegating to the document carries the user's
authority to it (user, 2026-08-02, at the phase-1i banner/authority review) — an assistant's
stamp alone never confers contract-home status; **(h) THE UNIT OF (g) IS A SECTION, NOT A
DOCUMENT (user, 2026-08-03): a home is a SECTION of a document, admitted when a user-ratified
surface delegates a stated concern to that section BY NAME and that section STATES RULES rather
than recording findings.** The surrounding document's kind and its status banner are not the
test. **GRANULARITY — stated explicitly so it is not re-interpreted (user, 2026-08-03, at the
phase-1q whole-document reading): a delegation naming a DOCUMENT reaches ALL of its sections; a
delegation naming SECTIONS reaches only those; and the rule-stating half is judged PER SECTION in
both cases.** *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M3-1 — reason: the strict reading declined for the granularity clause.)* (h) was ruled to let a SECTION be a home where the surrounding document is
not; it was never ruled to require every delegation to name sections. *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M3-2 — reason: the measured case that refutes the document-level form of (h).)* **(h) subsumes the two tests that preceded it
rather than replacing them** — the delegation-specificity criterion (2026-08-03, measured at
`OPEN_ITEMS.md` OI-281) and the document-kind test (2026-08-03, same row) — each of which was a
proxy for it and each of which produced the evidence locating its own error. (g)'s guard is
untouched: the delegation confers, and only the user writes a delegation into `ARCHITECTURE.md`.
Applied **in full 2026-08-03** — first staged to the entries where section granularity decided
something, then, on the user's ruling below, to the whole home population in one pass.
**A SHELVED SECTION CAN BE A HOME — SHELVING IS A STATUS, NOT A KIND (user, 2026-08-03).** A
section whose rules are shelved still STATES rules, and the register records shelvings with their
evidence, so a shelved decision needs a home exactly as a live one does (#12). *Why:* stated with
the ruling — the kind half of (h) asks what a section DOES, and a status banner does not change
that. This also retires the phrase *"stable enough to be cited"* wherever it survives: it is a
clause of the superseded delegation-specificity criterion, and leaving it in the tracking prose
invites a fourth criterion. **(i) WHAT COUNTS AS A DELEGATION, GRADED BY FORM (user, 2026-08-03).**
(h) turns on a user-ratified surface DELEGATING a stated concern to a section; (i) fixes which
wordings do that, and it is the clause (h) deliberately did not touch. **ADMITTED:** an **explicit
delegation clause** — *"The ratified contract for this layer is X"*, *"The ONE detailed cross-layer
spec for this contract is X"*, *"formalised as an independent knowledge-base component with its own
spec (X)"* — or **a named home with sections** — *"Criterion + build home: X §0/§5.3"*. **NOT
ADMITTED:** a **bare appended citation** — *"Full spec: X."* — or a **provenance attribution**,
meaning a naming inside a list of citations, or a parenthetical recording where something was
ratified. *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M3-3 — reason and history: the evidence for (i), whose two lines are located and quoted at `tools/audit/decisions/phase1p_delegation_bar.json` → `the_defense`, and the note on the former wording, which is at D-432's provenance.)* **(i) IS APPLIED (user, 2026-08-03, at OI-291):** the
check ordered before applying it — does the bar change the verdict for any document the register
currently classifies `contract-home`? — came back yes, and the user ruled **ONE re-classification
pass over the whole home population**, with a **write list** for the homes the record means to keep,
rather than a forward-only migration or a revision of the bar. The pass is generated, never
hand-classified, and every entry keeps the class it carried before it (#12).
**(j) DELEGATING TO A DOCUMENT AND BEING A HOME ARE DIFFERENT TESTS WITH DIFFERENT SUBJECTS (user,
2026-08-03).** To DELEGATE, a surface must itself be user-ratified; to BE a home, a section must be
delegated to. A document may satisfy one and fail the other, and neither role implies the other. So
`cowork_engage_arc_plan.md` — a user-ratified surface the criterion USES as a source of delegations
— is not a delegation TARGET BY THAT FACT: whether any section of it is a home turns on the separate
question of whether some user-ratified surface delegates a concern to it in a form (i) admits, which
is answered by reading the delegations that exist and never by the document's standing as a source.
*Why:* the question was asked in exactly that form, and the two roles had been running together in
the tracking prose; stating them apart is what keeps (i) a mechanical test rather than one with a
case-by-case exception. *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M3-4 — history: the correction of (j) on 2026-08-03; the former wording is at D-435's provenance.)*
**(k) A DELEGATION REACHES ONLY THE MEMBERS IT NAMES EXPLICITLY — AND TWO CONFIRMATIONS THAT CLOSE
THE QUESTIONS ASKED WITH IT (user, 2026-08-04, at `OPEN_ITEMS.md` OI-326).** `ARCHITECTURE.md`'s
doc-governance hierarchy clause — the one naming the per-layer and per-component design documents as
the authoritative detail for their own scope — **IS a delegation under (i), but it delegates only to
the members it names EXPLICITLY. A glob pattern and a trailing ellipsis CONFER NOTHING.** *Why:* a
delegation whose membership is indeterminate could be extended by a session, and extending a
delegation is the authority (g) reserves to the user; a glob is satisfied by any file a later commit
happens to name that way, and an ellipsis by anything at all. **This APPLIES (i)'s logic rather than
amending it — (i) is unchanged, and so is D-432.** Two confirmations, ruled in the same act and
written here so that neither is asked again. **(k1) WHERE A DOCUMENT IS NAMED IN BOTH AN ADMITTING
AND AN EXCLUDED FORM, THE STRONGEST NAMING GOVERNS**; being cited elsewhere in a weaker form does not
undo a delegation. **(k2) (h) REQUIRES BOTH HALVES AND THE KIND HALF IS DECISIVE**: a well-formed
delegation to a section that RECORDS FINDINGS rather than STATES RULES admits nothing, and the halves
are applied in that order — form first, kind second and last. **What (k) leaves out is settled
through the OI-293 WRITE LIST, never by reading the clause more generously:** a delegation the user
writes settles that document without touching the bar. *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M3-5 — reason: the measurement taken before (k) was applied, at `tools/audit/decisions/reads4_oi326_application.json`.)*
**(l) WHERE NO DELEGATION ADMITS AN ENTRY'S HOME, RE-HOMING IS THE DEFAULT CLOSING ROUTE — AND WHO
MAY EXCEPT A DOCUMENT FROM IT, AND WHEN (user-ruled 2026-08-09; the ruling record is
`records/cowork/rulings/cowork_rulings_2026_08_09_sixth_stop.md`, Ruling 38).** Rules (g)–(k) decide which documents and
sections are homes. This is the rule they lack: what closes an entry whose home is a home under
none of them. **For every register entry whose home document is named in NO user-ratified surface,
or only in a form the delegation bar excludes, the closing act is RE-HOMING into the owning layer's
specification** — rule (e)'s own stated preference, made a rule rather than a preference. **AND THE
EXCEPTION MECHANISM IS THE HALF THAT BINDS HARDER. A SESSION MAY NOT EXCEPT A DOCUMENT.** An
exception — a document the user wants kept as a contract home by delegation instead — is a **NEW
USER RULING NAMING THE DOCUMENT, TAKEN BEFORE THAT DOCUMENT'S ENTRIES ARE RE-HOMED, never after**;
taken after, it is void, because the entries it would have covered are already gone. **The exception
list was EMPTY when the rule was made, and that is a ruled state rather than an unfilled field.**
*Why the default falls this way:* the alternative — delegation as the default — grows the
contract-home class, requires the user's own writing per document under rule (g), and runs against
both concrete declinations already on the record; re-homing is what makes a decision findable
without the register standing in for the specification. *Why the timing clause is not decorative:*
it is the only thing that stops an exception being read back onto work already done, and the
mechanism has been exercised once, which is what shows it is real rather than notional. **What (l)
does NOT settle:** it chooses between two AVAILABLE routes and creates neither where the record says
there is none — an entry whose live content is already carried by a homed successor is not re-homed,
because that would put a second copy of a homed rule (#6), and an entry with no decision content to
write has nothing to re-home. That class stays dispositioned where it already was.
**(m) AN EVENT A MECHANISM EXISTS TO PRODUCE IS NOT A RULE NEEDING A HOME (user-ruled 2026-08-11;
the ruling record is `records/cowork/rulings/cowork_rulings_2026_08_11_tenth_stop.md`, Ruling 49, taking Ruling 44 of
`records/cowork/rulings/cowork_rulings_2026_08_09_ninth_stop.md`).** Rule (l) chooses between two available closing routes.
This is the neighbouring case it does not reach: an entry for which **neither route is owed, because
there is no rule to write at all.** **Where a register entry's whole content is an EVENT that a
standing mechanism exists to produce and has produced — an adoption, an admission, a membership
gained — the entry is CLOSED as that event, its register record standing as the event's index with
its evidence POINTED at the surface where the mechanism recorded it. No specification home is owed,
and inventing one is forbidden.** *Why:* writing such an entry into a rule-stating section produces
text nothing consumes, and it restates on a second surface what the mechanism's own output already
carries, which is what #6 forbids. The test is the one the words above state — **does a mechanism
exist whose ordinary operation produces this, and did it?** — so the class is recognised rather than
argued: an adoption event has an adopting mechanism and a table it wrote to, and an entry with
neither is not in this class. **What (m) does NOT reach:** an entry whose content is a RULE the
mechanism operates under, which is a rule and is homed like any other; and an entry whose content is
SUPERSEDED, which the supersession route already disposes. *(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, M3-6 — reason: the founding instance of (m).)*
**(n) A PER-CORPUS ESTABLISHMENT VERDICT IS A STATUS, SO THE DECISIONS REGISTER IS ITS HOME
(user-ruled 2026-08-11; the ruling record is `records/cowork/rulings/cowork_rulings_2026_08_11_tenth_stop.md`, Ruling 49,
taking Ruling 46 of `records/cowork/rulings/cowork_rulings_2026_08_09_ninth_stop.md`).** The phase-1 rule assigns STATUS to
this register and CONFORMANCE to the specifications; it does not say which of the two an
establishment verdict is, and this fixes it. **An establishment verdict (#19) about ONE corpus, one
measurement tool or one gate — that it is established, or that it is not, or that the route to
establishing it is exhausted — is the same KIND as supersession and shelving: register business.
Its home is this register itself, its evidence pointed at the record that measured it. No
specification home is owed.** **The converse binds equally and is the half worth reading:** writing
a one-corpus verdict INTO a rule-stating section is the mirror of the error the homing procedure's
findings-table STOP prevents — a section that states what shall be would then carry a dated finding
about one held collection, and a later reader would take the finding for the rule. *Why the line
falls at the KIND rather than at the subject:* a verdict about a corpus and a supersession about an
entry are both statements about the STANDING of something the record holds, which is what this
register is for; the rule the verdict bears on is elsewhere and is unmoved by it.

**★ HOW RULE (c) IS DISCHARGED ONCE IT HAS ALREADY BEEN MISSED (user-ruled 2026-08-09; the ruling
record is `records/cowork/rulings/cowork_rulings_2026_08_09_second_stop.md`, Ruling 12).** Rule (c) says a new ratification,
shelving or falsification gets its register entry IN the commit that records it. It does not say what
happens when a run of rulings has accumulated OUTSIDE the register — which is the state the rule is
meant to prevent and, once reached, a state the rule alone does not resolve. **The discharge is: the
accumulated rulings are CLASSIFIED first — per ruling, is this a DECISION the register carries, or
the exercise of one it already holds — the classification is put to the user as a reading file, and
the entries then land in ONE COMMIT, late but by the same pattern every on-time register event uses.
No entry is written before the user rules on the classification.** Two things this forbids, and they
are the reason it is written rather than left to be improvised: retro-fitting the entries ruling by
ruling as later dispatches happen to touch them, which leaves the register's completeness depending
on what came up next; and abandoning the debt on the ground that every ruling's CONTENT is already on
disk in a ratified record — which is true, and beside the point. **What is at risk when rulings sit
outside the register is not the rulings. It is the register's claim to be the ONE place a session
learns what was decided**, which is what rule (a) makes a session rely on.
