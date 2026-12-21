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

// ── The note seam's record cache (OI-387; the fix plan's run 1, piece P2) ─────────────────────────────
//
// With useJointNotationRecord ON, analyzeHarmonicContextAtTick reads the whole-score joint notation record.
// The record cache (noteSeamRecord in notationcomposingbridge.cpp) produces that record once per score edit
// and serves it to every later query on the same score state. These tests count whole-score produces with
// notationRecordProduceCount() (jointnotationproducer.h) and pin:
//   1. two queries at different ticks of one score: one produce;
//   2. an edit between two queries: two produces;
//   3. an undo then a new edit (the undo index back at its earlier value): a produce again; a redo too;
//   4. inside an open command: a produce on every query, and nothing stored;
//   5. the context served from the cache equals the context of a fresh produce;
//   6. a score deleted and another loaded never gets the first one's record; and the two flushes.
// Before the cache, every query produced, so the "no produce" expectations below fail on that code.

#include <algorithm>
#include <cstdint>
#include <iostream>
#include <memory>
#include <set>
#include <vector>

#include <gtest/gtest.h>

#include "global/types/translatablestring.h"
#include "modularity/ioc.h"

#include "composing/icomposinganalysisconfiguration.h"
#include "composing/analysis/joint/jointnotationproducer.h"   // notationRecordProduceCount

#include "engraving/dom/chord.h"
#include "engraving/dom/chordrest.h"
#include "engraving/dom/masterscore.h"
#include "engraving/dom/note.h"
#include "engraving/dom/segment.h"
#include "engraving/editing/editnote.h"
#include "engraving/editing/undo.h"

#include "engraving/tests/utils/scorerw.h"

#include "notation/internal/notationcomposingbridge.h"

#include "test_helpers.h"

using namespace mu::engraving;

namespace joint = mu::composing::analysis::joint;
using mu::notation::NoteHarmonicContext;

namespace {

// A fixture the record arm decodes to a non-empty record (the one notationnoteseam_record_tests.cpp uses).
const String kFixture = u"harmony_pinning_i_iv_v_i.mscx";

// RAII: the record arm ON for a test, OFF on scope exit (as RecordArmFlag in
// notationnoteseam_record_tests.cpp, whose helper is local to that file).
struct RecordArmOn {
    std::shared_ptr<mu::composing::IComposingAnalysisConfiguration> cfg{ analysisConfig() };
    RecordArmOn()
    {
        if (cfg) {
            cfg->setUseRegionalAccumulation(true);
            cfg->setUseJointNotationRecord(true);
        }
        mu::notation::clearHarmonicDecodeCacheForTesting();
    }

    ~RecordArmOn()
    {
        mu::notation::clearHarmonicDecodeCacheForTesting();
        if (cfg) {
            cfg->setUseJointNotationRecord(false);
        }
    }
};

std::uint64_t produces()
{
    return joint::notationRecordProduceCount();
}

// The first note at each chord-bearing tick of the analyzed (not excluded) staves, in tick order.
struct NoteAt { int tick; Note* note; };
std::vector<NoteAt> analyzedNotes(MasterScore* score, const std::set<size_t>& exclude)
{
    std::vector<NoteAt> out;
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
            const int tick = seg->tick().ticks();
            if (seenTicks.insert(tick).second) {
                out.push_back({ tick, toChord(cr)->notes().front() });
            }
        }
    }
    return out;
}

NoteHarmonicContext query(MasterScore* score, int tick, const std::set<size_t>& exclude)
{
    return mu::notation::analyzeHarmonicContextAtTick(score, Fraction::fromTicks(tick), 0, exclude);
}

