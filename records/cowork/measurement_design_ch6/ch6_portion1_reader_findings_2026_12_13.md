# Fresh-reader findings: Chapter 6, first portion (M-S60 to M-S64, §0 rows at lines 221 to 225)

File checked: `/mnt/user-data/outputs/cowork_derived_specification_measurement_design_2026_12_09.md`. Line numbers are
that file's unless another file is named. Points that checked out are not listed.

**F1.** Lines 5598 to 5600 and 221. Text: "the symbol of the chord-symbol rival covering that moment with the greatest
mass". What is wrong: L3-S6 merges chord-symbol rivals only where symbol AND stretch are the same ("same start, same
end"). So two rivals that give the same symbol over different stretches can both cover one moment and stay separate.
The rule as written picks the single rival with the most mass. It does not pick the symbol with the most mass at that
moment (M-S54 (a)'s value mass on the chord axis, summed over every rival that covers the moment). The defense rests
on a ground that belongs to the second quantity: "maximises the number of symbols right one at a time", which is
minimum-risk decoding per moment. The ruling's own words are "the merged symbol with the greatest total mass (the
largest marginal)". The statement does not say which of the two quantities is meant, and it does not relate the rule
to M-S55 (d), which already publishes the share on which the highest value mass exceeds the principal value mass.
Evidence: L3 spec lines 302 to 304; ruling face (a) lines 76 to 79; this file lines 4508 to 4516 and 4611 to 4613.
Severity: unclear.

**F2.** Lines 5607 to 5610 and 5630 (M-S60), and lines 5680 to 5683 and 5698 (M-S62). Text: "both versions are graded
on test pieces only"; falsifier "The candidate graded on fit or development pieces"; "All three routes are graded on
the same test pieces and compared paired". What is wrong: the purpose of both comparisons is to inform a choice:
adopting the candidate rule (Ruling 3), or choosing a weighing route. M-S19 (b) says test pieces are those on which
"no choice is made", and that a selection between arms is made on development pieces. M-S20 (c) applies this: arms
are chosen on development pieces, and the test-piece comparison "is reported and decides nothing". M-S60's falsifier
even forbids the development-piece grading that M-S19 (b) requires for a choice. M-S62 (b) applies M-S19 (b) to the
single method that stands for route 3, but not to the choice among the three routes. Evidence: lines 929 to 933 and
985 to 988; §C2.6, lines 1154 to 1156. Severity: incoherence.

**F3.** Lines 5612 to 5613. Text: "The two versions can differ only on the differing duration". What is wrong: this
holds for the shares counted moment by moment. It does not hold for the segmentation values that (b) also grades
(line 5606). M-S13 works span by span: for each annotation span it takes the analysis span that overlaps it most. A
change of stretch inside the differing duration can therefore change the value for spans that reach beyond it.
Evidence: lines 733 to 736. Severity: overreach.

**F4.** Lines 5646 to 5655. Text: (c) "each level is graded as a local-key reading of its own by M-S27 and M-S28,
against the ground truth's local key"; (d) a level between the local key and the global key "not graded". What is
wrong: read as written, (c) grades every level against the local key, a middle level included, while (d) and the
heading say a middle level gets no grade. The defense (line 5659) says (c) grades "each level against the one annotated
level it would stand for", which is narrower than (c)'s own words. Severity: incoherence.

**F5.** Line 5652. Text: "a global key (the DCML standard; M-S5 for RomanText)". What is wrong: this can be read as
saying that M-S5 gives RomanText a global key. M-S5 says the opposite: only the DCML standard writes one, and for
RomanText "the global-key column has no ground truth". Evidence: lines 360 to 361. Severity: unclear.

**F6.** Lines 5658 to 5659. Text: "An excess of the analysis's key changes over the annotators' is exactly what
precision of key changes and M-S29 (c) 3's one direction show". What is wrong: M-S28's precision also falls when a
change is a "right place, wrong key" pair, which is not a hit, and when a change lies outside the tolerance. Neither of
these is an excess of changes. So precision is not "exactly" a measure of excess. The ratio of the two sides' counts
(recall divided by precision) would be closer to one. Evidence: lines 1438 to 1441. Severity: overreach.

