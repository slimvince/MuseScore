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
#include "composingconfiguration.h"

#include <algorithm>

#include "composing/analysis/joint/jointboundedspan.h" // the bounded span's settings, alternatives and defaults
#include "settings.h"

#include "log.h"

using namespace mu::composing;
using namespace muse;
using mu::composing::analysis::joint::BoundedSpanEmptyStep;
using mu::composing::analysis::joint::BoundedSpanStopTest;
using mu::composing::analysis::joint::kPlaceholderBoundedSpanSettings;

static const std::string module_name("composing");

static const Settings::Key ANALYZE_FOR_CHORD_SYMBOLS(module_name,   "composing/analyzeForChordSymbols");
static const Settings::Key ANALYZE_FOR_CHORD_FUNCTION(module_name,  "composing/analyzeForChordFunction");
static const Settings::Key ANALYSIS_ALTERNATIVES(module_name,       "composing/analysisAlternatives");
static const Settings::Key TUNING_SYSTEM_KEY(module_name,           "composing/tuningSystemKey");
static const Settings::Key TONIC_ANCHORED_TUNING(module_name,       "composing/tonicAnchoredTuning");
static const Settings::Key TUNING_MODE(module_name,                  "composing/tuningMode");
static const Settings::Key ALLOW_SPLIT_SLUR_OF_SUSTAINED_EVENTS(module_name, "composing/allowSplitSlurOfSustainedEvents");
static const Settings::Key MINIMIZE_TUNING_DEVIATION(module_name,   "composing/minimizeTuningDeviation");
static const Settings::Key ANNOTATE_TUNING_OFFSETS(module_name,     "composing/annotateTuningOffsets");
static const Settings::Key ANNOTATE_DRIFT_AT_BOUNDARIES(module_name, "composing/annotateDriftAtBoundaries");
static const Settings::Key MODE_NAME_CONFIDENCE_THRESHOLD(module_name, "composing/modeNameConfidenceThreshold");
static const Settings::Key MINIMUM_DISPLAY_DURATION_BEATS(module_name, "composing/minimumDisplayDurationBeats");
static const Settings::Key MIN_KEY_STABILITY_BEATS(module_name, "composing/minKeyStabilityBeats");
static const Settings::Key BOUNDED_SPAN_STOP_TEST(module_name,  "composing/boundedSpanStopTest");
static const Settings::Key BOUNDED_SPAN_STEP_BARS(module_name,  "composing/boundedSpanStepBars");
static const Settings::Key BOUNDED_SPAN_EMPTY_STEP(module_name, "composing/boundedSpanEmptyStep");
static const Settings::Key BOUNDED_SPAN_LIMIT_BARS(module_name, "composing/boundedSpanLimitBars");
static const Settings::Key SHOW_KEY_MODE_IN_STATUS_BAR(module_name,       "composing/showKeyModeInStatusBar");
static const Settings::Key SHOW_CHORD_SYMBOLS_IN_STATUS_BAR(module_name,  "composing/showChordSymbolsInStatusBar");
static const Settings::Key SHOW_ROMAN_NUMERALS_IN_STATUS_BAR(module_name, "composing/showRomanNumeralsInStatusBar");
static const Settings::Key SHOW_NASHVILLE_NUMBERS_IN_STATUS_BAR(module_name, "composing/showNashvilleNumbersInStatusBar");
static const Settings::Key CHORD_STAFF_WRITE_CHORD_SYMBOLS(module_name,   "composing/chordStaffWriteChordSymbols");
static const Settings::Key CHORD_STAFF_FUNCTION_NOTATION(module_name,    "composing/chordStaffFunctionNotation");
static const Settings::Key CHORD_STAFF_WRITE_KEY_ANNOTATIONS(module_name, "composing/chordStaffWriteKeyAnnotations");
static const Settings::Key CHORD_STAFF_HIGHLIGHT_NON_DIATONIC(module_name, "composing/chordStaffHighlightNonDiatonic");
static const Settings::Key CHORD_STAFF_WRITE_CADENCE_MARKERS(module_name,  "composing/chordStaffWriteCadenceMarkers");

