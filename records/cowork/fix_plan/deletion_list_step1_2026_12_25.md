# What step 1 of 12 deletes, in plain words (for your approval before anything is deleted)

> **State, 2026-12-25 13:10 (Stockholm):** Q1 answered (a), on the condition that what is deleted stays known and
> retrievable (the user, 12:54); Q3 answered (a) (12:56). Q4 is withdrawn until "Find whether texture helps
> inference" reports; the texture classifier is off the list. Q2 is open. The deletion itself moves to a later run,
> after "Find what the deletion would lose" has read everything on this list and the user has seen its result.
> Corrections below are marked *[13:10]*.

Fix plan, phase 5 of 5, step 1 of 12 ("one analysis only"). Read in the code at `master` `c737f8e795`; nothing has been
changed. The full technical list, with every file, line count and every place that uses it, is
`deletion_inventory_raw_2026_12_25.md` beside this file.

## What you will and won't notice

**From the deletion itself, nothing changes in what MuseScore shows.** Since July, every command already asks the
present analysis and returns before any old code runs. The old analysis only runs if someone switches it on by hand,
which no setting on screen can do.

**Two things can change, and you see them before they are committed:**
1. **The notes the chord track writes when you choose "As written".** (With "Close position" they matter only in thin
   passages that have no standard voicing.) Today they come from two collections, both borrowed from the old analysis
   and both reading the whole score: one for each chord, and one that overwrites it for each shorter stretch. In
   step 1 both go, and the notes come from one source, the present analysis's own. *[13:10]* The old helper also
   counted notes held by the sustain pedal; until the analysis reads the pedal (step 6), pedaled music may change, and
   those changes are shown to you apart. If any written note
   differs, run 12 holds that change and brings you the examples.
2. **The eleven stored test snapshots** (saved answers for eleven scores that our tests compare against). Each holds, besides the present analysis's answers, three parts made by the
   old analysis (its chord regions, its key areas, and its key at each annotation). Those parts go, so all eleven
   files change. The present analysis's parts must stay exactly as they are.

## What goes, in eight groups

About 128 whole files and about 54,600 lines, counting the parts removed from files that stay, plus the preset page.

| Group | What it is, in plain words | Files | Lines |
|---|---|---|---|
| 1. The old analysis | The rule-based analysis that the present one replaced in July: the part that cut the music into chord stretches, its key finder with preferences per mode, its chord namer with its after-the-fact corrections, its extra points for chord functions, and a tool that let our measuring scripts override its settings | 23 whole files, plus old parts of 11 files that stay | about 13,400 |
| 2. The switch and the old branches | The hidden switch between the two analyses, and the old code behind it in the four places that ask for an analysis: the status bar and menus, annotation, the chord track, tuning | parts of 8 files | about 1,060 |
| 3. A third, never-used body of analysis code | Layers built in June and July and never connected: a third cadence detector, a third Roman-numeral writer, a chord decoder, a grouping layer, a progression recognizer, a modulation detector and others. You ruled on 3 August (OI-284) that the retirement map deletes them | 30 | 8,482 |
| 4. Settings the present analysis doesn't read | The hidden switch, an internal threshold and a setting nothing reads at all, none with a control on screen, and the **preset choice with its 21 mode sliders**, which you ruled at 12:26 to remove. Anyone who had chosen a preset gets the default | parts of several files, the preset page, and 3 whole files for the presets | several hundred (counted exactly in run 12) |
| 5. The measuring tool's old modes | The program we measure with (the batch tool) runs the old analysis when no option is given. That default becomes the present analysis, and about 50 options that drive or print only the old analysis go. So does a small checking module (the slicer) whose only remaining use is one of those options | part of 1 file, plus 2 small files | about 3,700 |
| 6. Scripts that fit or measure only the old analysis | 28 measuring and fitting scripts and their 5 tests, which can't run without the old analysis | 33 | 10,088 |
| 7. Tests of deleted code | 34 test files with 606 tests that test only the old analysis or the unused layers. 14 more test files lose their old parts | 34 | 15,695 |
| 8. Later in step 1 | The old reader of fermatas and other phrase marks goes only after its replacement (below) is built and proved, as you ruled on 16 December | 3 | 953 |