::testing::AssertionResult sameContext(const NoteHarmonicContext& a, const NoteHarmonicContext& b)
{
    if (a.keyFifths != b.keyFifths) {
        return ::testing::AssertionFailure() << "keyFifths";
    }
    if (a.keyMode != b.keyMode) {
        return ::testing::AssertionFailure() << "keyMode";
    }
    if (a.keyConfidence != b.keyConfidence) {
        return ::testing::AssertionFailure() << "keyConfidence";
    }
    if (a.wasRegional != b.wasRegional) {
        return ::testing::AssertionFailure() << "wasRegional";
    }
    if (a.chordResults.size() != b.chordResults.size()) {
        return ::testing::AssertionFailure() << "chordResults size";
    }
    for (size_t i = 0; i < a.chordResults.size(); ++i) {
        const auto& ia = a.chordResults[i].identity;
        const auto& ib = b.chordResults[i].identity;
        const auto& fa = a.chordResults[i].function;
        const auto& fb = b.chordResults[i].function;
        if (ia.rootPc != ib.rootPc || ia.bassPc != ib.bassPc || ia.quality != ib.quality
            || ia.extensions != ib.extensions || ia.score != ib.score) {
            return ::testing::AssertionFailure() << "chordResults[" << i << "] identity";
        }
        if (fa.degree != fb.degree || fa.diatonicToKey != fb.diatonicToKey
            || fa.keyTonicPc != fb.keyTonicPc || fa.keyMode != fb.keyMode) {
            return ::testing::AssertionFailure() << "chordResults[" << i << "] function";
        }
    }
    return ::testing::AssertionSuccess();
}

// One undoable edit: the note up an octave (same spelling), as one committed command.
void editOctaveUp(MasterScore* score, Note* note)
{
    score->startCmd(muse::TranslatableString::untranslatable("note seam record cache test edit"));
    EditNote::undoChangePitch(score, note, note->pitch() + 12, note->tpc1(), note->tpc2());
    score->endCmd();
}

// The context at `tick` from a fresh produce: the cache flushed first (one produce).
NoteHarmonicContext freshQuery(MasterScore* score, int tick, const std::set<size_t>& exclude)
{
    mu::notation::clearHarmonicDecodeCacheForTesting();
    return query(score, tick, exclude);
}

} // namespace

class NotationNoteSeamRecordCache : public ::testing::Test {};

// ── 1. two queries at different ticks of one score: one produce ──────────────────────────────────────
TEST_F(NotationNoteSeamRecordCache, TwoTicksOfOneScoreProduceOnce)
{
    RecordArmOn arm;
    ASSERT_TRUE(arm.cfg) << "IComposingAnalysisConfiguration not registered";

    MasterScore* score = ScoreRW::readScore(kFixture);
    ASSERT_TRUE(score);
    const std::set<size_t> exclude = mu::notation::chordTrackExcludeStaves(score);
    const std::vector<NoteAt> notes = analyzedNotes(score, exclude);
    ASSERT_GE(notes.size(), 2u);

    const std::uint64_t c0 = produces();
    const NoteHarmonicContext a = query(score, notes.front().tick, exclude);
    EXPECT_EQ(produces() - c0, 1u) << "the first query produces the record";
    const NoteHarmonicContext b = query(score, notes.back().tick, exclude);
    EXPECT_EQ(produces() - c0, 1u) << "a second query at another tick of the same score must not produce";
    EXPECT_FALSE(a.chordResults.empty());
    EXPECT_FALSE(b.chordResults.empty());

    delete score;
}

// ── 2. an edit between two queries: two produces ─────────────────────────────────────────────────────
TEST_F(NotationNoteSeamRecordCache, EditBetweenQueriesProducesAgain)
{
    RecordArmOn arm;
    ASSERT_TRUE(arm.cfg);

    MasterScore* score = ScoreRW::readScore(kFixture);
    ASSERT_TRUE(score);
    const std::set<size_t> exclude = mu::notation::chordTrackExcludeStaves(score);
    const std::vector<NoteAt> notes = analyzedNotes(score, exclude);
    ASSERT_GE(notes.size(), 2u);
    const int t0 = notes.front().tick;
    const int t1 = notes.back().tick;

    const std::uint64_t c0 = produces();
    query(score, t0, exclude);
    editOctaveUp(score, notes.front().note);
    const NoteHarmonicContext afterEdit = query(score, t1, exclude);
    EXPECT_EQ(produces() - c0, 2u) << "an edit between two queries: one produce each";
    query(score, t0, exclude);
    EXPECT_EQ(produces() - c0, 2u) << "a further query on the edited score must not produce";

    // what the cache served after the edit is what a fresh produce of the edited score gives
    const NoteHarmonicContext fresh = freshQuery(score, t1, exclude);
    EXPECT_TRUE(sameContext(afterEdit, fresh));

    delete score;
}

