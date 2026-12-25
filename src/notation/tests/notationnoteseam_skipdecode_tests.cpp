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

// ── The status bar skips the decode when nothing is shown (OI-387, remedy 2; the fix plan's run 7, P2) ─
//
// harmonicAnnotation (the status-bar text of a selected note) used to decode the whole score (one
// produceNotationRecord through the note seam, record arm) before it read any display preference. When
// the preferences show neither the key nor any chord line, its text is "" whatever the reading is, so
// nothing is analyzed there. Since run 13 of the fix plan (piece S) it analyzes the note's passage and never
// the whole score. These tests count whole-score produces with joint::notationRecordProduceCount() and
// passage requests with joint::notationRecordSpanProduceCount(), and pin:
//   1. nothing shown (three preference sets): the text is "" and neither count rises;
//   2. something shown (the key only; chord symbols only; Roman numerals only; Nashville numbers only): the
//      text is not empty, the whole-score count stays, and the passage count rises at every query; the record
//      cache still serves the note seam's other callers: one whole-score produce for two queries;
//   3. a shown result is unchanged by a skipped call: the status-bar text, and the tuning "Tune as" gives
//      (applyTuningAtNote, just intonation), equal those of a run with no skipped call. Both are printed in
//      "[ NOTE     ]" lines so that the lines of a build before the change can be compared with those after;
//   4. (DISABLED) the timing of one status-bar query, nothing shown and something shown, cold, on a large
//      score whose absolute path is in the environment variable MS_P2_TIMING_SCORE.
// Every preference a test sets is restored on scope exit.

#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <memory>
#include <set>
#include <string>
#include <vector>

#include <gtest/gtest.h>

#include "global/types/translatablestring.h"
#include "modularity/ioc.h"

#include "composing/icomposinganalysisconfiguration.h"
#include "composing/analysis/joint/jointnotationproducer.h"   // notationRecordProduceCount
#include "composing/intonation/tuning_system.h"              // TuningRegistry, TuningSystem

#include "engraving/dom/chord.h"
#include "engraving/dom/chordrest.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/note.h"
#include "engraving/dom/segment.h"

#include "engraving/tests/utils/scorerw.h"

#include "notation/internal/notationcomposingbridge.h"   // harmonicAnnotation, chordTrackExcludeStaves
#include "notation/internal/notationtuningbridge.h"      // applyTuningAtNote

#include "test_helpers.h"

using namespace mu::engraving;

namespace joint = mu::composing::analysis::joint;

