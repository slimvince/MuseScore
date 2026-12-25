# Antigravity's architecture beside ours, 25 December 2026

Read only. Nothing was run, and nothing was changed or pushed in the research folder or in our repository. All proposals are proposals.

## Answer

1. **The architecture is complete on paper as a map, not as a set of finished algorithms.** After reading the original papers, of its 38 parts 15 are complete but for numbers or small details, 14 are partly written, 6 have no algorithm to build from, and 3 are rules of format. For many of the 15, the algorithm stands in the paper and not in the research itself. None of it was ever run by the research.
2. **All of them are now written out** in `algorithms_for_step5_2026_12_25.md`, from the papers. The research's own summaries are not safe to build from: several state formulas that the papers do not contain.
3. **Two whole methods should compete with our own design in step 5:** the one that sums over all explanations of the passing notes (P-X0, with P-A0 as its reference), and the one that gives keys and chords their own usual lengths (P-H0).
4. **The backup is up to date** since 25 December, on a separate branch of the private repository. See below.

## How the architecture works

| Layer | What it decides | What it passes on |
|---|---|---|
| 0 | Notes, voices, possible basses | Several possible spellings, each with a weight |
| 1 | Beats, accents, possible boundaries | Also how uncertain the meter is |
| 2 | Boundaries, key, chord, bass, function and cadence, all together for the selected passage | Several ranked readings of the whole passage, with links to the notes, and what the search left out |
| 3 | Reduction, phrases, themes | An explanation. It may not change the ranking |

On top sits a set of rival methods. Those that suit the passage are all run. Equal answers are merged, different ones stay side by side with the method's name. Their certainties are compared only after they have been made comparable.

## Where the structures differ

The first four could matter for precision. This is my judgment; nobody has measured any of them.

| Theirs | Ours | What it could mean for precision |
|---|---|---|
| A chord gets the support of all ways of explaining its passing notes together, and chords are ranked first | The single best explanation of the whole passage decides (L2-S1, L2-S36) | Can change which chord wins. **The most promising difference.** In their worked example a dominant rises above its rival |
| The key is a slow state with its own usual length (P-H0) | A key per chord, with a cost for changing (L2-S16, L2-S34) | Aims at our weakest spot: keys that last one chord are right 21.7 % of the time. The note of 7 October beside L2-S31 already allows the trial |
| A passing note may find its partner within a set distance in beats, across several chords | Only across one chord boundary (L2-S33) | Suspensions and decorated resolutions. Small in chorales, perhaps larger in piano music |
| One fact has one owner and is counted once | Beat strength and length enter several terms (L2-S12, S25, S32) | Affects certainty and long notes. Already an open point of step 5 |
| The cadential 6/4 is one reading with two names | Two rival readings (L2-S29; open as DP-N) | Affects numerals at cadences. Already an open point |
| Several spellings stay open | The written spelling is taken as given (S-14) | Only for misspelled scores. Ruled on 7 October; the measurement in step 10a may reopen it |
| A key change through a shared chord: neither side names it inside the ranking | The rival is published (L2-S19) | No advantage on either side |
| The meter may be uncertain | The written meter is given | None for scores with a meter |
| Several methods side by side | One method. FRAMEWORK 8.7 allows more, once measured | Later, when one method has been measured |
| A learned filter may remove readings before the choice (parts L2-04a, P-MB0) | Nothing is removed before weighing (L2-S36) | **Ours is safer** |
| Fixed surroundings | The passage grows until the answer is stable (L2-S22) | Ours adapts |
| 9 chord types, 24 keys | More chord types, spelled keys, applied chains, augmented sixths, the key signature, learned values, written boundary marks | **Ours is richer** |

**The same in both:** boundaries, chord, key and passing notes are decided together; evidence is added up; rivals and what is unsure are shown; Layer 3 may not overrule Layer 2.

## Which whole methods to weigh in step 5

**Weigh**
- **P-X0 with P-A0.** Its rules for passing notes are nearly complete, but eight of the nine scoring terms it borrows from P-A0 have no formula. So it is tried by putting its rules for passing notes on top of our own scoring. Comparing the two shows whether the roles of the notes should help choose the chord.
- **P-H0.** No term has a formula. The trial is built from its published relative (Uehara 2024), which is written out in full and reports 74.2 % for the key and 61.6 % for the numeral on 17 chorales.

**Only as an outside comparison:** P-MB0 and P-T0, because programs of their kind are published.

**In reserve**

| Method | Reason |
|---|---|
| P-N0, a trained network | Needs far more usable analyzed music than the 326 chorales |
| P-GNN0, a graph network | The same, and the step to a finished reading was never defined |
| P-G0, a grammar | No grammar chosen; needs a supplier of chords and keys |
| P-R0, Baroque rules | Rule tables never written; made for one repertoire; values set by hand |
| P-T0, simple root rules | Finds no key and no numeral |
| P-M0, meter with harmony | The score gives the meter |
| P-J0, form with harmony | The relation was never defined; no music annotated for both was found; L2-S49 |
| P-MB0, separate steps with a limited search | Can lose the right reading early |
| P-B0 | Incomplete by its own authors: nothing decides between a held harmony and a new one |
| Several methods together | Only after one has been measured |

P-AF, P-AK, P-AP and P-AN are additions to P-A0, not methods. They are weighed as parts.

## No algorithm to build from

The step from a graph network to a reading (L2-17), form with harmony (L2-18), turning user settings into leanings (L2-10), the deciding rule of P-B0, ranking of pivot chords, and Layer 3.
Learned or tuned numbers are missing almost everywhere. The full list with places is in `antigravity_blocks_2026_12_25.csv`.

## The copy on GitHub

Uploaded on 25 December to the private repository, commit eb8c219 on the branch `claude/project-thread-u9n8k4`: 436 new files and 3 changed ones. I compared fingerprints of all 439 with the files on the computer, and they are the same. `main` is unchanged.
Left out: one downloaded readme that contains an access token, and `temp_pdfs/large_dump.txt`, too large for GitHub and ruled out on 2 December.

## Not read

Three long indexes of papers and topics (the topic inventory, the paper folder coverage and one concordance), and the newest deliveries, which earlier threads sorted. The older revisions, paper summaries and reading notes have now been read once.
