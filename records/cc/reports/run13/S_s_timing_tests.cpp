/* SCRATCH, piece S of run 13 (item 7's timing, and the places of item 5). Never committed. The timing part is run 12's
   D method (d_scratch_tests.cpp, DISABLED_Produce): the status bar's text request on the middle note, cold, repeated. */
#include <chrono>
#include <cstdlib>
#include <fstream>
#include <set>
#include <string>
#include <vector>

#include <gtest/gtest.h>

#include "global/settings.h"
#include "modularity/ioc.h"

#include "composing/icomposinganalysisconfiguration.h"
#include "composing/analysis/joint/jointboundedspan.h"
#include "composing/analysis/joint/jointnotationproducer.h"

#include "engraving/dom/chord.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/note.h"
#include "engraving/dom/segment.h"
#include "engraving/tests/utils/scorerw.h"

#include "notation/internal/notationcomposingbridge.h"
#include "test_helpers.h"

using namespace mu::engraving;
namespace an = mu::composing::analysis;
namespace joint = mu::composing::analysis::joint;
using Clock = std::chrono::steady_clock;

namespace {
std::string env(const char* n, const char* d = "")
{
    const char* v = std::getenv(n);
    return v ? v : d;
}

double ms(Clock::time_point a) { return std::chrono::duration<double, std::milli>(Clock::now() - a).count(); }

std::ostream& out()
{
    static std::ofstream f(env("D_OUT", "s_out.tsv"), std::ios::app | std::ios::binary);
    f << std::unitbuf;
    return f;
}

// The record arm and the settings ruled on 2026-12-25; nothing reaches a settings file.
struct Ruled {
    std::shared_ptr<mu::composing::IComposingAnalysisConfiguration> c { analysisConfig() };
    Ruled()
    {
        muse::settings()->beginTransaction(false);
        c->setUseRegionalAccumulation(true);
        c->setUseJointNotationRecord(true);
        c->setAnalyzeForChordSymbols(true);
        c->setAnalyzeForChordFunction(true);
        c->setShowChordSymbolsInStatusBar(true);
        c->setShowRomanNumeralsInStatusBar(true);
        c->setShowNashvilleNumbersInStatusBar(false);
        c->setShowKeyModeInStatusBar(true);
        c->setAnalysisAlternatives(3);
        c->setBoundedSpanStopTest(joint::BoundedSpanStopTest::A);
        c->setBoundedSpanStepBars(1);
        c->setBoundedSpanEmptyStep(joint::BoundedSpanEmptyStep::E1);
        c->setBoundedSpanLimitBars(16);
        mu::notation::clearHarmonicDecodeCacheForTesting();
    }

    ~Ruled()
    {
        mu::notation::clearHarmonicDecodeCacheForTesting();
        muse::settings()->rollbackTransaction(false);
    }
};

std::vector<Note*> notesOf(Score* s, const std::set<size_t>& ex)      // the first of each tick, as run 12's D
{
    std::vector<Note*> v;
    for (Segment* seg = s->firstSegment(SegmentType::ChordRest); seg; seg = seg->next1(SegmentType::ChordRest)) {
        for (track_idx_t t = 0; t < s->ntracks(); ++t) {
            ChordRest* cr = seg->cr(t);
            if (!ex.count(track2staff(t)) && cr && cr->isChord()) {
                v.push_back(toChord(cr)->notes().front());
                break;
            }
        }
    }
    return v;
}
}

// D_ID, D_PATH, D_CALLS (default 3)
TEST(SScratch, DISABLED_Click)
{
    const std::string id = env("D_ID");
    const auto t0 = Clock::now();
    MasterScore* s = ScoreRW::readScore(String::fromUtf8(env("D_PATH").c_str()), true);
    ASSERT_TRUE(s);
    const std::vector<Note*> notes = notesOf(s, mu::notation::chordTrackExcludeStaves(s));
    out() << id << "\tload\t1\t" << ms(t0) << "\tmeasures=" << s->nmeasures() << " staves=" << s->nstaves() << " noteTicks="
          << notes.size() << "\n";
    ASSERT_FALSE(notes.empty());
    const Note* mid = notes[notes.size() / 2];
    Ruled ruled;
    for (int i = 1; i <= std::atoi(env("D_CALLS", "3").c_str()); ++i) {
        mu::notation::clearHarmonicDecodeCacheForTesting();
        const std::uint64_t w0 = joint::notationRecordProduceCount(), p0 = joint::notationRecordSpanProduceCount();
        const auto a = Clock::now();
        std::string text;
        try {
            text = mu::notation::harmonicAnnotation(mid);
        } catch (...) {
            text = "EXCEPTION";
        }
        const double cold = ms(a);
        out() << id << "\tfirstClick\t" << i << "\t" << cold << "\ttick=" << mid->tick().ticks() << " wholeScoreRequests="
              << joint::notationRecordProduceCount() - w0 << " passageRequests=" << joint::notationRecordSpanProduceCount() - p0
              << " text=" << text << "\n";
    }
    delete s;
}

// Every note of the scores of notationimplode_tests.cpp's four places: the status bar's passage beside the whole score.
TEST(SScratch, DISABLED_Places)
{
    Ruled ruled;
    for (const char* p : { "corelli/MS3/op01n08d.mscx", "dvorak_silhouettes/MS3/op08n06.mscx" }) {
        MasterScore* s = ScoreRW::readScore(String::fromUtf8((env("D_ROOT") + p).c_str()), true);
        ASSERT_TRUE(s);
        const joint::NotationRecordResult whole = joint::produceNotationRecord(s, std::string(), joint::AnalysisSpan::wholeScore(),
                                                                               mu::notation::chordTrackExcludeStaves(s));
        ASSERT_TRUE(whole.ok);
        for (Note* n : notesOf(s, {})) {
            const int a = n->tick().ticks(), m = n->findMeasure()->measureNumber() + 1;
            const bool corelli = std::string(p).front() == 'c';
            const std::set<std::pair<int, int> > places = corelli
                ? std::set<std::pair<int, int> > { { 1, 0 }, { 1, 960 }, { 2, 0 }, { 3, 0 }, { 6, 960 }, { 8, 0 }, { 10, 960 }, { 11, 960 } }
                : std::set<std::pair<int, int> > { { 4, 480 } };
            const int off = a - n->findMeasure()->tick().ticks();
            const joint::BoundedSpanResult r = joint::produceBoundedNotationRecord(
                s, std::string(), a, a + n->chord()->actualTicks().ticks(), { joint::BoundedSpanStopTest::A, 1, joint::BoundedSpanEmptyStep::E1, 16 },
                mu::notation::chordTrackExcludeStaves(s));
            const joint::NoteView x = joint::noteView(whole.record, a), y = joint::noteView(r.record, a);
            const auto say = [](const joint::NoteView& v) {
                return v.segment ? std::to_string(v.segment->rootPc.value_or(-1)) + " " + v.segment->romanNumeral + " key "
                       + std::to_string(v.segment->tonicPc) + (v.segment->isMajor ? " major" : " minor") : std::string("none");
            };
            out() << p << "\tm" << m << "\t+" << off << "\t" << (places.count({ m, off }) ? "PLACE" : "-") << "\t"
                  << (say(x) == say(y) ? "same" : "DIFFERS") << "\twhole: " << say(x) << "\tpassage: " << say(y) << "\n";
        }
        delete s;
    }
}