namespace {

// A fixture the record arm decodes to a non-empty record (the one notationnoteseam_recordcache_tests.cpp uses).
const String kFixture = u"harmony_pinning_i_iv_v_i.mscx";

// The status-bar display preferences harmonicAnnotation reads.
struct Display {
    bool analyzeSymbols;
    bool analyzeFunction;
    bool showKey;
    bool showSymbols;
    bool showRoman;
    bool showNashville;
    int alternatives;
    const char* name;
};

// Neither the key nor any chord line can be shown.
const Display kNothingShown[] = {
    { true,  true,  false, false, false, false, 3, "every status-bar format off" },
    { false, false, false, true,  true,  true,  3, "no chord analysis, key not shown" },
    { true,  true,  false, true,  true,  true,  0, "no alternative, key not shown" },
};

// One part shown each.
const Display kSomethingShown[] = {
    { false, false, true,  false, false, false, 3, "the key only" },
    { true,  false, false, true,  false, false, 3, "chord symbols only" },
    { false, true,  false, false, true,  false, 3, "Roman numerals only" },
    { false, true,  false, false, false, true,  3, "Nashville numbers only" },
};

// The shown preferences of test 3: the key, chord symbols and Roman numerals, three alternatives.
const Display kShown = { true, true, true, true, true, false, 3, "key, chord symbols, Roman numerals" };

// RAII: the record arm ON and the tuning settings of test 3; every value a test may set is saved here and
// restored on scope exit, and the note seam's record cache is flushed on entry and on exit.
class SkipDecodeConfig
{
public:
    SkipDecodeConfig()
    {
        if (!m_cfg) {
            return;
        }
        m_regional       = m_cfg->useRegionalAccumulation();
        m_record         = m_cfg->useJointNotationRecord();
        m_analyzeSymbols = m_cfg->analyzeForChordSymbols();
        m_analyzeFunc    = m_cfg->analyzeForChordFunction();
        m_showKey        = m_cfg->showKeyModeInStatusBar();
        m_showSymbols    = m_cfg->showChordSymbolsInStatusBar();
        m_showRoman      = m_cfg->showRomanNumeralsInStatusBar();
        m_showNashville  = m_cfg->showNashvilleNumbersInStatusBar();
        m_alternatives   = m_cfg->analysisAlternatives();
        m_tonicAnchored  = m_cfg->tonicAnchoredTuning();
        m_minimize       = m_cfg->minimizeTuningDeviation();
        m_annotate       = m_cfg->annotateTuningOffsets();

        m_cfg->setUseRegionalAccumulation(true);
        m_cfg->setUseJointNotationRecord(true);
        m_cfg->setTonicAnchoredTuning(true);
        m_cfg->setMinimizeTuningDeviation(false);
        m_cfg->setAnnotateTuningOffsets(false);
        mu::notation::clearHarmonicDecodeCacheForTesting();
    }

    ~SkipDecodeConfig()
    {
        mu::notation::clearHarmonicDecodeCacheForTesting();
        if (!m_cfg) {
            return;
        }
        m_cfg->setUseRegionalAccumulation(m_regional);
        m_cfg->setUseJointNotationRecord(m_record);
        m_cfg->setAnalyzeForChordSymbols(m_analyzeSymbols);
        m_cfg->setAnalyzeForChordFunction(m_analyzeFunc);
        m_cfg->setShowKeyModeInStatusBar(m_showKey);
        m_cfg->setShowChordSymbolsInStatusBar(m_showSymbols);
        m_cfg->setShowRomanNumeralsInStatusBar(m_showRoman);
        m_cfg->setShowNashvilleNumbersInStatusBar(m_showNashville);
        m_cfg->setAnalysisAlternatives(m_alternatives);
        m_cfg->setTonicAnchoredTuning(m_tonicAnchored);
        m_cfg->setMinimizeTuningDeviation(m_minimize);
        m_cfg->setAnnotateTuningOffsets(m_annotate);
    }

    bool ok() const { return m_cfg != nullptr; }

