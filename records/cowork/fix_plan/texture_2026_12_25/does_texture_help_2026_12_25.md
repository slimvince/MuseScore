# Does knowing the texture help the inference? (2026-12-25)

Read only: nothing in the program or its records was changed. Repository read at `c737f8e795`. A fresh reader checked the claims against the sources; their corrections are included.

## The answer

**Your suspicion is partly right.** Knowing, note by note, how each voice moves clearly helps to tell chord notes from passing notes. Whether that then gives more correct chords is likely but not proven: in our simple test the gain was small and uncertain. One label for the whole passage, which is all this recognizer gives, adds almost nothing on top.

| Question | Finding | Strength |
|---|---|---|
| Was it built because it helps the inference? | Not directly. It came out of the search for musical styles. Help for the inference was a hope written down on the day it was designed, never tested | Strong: the records are explicit |
| Do steps and leaps in each voice tell chord notes from others? | Yes, much better than length and beat alone | Good: own measurement on 1,277 movements |
| Do they give more correct roots? | Probably a little: about +0.3 points, not clearly different from zero, when the chord's boundaries are already given. One published study on chorales found a larger gain | Weak to moderate |
| Does the four-way label add anything to that? | Tiny: 0.1 to 0.2 points, at the border of what can be told from zero | Good for this simple test; not tested in the full program |
| Does texture tell the program when to gather a broken chord? | Not tested by us or by anyone we found. This is where we would expect the most | An argument only |
| Does published research show that a texture label helps chords or keys? | We found no such test | Absence of evidence, not evidence against |

**Which step:** the local facts are collected in step 4 of 12 and tried in step 5, before the rebuild is designed. Step 10 is too late for them. The label can wait for step 10, as one candidate for choosing values.

**The code:** do not keep the four-way label in the program. Save its description, its measured values and its place in git. Do not lose the part beneath it, which follows each voice and records steps, leaps and motion between voices: its content is needed in step 4.

## 1. Why we considered it

**It began as a search for styles.** On 30 June a trial grouped 60 chorales and 193 piano movements by how their voices move, and the two kinds separated well (`cowork_idiom_discovery_findings.md`). On 3 July this was repeated on 2,102 pieces. The movement of the voices turned out to be almost unrelated to a piece's harmonic style (agreement 0.030 between the two groupings of 1,283 pieces, where 1 is full agreement and 0 is chance). So it was a second way of describing a style, beside harmony.

**The design followed the same day** (`cowork_voiceleading_axis_design.md`, signed 3 July). It gives three reasons:
1. The movement of voices is a real organizer of its own.
2. Things such as melodic phrases and voicing needed a home.
3. It is "the named path to measured harmonic residuals": the filter for passing notes, called "the field's lever for counterpoint accuracy", would be "informed by" it. Behind this stood a real measurement: in 1,051 cases, about 45 % of one group of errors, our reading and the human one differed on whether the chord has a seventh. The report says that most were sevenths and extensions we named where there were none, and blames notes outside the chord, but gives no count of them (`cc_e0doubleprime_report.md`).

**So the inference was in mind, but through the facts and not the label.** The design says that the passing-note filter "consumes VL-A/VL-B facts (lines and motion), not VL judgments". VL-A and VL-B are the lines and the motion between them. The four-way label is VL-C, a judgment. The label's own intended uses were to help choose values and to recognize a style.

**What was measured:** only that the label reproduces the grouping it was made from (91.8 % of pieces). Its effect on chords or keys was never measured. The design itself calls it "empirically-unvalidated" for single pieces.

**Why it was never connected:** the design excluded it: "any harmonic inference change" and "any production wiring" were out of scope. The passing-note filter that was to use the facts was "not built now".

**What you have ruled since (7 December):** texture gets an object of its own only when something declares that it needs a texture fact, or when a measurement on music kept apart shows that a texture judgment improves a reading. You also said that a fact that helps should be made available to the inference; it carries weight only once such a measurement shows that it helps. The measurement plan of 14 December (M-S73) admits texture only through a with-and-without comparison.

**Is it true that nothing ratified lets voice-leading facts influence chords or keys?** Yes, for the *other* voice-leading facts, which is what step 12 of the plan says. But one use is ratified: the chord specification itself uses how each voice moves to judge whether a note belongs to the chord (L2-S24), and the plan has it in steps 4 and 6. It does not work where one written voice sounds several notes at once, which is common in piano music. The present program already uses steps too (`jointfactadapter.cpp`), but it looks at the nearest note in the part instead of the same voice, so a piano's two hands can be confused.

## 2. What published research says

