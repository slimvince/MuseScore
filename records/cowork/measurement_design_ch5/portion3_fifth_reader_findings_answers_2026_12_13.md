# Answers to the fifth fresh reader's findings on chapter 5's third portion, 2026-12-13

Written by the Cowork session started 08:35 on 2026-12-13 (`claude-opus-5-5`). The findings are in
`portion3_fifth_reader_findings_2026_12_13.md` beside this file (blob `5c5804d329…`). All line numbers refer to the
specification at blob `aaa1ea26d0…` unless another file is named. Every object below was read by this session with the
Read tool on a staged copy checked equal to its blob: the specification at lines 145 to 152 (§0), 788 to 827 (M-S16),
1917 to 1924 (M-S38 (a)), 4053 to 4066 (§C5.19's paragraph), 4142 to 4293 (M-S52 whole), 4295 to 4312 (M-S53 (a) to
the start of (c)), 4742 to 4789 (M-S59 (b) and (c)); the fourth correction's diff whole (choices (4) and (5) and OQ-M27
read there); the L2 specification (blob `508b4e0d5d…`) at lines 2022 to 2077; the L3 specification (blob `6b1d31e333…`)
at lines 271 to 280 (L3-S5) and 1299 to 1333 (L3-S30). Not read by this session: M-S13, M-S33 (c) itself, M-S54 (a),
M-S58 (h); where an answer rests on them it says so.

These answers say how each finding is to be corrected. They do not write the corrections; a correcting sitting writes
them into the specification, each as its answer gives it.

## The answers

**Finding 1 — upheld, at a derived rule.** Checked: (A) gives the boundary where a no-harmony stretch ends the classes
that differ "between the last label before the stretch and the first label after it" (lines 4195 to 4196); (b) leaves
the analysis's classes at a silent span's edge to whatever L3-S30 publishes, which is not stated (lines 4175 to 4181).
L3-S30's falsifier reads a change class "for the two adjacent spans" (L3 lines 1325 to 1326), so the analysis's class at
a silent edge is read against the silent span itself, and the ground truth's is read across the stretch. The reader's
case holds: annotation `I`, `@none` over a general pause, `I`; the analysis I, a silent span, I. M-S16 (a) says the
analysis agrees there (lines 794 to 795). The ground truth's two boundaries carry *no harmony* only; the analysis's two
carry whatever L3-S30 publishes, which under the adjacent-spans reading includes *root* (L3-S5 (iii): a silent span has
no root, L3 line 278). So the per-class values differ over music where the analysis agrees, and (A) names such a
difference as one over *sounding* no-harmony music (lines 4202 to 4204), which this music is not. The values for all
boundaries agree in this case (two against two), so the defect is in the per-class values only.
*The correction* [reading]: under way (A), at a boundary where a no-harmony stretch begins or ends on the ground
truth's side, and at a boundary at a silent span's edge on the analysis's side, the five classes are not read on
either side, as M-S52 (b) does at augmented sixths; such boundaries are counted in the values for all boundaries, and
their number is published per side. What this gives up is named with it: a change of key or of chord across a
no-harmony stretch, or across a silent span, is counted per class on neither side. This holds until OQ-M27 is answered; OQ-M27 gains the point that its answer decides
whether the five classes can then be read at these boundaries on both sides by one definition. (A)'s rule for the
classes of the end boundary (the comparison across the stretch) is dropped with it, since no class is read there. The
sentence on *"sounding no-harmony music"* keeps its sense for the analysis's boundaries inside the stretch and at its
edges where it publishes a chord, not a silent span. Choice (4)'s cost gains the silent, agreeing case. (A)'s reason
for forming no value of the class *no harmony* is restated: the analysis publishes no such class; the measurement could
set its silent-span edges against the ground truth's no-harmony edges, and that is not done because a silent span and
a no-harmony label are graded as values on the chord axes by M-S16 (a) already [reading]. *Beside it, from the reader's
check 5:* under (A) no class is now read across the stretch, so the question whether that grades the stretch "as a
neighbouring chord" (M-S16's falsifier, line 824) no longer arises.

