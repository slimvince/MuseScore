# Harmonic variety in a restricted implementation of Chemillier’s rewrite rules
## A comparison with three independently designed reharmonization rules

**4 December 2026 · Revised for terminology and readability**

This revision changes the presentation, not the analysis or its numerical results. The report is in English to avoid awkward translations of music-theoretical terms. The spreadsheet, code and figure labels remain unchanged; their correspondence with the terminology used here is given in Section 5.

## Summary

How much musical choice can a small set of rewrite rules provide? This experiment compares a restricted implementation of Chemillier’s rules 1, 3 and 4 with three additional rules: modal interchange, a diminished passing chord, and a descending bass line.

With a limit of three rule applications, the original rule set produces **16–113 distinct chord-symbol sequences per excerpt** in the main sample. Some are substantially different reharmonizations; others merely repeat chords at shorter durations. In the two IV–I examples, for instance, all 16 sequences reduce to the same chord progression once consecutive repetitions are removed.

Adding the three new rules increases the mean number of chord-symbol sequences from **66.4 to 75.7 (+14.0%)**. The increase is smaller when repetitions and bass variants are disregarded: **42.1 to 44.3 distinct reduced progressions (+5.2%)**. An additional, explicitly heuristic classification gives **35.1 to 37.1 groups (+5.7%)**. These groups are defined by the analysis code; they are **not established categories of harmonic function**, nor a count of perceptually distinct musical ideas.

The bass-line rule adds choices that the last two measures deliberately ignore. Thus, a reharmonization can offer a useful compositional alternative without changing the underlying succession of chord roots and chord types.

**Mapping Tonal Harmony (MTH) was not run. Its internal rules are unknown. All three additional rules, and every result attributed to them, were designed for this experiment. They are not MTH output.**

## 1. Data and scope

