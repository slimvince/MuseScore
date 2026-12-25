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

#include <vector>

#include "composing/analyzed_section.h"

namespace mu::composing::analysis {

// ── Key-area grouping (shared by the legacy and record arms) ──────────────────
//
// Confidence-gated key-area grouping (docs/unified_analysis_pipeline.md:149-163). Fills `keyAreas`
// from `regions` and stamps each region's `keyAreaId`. A new KeyArea opens at the first region and
// then ONLY when the region's (keyFifths, mode) differs from the enclosing area AND the region is
// assertively exposed — reading the STORED per-region `hasAssertiveExposure` boolean (set once, per
// arm, by the section layer: legacy `hasAssertiveKeyConfidence` == normalizedConfidence >= 0.8;
// record path `gap >= the P1 assertive constant`) rather than re-thresholding the confidence field,
// so the gate has ONE thresholding site (#6 — the confidence-axis analogue of the OI-173 lesson).
// Regions that disagree but are not assertively exposed group into the enclosing area (keyAreaId
// unchanged); their own keyModeResult is preserved verbatim. `KeyArea::confidence` is seeded from the
// max `normalizedConfidence` over the collapsed regions — a [0,1] confidence on the legacy arm, the
// raw §3.3 key-axis gap (nats) on the record arm (no production consumer reads it as a probability).
// SHARED by analyzeSection (legacy) and analyzeSectionFromRecord (record); byte-identical on the
// legacy arm by construction (same code, same inputs).
void groupKeyAreas(std::vector<mu::composing::analysis::AnalyzedRegion>& regions,
                   std::vector<mu::composing::analysis::KeyArea>& keyAreas);

} // namespace mu::composing::analysis