    void apply(const Display& d)
    {
        m_cfg->setAnalyzeForChordSymbols(d.analyzeSymbols);
        m_cfg->setAnalyzeForChordFunction(d.analyzeFunction);
        m_cfg->setShowKeyModeInStatusBar(d.showKey);
        m_cfg->setShowChordSymbolsInStatusBar(d.showSymbols);
        m_cfg->setShowRomanNumeralsInStatusBar(d.showRoman);
        m_cfg->setShowNashvilleNumbersInStatusBar(d.showNashville);
        m_cfg->setAnalysisAlternatives(d.alternatives);
    }

private:
    std::shared_ptr<mu::composing::IComposingAnalysisConfiguration> m_cfg { analysisConfig() };
    bool m_regional = true;
    bool m_record = false;
    bool m_analyzeSymbols = true;
    bool m_analyzeFunc = true;
    bool m_showKey = true;
    bool m_showSymbols = true;
    bool m_showRoman = true;
    bool m_showNashville = false;
    int m_alternatives = 3;
    bool m_tonicAnchored = true;
    bool m_minimize = false;
    bool m_annotate = false;
};

std::uint64_t produces()
{
    return joint::notationRecordProduceCount();
}

// The first note at each chord-bearing tick of the analyzed (not excluded) staves, in tick order.
std::vector<Note*> analyzedNotes(MasterScore* score)
{
    const std::set<size_t> exclude = mu::notation::chordTrackExcludeStaves(score);
    std::vector<Note*> out;
    std::set<int> seenTicks;
    for (Segment* seg = score->firstSegment(SegmentType::ChordRest); seg;
         seg = seg->next1(SegmentType::ChordRest)) {
        for (track_idx_t t = 0; t < score->ntracks(); ++t) {
            if (exclude.count(static_cast<size_t>(track2staff(t))) != 0) {
                continue;
            }
            ChordRest* cr = seg->cr(t);
            if (!cr || !cr->isChord() || toChord(cr)->notes().empty()) {
                continue;
            }
            if (seenTicks.insert(seg->tick().ticks()).second) {
                out.push_back(toChord(cr)->notes().front());
            }
        }
    }
    return out;
}

// The note the tests select: the one in the middle of the analyzed notes.
Note* middleNote(MasterScore* score)
{
    const std::vector<Note*> notes = analyzedNotes(score);
    return notes.empty() ? nullptr : notes[notes.size() / 2];
}

// Every note's tuning, in segment, track and chord order.
struct TunedNote {
    int tick;
    int track;
    int pitch;
    double tuning;
};

std::vector<TunedNote> allTunings(MasterScore* score)
{
    std::vector<TunedNote> out;
    for (Segment* seg = score->firstSegment(SegmentType::ChordRest); seg;
         seg = seg->next1(SegmentType::ChordRest)) {
        for (track_idx_t t = 0; t < score->ntracks(); ++t) {
            ChordRest* cr = seg->cr(t);
            if (!cr || !cr->isChord()) {
                continue;
            }
            for (const Note* n : toChord(cr)->notes()) {
                out.push_back({ seg->tick().ticks(), static_cast<int>(t), n->pitch(), n->tuning() });
            }
        }
    }
    return out;
}

std::string exact(double v)
{
    char buf[64];
    std::snprintf(buf, sizeof(buf), "%.17g", v);
    return buf;
}

// "Tune as" on the middle note of a freshly loaded fixture, as NotationInteraction::addAnalyzedTuning does
// (one command around applyTuningAtNote). When `skippedCallFirst`, a status-bar query with nothing shown is
// made first. Returns every note's tuning afterwards; `applied` is applyTuningAtNote's result.
std::vector<TunedNote> tuneMiddleNote(SkipDecodeConfig& config, bool skippedCallFirst, bool& applied, int& tick)
{
    const mu::composing::intonation::TuningSystem* just = mu::composing::intonation::TuningRegistry::byKey("just");
    EXPECT_TRUE(just);
    MasterScore* score = ScoreRW::readScore(kFixture);
    EXPECT_TRUE(score);
    if (!just || !score) {
        applied = false;
        return {};
    }
    Note* note = middleNote(score);
    EXPECT_TRUE(note);
    if (!note) {
        delete score;
        applied = false;
        return {};
    }
    tick = note->tick().ticks();

    mu::notation::clearHarmonicDecodeCacheForTesting();
    if (skippedCallFirst) {
        config.apply(kNothingShown[0]);
        EXPECT_EQ(mu::notation::harmonicAnnotation(note), "");
    }
    config.apply(kShown);

    score->startCmd(muse::TranslatableString::untranslatable("status bar skip decode test: tune as"));
    applied = mu::notation::applyTuningAtNote(note, *just);
    score->endCmd();

    std::vector<TunedNote> tunings = allTunings(score);
    delete score;
    return tunings;
}

} // namespace

class NotationNoteSeamSkipDecode : public ::testing::Test {};

