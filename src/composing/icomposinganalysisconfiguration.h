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
#include <vector>
#include "modularity/imoduleinterface.h"
#include "async/notification.h"
#include "composing/analysis/key/modepriorpresets.h"   // ModePriorPreset, modePriorPresets()
#include "composing/intonation/tuning_system.h"        // TuningMode

namespace mu::composing::analysis::joint {
enum class BoundedSpanStopTest;    // defined, with their values' meanings, in
enum class BoundedSpanEmptyStep;   // composing/analysis/joint/jointboundedspan.h
}

namespace mu::composing {

/// Settings required by the analysis bridge, context menu, and status bar.
/// Does NOT include chord-staff (implode) output settings.
/// This is the interface a clean-branch submission exposes.
class IComposingAnalysisConfiguration : MODULE_GLOBAL_INTERFACE
{
    INTERFACE_ID(IComposingAnalysisConfiguration)

public:
    virtual ~IComposingAnalysisConfiguration() = default;

    // ── Analysis behaviour ───────────────────────────────────────────────────

    virtual bool analyzeForChordSymbols() const = 0;
    virtual void setAnalyzeForChordSymbols(bool value) = 0;
    virtual muse::async::Notification analyzeForChordSymbolsChanged() const = 0;

    virtual bool analyzeForChordFunction() const = 0;
    virtual void setAnalyzeForChordFunction(bool value) = 0;
    virtual muse::async::Notification analyzeForChordFunctionChanged() const = 0;

    virtual bool inferKeyMode() const = 0;
    virtual void setInferKeyMode(bool value) = 0;
    virtual muse::async::Notification inferKeyModeChanged() const = 0;

    /// Number of alternative chord interpretations to show (1–3).
    virtual int analysisAlternatives() const = 0;
    virtual void setAnalysisAlternatives(int count) = 0;
    virtual muse::async::Notification analysisAlternativesChanged() const = 0;

    /// Tuning system key (e.g. "equal", "just").
    virtual std::string tuningSystemKey() const = 0;
    virtual void setTuningSystemKey(const std::string& key) = 0;
    virtual muse::async::Notification tuningSystemKeyChanged() const = 0;

    virtual bool tonicAnchoredTuning() const = 0;
    virtual void setTonicAnchoredTuning(bool value) = 0;
    virtual muse::async::Notification tonicAnchoredTuningChanged() const = 0;

    /// High-level tuning behavior mode (TonicAnchored or FreeDrift).
    /// Default: TonicAnchored (preserves pre-2.7 behavior).
    virtual mu::composing::intonation::TuningMode tuningMode() const = 0;
    virtual void setTuningMode(mu::composing::intonation::TuningMode mode) = 0;
    virtual muse::async::Notification tuningModeChanged() const = 0;

    /// When true, region retuning may rewrite sustained events with
    /// split-and-slur, including converting existing tie boundaries into slurs
    /// when the continuation needs an independent playback event.
    /// Default: true, matching existing sustained-note behavior.
    virtual bool allowSplitSlurOfSustainedEvents() const = 0;
    virtual void setAllowSplitSlurOfSustainedEvents(bool value) = 0;
    virtual muse::async::Notification allowSplitSlurOfSustainedEventsChanged() const = 0;

    virtual bool minimizeTuningDeviation() const = 0;
    virtual void setMinimizeTuningDeviation(bool value) = 0;
    virtual muse::async::Notification minimizeTuningDeviationChanged() const = 0;

    virtual bool annotateTuningOffsets() const = 0;
    virtual void setAnnotateTuningOffsets(bool value) = 0;
    virtual muse::async::Notification annotateTuningOffsetsChanged() const = 0;

    /// When true and tuningMode is FreeDrift, insert a StaffText at each
    /// harmonic region boundary showing the accumulated pitch drift in cents
    /// (e.g. "d=+3").  Independent of annotateTuningOffsets.
    virtual bool annotateDriftAtBoundaries() const = 0;
    virtual void setAnnotateDriftAtBoundaries(bool value) = 0;
    virtual muse::async::Notification annotateDriftAtBoundariesChanged() const = 0;

    /// When true, harmonic boundary detection uses Jaccard distance on quarter-note
    /// windows and chord analysis uses pitch evidence accumulated across the full
    /// region (§4.1c).  When false, the legacy per-tick bitset path is used.
    virtual bool useRegionalAccumulation() const = 0;
    virtual void setUseRegionalAccumulation(bool value) = 0;
    virtual muse::async::Notification useRegionalAccumulationChanged() const = 0;

    /// Jaccard distance threshold for Pass 2 onset-only sub-boundary detection.
    /// Lower = more boundaries inserted. Range: 0.1–0.6. Default: 0.25.
    virtual double onsetBoundaryThreshold() const = 0;
    virtual void setOnsetBoundaryThreshold(double value) = 0;
    virtual muse::async::Notification onsetBoundaryThresholdChanged() const = 0;

