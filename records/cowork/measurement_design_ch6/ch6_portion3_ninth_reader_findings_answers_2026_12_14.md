# Answers to the ninth fresh reader's findings: Chapter 6, voice-leading portion

Cowork, 2026-12-14, model `claude-opus-5-5`, the session started 12:56 on `records/cowork/progress.md` ("Next", item 1).
The findings: `ch6_portion3_ninth_reader_findings_2026_12_14.md` beside this file. The text the reader checked is the
measurement-design specification at blob `ddc9a1af3b…`, which the file on disk equaled at this session's start
[checked: `git hash-object`]; the reader's line numbers are that blob's. Each answer gives the object the finding was
checked at, the verdict, the correction and the finding's kind under the rulings log's entry of 2026-12-13, 21:23:
**first** where the correction changes what is graded, by which value, on which pieces, or what is adopted or not
adopted; **second** otherwise.

**R1.** Checked at M-S74 (c)'s matching paragraph and *Values* (lines 7548 to 7564) and §C6.13 (lines 6943 to 6948).
Upheld. The S1 correction set precision's matching over admitted and not-admitted entries together and said only that
recall is formed over the admitted entries, leaving open whether recall over instances takes that matching or one of
its own; the reader's example shows the two differ. Correction: both matchings of (c), over instances and over stages,
are run over the admitted and the not-admitted entries together; precision and recall over instances come from the one
matching over instances; recall over instances and over stages count the admitted entries and their stages alone, one
being found only where its matching pairs it [reading; the user's to correct]. The not-admitted entry is an annotated
place: where the analysis's instance lies nearer to it, that instance is its, and the admitted entry is not found. §C6.13
says the same in brief; the *Falsifier* follows. Kind: **first** (which annotated entries count as found).

**R2.** Checked at §C6.13 (lines 6927 to 6934), the 2020 paper's p. 1 (its footer names the conference, *"Montréal,
Canada, 2020"*, and no day; a search of the text layer of pp. 1 to 7 for *2020*, *Montr* and *October* found no
other date of the paper's own, a reference's visit date of 07/29/2020 aside [checked: the text layer]) and
the clone's `doc/Internal.md` (lines 13 to 14 and 41 of the copy: the MusicXML files are generated and *"augmented with
note IDs"* by a tool). Upheld, all three parts. Correction: (a) a qualifying state is made no later than the end of
2020, the year the paper prints [checked]; (b) where more than one state qualifies, an entry is shown only if it is found
in every one of them; (c) *the same notes* are the notes of the score that each note ID names in the MusicXML file of
its own state, and an entry whose notes cannot be resolved so, at the pin and in a qualifying state, is not shown to be
counted [reading; the user's to correct]. Kind: **first** (which entries are admitted).

**R3.** Checked at M-S9 (a) (lines 488 to 490), §C6.13 (lines 6934 to 6942) and the clone's `doc/Annotation.md` (lines 30
to 36: the annotator commits and writes the commit's summary). Upheld. *What is recorded with that file* could take in
the history, and the text barred only *a commit's author alone*. A commit's message is written by whoever commits, as
its author is; neither is a record that the committer made the entry. Correction: the annotation's own record is read
as the entry's file and any file of the dataset that names, for that entry or that file, who made it; not the
repository's history, neither a commit's author nor its message [reading; the user's to correct]. Kind: **first**
(which entries can be admitted by a named analyst).

**R4.** Checked at the relayed output's part A and by a new script of this sitting over the clone's objects at the pin
(part D of the same file, appended after the findings): of the 865 files, every `piece` value matches `K` followed by
a number, a hyphen and a number; every one of the 2135 values in the instance lists matches the word `note` followed by
a number; every `schema` value equals the name of the folder that holds its file, the 25 distinct values all variant
names. Upheld: a check of forms could not show the letters. Correction: the [checked] mark now names this test. Kind:
second (a checked claim's object; the admission does not rest on it).

**R5.** Checked at clause (v) beside S-53 (L0/L1 specification, lines 1668 to 1669). Upheld: *"divides"* misdescribes a
clause that gives the whole decision to the requester. Correction: clause (v) gives the decision to the requester as
against L0 and L1 and does not say whether a graded run serves a request, which is the measurement's to say. Kind:
second.

**R6.** Checked at row 2, p. 92 (PDF p. 4), the formula. Upheld: with every weight equal to *c*, the printed spread is
√(Σ (c S_i − S̄)² / (N c)), the weighted standard deviation only where *c* is one; the reader's example (S = (0, 1),
w = (2, 2): about 0.79 against 0.5) was recomputed and holds. The eighth answers file and the last progress file wrote
the same error (*"unless every weight is the same"*). Correction: *"unless every weight is one"*. Kind: second.

**R7.** Checked at row 2, p. 92, and MP-3 (c) (axis specification lines 565 to 567). Upheld: neither prints a formula
for the words, and weighted standard deviations with a corrected divisor are also in use. Correction: the words are
*read as* naming the form with the weights' own sum as divisor and no correction [reading]. Kind: second.

**R8.** Checked at M-S74 (b) (lines 7501 to 7516). Upheld: a slope of zero is allowed while the page does not settle
whether its phrase admits one. Correction: values under a rule whose slope is zero are published with that bound
beside them [reading; the user's to correct]; the *Falsifier* follows. Barring a slope of zero is not chosen: nothing
read gives a ground for it. Kind: second (a bound beside a value; what is graded is unchanged).

**R9.** Checked at row 2's formula and M-S74 (b) (lines 7501 to 7516). Upheld: a linear function with a slope other than
zero, over a voice of enough onsets, reaches zero or below, and then the threshold has no value. Correction: every
weight is above zero at every onset the sums reach in the graded runs, so the sum of the weights is above zero and the
threshold has a value [reading; the user's to correct]; the *Falsifier* follows. Kind: **first** (it limits the weights
the pinned rule may choose).

**R10.** Checked at MP-1 (axis specification lines 501 to 502: the voice's first onset has no strength), MP-3 (c) and
M-S74 (b). Upheld. Correction: the sums run over the voice's onsets before *n* that carry a strength, as far back as the
rule reaches [reading: MP-3 (c) reads the voice's earlier strengths]; the weights are a linear function of an onset's
position among those onsets, the rule stating where position is counted from and in what unit. Kind: second (what the
declaration states; nothing it may choose is barred).

**R11.** Checked at M-S74 (b) (lines 7446 to 7455) and the *Premise* (lines 7618 to 7619). Upheld. Correction: *"in the
working span whose publication grades them"*. Kind: second.

## The stop condition

Four upheld findings are of the first kind (R1, R2, R3, R9), so a tenth reader is owed under the ruling of 21:23,
given the corrections of this file only (the changes from blob `ddc9a1af3b…` to the corrected file, less the banner and
§C6.18), with these findings and answers, the same files as the ninth reader, and part D of the relayed output, which
these corrections cite beyond them.

## The self-check of the ruling of 21:23

The passages of §0 and of §C6.13 to §C6.18 that cite or restate what was changed, found by line number with a script
over the container copy (the phrases *every weight is the same*, *note's position*, *linearly*, *recall over stages*,
*recall over instances*, *commit's author*, *own record*, *recorded with*, *divides*, *same notes*, *slope*,
*admitted entries*, *neither as matched*, *form of the spread*, *weighted standard deviation*, *unmatched*, *extend*,
*first onset in a*, *span starts*): §0's row *own records*; §C6.13's admission paragraph and derivation paragraph;
M-S74 (b), (c), *Premise* and *Falsifier*; §C6.17's conventions paragraph; §C6.18. Corrected where they no longer
agreed: the banner's clause and the five *Status* lines (nine readers, a tenth owed); §C6.13's derivation paragraph
(this sitting's reads); M-S74's *Falsifier*; §C6.18. The others agree: §0's *own records* is another matter; *"a
note's position"* stands in the reading of row 2's phrase, about the paper's notes, and the rule's terms are now an
onset's position; §C6.17's conventions paragraph still names, at M-S74 (c), the entries not admitted and the instances
paired with them; §C6.18's earlier entries record what earlier sittings wrote and are not changed.

## Not acted on, recorded

The error R6 found stands in two records this sitting does not rewrite: the eighth answers file (S5) and its §C6.18
entry, which say the two forms agree when every weight is the same. Both are records of what that sitting found; the
correction stands here and in the specification. The progress file's question (2) is corrected in its next version.

## Errors of this sitting

Three, none one of the seven tells of 2026-08-15. (1) and (2): before the reader was run, the sitting read the
eighth reader's diff and lines of the measurement-design file with `grep` in the container shell, against the
working-tree read rule of `records/cowork/progress.md` (its lines 8 to 9), which bars `grep` on container copies too;
content was printed. Nothing was written from those reads, and every later search printed line numbers only, through
Python. (3) The first draft of the R2 answer said no other date is printed on the paper's pages, wider than the search
that was run (three strings); narrowed before landing.
