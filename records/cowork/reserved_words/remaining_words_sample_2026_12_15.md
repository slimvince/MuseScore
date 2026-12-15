# The sample: 10 bare uses of each remaining reserved word, read and sorted

> Cowork, 2026-12-15, the session started 19:15 on `records/cowork/progress.md` ("Next", item 1 (c)), model
> `claude-opus-5-5`, at `refs/heads/master` = `8f4c24d687…`. Ruled by question 1, alternative A, of
> `ratification_surfaces/cowork_pre_audit_cleanup_surface_2026_12_15.md` (the rulings log, 2026-12-15, 19:15): a
> sample of each of the 19 remaining words is read and sorted, and the user then chooses the words for the next
> gathered list. **Algorithm: none.** This file estimates; it decides nothing. The choice it ends with is the user's.

## What was drawn, and how it was sorted

**The draw.** `remaining_words_count.py` beside this file, given two options in this sitting: `--sample 10 20261215`
drew 10 bare uses of each word (all 5 of *sharpen*), 185 in all, uniformly from the word's bare uses in the six
specification files with Appendix B of `FRAMEWORK.md` (its line 1913 to the end) left out, with the fixed seed 20261215.
The files are the blobs R-8 counted (`remaining_words_count_2026_12_15.md`; the six staged copies hashed equal to their
blobs in the tree of `8f4c24d687…` in this sitting). A *bare* use is one R-8 counted as bare; the form rules are the
script's own, unchanged. Running the same command again gives the same draw (done once in this sitting).