    /// Minimum normalized confidence required before chord-track key annotations
    /// show a specific mode suffix (e.g. Dor, harm) instead of falling back to
    /// the broader major/minor class for the inferred tonic.
    /// Range: 0.0-1.0. Default: 0.35.
    virtual double modeNameConfidenceThreshold() const = 0;
    virtual void setModeNameConfidenceThreshold(double value) = 0;
    virtual muse::async::Notification modeNameConfidenceThresholdChanged() const = 0;

    /// Minimum region duration in quarter-note beats before chord-track
    /// annotations are emitted for that region. Prevents very short
    /// tonicizations and suspensions from creating visual noise.
    /// Range: 0.0-4.0. Default: 0.5.
    virtual double minimumDisplayDurationBeats() const = 0;
    virtual void setMinimumDisplayDurationBeats(double value) = 0;
    virtual muse::async::Notification minimumDisplayDurationBeatsChanged() const = 0;

    /// Minimum duration in quarter-note beats that a new key inference must
    /// remain stable before a key annotation is written to the chord track.
    /// The analyzer may still update internally before this threshold is met.
    /// Range: 2.0-16.0. Default: 8.0.
    virtual double minKeyStabilityBeats() const = 0;
    virtual void setMinKeyStabilityBeats(double value) = 0;
    virtual muse::async::Notification minKeyStabilityBeatsChanged() const = 0;

    /// INTERNAL MIGRATION SWITCH (default TRUE since the user-ratified switch of
    /// 2026-07-27; NO settings UI). When true (the default), the notation path
    /// derives its analysis from the joint estimator's A-native notation record
    /// (jointnotationproducer / the notation output-surface contract) — this is
    /// the production notation analysis. Explicit false selects the LEGACY
    /// analyzeHarmonicRhythm/analyzeChord path, which is still compiled and
    /// dormant. Both paths are compiled; this flag — and the whole legacy branch
    /// it selects against — RETIRES together at the OI-180 retirement map; it is
    /// not a permanent user preference.
    virtual bool useJointNotationRecord() const = 0;
    virtual void setUseJointNotationRecord(bool value) = 0;
    virtual muse::async::Notification useJointNotationRecordChanged() const = 0;

    // ── The bounded span: how far a selection's analysis grows (D-030, D-035) ──
    // The four settings of joint::BoundedSpanSettings (jointboundedspan.h, which says what each value does).
    // INTERNAL: no settings UI. The status bar's passage request reads these settings. The defaults were ruled on
    // 2026-12-25 at 11:58 and are provisional until step 7 of the fix plan. The two setters in bars refuse a value
    // that is not one of the alternatives; a stored value is not checked here, but the loop refuses settings that are
    // not alternatives.

    /// When the reading inside the selection counts as settled: A (two equal steps in a row) or B (three).
    virtual analysis::joint::BoundedSpanStopTest boundedSpanStopTest() const = 0;
    virtual void setBoundedSpanStopTest(analysis::joint::BoundedSpanStopTest value) = 0;
    virtual muse::async::Notification boundedSpanStopTestChanged() const = 0;

    /// Bars of music added on each side per step: 1 or 2.
    virtual int boundedSpanStepBars() const = 0;
    virtual void setBoundedSpanStepBars(int value) = 0;
    virtual muse::async::Notification boundedSpanStepBarsChanged() const = 0;

    /// What a step whose analysis gives nothing does: E1 (count again), E2 (skip it) or E3 (stop there).
    virtual analysis::joint::BoundedSpanEmptyStep boundedSpanEmptyStep() const = 0;
    virtual void setBoundedSpanEmptyStep(analysis::joint::BoundedSpanEmptyStep value) = 0;
    virtual muse::async::Notification boundedSpanEmptyStepChanged() const = 0;

    /// The most bars added on each side: 8, 16 or 32.
    virtual int boundedSpanLimitBars() const = 0;
    virtual void setBoundedSpanLimitBars(int value) = 0;
    virtual muse::async::Notification boundedSpanLimitBarsChanged() const = 0;

    // ── Status-bar display ───────────────────────────────────────────────────

    virtual bool showKeyModeInStatusBar() const = 0;
    virtual void setShowKeyModeInStatusBar(bool value) = 0;
    virtual muse::async::Notification showKeyModeInStatusBarChanged() const = 0;

    virtual bool showChordSymbolsInStatusBar() const = 0;
    virtual void setShowChordSymbolsInStatusBar(bool value) = 0;
    virtual muse::async::Notification showChordSymbolsInStatusBarChanged() const = 0;

    virtual bool showRomanNumeralsInStatusBar() const = 0;
    virtual void setShowRomanNumeralsInStatusBar(bool value) = 0;
    virtual muse::async::Notification showRomanNumeralsInStatusBarChanged() const = 0;

    virtual bool showNashvilleNumbersInStatusBar() const = 0;
    virtual void setShowNashvilleNumbersInStatusBar(bool value) = 0;
    virtual muse::async::Notification showNashvilleNumbersInStatusBarChanged() const = 0;

