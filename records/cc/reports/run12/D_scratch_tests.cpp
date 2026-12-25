/* SCRATCH, piece D of run 12 (OI-206, OI-211). Never committed. */
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <exception>
#include <fstream>
#include <iostream>
#include <memory>
#include <set>
#include <sstream>
#include <string>
#include <thread>
#include <vector>

#include <gtest/gtest.h>
#include <gmock/gmock.h>
#include <QPixmap>

#include "global/types/translatablestring.h"
#include "modularity/ioc.h"

#include "composing/icomposinganalysisconfiguration.h"
#include "composing/analysis/joint/jointnotationproducer.h"

#include "engraving/dom/chord.h"
#include "engraving/dom/factory.h"
#include "engraving/dom/instrument.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/measure.h"
#include "engraving/dom/note.h"
#include "engraving/dom/part.h"
#include "engraving/dom/rest.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/staff.h"
#include "engraving/editing/editnote.h"
#include "engraving/editing/undo.h"
#include "engraving/tests/utils/scorerw.h"

#include "notation/internal/masternotation.h"
#include "notation/internal/notationcomposingbridge.h"
#include "notation/tests/mocks/notationconfigurationmock.h"
#include "test_helpers.h"

using namespace mu::engraving;
namespace joint = mu::composing::analysis::joint;
using Clock = std::chrono::steady_clock;

// MasterNotation's constructor is private to its friend mu::project::NotationProject, which this test program does not
// link; a stand-in of that name makes one.
namespace mu::project {
class NotationProject
{
public:
    static std::shared_ptr<mu::notation::MasterNotation> make(const muse::modularity::ContextPtr& ctx)
    {
        return std::shared_ptr<mu::notation::MasterNotation>(new mu::notation::MasterNotation(nullptr, ctx));
    }
};
}

namespace {
std::string env(const char* n, const char* d = "")
{
    const char* v = std::getenv(n);
    return v ? v : d;
}

double ms(Clock::time_point a) { return std::chrono::duration<double, std::milli>(Clock::now() - a).count(); }
std::uint64_t produces() { return joint::notationRecordProduceCount(); }

std::ostream& out()
{
    static std::ofstream f(env("D_OUT", "d_out.tsv"), std::ios::app | std::ios::binary);
    f << std::unitbuf;
    return f;
}

MasterScore* load(const std::string& p) { return ScoreRW::readScore(String::fromUtf8(p.c_str()), true); }

std::vector<Note*> notesOf(Score* s, const std::set<size_t>& ex)
{
    std::vector<Note*> v;
    for (Segment* seg = s->firstSegment(SegmentType::ChordRest); seg; seg = seg->next1(SegmentType::ChordRest)) {
        for (track_idx_t t = 0; t < s->ntracks(); ++t) {
            ChordRest* cr = seg->cr(t);
            if (!ex.count(track2staff(t)) && cr && cr->isChord()) {
                v.push_back(toChord(cr)->notes().front());
                break;                                       // one per tick
            }
        }
    }
    return v;
}

// The real notation object (Notation, NotationInteraction, NotationAccessibility, NotationUndoStack, NotationParts),
// with the configuration interface mocked. No window, no event loop, no playback.
struct Real {
    std::shared_ptr<::testing::NiceMock<mu::notation::NotationConfigurationMock> > conf;
    std::shared_ptr<mu::notation::MasterNotation> n;
    Real(MasterScore* score)
    {
        conf = std::make_shared<::testing::NiceMock<mu::notation::NotationConfigurationMock> >();
        muse::modularity::globalIoc()->registerExport<mu::notation::INotationConfiguration>("dtests", conf);
        n = mu::project::NotationProject::make(score->iocContext());
        n->setMasterScore(score, /*disablePlayback*/ true);
    }

    ~Real()
    {
        n.reset();
        muse::modularity::globalIoc()->unregister<mu::notation::INotationConfiguration>("dtests");
    }
};

struct Arm {
    std::shared_ptr<mu::composing::IComposingAnalysisConfiguration> c { analysisConfig() };
    bool was = c->useJointNotationRecord();
    Arm(bool on) { c->setUseRegionalAccumulation(true); c->setUseJointNotationRecord(on); mu::notation::clearHarmonicDecodeCacheForTesting(); }
    ~Arm() { mu::notation::clearHarmonicDecodeCacheForTesting(); c->setUseJointNotationRecord(was); }
};
}

