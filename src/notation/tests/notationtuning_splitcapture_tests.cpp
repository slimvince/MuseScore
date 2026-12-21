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

// ── Region tuning: per-note offsets over the snapshot corpus, split-and-slur on, from mid-score ───────
//
// MEASUREMENT-ONLY and OPT-IN (DISABLED_): the before/after evidence for OI-386 (the fix plan's run 1,
// piece P1). The snapshot goldens hold no tuning, and DualArmClassifiedCapture tunes with split-and-slur
// OFF from tick 0, where the loop edits nothing the decode reads. This capture covers the rest: record arm
// ON, TonicAnchored, Just Intonation, a region from the middle of measure 5 to the end of measure 16, in two
// passes per score — split-and-slur ON (the default: the loop turns ties into slurs and splits sustained
// notes while it runs) and OFF (a chain's authority note can then lie before the region's start). Each note
// up to the end of measure 16 is written with its tuning offset, and each (score, pass) with the whole-score
// produces its one call cost.
//
// Environment: MS_REPO_ROOT (the repository root holding tools/dcml/) and MS_TUNING_CAPTURE_OUT (the output
// file; never a tracked file). The test is skipped when either is unset. Run with:
//
//   MS_REPO_ROOT=C:/s/MS MS_TUNING_CAPTURE_OUT=<file> ./notation_tests.exe \
//       --gtest_also_run_disabled_tests --gtest_filter=Notation_TuningSplitCapture.DISABLED_EmitTuningOffsets
//
// The second test times one whole-score region tuning on one large score (MS_TUNING_TIME_SCORE, an absolute
// path; default: Brandenburg 4 III under MS_REPO_ROOT/tools/extra scores/large/).

#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <memory>
#include <sstream>
#include <string>

#include <gtest/gtest.h>

#include "global/types/translatablestring.h"

#include "composing/analysis/joint/jointnotationproducer.h"   // notationRecordProduceCount
#include "composing/intonation/tuning_system.h"

#include "engraving/dom/chord.h"
#include "engraving/dom/chordrest.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/note.h"
#include "engraving/dom/segment.h"

#include "engraving/tests/utils/scorerw.h"

#include "notation/internal/notationtuningbridge.h"   // applyRegionTuning

#include "test_helpers.h"

using namespace mu::engraving;

