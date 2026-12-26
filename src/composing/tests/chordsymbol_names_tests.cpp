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

// The chord names ChordSymbolFormatter::formatSymbol writes: how a root and a bass are spelled in a key, the German
// names, and the endings of the less common chords. The cases come from chordanalyzer_tests.cpp, where the old chord
// analyzer made the chord; here each chord is built directly, so the tests depend on the writer alone (fix plan run 14,
// piece M; loss check of 2026-12-25, section C3). Every expected name is the one the earlier test expected.
//
// A root or bass spelling (tpc) is given in the numbering the earlier tests used (F=14, C=15, ... B=20; a sharp adds 7,
// a flat takes 7 away). MuseScore's own numbering is one less. The writer takes both, and each case is checked in both.

#include <gtest/gtest.h>

#include <cctype>
#include <string>
#include <vector>

#include "composing/analysis/chord/chordanalyzer.h"
#include "composing/analysis/chord/chordsymbolformatter.h"

using namespace mu::composing::analysis;

namespace {
using E = Extension;
using Q = ChordQuality;
using Spelling = ChordSymbolFormatter::NoteSpelling;

struct NamedChord {
    int rootPc = 0;
    int rootTpc = -1;     // -1: unknown
    Q quality = Q::Major;
    std::vector<E> extensions;
    int bassPc = -1;      // -1: the root is the bass
    int bassTpc = -1;
};

std::string nameOf(const NamedChord& c, int keyFifths, Spelling spelling, int tpcShift)
{
    const auto shifted = [tpcShift](int tpc) { return tpc < 0 ? tpc : tpc + tpcShift; };
    ChordAnalysisResult r;
    r.identity.rootPc = c.rootPc;
    r.identity.rootTpc = shifted(c.rootTpc);
    r.identity.bassPc = c.bassPc < 0 ? c.rootPc : c.bassPc;
    r.identity.bassTpc = shifted(c.bassPc < 0 ? c.rootTpc : c.bassTpc);
    r.identity.quality = c.quality;
    for (E e : c.extensions) {
        setExtension(r.identity.extensions, e);
    }
    return ChordSymbolFormatter::formatSymbol(r, keyFifths, ChordSymbolFormatter::Options{ spelling });
}

// The name, which must be the same in both numberings.
std::string name(const NamedChord& c, int keyFifths, Spelling spelling = Spelling::Standard)
{
    const std::string earlier = nameOf(c, keyFifths, spelling, 0);
    EXPECT_EQ(nameOf(c, keyFifths, spelling, -1), earlier) << "in MuseScore's own numbering of the spellings";
    return earlier;
}
} // namespace

// ── a flat root in a flat key ────────────────────────────────────────────────────────────────────────

TEST(Composing_ChordSymbolNamesTests, FlatRootsInTheirOwnFlatKeys)
{
    EXPECT_EQ(name({ 8, 11 }, -4), "Ab");
    EXPECT_EQ(name({ 6, 9 }, -6), "Gb");
    EXPECT_EQ(name({ 1, 10 }, -5), "Db");
    EXPECT_EQ(name({ 3, 12 }, -3), "Eb");
    EXPECT_EQ(name({ 10, 13 }, -2), "Bb");
    EXPECT_EQ(name({ 8, 11, Q::Major, { E::MajorSeventh } }, -4), "AbMaj7");
}

// ── a flat root where the key has no flats ───────────────────────────────────────────────────────────

TEST(Composing_ChordSymbolNamesTests, FlatRootsInCMajorStayFlat)
{
    EXPECT_EQ(name({ 10, 13 }, 0), "Bb");
    EXPECT_EQ(name({ 3, 12 }, 0), "Eb");
    EXPECT_EQ(name({ 8, 11 }, 0), "Ab");
    EXPECT_EQ(name({ 10, 13, Q::Suspended4 }, 0).substr(0, 2), "Bb");
}

TEST(Composing_ChordSymbolNamesTests, SharpRootInASharpKeyStaysSharp)
{
    EXPECT_EQ(name({ 8, 23, Q::Minor }, 4), "G#m");
}

// ── an unknown spelling: the key signature decides ───────────────────────────────────────────────────

TEST(Composing_ChordSymbolNamesTests, UnknownSpellingFollowsTheKeySignature)
{
    EXPECT_EQ(name({ 10, -1 }, -5), "Bb");
    EXPECT_EQ(name({ 3, -1, Q::Major, {}, 10, -1 }, -3), "Eb/Bb");   // the bass too
}

// ── D sharp written where E flat is meant ────────────────────────────────────────────────────────────

TEST(Composing_ChordSymbolNamesTests, DSharpInAFlatKeyIsEFlat)
{
    EXPECT_EQ(name({ 3, 24 }, -2), "Eb");
}

