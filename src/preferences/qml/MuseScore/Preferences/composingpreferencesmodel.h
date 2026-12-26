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

#include <qqmlintegration.h>
#include <QObject>

#include "modularity/ioc.h"
#include "async/asyncable.h"

#include "composing/icomposinganalysisconfiguration.h"
#include "composing/icomposingchordstaffconfiguration.h"

namespace mu::preferences {
class ComposingPreferencesModel : public QObject, public muse::Contextable, public muse::async::Asyncable
{
    Q_OBJECT
    QML_ELEMENT;

    // Analysis behaviour
    Q_PROPERTY(bool analyzeForChordSymbols   READ analyzeForChordSymbols   WRITE setAnalyzeForChordSymbols   NOTIFY analyzeForChordSymbolsChanged)
    Q_PROPERTY(bool analyzeForChordFunction  READ analyzeForChordFunction  WRITE setAnalyzeForChordFunction  NOTIFY analyzeForChordFunctionChanged)
    Q_PROPERTY(int  analysisAlternatives     READ analysisAlternatives     WRITE setAnalysisAlternatives     NOTIFY analysisAlternativesChanged)
    Q_PROPERTY(QString tuningSystemKey       READ tuningSystemKey          WRITE setTuningSystemKey          NOTIFY tuningSystemKeyChanged)
    Q_PROPERTY(bool tonicAnchoredTuning      READ tonicAnchoredTuning      WRITE setTonicAnchoredTuning      NOTIFY tonicAnchoredTuningChanged)
    Q_PROPERTY(int  tuningMode               READ tuningMode               WRITE setTuningMode               NOTIFY tuningModeChanged)
    Q_PROPERTY(bool allowSplitSlurOfSustainedEvents READ allowSplitSlurOfSustainedEvents WRITE setAllowSplitSlurOfSustainedEvents NOTIFY allowSplitSlurOfSustainedEventsChanged)
    Q_PROPERTY(bool minimizeTuningDeviation  READ minimizeTuningDeviation  WRITE setMinimizeTuningDeviation  NOTIFY minimizeTuningDeviationChanged)
    Q_PROPERTY(bool annotateTuningOffsets      READ annotateTuningOffsets      WRITE setAnnotateTuningOffsets      NOTIFY annotateTuningOffsetsChanged)
    Q_PROPERTY(bool annotateDriftAtBoundaries  READ annotateDriftAtBoundaries  WRITE setAnnotateDriftAtBoundaries  NOTIFY annotateDriftAtBoundariesChanged)

    // Chord staff output
    Q_PROPERTY(bool    chordStaffWriteChordSymbols   READ chordStaffWriteChordSymbols   WRITE setChordStaffWriteChordSymbols   NOTIFY chordStaffWriteChordSymbolsChanged)
    Q_PROPERTY(QString chordStaffFunctionNotation    READ chordStaffFunctionNotation    WRITE setChordStaffFunctionNotation    NOTIFY chordStaffFunctionNotationChanged)
    Q_PROPERTY(bool    chordStaffWriteKeyAnnotations READ chordStaffWriteKeyAnnotations WRITE setChordStaffWriteKeyAnnotations NOTIFY chordStaffWriteKeyAnnotationsChanged)
    Q_PROPERTY(bool    chordStaffHighlightNonDiatonic READ chordStaffHighlightNonDiatonic WRITE setChordStaffHighlightNonDiatonic NOTIFY chordStaffHighlightNonDiatonicChanged)
    Q_PROPERTY(bool    chordStaffWriteCadenceMarkers READ chordStaffWriteCadenceMarkers WRITE setChordStaffWriteCadenceMarkers NOTIFY chordStaffWriteCadenceMarkersChanged)

