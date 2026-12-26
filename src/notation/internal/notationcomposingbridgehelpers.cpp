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

// ── Shared bridge helpers ────────────────────────────────────────────────────
//
// The notation-side functions the bridges share: scoreNoteSpelling, and thin pass-throughs to the composing
// module (diatonicDegreeForRootPc, collectRegionTones).

#include "notationcomposingbridgehelpers.h"

#include "engraving/dom/masterscore.h"

#include "composing/analysis/engravingbridge/regiontonecollector.h"
#include "composing/analysis/region/sparsechordrefinement.h"

namespace ebr = mu::composing::analysis::engravingbridge;
namespace cra = mu::composing::analysis::region;

namespace mu::notation::internal {

mu::composing::analysis::ChordSymbolFormatter::NoteSpelling scoreNoteSpelling(
    const mu::engraving::Score* score)
{
    using mu::engraving::NoteSpellingType;
    using mu::engraving::Sid;
    namespace CSF = mu::composing::analysis::ChordSymbolFormatter;

    if (!score) {
        return CSF::NoteSpelling::Standard;
    }
    const auto mStyle = score->style().styleV(Sid::chordSymbolSpelling).value<NoteSpellingType>();
    switch (mStyle) {
    case NoteSpellingType::GERMAN:      return CSF::NoteSpelling::German;
    case NoteSpellingType::GERMAN_PURE: return CSF::NoteSpelling::GermanPure;
    default:                            return CSF::NoteSpelling::Standard;
    }
}

int diatonicDegreeForRootPc(int rootPc, int keyFifths, mu::composing::analysis::KeySigMode keyMode)
{
    return cra::diatonicDegreeForRootPc(rootPc, keyFifths, keyMode);
}

std::vector<mu::composing::analysis::ChordAnalysisTone>
collectRegionTones(const mu::engraving::Score* sc,
                   int startTickInt,
                   int endTickInt,
                   const std::set<size_t>& excludeStaves,
                   int parentStartTickInt,
                   bool excludeLookAheadOnDenseStart)
{
    return ebr::collectRegionTones(sc, startTickInt, endTickInt, excludeStaves,
                                   parentStartTickInt, excludeLookAheadOnDenseStart);
}

} // namespace mu::notation::internal
