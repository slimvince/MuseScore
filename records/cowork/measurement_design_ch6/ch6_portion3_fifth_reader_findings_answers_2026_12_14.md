# Answers to the fifth fresh reader's findings: Chapter 6, voice-leading portion

Cowork, 2026-12-14, model `claude-opus-5-5`, the session started 11:13 on `records/cowork/progress.md` ("Next", item 1).
The findings: `ch6_portion3_fifth_reader_findings_2026_12_14.md` beside this file. The text the reader checked is the
measurement-design specification at blob `50dc34d850…`; the file found on disk, blob `a9b232b412…`, differs from it at
the banner's line 28, the five *Status* lines and §C6.18 only [checked: `git diff -U0` of the two blobs, after `git
hash-object -w` of the file as found]. The reader's line numbers are that blob's; on disk they run one line later after
line 7093, two after 7171, three after 7255, four after 7312 and five after 7446. Each answer gives the object the
finding was checked at, the verdict, the correction, and the finding's kind under the rulings log's entry of
2026-12-13, 21:23: **first** where the correction changes what is graded, by which value, on which pieces, or what is
adopted or not adopted; **second** otherwise.

**Z1.** Checked at M-S47 (b) (lines 3582 to 3584: `}` *"is a phrase end"*, `{` a phrase beginning, `}{` *"is both, at
one position"*) and M-S74 (b) as found. Upheld. The rule picked out the first phrase beginning by its order, while its
reason, that no phrase comes before it, holds only where the ground truth marks no phrase end before it; a file whose
first mark is a `}`, or whose first beginning is written `}{`, has a phrase before that beginning. Correction: in M-S74
(b) the piece's first phrase beginning is not counted where the ground truth marks no phrase end before it, wherever it
stands; where a phrase end is marked before it (a `}` written earlier, or the beginning itself written `}{`), it is
counted as any later phrase beginning is [reading: M-S47 (b)]. The *Falsifier* item reads: the piece's first phrase
beginning counted where no phrase end is marked before it, or left out where one is. Where the held files put their
first phrase mark is not read: the rule gives the set from the marks either way. Kind: first (the ground-truth boundary
set and the recall's denominator in any file that opens with a phrase end).

**Z2.** Checked at M-S74 (b) and its *Falsifier* as found, M-S54's *Premise* (lines 4613 to 4617) and M-S74 (c)'s
schema map (*"declared and pinned before the measurement runs"*, line 7403 on disk as found). Upheld. Under the working-span
rule, where a working span starts decides which ground-truth beginnings are left out, and nothing fixed the spans
before the values or barred placing them from the marks; M-S54's *Premise* decides which publication grades a moment,
which removes no ground-truth item. Correction: in M-S74 (b) the working spans of a graded run are placed by a rule
declared and pinned before the measurement runs, as (c)'s schema map is, and that rule reads no label of the ground
truth and no output of the analysis [reading: the second clause extends the reader's case from the marks to the
analysis's output, which would bias the recall the same way]. The *Falsifier* adds working spans placed by a rule that
reads a label of the ground truth or an output of the analysis, or fixed after values are seen. Kind: first (which
ground-truth boundaries are graded).

**Z3.** Checked at M-S74 (b) as found (lines 7369 to 7376 on disk before this correction). Upheld. Correction: the
phrase beginnings left out by the first-beginning rule and by the working-span rule are counted and published, each
rule's apart, beside the files and phrase ends already counted. The first-beginning rule's count is added with the
working-span rule's, the same kind of omission. The *Falsifier* adds those beginnings not counted and published. Kind:
second (a count published beside the values; no value, piece or adoption changes).

**Z4.** Checked at M-S1 (lines 267 to 291: ground truth *"the published human annotation"*; its *Falsifier*, a file
that *"is not a human annotation by its provenance record"*), M-S9 (lines 488 to 522: admission by a recorded
provenance and five requirements), §C6.13 (line 6887: *"M-S1 and M-S9 applied to it as to an annotation"*), the
Neuwirth, Finkensiep and Rohrmeier chapter's PDF p. 11, note 24 (read as a page image: the dataset *"is stored for
version control in a GitHub repository"*, no repository named), and the held clone at commit `76f810a1a5…` (its
`origin` is `https://github.com/DCMLab/schema_annotation_data` [checked: `git remote -v`, `git rev-parse HEAD`]; its
`doc/Annotation.md` and `doc/Internal.md` read at that commit with `git show`). Upheld in part. The sentence rested
*"each entry is a person's judgment"* on the paper's dataset only, which the held clone is not shown to be, so the
admission was cited to an object that does not reach the held record. But the held clone's own record does: its
`doc/Annotation.md` tells annotators to make their annotations with the annotation app, following the annotation
manual, from the input files (*"score, suggestions, etc."*), to download the file the app gives and commit it under
`data/<corpus>/annotations/<schema>/`; its `doc/Internal.md` names `groups/<schema>` as holding *"the suggestions for a
schema"*. So by the held record's own account each entry is an annotator's judgment, made from precomputed
suggestions. Correction: §C6.13 cites the held clone's two files for the admission, says that note 24 names no
repository, and adds to the bound's ground that the held record's annotators worked from precomputed suggestions; the
admission stands, M-S9 read for the record at the build as for every annotation. The reader's proposed fix, admission
conditional on a later showing, is not needed: the showing is made here at the held object, and M-S9 (a) (the analyst
named) and (d) are read at the build in any case, as §C6.13 already applies M-S9 to every such record. Kind: second (a
ground's citation; the record stays admitted, and what is graded, on which pieces and by which value is unchanged).

**Z5.** Checked at §C6.17's question (4) (lines 7632 to 7635 on disk). Upheld. Question (4) asks whether the outgoing
design's counts reproduce on the held clones, not whether the two counts agree, and a reproduced count would not
identify the dataset. Correction: §C6.13 restates question (4) as it reads and says that a reproduced count would not by
itself identify the dataset [reading]. Kind: second (a cross-reference and its wording).

**Z6.** Checked at MP-1 (axis specification lines 501 to 502), MP-2's edge rule (lines 525 to 527) and MP-3 (b) and
(c) (lines 564 to 567). Upheld. The local-peak test needs a strength on each side and the picker's test needs earlier
strengths; at the voice's first onset with a strength in the working span, at its last onset there, and for the picker
at its first strength, MP-3 fixes no answer, and MP-2's edge rule fixes the strength there, not the tests. Correction:
M-S74 (b)'s hand-worked check names those onsets as cases MP-3 leaves undecided and, at them, records what is published
and takes no expected answer [reading]. The fourth answers file's sentence on the second onset (its Y2, *"a property of
the method that the recall should show"*) assumed a defined result there; it is a record of that sitting and is not
rewritten. Whether MP-3, a ratified statement, should decide these onsets is a question about MP-3, carried below.
Kind: second (the expected answers of an oracle check; no value, piece or adoption changes).

**Z7.** Checked at M-S72 (c) (lines 7218 to 7222 on disk: *"Where a notated voice there sounds several notes at once,
the chordal-voice duration of (b) separates it"*). Upheld. M-S72 (c) states a condition, not how the held files write
simultaneous notes. Correction: the bracketed reading in M-S74 (b) now says M-S72 (c) *provides for* such a voice, and
names the encoding as the statement's premise; M-S74's *Premise* gains, for (b), that the held Bach solo files write a
movement's simultaneous notes within one notated voice, with the false-negative path the reader names (a movement left
out for one passage written as a second voice, the entering set shrinking towards the single-note set), shown by the
movements left out being counted and published; the *Falsifier* adds the entry rule changed after the files are read.
How the held files write them is not read. Kind: second (a premise declared; the entry rule is unchanged).

**Z8.** Checked by a script over the corrected container copy comparing every statement identifier M-S74's text cites
with those its *Source class* lists (the script of Y6). Upheld. Correction: the *Source class* reads MP-1 to MP-6 and
adds M-S54. After the corrections the two agree; the script's other differences were ranges broken across a line
(SP-1 to SP-6, shape statements 4 to 7), which the line lists. Kind: second (a record of sources).

**Z9.** Checked at M-S54 (e) (lines 4583 to 4588) and its *Premise* (lines 4613 to 4617). Upheld. Correction: *"already
grade pieces run as several"* reads *"allow for pieces run as several"*. Kind: second (the wording of a reason).

**Z10.** Checked at §C6.13 (lines 6900 to 6905 on disk) and §C6.17 (line 7594 on disk). Upheld. Correction: §C6.17
reads *"which a schema matcher shaped in the dataset the paper describes, the held record not shown to be independent of
it (§C6.13)"*. Kind: second (wording).

**Z11.** Checked at M-S74 (c) (lines 7421 to 7424 on disk) and M-S73's *Falsifier* (lines 7320 to 7323 on disk). Upheld.
Correction: the last *Falsifier* item reads *"a value of (c) published without M-S10's bound or without §C6.13's bound
on the schema annotations"*. Kind: second (the wording of a falsifier).

## The stop condition

Two findings are of the first kind (Z1, Z2), so a sixth reader is owed under the ruling of 21:23. It is given the
corrections of this file (the changes between blob `50dc34d850…` and the corrected file, less the banner and §C6.18),
with these findings and answers, the same text and files as the fifth reader, and the objects these corrections cite
beyond them: M-S1 and M-S9, and the held schema clone's `doc/Annotation.md` and `doc/Internal.md` at its pin.

## The self-check of the ruling of 21:23

The passages of the portion and of §0 that cite or restate what was changed, found by line number with a script over
the container copy (the phrases *first phrase beginning*, *question (4)*, *person's judgment*, *matcher shaped*, *pieces
run as several*, *one notated voice*, *working spans of a graded*, *local peak*) and read with the Read tool: M-S74 (b),
its *Premise*, *Falsifier* and *Source class*; §C6.13's paragraph on the two program-made records and its derivation
paragraph; §C6.17's conventions paragraph and question (4); the §0 row *change point, slice, working span* (line 197);
§C6.18. Corrected where they no longer agreed: the banner's clause and the five *Status* lines (five readers, a sixth
owed); §C6.13's derivation paragraph (what this sitting read); the bound's sentence in §C6.13 (its ground widened to the
held record's suggestions); §C6.18. The others agree: the §0 row uses *working span* in the L0/L1 specification's sense,
which the Z2 correction keeps; question (4) is what the Z5 correction restates; §C6.18's paragraph on the fourth reader
records that sitting's answers, the Y2 rule among them, and stays as the record of the checking.

## Not acted on, recorded

From Z6, a question about a ratified statement, not this portion: MP-3 (b) and (c) fix no candidate or principal
outcome at the voice's first onset with a strength in a working span, at its last onset there, and, for the picker, at
its first strength. What MP-3 publishes there is the implementation's choice until MP-3 decides it. This is carried in
the progress file for the user to place; nothing in MP-3 is changed. The question of 2026-12-14 about M-S47 and an
opening upbeat (the fourth answers file, *Not acted on*) stands as carried.

## Errors of this sitting

One, not one of the seven tells of 2026-08-15. To count the corrected *Status* lines, `grep -c` was run on the
container copy of the measurement-design file, which the progress file's reading rule bars for container copies too;
the same count had already been printed by the Python script that made the replacement. Nothing was written by it.
