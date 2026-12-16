# Edit list — the audit's five rules written into `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2, and the documentation that follows in its §3, §4 and §5

> **STATUS: WRITTEN, CHECKED BY TOOL, and FILLED 2026-12-16; APPLICABLE.** Written by the Cowork session started 12:22
> (Stockholm) on `records/cowork/progress.md` ("Next", item 2), model `claude-opus-5-5`, with the surface
> `ratification_surfaces/cowork_audit_rules_wordings_surface_2026_12_16.md` (its question 2), ruled *as recommended*
> on 2026-12-16 at 13:07 (the rulings log, its two entries of that time). Edits 1 and 6 to 8 and H7 carried three
> placeholders, for the date, the date and time, and the user's words of that ruling; the same session filled them
> from those entries and ran the dry run again (H4, H5).
> **Checked by tool** by the writing session: every current text was cut from the file at its blob at commit
> `8448d7d714…` (`6bc08ed1f5…`, equal to the copy staged from the device [checked: `git hash-object` on both]) by a
> build script that asserts each occurs exactly once; the established applier
> `tools/audit/stretch_verify/apply_edit_list.py`, run on a copy outside the repository with the placeholders
> filled, applied all fourteen edits (outcome `applied`, C1 to C4 `true`, every current text found once, `combined`
> empty). `records/cowork/edit_lists/added_text_check.py` over the new texts: no hit. **Not given to its own fresh
> reader:** the wordings are the surface's §2 word for word, and the surface's fresh reader read this list beside it.
>
> **Labels.** **[checked]** read or run at the object by this session; **[relayed]** taken from a record not re-read at
> its home; **[reading]** this session's inference, the user's to correct.

## 0. The run's header (route C: H1, H3, H4, a short H5, H7, H8)

- **H1. The rulings this list carries out.** The rulings log, the entry of 2026-12-16, 01:39 (question 4 of
  `ratification_surfaces/cowork_audit_standing_reads_surface_2026_12_16.md`, B), and the entry of 2026-12-16, 13:07 that
  rules question 2 of the surface named in the banner (A), its §2 items 1 to 5 as the wordings. **What the list does to the algorithm:**
  nothing. Edit 1 writes five rules of how the audit is run (the governance record); edits 2 to 14 are documentation
  only. It changes no code, specification or measured value.
