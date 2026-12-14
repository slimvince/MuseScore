# Answers to the fourth fresh reader's findings: Chapter 6, voice-leading portion

Cowork, 2026-12-14, model `claude-opus-5-5`, the session started 10:32 on `records/cowork/progress.md` ("Next", item 1).
The findings: `ch6_portion3_fourth_reader_findings_2026_12_14.md` beside this file. The text the reader checked is the
measurement-design specification at blob `3b0912c1fc…`; the file found on disk, blob `fa7f7b5f99…`, differs from it at
the banner's line 28, the five *Status* lines and §C6.18 only [checked: `git diff -U0` of the two blobs, after `git
hash-object -w` of the file as found]. The reader's line numbers are that blob's; on disk they run one to five lines
later after line 7088. Each answer gives the object the finding was checked at, the verdict, the correction, and the
finding's kind under the rulings log's entry of 2026-12-13, 21:23: **first** where the correction changes what is
graded, by which value, on which pieces, or what is adopted or not adopted; **second** otherwise.

**Y1.** Checked at MP-1 (axis specification lines 501 to 502: *"The first onset of a voice in the working span has no
preceding note and carries no strength"*), MP-2 (lines 522 to 527: normalized *"over the working span of the voice"*,
the edge rule *"within the working span"*) and MP-3 (a) (line 563); at `FRAMEWORK.md` C-8 (lines 201 to 204: the
analysis runs on the user's selection, whole-score analysis *"the degenerate case"*); at the L0/L1 specification's S-53
(lines 1641 to 1646: *"the working span is the only thing a caller supplies beyond L0"*) and OQ-1 (lines 1719 to 1727);
and at the measurement-design file's §0 row *working span* (line 197), M-S54 (e) (lines 4583 to 4588) and M-S54's
*Premise* (lines 4613 to 4617). Upheld. No statement of the measurement-design file makes a graded piece one working
span [checked: each passage of the file that names a working span, found by a script and read]; M-S54 (e) already sets *"masses from many working spans and pieces"* against agreement, and M-S54's *Premise*
treats a moment lying in two working spans' publications and declares *"which publication grades such a moment"* with
the measurement. So the voice's first onset in every working span, not only the piece's, carries no strength.
Correction: in M-S74 (b), a phrase beginning at or before the voice's first onset in the working span whose
publication grades that position is not counted, MP-3 publishing no strength there and every strength being formed
and normalized within one working span; which working spans a graded run supplies, and which publication grades a
position, are declared with the measurement, as M-S54's *Premise* declares it for a moment [reading]. The rule does
not make a piece one working span, which would decide for the measurement what the caller supplies (S-53) and which
M-S54 does not assume. The *Falsifier* names the rule per working span. Kind: first (the ground-truth boundary set and
the recall's denominator wherever a graded piece is run as more than one working span).

**Y2.** Checked at M-S47 (b) (lines 3582 to 3584: `{` *"is a phrase beginning at its position"*), the §0 row
*annotation* (line 150: each label with *"the moment in the piece where the label starts"*) and MP-3 (b) (axis
specification line 564: *s_n > s_{n−1}*). Upheld, and the correction is made so that it does not rest on where the
held files place their first `{`. The piece's first phrase beginning follows no phrase, so it is no boundary between
two phrases wherever it stands; under X2's correction it was left out only when it stood at or before the voice's first
onset. Correction: M-S74 (b) does not count the piece's first phrase beginning, wherever it stands, the voice's notes
before it, an opening upbeat among them, being read as belonging to the piece's first phrase [reading]; where it stands
at the piece's start instant this is M-S47 (a)'s rule. A file enters only if it writes at least one phrase beginning
counted under the rules. The *Falsifier* adds the piece's first phrase beginning counted. How the held Bach solo files
place their first `{`, which the last progress file asked to read where possible, is therefore not read: the rule
gives the same set either way. A phrase beginning at the voice's second onset in a working span stays counted: it is a
boundary between two phrases, and whether MP-3 (b)'s strict test can make that onset a local peak, with no strength
before it, is a property of the method that the recall should show, not one the ground truth should hide [reading].
Kind: first (the ground-truth set and the recall on pieces with an opening upbeat).

**Y3.** Checked at M-S47 (b) (lines 3582 to 3584), the §0 row *annotation* (line 150), M-S74's *Premise* (lines 7431 to
7433 on disk before this correction) and MP-3 (axis specification lines 577 to 578: *"A boundary lies before its
onset"*). Upheld: the rule assumes that a `{` stands at the onset of the next phrase's first note in the voice, and
that premise was neither declared nor given its false-negative path. Correction: M-S74's *Premise* gains, for (b), that
premise, with the false-negative path the reader names (a phrase opening with an upbeat under the previous label's
chord, its `{` later than its first note, MP-3's boundary lying before the upbeat and matched only at a wider tolerance
or not at all), shown by M-S47 (e)'s signed offsets per tolerance; the existing premise is marked (c). The ground-truth
position is unchanged. Kind: second (a premise declared; no value, piece or adoption changes).

**Y4.** Checked at M-S74 (b) (lines 7339 to 7341 of the reader's blob), M-S72 (c) (lines 7213 to 7216 on disk: the
Bach solo pieces are *"pieces for one solo instrument"*, and *"Where a notated voice there sounds several notes at once,
the chordal-voice duration of (b) separates it"*) and MP-5 (axis specification lines 639 to 645: a strength is
published at a chordal onset, the pitch quantity left out, with the mark *pitch left out (chordal)*). Upheld: the
three readings give three sets. Correction: the restriction is read at the notated voice. A Bach solo movement enters
only if it is written in one notated voice; the onsets at which that voice sounds several notes at once are graded with
the rest, their strengths by MP-5's rule; the values are published over all entering movements and, beside them and
never in their place, over the movements in which the voice sounds one note at every onset (the reader's reading (i)),
so that what the chordal onsets do to the values is seen; a movement written in several notated voices is left out,
counted and published, its marks being the texture's [reading: M-S72 (c) reads these pieces as notated voices that
sound several notes at once in places, and MP-5 publishes a strength there]. Readings (ii) and (iii) are not taken:
each would need a rule restricting the analysis's boundaries over which precision is formed, which no statement gives,
and reading (i) alone, as the only set, would leave out a movement for one double stop. This agrees with the X3
correction's hand-worked check by MP-5's rule. The *Falsifier* adds a movement written in several notated voices
graded, and the single-note values published in place of the values over all entering movements. Kind: first (which
movements, and so which boundaries, are graded).

**Y5.** Checked at MP-3 (b) to (d) (axis specification lines 564 to 567) and MP-3's *Falsifier* (lines 596 to 597).
Upheld: the falsifier tests one direction of each set. Correction: the hand-worked check of M-S74 (b) holds the
selection to the whole sets MP-3 (b) to (d) fix (every local peak, and nothing else, a candidate; every candidate that
passes the picker at the declared *k*, and no other, a principal boundary; the other candidates rivals), and says that
MP-3's own falsifier would pass a computation that drops boundaries. The heading's *"their computation checked first"*
now matches the check. Kind: second (expected answers added to an oracle check; no value, piece or adoption changes).

**Y6.** Checked by a script over the corrected container copy that compared, for each of M-S70 to M-S74, every
statement identifier its text cites (MP, SP, PW, VC, L2-S, L3-S, M-S, and shape statements, ranges expanded) with those
its *Source class* line lists. Upheld, and wider than reported: besides MP-6, shape statement 6, PW-2 and L2-S24, M-S71
cites PW-1 and VC-1 (lines 7109 to 7110 on disk, in (a)) and listed neither; M-S70 cites shape statements 6 and 7
(lines 6993 and 7068) and listed neither; M-S74 cites shape statements 4 to 7 (line 7326) and listed 6 and 7. M-S72 and
M-S73 agree. Correction: M-S70's line adds shape statements 6 and 7; M-S71's adds MP-6, PW-1, PW-2, VC-1, shape
statement 6 and L2-S24; M-S74's reads *"shape statements 4 to 7"*. The script also shows M-S74's line listing SP-1 to
SP-3, which its text does not cite; a *Source class* may name a source the statement is derived from without quoting
it, and these are left. Kind: second (a record of sources).

**Y7.** Checked at M-S74 (c) (line 7403 on disk before this correction), M-S74's *Falsifier*, and M-S70's *Falsifier*
(lines 7095 to 7100). Upheld. Correction: M-S74's *Falsifier* adds a value of (c) published without §C6.13's bound on
the schema annotations. Kind: second (the wording of a falsifier).

**Y8.** Checked at `q5-neuwirth-2023-musical-schemata.pdf`, PDF pp. 11 and 12 (printed 157 and 158), read as page
images. Upheld: p. 11 identifies the dataset as Mozart's 18 piano sonatas, 54 movements, with 244 hand-annotated true
schema instances, stored in a GitHub repository (its note 24); p. 12 describes how that dataset was annotated. That the
held clone at commit `76f810a1a5…` is that dataset is not established at any object read, and §C6.17's question (4)
already asks whether the counts at the pin and at the paper's snapshot agree. Correction: §C6.13 says the app and the
matcher's role for the dataset the paper describes, cites pp. 11 and 12, and says that the held clone's being that
dataset is not established [reading]; the bound on every value of M-S74 (c) is kept, worded as the record not being
shown to be independent of a schema matcher, in §C6.13, in M-S74 (c) and its *Falsifier*, and in §C6.17's paragraph on
convention 1. The bound still attaches to every value. Kind: second (the reach of a bound's wording; the records
admitted, the values formed and the pieces are unchanged).

## The stop condition

Three findings are of the first kind (Y1, Y2, Y4), so a fifth reader is owed under the ruling of 21:23. It is given the
corrections to the statements and §C6.13 and §C6.17 (the changes between blob `3b0912c1fc…` and the corrected file,
less the banner and §C6.18), with these findings and answers, the same text and files as the fourth reader, and the
passages the corrections cite beyond them: MP-1 and MP-5, `FRAMEWORK.md` C-8, the L0/L1 specification's S-53 and OQ-1,
M-S54 (e) and its *Premise*, M-S72 (c), and pp. 11 and 12 of the Neuwirth, Finkensiep and Rohrmeier chapter.

## The self-check of the ruling of 21:23

The passages of the portion and of §0 that cite or restate what was changed, found by line number with a script over
the container copy (the phrases *one note at a time*, *single-line*, *first onset*, *M-S74 (b)*, *Bach solo*, *app for
annotat*, *matcher shaped*, *MD6-Q5-C32*, *independent of an algorithm*, *notated voices*, *phrase beginning*, *several
notes at once*, *picker*, *local peak*, *shape statement*) and read with the Read tool: the §0 rows *phrase-end
position, phrase-beginning position*, *matched-event reliability* and *stage position*; the banner's clause on this
portion; §C6.13's paragraph on the two records made with a program's help, its values list and its derivation
paragraph; M-S70 to M-S74, their *Status*, *Source class*, *Premise* and *Falsifier* lines; M-S72 (c); §C6.16 item 5;
§C6.17's conventions paragraph and question (4); §C6.18. Corrected where they no longer agreed: the banner's clause and
the five *Status* lines (four readers, a fifth owed); §C6.13's derivation paragraph (what the sitting answering the
fourth reader read); §C6.17's conventions paragraph and M-S74 (c)'s bound with its *Falsifier* item (the bound worded as
*not shown to be independent*, after Y8); §C6.18. The others agree: the §0 rows define M-S47's positions and M-S74
(c)'s stage positions, which are unchanged; M-S72 (c) is the source the Y4 correction reads; §C6.13's values list and
§C6.16 item 5 name M-S74 (b)'s values and corpora, which are unchanged; question (4) is what the Y8 correction cites.

## Not acted on, recorded

Reading Y2 raised a question about a ratified statement, not this portion: M-S47 grades phrase-beginning positions,
and if a DCML file places its first `{` after an opening upbeat, M-S47 (a) counts it while the analysis's first phrase
beginning lies at the piece's start instant and is not counted, which would leave one ground-truth beginning unmatched
in each such file. Where the held files place their first `{` is not established at any object read here, so this is a
question, not a finding; it is carried in the progress file for the user to place, and nothing in M-S47 is changed.

## Errors of this sitting

One, not one of the seven tells of 2026-08-15. A `find` over both connected folders for the Neuwirth PDF ran past the
device shell's time limit; the file was then found by listing the one folder the progress file names. Nothing was
written by it.
