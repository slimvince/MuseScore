/*
 * SPDX-License-Identifier: GPL-3.0-only
 * MuseScore-Studio-CLA-applies
 *
 * MuseScore Studio
 * Music Composition & Notation
 *
 * Copyright (C) 2026 MuseScore Limited
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License version 3 as
 * published by the Free Software Foundation.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program.  If not, see <https://www.gnu.org/licenses/>.
 */
#pragma once

#include <array>
#include <cstddef>

#include "../types/analysistypes.h"

namespace mu::composing::analysis {

/// Total number of KeySigMode values.
inline constexpr size_t KEY_MODE_COUNT = 21;

/// Index of a KeySigMode value in the mode table (same as its enum ordinal).
inline constexpr size_t keyModeIndex(KeySigMode m) { return static_cast<size_t>(m); }

/// Convert a mode table index back to a KeySigMode enum value.
inline constexpr KeySigMode keyModeFromIndex(size_t idx) { return static_cast<KeySigMode>(idx); }

/// Returns true for modes with a major third (interval 4 from tonic).
///
/// Diatonic: Ionian, Lydian, Mixolydian.
/// Melodic minor: LydianAugmented, LydianDominant, MixolydianB6.
/// Harmonic minor: IonianSharp5, PhrygianDominant, LydianSharp2.
inline constexpr bool keyModeIsMajor(KeySigMode m) {
    switch (m) {
    case KeySigMode::Ionian:
    case KeySigMode::Lydian:
    case KeySigMode::Mixolydian:
    case KeySigMode::LydianAugmented:
    case KeySigMode::LydianDominant:
    case KeySigMode::MixolydianB6:
    case KeySigMode::IonianSharp5:
    case KeySigMode::PhrygianDominant:
    case KeySigMode::LydianSharp2:
        return true;
    default:
        return false;
    }
}

/// Semitone offset of this mode's tonic from the Ionian tonic of the associated
/// key signature.  For diatonic modes: the standard church-mode offsets.
/// For non-diatonic modes: the offset of the mode's tonic from the Ionian tonic
/// of the parent key (e.g. MelodicMinor shares Dorian's offset = 2).
inline constexpr int keyModeTonicOffset(KeySigMode m) {
    constexpr int offsets[] = {
        // Diatonic (0–6)
        0, 2, 4, 5, 7, 9, 11,
        // Melodic minor family (7–13) — parent key = Bb major for C root
        2,   ///< MelodicMinor   ~ Dorian
        4,   ///< DorianB2       ~ Phrygian
        5,   ///< LydianAugmented ~ Lydian
        7,   ///< LydianDominant  ~ Mixolydian
        9,   ///< MixolydianB6   ~ Aeolian
        11,  ///< AeolianB5      ~ Locrian
        1,   ///< Altered        ~ mode-7 of melodic minor (1 above Ionian)
        // Harmonic minor family (14–20) — parent key = C major for A root
        9,   ///< HarmonicMinor  ~ Aeolian
        11,  ///< LocrianSharp6  ~ Locrian
        0,   ///< IonianSharp5   ~ Ionian
        2,   ///< DorianSharp4   ~ Dorian
        4,   ///< PhrygianDominant ~ Phrygian
        5,   ///< LydianSharp2   ~ Lydian
        8,   ///< AlteredDomBB7  ~ aug5 above Ionian (unique — no diatonic equivalent)
    };
    return offsets[static_cast<size_t>(m)];
}

/// Result of a key/mode analysis: the most likely key and mode with a confidence score.
struct KeyModeAnalysisResult {
    int keySignatureFifths = 0;          ///< Resolved key signature (-7..+7, Ionian convention)
    KeySigMode mode = KeySigMode::Ionian;      ///< Detected mode
    int tonicPc = 0;                     ///< Pitch class of the mode's tonic (0=C, 2=D, etc.)
    double score = 0.0;                  ///< Raw confidence score; higher is better
    double normalizedConfidence = 0.0;   ///< the key axis's content-score gap in nats, NOT a [0,1] value (sectionrecordadapter.h)

    /// Convenience: true when mode has a major third (Ionian, Lydian, Mixolydian).
    bool isMajor() const { return keyModeIsMajor(mode); }
};

/// Scale degrees (semitone offsets from tonic) for every mode defined
/// by KeySigMode. Indexed by keyModeIndex(mode). Size is always 7 even
/// for modes whose scale has fewer distinct pitch classes — the table
/// expresses the canonical diatonic mapping used for Roman-numeral
/// degree lookup.
const std::array<int, 7>& keyModeScaleIntervals(KeySigMode mode);

/// Human-readable tonic name for a (key-signature, mode) pair.
/// E.g. keyModeTonicName(0, KeySigMode::Ionian) → "C",
///      keyModeTonicName(0, KeySigMode::Dorian) → "D",
///      keyModeTonicName(-3, KeySigMode::Aeolian) → "C".
const char* keyModeTonicName(int fifths, KeySigMode mode);

/// Human-readable mode suffix for display.
/// E.g. KeySigMode::Ionian → "major", KeySigMode::Dorian → "Dorian".
const char* keyModeSuffix(KeySigMode mode);

} // namespace mu::composing::analysis
