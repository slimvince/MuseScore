# Decision surface (short form) — the settling step's reading, and the first portion's edges, 2026-12-16

> Written 2026-12-16 by the Cowork session started 10:30 (Stockholm), `claude-opus-5-5`, on
> `records/cowork/audit_settling/settling_record_2026_12_16.md`. Short form (the standing file §1 item 22): no
> algorithm changes; real choices remain about what the audit covers and in what order. It needs no check after it is
> presented, so it ends with all its questions; the user may answer any or all together, or say *as recommended*.
> Added text checked by `records/cowork/edit_lists/added_text_check.py`: two bare uses of *score*, both the notated
> music (musical); no British spelling. Its fresh reader's findings and their answers are at the record's §7.

## 0. Where this stands

The caller-scan run (commits `58b37d93ce` to `2bcb585bb3`) is verified at the objects. The settling step that the
ruling of 2026-12-16, 09:05, question 1 (B) requires is computed on a call graph that clang resolves inside the
module, checked by hand on fifteen exempt functions (the record, §4). One reading in it is not mechanical: what the
batch tool's diagnostic options are. They run the legacy path and the dormant decoders (`--dump-fullspine`,
`--decode-chords`, `--decode-keymode`, `--reachback-ab`, `--dump-fanout`, and kin), never production output, and
no record says whether they retire with the legacy path. The first portion is cut after this answer.

## 1. Question 1 — what the batch tool's diagnostic options count as, for P9

- **Strict — production callers.** 5 module functions exempt, 24 rows. *Objective:* the legacy stack is audited
  whole, against a specification it is held for deletion from. *Principles:* #18 at its widest; P9 left nearly
  empty in effect. *Meta level:* scope. *Cost:* about 2,700 more rows written and sampled than C.
- **C — neither production nor the legacy arm**: they confer no reach, and code only they run is audited as
  unreached. 203 functions and 95 types exempt, 2,735 rows of A (33%), and 12 caller units outside the module.
  *Objective:* exactly the code the flag-false arms and the batch default pipeline alone reach is left out.
  *Principles:* P9 as ruled (B): the legacy path OI-180's dated entry names, settled function by function; nothing dormant
  exempted on an unrecorded fate (#18). *Meta level:* scope. *Cost:* 2,711 rows left unaudited on a reading of the
  diagnostic options that no record states.
- **Wide — the legacy arm.** 304 functions and 168 types, 3,739 rows. *Objective:* also leaves out the dormant
  key-mode and chord-slice decoders and the function layer's cadence, progression and grouping code. *Principles:*
  exempts code that neither OI-180's dated entry nor, except for a few of its items, the six-item map names (#18). *Meta level:* scope.
  *Cost:* about 1,000 rows fewer than C.

**Recommendation: C**, as a reading, not as the ruling's literal test. Read literally, code a diagnostic option also
runs is not reached *only* through the legacy arm, and the ruling's clause *"a row the step cannot settle is
audited"* then points to strict. C treats the diagnostic options as the step treats tests: they run code, but no
production output depends on them, so they neither keep code in the audit nor take it out. On that reading P9 does
what it was ruled for; on the literal one it exempts almost nothing.

## 2. Question 2 — the mixed units whose charters include L0 or L1 and that stay in the audit

Under C, six such units stay: `buildGrid`, `buildEventMeasMap` and `buildAdapterFacts` of the joint estimator's fact
adapter, `analyzeSectionFromRecord`, and the file scopes of `regiontonecollector.h` and `regiontoneprimitives.cpp`
(64 rows). Their rows carry no tag of their own.

- **A — in the first portion, each row compared there with every charter of its unit.** *Objective:* the facts that
  later layers depend on come first; a few rows of later layers come early. *Principles:* P10 at unit grain. *Meta level:*
  order. *Cost:* none.
- **B — in each of their charters' portions, compared there with that charter only.** *Objective:* strict layer
  order; the same row gets a verdict more than once. *Principles:* P10 exactly; P2's one verdict per row strained.
  *Meta level:* order. *Cost:* the rows written two or three times.
- **C — held to the portion of their last charter.** *Objective:* L0 and L1 facts these units compute come late.
  *Principles:* departs from dependency order. *Meta level:* order. *Cost:* none.

**Recommendation: A.**

## 3. Question 3 — the caller units outside the module

The scan's caller units outside the module carry no layer tag: 56 outside tests (12 of them exempt under C), and 99
in test files, which are not rows of the audit. The notation bridges read the score into
the analysis, which is L0's input contract.

- **A — tagged by unit first**, by the unit taggers' brief with a second tagger's sample (a Claude Code batch); their
  L0 and L1 units join the first portion. *Objective:* the score's way into L0 is audited with L0. *Principles:* P10;
  the ruling of 09:05, question 3. *Meta level:* a tagging batch before the first pass. *Cost:* one batch.
- **B — after the layers, with write-back, as seams.** *Objective:* no batch now; L0's input side is audited late.
  *Principles:* P10 strained for L0. *Meta level:* order. *Cost:* none now.

**Recommendation: A.** The batch can run with the first portion's mechanical cut, before the withholding script is
needed.

## 4. The questions

1. **The diagnostic options:** strict, C or wide? *Recommended: C.*
2. **Mixed units with L0 or L1:** A, B or C? *Recommended: A.*
3. **Caller units outside the module:** A or B? *Recommended: A.*
