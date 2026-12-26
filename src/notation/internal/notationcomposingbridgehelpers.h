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
// Functions shared by the notation bridges: the chord-symbol spelling of a score and the diatonic degree of a
// root. Defined in notationcomposingbridgehelpers.cpp.

#include "composing/analysis/chord/chordanalyzer.h"
#include "composing/analysis/chord/chordsymbolformatter.h"

namespace mu::engraving {
class Score;
}

namespace mu::notation::internal {

/// Map the score's chord symbol spelling preference (Sid::chordSymbolSpelling) to
/// ChordSymbolFormatter::NoteSpelling.  Returns Standard for a null score or for
/// spelling types not yet supported in chord symbol output (Solfeggio, French).
mu::composing::analysis::ChordSymbolFormatter::NoteSpelling scoreNoteSpelling(
    const mu::engraving::Score* score);

/// Returns the diatonic scale degree [0..6] of rootPc in (keyFifths, keyMode),
/// or -1 if rootPc is not in the scale.
int diatonicDegreeForRootPc(int rootPc, int keyFifths,
                            mu::composing::analysis::KeySigMode keyMode);

} // namespace mu::notation::internal
