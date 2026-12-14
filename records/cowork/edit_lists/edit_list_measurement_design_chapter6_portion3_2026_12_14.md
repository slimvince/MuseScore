# Edit list — chapter 6's voice-leading portion applied: the rulings of 2026-12-14, 15:26 to 15:57 written into the measurement-design and L2 specifications

> **STATUS: WRITTEN and CHECKED 2026-12-14** by the Cowork session started 15:59 on `records/cowork/progress.md`
> ("Next", item 3), model `claude-opus-5-5`. **Checked by tool** by the writing session: every current text was cut by
> script, as whole lines, from the files as they stand on the user's computer (staged copies at the H4 start blobs,
> confirmed on the device by `git hash-object` and equal to the current commit's); the new texts of W1 to W10, S1 and
> S2 were taken by script from the wordings file's *New text* blocks, never retyped; the generating script simulated
> the edits in order and found each current text once in its turn; the established applier,
> `tools/audit/stretch_verify/apply_edit_list.py` (blob `03821fa3e2…`, equal on disk and at the current commit), run on
> copies of the two files outside the repository, gave H5 and H4's expected blobs, equal to the simulation's; a line diff
> of those copies against the start showed 28 changed passages in the measurement-design file and one in the L2 file,
> each inside one of the applier's changes (the combined change of Edits 3 and 8 showing as two passages, one unchanged
> line between them), and nothing else; the comparison script of the run's
> dispatch, run on this list, found Edits 4 to 12 and 21 equal to their current texts once item numbers, line breaks
> and indentation are removed. **Not given to a fresh reader**, and why [reading]: the new texts are the wordings the
> user adopted at 15:51 (checked in a turn of their own before that), the status lines and the banner's clause follow
> the two earlier portions' lists in form, the split changes no word and is proved by script, and the words this side
> wrote are named in §1 item 3 for the user. The user may ask for a reader before the run. It runs under
> `records/cc/instructions/cc_instruction_chapter6_portion3_application_2026_12_14.md`.
>
> **Labels.** **[checked]** read or run at the object by this session; **[relayed]** taken from a record not re-read at
> its home; **[reading]** this session's inference, the user's to correct.

## 0. The run's header (route C: H1, H3, H4, a short H5, H7, H8)

- **H1. The rulings this list carries out.** The rulings log `records/cowork/rulings/cowork_rulings_log.md`, entries of
  2026-12-14 [checked: the log's last six entries]: 15:26 (question 1, A: OQ-M32 settled, the grading half of the
  interim ruling on OQ-L2-13 widened to the two lists' classes), 15:28 (question 2, C: the authors' check run on the
  clone at the build), 15:33 (question 3, C: the fifteen files enter precision, precision without them published
  beside), 15:35 (question 4, A: the portion ratified; *"one edit list making the status lines of M-S70 to M-S74 read
  ratified, the banner's clause on this portion read ratified with its range §C6.13 to §C6.17, entering those wordings,
  and removing the former wordings kept in the banner's status paragraph"*), 15:51 (W1 to W10 of
  `records/cowork/measurement_design_ch6/ch6_portion3_ratification_wordings_2026_12_14.md`, blob `54f9955564…`,
  adopted as given, with S1 and S2 as staleness fixes) and 15:57 (proposal (4), A: M-S74 (b) split into numbered items
  in M-S32 (d)'s form and §C6.13's paragraph *"What the portion does not do"* into plain paragraphs, words unchanged,
  split points chosen by Cowork and named here, a one-off comparison script in the run). The removal of the banner's
  former wordings is proposal (2) of `ratification_surfaces/cowork_five_working_method_proposals_check_2026_12_14.md`
  §2, made without a question. **What the list does to the algorithm:** nothing. Each of the six entries says
  *Algorithm: none*, and the entry of 15:35 adds that the ratification changes no algorithm of the analysis as the
  specifications define it, adds nothing to the values that stop the adoption of L2's fitted weights or to what L2's
  fit aims at, and changes no running measurement tool, gate, committed reference or ruled convention; no code. W6 adds a
  sentence to the L2 specification recording the widening of the interim's grading half; *"its rule for the fit
  unchanged"*, and OQ-L2-13 stays open. The method currently decided is the one the standing file's section 3 states.
- **H3. The three session-start values (ruling 2 of 2026-11-27)** [checked: read on the device by this session with
  `os.stat`, 2026-12-14, about 16:00]:
  - `STATUS.md`: 12,041 bytes, modification time 1795856653 (seconds);
  - `DECISIONS.md`: 122,453 bytes, modification time 1796750283 (seconds);
  - `tools/audit/nongating_apparatus_rows.json`: 178,409 bytes, modification time 1796597307 (seconds).