**Established before use (#19).** The script's output without the new options is byte-identical to the landed
version's. Each word's pool of bare uses equals its total in R-8's Table 1, word by word, 3,382 in all. The share and
range arithmetic was checked by hand on *tie* (6 of 10: the Wilson 95% range 0.31 to 0.83, and 0.6 × 99 = 59 uses).

**The sorting.** One reader (this sitting) read each drawn use in the text around it and gave it one code:
- **M**, the musical sense, which the bare word carries (it conforms);
- **V**, a non-musical sense the convention lets stand bare: the verb *to measure* (`docs/rules/conventions.md`
  lines 64 to 65);
- **N**, a non-musical sense the convention says must be qualified.

An N use also gets **F** where it stands inside a kept former wording (*"(was: …)"*) or **Q** where it stands inside
quotation marks (a ruling's or a source's words). Such a use is not edited by the cleanup. A mention of the word
itself (the convention restated in a file's banner, as at L2 line 42 and the voice-leading axis file's line 86) is
sorted M. Each row, with its file and line, is in `remaining_words_sample_2026_12_15.tsv` beside this file.

**Judgment calls a second reader might sort differently:** row 11 (*whole-score* broken across a line end, sorted M);
row 77 (*"Derived, for ties"*, a source-class line beside L2-S43's rule for tied readings, sorted N); row 127 (*"a
graded strength per interval"*, the gap between two successive events in a published boundary model, sorted N).
The rows inside a `>` quoted block (rows 34, 98, 177) are not marked F or Q, because the text around them does not
show whose words they are. The sort was not checked by a fresh reader: it decides only which words are chosen, and
every use of a chosen word is sorted again, whole, when its edit list is written.

## The result

Printed by `remaining_words_count.py . --appendix-b-line 1913 --shares remaining_words_sample_2026_12_15.tsv`:

| Word | Bare uses | Sampled | M | V | N | of N, kept (F or Q) | Share N | 95% range of share N | Estimated N uses (range) |
|---|---|---|---|---|---|---|---|---|---|
| *instrument* | 17 | 10 | 6 | 0 | 4 | 0 | 0.40 | 0.17 to 0.69 | 7 (3 to 12) |
| *score* | 246 | 10 | 8 | 0 | 2 | 0 | 0.20 | 0.06 to 0.51 | 49 (14 to 125) |
| *key* | 600 | 10 | 10 | 0 | 0 | 0 | 0.00 | 0.00 to 0.28 | 0 (0 to 167) |
| *measure* | 119 | 10 | 4 | 4 | 2 | 1 | 0.20 | 0.06 to 0.51 | 24 (7 to 61) |
| *stem* | 17 | 10 | 9 | 0 | 1 | 1 | 0.10 | 0.02 to 0.40 | 2 (0 to 7) |
| *note* | 834 | 10 | 9 | 0 | 1 | 0 | 0.10 | 0.02 to 0.40 | 83 (15 to 337) |
| *mode* | 145 | 10 | 10 | 0 | 0 | 0 | 0.00 | 0.00 to 0.28 | 0 (0 to 40) |
| *tie* | 99 | 10 | 4 | 0 | 6 | 0 | 0.60 | 0.31 to 0.83 | 59 (31 to 82) |
| *dynamic* | 17 | 10 | 10 | 0 | 0 | 0 | 0.00 | 0.00 to 0.28 | 0 (0 to 5) |
| *register* | 53 | 10 | 2 | 0 | 8 | 1 | 0.80 | 0.49 to 0.94 | 42 (26 to 50) |
| *beat* | 147 | 10 | 10 | 0 | 0 | 0 | 0.00 | 0.00 to 0.28 | 0 (0 to 41) |
| *scale* | 67 | 10 | 8 | 0 | 2 | 0 | 0.20 | 0.06 to 0.51 | 13 (4 to 34) |
| *interval* | 226 | 10 | 7 | 0 | 3 | 1 | 0.30 | 0.11 to 0.60 | 68 (24 to 136) |
| *resolution* | 35 | 10 | 10 | 0 | 0 | 0 | 0.00 | 0.00 to 0.28 | 0 (0 to 10) |
| *sharpen* | 5 | 5 | 0 | 0 | 5 | 0 | 1.00 | exact (whole pool) | 5 (5 to 5) |
| *flat* | 12 | 10 | 5 | 0 | 5 | 0 | 0.50 | 0.24 to 0.76 | 6 (3 to 9) |
| *root* | 297 | 10 | 10 | 0 | 0 | 0 | 0.00 | 0.00 to 0.28 | 0 (0 to 82) |
| *part* | 268 | 10 | 2 | 0 | 8 | 4 | 0.80 | 0.49 to 0.94 | 214 (131 to 253) |
| *rest* | 178 | 10 | 6 | 0 | 4 | 1 | 0.40 | 0.17 to 0.69 | 71 (30 to 122) |
| **All nineteen** | **3382** | | | | | | | | **645** (sum of the range ends: 293 to 1578) |

**How far the numbers reach.** Ten readings per word give wide ranges: a word with no non-musical use in its ten can
still hold up to 28% of them. The Wilson range leaves out the correction for a small pool, so for *instrument*,
*stem*, *dynamic* and *flat* (12 to 17 uses, 10 of them read) it is wider than needed. The last row's range adds the
per-word range ends, so it is wider than a joint 95% range. The sort is one reader's.

**What the reading showed beyond the counts** [reading]:
- The non-musical uses fall into a few kinds: *register* for the decisions register; *tie* in the sense of L2-S43's
  tie-break among readings (its flag and its order); *part* for a portion or component; *flat* for a featureless profile or an
  unnested sequence; *sharpen* for "made more precise"; *instrument* for a measurement tool.
- Some non-musical uses are verbs for which the convention names no qualified form: *rests on* (rows 177, 180, 182)
  and *stem from* (row 50, inside a quotation). Fixing such a use means rewording it (*depends on*), not adding a
  qualifier, which is a wording to approve.
- Half of *part*'s non-musical uses in the sample (4 of 8) stand in kept former wordings, which are not edited.
- Six words had no non-musical use in their ten: *key*, *mode*, *beat*, *resolution*, *root*, *dynamic*.

## The choice: which words go into the next gathered list

**Algorithm: none.** Documentation only. Every alternative sorts each chosen word's bare uses whole, qualifies its
non-musical uses (or rewords a verb, the wording put to the user), and leaves kept former wordings and quotations as
they stand. The sums below are of the table's rows, computed by a script in this sitting.

**A. The five words whose uses are most often non-musical and that are few:** *sharpen*, *register*, *tie*, *flat*,
*instrument*. 186 bare uses to sort; about 119 non-musical (the range ends sum to 68 to 158).
*Towards the objective:* removes the collisions most likely to mislead a reader of the specifications in the audit
[reading: *register* and *tie* each name a musical thing those files also discuss]. *Towards the principles:* inside
Ruling 30's per-word batches. *Meta level:* fewer edits than the *figure* list's 189 [relayed: the standing file,
Owed item 19], inside the run that happens anyway.

**B. A plus *part* and *rest*.** 632 bare uses to sort; about 404 non-musical (229 to 533).
*Towards the objective:* also takes the two words with the most estimated non-musical uses, though *part of* or
*the rest* is seldom read in the musical sense [reading]. *Towards the principles:* inside Ruling 30. *Meta level:* more than
three times A's sorting, and *rest*'s verbs need wordings approved.

**C. A plus *part*.** 454 bare uses to sort; about 333 non-musical (199 to 411).
*Towards the objective:* between A and B. *Towards the principles:* inside Ruling 30. *Meta level:* about two and a
half times A's sorting.

**Recommendation: A.** It takes the words where a reader is most likely to be misled for the smallest cost, and
keeps the pre-audit run small. *part* and *rest* are the natural next batch, after the audit.

**The question:** A, B or C, or other words you name? *Recommended: A.*
