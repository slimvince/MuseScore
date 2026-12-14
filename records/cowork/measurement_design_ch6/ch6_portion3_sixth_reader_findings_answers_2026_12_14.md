# Answers to the sixth fresh reader's findings: Chapter 6, voice-leading portion

Cowork, 2026-12-14, model `claude-opus-5-5`, the session started 11:35 on `records/cowork/progress.md` ("Next", item 1).
The findings: `ch6_portion3_sixth_reader_findings_2026_12_14.md` beside this file. The text the reader checked is the
measurement-design specification at blob `772cd75e62…`; the file found on disk, blob `43b9e9d3b2…`, differs from it at
the banner's line 28, the five *Status* lines and §C6.18 only [checked: `git diff -U0` of the two blobs, after `git
hash-object -w` of the file as found]. The reader's line numbers are that blob's; on disk as found they run one line
later after line 7101, two after 7179, three after 7263, four after 7320 and five after 7468. Each answer gives the
object the finding was checked at, the verdict, the correction, and the finding's kind under the rulings log's entry of
2026-12-13, 21:23: **first** where the correction changes what is graded, by which value, on which pieces, or what is
adopted or not adopted; **second** otherwise.

**U1.** Checked at the held clone at commit `76f810a1a5…`: its `doc/Annotation.md` (lines 1 to 30, 51, 75) and
`doc/Internal.md` (lines 19 to 24, 34 to 60); its tree and history (one commit, 2022-07-19, a shallow clone [checked:
`git rev-list --count`, `.git/shallow`, `git log`]); one annotation file, `K279-1_doremi.2.json`, whose fields are
`instances`, `piece` and `schema` and name no annotator [checked: `git show`]; the manual's source `manual/manual.tex`
(title page and *How to annotate* [checked: `git show`]). Then at the paper the chapter's note 24 points to,
`q5-finkensiep-2020-ismir-schema-recognition.pdf`: its author line (Finkensiep, Déguernel, Neuwirth, Rohrmeier), §3 (the
54 movements, 244 hand-annotated instances), §3.2 (*"The complete dataset is available on github"*, note 2 giving
`https://github.com/DCMLab/schema_annotation_data`), and §3.2.1 (*"Two annotators (the third author and Adrian Nagel)"*,
who marked instances by selecting notes in the score in a web app) [checked: text layer, PDF pp. 1 to 3]. Upheld: the
clone's documentation is instructions to annotators, names no analyst, and does not record how each held entry was
made, so it met neither M-S1's provenance nor M-S9 (a). But the dataset's publication does meet M-S9 (a): it names the
repository the held clone came from and its two annotators. Correction: §C6.13 grounds the admission on that
publication; says the held clone is the dataset's repository at a commit later than the paper of 2020; says that its
entries at the pin being those the papers count is not established (one commit held, no annotator in the files), and
that whether the pin holds entries added after the publication by analysts it does not name is read at the build from
the repository's history under M-S9 (a); and cites the clone's documentation as instructions to annotators only. Kind:
second (the record stays admitted, now on a ground that reaches it; what is graded, on which pieces and by which value
is unchanged). The reader's first-kind case, admission only if the build finds the analyst named, does not arise: the
analyst is named in the corpus's publication, which M-S9 (a) admits.

**U2.** Checked at the same paper, §3.2 (*"the false instances consist of all skipgram candidates that do not appear in
the annotations"*), §3.2.1 and §3.2.2 (the candidates computed for the classifier, cut to at most 25 per group of
temporally overlapping candidates) [checked: PDF p. 3]; the manual's *How to annotate* (the annotator analyzes the piece
on the printed score first, then selects the notes of the prototype's stages); and the chapter, PDF pp. 11 and 12.
Upheld in part. The reader is right that the reach judgment rested on the chapter alone, and that *"a schema matcher"*
went past `doc/Internal.md`, which says *"suggestions"* only. But the publication settles the reach the other way from
the reader's suggestion: the annotators marked an instance by selecting its notes in the score, the matcher's
candidates were computed apart for the classifier, and the 0.13 % is the share of annotated instances among those and
the candidates not annotated, not a share of a pool the annotations were drawn from. Correction: the bound's sentence in
§C6.13 cites §3.2 to §3.2.2 and the manual for *"not bounded by the matcher's reach"*, qualified *"by their publication's
account"*; the matcher's shaping is cited to the chapter; *"precomputed suggestions"* is cited to the clone's
instructions as a listed input, not as how each entry was made. The bound itself, that the record is not shown to be
independent of a schema matcher, stands. Kind: second (recall is published over every annotated instance with the
bound, as before).

