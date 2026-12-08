# Edit list — documentation-only fixes, part 2, 2026-12-08: three staleness findings of the external audit, and the two points the part-1 run's self-check found

Applied by `tools/audit/stretch_verify/apply_edit_list.py` under act 2 of
`records/cc/instructions/cc_instruction_documentation_fixes_part2_2026_12_08.md`. Written 2026-12-08 by the Cowork sitting
started on `records/cowork/progress.md` ("Next", item 2), model `claude-opus-5-5`. **Algorithm: none.** Every edit is
documentation only: it brings a sentence into line with a ratified rule that already governs, or qualifies a reserved
word. Former wordings are kept by git (the leaner method's point (3)); no `(was: …)` mark is added.

- **Edit 1:** audit finding 11 (`ratification_surfaces/external_audit_report_2026_11_27.md` line 88). `FRAMEWORK.md`'s
  list of L1's local cadence cues says *"the sounding together of the fourth and seventh degrees"*; the ratified S-47 of
  the L0/L1 specification is a presence test over the cue window (*"sound among the eligible events of the slices within
  the cue window before Z"*; *"Beside S-47 (Ruling 53, §3bh) — it is a presence test"*), and its falsifier takes the
  fourth from ii and the seventh from V. Only the live list is edited; the three older quotations of the list inside
  the file's preserved former wordings stay as quoted.
- **Edit 2:** audit finding 10 (same report, lines 76 to 82), the S-41 row only, as the record took it
  (`ratification_surfaces/cowork_next_work_after_l3_cycle_surface_rewrite_2026_11_30.md` §4 item 3). S-41 as widened by
  Ruling 51 puts every notated mark in the positioned marks list, a flag referencing the mark by identity; its falsifier
  still treats a mark found *"in both"* outputs as a defect. The new decision rule is read off S-41's own statement
  (every mark listed; the flag a reference; never a duplicate); the acceptance example is the audit's.
- **Edits 3 to 5:** the L2 half of audit finding 16 (same report, line 116). The L2 banner still opens *"NOT RATIFIED"*
  and says *"Nothing in this file is ratified"*, while the block below it records the ratification of every part of
  the file on 2026-10-13 and 2026-10-14.
- **Edits 6 and 7:** the first point of the part-1 run's self-check
  (`records/cc/reports/cc_report_documentation_fixes_2026_12_08.md` §6 item 1), with its twin. Two sentences the
  coherence review added to `FRAMEWORK.md` refer to an amendment block above them as *"the note above"*; bare *note* is
  a pitch event (`docs/rules/conventions.md`, the disambiguation convention). At line 675 the block above is a
  *★ AMENDED* block; at line 1036 it is a *★ ADDED* block.
- **Edit 8:** the second point of that self-check (§6 item 2): the worked example the coherence review added beside
  L2-S35 says *"every score doubled"* in the numerical sense; the convention writes *candidate score*.

### Edit 1 — the fourth-and-seventh cue is a presence test (audit finding 11)

**File:** `FRAMEWORK.md`

````
    resolution, the sounding together of the fourth and seventh degrees of a candidate tonality in
    the approach;
````

````
    resolution, the presence of both the fourth and the seventh degree of a candidate tonality
    somewhere in the approach, not necessarily sounding together (S-47 of the L0/L1 specification);
````

### Edit 2 — S-41's falsifier read off S-41 as widened (audit finding 10)

**File:** `cowork_derived_specification_l0_l1_2026_09_03.md`

````
- *Falsifier.* CODE. Observable: both outputs. Decision rule: falsified if a mark appears in both or in
  neither. Not falsified by: the list being empty on a score where every mark is at a change point.
````

````
- *Falsifier.* CODE. Observable: both outputs. Decision rule: falsified if a notated mark of this face is
  missing from the positioned marks list, if it stands in the list more than once, or if a flag carries a
  mark instead of referencing one in the list by identity. Not falsified by: a mark at a change point
  standing in the list and referenced by that change point's flag, because the flag is a reference
  (Ruling 51). Acceptance example: a fermata at a change point gives one positioned mark and one flag
  referencing it.
````

### Edit 3 — the L2 banner's status line (audit finding 16, L2 half)

**File:** `cowork_derived_specification_l2_2026_10_10.md`

````
`records/cc/instructions/cc_instruction_l2_application_2026_10_10.md` §L); NOT RATIFIED.** Written
````

````
`records/cc/instructions/cc_instruction_l2_application_2026_10_10.md` §L); RATIFIED SINCE, FACE BY FACE (THE BLOCK
> BELOW).** Written
````

### Edit 4 — the L2 banner's closing sentence (audit finding 16, L2 half)

**File:** as Edit 3

````
OQ-L2-10, OQ-L2-11, OQ-L2-14, OQ-L2-16) and open otherwise. Nothing in this file is ratified; the
> ratification act is the user's, on a decision surface over this text.
````

````
OQ-L2-10, OQ-L2-11, OQ-L2-14, OQ-L2-16) and open otherwise. Every part of the file has since been
> through a ratification act on the user's word, as the block below records.
````

### Edit 5 — the ratification block's pointer to the former banner (audit finding 16, L2 half)

**File:** as Edit 3

````
The sentences above that say
> nothing in this file is ratified are kept as the record of the state before those acts and no longer
> describe the file.
````

````
The banner's former wording,
> written before those acts, which called the file not ratified, is kept by git.
````

### Edit 6 — amendment, not note (FRAMEWORK.md, after the second-axis amendment)

**File:** `FRAMEWORK.md`

````
this remark is added, and nothing above it was removed or reworded. **The question the note
````

````
this remark is added, and nothing above it was removed or reworded. **The question the amendment
````

### Edit 7 — addition, not note (FRAMEWORK.md, §8.7's amendment)

**File:** `FRAMEWORK.md`

````
nothing else in it was removed or reworded. The question the note above leaves open for the whole-architecture
````

````
nothing else in it was removed or reworded. The question the addition above leaves open for the whole-architecture
````

### Edit 8 — candidate score, not bare score (L2-S35's worked example)

**File:** `cowork_derived_specification_l2_2026_10_10.md`

````
With divisor ½ (every score doubled)
````

````
With divisor ½ (every candidate score doubled)
````
