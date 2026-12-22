# bwv364 examined (run 3, piece E; Q5 (a)), read-only

**Verdict: placement correct.** All six labels whose root does not sound at their tick are placed on the beat When in
Rome names. In each case a non-chord tone sits on the beat's onset: four suspensions or neighbor notes in an upper
voice, and two accented passing tones in an eighth-note bass. The labeled root sounds on the second eighth of the same
beat, inside the label's own span. The cause is the analysis (a reading a musician could hold), not the placement and
not a transposition.

**Sources read.** Score `C:\s\MS\tools\corpus\bwv364.xml` (Soprano, Alto, Tenor, Bass; one flat; 4/4; measure 7 is
written as two measures, both numbered 7, of 1440 + 480 ticks around the phrase break). The analysis is
`C:\s\MS\tools\dcml\when_in_rome\Corpus\Early_Choral\Bach,_Johann_Sebastian\Chorales\174\analysis.txt` (found through
`dcml_parser.find_wir_file`; analyst Dmitri Tymoczko). The placed labels are rows 13230–13267 of
`C:\s\MS\records\cc\reports\run2_g3\ticks_after.json` (fields `stem, i, measure, beat, label, root_pc, tick,
span_end`). bwv364 is not in `tools/robust_stop/corpus_transposition_offsets.json`.

**The root test, reproduced.** Cowork's script was not available to this piece. I read the test as "the label's root
pitch class is among the notes with onset ≤ tick < end", using music21 (`scratchpad\E\sound.py`). That reading gives
**32 of 38**, the same figure as Cowork's, and the same six labels fail: #3, #5, #12, #20, #26, #33. Per-voice notes
are in `scratchpad\E\voices.txt`.

**Transposition, ruled out.** The score's signature and opening (G2–B♭3–D4–G4) are G minor, and the analysis opens
`g: i`. 32 of 38 roots sound at their ticks, including every neighbor of the six. A transposition would move every
label.

