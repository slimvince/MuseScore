# Item 1d: recognizing a harmonic sequence

Saved from code that run 14 deletes. Harvest row 7 (`records/cowork/audit_close_2026_12_21.md` section 3).

## What it does, in plain words

Dm7-G7, Em7-A7, F#m7-B7: the same ii-V three times, each a whole step higher. That is a sequence. It matters for the key, because a sequence passes through keys without settling in any of them.

## The rule

1. Look for every pattern of the catalogue at every place in the row of chords.
2. Take the finds of **one and the same** pattern, in order of time.
3. Start a run at a find. The next one joins if it begins no earlier than the last one ends, and its first chord's root is moved by the same number of semitones as the step before. The first step sets that number; it may be any from 1 to 11, not 0.
4. A run of two or more is a sequence. Report the pattern, the step, where it starts and ends, how many times, and the best strength among its members.

One find on its own is never a sequence, even when the pattern is a sequence inside (such as Monte).

What the rule does not ask: that the members follow at once (chords may lie between them), that they are equally long, or that they start on the same beat.

**Strength of a find** = how well the chords match, times the largest weight among the pattern's styles, times 0.5 if the pattern's mode contradicts the local one, times 0.5 if the pattern is really defined by its melody or bass. The five style weights start equal, at 0.2, 0.2, 0.2, 0.2, 0.2, and move toward what the piece shows: with E the summed match scores, a = E / (E + 1.0), new weight = (1 - a) x start + a x share found. A find counts if its strength is above 0.0.

Named values in `src/composing/analysis/progression/progressionrecognizer.h`:

| Name in the code | Value | Line | The code's own remark |
|---|---|---|---|
| `blendRate` | 1.0 | 115 |  |
| `admissionThreshold` | 0.0 | 120 |  |
| `modeCueFactor` | 0.5 | 126 |  |
| `chordsOnlyFactor` | 0.5 | 132 |  |

All are **set by hand** and marked "not tuned" in the code. The sequence rule itself has no numeric constant beyond "two or more".

## Does the kept catalogue hold it? No.

`vocabulary/harmonicvocabulary.*` stays. It holds single patterns that are sequences **inside** (circle of fifths in two lengths, descending thirds, Monte, Fonte) and it can find one pattern in one stretch of chords. Nothing in it notices that the same pattern comes back moved. That step was only in `progression/progressionrecognizer.cpp`, which goes. These are the catalogue's sequential entries:

`src/composing/analysis/vocabulary/harmonicvocabulary.cpp` lines 265-273 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    // ── §5.2 Sequences — mapping R10 circle-of-fifths → {D}/{S} by realisation (these entries
    //    are TRIADIC → {D}); R11 descending-thirds → {D} ──
    E.push_back(progression("Circle-of-fifths (full, I–IV–viio–iii–vi–ii–V–I)", idiomSet(Df), Mode::Major, Chromaticism::Diatonic,
        chordSkeleton({ cd(0, Maj), cd(5, Maj), cd(11, Dim), cd(4, Min),
                        cd(9, Min), cd(2, Min), cd(7, Maj), cd(0, Maj) }), ramos));
    E.push_back(progression("Circle-of-fifths (iii–vi–ii–V–I)", idiomSet(Df), Mode::Major, Chromaticism::Diatonic,
        chordSkeleton({ cd(4, Min), cd(9, Min), cd(2, Min), cd(7, Maj), cd(0, Maj) }), ramos));
    E.push_back(progression("Descending-thirds (I–vi–IV–ii)", idiomSet(Df), Mode::Major, Chromaticism::Diatonic,
        chordSkeleton({ cd(0, Maj), cd(9, Min), cd(5, Maj), cd(2, Min) }), ramos));
```

`src/composing/analysis/vocabulary/harmonicvocabulary.cpp` lines 306-312 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    // Monte (ascending) / Fonte (descending) — sequences of applied-resolution pairs; the
    // harmonic pattern (an approximation of the voice-leading schema, spec §5.2). Chromatic
    // (they carry secondary dominants V7/IV, V7/V, V7/ii).
    E.push_back(progression("Monte (ascending, V7/IV–IV–V7/V–V)", idiomSet(Cf), Mode::Major, Chromaticism::Chromatic,
        chordSkeleton({ cd(0, Maj, S7min), cd(5, Maj), cd(2, Maj, S7min), cd(7, Maj) }), gjerdingen, /*vlDefined*/ true));
    E.push_back(progression("Fonte (descending, V7/ii–ii–V7/I–I)", idiomSet(Cf), Mode::Major, Chromaticism::Chromatic,
        chordSkeleton({ cd(9, Maj, S7min), cd(2, Min), cd(7, Maj, S7min), cd(0, Maj) }), gjerdingen, /*vlDefined*/ true));
```

