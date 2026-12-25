# OI-206, the verdict (D2, 2026-12-25)

Read-only: nothing was built or run. "Now" is the code at `500b33c5b1`; the selection path in `src/notation` is the same as at the landing `66aa303c01`. "July" is `2a81af273e`. Figures come from D's generated files, or from the July timing file named below.

## 1. Verdict: ESTABLISHED, hypothesis (a), with one detail of the first report left unexplained

Selecting a single note makes the status bar ask for a chord. That request analyzes the whole score on the thread that also paints and takes keys. Until it ends, no highlight is painted and the space bar does nothing.

| Statement | Verdict |
|---|---|
| The mechanism exists in today's code | Established: read and measured. The last step, painting in the real window, is read only. |
| The mechanism existed in July's code | Established: read, and its cost was measured on July's own code. |
| It caused the fault as the user described it in the second and third reports of 2026-07-27 | Established by the match between those reports and the code. Nobody has reproduced it in the window. |
| It explains every detail of the first report | **Not established** (section 3). |
| Which score it was, and why it first looked like "never" | Not established. |
| (b), an escaping exception, was the cause | Not supported, and contradicted by the user's reports (section 4). |

## 2. Evidence

**The path, now.** Checked by reading:
- `notationaccessibility.cpp:44-50`: the status bar's text is renewed on a selection change and on a notation change. Only a single selected note asks for a chord (`:118`, `:203-204`).
- `notationcomposingbridge.cpp:974`, `:1107`, `:861-862`, `:702-703`: that request ends in an analysis of the whole score.
- `kors_async/async/internal/channelimpl.h:480-487`: receivers on the sender's thread are called at once, not queued. D measured the same thread, with the text set before `select` returns (`runs/select_chorale001.tsv`, line 2).

**Highlight and status bar.** The status bar's text object subscribes when the notation is built (`notation.cpp:60`). The score view subscribes later (`abstractnotationpaintview.cpp:273-275`) and only asks for a repaint (`:1141-1153`). D measured that a later subscriber is called only after the analysis is done. The status bar model also only announces a change (`notationstatusbarmodel.cpp:294-296`). So both should appear after the analysis, together.

**July.** `notationaccessibility.cpp` is the same file (same git blob). `git diff` from July to now shows no change in `notation.cpp`, `notationinteraction.cpp`, `src/notationscene` or `src/appshell`. July's `notationcomposingbridge.cpp:732` analyzes the whole score at every request; there is no cache for it.

**It takes seconds.** `timing/table.md`, first click, median of 3:

| score | bars | first click now, ms |
|---|---|---|
| corelli_op01n08a | 16 | 2,174 |
| schumann_kinderszenen_n01 | 22 | 2,755 |
| bach_chorale_003 | 12 | 3,160 |
| bach_chorale_001 | 23 | 5,386 |
| mozart_k279_1 | 100 | 26,886 |
| cpe_bach_wq56n01 | 176 | 35,462 |

The user's 3 to 4 seconds lies inside this range.

**July's cost was measured then.** `tools/notation_seams/noteseam_latency.json`, committed in `073da34bd8`; `src` differs from the switch only in a test file. Median per request: bach_chorale_001 5,226.5 ms, mozart_k279_1 26,992.1 ms. That is close to today's figures. D did not cite this file.

**It runs at the first click after an edit.** `runs/select_*.tsv`: one whole-score analysis for the first note after loading and for the first note after an edit; none for a range, a rest, a list or an empty selection. If a note is already selected during the edit, the edit itself pays and the next click is free.

**It repeats while a note is dragged.** `notationcomposingbridge.cpp:710-713` skips the cache while an edit command is open. A drag keeps one open and signals at every move (`notation.cpp:69-70`). A drag starts after more than 4 pixels of movement (`notationviewinputcontroller.cpp:1061-1066`). Measured: one whole-score analysis per move. Run 1's cache does not help here.

**It fits the user's reports.** `OI-206.md:52-56` and `:69-71`: only a single note is slow; ctrl-clicking more notes, ranges, rests and clefs is instant; the space bar works at once when the highlight has come, and not before. The code gives the same slow case and the same instant cases.

## 3. OI-206's objection: "never appeared, not late"

**Answered, by the user's own later reports of the same day.** The highlight does come, after 3 to 4 seconds, and the space bar then works. The file gives these reports in Cowork's wording, not as quotations.

The code shows ways a wait could look endless: a longer score, a new analysis for each further note clicked (July), or one for each move of a click that slipped. Which one the user met is not known.

**Not answered: two details of the first report.**
- The status bar showed the note while the highlight was missing. By the code both wait for the same analysis.
- "Selecting anything" showed no highlight. A range starts no analysis, so (a) explains this only if an earlier analysis was still running. That is a guess.

The second report replaces the "anything" detail (ranges highlight normally). Neither later report mentions the first detail again.

## 4. (b), an escaping exception: rejected as the cause

- The highlight comes late and the space bar recovers. An aborted handler would not recover by waiting.
- The text is set only after the analysis returns (`notationaccessibility.cpp:118-129`). An exception would have left the old text, yet the user saw the selected note there.
- `exceptions.md`: no exception in the 352 chorales or the 23 large scores. This is today's code. The note reader has changed much since July, so these runs say little about July; the two points above carry the rejection.
- There is no `catch` in `src/notation/internal` or the joint analysis, so an exception would leave the handler. That it would then end the program is likely, but was not tested.

## 5. Would the old analysis cure it?

**By the brief's rule, no.** With the switch off, the same handler analyzes on the same thread.

**In practice it shortens the wait on ordinary scores, not on very large ones** (`timing/table.md`, first click, old analysis):
- the 14 snapshot and DCML scores: 46 to 2,242 ms;
- B minor Mass, part 1: 24,533 ms (whole-score analysis: 943,042 ms);
- Beethoven 9: 57,765 ms, **longer** than the present analysis (3,439 ms), which however gives an empty result there.

It also starts nothing while a note is dragged.

## 6. What is still open, and the deletion

- **The deletion run need not wait for this fault.** The cause is named with evidence, and the old analysis is not a cure under the brief's rule. Its other conditions are not judged here.
- **The user should know the cost.** Until step 2 replaces the whole-score request, deleting the old analysis removes the only existing way to shorten the wait (the switch).
- The fault is still there: a first click still blocks for seconds. Nothing was fixed.
- **To close the unexplained detail:** in the real window, on a score of about 20 bars, click one note with the switch on and film the screen. Do the status bar and the highlight appear together? Repeat with a slipped click, a range right after a note, and the switch off.

## 7. The strongest case against this verdict

Nobody has reproduced the fault in the window; the painting step is read, not seen. The user's score is unknown. The first report is the only one made before anyone had proposed a cause to compare it with, and it has a detail (a) does not predict: the text present, the highlight absent. A separate painting fault could have been there too and gone unnoticed later. If the brief's "explains the objection" means every detail of the first report, the answer is "not established".

I do not read it so. The objection the brief quotes is "never, not late", and the user's later reports answer it. A separate painting fault would also not explain why only single notes are slow, or why the space bar and the highlight recover together.

---

**Correction by the session after V1's review (point F1).** The sentence above that deleting the old analysis removes "the only
existing way" to shorten the wait is wrong. `notationcomposingbridge.cpp:957-972` returns before any analysis when the status bar is
set to show neither the key nor any chord line, and Preferences has those check boxes (`ComposingStatusBarSection.qml:52-97`).
What is true: the old analysis is the only way to keep a chord in the status bar with a shorter wait. That the check boxes remove the
wait is read from the code, not measured. The rest stands.