TEST(Composing_ChordSymbolNamesTests, DSharpWithoutSharpsInTheKeyIsEFlat)
{
    EXPECT_EQ(name({ 3, 24 }, 0).substr(0, 2), "Eb");

    const std::string overDSharp = name({ 10, 13, Q::Major, {}, 3, 24 }, 0);   // B flat major over D sharp
    EXPECT_EQ(overDSharp.find("D#"), std::string::npos) << overDSharp;
    EXPECT_NE(overDSharp.find("Eb"), std::string::npos) << overDSharp;
}

TEST(Composing_ChordSymbolNamesTests, DSharpInEMajorStaysDSharp)
{
    EXPECT_EQ(name({ 3, 24, Q::Minor }, 4).substr(0, 2), "D#");
}

// ── B and E in keys of many flats ────────────────────────────────────────────────────────────────────

TEST(Composing_ChordSymbolNamesTests, BAndEInKeysOfManyFlats)
{
    EXPECT_EQ(name({ 11, 20, Q::Minor }, -5).substr(0, 2), "Cb");
    EXPECT_EQ(name({ 4, 19 }, -6).substr(0, 2), "Fb");
    EXPECT_EQ(name({ 11, 20, Q::Minor }, -3)[0], 'B') << "three flats are not enough for C flat";
}

// ── the German names: H for B, B for B flat ──────────────────────────────────────────────────────────

TEST(Composing_ChordSymbolNamesTests, GermanNames)
{
    const NamedChord b { 11, 20 };
    const NamedChord bFlat { 10, 13 };
    EXPECT_EQ(name(b, 5, Spelling::Standard), "B");
    EXPECT_EQ(name(bFlat, -2, Spelling::Standard), "Bb");
    EXPECT_EQ(name(b, 5, Spelling::German), "H");
    EXPECT_EQ(name(bFlat, -2, Spelling::German), "B");
    EXPECT_EQ(name(b, 5, Spelling::GermanPure), "H");
    EXPECT_EQ(name(bFlat, -2, Spelling::GermanPure), "B");
    EXPECT_EQ(name({ 0, 15 }, 0, Spelling::German), "C") << "other names do not change";
    EXPECT_EQ(name({ 8, 11 }, -4, Spelling::German), "Ab") << "other names do not change";
}

// ── the endings of less common chords, as MuseScore's chord list writes them ─────────────────────────

TEST(Composing_ChordSymbolNamesTests, EndingsOfLessCommonChords)
{
    EXPECT_EQ(name({ 0, -1, Q::Suspended4, { E::FlatNinth } }, 0), "Csusb9");
    EXPECT_EQ(name({ 0, -1, Q::Suspended4, { E::SharpEleventh } }, 0), "Csus#4");
    EXPECT_EQ(name({ 0, -1, Q::Major, { E::FlatFifth } }, 0), "C5b");
    EXPECT_EQ(name({ 0, -1, Q::Major, { E::MajorSeventh, E::NaturalNinth, E::OmitsThird } }, 0), "CMaj9(no 3)");
}

// ── after the slash stands a note name, never a chord name ("BbMaj7add13/C7b9/Bb" was written once) ──

TEST(Composing_ChordSymbolNamesTests, NoChordNameInTheBass)
{
    const auto expectPlainBass = [](const std::string& symbol) {
        const size_t slash = symbol.find('/');
        if (slash == std::string::npos) {
            return false;
        }
        const std::string bass = symbol.substr(slash + 1);
        EXPECT_FALSE(bass.empty()) << symbol;
        EXPECT_LE(bass.size(), 3u) << symbol;
        EXPECT_TRUE(!bass.empty() && std::isupper(static_cast<unsigned char>(bass[0]))) << symbol;
        EXPECT_EQ(bass.find('/'), std::string::npos) << symbol;
        return true;
    };

    // The chord of the earlier test: B flat with a major seventh and a thirteenth, over F, in B flat major.
    const std::string symbol = name({ 10, -1, Q::Major, { E::MajorSeventh, E::NaturalThirteenth }, 5, -1 }, -2);
    EXPECT_EQ(symbol.substr(0, 2), "Bb") << symbol;
    EXPECT_TRUE(expectPlainBass(symbol)) << symbol;

    // The same over every other bass, in every key signature.
    for (int keyFifths = -7; keyFifths <= 7; ++keyFifths) {
        for (int bassPc = 0; bassPc < 12; ++bassPc) {
            if (bassPc != 10) {
                expectPlainBass(name({ 10, -1, Q::Major, { E::MajorSeventh, E::NaturalThirteenth }, bassPc, -1 }, keyFifths));
            }
        }
    }
}
