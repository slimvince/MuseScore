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

#include "regiontonecollector.h"

#include <algorithm>
#include <limits>

namespace shv = mu::composing::analysis::scoreharvest;

namespace mu::composing::analysis::engravingbridge {

std::vector<PedalTail> pedalTails(const std::vector<WeighedNote>& notes, const PedalWindowsByStaff& pedals,
                                  int startTick, int endTick)
{
    std::vector<PedalTail> tails;
    if (pedals.empty() || endTick <= startTick) {
        return tails;
    }
    const auto first = std::lower_bound(notes.begin(), notes.end(), startTick - kPedalTailLookBackTicks,
                                        [](const WeighedNote& n, int tick) { return n.onset < tick; });
    for (auto n = first; n != notes.end() && n->onset < endTick; ++n) {
        const auto staffPedals = pedals.find(static_cast<std::size_t>(n->staff));
        if (n->release >= endTick || staffPedals == pedals.end() || !countsAsSounding(*n)) {
            continue;
        }
        int pedalRelease = std::numeric_limits<int>::max();
        for (const shv::PedalWindow& window : staffPedals->second) {
            if (window.startTick >= n->release) {
                break;
            }
            if (window.endTick > n->release && window.endTick > startTick) {
                pedalRelease = std::min(pedalRelease, window.endTick);
            }
        }
        if (pedalRelease == std::numeric_limits<int>::max()) {
            continue;
        }
        const int duration = std::min(pedalRelease, endTick) - std::max(n->release, startTick);
        if (duration <= 0) {
            continue;
        }
        tails.push_back({ n->pitch, n->tpc, duration,
                          (static_cast<double>(duration) / (endTick - startTick))
                          * n->attackWeight
                          * kPedalTailWeight });
    }
    return tails;
}

} // namespace mu::composing::analysis::engravingbridge
