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

#include "composing/analysis/section/keyareagrouping.h"

namespace mu::composing::analysis {

void groupKeyAreas(std::vector<mu::composing::analysis::AnalyzedRegion>& regions,
                   std::vector<mu::composing::analysis::KeyArea>& keyAreas)
{
    using namespace mu::composing::analysis;

    keyAreas.clear();

    // A new KeyArea opens at the first region, then only when:
    //   (a) the region's (keyFifths, mode) differs from the enclosing area, AND
    //   (b) the region is assertively exposed.
    // (b) reads the STORED per-region hasAssertiveExposure boolean rather than re-thresholding the
    // confidence field — ONE thresholding site per gate (#6). On the legacy arm this is byte-identical
    // (hasAssertiveExposure == normalizedConfidence >= 0.8); on the record arm the boolean is
    // gap >= the P1 assertive constant, and the confidence field carries a nats gap that must NOT be
    // compared to 0.8.
    //
    // Regions that disagree with the enclosing area but are not assertively exposed are silently
    // grouped into the enclosing area (keyAreaId unchanged). Their own keyModeResult is preserved
    // verbatim — status-bar display remains accurate; only the keyAreaId annotation grouping is
    // affected.
    for (size_t i = 0; i < regions.size(); ++i) {
        const AnalyzedRegion& region = regions[i];
        const int regionFifths = region.keyModeResult.keySignatureFifths;
        const KeySigMode regionMode = region.keyModeResult.mode;
        const double regionConfidence = region.keyModeResult.normalizedConfidence;

        const bool diverges = !keyAreas.empty()
            && (keyAreas.back().keyFifths != regionFifths
                || keyAreas.back().mode != regionMode);

        if (keyAreas.empty()
            || (diverges && region.hasAssertiveExposure)) {
            KeyArea area;
            area.startTick  = region.startTick;
            area.endTick    = region.endTick;
            area.keyFifths  = regionFifths;
            area.mode       = regionMode;
            area.confidence = regionConfidence;
            keyAreas.push_back(area);
        } else {
            KeyArea& back = keyAreas.back();
            back.endTick = region.endTick;
            if (regionConfidence > back.confidence) {
                back.confidence = regionConfidence;
            }
        }
        regions[i].keyAreaId = static_cast<int>(keyAreas.size()) - 1;
    }
}

} // namespace mu::composing::analysis