namespace {

struct CaptureEntry {
    const char* id;
    const char* relativePath;   // under MS_REPO_ROOT
};

// The snapshot corpus: copied from kCorpus in pipeline_snapshot_tests/pipeline_snapshot_tests.cpp at
// dce4ea8f40 (ids and paths only).
const CaptureEntry kSnapshotCorpus[] = {
    { "bach_chorale_001",          "tools/dcml/bach_chorales/MS3/001 Aus meines Herzens Grunde.mscx" },
    { "bach_chorale_003",          "tools/dcml/bach_chorales/MS3/003 Ach Gott, vom Himmel sieh darein.mscx" },
    { "bach_bwv806_prelude",       "tools/dcml/bach_en_fr_suites/MS3/BWV806_01_Prelude.mscx" },
    { "bach_bwv806_gigue",         "tools/dcml/bach_en_fr_suites/MS3/BWV806_10_Gigue.mscx" },
    { "mozart_k279_1",             "tools/dcml/mozart_piano_sonatas/MS3/K279-1.mscx" },
    { "mozart_k280_1",             "tools/dcml/mozart_piano_sonatas/MS3/K280-1.mscx" },
    { "chopin_bi105_op30_1",       "tools/dcml/chopin_mazurkas/MS3/BI105-1op30-1.mscx" },
    { "chopin_bi105_op30_2",       "tools/dcml/chopin_mazurkas/MS3/BI105-2op30-2.mscx" },
    { "corelli_op01n08a",          "tools/dcml/corelli/MS3/op01n08a.mscx" },
    { "schumann_kinderszenen_n01", "tools/dcml/schumann_kinderszenen/MS3/n01.mscx" },
    { "bach_chorale_137",          "tools/dcml/bach_chorales/MS3/137 Du, o schönes Weltgebäude.mscx" },
};

constexpr int kRegionStartMeasure = 5;    // the region starts in the middle of this measure (1-based)
constexpr int kRegionEndMeasure   = 16;   // ... and ends at the end of this one (or at the score's end)

std::string envValue(const char* name)
{
    const char* v = std::getenv(name);
    return v ? std::string(v) : std::string();
}

MasterScore* loadAbsolute(const std::string& utf8Path)
{
    return ScoreRW::readScore(muse::String::fromUtf8(utf8Path.c_str()), /*isAbsolutePath=*/ true);
}

// RAII: record arm ON, TonicAnchored, Just Intonation, the given split-and-slur setting; every value it
// sets is restored on scope exit.
class CaptureTuningConfig
{
public:
    explicit CaptureTuningConfig(bool allowSplitSlur)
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
        m_cfg->setTuningMode(mu::composing::intonation::TuningMode::TonicAnchored);
        m_cfg->setAllowSplitSlurOfSustainedEvents(allowSplitSlur);
        m_cfg->setMinimizeTuningDeviation(false);
        m_cfg->setAnnotateTuningOffsets(false);
        m_cfg->setAnnotateDriftAtBoundaries(false);
        m_cfg->setUseRegionalAccumulation(true);
        m_cfg->setUseJointNotationRecord(true);
    }
    ~CaptureTuningConfig()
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

// The region [middle of measure kRegionStartMeasure, end of measure kRegionEndMeasure), clamped to the score.
bool regionTicks(MasterScore* score, Fraction& start, Fraction& end)
{
    int number = 0;
    Measure* startMeasure = nullptr;
    Measure* lastIncluded = nullptr;
    for (Measure* m = score->firstMeasure(); m && number < kRegionEndMeasure; m = m->nextMeasure()) {
        ++number;
        if (number == kRegionStartMeasure) {
            startMeasure = m;
        }
        lastIncluded = m;
    }
    if (!startMeasure || !lastIncluded) {
        return false;
    }
    start = startMeasure->tick() + startMeasure->ticks() / 2;
    end = lastIncluded->endTick();
    return start < end;
}

std::string centsText(double cents)
{
    std::ostringstream os;
    os << std::fixed << std::setprecision(3) << (std::round(cents * 1000.0) / 1000.0);
    return os.str();
}

// One (score, pass): tune the region on a fresh copy, then write each note up to the region's end.
// Lines: "note <id> <pass> <tick> <track> <pitch> <index> <cents> <tieBack> <tieFor>" (tab-separated; index
// counts equal (tick, track, pitch) notes in chord order) and one "call <id> <pass> <start> <end> <applied>
// <produces>" line.
void capturePass(std::ofstream& out, const CaptureEntry& entry, const std::string& path, bool allowSplitSlur)
{
    const char* pass = allowSplitSlur ? "splitOn" : "splitOff";
    MasterScore* score = loadAbsolute(path);
    if (!score) {
        ADD_FAILURE() << "failed to read " << path;
        out << "missing\t" << entry.id << '\t' << pass << '\n';
        return;
    }
    Fraction start;
    Fraction end;
    if (!regionTicks(score, start, end)) {
        out << "noregion\t" << entry.id << '\t' << pass << '\n';
        delete score;
        return;
    }

    bool applied = false;
    std::uint64_t produces = 0;
    {
        CaptureTuningConfig config(allowSplitSlur);
        EXPECT_TRUE(config.ok());
        score->startCmd(muse::TranslatableString::untranslatable("Region tuning split capture"));
        const std::uint64_t before = mu::composing::analysis::joint::notationRecordProduceCount();
        applied = mu::notation::applyRegionTuning(score, start, end);
        produces = mu::composing::analysis::joint::notationRecordProduceCount() - before;
        score->endCmd();
    }
    out << "call\t" << entry.id << '\t' << pass << '\t' << start.ticks() << '\t' << end.ticks() << '\t'
        << (applied ? 1 : 0) << '\t' << produces << '\n';

    for (Segment* seg = score->firstSegment(SegmentType::ChordRest); seg && seg->tick() < end;
         seg = seg->next1(SegmentType::ChordRest)) {
        const int tick = seg->tick().ticks();
        for (track_idx_t t = 0; t < score->ntracks(); ++t) {
            ChordRest* cr = seg->cr(t);
            if (!cr || !cr->isChord()) {
                continue;
            }
            std::map<int, int> seenPitch;
            for (const Note* n : toChord(cr)->notes()) {
                const int index = seenPitch[n->pitch()]++;
                out << "note\t" << entry.id << '\t' << pass << '\t' << tick << '\t' << t << '\t' << n->pitch()
                    << '\t' << index << '\t' << centsText(n->tuning()) << '\t' << (n->tieBack() ? 1 : 0) << '\t'
                    << (n->tieFor() ? 1 : 0) << '\n';
            }
        }
    }
    delete score;
}

} // namespace