void ComposingConfiguration::init()
{
    settings()->setDefaultValue(ANALYZE_FOR_CHORD_SYMBOLS, Val(true));
    settings()->valueChanged(ANALYZE_FOR_CHORD_SYMBOLS).onReceive(nullptr, [this](const Val&) {
        m_analyzeForChordSymbolsChanged.notify();
    });

    settings()->setDefaultValue(ANALYZE_FOR_CHORD_FUNCTION, Val(false));
    settings()->valueChanged(ANALYZE_FOR_CHORD_FUNCTION).onReceive(nullptr, [this](const Val&) {
        m_analyzeForChordFunctionChanged.notify();
    });

    settings()->setDefaultValue(ANALYSIS_ALTERNATIVES, Val(3));
    settings()->valueChanged(ANALYSIS_ALTERNATIVES).onReceive(nullptr, [this](const Val&) {
        m_analysisAlternativesChanged.notify();
    });

    settings()->setDefaultValue(TUNING_SYSTEM_KEY, Val(std::string("equal")));
    settings()->valueChanged(TUNING_SYSTEM_KEY).onReceive(nullptr, [this](const Val&) {
        m_tuningSystemKeyChanged.notify();
    });

    settings()->setDefaultValue(TONIC_ANCHORED_TUNING, Val(true));
    settings()->valueChanged(TONIC_ANCHORED_TUNING).onReceive(nullptr, [this](const Val&) {
        m_tonicAnchoredTuningChanged.notify();
    });

    settings()->setDefaultValue(TUNING_MODE,
        Val(static_cast<int>(mu::composing::intonation::TuningMode::TonicAnchored)));
    settings()->valueChanged(TUNING_MODE).onReceive(nullptr, [this](const Val&) {
        m_tuningModeChanged.notify();
    });

    settings()->setDefaultValue(ALLOW_SPLIT_SLUR_OF_SUSTAINED_EVENTS, Val(true));
    settings()->valueChanged(ALLOW_SPLIT_SLUR_OF_SUSTAINED_EVENTS).onReceive(nullptr, [this](const Val&) {
        m_allowSplitSlurOfSustainedEventsChanged.notify();
    });

    settings()->setDefaultValue(MINIMIZE_TUNING_DEVIATION, Val(false));
    settings()->valueChanged(MINIMIZE_TUNING_DEVIATION).onReceive(nullptr, [this](const Val&) {
        m_minimizeTuningDeviationChanged.notify();
    });

    settings()->setDefaultValue(ANNOTATE_TUNING_OFFSETS, Val(false));
    settings()->valueChanged(ANNOTATE_TUNING_OFFSETS).onReceive(nullptr, [this](const Val&) {
        m_annotateTuningOffsetsChanged.notify();
    });

    settings()->setDefaultValue(ANNOTATE_DRIFT_AT_BOUNDARIES, Val(false));
    settings()->valueChanged(ANNOTATE_DRIFT_AT_BOUNDARIES).onReceive(nullptr, [this](const Val&) {
        m_annotateDriftAtBoundariesChanged.notify();
    });

    settings()->setDefaultValue(MODE_NAME_CONFIDENCE_THRESHOLD, Val(0.35));
    settings()->valueChanged(MODE_NAME_CONFIDENCE_THRESHOLD).onReceive(nullptr, [this](const Val&) {
        m_modeNameConfidenceThresholdChanged.notify();
    });

    settings()->setDefaultValue(MINIMUM_DISPLAY_DURATION_BEATS, Val(0.5));
    settings()->valueChanged(MINIMUM_DISPLAY_DURATION_BEATS).onReceive(nullptr, [this](const Val&) {
        m_minimumDisplayDurationBeatsChanged.notify();
    });

    settings()->setDefaultValue(MIN_KEY_STABILITY_BEATS, Val(8.0));
    settings()->valueChanged(MIN_KEY_STABILITY_BEATS).onReceive(nullptr, [this](const Val&) {
        m_minKeyStabilityBeatsChanged.notify();
    });

    // The bounded span's four settings (no settings UI). The status bar's passage request reads them.
    // The defaults are the values of kPlaceholderBoundedSpanSettings, their one home: ruled on 2026-12-25 at 11:58 and
    // provisional until step 7 of the fix plan.
    settings()->setDefaultValue(BOUNDED_SPAN_STOP_TEST, Val(static_cast<int>(kPlaceholderBoundedSpanSettings.stopTest)));
    settings()->valueChanged(BOUNDED_SPAN_STOP_TEST).onReceive(nullptr, [this](const Val&) {
        m_boundedSpanStopTestChanged.notify();
    });

    settings()->setDefaultValue(BOUNDED_SPAN_STEP_BARS, Val(kPlaceholderBoundedSpanSettings.stepBars));
    settings()->valueChanged(BOUNDED_SPAN_STEP_BARS).onReceive(nullptr, [this](const Val&) {
        m_boundedSpanStepBarsChanged.notify();
    });

    settings()->setDefaultValue(BOUNDED_SPAN_EMPTY_STEP, Val(static_cast<int>(kPlaceholderBoundedSpanSettings.emptyStep)));
    settings()->valueChanged(BOUNDED_SPAN_EMPTY_STEP).onReceive(nullptr, [this](const Val&) {
        m_boundedSpanEmptyStepChanged.notify();
    });

    settings()->setDefaultValue(BOUNDED_SPAN_LIMIT_BARS, Val(kPlaceholderBoundedSpanSettings.limitBars));
    settings()->valueChanged(BOUNDED_SPAN_LIMIT_BARS).onReceive(nullptr, [this](const Val&) {
        m_boundedSpanLimitBarsChanged.notify();
    });

    settings()->setDefaultValue(SHOW_KEY_MODE_IN_STATUS_BAR, Val(true));
    settings()->valueChanged(SHOW_KEY_MODE_IN_STATUS_BAR).onReceive(nullptr, [this](const Val&) {
        m_showKeyModeInStatusBarChanged.notify();
    });

    settings()->setDefaultValue(SHOW_CHORD_SYMBOLS_IN_STATUS_BAR, Val(true));
    settings()->valueChanged(SHOW_CHORD_SYMBOLS_IN_STATUS_BAR).onReceive(nullptr, [this](const Val&) {
        m_showChordSymbolsInStatusBarChanged.notify();
    });

    settings()->setDefaultValue(SHOW_ROMAN_NUMERALS_IN_STATUS_BAR, Val(false));
    settings()->valueChanged(SHOW_ROMAN_NUMERALS_IN_STATUS_BAR).onReceive(nullptr, [this](const Val&) {
        m_showRomanNumeralsInStatusBarChanged.notify();
    });

    settings()->setDefaultValue(SHOW_NASHVILLE_NUMBERS_IN_STATUS_BAR, Val(false));
    settings()->valueChanged(SHOW_NASHVILLE_NUMBERS_IN_STATUS_BAR).onReceive(nullptr, [this](const Val&) {
        m_showNashvilleNumbersInStatusBarChanged.notify();
    });

    settings()->setDefaultValue(CHORD_STAFF_WRITE_CHORD_SYMBOLS, Val(true));
    settings()->valueChanged(CHORD_STAFF_WRITE_CHORD_SYMBOLS).onReceive(nullptr, [this](const Val&) {
        m_chordStaffWriteChordSymbolsChanged.notify();
    });

    settings()->setDefaultValue(CHORD_STAFF_FUNCTION_NOTATION, Val(std::string("roman")));
    settings()->valueChanged(CHORD_STAFF_FUNCTION_NOTATION).onReceive(nullptr, [this](const Val&) {
        m_chordStaffFunctionNotationChanged.notify();
    });

    settings()->setDefaultValue(CHORD_STAFF_WRITE_KEY_ANNOTATIONS, Val(true));
    settings()->valueChanged(CHORD_STAFF_WRITE_KEY_ANNOTATIONS).onReceive(nullptr, [this](const Val&) {
        m_chordStaffWriteKeyAnnotationsChanged.notify();
    });

    settings()->setDefaultValue(CHORD_STAFF_HIGHLIGHT_NON_DIATONIC, Val(true));
    settings()->valueChanged(CHORD_STAFF_HIGHLIGHT_NON_DIATONIC).onReceive(nullptr, [this](const Val&) {
        m_chordStaffHighlightNonDiatonicChanged.notify();
    });

    settings()->setDefaultValue(CHORD_STAFF_WRITE_CADENCE_MARKERS, Val(true));
    settings()->valueChanged(CHORD_STAFF_WRITE_CADENCE_MARKERS).onReceive(nullptr, [this](const Val&) {
        m_chordStaffWriteCadenceMarkersChanged.notify();
    });
}

