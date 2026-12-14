# Last fresh-reader findings: Chapter 6, voice-leading portion, the corrections made under the rulings of 2026-12-14, 13:22, 13:29 and 13:46

**What I was given.** The diff `ch6_portion3_last_reader_changes_diff_2026_12_14.txt` (blob `6ae53c8cca` to blob
`d569287457` of the measurement-design specification, less the banner and §C6.18). The corrected file
`cowork_derived_specification_measurement_design_2026_12_09.md`; the staged copy hashes to `d569287457…`. The rulings
log, lines 2854 to 2959. The MP-3 edit list. The axis specification; the staged copy hashes to `81b9b90e6c…`. The
look-up record. The identification script (hashes to `23d7be1271…`) and its output (hashes to `ee78ff6994…`). The
authors' notebook (hashes to `c57c7be74e…`, as the output's header names it). The Finkensiep 2020 paper. The ninth
reader's findings and their answers. Line numbers below are the corrected file's unless another file is named. I could
not repeat the archive-against-clone comparison (run on the user's computer), and I treat it as declared. The authors'
`classify.jl` and the outgoing design `cowork_voiceleading_axis_design.md` were not staged, so I could not read them.

**What checked out at the objects** (not listed again as findings):
- The notebook's fourth code cell prints 30 *"excludingincorrect instance"* warnings.
- Its fifth cell prints *"positives: 244"* and *"negatives: 191002"*.
- The paper, PDF p. 2, prints 244 true instances and 190,994 false ones.
- Table 1 (PDF p. 2) equals the notebook's schema-list comments in all twenty subtypes, reading a count in parentheses
  as the `.min` subtype's.
- The output identifies 29 entries and leaves one warning unidentified (`fonte.2`, K309-3, stage 3, `note3227`).
- The kept counts equal Table 1's in all twenty subtypes; the total is 273 − 29 = 244.
- The note check gives 17 notes equal and 12 with the onset shifted.
- `indugio.2` accounts for 4 + 1 warnings in its two pieces.
- M-S74 (b)'s restatement of MP-3 (c) agrees with Edit 2's new text and with the ruling of 13:46.
- The axis file at `81b9b90e6c…`, lines 565 to 567, still reads *"k weighted standard deviations above the weighted
  mean"*.
- The four other *Status* lines (M-S70 to M-S73) agree with the ruling of 13:22, since the last reader checks only the
  corrections.
- §C6.17's conventions paragraph and §C6.16's closing paragraph still agree with the changed text.

None of the findings below is proposed as first kind. Two of them (T6 and T9) note where the user could read the text
another way, and that other reading would be of the first kind.

---

**T1. Where MP-3 fixes no answer for the picker's test: stated more narrowly than the rule it applies.**
*Passage:* lines 7513 to 7516, with 7525 to 7536.
*What is wrong:* line 7513 says that where a test lacks a term, *"or MP-3 does not fix one, MP-3 fixes no answer"*.
For the picker's test, the text then names only *"every strength at which the voice has fewer than two earlier
strengths"*. But the amended MP-3 (c) does not fix how far back the earlier strengths reach (Edit 2's new text). So at
every strength, the values of *μ_w* and *σ* depend on a term MP-3 does not fix. The text does say this later: every
boundary *"rests on the pinned rule through how far back the earlier strengths reach"* (line 7535). However, the
narrow sentence, read together with *"the expected answer is MP-3's where MP-3 fixes one"* (line 7532), can be taken to
mean that at two or more earlier strengths MP-3 fixes the answer by itself. A reader could then infer a default reach,
such as every earlier strength in the piece.
*Checked at:* Edit 2, new text (*"this statement fixes no outcome there, nor how far back the earlier strengths
reach"*); lines 7513 to 7536.
*Proposed correction:* after *"…fewer than two earlier strengths."*, add: *"At every other strength MP-3 (c) fixes the
threshold's form, but not which earlier strengths it reads. There the hand-worked check's expected answer is MP-3
(c)'s form over the earlier strengths that the pinned rule reaches."*
*Kind:* second. The text already requires the reach to be declared and pinned (lines 7527 to 7530), so nothing graded
changes. The correction removes a reading that the text's own rule does not support.

**T2. "By that code the paper's 244 are …" states as relayed fact what the same paragraph later bounds as a reading.**
*Passage:* lines 6930 to 6934 (*"Which entries the paper counts is taken from the authors' own code … By that code the
paper's 244 are the annotated entries that pass the authors' check … [relayed …]"*).
*What is wrong:*
- The code and its saved run establish what the run counts as positives.
- Lines 6947 to 6949 say the saved run *"is not shown to be the paper's own run"*, because its negatives differ.
- So "the paper's 244 are" goes wider than the object that established it.
- Line 6945 rightly labels the identification with the publication's entries *[reading; the user's to correct]*.
- Also, the entries are not taken "from the authors' own code" alone. They are identified from the warnings of the
  code's saved run, through this project's script.

The look-up record's §2 has the same over-wide wording at its own line 58 to 60; it is relayed here unchanged.
*Checked at:* the notebook, cell 4 source (`loadcorpusdata`, `cleancorpusdata`, `findgroups`, `findfullcontexts`) and
cell 5 output; the paper, PDF p. 2; the look-up record §2 and §3.
*Proposed correction:* *"Which entries the paper counts is read from the authors' own code and the warnings of its
saved run, under the ruling … By that code, the run's 244 positives are the annotated entries that pass the authors'
check …, an entry whose notes cannot be resolved against the prototype being removed [relayed: …]; that the paper's
244 are the same entries is read, not shown (below)."*
*Kind:* second. It fixes a claim's reach and its label; the 244 graded do not change.

**T3. "The 29 that the authors' check excluded" and "one whose notes fail the authors' check": identification stated as fact.**
*Passage:* line 7548 (M-S74 (c): *"the pin's 273 less the 29 that the authors' check excluded in their saved run"*);
lines 6959 to 6960 (§C6.13: *"an entry not admitted is still a place … one whose notes fail the authors' check against
the prototype"*).
*What is wrong:* the authors' check excluded thirty entries of the run's own state, and it was not run at the pin
(line 6946). The 29 are pin entries that the script identifies with 29 of those thirty, by the failing stage's note
IDs. That they are the entries the check excluded, and that their notes fail the check at the pin, are the
identification's readings, which §C6.13 bounds. Both passages state them without that qualification.
*Checked at:* the output, lines 8 to 48; §C6.13, lines 6946 to 6953.
*Proposed correction:*
- Line 7548: *"the pin's 273 less the 29 identified, by the script §C6.13 names, with 29 of the thirty entries the
  authors' check excluded in their saved run"*.
- Lines 6959 to 6960: *"one identified with an entry whose notes failed the authors' check in their saved run"*.

*Kind:* second (wording; the graded set is unchanged).

**T4. "The equal counts add no evidence …": an absolute wider than what supports it.**
*Passage:* lines 6952 to 6953 (*"and the equal counts add no evidence, beyond the identification itself, that the 244
are the paper's entries [reading]"*).
*What is wrong:*
- The per-subtype equality is a test that could have failed. The warnings per variant were matched against the pin's
  excess per variant, and that agreement held in eight of nine variants before identification (look-up record §3).
- An entry added after the paper in any subtype, beyond those identified, would have shown as a count above Table 1's.
- So the equality is consistent with the reading and weakly supports it. It does not show the reading, because equal
  counts do not show the same entries (line 6930).
- "Add no evidence" says more than the reading can carry.

*Checked at:* the output, lines 50 to 71; the look-up record §3, lines 84 to 88.
*Proposed correction:* *"and the equal counts do not show that the 244 are the paper's entries, equal counts not
showing the same entries [reading]"*.
*Kind:* second (the wording of a declared bound).

**T5. "The repository's whole history": wider than the census.**
*Passage:* lines 6918 to 6921.
*What is wrong:* the census covered the 296 commits reachable from the repository's refs when it was cloned on
2026-12-14 (look-up record §2, lines 41 to 43). Commits no longer reachable from a ref, such as those on a deleted
branch or behind a force-push, are not in a clone. "Whole history" therefore says more than the census reached.
*Checked at:* the look-up record §2.
*Proposed correction:* *"The repository's history as cloned on 2026-12-14, the 296 commits reachable from its refs,
fetched in a Cowork session's cloud workspace and not held by the project, has no commit …"*.
*Kind:* second (the reach of a relayed claim; nothing graded rests on it any longer).

**T6. The thirtieth warning: the record does not say why the ruling's first route is read as having succeeded, and it understates what that warning shows.**
*Passage:* lines 6939 to 6953 and line 7549 (*"the ruling of 2026-12-14, 13:29, Decision 3, C"*).
*What is wrong:*
- The ruling of 13:29 orders the entries identified *"first from the saved run's warnings and, if that fails, by
  running the authors' code; if neither can be done, all 273 entries at the pin with the bound that up to 29 lie beyond
  the paper's count"*.
- The identification found a pin entry for 29 of the thirty warnings. For the thirtieth it found none:
  `note3227` stands in no stage of any `fonte.2` entry in K309-3 at the pin (output, line 35).
- Neither §C6.13 nor M-S74 (c) says that this partial result is read as the first route not having failed. Without
  that, the reader cannot see why the second route (running the authors' code) was not taken.
- The same warning also establishes more than *"a saved run whose state of the annotations is not recorded"*
  (line 6947). The run's state held an annotated `fonte.2` entry in K309-3 that the pin does not hold. So the run's
  state was not the pin's.

*Checked at:* the rulings log, line 2911 to 2914; the output, lines 34 to 35 and 73; the notebook, cell 4's warning for
`fonte.2` in K309-3.
*Proposed correction:* add to §C6.13, after the thirtieth warning: *"The identification is read as not having failed
in the sense of the ruling of 13:29: 29 of the thirty warnings name one pin entry each, the thirtieth names none, and
the kept counts equal Table 1's in all twenty subtypes; so the authors' code is not run and the fallback to all 273 is
not used [reading; the user's to correct]. The thirtieth warning shows that the run's state of the annotations held a
`fonte.2` entry in K309-3 that the pin does not hold, so that state was not the pin's [checked: the output, line 35]."*
*Kind:* second as proposed: it records a reading and a fact, and the graded set is unchanged. If the user reads the
unidentified warning as a failure of the first route, the ruling's next route applies, and that could change which
entries are graded. That would be first kind.

**T7. §C6.13's sentence on §C6.17's question (4), and that question, no longer fit what the paragraph now says.**
*Passage:* lines 6922 to 6923 (*"§C6.17's question (4) asks whether the outgoing design's counts of the schema
instances, at the pin and at the paper's snapshot, reproduce on the held clone"*), and lines 7836 to 7839.
*What is wrong:*
- The paragraph says the held clone holds one commit only (lines 6917 to 6918). A count at "the paper's snapshot",
  any state other than the pin, cannot be reproduced on it.
- The new sentence just before this one reports that the fetched history has no commit with Table 1's counts in all
  twenty subtypes. That bears directly on what a "paper's snapshot" count could be.
- The question now sits beside that finding without referring to it.
- I could not read the outgoing design's §15 item 4 (not staged), so I cannot say what count or commit it gives.

*Checked at:* lines 6917 to 6923 and 7836 to 7839.
*Proposed correction:* in question (4), say that the count at the pin is reproduced on the held clone, and that the
count at the paper's snapshot is compared with the history census of the look-up record, §2, which found no commit with
Table 1's counts in all twenty subtypes. Make the same change in §C6.13's sentence.
*Kind:* second (the wording of an audit question).

**T8. "29" used in two senses in adjacent sentences; the count of notes needs its scope.**
*Passage:* lines 6939 to 6951.
*What is wrong:*
- *"Identifies 29 entries"*, *"the pin less those 29"* and *"the 29 are the entries not admitted"* are followed at
  line 6950 by *"of the 29 notes the warnings print"*.
- The two 29s are different things: 29 entries against 29 notes.
- The 29 notes include `note3227` of the warning that identifies no entry, while the five `indugio.2` warnings print
  no note.
- A reader can take the 29 notes to be the notes of the 29 entries.

*Checked at:* the output, lines 9 to 48 and 74; the script, lines 43 to 61 (one count per note per warning).
*Proposed correction:* *"of the 29 notes the thirty warnings print (the five warnings of `indugio.2` printing none, the
unidentified warning's `note3227` among them), 17 are equal …"*.
*Kind:* second (wording).

**T9. What the 29 do to two other rules of (c) is not stated.**
*Passage:* lines 7560 to 7563 (a stage that selects no note) and 7574 to 7576 (precision only over movements whose
annotation holds a file).
*What is wrong:*
- *First rule (empty stages).* The five stage entries that select no note are all `indugio.2`'s empty fourth stages,
  and all five of those entries are among the 29 (output, lines 39 to 40). The rule on such instances now bears only on
  entries that are not admitted, which take part in the matchings but in no count of recall. The text still reads as if
  it bore on graded entries.
- *Second rule (precision over movements with a file).* At the pin, 15 annotation files hold only entries that are not
  admitted. These are: `fenaroli.2` in K283-2, K457-2 and K533-1; `fenaroli.2.flipped` in K570-1 and K576-2;
  `fenaroli.2.flipped.min` in K570-1; `fenaroli.2.melcanon.min` in K310-1; `fenaroli.2.min` in K282-3, K310-3, K533-1
  and K545-3; `fonte.2` in K570-3; `indugio.2` in K284-1 and K284-3; `prinner.2` in K284-3. (Source: the output, where
  every entry of each of these files is matched.)
- Read literally, *"movements for which its annotation holds a file"* includes these 15 in precision. An instance of
  the analysis there that pairs with no not-admitted entry then counts as unmatched.
- The text does not show that this case was weighed.

*Checked at:* the output, lines 9 to 48; M-S74 (c), lines 7560 to 7583.
*Proposed correction:* add to (c):
- *"The five instances whose stage selects no note are among the 29 not admitted."*
- *"A file whose entries are all not admitted is still a file the annotation holds, so its movement enters precision
  for that schema (fifteen such files at the pin) [reading; the user's to correct]."*

*Kind:* second as proposed, since it states the literal reading. Leaving those 15 movements out of precision instead
would change on which pieces precision is formed, which is first kind and the user's to choose.

**T10. Citations and objects: two records cited without their blob, one check cited at a record rather than at its object, and an imprecise folder.**
*Passages:*
- Lines 6921, 6933, 6936 and 6949 (the look-up record).
- Line 7522 (the edit list).
- Lines 7523 to 7525 (*"whose MP-3 (c) at blob `81b9b90e6c…` still names … [checked: Edit 2's current text in the same
  edit list, cut from that blob]"*).
- Line 6956 (the archive's folder).
- Lines 7084 to 7087 (the derivation paragraph).

*What is wrong:*
- **The look-up record has changed since the ruling cited it.** The ruling of 13:29 cites it at blob `784eb4bad4…`. It
  has since gained text: §1's line 37, *"checked 2026-12-14, the session started 13:37"*. The staged copy hashes to
  `fb185605dc…`. The specification pins the script and output by blob, but the record its relayed claims rest on is
  pinned by path only. The edit list (staged copy `0465f1af89…`) is the same case.
- **The axis-file check cites a record.** That the axis file still reads the old wording is a claim about the axis
  file. The derivation paragraph says the sitting read MP-3 there, so the check can cite the file itself rather than
  the edit list.
- **The archive's folder is imprecise.** The output's header places the archive in
  `…\academia chats 2026 12 13\Stock-pattern evaluation - voice-leading schemata and sequences in scores\ch6-q5\sources`,
  not in the top folder the text names.
- **The rulings log is missing from the derivation paragraph.** Lines 7521 to 7523 cite the rulings log [checked],
  but the derivation paragraph does not list it among the sitting's reads.

*Checked at:* `git hash-object` on the staged copies; the rulings log, line 2922; the output, lines 4 to 5; the axis
file, lines 565 to 567.
*Proposed correction:*
- Add the blobs of the look-up record and the edit list at their first citation.
- Cite *"the axis specification at `81b9b90e6c…`, MP-3 (c), lines 565 to 567"* for the "still names" claim.
- Give the archive's full folder.
- Add the rulings log's entries of 13:22 to 13:46 to the derivation paragraph's reads.

*Kind:* second (citations and objects).

**T11. "Admitted" has lost its stated ground, and a ruled fact is labeled as the writer's reading.**
*Passage:* lines 6944 to 6946 (*"Those 244 entries are the ones M-S74 (c) grades, read as the entries the publication
counts [reading; the user's to correct]; the 29 are the entries *not admitted*"*), and line 7548 (*"the 244 that
§C6.13 admits"*).
*What is wrong:*
- **"Admitted" no longer names what it is admitted under.** The earlier text tied admission to M-S9 (a) explicitly.
  The new text keeps the premise that the entries the publication counts meet M-S9 (a) through the publication (lines
  6924 to 6927), and it uses "admits" and *not admitted*. It never says that the 244 are admitted under M-S9 (a), so
  the term is used without its ground being stated.
- **The label covers a ruled part.** That M-S74 (c) grades these entries is the ruling of 13:29, not the writer's
  reading. The label *[reading; the user's to correct]* should cover only the reading that they are the publication's
  entries.

*Checked at:* M-S9 (a), lines 491 to 492; the rulings log, lines 2911 to 2913.
*Proposed correction:* *"Those 244 entries are read as the entries the publication counts [reading; the user's to
correct], and so are admitted under M-S9 (a) through the publication; they are the ones M-S74 (c) grades (the ruling of
13:29). The 29 are the entries *not admitted*."*
*Kind:* second (a label, and the ground of a term).

**T12. The *Falsifier*'s last clause and M-S74's *Status*: small mismatches with the text they restate.**
*Passage:* lines 7670 to 7671 and lines 7617 to 7619.
*What is wrong:*
- **The Falsifier names one kind of bound where (c) names two.** (c) requires two bounds from §C6.13 on every value:
  the bound that the annotations are not shown to be independent of a schema matcher, and the bounds on the
  identification (lines 7586 to 7587). The *Falsifier* names only *"§C6.13's bounds on the schema annotations"*, which
  reads as the first kind alone.
- **The Status names the wrong ruling for the last reader.** It says *"the last reader those rulings order"*, meaning
  the rulings of 13:29 and 13:46. The reader is ordered by 13:22 and restated at 13:29; 13:46 orders none.
- **The Status lists less than was rewritten.** It says (b) and (c) were rewritten. The *Source class* and the
  *Falsifier* were rewritten as well.

*Checked at:* the rulings log, lines 2868 to 2872, 2914 and 2939 to 2954.
*Proposed correction:*
- Falsifier: *"… without §C6.13's bound on the schema annotations' independence of a schema matcher or its bounds on
  the identification of the entries admitted."*
- Status: *"(b), (c), the Source class and the Falsifier rewritten to the rulings of 2026-12-14, 13:29 and 13:46; the
  one last reader the ruling of 13:22 orders owed; not ratified."*

*Kind:* second (wording, a citation, the *Status* line).

---

**Noted, not a finding on these corrections.** The ruling of 13:22 ordered the history look-up *"preceded by Claude Code
fetching that repository's history"*. The look-up record (line 7) and §C6.13 (line 6919) say instead that it was
fetched in a Cowork session's cloud workspace. The specification records what was done. Whether that matches the
ruling's route is a matter for the user, not for these corrections.