**U3.** Checked at M-S74 (b) as found (lines 7378 to 7386) and M-S54's *Premise* (lines 4613 to 4617). Upheld. A working
span is scored with its context, so a position can lie in two publications, and which one grades it decides whether the
working-span rule leaves a ground-truth beginning out. Correction: the rule pinned before the measurement runs fixes both
the working spans and which publication grades a position lying in two, the earlier working span's [reading]; the
*Falsifier* reads *"working spans placed, or a position lying in two publications given to one, by a rule that reads a
label of the ground truth or anything the analysis publishes, or fixed after values are seen"*. Kind: first (which
ground-truth beginnings are graded), as Z2 was.

**U4.** Checked at §0, *the analysis* (line 154); the L0/L1 specification's S-53 (lines 1641 to 1656) and clause (i)
beside it (*"the working span is given in the record's own positions"*, line 1659); convention 1's first clause as M-S1's
*Defense* gives it (line 273); MP-1. Upheld, all three parts. (i) The reason is now in the statement: a placement read
from the analysis's output would make the set of ground-truth beginnings graded depend on that output, a measurement
filtered through an algorithmic analysis, which convention 1's first clause does not admit as ground-truth agreement.
(ii) The bar's reach is stated as everything the analysis publishes, from L0's record up: the spans are placed by the
record's own positions alone, a whole file being one such placement, because a rule reading L0's or L1's facts would
leave out the beginnings where those facts fall, and the silence before an onset is one of the quantities MP-1 reads
[reading]. (iii) M-S74's *Premise* gains, for (b), that the boundaries graded are those the graded runs' working spans
give, with the false-negative path the reader names (a caller in use may pass a span an earlier L2 run computed, so
spans start where no graded run's does), shown in the graded runs by the published count of beginnings the working-span
rule leaves out, the difference in use not measured. Kind: first (the reach decides which placements are allowed, and
so which ground-truth beginnings are graded).

**U5.** Checked at MP-1 (axis specification lines 501 to 502), MP-2's edge rule (lines 525 to 527), MP-3 (b) and (c)
(lines 564 to 567), M-S19 (b) (a choice by grading is made on development pieces; M-S74 (b) declares no such split, its
values fitting nothing), and the fifth answers file, *Not acted on*. Upheld. The output at the onsets MP-3 leaves
undecided enters precision and recall, and no statement fixed it before the values or barred changing it after; unlike
the rest of the implementation, a change there violates no statement. Correction: in M-S74 (b), what the analysis
publishes there is the implementation's until MP-3 decides it, and for a graded run it is declared and pinned before the
measurement runs, as the working spans are, published with the values and not changed after they are seen; the
analysis's candidates and principal boundaries at those onsets are counted and published; the *Falsifier* adds the three
breaches. Whether MP-3 should decide them stays the user's question, carried. Kind: first (it fixes which published
output is graded at those onsets), as Z2 was.

**U6.** Checked at M-S74 (b) as found (lines 7375 to 7380) and its *Falsifier* (lines 7488 to 7490). Upheld. Correction:
the item reads *"or left out where one is other than by the working-span rule"*. Kind: second (the wording of a
falsifier; the rule is unchanged).

**U7.** Checked at M-S74 (b) as found (lines 7371 to 7390). Upheld. Correction: *"a beginning that both leave out counted
under the first-beginning rule only"* [reading: the first-beginning rule is stated first and holds wherever the beginning
stands], so the two published counts are disjoint. Kind: second (a count published beside the values).

