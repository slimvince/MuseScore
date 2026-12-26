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

#include "icomposingconfiguration.h"

namespace mu::composing {

class ComposingConfiguration : public IComposingConfiguration
{
public:
    void init();

    bool analyzeForChordSymbols() const override;
    void setAnalyzeForChordSymbols(bool value) override;
    muse::async::Notification analyzeForChordSymbolsChanged() const override;

    bool analyzeForChordFunction() const override;
    void setAnalyzeForChordFunction(bool value) override;
    muse::async::Notification analyzeForChordFunctionChanged() const override;

    int analysisAlternatives() const override;
    void setAnalysisAlternatives(int count) override;
    muse::async::Notification analysisAlternativesChanged() const override;

    std::string tuningSystemKey() const override;
    void setTuningSystemKey(const std::string& key) override;
    muse::async::Notification tuningSystemKeyChanged() const override;

    bool tonicAnchoredTuning() const override;
    void setTonicAnchoredTuning(bool value) override;
    muse::async::Notification tonicAnchoredTuningChanged() const override;

    mu::composing::intonation::TuningMode tuningMode() const override;
    void setTuningMode(mu::composing::intonation::TuningMode mode) override;
    muse::async::Notification tuningModeChanged() const override;

    bool allowSplitSlurOfSustainedEvents() const override;
    void setAllowSplitSlurOfSustainedEvents(bool value) override;
    muse::async::Notification allowSplitSlurOfSustainedEventsChanged() const override;

    bool minimizeTuningDeviation() const override;
    void setMinimizeTuningDeviation(bool value) override;
    muse::async::Notification minimizeTuningDeviationChanged() const override;

    bool annotateTuningOffsets() const override;
    void setAnnotateTuningOffsets(bool value) override;
    muse::async::Notification annotateTuningOffsetsChanged() const override;

    bool annotateDriftAtBoundaries() const override;
    void setAnnotateDriftAtBoundaries(bool value) override;
    muse::async::Notification annotateDriftAtBoundariesChanged() const override;

    double modeNameConfidenceThreshold() const override;
    void setModeNameConfidenceThreshold(double value) override;
    muse::async::Notification modeNameConfidenceThresholdChanged() const override;

    double minimumDisplayDurationBeats() const override;
    void setMinimumDisplayDurationBeats(double value) override;
    muse::async::Notification minimumDisplayDurationBeatsChanged() const override;

    double minKeyStabilityBeats() const override;
    void setMinKeyStabilityBeats(double value) override;
    muse::async::Notification minKeyStabilityBeatsChanged() const override;

    analysis::joint::BoundedSpanStopTest boundedSpanStopTest() const override;
    void setBoundedSpanStopTest(analysis::joint::BoundedSpanStopTest value) override;
    muse::async::Notification boundedSpanStopTestChanged() const override;

    int boundedSpanStepBars() const override;
    void setBoundedSpanStepBars(int value) override;
    muse::async::Notification boundedSpanStepBarsChanged() const override;

    analysis::joint::BoundedSpanEmptyStep boundedSpanEmptyStep() const override;
    void setBoundedSpanEmptyStep(analysis::joint::BoundedSpanEmptyStep value) override;
    muse::async::Notification boundedSpanEmptyStepChanged() const override;

    int boundedSpanLimitBars() const override;
    void setBoundedSpanLimitBars(int value) override;
    muse::async::Notification boundedSpanLimitBarsChanged() const override;

    bool showKeyModeInStatusBar() const override;
    void setShowKeyModeInStatusBar(bool value) override;
    muse::async::Notification showKeyModeInStatusBarChanged() const override;

    bool showChordSymbolsInStatusBar() const override;
    void setShowChordSymbolsInStatusBar(bool value) override;
    muse::async::Notification showChordSymbolsInStatusBarChanged() const override;

    bool showRomanNumeralsInStatusBar() const override;
    void setShowRomanNumeralsInStatusBar(bool value) override;
    muse::async::Notification showRomanNumeralsInStatusBarChanged() const override;

    bool showNashvilleNumbersInStatusBar() const override;
    void setShowNashvilleNumbersInStatusBar(bool value) override;
    muse::async::Notification showNashvilleNumbersInStatusBarChanged() const override;

    bool chordStaffWriteChordSymbols() const override;
    void setChordStaffWriteChordSymbols(bool value) override;
    muse::async::Notification chordStaffWriteChordSymbolsChanged() const override;

    std::string chordStaffFunctionNotation() const override;
    void setChordStaffFunctionNotation(const std::string& value) override;
    muse::async::Notification chordStaffFunctionNotationChanged() const override;

    bool chordStaffWriteKeyAnnotations() const override;
    void setChordStaffWriteKeyAnnotations(bool value) override;
    muse::async::Notification chordStaffWriteKeyAnnotationsChanged() const override;

    bool chordStaffHighlightNonDiatonic() const override;
    void setChordStaffHighlightNonDiatonic(bool value) override;
    muse::async::Notification chordStaffHighlightNonDiatonicChanged() const override;

    bool chordStaffWriteCadenceMarkers() const override;
    void setChordStaffWriteCadenceMarkers(bool value) override;
    muse::async::Notification chordStaffWriteCadenceMarkersChanged() const override;

private:
    muse::async::Notification m_analyzeForChordSymbolsChanged;
    muse::async::Notification m_analyzeForChordFunctionChanged;
    muse::async::Notification m_analysisAlternativesChanged;
    muse::async::Notification m_tuningSystemKeyChanged;
    muse::async::Notification m_tonicAnchoredTuningChanged;
    muse::async::Notification m_tuningModeChanged;
    muse::async::Notification m_allowSplitSlurOfSustainedEventsChanged;
    muse::async::Notification m_minimizeTuningDeviationChanged;
    muse::async::Notification m_annotateTuningOffsetsChanged;
    muse::async::Notification m_annotateDriftAtBoundariesChanged;
    muse::async::Notification m_modeNameConfidenceThresholdChanged;
    muse::async::Notification m_minimumDisplayDurationBeatsChanged;
    muse::async::Notification m_minKeyStabilityBeatsChanged;
    muse::async::Notification m_boundedSpanStopTestChanged;
    muse::async::Notification m_boundedSpanStepBarsChanged;
    muse::async::Notification m_boundedSpanEmptyStepChanged;
    muse::async::Notification m_boundedSpanLimitBarsChanged;
    muse::async::Notification m_showKeyModeInStatusBarChanged;
    muse::async::Notification m_showChordSymbolsInStatusBarChanged;
    muse::async::Notification m_showRomanNumeralsInStatusBarChanged;
    muse::async::Notification m_showNashvilleNumbersInStatusBarChanged;
    muse::async::Notification m_chordStaffWriteChordSymbolsChanged;
    muse::async::Notification m_chordStaffFunctionNotationChanged;
    muse::async::Notification m_chordStaffWriteKeyAnnotationsChanged;
    muse::async::Notification m_chordStaffHighlightNonDiatonicChanged;
    muse::async::Notification m_chordStaffWriteCadenceMarkersChanged;
};

} // namespace mu::composing