**Placement, ruled out.** Every label sits on the tick its measure and beat name, counting the split measure 7
(`m7 b4 i` → 12960 = 11520 + 1440). For four of the six (#5, #20, #26, #33), the root does not sound at the previous
label's tick or the next one either. For #3 (C), C sounds at the next tick, 1920, as the fifth of III. For #12 (D), D
sounds at both neighboring ticks, as the fifth of i6 and of i. So no single shift fixes the six, and any shift would
break the 32 labels that pass at their own ticks, including the neighbors of each of the six. In every one of the
six, the labeled chord is complete on the second eighth of the label's own beat.

## The six labels

**#3, m1 b4 `V6/III` (in d: after the pivot `v d: i` on beat 3), root C, tick 1440–1920.** At the tick: S G4, A D4,
T G3, B E3, which is E–G–D with no C. The alto's D4 is a single note from 960 to 1680. It is struck on beat 3 as a
chord tone of d: i, held across the beat-4 onset as a 7th above the bass E, and resolves down by step to C4 at 1680.
That is a prepared **7–6 suspension**, and the chord of resolution is E–G–C, C/E = V6/III. C does not sound on beat 3
(D–F–A–B♭) either. Cause: **analysis.** The label names the chord the suspension resolves into, as is standard for a
suspension.

**#5, m2 b2 `iio6` (d), root E, tick 2400–2880.** At the tick: S G4, A F4, T B♭3, B G3, which is G–B♭–F with no E.
The alto's F4 runs from 2160 to 2640. It is struck on the second eighth of beat 1 (inside III, F–A–C), held across
the beat-2 onset as a 7th above the bass G, and resolves down to E4 at 2640, giving G–B♭–E = ii°6. Another prepared
**7–6 suspension.** E does not sound at beat 3 (G♯–B–D–F). Cause: **analysis** (label at the resolution). One could
also hear the onset as G–B♭–F, but the analyst's reading is the textbook one.

**#12, m4 b2 `V6/5` (g), root D, tick 6240–6720.** At the tick: S A4, A E♭4, T C4, B F♯2, which is F♯–A–C–E♭, the
full vii°7 of G minor. The alto goes D4 (beat 1) → E♭4 struck on beat 2 (6240–6480) → D4 at 6480, giving F♯–A–C–D =
V6/5. E♭ is an **accented upper neighbor** to D: struck, not held. At the onset the sonority is the rootless form of
V7(♭9), so both "vii°7 → V6/5" and "V6/5 with a neighbor" are readings a musician could hold, and the analyst chose
the second. D sounds at beat 1 (B♭–D–G) but as part of i6, not this chord, and also in the label's own second half.
Cause: **analysis.** Our analyzer reads this beat as F♯ dim (run 2's a8 variant-b list: `bwv364@6240 our=F#Dim(6) ->
dcml_root=2`).

**#20, m6 b4 `iv6` (g), root C, tick 11040–11520.** At the tick: S G4, A G4, T D4, B E♭3, which is E♭–G–D with no C.
The tenor's D4 is a new note at 10560 (beat 3, the root of V). It is held to 11280, across the beat-4 onset as a 7th
above E♭, and resolves down to C4 at 11280, giving E♭–G–C = iv6. A prepared **7–6 suspension**, the same figure as
#3. C does not sound at beat 3 (D–F♯–A–G) or at 11520 (V: D–F♯–A). Cause: **analysis** (label at the resolution).

**#26, m8 b4 `viio7` (d:, pivot from F:), root C♯, tick 14880–15360.** At the tick: S G4, A E4, T B♭3, B D3. The bass
walks in eighths, F3–E3–**D3**–C♯3–D3 (14400–15840), and the upper voices strike G4, E4 and B♭3 together at 14880 and
hold them across the beat. The bass D3 on the beat is an **accented passing tone**, and C♯3 arrives at 15120, giving
C♯–E–G–B♭ = vii°7. Taken alone, the onset sonority D–E–G–B♭ is iiø4/2 in D minor, so a reading of "iiø4/2 → vii°7"
on the beat is also one a musician could hold. The analyst labels the beat by its chord with the passing bass. C♯
does not sound at beat 3 (F–A–C) or at 15360 (i). Cause: **analysis.**

**#33, m10 b2 `viio7` (g), root F♯, tick 17760–18240.** At the tick: S A4, A E♭4, T C4, B G2. This is the same
figure as #26, a fifth lower. The bass walks B♭2–A2–**G2**–F♯2 in eighths and goes on to G2 at 18240. The upper voices
A4, E♭4 and C4 are struck at 17760 and held. The bass G2 on the beat is an **accented passing tone**, and F♯2 arrives
at 18000, giving F♯–A–C–E♭ = vii°7. The onset sonority G–A–C–E♭ is Aø7 in third inversion (iiø4/2 in G minor). F♯
does not sound at beat 1 (i6) or beat 3 (i). Cause: **analysis.**

## Notes

- **Why bwv364 sits at 84 %.** The test samples only the onset. This chorale puts a dissonance on the beat six times
  in 38 labels: three 7–6 suspensions, one accented neighbor, and two accented passing tones in the bass. Read over
  each label's whole span instead of at its onset, the root sounds for **38 of 38**. That figure is for comparison
  only. A span-wide test is weaker as a placement check, and I do not propose it.
- **The 85 % threshold.** As the surface itself records, the threshold was set in the gap between 84 % and 87.5 % and
  is not an established cut-off. bwv364 shows that a correctly placed chorale with dense on-beat non-chord tones can
  fall below it. Whether to keep it as it is, or to change the threshold or the test, is a question for Cowork. This
  piece does not settle it.
- Run 2's a8 variant-b root-failure list for bwv364 has ten runs. They are the six ticks here, plus 960, 5520, 13200
  and 17040. Those four are disagreements between our analyzer and the analysis at labels whose root does sound, and
  they are outside this brief.
- **Prediction against the finding** (`scratchpad\E\prediction.md`, written before any read). Predicted: verdict
  "placement correct", analysis 4–6, placement 0–1, transposition 0, other 0–2. Found: 6 analysis, 0 placement, 0
  transposition, 0 other. One part of the prediction missed: I expected mostly rootless dominants or passing chords.
  The actual mechanism is non-chord tones on the onset, mostly suspensions, with a rootless onset sonority in only
  one case (#12). The falsifier (a consistent one-beat or one-eighth shift, or a measure offset) was not met.