// D_ID, D_PATH, D_CALLS (default 3): one line per call of the record producer, then the status bar's text request
// (harmonicAnnotation) on the middle note, D_CALLS times cold per arm (D_NO_ON_CLICK=1: switch off only). D_PRODUCE_ONLY=1 leaves the second part out.
TEST(DScratch, DISABLED_Produce)
{
    const std::string id = env("D_ID"), path = env("D_PATH");
    const int calls = std::atoi(env("D_CALLS", "3").c_str());
    const auto t0 = Clock::now();
    MasterScore* s = load(path);
    if (!s) {
        out() << id << "\tload\t0\t0\tLOAD FAILED\n";
        FAIL();
    }
    const std::set<size_t> ex = mu::notation::chordTrackExcludeStaves(s);
    const std::vector<Note*> notes = notesOf(s, ex);
    out() << id << "\tload\t1\t" << ms(t0) << "\tok measures=" << s->nmeasures() << " staves=" << s->nstaves()
          << " noteTicks=" << notes.size() << " excludedStaves=" << ex.size() << "\n";
    for (int i = 1; i <= calls; ++i) {
        const auto a = Clock::now();
        std::string st;
        double t = 0;
        try {
            const joint::NotationRecordResult r = joint::produceNotationRecord(s, std::string(), joint::AnalysisSpan::wholeScore(), ex);
            t = ms(a);
            st = r.ok ? "ok segments=" + std::to_string(r.record.segments.size()) : "NOT OK: " + r.error;
        } catch (const std::exception& e) {
            t = ms(a);
            st = std::string("EXCEPTION std::exception: ") + e.what();
        } catch (...) {
            t = ms(a);
            st = "EXCEPTION of another type";
        }
        out() << id << "\tproduce\t" << i << "\t" << t << "\t" << st << "\n";
    }
    if (env("D_PRODUCE_ONLY").empty() && !notes.empty()) {
        const Note* mid = notes[notes.size() / 2];
        for (bool on : { false, true }) {
            if (on && !env("D_NO_ON_CLICK").empty()) {
                continue;
            }
            Arm arm(on);
            for (int i = 1; i <= calls; ++i) {
                mu::notation::clearHarmonicDecodeCacheForTesting();
                const auto a = Clock::now();
                const std::string text = mu::notation::harmonicAnnotation(mid);
                const double cold = ms(a);
                const auto b = Clock::now();
                mu::notation::harmonicAnnotation(mid);
                const double warm = ms(b);
                out() << id << "\t" << (on ? "firstClickSwitchOn" : "firstClickSwitchOff") << "\t" << i << "\t" << cold
                      << "\tsecondClickMs=" << warm << " text=" << text << "\n";
            }
        }
    }
    delete s;
}

// D_LIST: a file with one path a line. Parts, shown or hidden, measures.
TEST(DScratch, DISABLED_List)
{
    std::ifstream f(env("D_LIST"));
    std::string p;
    while (std::getline(f, p)) {
        while (!p.empty() && (p.back() == '\r' || p.back() == '\n')) {
            p.pop_back();
        }
        MasterScore* s = load(p);
        if (!s) {
            out() << p << "\tLOAD FAILED\n";
            continue;
        }
        out() << p << "\tmeasures=" << s->nmeasures() << "\texcerpts=" << s->excerpts().size() << "\t";
        for (const Part* q : s->parts()) {
            out() << q->partName().toStdString() << (q->show() ? "" : " [HIDDEN]") << " x" << q->nstaves() << "; ";
        }
        out() << "\n";
        delete s;
    }
}

