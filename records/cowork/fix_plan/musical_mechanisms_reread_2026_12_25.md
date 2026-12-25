# Musical mechanisms in the code to be deleted that the joint analysis lacks: re-read (2026-12-25)

Read only, `origin/master` in /tmp/w/ms. Joint checked in `jointfactadapter/decoder/primitives/adapter.cpp`. Ranked by musical value.

## 1. The bass is the lowest note that is SOUNDING, held notes included (missing)
- Old: `regiontoneprimitives.cpp:41-80` (`soundingAt`: notes sounding at t = struck at t plus held from earlier); `regiontonecollector.cpp:199-231, 300-316`; `chordanalyzer.cpp:1161-1275`.
- Joint: `eventBassPc` (`jointdecoder.cpp:74-86`) takes the lowest note **struck** in each event. An event where the bass is held and only the upper voices move gets the lowest upper note as its bass (`:117`, bass factor `:378-387`, cadence bass `:447-448`) [read].
- How to rebuild: (a) the bass candidates are every sounding pitch, held ones included; (b) a pitch class counts only if its weight is at least 5 % of the total (`bassPassingToneMinWeightFraction` 0.05), which keeps a short passing note from becoming the bass; (c) list up to 4 pitch classes in the bass register (lowest pitch + 12). Score them together with the chord only when the bass moves inside the region (some candidates struck at its start, some not); (d) the **bass-rest rule**: if the lowest pitch is above MIDI 60 and 2 or fewer pitch classes sound, the lowest note is an upper voice, not a bass, so root position competes freely [read].

## 2. Pedal-point detection (missing; switched off on the present path)
- `chordpostpasses.cpp:190-281`, `cptIsBassChordTone` `:41-109`; threshold `pedalConfidenceThreshold` 0.65 (`analysistypes.h:405`); the "X ped." staff text `notationcomposingbridge.cpp:1447-1475`. Joint: none, and `isPedalPoint` stays false (`sectionrecordadapter.cpp:233, 256`) [read].
- Rule: name the region's chord R1 from all its notes. If the bass pitch class is not a tone of R1, there is no pedal: chord tones are the triad tones, plus m7/M7/d7/b9/9/#9/11/#11/b13/13 when detected, plus the 4th whenever any 7th is present (so F13/Eb and Cm7/F stay slash chords). Otherwise remove every note of the bass pitch class and analyse again (no context, no inversion correction). There must be 2 or more upper pitch classes. Confidence = 1/(1+e^(-1.5(gap-2))), where gap is the winner's score minus the score of the first alternative with a **different root**. If confidence ≥ 0.65, the label is the upper chord, with `isPedalPoint` and `pedalBassPc` set [read].
- Musical limit: it works **inside one region** and never checks that the bass is held across several chords [read]. Question 3a needs that test, using item 1 and the pedal tail [inferred].

## 3. Notes weighted by length and beat (partly present)
- `regiontonecollector.cpp:155-280`, `metricweights.cpp:73-84`. Joint: each struck note adds one emission term, whatever its length (`jointdecoder.cpp:362-368`). A held note is seen only by the "is this chord tone present" check (`overlapPcs` `:154-167`) [read].
- Rule: weight of a pitch class = Σ (time it sounds in the region / region length) × beat weight. Beat weights come from MuseScore's beat type: downbeat 1.0, stressed 0.85, unstressed 0.75, other 0.5. Notes held in from before use the region start's weight; tied notes count once. Then ×(1+0.3(n-1)) for n distinct onsets, ×1.5 if two voices sound the pitch class together (doubling). Normalise. Thresholds: a 7th counts as present at weight 0.12, other added tones at 0.20 [read].

## 4. Non-chord tones by melodic shape (partly present)
- `chordslicedecoder.cpp:236-375`. Joint: a learned context per note (beat class, approach and departure step/leap/none, tied), worked out **per part** (`jointfactadapter.cpp:300-345`). It has no direction and does not check that the note stepped to is a chord tone [read].
- Rule, per voice: **suspension** = a tone of the previous chord that resolves DOWN by 1-2 semitones to a chord tone. **Passing/neighbour** = reached by step from a chord tone and left by step to a chord tone. Both are non-chord tones whatever the beat. **Appoggiatura** = left by step to a chord tone only: non-chord tone. **Escape** = reached by step only: decided by salience. Leapt to and from = chord tone (arpeggiation). Otherwise salience = beat weight × min(1, length in quarters / 1.0); 0.55 or more = chord tone [read].

## 5. Chord types beyond triads and sevenths (missing)
- `chordanalyzer.cpp:270-381` (added tones), `chordanalyzer.h` template table (≈80-98), Sus4 rules `:98-115, 660-712`. Joint: triads and sevenths, 9ths through the inversion field, AugSixth, Neapolitan (`jointprimitives.cpp:53-62`); "Sus/Power never arise" (`sectionrecordadapter.cpp:108`) [read].
- To keep: Sus2, Sus4 (+m7, +M7, #5, b5), Sus#4, Power, Dom7b5, add6, 6/9, 9/11/13 and their alterations. Spelling decides look-alikes: A# = #13 but Bb = m7; F# or a natural 5th present = #11, Gb = b5; Ab = b13 when a 5th is present, otherwise #5. A note a minor 3rd above a Sus4 root: Eb (minor 3rd) ×0.10, D# (#9) ×0.45. A Sus4 needs its 4th at weight ≥ 0.50. A Power chord with 3 or more pitch classes −0.30. The saved Jazz item holds only "C6" and "a light ninth". Rock evidence: 66.0 → 69.4 % (styles account) [read].

## 6. Beat strength by the meter actually in force (partly present)
- Old: MuseScore `BeatType` per measure, including the stressed beats of compound meters (`metricweights.cpp:73-84`). Joint: "mid-strong" only on beat 3 when the meter is 4/4, and the meter is the **first** time signature for the whole piece (`jointfactadapter.cpp:58-72, 383-386, 543`) [read]. 6/4, 12/8 and later meters lose stressed beats [inferred].

## 7. The key signature in force, church modes declared (partly present; partly known)
- `keyresolver.cpp:218-236` reads the signature at the tick and Dorian to Locrian. Joint: staff 0 at tick 0, major/minor only (`jointfactadapter.cpp:390-400`) [read]. The signature-change half is listed in duplicated_logic §3.

## 8. Lower value
- **Bass counts double for the key** (`keymodeanalyzer.cpp:228-232`, `bassMultiplier` 2.0). The joint key reads the bass only through chord labels [read].
- **Bass change starts a chord**: regions of 4 or more quarters are split where the struck bass pitch class changes, with a minimum gap (`regiontoneprimitives.cpp:367-425`). The joint boundary prior is only beat class + fermata (`jointdecoder.cpp:338-340`) [read].
- **Texture class** (open, L.3): contrapuntal / homophonic-classical / pianistic / mixed, from 16 interval + 4 motion features, nearest centroid in z-space (`textureclassifier.h`, data `textureclassifierreference.h`, regenerated by `run_vl_feature_space.py`). The joint has none.

## Looked for, nothing to save
No deleted code models instrument decay (`timeDecay` is how much less a note counts for the key the further it lies in time, not sound fading), broken chords, ornaments, tremolo, repeats/voltas, % bars, cross-staff, dynamics or articulation [read: grep]. Grace notes: both skip them. Cadence types, cadential 6/4 and the leading-tone resolution are covered by the L3 specification (harvest_portion3). The relative-pair tie-break and leading-tone presence were ruled against (harvest 2026-12-18). The muted/hidden/drum-staff filter is in duplicated_logic §1.
