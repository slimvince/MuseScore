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

// ── The status bar reads the selected note's passage, and never while the score is being changed (OI-206) ─
//
// Selecting one note used to analyze the whole score, and so did every mouse move while a note was dragged. These
// tests drive the real notation object (MasterNotation, NotationInteraction, NotationAccessibility) and count the
// requests the record producer gets: whole-score requests (none is allowed) and tick-range requests. One reading of a
// note is several tick-range requests, one per growth step, so "read once" means: as many as one direct call of
// harmonicAnnotation makes on the same state of the score.
//   1. a selected note: its text, no whole-score request, nothing stored, the four configured settings, the defaults;
//   2. a drag: no request during its moves, no chord or key shown, one reading after it;
//   3. note input: the same, several notes entered;
//   4. text editing, and 5. moving a grip: the same;
//   6. finished steps (an arrow key moving the note; undo): one reading each; a signal without a change: none;
//      A change that signals while its command is still open, as the Properties panel's do, is read once when it closes;
//   7. what the reading reads of the score: each growth step its own bars only (the passage guard, passageguard.h);
//   8. a changed display setting: the new text at once, the note read once;
//   9. a held key: the first press read, its repeats not, one reading at the release or when the focus is lost.

#include <algorithm>
#include <cstdint>
#include <functional>
#include <memory>
#include <set>
#include <string>
#include <vector>

#include <gtest/gtest.h>
#include <gmock/gmock.h>

#include <QGuiApplication>
#include <QKeyEvent>
#include <QPixmap>

#include "accessibility/iaccessibilitycontroller.h"
#include "global/settings.h"
#include "global/types/translatablestring.h"
#include "modularity/ioc.h"

#include "composing/icomposinganalysisconfiguration.h"
#include "composing/analysis/joint/jointboundedspan.h"
#include "composing/analysis/joint/jointnotationproducer.h"

#include "engraving/dom/chord.h"
#include "engraving/dom/factory.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/note.h"
#include "engraving/dom/segment.h"
#include "engraving/dom/slur.h"
#include "engraving/dom/stafftext.h"
#include "engraving/tests/utils/scorerw.h"

#include "composing/tests/passageguard.h"

#include "notation/internal/keyrepeatfilter.h"
#include "notation/internal/masternotation.h"
#include "notation/internal/notationcomposingbridge.h"

#include "mocks/notationconfigurationmock.h"
#include "test_helpers.h"

using namespace mu::engraving;

namespace joint = mu::composing::analysis::joint;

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
const char* const kModule = "statusbar_passage_tests";

// The settings ruled on 2026-12-25 (provisional).
const joint::BoundedSpanSettings kRuled { joint::BoundedSpanStopTest::A, 1, joint::BoundedSpanEmptyStep::E1, 16 };

// Note input announces its mode here.
class SilentAccessibilityController : public muse::accessibility::IAccessibilityController
{
public:
    void reg(muse::accessibility::IAccessible*) override {}
    void unreg(muse::accessibility::IAccessible*) override {}
    bool isReg(muse::accessibility::IAccessible*) const override { return false; }
    void announce(const QString&) override {}
    QString announcement() const override { return QString(); }
    const muse::accessibility::IAccessible* accessibleRoot() const override { return nullptr; }
    const muse::accessibility::IAccessible* lastFocused() const override { return nullptr; }
    bool needToVoicePanelInfo() const override { return false; }
    QString currentPanelAccessibleName() const override { return QString(); }
    void setIgnoreQtAccessibilityEvents(bool) override {}
};

struct Requests {
    std::uint64_t whole = joint::notationRecordProduceCount();
    std::uint64_t span = joint::notationRecordSpanProduceCount();
};

Requests since(const Requests& r)
{
    Requests now;
    now.whole -= r.whole;
    now.span -= r.span;
    return now;
}

// The notes of the first staff's first voice, one a chord.
std::vector<Note*> notesOf(Score* score)
{
    std::vector<Note*> out;
    for (Segment* seg = score->firstSegment(SegmentType::ChordRest); seg; seg = seg->next1(SegmentType::ChordRest)) {
        if (seg->cr(0) && seg->cr(0)->isChord()) {
            out.push_back(toChord(seg->cr(0))->notes().front());
        }
    }
    return out;
}
}