// D_PATH: how many whole-score produces and how many legacy window builds each user step starts.
TEST(DScratch, DISABLED_Select)
{
    for (bool on : { true, false }) {
        Arm arm(on);
        MasterScore* s = load(env("D_PATH"));
        ASSERT_TRUE(s);
        {
            Real real(s);
            auto in = real.n->interaction();
            const std::vector<Note*> notes = notesOf(s, mu::notation::chordTrackExcludeStaves(s));
            ASSERT_GE(notes.size(), 4u);
            Note* n1 = notes[1];
            Note* n2 = notes[notes.size() / 2];
            Rest* rest = nullptr;
            for (Segment* g = s->firstSegment(SegmentType::ChordRest); g && !rest; g = g->next1(SegmentType::ChordRest)) {
                for (track_idx_t t = 0; t < s->ntracks() && !rest; ++t) {
                    if (g->cr(t) && g->cr(t)->isRest() && !g->cr(t)->isMeasureRepeat()) {
                        rest = toRest(g->cr(t));
                    }
                }
            }
            muse::async::Asyncable* dummy = nullptr;
            (void)dummy;
            struct Ear : public muse::async::Asyncable {
                int selSignals = 0, notSignals = 0, texts = 0;
                std::uint64_t producesAtMySelectionSignal = 0;
                std::thread::id textThread;
            } ear;
            // the status bar's own subscription, and a subscriber added after the notation is built, as the view's is
            real.n->accessibility()->accessibilityInfo().ch.onReceive(&ear, [&](const std::string&) {
                ++ear.texts;
                ear.textThread = std::this_thread::get_id();
            });
            in->selectionChanged().onNotify(&ear, [&]() { ++ear.selSignals; ear.producesAtMySelectionSignal = produces(); });
            real.n->notationChanged().onReceive(&ear, [&](const muse::RectF&) { ++ear.notSignals; });

            const auto step = [&](const char* name, const std::function<void()>& f) {
                ear.selSignals = ear.notSignals = ear.texts = 0;
                ear.producesAtMySelectionSignal = 0;
                const std::uint64_t p0 = produces();
                const size_t w0 = mu::notation::harmonicDecodeCacheBuildCountForTesting();
                f();
                out() << (on ? "switch on" : "switch off") << "\t" << name << "\tproduces=" << produces() - p0
                      << "\tlegacyWindowBuilds=" << mu::notation::harmonicDecodeCacheBuildCountForTesting() - w0
                      << "\tselectionChanged=" << ear.selSignals << "\tnotationChanged=" << ear.notSignals
                      << "\tproducesDoneWhenALaterSubscriberIsCalled="
                      << (ear.selSignals ? std::to_string(ear.producesAtMySelectionSignal - p0) : std::string("-"))
                      << "\ttextSetBeforeReturn=" << ear.texts
                      << "\tsameThread=" << (ear.texts ? (ear.textThread == std::this_thread::get_id() ? "yes" : "NO") : "-")
                      << "\ttext=" << real.n->accessibility()->accessibilityInfo().val << "\n";
            };
            using ST = mu::engraving::SelectType;
            const auto edit = [&](Note* n, int d) {
                real.n->undoStack()->prepareChanges(muse::TranslatableString::untranslatable("d edit"));
                EditNote::undoChangePitch(s, n, n->pitch() + d, n->tpc1(), n->tpc2());
                real.n->undoStack()->commitChanges();
                real.n->notationChanged().send(muse::RectF());       // what NotationInteraction::apply does after a commit
            };
            step("select a measure range (first after load)", [&] { in->select({ s->firstMeasure() }, ST::RANGE, 0); });
            if (rest) {
                step("select one rest", [&] { in->select({ rest }, ST::SINGLE, rest->staffIdx()); });
            }
            step("select one note (first after load)", [&] { in->select({ n1 }, ST::SINGLE, n1->staffIdx()); });
            step("select the same note again", [&] { in->select({ n1 }, ST::SINGLE, n1->staffIdx()); });
            step("select another note", [&] { in->select({ n2 }, ST::SINGLE, n2->staffIdx()); });
            step("add a second note (list)", [&] { in->select({ n1 }, ST::ADD, n1->staffIdx()); });
            step("clear the selection", [&] { in->clearSelection(); });
            step("edit with nothing selected", [&] { edit(n1, 12); });
            step("select one note (first after that edit)", [&] { in->select({ n2 }, ST::SINGLE, n2->staffIdx()); });
            step("edit with that note selected", [&] { edit(n2, 12); });
            step("select another note after that edit", [&] { in->select({ n1 }, ST::SINGLE, n1->staffIdx()); });
            step("undo with a note selected", [&] { in->undo(); });
            step("redo with a note selected", [&] { in->redo(); });
            step("notationChanged alone, 3 times", [&] {
                for (int i = 0; i < 3; ++i) {
                    real.n->notationChanged().send(muse::RectF());
                }
            });
            in->select({ n2 }, ST::SINGLE, n2->staffIdx());
            step("press and move: startDrag of the selected note", [&] {
                in->startDrag({ n2 }, muse::PointF(), [](const EngravingItem*) { return true; });
            });
            for (int i = 1; i <= 5; ++i) {
                step(("mouse move " + std::to_string(i) + " of that drag").c_str(), [&] {
                    in->drag(muse::PointF(10, 10), muse::PointF(10 + 2 * i, 10), mu::notation::DragMode::BothXY);
                });
            }
            step("release: endDrag", [&] { in->endDrag(); });
        }
        delete s;
    }
}

