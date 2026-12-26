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

#include "keymodeanalyzer.h"

#include <array>

namespace mu::composing::analysis {
namespace {

// ── Mode table ──────────────────────────────────────────────────────────────

struct ModeDef {
    const char* name;
    std::array<int, 7> intervals;  ///< Semitones from tonic for each scale degree
};

/// Full 21-mode table.  Index must match KeySigMode enum ordinal.
constexpr std::array<ModeDef, 21> MODES = {{
    // Diatonic (0–6)
    { "Ionian",              { 0, 2, 4, 5, 7, 9, 11 } },
    { "Dorian",              { 0, 2, 3, 5, 7, 9, 10 } },
    { "Phrygian",            { 0, 1, 3, 5, 7, 8, 10 } },
    { "Lydian",              { 0, 2, 4, 6, 7, 9, 11 } },
    { "Mixolydian",          { 0, 2, 4, 5, 7, 9, 10 } },
    { "Aeolian",             { 0, 2, 3, 5, 7, 8, 10 } },
    { "Locrian",             { 0, 1, 3, 5, 6, 8, 10 } },
    // Melodic minor family (7–13)
    { "Melodic Minor",       { 0, 2, 3, 5, 7, 9, 11 } },
    { "Dorian b2",           { 0, 1, 3, 5, 7, 9, 10 } },
    { "Lydian Augmented",    { 0, 2, 4, 6, 8, 9, 11 } },
    { "Lydian Dominant",     { 0, 2, 4, 6, 7, 9, 10 } },
    { "Mixolydian b6",       { 0, 2, 4, 5, 7, 8, 10 } },
    { "Aeolian b5",          { 0, 2, 3, 5, 6, 8, 10 } },
    { "Altered",             { 0, 1, 3, 4, 6, 8, 10 } },
    // Harmonic minor family (14–20)
    { "Harmonic Minor",      { 0, 2, 3, 5, 7, 8, 11 } },
    { "Locrian #6",          { 0, 1, 3, 5, 6, 9, 10 } },
    { "Ionian #5",           { 0, 2, 4, 5, 8, 9, 11 } },
    { "Dorian #4",           { 0, 2, 3, 6, 7, 9, 10 } },
    { "Phrygian Dominant",   { 0, 1, 4, 5, 7, 8, 10 } },
    { "Lydian #2",           { 0, 3, 4, 6, 7, 9, 11 } },
    { "Altered Dom bb7",     { 0, 1, 3, 4, 6, 8,  9 } },
}};

} // namespace

// ── Scale interval accessor ──────────────────────────────────────────────────

const std::array<int, 7>& keyModeScaleIntervals(KeySigMode mode)
{
    const size_t modeIdx = keyModeIndex(mode);
    return MODES[modeIdx < MODES.size() ? modeIdx : 0].intervals;
}

} // namespace mu::composing::analysis
