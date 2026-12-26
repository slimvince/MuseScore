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

#include <string>

#include "chordanalyzer.h"   // ChordAnalysisResult

namespace mu::composing::analysis {

/// Formatting utilities to generate display strings from analysis results.
/// Kept apart from the result types so the analysis layer remains display-agnostic.
namespace ChordSymbolFormatter {

/// Note spelling convention for chord symbol root and bass names.
/// Mirrors NoteSpellingType in src/engraving/types/types.h.
/// The bridge reads Sid::chordSymbolSpelling from the score style and maps it here.
/// German mapping mirrors tpc2name() GERMAN case (pitchspelling.cpp:343-356):
///   B natural → "H", Bb → "B". All other note names unchanged.
/// Solfeggio and French map to Standard (not yet supported in chord symbol output).
enum class NoteSpelling {
    Standard,    ///< English: B natural = "B", Bb = "Bb"
    German,      ///< H = B natural, B = Bb  (mirrors NoteSpellingType::GERMAN)
    GermanPure,  ///< Same B/H rules as German for chord symbols  (mirrors NoteSpellingType::GERMAN_PURE)
};

/// Display options for chord symbol and Roman numeral formatting.
/// The abstract analysis layer has no knowledge of display conventions (locale,
/// notation style, etc.).
struct Options {
    /// Note spelling convention for root/bass names.
    NoteSpelling spelling = NoteSpelling::Standard;
};

/// Global default formatting options.
inline constexpr Options kDefaultOptions{};

/// Format root, quality, and bass into a chord symbol (e.g. "C7/E", "Fm").
/// Uses flat names for negative keySignatureFifths, sharp names otherwise.
std::string formatSymbol(const ChordAnalysisResult& result, int keySignatureFifths,
                         const Options& opts = kDefaultOptions);

/// Format diatonic degree and quality into roman numeral notation (e.g. "V7", "iiø7").
/// Returns an empty string when result.function.degree < 0 (non-diatonic chord).
std::string formatRomanNumeral(const ChordAnalysisResult& result);

// Nashville Number System formatter and helpers
std::string formatNashvilleNumber(const ChordAnalysisResult& result, int keySignatureFifths);

} // namespace ChordSymbolFormatter

} // namespace mu::composing::analysis