    // Status-bar display
    Q_PROPERTY(bool showKeyModeInStatusBar          READ showKeyModeInStatusBar          WRITE setShowKeyModeInStatusBar          NOTIFY showKeyModeInStatusBarChanged)
    Q_PROPERTY(bool showChordSymbolsInStatusBar     READ showChordSymbolsInStatusBar     WRITE setShowChordSymbolsInStatusBar     NOTIFY showChordSymbolsInStatusBarChanged)
    Q_PROPERTY(bool showRomanNumeralsInStatusBar    READ showRomanNumeralsInStatusBar    WRITE setShowRomanNumeralsInStatusBar    NOTIFY showRomanNumeralsInStatusBarChanged)
    Q_PROPERTY(bool showNashvilleNumbersInStatusBar READ showNashvilleNumbersInStatusBar WRITE setShowNashvilleNumbersInStatusBar NOTIFY showNashvilleNumbersInStatusBarChanged)

    muse::GlobalInject<composing::IComposingAnalysisConfiguration> analysisConfig;
    muse::GlobalInject<composing::IComposingChordStaffConfiguration> chordStaffConfig;

public:
    explicit ComposingPreferencesModel(QObject* parent = nullptr);

    Q_INVOKABLE void load();

    bool analyzeForChordSymbols() const;
    bool analyzeForChordFunction() const;
    int  analysisAlternatives() const;
    QString tuningSystemKey() const;
    bool tonicAnchoredTuning() const;
    int  tuningMode() const;
    bool allowSplitSlurOfSustainedEvents() const;
    bool minimizeTuningDeviation() const;
    bool annotateTuningOffsets() const;
    bool annotateDriftAtBoundaries() const;

    bool    chordStaffWriteChordSymbols() const;
    QString chordStaffFunctionNotation() const;
    bool    chordStaffWriteKeyAnnotations() const;
    bool    chordStaffHighlightNonDiatonic() const;
    bool    chordStaffWriteCadenceMarkers() const;

    bool showKeyModeInStatusBar() const;
    bool showChordSymbolsInStatusBar() const;
    bool showRomanNumeralsInStatusBar() const;
    bool showNashvilleNumbersInStatusBar() const;

public slots:
    void setAnalyzeForChordSymbols(bool value);
    void setAnalyzeForChordFunction(bool value);
    void setAnalysisAlternatives(int count);
    void setTuningSystemKey(const QString& key);
    void setTonicAnchoredTuning(bool value);
    void setTuningMode(int mode);
    void setAllowSplitSlurOfSustainedEvents(bool value);
    void setMinimizeTuningDeviation(bool value);
    void setAnnotateTuningOffsets(bool value);
    void setAnnotateDriftAtBoundaries(bool value);

    void setChordStaffWriteChordSymbols(bool value);
    void setChordStaffFunctionNotation(const QString& value);
    void setChordStaffWriteKeyAnnotations(bool value);
    void setChordStaffHighlightNonDiatonic(bool value);
    void setChordStaffWriteCadenceMarkers(bool value);

    void setShowKeyModeInStatusBar(bool value);
    void setShowChordSymbolsInStatusBar(bool value);
    void setShowRomanNumeralsInStatusBar(bool value);
    void setShowNashvilleNumbersInStatusBar(bool value);

signals:
    void analyzeForChordSymbolsChanged();
    void analyzeForChordFunctionChanged();
    void analysisAlternativesChanged();
    void tuningSystemKeyChanged();
    void tonicAnchoredTuningChanged();
    void tuningModeChanged();
    void allowSplitSlurOfSustainedEventsChanged();
    void minimizeTuningDeviationChanged();
    void annotateTuningOffsetsChanged();
    void annotateDriftAtBoundariesChanged();

    void chordStaffWriteChordSymbolsChanged();
    void chordStaffFunctionNotationChanged();
    void chordStaffWriteKeyAnnotationsChanged();
    void chordStaffHighlightNonDiatonicChanged();
    void chordStaffWriteCadenceMarkersChanged();

    void showKeyModeInStatusBarChanged();
    void showChordSymbolsInStatusBarChanged();
    void showRomanNumeralsInStatusBarChanged();
    void showNashvilleNumbersInStatusBarChanged();

private:
    void setupConnections();
};
} // namespace mu::preferences
