# Answers to the sixth fresh reader's findings on chapter 5's third portion, 2026-12-13

Written by the Cowork session started 08:58 on 2026-12-13 (`claude-opus-5-5`). The findings are in
`portion3_sixth_reader_findings_2026_12_13.md` beside this file. All line numbers refer to the specification at blob
`61dde553cf…` unless another file is named. Every object below was read by this session with the Read tool on a staged
copy checked equal to its blob: the specification at lines 12 to 25 (the banner), 167 to 172 (§0), 792 to 827 (M-S16),
1296 to 1303 (M-S25 (c)), 1800 to 1809 (M-S33 (c)), 1918 to 1925 (M-S38 (a)), 3840 to 3848 (M-S51 (a), (b)), 4150 to
4328 (§0's terms of the third portion, M-S52 whole), 4326 to 4357 (M-S53 (a) to (e)), 4655 to 4719 (M-S58 (a) to (i)),
4750 to 4853 (M-S59 whole), 4885 to 4914 (OQ-M24 to OQ-M27), 5090 to 5134 (the choices), 5234 to 5241; the fifth
correction's diff whole (§C5.24's last paragraphs read there); the fifth reader's answers file whole. The banner's
history was read at commits `90bbc0b8e6` and `7a50bc0c57` by `git show` on the device. Not read by this session: the
L2, L3 and L0/L1 specifications (the reader's quotations from them bear on no finding below), M-S13, M-S54 (a).

These answers say how each finding is to be corrected. They do not write the corrections; a correcting sitting writes
them into the specification, each as its answer gives it.

## The answers

**Finding 1 — upheld, at a derived rule.** Checked: (A) says a chord the analysis publishes at the stretch's edges
"shows on the chord axes only" (lines 4233 to 4235), and (A) counts the ground truth's no-harmony edges in the values
for all boundaries (lines 4220 to 4224). The reader's case holds: annotation `I`, `@none` over sounding music, `I`;
the analysis I throughout, with no boundary at either edge. The ground truth has two boundaries there and the analysis
none, so the boundary ratio and the bar-count share for all boundaries differ, and the bar-count share can stop a fit
(M-S59 (b), lines 4780 to 4783). Under the decided method a chord is always published over sounding music (M-S16 (a),
lines 799 to 800), so this case is common, not rare (my reading). *The correction* [reading]: (A)'s sentence reads
that a chord the analysis publishes over the stretch instead of a silent span shows on the chord axes (M-S16 (a)),
and, where the analysis has no boundary at an edge of the stretch, in the values for all boundaries as a boundary the
analysis lacks; this is part of the difference over sounding no-harmony music, reported and not removed. Choice (4)'s
cost under (A) gains the case: the analysis carrying one chord through a sounding no-harmony stretch lacks the ground
truth's boundaries at its edges.

**Finding 2 — upheld, at a derived rule.** Checked: (A) withholds the five classes "on either side" at "a boundary of
the analysis at a silent span's edge" (lines 4222 to 4224), and (b) says the same (lines 4206 to 4207). Ratified M-S16
(b) grades an analysis silent span against an annotation chord carried across a rest as a disagreement on the chord
axes (lines 801 to 802); M-S16 (d) is *"asymmetric on purpose"*, its defense *"Without the asymmetry, an analysis could
raise its figure by emitting labels the comparison cannot read"* (lines 807 to 810, 821 to 822); M-S25 (c) counts an
analysis augmented sixth against another ground-truth chord as a disagreement (lines 1300 to 1301). The reader's case
holds: annotation `I` across a rest, then `V`; the analysis I, a silent span, V. The ground truth's boundary from I to
V would lose its classes because of the analysis's output, and an analysis could thin the per-class values it is
graded on by publishing silent spans.
*Beside it, from finding 4's point on positions:* (A) also withholds the analysis's classes at a ground-truth
no-harmony edge, which needs the analysis's boundaries matched to that edge by position; the values of M-S53 count
boundaries per bar and do not match positions (M-S53 (e), lines 4352 to 4353), so an analysis change of harmony at the
edge would lose its classes and one a beat later would keep them.
*The correction* [reading]: each side's withholding is confined to its own side. On the ground truth's side, a
boundary where a no-harmony stretch begins or ends (way (A)) carries *no harmony* only, and the five classes are not
read there. On the analysis's side, a boundary at a silent span's edge where the span on the other side is not silent
carries no class read, until OQ-M27 is answered. Neither side's withholding removes the other side's classes. So a
silent span the analysis publishes over a no-harmony stretch, with its edges in the stretch's bars, agrees in the
values for all boundaries and per class (no class on either side, two boundaries against two), as finding 1 of the
fifth reader required; a silent span the analysis publishes where the
ground truth carries a chord shows, at its edges, as boundaries carrying no class against the ground truth's classes,
a disagreement as M-S16 (b) and (d) count the analysis's silence and its unreadable output; and a chord change the
analysis publishes at a no-harmony stretch's edge keeps its classes, part of the difference over sounding no-harmony
music that M-S16 (a) reports. The sentence on what (A) gives up reads: a change of key or of chord across a no-harmony
stretch is counted per class on the analysis's side only, and a change across a silent span on the ground truth's side
only. Choice (4)'s cost is restated to match. This removes the position matching from these two rules, narrowing them
rather than adding a rule [reading].

**Finding 3 — upheld, at a derived rule (the scope added beyond the answers).** Checked: (b) under way (B) enters a
silent-span boundary into "each per-class value by the classes L3-S30 publishes with it" (lines 4207 to 4208), and
§C5.24's list gives the scope to (A) only the reason "as answer 1 scopes it" (the diff, line 398). The reason for
reading no class at the analysis's silent-span edges, OQ-M27 unanswered, does not depend on the way: under (B) a silent
span the analysis publishes where the annotation carries a chord stays in the counted duration. *The correction*
[reading]: the analysis-side rule of finding 2's correction holds under both ways; (b)'s way-(B) clause (classes "by
the classes L3-S30 publishes", their number published per class) is replaced by it; OQ-M27 and §C5.24's list are
restated to match, and choice (4) needs no cost under (B) for it.

**Finding 4 — upheld, at a derived rule.** Checked: (a) matches the analysis's boundaries to a partly readable label's
edges by position, "since the per-bar values read boundaries at their positions" (lines 4171 to 4173); M-S53 (a) and
(b) count boundaries per piece and per bar (lines 4328 to 4337), and M-S53 (e) says *"None of them grades where in
time a boundary stands at a grain finer than the bar"* (lines 4352 to 4353). So the reason given (the fifth reader's
answer 4's reason for not taking the wider form) is wrong, and an analysis boundary a beat away from the label's edge
shows a per-class difference by construction. Unlike finding 2, the withholding cannot be confined to the ground
truth's side, since an unreadable ground-truth value must not count against the analysis (M-S16 (d)). *The
correction* [reading]: the fifth reader's wider form is taken: in the bars holding a partly readable label's edges,
the analysis's boundaries are read with the label's readable classes only; the reason restated as M-S53 (e)'s grain.
What it costs is named: an analysis boundary in such a bar that is not at the label's edge also loses those classes;
the number of such bars is published.

**Finding 5 — upheld, at a derived rule.** Checked: M-S59 (c)'s cost names only "a compared-side label the measurement
can read on no value" (lines 4818 to 4819), and choice (5)'s remedy only "the compared side's unreadable stretches"
(lines 5128 to 5129). Under the symmetric rule, a compared-side label readable on some values only takes its
unreadable classes out of the ceiling's per-class values, and its start out of the values for all boundaries where no
readable value differs (M-S52 (a), lines 4173 to 4176); the analysis's figure on the same piece, formed against the
reference side, keeps both. *The correction*: M-S59 (c)'s cost and choice (5) name the partly readable case (the two
figures then differ in which boundaries and classes are counted, not only in counted duration), and the remedy gains
it: the same classes, in the same bars, not read in the analysis's value on a paired piece. The remedy stays not
adopted.

**Finding 6 — upheld, at a derived rule.** Checked: M-S58 (h) lists "four things present on the analysis's side only"
and gives the ground truth's count "without M-S52 (b)'s and (c)'s exclusions" (lines 4703 to 4714). The analysis's
expected count per class includes its mass for the classes M-S52 (a) withholds at a partly readable label; and, after
findings 2 and 3, M-S52 (d) (A) withholds classes on the ground truth's side at no-harmony edges. *The correction*:
(h) names "these things" without a number and adds the fifth (the analysis's per-class mass in the bars where M-S52
(a) reads a partly readable label's classes only); the fourth thing is restated after finding 2 (the analysis's
per-class mass at its silent-span edges, under either way); the ground truth's count without exclusions names M-S52
(a)'s, (b)'s, (c)'s and (d) (A)'s.

**Finding 7 — upheld, at a derived rule (minor).** Checked at lines 4222 to 4224 and 4712 against (b) and (c) (lines
4203 to 4204, 4212 to 4213). *The correction*: the condition "where the span on the other side is not silent" is
written wherever an analysis boundary at a silent span's edge is named: (A) and M-S58 (h); after finding 2's
correction the rule is stated once, in (b), and (A) and (h) point to it.

**Finding 8 — upheld; wording, with a small gap in completeness.** Checked at lines 4171 to 4176. *The correction*:
"a label start at either of its edges", and "the number of such label starts left out of the values for all
boundaries, and of the analysis's boundaries counted there with the readable classes only, is published".

**Finding 9 — upheld, wording (staleness).** Checked: M-S38 (a) stands at 1922 to 1924 (cited 1920 to 1922, line 4817
and §C5.24); M-S33 (c)'s asymmetry at 1806 to 1807 (cited 1802 to 1806, line 4811); M-S51 (b) at 3843 to 3847 (cited
3841 to 3845, line 4778); §0's row for terms of `FRAMEWORK.md` and the L0/L1 specification at 171 (cited 169, line
4155). *The correction*: a staleness fix, made without asking under the standing rule: every line citation into this
file written in chapter 5's third portion (§C5.19 to §C5.24) is checked at its object and fixed. Line citations into
this file in the ratified chapters are not touched by this correction; whether they are stale is not established here.

