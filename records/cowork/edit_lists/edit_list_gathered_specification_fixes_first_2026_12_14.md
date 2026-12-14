# Edit list — gathered specification fixes of 2026-12-14, first list: M-S62 (e)'s line citation, §C6.13's split paragraphs re-wrapped, a bare *part* in the L2 banner

> **STATUS: WRITTEN and CHECKED 2026-12-14** by the Cowork session started 16:58 on `records/cowork/progress.md`
> ("Next", item 1), model `claude-opus-5-5`. **Checked by tool** by the writing session: every current text was cut by
> script, as whole lines, from the files at the H4 start blobs (staged copies, their blobs confirmed equal on the
> device by `git hash-object` and at the current commit by `git rev-parse`); Edits 1 and 3 were formed by script as one
> substitution each inside their line; Edit 2's new text was formed by a script that re-wraps each paragraph to 120
> characters, never breaking inside a code span and checking that no line starts with a list, heading, quotation or
> table marker; the established applier, `tools/audit/stretch_verify/apply_edit_list.py` (blob `03821fa3e2…`, equal on
> disk and at the current commit), run on copies of the two files outside the repository, found each current text once
> and gave H5 and H4's expected blobs; the comparison script of the dispatch (`prove_split.py`, the script of the
> voice-leading portion's dispatch byte for byte) found Edit 2's new text equal to its current text once line breaks
> are removed. **Not given to a fresh reader**, and why [reading]: Edit 2 changes no word, proved by script; Edit 1
> changes one number, set by the line it points to (checked, §1 item 1); Edit 3 changes one word to the replacement
> the convention itself names. **Not yet given to a run.** It runs under
> `records/cc/instructions/cc_instruction_gathered_specification_fixes_first_run_2026_12_14.md`, after the MP-3 list.
>
> **Labels.** **[checked]** read or run at the object by this session; **[relayed]** taken from a record not re-read at
> its home; **[reading]** this session's inference, the user's to correct.

## 0. The run's header (route C: H1, H3, H4, a short H5, H7, H8)

- **H1. What this list carries out.** No ruling of its own; three documentation fixes owed to the next gathered
  specification-edit run (`records/cowork/progress.md`, *State*, as landed in commit `8838d640f0`): Edit 1, a staleness
  fix (the user's rule of 2026-09-22; the standing file §1 item 19): M-S62 (e) cites *"line 121"* for this file's
  paragraph before §0 on candidate parallel methods, which stands at line 113 [checked: the file at the start blob];
  Edit 2, finding (a) of `records/cc/reports/cc_report_chapter6_portion3_application_2026_12_14.md` §6: the split ruled
  2026-12-14, 15:57 (the rulings log) left short lines in mid-sentence in §C6.13's nine new paragraphs, so those
  paragraphs are re-wrapped, words unchanged, as that ruling's own split was; Edit 3, the standing file §4 Owed item 11
  (A): the bare *part* in the sense *portion* that an earlier edit put into the L2 file's banner (line 16), made
  *portion*, the word `docs/rules/conventions.md` names for that sense (its lines 74 to 75) [checked].
  **What the list does to the algorithm:** nothing. Edit 2 changes no word; Edits 1 and 3 each change one word of
  documentation; no statement of the analysis's algorithm or of the measurement is touched; no code. The method
  currently decided is the one the standing file's section 3 states (with MP-3 as the MP-3 list, run first by the same
  dispatch, enters it).
- **H3. The three session-start values (ruling 2 of 2026-11-27)** [checked: read on the device by this session with
  `stat`, 2026-12-14, about 17:00]:
  - `STATUS.md`: 12,041 bytes, modification time 1795856653 (seconds);
  - `DECISIONS.md`: 122,453 bytes, modification time 1796750283 (seconds);
  - `tools/audit/nongating_apparatus_rows.json`: 178,409 bytes, modification time 1796597307 (seconds).