**Tested on written scores, in favor of local facts**
- **Sapp 2007, Bach chorales.** Using pitch, length and beat gave about 3.5 to 5 % wrong roots, depending on the settings. Also using whether a note is joined by step to a chord note brought it to about 1 %. Chord boundaries were given, and the values were tuned on the same music, so the true gain is probably smaller.
- **Masada and Bunescu 2019.** A method that judges a whole stretch at once, including its passing notes, beat one that judges each moment: 83.2 against 77.2 % whole chords on Bach chorales, and 78.0 against 57.0 % on Mozart and Beethoven variations (roots alone: 86.0 against 69.2 % on the variations). The authors link the difficulty of the variations to more figuration, and describe chords whose root is missing from the first moment. They did not test the passing-note rules separately, so the gain belongs to the whole method.
- **McLeod and Rohrmeier 2024.** Judging which notes belong to a chord works better when the chord is given correctly than when it is estimated (89.2 against 73.2 %). The method runs after the chord is chosen. That the two should be decided together is our inference, not their result.

**Tested, small or unclear**
- **AugmentedNet 2021.** Adding practice pieces, with chords broken up in three patterns such as Alberti bass, raised full Roman numerals from 43.1 to 45.0 % on average over six collections. Plain block chords helped only slightly. In López's later thesis, on Mozart sonatas, such pieces helped a little (73.2 to 75.2 %), but nothing beyond transposing the music (81.8 against 81.5 %).
- **AnalysisGNN 2025.** Learning several tasks together, passing notes among them, gave 51.6 against 50.6 % Roman numerals on one collection of test music and 53.0 against 51.1 % on another. The share due to passing notes is not given.
- **Hu and Arthur 2021.** Recognizing notes outside the chord in the melody was better than simply calling every note a chord note (76.4 against 71.2 %; 70.6 against 66.0 %). A gain for the chords is only mentioned as preliminary and modest, and is not published.

**No support, or a warning**
- **Temperley 2009** found voices, meter and harmony together and got 78.7 % of the time right, against 80.8 % for his older program, which was given the correct meter. The two cannot be compared directly, and the voices were not tested alone, so this shows neither gain nor loss.
- **Micchi and others 2020** name texture as something that affects harmonic analysis, but did not test it.
- **Couturier and others 2022** recognized texture bar by bar in nine Mozart movements. Melody was easy to find (0.91 of 1); held and chordal layers were harder. Harmony was not tested.

**No study we found tests a texture label with and without, on chords, keys or Roman numerals.** Our measurement plan of 14 December says the same, but took it from the Academia search, so it is not an independent check. We used no results on recorded sound.

## 3. Our own measurement today

**The music:** 1,277 movements from 39 collections with human analyses, 240,016 chords. Every collection was judged with values learned from other collections only. This is a study: these collections may test but not teach, so no value from it may ship.

**The test is simplified.** It is told where each chord begins and ends, and it knows neither the key nor the neighboring chords. It shows what the facts are worth, not what our program would score.

| What is known about each note | Telling chord notes from others (50 = guessing, 100 = perfect) | Roots right |
|---|---|---|
| Length and beat | 71.3 | 78.2 % |
| + the four-way label only | 73.5 | 78.4 % |
| **+ steps and leaps in the voice (no label)** | **84.5** | 78.6 % |
| + steps, leaps and the four-way label | 84.8 | 78.7 % |
| + steps, leaps and local figuration | 84.9 | 78.6 % |

- **Steps and leaps** clearly improve the judgment of single notes. The gain in roots is +0.3 points, with a range from -0.01 to +0.67, so zero is just inside it. My first run showed +0.7, but one setting had been held too low; the fresh reader found this, and the table has the corrected figures.
- **The label on its own:** +0.2 in roots, range 0.0 to +0.4.
- **The label on top of steps and leaps:** +0.1, range -0.03 to +0.31. In one variant with more facts it gave +0.2, which just excluded zero in the first run and just included it in the corrected one. Letting the label also choose the chord values gave no gain in roots and slightly worse chord types (-0.3, first run).
- **Local figuration on top** (scales or leaps nearby, how many notes sound, top or bottom voice): +0.1, range -0.1 to +0.2. Not visible here.
- **One extra fact did harm:** whether the same note name returns nearby made the judgment of notes better but the roots worse (-0.3). So each fact must be tested on the chords themselves.
- **The label had an advantage** and still added little: it was made from largely these same collections.

**What broken chords lose if they are not gathered.** We compared naming the chord from its first moment with naming it from its whole length, using the human boundaries:

| Chords | Share of all chords | First moment only | Whole chord |
|---|---|---|---|
| All | 100 % | 71.4 % | 78.5 % |
| Begin with at most two different notes, voices mostly leaping | 12.5 % | 62.0 % | 81.9 % |
| Begin with at most two different notes, voices mostly stepwise | 11.7 % | 65.8 % | 72.5 % |

