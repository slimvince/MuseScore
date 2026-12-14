# Edit list — MP-3 (c) amended: Simple Picker's threshold as the first author's code computes it (the rulings of 2026-12-14, 13:29 and 13:46)

> **STATUS: WRITTEN and CHECKED 2026-12-14** by the Cowork session started 13:37 on `records/cowork/progress.md`
> ("Next", item 1 (a)), model `claude-opus-5-5`. **Checked by tool** by the writing session: every current text was cut
> by script, as whole lines, from the file at the start blob (a staged copy, its blob confirmed on the device by `git
> hash-object` and equal to the current commit's); every new text was formed by script from its current text and the
> wording the user adopted, inserted or substituted once each, and re-wrapped to the file's line width; the established
> applier, `tools/audit/stretch_verify/apply_edit_list.py` (blob `03821fa3e2…`, equal on disk and at the current
> commit), run on a copy of the file outside the repository, found each current text once in its turn and gave H5 and
> H4's expected blob; a line diff of that copy against the start showed the four changes and nothing else.
> **Not given to a fresh reader**: the ruling of 13:22 orders one last reader for the portion's corrections, which
> this list's ruling belongs to (`records/cowork/progress.md`, "Next", item 1 (d)).
> **Not yet given to a run.** Under the standing file §2 item 4 it is applied with the other gathered specification
> edits, by a Claude Code run whose instruction is written and checked by a Cowork session; the user places when.
>
> **Labels.** **[checked]** read or run at the object by this session; **[relayed]** taken from a record not re-read at
> its home; **[reading]** this session's inference, the user's to correct.

## 0. The run's header (route C: H1, H3, H4, a short H5, H7, H8)

- **H1. The rulings this list carries out.** The rulings log `records/cowork/rulings/cowork_rulings_log.md`, entries of
  2026-12-14, 13:29 (Decision 2, A: MP-3 (c)'s threshold becomes the first author's code's, its exact wording to be
  written and put to the user) and 13:46 (*"adopt as given"*: the four texts below adopted word for word) [checked:
  the log's two last entries]. Edit 2 is the algorithm change; Edits 1, 3 and 4 are documentation only. **What the list
  does to the algorithm:** it changes the algorithm as the voice-leading axis specification defines it: MP-3 (c)'s
  threshold, whose weights and spread form were unfixed, becomes *s_n > k · σ + μ_w*, *μ_w* the mean of the voice's
  earlier strengths weighted 1 to *m* from the earliest to the latest, *σ* their unweighted sample standard deviation,
  *k* = 0.5 unchanged; the outcome where the voice has fewer than two earlier strengths, and how far back the earlier
  strengths reach, stay unfixed and are said to be. No other statement's algorithm changes; no code.
- **H3. The three session-start values (ruling 2 of 2026-11-27)** [checked: read on the device by this session with
  `os.stat`, 2026-12-14, about 13:38]:
  - `STATUS.md`: 12,041 bytes, modification time 1795856653 (seconds);
  - `DECISIONS.md`: 122,453 bytes, modification time 1796750283 (seconds);
  - `tools/audit/nongating_apparatus_rows.json`: 178,409 bytes, modification time 1796597307 (seconds).
- **H4. The file the edits change, with its blob at the start and its expected blob after the edits** [checked by
  tool: the start blob by `git hash-object` on the device and `git rev-parse` at the current commit `19188cb578…`; the
  expected blob from the applier's run on a copy]:
  - `cowork_derived_specification_voice_leading_axis_2026_12_02.md` (all 4 edits): at the start
    `81b9b90e6c9708ab1ef67f1644d194c4ae04790b` (198,373 bytes, 1,576 line feeds); after the edits
    `1c84767508f9ffba5c2688238566f0e9cec5c824` (200,400 bytes, 1,592 line feeds).
  - No other file. The applier's report must show exactly this file changed.
- **H5. The applier's expected output:** exit 0; outcome `applied`; checks C1 to C4 all `true`; 4 edits, every current
  text found once in its turn (occurrence count 1); `combined` empty [checked by tool: the run on a copy named in the
  banner].
- **H7. The application commit's subject:** `spec: MP-3 (c) amended: Simple Picker's threshold as the first author's
  code computes it (the rulings of 2026-12-14, 13:29 and 13:46)`.
- **H8. One-off acts:** NO.

## 1. How the edits were made, and what this side chose — declared

1. **Current texts cut by script** [checked by tool]: each edit names a run of whole lines of the file at the start
   blob (lines 493; 565 to 567; 585 to 587; 592).
2. **New texts are the adopted wording** (the standing file §2 item 5): MP-3 (c) as adopted replaces the old (c)
   inside its lines; the *Defense* addition is inserted after *"so here it is provisional and fitted later (#20)."*,
   the place the adopted wording named; the *Status* addition is appended to the end of the *Status* line; the table
   row is replaced whole. The lines carrying Edits 2 and 3 are re-wrapped to the file's width of 120 characters, a
   formula never split across lines; no word outside the adopted texts changes [checked by tool: the line diff].
   **One placeholder filled — FLAGGED:** the adopted *Status* text read *"wording adopted 2026-12-14, <time>"*; the
   time is the ruling's, 13:46.
3. **Former wordings.** None kept: the *Status* addition records the amendment and its rulings, and the former
   wording of (c) and of the table row stands in git at the start blob [reading; the user may ask for a kept former
   wording, which changes the expected blob, so the list is then re-checked before any run].
4. **What stays as written, and why** [checked: a search of the file at the start blob for *Simple Picker*, *picker*
   and *weighted standard*]: the banner's *"with Simple Picker as its provisional decision"* (line 21) and MP-2's
   *"under one picker"* (line 541) state nothing about the threshold's form; §4's comparison note on row 2, p. 92
   (line 452) records what was compared on 2026-12-02 and stays a record; MP-3's *Falsifier* tests *"the picker's
   test at the declared k"*, which reads the amended (c) unchanged.
5. **Not taken here:** the measurement-design file's passages on the picker (item 1 (c) of `progress.md`, Cowork's
   own rewrite of an unratified file), and the findings owed to the next gathered specification-edit run.

## 2. The edits

### Edit 1 — §5's table of terms, the row *Simple Picker* (documentation only)

**File:** `cowork_derived_specification_voice_leading_axis_2026_12_02.md`

Current text:

````
| **Simple Picker** | Row 2's peak-picking rule (p. 92), with its one parameter *k*. |
````

New text:

````
| **Simple Picker** | Row 2's peak-picking rule (p. 92), with its one parameter *k*; its threshold's mean and spread are as the first author's own code computes them (MP-3 (c)). |
````

### Edit 2 — MP-3 (c): Simple Picker's threshold as the first author's code computes it (the algorithm change)

**File:** `cowork_derived_specification_voice_leading_axis_2026_12_02.md`

Current text:

````
peak, *s_n > s_{n−1}* and *s_n ≥ s_{n+1}*; **(c)** a principal set of boundaries, the candidates that also pass Simple
Picker's threshold, *s_n* greater than *k* weighted standard deviations above the weighted mean of the voice's earlier
strengths, with *k* = 0.5 as a provisional value; **(d)** every other candidate as a rival boundary; and **(e)** the
````

New text:

````
peak, *s_n > s_{n−1}* and *s_n ≥ s_{n+1}*; **(c)** a principal set of boundaries, the candidates that also pass Simple
Picker's threshold as the first author's own code computes it: *s_n > k · σ + μ_w*, where, the voice's earlier strengths
being *s′_1, …, s′_m* from the earliest to the latest, *μ_w = Σ_{j=1..m} j · s′_j / Σ_{j=1..m} j* is their linearly
weighted mean, the earliest weighted 1 and the latest *m*, and *σ = √(Σ_{j=1..m} (s′_j − s̄)² / (m − 1))*, with *s̄*
their unweighted mean, is their unweighted sample standard deviation; *k* = 0.5 as a provisional value. The threshold
has no value where the voice has fewer than two earlier strengths; this statement fixes no outcome there, nor how far
back the earlier strengths reach; **(d)** every other candidate as a rival boundary; and **(e)** the
````

### Edit 3 — MP-3's *Defense*: where the threshold's form comes from, and how it differs from row 2's page (documentation only)

**File:** `cowork_derived_specification_voice_leading_axis_2026_12_02.md`

Current text:

````
  principles, its *k*, and LBDM's run at *k* = 0.5 [FACT (page) — row 2, p. 92, §3.2–3.3]; *k* was chosen from a fixed set
  to maximise F1 on the reported corpus [FACT (page) — the same], so here it is provisional and fitted later (#20). A rival
  is published in the same stream as the principal reading [RULED — the charter, *NOT A LAYER*]. No extract of the
````

New text:

````
  principles, its *k*, and LBDM's run at *k* = 0.5 [FACT (page) — row 2, p. 92, §3.2–3.3]; *k* was chosen from a fixed
  set to maximise F1 on the reported corpus [FACT (page) — the same], so here it is provisional and fitted later (#20).
  The threshold's weights and spread are the first author's own code, not row 2's page: IDyOM's `peak-picker` takes by
  default the mean of the earlier strengths weighted 1 to *m*, the latest heaviest, and `utils:sd`, their unweighted
  sample standard deviation [FACT (code) — IDyOM, `https://github.com/mtpearce/idyom` at `3da4b9998f…`,
  `apps/segmentation.lisp` lines 64 to 109, `utils/utils.lisp` lines 151 to 157]. Row 2 prints the spread as
  *√(Σ (w_i S_i − S̄_w)² / Σ w_i)* and calls the mean and the standard deviation *"linearly weighted"*, printing no
  values for the weights [FACT (page) — row 2, p. 92]; the code's spread is neither that print nor the weighted standard
  deviation the words name. Only the mean and the spread are taken from the code; *k* keeps row 2's value for LBDM,
  where the code's default is 1.28. That this code produced row 2's results is not established: the file is headed
  2008-03-13, entered the repository on 2016-04-21, and row 2 names no implementation of Simple Picker [FACT —
  `records/cowork/measurement_design_ch6/ch6_portion3_lookups_picker_and_schema_history_2026_12_14.md` §1 and §3; row
  2's text layer, searched for *software*, *implement* and *code*]. The form is ruled, not derived (the rulings log,
  2026-12-14, 13:29). A rival is published in the same stream as the principal reading [RULED — the charter, *NOT A
  LAYER*]. No extract of the
````

### Edit 4 — MP-3's *Status*: the amendment recorded (documentation only)

**File:** `cowork_derived_specification_voice_leading_axis_2026_12_02.md`

Current text:

````
- *Status.* Proposed. **Ratified 2026-12-06**: (a) to (d) and the two bounded gaps as written (Ruling 3 of `records/cowork/rulings/cowork_rulings_2026_12_06_axis_ratification_surface_2_sitting.md`); (e) confirmed against Ruling 1 ("D") of the melodic-phrase record (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_06_axis_ratification_surface_2_sitting.md`). (was: "Proposed; not ruled. (e) **confirmed 2026-12-06** … ; (a) to (d) not yet ruled.")
````

New text:

````
- *Status.* Proposed. **Ratified 2026-12-06**: (a) to (d) and the two bounded gaps as written (Ruling 3 of `records/cowork/rulings/cowork_rulings_2026_12_06_axis_ratification_surface_2_sitting.md`); (e) confirmed against Ruling 1 ("D") of the melodic-phrase record (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_06_axis_ratification_surface_2_sitting.md`). (was: "Proposed; not ruled. (e) **confirmed 2026-12-06** … ; (a) to (d) not yet ruled.") **(c) amended 2026-12-14** to the first author's code's weights and spread (the rulings log, 2026-12-14, 13:29; wording adopted 2026-12-14, 13:46).
````