    // ── Mode priors (21 independent values, one per mode) ───────────────────
    // Diatonic
    virtual double modePriorIonian() const = 0;
    virtual void setModePriorIonian(double value) = 0;
    virtual muse::async::Notification modePriorIonianChanged() const = 0;

    virtual double modePriorDorian() const = 0;
    virtual void setModePriorDorian(double value) = 0;
    virtual muse::async::Notification modePriorDorianChanged() const = 0;

    virtual double modePriorPhrygian() const = 0;
    virtual void setModePriorPhrygian(double value) = 0;
    virtual muse::async::Notification modePriorPhrygianChanged() const = 0;

    virtual double modePriorLydian() const = 0;
    virtual void setModePriorLydian(double value) = 0;
    virtual muse::async::Notification modePriorLydianChanged() const = 0;

    virtual double modePriorMixolydian() const = 0;
    virtual void setModePriorMixolydian(double value) = 0;
    virtual muse::async::Notification modePriorMixolydianChanged() const = 0;

    virtual double modePriorAeolian() const = 0;
    virtual void setModePriorAeolian(double value) = 0;
    virtual muse::async::Notification modePriorAeolianChanged() const = 0;

    virtual double modePriorLocrian() const = 0;
    virtual void setModePriorLocrian(double value) = 0;
    virtual muse::async::Notification modePriorLocrianChanged() const = 0;

    // Melodic minor family
    virtual double modePriorMelodicMinor() const = 0;
    virtual void setModePriorMelodicMinor(double value) = 0;
    virtual muse::async::Notification modePriorMelodicMinorChanged() const = 0;

    virtual double modePriorDorianB2() const = 0;
    virtual void setModePriorDorianB2(double value) = 0;
    virtual muse::async::Notification modePriorDorianB2Changed() const = 0;

    virtual double modePriorLydianAugmented() const = 0;
    virtual void setModePriorLydianAugmented(double value) = 0;
    virtual muse::async::Notification modePriorLydianAugmentedChanged() const = 0;

    virtual double modePriorLydianDominant() const = 0;
    virtual void setModePriorLydianDominant(double value) = 0;
    virtual muse::async::Notification modePriorLydianDominantChanged() const = 0;

    virtual double modePriorMixolydianB6() const = 0;
    virtual void setModePriorMixolydianB6(double value) = 0;
    virtual muse::async::Notification modePriorMixolydianB6Changed() const = 0;

    virtual double modePriorAeolianB5() const = 0;
    virtual void setModePriorAeolianB5(double value) = 0;
    virtual muse::async::Notification modePriorAeolianB5Changed() const = 0;

    virtual double modePriorAltered() const = 0;
    virtual void setModePriorAltered(double value) = 0;
    virtual muse::async::Notification modePriorAlteredChanged() const = 0;

    // Harmonic minor family
    virtual double modePriorHarmonicMinor() const = 0;
    virtual void setModePriorHarmonicMinor(double value) = 0;
    virtual muse::async::Notification modePriorHarmonicMinorChanged() const = 0;

    virtual double modePriorLocrianSharp6() const = 0;
    virtual void setModePriorLocrianSharp6(double value) = 0;
    virtual muse::async::Notification modePriorLocrianSharp6Changed() const = 0;

    virtual double modePriorIonianSharp5() const = 0;
    virtual void setModePriorIonianSharp5(double value) = 0;
    virtual muse::async::Notification modePriorIonianSharp5Changed() const = 0;

    virtual double modePriorDorianSharp4() const = 0;
    virtual void setModePriorDorianSharp4(double value) = 0;
    virtual muse::async::Notification modePriorDorianSharp4Changed() const = 0;

    virtual double modePriorPhrygianDominant() const = 0;
    virtual void setModePriorPhrygianDominant(double value) = 0;
    virtual muse::async::Notification modePriorPhrygianDominantChanged() const = 0;

    virtual double modePriorLydianSharp2() const = 0;
    virtual void setModePriorLydianSharp2(double value) = 0;
    virtual muse::async::Notification modePriorLydianSharp2Changed() const = 0;

    virtual double modePriorAlteredDomBB7() const = 0;
    virtual void setModePriorAlteredDomBB7(double value) = 0;
    virtual muse::async::Notification modePriorAlteredDomBB7Changed() const = 0;

    // ── Preset helpers ───────────────────────────────────────────────────────

    /// Apply all 21 mode priors from the named preset.
    /// name must be one of the names returned by modePriorPresets(); unknown
    /// names are ignored.  Emits individual modePriorXxxChanged notifications.
    virtual void applyModePriorPreset(const std::string& name) = 0;

    /// Return the name of the currently matching preset, or empty string if
    /// the current settings do not exactly match any built-in preset.
    virtual std::string currentModePriorPreset() const = 0;
};

} // namespace mu::composing
