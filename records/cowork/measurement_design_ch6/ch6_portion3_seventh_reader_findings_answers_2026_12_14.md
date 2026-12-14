# Answers to the seventh fresh reader's findings: Chapter 6, voice-leading portion

Cowork, 2026-12-14, model `claude-fable-5-2`, the session started 11:54 on `records/cowork/progress.md` ("Next", item 1).
The findings: `ch6_portion3_seventh_reader_findings_2026_12_14.md` beside this file. The text the reader checked is the
measurement-design specification at blob `4ffa39d375…`; the file found on disk, blob `d5d0bd3bd0…`, differs from it at
the banner's line 28, the five *Status* lines and §C6.18 only [checked: `git diff -U0` of the two blobs, after `git
hash-object -w` of the file as found], so the reader's line numbers are also those of the file as found. Each answer
gives the object the finding was checked at, the verdict, the correction, and the finding's kind under the rulings
log's entry of 2026-12-13, 21:23: **first** where the correction changes what is graded, by which value, on which
pieces, or what is adopted or not adopted; **second** otherwise.

**T1.** Checked at M-S9 (a) (lines 488 to 490); the 2020 paper, PDF pp. 2 and 3 (§3, §3.1, Table 1, §3.2 to §3.2.2)
[checked: text layer]; the held clone at commit `76f810a1a5…` by a script that lists every file under `data/` with
`git ls-tree` and reads every annotation file with `git show`; Academia's census output
(`q5-census-schema-annotations-output.txt`), read whole; the clone's `README.md`, `git log -1`, `git rev-list --count`,
`git remote -v` and `.git/shallow`; `doc/Annotation.md` as written out beside the findings. What the script found: 865
annotation files, all under `mozart_sonatas`, each holding the fields `instances`, `piece` and `schema` and no other;
273 instance entries in 25 variant folders, every folder a two-voice variant; counts per folder equal to the census
output's, row by row. Against Table 1, read as twenty counts that sum to 244 (a count in parentheses being the `.min`
subtype's): eleven subtypes hold Table 1's count, nine hold more (`fenaroli.2` 16 against 10, `fenaroli.2.min` 8
against 3, `fenaroli.2.flipped` 49 against 43, `fenaroli.2.flipped.min` 10 against 8, `fenaroli.2.melcanon.min` 3
against 2, `fonte.2` 51 against 49, `indugio.2` 14 against 9, `prinner.2` 33 against 32, `quiescenza.2` 47 against 46),
29 more in all; the five folders Table 1 does not list (`fenaroli.2.basscanon`, `fenaroli.2.durante`,
`fenaroli.2.durante.min`, `folia.2`, `grandcad.2`) hold no entry. The one commit held is a merge authored under the name
Christoph Finkensiep. Upheld, both parts, on a different fact from the one the reader supposed. (i) The pin holds no
entry of a schema or a variant outside Table 1's twenty, so the reader's case of three- and four-voice variants does
not arise; but it holds 29 entries more than the paper counts, and no file names an annotator, so *"each entry"* and
*"meet M-S9 (a)"* were wider than the publication reaches. (ii) The history is not held, a commit names a committer,
and the text did not say what follows. Correction: §C6.13 states the counts; says the publication names the analysts
of the entries it counts and does not reach the others; reads M-S9 (a) for this record entry by entry [reading; the
user's to correct]: an entry enters a value of M-S74 (c) only if the build shows that the publication counts it or
finds its analyst named in the repository's own record, by a method and object declared and pinned before the
measurement runs, the history fetched whole and pinned if the build reads it; a commit's author alone is not read as
naming the analyst [reading; the user's to correct]; the entries not admitted are left out, counted and published, and
if none is admitted no value is formed against the record. M-S74 (c) and its *Falsifier* say the same by pointer.
Kind: **first** (which entries of the held record are graded).

**T2.** Checked at the L0/L1 specification, S-53 and the six clauses beside it (lines 1641 to 1675), and §0, *the
analysis* (line 154). Upheld. Clause (i) says only in what a span is given, and clause (vi) shows that the record's
start and end are themselves positions the analysis publishes, so *"nothing the analysis publishes, from L0's record
up"* barred even a whole file while *"by the record's own positions alone"* barred nothing. Correction: in M-S74 (b)
the rule reads no label of the ground truth; of what the analysis holds or publishes it reads two positions only, where
the record starts and where it ends; it reads no note, rest, bar line or other event or mark of the record and nothing
a layer computes from them; so a span's edge is the record's start, its end, or a position computed from those two and
from constants the rule states, given in the record's own positions; a whole file is one such placement; the rule is
stated for every graded file alike and names no file, since a list made file by file is made by someone who has read
the file's notes [reading]. Clause (i) is cited for what it says and no more. The reasons stay as they were, reworded to
*what the analysis computes* and *an event or mark of the record*. The *Falsifier* follows. Kind: **first** (which
placements are allowed decides which ground-truth beginnings the working-span rule leaves out; a split at bar lines,
which the reader asks about, is now barred, and a split at fixed distances is allowed).

**T3.** Checked at M-S74 (b) as found (lines 7397 to 7405); M-S54's *Premise* (lines 4613 to 4617: *"which publication
grades such a moment is declared with the measurement"*); MP-2's edge rule and MP-3 (b); the convention on defenses
(`docs/rules/conventions.md` lines 105 to 115; `CLAUDE.md` line 162 [checked: `git grep` on `HEAD`]). Upheld, all three
parts. The sixth sitting's *"the earlier working span's"* has no recorded derivation, and none is written for it now,
which the convention forbids. Correction: the choice is withdrawn from the statement. The pinned rule gives each
position that lies in more than one publication to one of them, as it places the spans, stated with its reasons before
the measurement runs; the statement says that it prefers no placement and no publication, no ground for a preference
being recorded, and fixes only what the rule may read (T2). With *earlier* gone, part (ii) does not arise, and the two
sentences of part (iii) now agree: the choice is declared with the measurement, by a rule pinned before it runs, as
M-S54's *Premise* has it for a moment. U3's substance stands: which publication grades is pinned before the values.
Kind: **first** (which publication's boundaries are graded at such positions).

**T4.** Checked at MP-3 (c) (axis specification lines 565 to 567), the axis specification's table of terms (*Simple
Picker*, line 493: *"Row 2's peak-picking rule (p. 92)"*), MP-3's *Defense* (lines 583 to 586), and row 2 itself,
`docs/research_papers/PearceMW08.pdf` (Pearce, Müllensiefen and Wiggins, ISMIR 2008), p. 92, at the text layer and at
the page image; over the paper's whole text layer a script gave the line numbers of *weight*, *w_i* and *linear*, and
the one hit after the formula was read. Upheld in part. Row 2 prints the threshold: *k* times the square root of the
sum, over the notes before *n*, of the squared differences between each weighted strength and the weighted mean,
divided by the sum of the weights, plus that weighted mean. So the form of the spread is fixed by the print MP-3
points to; the reader's two forms (over the count, over one less) are neither of them the printed one, and the U8
correction was wrong to say the form was unnamed. But the paper calls the mean and the standard deviation *"linearly
weighted"* and prints no formula and no values for the weights, and MP-3 names none. So the reader's conclusion holds
on the weights: MP-3 fixes no answer for the picker's test at any strength. Correction: M-S74 (b) says so, with the
printed threshold; lists what is unfixed (the local-peak test at a voice's first and last onset with a strength in the
working span; the picker's weights; its outcome at a voice's first strength; whether the earlier strengths reach back
before a working span other than a piece's first); and has the implementation's rule for all of it declared and pinned
before the measurement runs and published with the values, every value of (b) published as resting on it. The
*Falsifier* follows. Kind: **first** (the pinning now reaches the principal set at every onset, which fixes which
published output is graded), as U5 was.

**T5.** Checked at M-S74 (b) as found (lines 7416 to 7433) and its *Falsifier* (lines 7534 to 7535). Upheld, both
parts. Correction: what is declared and pinned is *the implementation's rule*, not *what the analysis publishes*; and
in the check on hand-worked cases the expected answer is MP-3's where MP-3 fixes one and the pinned rule's where it
fixes none, the text saying that there the check shows the implementation computes its declared rule, not that the rule
is MP-3's [reading]. So the principal selection is checked before a value is used, which the *Falsifier*'s item asks.
Kind: second (the expected answers of a check on hand-worked cases), as U8 was.

**T6.** Checked at MP-2's *Statement* (lines 522 to 525), MP-3 (c), and `FRAMEWORK.md` C-8 (lines 201 to 204). Upheld.
Correction: the *Premise*'s false-negative path says that in use the analysis runs on the user's selection, extended at
a layer's request, that the strengths, candidates and principal boundaries can differ from those graded anywhere in
such a span, with the two reasons (normalization over the working span; the picker's earlier strengths), and that the
published count of beginnings left out shows only how many ground-truth beginnings fall at span starts in the graded
runs, not this difference, which is not measured. Kind: second (the wording of a declared premise).

**T7.** Checked at the 2020 paper, PDF p. 3, §3.2 to §3.2.2 (*"In order to compute all candidates of schemata for the
classifier"*; the app *"allows the user to select individual notes from the musical score"*); the chapter, printed
p. 158 (the app *"interacts with the schema matcher"*); `manual.tex` lines 107 to 111 (*"we advise you to analyze a
given piece first based on the printed score"*; *"see the instructions in the notebook"*). Upheld, all three parts.
Correction: *"computed apart"* is gone; §C6.13 now says the schema annotations are not limited to a matcher's
candidates by the 2020 paper's account of how an instance was marked, quotes *"for the classifier"*, says §3.2 to
§3.2.2 do not say whether the annotators saw the candidates, sets the chapter's account beside it, and says the two
are not reconciled and that neither, on the pages read, limits annotation to the candidates. The manual is cited as an
instruction that advises, of the same kind as the clone's documentation, and as not shown to be the 2019 text M-S74
(c) cites. The bound itself is unchanged. Kind: second (recall is still published over every admitted annotated
instance with the same bound).

**T8.** Checked by the script named under T1. Upheld; the claim is now made at the object that carries it: each of the
865 annotation files at the pin holds the fields `instances`, `piece` and `schema` and no other. Kind: second.

**T9.** Checked at §C6.13's derivation paragraph as found (lines 6988 to 6990 and 7010 to 7014) and the sixth answers
file, U4 and U12. Upheld, all three parts. Correction: M-S19 is taken out of the sixth sitting's reads (it is among the
reads before the statements); clause (i) beside S-53 is named; the paper's reads are given as *"the author line, §3 to
§3.2.2 and note 2 … (PDF pp. 1 to 3)"*; this sitting's reads are added. Kind: second (the record of the checking).

**T10.** Checked at M-S74's *Source class* (lines 7496 to 7498) against the objects M-S74 now cites. Upheld.
Correction: the *Source class* names `FRAMEWORK.md` C-8, the L0/L1 specification's S-53 with the clauses beside it, row
2's p. 92, MuseScore's code, and M-S1. Kind: second (a source class).

**T11.** Checked at MuseScore's code at commit `19188cb578…` with `git grep`: `note.h` holds no occurrence of
*duration*, in either case; it declares `playTicks()` and `playTicksFraction()` (lines 170 to 171), and
`Note::playTicksFraction` returns the chord's `actualTicks()` or, for a tied note, the span from the first tied note's
chord to the last's end (`note.cpp` lines 1193 to 1199). Upheld, both parts. Correction: the *Premise* says that
`note.h` declares no duration for a `Note`, whose sounding length is computed from its chord's ticks and its ties, with
those lines cited; and its conclusion reads *"so a movement is not left out by the entry rule because of its double
stops or held notes"*. How the held Bach solo files write such notes is still not read; it stays a premise. Kind:
second (a premise's wording and source; the entry rule is unchanged).

## The stop condition

Four upheld findings are of the first kind (T1 to T4), so an eighth reader is owed under the ruling of 21:23. It is
given the corrections of this file (the changes between blob `4ffa39d375…` and the corrected file, less the banner and
§C6.18), with these findings and answers, the same text and files as the seventh reader, and the objects these
corrections cite beyond them: row 2's p. 92 (`docs/research_papers/PearceMW08.pdf`), the axis specification's table of
terms, Table 1 of the Finkensiep paper, Academia's census output, and this sitting's relayed command output on the
clone and on MuseScore's code.

## The self-check of the ruling of 21:23

The passages of the portion and of §0 that cite or restate what was changed, found by line number with a script over
the container copy (the phrases *held clone*, *273*, *244*, *M-S9 (a)*, *matcher*, *working span*, *publication
grades*, *two publications*, *earlier working span*, *record's own positions*, *fixes no answer*, *picker*, *standard
deviation*, *spread*, *Simple Picker*, *weights*, *pinned*, *notated voice*, *one duration*, *question (4)*, *census*,
*snapshot*, *first-beginning*, *earlier strength*, *precomputed*, *independent of*, *Finkensiep*, *manual*): §C6.13's
paragraph on the two program-made records and its derivation paragraph; M-S70 (b), (c), (f) and its *Premise*; M-S71
(d); M-S72 (a) to (c) and its *Falsifier*; M-S74 (b), (c), its *Source class*, *Premise*, *Falsifier* and *Status*;
§C6.17's conventions paragraph and question (4); §C6.18; the §0 rows *change point, slice, working span* (line 197),
*value mass* (line 230), *mass bin* (line 233), *matched change set* (line 245) and *chordal-voice duration* (line
248). Corrected where they no longer agreed: the banner's clause and the five *Status* lines (seven readers, an eighth
owed); §C6.13's derivation paragraph (T9); M-S74 (b)'s sentence on what the selection is checked against (*"the whole
sets MP-3 (b) to (d) define"*, MP-3 no longer being said to fix the principal set); M-S74 (c)'s opening (the entries
that enter); M-S74's *Source class* and *Falsifier*; §C6.18. The others agree: M-S74 (c)'s bound and §C6.17's
conventions paragraph state the bound §C6.13 still states; question (4) asks whether the outgoing design's counts
reproduce, which §C6.13 still leaves to it (the count at the pin, 273, is now reproduced by this sitting's script and
by Academia's census; the count at the paper's snapshot cannot be on a clone of one commit); M-S74 (c)'s census
citation (line 28 of the output, five stage entries with no note) reads as cited; the §0 rows and the passages of
M-S70 to M-S72 use *pinned*, *working span* and *notated voice* for other things and restate nothing changed. The sixth
reader's paragraph in §C6.18 keeps the sixth sitting's wording (*"not bounded by the matcher's reach by that
account"*, *"the earlier working span's"*) as the record of that sitting; the seventh reader's paragraph records what
replaced it.

## Not acted on, recorded

For the user, on MP-3 (a ratified statement, not this portion). MP-3 (c) points to row 2's Simple Picker. Row 2's
p. 92 prints the threshold with a *"linearly weighted"* mean and standard deviation and prints no weights; MP-3 names
none. So the principal set of MP-3 (c), and with it the rivals of (d), is not determined at any onset until the weights
are decided. This replaces the narrower point carried from the sixth answers file (*"the spread's form being
unnamed, at its second"*): the form is printed, the weights are not. The other points carried stand: no outcome fixed
at a voice's first onset with a strength in a working span and at its last onset there; none at the picker's first
strength; and whether the earlier strengths reach back before the working span. Nothing in MP-3 is changed. The
question about M-S47 and an opening upbeat (the fourth answers file) stands as carried.

Observed and not acted on: row 2's printed threshold subtracts the weighted mean from the weighted strength *w_i S_i*,
not from the strength *S_i*, so its value depends on the scale of the weights and not only on their proportions. It
is read as printed; whether that is the authors' intent is not established here.

Observed and not acted on: at the pin the schema repository holds 29 entries more than the paper's Table 1, in nine
subtypes. Whether they were added after the publication, or the paper counted an earlier or a filtered state, is not
established: the clone holds one commit.

## Errors of this sitting

Two, neither one of the seven tells of 2026-08-15. (1) A Python script printed the text of twelve lines of the
container copy of the measurement-design specification (lines 7119 to 7123, 7151 to 7153, 7202 to 7204 and 7313 to
7315) during the self-check; the progress file's reading rule allows such a script to print line numbers only. The
lines were not read again with the Read tool; they restate nothing changed, and nothing was written by the script. It
is the same kind as the fifth and sixth sittings' errors. (2) The first draft of the T1 correction said that the
clone's instructions do not say a file's committer is its analyst; `doc/Annotation.md` does tell each annotator to
commit their own files. Found in this sitting's own check of its writing before landing and corrected: the text now
says that the instructions are instructions and not a record of who committed which entry.