class NotationStatusBarPassage : public ::testing::Test
{
protected:
    void SetUp() override
    {
        m_cfg = analysisConfig();
        ASSERT_TRUE(m_cfg);
        // Every setting a test changes is put back by the rollback in TearDown, and none reaches the settings file.
        muse::settings()->beginTransaction(false);
        m_cfg->setUseJointNotationRecord(true);
        m_cfg->setAnalyzeForChordSymbols(true);
        m_cfg->setShowChordSymbolsInStatusBar(true);
        m_cfg->setShowKeyModeInStatusBar(true);
        m_cfg->setAnalysisAlternatives(3);
        m_cfg->setBoundedSpanStopTest(kRuled.stopTest);
        m_cfg->setBoundedSpanStepBars(kRuled.stepBars);
        m_cfg->setBoundedSpanEmptyStep(kRuled.emptyStep);
        m_cfg->setBoundedSpanLimitBars(kRuled.limitBars);
        mu::notation::clearHarmonicDecodeCacheForTesting();

        m_score = ScoreRW::readScore(u"harmony_pinning_i_iv_v_i.mscx");
        ASSERT_TRUE(m_score);
        m_conf = std::make_shared<::testing::NiceMock<mu::notation::NotationConfigurationMock> >();
        muse::modularity::globalIoc()->registerExport<mu::notation::INotationConfiguration>(kModule, m_conf);
        muse::modularity::ioc(m_score->iocContext())->registerExport<muse::accessibility::IAccessibilityController>(
            kModule, std::make_shared<SilentAccessibilityController>());
        // as NotationModule does; this test program does not load it
        m_keyRepeatFilter = std::make_shared<mu::notation::KeyRepeatFilter>();
        m_keyRepeatFilter->init();
        muse::modularity::globalIoc()->registerExport<mu::notation::KeyRepeatFilter>(kModule, m_keyRepeatFilter);
        m_notation = mu::project::NotationProject::make(m_score->iocContext());
        m_notation->setMasterScore(m_score, /*disablePlayback*/ true);
        m_notes = notesOf(m_score);
        ASSERT_GE(m_notes.size(), 4u);
    }

    void TearDown() override
    {
        m_notation.reset();
        if (m_score) {
            muse::modularity::ioc(m_score->iocContext())->unregister<muse::accessibility::IAccessibilityController>(kModule);
            muse::modularity::globalIoc()->unregister<mu::notation::INotationConfiguration>(kModule);
            muse::modularity::globalIoc()->unregister<mu::notation::KeyRepeatFilter>(kModule);
            m_keyRepeatFilter.reset();
            delete m_score;
        }
        mu::notation::clearHarmonicDecodeCacheForTesting();
        muse::settings()->rollbackTransaction(false);
    }

    mu::notation::INotationInteractionPtr interaction() const { return m_notation->interaction(); }
    std::string text() const { return m_notation->accessibility()->accessibilityInfo().val; }
    void select(Note* n) { interaction()->select({ n }, SelectType::SINGLE, n->staffIdx()); }
    void signal() { m_notation->notationChanged().send(muse::RectF()); }

    // No chord and no key, but the rest of the text.
    void expectNoReadingShown(const char* when) const
    {
        EXPECT_EQ(text().find("Chord:"), std::string::npos) << when << ": " << text();
        EXPECT_EQ(text().find("key:"), std::string::npos) << when << ": " << text();
        EXPECT_FALSE(text().empty()) << when;
    }

    void expectNothingRead(const Requests& from, const char* when) const
    {
        const Requests d = since(from);
        EXPECT_EQ(d.whole, 0u) << when;
        EXPECT_EQ(d.span, 0u) << when;
    }

    // Since `from`, the selected note was read once and its reading is shown.
    void expectReadOnce(const Requests& from, const char* when) const
    {
        const Requests d = since(from);
        const EngravingItem* selected = m_score->selection().element();
        ASSERT_TRUE(selected && selected->isNote()) << when;
        const Requests before;
        const std::string reading = mu::notation::harmonicAnnotation(toNote(selected));
        const Requests one = since(before);
        ASSERT_GT(one.span, 0u) << when << ": one reading asks for the passage";
        EXPECT_EQ(one.whole, 0u) << when;
        EXPECT_EQ(d.whole, 0u) << when;
        EXPECT_EQ(d.span, one.span) << when;
        EXPECT_NE(reading.find("Chord:"), std::string::npos) << when << ": " << reading;
        EXPECT_NE(text().find(reading), std::string::npos) << when << ": " << text();
    }