**F7.** Lines 5721 to 5722. Text: "None of the revisions the set pins is held in our clones [relayed: Batch 36,
checked there with `git cat-file`]". What is wrong: Batch 36 checked the three DCML commits and the five *When in Rome*
commits. It also says: "The AugmentedNet corrections it pins for the Beethoven analyses were not looked for." The claim
is therefore wider than the check it relays. Evidence: `reading_pass/research_sorting.md`, Batch 36, the paragraph
"Whether the pinned inputs are held" (around line 11293). Severity: overreach.

**F8.** Line 5724. Text: Batch 36 routes the set *"as cases, not ground truth"* [relayed: its *What follows*
paragraph]. What is wrong: this phrase does not occur in Batch 36, nor anywhere in `research_sorting.md` (searched).
The *What follows* paragraph says "The key-scope set is for chapter 6 and for the sittings that next take up M-S29 (c),
M-S56 and the reader". The nearest wording, at the end of the key-scope row, is "the set could serve as cases for the
reader (M-S23 (c)) and for M-S29 (c)'s diagnostic values; it is not ground truth beyond what its two annotations are".
A paraphrase is presented as a quotation. Severity: error.

**F9.** Lines 5741 to 5742. Text: "The marked tones are counted by spelled pitch, as M-S45 (b) counts them". What is
wrong: M-S45 (b) counts the analysis's elaborated tones. The ground truth's marked tones, which M-S64 (b) counts, are
counted by spelled pitch in M-S45 (a): "A spelled pitch here is a letter name with its accidental ... Two marked tones
of one label with the same spelled pitch are one marked tone." Evidence: lines 3030 to 3034. Severity: minor.

