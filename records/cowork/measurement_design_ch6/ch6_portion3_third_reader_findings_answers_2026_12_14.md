# Answers to the third fresh reader's findings: Chapter 6, voice-leading portion

Cowork, 2026-12-14, model `claude-opus-5-5`, the session started 10:17 on `records/cowork/progress.md` ("Next", item 1).
The findings: `ch6_portion3_third_reader_findings_2026_12_14.md` beside this file. The text the reader checked is the
measurement-design specification at blob `6fabf5bd30…`; the file found on disk, blob `1d5e0c9a46…`, differs from it at
the banner's line 28 and in §C6.18 only [checked: `git diff -U0` of the two blobs, after `git hash-object -w` of the file
as found], so the line numbers below are that blob's and the reader's. Each answer gives the object the finding was
checked at, the verdict, the correction, and the finding's kind under the rulings log's entry of 2026-12-13, 21:23:
**first** where the correction changes what is graded, by which value, on which pieces, or what is adopted or not
adopted; **second** otherwise.

**X1.** Checked at M-S47 (b) (lines 3582 to 3586), M-S47 (g) (lines 3650 to 3655) and M-S47's *Premise* (lines 3676 to
3677), which record at the DCML reference that `}` stands at the onset of the structural ending, *"typically the
cadence's ultima"*, and that what lies between `}` and the next `{` belongs to the ending phrase; the DCML reference
itself was not reopened [relayed: M-S47, checked there]. Upheld: the rule of the W11 correction assumed that a phrase
end marks the phrase's last note, which DCML's `}` does not. Correction: M-S74 (b) takes as the ground truth's
boundaries the positions of its phrase beginnings, `}{` being one; a phrase end gives no boundary of its own, since in
DCML it marks the ultima's onset and the phrase runs on to the next `{`; where a standard's end does mark the last note
and the next phrase begins at the next note, the beginning gives the same boundary [reading]. How a corpus's marks give
its beginnings is read under M-S9 at the build. A file enters only if it writes at least one phrase beginning after the
voice's first onset, as M-S47 (c) enters a file in the values of beginnings; the files left out, and the phrase ends
other than the last after which no beginning comes before the next end, are counted and published (convention 5;
#12). The clause *"not split into ends and beginnings"* goes, there being only beginnings. The *Falsifier* adds a
phrase end read as a boundary position, in place of the pair counted as two. This replaces the W11 correction's rule.
Kind: first (the ground-truth boundary set, and so the precision and recall on the Bach solo pieces).

**X2.** Checked at M-S47 (a) (lines 3577 to 3581), M-S74 (b) (line 7331) and MP-3 (a) (axis specification line 563:
*"the boundary strength at every onset of the voice after its first"*). Upheld. Correction: M-S74 (b) applies M-S47
(a)'s rule on the piece's edges: a phrase beginning at or before the voice's first onset is not counted, MP-3 publishing
no strength there, and the last phrase, which runs to the piece's end, gives no boundary at its end [reading]; under
X1's correction the last `}` gives no position in any case. The *Falsifier* adds a phrase beginning at or before the
voice's first onset counted. Kind: first (the ground-truth set and the recall's denominator).

**X3.** Checked at MP-2's *Statement* and *Falsifier* (axis specification lines 522 to 531 and 556 to 557), MP-3's
*Falsifier* (lines 596 to 598) and MP-5 (lines 639 to 645). Upheld: MP-3's falsifier tests the selection over the
strengths as published, and MP-2's falsifier is RESIDUAL. Correction: M-S74 (b)'s hand-worked cases also fix the
strength at each onset, computed by hand from L1's published quantities by MP-2's formula with its declared values and
edge rule and by MP-5's rule for a chordal voice, against the published strength, beside the selection by MP-3's
falsifier; a sentence records that MP-2's RESIDUAL falsifier asks what the strength separates, not whether it is
computed as defined. The *Falsifier* adds a boundary value used before both are checked; the *Source class* names
MP-2 to MP-6. Kind: second: it adds hand-worked cases to an oracle check of a computation and changes no value, piece
or adoption (unlike W13, which changed whether the Essen values served as that check).

