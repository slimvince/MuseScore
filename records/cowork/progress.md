# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. Rulings from 2026-12-08 on:
`records/cowork/rulings/cowork_rulings_log.md`. History is in git.

## State (2026-12-09, written by the Cowork sitting that checked chapter 1 and had it ratified, model `claude-opus-5-5`)

- **Chapter 1 of the measurement-design specification (the ground truth) is RATIFIED**, "A" on all four questions of
  `ratification_surfaces/cowork_measurement_design_chapter1_ratification_surface_2026_12_09.md` (the rulings log,
  2026-12-09, 15:31, 15:33, 15:36, 15:37): M-S5 as derived (no global key from a RomanText analysis); OQ-M3 left open,
  to the audit with A3, convention 2 unamended; the file keeps the L2/L3 form, the template's fourteen-section
  question open for all derived specifications together; chapter 1 ratified as corrected after its fresh-reader check
  (its §C1.6). The rulings are written into the chapter and the surface's banner, former wordings kept.
- **Batch 29's point (a) corrected** in `reading_pass/research_sorting.md` (Dorian and Phrygian added, checked at
  `dcml-reference.html`), former wording kept in its closing section *Corrections of 2026-12-09*.
- **Errors made and classed this sitting:** two, both found by its own checks before landing, neither a degradation
  tell: a re-wrapping pass that touched unchanged lines (redone on changed paragraphs only, word stream compared
  equal); an insertion in M-S3 (e) that made "its" refer to the wrong corpus (reordered).
- Session-start comparison values (keep this entry on one line: the landing run reads it as one line): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- **Five files are on the disk, not yet in git,** each written through the commit tool and proved by staging back:
  `cowork_derived_specification_measurement_design_2026_12_09.md` (new since `604c172476…`), the surface above (new),
  `reading_pass/research_sorting.md` (modified), the rulings log (modified) and this file (modified). The standing
  landing run's landing set takes all five (its §1 check 4) [checked at the instruction's text].
- Container side only: searches, `pdftotext` and `python3 -I` scripts on staged copies; no device-shell call was made.

## The step in hand and its progress

Chapter 1: done (derived, checked, ratified). Next in the phase: chapter 2, the common rules of every measurement (the
unit, declined cases and denominators under conventions 4 to 6, grading by direction under convention 7, uncertainty
#24, held-out data #20, what L2's score weights are fitted to, the observables of B1 to B9), derived on the ratified
chapter 1 under the standing reads (conventions first, then independent sources, then today's design for comparison).
OQ-M1 is chapter 2's.

## Next

1. **Claude Code, model Sonnet:** the standing landing run, `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`,
   which lands the five files above.
2. **A new Cowork sitting, model `claude-opus-5-5`:** first verifies the landing at the git objects (the five paths in
   the new commit's tree, the chapter and the surface at the blobs written here), then derives chapter 2. Literature
   questions for chapter 2 go to Academia first (the standing file §1 item 15).
3. **Carried:** the standing file's §4 and its Owed list, items 14 and 15 among them; the audit questions of chapter 1
   (§C1.4's nine findings, A1 to A3, OQ-M3) wait for the audit phase.

## Who does what

1. Start a new Claude Code session with model Sonnet and paste exactly: Read and execute `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
2. Wait for it to finish, then start a new Cowork session and paste: Read and follow C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section.
3. Do not start the new Cowork session before the landing run has finished, and do not change any file in `C:\s\MS`
   in between.