**Finding 2 — upheld, at a derived rule.** Checked: M-S38 (a) takes the two figures "on the same pieces, with the same
reference side and the same crediting" and resamples their difference per piece (lines 1920 to 1922). It does not say
"the same counted duration" in words; but under M-S33 (c)'s asymmetry the reference side alone fixes what is counted,
so the two stand on one duration, and the symmetric rule of M-S59 (c) (lines 4774 to 4775) loses this where the
compared side has a label the measurement cannot read on any value. *The correction* [reading]: M-S59 (c) states the
mismatch, and choice (5) gains it as a cost of the symmetric rule, with the remedy that would remove it (the
analysis's value on a paired piece formed over the ceiling's counted duration, the compared side's unreadable stretches
left out there too, their duration published). The remedy is not adopted by the correction, since it decides part of
choice (5).

**Finding 3 — upheld, at a derived rule (the departure's reason).** Checked: M-S53 (b) defines the bar-count share as
the duration of the bars where the two numbers of boundaries are equal over the duration of the bars counted (lines
4303 to 4304), so a form of *"counted as disagreement"* exists for it: a bar holding a compared-side unreadable label
counted as a bar where the numbers are not equal. M-S53 (a) says the boundary ratio is not an agreement value (line
4302). So M-S59 (c)'s *"a count of boundaries has no form of disagreement"* (line 4777) is too wide. *The correction*:
the reason narrowed as the reader suggests (the boundary ratio and the two overlaps have no stated form of
disagreement; for the bar-count share one exists); the second reason, on M-S16 (d)'s guard against an analysis's
unreadable output, kept. Choice (5)'s first way then names the bar-count share's form.

**Finding 4 — upheld, at a derived rule.** Checked at M-S52 (a), lines 4152 to 4155, and M-S16 (d), lines 805 to 808.
(i) The augmented-sixth rule never leaves an empty boundary, since the quality always differs (lines 4169 to 4170);
the partly-readable rule has no such guarantee, and does not say whether a label start where no readable value differs
is a boundary, or what becomes of the analysis's boundary there. (ii) *"At its two edges, on either side"* does not say
where, on the analysis's side, its edges are. (iii) M-S16 (d) leaves a label the measurement cannot read on an axis out
of that axis's graded duration and publishes its duration with its cause (lines 805 to 807); the partly-readable rule
keeps it in and publishes a number only, without naming this as its reading of M-S16 (d) for counts. (iv) Under (A)
the comparison across the stretch is not reached by the suppression; with finding 1's correction, no class is read
across the stretch, so (iv) falls away. *The correction* [reading]: (i) such a label start is a boundary in the values
for all boundaries only where a readable value differs, and an analysis boundary at that position is counted there
with its readable classes only, the number of both published; (ii) on the analysis's side, the suppression applies to
its boundaries at the same positions as the label's edges, which M-S52 (a) compares with the ground truth's, and the
reader's wider form ("in the bars holding those edges") is not taken, since the per-bar values read boundaries at their
positions; (iii) the label's duration is published with its cause, and the text names keeping it in the counted
duration as this file's reading of M-S16 (d) for counts of boundaries, with the reason: its readable values still
carry boundaries. (iv) none, after finding 1.

**Finding 5 — upheld, wording on the ratification surface.** Checked: (A) counts the analysis's boundaries over the
stretch "by their own classes, as everywhere" (lines 4200 to 4201), so they enter the values for all boundaries and
both overlaps too; (B) leaves the stretch out of "every value of M-S53" (line 4207), and M-S16 (a) keeps a no-harmony
span "in the graded duration" (line 794), over which §0 measures over- and under-segmentation (line 151); M-S13 itself
was not read by this session. *The correction*: choice (4)'s cost written as the reader suggests (the boundary ratio,
the bar-count share and both overlaps, for all boundaries and per class; under (B), in no value of M-S53 or of M-S58
(h)), with the silent, agreeing case of finding 1 added as it stands after that correction (set apart, counted in the
values for all boundaries only).

**Finding 6 — upheld, wording, with one completeness gap at the rule of finding 2.** Checked at lines 4146 to 4151,
4159 to 4160 and 4193 to 4198. *The correction*: (a) reads "where a no-harmony label begins after a chord label, or
ends before one"; and a sentence is added that an edge of the counted duration that coincides with a no-harmony
stretch's edge is counted as (a) says, an edge on neither side [reading].