class Notation_TuningSplitCapture : public ::testing::Test
{
};

TEST_F(Notation_TuningSplitCapture, DISABLED_EmitTuningOffsets)
{
    const std::string repoRoot = envValue("MS_REPO_ROOT");
    const std::string outPath = envValue("MS_TUNING_CAPTURE_OUT");
    if (repoRoot.empty() || outPath.empty()) {
        GTEST_SKIP() << "set MS_REPO_ROOT and MS_TUNING_CAPTURE_OUT";
    }

    std::ofstream out(outPath, std::ios::binary | std::ios::trunc);
    ASSERT_TRUE(static_cast<bool>(out)) << "cannot write " << outPath;
    out << "# region tuning split capture: record arm on, TonicAnchored, just; region from the middle of measure "
        << kRegionStartMeasure << " to the end of measure " << kRegionEndMeasure << '\n';

    for (const CaptureEntry& entry : kSnapshotCorpus) {
        const std::string path = repoRoot + "/" + entry.relativePath;
        for (const bool allowSplitSlur : { true, false }) {
            const auto t0 = std::chrono::steady_clock::now();
            capturePass(out, entry, path, allowSplitSlur);
            const auto ms = std::chrono::duration_cast<std::chrono::milliseconds>(
                std::chrono::steady_clock::now() - t0).count();
            std::cout << "[p1 split capture] " << entry.id << (allowSplitSlur ? " splitOn " : " splitOff ")
                      << ms << " ms" << std::endl;
        }
        out.flush();
    }
    ASSERT_TRUE(static_cast<bool>(out)) << "write failed: " << outPath;
}

// The time of one whole-score region tuning, record arm on, TonicAnchored, split-and-slur on (the default),
// and the produces it costs.
TEST_F(Notation_TuningSplitCapture, DISABLED_TimeRegionTuningLargeScore)
{
    std::string path = envValue("MS_TUNING_TIME_SCORE");
    if (path.empty()) {
        const std::string repoRoot = envValue("MS_REPO_ROOT");
        if (repoRoot.empty()) {
            GTEST_SKIP() << "set MS_TUNING_TIME_SCORE or MS_REPO_ROOT";
        }
        path = repoRoot + "/tools/extra scores/large/bach-brandenburg-concerto-no-4-bwv-1049-mvt-iii-presto.mscz";
    }

    MasterScore* score = loadAbsolute(path);
    ASSERT_TRUE(score) << "failed to read " << path;

    CaptureTuningConfig config(/*allowSplitSlur=*/ true);
    ASSERT_TRUE(config.ok());

    score->startCmd(muse::TranslatableString::untranslatable("Region tuning timing"));
    const std::uint64_t before = mu::composing::analysis::joint::notationRecordProduceCount();
    const auto t0 = std::chrono::steady_clock::now();
    const bool applied = mu::notation::applyRegionTuning(score, Fraction(0, 1), score->endTick());
    const auto ms = std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::steady_clock::now() - t0).count();
    const std::uint64_t produces = mu::composing::analysis::joint::notationRecordProduceCount() - before;
    score->endCmd();

    std::cout << "[p1 timing] score=" << path << " applied=" << (applied ? 1 : 0) << " produces=" << produces
              << " applyRegionTuning_ms=" << ms << std::endl;
    EXPECT_TRUE(applied);

    delete score;
}
