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

// Readings a person checked, asked of the present analysis (the joint estimator's record). They are the four cases of
// OI-148, whose earlier forms stand in notationimplode_tests.cpp and notationinteraction_harmony_pinning_tests.cpp,
// skipped, on the old analysis (fix plan run 14, piece M). The expectations are the human ones; a case that fails is
// skipped with "xfail:" and what the analysis gives, and its expectation is not changed to that.
//
//   1. Mozart, K. 279, first movement: it opens in C major (DCML).
//   2. A made score of four chords in C major: I IV V I, and 1 4 5 1 in Nashville numbers.
//   3. Corelli, op. 1 no. 8, fourth movement: the cadences DCML marks, a half cadence in bar 8 and authentic cadences in
//      bars 13, 21, 30 and 39, and no plagal cadence in bar 38.
//
// Every setting a test needs is set here and restored on scope exit.

#include <gtest/gtest.h>

#include <map>
#include <memory>
#include <set>
#include <string>
#include <utility>
#include <vector>

#include "global/types/translatablestring.h"

#include "composing/analysis/joint/jointnotationproducer.h"
#include "composing/analysis/section/sectionrecordadapter.h"
#include "composing/analyzed_section.h"

#include "engraving/dom/chord.h"
#include "engraving/dom/chordrest.h"
#include "engraving/dom/factory.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/note.h"
#include "engraving/dom/part.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/staff.h"
#include "engraving/dom/stafftext.h"
#include "engraving/tests/utils/scorerw.h"

#include "notation/internal/notationcomposingbridge.h"
#include "notation/internal/notationimplodebridge.h"

#include "test_helpers.h"

using namespace mu::engraving;
using namespace mu::composing::analysis;

namespace {
// The present analysis, and a chord staff that gets its notes and cadence markers and nothing else.
class HumanAnswersConfig
{
public:
    HumanAnswersConfig()
    {
        if (!ok()) {
            return;
        }
        m_record = m_analysis->useJointNotationRecord();
        m_symbols = m_staff->chordStaffWriteChordSymbols();
        m_function = m_staff->chordStaffFunctionNotation();
        m_keys = m_staff->chordStaffWriteKeyAnnotations();
        m_highlight = m_staff->chordStaffHighlightNonDiatonic();
        m_cadences = m_staff->chordStaffWriteCadenceMarkers();

        m_analysis->setUseJointNotationRecord(true);
        m_staff->setChordStaffWriteChordSymbols(false);
        m_staff->setChordStaffFunctionNotation("none");
        m_staff->setChordStaffWriteKeyAnnotations(false);
        m_staff->setChordStaffHighlightNonDiatonic(false);
        m_staff->setChordStaffWriteCadenceMarkers(true);
        mu::notation::clearHarmonicDecodeCacheForTesting();
    }

    ~HumanAnswersConfig()
    {
        if (!ok()) {
            return;
        }
        mu::notation::clearHarmonicDecodeCacheForTesting();
        m_analysis->setUseJointNotationRecord(m_record);
        m_staff->setChordStaffWriteChordSymbols(m_symbols);
        m_staff->setChordStaffFunctionNotation(m_function);
        m_staff->setChordStaffWriteKeyAnnotations(m_keys);
        m_staff->setChordStaffHighlightNonDiatonic(m_highlight);
        m_staff->setChordStaffWriteCadenceMarkers(m_cadences);
    }

    bool ok() const { return m_analysis && m_staff; }

private:
    std::shared_ptr<mu::composing::IComposingAnalysisConfiguration> m_analysis { analysisConfig() };
    std::shared_ptr<mu::composing::IComposingChordStaffConfiguration> m_staff { chordStaffConfig() };
    bool m_record = true;
    bool m_symbols = true;
    std::string m_function;
    bool m_keys = true;
    bool m_highlight = true;
    bool m_cadences = true;
};

// The first chord result, as the status bar formats it, for the first note of each staff at each tick, in the order of
// staff and tick; chord-track staves left out. Positions without a result or with an empty text are left out.
std::vector<std::pair<int, std::string> > textsByStaff(MasterScore* score,
                                                       std::string mu::notation::FormattedChordResult::* text)
{
    const std::set<size_t> excluded = mu::notation::chordTrackExcludeStaves(score);
    std::map<std::pair<int, int>, Note*> first;
    for (Segment* seg = score->firstSegment(SegmentType::ChordRest); seg; seg = seg->next1(SegmentType::ChordRest)) {
        for (track_idx_t t = 0; t < score->ntracks(); ++t) {
            const int staff = static_cast<int>(track2staff(t));
            ChordRest* cr = seg->cr(t);
            if (!excluded.count(static_cast<size_t>(staff)) && cr && cr->isChord() && !toChord(cr)->notes().empty()) {
                first.emplace(std::make_pair(staff, seg->tick().ticks()), toChord(cr)->notes().front());
            }
        }
    }
    std::vector<std::pair<int, std::string> > out;
    for (const auto& [place, note] : first) {
        int keyFifths = 0;
        KeySigMode keyMode = KeySigMode::Ionian;
        const auto results = mu::notation::analyzeNoteHarmonicContext(note, keyFifths, keyMode);
        if (results.empty()) {
            continue;
        }
        const std::string written = mu::notation::formatChordResultForStatusBar(score, results[0], keyFifths).*text;
        if (!written.empty()) {
            out.emplace_back(place.first, written);
        }
    }
    return out;
}

// The cadence markers the chord staff gets, as (tick, label), for the whole of a score.
std::vector<std::pair<int, std::string> > cadenceMarkers(MasterScore* score)
{
    score->startCmd(TranslatableString::untranslatable("Append a chord staff"));
    const staff_idx_t treble = score->nstaves();
    for (const char16_t* name : { u"Chord Track Treble", u"Chord Track Bass" }) {
        Part* part = new Part(score);
        Instrument instrument;
        instrument.setTrackName(muse::String(name));
        part->setInstrument(instrument);
        score->appendPart(part);
        score->undoInsertStaff(Factory::createStaff(part), 0, true);
    }
    score->endCmd();

    score->startCmd(TranslatableString::untranslatable("Populate the chord staff"));
    EXPECT_TRUE(mu::notation::populateChordTrack(score, Fraction(0, 1), score->endTick(), treble));
    score->endCmd();

    static const std::set<std::string> kLabels { "PAC", "PC", "DC", "HC" };
    std::vector<std::pair<int, std::string> > out;
    for (Segment* seg = score->firstSegment(SegmentType::ChordRest); seg; seg = seg->next1(SegmentType::ChordRest)) {
        for (EngravingItem* item : seg->annotations()) {
            if (item && item->isStaffText() && item->track() == (treble + 1) * VOICES) {
                const std::string label = toStaffText(item)->plainText().toStdString();
                if (kLabels.count(label)) {
                    out.emplace_back(seg->tick().ticks(), label);
                }
            }
        }
    }
    return out;
}

const String kCorelli = u"../../../../tools/dcml/corelli/MS3/op01n08d.mscx";
constexpr int kCorelliBar = 3 * 480;   // 3/4, no upbeat
constexpr int kBeatThree = 2 * 480;
} // namespace

