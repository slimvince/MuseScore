# Answers to the fresh reader's findings on chapter 6's first portion, 2026-12-13

> Written by the Cowork session started 14:39 on 2026-12-13 (`claude-opus-5-5`), on `records/cowork/progress.md`
> ("Next", item 1). The findings are in `ch6_portion1_reader_findings_2026_12_13.md` beside this file. Line numbers are
> those of `cowork_derived_specification_measurement_design_2026_12_09.md` at blob `bb706b7cb7…`, which the file on disk
> hashed to when this sitting began [checked: `git hash-object`]; that text is kept whole, the former wordings with it,
> in `ch6_portion1_as_checked_by_the_reader_2026_12_13.md` beside this file.
>
> **What this file holds.** For each finding: the verdict (upheld, partly upheld, not upheld), the object it was checked
> at, and the correction. The corrections were written into the specification by this same sitting (§C6.6 there).
>
> **Labels:** [checked] read at the object named by this sitting; [relayed] taken from a record not re-read at its home;
> [reading] this sitting's inference, the user's to correct.
>
> **No correction changes the algorithm of the analysis as the specifications define it.** Each changes a measurement
> statement, a comparison or a wording. One point is a real choice and goes to the portion's ratification surface:
> which tones make the ornament subset (findings 10 and 11).

---

## Finding 1. Which quantity the greatest-mass symbol picks

**Verdict: upheld.**

**Checked at:** L3-S6, L3 file lines 302 to 307 at blob `6b1d31e333…` [checked]: rivals are merged only where they give
the same symbol *"over the same stretch (same start, same end)"*. Ruling 3 of the face (a) record, lines 76 to 80
[checked]: *"the merged symbol with the greatest total mass (the largest marginal)"*, on the ground of minimum-risk
decoding, which *"maximises the number of chord symbols right one at a time"*. M-S54 (a), lines 4508 to 4516, and
M-S55 (d), lines 4611 to 4613 [checked].

**What holds.** Two rivals giving one symbol over different stretches stay separate and can both cover one moment.
The ruling's words pick one merged rival. Its ground, read over duration as M-S11 grades, maximises the expected
duration with the symbol right, which is the symbol whose masses summed over every rival covering the moment are
greatest [reading]. The two can differ only at a moment where two or more such rivals stand. The statement named only the first and defended it
by the second's ground. Where M-S54's chord axis and the symbol state the same components, the second's summed mass is
the chord axis's value mass, and the duration on which it differs from the principal is M-S55 (d)'s duration on that
axis, moments of equal masses aside [reading].