The analysis uses the [Jazz Harmony Treebank (JHT)](https://github.com/DCMLab/JazzHarmonyTreebank), the uploaded Chemillier paper, and the [earlier comparison with MTH](../mth-chemillier-jamforelse.md).

The downloaded `treebank.json` contains **1,170 entries**, of which **150 have a non-empty `trees` field**. The latter figure counts pieces with expert analyses, not every individual tree stored in those entries. The download matches the reported size of **4,826,895 bytes**.

The complete dataset contains 1,089 entries in 4/4, 78 in 3/4 and three in 6/4. None of its chord symbols specifies a bass note after a slash. All such bass notes in this experiment therefore come from the additional bass-line rule.

The sample is restricted to pieces with expert analyses. Those analyses were **not** used to judge the generated progressions or validate the automatic classification described below.

## 2. Selecting the excerpts

Each excerpt contains three consecutive chords. A fourth, observed chord onset is required to determine the duration of the third chord. No final-chord duration is estimated.

All three chords must be representable as major chords, minor seventh chords or dominant seventh chords under the simplifications in Section 4. Each must last at least a quarter of a bar.

Five selection criteria cover the harmonic contexts relevant to the rules:

| Category | Required passage |
|---|---|
| Modal interchange | IV–I in a major key, followed by a third eligible chord; 4/4 |
| Diminished passing chord | I–ii7–V7 in a major key; 4/4 |
| Descending bass line | I–vi7 in a major key, followed by a third eligible chord; 4/4 |
| Dominant resolution | A dominant seventh chord followed by a chord whose root is a perfect fifth lower; 4/4 |
| Triple metre | At least one dominant seventh chord; 3/4 |

Within each category, candidates are sorted by title, dataset index and starting position. Only the earliest eligible excerpt from each title is retained. The first two titles form the **main sample**; the next two form the **comparison sample**. Only two titles satisfy the modal-interchange criterion, so those two excerpts occur in both samples.

| Category | Eligible excerpts | Eligible titles | Main sample | Comparison sample |
|---|---:|---:|---|---|
| Modal interchange | 2 | 2 | 1a, 1b | 1a, 1b, reused |
| Diminished passing chord | 20 | 13 | 2a, 2b | 2aR, 2bR |
| Descending bass line | 16 | 9 | 3a, 3b | 3aR, 3bR |
| Dominant resolution | 550 | 117 | 4a, 4b | 4aR, 4bR |
| Triple metre | 202 | 15 | 5a, 5b | 5aR, 5bR |

There are ten excerpts in each sample: **18 different excerpts from 15 titles** in total. Two pairs in the main sample are transpositions of the same three-chord passage, with the same durations and mode: 1a/1b and 2a/2b. A separate comparison removes one member of each pair.

This is a small, purposive sample, not a statistically representative sample of jazz harmony. It deliberately includes passages to which the additional rules can apply. Alphabetical selection makes the procedure reproducible, not musically neutral.

## 3. Chord durations and metre

JHT records each chord’s bar number and beat of entry. According to its documentation, beats `[1,3]` in 4/4 indicate chords beginning on beats 1 and 3.

For a time signature with N quarter-note beats per bar:

```text
onset = (bar number − 1) × N + (beat number − 1)
duration = next onset − current onset
```

Both quantities are measured in quarter-note units. Internally, the code uses integer sixteenth-note units to avoid rounding errors. For example, a three-beat chord can be divided into two dotted quarter notes, then into dotted eighth notes.

Following the duration limit discussed by Chemillier, no generated chord is shorter than **a quarter of a bar**: one quarter note in 4/4, or one dotted eighth note in 3/4. This is not a uniform one-beat minimum. No tempo is assumed.

### Manual check of the selected annotations

In the table, `17:1` means bar 17, beat 1. The three starting positions are followed by the next chord’s entry, which determines where the excerpt ends. These annotations were checked against the time signatures and JHT’s definition of `beats`.

| ID | Title | Metre | Chord entries → end | Durations in quarter-note units |
|---|---|---|---|---|
| 1a | Across The Valley From The Alamo | 4/4 | 17:1, 18:1, 19:1 → 19:3 | 4, 4, 2 |
| 1b | Boo Boo’s Birthday | 4/4 | 19:1, 20:1, 21:1 → 21:3 | 4, 4, 2 |
| 2a | Dearly Beloved | 4/4 | 10:1, 11:1, 12:1 → 13:1 | 4, 4, 4 |
| 2b | Don’t Worry ’Bout Me | 4/4 | 4:1, 5:1, 6:1 → 7:1 | 4, 4, 4 |
| 2aR | Exactly Like You | 4/4 | 7:1, 8:1, 8:3 → 9:1 | 4, 2, 2 |
| 2bR | Glad To Be Unhappy | 4/4 | 10:1, 11:1, 11:3 → 12:1 | 4, 2, 2 |
| 3a | Ballade | 4/4 | 9:1, 10:1, 10:3 → 11:1 | 4, 2, 2 |
| 3b | Exactly Like You | 4/4 | 19:1, 20:1, 21:1 → 22:1 | 4, 4, 4 |
| 3aR | Fools Rush In | 4/4 | 3:1, 4:1, 5:1 → 6:1 | 4, 4, 4 |
| 3bR | Glad To Be Unhappy | 4/4 | 21:1, 21:3, 22:1 → 22:3 | 2, 2, 2 |
| 4a | Across The Valley From The Alamo | 4/4 | 7:3, 8:1, 9:1 → 10:1 | 2, 4, 4 |
| 4b | All Of Me | 4/4 | 4:1, 5:1, 6:1 → 7:1 | 4, 4, 4 |
| 4aR | Armando’s Rhumba | 4/4 | 2:1, 3:1, 4:1 → 5:1 | 4, 4, 4 |
| 4bR | Autumn Leaves | 4/4 | 2:1, 3:1, 4:1 → 5:1 | 4, 4, 4 |
| 5a | 502 Blues | 3/4 | 4:1, 5:1, 6:1 → 7:1 | 3, 3, 3 |
| 5b | Baubles, Bangles And Beads | 3/4 | 1:1, 2:1, 3:1 → 4:1 | 3, 3, 3 |
| 5aR | Bluesette | 3/4 | 4:1, 5:1, 6:1 → 7:1 | 3, 3, 3 |
| 5bR | Booker’s Waltz | 3/4 | 4:1, 5:1, 6:1 → 7:1 | 3, 3, 3 |

Three checks are worth noting. Excerpt 4a begins on beat 3, so its first chord lasts two beats, not four. In 3bR, the chord on beat 3 continues to the next downbeat, again giving two beats. In 3/4, successive downbeats are three quarter notes apart.

This checks the interpretation of the dataset, **not its agreement with a score or recording**. Neither was consulted. The rewrite rules can introduce entries between the original beats: halving a full bar in 3/4 places the second chord halfway through beat 2. The implementation checks duration but does not reconstruct a metrical tree or impose additional restrictions based on metrical accent.

## 4. Rules and implementation

### 4.1 Chord representation

The program stores chord root, chord type, duration and bass note separately. It also records whether a previous rule application has changed the root.

The following simplifications apply:

- `C`, `C6` and `C^7` are all reduced to the major triad `C`. Here, `^7` is JHT’s notation for a major seventh. These added notes are not restored later.
- Minor seventh and dominant seventh chords remain distinct: `Cm7` is not `C7`.
- Minor triads, half-diminished chords, suspended chords and other unsupported types are excluded from the input excerpts rather than assigned an approximate chord type.
- Enharmonic spellings are counted as equivalent. The displayed spelling is a program convention, not a complete system of tonal spelling.
- Unless a separate bass note is specified, the model assumes root-position bass. This is not a transcription of a performed bass part.

The record of a root change is retained throughout the derivation. If rule 1 divides a chord into two chords, both retain that record. This prevents subdivision from circumventing the restriction on rule 3.

### 4.2 Chemillier rules: model C

Model **C** implements the rules below, as presented in §4 of Chemillier’s paper. The rule notation on PDF page 3 was checked visually.

`D(x)` is the root a perfect fifth above x. `Stb(x)` is the root a semitone above x. In the expressions below, `x` without a suffix denotes a major chord. The suffixes `7` and `m7` denote dominant seventh and minor seventh chords respectively.

| Rule | Replacement |
|---|---|
| 1: major chord | `x → x x` |
| 1: dominant seventh chord | `x7 → x x7` |
| 1: minor seventh chord | `xm7 → x xm7` |
| 3a | `w x7 → D(x)7 x7` or `D(x)m7 x7` |
| 3b | `w xm7 → D(x)7 xm7` |
| 4: followed by a dominant seventh chord | `D(x)7 x7 → Stb(x)7 x7` |
| 4: followed by a major chord | `D(x)7 x → Stb(x) x` |
| 4: followed by a minor seventh chord | `D(x)7 xm7 → Stb(x)m7 xm7` |

**Rule 3 is conditional.** The chord represented by `w` must not be a dominant seventh chord, and no previous substitution may have changed its root. In this implementation, `w` can be a major chord or a minor seventh chord.

Rule 4 is also conditional: the first chord must be a dominant seventh chord a perfect fifth above the following chord’s root. It is not permission to substitute any dominant seventh chord anywhere. Notice that the replacement is a **major chord** before a major chord and a **minor seventh chord** before a minor seventh chord; only the first variant necessarily produces another dominant seventh chord.

Rule 1 divides the original duration equally between its two chords. Rules 3 and 4 preserve the durations of the positions they replace. Every rule preserves the excerpt’s total duration.

When C is combined with the additional rules, its rules match only the supported chord types and do not match chords with an explicitly specified bass note. Thus, newly introduced m6 chords, diminished seventh chords and slash chords are not subsequently treated as ordinary C-model chords. Eligible chords elsewhere in the progression can still be changed. This restriction is a design decision in the present implementation.

C is neither the complete Steedman grammar nor a reconstruction of Chemillier’s accompaniment system. Chemillier’s theorem in §5 concerns a narrower rule set that excludes minor seventh chords; it does not establish a result for the models compared here.

### 4.3 Additional rules designed for this experiment

Each additional rule applies only in a **major key**, using the piece’s global key annotation. The first chord’s duration is divided equally, subject to the same minimum duration as rule 1. The relevant chords must not already have an explicitly specified bass note.

| Label | Technique | Rule illustrated in C major |
|---|---|---|
| **L** | Modal interchange: minor subdominant before the tonic | `F(d) C → F(d/2) Fm6(d/2) C` |
| **F** | Ascending diminished passing chord between I and ii7 | `C(d) Dm7 G7 → C(d/2) C#dim7(d/2) Dm7 G7` |
| **B** | Descending bass line from I to vi7 | `C(d) Am7 → C(d/2) C/B(d/2) Am7` |

L requires IV–I; F requires the complete I–ii7–V7 context; B requires I–vi7. No local-key inference, melody checking, voicing or register assignment is performed.

In B, **C remains the chord root and B is the bass note**. Since the chord representation has already removed added sixths and major sevenths, B is not a chord tone of the stored C major triad. C/B is therefore not described here as a triadic inversion. Its notes can also be understood as Cmaj7/B, but the analysis retains the distinction between the stored chord type and the separately specified bass note.

F uses a diminished seventh passing chord; it does not purport to reproduce Steedman’s rule 6.

The earlier MTH comparison documents modal interchange, diminished harmony and bass-line clichés as technique categories available in MTH. It does **not** document these particular rules or their conditions. Those are independent proposals made for this experiment.

The five models are **C**, **C+L**, **C+F**, **C+B** and **C+alla**. The last label, retained from the code, means C with all three additions. Rules may be applied in any permitted order, and every application counts towards the same limit.

## 5. What is counted?

A succession of chord symbols is not, by itself, a measure of musical variety. For that reason, the analysis reports several counts. The longer technical definitions below specify exactly when two generated results count as the same.

| Term used in this report | Definition | Existing code/spreadsheet field |
|---|---|---|
| **Chord-symbol sequences** | Ordered chord roots, chord types and specified bass notes. Repeated chords are retained; durations and derivation histories are ignored. | `symbols` |
| **Sequences including duration** | The same representation, with each chord’s duration included. | `timed` |
| **Reduced progressions** | Bass specifications and durations are disregarded, and consecutive occurrences of the same root and chord type are combined. | `root_paths` |
| **Automatically classified groups** | Reduced progressions are assigned labels by the procedure below; results with the same label sequence are grouped together. | `families` |
| **Bass interval patterns** | Ordered sequences of interval categories between successive assumed bass notes. | `bass_patterns` |

The earlier labels *grundackordsvägar* and *funktionssignaturer* remain in the existing figures. They refer to **reduced progressions** and **automatically classified groups**, respectively. They should not be read as established music-theoretical terms.

### Automatic classification: an experimental measure, not a validated harmonic analysis

The classifier first removes bass specifications, durations and consecutive repetitions as described above. It then assigns labels:

- In major keys, I, iii7 and vi7 share one label; ii7 and IV share another.
- In minor keys, i7 and III share one label; iv7 and VI share another.
- A dominant seventh chord whose root lies a perfect fifth or a semitone above the following root receives a label specifying that following scale degree. This groups a dominant and its tritone substitute together when they lead to the same root.
- Other dominant seventh chords retain a label specifying their own scale degree.
- The borrowed iv6 chord and diminished seventh chords receive separate labels.
- Other chords retain their chromatic scale degree and chord type.

Finally, consecutive identical labels are combined. The resulting label sequence is used to group results.

These are coarse computational decisions, **not claims that all the grouped chords have identical harmonic functions**. In particular, the grouping of I, iii7 and vi7 is not a substitute for contextual harmonic analysis. The classifier has not been checked against the expert trees, and its group count should not be reported as the number of distinct harmonic functions or compositional ideas. The more literal count of reduced progressions is included so that the findings do not depend on this classifier alone.

### Bass intervals

Bass notes are compared as pitch classes. The analysis uses the shorter distance around the chromatic octave and groups it as: repeated note, semitone, whole tone, third, perfect fourth/fifth, or tritone. Consequently, these are **interval categories after octave equivalence**, not fully specified melodic intervals in a performed bass line. The spreadsheet also records the shortest ascending or descending displacement; the direction of a tritone is left unspecified.

Transition totals count each distinct chord-symbol sequence once, regardless of how many derivations or duration variants produce it. Longer sequences still contribute more transitions. The percentages are therefore descriptions of the enumerated results, not probabilities of a performer or an app choosing a particular bass motion.

## 6. Search limits and checks

A breadth-first search enumerates results reachable in at most **0, 1, 2, 3 or 4 rule applications**. The main comparison uses three applications; two and four are reported as sensitivity checks. Each count includes the original excerpt.

The search retains durations and the record of previous root changes, even when a reported count disregards them. Two identical-looking chord sequences may therefore remain separate during the search if the rules can act differently on them.

Every model receives the same **15-second time limit per excerpt**, the same maximum number of applications and the same minimum chord duration. All 90 searches to four applications completed without reaching the time limit. The largest contained 731 search states. Search times were approximately 0.001–0.03 seconds, excluding calculation of the summary measures and file export. These timings do not establish real-time performance for longer passages or unrestricted generation.

The code tests the chord types and durations produced by rule 1, the restrictions on rule 3, all three variants of rule 4, and the separation of chord root from bass note. Every generated result is checked for unchanged total duration and compliance with the minimum duration. The number of automatically classified groups is also checked not to exceed the number of reduced progressions.

## 7. Results

### 7.1 Main sample: at most three rule applications

Parentheses give durations in quarter-note units. All chord symbols below use the simplified representation from Section 4. Each numerical pair compares **C → C with all additions**.

| ID | Original excerpt after simplification | Chord-symbol sequences | Reduced progressions | Automatically classified groups | Bass interval patterns |
|---|---|---:|---:|---:|---:|
| 1a | Bb(4) F(4) Bb(2) | 16 → 25 | 1 → 2 | 1 → 2 | 16 → 16 |
| 1b | F(4) C(4) F(2) | 16 → 25 | 1 → 2 | 1 → 2 | 16 → 16 |
| 2a | C(4) Dm7(4) G7(4) | 95 → 113 | 60 → 70 | 47 → 56 | 50 → 62 |
| 2b | Ab(4) Bbm7(4) Eb7(4) | 95 → 113 | 60 → 70 | 47 → 56 | 50 → 62 |
| 3a | F(4) Dm7(2) A7(2) | 113 → 135 | 87 → 87 | 76 → 76 | 49 → 60 |
| 3b | C(4) Am7(4) Dm7(4) | 86 → 103 | 56 → 56 | 45 → 45 | 50 → 62 |
| 4a | C7(2) F(4) F(4) | 21 → 21 | 9 → 9 | 8 → 8 | 18 → 18 |
| 4b | E7(4) A7(4) A7(4) | 89 → 89 | 67 → 67 | 53 → 53 | 35 → 35 |
| 5a | E7(3) Am7(3) Db(3) | 65 → 65 | 32 → 32 | 30 → 30 | 45 → 45 |
| 5b | Bbm7(3) Eb7(3) Cm7(3) | 68 → 68 | 48 → 48 | 43 → 43 | 39 → 39 |
| **Mean** | Ten excerpts | **66.4 → 75.7** | **42.1 → 44.3** | **35.1 → 37.1** | **36.8 → 41.5** |

The effect depends on the passage. In 1a and 1b, C can only repeat the major chords; modal interchange introduces a minor subdominant. In 2a and 2b, C already offers many secondary-dominant substitutions, but the diminished passing chord adds another option. In 3a and 3b, the bass-line rule changes the bass without changing the reduced progressions.

The last four excerpts acquire no additional results within three applications. This does not show that the added rules could never apply after a longer derivation.

![Counts for the main sample. Top: chord-symbol sequences; middle: reduced progressions; bottom: automatically classified groups. Figure labels retain the wording of the original analysis.](harmonisk-bredd.png)

All means give equal weight to each excerpt. A sum across excerpts would not be a count of globally unique progressions.

### 7.2 Contribution of each added rule

Mean counts per excerpt in the main sample:

| Model | Chord-symbol sequences | Sequences including duration | Reduced progressions | Automatically classified groups | Bass interval patterns |
|---|---:|---:|---:|---:|---:|
| C | 66.4 | 87.1 | 42.1 | 35.1 | 36.8 |
| C+L | 68.2 | 89.7 | 42.3 | 35.3 | 36.8 |
| C+F | 70.0 | 91.9 | 44.1 | 36.9 | 39.2 |
| C+B | 70.3 | 92.1 | 42.1 | 35.1 | 39.1 |
| C+alla | 75.7 | 99.5 | 44.3 | 37.1 | 41.5 |

At this limit, the diminished passing-chord rule accounts for 18 of the 20 additional classifier groups, summed separately within excerpts; modal interchange accounts for two. The bass-line rule adds none. That last result is expected: the classifier deliberately ignores bass notes. It is not evidence that bass-line alternatives lack musical importance.

### 7.3 Bass motion

| Interval category | C: transitions | C: percentage | All additions: transitions | All additions: percentage |
|---|---:|---:|---:|---:|
| Repeated note | 906 | 38.73% | 1,034 | 37.90% |
| Semitone | 193 | 8.25% | 304 | 11.14% |
| Whole tone | 113 | 4.83% | 144 | 5.28% |
| Third | 245 | 10.47% | 248 | 9.09% |
| Perfect fourth/fifth | 844 | 36.08% | 959 | 35.15% |
| Tritone | 38 | 1.62% | 39 | 1.43% |

All six categories already occur in C. The additions change their relative frequency and the available sequences of intervals; they do not introduce a previously absent interval category. Semitone motion rises by approximately **2.89 percentage points**. Both the diminished passing chord and the specified bass note can contribute to this increase, so it should not be attributed to the bass-line rule alone.

## 8. Musical examples

All examples below were checked against the generated results. Each is available within the same maximum of three rule applications, although the shortest derivations do not always require the same number of applications. Durations are preserved within each pair.

### 8.1 Two different uses of secondary dominants

From *Dearly Beloved*, excerpt 2a:

```text
Original: C(4)  – Dm7(4) – G7(4)
Option A: A7(4) – Dm7(4) – G7(4)
Option B: C(4)  – D7(4)  – G7(4)
```

Both options use C rules only and require one application. Option A begins with V7/ii and resolves to ii7. Option B retains the tonic, then approaches V7 through V7/V. These are different harmonic choices, not merely different spellings or repetitions of the same chords.

### 8.2 Secondary dominant or diminished passing chord

For the same excerpt, two alternatives have the same harmonic rhythm:

```text
C rules:       C(2) – A7(2)     – Dm7(4) – G7(4)
Added rule F:  C(2) – C#dim7(2) – Dm7(4) – G7(4)
```

The first uses rule 1 followed by rule 3b. The second uses the independently designed passing-chord rule. A7 is V7/ii; C#dim7 is the leading-tone seventh chord of D minor, vii°7/ii, used here as a passing chord. Both can serve a dominant function relative to Dm7: the notes of C#dim7 are also those of A7(b9) without its root. They offer different bass motion and chord voicings, but should not automatically be counted as two unrelated harmonic functions.

### 8.3 Major subdominant or borrowed minor subdominant

From *Boo Boo’s Birthday*, excerpt 1b:

```text
C rules:       F(2) – F(2)   – C(4) – F(2)
Added rule L:  F(2) – Fm6(2) – C(4) – F(2)
```

The second option introduces the minor subdominant borrowed from the parallel minor. The chord roots, assumed bass notes and harmonic rhythm remain the same, while the change from A to Ab alters the approach to the tonic. This is why a chord-quality change can matter even when the bass interval pattern is unchanged.

### 8.4 The same chords with a descending bass line

From *Exactly Like You*, excerpt 3b:

```text
C rules:       C(2) – C(2)   – Am7(4) – Dm7(4)
Added rule B:  C(2) – C/B(2) – Am7(4) – Dm7(4)
```

Ignoring the separately specified bass note gives the same progression in both cases. With suitable octave placement, however, the second can produce **C–B–A–D** in the bass instead of C–C–A–D. A repeated note followed by a descending third becomes a descending semitone followed by a descending whole tone.

The program specifies pitch classes, not octaves. This descending line is therefore a possible realization, not a fully notated bass part. The B in C/B is a bass note, not a new chord root.

## 9. Sensitivity to the sample and search limit

The following figures are means per excerpt. Percentages compare the two group means; they are not averages of excerpt-specific percentage changes.

| Sample | Maximum applications | Chord-symbol sequences: C → all | Change | Automatically classified groups: C → all | Change |
|---|---:|---:|---:|---:|---:|
| Main | 2 | 19.5 → 22.4 | +14.9% | 11.5 → 12.5 | +8.7% |
| Main | 3 | 66.4 → 75.7 | +14.0% | 35.1 → 37.1 | +5.7% |
| Main | 4 | 211.5 → 237.7 | +12.4% | 104.2 → 109.6 | +5.2% |
| Comparison | 2 | 21.6 → 24.3 | +12.5% | 13.7 → 14.7 | +7.3% |
| Comparison | 3 | 76.1 → 83.8 | +10.1% | 42.1 → 44.1 | +4.8% |
| Comparison | 4 | 251.5 → 270.1 | +7.4% | 127.7 → 131.5 | +3.0% |

The comparison sample is not an independent replication: it shares two excerpts with the main sample, and other excerpts have related harmonic structures. Nevertheless, the results show that there is no single stable percentage increase. Original chord durations also matter, because shorter chords allow fewer subdivisions.

Removing the two transposed duplicates from the main sample leaves eight excerpts. At three applications, the mean counts then change as follows:

- Chord-symbol sequences: **69.125 → 77.375 (+11.9%)**.
- Automatically classified groups: **37.875 → 39.125 (+3.3%)**.

Omitting one selection category at a time gives increases of **11.6–17.5%** in chord-symbol sequences and **0.8–8.7%** in automatically classified groups. Omitting the I–ii7–V7 category reduces the latter increase to approximately **0.8%**. Much of the measured increase therefore depends on including passages suited to the diminished passing-chord rule.

The choice of measure matters too. For the main sample at three applications, the increase is **14.0%** in chord-symbol sequences, **5.2%** in reduced progressions and **5.7%** in automatically classified groups. None of these percentages measures perceived musical variety directly.

![Left: distribution of bass interval categories. Right: mean number of automatically classified groups as the number of permitted rule applications increases, for both samples.](bas-och-kanslighet.png)

## 10. Limitations and conclusion

**Adding chord types makes some increase inevitable.** Minor-sixth and diminished seventh chords are absent from C. Introducing them necessarily makes some results different at the symbol level. The classifier also assigns them separate labels, so it is not an independent test of their perceptual distinctiveness.

**The excerpts are short and deliberately selected.** The findings do not estimate the range of reharmonizations available across whole pieces or the jazz repertoire. The excerpts contain the same number of original chords but not the same total duration. No rule can inspect the passage outside the selected excerpt.

**The global key may not describe every passage.** Local tonicizations and modulations are not analysed. The labels I, IV and vi refer to the dataset’s global key annotation, which can be misleading locally.

**The chord symbols do not resolve every distinction in the grammar.** All notated dominant seventh chords are treated as eligible structural dominants. JHT does not distinguish the grammar’s functional `7` from its terminal, blues-inflected `7′`. Removing major sevenths and sixths, excluding unsupported chord types, and restricting further substitutions on added chords also affect the results.

**Equal numbers of rule applications do not imply equal musical complexity.** An added rule can subdivide a duration and introduce a new chord in one application. A comparable C result may require two applications. The computational limits are equal, but they are not a neutral model of a composer’s effort.

**There is no perceptual or performance validation.** The analysis does not test melodies, voicings, voice-leading constraints, register or playability. Its automatic grouping has not been validated against expert analysis or listening judgments. Specified non-chord bass notes in particular require musical judgment when realized.

**The enumeration is complete only within the stated limits.** It says nothing about all possible derivations. Neither the short computation times nor Chemillier’s theorem establishes efficient unrestricted generation for the extended rules. The paper’s unresolved issue of substitutions across segment boundaries remains unresolved here.

The defensible conclusion is therefore limited but useful: **a small set of Chemillier rules can already produce different secondary-dominant reharmonizations, while a large count of chord-symbol sequences can also conceal mere repetition.** The independently designed additions supply minor-subdominant harmony, diminished passing chords and bass-line alternatives that should be considered separately. The examples explain those differences more directly than a single summary count can.

This experiment compares explicit rule sets. It does not establish how MTH works or what MTH would generate.

## Reproducing the analysis

- [analys.py](analys.py) — executable analysis, selection procedure, rules and tests.
- [resultattabell.xlsx](resultattabell.xlsx) — results, source annotations, examples and sensitivity checks.
- [harmonisk-bredd.png](harmonisk-bredd.png) — counts for the main sample.
- [bas-och-kanslighet.png](bas-och-kanslighet.png) — bass intervals and sensitivity checks.

From the workspace root:

```bash
python3 co-scientist-outputs/harmoniska-vagar/analys.py
```

Requires Python ≥3.10, `requests`, `pandas`, `matplotlib` and `openpyxl`. The script downloads the data and regenerates the spreadsheet and figures; it does not overwrite this report. Options include `--json relative/path/treebank.json`, `--out relative/directory`, `--seconds 15` and `--max-depth 4`. The maximum depth must be at least three for the main figure. Interrupted searches are marked incomplete.

**Data URL:** <https://raw.githubusercontent.com/DCMLab/JazzHarmonyTreebank/master/treebank.json>

**SHA-256:** `06b8998d811f3fb924edb5332754bff606506755c2db325a5341cceb2e4d5a86`

The hash check stops the analysis if the file on `master` changes. Any changed dataset should be reviewed before updating the expected hash.

The workbook retains its original Swedish sheet names. `Körningar` contains 450 rows: 18 excerpts × five models × five application limits, including zero. `Urval` and `Onsets` document selection and timing; `Urvalsflöde`, `Gruppmedel` and `Känslighet` give selection totals, means and sensitivity checks; `Basrörelser` and `Basriktning` give bass intervals and directions; `Exempel` contains example pairs; `Definitioner` records the original field definitions. For the interpretation of the study-specific measures, use Section 5 of this revised report.

## References and licence

1. **Marc Chemillier (2004).** *Toward a formal study of jazz chord sequences generated by Steedman’s grammar*. DOI: <https://doi.org/10.1007/s00500-004-0386-3>. Source consulted: the uploaded six-page PDF, `uploads/Toward a formal study of jazz chord sequences generated by Steedman_s grammar (3882653).pdf`. Rules and timing: §§4.1–4.2, pp. 3–4; restricted theorem: §5; segment boundaries: §6. Steedman’s original article was not consulted separately.
2. **Daniel Harasim, Christoph Finkensiep, Petter Ericson, Timothy J. O’Donnell and Martin Rohrmeier (2020).** *The Jazz Harmony Treebank*. ISMIR, pp. 207–215. DOI: <https://doi.org/10.5281/zenodo.4245406>. [Repository](https://github.com/DCMLab/JazzHarmonyTreebank), [data-format documentation](https://raw.githubusercontent.com/DCMLab/JazzHarmonyTreebank/master/readme.md), and [licence](https://github.com/DCMLab/JazzHarmonyTreebank/blob/master/LICENSE.md).
3. **Earlier workspace report:** [MTH som möjlig utökning av Chemilliers metod](../mth-chemillier-jamforelse.md). Its account of documented MTH techniques refers to the mDecks [product page](https://mdecks.com/mapharmony.phtml) and [macOS manual](https://mdecksmusic.com/2022/04/05/mapping-tonal-harmony-pro-9-user-manual-macos-version/). Those descriptions do not specify MTH’s internal substitution rules.

JHT and the data derivatives presented here are supplied under **[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)**, with attribution to Harasim and colleagues. Changes include excerpt selection, chord simplification, duration calculation, generated substitutions and summary statistics. The report and analysis code are shared here under the same licence. The material is provided without warranties and is not licensed for commercial reuse.