// ── 3. an undo then a new edit (the undo index back at its earlier value), and a redo ────────────────
TEST_F(NotationNoteSeamRecordCache, UndoThenNewEditAndRedoProduceAgain)
{
    RecordArmOn arm;
    ASSERT_TRUE(arm.cfg);

    MasterScore* score = ScoreRW::readScore(kFixture);
    ASSERT_TRUE(score);
    const std::set<size_t> exclude = mu::notation::chordTrackExcludeStaves(score);
    const std::vector<NoteAt> notes = analyzedNotes(score, exclude);
    ASSERT_GE(notes.size(), 2u);
    const int t = notes.front().tick;

    const std::uint64_t c0 = produces();
    query(score, t, exclude);                                       // +1
    editOctaveUp(score, notes.front().note);                        // edit A
    const size_t indexAfterA = score->undoStack()->currentIndex();
    query(score, t, exclude);                                       // +1 (2)
    EXPECT_EQ(produces() - c0, 2u);

    score->undoRedo(/*undo*/ true, nullptr);                        // undo A (sent; no query here)
    editOctaveUp(score, notes.back().note);                         // edit B, another note
    ASSERT_EQ(score->undoStack()->currentIndex(), indexAfterA)
        << "the undo index is back at its value after edit A: an index key would serve A's record";
    const NoteHarmonicContext afterB = query(score, t, exclude);    // +1 (3)
    EXPECT_EQ(produces() - c0, 3u) << "after an undo and a new edit the record must be produced again";
    query(score, t, exclude);
    EXPECT_EQ(produces() - c0, 3u) << "a further query on the same state must not produce";
    EXPECT_TRUE(sameContext(afterB, freshQuery(score, t, exclude)));   // +1 (4): the flushed reference

    const std::uint64_t c1 = produces();
    score->undoRedo(/*undo*/ true, nullptr);                        // undo B
    query(score, t, exclude);
    EXPECT_EQ(produces() - c1, 1u) << "an undo must make the next query produce";
    score->undoRedo(/*undo*/ false, nullptr);                       // redo B
    query(score, t, exclude);
    EXPECT_EQ(produces() - c1, 2u) << "a redo must make the next query produce";

    delete score;
}

// ── 4. inside an open command: a produce on every query, and nothing stored ──────────────────────────
TEST_F(NotationNoteSeamRecordCache, OpenCommandProducesOnEveryQueryAndStoresNothing)
{
    RecordArmOn arm;
    ASSERT_TRUE(arm.cfg);

    MasterScore* score = ScoreRW::readScore(kFixture);
    ASSERT_TRUE(score);
    const std::set<size_t> exclude = mu::notation::chordTrackExcludeStaves(score);
    const std::vector<NoteAt> notes = analyzedNotes(score, exclude);
    ASSERT_GE(notes.size(), 2u);
    const int t0 = notes.front().tick;
    const int t1 = notes.back().tick;

    // (a) nothing cached, a command opened, three queries, the command rolled back unchanged (nothing sent)
    const std::uint64_t c0 = produces();
    score->startCmd(muse::TranslatableString::untranslatable("note seam record cache test command"));
    ASSERT_TRUE(score->undoStack()->hasActiveCommand());
    query(score, t0, exclude);
    query(score, t1, exclude);
    query(score, t0, exclude);
    EXPECT_EQ(produces() - c0, 3u) << "inside an open command every query produces";
    score->endCmd(/*rollback*/ true);
    ASSERT_FALSE(score->undoStack()->hasActiveCommand());
    query(score, t0, exclude);
    EXPECT_EQ(produces() - c0, 4u) << "nothing produced inside the command was stored";
    query(score, t1, exclude);
    EXPECT_EQ(produces() - c0, 4u) << "outside the command the record is cached again";

    // (b) a cached record, a command opened and an edit made inside it: the query inside the command is
    //     not served the record cached before it, and the committed command makes the next query produce
    const std::uint64_t c1 = produces();
    score->startCmd(muse::TranslatableString::untranslatable("note seam record cache test command"));
    EditNote::undoChangePitch(score, notes.front().note, notes.front().note->pitch() + 12,
                              notes.front().note->tpc1(), notes.front().note->tpc2());
    query(score, t0, exclude);
    EXPECT_EQ(produces() - c1, 1u) << "a query inside the command produces fresh";
    score->endCmd();
    const NoteHarmonicContext after = query(score, t0, exclude);
    EXPECT_EQ(produces() - c1, 2u) << "the committed command is sent: the next query produces";
    query(score, t1, exclude);
    EXPECT_EQ(produces() - c1, 2u) << "after the command the record is cached again";
    EXPECT_TRUE(sameContext(after, freshQuery(score, t0, exclude)));

    delete score;
}

