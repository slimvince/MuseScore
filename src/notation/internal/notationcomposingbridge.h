/*
 * SPDX-License-Identifier: GPL-3.0-only
 * MuseScore-Studio-CLA-applies
 *
 * MuseScore Studio
 * Music Composition & Notation
 *
 * Copyright (C) 2021 MuseScore Limited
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

// ── Notation ↔ Composing analysis bridge — public declarations ───────────────
//
// All bridge functions live in the mu::notation namespace.  Their
// implementations are in notation/internal/notationcomposingbridge.cpp,
// the only file where both engraving model types and composing analysis
// types are available together.
//
// Callers outside the notation module should include this header rather
// than calling composing functions directly.

#include <set>
#include <string>
#include <vector>

#include "composing/analysis/chord/chordanalyzer.h"   // ChordAnalysisResult, KeyMode, ChordAnalysisTone
#include "composing/analysis/region/harmonicrhythm.h"  // ChordTemporalExtensions

namespace mu::engraving {
class Note;
class Rest;
class Score;
class Segment;
class Fraction;
}

namespace mu::composing::analysis::joint {
struct NotationRecord;
}

namespace mu::notation {

struct NoteHarmonicContext {
    std::vector<mu::composing::analysis::ChordAnalysisResult> chordResults;
    int keyFifths = 0;
    mu::composing::analysis::KeySigMode keyMode = mu::composing::analysis::KeySigMode::Ionian;
    double keyConfidence = 0.0;

    /// Always at its defaults: the joint notation record carries no per-region temporal
    /// context. Kept because the pipeline snapshot goldens pin its fields.
    mu::composing::analysis::ChordTemporalExtensions temporalExtensions;

    /// Always true. Kept because the pipeline snapshot goldens pin it.
    bool wasRegional = true;
};

/// Computes the harmonic annotation string appended to the status bar when a
/// note is selected.  Returns "[Key] Sym [Roman] (score) | ..." or "" if no
/// analysis is possible.  When the display preferences show neither the key nor
/// any chord line, returns "" without analyzing (OI-387).
/// The note's passage is analyzed, never the whole score: the ticks the note is written for, grown by the four bounded-span
/// settings (joint::produceBoundedNotationRecord).  Every call analyzes anew.
/// Do not call it while the score is being changed (NotationAccessibility sees to that).
std::string harmonicAnnotation(const mu::engraving::Note* note);

/// The harmonic reading at a note's tick: analyzeHarmonicContextAtTick with the
/// chord-track staves excluded.
NoteHarmonicContext analyzeNoteHarmonicContextDetails(const mu::engraving::Note* note);

/// Same as analyzeNoteHarmonicContextDetails but takes a Rest — infers the
/// prevailing harmony at the rest's tick position from surrounding note content.
NoteHarmonicContext analyzeRestHarmonicContextDetails(const mu::engraving::Rest* rest);

/// The harmonic reading at an arbitrary score tick: a view into the whole-score joint
/// notation record, produced once per score edit and cached (OI-387).
NoteHarmonicContext analyzeHarmonicContextAtTick(const mu::engraving::Score* score,
                                                 const mu::engraving::Fraction& tick,
                                                 const std::set<size_t>& excludeStaves = {});

/// The note seam's record lookup: the context at `tick` read from a whole-score joint notation
/// record the caller holds (noteView, then the shared per-segment mapping regionFromRecordSegment;
/// chordResults[0] is the committed reading, the alternatives follow). An EMPTY context (no
/// chordResults) where `tick` lies outside the record's analyzed span.
/// analyzeHarmonicContextAtTick calls it, and so does region tuning on the record it produced once
/// per call (OI-386, OI-400) — one lookup, not two.
NoteHarmonicContext buildNoteContextFromRecord(const mu::composing::analysis::joint::NotationRecord& rec,
                                               const mu::engraving::Fraction& tick);

/// Drop the note seam's record cache (the record analyzeHarmonicContextAtTick reads; OI-387).
/// Called by Notation::setScore() on every score install. The cache keys on the Score* and the
/// score's changes channel, and is cleared by every edit, undo and redo as well.
void clearHarmonicDecodeCache();

/// Drop the note seam's record cache.  Test-only.
void clearHarmonicDecodeCacheForTesting();

/// Extract pitch context from a note and run harmonic analysis.
/// Returns up to 3 ranked ChordAnalysisResult candidates (empty = insufficient data).
/// Populates outKeyFifths and outKeyMode for use with ChordSymbolFormatter.
std::vector<mu::composing::analysis::ChordAnalysisResult>
analyzeNoteHarmonicContext(const mu::engraving::Note* note,
                           int& outKeyFifths,
                           mu::composing::analysis::KeySigMode& outKeyMode);

/// Analyse the current selection range, compute harmonic regions, and write
/// Harmony elements (chord symbols / Roman numerals / Nashville numbers) as
/// an undoable command.  Applies chord-track priority: if any selected staff
/// is a chord track staff, annotations are written only to those staves.
/// Regions shorter than the minimumDisplayDurationBeats preference are skipped.
void addHarmonicAnnotationsToSelection(mu::engraving::Score* score,
                                       bool writeChordSymbols,
                                       bool writeRomanNumerals,
                                       bool writeNashvilleNumbers);

/// Formatted presentation strings for a chord analysis result.
struct FormattedChordResult {
    std::string symbol;
    std::string roman;
    std::string nashville;
};

/// Shared formatter for chord-result presentation. Used by both the region
/// annotation path (addHarmonicAnnotationsToSelection) and the per-note UI
/// path (NotationInteraction::addAnalyzedHarmonyToSelection).
/// Honors scoreNoteSpelling via the ChordSymbolFormatter.
FormattedChordResult formatChordResultForStatusBar(
    const mu::engraving::Score* sc,
    const mu::composing::analysis::ChordAnalysisResult& result,
    int keyFifths);

/// Returns the set of staff indices that are chord-track staves in sc.
/// These staves should be excluded from annotation OUTPUT on the per-note path
/// (the region path handles them via chord-track priority).
std::set<size_t> chordTrackExcludeStaves(const mu::engraving::Score* sc);

} // namespace mu::notation