**One quiet change to know about:** about a dozen measuring scripts (the per-composer validation runs) call the batch
tool without naming an analysis, so today they measure the old one. After the switch they measure the present one.
That is what we want, but their old figures no longer compare with new ones.

## What is kept, and why

- **The cadence markers, pivot chords and key areas shown today.** They are made by older rules applied to the present
  analysis's chords, and they stay until step 9 rebuilds them, as already decided. The key-area grouping is moved out
  of an old file, not deleted.
- **The chord-symbol, Roman-numeral and Nashville writer**, which the present analysis uses.
- **The progression catalogue** and the **voice-leading profiles**, which the later steps need.
- **The two key-change thresholds** the present analysis uses, although they were once set to match the old
  analysis. They are replaced in step 7, when the values are learned again.
- **The old fermata and phrase-mark reader**, until its replacement is proved.
- **Two small pieces of display code** that can only matter when a key is named in a mode other than major or minor
  (a mode-name threshold and a fallback suffix). The present analysis names only major and minor, so they do nothing,
  but they belong to the display, so they wait for step 11 rather than being removed without asking you.
- **The status bar's and the menu's own settings** (whether to show chord symbols and functions). An earlier list
  said only the old analysis read them. That was wrong: the present analysis uses them too.

## What is saved before it goes

Nothing useful leaves without a record. Run 12 writes these down first:
- the old analysis's useful mechanisms that are missing from the specifications (from the harvest of the audit):
  - the length of a key area as evidence;
  - telling the modes apart, with style-dependent preferences;
  - snapping a chord border inside a tuplet (such as a triplet) to the tuplet's start;
  - recognizing harmonic sequences;
- the musical ideas behind the Jazz values (for example that C, E, G and A over C is C6), marked as untested;
- **the sustain-pedal tail** (notes held by the pedal counted past their written end), with its constants, and the
  other musical mechanisms a fresh re-reading found that the harvest missed: the lowest *sounding* note as the bass,
  pedal-point detection, note length and beat weight, passing-tone shapes, sus and added-tone chords, the meter and
  key signature in force (`musical_mechanisms_reread_2026_12_25.md`). The complete reading by "Find what the deletion
  would lose" comes on top. *[13:10]*
- the human-checked key tests (OI-148, OI-436), which are kept. One of the four, on the opening of Mozart's K. 279,
  calls the old analysis directly; it is moved onto the present analysis, so it keeps testing the same question;
- the list of about 1,470 places where the old analysis had the right root and the present one doesn't (OI-192).

## What comes first, before anything is deleted

1. **The chord track's notes from one source, the present analysis's own.** Both collections go. A test guards it.
   (The commands themselves still ask for the whole score until step 2 *replaces* that request.) *[13:10]*
1b. **A named git tag** on the last version that still holds everything, and a record listing each deleted part in
   plain words, with its files and the tag, so that anything can be found and brought back. *[13:10, your condition
   on Q1]*
2. **The fault seen after the July switch** (no selection highlight, the space bar not starting playback; OI-206).
   The record said the old analysis must stay while that fault is unexplained. Run 12 measures whether a click still
   sets off a whole-score analysis that blocks the screen. If so, that is a likely cause, to be confirmed: the record
   also notes that the highlight never appeared at all, which a slow analysis alone may not explain. Since this
   concerns what you see, run 12 fixes nothing there. It reports what it finds to you, and the deletion waits until
   the cause is known.
2b. **The crash seen once in July** (making a hidden piano part visible; OI-211). It is tried once more while the
   old analysis still exists, with each analysis, because the test that tells them apart needs both. Nothing is
   fixed; the result is recorded.
3. **A new reader of fermatas, breaths, bar lines, tempo marks, key-signature changes and the sustain pedal.** It only publishes these
   facts. The analysis starts using them in the rebuild, in step 6.
4. **The batch tool and the tests run the present analysis by default.** Today some tests switch the old analysis
   back on when they finish, so later tests may run it unnoticed (OI-451).

**How the deletion is proved:**
- every answer of the present analysis on the 316 chorales is exactly the same, character for character;
- our standard precision figures are unchanged;
- the present analysis's parts of the snapshots are unchanged;
- all tests pass;
- a search finds nothing left that still uses anything deleted.