// ── 1. nothing shown: "" and no produce ──────────────────────────────────────────────────────────────
TEST_F(NotationNoteSeamSkipDecode, NothingShownDoesNotDecode)
{
    SkipDecodeConfig config;
    ASSERT_TRUE(config.ok()) << "IComposingAnalysisConfiguration not registered";

    MasterScore* score = ScoreRW::readScore(kFixture);
    ASSERT_TRUE(score);
    Note* note = middleNote(score);
    ASSERT_TRUE(note);

    for (const Display& d : kNothingShown) {
        config.apply(d);
        mu::notation::clearHarmonicDecodeCacheForTesting();
        const std::uint64_t c0 = produces();
        const std::uint64_t s0 = joint::notationRecordSpanProduceCount();
        const std::string text = mu::notation::harmonicAnnotation(note);
        EXPECT_EQ(text, "") << d.name;
        EXPECT_EQ(produces() - c0, 0u) << d.name << ": the status bar decoded although nothing is shown";
        EXPECT_EQ(joint::notationRecordSpanProduceCount() - s0, 0u)
            << d.name << ": the status bar analyzed a passage although nothing is shown";
    }

    delete score;
}

// ── 2. something shown: the passage is analyzed, the whole score never; the cache serves the other callers ─
TEST_F(NotationNoteSeamSkipDecode, SomethingShownDecodesAsBefore)
{
    SkipDecodeConfig config;
    ASSERT_TRUE(config.ok()) << "IComposingAnalysisConfiguration not registered";

    MasterScore* score = ScoreRW::readScore(kFixture);
    ASSERT_TRUE(score);
    const std::vector<Note*> notes = analyzedNotes(score);
    ASSERT_GE(notes.size(), 2u);

    for (const Display& d : kSomethingShown) {
        config.apply(d);
        mu::notation::clearHarmonicDecodeCacheForTesting();
        const std::uint64_t c0 = produces();
        for (const Note* note : { notes.front(), notes.back() }) {
            const std::uint64_t s0 = joint::notationRecordSpanProduceCount();
            EXPECT_FALSE(mu::notation::harmonicAnnotation(note).empty()) << d.name;
            EXPECT_GT(joint::notationRecordSpanProduceCount(), s0) << d.name << ": the note's passage is analyzed";
            EXPECT_EQ(produces() - c0, 0u) << d.name << ": the status bar produces no whole-score record";
        }
        EXPECT_FALSE(mu::notation::analyzeNoteHarmonicContextDetails(notes.front()).chordResults.empty()) << d.name;
        EXPECT_EQ(produces() - c0, 1u) << d.name << ": the first other query on a cold cache produces once";
        EXPECT_FALSE(mu::notation::analyzeNoteHarmonicContextDetails(notes.back()).chordResults.empty()) << d.name;
        EXPECT_EQ(produces() - c0, 1u) << d.name << ": a second one on the same score is served from the cache";
    }

    delete score;
}