// ── analyzeForChordSymbols ───────────────────────────────────────────────────

bool ComposingConfiguration::analyzeForChordSymbols() const
{
    return settings()->value(ANALYZE_FOR_CHORD_SYMBOLS).toBool();
}

void ComposingConfiguration::setAnalyzeForChordSymbols(bool value)
{
    settings()->setSharedValue(ANALYZE_FOR_CHORD_SYMBOLS, Val(value));
}

muse::async::Notification ComposingConfiguration::analyzeForChordSymbolsChanged() const
{
    return m_analyzeForChordSymbolsChanged;
}

// ── analyzeForChordFunction ──────────────────────────────────────────────────

bool ComposingConfiguration::analyzeForChordFunction() const
{
    return settings()->value(ANALYZE_FOR_CHORD_FUNCTION).toBool();
}

void ComposingConfiguration::setAnalyzeForChordFunction(bool value)
{
    settings()->setSharedValue(ANALYZE_FOR_CHORD_FUNCTION, Val(value));
}

muse::async::Notification ComposingConfiguration::analyzeForChordFunctionChanged() const
{
    return m_analyzeForChordFunctionChanged;
}

// ── analysisAlternatives ─────────────────────────────────────────────────────

int ComposingConfiguration::analysisAlternatives() const
{
    return settings()->value(ANALYSIS_ALTERNATIVES).toInt();
}

