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

// ── composing/analysis/region/sparsechordrefinement ──────────────────────────

#include "composing/analysis/types/analysistypes.h"

namespace mu::composing::analysis::region {

/// Returns the diatonic scale degree [0..6] of @p rootPc under (keyFifths, keyMode),
/// or -1 if rootPc is not in the scale.
int diatonicDegreeForRootPc(int rootPc, int keyFifths, KeySigMode keyMode);

} // namespace mu::composing::analysis::region