    std::shared_ptr<mu::composing::IComposingAnalysisConfiguration> m_cfg;
    std::shared_ptr<::testing::NiceMock<mu::notation::NotationConfigurationMock> > m_conf;
    std::shared_ptr<mu::notation::KeyRepeatFilter> m_keyRepeatFilter;
    std::shared_ptr<mu::notation::MasterNotation> m_notation;
    MasterScore* m_score = nullptr;
    std::vector<Note*> m_notes;
};

// ── 1 ────────────────────────────────────────────────────────────────────────────────────────────────
TEST_F(NotationStatusBarPassage, ASelectedNoteIsReadFromItsPassage)
{
    for (Note* n : { m_notes[1], m_notes[2], m_notes[1] }) {   // the first one again: nothing was stored
        const Requests from;
        select(n);
        expectReadOnce(from, "a selected note");
    }
}

TEST_F(NotationStatusBarPassage, TheConfiguredSettingsAreUsed)
{
    const auto registered = [](const char* key) {
        return muse::settings()->defaultValue(muse::Settings::Key("composing", key)).toInt();
    };
    EXPECT_EQ(registered("composing/boundedSpanStopTest"), static_cast<int>(kRuled.stopTest));
    EXPECT_EQ(registered("composing/boundedSpanStepBars"), kRuled.stepBars);
    EXPECT_EQ(registered("composing/boundedSpanEmptyStep"), static_cast<int>(kRuled.emptyStep));
    EXPECT_EQ(registered("composing/boundedSpanLimitBars"), kRuled.limitBars);

    // Steps of 1 bar and of 2: the status bar makes as many requests as the product's loop takes steps with the same setting.
    Note* n = m_notes[0];
    int steps[2] = { 0, 0 };
    for (int stepBars : { 1, 2 }) {
        m_cfg->setBoundedSpanStepBars(stepBars);
        joint::BoundedSpanSettings settings = kRuled;
        settings.stepBars = stepBars;
        const joint::BoundedSpanResult r = joint::produceBoundedNotationRecord(
            m_score, std::string(), n->tick().ticks(), (n->tick() + n->chord()->actualTicks()).ticks(), settings,
            mu::notation::chordTrackExcludeStaves(m_score));
        ASSERT_TRUE(r.ok && r.answered);
        steps[stepBars - 1] = r.lastStep + 1;
        const Requests from;
        mu::notation::harmonicAnnotation(n);
        EXPECT_EQ(since(from).span, static_cast<std::uint64_t>(r.lastStep + 1));
    }
    EXPECT_NE(steps[0], steps[1]) << "the fixture does not tell the two settings apart";
}

// ── 2 ────────────────────────────────────────────────────────────────────────────────────────────────
TEST_F(NotationStatusBarPassage, ADragIsReadOnceAtItsEnd)
{
    Note* n = m_notes[1];
    const int pitch = n->pitch();
    select(n);
    EXPECT_NE(text().find("Chord:"), std::string::npos) << text();

    Requests from;
    interaction()->startDrag({ n }, muse::PointF(), [](const EngravingItem*) { return true; });
    for (int i = 1; i <= 6; ++i) {
        interaction()->drag(muse::PointF(10, 10), muse::PointF(10, 10 - i * n->spatium()), mu::notation::DragMode::OnlyY);
        expectNothingRead(from, "a mouse move of a drag");
        expectNoReadingShown("a mouse move of a drag");
    }
    interaction()->endDrag();
    EXPECT_NE(n->pitch(), pitch) << "the drag moved the note";
    expectReadOnce(from, "after a drag");
}

// ── 3 ────────────────────────────────────────────────────────────────────────────────────────────────
TEST_F(NotationStatusBarPassage, NoteInputIsReadOnceAtItsEnd)
{
    select(m_notes[1]);

    Requests from;
    interaction()->noteInput()->startNoteInput();
    ASSERT_TRUE(interaction()->noteInput()->isNoteInputMode());
    expectNothingRead(from, "note input started");
    expectNoReadingShown("note input started");
    for (int step : { 0, 2, 4 }) {                             // C, E, G
        NoteInputParams params;
        params.step = step;
        interaction()->noteInput()->addNote(params, mu::notation::NoteAddingMode::NextChord);
        expectNothingRead(from, "a note entered");
        expectNoReadingShown("a note entered");
    }
    interaction()->noteInput()->endNoteInput();
    expectReadOnce(from, "after note input");
}

