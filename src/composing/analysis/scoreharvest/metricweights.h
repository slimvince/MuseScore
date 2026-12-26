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

// ── scoreharvest/metricweights ───────────────────────────────────────────────
//
// The metric weight of a beat and of an onset, and the span of a sustain pedal.

#include "engraving/dom/sig.h"      // for mu::engraving::BeatType

namespace mu::engraving {
class Score;
}

namespace mu::composing::analysis::scoreharvest {

/// Normalised metric weight [0,1] for a beat type:
///   1.0 = downbeat, 0.85 = stressed, 0.75 = unstressed, 0.5 = subbeat.
double regionMetricWeightForBeatType(mu::engraving::BeatType bt);

/// BeatType at an absolute onset tick, via an INDEXED measure lookup
/// (Score::tick2measure) + the onset's rtick — no segment walk. Falls back to
/// SUBBEAT for null score / no measure / invalid time signature.
mu::engraving::BeatType beatTypeForOnsetTick(const mu::engraving::Score* sc, int onsetTick);

/// Normalised metric weight [0.5,1.0] at an absolute onset tick (indexed) —
/// regionMetricWeightForBeatType(beatTypeForOnsetTick(sc, onsetTick)).
double regionMetricWeightForOnsetTick(const mu::engraving::Score* sc, int onsetTick);

// ── Pedal span ───────────────────────────────────────────────────────────────

/// A sustain-pedal span on a single staff, expressed as absolute tick range.
struct PedalWindow {
    int startTick = 0;
    int endTick   = 0;
};

} // namespace mu::composing::analysis::scoreharvest
