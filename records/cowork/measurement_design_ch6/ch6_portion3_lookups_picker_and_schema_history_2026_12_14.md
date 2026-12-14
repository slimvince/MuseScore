# Two look-ups ordered by the ruling of 2026-12-14, 13:22 (Chapter 6, voice-leading portion)

Cowork, 2026-12-14, the session started 12:56 (`claude-opus-5-5`). The ruling (the rulings log, 2026-12-14, 13:22)
settles two subjects before one last reader: Simple Picker's weights and spread form, and which entries of the DCML
schema annotations are graded, each after a look-up. This file records what the two look-ups established and at which
object. **Nothing here changes an algorithm or a statement; the decisions are put to the user separately.** The
clones named were made in the Cowork session's cloud workspace, not in `C:\s\MS`, and are not held by the project.

## 1. Where the authors fix Simple Picker's weights and spread

**Object:** IDyOM, Marcus Pearce's own software (the first author of row 2), `https://github.com/mtpearce/idyom`,
cloned with its full history on 2026-12-14, tip `3da4b9998f…` (2026-10-12); the file `apps/segmentation.lisp`, its
header *"Created: <2008-03-13 …>"*, added to the repository on 2016-04-21 (commit `f0036fc`), changed in 2020, 2022
and 2023 (seven commits touching it); and `utils/utils.lisp`.

Established [checked: the file at the tip, lines 64 to 109; `utils/utils.lisp` lines 151 to 157]:
- The peak picker's test at note *n*: *S_n ≥ S_{n+1}*, *S_n > S_{n−1}*, and *S_n > k · sd(window) + mean(window)*,
  the window being every earlier strength (`window-size` nil by default), *k* 1.28 by default.
- The mean is linearly weighted by default: the weights are 1, 2, …, *m* over the *m* earlier strengths, the earliest
  weight 1 and the latest *m* (`linearly-weighted-arithmetic-mean`, its weights reversed into that order before use).
  So the weights are an onset's ordinal number among the earlier strengths counted from 1 at the earliest: a slope of
  one, all above zero.
- The spread is **not weighted**: `utils:sd`, the sample standard deviation of the window about its unweighted mean,
  divided by the count less one. It is neither of the two forms the measurement-design file names (row 2's printed
  form, or the weighted standard deviation its words are read as naming).
- The first two notes are not candidates (*"first two notes are not boundary candidates"*); the first note is
  returned as an implicit boundary and the last as none.

In the first version in the repository (2016-04-21) the weights are the same (the list built latest-first, weights
*m* … 1 in that order, not reversed) [checked: `git show f0036fc:apps/segmentation.lisp`, lines 24 to 91]. Its spread
function `standard-deviation` applies `mapc`, which in Common Lisp returns its list argument, not the squared terms, so
as written it takes the square root of the sum of the strengths over the count less one [reading: Common Lisp's
`mapc`; not run]. `utils:sd`, added on 2019-04-01, is the version used since.

Not established: that this code is what produced row 2's 2008 results. The repository's history begins in 2016; the
file's header dates it to 2008-03-13; row 2 names no implementation of Simple Picker (it names Grouper's, p. 92)
[checked 2026-12-14, the session started 13:37: row 2's text layer searched for *software*, *implement* and *code*].

## 2. Whether a state of the schema repository's history matches Table 1

**Object:** `https://github.com/DCMLab/schema_annotation_data`, cloned with its full history on 2026-12-14: 296 commits
reachable from any ref; the default branch's tip is `76f810a1a5…`, our pin; one later commit, of 2026-04-21, on
the ref `dependabot/pip/tools/lxml-6.1.0`. The script `schema_annotation_history_census.py` beside this file counted the entries per variant folder
at every commit; its output is `schema_annotation_history_census_output_2026_12_14.txt` beside it. Its row for
`76f810a1a5…` (273 entries, nine subtypes differing) equals the device script's count of 2026-12-14 at the held clone
[checked: both outputs].

Established [checked: that output]: **no commit, at any date, has Table 1's count in all twenty subtypes.** The
closest differ in nine subtypes, as the pin does. From 2020-03-27 every commit holds 268 entries or more, except two
commits of 2022-07-19 on the ref `testbranch`, which hold none; the totals before then run from none up to 208; no
commit holds 244. So under the measurement-design file's present rule (an entry
shown counted only through a state matching Table 1), no entry of the schema record is shown counted.

**What the 244 are, from the authors' own code** [checked: `q5-schemata_code-ismir2020-32587e6-classify.jl` and
`…-ismir2020_classification.ipynb` in Academia's sources for chapter 6, question 5]: the notebook prints *"positives:
244"*, the count of rows marked as instances. `loadpiecedata` (classify.jl lines 63 to 121) takes every annotation file
of the schemata loaded as a positive; `cleancorpusdata` (lines 192 to 216) then removes every row whose notes cannot be
resolved against the schema's prototype in the lexicon (*"excludingincorrect instance"*). So the paper's 244 are, by
that code, the annotated entries that survive the authors' own check against the prototype, at the state of the
annotations the code was run on. [Conjecture, not established: the 29 entries beyond Table 1 at the pin are, wholly or
partly, entries that check rejects. Testing it needs the authors' `Polygrams.jl` and lexicon, run on the pin; that code
is not held and was not run.]

## Errors of this sitting in this file

One, of the seven tells of 2026-08-15 (a count asserted that was never derived), caught before landing: the first
draft gave the totals before 2020-03-27 as running from 104, read off a first-parent listing cut at eighty lines, and
said every later commit held 268 or more; the script's whole output shows totals from none and two later commits on
`testbranch` holding none. Corrected from the whole output.

## 3. The check of the two decision surfaces (13:29), after the user's conditional agreement

The user agreed to the recommendations *"if you are not going to quality check the decision surfaces"*; the check was
run before the agreement was recorded. Found:

- **Decision 2, a wrong statement:** the surface said IDyOM's repository *"only goes back to 2016"*. Its history begins
  2007-07-24 [checked: `git log --reverse` on the full clone]; `apps/segmentation.lisp` entered it on 2016-04-21, and
  whether the picker stood elsewhere in the repository before that was not established (a search of the whole history
  for `peak-picker` did not finish). **Decision 2, incomplete:** the code's spread differs from row 2's words
  (*"linearly weighted … standard deviation"*) as well as from its printed formula; the surface named the print only.
  Neither changes an alternative or the recommendation.
- **Decision 3, a fact the surface lacked** [checked: the notebook's saved outputs, cell 4 (loading and cleaning) before
  cell 5 (*"positives: 244"*)]: the authors' run printed thirty warnings *"excludingincorrect instance for <variant> in
  <piece>"*, each with the notes of the stage that failed, by note ID. Per variant: `fenaroli.2` 6, `fenaroli.2.flipped`
  6, `fenaroli.2.min` 5, `indugio.2` 5, `fonte.2` 3, `fenaroli.2.flipped.min` 2, and one each in `quiescenza.2`,
  `prinner.2` and `fenaroli.2.melcanon.min`. Against the pin's excess over Table 1 (section 2) these agree in eight of
  the nine variants; in `fonte.2` the run excluded three where the pin holds two more than Table 1. The run's schema
  list carries Table 1's counts as comments. The same cell 5 prints 191,002 negatives where the paper prints 190,994, so
  the saved run is not shown to be the paper's own. So the entries the authors' check rejects can very likely be
  identified from the warnings' note IDs at the pin, without running the authors' code [conjecture: the note IDs at the
  run's state and at the pin name the same notes; not checked]. This makes alternative C cheaper; it does not change
  the alternatives or the recommendation.
