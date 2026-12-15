# Before the audit: three questions on the reserved-word cleanup, one principle, and six rule wordings

> **Short-form surface, NOT RATIFIED.** Cowork, 2026-12-15, the session started 19:01 on `records/cowork/progress.md`
> ("Next", item 1 (c)), model `claude-opus-5-5`, at `refs/heads/master` = `8f4c24d687…`. It needs no check after it
> is presented, so it ends with all three questions, which may be answered together or one at a time (R-3, ruled
> 2026-12-15, 18:52).
>
> **Algorithm: none.** Nothing here changes the analysis method as the specifications define it. Question 1 chooses
> which documentation is edited; question 2 reads a principle about how numbers enter documents; question 3 words
> rules of the working method. The method currently decided is the one §3 of
> `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (the standing file) states, unchanged.

## What this is for

The measurement-design phase is closed, and its retrospective was ratified at 18:52 today. Before the audit opens,
three things it left are done in this order: count the remaining reserved words, place every owed item and report
finding, then one surface with what still needs you. The first two are done and landed:
`records/cowork/reserved_words/remaining_words_count_2026_12_15.md` (the counts, with the script beside it) and
`records/cowork/edit_lists/placement_list_owed_and_report_findings_2026_12_15.md` (every owed item and finding
placed). This surface carries what is left. Your answers decide what goes into the next gathered list of
documentation fixes and its one Claude Code run before the audit.

## Question 1. Which reserved words does the cleanup take next, and in which files?

**Background.** Our writing convention (`docs/rules/conventions.md`, lines 50 to 79) keeps twenty words that also
have a music-theory meaning (such as *key*, *note*, *root*, *interval*) for that musical meaning when they stand
alone. A non-musical use must be qualified: *map key*, *remark*, *underlying cause*, *uncertainty range*. Text
already written is cleaned word by word, in batches you choose. The word *figure* was the first, and it took five
sittings and one Claude Code run. The retrospective ruled that the other nineteen are counted before any is chosen.

**The count** (six specifications at the current commit; Appendix B of `FRAMEWORK.md`, which is never edited, left
out). A use is counted as *bare* when it stands alone: not inside code quotes, not joined by a hyphen, and not
already qualified the way the convention says. **The count does not tell a musical use from a non-musical one**, and
only non-musical bare uses need editing. Bare uses in all six files:

| *note* 834 | *key* 600 | *root* 297 | *part* 268 | *score* 246 | *interval* 226 | *rest* 178 | *beat* 147 | *mode* 145 | *measure* 119 |
|---|---|---|---|---|---|---|---|---|---|
| ***tie* 99** | ***scale* 67** | ***register* 53** | ***resolution* 35** | ***instrument* 17** | ***stem* 17** | ***dynamic* 17** | ***flat* 12** | ***sharpen* 5** | **all 3,382** |

The measurement-design file holds 1,365 of them; the other five hold 282 to 482 each. The per-file table is in the
counts file.

**A. Read a small random sample of each word first.** A script draws 10 bare uses of each of the 19 words (190 in
all, a fixed seed so the draw can be repeated). One sitting reads them and sorts each as musical or not, which gives
each word an estimated non-musical share with its uncertainty range. You then choose words with that in hand.
*Towards the objective:* points the cleanup at the words most likely to mislead a reader of the specifications in the
audit, since today's counts cannot tell those words apart. *Towards the principles:* #5 (gather facts when they may
be scarce) and #24 (each share carries its uncertainty); stays inside Ruling 30's order (inventory first, then
batches you choose). *Meta level:* one sitting on documentation before the gathered list is written; it edits
nothing.

**B. Take the six least-used words now**: *instrument*, *stem*, *dynamic*, *flat*, *sharpen* and *resolution*, 103
bare uses in all, each sorted whole and the non-musical ones qualified in the next gathered list.
*Towards the objective:* small; these are the words a reader of these files is least likely to meet. *Towards the
principles:* inside Ruling 30. *Meta level:* about one sitting of sorting, then edits in a run that happens anyway.

**C. Take no word before the audit.** The convention binds every new text (and the check of added text, R-1 below,
enforces it), and the cleanup resumes after the audit with these counts.
*Towards the objective:* leaves the specifications the audit reads as they are now. *Towards the principles:* not
against Ruling 30, which fixes the order and not the timing. *Meta level:* none now.

**Recommendation: A.** The counts show the cleanup is large but not where its cost is worth paying. A sample of 190
readings settles that for about one sitting, and it is the step that turns 3,382 into a choice you can make on facts.
If you would rather keep the pace, C is the alternative I would weigh next; B spends its sitting where the gain is
smallest.

## Question 2. Does principle #17 (f) reach a published study's number written into a specification?

**Background.** Principle #17 (f), as `CLAUDE.md` states it: *"no hand-transcribed measurement numbers — values
enter docs only via generated artifacts (the `manifest.json` pattern)."* Its full home,
`docs/rules/guiding_principles.md`, now reads *"measured values enter docs only via generated artifacts"* [relayed:
the *figure* run's report]. On 2026-12-11 a Claude Code run found two open questions of the L2 specification that quote
a published study's numbers by hand: OQ-L2-34 (*"1,420 of 1,761 internal cadences"*) and OQ-L2-35 (F1 values of 90%
and 86% against 93% and 95%), each worded as the study's own value. It left open whether #17 (f) reaches them. No specification statement rests on either number yet: in the six specifications they stand only inside those two
open questions [checked: L2 lines 2722 and 2730, the only hits].

**A. It does not reach them.** #17 (f) is about this project's own measured values. A published value is cited to
its paper and is checked at the paper when a specification statement first rests on it (the standing file §1 item
15). Nothing to edit.
*Towards the objective:* the check that matters happens when the number starts to carry weight. *Towards the
principles:* #17 (f) read for what it protects (our measurements reproducible, #16); §1 item 15 covers the rest.
*Meta level:* none.

**B. It reaches them.** Each published value enters a specification only through a generated extract of its paper,
as our measured values do.
*Towards the objective:* the same, earlier. *Towards the principles:* a literal reading of *"values"*. *Meta level:*
a new extract step for every research number a specification quotes.

**Recommendation: A.** The paper is the source a published value can be checked against. Copying it into a generated
file adds a step without adding a check.

## Question 3. The six rule wordings, at their homes

The retrospective's R-1, R-3, R-5, R-6, R-7 and R-10 are ruled. Only their exact words are yours to approve, because
none was adopted with the ruling. **Documentation only; no algorithm.** Each goes into the next gathered list as
written here.

**R-1, a script checks added text** (the standing file §2, new item 9; §1 item 24's *"its script and wording to come
with the next gathered list"* then reads *"written as §2 item 9"*):
> 9. **Added text is checked by a script before the user sees it** (R-1 of the measurement-design phase's
> retrospective; the rulings log, 2026-12-15, 18:52). The sitting that writes a wordings surface or an edit list runs
> `records/cowork/edit_lists/added_text_check.py` over the text the surface or list adds. The script prints each
> British spelling and each bare use of a word of the known-collisions list (`docs/rules/conventions.md` lines 50 to
> 59), and the writer either qualifies each hit or records it as musical. The script uses the form rules of
> `records/cowork/reserved_words/remaining_words_count.py` (one path, #6) and is checked once against a hand search
> before it is used (#19). Existing text is not checked; the whole-file checker stays held (§1 item 24).

**R-3, several questions answered together.** At three homes:
- *The standing file §1 item 22*, its last two sentences replaced by:
  > **For both forms**, a surface that needs no check after it is presented ends with all its questions, each with its
  > recommendation; the user may answer any or all of them together, or say *as recommended*, and a question he wants
  > to take alone is then put alone. A surface that still needs a check after it is presented says so at its top, and
  > its questions come in a later turn, after that check, one decision per turn (the rulings log, 2026-12-14, 16:52
  > and 16:53; R-3 of the measurement-design phase's retrospective, 2026-12-15, 18:52).
  The words *"one decision per turn"* earlier in that item then read *"one decision per turn where the questions come
  after a check"*.
- *`docs/rules/conventions.md` line 349*: *"a surface that needs no such check ends with its question (2026-12-14,
  16:52 and 16:53). **ONE DECISION PER TURN** (2026-08-21)."* becomes:
  > a surface that needs no such check ends with ALL its questions, each with its recommendation, and the user may
  > answer them together (2026-12-14, 16:52 and 16:53; R-3, 2026-12-15, 18:52). **ONE DECISION PER TURN**
  > (2026-08-21) holds for questions put after a check, and for any question the user asks to take alone.
- *`CLAUDE.md`, its line on decision surfaces*: *"ending with its question unless it still needs a check after it is
  presented (then the question in a later turn, after the check); one decision per turn"* becomes:
  > ending with all its questions, which may be answered together, unless it still needs a check after it is
  > presented (then the questions in a later turn, after the check, one decision per turn)

**R-5, cite a passage by its name** (`docs/rules/conventions.md`, a new paragraph after line 174, the paragraph on how
far documentation sync reaches, which already names D-307):
> **★ A SPECIFICATION CITES ANOTHER PASSAGE BY ITS IDENTIFIER, NOT BY LINE NUMBERS (R-5 of the measurement-design
> phase's retrospective; the rulings log, 2026-12-15, 18:52).** In specification text, a reference to another passage
> names its statement or question identifier (L3-S17, M-S52 (d), DP-P, OQ-M21). Line numbers stand only inside a
> *[checked: …]* label, as the record of where a passage was read at a named blob, and are not re-aimed when the file
> changes; a gathered list carries no re-aim of such a label. *Why:* each edit above a cited line made such a
> citation wrong until it was re-aimed, and four runs of that phase reported such drift. D-639 already puts a stale
> anchor outside the documentation-sync half, and D-307 already forbids citing code by line number.

**R-6, the read rule reaches the computer's files, not the container's copies** (`docs/rules/conventions.md`, a new
paragraph after line 416, the end of the read rule; the progress file's opening already carries it):
> **★ THE COWORK SIDE'S CONTAINER COPIES ARE OUTSIDE THE RULE (R-6 of the measurement-design phase's retrospective;
> the rulings log, 2026-12-15, 18:52; a narrowing of the sandbox clause above, ruled 2026-08-09).** The mount this
> rule guards against is, in today's setup, the device shell's view of the working tree. A file the Cowork side has
> staged into its container is a copy taken at one moment, which the Read tool and a shell utility read from the same
> container file. So shell text utilities may read container files (staged copies and the session's own scratch
> files) and git object output. Working-tree files on the computer are still read only as staged copies, never with a
> shell text utility in the device shell, and a slip of that is still recorded and classed. A staged copy is staged
> again before anything is derived from it if the file on the computer may have changed.

**R-7, where the order of work is written.** At two homes:
- *`CLAUDE.md`, its corollaries paragraph*: *"The order of work is `cowork_engage_arc_plan.md`."* becomes:
  > The order of work is `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md` §3 (the phases, their
  > order and each phase's closing act); where the work stands is `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §4.