// ── 4 ────────────────────────────────────────────────────────────────────────────────────────────────
TEST_F(NotationStatusBarPassage, TextEditingIsReadOnceAtItsEnd)
{
    m_score->startCmd(muse::TranslatableString::untranslatable("test: a staff text"));
    StaffText* staffText = Factory::createStaffText(m_notes[0]->chord()->segment());
    staffText->setTrack(0);
    staffText->setParent(m_notes[0]->chord()->segment());
    staffText->setPlainText(u"dolce");
    m_score->undoAddElement(staffText);
    m_score->endCmd();

    Requests from;
    interaction()->startEditText(staffText);
    ASSERT_TRUE(interaction()->isTextEditingStarted());
    // Starting to edit selects the text; put the selection back on a note, so that the editing alone keeps it unread.
    m_score->select(m_notes[1], SelectType::SINGLE);
    for (int i = 0; i < 3; ++i) {
        signal();                                              // as the blinking text cursor and every key do
        expectNothingRead(from, "text editing");
        expectNoReadingShown("text editing");
    }
    interaction()->endEditText();
    ASSERT_FALSE(interaction()->isTextEditingStarted());
    expectReadOnce(from, "after text editing");
}

// ── 5 ────────────────────────────────────────────────────────────────────────────────────────────────
TEST_F(NotationStatusBarPassage, MovingAGripIsReadOnceAtItsEnd)
{
    m_score->startCmd(muse::TranslatableString::untranslatable("test: a slur"));
    Slur* slur = m_score->addSlur(m_notes[0]->chord(), m_notes[1]->chord(), nullptr);
    m_score->endCmd();
    ASSERT_TRUE(slur && !slur->segmentsEmpty());
    select(m_notes[1]);

    Requests from;
    interaction()->startEditGrip(slur->frontSegment(), Grip::END);
    ASSERT_TRUE(interaction()->isGripEditStarted());
    signal();
    expectNothingRead(from, "a grip in hand");
    expectNoReadingShown("a grip in hand");
    interaction()->endEditGrip();
    signal();
    expectReadOnce(from, "after a grip");
}

// ── 6 ────────────────────────────────────────────────────────────────────────────────────────────────
TEST_F(NotationStatusBarPassage, EachFinishedStepIsReadOnce)
{
    select(m_notes[1]);

    for (int i = 0; i < 2; ++i) {
        Requests from;
        interaction()->movePitch(mu::notation::MoveDirection::Up, mu::notation::PitchMode::CHROMATIC);
        expectReadOnce(from, "an arrow key moved the note");
    }
    Requests from;
    interaction()->undo();
    expectReadOnce(from, "undo");

    from = Requests();
    const std::string shown = text();
    for (int i = 0; i < 3; ++i) {
        signal();
    }
    expectNothingRead(from, "signals without a change");
    EXPECT_EQ(text(), shown);
}

// The Properties panel, the concert pitch switch and others send their notationChanged before they close the command.
TEST_F(NotationStatusBarPassage, AChangeThatSignalsBeforeItEndsIsReadOnceAtItsEnd)
{
    Note* n = m_notes[1];
    select(n);
    EXPECT_NE(text().find("Chord:"), std::string::npos) << text();

    Requests from;
    m_notation->undoStack()->prepareChanges(muse::TranslatableString::untranslatable("test: a property"));
    n->undoChangeProperty(Pid::VISIBLE, false);
    signal();
    expectNothingRead(from, "a command still open");
    expectNoReadingShown("a command still open");
    m_notation->undoStack()->commitChanges();
    expectReadOnce(from, "the command closed");
}