- **H4. The files the edits change, with their blobs at the start and their expected blobs after the edits** [checked
  by tool: the start blobs by `git hash-object` on the device and `git rev-parse` at the current commit
  `cc777dede6…`; the expected blobs from the applier's run on copies]:
  - `cowork_derived_specification_measurement_design_2026_12_09.md` (Edits 1 and 2): at the start
    `66abc12865c53259d8a590fa5cdd00b70418796a` (850,895 bytes, 8,181 line feeds); after the edits
    `16d20a6b0129c49620f11c695a0879f3fb85f71a` (850,895 bytes, 8,177 line feeds).
  - `cowork_derived_specification_l2_2026_10_10.md` (Edit 3): at the start `c80bbd25c4cabccaa2d0710ed7f1d3c3a642384d`
    (260,259 bytes, 2,777 line feeds); after the edits `dc40e5cf7e312939f944d45737db2c7c89928507` (260,262 bytes, 2,777
    line feeds).
  - No other file. The applier's report must show exactly these two files changed.
- **H5. The applier's expected output:** exit 0; outcome `applied`; checks C1 to C4 all `true`; 3 edits, every current
  text found once in its turn (occurrence count 1), at lines 5760, 6862 and 16; `combined` empty [checked by tool: the
  run on copies named in the banner].
- **H7. The application commit's subject:** `spec: gathered fixes of 2026-12-14, first list: M-S62 (e)'s line citation
  brought up to date, the nine paragraphs of §C6.13's split re-wrapped with words unchanged, a bare part in the L2
  banner made portion`.
- **H8. One-off acts:** YES, two, both in the dispatch and neither part of this list: the comparison script proves
  Edit 2 changes no word; and, after this list is applied, the move of the eleven sections that record the checking
  out of the measurement-design specification (the rulings log, 2026-12-14, 16:56), by
  `records/cowork/edit_lists/move_checking_records_out_of_measurement_design_2026_12_14.py`, starting from this list's
  expected blob for that file.

## 1. How the edits were made, and what this side chose — declared

1. **Edit 1's number** [checked: the start blob, by a script printing line numbers, then read with the Read tool]: the
   paragraph M-S62 (e) means, *"A candidate parallel method listed in `FRAMEWORK.md` §8.7 is not admitted; admitting
   one is a separate ruling that changes the algorithm."*, is the paragraph between the banner's rule and §0, at line
   113. No edit of this list or of the move stands before line 113, so the number holds after the run.
2. **Edit 2's span:** lines 6862 to 6995 of the start blob, the nine paragraphs the ruling of 15:57 split off, from
   *"Two of these records were made with a program's help."* to the paragraph ending *"chapter [reading]."*. The
   paragraph before them (*"What the portion does not do"*) is untouched. Each paragraph is joined and re-filled
   greedily to 120 characters; a code span is never broken, so the line holding the archive's path stays longer than
   120. The report named two short lines; a search of the file for a line ending in *"authors'"* or a line starting
   with *"check"* finds one place, lines 6952 to 6953 [checked], so the report's two descriptions are read as one place [reading]. Other short
   lines in §C6.13 outside these nine paragraphs, and in §C6.14 (lines 7132, 7187, 7204, 7562, 7589, 7611 among those
   a script lists), are not judged here: they may be the file's ordinary wrapping, and are left as they stand.
3. **Edit 3's scope:** the bare *part* on line 16 only, as the finding names. The same bare *part* on line 20 is older
   text and stays with OI-229 (the reserved-word cleanup), as the finding says.
4. **Not in this list, and where each goes** (`records/cowork/progress.md`, *Next*): every other item owed to the
   gathered run needs new words or a judgment, so a second list takes them: the standing file's Owed item 4; Owed item
   11 (B), whose scope is wider than its finding (a pattern search finds British spellings on at least 51 lines of the
   L2 file, not ten [checked: a script over the start blob]); *log score*'s introduction; *figure* in M-S59 (c) and
   M-S33 (c), a use the progress file at commit `474b2bc358` sent, with every such use, to OI-229 (a script finds the
   word on 302 lines of the measurement-design file, in both senses [reading]); F1 of the chapter-5 run with
   M-S49 (e)'s two line citations into the L3 file; and the items that same file carried *"to the next
   gathered list"* and that its later versions dropped without saying where they went (M-S48 (a)'s ambiguous clause;
   *1̂* against *^1*; the missing *Defense* line beside L3-S17's DCML entry; *side A*/*side B* undefined; *block*; the
   L2 terms table's wording of an applied chord's degree).
5. **The chapter-6 report's §9 finding, discarded under #10** [reading; the user's to correct]: two passages read as
   if M-S64 (b)'s choice were open. The one in §C6.1's account of the portion's dependencies (line 5581, *"all of which
   this portion's ratification decides"*) says what the ratification was to decide, and M-S64 (b) itself states the
   way ruled, so no one building from the file is misled; the one in §C6.6 (lines 6057 to 6058) is part of the record
   of the checking, which stands as history and moves out with the move. Neither bears on what is built or on
   comparing code with the file. Recorded here and in the progress file; no row, no gate.
6. **The two findings on `tools/audit/gen_retirement_caller_check.py --check`** (a standing `KeyError`; the drive
   letter's case varying in its error text) are tool fixes, not specification edits: they go to the standing file's
   Owed list, for the next Claude Code run that edits a tool, beside Owed item 14.

## 2. The edits

### Edit 1 — M-S62 (e): the line it cites for this file's paragraph on candidate parallel methods brought up to date (documentation only, a staleness fix)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  and admitting one is a separate ruling (this file's paragraph before §0 on candidate parallel methods, line 121
````

New text:

````
  and admitting one is a separate ruling (this file's paragraph before §0 on candidate parallel methods, line 113
````

### Edit 2 — §C6.13, the nine paragraphs the split of 2026-12-14, 15:57 made: lines re-wrapped to 120 characters, words unchanged (documentation only)

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
Two of these records were made with a program's help.
Fitsioris and Conklin's list is the authors' judgment over the cases a query of theirs found in MIDI files, *"the
filtered results"* [checked: `q1-fitsioris-conklin-parallel-fifths.pdf`, pp. 2 and 3]; the DCML schema annotations of
the dataset Neuwirth, Finkensiep and Rohrmeier describe, the 54 movements of Mozart's piano sonatas with 244 annotated
instances, were made in an app for annotating schemata that let the annotators take a schema matcher's computed
instances into account or modify them, the matcher also proposing instances the annotators had missed (MD6-Q5-C32)
[checked: `q5-neuwirth-2023-musical-schemata.pdf`, PDF pp. 11 and 12, printed 157 and 158]. The chapter's note 24 says that the
dataset is kept in a GitHub repository and refers the reader to Finkensiep and others, *"Voice-Leading Schema
Recognition"* [checked: PDF p. 11, printed p. 157, note 24]. That paper describes the same dataset (the 54 movements,
244 annotated instances), says that the complete dataset is on GitHub at `https://github.com/DCMLab/schema_annotation_data`,
and names its two annotators, the paper's third author, Markus Neuwirth, and Adrian Nagel, who marked each instance by
selecting its notes in the score in a web app made for the annotation [checked:
`q5-finkensiep-2020-ismir-schema-recognition.pdf`, PDF pp. 1 to 3: the author line, §3, §3.2.1 and note 2]. That
address is the held clone's origin [checked: `git remote -v` in the clone]. So the held clone is the dataset's
repository, at commit `76f810a1a5…` of 2022-07-19, later than the paper of 2020 [checked: `git log` in the clone].

Its entries at the pin are more than the paper counts. The pin's 865 annotation files hold 273 instance entries, each in
the folder of a two-voice variant, where the paper's Table 1 counts 244 in 20 subtypes: in eleven of those subtypes the
pin holds as many entries as Table 1 counts, in the other nine it holds more, 29 more in all, and the five variant
folders Table 1 does not list hold no entry [checked: a script over the clone's objects at the pin that reads every
annotation file with `git show`, its counts per folder equal to those of Academia's census output; the paper, PDF p. 2,
Table 1, a count printed in parentheses read as the `.min` subtype's, the twenty counts so read summing to 244]. Each of
the 865 files holds the fields `instances`, `piece` and `schema` and no other [checked: the same script]. Every `piece`
value is the letter K and two numbers joined by a hyphen; every `schema` value is a variant's name, words and a number
joined by points; and every value inside the instance lists, nested as a list of stages each holding a list, is the
word *note* followed by a number, five stages holding none; so no file names an annotator or a date [checked: a script
over the same objects that tested every value in the 865 files against those patterns, each `schema` value equal to
the name of the folder that holds its file, in the sitting answering the ninth reader; the form of every value was read
by the sitting answering the eighth]. The clone holds that one commit only, a merge made under the name of the paper's first
author [checked: `git rev-list --count` and `git log` in the clone; `.git/shallow` is present]. The repository's
history as cloned on 2026-12-14, the 296 commits reachable from its refs, fetched in a Cowork session's cloud workspace
and not held by the project, has no commit whose counts equal Table 1's in all twenty subtypes and none holding 244
entries [relayed: `records/cowork/measurement_design_ch6/ch6_portion3_lookups_picker_and_schema_history_2026_12_14.md`
(blob `fb185605dc…`) §2, checked there at the census output it names]; §C6.17's question (4) asks whether the outgoing
design's count of the schema instances at the pin reproduces on the held clone, and what its count *"at the paper
snapshot"* refers to, given that census [reading].

Each entry of Fitsioris and Conklin's list is a
person's judgment by the authors' account, so that record is admitted under M-S1. For the schema annotations, the
dataset's publication names the analysts of the entries it counts, so those entries are a published human annotation
that meets M-S9 (a) through its corpus's publication; the publication does not reach an entry the pin holds beyond
them, and the annotation files name no analyst. The publication lists no entry: it gives a count for each subtype and
says that the complete dataset is on GitHub [checked: the paper, PDF pp. 2 and 3, Table 1 and §3.2]. So a count at the
pin equal to Table 1's does not by itself show that the pin's entries in that subtype are the ones the paper counts,
equal counts not showing the same entries [reading].

Which entries the paper counts is read from the authors' own code
and the warnings of its saved run, under the ruling of 2026-12-14, 13:29 (the rulings log, Decision 3, C). By that
code the run's 244 positives are the annotated entries that pass the authors' check against each schema's prototype in
their lexicon, an entry whose notes cannot be resolved against the prototype being removed [relayed: the look-up record
above, §2, checked there at the authors' `classify.jl` and their notebook, both among Academia's sources for its fifth
question]; that the paper's 244 are the same entries is read, not shown (below). The notebook's saved
run prints thirty warnings of that check, each naming a variant, a piece, the stage that failed and that stage's notes
by note ID [relayed: the look-up record, §3, checked there at the notebook's saved outputs]. The script
`records/cowork/measurement_design_ch6/schema_pin_check_rejections.py` (blob `23d7be1271…`) takes, for each warning,
the pin's entries of that variant in that piece whose notes at that stage are those note IDs, as a set; its output
beside it, `schema_pin_check_rejections_output_2026_12_14.txt` (blob `ee78ff6994…`), identifies 29 entries, one for
each of 29 warnings (`indugio.2`'s five by their empty fourth stage, as many entries as warnings in each of its two
pieces), and finds no entry at the pin for the thirtieth (`fonte.2` in K309-3, its third stage naming `note3227`, a
note the pin's note list of K309-3 holds but no stage of the pin's `fonte.2` entries there selects). So the run's state
of the annotations held a `fonte.2` entry in K309-3 that the pin does not hold, and that state was not the pin's
[checked: the output, its line 35]. The pin less the 29 identified entries holds 244 entries, as many as Table 1
counts in each of the twenty subtypes [checked: that output; Table 1 read at the paper, PDF p. 2, equal subtype by
subtype to the counts the notebook's schema list carries as comments, which the script reads, a count printed in
parentheses read as the `.min` subtype's].

The identification is read as not having failed in the sense of the ruling
of 13:29: 29 of the thirty warnings name one pin entry each, the thirtieth names an entry the pin does not hold, and
the kept counts equal Table 1's in all twenty subtypes; so the fallback to all 273 entries is not used, and the
authors' code is run on the clone at the pin at the build as a check of the identification, as M-S74 (c) states
[settled by the user, the rulings log, 2026-12-14, 15:28]. Those 244 entries are read as the entries the
publication counts [reading; the user's to correct], and so are admitted under M-S9 (a) through the publication; they
are the ones M-S74 (c) grades (the ruling of 13:29). The 29 are the entries *not admitted*. That reading has bounds,
published beside every value of M-S74 (c) with M-S10's: the authors' check was not run at the pin, the entries being
identified from the warnings of a saved run whose state of the annotations is not recorded beyond what the thirtieth
warning shows, and which is not shown to be the paper's own run (it prints 191,002 negatives where the paper prints
190,994) [relayed: the look-up record, §3]; the note IDs are read as naming the same notes at the run's state and at
the pin: of the 29 notes the thirty warnings print (the five warnings of `indugio.2` printing none, the unidentified
warning's `note3227` among them), 17 are equal to the pin's note lists in ID, pitch, onset and offset and 12 in ID,
pitch and duration with the onset shifted [checked: the script's output] [reading: a repeat unfolded differently could
shift the onsets; not established]; one warning names no entry at the pin; and the equal counts do not show that the
244 are the paper's entries, equal counts not showing the same entries [reading]. The annotation and note-list files
the script read are those of Academia's archive
`q5-schema_annotation_data-76f810a-annotations-notelists-lexicon.tar.gz` (blob `9b9d9372f7…`) in `C:\s\ms-antigravity\academia chats 2026 12 13\Stock-pattern evaluation - voice-leading schemata and sequences in scores\ch6-q5\sources\`,
whose 865 annotation files and 54 note-list files equal the held
clone's at the pin, file by file in their parsed content [checked: a script on the device over the archive and the
clone's objects at the pin read with `git show`, 2026-12-14, the session started 13:55]. The identification, with the
script and the objects it reads, is declared and pinned before the measurement runs (#16).

An entry not admitted is still a place where the annotation marks an instance, one identified with an entry whose notes
failed the authors'
check in their saved run, and, like a movement without a file, it is no evidence that the analysis's instance there is false: so M-S74 (c)'s
matchings are run over the admitted and the not-admitted entries together and its values count the admitted entries
alone; an instance of the analysis that the matching pairs with an entry not admitted counts in precision neither as
matched nor as unmatched, and those instances and the entries not admitted are counted and published (M-S74 (c);
convention 5) [reading; the user's to correct].

The held clone's own documentation is instructions to annotators, not a
record of how each entry was made: it tells them to annotate in the schema annotation app following the annotation
manual, lists precomputed suggestions among their input files, and has them commit the files the app gives them
[checked: the clone's `doc/Annotation.md` and `doc/Internal.md`, read at commit `76f810a1a5…` with `git show`].

The two are bounded differently. Fitsioris and Conklin's list holds only what their query found,
so a recall against it is a recall over the query's reach, published as such with that bound beside M-S10's, never as a
recall over every instance in the music [reading: M-S1's last sentence, on a count bounded by an algorithm, read for a
list a program bounded; the user's to correct]. The schema annotations are not limited to a matcher's candidates, by
the 2020 paper's account of how an instance was marked: the app let the annotators select individual notes from the
score to mark an instance, and the dataset's false instances are the computed candidates that do not appear in the
annotations [checked: `q5-finkensiep-2020-ismir-schema-recognition.pdf`, PDF p. 3, §3.2 and §3.2.1]. That paper says
the candidates were computed *"for the classifier"*, and its §3.2 to §3.2.2 do not say whether the annotators saw them
[checked: the same, §3.2.2]; the chapter says the app interacts with the matcher so that computed instances can be
taken into account or modified in the annotation (above). The two accounts are not reconciled here, and neither, on
the pages read, says that annotation was limited to the candidates [reading]. The manual in the clone at its pin advises the annotator to
analyze a piece on the printed score first, and tells them to select the notes of a schema's prototype or of one of
its variants [checked: the clone's `manual/manual.tex` at its pin, lines 107 to 111 of the copy written out beside the
findings]; like the clone's documentation it is instructions to annotators and is cited as that, not as a record of
how the entries were made, and it is not shown to be the same text as the manual of 2019 that M-S74 (c) cites. What is
established is that the matcher shaped the dataset, its app
letting computed instances be taken into account or modified (the chapter above), and that the held record's
instructions list precomputed suggestions among the annotators' input files; so the held record is not shown to be
independent of a schema matcher, and every value against the schema annotations, precision and recall alike, is
published with that bound beside M-S10's: the record is not shown to be independent of an algorithm, and how far the matcher's
proposals steered which instances were annotated is not measured [reading: convention 1's first clause, read for a
record an algorithm shaped; the user's to correct].

It forms values that chapters 1 to 5 do not define: M-S70 (c)'s
recall of listed departures and class agreement, M-S71 (e)'s values over the duration where the two versions'
principal readings differ, M-S72 (b)'s values over the chordal-voice duration and over the duration of differing
stream links, M-S72 (d)'s link precision and recall and note-assignment values, M-S73 (d)'s value per textural element
with its two trivial baselines, and M-S74 (b)'s boundary values and (c)'s instance and stage values, the last two
formed with M-S47's matching procedure and tolerances; so, like the
two earlier portions, it does more than assign (the departure §C6.1 names, item 3 of the granularity surface), and its
ratification would ratify these terms and values with it. No value depends on an unratified statement of an earlier
chapter [reading].
````

New text:

````
Two of these records were made with a program's help. Fitsioris and Conklin's list is the authors' judgment over the
cases a query of theirs found in MIDI files, *"the filtered results"* [checked:
`q1-fitsioris-conklin-parallel-fifths.pdf`, pp. 2 and 3]; the DCML schema annotations of the dataset Neuwirth,
Finkensiep and Rohrmeier describe, the 54 movements of Mozart's piano sonatas with 244 annotated instances, were made in
an app for annotating schemata that let the annotators take a schema matcher's computed instances into account or modify
them, the matcher also proposing instances the annotators had missed (MD6-Q5-C32) [checked:
`q5-neuwirth-2023-musical-schemata.pdf`, PDF pp. 11 and 12, printed 157 and 158]. The chapter's note 24 says that the
dataset is kept in a GitHub repository and refers the reader to Finkensiep and others, *"Voice-Leading Schema
Recognition"* [checked: PDF p. 11, printed p. 157, note 24]. That paper describes the same dataset (the 54 movements,
244 annotated instances), says that the complete dataset is on GitHub at
`https://github.com/DCMLab/schema_annotation_data`, and names its two annotators, the paper's third author, Markus
Neuwirth, and Adrian Nagel, who marked each instance by selecting its notes in the score in a web app made for the
annotation [checked: `q5-finkensiep-2020-ismir-schema-recognition.pdf`, PDF pp. 1 to 3: the author line, §3, §3.2.1 and
note 2]. That address is the held clone's origin [checked: `git remote -v` in the clone]. So the held clone is the
dataset's repository, at commit `76f810a1a5…` of 2022-07-19, later than the paper of 2020 [checked: `git log` in the
clone].

Its entries at the pin are more than the paper counts. The pin's 865 annotation files hold 273 instance entries, each in
the folder of a two-voice variant, where the paper's Table 1 counts 244 in 20 subtypes: in eleven of those subtypes the
pin holds as many entries as Table 1 counts, in the other nine it holds more, 29 more in all, and the five variant
folders Table 1 does not list hold no entry [checked: a script over the clone's objects at the pin that reads every
annotation file with `git show`, its counts per folder equal to those of Academia's census output; the paper, PDF p. 2,
Table 1, a count printed in parentheses read as the `.min` subtype's, the twenty counts so read summing to 244]. Each of
the 865 files holds the fields `instances`, `piece` and `schema` and no other [checked: the same script]. Every `piece`
value is the letter K and two numbers joined by a hyphen; every `schema` value is a variant's name, words and a number
joined by points; and every value inside the instance lists, nested as a list of stages each holding a list, is the word
*note* followed by a number, five stages holding none; so no file names an annotator or a date [checked: a script over
the same objects that tested every value in the 865 files against those patterns, each `schema` value equal to the name
of the folder that holds its file, in the sitting answering the ninth reader; the form of every value was read by the
sitting answering the eighth]. The clone holds that one commit only, a merge made under the name of the paper's first
author [checked: `git rev-list --count` and `git log` in the clone; `.git/shallow` is present]. The repository's history
as cloned on 2026-12-14, the 296 commits reachable from its refs, fetched in a Cowork session's cloud workspace and not
held by the project, has no commit whose counts equal Table 1's in all twenty subtypes and none holding 244 entries
[relayed: `records/cowork/measurement_design_ch6/ch6_portion3_lookups_picker_and_schema_history_2026_12_14.md` (blob
`fb185605dc…`) §2, checked there at the census output it names]; §C6.17's question (4) asks whether the outgoing
design's count of the schema instances at the pin reproduces on the held clone, and what its count *"at the paper
snapshot"* refers to, given that census [reading].

Each entry of Fitsioris and Conklin's list is a person's judgment by the authors' account, so that record is admitted
under M-S1. For the schema annotations, the dataset's publication names the analysts of the entries it counts, so those
entries are a published human annotation that meets M-S9 (a) through its corpus's publication; the publication does not
reach an entry the pin holds beyond them, and the annotation files name no analyst. The publication lists no entry: it
gives a count for each subtype and says that the complete dataset is on GitHub [checked: the paper, PDF pp. 2 and 3,
Table 1 and §3.2]. So a count at the pin equal to Table 1's does not by itself show that the pin's entries in that
subtype are the ones the paper counts, equal counts not showing the same entries [reading].

Which entries the paper counts is read from the authors' own code and the warnings of its saved run, under the ruling of
2026-12-14, 13:29 (the rulings log, Decision 3, C). By that code the run's 244 positives are the annotated entries that
pass the authors' check against each schema's prototype in their lexicon, an entry whose notes cannot be resolved
against the prototype being removed [relayed: the look-up record above, §2, checked there at the authors' `classify.jl`
and their notebook, both among Academia's sources for its fifth question]; that the paper's 244 are the same entries is
read, not shown (below). The notebook's saved run prints thirty warnings of that check, each naming a variant, a piece,
the stage that failed and that stage's notes by note ID [relayed: the look-up record, §3, checked there at the
notebook's saved outputs]. The script `records/cowork/measurement_design_ch6/schema_pin_check_rejections.py` (blob
`23d7be1271…`) takes, for each warning, the pin's entries of that variant in that piece whose notes at that stage are
those note IDs, as a set; its output beside it, `schema_pin_check_rejections_output_2026_12_14.txt` (blob
`ee78ff6994…`), identifies 29 entries, one for each of 29 warnings (`indugio.2`'s five by their empty fourth stage, as
many entries as warnings in each of its two pieces), and finds no entry at the pin for the thirtieth (`fonte.2` in
K309-3, its third stage naming `note3227`, a note the pin's note list of K309-3 holds but no stage of the pin's
`fonte.2` entries there selects). So the run's state of the annotations held a `fonte.2` entry in K309-3 that the pin
does not hold, and that state was not the pin's [checked: the output, its line 35]. The pin less the 29 identified
entries holds 244 entries, as many as Table 1 counts in each of the twenty subtypes [checked: that output; Table 1 read
at the paper, PDF p. 2, equal subtype by subtype to the counts the notebook's schema list carries as comments, which the
script reads, a count printed in parentheses read as the `.min` subtype's].

The identification is read as not having failed in the sense of the ruling of 13:29: 29 of the thirty warnings name one
pin entry each, the thirtieth names an entry the pin does not hold, and the kept counts equal Table 1's in all twenty
subtypes; so the fallback to all 273 entries is not used, and the authors' code is run on the clone at the pin at the
build as a check of the identification, as M-S74 (c) states [settled by the user, the rulings log, 2026-12-14, 15:28].
Those 244 entries are read as the entries the publication counts [reading; the user's to correct], and so are admitted
under M-S9 (a) through the publication; they are the ones M-S74 (c) grades (the ruling of 13:29). The 29 are the entries
*not admitted*. That reading has bounds, published beside every value of M-S74 (c) with M-S10's: the authors' check was
not run at the pin, the entries being identified from the warnings of a saved run whose state of the annotations is not
recorded beyond what the thirtieth warning shows, and which is not shown to be the paper's own run (it prints 191,002
negatives where the paper prints 190,994) [relayed: the look-up record, §3]; the note IDs are read as naming the same
notes at the run's state and at the pin: of the 29 notes the thirty warnings print (the five warnings of `indugio.2`
printing none, the unidentified warning's `note3227` among them), 17 are equal to the pin's note lists in ID, pitch,
onset and offset and 12 in ID, pitch and duration with the onset shifted [checked: the script's output] [reading: a
repeat unfolded differently could shift the onsets; not established]; one warning names no entry at the pin; and the
equal counts do not show that the 244 are the paper's entries, equal counts not showing the same entries [reading]. The
annotation and note-list files the script read are those of Academia's archive
`q5-schema_annotation_data-76f810a-annotations-notelists-lexicon.tar.gz` (blob `9b9d9372f7…`) in
`C:\s\ms-antigravity\academia chats 2026 12 13\Stock-pattern evaluation - voice-leading schemata and sequences in scores\ch6-q5\sources\`,
whose 865 annotation files and 54 note-list files equal the held clone's at the pin, file by file in their parsed
content [checked: a script on the device over the archive and the clone's objects at the pin read with `git show`,
2026-12-14, the session started 13:55]. The identification, with the script and the objects it reads, is declared and
pinned before the measurement runs (#16).

An entry not admitted is still a place where the annotation marks an instance, one identified with an entry whose notes
failed the authors' check in their saved run, and, like a movement without a file, it is no evidence that the analysis's
instance there is false: so M-S74 (c)'s matchings are run over the admitted and the not-admitted entries together and
its values count the admitted entries alone; an instance of the analysis that the matching pairs with an entry not
admitted counts in precision neither as matched nor as unmatched, and those instances and the entries not admitted are
counted and published (M-S74 (c); convention 5) [reading; the user's to correct].

The held clone's own documentation is instructions to annotators, not a record of how each entry was made: it tells them
to annotate in the schema annotation app following the annotation manual, lists precomputed suggestions among their
input files, and has them commit the files the app gives them [checked: the clone's `doc/Annotation.md` and
`doc/Internal.md`, read at commit `76f810a1a5…` with `git show`].

The two are bounded differently. Fitsioris and Conklin's list holds only what their query found, so a recall against it
is a recall over the query's reach, published as such with that bound beside M-S10's, never as a recall over every
instance in the music [reading: M-S1's last sentence, on a count bounded by an algorithm, read for a list a program
bounded; the user's to correct]. The schema annotations are not limited to a matcher's candidates, by the 2020 paper's
account of how an instance was marked: the app let the annotators select individual notes from the score to mark an
instance, and the dataset's false instances are the computed candidates that do not appear in the annotations [checked:
`q5-finkensiep-2020-ismir-schema-recognition.pdf`, PDF p. 3, §3.2 and §3.2.1]. That paper says the candidates were
computed *"for the classifier"*, and its §3.2 to §3.2.2 do not say whether the annotators saw them [checked: the same,
§3.2.2]; the chapter says the app interacts with the matcher so that computed instances can be taken into account or
modified in the annotation (above). The two accounts are not reconciled here, and neither, on the pages read, says that
annotation was limited to the candidates [reading]. The manual in the clone at its pin advises the annotator to analyze
a piece on the printed score first, and tells them to select the notes of a schema's prototype or of one of its variants
[checked: the clone's `manual/manual.tex` at its pin, lines 107 to 111 of the copy written out beside the findings];
like the clone's documentation it is instructions to annotators and is cited as that, not as a record of how the entries
were made, and it is not shown to be the same text as the manual of 2019 that M-S74 (c) cites. What is established is
that the matcher shaped the dataset, its app letting computed instances be taken into account or modified (the chapter
above), and that the held record's instructions list precomputed suggestions among the annotators' input files; so the
held record is not shown to be independent of a schema matcher, and every value against the schema annotations,
precision and recall alike, is published with that bound beside M-S10's: the record is not shown to be independent of an
algorithm, and how far the matcher's proposals steered which instances were annotated is not measured [reading:
convention 1's first clause, read for a record an algorithm shaped; the user's to correct].

It forms values that chapters 1 to 5 do not define: M-S70 (c)'s recall of listed departures and class agreement, M-S71
(e)'s values over the duration where the two versions' principal readings differ, M-S72 (b)'s values over the
chordal-voice duration and over the duration of differing stream links, M-S72 (d)'s link precision and recall and
note-assignment values, M-S73 (d)'s value per textural element with its two trivial baselines, and M-S74 (b)'s boundary
values and (c)'s instance and stage values, the last two formed with M-S47's matching procedure and tolerances; so, like
the two earlier portions, it does more than assign (the departure §C6.1 names, item 3 of the granularity surface), and
its ratification would ratify these terms and values with it. No value depends on an unratified statement of an earlier
chapter [reading].
````

### Edit 3 — the file's banner: a bare *part* in the sense *portion* made *portion* (documentation only, `docs/rules/conventions.md` lines 74 to 75)

**File:** `cowork_derived_specification_l2_2026_10_10.md`

Current text:

````
> OQ-L2-10, OQ-L2-11, OQ-L2-14, OQ-L2-16) and open otherwise. Every part of the file has since been
````

New text:

````
> OQ-L2-10, OQ-L2-11, OQ-L2-14, OQ-L2-16) and open otherwise. Every portion of the file has since been
````