// ── 3. a shown result is unchanged by a skipped call: the status-bar text and one note's tuning ─────
TEST_F(NotationNoteSeamSkipDecode, ShownResultUnchangedBySkippedCall)
{
    SkipDecodeConfig config;
    ASSERT_TRUE(config.ok()) << "IComposingAnalysisConfiguration not registered";

    // (a) the status-bar text
    MasterScore* score = ScoreRW::readScore(kFixture);
    ASSERT_TRUE(score);
    Note* note = middleNote(score);
    ASSERT_TRUE(note);

    config.apply(kShown);
    mu::notation::clearHarmonicDecodeCacheForTesting();
    const std::string reference = mu::notation::harmonicAnnotation(note);
    EXPECT_FALSE(reference.empty());

    mu::notation::clearHarmonicDecodeCacheForTesting();
    config.apply(kNothingShown[0]);
    EXPECT_EQ(mu::notation::harmonicAnnotation(note), "");
    config.apply(kShown);
    const std::string afterSkip = mu::notation::harmonicAnnotation(note);
    EXPECT_EQ(afterSkip, reference) << "a skipped call changed the status-bar text shown next";

    std::cout << "[ NOTE     ] status bar skip decode: shown text at tick " << note->tick().ticks() << ": "
              << reference << std::endl;
    delete score;

    // (b) the tuning "Tune as" gives on the same note, with and without a skipped call first
    bool appliedPlain = false;
    bool appliedAfterSkip = false;
    int tickPlain = -1;
    int tickAfterSkip = -1;
    const std::vector<TunedNote> plain = tuneMiddleNote(config, /*skippedCallFirst=*/ false, appliedPlain, tickPlain);
    const std::vector<TunedNote> afterSkipTuning
        = tuneMiddleNote(config, /*skippedCallFirst=*/ true, appliedAfterSkip, tickAfterSkip);
    EXPECT_TRUE(appliedPlain) << "Tune as applied no tuning on the fixture";
    EXPECT_EQ(appliedAfterSkip, appliedPlain);
    EXPECT_EQ(tickAfterSkip, tickPlain);
    ASSERT_EQ(afterSkipTuning.size(), plain.size());
    for (size_t i = 0; i < plain.size(); ++i) {
        EXPECT_EQ(afterSkipTuning[i].tick, plain[i].tick);
        EXPECT_EQ(afterSkipTuning[i].track, plain[i].track);
        EXPECT_EQ(afterSkipTuning[i].pitch, plain[i].pitch);
        EXPECT_EQ(afterSkipTuning[i].tuning, plain[i].tuning)
            << "tick " << plain[i].tick << " track " << plain[i].track << " pitch " << plain[i].pitch;
    }
    for (const TunedNote& tn : plain) {
        if (tn.tick == tickPlain) {
            std::cout << "[ NOTE     ] status bar skip decode: tuning at tick " << tn.tick << " track " << tn.track
                      << " pitch " << tn.pitch << ": " << exact(tn.tuning) << std::endl;
        }
    }
}

// ── 4. timing (DISABLED): one status-bar query, cold, nothing shown and something shown ─────────────
//   MS_P2_TIMING_SCORE=<absolute path to a large .mscx> notation_tests.exe --gtest_also_run_disabled_tests
//       --gtest_filter=NotationNoteSeamSkipDecode.DISABLED_StatusBarQueryTimingOnLargeScore
TEST_F(NotationNoteSeamSkipDecode, DISABLED_StatusBarQueryTimingOnLargeScore)
{
    const char* path = std::getenv("MS_P2_TIMING_SCORE");
    if (!path || !*path) {
        GTEST_SKIP() << "MS_P2_TIMING_SCORE (the absolute path of a large score) is not set";
    }

    SkipDecodeConfig config;
    ASSERT_TRUE(config.ok()) << "IComposingAnalysisConfiguration not registered";

    MasterScore* score = ScoreRW::readScore(muse::String::fromStdString(std::string(path)),
                                            /*isAbsolutePath=*/ true);
    ASSERT_TRUE(score) << "failed to read " << path;
    Note* note = middleNote(score);
    ASSERT_TRUE(note);

    struct Case { const Display* display; const char* label; };
    const Case cases[] = { { &kNothingShown[0], "nothing shown" }, { &kShown, "shown (key, symbols, Roman)" } };
    for (const Case& c : cases) {
        config.apply(*c.display);
        mu::notation::clearHarmonicDecodeCacheForTesting();
        const std::uint64_t c0 = produces();
        const auto t0 = std::chrono::steady_clock::now();
        const std::string text = mu::notation::harmonicAnnotation(note);
        const auto t1 = std::chrono::steady_clock::now();
        const double ms = std::chrono::duration<double, std::milli>(t1 - t0).count();
        std::cout << "[ TIMING   ] status bar, " << c.label << ", cold cache: " << ms << " ms, produces "
                  << (produces() - c0) << ", text length " << text.size() << ", score " << path << std::endl;
    }

    delete score;
}