## Your questions

Everything above follows from your rulings, so you aren't asked whether to do it: one analysis only (25 December,
09:16), the unused third body (3 August, OI-284), the preset choice (today, 12:26). You see the list first so that you
can strike anything you want kept. The other three questions are things no ruling covers.

**Q1. Do you want anything struck from the list?**
- **(a) No, delete as listed (recommended).**
  - Objective: no effect on precision. The present analysis is unchanged, and that is proved answer by answer.
  - Principles: one analysis only, as you require. Nothing useful leaves without a record.
  - Meta: about 54,600 lines fewer to keep correct. Old measuring scripts can no longer be re-run, but their
    results stay in the records.
- **(b) Yes: name what to keep.**
  - Objective: no effect on precision either way, unless what you keep is later used.
  - Principles: anything kept beside the present analysis must have a named future use, or it is a second path.
  - Meta: run 12 leaves out what you name.

*Why (a):* nothing a user sees depends on any of it, and everything worth keeping is written down first.

**Q2. The "infer key and mode" checkbox in the preferences.** *[Ruled 2026-12-25 13:18: (a), remove it; done in run 13 with the deletion.]* No analysis reads it, old or new. What it does today is
grey out other controls when unticked: the preset buttons and mode sliders (which go anyway), "Write key/mode
annotations" on the chord-track page and "Key/mode" in the status-bar settings. This is about what you see, so it needs your word.
- **(a) Remove it (recommended).** The two key controls are then always available, as they are today with the box ticked
  (the default).
  - Objective: no effect on precision.
  - Principles: no control claims to do something it doesn't.
  - Meta: a small change to the preferences page.
- **(b) Make it really switch key and mode display off,** everywhere it appears.
  - Objective: no effect on precision. It changes only what is shown.
  - Principles: the box would do what its name says, but it duplicates the two key controls it greys out.
  - Meta: a small change now, and a display decision brought forward from step 11.
- **(c) Leave it until step 11** (display).
  - Objective: no effect on precision.
  - Principles: the box keeps promising something it doesn't do.
  - Meta: nothing now.

*Why (a):* the two key controls already do the job, and a box that does nothing misleads.

**Q3. A pedal-point label ("X ped.") that can never appear.** The old analysis could write it. The present analysis
never marks a pedal point, so the code never runs. Chords over a held bass note are designed in step 5 and built in
step 6 (OI-194); how a pedal point is then shown is a step 11 question.
- **(a) Remove the dead code now (recommended).**
  - Objective: no effect on precision. It never runs today.
  - Principles: no dead code beside the present analysis. The label is designed anew when pedal points exist.
  - Meta: 29 lines.
- **(b) Leave it until step 11.**
  - Objective: no effect on precision.
  - Principles: keeps dead code in the display path.
  - Meta: nothing now.

*Why (a):* nothing runs it, and it would be rewritten anyway for the rebuilt analysis.

**Q4 (withdrawn for now, see the state note at the top). A texture classifier that nothing uses** (449 lines). It was built to tell, for example, a four-part chorale
from a melody with accompaniment, but it was never connected. Your 3 August ruling covers the unused chain of layers in
group 3, and this classifier stands outside that chain. No step of the plan names it.
- **(a) Delete it, after writing down what it does (recommended).**
  - Objective: no effect on precision now. If texture turns out to matter, step 10 can test it from the notes.
  - Principles: one analysis only, and nothing kept without a reader.
  - Meta: 449 lines fewer.
- **(b) Keep it for step 10's trials.**
  - Objective: unmeasured. It might give a texture hint in step 10.
  - Principles: keeps unused code without a named reader.
  - Meta: stays in the program, untested.

*Why (a):* the written description is enough for step 10 to rebuild it if a trial needs it.

**All four together:**
1. Strike anything from the list? (a) no, or (b) yes, naming it. *Recommended: (a).*
2. The "infer key and mode" checkbox: (a) remove, (b) make it work, or (c) leave until step 11? *Recommended: (a).*
3. The dead "X ped." label code: (a) remove, or (b) leave until step 11? *Recommended: (a).*
4. The unused texture classifier: (a) delete after writing it down, or (b) keep? *Recommended: (a).*
