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

// ── Region tuning: one whole-score produce per call (OI-386; the fix plan's run 1, piece P1) ─────────
//
// With the record arm on (useJointNotationRecord) and a non-FreeDrift mode, applyRegionTuning produces the
// joint notation record once and reads every region from it. Before the fix, its tie-chain loop asked the
// note seam for each chain's chord and key (computeTieChainOffset -> analyzeNoteHarmonicContext ->
// analyzeHarmonicContextAtTick), and the note seam produced the whole-score record again per chain. These
// tests count produces with joint::notationRecordProduceCount() (the counter commit) across one call, on a
// generated score of twelve tie chains with no anchor expression: exactly 1 after the fix (13 before, with
// split-and-slur off: 1 + one per chain). A third test pins that the offset each chain receives equals the
// one the note seam's own answer at the chain's authority note gives (the held record answers as the note
// seam does, on a score the call does not restructure).
//
// The score is generated into the system temp folder (never the source tree) in the same 3.01 format as
// notationtuning_data/preserve_tie_chain.mscx, and removed after the test.

#include <chrono>
#include <cmath>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <memory>
#include <string>
#include <system_error>
#include <vector>

#include <gtest/gtest.h>

#include "global/types/translatablestring.h"

#include "composing/analysis/joint/jointnotationproducer.h"   // notationRecordProduceCount
#include "composing/intonation/tuning_system.h"
#include "composing/intonation/tuning_utils.h"

#include "engraving/dom/chord.h"
#include "engraving/dom/chordrest.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/note.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/tie.h"

#include "engraving/tests/utils/scorerw.h"

#include "notation/internal/notationcomposingbridge.h"   // analyzeNoteHarmonicContext
#include "notation/internal/notationtuningbridge.h"      // applyRegionTuning, hasTuningAnchorExpression

#include "test_helpers.h"

using namespace mu::engraving;

