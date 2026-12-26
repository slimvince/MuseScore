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

#include "../chord/chordanalyzer.h"
#include "../key/keymodeanalyzer.h"

namespace mu::composing::analysis {

/// The chord's neighborhood as a downstream-facing value (AnalyzedRegion, NoteHarmonicContext). The
/// notation record states none of it, so every field stands at its default.
struct ChordTemporalExtensions {
    int previousRootPc = -1;
    int previousBassPc = -1;
    ChordQuality previousQuality = ChordQuality::Unknown;
    bool bassIsStepwiseFromPrevious = false;
    bool bassIsStepwiseToNext = false;
    int nextRootPc = -1;                           ///< Root PC of next region; -1 = unknown.
    int consecutiveBassStepwiseCount = 0;          ///< Consecutive stepwise bass moves ending here.
    std::array<int, 3> recentRootPcs = {-1,-1,-1}; ///< Root PCs of 3 most recent regions.
    double regionMetricWeight = 1.0;               ///< Metric weight [0,1]; 1 = downbeat.
};

/// A contiguous time region in which the harmonic content (root + quality)
/// remains constant: the span, chord and key that region intonation (notationtuningbridge.cpp) reads.
///
/// Tick values are stored as raw integers (use Fraction::ticks() /
/// Fraction::fromTicks() to convert) so that this header stays free of the
/// engraving Fraction include — preserving composing_analysis's independence
/// from the engraving module.
struct HarmonicRegion {
    int startTick = 0;                              ///< First tick of this region (raw tick integer)
    int endTick = 0;                                ///< First tick of the next region (exclusive)
    ChordAnalysisResult chordResult;                ///< Root, quality, extensions, degree
    KeyModeAnalysisResult keyModeResult;            ///< Key and mode context for this region
};

} // namespace mu::composing::analysis