void ComposingConfiguration::setAnalysisAlternatives(int count)
{
    settings()->setSharedValue(ANALYSIS_ALTERNATIVES, Val(count));
}

muse::async::Notification ComposingConfiguration::analysisAlternativesChanged() const
{
    return m_analysisAlternativesChanged;
}

// ── tuningSystemKey ──────────────────────────────────────────────────────────

std::string ComposingConfiguration::tuningSystemKey() const
{
    return settings()->value(TUNING_SYSTEM_KEY).toString();
}

void ComposingConfiguration::setTuningSystemKey(const std::string& key)
{
    settings()->setSharedValue(TUNING_SYSTEM_KEY, Val(key));
}

muse::async::Notification ComposingConfiguration::tuningSystemKeyChanged() const
{
    return m_tuningSystemKeyChanged;
}

// ── tonicAnchoredTuning ──────────────────────────────────────────────────────

bool ComposingConfiguration::tonicAnchoredTuning() const
{
    return settings()->value(TONIC_ANCHORED_TUNING).toBool();
}

void ComposingConfiguration::setTonicAnchoredTuning(bool value)
{
    settings()->setSharedValue(TONIC_ANCHORED_TUNING, Val(value));
}

muse::async::Notification ComposingConfiguration::tonicAnchoredTuningChanged() const
{
    return m_tonicAnchoredTuningChanged;
}

// ── tuningMode ──────────────────────────────────────────────────────────────

mu::composing::intonation::TuningMode ComposingConfiguration::tuningMode() const
{
    const int raw = settings()->value(TUNING_MODE).toInt();
    return static_cast<mu::composing::intonation::TuningMode>(raw);
}

void ComposingConfiguration::setTuningMode(mu::composing::intonation::TuningMode mode)
{
    settings()->setSharedValue(TUNING_MODE, Val(static_cast<int>(mode)));
}

muse::async::Notification ComposingConfiguration::tuningModeChanged() const
{
    return m_tuningModeChanged;
}

bool ComposingConfiguration::allowSplitSlurOfSustainedEvents() const
{
    return settings()->value(ALLOW_SPLIT_SLUR_OF_SUSTAINED_EVENTS).toBool();
}