namespace {

constexpr int kTieChainMeasures = 12;

// One measure of the generated score: an upper note held over the half-measure chord change (two tied
// halves), and two lower half-note triads. Pitches and tonal pitch classes (C=14, D=16, E=18, F=13, G=15,
// A=17, B=19) of a plain C-major progression; the tied note is a common tone of both triads.
struct GeneratedMeasure {
    int upperPitch;
    int upperTpc;
    int lowerA[3][2];   // first-half triad: {pitch, tpc} x 3
    int lowerB[3][2];   // second-half triad
};

const GeneratedMeasure kPattern[4] = {
    { 72, 14, { { 48, 14 }, { 52, 18 }, { 55, 15 } }, { { 53, 13 }, { 57, 17 }, { 60, 14 } } },   // C -> F, over C5
    { 67, 15, { { 43, 15 }, { 47, 19 }, { 50, 16 } }, { { 48, 14 }, { 52, 18 }, { 55, 15 } } },   // G -> C, over G4
    { 69, 17, { { 45, 17 }, { 48, 14 }, { 52, 18 } }, { { 41, 13 }, { 45, 17 }, { 48, 14 } } },   // Am -> F, over A4
    { 74, 16, { { 50, 16 }, { 53, 13 }, { 57, 17 } }, { { 43, 15 }, { 47, 19 }, { 50, 16 } } },   // Dm -> G, over D5
};

std::string noteXml(int pitch, int tpc, const char* tieSpanner)
{
    std::string s = "            <Note>\n";
    s += tieSpanner;
    s += "              <pitch>" + std::to_string(pitch) + "</pitch>\n";
    s += "              <tpc>" + std::to_string(tpc) + "</tpc>\n";
    s += "            </Note>\n";
    return s;
}

std::string partXml(int staffId, const char* name)
{
    std::string s = "    <Part>\n";
    s += "      <Staff id=\"" + std::to_string(staffId) + "\">\n";
    s += "        <StaffType group=\"pitched\">\n          <name>stdNormal</name>\n        </StaffType>\n";
    s += "      </Staff>\n";
    s += std::string("      <trackName>") + name + "</trackName>\n";
    s += "      <Instrument>\n";
    s += std::string("        <trackName>") + name + "</trackName>\n";
    s += "        <minPitchP>21</minPitchP>\n        <maxPitchP>108</maxPitchP>\n";
    s += "        <minPitchA>21</minPitchA>\n        <maxPitchA>108</maxPitchA>\n";
    s += "        <Channel/>\n";
    s += "      </Instrument>\n";
    s += "    </Part>\n";
    return s;
}

std::string measureOpen(int index)
{
    std::string s = "      <Measure>\n        <voice>\n";
    if (index == 0) {
        s += "          <TimeSig>\n            <sigN>4</sigN>\n            <sigD>4</sigD>\n          </TimeSig>\n";
    }
    return s;
}

std::string measureClose(int index, int count)
{
    std::string s;
    if (index == count - 1) {
        s += "          <BarLine>\n            <subtype>end</subtype>\n          </BarLine>\n";
    }
    s += "        </voice>\n      </Measure>\n";
    return s;
}

// The generated score: `measures` measures of 4/4, one tie chain per measure in the upper staff.
std::string tieChainScoreXml(int measures)
{
    static const char* kTieStart =
        "              <Spanner type=\"Tie\">\n                <Tie/>\n"
        "                <next>\n                  <location>\n                    <fractions>1/2</fractions>\n"
        "                  </location>\n                </next>\n              </Spanner>\n";
    static const char* kTieEnd =
        "              <Spanner type=\"Tie\">\n"
        "                <prev>\n                  <location>\n                    <fractions>-1/2</fractions>\n"
        "                  </location>\n                </prev>\n              </Spanner>\n";

    std::string s = "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<museScore version=\"3.01\">\n  <Score>\n";
    s += "    <Division>480</Division>\n";
    s += "    <metaTag name=\"workTitle\">Region tuning produce count</metaTag>\n";
    s += partXml(1, "Upper");
    s += partXml(2, "Lower");

    s += "    <Staff id=\"1\">\n";
    for (int m = 0; m < measures; ++m) {
        const GeneratedMeasure& g = kPattern[m % 4];
        s += measureOpen(m);
        s += "          <Chord>\n            <durationType>half</durationType>\n";
        s += noteXml(g.upperPitch, g.upperTpc, kTieStart);
        s += "          </Chord>\n";
        s += "          <Chord>\n            <durationType>half</durationType>\n";
        s += noteXml(g.upperPitch, g.upperTpc, kTieEnd);
        s += "          </Chord>\n";
        s += measureClose(m, measures);
    }
    s += "    </Staff>\n";

    s += "    <Staff id=\"2\">\n";
    for (int m = 0; m < measures; ++m) {
        const GeneratedMeasure& g = kPattern[m % 4];
        s += measureOpen(m);
        for (int half = 0; half < 2; ++half) {
            const int (*triad)[2] = (half == 0) ? g.lowerA : g.lowerB;
            s += "          <Chord>\n            <durationType>half</durationType>\n";
            for (int k = 0; k < 3; ++k) {
                s += noteXml(triad[k][0], triad[k][1], "");
            }
            s += "          </Chord>\n";
        }
        s += measureClose(m, measures);
    }
    s += "    </Staff>\n";
    s += "  </Score>\n</museScore>\n";
    return s;
}

// The generated score as a file in the system temp folder, removed on scope exit.
class TempScoreFile
{
public:
    explicit TempScoreFile(const std::string& xml)
    {
        const auto stamp = std::chrono::steady_clock::now().time_since_epoch().count();
        m_path = std::filesystem::temp_directory_path()
                 / ("ms_region_tuning_produce_count_" + std::to_string(stamp) + ".mscx");
        std::ofstream out(m_path, std::ios::binary | std::ios::trunc);
        out << xml;
        m_ok = static_cast<bool>(out);
    }
    ~TempScoreFile()
    {
        std::error_code ec;
        std::filesystem::remove(m_path, ec);
    }
    bool ok() const { return m_ok; }
    muse::String path() const { return muse::String::fromStdString(m_path.generic_string()); }

private:
    std::filesystem::path m_path;
    bool m_ok = false;
};

// RAII: the tuning configuration of these tests, record arm ON; every value it sets is restored on scope
// exit, so a failed ASSERT cannot leak a setting into the rest of the suite.
class RecordArmTuningConfig
{
public:
    RecordArmTuningConfig(mu::composing::intonation::TuningMode mode, bool allowSplitSlur)
    {
        if (!m_cfg) {
            return;
        }
        m_tuningSystemKey = m_cfg->tuningSystemKey();
        m_tonicAnchored   = m_cfg->tonicAnchoredTuning();
        m_mode            = m_cfg->tuningMode();
        m_splitSlur       = m_cfg->allowSplitSlurOfSustainedEvents();
        m_minimize        = m_cfg->minimizeTuningDeviation();
        m_annotate        = m_cfg->annotateTuningOffsets();
        m_annotateDrift   = m_cfg->annotateDriftAtBoundaries();
        m_regional        = m_cfg->useRegionalAccumulation();
        m_record          = m_cfg->useJointNotationRecord();

        m_cfg->setTuningSystemKey("just");
        m_cfg->setTonicAnchoredTuning(true);
        m_cfg->setTuningMode(mode);
        m_cfg->setAllowSplitSlurOfSustainedEvents(allowSplitSlur);
        m_cfg->setMinimizeTuningDeviation(false);
        m_cfg->setAnnotateTuningOffsets(false);
        m_cfg->setAnnotateDriftAtBoundaries(false);
        m_cfg->setUseRegionalAccumulation(true);
        m_cfg->setUseJointNotationRecord(true);
    }
    ~RecordArmTuningConfig()
    {
        if (!m_cfg) {
            return;
        }
        m_cfg->setTuningSystemKey(m_tuningSystemKey);
        m_cfg->setTonicAnchoredTuning(m_tonicAnchored);
        m_cfg->setTuningMode(m_mode);
        m_cfg->setAllowSplitSlurOfSustainedEvents(m_splitSlur);
        m_cfg->setMinimizeTuningDeviation(m_minimize);
        m_cfg->setAnnotateTuningOffsets(m_annotate);
        m_cfg->setAnnotateDriftAtBoundaries(m_annotateDrift);
        m_cfg->setUseRegionalAccumulation(m_regional);
        m_cfg->setUseJointNotationRecord(m_record);
    }
    bool ok() const { return m_cfg != nullptr; }

private:
    std::shared_ptr<mu::composing::IComposingAnalysisConfiguration> m_cfg { analysisConfig() };
    std::string m_tuningSystemKey;
    bool m_tonicAnchored = true;
    mu::composing::intonation::TuningMode m_mode = mu::composing::intonation::TuningMode::TonicAnchored;
    bool m_splitSlur = true;
    bool m_minimize = false;
    bool m_annotate = false;
    bool m_annotateDrift = false;
    bool m_regional = true;
    bool m_record = false;
};

// Every note that starts a tie chain (a forward tie, no backward tie) and carries no anchor expression.
std::vector<Note*> tieChainRoots(MasterScore* score)
{
    std::vector<Note*> roots;
    for (Segment* seg = score->firstSegment(SegmentType::ChordRest); seg; seg = seg->next1(SegmentType::ChordRest)) {
        for (track_idx_t t = 0; t < score->ntracks(); ++t) {
            ChordRest* cr = seg->cr(t);
            if (!cr || !cr->isChord()) {
                continue;
            }
            for (Note* n : toChord(cr)->notes()) {
                if (n->tieFor() && !n->tieBack() && !mu::notation::hasTuningAnchorExpression(n)) {
                    roots.push_back(n);
                }
            }
        }
    }
    return roots;
}

// The produces one region-tuning call over the whole score costs.
std::uint64_t producesAcrossOneRegionTuning(MasterScore* score, bool& applied)
{
    score->startCmd(muse::TranslatableString::untranslatable("Region tuning produce count test"));
    const std::uint64_t before = mu::composing::analysis::joint::notationRecordProduceCount();
    applied = mu::notation::applyRegionTuning(score, Fraction(0, 1), score->endTick());
    const std::uint64_t after = mu::composing::analysis::joint::notationRecordProduceCount();
    score->endCmd();
    return after - before;
}

} // namespace