**Correction.** M-S60 (a) grades both forms: (1) as the ruling words it, (2) as its ground reaches it; it says how they
differ, and relates (2) to M-S54 (a) and M-S55 (d). (d), the falsifier, the defense and the §0 row follow. Grading
both costs no new ground truth and loses nothing (#12); which one, if either, is adopted stays a ruling of its own.

**Bears on:** a measurement only.

---

## Finding 2. Where the choice between two versions or three routes is made

**Verdict: upheld.**

**Checked at:** M-S19 (b), lines 929 to 933; M-S20 (c), lines 985 to 988; §C2.6, lines 1154 to 1156 [checked].

**What holds.** Adopting the candidate rule, or one weighing route, is a choice between arms. M-S19 (b) makes every
choice on development pieces and none on test pieces, and §C2.6 already corrected the same fault in chapter 2. M-S60's
"test pieces only" and its falsifier would forbid the development-piece grading the choice needs. M-S62 (b) applies
M-S19 (b) inside route 3 but not to the choice among the routes.

**Correction.** M-S60 (c), its heading and falsifier; M-S62's heading, (c) and falsifier: the choice is made on
development pieces (as M-S20 (c)); on the test pieces each version or route is graded once, paired, and that comparison
is published and decides nothing; nothing is graded on fit pieces.

**Bears on:** a measurement only.

---

## Finding 3. Whether the two versions can differ only on the differing duration

**Verdict: upheld.**

**Checked at:** M-S13, lines 732 to 737 [checked]: for each annotation span, the analysis span that overlaps it most.

**What holds.** A symbol changed inside the differing duration can change which analysis span overlaps an annotation
span most, for an annotation span reaching beyond it, and the uncovered duration counted then may lie outside the
differing duration [reading: worked on a two-span example]. The sentence holds for the shares counted moment by moment.

**Correction.** M-S60 (d) says so.

**Bears on:** a measurement only.

---

## Finding 4. Which levels of a nested grouping are graded

**Verdict: upheld.**

**Checked at:** M-S61 (c), (d) and its defense, lines 5646 to 5660 [checked].

**What holds.** (c) graded *each level* against the local key, so a middle level too, while the heading and (d) grade
none.

**Correction.** (c): the innermost level against the local key (and the tonicized-key share), the outermost against the
global key where the annotation writes one, a level between by neither. The defense says the same.

**Bears on:** a measurement only.

---

## Finding 5. "M-S5 for RomanText"

**Verdict: upheld.**

**Checked at:** M-S5, lines 360 to 361 [checked]: only the DCML standard writes a global key.

**Correction.** M-S61 (d): *a global key (the DCML standard only; RomanText writes none, M-S5)*. (c) names M-S5 for the
same rule.

**Bears on:** wording.

---

## Finding 6. Whether precision of key changes is "exactly" a measure of an excess of changes

**Verdict: upheld.**

**Checked at:** M-S28 (b) and (c), lines 1431 to 1442 [checked]: a right-place, wrong-key pair is not a hit, and an
unmatched change is false. M-S53 (a), lines 4441 to 4446 [checked]: the boundary ratio, for each change class, of which
*tonality* is the local key's (M-S52 (b)).

**What holds.** Precision falls with a wrong-key pair and with a change outside the tolerance, neither an excess. The
count of changes on each side is the direct measure; it equals recall divided by precision where both count the same
changes [reading: precision is hits over the analysis's changes, recall hits over the ground truth's]. Chapter 5
already publishes that count ratio as the boundary ratio of the tonality class, over M-S52 (d)'s counted bars [reading].

**Correction.** M-S61 (b) reads the tonality-class boundary ratio beside precision and recall; the defense drops
"exactly" and says why precision alone does not measure an excess.

**Bears on:** a measurement only; no new value is defined.

---

## Finding 7. Which pinned revisions were checked

**Verdict: upheld.**

**Checked at:** Batch 36, `reading_pass/research_sorting.md` lines 11293 to 11299 at blob `81d621d6ff…` (the file at
`HEAD`) [checked]: the three DCML and five *When in Rome* commits were checked with `git cat-file`; *"The AugmentedNet
corrections it pins for the Beethoven analyses were not looked for."*

**Correction.** M-S63 (e) names the eight revisions checked and says the AugmentedNet corrections were not looked for.

**Bears on:** wording.

---

## Finding 8. A paraphrase quoted as Batch 36's words

**Verdict: upheld.**

**Checked at:** the same file at `HEAD` [checked: `git grep` finds neither *"as cases, not ground truth"* nor *"cases,
not ground"*]; Batch 36's key-scope row, its last sentence, and its *What follows* paragraph, lines 11314 and 11320 to
11322 [checked].

**Correction.** M-S63's defense quotes the row's last sentence and the paragraph's words.

**Bears on:** wording.

---

## Finding 9. Which clause of M-S45 counts the ground truth's marked tones

**Verdict: upheld.**

**Checked at:** M-S45 (a) and (b), lines 3030 to 3035 [checked]: (a) defines the spelled pitch and counts the ground
truth's marked tones; (b) counts the analysis's elaborated tones.

**Correction.** M-S64 (b): *as M-S45 (a) counts marked tones*.

**Bears on:** wording.

---

## Finding 10. Whether a RomanText annotation gives an ornament subset

**Verdict: upheld.**

**Checked at:** M-S45 (a), lines 2993 to 2996 [checked]: RomanText marks tones (`[add…]`, the fourth of `V54`, the
ninth of a `9` figure). M-S44 (b), lines 2900 to 2911 [checked]: its brackets are permitted, not required, and used
unevenly in the held clone.

**What holds.** The heading, (b)'s first sentence and the §0 row say DCML only; *"a RomanText annotation that marks
none gives no subset"*, the falsifier and (e) leave RomanText open. The statement does not decide it.

**Correction.** Taken with finding 11, which widens the same question: M-S64 (b) gives the subset three ways, (A) DCML
marked tones only, (B) marked tones of either standard, (C) every sounding tone outside the label's chord, over any
annotation meeting M-S9. A real choice remains, so it goes to the portion's ratification surface in the short form
(the standing file §1 item 22). The heading, the §0 row, (e), the premise and the falsifier are worded to hold under
each way.

**Bears on:** a measurement only.

---

## Finding 11. The DCML standard leaves ornaments unmarked by rule

**Verdict: upheld.**

**Checked at:** M-S44 (a), lines 2866 to 2867 [checked]: *"but not ornaments (neighbour notes, passing notes,
embellishments)"*. §11 of Academia's report, `question-4-evidence.md` lines 330 and 332 [checked]: item 1 asks for
*"two or more overlapping NCTs"*, item 3 for coverage of *"consonant neighboring/passing chords"*.

**What holds.** Read from DCML marks, the subset holds simultaneous replacements and added tones only; simultaneous
passing and neighbor tones are outside it as a class, by the standard's rule. The premise called this an occasional
omission, and the heading claimed simultaneous elaborations in general.

**Correction.** The three ways of finding 10. Way (C) reads the tones outside the label's chord whether marked or not,
so it reaches the class (A) and (B) leave out; its cost is that it rests on the annotator's harmonic pace, and that a
member the label leaves unwritten counts as outside it [reading]. The heading is narrowed to tones the ground truth
reads as standing beyond its chord; the premise states the class left out under (A) and (B) and the path that widens
the subset under (C).

**Bears on:** a measurement only. Towards the objective [reading]: (C) can see the case Batch 36 names as the report's
central point, simultaneous elaborations that spell a chord taken for chord changes by template scoring [relayed:
Batch 36's non-chord-tone row, its point (d)], where the elaborations are passing or neighbor tones; (A) and (B) cannot
see that case.

---

## Finding 12. Which of §11's items this file already meets

**Verdict: upheld.**

**Checked at:** `question-4-evidence.md` lines 328 to 337 [checked]; M-S44 (c) and (d), lines 2912 to 2932; M-S45 (c),
lines 3055 to 3061 [checked].

**What holds.** Item 4 (note function over time) is not met: M-S45 matches by pitch, whatever relation, and no held
corpus marks each note's role (M-S44 (d); OQ-M12). Item 3's coverage of kinds is met by no statement. Item 7's whole
simultaneous-note-set correctness is met by none.

**Correction.** M-S64's defense lists which items are met and where (6 by M-S19 (c); 5 by M-S15, chapter 4 and M-S44's
bar on roles derived from chord labels; item 7's boundary and labeled-span values by M-S13 and chapters 2 and 3, its
tone precision and recall by pitch by M-S45 (c)), and which are not (4, 3, and 7's whole-set correctness), with why.

**Bears on:** wording; no new obligation.

---

## Finding 13. The kept former wording of M-S64 (b)

**Verdict: upheld.**

**Checked at:** M-S64 (b), lines 5743 to 5746, and §C6.4 item 6, lines 5843 to 5846 [checked]: the added text is two
sentences, the second *"Their duration is M-S26's class."*

**Correction.** §C6.4 item 6's former-wording sentence names both sentences of (b) and the one of the §0 row.

**Bears on:** wording.

---

## Finding 14. "five inputs whose measurements chapters 1 to 5 already define"

**Verdict: upheld.**

**Checked at:** §C6.1, line 5565, and the §0 rows 221 to 225 [checked].

**Correction.** §C6.1: the five inputs are graded by measurements chapters 1 to 5 define, and the portion defines five
values of its own, named.

**Bears on:** wording.

---

## Finding 15. music21's place in today's measurement design

**Verdict: upheld; the conclusion stands.**

**Checked at:** `docs/rules/gate_and_preset_policy.md` lines 183, 373, 385 and 422, and `docs/precision_metric_design.md`
lines 50 to 53, both at their blobs at commit `7d21ccb16f…` [checked: `git hash-object` beside `git rev-parse
HEAD:<path>`; the lines read at the staged copies].

**What holds.** The gate policy also names music21 as an algorithmic second opinion used to filter noise (183), as a
reading aid where cases are verified at the score (373, 385), and as the oracle the ground-truth parser's roots were
checked against (422). The draft says *other*, not *older*. None of these weighs readings of two inference methods.

**Correction.** §C6.4 item 4 lists the five roles and keeps its conclusion.

**Bears on:** wording.

---

## Finding 16. Line 530 of the gate policy

**Verdict: upheld.**

**Checked at:** the gate policy at `HEAD` has 529 lines [checked: `git show HEAD:<path>` counted].

**Correction.** §C6.4's opening: *lines 1 to 174 and 314 to 529*.

**Bears on:** wording.

---

## Finding 17. How far the root column's caveat agrees with M-S60 (b)

**Verdict: upheld.**

**Checked at:** the gate policy, lines 68 to 82 [checked]: the root and the bass are largely independent of the key,
while *"quality, its Roman numeral and some of its inversions"* are corrupted by a misread key.

**Correction.** §C6.4 item 1: in agreement as to the root and the bass; the same caveat says the quality and some
inversions move with a misread key, so M-S60 (b)'s quality and chord shares can, though the symbol states no key.

**Bears on:** wording.

---

## Finding 18. Plain language and reserved words

**Verdict: upheld.**

**Checked at:** `docs/rules/conventions.md` lines 50 to 76 [checked]: *note* and *part* are reserved; the non-musical
senses are *remark* and *portion*. Line 121 of this file is the paragraph on candidate parallel methods [checked].
The group A record of 2026-12-07, Rulings 2 and 3, and the group B record of the same date, Ruling 1 [checked at the
git objects]; the voicing surface of 2026-12-06, line 208, and the group B surface, line 70 [checked: `git grep` on
`HEAD`].

**Correction.** §C6.1's voice-leading portion explains the per-moment coupling, stream inference and L2-S24's declared
loss, VL-C and row 13's taxonomy in plain words with their homes; *note before §0* becomes *the paragraph before §0 on
candidate parallel methods (line 121)*; *part of* becomes *a portion of* at §C6.4 items 3 and 6 and §C6.5.

**Bears on:** wording.

---

## Finding 19. Whether *chord* in M-S64 counts the inversion

**Verdict: upheld.**

**Checked at:** M-S24's heading and (a), lines 1259 to 1274 [checked]: M-S24's chord is root, quality and inversion.

**What holds.** M-S64 (c) said *"root and quality, M-S24"*, which M-S24 does not define; (b) and (d) did not say.

**Correction.** M-S64 (b) defines *chord* for the statement as root and quality, the inversion left out, and says this
differs from M-S24's chord [reading: a sonority that differs from the label's chord in its bass alone is not another
chord]; (c) and (d) use it so, and (c) says the chord share beside it counts the inversion too. The §0 rows follow.

**Bears on:** a measurement only.

---

## Which findings are answered here

All nineteen, on blob `bb706b7cb7…`: every one upheld, finding 15 with its conclusion standing. The corrections are
written into the specification by this sitting (§C6.6 there). Rules this file derived stand marked [reading] where
written: findings 1 (the two forms and their relation to M-S54 and M-S55), 3, 6 (the count ratio), 11 (the costs of
way (C)) and 19 (chord without inversion).
