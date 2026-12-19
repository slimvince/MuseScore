# The adjudication of the second pass over the third portion (L3), 2026-12-19

> Cowork, Opus. The pass is one parallel run: landing `52e326c578`, freeze `f1990c623e`, report `1cc4716fb4`
> (`records/cc/reports/cc_report_audit_pass2_portion3_2026_12_19.md`). All eight checks re-run on the clone at the
> freeze commit with the run's own lines: sweep 23 hits, batches 39, 53, 37, 52, 95 and 69, 0 problems each; `all`:
> 368 hits (232 new), 0 notes, disagreements on 85 rows, 80 of them ruling-driven. `src/` is unchanged since the start
> commit. Nothing here edits code or a frozen table.

## 1. The error estimate

| Source | Rows |
|---|---|
| The run's five errors (H-1-2, H-1-3, H-4-1, H-5-1, H-6-51) | 5 |
| `sectionrecordadapter.cpp:70` and `:80`, ESTABLISHED in the blind pass; the second portion's pass 2 made them UNFIT (its run 9), and H-6-2 and H-6-16 argue the same without writing the line | 2 |
| Batch 4's ruling-driven rows that carry a second ground of error (the report's §6), counted as errors to be safe | 10 |
| **Total** | **17 of 1,179** |

17 in 1,179 is 1.4%, with a Wilson upper bound of 2.3%, under the 5% limit: **the verdicts stand.** H-1-2 and
H-1-3 are contestable (the catalog ruling's full sentence calls exact matching no choice); counting them changes
nothing.

**The three matters the run raised:**
1. *Batch 4's blind table wrote PUBLISHED, not UNCLEAR.* The P6 record and the adjudication's §4 said batch 4 had
   written UNCLEAR; that was this side's misreading. Batch 4's 26 rows are ruling-driven like batches 1 and 5's, which
   is how the run counted them. Corrected here.
2. *Item 2 applied two ways.* Handled by §1's table: the ten rows with a second ground count as errors.
3. *Batch 5's six DUPLICATED rows moved to UNCLEAR.* The ruling's words ("where the blind pass wrote another word")
   cover them, so the move stands; the duplication itself is carried by the batch's DT-3 and DT-6 hits.

## 2. The new hits (232)

**Withdrawn, false at the code (the self-checks):** H-3-5 (It/ii is a candidate), H-3-24 (the copy is OI-196, a
bounded interim), H-1-39 (the only encoding that can match). **Repeats:** H-3-12 of H-6-10, H-3-16 of H-6-60, H-S-4
of H-6-3, H-S-2 of H-6-4, H-S-11 and H-S-12 of H-6-24 and H-6-25, H-S-1 of OI-196, H-S-19 of the second portion's
H-7-42, H-3-37 of its H-4-13. That leaves about 220.

| Outcome | Hits |
|---|---|
| Live code against the specification, class 1: into the fix plan | 35 |
| Unwired code (vocabulary, progression, function, grouping), class 6: no fix while unwired; owed before wiring | 162 |
| Legacy arm, class 6 (the five proposed class 1 on the legacy arm are moved to 6, as in the second portion) | 12 |
| Class 5, live | 3 |
| The audit's own tools and tables (APPARATUS) | 12 |

**The live ones in brief:** the chord-staff emitter's own copies of preference defaults, ticks per quarter and mode
positions (H-6-3, H-6-4, H-S-3, H-S-5); a record that carries the tonic's spelling twice from two sources (H-3-13);
the bass and pivot-label fields that disagree with their own spellings and keys (H-6-60, H-6-63); a degree defined two
ways on the record arm (H-6-6); the emitter re-deriving chord tones and the key-signature tonic instead of reading the
record (H-6-7, H-6-8); each bridge formatting its own chord symbol beside the record's (H-6-9); a [0,1] threshold
compared with a gap in nats (H-6-15); a failed record that writes nothing and reports nothing (H-6-50); a chord skipped
whole when no voicing can be built (H-6-51); the look-ahead constant read as three different counts (H-6-64);
comments that claim identities or "complete" carriage the code does not bear out (H-6-58, H-6-59, H-6-68, H-6-69).

**Tags:** H-3-2 (the provenance include goes to L2) and H-6-37, H-6-38 (the exposure gate's rows go to L3) are
accepted.

## 3. For the user

1. **The inventory's branch scan.** The run's self-checks said the generator gives no row for a `while` loop, a plain
   `if` on a line that also holds an `else if`, or table entries written as calls (H-3-35, H-1-36; the report's §10).
   At the generator: its definition of a branch is `if`, `switch` and `?:` (its docstring), so loops are outside by
   design, and table entries with no number carry no literal row by P1's rule; the one bug is the skipped plain `if`,
   which gives 2 rows (`jointrender.cpp:81` and `:83`, both in this portion; none in the first two). Proposed (as
   corrected in the project chat before the answer): fix it, and give the 2 rows their verdicts and counts in the P4
   run.
2. **Problem types.** Proposed: add one new type, comments that name layers by an old numbering ("Layer 5/6");
   and widen DT-26 to cover "tests only" claims made from a search of `src/` alone while the batch tool reads the
   field, rather than add a second type.

**Ruled 2026-12-19, 10:58, "as recommended":** both, as proposed in §3 (the rulings log).