// D_PATH, D_PART (a word of the part's name), D_SWITCH (on/off), D_HIDDEN_FILE (written first, then loaded).
TEST(DScratch, DISABLED_HiddenPart)
{
    Arm arm(env("D_SWITCH") == "on");
    const std::string word = env("D_PART");
    const auto findPart = [&](MasterScore* s) -> Part* {
        for (Part* p : s->parts()) {
            if (p->partName().toStdString().find(word) != std::string::npos) {
                return p;
            }
        }
        return nullptr;
    };
    const auto say = [&](const std::string& x) { out() << env("D_SWITCH") << "\t" << x << "\tproduces=" << produces() << "\n"; };

    MasterScore* s = load(env("D_PATH"));
    ASSERT_TRUE(s);
    Part* p = findPart(s);
    ASSERT_TRUE(p);
    const bool hiddenInFile = !p->show();
    if (!hiddenInFile) {                                       // a copy with the part hidden, saved and read back
        p->setShow(false);
        const String copy = String::fromUtf8(env("D_HIDDEN_FILE").c_str());
        ASSERT_TRUE(ScoreRW::saveScore(s, copy));
        delete s;
        s = ScoreRW::readScore(copy, true);
        ASSERT_TRUE(s);
        p = findPart(s);
        ASSERT_TRUE(p);
    }
    ASSERT_FALSE(p->show());
    say("loaded, hidden in the file itself=" + std::to_string(hiddenInFile) + " part=" + p->partName().toStdString()
        + " measures=" + std::to_string(s->nmeasures()) + " parts=" + std::to_string(s->parts().size())
        + " excerpts=" + std::to_string(s->excerpts().size()));
    {
        Real real(s);
        auto in = real.n->interaction();

        {   // first pass: the file as it is, with no chord track
            using ST = mu::engraving::SelectType;
            const std::vector<Note*> ns = notesOf(s, mu::notation::chordTrackExcludeStaves(s));
            Note* n = ns[ns.size() / 3];
            in->select({ n }, ST::SINGLE, n->staffIdx());
            say("first pass: a note selected while the part is hidden; status bar: " + real.n->accessibility()->accessibilityInfo().val);
            real.n->parts()->setPartVisible(p->id(), true);
            ASSERT_TRUE(p->show());
            say("first pass: the part made visible; status bar: " + real.n->accessibility()->accessibilityInfo().val);
            in->selectAll();
            in->clearSelection();
            in->undo();
            in->redo();
            real.n->parts()->setPartVisible(p->id(), false);
            real.n->parts()->setPartVisible(p->id(), true);
            real.n->parts()->setPartVisible(p->id(), false);
            say("first pass: undo, redo, hidden, shown, hidden");
        }
        const auto appendStaff = [&](const String& name) {     // as pipeline_snapshot_tests appendChordTrackStaffPair
            Part* q = new Part(s);
            Instrument instrument;
            instrument.setTrackName(name);
            q->setInstrument(instrument);
            s->appendPart(q);
            Staff* staff = Factory::createStaff(q);
            s->undoInsertStaff(staff, 0, true);
        };
        const staff_idx_t treble = s->nstaves();
        s->startCmd(muse::TranslatableString::untranslatable("d chord track"));
        appendStaff(u"Chord Track Treble");
        appendStaff(u"Chord Track Bass");
        s->endCmd();
        say("chord-track staves appended");

        const std::set<size_t> ex = mu::notation::chordTrackExcludeStaves(s);
        const std::vector<Note*> notes = notesOf(s, ex);
        Note* pianoNote = nullptr;
        for (Segment* g = s->firstSegment(SegmentType::ChordRest); g && !pianoNote; g = g->next1(SegmentType::ChordRest)) {
            for (track_idx_t t = p->startTrack(); t < p->endTrack() && !pianoNote; ++t) {
                if (g->cr(t) && g->cr(t)->isChord()) {
                    pianoNote = toChord(g->cr(t))->notes().front();
                }
            }
        }
        ASSERT_TRUE(pianoNote);
        using ST = mu::engraving::SelectType;
        for (int round = 1; round <= 3; ++round) {
            const std::string r = "round " + std::to_string(round) + ": ";
            Note* n = notes[notes.size() * round / 5];
            in->select({ n }, ST::SINGLE, n->staffIdx());
            say(r + "a note selected while the part is hidden; status bar: " + real.n->accessibility()->accessibilityInfo().val);
            real.n->parts()->setPartVisible(p->id(), true);
            ASSERT_TRUE(p->show());
            say(r + "the part made visible, the note still selected; status bar: " + real.n->accessibility()->accessibilityInfo().val);
            in->select({ pianoNote }, ST::SINGLE, pianoNote->staffIdx());
            say(r + "a note of that part selected; status bar: " + real.n->accessibility()->accessibilityInfo().val);
            in->clearSelection();
            in->implodeToChordTrack(treble, false);
            int written = 0;
            for (Segment* g = s->firstSegment(SegmentType::ChordRest); g; g = g->next1(SegmentType::ChordRest)) {
                written += g->cr(treble * VOICES) && g->cr(treble * VOICES)->isChord();
            }
            say(r + "the chord track written; its upper staff's chords: " + std::to_string(written));
            in->undo();
            in->undo();                                        // the part hidden again
            say(r + "undone twice, part shown=" + std::to_string(p->show()));
            in->redo();
            in->redo();
            say(r + "redone twice, part shown=" + std::to_string(p->show()));
            real.n->parts()->setPartVisible(p->id(), false);
            say(r + "the part hidden again");
        }
    }
    delete s;
    say("closed, no crash");
}
