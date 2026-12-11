# Chapter 4's fresh-reader findings, checked at the objects, 2026-12-11

> Cowork, the sitting started 11:33 on 2026-12-11 (`claude-opus-5-5`). The findings are those of
> `fresh_reader_report_chapter4_2026_12_11.md` (same folder; line numbers there refer to the specification file at
> 196,401 bytes). Each was checked here at the object named, read only. **Nothing in chapter 4 has been changed for any
> finding**: this sitting handed over at a verified stop on two degradation tells of its own (below), before applying
> them. The direction given for each is a proposal for the next sitting, to be weighed by it, not a decision.

## Checked: the finding holds

| # | Checked at | Result | Proposed direction |
|---|---|---|---|
| 1 | the `Proofreader` line of `analysis.txt` in the 100 chorale folders that hold `analysis_BCMH.txt` (clone `aa7539f1cf`) | 19 name two proofreaders, 51 one, 30 none; chorale 001: analyst Andrew Jones, proofreaders Tymoczko and Robb; 050: analyst Tymoczko, proofreader Robb | M-S32 (d) 2, M-S33's defense, §C4.5 item 3: "an analyst, and up to two proofreaders (19 two, 51 one, 30 none)" |
| 2 | M-S16 (d) lines 750 to 753; M-S24 (d) line 1200 | M-S16 (d) is asymmetric on purpose; the target's share is graded only where the ground truth carries one | M-S33 (c): publish every share in both orientations, or name those that are symmetric |
| 3 | M-S31, M-S33 (b) and (d), M-S38 (a), read at the file | M-S33 (d) keeps M-S15 (a) for the analysis (either annotator credited); M-S38 (a) compares with the compared side, credited only with the reference's readings | M-S38 (a): for the paired comparison, grade the analysis's acceptable share as the compared side's is (reference readings only), M-S33 (d)'s value beside |
| 4 | rulings log lines 2010 to 2026 | the ruling says "flags or discounts"; "leaves out" is not in it, and M-S16 (c), (d) and M-S35 (b) leave pieces or passages out | M-S36 (c) and §C4.5 item 4: back to the ruling's words |
| 5 | `tools/dcml/mozart_piano_sonatas/harmonies/K279-1.harmonies.tsv`, `tools/dcml/beethoven_piano_sonatas/harmonies/01-1.harmonies.tsv` | both exist | M-S32 (d) 3 and 4: the DCML side is graded from these originals (M-S32 (b)), the alignment of their bars to the *When in Rome* score to be stated |
| 6 | the `Note` lines of the TAVERN `analysis*.txt` files | also: unsupported `Cto7/V` replaced by `viio7/V` (14), "moved modulation to Bb earlier" (2), "V-V7 simplified to V7" (2), "difficulties with cadenza measure(s)", alignment difficult to the end (6), time signatures moved or removed | M-S32 (b), OQ-M7: the conversion changes labels and key-change places; list the kinds, and bear it on M-S39 on TAVERN |
| 7 | guide lines 95 and 96 (its only `\|\|`); M-S3's kept defense lines 234 to 235 | the guide gives `\|\|` a pivot meaning only, no phrase meaning; M-S3's defense says the two documents differ on `\|\|` | §C4.3: drop "agree ... one meaning at each place in both"; state the place rule as a reading built on the paper, not on agreement |
| 8, 9 | count of `\|\|` places in the 1,456 `analysis*.txt` files of the clone (script `$HOME/bars.py` in the device shell's scratch, not kept) | before a beat token 1,383 (1,276 in chorale native files); end of line 3,228 (731); between numerals with a key token after 74 (21); between numerals with no key token after 4 (`m4 V \|\| V`, Monteverdi Book 3 no. 1); opening the line 3 (`m6 \|\| d: i b3 III`, Book 3 no. 14) | §C4.3: cite the count; mark the end-of-line reading [reading]; state what the rule does with the two rarer places |
| 10 | desk simulation line 25 (kern sources staged for 001 to 003), line 76 (004 and 005 read off the annotations) | full textures read for three chorales | M-S35 (b), §C4.5 item 4: "three" |
| 11 | M-S10 lines 415 to 422; §C1.4 item 3 lines 488 to 492 | M-S10 requires one annotation named and names none; §C1.4 item 3 says the file is not stated | M-S33 (a): it names the native file itself, as a reading for ratification; drop "the gate's existing source" or label it |
| 12 | #21 (`docs/rules/guiding_principles.md` lines 131 to 135); OI-179 lines 226 to 235; M-S10's falsifier | the proxy's validation is owed before a value from it bounds a residual or carries an "irreducible" verdict, and until then it "is not the ceiling #21 names"; #21 expects irreducible verdicts read against the ceiling | M-S38: a precondition on between-tradition pairs (no verdict of (b) or (c) until the proxy is validated); declare (c)'s "never irreducible" as a narrowing, a reading for ratification |
| 13 | the draft's §4 (lines 55 to 58); chapters 2 and 3 searched for seed, inject, oracle, reproduc, hash, establish; M-S9 (b) line 380 | four of the five tests are not stated (hand-verified check, seeded disagreement, reproduction, tool commit stamp); the corpus pin is M-S9 (b) | §C4.5 item 6 and A12: "four of the five" |
| 14 | census TSV | the 51 Mozart movements are from 17 sonatas | M-S36 (a): count works, not movements |
| 15 | chapters 0 to 3 searched for `**harm` and Humdrum | no reading of BCMH's spines is pinned | a clause in chapter 4 (M-S35) pinning that reading, so no ratified statement is amended for it |
| 16 | §0 line 120 | a declared bound is a condition not establishable at an inspectable object | M-S37: "stated beside it" instead of "as declared bounds", keeping "declared bound" for the independence class |
| 17 | the terms table; M-S32 (c) | **source** is defined as an origin and used for a document | "a document" or "a record" where a document is meant |
| 19 | `progress.md` and `progress_full_before_consolidation_2026_12_11.md` (no "with chapter 4", no "object") | not found | §C4.3's lead-in: drop the clause or find its record |
| 23 | `gate_and_preset_policy.md` lines 180 to 192 | clause (iii) is about our own outputs; the first sentence is the human-annotation rule | §C4.5 item 9: cite line 180's sentence |
| 24 | OI-179 lines 133 to 141 | they hold the answers, not the questions | §C4.5 item 3: read the questions where recorded (the reader names lines 302 to 312 for the re-ask) |
| 25 | §C4.1, read at the file | "is put to the user (M-S34)" is stale | staleness fix |
| 26 | the census summary | counts only | §C4.5 item 2: "counts 100 such folders" |

## Not checked here

18 (desk simulation's "in these five"), 20 (music21 lines 832 to 834), 21 (spine reads per chorale), 22 (TAVERN pp. 730
and 731), 27 (reserved words; the count of about 53 *figure* uses not recomputed). For 27: chapter 4 is new text, so
`docs/rules/conventions.md` forbids new collisions in it; chapters 1 to 3 use *figure* in the same sense (the carried
reserved-word finding, `progress.md` "Next" item 4), so the replacement word should be chosen for the whole file.

## The M-S28 (f) amendment and the fit

Checked at the file: M-S28 (f) widens the contested moments of M-S15 (a) "on the local-key share", and M-S20 (a) fits
L2's weights to the acceptable share of the whole label, whose components include the local key (M-S24). Neither the
ratified nor the amended (f) says whether the pivot widening reaches the whole label. If it does, the amendment changes
what the fit credits at side-by-side pivots, and bears on the algorithm as the specification defines it, as chapter 3's
question 1 did [reading]. The ratification surface must say so, not call it documentation only.

## This sitting's own errors (the user's addendum of 2026-12-05, part B)

In §C4.5, written by this sitting: item 6, a count never derived ("two of the draft's tests"; its own searches showed
four) — a degradation tell; item 3, lines cited [checked] for what the questions were, which hold the answers — a
degradation tell (a record cited for a claim it does not carry); item 4, the 10:40 ruling widened (finding 4) and five
chorales relayed (finding 10); item 2, [checked] wider than the summary (finding 26). Also: a first shell command
chained with `&&` failed on one part and hid the rest (rerun separately); the census script first run outside the
nested clone (0 files; rerun inside it).