class Notation_TuningProduceCountTests : public ::testing::Test
{
};

// Split-and-slur off: each chain is analyzed once, so before the fix the call cost 1 + 12 produces.
TEST_F(Notation_TuningProduceCountTests, RecordArmRegionTuningProducesOncePerCallSplitOff)
{
    RecordArmTuningConfig config(mu::composing::intonation::TuningMode::TonicAnchored, /*allowSplitSlur=*/ false);
    ASSERT_TRUE(config.ok()) << "IComposingAnalysisConfiguration not registered";

    TempScoreFile file(tieChainScoreXml(kTieChainMeasures));
    ASSERT_TRUE(file.ok());
    MasterScore* score = ScoreRW::readScore(file.path(), /*isAbsolutePath=*/ true);
    ASSERT_TRUE(score);
    ASSERT_GE(tieChainRoots(score).size(), 10u) << "the generated score must carry at least ten tie chains";

    bool applied = false;
    const std::uint64_t produces = producesAcrossOneRegionTuning(score, applied);
    EXPECT_TRUE(applied);
    EXPECT_EQ(produces, 1u) << "region tuning produced the whole-score record more than once";

    delete score;
}

// Split-and-slur on (the default): a chain cut at a region boundary is analyzed once per piece, and the
// loop edits the score (ties become slurs); still one produce per call.
TEST_F(Notation_TuningProduceCountTests, RecordArmRegionTuningProducesOncePerCallSplitOn)
{
    RecordArmTuningConfig config(mu::composing::intonation::TuningMode::TonicAnchored, /*allowSplitSlur=*/ true);
    ASSERT_TRUE(config.ok()) << "IComposingAnalysisConfiguration not registered";

    TempScoreFile file(tieChainScoreXml(kTieChainMeasures));
    ASSERT_TRUE(file.ok());
    MasterScore* score = ScoreRW::readScore(file.path(), /*isAbsolutePath=*/ true);
    ASSERT_TRUE(score);
    ASSERT_GE(tieChainRoots(score).size(), 10u) << "the generated score must carry at least ten tie chains";

    bool applied = false;
    const std::uint64_t produces = producesAcrossOneRegionTuning(score, applied);
    EXPECT_TRUE(applied);
    EXPECT_EQ(produces, 1u) << "region tuning produced the whole-score record more than once";

    delete score;
}