TEST(NotationHumanAnswers, MozartK279OpensInCMajor)
{
    HumanAnswersConfig config;
    ASSERT_TRUE(config.ok());
    std::unique_ptr<MasterScore> score(ScoreRW::readScore(u"../../../../tools/dcml/mozart_piano_sonatas/MS3/K279-1.mscx"));
    ASSERT_TRUE(score);

    const auto rec = joint::produceNotationRecord(score.get(), "K279-1", joint::AnalysisSpan::wholeScore());
    ASSERT_TRUE(rec.ok) << rec.error;
    const AnalyzedSection section = analyzeSectionFromRecord(score.get(), Fraction(0, 1), Fraction(4, 4), {}, rec.record);
    ASSERT_FALSE(section.regions.empty());
    EXPECT_EQ(section.regions.front().startTick, 0);
    EXPECT_EQ(section.regions.front().keyModeResult.keySignatureFifths, 0);
    EXPECT_EQ(section.regions.front().keyModeResult.mode, KeySigMode::Ionian);
}

TEST(NotationHumanAnswers, FourChordsInCMajorAsRomanNumerals)
{
    HumanAnswersConfig config;
    ASSERT_TRUE(config.ok());
    std::unique_ptr<MasterScore> score(ScoreRW::readScore(u"harmony_pinning_i_iv_v_i.mscx"));
    ASSERT_TRUE(score);
    const std::vector<std::pair<int, std::string> > expected { { 0, "I" }, { 0, "IV" }, { 0, "V" }, { 0, "I" } };
    EXPECT_EQ(textsByStaff(score.get(), &mu::notation::FormattedChordResult::roman), expected);
}

TEST(NotationHumanAnswers, FourChordsInCMajorAsNashvilleNumbers)
{
    HumanAnswersConfig config;
    ASSERT_TRUE(config.ok());
    std::unique_ptr<MasterScore> score(ScoreRW::readScore(u"harmony_pinning_i_iv_v_i.mscx"));
    ASSERT_TRUE(score);
    const std::vector<std::pair<int, std::string> > expected { { 0, "1" }, { 0, "4" }, { 0, "5" }, { 0, "1" } };
    EXPECT_EQ(textsByStaff(score.get(), &mu::notation::FormattedChordResult::nashville), expected);
}

TEST(NotationHumanAnswers, CorelliCadences)
{
    GTEST_SKIP() << "xfail (OI-148): the present analysis marks no cadence at all in this movement (2026-12-26). DCML has a "
                    "half cadence in bar 8 and authentic cadences in bars 13, 21, 30 and 39. The keys and the dominants are "
                    "read, but detectCadences wants a sure key on both chords, and the key is never sure on a "
                    "dominant here; it writes a half cadence only on the last chord of all. The expectation "
                    "below is the human answer: do not change it to what the program writes.";

    HumanAnswersConfig config;
    ASSERT_TRUE(config.ok());
    std::unique_ptr<MasterScore> score(ScoreRW::readScore(kCorelli));
    ASSERT_TRUE(score);
    const std::vector<std::pair<int, std::string> > expected {
        { 7 * kCorelliBar, "HC" },                  // bar 8
        { 12 * kCorelliBar + kBeatThree, "PAC" },   // bar 13
        { 20 * kCorelliBar, "PAC" },                // bar 21
        { 29 * kCorelliBar + kBeatThree, "PAC" },   // bar 30
        { 38 * kCorelliBar + kBeatThree, "PAC" },   // bar 39
    };
    EXPECT_EQ(cadenceMarkers(score.get()), expected);
}

// The old analysis wrote one there. Today this passes because no cadence is written anywhere (see above).
TEST(NotationHumanAnswers, CorelliHasNoPlagalCadenceInBar38)
{
    HumanAnswersConfig config;
    ASSERT_TRUE(config.ok());
    std::unique_ptr<MasterScore> score(ScoreRW::readScore(kCorelli));
    ASSERT_TRUE(score);
    for (const auto& [tick, label] : cadenceMarkers(score.get())) {
        EXPECT_FALSE(label == "PC" && tick >= 37 * kCorelliBar && tick < 38 * kCorelliBar) << "at tick " << tick;
    }
}