- **H3. The three session-start values (ruling 2 of 2026-11-27)**, size plus the count of lines ending in a carriage
  return, as `records/cowork/progress.md` records them: `STATUS.md` 12,041; `DECISIONS.md` 122,453;
  `tools/audit/nongating_apparatus_rows.json` 178,752 [checked: unchanged between `2bcb585bb3` and `8448d7d714` by
  `git diff --stat`; the first portion's report §1 read each at its object].
- **H4. The file the edits change**: `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (Edits 1 to 14), at the start
  `6bc08ed1f58399a4b9e4235a7da4c6c526bf2dfb` (11,550 bytes, 173 line feeds); after the edits
  `0e301ee08d83546f5c913c422c83b841c2348009` (17,031 bytes, 225 line feeds). No other file. The applier's report must show exactly this file changed.
- **H5. The applier's expected output:** exit 0; outcome `applied`; checks C1 to C4 all `true`; 14 edits, every current
  text found once in its turn, recorded at lines 95, 147, 149, 152, 156, 161, 162, 163, 164, 168, 171, 185, 188 and
  208 in turn; `combined` empty
  [checked by tool: the dry run named in the banner].
- **H7. The application commit's subject:** `record: the audit's five rules of how it is run written into PHASE_CONSTRAINTS_AND_STOP_RULES.md §2.2, rows P-1 to P-3 of its §3 answered, P-4 kept pending (rulings of 2026-12-16, 01:39 and 2026-12-16, 13:07)`.
- **H8. One-off acts:** NO.

## 1. What this side chose — declared

1. **§2.2's heading is a bold line, not a `###` heading.** The applier reads a line that starts `### ` or `## ` as the
   end of an edit, so no edit can carry such a line. §2.1 keeps its `###` heading; §2.2 is written
   `**2.2 The AUDIT phase — five rules of how the audit is run**`. For the same reason §3's heading is edited after its
   number (Edit 2).
2. **The fields of a ratified entry** (the file's §1: phase, clause, amendment, ruling record with the user's words,
   date, scope) are given around the five wordings; their words are this side's form, not ruled words. The five rules
   are the surface's §2 word for word.
3. **Edits 2 to 14 are documentation only** (the leaner method's point (2)): §3's heading, opening, ledger statement,
   distinction, the sentence on DT-20 and DT-26, and rows P-1 to P-4 say what ruling (4) answered; §4's two sentences say that §2 now holds two entries
   and one pending item is left; §5 names §2.2 as a second ratification not entered in `DECISIONS.md`.

## 2. The edits

### Edit 1 — §2.2 added: the five rules of how the audit is run (the surface's question 2, its five wordings) (ruled wording)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 95 at the start)

Current text:

````
  nothing turns on it — but this entry does not assert which of the two it is.
````

New text:

````
  nothing turns on it — but this entry does not assert which of the two it is.

**2.2 The AUDIT phase — five rules of how the audit is run**

- **Phase:** AUDIT (`ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` §3.6). **Scope:** this phase
  only. **Date:** 2026-12-16.
- **The clause amended:** NEW. Each rule is added to the audit's constraints or stop rules; none replaces a clause of
  §3.6.
- **The amendment.** Each rule is stated without its recorded instances, which name suspects (P5 of
  `cowork_audit_protocol.md`); the instances stay at their homes, cited by row. A blind pass's dispatch carries the
  rules' bodies only, without the parenthesis after each rule's title, and does not require this file as a read.
  1. **A dispatch does not leak what its pass withholds** (from DT-20; a constraint). Before any pass of the audit is
     dispatched, every read and every act it requires, those its boot files make mandatory included, and the
     dispatch's own text are checked against every withholding or independence requirement of that pass and against
     every precondition. A read, an act or a passage that carries what the pass withholds, or that a precondition
     defeats, is a conflict, resolved before the dispatch is released. For a blind pass the reads and the text are
     checked by the withholding script `records/cowork/audit_withholding/withholding_check.py`, once that script has
     been checked against a hand check; the acts, and every read the script reports only as a pointer, are checked by
     the dispatch's writer.
  2. **A row's layer is taken only from a tag checked at the code** (from DT-21; a constraint). When a portion of the
     audit opens, every layer or unit tag it inherits is checked again at the code. A unit tagged outside the portion
     that the code shows belongs to it, where the portion's work meets one, is a finding and joins the portion; a row in the portion whose tag names the
     wrong layer or concern is a finding and goes to the portion of its layer; neither is dispositioned under the wrong
     tag.
  3. **An enumeration is complete only over the whole tree it answers for** (from DT-26; a stop rule). Every
     enumeration the audit relies on for completeness (its inventory, a caller scan, a sweep for a pattern) is run
     over the whole tree its question concerns. Where a narrower scope is used, the same pattern is also run over the
     whole tree, every hit outside the scope is listed and dispositioned, and the counts are reconciled: the whole
     tree's hits less the scope's equal the sum of the listed remainder. A mismatch is a STOP; a hit of the remainder
     left unexplained is a finding. The reconciliation is kept in the artifact the enumeration produces. The scope's
     exclusion is written on exact paths, and the listed remainder is derived from that same exclusion, never from a
     list kept by hand.
  4. **A group named for a cause is not a division by cause** (from C31's half (a); a constraint). Where the audit's
     residual errors, or its findings, are grouped under a named cause, the grouping is not reported as a division of
     them by cause until each member has been read at its object against that cause. Until then the group is reported
     as sorted by an assumed cause, and a member found to have another cause is moved and recorded.
  5. **A predicted benefit is graded against its whole prediction** (from C40's method half; a constraint). Where a
     verdict or a finding depends on a benefit predicted from the structure of the code or of the design, the
     prediction is written before it is measured and states both the size of the benefit and the way the mechanism is
     expected to fail. The outcome is graded against both, and a miss on either is recorded as a miss.
- **Ruled at the same time, and not written as rules:** DT-17 and DT-22 stay signatures of the catalog for the audit's
  second pass (P8), the first pass covering them through P3's direction from the specification to the code; C45's
  reading three stays pending until tuning (§3, P-4); the other rows of `DEFECT_TYPES.md` are absorbed through the
  self-check, which reads the catalog after every coding exercise.
- **Ruling records:** the rulings log `records/cowork/rulings/cowork_rulings_log.md`, the entry of 2026-12-16, 01:39
  (question 4 of `ratification_surfaces/cowork_audit_standing_reads_surface_2026_12_16.md`, B), **the user's words,
  verbatim:** *"as recommended"*; and the entry of 2026-12-16, 13:07 that adopts these wordings (question 2 of
  `ratification_surfaces/cowork_audit_rules_wordings_surface_2026_12_16.md`), **the user's words, verbatim:**
  *"as recommended"*.
````

### Edit 2 — §3's heading, after its number (documentation only)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 99 at the start)

Current text:

````
PENDING — routed here, never written anywhere, none of it ruled
````

New text:

````
PENDING — routed here; P-1 to P-3 answered (§2.2), P-4 not ruled
````

### Edit 3 — §3's opening: P-1 to P-3 answered (documentation only)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 101 at the start)

Current text:

````
**Everything in this section is a PROPOSAL. None of it binds.**
````

New text:

````
**Everything in this section is a PROPOSAL, except rows P-1 to P-3, which are answered and written at §2.2. No
pending row binds.**
````

### Edit 4 — §3's opening: the time of its statement (documentation only)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 103 at the start)

Current text:

````
has been put to the user and a pending proposal
````

New text:

````
had been put to the user when it was listed, and a pending proposal
````

### Edit 5 — §3: the ledger's statement dated (documentation only)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 107 at the start)

Current text:

````
that no artifact existed that could receive it.
````

New text:

````
that no artifact existed that could receive it. *(That statement predates §2.2, which writes P-1 to P-3 as
ruled.)*
````

### Edit 6 — §3's row P-1: its status (documentation only)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 111 at the start)

Current text:

````
which twenty-one are the routed set is RELAYED from the ledger's §8 and is not established here** | Not ruled |
````

New text:

````
which twenty-one are the routed set is RELAYED from the ledger's §8 and is not established here** | Routed 2026-12-16, 01:39 (B); worded 2026-12-16, 13:07: DT-20, DT-21 and DT-26 written at §2.2; DT-17 and DT-22 kept as signatures of the catalog for the audit's second pass; the other rows absorbed through the self-check |
````

### Edit 7 — §3's row P-2: its status (documentation only)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 112 at the start)

Current text:

````
| P-2 | **C31's half (a)** | `cowork_empirical_findings_candidates.md` at C31 | Not ruled |
````

New text:

````
| P-2 | **C31's half (a)** | `cowork_empirical_findings_candidates.md` at C31 | Routed 2026-12-16, 01:39 (B); worded 2026-12-16, 13:07: written at §2.2, rule 4 |
````

### Edit 8 — §3's row P-3: its status (documentation only)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 113 at the start)

Current text:

````
| P-3 | **C40** | `cowork_empirical_findings_candidates.md` at C40 | Not ruled |
````

New text:

````
| P-3 | **C40** | `cowork_empirical_findings_candidates.md` at C40 | Routed 2026-12-16, 01:39 (B); worded 2026-12-16, 13:07: its method half written at §2.2, rule 5 |
````

### Edit 9 — §3's row P-4: its status (documentation only)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 114 at the start)

Current text:

````
| Routed by ruling; **the amendment itself not ruled** |
````

New text:

````
| Routed by ruling; **the amendment itself not ruled**; kept pending until tuning (the rulings log, 2026-12-16, 01:39, question 4) |
````

### Edit 10 — §3: DT-20 and DT-26 now written (documentation only)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 118 at the start)

Current text:

````
one of its own requirements, recorded as live in the present arrangement; and **DT-26**, scope-assumed
enumeration.
````

New text:

````
one of its own requirements, recorded as live in the present arrangement; and **DT-26**, scope-assumed
enumeration (both now written at §2.2, rules 1 and 3).
````

### Edit 11 — §3: the distinction, now for P-4 alone (documentation only)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 121 at the start)

Current text:

````
**★ THE DISTINCTION THAT MATTERS FOR P-4, and it applies to all four rows.**
````

New text:

````
**★ THE DISTINCTION THAT MATTERS FOR P-4, and it applied to all four rows until P-1 to P-3 were worded and
ruled (§2.2).**
````

### Edit 12 — §4: §2 holds two entries (documentation only)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 134 at the start)

Current text:

````
§2's single entry is ratified by the ruling record it cites
and by nothing here;
````

New text:

````
§2's entries are ratified by the ruling records they cite
and by nothing here;
````

### Edit 13 — §4: one pending item is left (documentation only)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 137 at the start)

Current text:

````
It **lands none of the pending items**, proposes no content for them, and takes no view on any of
them.
````

New text:

````
It **lands no pending item** (P-4 is the one left), proposes no content for it, and takes no view on
it.
````

### Edit 14 — §5: §2.2 is a second ratification in the same position (documentation only)

**File:** `PHASE_CONSTRAINTS_AND_STOP_RULES.md` (line 157 at the start)

Current text:

````
classification put to the user, the entries landed in one commit (**D-652**).
````

New text:

````
classification put to the user, the entries landed in one commit (**D-652**). The amendment of §2.2 is a second
ratification in the same position: recorded here and in the rulings log, **not** in `DECISIONS.md`.
````