**Finding 7 — upheld, at a derived rule (minor).** Checked at lines 4177 to 4178 and 4185 to 4186; whether L2 can
publish two adjacent silent spans was not established by this session either (L2-S44, L2 lines 2022 to 2026, speaks of
a span over a silence). *The correction*: (c)'s exception reads "other than one at a silent span's edge where the span
on the other side is not silent" [reading]; with finding 1's correction, such a boundary carries no class anyway, so
the change touches the values for all boundaries only.

**Finding 8 — upheld, wording; its second point in part.** Checked: L2 lines 2074 to 2076 are headed *"Beside L2-S44
(…, Ruling 2) — carried, UNSETTLED"* and read *"Left for the application, not ruled"*; the specification calls them
"the ruling beside L2-S44, Ruling 2" (lines 4176 to 4177, and OQ-M27). L3-S5 (iii) gives "no root" only (L3 lines 277 to
278). OQ-M27 cites both L3-S5 (iii) and M-S54 (a) for "no root, quality or inversion", so the sources are named but not
which supports what; M-S54 (a) was not read by this session. *The correction*: both places read "the note carried beside
L2-S44's Ruling 2, marked unsettled (*"Left for the application, not ruled"*)"; OQ-M27 reads "no root (L3-S5 (iii)); no
quality or inversion (M-S54 (a))", the second label [relayed: the fifth reader's reading of M-S54 (a)] until a
correcting sitting reads M-S54 (a).

**Finding 9 — upheld, at a derived rule (minor).** Checked at lines 4235 to 4237: the score's notated time signatures
and bar lines are what the tool reads, so they are its input and not an independent result. *The correction*: "by an
oracle cross-check against S-35's class read by hand off the score's notated time signatures and bar lines at declared
positions".

**Finding 10 — upheld in part, wording.** Checked at lines 4055 to 4065 and the diff's lines 24 to 25 and 33 to 35. The
paragraph *What the third reader's corrections changed*, which the fourth correction changed, is not named: upheld.
§C5.19's line on what is in git stands inside its status block, which *"this section's status lines"* covers; the
reader is right that §C5.24 names it apart: in part. *The correction*: the paragraph names *What the third reader's
corrections changed* and, for clarity, the line on what is in git.

## The count

Ten findings: all upheld; finding 8's second point and finding 10 in part. At derived rules: findings 1, 2, 3, 4, 7 and 9,
six; finding 6 has a completeness gap at one; findings 5, 8 and 10 are wording. Two of them bear on choices for the
user: 1 and 5 on choice (4), 2 and 3 on choice (5).

## The weighing *Next* item 1 asks for

Six findings stand at derived rules, so by the rule recorded in §C5.24 (*Whether a fifth reader is needed*) the
portion does not go straight to the surface. The findings at derived rules were 9 for the third reader, 5 for the
fourth (§C5.24's paragraphs *Whether a fourth reader is needed* and *Whether a fifth reader is needed*, read in the
diff) and 6 here, so they did not fall between the last two rounds; but four of the six here (4, 6, 7, 9) are completions at edge
cases of rules (a label readable on some values only, two adjacent silent spans, an edge of the counted duration that
coincides with a no-harmony stretch, the wording of the tool's establishment), and the two of substance (1; 2 with 3)
are corrected mostly by narrowing (finding 1 reads no class at no-harmony and silent edges) and by naming costs on the
surface (findings 2, 3, 5). Finding 1 would have put a by-construction error into a value that can stop a fit (the
per-class bar-count share, M-S59 (b)), so this round's checking was worth its cost (#10 (a)).

So: a correcting sitting writes the fifth correction; then a sixth fresh reader is given only the passages where the
fifth correction derives a rule (M-S52 (a)'s partly-readable rule, (b) and (d) (A) as finding 1 changes them, (c)'s
exception, (e)'s establishment; M-S59 (c) with choice (5); choice (4); OQ-M27), asked the five checks. If its findings
stand at wording only, the portion goes to the surface; if one stands at a rule, it is weighed then. The narrowing of
finding 1's correction (reading no class rather than deriving one) is chosen partly because it leaves less new rule for
the sixth reader to check [reading].