// ── 5. the context served from the cache equals the context of a fresh produce ───────────────────────
TEST_F(NotationNoteSeamRecordCache, CachedContextEqualsFreshProduce)
{
    RecordArmOn arm;
    ASSERT_TRUE(arm.cfg);

    MasterScore* score = ScoreRW::readScore(kFixture);
    ASSERT_TRUE(score);
    const std::set<size_t> exclude = mu::notation::chordTrackExcludeStaves(score);
    const std::vector<NoteAt> notes = analyzedNotes(score, exclude);
    ASSERT_FALSE(notes.empty());

    // the cached contexts: one produce, then every note tick served from the cache
    const std::uint64_t c0 = produces();
    std::vector<NoteHarmonicContext> cached;
    for (const NoteAt& na : notes) {
        cached.push_back(query(score, na.tick, exclude));
    }
    EXPECT_EQ(produces() - c0, 1u) << "one produce serves every tick of one score state";

    // the fresh contexts: a produce per sampled tick (at most six, spread over the score)
    const size_t samples = std::min<size_t>(6, notes.size());
    int compared = 0;
    for (size_t k = 0; k < samples; ++k) {
        const size_t i = (samples == 1) ? 0 : k * (notes.size() - 1) / (samples - 1);
        const std::uint64_t before = produces();
        const NoteHarmonicContext fresh = freshQuery(score, notes[i].tick, exclude);
        EXPECT_EQ(produces() - before, 1u);
        EXPECT_TRUE(sameContext(cached[i], fresh)) << "tick " << notes[i].tick;
        ++compared;
    }
    EXPECT_GT(compared, 0);

    delete score;
}

// ── 6. a deleted score's record is never served to another score; the two flushes ────────────────────
TEST_F(NotationNoteSeamRecordCache, DeletedScoreNeverServesItsRecord)
{
    RecordArmOn arm;
    ASSERT_TRUE(arm.cfg);

    MasterScore* first = ScoreRW::readScore(kFixture);
    ASSERT_TRUE(first);
    const std::set<size_t> exclude = mu::notation::chordTrackExcludeStaves(first);
    const std::vector<NoteAt> firstNotes = analyzedNotes(first, exclude);
    ASSERT_GE(firstNotes.size(), 2u);
    const int t0 = firstNotes.front().tick;
    const int t1 = firstNotes.back().tick;

    const std::uint64_t c0 = produces();
    query(first, t0, exclude);
    ASSERT_EQ(produces() - c0, 1u);
    const void* firstAddress = first;
    delete first;   // the cache still holds the deleted score's record

    // Load the same file again (same allocation sizes), keeping each load that lands elsewhere alive
    // so the freed address stays the free one, until one lands at the freed address (at most 8 tries).
    std::vector<MasterScore*> others;
    MasterScore* second = nullptr;
    for (int attempt = 0; attempt < 8; ++attempt) {
        MasterScore* s = ScoreRW::readScore(kFixture);
        ASSERT_TRUE(s);
        if (static_cast<const void*>(s) == firstAddress) {
            second = s;
            break;
        }
        others.push_back(s);
    }
    const bool addressReused = (second != nullptr);
    if (!second) {
        second = others.back();
        others.pop_back();
    }
    std::cout << "[ NOTE     ] note seam record cache: the deleted score's address was "
              << (addressReused ? "REUSED" : "not reused") << " by a later load" << std::endl;
    RecordProperty("scoreAddressReused", addressReused ? 1 : 0);

    // with the same Score* (if reused) and the same undo index (0), the cache must still produce
    const std::uint64_t c1 = produces();
    query(second, t0, exclude);
    EXPECT_EQ(produces() - c1, 1u) << "another score must never be served the deleted score's record";
    query(second, t1, exclude);
    EXPECT_EQ(produces() - c1, 1u) << "the second score's own record is cached";

    // the two flush paths, directly
    const std::uint64_t c2 = produces();
    mu::notation::clearHarmonicDecodeCache();              // what Notation::setScore calls
    query(second, t0, exclude);
    EXPECT_EQ(produces() - c2, 1u) << "clearHarmonicDecodeCache drops the record";
    mu::notation::clearHarmonicDecodeCacheForTesting();
    query(second, t0, exclude);
    EXPECT_EQ(produces() - c2, 2u) << "clearHarmonicDecodeCacheForTesting drops the record";

    delete second;
    for (MasterScore* s : others) {
        delete s;
    }
}