// ── 7 ────────────────────────────────────────────────────────────────────────────────────────────────
TEST_F(NotationStatusBarPassage, EachStepOfAReadingReadsItsOwnBarsOnly)
{
    namespace pg = passageguard;
    // jp_passage: a chain tied from bar 8 to bar 10, a change of meter at bar 15; rt_sounding: a pedal over bars 3 to 8
    struct Click { const char16_t* file; std::vector<int> bars; const char* used; };
    for (const Click& c : { Click { u"../../../composing/tests/data/jp_passage.mscx", { 1, 8, 12, 15, 20 }, pg::kTieAhead },
                            Click { u"../../../composing/tests/data/rt_sounding.mscx", { 1, 6, 8, 10 }, pg::kPedalBack } }) {
        const pg::Fixture f(c.file);
        ASSERT_TRUE(f.score);
        int clicks = 0;
        int used = 0;
        for (const Note* n : notesOf(f.score)) {
            const int start = n->tick().ticks();
            const int bar = f.barAt(start);
            if (std::find(c.bars.begin(), c.bars.end(), bar) == c.bars.end() || start != f.start(bar)) {
                continue;
            }
            ++clicks;
            const std::string name = f.name + " bar " + std::to_string(bar);
            const auto request = [&](const joint::BoundedSpanObserver& observer) {
                return joint::produceBoundedNotationRecord(
                    f.score, std::string(), start, start + n->chord()->actualTicks().ticks(),
                    joint::kPlaceholderBoundedSpanSettings, mu::notation::chordTrackExcludeStaves(f.score), observer);
            };
            // the request the status bar makes, step by step
            pg::nm::ReadRecorder recorder;
            const joint::BoundedSpanResult r = request([&](const joint::BoundedSpanStep& s) {
                used += static_cast<int>(pg::expectInside(f, recorder.take(), f.barAt(s.fromTick), f.barAt(s.toTick - 1),
                                                          name + ", step " + std::to_string(s.step)).count(c.used));
            });
            ASSERT_TRUE(r.ok) << name << ": " << r.error;
            EXPECT_GE(r.lastStep, 1) << name << ": it grew";
            pg::expectInside(f, recorder.take(), bar, bar, name + ", the selection's record");

            // the status bar reads that and nothing else
            const pg::nm::ReadRecord statusBar = pg::recordOf([&]() {
                const std::string shown = mu::notation::harmonicAnnotation(n);
                EXPECT_NE(shown.find("key:"), std::string::npos) << name << ": " << shown;
            });
            pg::expectSameReads(statusBar, pg::recordOf([&]() { request({}); }), name + ", the status bar");
        }
        EXPECT_EQ(clicks, static_cast<int>(c.bars.size())) << f.name;
        EXPECT_GT(used, 0) << f.name << ": no use of " << c.used;
    }
}

// ── 8 ────────────────────────────────────────────────────────────────────────────────────────────────
TEST_F(NotationStatusBarPassage, AChangedDisplaySettingShowsAtOnce)
{
    m_cfg->setAnalyzeForChordFunction(false);
    m_cfg->setShowRomanNumeralsInStatusBar(true);
    m_cfg->setShowNashvilleNumbersInStatusBar(false);
    Note* n = m_notes[1];
    select(n);
    ASSERT_NE(text().find("key:"), std::string::npos) << text();

    // Each change alters the text, so a signal that is not listened to is seen.
    const struct {
        const char* name;
        std::function<void()> change;
    } changes[] = {
        { "showKeyModeInStatusBar", [this]() { m_cfg->setShowKeyModeInStatusBar(false); } },
        { "analyzeForChordFunction", [this]() { m_cfg->setAnalyzeForChordFunction(true); } },
        { "showRomanNumeralsInStatusBar", [this]() { m_cfg->setShowRomanNumeralsInStatusBar(false); } },
        { "showNashvilleNumbersInStatusBar", [this]() { m_cfg->setShowNashvilleNumbersInStatusBar(true); } },
        { "analysisAlternatives", [this]() { m_cfg->setAnalysisAlternatives(1); } },
        { "analyzeForChordSymbols", [this]() { m_cfg->setAnalyzeForChordSymbols(false); } },
        { "analyzeForChordSymbols, back", [this]() { m_cfg->setAnalyzeForChordSymbols(true); } },
        { "showChordSymbolsInStatusBar", [this]() { m_cfg->setShowChordSymbolsInStatusBar(false); } },
    };
    for (const auto& c : changes) {
        const std::string old = text();
        const Requests from;
        c.change();
        const Requests d = since(from);
        EXPECT_NE(text(), old) << c.name;
        const Requests before;
        const std::string reading = mu::notation::harmonicAnnotation(n);
        EXPECT_FALSE(reading.empty()) << c.name;
        EXPECT_NE(text().find(reading), std::string::npos) << c.name << ": " << text() << " / " << reading;
        EXPECT_EQ(d.whole, 0u) << c.name;
        EXPECT_EQ(d.span, since(before).span) << c.name << ": read once";
    }
}

