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

// ── Shared bridge helpers — INTERNAL, do not include outside notation/internal ──
//
// Functions shared by the notation bridges: the chord-symbol spelling of a score, the diatonic degree of a
// root, and the tones of a region. Defined in notationcomposingbridgehelpers.cpp.

#include <set>
#include <vector>

#include "composing/analysis/chord/chordanalyzer.h"

namespace mu::engraving {
class Score;
}

namespace mu::notation::internal {

/// Map the score's chord symbol spelling preference (Sid::chordSymbolSpelling) to
/// ChordSymbolFormatter::NoteSpelling.  Returns Standard for a null score or for
/// spelling types not yet supported in chord symbol output (Solfeggio, French).
mu::composing::analysis::ChordSymbolFormatter::NoteSpelling scoreNoteSpelling(
    const mu::engraving::Score* score);

/// Collect and accumulate pitch evidence for the harmonic region [startTick, endTick).
///
/// Walks all ChordRest segments in the region across eligible staves.  For each
/// note event, computes a base weight = (durationInRegion / regionDuration) × beatWeight.
/// Aggregates evidence by pitch class, then applies:
///   Pass 2 — repetition boost: weight × (1 + 0.3 × (distinctMetricPositions − 1))
///   Pass 3 — cross-voice boost: weight × 1.5 when simultaneousVoiceCount > 1
///   Pass 4 — discounted sustain-pedal tails after written note-off
/// Weights are normalised to sum to 1.0 before return.
///
/// Returns one ChordAnalysisTone per distinct pitch class, with all §4.1c fields
/// populated.  Returns empty vector when the region contains no audible notes.
/// `parentStartTick`: tick used for the per-tone `onsetAtRegionStart` flag.
///   - For un-split (parent-scope) calls, pass -1 to default to startTick.
///   - For Pass 2 / Pass 2b sub-region calls, pass the parent region's
///     startTick so onset flags remain meaningful at full-region scope
///     (Iter 93). Tones attacking mid-parent no longer look like beat-onset
///     bass candidates within the sub-region's narrow window.
/// `excludeLookAheadOnDenseStart`: when true and ≥3 distinct pitch classes are
///   already sounding at the region start tick, notes whose onset is strictly
///   after startTick are excluded from chord inference.  This was the batch
///   pipeline's legacy behavior; the bridge always leaves this false (default).
///   Set to false for both paths unless A/B comparison shows benefit.
std::vector<mu::composing::analysis::ChordAnalysisTone>
collectRegionTones(const mu::engraving::Score* sc,
                   int startTick,
                   int endTick,
                   const std::set<size_t>& excludeStaves,
                   int parentStartTick = -1,
                   bool excludeLookAheadOnDenseStart = false);

/// Returns the diatonic scale degree [0..6] of rootPc in (keyFifths, keyMode),
/// or -1 if rootPc is not in the scale.
int diatonicDegreeForRootPc(int rootPc, int keyFifths,
                            mu::composing::analysis::KeySigMode keyMode);

} // namespace mu::notation::internal