## What was measured, and what was not

- On 718 movements: matches cover 5.4 % of the music, precision/recall on cadence spans about 17/15 % (all patterns together, not sequences).
- **Untested:** whether a sequence helps to choose the key. No part of the program ever used it.

## Why it was kept

The present analysis cannot see a sequence, and the plan takes it up as a hint for a moving key (A9, step 5.5).

Already saved before: R05-17 to R05-20, R13-24, R17-26. New here: the code whole, and the answer about the catalogue.

## The code

`src/composing/analysis/progression/progressionrecognizer.cpp` lines 351-422 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    // ── §4.6 harmonic sequences (ALWAYS emitted — evidence never discarded) ──────
    // A sequence = a run of ≥2 non-overlapping recognitions of the SAME entry at a
    // constant nonzero transposition of the anchor root (the pattern repeated
    // transposed — a Monte/Fonte/descending-fifths chain). Detected over the ADMITTED
    // recognitions (a below-threshold recognition is not evidence). Declared shape;
    // a single recognition of an internally-sequential entry is NOT a repeat (report).
    {
        // Group admitted by entry, ordered by covered start; scan each group for runs.
        std::vector<const Admitted*> byEntry;
        byEntry.reserve(admitted.size());
        for (const Admitted& a : admitted) {
            byEntry.push_back(&a);
        }
        std::stable_sort(byEntry.begin(), byEntry.end(),
            [](const Admitted* x, const Admitted* y) {
                if (x->cand->entry != y->cand->entry) {
                    return x->cand->entry < y->cand->entry;  // group by entry (stable)
                }
                return x->cand->spanStart < y->cand->spanStart;  // then by covered start
            });

        std::size_t i = 0;
        while (i < byEntry.size()) {
            std::size_t j = i + 1;
            // Grow a same-entry, non-overlapping, constant-step run starting at i.
            int runStep = 0;
            std::size_t runEnd = i;  // last index in the current run
            double runPrior = byEntry[i]->prior;
            while (j < byEntry.size() && byEntry[j]->cand->entry == byEntry[runEnd]->cand->entry) {
                const VocabularyCandidate& prev = *byEntry[runEnd]->cand;
                const VocabularyCandidate& next = *byEntry[j]->cand;
                if (next.spanStart < prev.spanEnd) {
                    break;  // overlaps the previous member of the run — not successive
                }
                const int ap = anchorRootPc(progression, prev);
                const int an = anchorRootPc(progression, next);
                if (ap < 0 || an < 0) {
                    break;
                }
                const int step = pcMod12(an - ap);
                if (step == 0) {
                    break;  // no transposition — not a sequence
                }
                if (runEnd == i) {
                    runStep = step;  // the run's constant step is set by its first gap
                } else if (step != runStep) {
                    break;  // the step changed — the run ends here
                }
                runPrior = std::max(runPrior, byEntry[j]->prior);
                runEnd = j;
                ++j;
            }

            if (runEnd > i) {  // ≥2 recognitions with a constant nonzero step
                const VocabularyCandidate& first = *byEntry[i]->cand;
                const VocabularyCandidate& last = *byEntry[runEnd]->cand;
                HarmonicSequence hs;
                hs.name = first.entry->name;
                hs.transpositionStep = runStep;
                hs.startIndex = first.spanStart;
                hs.endIndex = last.spanEnd;
                hs.startTick = progression[static_cast<size_t>(first.spanStart)].startTick;
                hs.endTick = progression[static_cast<size_t>(last.spanEnd - 1)].endTick;
                hs.repetitions = static_cast<int>(runEnd - i) + 1;  // matched windows in the run (≥2)
                hs.priorStrength = runPrior;
                out.sequences.push_back(std::move(hs));
                i = runEnd + 1;
            } else {
                ++i;
            }
        }
    }
