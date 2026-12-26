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

#include "sparsechordrefinement.h"

#include <cstddef>

#include "composing/analysis/chord/analysisutils.h"
#include "composing/analysis/key/keymodeanalyzer.h"

namespace mu::composing::analysis::region {

int diatonicDegreeForRootPc(int rootPc, int keyFifths, KeySigMode keyMode)
{
    const int tonicPc = (ionianTonicPcFromFifths(keyFifths)
                         + keyModeTonicOffset(keyMode)) % 12;
    const auto& scale = keyModeScaleIntervals(keyMode);
    for (size_t i = 0; i < scale.size(); ++i) {
        if ((tonicPc + scale[i]) % 12 == rootPc) {
            return static_cast<int>(i);
        }
    }
    return -1;
}

} // namespace mu::composing::analysis::region