**X4.** Checked at `q5-neuwirth-2023-musical-schemata.pdf`, PDF p. 12 (printed 158), the paragraphs on hybrid annotation
and on human-machine interaction, and MD6-Q5-C32 (Q5 claims line 46). Upheld: the source says the app let the
annotators take the matcher's computed instances into account or modify them, and that the matcher proposed instances
the expert had missed; it does not say annotation was limited to the matcher's instances, so *"bounded by what a
program could find"* is not established for the schema annotations. What is established is that an algorithm shaped
the record. Upheld also on precision: a record an algorithm shaped bears on every value formed against it.
Correction: §C6.13 states the two records' bounds apart: Fitsioris and Conklin's list keeps the bound of its query's
reach, on its recall (it has no precision, M-S70 (c)); the schema annotations carry, on every value, precision and
recall alike, the bound that a matcher shaped them and that how far is not measured [reading: convention 1's first
clause, read for a record an algorithm shaped; the user's to correct]; MD6-Q5-C32 is now [checked]. M-S74 (c) and
§C6.17's paragraph on convention 1 follow. Kind: second: the wording and reach of a bound published beside the values;
which records are admitted, which values are formed and on which pieces are unchanged (unlike W9, which settled whether
these records are admitted at all).

**X5.** Checked at M-S71 (b) (lines 7106 to 7113) and its *Defense* (lines 7148 to 7149), and M-S20 (c) (lines 1010 to
1013). Upheld. Correction: the *Defense* says the comparison takes M-S19's form and M-S20 (c)'s pieces and pairing,
its test values deciding as (b) states. Kind: second (wording).

**X6.** Checked at M-S72 (a) (lines 7170 to 7175) and its *Premise* (lines 7240 to 7243). Upheld. Correction: the
*Premise* and its false-negative path speak of the links to the preceding and the next note of a note's stream. Kind:
second (wording).

**X7.** Checked at M-S72 (f) (line 7223) and MP-5's rival (axis specification lines 646 to 648). Upheld. Correction:
*"the links from the chordal voice's highest note at an onset to its highest note at the voice's preceding onset and at
its next onset"*. Kind: second (wording).

**X8.** Checked at `q1-fitsioris-conklin-parallel-fifths.pdf` p. 3, Table 2: BWV 248 appears in movements 23 and 33,
and 248.23 is among the three passages M-S70 (b) now grades apart. Upheld. Correction: the example of BWV 248 is
removed from M-S70 (c); BWV 244's four chorales in Dahn's list remain as the example. The rule is unchanged. Kind:
second (a stale example).

**X9.** Checked at the same paper, pp. 3 and 4: at BWV 194 the fifths are an error of the editions (*"J. S. Bach never
intended to write parallel fifths in m. 7"*), at 248.23 they arise in a four-part reduction that leaves out an
intervening ritornello, and at 355 the editions' soprano has a wrong note. Upheld. Correction: M-S70 (b) says the three
passages are those *"whose fifths they read as not Bach's"*, with the three reasons in brief. Kind: second (wording).

**X10.** Checked at the *Source class* lines of M-S70 to M-S74 against the statements each cites in its own text, by a
script over the corrected container copy that compared the sets of statement numbers. Upheld, and wider than reported:
besides M-S59 in M-S71 and M-S72 in M-S73, M-S71 cites M-S60 ((e)), M-S70 cites M-S1 ((d), (f)), M-S72 cites M-S9
((c)), and M-S74 cites M-S28, M-S70 and M-S72 (and, after X3, MP-2 and MP-5). The second reader's answers file named all five
*Source class* lines among the passages checked, and that check did not catch these: its claim was wider than what it
established. Correction: the five lines now list every M-S statement cited (M-S71: *"M-S47 to
M-S60"*); the axis-specification and L2 statements cited were not compared (the fourth reader's Y6). Kind: second (a
record of sources).

## The stop condition

Two findings are of the first kind (X1, X2), so a fourth reader is owed under the ruling of 21:23. It is given the
corrections to the statements and §0 (the changes between blob `1d5e0c9a46…` and the corrected file, less the banner
and §C6.18), with these findings and answers and the same text and files as the third reader, together with MP-2 and
MP-5 of the axis specification and M-S47 (a) to (c), which the corrections cite.

## The self-check of the ruling of 21:23

The passages of the portion and of §0 that cite or restate what was changed, found by line number with a script over
the container copy and read with the Read tool: the §0 rows *with-and-without comparison*, *chordal-voice duration*,
*listed departure* and *stage position*; the banner's clause on this portion; §C6.13's paragraph on the two records made
with a program's help, its values list and its derivation paragraph; M-S70 to M-S74, their *Status*, *Source class*
and *Falsifier* lines; §C6.16 item 5; §C6.17's conventions paragraph and question (4); §C6.18. Searched for and absent
after the corrections: *"not written by Bach"*, *"bounded by what"*, *"partly proposed"*, *"voice's next note after"*,
*"lone phrase end"*, *"next highest"*, *"successor links"*. Corrected where they no longer agreed: the banner's clause
and the five *Status* lines (three readers, a fourth owed), §C6.13's derivation paragraph (MP-2 read by this sitting),
§C6.17's conventions paragraph (the two bounds apart), the *Source class* lines (X10), and §C6.18. The others agree: the
§0 rows do not restate M-S74 (b)'s boundary rule, and §C6.13's values list, §C6.16 item 5 and §C6.17 question (4) name
M-S74 (b)'s values and corpora, which are unchanged.

## Errors of this sitting

Two, neither one of the seven tells of 2026-08-15. (1) The first attempt to write the fourth reader's diff read a
leftover `/tmp/full.diff` on the device, from an earlier session, because the device shell could not write that path;
the file it produced was wrong and was overwritten by a correct one, written by a script that ran `git diff` itself,
before any reader saw it. (2) This file's answer to X10 first said the *Source class* lines list *"every statement
cited"*, when only the M-S numbers had been compared: a claim wider than its act, found by the fourth reader (Y6) and
narrowed here after landing (a staleness fix of this file's own record).
