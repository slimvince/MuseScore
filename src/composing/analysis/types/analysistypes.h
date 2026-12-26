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

// ── composing/analysis/types — the cross-layer value-types LEAF ──────────────
//
// A dependency-free LEAF header (no chord/, no key/, no engraving): the value types that cross
// the L1.5 / L3 / L4 boundaries — ChordQuality, ChordAnalysisTone, KeySigMode — so the
// engravingbridge (L1.5) and key (L3) headers compile WITHOUT including the chord (L4) headers.

namespace mu::composing::analysis {

// ── Settings default ─────────────────────────────────────────────────────────

/// The default of the settings key onsetBoundaryThreshold (ComposingConfiguration::init()).
inline constexpr double kDefaultOnsetBoundaryThreshold = 0.25;

// ── Chord quality ────────────────────────────────────────────────────────────

enum class ChordQuality {
    Unknown,
    Major,
    Minor,
    Diminished,
    Augmented,
    HalfDiminished,
    Suspended2,
    Suspended4,
    Power
};

// ── ChordAnalysisTone ────────────────────────────────────────────────────────

struct ChordAnalysisTone {
    int pitch = 0;      // MIDI playback pitch (ppitch — honours ottavas and transpositions)
    int tpc = -1;       // MuseScore TPC (0–34, circle-of-fifths spelling). -1 = not provided.
    double weight = 1;  // Relative evidence weight (duration × metric weight, normalised to [0,1])
    bool isBass = false;

    // ── Regional accumulation fields (§4.1c) ───────────────────────────────
    // Populated by recordTones() (section/sectionrecordadapter.h).

    /// Total duration of this pitch class within the harmonic region, in ticks.
    /// Summed across all voices and all note events that fall within [startTick, endTick).
    int durationInRegion = 0;

    /// Number of distinct metric positions (beat onsets) within the region at
    /// which this pitch class appears in at least one voice.
    int distinctMetricPositions = 0;

    /// Maximum number of voices in which this pitch class sounds simultaneously
    /// at any single tick within the region.
    int simultaneousVoiceCount = 0;

    /// True when this tone has at least one attack at the region's startTick.
    bool onsetAtRegionStart = false;
};

// ── KeySigMode ───────────────────────────────────────────────────────────────

/// The mode of a key: 21 modes (7 diatonic + 7 melodic minor + 7 harmonic minor).
///
/// Enum ordinal == index into the MODES interval table in keymodeanalyzer.cpp.
/// Diatonic modes (0–6) come first so existing code casting to/from size_t is unaffected.
enum class KeySigMode {
    // ── Diatonic modes ────────────────────────────────────────────────────
    Ionian,       ///< Major (0 2 4 5 7 9 11)
    Dorian,       ///<       (0 2 3 5 7 9 10)
    Phrygian,     ///<       (0 1 3 5 7 8 10)
    Lydian,       ///<       (0 2 4 6 7 9 11)
    Mixolydian,   ///<       (0 2 4 5 7 9 10)
    Aeolian,      ///< Natural minor (0 2 3 5 7 8 10)
    Locrian,      ///<       (0 1 3 5 6 8 10)

    // ── Melodic minor family ──────────────────────────────────────────────
    MelodicMinor,     ///< Ascending melodic minor / jazz minor (0 2 3 5 7 9 11)
    DorianB2,         ///< Phrygian #6 (0 1 3 5 7 9 10)
    LydianAugmented,  ///< Lydian #5 (0 2 4 6 8 9 11)
    LydianDominant,   ///< Lydian b7 (0 2 4 6 7 9 10)
    MixolydianB6,     ///< Mixolydian b6 (0 2 4 5 7 8 10)
    AeolianB5,        ///< Locrian #2 (0 2 3 5 6 8 10)
    Altered,          ///< Altered / Super Locrian (0 1 3 4 6 8 10)

    // ── Harmonic minor family ─────────────────────────────────────────────
    HarmonicMinor,     ///< Natural minor #7 (0 2 3 5 7 8 11)
    LocrianSharp6,     ///< Locrian #6 (0 1 3 5 6 9 10)
    IonianSharp5,      ///< Major #5 (0 2 4 5 8 9 11)
    DorianSharp4,      ///< Dorian #4 (0 2 3 6 7 9 10)
    PhrygianDominant,  ///< Phrygian #3 / harmonic dominant (0 1 4 5 7 8 10)
    LydianSharp2,      ///< Lydian #2 (0 3 4 6 7 9 11)
    AlteredDomBB7,     ///< Harmonic minor mode 7 (0 1 3 4 6 8 9)
};

} // namespace mu::composing::analysis