**Finding 10 — upheld, wording.** Checked at lines 4235 to 4237. *The correction*: "the analysis's boundaries at its
edges and inside it, per bar and in all, and per class as each is read" (after finding 2 the analysis's classes at the
edges are read, except at its silent-span edges).

**Finding 11 — first two points upheld, wording; the third in part.** Checked: choice (4)'s "they" at line 5120 now
follows a clause on silent-span boundaries; "on either side" means either side of a label start at line 4193 and the
two sides of the comparison at lines 4171 and 4223. The banner (lines 21 to 25): the label of the second *Former
wording* does not say which clause it is of; but the chain did not run backwards. That wording, "checked by a second
reader whose findings are not yet answered", already stood in the banner at commit `7a50bc0c57`, when the third
portion was not written, so it is the second portion's clause. *The correction*: choice (4) reads "the analysis's
changes of harmony over the stretch count in no value …"; "on both sides of the comparison" where that is meant; the
banner's second label reads "*Former wording of the clause on the second portion, kept:*".

**Finding 12 — upheld, wording.** Checked: line 4185 and §C5.24 read "a boundary on neither side", answer 6 read "an
edge on neither side"; line 4172 to 4173 carries answer 4's reason in place of its clause. *The correction*: the
first is named in §C5.24's list for the fifth correction; the second falls away with finding 4's correction.