```

`src/composing/analysis/progression/progressionrecognizer.cpp` lines 180-272 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
/// One admitted recognition, paired with its §4.5 prior strength.
struct Admitted {
    const VocabularyCandidate* cand = nullptr;
    double prior = 0.0;
};

/// The anchor pitch class of a recognition — the root of its first covered chord.
/// The §4.6 transposition step is the difference of successive anchors.
int anchorRootPc(const CommittedProgression& progression, const VocabularyCandidate& c)
{
    if (c.spanStart < 0 || c.spanStart >= static_cast<int>(progression.size())) {
        return -1;
    }
    return progression[static_cast<size_t>(c.spanStart)].chord.rootPc;
}

} // namespace

ProgressionRecognitionOutput
recognizeProgressions(const CommittedProgression& progression,
                      const HarmonicVocabulary& vocabulary,
                      const IdiomWeights& seed,
                      IdiomSet idiomSubset,
                      const RecognitionParams& params)
{
    ProgressionRecognitionOutput out;
    out.weights = seed;
    if (progression.empty()) {
        return out;  // §3: nothing in, nothing out
    }

    // ── §4.5 phase 1: weight-free recognition over the committed progression ────
    // Reuse the Vocabulary's recognise (the one matcher). Build its span from each
    // position's recognise-query chord — the committed reading, or the caller's
    // top-ranked candidate at an abstained position.
    VocabularySpan span;
    span.reserve(progression.size());
    for (const CommittedChord& cc : progression) {
        span.push_back(cc.chord);
    }
    const std::vector<VocabularyCandidate> recognitions = vocabulary.recognise(span, idiomSubset);

    // ── §4.5 phase 2: estimate the mixture from the idiom-evidence histogram ────
    // Phase 2's input is phase-1 output ONLY (never phase-3's) — forward-only.
    IdiomEvidenceHistogram histogram{};
    for (const VocabularyCandidate& c : recognitions) {
        if (!c.entry) {
            continue;
        }
        for (std::size_t i = 0; i < kIdiomCount; ++i) {
            if ((c.entry->idioms & static_cast<IdiomSet>(1u << i)) != 0) {
                histogram[i] += c.matchScore;  // contribute the match score to every idiom in the set
            }
        }
    }
    out.weights = blendIdiomWeights(seed, histogram, params.blendRate);

    // ── §4.5 phase 3: weight, admit, and emit ──────────────────────────────────
    std::vector<Admitted> admitted;
    admitted.reserve(recognitions.size());
    for (const VocabularyCandidate& c : recognitions) {
        if (!c.entry) {
            continue;
        }
        const int spanStart = c.spanStart;
        const bool localMinor = progression[static_cast<size_t>(spanStart)].chord.localMinorMode;
        const bool modeContra = modeContradictsLocalKey(c.entry->mode, localMinor);
        const bool chordsOnly = c.entry->voiceLeadingDefined;  // D7
        const double prior = recognitionPriorStrength(c.matchScore, out.weights, c.entry->idioms,
                                                      modeContra, chordsOnly, params);
        if (prior <= params.admissionThreshold) {
            continue;  // §4.5 admission: STRICTLY above the floor; carry all that pass
        }
        admitted.push_back(Admitted{ &c, prior });
    }

    // ── §4.4 the annotation: one progression-schema-span per admitted recognition ─
    for (const Admitted& a : admitted) {
        const VocabularyCandidate& c = *a.cand;
        ProgressionSchemaSpan s;
        s.name = c.entry->name;
        s.idioms = c.entry->idioms;
        s.startIndex = c.spanStart;
        s.endIndex = c.spanEnd;
        s.startTick = progression[static_cast<size_t>(c.spanStart)].startTick;
        s.endTick = progression[static_cast<size_t>(c.spanEnd - 1)].endTick;
        s.matchScore = c.matchScore;
        s.priorStrength = a.prior;
        s.chordsOnly = c.entry->voiceLeadingDefined;  // D7 mark
        for (const SubstitutedMember& m : c.substitutedMembers) {
            SchemaSubstitution ss;
            ss.position = m.spanIndex;
            ss.substitution = m.substitution;
```

`src/composing/analysis/progression/progressionrecognizer.cpp` lines 28-119 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── §0 idiom indexing + the max-over-IdiomSet rule ─────────────────────────────

std::size_t idiomIndex(Idiom idiom)
{
    const uint8_t bit = static_cast<uint8_t>(idiom);
    for (std::size_t i = 0; i < kIdiomCount; ++i) {
        if (bit == (1u << i)) {
            return i;
        }
    }
    return kIdiomCount;  // not a single-bit Idiom value — skipped by callers
}

double maxWeightOverIdioms(const IdiomWeights& w, IdiomSet idioms)
{
    double best = 0.0;
    bool any = false;
    for (std::size_t i = 0; i < kIdiomCount; ++i) {
        if ((idioms & static_cast<IdiomSet>(1u << i)) != 0) {
            if (!any || w[i] > best) {
                best = w[i];
                any = true;
            }
        }
    }
    return any ? best : 0.0;  // §4.5: the MAX over the set, never the sum; empty set → 0
}