**F10.** Lines 5743, 5733 to 5735, 5756 to 5757, 5778 and 223. Text: "a RomanText annotation that marks none gives no
subset". What is wrong: it is unclear whether a RomanText annotation that does mark tones (`[add…]`, the fourth of
`V54`, a `9` figure: M-S45 (a), line 2995) gives a subset. The heading ("against the DCML annotations"), (b)'s previous
sentence and the §0 row ("Over a DCML annotation") say DCML only. The sentence quoted, the falsifier ("an annotation
that marks no such tones") and (e) ("where a held annotation of the piece meets M-S9", not "a held DCML annotation")
leave RomanText open. For BWV 40.8, the chorale among BS-4 (a)'s three excerpts, it matters which reading holds.
Severity: unclear.

**F11.** Lines 5733 and 5774 to 5777. Text: heading "Where two or more simultaneous elaborations form another chord";
premise false-negative path "a DCML label that leaves an ornament unmarked leaves it out of the subset". What is wrong:
the DCML standard leaves ornaments unmarked by rule. Its general principle is "We annotate non-chord tones such as
suspensions, retardations, and additions, but not ornaments (neighbour notes, passing notes, embellishments)". The
subset therefore leaves out simultaneous passing tones, and neighbor tones not written as a change, as a whole class.
The premise words this as an occasional omission by a label. The heading covers simultaneous elaborations in general,
which is wider than the subset of marked tones. Evidence: lines 2866 to 2867 (M-S44 (a)). Severity: overreach.

**F12.** Lines 5766 to 5767. Text: "Its other items are met where this file already rules: ... the tones' function
over time (M-S45)". What is wrong:
- Item 4 of §11 asks for "Separate annotation of note function over time". M-S45 grades marked tones by pitch,
  "whatever relation the analysis gives the tone". M-S44 says no held label names a relation and no corpus annotated
  note by note is held. So M-S45 does not meet the note-function item.
- Item 3 (coverage of synchronous and staggered, accented and unaccented ornaments, and so on) is not met by any
  statement cited.
- Item 7's "complete simultaneous-note-set correctness" is not met by any statement cited.

Evidence: `question-4-evidence.md` lines 332 to 336; this file lines 2912 to 2918 and 3059 to 3060. Severity:
overreach.

**F13.** Lines 5843 to 5846. Text: "(b) and the §0 row as first written are their present text without the sentences
that begin *"The moments of a ground-truth cadential six-four"*". What is wrong: in (b) the added text is two
sentences. The second, "Their duration is M-S26's class." (line 5746), does not begin with that phrase. Removing only
the named sentence leaves it in place, where it would refer to nothing. So the kept former wording is not reproduced
exactly. Severity: minor.

**F14.** Line 5565. Text: "five inputs whose measurements chapters 1 to 5 already define". What is wrong: M-S64
defines new measurement values (the ornament subset, the false-change share, the matched change set, the missed-change
share), and M-S60 defines a new one (the differing duration). Each gets a new §0 row (lines 222 to 225). Only M-S61 (b)
and part of M-S62 rest wholly on values already defined. Severity: overreach.

**F15.** Lines 5821 to 5823. Text: "music21's analyses appear in it only as a comparison that may be reported but is
never optimized against (draft lines 299 to 302) and as a filter on cases in two older scripts (draft lines 50 to 53)
[checked: both documents as read]". What is wrong: "it" is today's design, which is both documents. The gate policy
also uses music21:
- as an oracle for ground-truth roots, "oracle-correct (music21 `RomanNumeral`, 100% on all gate cases)" (line 422);
- as the "music21 GT region" in the class policy's verification (lines 373 and 385);
- as "an algorithmic second opinion used to filter noise" (line 183).

"Older" is not in the draft, which says "the *other* two scripts" (line 51). The conclusion (no weighing of two
methods) still stands. Evidence: `docs/rules/gate_and_preset_policy.md` lines 183, 373, 385, 422;
`docs/precision_metric_design.md` line 51. Severity: overreach.

**F16.** Line 5791. Text: "its lines 1 to 174 and 314 to 530". What is wrong: the uploaded
`docs/rules/gate_and_preset_policy.md` has 529 lines, and §C2.4 (line 1082) gives "314 to 529". If the upload equals
the blob at `7d21ccb16f…`, line 530 does not exist. Severity: minor.

**F17.** Lines 5804 to 5806. Text: "In agreement: grading the chord symbol on the components it states, not on the
key, rests on the property of the root and bass that the root column's caveat names (lines 68 to 82)". What is wrong:
the same caveat says the chord's "quality, its Roman numeral and some of its inversions are all corrupted by that same
misreading" of the key. M-S60 (b) grades the quality as well. So the agreement holds for the root and the bass only,
not for the whole chord symbol that item 1 says is graded. Evidence: gate policy lines 69 to 72. Severity: minor.

**F18.** Lines 5576 to 5577, 5690, 5817, 5832 and 5858. Plain language:
- "stream inference for L2-S24's declared loss", "the texture classifier VL-C" and "row 13's layer taxonomy" (row 13
  of what?) are not explained at first use.
- "this file's note before §0" (line 5690) uses the reserved word *note* in a non-musical sense without
  qualification.
- "part of an excess" / "books part of" / "part of it is" (lines 5817, 5832, 5858) use the reserved word *part* in a
  non-musical sense.

Severity: minor.

**F19.** Lines 5745, 5747 and 5752 (and 224). Text: (b) "a chord of the analysis's vocabulary other than the label's
chord"; (c) "the analysis's chord (root and quality, M-S24)"; (d) "keeps the previous label's chord". What is wrong:
(c) defines *chord* as root and quality. (b) and (d) do not say whether inversion counts, and M-S24 (c)'s chord share,
to which (c) points, includes inversion. So it is not stated whether a sonority that forms the label's chord in another
inversion enters the subset, or whether a change of inversion only counts as keeping the chord in (d). Severity:
unclear.

Number of findings: 19