## The count

Twelve findings, all upheld; finding 11's third point in part. At derived rules: findings 1 to 7, seven; finding 8 is
wording with a small gap; findings 9 to 12 are wording. Bearing on choices for the user: 1, 2 and 3 on choice (4), 5
on choice (5). Finding 2 also bears on a ratified statement: without its correction, (A) would run against M-S16 (d)'s
asymmetry unnamed.

## The weighing *Next* item 1 asks for

Seven findings stand at derived rules, so by the rule recorded in §C5.24 (*Whether a sixth reader is needed*) the
portion does not go straight to the surface. The findings at derived rules were 9, 5, 6 and now 7 over the last four
rounds: they are not falling. Most of this round's stand at rules the fifth correction itself wrote (1, 2, 4, 5, 6,
7), so each correction has made new edge cases about as fast as it closed old ones. Two of them carry real weight:
finding 1 (a fit-stopping value, the bar-count share, would differ by construction with the analysis's figure called
unaffected) and finding 2 (a rule under which the analysis's output could thin the values it is graded on, against a
ratified asymmetry). So this round's checking was worth its cost (#10 (a)).

The corrections above are chosen to remove rules rather than add them: finding 2's makes each side's withholding its
own side's only, which drops the matching by position at no-harmony and silent edges (findings 2, 3, 12); finding 4's
replaces matching by position with the bar M-S53 already grades at. A seventh reader, if one is used, is given only
the passages the sixth correction changes at a rule: M-S52 (a)'s partly readable rule, (b)'s silent spans, (d) (A);
M-S58 (h); M-S59 (c) with choice (5); choice (4); OQ-M27.

Whether a seventh round is worth its cost when the counts are not falling is a question about the checking process
itself. It is put to the user with the handover, not decided here.
