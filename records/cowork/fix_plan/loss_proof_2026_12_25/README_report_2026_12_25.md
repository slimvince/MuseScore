# Is anything worthy lost when the old analysis is deleted?

25 December 2026. Checked at master c737f8e795. Nothing was deleted, changed or run on Vincent's computer.

## Answer

**Nothing of high worth would have been lost beyond the 19 groups.** Two ideas of medium worth and about 50 small ones would have been. They are now written down:

1. **A repeated passing note.** In C-D-D-E over a C chord both D's are passing notes. The old rules got the repeat wrong in one way, the present analysis gets it wrong in another.
2. **A close whose leading tone does not rise.** In chorales an inner leading tone often falls to the fifth of the final chord. The old rule then heard no cadence at all.

Some saved entries were also wrong. The most important: the test proposed for moves to the subdominant had already been tried and rejected, and the gain from secondary dominants was in half-right numerals only.

## What was checked

| Check | Result |
|---|---|
| **From the music.** Program built in a separate environment; its answers equal the recorded ones on all 352 chorales. Old and present compared with human analyses on 316. | 3,878 places where the old was right about something and the present wrong; all listed. |
| **Parts switched off.** 239 parts of the old analysis, one at a time, on 90 of the 316 chorales, drawn at random. | 144 parts helped at such places. Every one is saved, already in the present analysis, or in code that stays. |
| **Second complete reading.** 15 fresh readers of another model, not shown any list, read all 2,854 pieces. | 1,268 notes: 1,086 saved already, 103 saved in part, 30 not saved (19 low worth, 11 none), 49 not about music. |
| **History.** Commits, decisions and reports. | 803 finds: 425 saved, 249 in part, 74 not, 55 not about the old analysis. None of high worth. Their records are not deleted. |
| **Other branches and code deleted earlier.** | 82 items: 8 not saved, none of high worth. |
| **One line for every item.** | 4,654 lines. |

The account: 3,341 lines saved (saved list, specification, plan or decisions), 118 already in the present analysis, 71 belonging to an idea the second reading added, 211 not worth keeping, 913 without musical content (helpers, switches, starting values). Of the 211: 43 measured as harmful, 15 measured without effect, 18 ruled out, 27 replaced by a better way and never tested by themselves, 108 about display, tuning or speed.

## How sure

- The first reading had 97.5 % of what the second found (1,189 of 1,219 musical notes). The second had 98 % of what the first found (415 of 425 ideas), and all but 4 of the 52 rated medium or high. If the two were independent, less than one idea would have been missed by both. They are not fully independent: both readers are Claude models.
- The check from the music does not rest on reading. At a third of the places where only the old root was right, no single part explains it: several do the same work. In nearly all of those the triad simply sounds complete.

## What can't be checked, or isn't yet

- Branches and set-aside changes that exist only on Vincent's computer. They wait until run 12 has finished.
- Music other than chorales was not run; the history covers it only through old reports.
- 226 of the 316 chorales were not used for switching parts off. 65 of the 239 parts never changed anything on the 90. Their worth elsewhere is known only from reading.
- Parts that could not be switched off: key feedback from chords, the influence of cadences and phrases, passes over whole sections. They were not in use on this path; they were read, not run.
- Changes made only inside merges, and lines removed earlier from scripts and tests that still exist. One 5 MB comparison table and part of the oldest status log were only searched.
- "Saved" was judged by comparing texts. Whether an idea improves the present analysis is for step 5.

## Files

- `additions_and_corrections_2026_12_25.md`: start here to change the plan.
- `account_every_item.csv`, `additions_from_second_reading.csv`, `history_every_find.csv`, `branches_and_earlier_deletions.csv`
- `old_right_present_wrong_places.csv`, `old_parts_switched_off.csv`
- `tools/`: scripts, the switches (`patch.py`, `toggles.csv`) and build settings. The program builds in Ubuntu 26.04 with Qt 6.10 from the Ubuntu archive; output equals the Windows one but for line endings.