**U8.** Checked at MP-2 (lines 522 to 527) and MP-3 (c) (lines 565 to 567): MP-3 names Simple Picker's *"weighted
standard deviations"* and *"the voice's earlier strengths"*, and neither the form of the spread nor whether *earlier*
stops at the working span's start. Upheld, both parts. Correction: the cases where the check takes no expected answer are
now the local-peak test at the voice's first onset with a strength in the working span and at its last onset there; the
picker's test at the voice's first strength in the working span and at its second, whose spread MP-3 does not fix (row
2's printed formula was not read here); and, in a working span other than a piece's first, the picker's test at every
strength. The question to the user about MP-3 widens to these. Kind: second (the expected answers of an oracle check),
as Z6 was.

**U9.** Checked at MuseScore's code at commit `19188cb578…` with `git grep`: `Chord` derives from `ChordRest`
(`chord.h` line 136), which holds one `TDuration m_durationType` (`chordrest.h` lines 57, 99, 230), while `Note` is an
`EngravingItem` (`note.h` line 131), so the notes of one chord share its one duration. Upheld, both parts. (i) In one
notated voice a held note under a moving line is written as tied notes, or else as a second notated voice. Correction:
the *Premise* says the double stop is written as one chord and the held note as notes tied across the line's onsets,
with the code checked, and names the second notated voice as the other way it can be written. How the held Bach solo
files write it is still not read. (ii) *"written for several voices"* reads *"written in several notated voices"*. Kind:
second (a premise's wording and likelihood; the entry rule is unchanged).

**U10.** Checked at §C6.13 and §C6.17's conventions paragraph as found. Upheld. Correction: §C6.17 reads *"the DCML
schema annotations, held in the repository of a dataset whose annotation a schema matcher shaped, by the Neuwirth,
Finkensiep and Rohrmeier chapter's account, and so not shown to be independent of a schema matcher (§C6.13)"*, which
removes the pronoun and, with U1's finding that the held clone is the dataset's repository, no longer claims more than
§C6.13 establishes. Kind: second (wording).

**U11.** Checked at the chapter, PDF p. 11, note 24, and the Finkensiep paper, PDF p. 3, note 2. Upheld. Note 24 also
refers the reader to Finkensiep and others, and that paper names the repository. The fifth answers file's Z4 read only
the chapter and said note 24 *"names no repository"*, which is true of the note but missed the paper it points to, a paper
M-S74 (c) already cites [checked: M-S74 (c), the stage encoding, *"p. 2"*]. Correction: §C6.13 cites note 24 as *"PDF p.
11, printed p. 157"*, says what the note refers to, and states the repository's identity from the paper (U1). Kind:
second (a citation and its wording; what is graded is unchanged).

**U12.** Checked at §C6.13's derivation paragraph (lines 6971 to 6976 and 6990 to 6997) and the fifth answers file, Z2
and Z9. Upheld. Correction: the fifth sitting's reads are *"M-S1, M-S54 (e) and its Premise, and the held schema clone's
doc/Annotation.md and doc/Internal.md"*, M-S9 being among the reads before the statements; this sitting's reads are added.
Kind: second (the record of the checking).

## The stop condition

Three upheld findings are of the first kind (U3, U4, U5), so a seventh reader is owed under the ruling of 21:23. It is
given the corrections of this file (the changes between blob `772cd75e62…` and the corrected file, less the banner and
§C6.18), with these findings and answers, the same text and files as the sixth reader, and the objects these
corrections cite beyond them: §3 of the Finkensiep paper (PDF pp. 1 to 3), M-S19, the L0/L1 specification's S-53 with
clause (i) beside it, M-S1's *Defense*, and the held clone's `manual/manual.tex` at its pin.

## The self-check of the ruling of 21:23

The passages of the portion and of §0 that cite or restate what was changed, found by line number with a script over the
container copy (the phrases *held clone*, *paper's dataset*, *note 24*, *precomputed*, *working span*, *publication
grades*, *first-beginning*, *notated voice*, *earlier strength*, *independent of*, *Finkensiep*, *picker*, *first phrase
beginning*, *one note at every onset*, *question (4)*, *snapshot*) and read with the Read tool: §C6.13's paragraph on
the two program-made records and its derivation paragraph; M-S72 (a) to (c); M-S74 (b), (c), its *Premise*, *Falsifier*
and *Status*; §C6.17's conventions paragraph and question (4); the §0 rows *change point, slice, working span* (line
197) and *value mass* (line 230). Corrected where they no longer agreed: the banner's clause and the five *Status* lines
(six readers, a seventh owed); §C6.13's derivation paragraph; §C6.17's conventions paragraph (U10); §C6.18. The others
agree: M-S72 (c) separates a voice that sounds several notes at once by the chordal-voice duration, which the U9
correction's chords and tied notes leave as they were; M-S74 (c)'s bound is the one §C6.13 still states; question (4)
asks about counts, which §C6.13 still leaves to it; the §0 rows use *working span* in the L0/L1 specification's sense,
which the U4 correction cites.

## Not acted on, recorded

From U5 and U8, the question about MP-3 (a ratified statement, not this portion) carried in the progress file widens:
MP-3 (b) and (c) fix no candidate or principal outcome at the voice's first onset with a strength in a working span and
at its last onset there; for the picker, at its first strength and, the spread's form being unnamed, at its second; and
MP-3 (c) does not say whether a voice's earlier strengths reach back before the working span. Nothing in MP-3 is changed.
The question about M-S47 and an opening upbeat (the fourth answers file) stands as carried.

Observed and not acted on, bearing on nothing graded: the Finkensiep paper says the app checked instances automatically
for conformance with the prototype (§3.2.1), while the clone's `doc/Annotation.md` says the app *"currently does not
check"*; the two describe the app at different times, and neither bounds what was annotated.

## Errors of this sitting

One, not one of the seven tells of 2026-08-15: `grep` and `sed` were run on container copies of the measurement-design
and axis specifications to find two passages, which the progress file's reading rule bars; the passages were then read
with the Read tool, and nothing was written by those commands. It is the same kind as the fifth sitting's `grep -c`.
