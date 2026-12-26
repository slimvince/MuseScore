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
#include "composingpreferencesmodel.h"

using namespace mu::preferences;

ComposingPreferencesModel::ComposingPreferencesModel(QObject* parent)
    : QObject(parent), muse::Contextable(muse::iocCtxForQmlObject(this))
{
}

void ComposingPreferencesModel::load()
{
    setupConnections();
}

void ComposingPreferencesModel::setupConnections()
{
    analysisConfig()->analyzeForChordSymbolsChanged().onNotify(this, [this]() {
        emit analyzeForChordSymbolsChanged();
    });
    analysisConfig()->analyzeForChordFunctionChanged().onNotify(this, [this]() {
        emit analyzeForChordFunctionChanged();
    });
    analysisConfig()->analysisAlternativesChanged().onNotify(this, [this]() {
        emit analysisAlternativesChanged();
    });
    analysisConfig()->tuningSystemKeyChanged().onNotify(this, [this]() {
        emit tuningSystemKeyChanged();
    });
    analysisConfig()->tonicAnchoredTuningChanged().onNotify(this, [this]() {
        emit tonicAnchoredTuningChanged();
    });
    analysisConfig()->tuningModeChanged().onNotify(this, [this]() {
        emit tuningModeChanged();
    });
    analysisConfig()->allowSplitSlurOfSustainedEventsChanged().onNotify(this, [this]() {
        emit allowSplitSlurOfSustainedEventsChanged();
    });
    analysisConfig()->minimizeTuningDeviationChanged().onNotify(this, [this]() {
        emit minimizeTuningDeviationChanged();
    });
    analysisConfig()->annotateTuningOffsetsChanged().onNotify(this, [this]() {
        emit annotateTuningOffsetsChanged();
    });
    analysisConfig()->annotateDriftAtBoundariesChanged().onNotify(this, [this]() {
        emit annotateDriftAtBoundariesChanged();
    });
    chordStaffConfig()->chordStaffWriteChordSymbolsChanged().onNotify(this, [this]() {
        emit chordStaffWriteChordSymbolsChanged();
    });
    chordStaffConfig()->chordStaffFunctionNotationChanged().onNotify(this, [this]() {
        emit chordStaffFunctionNotationChanged();
    });
    chordStaffConfig()->chordStaffWriteKeyAnnotationsChanged().onNotify(this, [this]() {
        emit chordStaffWriteKeyAnnotationsChanged();
    });
    chordStaffConfig()->chordStaffHighlightNonDiatonicChanged().onNotify(this, [this]() {
        emit chordStaffHighlightNonDiatonicChanged();
    });
    chordStaffConfig()->chordStaffWriteCadenceMarkersChanged().onNotify(this, [this]() {
        emit chordStaffWriteCadenceMarkersChanged();
    });
    analysisConfig()->showKeyModeInStatusBarChanged().onNotify(this, [this]() {
        emit showKeyModeInStatusBarChanged();
    });
    analysisConfig()->showChordSymbolsInStatusBarChanged().onNotify(this, [this]() {
        emit showChordSymbolsInStatusBarChanged();
    });
    analysisConfig()->showRomanNumeralsInStatusBarChanged().onNotify(this, [this]() {
        emit showRomanNumeralsInStatusBarChanged();
    });
    analysisConfig()->showNashvilleNumbersInStatusBarChanged().onNotify(this, [this]() {
        emit showNashvilleNumbersInStatusBarChanged();
    });
}

// ── Getters ──────────────────────────────────────────────────────────────────

bool ComposingPreferencesModel::analyzeForChordSymbols() const
{
    return analysisConfig()->analyzeForChordSymbols();
}

bool ComposingPreferencesModel::analyzeForChordFunction() const
{
    return analysisConfig()->analyzeForChordFunction();
}

int ComposingPreferencesModel::analysisAlternatives() const
{
    return analysisConfig()->analysisAlternatives();
}

QString ComposingPreferencesModel::tuningSystemKey() const
{
    return QString::fromStdString(analysisConfig()->tuningSystemKey());
}