TEST_F(NotationStatusBarPassage, AChangedDisplaySettingReadsNothingDuringNoteInput)
{
    select(m_notes[1]);
    interaction()->noteInput()->startNoteInput();
    const Requests from;
    m_cfg->setShowKeyModeInStatusBar(false);
    expectNothingRead(from, "a setting changed during note input");
    expectNoReadingShown("a setting changed during note input");
    interaction()->noteInput()->endNoteInput();
}

// ── 9 ────────────────────────────────────────────────────────────────────────────────────────────────
// An arrow key as the program gets it: Qt sends ShortcutOverride to the object with the focus, then the shortcut moves the note.
class NotationStatusBarHeldKey : public NotationStatusBarPassage
{
protected:
    void send(QEvent::Type type, int key, bool autoRepeat)
    {
        QKeyEvent event(type, key, Qt::NoModifier, QString(), autoRepeat);
        QCoreApplication::sendEvent(&m_focusObject, &event);
    }

    void sendPlain(QEvent::Type type)
    {
        QEvent event(type);
        QCoreApplication::sendEvent(&m_focusObject, &event);
    }

    void arrowUp(bool autoRepeat)
    {
        send(QEvent::ShortcutOverride, Qt::Key_Up, autoRepeat);
        interaction()->movePitch(mu::notation::MoveDirection::Up, mu::notation::PitchMode::CHROMATIC);
    }

    // The first press is read, three repeats are not.
    void holdArrowUp()
    {
        Requests from;
        arrowUp(/*autoRepeat*/ false);
        expectReadOnce(from, "the first press");

        from = Requests();
        const int pitch = m_notes[1]->pitch();
        for (int i = 0; i < 3; ++i) {
            send(QEvent::KeyRelease, Qt::Key_Up, /*autoRepeat*/ true);
            arrowUp(/*autoRepeat*/ true);
            expectNothingRead(from, "a repeat");
            expectNoReadingShown("a repeat");
        }
        EXPECT_EQ(m_notes[1]->pitch(), pitch + 3) << "each repeat moved the note";
    }

    QObject m_focusObject;
};

TEST_F(NotationStatusBarHeldKey, AHeldArrowKeyIsReadOnceAtItsRelease)
{
    select(m_notes[1]);
    holdArrowUp();

    Requests from;
    send(QEvent::KeyRelease, Qt::Key_Shift, false);
    expectNothingRead(from, "another key released");
    send(QEvent::KeyRelease, Qt::Key_Up, false);
    expectReadOnce(from, "the release");

    from = Requests();
    arrowUp(/*autoRepeat*/ false);
    send(QEvent::KeyRelease, Qt::Key_Up, false);
    expectReadOnce(from, "a single press and its release");
}

// So it is for a held key that types or navigates elsewhere, and for every other notation that is open.
TEST_F(NotationStatusBarHeldKey, AHeldKeyThatChangesNothingLeavesTheReading)
{
    select(m_notes[1]);
    const std::string shown = text();
    ASSERT_NE(shown.find("Chord:"), std::string::npos) << shown;

    const Requests from;
    for (bool autoRepeat : { false, true, true }) {
        send(QEvent::ShortcutOverride, Qt::Key_A, autoRepeat);
        send(QEvent::KeyPress, Qt::Key_A, autoRepeat);
        EXPECT_EQ(text(), shown);
    }
    send(QEvent::KeyRelease, Qt::Key_A, false);
    EXPECT_EQ(text(), shown);
    expectNothingRead(from, "a held key that changes nothing");
}

TEST_F(NotationStatusBarHeldKey, AHeldArrowKeyEndsWithoutItsRelease)
{
    select(m_notes[1]);

    for (QEvent::Type type : { QEvent::FocusOut, QEvent::WindowDeactivate, QEvent::ApplicationDeactivate, QEvent::MouseButtonPress }) {
        holdArrowUp();
        const Requests from;
        sendPlain(type);
        expectReadOnce(from, "the focus is lost, or the mouse is pressed");
        const Requests again;
        sendPlain(type);
        expectNothingRead(again, "the same event again");
        for (int i = 0; i < 4; ++i) {
            interaction()->undo();
        }
    }

    holdArrowUp();
    const Requests from;
    send(QEvent::ShortcutOverride, Qt::Key_F5, false);
    expectReadOnce(from, "another key is pressed");
}