// ── §4.5 phase 2 — the discovered mixture ──────────────────────────────────────

namespace {

/// Normalise a five-vector to sum 1; a zero vector falls back to the equal seed.
IdiomWeights normaliseToUnit(const std::array<double, kIdiomCount>& v)
{
    double sum = 0.0;
    for (double x : v) {
        sum += x;
    }
    if (sum <= 0.0) {
        return kEqualSeed;
    }
    IdiomWeights out{};
    for (std::size_t i = 0; i < kIdiomCount; ++i) {
        out[i] = v[i] / sum;
    }
    return out;
}

} // namespace

IdiomWeights blendIdiomWeights(const IdiomWeights& seed,
                               const IdiomEvidenceHistogram& histogram,
                               double blendRate)
{
    const IdiomWeights seedNorm = normaliseToUnit(seed);

    double evidence = 0.0;  // E — the total idiom-evidence mass (raw, pre-normalisation)
    for (double x : histogram) {
        evidence += x;
    }
    if (evidence <= 0.0) {
        return seedNorm;  // §4.5: no recognised evidence ⇒ w = seed
    }

    // α = E / (E + blendRate): 0 at E = 0, → 1 as E → ∞ (the §4.5 direction). blendRate
    // is the declared-default rate; a non-positive rate degenerates to α = 1 (histogram).
    const double alpha = (blendRate > 0.0) ? evidence / (evidence + blendRate) : 1.0;
    const IdiomWeights histNorm = normaliseToUnit(histogram);

    IdiomWeights w{};
    for (std::size_t i = 0; i < kIdiomCount; ++i) {
        w[i] = (1.0 - alpha) * seedNorm[i] + alpha * histNorm[i];
    }
    return w;
}

// ── §4.5 phase 3 — the prior strength ──────────────────────────────────────────

double recognitionPriorStrength(double matchScore, const IdiomWeights& w, IdiomSet idioms,
                                bool modeContradicts, bool chordsOnly,
                                const RecognitionParams& params)
{
    double prior = matchScore * maxWeightOverIdioms(w, idioms);  // §4.5: match × MAX(w over IdiomSet)
    if (modeContradicts) {
        prior *= params.modeCueFactor;   // §4.5 mode cue (< 1, never 0)
    }
    if (chordsOnly) {
        prior *= params.chordsOnlyFactor;  // §4.5 D7 chords-only (< 1)
    }
    return prior;
}
```

`src/composing/analysis/progression/progressionrecognizer.h` lines 84-136 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── §0 the idiom weight vector — one weight per idiom (§4.5) ───────────────────
//
// A fixed-size vector over the ratified five idioms, indexed in the enum's own
// order: 0 = DiatonicFunctional, 1 = ChromaticFunctional, 2 = SeventhFunctional,
// 3 = TriadicModal, 4 = ChromaticColoristic. kIdiomCount mirrors the five Idiom
// bits; idiomIndex() maps an Idiom bit to its index.
inline constexpr std::size_t kIdiomCount = 5;
using IdiomWeights = std::array<double, kIdiomCount>;
/// The score's idiom-evidence histogram (§4.5 phase 2): match-score mass per idiom.
using IdiomEvidenceHistogram = std::array<double, kIdiomCount>;

/// The all-equal seed (§4.5): the mixture's starting value when NO preset is given.
/// Sums to 1 — a uniform prior over the five idioms.
inline constexpr IdiomWeights kEqualSeed = { 0.2, 0.2, 0.2, 0.2, 0.2 };

/// The index [0,4] of an Idiom bit in the weight vector (its bit position). Returns
/// kIdiomCount for a non-single-bit / unknown value (defensive; skipped by callers).
std::size_t idiomIndex(Idiom idiom);

/// max over an IdiomSet of the weight vector (§4.5: prior uses the MAX, never the
/// sum — an entry tagged with several idioms is not thereby advantaged). Returns 0
/// for the empty set.
double maxWeightOverIdioms(const IdiomWeights& w, IdiomSet idioms);

// ── The firewall constants (design §4.5/§4.6 — DECLARED DEFAULTS, NOT tuned) ────
struct RecognitionParams {
    /// §4.5 phase-2 blend rate. The mixture is `w = (1-α)·seed + α·histogram` with
    /// α = E / (E + blendRate), where E = the total idiom-evidence mass. E = 0 (no
    /// recognised evidence) ⇒ α = 0 ⇒ w = seed; E → ∞ (abundant evidence) ⇒ α → 1 ⇒
    /// the histogram dominates — the §4.5 direction. Declared default 1.0 (NOT
    /// tuned); the direction is fixed, the value precision-phase.
    double blendRate = 1.0;

    /// §4.5 admission threshold: a recognition is ADMITTED when its prior strength
    /// is STRICTLY ABOVE this floor. Declared default 0.0 (inert — admits any
    /// positive prior); the direction (a floor) is fixed, the value precision-phase.
    double admissionThreshold = 0.0;

    /// §4.5 mode-cue factor (< 1, never 0 — "modes mix"): the prior strength is
    /// multiplied by this when the entry's Mode tag contradicts the local key's mode
    /// at the recognised span. Declared default 0.5 (NOT tuned); the direction (< 1)
    /// is fixed by §4.5, the value precision-phase.
    double modeCueFactor = 0.5;

    /// §4.5 chords-only factor (< 1): the prior strength is multiplied by this for a
    /// voiceLeadingDefined entry (D7 — recognisable by its chord skeleton alone, so
    /// under-identified by its chords). Declared default 0.5 (NOT tuned); the
    /// direction (< 1) is fixed by §4.5, the value precision-phase.
    double chordsOnlyFactor = 0.5;
};

/// Global default recognition parameters.
inline constexpr RecognitionParams kDefaultRecognitionParams{};
```