This shows the cost of not gathering: about 20 points for the one chord in eight that is most like a broken chord. **It does not test texture itself**, and it is not a gain we can expect. The present program already gathers up to four moments into a chord, and step 6 removes that limit. Among the notes added later, 36 % are outside the chord in the stepwise group and 9 % in the leaping group. That is a reason to try treating the two differently, not proof that it works.

## 4. Where texture could help the inference

| Place | Can it help? | Form | Strength |
|---|---|---|---|
| Which notes belong to the chord | Yes, for the notes; probably a little for the chords | Steps and leaps within the same voice | Good for the notes, weak to moderate for the chords |
| Gathering a broken chord | Gathering helps. Whether texture should guide it is untested | Local: is this stretch leaping or stepwise? | An argument, with a hint from the 36 and 9 % |
| Where chords change | Plausible: a broken chord should not cause a change on each note | Local figuration | An argument only |
| The bass | Plausible: the low note of an Alberti pattern may stand for the whole pattern | The lowest layer, locally | An argument only |
| Choosing values | Possible but unproven | The most natural place for a passage label | Weak |
| The key | No test found | Not known | None |

**A label for a whole passage is the wrong main form.** Texture changes within a piece, often between the hands. The architecture document already says that mixed texture "should not be treated as solved by piece-level texture classification".

## 5. The cheapest trial, and when

**In step 5, on the open test music, before the design is fixed.** Run the present program's chord choice in these versions:
0. The present program, unchanged, as the comparison.
1. Steps and leaps judged within the same voice instead of the nearest note in the part.
2. Version 1, plus whether the stretch is leaping or stepwise, used when deciding whether a new note continues the chord or starts another.
3. Version 1, plus the four-way label.
4. Version 2, plus the four-way label.

Judge it on complete chords and keys, with chord boundaries found by the program. Report piano music separately, because chorales have almost one texture (98 % fall in one class) and cannot show the effect. If 3 is no better than 1 and 4 no better than 2, the label is finished as a help for chords. If it brings something, it returns in step 10 as a way to choose values.

**Proposed addition to the plan:** name this trial in step 5.

## 6. The code

- **The four-way label: save as a description, not in the program.** Keep the definitions of its 20 measured quantities, their averages and spreads, its four sets of values, its three default limits, the study and a named place in git. It can be rebuilt from these. Nothing uses it today, and its values were learned mostly from collections that may test but not teach, so they could not ship as they are.
- **The lines and motion beneath it: do not lose them.** Step 4 needs how each voice moves. Reuse or rebuild them there as the one source, and remove the older copy in the same step, so that there are never two.
- **Do not delete the lines and motion before step 4 has taken over their content.**

## What is not known

- The effect in our real program, with keys, neighboring chords and self-found boundaries.
- Whether local figuration helps to find where chords change. This is where we would expect the most.
- Chords written inside one voice have no clear steps, which weakens the facts in piano music.

## How the measurement was made

Notes and human chords came from the DCML tables. One jazz suite and one piece without notes were left out. So were 24 movements for unaccompanied violin or cello by Bach, because the label compares voices and could not be computed there. Those are among the purest broken-chord pieces, so this matters. Tied notes were joined and grace notes left out. A note counted as a chord note if its pitch is in the human chord. The label was computed for each whole movement, with the study's own feature definitions and the program's stored values. A logistic model gave each note a chance of being a chord note; the chord was the best of 12 roots and nine chord types, given those chances and the lowest note. Collections were split five ways. Root results are averages over movements; the figure for telling chord notes from others is taken over all 1.6 million notes together. Ranges are 95 % ranges from redrawing the collections 1,000 times. A shuffled label gave no gain (-0.03), as it should. "Leaping" means at least 60 % leaps larger than a whole tone near the note, on average over the chord; "stepwise" means at most 30 %. The weight of the notes against prior expectation was first capped at 1.0, and every version chose that cap. With a wider choice every version chose 1.5; the root figures here use that, except where marked "first run" and in the broken-chord table, whose choices went up to 1.5. The scripts are not kept; this section describes them.

## Sources

Records: `cowork_idiom_discovery_findings.md`; `cowork_voiceleading_axis_design.md`; `records/cc/reports/cc_e0doubleprime_report.md`; `cowork_polyphony_phrase_harmony_research.md`; `cowork_stage5_fitter_design.md`; `ARCHITECTURE.md`; the rulings of 7 December (groups A and B); the measurement design M-S73; the L2 specification.
Papers: Sapp 2007 (Computing in Musicology 15); Masada and Bunescu 2019 (TISMIR); McLeod and Rohrmeier 2024; Nápoles López and others 2021 (ISMIR) and thesis 2022/23; Karystinaios and others 2025 (AnalysisGNN); Hu and Arthur 2021; Temperley 2009 (JNMR); Micchi and others 2020 (TISMIR); Couturier and others 2022.