bool ComposingPreferencesModel::tonicAnchoredTuning() const
{
    return analysisConfig()->tonicAnchoredTuning();
}

int ComposingPreferencesModel::tuningMode() const
{
    return static_cast<int>(analysisConfig()->tuningMode());
}

bool ComposingPreferencesModel::allowSplitSlurOfSustainedEvents() const
{
    return analysisConfig()->allowSplitSlurOfSustainedEvents();
}

bool ComposingPreferencesModel::minimizeTuningDeviation() const
{
    return analysisConfig()->minimizeTuningDeviation();
}

bool ComposingPreferencesModel::annotateTuningOffsets() const
{
    return analysisConfig()->annotateTuningOffsets();
}

bool ComposingPreferencesModel::annotateDriftAtBoundaries() const
{
    return analysisConfig()->annotateDriftAtBoundaries();
}

bool ComposingPreferencesModel::chordStaffWriteChordSymbols() const
{
    return chordStaffConfig()->chordStaffWriteChordSymbols();
}

QString ComposingPreferencesModel::chordStaffFunctionNotation() const
{
    return QString::fromStdString(chordStaffConfig()->chordStaffFunctionNotation());
}

bool ComposingPreferencesModel::chordStaffWriteKeyAnnotations() const
{
    return chordStaffConfig()->chordStaffWriteKeyAnnotations();
}

bool ComposingPreferencesModel::chordStaffHighlightNonDiatonic() const
{
    return chordStaffConfig()->chordStaffHighlightNonDiatonic();
}

bool ComposingPreferencesModel::chordStaffWriteCadenceMarkers() const
{
    return chordStaffConfig()->chordStaffWriteCadenceMarkers();
}

bool ComposingPreferencesModel::showKeyModeInStatusBar() const
{
    return analysisConfig()->showKeyModeInStatusBar();
}

bool ComposingPreferencesModel::showChordSymbolsInStatusBar() const
{
    return analysisConfig()->showChordSymbolsInStatusBar();
}

bool ComposingPreferencesModel::showRomanNumeralsInStatusBar() const
{
    return analysisConfig()->showRomanNumeralsInStatusBar();
}

bool ComposingPreferencesModel::showNashvilleNumbersInStatusBar() const
{
    return analysisConfig()->showNashvilleNumbersInStatusBar();
}

// ── Setters ──────────────────────────────────────────────────────────────────

void ComposingPreferencesModel::setAnalyzeForChordSymbols(bool value)
{
    if (analyzeForChordSymbols() == value) {
        return;
    }
    analysisConfig()->setAnalyzeForChordSymbols(value);
    emit analyzeForChordSymbolsChanged();
}

void ComposingPreferencesModel::setAnalyzeForChordFunction(bool value)
{
    if (analyzeForChordFunction() == value) {
        return;
    }
    analysisConfig()->setAnalyzeForChordFunction(value);
    emit analyzeForChordFunctionChanged();
}

void ComposingPreferencesModel::setAnalysisAlternatives(int count)
{
    if (analysisAlternatives() == count) {
        return;
    }
    analysisConfig()->setAnalysisAlternatives(count);
    emit analysisAlternativesChanged();
}

void ComposingPreferencesModel::setTuningSystemKey(const QString& key)
{
    if (tuningSystemKey() == key) {
        return;
    }
    analysisConfig()->setTuningSystemKey(key.toStdString());
    emit tuningSystemKeyChanged();
}

void ComposingPreferencesModel::setTonicAnchoredTuning(bool value)
{
    if (tonicAnchoredTuning() == value) {
        return;
    }
    analysisConfig()->setTonicAnchoredTuning(value);
    emit tonicAnchoredTuningChanged();
}

void ComposingPreferencesModel::setTuningMode(int mode)
{
    const auto typedMode = static_cast<mu::composing::intonation::TuningMode>(mode);
    if (analysisConfig()->tuningMode() == typedMode) {
        return;
    }
    analysisConfig()->setTuningMode(typedMode);
    emit tuningModeChanged();
}