// The held record answers as the note seam does: with split-and-slur off the call changes no note
// structure, so each chain's offset must equal the one computed from the note seam's own answer
// (analyzeNoteHarmonicContext, record arm) at the chain's authority note — the same formula
// computeTieChainOffset applies. A tuning is written only when it moves by >= 0.5 cents, hence the
// tolerance.
TEST_F(Notation_TuningProduceCountTests, RecordArmTieChainOffsetsEqualNoteSeamAnswer)
{
    using namespace mu::composing::analysis;
    using namespace mu::composing::intonation;

    RecordArmTuningConfig config(TuningMode::TonicAnchored, /*allowSplitSlur=*/ false);
    ASSERT_TRUE(config.ok()) << "IComposingAnalysisConfiguration not registered";
    const TuningSystem* system = TuningRegistry::byKey("just");
    ASSERT_TRUE(system);

    TempScoreFile file(tieChainScoreXml(kTieChainMeasures));
    ASSERT_TRUE(file.ok());
    MasterScore* score = ScoreRW::readScore(file.path(), /*isAbsolutePath=*/ true);
    ASSERT_TRUE(score);

    bool applied = false;
    producesAcrossOneRegionTuning(score, applied);
    EXPECT_TRUE(applied);

    const std::vector<Note*> roots = tieChainRoots(score);
    ASSERT_GE(roots.size(), 10u);
    for (Note* root : roots) {
        int keyFifths = 0;
        KeySigMode keyMode = KeySigMode::Ionian;
        const auto results = mu::notation::analyzeNoteHarmonicContext(root, keyFifths, keyMode);
        ASSERT_FALSE(results.empty()) << "the note seam gave no reading at a tie-chain root";
        const ChordAnalysisResult& chord = results.front();

        KeyModeAnalysisResult keyModeResult;
        keyModeResult.keySignatureFifths = keyFifths;
        keyModeResult.mode = keyMode;
        keyModeResult.tonicPc = (ionianTonicPcFromFifths(keyFifths) + keyModeTonicOffset(keyMode)) % 12;
        const int semitones = semitoneFromPitches(root->ppitch() % 12, chord.identity.rootPc);
        const double expected = system->tuningOffset(keyModeResult, chord.identity.quality, chord.identity.rootPc,
                                                     semitones)
                                + system->rootOffset(keyModeResult, chord.identity.rootPc);

        for (Note* n = root; n; n = (n->tieFor() ? n->tieFor()->endNote() : nullptr)) {
            EXPECT_NEAR(n->tuning(), expected, 0.5) << "tick " << n->tick().ticks() << " pitch " << n->pitch();
        }
    }

    delete score;
}
