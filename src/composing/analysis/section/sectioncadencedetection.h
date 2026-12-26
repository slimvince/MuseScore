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

// ── composing/analysis/section/sectioncadencedetection ───────────────────────
//
// The interim cadence and pivot-chord detectors: pure functions over a section's regions.

#include <cstddef>
#include <string>
#include <vector>

#include "composing/analyzed_section.h"

namespace mu::composing::analysis {

/// Maximum number of lookahead regions (past the selection boundary) examined
/// when trying to confirm that a candidate pivot chord's new key is stable.
inline constexpr int kMaxPivotLookaheadRegions = 8;

/// A cadence label ("PAC", "PC", "DC", "HC") at a score tick.
struct CadenceMarker {
    int tick;
    std::string label;
};

/// A pivot chord label ("vi → ii" etc.) at a score tick.
struct PivotLabel {
    int tick;
    std::string label;
};

/// Detect cadence markers from an ordered sequence of analyzed regions.
///
/// @param regions        All regions, including any read-only lookahead regions
///                       past the selection boundary.
/// @param selectionCount First N elements of regions[] are inside the user's
///                       selection; elements at index N and above are lookahead.
///
/// PAC/PC/DC labels are placed at the resolution chord's tick. When the
/// resolution chord is in the lookahead (outside the selection), the label is
/// placed at the preparatory chord (last in-selection region) instead, so that
/// every returned tick falls inside the selection.
///
/// HC is emitted when the last in-selection region is a dominant (degree 4).
std::vector<CadenceMarker> detectCadences(
    const std::vector<mu::composing::analysis::AnalyzedRegion>& regions,
    size_t selectionCount);

/// Detect pivot chord labels from an ordered sequence of analyzed regions.
///
/// The pivot is the most recent in-selection chord that is diatonic to the
/// outgoing key AND whose root also belongs to the incoming key's scale.
/// Its label has the form "vi → ii" (outgoing Roman → incoming Roman).
///
/// @param regions        All regions including lookahead.
/// @param selectionCount Index of first lookahead region (0 = no in-selection
///                       regions; equal to regions.size() = no lookahead).
///
/// If the incoming key cannot be confirmed by an assertive region within
/// kMaxPivotLookaheadRegions past the boundary, the pivot label is suppressed
/// to avoid false positives.
std::vector<PivotLabel> detectPivotChords(
    const std::vector<mu::composing::analysis::AnalyzedRegion>& regions,
    size_t selectionCount);

} // namespace mu::composing::analysis
