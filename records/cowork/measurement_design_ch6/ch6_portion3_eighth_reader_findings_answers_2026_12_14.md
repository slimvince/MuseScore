# Answers to the eighth fresh reader's findings: Chapter 6, voice-leading portion

Cowork, 2026-12-14, model `claude-opus-5-5`, the session started 12:35 on `records/cowork/progress.md` ("Next", item 1).
The findings: `ch6_portion3_eighth_reader_findings_2026_12_14.md` beside this file. The text the reader checked is the
measurement-design specification at blob `bc08338ecb…`; the file found on disk, blob `58dce5fa16…`, differs from it at
the banner's line 28, the five *Status* lines and §C6.18 only [checked: `git diff -U0` of the two blobs, after `git
hash-object -w` of the file as found], so the reader's line numbers are also those of the file as found. Each answer
gives the object the finding was checked at, the verdict, the correction and the finding's kind under the rulings log's
entry of 2026-12-13, 21:23: **first** where the correction changes what is graded, by which value, on which pieces, or
what is adopted or not adopted; **second** otherwise.

**S1.** Checked at §C6.13's admission paragraph (lines 6914 to 6928) and M-S74 (c)'s first sentences and *Values*
(lines 7491 to 7494 and 7514 to 7519). Upheld. Precision for a schema is formed over every movement whose annotation
holds a file, and nothing said how an instance of the analysis counts where it meets an annotated entry that is not
admitted; read as written, it counts as unmatched, so precision falls by the entries the admission rule leaves out,
which are evidence of nothing about that instance. The text already treats a missing file that way (lines 7517 to
7519). Correction: in §C6.13 and in M-S74 (c), precision's matching is run over the admitted and the not-admitted
entries together; an instance of the analysis paired with an admitted entry is matched, one paired with an entry not
admitted counts neither as matched nor as unmatched, and those instances are counted and published; recall and recall
over stages are formed over the admitted entries alone [reading; the user's to correct]. The *Falsifier* follows.
Kind: **first** (which instances of the analysis are graded as unmatched in precision).

**S2.** Checked at §C6.13 (lines 6903 to 6922) and the 2020 paper, PDF pp. 2 and 3, Table 1 and §3.2, as the seventh
answers file and §C6.13 record them. Upheld. The paper gives a count for each subtype and says the dataset is on
GitHub; it lists no entry. So *"the build shows that the publication counts it"* named no way of showing it, and an
equal count in a subtype shows nothing about which entries are counted. Correction: §C6.13 says the publication lists
no entry and that an equal count does not show the same entries [reading]; an entry is shown to be one the publication
counts only where the build finds, in the repository's history, a state made no later than the publication's date
whose counts equal Table 1's in each of the twenty subtypes, with no entry outside them, and finds the same entry in
that state (the same notes selected for the same variant in the same piece's file); that state is then read as the
dataset the paper counts, which the paper does not itself say [reading; the user's to correct]; where no such state is
found, no entry is shown to be counted. The method and objects are still declared and pinned before the run, the
history fetched whole if read. Kind: **first** (which entries of the held record are graded).

**S3.** Checked at M-S9 (a) (lines 488 to 490) and §C6.13 (lines 6918 to 6922). Upheld. The seventh sitting's
*"the repository's own record"* put a wider object in place of M-S9 (a)'s *"the annotation's own record"* without
saying so. Correction: M-S9 (a)'s object is restored, and §C6.13 says how it is read for this record: the entry's file
and what is recorded with that file, not a name found elsewhere in the repository, such as a list of contributors or
its documentation [reading; the user's to correct]; at the pin the files name no analyst and a commit is not read as
naming one, so no entry is admitted by its analyst unless the build finds one named in such a record, declared and
pinned. Kind: **first** (which entries are admitted).

**S4.** Checked at `FRAMEWORK.md` C-8 (lines 201 to 204), the L0/L1 specification's S-53, its *Falsifier* and the six
clauses beside it (lines 1641 to 1675), and M-S74 (b) and its *Premise* (lines 7424 to 7445 and 7566 to 7574).
Upheld. C-8 has a layer that needs more music request an extension, and clause (v) gives the decision to enlarge, the
increment and the stop test to the requester, as against L0 and L1; nothing in M-S74 (b) said whether a graded run
serves such a request. If it did, a span's end would be set by what a layer computes, which the pinned rule is barred
from reading, and the beginnings left out would depend on the analysis's output. Correction: in M-S74 (b), in a graded
run the working spans are the ones the rule places and no other; no request to extend is served, and the requests
made are counted and published for each span; clause (v) divides the decision between the requester and L0 and L1, and
whether a graded run serves a request is the measurement's [reading; the user's to correct]. The *Premise*'s
false-negative path says so and adds that the count of requests shows how often a graded run's layer asked for more
music than it was given. The *Falsifier* follows. Kind: **first** (which spans are graded, and so which ground-truth
beginnings the working-span rule leaves out).

**S5.** Checked at row 2, `docs/research_papers/PearceMW08.pdf`, p. 92 (PDF p. 4), at the page image: the sentence
before the formula (*"a threshold based on the linearly weighted mean and standard deviation of all notes preceding
it"*) and the formula itself; MP-3 (c) (axis specification lines 565 to 567). Upheld. The printed spread is the square
root of Σ (w_i S_i − S̄_w)² / Σ w_i. The weighted standard deviation the words name is the square root of Σ w_i (S_i −
S̄_w)² / Σ w_i. The two agree only when every weight is the same; the printed one changes when every weight is
multiplied by one number and the other does not. Row 2's words and MP-3 (c)'s *"k weighted standard deviations"* name
the second, the print is the first, and nothing read says which governs; the seventh sitting's *"the form of the spread
is fixed, by row 2's print"* chose the print without saying so. Correction: M-S74 (b) states the two forms, says the
form is not fixed [reading], and adds the form to what the implementation's pinned rule settles; the pinned rule takes
one of the two forms and says which [reading; the user's to correct]. The *Falsifier* follows. The hand-worked check's
expected answer at the picker's test was already the pinned rule's at every strength, the weights being unfixed; it is
unchanged. Kind: **first** (which principal boundaries are graded).

**S6.** Checked at the same page and at the axis specification's table of terms (*Simple Picker*, line 493: *"Row 2's
peak-picking rule (p. 92), with its one parameter k"*). Upheld in part. The text quoted *"linearly weighted"* and did
not read it, so the pinned rule was free to choose any weights and still be published as row 2's rule. The page does
not define the phrase; its common reading, as in a linearly weighted mean, is weights that change linearly with a
note's position. That limits their form and fixes neither the slope, nor its sign, nor, for the printed spread, their
scale. The reader's example does not hold: equal weights are a linear function of position with a slope of zero, so
they are not excluded by that reading; whether the authors' phrase admits a slope of zero is not settled by the page.
Correction: M-S74 (b) reads the phrase so [reading; the user's to correct], and the pinned rule's weights are a linear
function of a note's position among the notes before *n*, the rule stating the function's constant term and slope and
saying whether the slope is zero. The *Falsifier* follows. Kind: **first** (it limits the weights the pinned rule may
choose, and so which principal boundaries are graded).

**S7.** Checked at the held schema clone, at commit `76f810a1a5…`, by a script of this sitting that read every JSON file
under `data/` with one `git cat-file --batch` and, for the 865 that hold `instances`, gave the path and type of every
value and the form of every string (letters and digits classed). Found: 865 files, all with the fields `instances`,
`piece` and `schema` and no other; every `piece` value the letter K and two numbers joined by a hyphen; every `schema`
value words and a number joined by points (266, 383 and 216 values of the three forms); every value inside the
instance lists a string, the word *note* followed by a number (2135 of them), nested as a list of stages each holding a
list; five stages empty; 747 files with no instance; 273 instance entries. Upheld: the seventh sitting's script, as
relayed, checked the fields, not their values. Correction: the claim is now made at the object that carries it, in
§C6.13. Kind: second (a checked claim's wording and object; the admission does not rest on it).

**S8.** Checked at M-S74 (b) (lines 7424 to 7426) and the *Premise* (lines 7572 to 7574). Upheld. The working-span rule
leaves out a beginning at or before the voice's first onset in its working span, not only at the span's start.
Correction: the *Premise* says the count shows how many ground-truth beginnings fall at or before a voice's first onset
in a working span of the graded runs. Kind: second (the wording of a declared premise).

## The stop condition

Six upheld findings are of the first kind (S1 to S6), so a ninth reader is owed under the ruling of 21:23. It is given
the corrections of this file only: the changes between blob `bc08338ecb…` and the corrected file, less the banner and
§C6.18, with these findings and answers, the same text and files as the eighth reader, and the objects these
corrections cite beyond them: none beyond what the eighth reader was given, the clone's annotation files at the pin
excepted, whose check this file records.

## The self-check of the ruling of 21:23

The passages of the portion (§C6.13 to §C6.18) and of §0 that cite or restate what was changed, found by line number
with a script over the container copy (the phrases *M-S9 (a)*, *admit*, *not admitted*, *precision*, *extend*,
*extension*, *request*, *spread*, *weight*, *linearly*, *standard deviation*, *Simple Picker*, *span start*, *first
onset*, *annotator*, *own record*, *publication counts*, *Table 1*, *273*, *snapshot*): §0's rows *provenance class*,
*independent source*, *fact-gate* and *the church-mode increment*; §C6.13's admission paragraph, its paragraph on the
two program-made records, its paragraph on the values the portion forms, its first reading and its derivation
paragraph; M-S70 to M-S73's uses of *precision*, *weight* and *admit*; M-S74 (b), (c), *Defense*, *Source class*,
*Premise* and *Falsifier*; §C6.16's list of what was read for it; §C6.17's conventions paragraph, its correction from
M-S1 and its question (4); §C6.18. Corrected where they no longer agreed: the banner's clause and the five *Status*
lines (eight readers, a ninth owed); §C6.13's derivation paragraph (this sitting's reads); M-S74 (b)'s sentence on what
every principal boundary and rival rests on (*spread and weights*); M-S74 (c)'s first sentences (how an instance at an
entry not admitted counts); M-S74's *Premise* and *Falsifier*; §C6.17's conventions paragraph, which lists where
convention 5 is applied and now names, at M-S74 (c), the entries not admitted and the instances paired with them;
§C6.18. The others agree: §0's rows use *admit*, *own records*, *extension*, *weight* and *precision* for other things;
§C6.16 names the precision draft only as a file read; the
paragraph on the values the portion forms names (c)'s instance and stage values, which still exist; M-S70 to M-S73's
uses are of their own values, of L2's combination weights and of admitting a candidate by measurement; question (4) asks whether the outgoing design's counts at the pin and at the
paper's snapshot reproduce, which this file does not decide (the state S2's correction asks the build to find is not
read here as that snapshot); M-S74's *Source class* already names C-8, the clauses beside S-53 and row 2's p. 92.

## Not acted on, recorded

For the user, on MP-3 (a ratified statement, not this portion). Question (2) under the progress file's *State* widens:
MP-3 (c) names neither the weights nor which form of the spread is meant, the printed one or the weighted standard
deviation the words name, and the two differ unless every weight is the same. Until MP-3 decides both, the principal
set of (c) and the rivals of (d) are the pinned rule's at every onset. Nothing in MP-3 is changed. Where the authors
fix these, if anywhere, was not looked for: their later papers or their own code might print the weights, and none
was searched for or read.

For the user, the readings this sitting adds for the ratification surface: M-S9 (a)'s *annotation's own record* read
as the entry's file and what is recorded with it; an entry shown counted only through a dated state of the history
with Table 1's counts; an instance at an entry not admitted counted in precision neither way; no request to extend a
working span served in a graded run; the spread one of two forms; *linearly weighted* read as weights linear in
position, a slope of zero among them.

## Errors of this sitting

Two, neither one of the seven tells of 2026-08-15, both caught before landing. (1) A script that replaced the
*Status* lines' clause also aimed at the banner, whose clause is broken across two lines, and missed it; the count of
replacements showed it, and the banner was corrected by hand. (2) The first draft of the S3 correction said an entry
could enter by *"some other object of that record"* without saying what that record is read as; rewritten before
landing to say it.
