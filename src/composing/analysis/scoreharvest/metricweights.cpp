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

#include "metricweights.h"

#include "engraving/dom/measure.h"
#include "engraving/dom/score.h"
#include "engraving/dom/sig.h"
#include "engraving/types/fraction.h"

namespace mu::composing::analysis::scoreharvest {

double regionMetricWeightForBeatType(mu::engraving::BeatType bt)
{
    using mu::engraving::BeatType;
    switch (bt) {
    case BeatType::DOWNBEAT:            return 1.0;
    case BeatType::SIMPLE_STRESSED:
    case BeatType::COMPOUND_STRESSED:   return 0.85;
    case BeatType::SIMPLE_UNSTRESSED:
    case BeatType::COMPOUND_UNSTRESSED: return 0.75;
    default:                            return 0.5;
    }
}

mu::engraving::BeatType beatTypeForOnsetTick(const mu::engraving::Score* sc, int onsetTick)
{
    using namespace mu::engraving;
    if (!sc) {
        return BeatType::SUBBEAT;
    }
    const Measure* m = sc->tick2measure(Fraction::fromTicks(onsetTick));
    if (!m) {
        return BeatType::SUBBEAT;
    }
    const int num = m->timesig().numerator();
    const int den = m->timesig().denominator();
    if (num <= 0 || den <= 0) {
        return BeatType::SUBBEAT;
    }
    const int rtick = onsetTick - m->tick().ticks();
    return TimeSigFrac(num, den).rtick2beatType(rtick);
}

double regionMetricWeightForOnsetTick(const mu::engraving::Score* sc, int onsetTick)
{
    return regionMetricWeightForBeatType(beatTypeForOnsetTick(sc, onsetTick));
}

} // namespace mu::composing::analysis::scoreharvest