void ComposingConfiguration::setAllowSplitSlurOfSustainedEvents(bool value)
{
    settings()->setSharedValue(ALLOW_SPLIT_SLUR_OF_SUSTAINED_EVENTS, Val(value));
}

muse::async::Notification ComposingConfiguration::allowSplitSlurOfSustainedEventsChanged() const
{
    return m_allowSplitSlurOfSustainedEventsChanged;
}

// ── minimizeTuningDeviation ──────────────────────────────────────────────────

bool ComposingConfiguration::minimizeTuningDeviation() const
{
    return settings()->value(MINIMIZE_TUNING_DEVIATION).toBool();
}

void ComposingConfiguration::setMinimizeTuningDeviation(bool value)
{
    settings()->setSharedValue(MINIMIZE_TUNING_DEVIATION, Val(value));
}

muse::async::Notification ComposingConfiguration::minimizeTuningDeviationChanged() const
{
    return m_minimizeTuningDeviationChanged;
}

// ── annotateTuningOffsets ────────────────────────────────────────────────────

bool ComposingConfiguration::annotateTuningOffsets() const
{
    return settings()->value(ANNOTATE_TUNING_OFFSETS).toBool();
}

void ComposingConfiguration::setAnnotateTuningOffsets(bool value)
{
    settings()->setSharedValue(ANNOTATE_TUNING_OFFSETS, Val(value));
}

muse::async::Notification ComposingConfiguration::annotateTuningOffsetsChanged() const
{
    return m_annotateTuningOffsetsChanged;
}

// ── annotateDriftAtBoundaries ────────────────────────────────────────────────

bool ComposingConfiguration::annotateDriftAtBoundaries() const
{
    return settings()->value(ANNOTATE_DRIFT_AT_BOUNDARIES).toBool();
}

void ComposingConfiguration::setAnnotateDriftAtBoundaries(bool value)
{
    settings()->setSharedValue(ANNOTATE_DRIFT_AT_BOUNDARIES, Val(value));
}

muse::async::Notification ComposingConfiguration::annotateDriftAtBoundariesChanged() const
{
    return m_annotateDriftAtBoundariesChanged;
}

double ComposingConfiguration::modeNameConfidenceThreshold() const
{
    return settings()->value(MODE_NAME_CONFIDENCE_THRESHOLD).toDouble();
}

void ComposingConfiguration::setModeNameConfidenceThreshold(double value)
{
    settings()->setSharedValue(MODE_NAME_CONFIDENCE_THRESHOLD, Val(std::clamp(value, 0.0, 1.0)));
}

muse::async::Notification ComposingConfiguration::modeNameConfidenceThresholdChanged() const
{
    return m_modeNameConfidenceThresholdChanged;
}

double ComposingConfiguration::minimumDisplayDurationBeats() const
{
    return settings()->value(MINIMUM_DISPLAY_DURATION_BEATS).toDouble();
}

void ComposingConfiguration::setMinimumDisplayDurationBeats(double value)
{
    settings()->setSharedValue(MINIMUM_DISPLAY_DURATION_BEATS, Val(std::clamp(value, 0.0, 4.0)));
}

muse::async::Notification ComposingConfiguration::minimumDisplayDurationBeatsChanged() const
{
    return m_minimumDisplayDurationBeatsChanged;
}

double ComposingConfiguration::minKeyStabilityBeats() const
{
    return settings()->value(MIN_KEY_STABILITY_BEATS).toDouble();
}

void ComposingConfiguration::setMinKeyStabilityBeats(double value)
{
    settings()->setSharedValue(MIN_KEY_STABILITY_BEATS, Val(std::clamp(value, 2.0, 16.0)));
}

muse::async::Notification ComposingConfiguration::minKeyStabilityBeatsChanged() const
{
    return m_minKeyStabilityBeatsChanged;
}

// ── the bounded span's four settings (internal; no settings UI) ──────────────

BoundedSpanStopTest ComposingConfiguration::boundedSpanStopTest() const
{
    return static_cast<BoundedSpanStopTest>(settings()->value(BOUNDED_SPAN_STOP_TEST).toInt());
}

