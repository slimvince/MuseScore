# V3: the status bar's answers (commit 9054e612f0)

Method: read code, no build, no run of the program. Own scripts `recount.py`, `recount2.py`, `recount3.py` in this folder, over all 7,396 raw lines.

## First kind

### 1. A finished change after which the note is never read: the chord and key disappear and stay away. Small repair, no revert.
The status bar reads again only at a notification that arrives after the command has closed. Several finished changes send their
last notification while the command is still open:
- Properties panel: `src/inspector/qml/MuseScore/Inspector/abstractinspectormodel.cpp:495-496` and `:521-522`
  (`updateNotation(); endCommand();`), so every ordinary property of a selected note (small, color, head, offset, play);
  `general/generalsettingsmodel.cpp:173-174` (visible); `notation/notes/noteheads/noteheadsettingsmodel.cpp:60-61, 88-89` (parentheses).
- Concert pitch: `src/notationscene/internal/notationactioncontroller.cpp:2237-2239`; `notationstyle.cpp:64` notifies before the commit.
- Harp pedal popup: `harppedalpopupmodel.cpp:182-183`.

What happens: `notationChanged` arrives with `hasActiveCommand()` true, so `harmonicInfo` clears the text and starts no reading. Then
`commitChanges` closes the command and sends (a) `changesChannel`, whose handler only sets `m_harmonicNote = nullptr`
(`notationaccessibility.cpp`, `onScoreInited`), and (b) `stackChanged`, which becomes `selectionChanged` only if the selection was
flagged as changed (`notationinteraction.cpp:265-268, 385-396`), which these changes do not do. Nothing calls
`updateAccessibilityInfo`, so the note's name stays without chord or key until another selection or edit.
Before the commit the text was refreshed at the first notification, so this is new.
It breaks the instruction's S item 4 ("when the change has ended, the one selected note is read once"), and the commit message's
"the note is read once when the change has ended". S's premise P5 (`changesChannel` always comes before `notationChanged`) is false here.
The six tests miss it: each ends with a notification after the command has closed.
Repair: also call `updateAccessibilityInfo()` on the undo stack's `stackChanged` (sent by every commit, undo and redo, after the command
has closed). The remembered note keeps it to one reading.
Established by reading only. The check that settles it, in `notationstatusbar_passage_tests.cpp`: select a note;
`undoStack()->prepareChanges(...)`; `undoChangeVisible(note, false)`; `notationChanged().send(...)`; `commitChanges()`; `expectReadOnce`.
It should fail now and pass after the repair. Add the same for `setStyleValue(concertPitch)`.

### 2. "No chord shown" in population (ii) counts 10 clicks that were never asked. Correct the figures, no code.
The driver wrote `NO NOTE` (it found no such note at that tick) for the same 10 clicks before and after: chopin BI140 99600;
grieg op12n03 70491, op54n03 42300, op68n05 78480, op71n02 23520 and 57240; cpe_bach wq55n04b 7975, wq56n05 125246, 72206, 125211.
`answers.md` counts them as "no chord shown". Right figures for (ii): asked 4,674; no chord before 416 (not 426), after 12 (not 22);
asked in all 7,386 (not 7,396). The shares of (ii) taken over 4,684 clicks move by about 0.2 points or less. No precision figure uses these clicks.

## Counts and precision: confirmed apart from point 2

| | (i) | (ii) | (iii) |
|---|---|---|---|
| pieces, clicks | 316, 2,528 | 586, 4,684 | 23, 184 |
| any text changed | 41 | 704 | 105 |
| first chord or key changed, all clicks | 33 | 623 | 105 |
| same, chord in both | 33 of 2,528 | 219 of 4,258 | 3 of 80 |
| first chord / root / key changed, chord in both | 17 / 4 / 25 | 173 / 51 / 86 | 1 / 1 / 3 |
| no chord before, after (file's count) | 0, 0 | 426, 22 | 104, 2 |
| lost a chord, gained one | 0, 0 | 0, 404 | 0, 102 |

At the click's tick, clicks with a chord in both. "Mine" uses my own lookup of the label in force; "file" is `answers.md`.

| | before mine (file) | after mine (file) | right to wrong | wrong to right |
|---|---|---|---|---|
| (i) root | 84.18 (84.18) | 84.18 (84.18) | 2 | 2 |
| (i) local key | 85.21 (85.21) | 85.21 (85.21) | 11 | 11 |
| (ii) root | 61.95 (61.79) | 62.14 (61.98) | 15 | 23 |
| (ii) local key | 63.90 (63.88) | 63.36 (63.34) | 43 | 20 |
| (ii) only after: root, 404 clicks | none | 59.90 (59.16) | | |
| (ii) only after: local key, 404 clicks | none | 60.15 (59.65) | | |

The right-to-wrong and wrong-to-right counts are identical. The tick graded is the clicked note's. Populations and units are stated right.
(iii) has no human analysis and is rightly not graded. I did not recompute the intervals, the numeral line or the "over the note's ticks" lines.

**The changed texts are the ruled reading.** I re-typed the rule (two equal readings in a row, 1 bar, an empty step resets, 16 bars) on
run 11's stored growth steps. Root and key agree on 2,527 of 2,528 in (i), 4,662 of 4,662 in (ii), 182 of 182 in (iii); the 12 and 2
clicks without a chord are empty there too. The one difference is bwv88.7, tick 10080 (text B minor in D major, stored B minor in
B minor); run 11's build carried the held U-1, which I did not establish as the cause. The constant and the configured settings are as ruled.

## Second kind

1. **(ii) local key gets worse**: 43 right to wrong, 20 wrong to right, -0.54 points, and the file's interval [-0.93, -0.14] excludes
   zero. It follows from the ruled reading, but section 9 must tell the user. `dcml_grader_adapter.py:19` marks this key grading as
   "NOT ESTABLISHED"; `answers.md` does not repeat that.
2. The (ii) root difference (12 clicks, 0.16 points): run 11's grader disagrees with the label in force where a table's rows are not in
   tick order (first and second endings; for example chopin BI18op68-2 40440, bach_suites BWV807_07 80880). Same effect before and after.
3. Where the reading is empty the status bar still shows "key: C maj", a default and not a reading: 12 clicks in (ii) and 2 in (iii)
   after the change (416 and 104 before). Not new, but the user sees a false key.
4. The kept text ignores a changed display setting. After switching the key or chord display on or off, clicking the same note again
   shows the old text until another selection or an edit (`harmonicInfo`, `note != m_harmonicNote`). Before, any signal refreshed it.
5. Ongoing changes: drag, note input, text editing and grip are gated, and a cancelled drag notifies after its rollback. Still read at
   each step: a held arrow key (the instruction accepts it). A held spin box in the Properties panel is also one command per step: today
   point 1 hides it, and after the repair each step will be read, so name it beside the arrow key in section 9. A palette element
   hovering over the score changes nothing, and the same note is not read again.