- **H4. The files the edits change, with their blobs at the start and their expected blobs after the edits** [checked
  by tool: the start blobs by `git hash-object` on the device and `git rev-parse` at the current commit
  `167d436227…`; the expected blobs from the applier's run on copies]:
  - `cowork_derived_specification_measurement_design_2026_12_09.md` (Edits 1 to 28): at the start `fca4139a3de9b75efc4440361aa4b406fd8a1bc3` (851,754 bytes,
    8,167 line feeds); after the edits `66abc12865c53259d8a590fa5cdd00b70418796a` (850,895 bytes, 8,181 line feeds).
  - `cowork_derived_specification_l2_2026_10_10.md` (Edit 29): at the start `508b4e0d5d2b9979dec482c33aee4ccbe360c02f` (259,793 bytes,
    2,772 line feeds); after the edits `c80bbd25c4cabccaa2d0710ed7f1d3c3a642384d` (260,259 bytes, 2,777 line feeds).
  - No other file. The applier's report must show exactly these two files changed.
- **H5. The applier's expected output:** exit 0; outcome `applied`; checks C1 to C4 all `true`; 29 edits, every current
  text found once in its turn (occurrence count 1); `combined` `[[3, 8]]`: Edit 8 splits a line that Edit 3's new text
  holds, so the two are one combined change (§1 item 6) [checked by tool: the run on copies named in the banner].
- **H7. The application commit's subject:** `spec: chapter 6's voice-leading portion applied: the rulings of
  2026-12-14, 15:26 to 15:57 written into the measurement-design and L2 specifications, the portion's status lines and
  the banner's clause made ratified, the banner's former wordings removed, two passages split with words unchanged`.
- **H8. One-off acts:** YES, one: the comparison script of the dispatch proves Edits 4 to 12 and 21 change no word
  (the ruling of 15:57). It reads only this list and writes nothing.

## 1. How the edits were made, and what this side chose — declared

1. **Current texts cut by script** [checked by tool]: each edit names a run of whole lines of its file as it stands in
   its turn. The four status lines of M-S70 to M-S73 are alike, so each is taken with the line before it.
2. **New texts are the adopted wordings** (the standing file §2 item 5): W1 to W10, S1 and S2 are the *New text*
   blocks of the wordings file, word for word and line for line, taken by script. The wordings file names the two
   markers W9 and S2 settle; they are inside those blocks.
3. **Words this side wrote where a ruling gave a sense, not words — FLAGGED for the user:**
   - **(a) The banner's clause (Edit 1):** *"voice-leading portion (§C6.13 to §C6.17) is RATIFIED by the user,
     2026-12-14, 15:35, with the rulings of 15:26, 15:28 and 15:33 on its surface's questions 1 to 3 and their wordings
     adopted at 15:51 (the same log; surface `…`)"*, in the form the earlier portions' clauses take.
   - **(b) The status lines (Edits 16, 18 to 20 and 24):** *"ratified (the rulings log, 2026-12-14, 15:35)"* in place
     of *"not ratified"*; for M-S70 and M-S74, as M-S64's status names the ruling on its (b), *"with OQ-M32 as settled
     by the ruling of 15:26 in the wordings adopted at 15:51"* and *"with (c) as settled by the rulings of 15:28 and
     15:33 in the wordings adopted at 15:51; (b) split into numbered items, words unchanged (15:57)"*.
   - **(c) §C6.18's close (Edit 28):** one sentence recording the ruling, that §C6.18 and the readers' records stand as
     the record of the checking, not ruled on (the 15:35 entry's own words), and this list's path, in the form of the
     comparisons portion's §C6.12 close; a staleness fix, since §C6.18 ends *"the portion now goes to its ratification
     surface"*.
   The user may correct any of these before the run; a correction changes the expected blob, so the list and the
   dispatch are then re-checked by the writing side before handover.
4. **The banner's former wordings (Edit 1; proposal (2), made without a question):** the status paragraph's former,
   earlier and earliest wordings, all of them at its lines 30 to 59 of the start blob, whichever clause they belong
   to, are removed; history is in git (the standing file §1 item 19). Not touched, as the check file's §2 says: former wordings
   kept inside statements by earlier edit lists, and the one at line 129 of the start blob (the file's form). The
   clauses for chapters 1 to 5 and chapter 6's first two portions are kept word for word.
5. **The split (the ruling of 15:57), its points named:**
   - **§C6.13, *"What the portion does not do"* (Edits 4 to 12):** nine split points, each at a sentence end, so the
     paragraph becomes ten plain paragraphs. The new paragraphs open: *"Two of these records were made with a
     program's help"* (who made the two records); *"Its entries at the pin are more than the paper counts"* (the
     pin's counts and fields); *"Each entry of Fitsioris and Conklin's list is a person's judgment"* (what is admitted,
     and why equal counts do not show equal entries); *"Which entries the paper counts is read from the authors' own
     code"* (the identification); *"The identification is read as not having failed"* (its reading and its bounds);
     *"An entry not admitted is still a place where the annotation marks an instance"* (how such entries count);
     *"The held clone's own documentation is instructions to annotators"*; *"The two are bounded differently"* (the
     two records' bounds); *"It forms values that chapters 1 to 5 do not define"*. Only the line holding each split
     point changes: it is cut after the sentence end and a blank line inserted; where the rest of that line was a few
     words (Edits 5, 9 and 11), it and the next line are re-wrapped together to 120 characters. Every other line of the
     paragraph is unchanged.
   - **M-S74 (b) (Edit 21):** its opening sentence (*"Graded where … in single-line music."*) stays as the item's
     lead; the rest becomes twelve numbered items in M-S32 (d)'s form (`  1. ` and on, continuation lines indented to
     the item's text), opening: *"Against the Essen collection's phrase marks"* (what is graded, on which corpora);
     *"A principal boundary is one position"* (the ground truth's boundaries); *"The piece's first phrase beginning is
     not counted"* (the first and last phrase); *"Nor is a phrase beginning counted at or before the voice's first
     onset"* (the working-span rule); *"The rule reads no label of the ground truth"* (what that rule may read); *"A
     file enters only if"* (what enters and what is counted); *"Each boundary of the analysis is matched"* (the
     values); *"Before any value of them carries load"* (the check on hand-worked cases); *"MP-3 (c), as amended"*
     (the threshold read as amended); *"What an implementation does where MP-3 fixes no answer"* (the pinned rule);
     *"MP-3's own falsifier tests one direction"* (why the check is owed); *"The Essen collection is off this project's
     repertoire"* (which grading a reader may rest on). The lead and the items are re-wrapped to 120 characters, no
     line broken inside a code span and no line made to start with a list or heading marker. Citations of *M-S74 (b)*
     stay valid.
   - **The proof:** the dispatch's comparison script reads this list and, for Edits 4 to 12 and 21, finds the new text
     equal to the current text once the item numbers, line breaks and indentation are removed [checked by tool: run on
     this list by the writing session, exit 0].
6. **Edits that build on one another:** Edit 8 splits the first line of S2's new text (Edit 3), which is unchanged
   from the start but stands inside Edit 3's new text, so the applier makes Edits 3 and 8 one combined change (its
   *WHAT IT DOES*, second paragraph; the standing file §2 item 2). S2 goes first so that its current text is the
   wordings file's *Passage now*, line for line.
7. **What stays as written, and why:**
   - §C6.13's bound that the authors' check *"was not run at the pin"*: the 15:51 entry says it is not reworded and is
     read again once the check has run.
   - §C6.18's body: the record of the checking, not ruled on (the 15:35 entry); only its close is added (item 3 (c)).
   - The other markers *[reading; the user's to correct]* in §C6.13 to §C6.17: ratified as written (the 15:35 entry).
   - The §0 rows of the portion's four terms: they carry no status [checked: lines 249 to 252 of the start blob].
   - The MP-3 edit list and the findings owed to the next gathered specification-edit run are not taken here
     (`records/cowork/progress.md`, *State*).

## 2. The edits

### Edit 1 — The file's banner: the voice-leading portion ratified (the rulings log, 2026-12-14, 15:35), and the status paragraph's former and earlier wordings removed (proposal (2), made without a question)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
> voice-leading portion (§C6.13 to §C6.17) is DERIVED, compared with today's measurement design (§C6.16), checked by
> nine fresh readers in turn and corrected (§C6.18), its two open subjects settled by the rulings of 2026-12-14, 13:29
> and 13:46 under the ruling of 13:22 and written into §C6.13 and M-S74 (b) and (c), those corrections checked by one
> last reader and corrected (§C6.18), and NOT RATIFIED.** *Former wording of the clause
> on the voice-leading portion, kept:* "(…) voice-leading portion (§C6.13 to §C6.17) is DERIVED, compared with today's
> measurement design (§C6.16), not yet checked by a fresh reader, and NOT RATIFIED." *Earlier wording, kept:* "(…)
> voice-leading portion (§C6.13 to §C6.15) is DERIVED, not yet compared with today's measurement design, not yet
> checked by a fresh reader, and NOT RATIFIED." *Earlier wording of that clause, kept:* "(…); its voice-leading portion
> is not written." *Former wording of the clause on the comparisons portion, kept:* "(…)
> comparisons portion (§C6.7 to §C6.12) is DERIVED, compared with today's measurement design (§C6.10), CHECKED by four
> fresh readers in turn, every finding of each answered and corrected where upheld (§C6.12), the stop condition read as
> met (the rulings log, 2026-12-13, 21:20; met also under the condition of 21:23 that replaced it), and NOT RATIFIED;
> (…)". *Earlier wording of that clause, kept:* "(…) is DERIVED and compared with today's measurement design (§C6.10),
> not yet checked by a fresh reader, and NOT RATIFIED; (…)". *Former wording of the clause on
> chapter 6's other portions, kept:* "(…); its other portions are not written." *Former wording of the clause on
> chapter 6's first portion, kept:* "(…) is DERIVED,
> compared with today's measurement design (§C6.4), CHECKED by seven fresh readers in turn, every finding of each
> answered, and corrected where upheld (§C6.6), the seventh reader's findings changing no measurement statement (the
> user's ruling of 2026-12-13, 18:34), and NOT RATIFIED; (…)". *Former wording of the clause on chapter 6, kept:* "(…); chapter 6 is not written." *Former wording of the clause on the third portion, kept:* "(…) is DERIVED and CHECKED
> by six fresh readers in turn, every finding of each answered, and corrected where upheld (§C5.24); NOT RATIFIED;
> (…)". *Earlier wording of that clause, kept:* "(…) is DERIVED,
> not yet checked by a fresh reader, and NOT RATIFIED; (…)". *Former wording of the clause on the second portion, kept:* "(…) is DERIVED, its fresh reader's findings
> answered, the corrections checked by a second reader whose findings are not yet answered, and NOT RATIFIED; (…)".
> *Earlier wording, kept:* "(…) its fresh reader's findings answered and
> the corrections not yet checked by a second reader, (…)". *Earlier wording, kept:* "(…) is DERIVED, its fresh reader's
> findings not yet answered, and NOT RATIFIED; (…)". *Earlier wording, kept:* "(…); its other portions and
> chapter 6 are not written." *Earlier wording, kept:* "(…); chapters 5 and 6 are not written." *Earlier wording, kept:* "Chapter 3 (…) is DERIVED, CHECKED by a fresh reader (§C3.6) and NOT RATIFIED;
> chapters 4 to 6 are not written." *Earlier wording, kept:* "(…); chapters 3 to 6 are not written." *Earlier wording,
> kept:* "Chapter 2 (the common rules of every measurement) is DERIVED and NOT RATIFIED; chapters 3 to 6 are
> not written." *Earlier wording, kept:* "Chapter 1 (the ground truth) is
> RATIFIED by the user, 2026-12-09, 15:37, with the rulings of 15:31, 15:33 and 15:36 (…); chapters 2 to 6 are not
> written." *Earliest wording, kept:* "DRAFT for sign-off. Chapter 1 (the ground truth) is DERIVED, CHECKED by a
> fresh reader (§C1.6) and NOT RATIFIED; chapters 2 to 6 are not written."
````

New text:

````
> voice-leading portion (§C6.13 to §C6.17) is RATIFIED by the user, 2026-12-14, 15:35, with the rulings of 15:26, 15:28
> and 15:33 on its surface's questions 1 to 3 and their wordings adopted at 15:51 (the same log; surface
> `ratification_surfaces/cowork_measurement_design_chapter6_portion3_ratification_surface_2026_12_14.md`).**
````

### Edit 2 — S1, §C6.13: four questions handed on and OQ-M32 settled (staleness fix the ruling of 15:26 makes necessary, adopted 15:51)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
stand in the saved sources [relayed: Batch 37], so [checked] here marks a check that went further. Five questions are
handed on (§C6.15).
````

New text:

````
stand in the saved sources [relayed: Batch 37], so [checked] here marks a check that went further. Of the five
questions written in §C6.15, four are handed on and OQ-M32 is settled.
````

### Edit 3 — S2, §C6.13: the authors' code run at the build as a check of the identification, its marker settled (staleness fix the ruling of 15:28 makes necessary, adopted 15:51)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
parentheses read as the `.min` subtype's]. The identification is read as not having failed in the sense of the ruling
of 13:29: 29 of the thirty warnings name one pin entry each, the thirtieth names an entry the pin does not hold, and
the kept counts equal Table 1's in all twenty subtypes; so the authors' code is not run on the pin, and the fallback to
all 273 entries is not used [reading; the user's to correct]. Those 244 entries are read as the entries the
````

New text:

````
parentheses read as the `.min` subtype's]. The identification is read as not having failed in the sense of the ruling
of 13:29: 29 of the thirty warnings name one pin entry each, the thirtieth names an entry the pin does not hold, and
the kept counts equal Table 1's in all twenty subtypes; so the fallback to all 273 entries is not used, and the
authors' code is run on the clone at the pin at the build as a check of the identification, as M-S74 (c) states
[settled by the user, the rulings log, 2026-12-14, 15:28]. Those 244 entries are read as the entries the
````

### Edit 4 — §C6.13, *What the portion does not do*, split (the ruling of 15:57): a new paragraph opening *"Two of these records were made with a program's help …"*

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
does for a corpus marking each note's role, M-S44 (d)]. Two of these records were made with a program's help.
````

New text:

````
does for a corpus marking each note's role, M-S44 (d)].

Two of these records were made with a program's help.
````

### Edit 5 — §C6.13, *What the portion does not do*, split (the ruling of 15:57): a new paragraph opening *"Its entries at the pin are more than the paper counts …"*

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
repository, at commit `76f810a1a5…` of 2022-07-19, later than the paper of 2020 [checked: `git log` in the clone]. Its
entries at the pin are more than the paper counts. The pin's 865 annotation files hold 273 instance entries, each in
````

New text:

````
repository, at commit `76f810a1a5…` of 2022-07-19, later than the paper of 2020 [checked: `git log` in the clone].

Its entries at the pin are more than the paper counts. The pin's 865 annotation files hold 273 instance entries, each in
````

### Edit 6 — §C6.13, *What the portion does not do*, split (the ruling of 15:57): a new paragraph opening *"Each entry of Fitsioris and Conklin's list is a person's judgment …"*

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
snapshot"* refers to, given that census [reading]. Each entry of Fitsioris and Conklin's list is a
````

New text:

````
snapshot"* refers to, given that census [reading].

Each entry of Fitsioris and Conklin's list is a
````

### Edit 7 — §C6.13, *What the portion does not do*, split (the ruling of 15:57): a new paragraph opening *"Which entries the paper counts is read from the authors' own code …"*

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
equal counts not showing the same entries [reading]. Which entries the paper counts is read from the authors' own code
````

New text:

````
equal counts not showing the same entries [reading].

Which entries the paper counts is read from the authors' own code
````

### Edit 8 — §C6.13, *What the portion does not do*, split (the ruling of 15:57): a new paragraph opening *"The identification is read as not having failed …"*

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
parentheses read as the `.min` subtype's]. The identification is read as not having failed in the sense of the ruling
````

New text:

````
parentheses read as the `.min` subtype's].

The identification is read as not having failed in the sense of the ruling
````

### Edit 9 — §C6.13, *What the portion does not do*, split (the ruling of 15:57): a new paragraph opening *"An entry not admitted is still a place where the annotation marks an instance …"*

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
script and the objects it reads, is declared and pinned before the measurement runs (#16). An entry not admitted is
still a place where the annotation marks an instance, one identified with an entry whose notes failed the authors'
````

New text:

````
script and the objects it reads, is declared and pinned before the measurement runs (#16).

An entry not admitted is still a place where the annotation marks an instance, one identified with an entry whose notes
failed the authors'
````

### Edit 10 — §C6.13, *What the portion does not do*, split (the ruling of 15:57): a new paragraph opening *"The held clone's own documentation is instructions to annotators …"*

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
convention 5) [reading; the user's to correct]. The held clone's own documentation is instructions to annotators, not a
````

New text:

````
convention 5) [reading; the user's to correct].

The held clone's own documentation is instructions to annotators, not a
````

### Edit 11 — §C6.13, *What the portion does not do*, split (the ruling of 15:57): a new paragraph opening *"The two are bounded differently …"*

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
[checked: the clone's `doc/Annotation.md` and `doc/Internal.md`, read at commit `76f810a1a5…` with `git show`]. The two
are bounded differently. Fitsioris and Conklin's list holds only what their query found,
````

New text:

````
[checked: the clone's `doc/Annotation.md` and `doc/Internal.md`, read at commit `76f810a1a5…` with `git show`].

The two are bounded differently. Fitsioris and Conklin's list holds only what their query found,
````

### Edit 12 — §C6.13, *What the portion does not do*, split (the ruling of 15:57): a new paragraph opening *"It forms values that chapters 1 to 5 do not define …"*

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
record an algorithm shaped; the user's to correct]. It forms values that chapters 1 to 5 do not define: M-S70 (c)'s
````

New text:

````
record an algorithm shaped; the user's to correct].

It forms values that chapters 1 to 5 do not define: M-S70 (c)'s
````

### Edit 13 — W1, M-S70's heading: class agreement formed (the ruling of 15:26, wording adopted 15:51)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
**M-S70. Aldwell, Schachter and Cadwallader's four-part rules, a candidate rule set for PW-3 (b), are graded by recall of
the listed departures in Bach's chorales, list by list and class by class, with no precision, and by class agreement once
OQ-M32 allows it; injected violations check
the rules' computation and grade nothing; their voicing positions, a candidate for VC-2 (b), are checked on hand-worked
slices and have no held ground truth.**
````

New text:

````
**M-S70. Aldwell, Schachter and Cadwallader's four-part rules, a candidate rule set for PW-3 (b), are graded by recall of
the listed departures in Bach's chorales, list by list and class by class, with no precision, and by class agreement;
injected violations check the rules' computation and grade nothing; their voicing positions, a candidate for VC-2 (b),
are checked on hand-worked slices and have no held ground truth.**
````

### Edit 14 — W2, M-S70 (c): class agreement formed under the interim ruling as widened (the ruling of 15:26, wording adopted 15:51)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  rules. **While the interim ruling on OQ-L2-13 stands, class agreement is not formed** [reading]: it grades L2's
  assignment of chord tones and elaborations against a list's class, a judgment written outside any chord label, and
  the interim has those assignments graded only through the chord labels, its grading half widened only to RomanText's
  `Pedal:` lines (M-S44 (f)). Whether it is widened to the lists' classes is OQ-M32. **No precision is computed:** Dahn
````

New text:

````
  rules. **Class agreement is formed under the interim ruling on OQ-L2-13 as the user widened it on 2026-12-14, 15:26**
  (the rulings log): it grades L2's assignment of chord tones and elaborations against a list's class, a judgment
  written outside any chord label, and the interim has those assignments graded only through the chord labels except
  where its grading half is widened, to RomanText's `Pedal:` lines (M-S44 (f)) and, by that ruling, to the classes of
  the two lists, its rule for the fit unchanged and OQ-L2-13 open. OQ-M32, which asked whether it is so widened, is
  settled (§C6.15). **No precision is computed:** Dahn
````

### Edit 15 — W3, M-S70's *Defense* (the ruling of 15:26, wording adopted 15:51)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  the analysis with a departure it does not hold. Class agreement, once OQ-M32 allows it, because a list's class rests
````

New text:

````
  the analysis with a departure it does not hold. Class agreement, because a list's class rests
````

### Edit 16 — M-S70's status: ratified (the rulings log, 2026-12-14, 15:35; staleness fix)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  VC-2, shape statements 6 and 7, and M-S1, M-S10, M-S18, M-S19, M-S44 (f); the sources marked.
- *Status.* Derived; checked by nine fresh readers in turn and corrected (§C6.18), the readers' loop closed by the
  ruling of 2026-12-14, 13:22; not ratified.
````

New text:

````
  VC-2, shape statements 6 and 7, and M-S1, M-S10, M-S18, M-S19, M-S44 (f); the sources marked.
- *Status.* Derived; checked by nine fresh readers in turn and corrected (§C6.18), the readers' loop closed by the
  ruling of 2026-12-14, 13:22; ratified (the rulings log, 2026-12-14, 15:35), with OQ-M32 as settled by the ruling of
  15:26 in the wordings adopted at 15:51.
````

### Edit 17 — W4, M-S70's *Falsifier* (the ruling of 15:26, wording adopted 15:51)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  published as agreement with an annotation; the class map written after the values are seen; class agreement formed
  while the interim ruling on OQ-L2-13 is not widened to the lists' classes; a list transcribed in a version other than
````

New text:

````
  published as agreement with an annotation; the class map written after the values are seen; a list transcribed in
  a version other than
````

### Edit 18 — M-S71's status: ratified (the rulings log, 2026-12-14, 15:35; staleness fix)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  L2-S24, and from M-S13, M-S18 to M-S21, M-S28, M-S44, M-S43, M-S45, M-S47 to M-S60, and chapter 5's banner.
- *Status.* Derived; checked by nine fresh readers in turn and corrected (§C6.18), the readers' loop closed by the
  ruling of 2026-12-14, 13:22; not ratified.
````

New text:

````
  L2-S24, and from M-S13, M-S18 to M-S21, M-S28, M-S44, M-S43, M-S45, M-S47 to M-S60, and chapter 5's banner.
- *Status.* Derived; checked by nine fresh readers in turn and corrected (§C6.18), the readers' loop closed by the
  ruling of 2026-12-14, 13:22; ratified (the rulings log, 2026-12-14, 15:35).
````

### Edit 19 — M-S72's status: ratified (the rulings log, 2026-12-14, 15:35; staleness fix)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  ruled there, M-S71, `FRAMEWORK.md` §8.7, and M-S9, M-S10, M-S18, M-S24, M-S45; the sources marked.
- *Status.* Derived; checked by nine fresh readers in turn and corrected (§C6.18), the readers' loop closed by the
  ruling of 2026-12-14, 13:22; not ratified.
````

New text:

````
  ruled there, M-S71, `FRAMEWORK.md` §8.7, and M-S9, M-S10, M-S18, M-S24, M-S45; the sources marked.
- *Status.* Derived; checked by nine fresh readers in turn and corrected (§C6.18), the readers' loop closed by the
  ruling of 2026-12-14, 13:22; ratified (the rulings log, 2026-12-14, 15:35).
````

### Edit 20 — M-S73's status: ratified (the rulings log, 2026-12-14, 15:35; staleness fix)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  M-S10, M-S18, M-S19, M-S32; the sources marked.
- *Status.* Derived; checked by nine fresh readers in turn and corrected (§C6.18), the readers' loop closed by the
  ruling of 2026-12-14, 13:22; not ratified.
````

New text:

````
  M-S10, M-S18, M-S19, M-S32; the sources marked.
- *Status.* Derived; checked by nine fresh readers in turn and corrected (§C6.18), the readers' loop closed by the
  ruling of 2026-12-14, 13:22; ratified (the rulings log, 2026-12-14, 15:35).
````

### Edit 21 — M-S74 (b) split into numbered items in M-S32 (d)'s form, words unchanged (the ruling of 15:57)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- (b) *Melodic-phrase boundaries.* Graded where the ground truth's phrase marks are a single notated voice's phrases:
  in single-line music. Against the Essen collection's phrase marks, held at `corpora/annot/essen-folksong-collection`
  [relayed: the queue's list], and against the DCML phrase marks of the Bach solo pieces (M-S72 (c); their labels include phrases, MD6-Q3-C40
  [relayed]), a movement there entering only if it is written in one notated voice, each
  read under M-S9 at the build: MP-3's principal boundaries of the one notated voice matched to the marks by M-S47's
  procedure, its three tolerances, precision and recall, and signed offsets (M-S47 (c) to (e)). In such a movement the
  onsets at which the voice sounds several notes at once are graded with the rest, their strengths by MP-5's rule for a
  chordal voice; the values are published over all entering movements and, beside them and never in their place, over
  the movements in which the voice sounds one note at every onset, so that what the chordal onsets do to the values is
  seen; a movement written in several notated voices is left out, counted and published, its phrase marks being the
  texture's [reading: M-S72 (c) provides for a notated voice there that sounds several notes at once, and MP-5
  publishes a strength at such onsets; how the held files write simultaneous notes is this statement's *Premise*]. A
  principal boundary is
  one position, lying before its onset (MP-3). On the ground truth's side, the boundaries are the positions of its
  phrase beginnings, DCML's `}{` being one. A phrase end gives no boundary of its own: DCML's `}` stands at the onset of
  the structural ending, *"typically the cadence's ultima"*, and what lies between it and the next `{` belongs to the
  ending phrase [relayed: M-S47 (b), (g) and its *Premise*, checked there at the DCML reference], so in single-line music
  the phrase's last note can lie several notes after the `}`, and the boundary between the two phrases is where the
  next phrase begins; where a standard's phrase end does mark the phrase's last note and the next phrase begins at the
  voice's next note, the beginning gives the same boundary [reading]. How a corpus's marks give its phrase beginnings is
  read under M-S9 at the build, as for each corpus above. The piece's first phrase beginning is not counted where the
  ground truth marks no phrase end before it, wherever it stands: no phrase comes before it, so it is no boundary
  between two phrases, and the voice's notes before it, an opening upbeat among them, belong to the piece's first
  phrase [reading]; where it stands at the piece's start instant this is M-S47 (a)'s rule, which counts a position at
  the piece's start or end instant on neither side. Where a phrase end is marked before it, a `}` written earlier or
  the beginning itself written `}{`, a phrase comes before it, and it is counted as any later phrase beginning is
  [reading: M-S47 (b), `}` a phrase end and `}{` both]. The last
  phrase, which runs to the piece's end, gives no boundary at its end [reading]. Nor is a phrase beginning counted at or before the voice's first onset in the working span whose
  publication grades that position: MP-3 publishes no strength there, and every strength is formed and normalized
  within one working span [checked: MP-1; MP-2, *Statement*; MP-3 (a)]. No statement of this file makes a graded piece
  one working span, and M-S54 (e) and its *Premise* allow for pieces run as several; so which working spans a graded
  run supplies, and which publication grades a position, are declared with the measurement, as M-S54's *Premise*
  declares it for a moment [reading]. Where a working span starts, and which publication grades a position that lies
  in more than one, decide which ground-truth phrase beginnings this rule leaves out; so the declaration is one rule,
  stated with its reasons and pinned before the measurement runs, as (c)'s schema map is, and it fixes both: where each
  working span starts and ends, and, for a position that lies in more than one publication, the one publication that
  grades it. This statement prefers no placement and no publication, no ground for a preference being recorded; it
  fixes what the rule may read [reading]. In a graded run the working spans are the ones the rule places and no
  other: in use a layer needing more music requests an extension of the loaded music (`FRAMEWORK.md` C-8), and the
  decision to enlarge, the increment and the stop test belong to the requester, not to L0 or L1 (clause (v) beside
  S-53), so an extended span's end would be set by what that layer computes, which the rule may not read (below). So in
  a graded run no request to extend a working span is served, and the requests made are counted and published for each
  span; clause (v) gives the decision to the requester as against L0 and L1 and does not say whether a graded run
  serves a request, which is the measurement's to say [reading; the user's to correct]. The rule reads no label of the ground truth. Of what the analysis holds or
  publishes, at any layer from L0's record up, it reads two positions only, where the record starts and where it ends
  (the record's own start and end, which clause (vi) beside S-53 of the L0/L1 specification names); it reads no note,
  rest, bar line or other event or mark of the record, and nothing a layer computes from them. So an edge of a working
  span is the record's start, its end, or a position the rule computes from those two and from constants it states,
  given in the record's own positions (clause (i) beside S-53, which says in what a span is given and draws no further
  line); a whole file is one such placement. The rule is stated for every graded file alike and names no file: a list
  of spans made file by file is made by someone who has read the file's notes [reading]. A rule that read what the
  analysis computes would make the set of ground-truth beginnings graded depend on that output, a measurement filtered
  through an algorithmic analysis, which convention 1's first clause does not admit as ground-truth agreement (M-S1,
  *Defense*); a rule that read an event or mark of the record would leave out the beginnings that lie where such events
  fall, and the silence before an onset, a fact of that kind, is one of the three quantities MP-1 reads [reading]. A file enters only if it writes at least one phrase beginning counted under these rules, as M-S47 (c)
  enters a file in the values of beginnings; the files left out are counted and published (convention 5), and so are
  the phrase beginnings left out by the first-beginning rule and by the working-span rule above, each rule's apart, a
  beginning that both leave out counted under the first-beginning rule only, and the phrase ends, other than the
  last, after which no phrase beginning comes before the next phrase end [reading]. Each boundary of the
  analysis is matched to at most one boundary of the ground truth by M-S47's procedure, its distance measured from the
  boundary's onset to the ground-truth boundary's position; the values are a boundary precision and recall [reading].
  Before any value of them carries load, the boundaries' computation is checked as reading 1 of §C6.13 checks a
  definition, on hand-worked cases whose answer the definitions fix: the strength at each onset, computed by hand from
  L1's published quantities by MP-2's formula with its declared values and edge rule and by MP-5's rule for a chordal
  voice, against the published strength; and the selection against the whole sets MP-3 (b) to (d) define: every local
  peak, and nothing else, published as a candidate, and every candidate that passes the picker's test at the declared
  *k*, and no other, published as a principal boundary, the other candidates as rivals. Where a test lacks a term, or
  MP-3 does not fix one, MP-3 fixes no answer. For the local-peak test that is the voice's first onset with a strength
  in the working span, which has no strength before it, and its last onset there, which has none after it; MP-2's edge
  rule fixes the strength at those onsets, not this test [checked: MP-1; MP-2, *Statement*; MP-3 (b)]. For the picker's
  test it is every strength at which the voice has fewer than two earlier strengths; at every other strength MP-3 (c)
  fixes the threshold's form but not which earlier strengths it reads (below). MP-3 (c), as amended by the ruling
  of 2026-12-14, 13:29 in the wording adopted at 13:46, fixes Simple Picker's threshold as the first author's own code
  computes it: *s_n > k · σ + μ_w*, *μ_w* the mean of the voice's earlier strengths weighted 1 to *m* from the earliest
  to the latest, *σ* their unweighted sample standard deviation, *k* = 0.5 as a provisional value; the threshold has no
  value where the voice has fewer than two earlier strengths, and MP-3 (c) says that it fixes no outcome there, nor how
  far back the earlier strengths reach [checked: the edit list
  `records/cowork/edit_lists/edit_list_axis_mp3_picker_threshold_2026_12_14.md` (blob `0465f1af89…`), Edit 2, and the
  rulings log's entries of 13:29 and 13:46]. The amendment is ruled and not yet entered in the axis specification, whose
  MP-3 (c) at blob `81b9b90e6c…` still names *"k weighted standard deviations above the weighted mean"* [checked: the
  axis specification at that blob, MP-3 (c), its lines 565 to 567]; this statement reads MP-3 (c) as amended [reading]. Which strengths
  have fewer than two earlier strengths depends on how far back the earlier strengths reach, which MP-3 does not fix,
  strengths being normalized over the working span (MP-2) [checked: MP-2, *Statement*; Edit 2's new text]. What an implementation does where MP-3 fixes no answer (the outcome of the
  local-peak test at those two onsets, the picker's outcome where the voice has fewer than two earlier strengths, and
  how far back the earlier strengths reach) is the implementation's rule until MP-3 decides it, and its outcomes enter
  the values. So for a graded run that rule is declared and pinned before the measurement runs, as the working spans
  are, published with the values and not changed after they are seen [reading]. In the check on hand-worked cases the
  expected answer is MP-3's where MP-3 fixes one, and the pinned rule's where it fixes none, the picker's expected
  answer at a strength with two or more earlier strengths being MP-3 (c)'s form over the earlier strengths that the
  pinned rule reaches; where the pinned rule supplies the answer, the check shows that
  the implementation computes its declared rule, not that the rule is MP-3's [reading]. The analysis's candidates at the
  two onsets where the local-peak test has no answer, and at the strengths where the picker's threshold has no value,
  are counted and published; every principal boundary and every rival rests on the pinned rule through how far back the
  earlier strengths reach, and each value of (b) is published as resting on it [reading]. MP-3's own falsifier tests one
  direction of each, a published candidate that is not a local peak and a principal boundary that fails the test, and
  would pass a computation that drops boundaries [checked: MP-2, *Statement*; MP-3 (b) to (d) and *Falsifier*; MP-5]
  (#19). MP-2's own falsifier, RESIDUAL, asks what the strength separates, not whether it is computed as defined
  [checked: MP-2, *Falsifier*]. The Essen collection is off this project's repertoire, so a value on it establishes nothing about
  the repertoire (MP-4; #9) [checked: MP-4, *Defense*]; it is published beside and decides nothing, and it is no check
  of the computation, since a disagreement with a human phrase mark cannot be told apart from a property of the method.
  The grading a reader may rest on is the one against the Bach solo pieces [reading]. In music of several
  notated voices, DCML's and RomanText's marks are the phrases of the texture, not of a voice, and do not grade a voice's
  boundaries [reading].
````

New text:

````
- (b) *Melodic-phrase boundaries.* Graded where the ground truth's phrase marks are a single notated voice's phrases: in
  single-line music.
  1. Against the Essen collection's phrase marks, held at `corpora/annot/essen-folksong-collection` [relayed: the
     queue's list], and against the DCML phrase marks of the Bach solo pieces (M-S72 (c); their labels include phrases,
     MD6-Q3-C40 [relayed]), a movement there entering only if it is written in one notated voice, each read under M-S9
     at the build: MP-3's principal boundaries of the one notated voice matched to the marks by M-S47's procedure, its
     three tolerances, precision and recall, and signed offsets (M-S47 (c) to (e)). In such a movement the onsets at
     which the voice sounds several notes at once are graded with the rest, their strengths by MP-5's rule for a chordal
     voice; the values are published over all entering movements and, beside them and never in their place, over the
     movements in which the voice sounds one note at every onset, so that what the chordal onsets do to the values is
     seen; a movement written in several notated voices is left out, counted and published, its phrase marks being the
     texture's [reading: M-S72 (c) provides for a notated voice there that sounds several notes at once, and MP-5
     publishes a strength at such onsets; how the held files write simultaneous notes is this statement's *Premise*].
  2. A principal boundary is one position, lying before its onset (MP-3). On the ground truth's side, the boundaries are
     the positions of its phrase beginnings, DCML's `}{` being one. A phrase end gives no boundary of its own: DCML's
     `}` stands at the onset of the structural ending, *"typically the cadence's ultima"*, and what lies between it and
     the next `{` belongs to the ending phrase [relayed: M-S47 (b), (g) and its *Premise*, checked there at the DCML
     reference], so in single-line music the phrase's last note can lie several notes after the `}`, and the boundary
     between the two phrases is where the next phrase begins; where a standard's phrase end does mark the phrase's last
     note and the next phrase begins at the voice's next note, the beginning gives the same boundary [reading]. How a
     corpus's marks give its phrase beginnings is read under M-S9 at the build, as for each corpus above.
  3. The piece's first phrase beginning is not counted where the ground truth marks no phrase end before it, wherever it
     stands: no phrase comes before it, so it is no boundary between two phrases, and the voice's notes before it, an
     opening upbeat among them, belong to the piece's first phrase [reading]; where it stands at the piece's start
     instant this is M-S47 (a)'s rule, which counts a position at the piece's start or end instant on neither side.
     Where a phrase end is marked before it, a `}` written earlier or the beginning itself written `}{`, a phrase comes
     before it, and it is counted as any later phrase beginning is [reading: M-S47 (b), `}` a phrase end and `}{` both].
     The last phrase, which runs to the piece's end, gives no boundary at its end [reading].
  4. Nor is a phrase beginning counted at or before the voice's first onset in the working span whose publication grades
     that position: MP-3 publishes no strength there, and every strength is formed and normalized within one working
     span [checked: MP-1; MP-2, *Statement*; MP-3 (a)]. No statement of this file makes a graded piece one working span,
     and M-S54 (e) and its *Premise* allow for pieces run as several; so which working spans a graded run supplies, and
     which publication grades a position, are declared with the measurement, as M-S54's *Premise* declares it for a
     moment [reading]. Where a working span starts, and which publication grades a position that lies in more than one,
     decide which ground-truth phrase beginnings this rule leaves out; so the declaration is one rule, stated with its
     reasons and pinned before the measurement runs, as (c)'s schema map is, and it fixes both: where each working span
     starts and ends, and, for a position that lies in more than one publication, the one publication that grades it.
     This statement prefers no placement and no publication, no ground for a preference being recorded; it fixes what
     the rule may read [reading]. In a graded run the working spans are the ones the rule places and no other: in use a
     layer needing more music requests an extension of the loaded music (`FRAMEWORK.md` C-8), and the decision to
     enlarge, the increment and the stop test belong to the requester, not to L0 or L1 (clause (v) beside S-53), so an
     extended span's end would be set by what that layer computes, which the rule may not read (below). So in a graded
     run no request to extend a working span is served, and the requests made are counted and published for each span;
     clause (v) gives the decision to the requester as against L0 and L1 and does not say whether a graded run serves a
     request, which is the measurement's to say [reading; the user's to correct].
  5. The rule reads no label of the ground truth. Of what the analysis holds or publishes, at any layer from L0's record
     up, it reads two positions only, where the record starts and where it ends (the record's own start and end, which
     clause (vi) beside S-53 of the L0/L1 specification names); it reads no note, rest, bar line or other event or mark
     of the record, and nothing a layer computes from them. So an edge of a working span is the record's start, its end,
     or a position the rule computes from those two and from constants it states, given in the record's own positions
     (clause (i) beside S-53, which says in what a span is given and draws no further line); a whole file is one such
     placement. The rule is stated for every graded file alike and names no file: a list of spans made file by file is
     made by someone who has read the file's notes [reading]. A rule that read what the analysis computes would make the
     set of ground-truth beginnings graded depend on that output, a measurement filtered through an algorithmic
     analysis, which convention 1's first clause does not admit as ground-truth agreement (M-S1, *Defense*); a rule that
     read an event or mark of the record would leave out the beginnings that lie where such events fall, and the silence
     before an onset, a fact of that kind, is one of the three quantities MP-1 reads [reading].
  6. A file enters only if it writes at least one phrase beginning counted under these rules, as M-S47 (c) enters a file
     in the values of beginnings; the files left out are counted and published (convention 5), and so are the phrase
     beginnings left out by the first-beginning rule and by the working-span rule above, each rule's apart, a beginning
     that both leave out counted under the first-beginning rule only, and the phrase ends, other than the last, after
     which no phrase beginning comes before the next phrase end [reading].
  7. Each boundary of the analysis is matched to at most one boundary of the ground truth by M-S47's procedure, its
     distance measured from the boundary's onset to the ground-truth boundary's position; the values are a boundary
     precision and recall [reading].
  8. Before any value of them carries load, the boundaries' computation is checked as reading 1 of §C6.13 checks a
     definition, on hand-worked cases whose answer the definitions fix: the strength at each onset, computed by hand
     from L1's published quantities by MP-2's formula with its declared values and edge rule and by MP-5's rule for a
     chordal voice, against the published strength; and the selection against the whole sets MP-3 (b) to (d) define:
     every local peak, and nothing else, published as a candidate, and every candidate that passes the picker's test at
     the declared *k*, and no other, published as a principal boundary, the other candidates as rivals. Where a test
     lacks a term, or MP-3 does not fix one, MP-3 fixes no answer. For the local-peak test that is the voice's first
     onset with a strength in the working span, which has no strength before it, and its last onset there, which has
     none after it; MP-2's edge rule fixes the strength at those onsets, not this test [checked: MP-1; MP-2,
     *Statement*; MP-3 (b)]. For the picker's test it is every strength at which the voice has fewer than two earlier
     strengths; at every other strength MP-3 (c) fixes the threshold's form but not which earlier strengths it reads
     (below).
  9. MP-3 (c), as amended by the ruling of 2026-12-14, 13:29 in the wording adopted at 13:46, fixes Simple Picker's
     threshold as the first author's own code computes it: *s_n > k · σ + μ_w*, *μ_w* the mean of the voice's earlier
     strengths weighted 1 to *m* from the earliest to the latest, *σ* their unweighted sample standard deviation, *k* =
     0.5 as a provisional value; the threshold has no value where the voice has fewer than two earlier strengths, and
     MP-3 (c) says that it fixes no outcome there, nor how far back the earlier strengths reach [checked: the edit list
     `records/cowork/edit_lists/edit_list_axis_mp3_picker_threshold_2026_12_14.md` (blob `0465f1af89…`), Edit 2, and the
     rulings log's entries of 13:29 and 13:46]. The amendment is ruled and not yet entered in the axis specification,
     whose MP-3 (c) at blob `81b9b90e6c…` still names *"k weighted standard deviations above the weighted mean"*
     [checked: the axis specification at that blob, MP-3 (c), its lines 565 to 567]; this statement reads MP-3 (c) as
     amended [reading]. Which strengths have fewer than two earlier strengths depends on how far back the earlier
     strengths reach, which MP-3 does not fix, strengths being normalized over the working span (MP-2) [checked: MP-2,
     *Statement*; Edit 2's new text].
  10. What an implementation does where MP-3 fixes no answer (the outcome of the local-peak test at those two onsets,
      the picker's outcome where the voice has fewer than two earlier strengths, and how far back the earlier strengths
      reach) is the implementation's rule until MP-3 decides it, and its outcomes enter the values. So for a graded run
      that rule is declared and pinned before the measurement runs, as the working spans are, published with the values
      and not changed after they are seen [reading]. In the check on hand-worked cases the expected answer is MP-3's
      where MP-3 fixes one, and the pinned rule's where it fixes none, the picker's expected answer at a strength with
      two or more earlier strengths being MP-3 (c)'s form over the earlier strengths that the pinned rule reaches; where
      the pinned rule supplies the answer, the check shows that the implementation computes its declared rule, not that
      the rule is MP-3's [reading]. The analysis's candidates at the two onsets where the local-peak test has no answer,
      and at the strengths where the picker's threshold has no value, are counted and published; every principal
      boundary and every rival rests on the pinned rule through how far back the earlier strengths reach, and each value
      of (b) is published as resting on it [reading].
  11. MP-3's own falsifier tests one direction of each, a published candidate that is not a local peak and a principal
      boundary that fails the test, and would pass a computation that drops boundaries [checked: MP-2, *Statement*; MP-3
      (b) to (d) and *Falsifier*; MP-5] (#19). MP-2's own falsifier, RESIDUAL, asks what the strength separates, not
      whether it is computed as defined [checked: MP-2, *Falsifier*].
  12. The Essen collection is off this project's repertoire, so a value on it establishes nothing about the repertoire
      (MP-4; #9) [checked: MP-4, *Defense*]; it is published beside and decides nothing, and it is no check of the
      computation, since a disagreement with a human phrase mark cannot be told apart from a property of the method. The
      grading a reader may rest on is the one against the Bach solo pieces [reading]. In music of several notated
      voices, DCML's and RomanText's marks are the phrases of the texture, not of a voice, and do not grade a voice's
      boundaries [reading].
````

### Edit 22 — W7, M-S74 (c): the authors' check run at the build (the ruling of 15:28, wording adopted 15:51)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  the 29 are graded in no value
  here, counted and published, and an instance of the analysis paired with one of them counts in precision neither way
  (below). An annotated
````

New text:

````
  the 29 are graded in no value
  here, counted and published, and an instance of the analysis paired with one of them counts in precision neither way
  (below). At the build, before (c) is first measured, the authors' check (their notebook and
  `classify.jl`) is run on the held clone at the pin as a check of the identification (#19): if the entries it keeps
  differ from the 244, the difference is a STOP put to the user before any value is used (#13), and if it cannot be
  run, the identification stands with its bounds (the ruling of 2026-12-14, 15:28). An annotated
````

### Edit 23 — W9, M-S74 (c): precision without the fifteen files published beside, its marker settled (the ruling of 15:33, wording adopted 15:51)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  A file whose entries are all not admitted is still a file the annotation holds, so its movement enters precision for
  that schema; fifteen files at the pin are such [checked: the identification's output, every entry of each of those
  files identified] [reading; the user's to correct]. For the same reason, an entry §C6.13 does not admit being no evidence about the instance at its place, both
````

New text:

````
  A file whose entries are all not admitted is still a file the annotation holds, so its movement enters precision for
  that schema; fifteen files at the pin are such [checked: the identification's output, every entry of each of those
  files identified] [settled by the user, the rulings log, 2026-12-14, 15:33]. Precision formed without those fifteen
  files is published beside the precision formed with them, never in its place, as (b) publishes its values over the
  movements in which the voice sounds one note at every onset beside those over all entering movements (the same
  ruling). For the same reason, an entry §C6.13 does not admit being no evidence about the instance at its place, both
````

### Edit 24 — M-S74's status: ratified (the rulings log, 2026-12-14, 15:35; staleness fix)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- *Status.* Derived; checked by nine fresh readers in turn and corrected (§C6.18); (b), (c), the *Source class* and
  the *Falsifier* rewritten to the rulings of 2026-12-14, 13:29 and 13:46, checked by the one last reader the ruling of
  13:22 orders and corrected (§C6.18); not ratified.
````

New text:

````
- *Status.* Derived; checked by nine fresh readers in turn and corrected (§C6.18); (b), (c), the *Source class* and the
  *Falsifier* rewritten to the rulings of 2026-12-14, 13:29 and 13:46, checked by the one last reader the ruling of
  13:22 orders and corrected (§C6.18); ratified (the rulings log, 2026-12-14, 15:35), with (c) as settled by the rulings
  of 15:28 and 15:33 in the wordings adopted at 15:51; (b) split into numbered items, words unchanged (15:57).
````

### Edit 25 — W10, M-S74's *Falsifier* (the ruling of 15:33, wording adopted 15:51)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  melodic-phrase boundary graded against the phrase marks of a texture of several voices; the schema map written after
  the values are seen; a precision formed over movements without a file; a value of (d)'s facts published as agreement;
````

New text:

````
  melodic-phrase boundary graded against the phrase marks of a texture of several voices; the schema map written after
  the values are seen; a precision formed over movements without a file; a precision formed without the fifteen files
  whose entries are all not admitted published in place of the precision formed with them, or not published beside it;
  a value of (d)'s facts published as agreement;
````

### Edit 26 — W8, M-S74's *Falsifier* (the ruling of 15:28, wording adopted 15:51)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  used before the strengths and the selection are checked on hand-worked cases; the rivals of SP-4 pooled with the
  instances under L2's principal reading; a value of (c) published without M-S10's bound, or without §C6.13's bound on
````

New text:

````
  used before the strengths and the selection are checked on hand-worked cases; the rivals of SP-4 pooled with the
  instances under L2's principal reading; a value of (c) used before the authors' check has been run on the clone at
  the pin, where it can be run, or after the entries it keeps are found to differ from the 244 and before the user has
  ruled on the difference; a value of (c) published without M-S10's bound, or without §C6.13's bound on
````

### Edit 27 — W5, §C6.15: OQ-M32 settled (the ruling of 15:26, wording adopted 15:51)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- **OQ-M32 (M-S70 (c)).** Whether the grading half of the interim ruling on OQ-L2-13 is widened to the classes of the
  two lists of listed departures, as it was widened to RomanText's `Pedal:` lines (M-S44 (f)), so that class agreement
  can be formed; it grades L2's assignment of chord tones and elaborations against a class written outside any chord
  label. The user's to rule. Needed before class agreement is formed; the recall per class does not need it.
````

New text:

````
- **OQ-M32 (M-S70 (c)). Settled.** Whether the grading half of the interim ruling on OQ-L2-13 is widened to the
  classes of the two lists of listed departures, as it was widened to RomanText's `Pedal:` lines (M-S44 (f)), so that
  class agreement can be formed; it grades L2's assignment of chord tones and elaborations against a class written
  outside any chord label. Ruled "A" (the rulings log, 2026-12-14, 15:26): the grading half is widened to those
  classes, its rule for the fit unchanged and OQ-L2-13 open; class agreement is formed as M-S70 (c) states, and a
  sentence recording the widening stands beneath OQ-L2-13 in the L2 specification.
````

### Edit 28 — §C6.18, its close: the surface ruled (the rulings log, 2026-12-14, 15:35; staleness fix)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
specifications define it; MP-3's amendment is the rulings', entered by its edit list. The passages that cite or
restate what was changed were checked before landing (the answers file, *The self-check of the ruling of 21:23*).
````

New text:

````
specifications define it; MP-3's amendment is the rulings', entered by its edit list. The passages that cite or
restate what was changed were checked before landing (the answers file, *The self-check of the ruling of 21:23*).
*The surface was ruled 2026-12-14, 15:35 (`records/cowork/rulings/cowork_rulings_log.md`): the portion ratified, as
settled by the rulings of 15:26, 15:28 and 15:33, this section and the readers' records standing as the record of the
checking, not ruled on; the ruling entered, with the wordings adopted at 15:51, by the edit list
`records/cowork/edit_lists/edit_list_measurement_design_chapter6_portion3_2026_12_14.md`.*
````

### Edit 29 — W6, the L2 specification beneath OQ-L2-13: the interim's grading half widened to the two lists' classes (the ruling of 15:26, wording adopted 15:51)

**File:** `cowork_derived_specification_l2_2026_10_10.md`

Current text:

````
  *Widened (the rulings log, `records/cowork/rulings/cowork_rulings_log.md`, 2026-12-11, 17:39):* on 2026-12-11,
  17:39 the user widened the interim's grading half to RomanText `Pedal:` lines (M-S44 (f) of the measurement-design
  specification, `cowork_derived_specification_measurement_design_2026_12_09.md`), its rule for the fit unchanged.
````

New text:

````
  *Widened (the rulings log, `records/cowork/rulings/cowork_rulings_log.md`, 2026-12-11, 17:39):* on 2026-12-11,
  17:39 the user widened the interim's grading half to RomanText `Pedal:` lines (M-S44 (f) of the measurement-design
  specification, `cowork_derived_specification_measurement_design_2026_12_09.md`), its rule for the fit unchanged.
  *Widened (the rulings log, `records/cowork/rulings/cowork_rulings_log.md`, 2026-12-14, 15:26):* on 2026-12-14,
  15:26 the user widened the interim's grading half to the classes in which Dahn's list and Fitsioris and Conklin's
  list place their instances of consecutives in Bach's chorales (M-S70 (b) and (c) and OQ-M32 of the
  measurement-design specification, `cowork_derived_specification_measurement_design_2026_12_09.md`), its rule for the
  fit unchanged.
````