void ComposingConfiguration::setBoundedSpanStopTest(BoundedSpanStopTest value)
{
    settings()->setSharedValue(BOUNDED_SPAN_STOP_TEST, Val(static_cast<int>(value)));
}

muse::async::Notification ComposingConfiguration::boundedSpanStopTestChanged() const
{
    return m_boundedSpanStopTestChanged;
}

int ComposingConfiguration::boundedSpanStepBars() const
{
    return settings()->value(BOUNDED_SPAN_STEP_BARS).toInt();
}

void ComposingConfiguration::setBoundedSpanStepBars(int value)
{
    if (!analysis::joint::isBoundedSpanStepBars(value)) {
        LOGE() << "not a bounded-span step: " << value;
        return;
    }
    settings()->setSharedValue(BOUNDED_SPAN_STEP_BARS, Val(value));
}

muse::async::Notification ComposingConfiguration::boundedSpanStepBarsChanged() const
{
    return m_boundedSpanStepBarsChanged;
}

BoundedSpanEmptyStep ComposingConfiguration::boundedSpanEmptyStep() const
{
    return static_cast<BoundedSpanEmptyStep>(settings()->value(BOUNDED_SPAN_EMPTY_STEP).toInt());
}

void ComposingConfiguration::setBoundedSpanEmptyStep(BoundedSpanEmptyStep value)
{
    settings()->setSharedValue(BOUNDED_SPAN_EMPTY_STEP, Val(static_cast<int>(value)));
}

muse::async::Notification ComposingConfiguration::boundedSpanEmptyStepChanged() const
{
    return m_boundedSpanEmptyStepChanged;
}

int ComposingConfiguration::boundedSpanLimitBars() const
{
    return settings()->value(BOUNDED_SPAN_LIMIT_BARS).toInt();
}

void ComposingConfiguration::setBoundedSpanLimitBars(int value)
{
    if (!analysis::joint::isBoundedSpanLimitBars(value)) {
        LOGE() << "not a bounded-span limit: " << value;
        return;
    }
    settings()->setSharedValue(BOUNDED_SPAN_LIMIT_BARS, Val(value));
}

muse::async::Notification ComposingConfiguration::boundedSpanLimitBarsChanged() const
{
    return m_boundedSpanLimitBarsChanged;
}

// ── showKeyModeInStatusBar ───────────────────────────────────────────────────

bool ComposingConfiguration::showKeyModeInStatusBar() const
{
    return settings()->value(SHOW_KEY_MODE_IN_STATUS_BAR).toBool();
}

void ComposingConfiguration::setShowKeyModeInStatusBar(bool value)
{
    settings()->setSharedValue(SHOW_KEY_MODE_IN_STATUS_BAR, Val(value));
}

muse::async::Notification ComposingConfiguration::showKeyModeInStatusBarChanged() const
{
    return m_showKeyModeInStatusBarChanged;
}

// ── showChordSymbolsInStatusBar ──────────────────────────────────────────────

bool ComposingConfiguration::showChordSymbolsInStatusBar() const
{
    return settings()->value(SHOW_CHORD_SYMBOLS_IN_STATUS_BAR).toBool();
}

void ComposingConfiguration::setShowChordSymbolsInStatusBar(bool value)
{
    settings()->setSharedValue(SHOW_CHORD_SYMBOLS_IN_STATUS_BAR, Val(value));
}

muse::async::Notification ComposingConfiguration::showChordSymbolsInStatusBarChanged() const
{
    return m_showChordSymbolsInStatusBarChanged;
}

// ── showRomanNumeralsInStatusBar ─────────────────────────────────────────────

bool ComposingConfiguration::showRomanNumeralsInStatusBar() const
{
    return settings()->value(SHOW_ROMAN_NUMERALS_IN_STATUS_BAR).toBool();
}

void ComposingConfiguration::setShowRomanNumeralsInStatusBar(bool value)
{
    settings()->setSharedValue(SHOW_ROMAN_NUMERALS_IN_STATUS_BAR, Val(value));
}