void ComposingPreferencesModel::setAllowSplitSlurOfSustainedEvents(bool value)
{
    if (allowSplitSlurOfSustainedEvents() == value) {
        return;
    }
    analysisConfig()->setAllowSplitSlurOfSustainedEvents(value);
    emit allowSplitSlurOfSustainedEventsChanged();
}

void ComposingPreferencesModel::setMinimizeTuningDeviation(bool value)
{
    if (minimizeTuningDeviation() == value) {
        return;
    }
    analysisConfig()->setMinimizeTuningDeviation(value);
    emit minimizeTuningDeviationChanged();
}

void ComposingPreferencesModel::setAnnotateTuningOffsets(bool value)
{
    if (annotateTuningOffsets() == value) {
        return;
    }
    analysisConfig()->setAnnotateTuningOffsets(value);
    emit annotateTuningOffsetsChanged();
}

void ComposingPreferencesModel::setAnnotateDriftAtBoundaries(bool value)
{
    if (annotateDriftAtBoundaries() == value) {
        return;
    }
    analysisConfig()->setAnnotateDriftAtBoundaries(value);
    emit annotateDriftAtBoundariesChanged();
}

void ComposingPreferencesModel::setChordStaffWriteChordSymbols(bool value)
{
    if (chordStaffWriteChordSymbols() == value) { return; }
    chordStaffConfig()->setChordStaffWriteChordSymbols(value);
    emit chordStaffWriteChordSymbolsChanged();
}

void ComposingPreferencesModel::setChordStaffFunctionNotation(const QString& value)
{
    if (chordStaffFunctionNotation() == value) { return; }
    chordStaffConfig()->setChordStaffFunctionNotation(value.toStdString());
    emit chordStaffFunctionNotationChanged();
}

void ComposingPreferencesModel::setChordStaffWriteKeyAnnotations(bool value)
{
    if (chordStaffWriteKeyAnnotations() == value) { return; }
    chordStaffConfig()->setChordStaffWriteKeyAnnotations(value);
    emit chordStaffWriteKeyAnnotationsChanged();
}

void ComposingPreferencesModel::setChordStaffHighlightNonDiatonic(bool value)
{
    if (chordStaffHighlightNonDiatonic() == value) { return; }
    chordStaffConfig()->setChordStaffHighlightNonDiatonic(value);
    emit chordStaffHighlightNonDiatonicChanged();
}

void ComposingPreferencesModel::setChordStaffWriteCadenceMarkers(bool value)
{
    if (chordStaffWriteCadenceMarkers() == value) { return; }
    chordStaffConfig()->setChordStaffWriteCadenceMarkers(value);
    emit chordStaffWriteCadenceMarkersChanged();
}

void ComposingPreferencesModel::setShowKeyModeInStatusBar(bool value)
{
    if (showKeyModeInStatusBar() == value) {
        return;
    }
    analysisConfig()->setShowKeyModeInStatusBar(value);
    emit showKeyModeInStatusBarChanged();
}

void ComposingPreferencesModel::setShowChordSymbolsInStatusBar(bool value)
{
    if (showChordSymbolsInStatusBar() == value) {
        return;
    }
    analysisConfig()->setShowChordSymbolsInStatusBar(value);
    emit showChordSymbolsInStatusBarChanged();
}

void ComposingPreferencesModel::setShowRomanNumeralsInStatusBar(bool value)
{
    if (showRomanNumeralsInStatusBar() == value) {
        return;
    }
    analysisConfig()->setShowRomanNumeralsInStatusBar(value);
    emit showRomanNumeralsInStatusBarChanged();
}

void ComposingPreferencesModel::setShowNashvilleNumbersInStatusBar(bool value)
{
    if (showNashvilleNumbersInStatusBar() == value) {
        return;
    }
    analysisConfig()->setShowNashvilleNumbersInStatusBar(value);
    emit showNashvilleNumbersInStatusBarChanged();
}
