# Run 14, piece O: the cause of the crash seen in run 13 (OI-397)

Landing commit `2c4a93dc01387244cd1428beabdffd259711153a`. All stacks and run results are in `O_evidence.txt` beside this file, written by a script from
the logs. Nothing in the program was changed.

## The answer

**The crash is not the suspected kind.** No symbol is removed while a list is gone through. It is a null pointer in MuseScore's own layout, reached only
because run 13's driver loads a score without ever laying it out. Existing chord symbols are not needed for it. **So item 2 is held.**

**A user does not reach this crash through the command**, as far as the code shows: MuseScore lays out every score when it opens it.

**The two loops OI-397 names are a separate, real fault** that a user can reach. A copy of the loop, run on its own, corrupted memory and stopped the
program (below). It is not what run 13 saw.

## The faulting frame

`ScoreHorizontalViewLayout::collectLinearSystem`, `src/engraving/rendering/score/scorehorizontalviewlayout.cpp:281`, read of address 0, on both pieces:

`addHarmonicAnnotationsToSelection` (`notationcomposingbridge.cpp:1684`) → `emitHarmonicAnnotations`, its `score->endCmd()` (`:1553`) → `Score::endCmd` →
`Score::update` → `Score::doLayoutRange` → `ScoreLayout::layoutRange` → `layoutHorizontalView` → `layoutLinear` → `collectLinearSystem`.

All symbols have been added by then; the fault comes when the command is closed.

## The mechanism

1. Both files are saved in continuous view (`<layoutMode>line</layoutMode>`). They are the only two of the 51 pieces of `tools/proof_selection.json` that are.
2. The batch tool's `loadScore` deliberately does no layout (`tools/batch_analyze.cpp:377-381`), so the score has no page and no system.
3. Closing the command lays out only the changed range. In continuous view, `resetSystems` (`scorehorizontalviewlayout.cpp:115`) creates the page and the
   system only for a whole-score layout; for a range, if there is no page, it returns (`:148-150`).
4. `collectLinearSystem` then takes `systems().front()` of the empty list (`:281`) and uses it.

So the invalid object is a `System` that was **never created**. Nothing was freed, and nobody removed it.

## What was run to separate the causes

| score | state | result |
|---|---|---|
| op. 12 no. 1, op. 43 no. 5 | as loaded, own symbols kept | crash |
| op. 12 no. 1, all symbols taken out of a copy of the file | as loaded | **crash** |
| the same three | laid out after loading | no crash |
| the same three | page view, not laid out | no crash |
| op. 12 no. 1, op. 43 no. 5 | laid out as `EngravingProject::setupMasterScore` does, command run twice | no crash |
| op. 47 no. 5 and Schumann op. 15 no. 10 (page view, own symbols) | as loaded | no crash |
| the same two, set to continuous view | not laid out | crash |
| Schumann op. 15 no. 12 (saved in continuous view, own symbols) | as loaded | crash |

It crashes when the score is in continuous view and was never laid out, with or without symbols.

**Why run 13's removal hid it:** the removal was a command of its own, and it ended in a whole-score layout, which created the system. The run shows that
layout being asked for while the symbol at tick 21120 of op. 12 no. 1 was removed. Which call asks for it was not traced; the conclusion does not rest on it.

## What the driver does and what a user does

- The driver calls the bridge directly on a score from `loadScore`. The missing open command is not the cause: the bridge opens and closes its own
  (`notationcomposingbridge.cpp:1311`, `:1553`).
- A user's command is `add-chord-symbols-to-selection` and its two siblings (`notationactioncontroller.cpp:378-386`) →
  `NotationInteraction::addHarmonicAnnotationsToSelection` (`notationinteraction.cpp:8365`) → the same bridge function.
- Opening or importing a score goes through `EngravingProject::setupMasterScore` (`notationproject.cpp:183`, `:316`), which asks for a whole-score layout
  and carries it out. Opening a part (`masternotation.cpp:597`) and changing the view (`notationpainting.cpp:59-60`) also lay out the whole score.
- This was read in the code, and the layout step was run in the driver. It was not tried by hand in the running program.

## The two loops OI-397 names

`NotationInteraction::addAnalyzedHarmony` (`notationinteraction.cpp:8234`) and `addAnalyzedHarmonyToSelection` (`:8345`) remove symbols from
`segment->annotations()` while going through it. A copy of the first loop was run on a laid-out score:

| symbols of the type at that place | result |
|---|---|
| one, or two and nothing else | right |
| three (C, D, E) | D stays, E is removed twice; undo brings E back twice; **deleting the score stops the program (heap corruption)** |
| four | the same kind of result, and the same stop |
| two with a Roman numeral between them | the second is removed twice; undo brings it back twice; the same stop |

The runs did an undo and a redo before the score was deleted. The stop comes from the undo list deleting one symbol twice (`addremoveelement.cpp:276`).

**Can a user reach it?** `:8234`: yes, by the code. It is the note's right-click menu, "Add chord symbol" and its siblings
(`notationcontextmenumodel.cpp:100`, `:117`, `:135`). The label command never removes anything, so using it for chord symbols, then Roman numerals, then
chord symbols again leaves the last arrangement of the table. `:8345`: no; nothing in the program calls `addAnalyzedHarmonyToSelection`.

## Also seen, not changed

The label command used twice writes its labels twice (the plan's finding M098): it only adds. A test that expects one of each after two uses of the
selection command would fail for that reason, whatever is done about the crash.

## What could be done (for the user; nothing is done here)

| | what | effect |
|---|---|---|
| a | Repair the two loops: collect first, then remove, as `notationimplodebridge.cpp:838` does | Ends the fault a user can reach. The right-click command then always replaces every old symbol of its type at that note. No change with one symbol, or two and nothing else |
| b | In the layout, build the page and system when there are none, also for a partial range | Ends the crash run 13 saw for every tool that skips the layout. No change expected for a user. It edits MuseScore's own code, so it needs an entry in the local patches list |
| c | Lay the score out in the measurement driver after loading | The driver no longer needs to remove symbols first. The program is unchanged |
| d | Nothing | Users keep the right-click fault; tools that skip the layout can still crash |

Recommended: (a) and (c). (a) is the repair the user's answer of 2026-12-26 10:23 had in mind, but that answer covered it only if it was the cause of this
crash, so it needs a new yes.