muse::async::Notification ComposingConfiguration::showRomanNumeralsInStatusBarChanged() const
{
    return m_showRomanNumeralsInStatusBarChanged;
}

// ── showNashvilleNumbersInStatusBar ──────────────────────────────────────────

bool ComposingConfiguration::showNashvilleNumbersInStatusBar() const
{
    return settings()->value(SHOW_NASHVILLE_NUMBERS_IN_STATUS_BAR).toBool();
}

void ComposingConfiguration::setShowNashvilleNumbersInStatusBar(bool value)
{
    settings()->setSharedValue(SHOW_NASHVILLE_NUMBERS_IN_STATUS_BAR, Val(value));
}

muse::async::Notification ComposingConfiguration::showNashvilleNumbersInStatusBarChanged() const
{
    return m_showNashvilleNumbersInStatusBarChanged;
}

// ── chordStaffWriteChordSymbols ──────────────────────────────────────────────

bool ComposingConfiguration::chordStaffWriteChordSymbols() const
{
    return settings()->value(CHORD_STAFF_WRITE_CHORD_SYMBOLS).toBool();
}

void ComposingConfiguration::setChordStaffWriteChordSymbols(bool value)
{
    settings()->setSharedValue(CHORD_STAFF_WRITE_CHORD_SYMBOLS, Val(value));
}

muse::async::Notification ComposingConfiguration::chordStaffWriteChordSymbolsChanged() const
{
    return m_chordStaffWriteChordSymbolsChanged;
}

// ── chordStaffFunctionNotation ───────────────────────────────────────────────

std::string ComposingConfiguration::chordStaffFunctionNotation() const
{
    return settings()->value(CHORD_STAFF_FUNCTION_NOTATION).toString();
}

void ComposingConfiguration::setChordStaffFunctionNotation(const std::string& value)
{
    settings()->setSharedValue(CHORD_STAFF_FUNCTION_NOTATION, Val(value));
}

muse::async::Notification ComposingConfiguration::chordStaffFunctionNotationChanged() const
{
    return m_chordStaffFunctionNotationChanged;
}

// ── chordStaffWriteKeyAnnotations ────────────────────────────────────────────

bool ComposingConfiguration::chordStaffWriteKeyAnnotations() const
{
    return settings()->value(CHORD_STAFF_WRITE_KEY_ANNOTATIONS).toBool();
}

void ComposingConfiguration::setChordStaffWriteKeyAnnotations(bool value)
{
    settings()->setSharedValue(CHORD_STAFF_WRITE_KEY_ANNOTATIONS, Val(value));
}

muse::async::Notification ComposingConfiguration::chordStaffWriteKeyAnnotationsChanged() const
{
    return m_chordStaffWriteKeyAnnotationsChanged;
}

// ── chordStaffHighlightNonDiatonic ───────────────────────────────────────────

bool ComposingConfiguration::chordStaffHighlightNonDiatonic() const
{
    return settings()->value(CHORD_STAFF_HIGHLIGHT_NON_DIATONIC).toBool();
}

void ComposingConfiguration::setChordStaffHighlightNonDiatonic(bool value)
{
    settings()->setSharedValue(CHORD_STAFF_HIGHLIGHT_NON_DIATONIC, Val(value));
}

muse::async::Notification ComposingConfiguration::chordStaffHighlightNonDiatonicChanged() const
{
    return m_chordStaffHighlightNonDiatonicChanged;
}

// ── chordStaffWriteCadenceMarkers ────────────────────────────────────────────

bool ComposingConfiguration::chordStaffWriteCadenceMarkers() const
{
    return settings()->value(CHORD_STAFF_WRITE_CADENCE_MARKERS).toBool();
}

void ComposingConfiguration::setChordStaffWriteCadenceMarkers(bool value)
{
    settings()->setSharedValue(CHORD_STAFF_WRITE_CADENCE_MARKERS, Val(value));
}

muse::async::Notification ComposingConfiguration::chordStaffWriteCadenceMarkersChanged() const
{
    return m_chordStaffWriteCadenceMarkersChanged;
}