- *`cowork_engage_arc_plan.md`, a new last paragraph of its banner* (after line 6):
  > **Superseded for the order of work, 2026-12-15** (R-7 of the measurement-design phase's retrospective; the rulings
  > log, 2026-12-15, 18:52): the order of work is `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md`
  > §3, and where the work stands is the standing file §4. The governing rule and the two placement rules below are
  > not superseded by this line.

**R-10, a date window carries a time** (`docs/rules/bash_rules.md`, a new paragraph after its last line; not a third
numbered rule, so its *"Two rules that apply to every bash command"* stays true):
> **One rule for `git log` (R-10 of the measurement-design phase's retrospective; the rulings log, 2026-12-15,
> 18:52).** A `--since` or `--until` names a time as well as a date. Without a time, git reads the date at the
> current time of day and leaves out the hours before it.
> - BAD:  `git log --since=2026-12-09`
> - GOOD: `git log --since='2026-12-09 00:00'`

## The questions

1. **Question 1, the reserved-word cleanup:** A (a sample of 10 bare uses per word, read and sorted first), B (the
   six least-used words now) or C (no word before the audit)? *Recommended: A.*
2. **Question 2, principle #17 (f):** A (it does not reach a published study's value) or B (it does)?
   *Recommended: A.*
3. **Question 3, the six wordings:** adopted as written, or amended where you say? *Recommended: as written.*

You may answer all three together, for example *"as recommended"*, or any one alone.