`src/composing/analysis/progression/progressionrecognizer.h` lines 246-262 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── §4.6 output: harmonic sequences as evidence of the local key ──────────────

/// §4.6 one recognised HARMONIC SEQUENCE — the same progression repeated at
/// successive transpositions (a Monte/Fonte/descending-fifths chain). ALWAYS emitted
/// (evidence is never discarded — the no-information-loss principle). The §5.3
/// CONSUMPTION (role (i) corroboration / role (ii) the substitute confirming channel)
/// is Layer 5's and is gated on frame F-C — NOT wired here.
struct HarmonicSequence {
    std::string name;                         ///< the repeated progression entry's name
    int transpositionStep = 0;                ///< the constant nonzero semitone shift between repetitions [1,11]
    int startIndex = 0;                       ///< covered position range [startIndex, endIndex)
    int endIndex = 0;
    int startTick = 0;
    int endTick = 0;
    int repetitions = 0;                      ///< number of transposed repetitions (≥ 2 by construction)
    double priorStrength = 0.0;               ///< the max prior strength among the repeated recognitions
};
```

`src/composing/tests/progressionrecognizer_tests.cpp` lines 147-183 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
// ── §4.6 a Monte chain — the same ii–V repeated ascending by whole step ─────────

TEST(ProgressionRecognizer, EmitsHarmonicSequenceForMonteChain)
{
    HarmonicVocabulary vocab;
    // Three "Incomplete ii–V" units, keys ascending by whole step (C, D, E):
    //   ii–V in C (Dm7, G7) · in D (Em7, A7) · in E (F♯m7, B7).
    const uint32_t m7 = ext(Extension::MinorSeventh);
    CommittedProgression prog = {
        cc(D,  Min, C, false, m7, 0,    480),
        cc(G,  Maj, C, false, m7, 480,  960),
        cc(E,  Min, D, false, m7, 960,  1440),
        cc(A,  Maj, D, false, m7, 1440, 1920),
        cc(Fs, Min, E, false, m7, 1920, 2400),
        cc(B,  Maj, E, false, m7, 2400, 2880),
    };
    ProgressionRecognitionOutput out = recognizeProgressions(prog, vocab);

    // §4.6 ALWAYS emits: exactly one sequence, the ii–V repeated ×3 up a whole step.
    ASSERT_EQ(out.sequences.size(), 1u);
    const HarmonicSequence& hs = out.sequences[0];
    EXPECT_EQ(hs.name, kIncompleteIiV);
    EXPECT_EQ(hs.transpositionStep, 2);    // up a whole step
    EXPECT_EQ(hs.repetitions, 3);          // three matched windows
    EXPECT_EQ(hs.startIndex, 0);
    EXPECT_EQ(hs.endIndex, 6);
    EXPECT_GT(hs.priorStrength, 0.0);
}

TEST(ProgressionRecognizer, LoneRecognitionEmitsNoSequence)
{
    HarmonicVocabulary vocab;
    // A single ii–V–I — a recognition, but not a REPEATED (transposed) one.
    CommittedProgression prog = { cc(D, Min, C), cc(G, Maj, C), cc(C, Maj, C) };
    ProgressionRecognitionOutput out = recognizeProgressions(prog, vocab);
    EXPECT_TRUE(out.sequences.empty());    // §4.6: a lone recognition is not a sequence
}
```
