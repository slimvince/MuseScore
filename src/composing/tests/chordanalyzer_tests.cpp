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

// ── The words of a chord: Roman numerals and chord symbols ───────────────────

#include <gtest/gtest.h>

#include <array>
#include <string>

#include "composing/analysis/chord/chordsymbolformatter.h"

#include "test_helpers.h"

using namespace mu::composing::analysis;

// ── Roman Numeral Formatter Tests ─────────────────────────────────────────────
//
// Direct unit tests for ChordSymbolFormatter::formatRomanNumeral.  All seven
// diatonic degrees, major/minor qualities, 7th extensions, inversions,
// augmented, suspended, and the non-diatonic guard are covered.
//
// ChordAnalysisResult objects are constructed manually via makeRomanResult() so
// these tests are fully decoupled from the chord analysis.

// ── Major-key triads ──────────────────────────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, MajorKey_I)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Major)), "I");
}

TEST(Composing_ChordRomanNumeralTests, MajorKey_ii)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(1, ChordQuality::Minor)), "ii");
}

TEST(Composing_ChordRomanNumeralTests, MajorKey_iii)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(2, ChordQuality::Minor)), "iii");
}

TEST(Composing_ChordRomanNumeralTests, MajorKey_IV)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(3, ChordQuality::Major)), "IV");
}

TEST(Composing_ChordRomanNumeralTests, MajorKey_V)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(4, ChordQuality::Major)), "V");
}

TEST(Composing_ChordRomanNumeralTests, MajorKey_vi)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(5, ChordQuality::Minor)), "vi");
}

TEST(Composing_ChordRomanNumeralTests, MajorKey_viio)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(6, ChordQuality::Diminished)), "viio");
}

// ── Major-key 7th chords ──────────────────────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, MajorKey_IM7)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Major, 0, 0, false, true)), "IM7");
}

TEST(Composing_ChordRomanNumeralTests, MajorKey_ii7)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(1, ChordQuality::Minor, 0, 0, true)), "ii7");
}

TEST(Composing_ChordRomanNumeralTests, MajorKey_iii7)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(2, ChordQuality::Minor, 0, 0, true)), "iii7");
}

TEST(Composing_ChordRomanNumeralTests, MajorKey_IVM7)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(3, ChordQuality::Major, 0, 0, false, true)), "IVM7");
}

TEST(Composing_ChordRomanNumeralTests, MajorKey_V7)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(4, ChordQuality::Major, 0, 0, true)), "V7");
}

TEST(Composing_ChordRomanNumeralTests, MajorKey_vi7)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(5, ChordQuality::Minor, 0, 0, true)), "vi7");
}

TEST(Composing_ChordRomanNumeralTests, MajorKey_viiHalfDim7)
{
    // viiø7 in major — half-diminished seventh built on the leading tone.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(6, ChordQuality::HalfDiminished)), "vii\xc3\xb8" "7");
}

// ── Minor-key triads ──────────────────────────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, MinorKey_i)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Minor)), "i");
}

TEST(Composing_ChordRomanNumeralTests, MinorKey_iio)
{
    // Supertonic diminished triad diatonic to natural minor.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(1, ChordQuality::Diminished)), "iio");
}

TEST(Composing_ChordRomanNumeralTests, MinorKey_III)
{
    // Mediant major triad — the relative major.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(2, ChordQuality::Major)), "III");
}

TEST(Composing_ChordRomanNumeralTests, MinorKey_iv)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(3, ChordQuality::Minor)), "iv");
}

TEST(Composing_ChordRomanNumeralTests, MinorKey_V)
{
    // Dominant major triad from harmonic minor (raised 7th scale degree).
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(4, ChordQuality::Major)), "V");
}

TEST(Composing_ChordRomanNumeralTests, MinorKey_VI)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(5, ChordQuality::Major)), "VI");
}

TEST(Composing_ChordRomanNumeralTests, MinorKey_viio)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(6, ChordQuality::Diminished)), "viio");
}

// ── Minor-key 7th chords ──────────────────────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, MinorKey_i7)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Minor, 0, 0, true)), "i7");
}

TEST(Composing_ChordRomanNumeralTests, MinorKey_iiHalfDim7)
{
    // iiø7 — diatonic half-diminished built on supertonic of natural minor.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(1, ChordQuality::HalfDiminished)), "ii\xc3\xb8" "7");
}

TEST(Composing_ChordRomanNumeralTests, MinorKey_IIIM7)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(2, ChordQuality::Major, 0, 0, false, true)), "IIIM7");
}

TEST(Composing_ChordRomanNumeralTests, MinorKey_iv7)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(3, ChordQuality::Minor, 0, 0, true)), "iv7");
}

TEST(Composing_ChordRomanNumeralTests, MinorKey_V7)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(4, ChordQuality::Major, 0, 0, true)), "V7");
}

TEST(Composing_ChordRomanNumeralTests, MinorKey_VIM7)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(5, ChordQuality::Major, 0, 0, false, true)), "VIM7");
}

TEST(Composing_ChordRomanNumeralTests, MinorKey_viiFullDim7)
{
    // viio7 — fully diminished seventh from harmonic minor.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(6, ChordQuality::Diminished, 0, 0, false, false, true)), "viio7");
}

// ── Augmented chords ──────────────────────────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, AugmentedTriad_I_plus)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Augmented)), "I+");
}

TEST(Composing_ChordRomanNumeralTests, AugmentedDominantSeventh_I_plus_7)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Augmented, 0, 0, true)), "I+7");
}

TEST(Composing_ChordRomanNumeralTests, AugmentedMajorSeventh_I_plus_M7)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Augmented, 0, 0, false, true)), "I+M7");
}

// ── Suspended chords ──────────────────────────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, SuspendedFour_Isus4)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Suspended4)), "Isus4");
}

TEST(Composing_ChordRomanNumeralTests, SuspendedTwo_Isus2)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Suspended2)), "Isus2");
}

TEST(Composing_ChordRomanNumeralTests, SuspendedFour_Vsus4)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(4, ChordQuality::Suspended4)), "Vsus4");
}

// ── HalfDiminished at various degrees ────────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, HalfDim_ii_inMajor)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(1, ChordQuality::HalfDiminished)), "ii\xc3\xb8" "7");
}

TEST(Composing_ChordRomanNumeralTests, HalfDim_iv_inMinor)
{
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(3, ChordQuality::HalfDiminished)), "iv\xc3\xb8" "7");
}

// ── Non-diatonic guard ────────────────────────────────────────────────────────

// Non-diatonic chords now produce chromatic (borrowed) numerals.
TEST(Composing_ChordRomanNumeralTests, NonDiatonic_FlatVII_CMajor)
{
    // Bb major in C major = bVII.  rootPc=10, keyTonicPc=0, Ionian.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(-1, ChordQuality::Major, 10, 10, false, false, false, false, 0, KeySigMode::Ionian)),
              "bVII");
}

TEST(Composing_ChordRomanNumeralTests, NonDiatonic_FlatIII_CMajor)
{
    // Eb major in C major = bIII.  rootPc=3, keyTonicPc=0, Ionian.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(-1, ChordQuality::Major, 3, 3, false, false, false, false, 0, KeySigMode::Ionian)),
              "bIII");
}

TEST(Composing_ChordRomanNumeralTests, NonDiatonic_FlatVI_CMajor)
{
    // Ab major in C major = bVI.  rootPc=8, keyTonicPc=0, Ionian.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(-1, ChordQuality::Major, 8, 8, false, false, false, false, 0, KeySigMode::Ionian)),
              "bVI");
}

TEST(Composing_ChordRomanNumeralTests, NonDiatonic_FlatVII_Minor_CMajor)
{
    // Bb minor in C major = bvii.  rootPc=10, minor quality.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(-1, ChordQuality::Minor, 10, 10, false, false, false, false, 0, KeySigMode::Ionian)),
              "bvii");
}

TEST(Composing_ChordRomanNumeralTests, NonDiatonic_FlatVIIDom7_CMajor)
{
    // Bb7 in C major = bVII7.  rootPc=10, minor seventh.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(-1, ChordQuality::Major, 10, 10, true, false, false, false, 0, KeySigMode::Ionian)),
              "bVII7");
}

// ── Triad inversions ──────────────────────────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, MajorTriad_FirstInversion_I6)
{
    // I6: bass = major third above root.  rootPc=0 (C), bassPc=4 (E).
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Major, 0, 4)), "I6");
}

TEST(Composing_ChordRomanNumeralTests, MajorTriad_SecondInversion_I64)
{
    // I64: bass = fifth above root.  rootPc=0 (C), bassPc=7 (G).
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Major, 0, 7)), "I64");
}

TEST(Composing_ChordRomanNumeralTests, MinorTriad_FirstInversion_i6)
{
    // i6: bass = minor third above root.  rootPc=0 (C), bassPc=3 (Eb).
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Minor, 0, 3)), "i6");
}

TEST(Composing_ChordRomanNumeralTests, DiminishedTriad_FirstInversion_viio6)
{
    // viio6: bass = minor third above root.  rootPc=11 (B), bassPc=2 (D).
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(6, ChordQuality::Diminished, 11, 2)), "viio6");
}

// ── Seventh-chord inversions ──────────────────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, DominantSeventh_FirstInversion_V65)
{
    // V65: bass = major third above root.  rootPc=7 (G), bassPc=11 (B).
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(4, ChordQuality::Major, 7, 11, true)), "V65");
}

TEST(Composing_ChordRomanNumeralTests, DominantSeventh_SecondInversion_V43)
{
    // V43: bass = fifth above root.  rootPc=7 (G), bassPc=2 (D).
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(4, ChordQuality::Major, 7, 2, true)), "V43");
}

TEST(Composing_ChordRomanNumeralTests, DominantSeventh_ThirdInversion_V42)
{
    // V42: bass = minor seventh above root.  rootPc=7 (G), bassPc=5 (F).
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(4, ChordQuality::Major, 7, 5, true)), "V42");
}

TEST(Composing_ChordRomanNumeralTests, MajorSeventh_FirstInversion_IM65)
{
    // IM65: bass = major third above root.  rootPc=0 (C), bassPc=4 (E).
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Major, 0, 4, false, true)), "I65");
}

TEST(Composing_ChordRomanNumeralTests, HalfDim_FirstInversion_viiHalfDim65)
{
    // viiø65: bass = minor third above root.  rootPc=11 (B), bassPc=2 (D).
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(6, ChordQuality::HalfDiminished, 11, 2)),
              "vii\xc3\xb8" "65");
}

TEST(Composing_ChordRomanNumeralTests, FullDim7_FirstInversion_viio65)
{
    // viio65: bass = minor third above root.  rootPc=11 (B), bassPc=2 (D).
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(6, ChordQuality::Diminished, 11, 2, false, false, true)),
              "viio65");
}

// ── Added-sixth chords ────────────────────────────────────────────────────────
//
// I6 = first inversion of I (figured bass).
// I(add6) = tonic with added major sixth — structurally different; the 6th is
// not an inversion tone.  The Roman numeral must not conflate the two.

TEST(Composing_ChordRomanNumeralTests, MajorAdd6_I_add6)
{
    // C6 (C E G A) in root position — no 9th, so pure add6.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Major, 0, 0, false, false, false, true)),
              "I(add6)");
}

TEST(Composing_ChordRomanNumeralTests, MajorSixNine_I69)
{
    // C69 (C D E G A) — both add6 and add9 present → "I69" not "I(add6)".
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Major, 0, 0, false, false, false, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "I69");
}

TEST(Composing_ChordRomanNumeralTests, MinorSixNine_i69)
{
    // Cm69 — minor 6/9 chord.
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Minor, 0, 0, false, false, false, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "i69");
}

TEST(Composing_ChordRomanNumeralTests, MinorAdd6_i_add6)
{
    // Cm6 (C Eb G A) in root position.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Minor, 0, 0, false, false, false, true)),
              "i(add6)");
}

TEST(Composing_ChordRomanNumeralTests, MajorAdd6_IV_add6)
{
    // F6 in C major — IV(add6).
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(3, ChordQuality::Major, 0, 0, false, false, false, true)),
              "IV(add6)");
}

TEST(Composing_ChordRomanNumeralTests, MajorAdd6_VI_add6_inMinor)
{
    // VI(add6) in minor.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(5, ChordQuality::Major, 0, 0, false, false, false, true)),
              "VI(add6)");
}

TEST(Composing_ChordRomanNumeralTests, MajorFirstInversion_I6_isNotAdd6)
{
    // I6 = first inversion (E in bass), NOT an added-sixth chord.
    // Confirming no "(add6)" appears when hasAddedSixth is false.
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(
                  makeRomanResult(0, ChordQuality::Major, 0, 4)), "I6");
}

// ── Higher extensions (9th, 11th, 13th) ─────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, DominantNinth_V9)
{
    // V9: dominant 7th + natural 9th.
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Major, 0, 0, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V9");
}

TEST(Composing_ChordRomanNumeralTests, DominantEleventh_V11)
{
    // V11: dominant 7th + natural 11th (implies 9th).
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Major, 0, 0, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalEleventh);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V11");
}

TEST(Composing_ChordRomanNumeralTests, DominantThirteenth_V13)
{
    // V13: dominant 7th + natural 13th.
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Major, 0, 0, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalEleventh);
    setExtension(r.identity.extensions, Extension::NaturalThirteenth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V13");
}

TEST(Composing_ChordRomanNumeralTests, MajorNinth_IM9)
{
    // IM9: major 7th + natural 9th.
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Major, 0, 0, false, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "IM9");
}

TEST(Composing_ChordRomanNumeralTests, MajorThirteenth_IM13)
{
    // IM13: major 7th + natural 13th.
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Major, 0, 0, false, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalEleventh);
    setExtension(r.identity.extensions, Extension::NaturalThirteenth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "IM13");
}

TEST(Composing_ChordRomanNumeralTests, MinorNinth_ii9)
{
    // ii9: minor 7th + natural 9th.
    ChordAnalysisResult r = makeRomanResult(1, ChordQuality::Minor, 0, 0, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "ii9");
}

TEST(Composing_ChordRomanNumeralTests, MinorEleventh_ii11)
{
    // ii11: minor 7th + natural 11th.
    ChordAnalysisResult r = makeRomanResult(1, ChordQuality::Minor, 0, 0, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalEleventh);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "ii11");
}

TEST(Composing_ChordRomanNumeralTests, MinorThirteenth_vi13)
{
    // vi13: minor 7th + natural 13th.
    ChordAnalysisResult r = makeRomanResult(5, ChordQuality::Minor, 0, 0, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalEleventh);
    setExtension(r.identity.extensions, Extension::NaturalThirteenth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "vi13");
}

// ── Altered extensions ───────────────────────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, DominantFlatNinth_V7b9)
{
    // V7b9: dominant 7th + flat 9th (no natural 9th → level stays at 7).
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Major, 0, 0, true);
    setExtension(r.identity.extensions, Extension::FlatNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7b9");
}

TEST(Composing_ChordRomanNumeralTests, DominantSharpNinth_V7SharpNine)
{
    // V7#9: dominant 7th + sharp 9th.
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Major, 0, 0, true);
    setExtension(r.identity.extensions, Extension::SharpNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7#9");
}

TEST(Composing_ChordRomanNumeralTests, DominantNinthSharpEleven_V9SharpEleven)
{
    // V9#11: dominant 9th + sharp 11th.
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Major, 0, 0, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::SharpEleventh);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V9#11");
}

TEST(Composing_ChordRomanNumeralTests, DominantThirteenthFlatNinth_V13b9)
{
    // V13b9: dominant 13th + flat 9th alteration.
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Major, 0, 0, true);
    setExtension(r.identity.extensions, Extension::FlatNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalEleventh);
    setExtension(r.identity.extensions, Extension::NaturalThirteenth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V13b9");
}

TEST(Composing_ChordRomanNumeralTests, DominantSeventhFlatFive_V7b5)
{
    // V7b5: dominant 7th + flat fifth.
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Major, 0, 0, true);
    setExtension(r.identity.extensions, Extension::FlatFifth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7b5");
}

TEST(Composing_ChordRomanNumeralTests, DominantSeventhSharpFive_V7SharpFive)
{
    // V7#5: dominant 7th + sharp fifth (augmented quality would use "+" instead).
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Major, 0, 0, true);
    setExtension(r.identity.extensions, Extension::SharpFifth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7#5");
}

TEST(Composing_ChordRomanNumeralTests, DominantSeventhFlatNinthSharpEleven_V7b9SharpEleven)
{
    // V7b9#11: multiple alterations stacked.
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Major, 0, 0, true);
    setExtension(r.identity.extensions, Extension::FlatNinth);
    setExtension(r.identity.extensions, Extension::SharpEleventh);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7b9#11");
}

TEST(Composing_ChordRomanNumeralTests, DominantSeventhFlatThirteenth_V7b13)
{
    // V7b13: dominant 7th + flat 13th.
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Major, 0, 0, true);
    setExtension(r.identity.extensions, Extension::FlatThirteenth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7b13");
}

// ── Half-diminished extensions ───────────────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, HalfDimNinth_iiHalfDim9)
{
    // iiø9: half-diminished with natural 9th.
    ChordAnalysisResult r = makeRomanResult(1, ChordQuality::HalfDiminished);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "ii\xc3\xb8" "9");
}

TEST(Composing_ChordRomanNumeralTests, HalfDimEleventh_iiHalfDim11)
{
    // iiø11: half-diminished with natural 11th.
    ChordAnalysisResult r = makeRomanResult(1, ChordQuality::HalfDiminished);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalEleventh);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "ii\xc3\xb8" "11");
}

// ── Suspended chord extensions ───────────────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, SuspendedFour_V7sus4)
{
    // V7sus4: suspended 4th + dominant 7th.
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Suspended4, 0, 0, true);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7sus4");
}

TEST(Composing_ChordRomanNumeralTests, SuspendedFour_V9sus4)
{
    // V9sus4: suspended 4th + dominant 9th.
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Suspended4, 0, 0, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V9sus4");
}

TEST(Composing_ChordRomanNumeralTests, SuspendedFour_V13sus4)
{
    // V13sus4: suspended 4th + dominant 13th.
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Suspended4, 0, 0, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalEleventh);
    setExtension(r.identity.extensions, Extension::NaturalThirteenth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V13sus4");
}

TEST(Composing_ChordRomanNumeralTests, SuspendedTwo_V7sus2)
{
    // V7sus2: suspended 2nd + dominant 7th.
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Suspended2, 0, 0, true);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7sus2");
}

// ── Augmented extensions ─────────────────────────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, AugmentedNinth_I_plus_9)
{
    // I+9: augmented + dominant 9th.
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Augmented, 0, 0, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "I+9");
}

TEST(Composing_ChordRomanNumeralTests, AugmentedMajorNinth_I_plus_M9)
{
    // I+M9: augmented + major 9th.
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Augmented, 0, 0, false, true);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "I+M9");
}

// ── "add" notation (extensions without 7th) ──────────────────────────────────

TEST(Composing_ChordRomanNumeralTests, MajorAddNinth_I_add9)
{
    // I(add9): major triad + natural 9th, no 7th.
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Major);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "I(add9)");
}

TEST(Composing_ChordRomanNumeralTests, MinorAddNinth_i_add9)
{
    // i(add9): minor triad + natural 9th, no 7th.
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Minor);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "i(add9)");
}

TEST(Composing_ChordRomanNumeralTests, MajorAddSharpEleven_I_addSharpEleven)
{
    // I(add#11): major triad + sharp 11th, no 7th (Lydian flavor).
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Major);
    setExtension(r.identity.extensions, Extension::SharpEleventh);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "I(add#11)");
}

TEST(Composing_ChordRomanNumeralTests, MajorAddFlatNinth_I_addFlatNine)
{
    // I(addb9): major triad + flat 9th, no 7th.
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Major);
    setExtension(r.identity.extensions, Extension::FlatNinth);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "I(addb9)");
}

// ── Suspended chords with added colour tones ──────────────────────────────────

TEST(Composing_ChordSymbolFormatterTests, Sus4WithNaturalNinthFormatsAsSusAdd9)
{
    // Bb-C-Eb-F: Bb suspended-4 with natural 9th (added 2nd).
    // Should format as "Bbsus(add9)", not plain "Bbsus".
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Suspended4, 10 /*Bb*/, 10 /*bass=root*/);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    const std::string sym = ChordSymbolFormatter::formatSymbol(r, -2 /*Bb key*/);
    EXPECT_EQ(sym, "Bbsus(add9)");
}

TEST(Composing_ChordSymbolFormatterTests, Sus2WithNaturalEleventhFormatsAsSus2Add4)
{
    // C-D-F-G: C suspended-2 with natural eleventh (added 4th).
    // Should format as "Csus2(add4)", not plain "Csus2".
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Suspended2);
    setExtension(r.identity.extensions, Extension::NaturalEleventh);
    const std::string sym = ChordSymbolFormatter::formatSymbol(r, 0);
    EXPECT_EQ(sym, "Csus2(add4)");
}

TEST(Composing_ChordSymbolFormatterTests, Sus4WithMin7AndNaturalNinthFormatsAsSusAdd9)
{
    // C-F-G-Bb-D: C suspended-4 with minor 7th and natural 9th.
    // "9sus" is not in chords_std.xml and triggers a corrupted render ("sussus9").
    // Must use "sus(add9)" instead.
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Suspended4);
    setExtension(r.identity.extensions, Extension::MinorSeventh);
    setExtension(r.identity.extensions, Extension::NaturalNinth);
    const std::string sym = ChordSymbolFormatter::formatSymbol(r, 0);
    EXPECT_EQ(sym, "Csus(add9)");
}

TEST(Composing_ChordSymbolFormatterTests, InvalidBassPcSuppressesSlashBass)
{
    // When bassPc is out of the valid 0–11 range (e.g. -1 from an analysis error),
    // the slash bass suffix must be suppressed to avoid outputting garbage like "BbMaj7/p".
    // bassTpc = -1 (normal "no TPC data" sentinel) is a separate, valid case handled
    // by pitchClassName key-signature fallback and must NOT suppress the slash bass.
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Major, 10 /*Bb*/, 3 /*Eb*/, false, true);
    r.identity.bassPc = -1;  // Simulate an out-of-range bassPc that would cause UB in pitchClassName
    const std::string sym = ChordSymbolFormatter::formatSymbol(r, -2);  // Bb key
    EXPECT_EQ(sym.find('/'), std::string::npos)
        << "Slash bass present despite invalid bassPc in: " << sym;
    EXPECT_FALSE(sym.empty());
}

// ── Tonicization label tests (V7/x, vii°/x) ─────────────────────────────────
//
// Tests use makeRomanResult() + manual nextRootPc assignment, so they are fully
// decoupled from the chord analysis and bridge wiring.
//
// Convention:
//   rootPc values: C=0 D=2 E=4 F=5 G=7 A=9 B=11  (C#=1 Eb=3 F#=6 Ab=8 Bb=10)
//
// All tests are in C major (keyTonicPc=0, Ionian) unless noted otherwise.

// Helper: build a dom7 result for a given root in C major, then set nextRootPc.
static ChordAnalysisResult dom7Result(int rootPc, int nextRootPc,
                                      int keyTonicPc = 0,
                                      KeySigMode keyMode = KeySigMode::Ionian)
{
    // degree = scale position of rootPc in the key (may be -1 for chromatic roots)
    constexpr std::array<int, 7> ionianScale = { 0, 2, 4, 5, 7, 9, 11 };
    constexpr std::array<int, 7> aeolianScale = { 0, 2, 3, 5, 7, 8, 10 };
    const std::array<int, 7>& scale = (keyMode == KeySigMode::Aeolian) ? aeolianScale : ionianScale;
    int degree = -1;
    for (int i = 0; i < 7; ++i) {
        if ((keyTonicPc + scale[i]) % 12 == rootPc) { degree = i; break; }
    }
    ChordAnalysisResult r = makeRomanResult(degree, ChordQuality::Major,
                                            rootPc, rootPc, /*hasMin7=*/true,
                                            false, false, false,
                                            keyTonicPc, keyMode);
    r.function.nextRootPc = nextRootPc;
    return r;
}

// Helper: build a diminished triad result with optional dim7.
static ChordAnalysisResult dimResult(int rootPc, int nextRootPc,
                                     bool hasDim7 = false,
                                     int keyTonicPc = 0,
                                     KeySigMode keyMode = KeySigMode::Ionian)
{
    constexpr std::array<int, 7> ionianScale = { 0, 2, 4, 5, 7, 9, 11 };
    int degree = -1;
    for (int i = 0; i < 7; ++i) {
        if ((keyTonicPc + ionianScale[i]) % 12 == rootPc) { degree = i; break; }
    }
    ChordAnalysisResult r = makeRomanResult(degree, ChordQuality::Diminished,
                                            rootPc, rootPc, /*hasMin7=*/false,
                                            false, hasDim7, false,
                                            keyTonicPc, keyMode);
    r.function.nextRootPc = nextRootPc;
    return r;
}

// ── V7/x cases ────────────────────────────────────────────────────────────────

// A7 → Dm in C major: A is a P5 above D; D is degree 1 (ii). → V7/ii
TEST(Composing_TonicizationTests, A7_to_Dm_in_CMajor_is_V7ofII)
{
    const auto r = dom7Result(/*rootPc=*/9, /*nextRootPc=*/2);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7/ii");
}

// E7 → Am in C major: E is a P5 above A; A is degree 5 (vi). → V7/vi
TEST(Composing_TonicizationTests, E7_to_Am_in_CMajor_is_V7ofVI)
{
    const auto r = dom7Result(/*rootPc=*/4, /*nextRootPc=*/9);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7/vi");
}

// D7 → G in C major: D is a P5 above G; G is degree 4 (V). → V7/V
TEST(Composing_TonicizationTests, D7_to_G_in_CMajor_is_V7ofV)
{
    const auto r = dom7Result(/*rootPc=*/2, /*nextRootPc=*/7);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7/V");
}

// B7 → Em in C major: B is a P5 above E; E is degree 2 (iii). → V7/iii
TEST(Composing_TonicizationTests, B7_to_Em_in_CMajor_is_V7ofIII)
{
    const auto r = dom7Result(/*rootPc=*/11, /*nextRootPc=*/4);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7/iii");
}

// C7 → F in C major: C is a P5 above F; F is degree 3 (IV). → V7/IV
TEST(Composing_TonicizationTests, C7_to_F_in_CMajor_is_V7ofIV)
{
    const auto r = dom7Result(/*rootPc=*/0, /*nextRootPc=*/5);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7/IV");
}

// G7 → C in C major: G is a P5 above C; C is degree 0 (tonic).
// Must NOT produce V7/I — plain dominant stays "V7".
TEST(Composing_TonicizationTests, G7_to_C_in_CMajor_is_V7_not_secondary)
{
    const auto r = dom7Result(/*rootPc=*/7, /*nextRootPc=*/0);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7");
}

// No nextRootPc: label must be the plain diatonic label (no slash suffix).
TEST(Composing_TonicizationTests, G7_with_no_nextRoot_is_V7)
{
    ChordAnalysisResult r = makeRomanResult(4, ChordQuality::Major, 7, 7, /*hasMin7=*/true);
    // nextRootPc not set → stays -1
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "V7");
}

// Non-dom7 major chord (no minor seventh) must not trigger tonicization.
// C major triad → F: missing the minor 7th, so NOT a secondary dominant.
TEST(Composing_TonicizationTests, CMajorTriad_to_F_is_not_tonicization)
{
    ChordAnalysisResult r = makeRomanResult(0, ChordQuality::Major, 0, 0, /*hasMin7=*/false);
    r.function.nextRootPc = 5; // F
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "I");
}

// ── vii°/x cases ──────────────────────────────────────────────────────────────

// C#dim → Dm in C major: C# is a semitone below D; D is degree 1 (ii). → viio/ii
TEST(Composing_TonicizationTests, Csharpdim_to_Dm_in_CMajor_is_viioOfII)
{
    // C# (rootPc=1) is chromatic in C major → degree=-1
    const auto r = dimResult(/*rootPc=*/1, /*nextRootPc=*/2);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "viio/ii");
}

// Bdim → C in C major: B is a semitone below C; C is degree 0 (tonic).
// Must NOT produce viio/I — leading tone to tonic stays "viio".
TEST(Composing_TonicizationTests, Bdim_to_C_in_CMajor_is_viio_not_secondary)
{
    const auto r = dimResult(/*rootPc=*/11, /*nextRootPc=*/0);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "viio");
}

// F#dim → Gm in C major: F# is a semitone below G; G is degree 4 (V). → viio/V
TEST(Composing_TonicizationTests, Fsharpdim_to_G_in_CMajor_is_viioOfV)
{
    const auto r = dimResult(/*rootPc=*/6, /*nextRootPc=*/7);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "viio/V");
}

// C#dim7 → Dm in C major: same as C#dim but with diminished seventh. → viio7/ii
TEST(Composing_TonicizationTests, CsharpDim7_to_Dm_in_CMajor_is_viio7OfII)
{
    const auto r = dimResult(/*rootPc=*/1, /*nextRootPc=*/2, /*hasDim7=*/true);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "viio7/ii");
}

// ── Augmented Sixth Chord Label Tests ──────────────────────────────────────
//
// ChordAnalysisResult objects are built manually, as with spelled notes:
//   - SharpThirteenth set (F# spelling, TPC delta +10 from Ab root) — aug6 family
//   - MinorSeventh set (Gb spelling, TPC delta -2 from Ab root)   — dom7 / tritone sub
//
// In all cases: root = ♭6̂ of key = (keyTonicPc + 8) % 12
//               key  = C major (keyTonicPc=0) unless stated otherwise.

/// Build a ChordAnalysisResult for an augmented sixth chord family.
/// SharpThirteenth is always set (F# spelling, TPC delta +10 from root).
/// Additional parameters control the specific type (It/Fr/Ger).
static ChordAnalysisResult aug6Result(bool hasSharpEleventh = false,
                                      bool naturalFifthPresentParam = false,
                                      int keyTonicPc = 0,
                                      KeySigMode keyMode = KeySigMode::Ionian)
{
    const int rootPc = (keyTonicPc + 8) % 12;    // ♭6̂ of the key
    ChordAnalysisResult r;
    r.function.degree               = -1;         // ♭6 is non-diatonic in Ionian
    r.identity.quality              = ChordQuality::Major;
    r.identity.rootPc               = rootPc;
    r.identity.bassPc               = rootPc;
    r.identity.naturalFifthPresent  = naturalFifthPresentParam;
    setExtension(r.identity.extensions, Extension::SharpThirteenth); // aug6 spelling
    if (hasSharpEleventh)
        setExtension(r.identity.extensions, Extension::SharpEleventh);
    r.function.keyTonicPc           = keyTonicPc;
    r.function.keyMode              = keyMode;
    return r;
}

// ── Italian +6 ────────────────────────────────────────────────────────────────

// Ab-C-F# in C major (no P5, no French tone) → It+6
TEST(Composing_AugmentedSixthTests, Italian_CMajor)
{
    const auto r = aug6Result(/*hasSharpEleventh=*/false, /*naturalFifthPresent=*/false);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "It+6");
}

// Same in C minor (Aeolian): same pitch classes, same result
TEST(Composing_AugmentedSixthTests, Italian_CMinor)
{
    const auto r = aug6Result(false, false, 0, KeySigMode::Aeolian);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "It+6");
}

// ── French +6 ─────────────────────────────────────────────────────────────────

// Ab-C-D-F# in C major (SharpEleventh = D spelled sharply above Ab) → Fr+6
TEST(Composing_AugmentedSixthTests, French_CMajor)
{
    const auto r = aug6Result(/*hasSharpEleventh=*/true, /*naturalFifthPresent=*/false);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "Fr+6");
}

// ── German +6 ─────────────────────────────────────────────────────────────────

// Ab-C-Eb-F# in C major (P5 = Eb present, F# spelling) → Ger+6
TEST(Composing_AugmentedSixthTests, German_CMajor)
{
    const auto r = aug6Result(/*hasSharpEleventh=*/false, /*naturalFifthPresent=*/true);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "Ger+6");
}

// Same in C minor
TEST(Composing_AugmentedSixthTests, German_CMinor)
{
    const auto r = aug6Result(false, true, 0, KeySigMode::Aeolian);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "Ger+6");
}

// ── Ger+6 vs tritone-sub dominant — TPC spelling distinction ──────────────────

// Ab-C-Eb-Gb (Ab dominant seventh, Gb spelling = min7, TPC delta -2): → NOT Ger+6
// Expected: chromatic Roman numeral "bVI7" (SharpThirteenth is NOT set)
TEST(Composing_AugmentedSixthTests, TritoneSubDominant_NotGerPlus6)
{
    ChordAnalysisResult r;
    r.function.degree               = -1;
    r.identity.quality              = ChordQuality::Major;
    r.identity.rootPc               = 8;   // Ab
    r.identity.bassPc               = 8;
    r.identity.naturalFifthPresent  = true; // Eb present
    setExtension(r.identity.extensions, Extension::MinorSeventh); // Gb spelling
    r.function.keyTonicPc           = 0;
    r.function.keyMode              = KeySigMode::Ionian;
    // SharpThirteenth NOT set → aug6 detection suppressed → chromatic Roman numeral
    EXPECT_NE(ChordSymbolFormatter::formatRomanNumeral(r), "Ger+6");
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "bVI7");
}

// Ab-C-Eb-F# (Ger+6, F# spelling = SharpThirteenth, TPC delta +10): → Ger+6
TEST(Composing_AugmentedSixthTests, GermanSpelling_IsGerPlus6)
{
    const auto r = aug6Result(false, /*naturalFifthPresent=*/true);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "Ger+6");
}

// ── Non-aug6 chords must not produce aug6 labels ──────────────────────────────

// Plain C major triad (root=0, not ♭6̂) → "I", not any aug6 label
TEST(Composing_AugmentedSixthTests, PlainMajorChord_NotAugSixth)
{
    const auto r = makeRomanResult(0, ChordQuality::Major);
    EXPECT_EQ(ChordSymbolFormatter::formatRomanNumeral(r), "I");
}

// Plain minor chord at ♭6̂ position (quality=Minor, no SharpThirteenth) → no aug6
// Expected: chromatic Roman numeral "bVI" (minor quality at ♭6)
TEST(Composing_AugmentedSixthTests, MinorChordOnFlatSixth_NotAugSixth)
{
    // Ab minor triad in C major — minor quality, no SharpThirteenth
    ChordAnalysisResult r;
    r.function.degree       = -1;
    r.identity.quality      = ChordQuality::Minor;
    r.identity.rootPc       = 8;  // Ab
    r.identity.bassPc       = 8;
    r.function.keyTonicPc   = 0;
    r.function.keyMode      = KeySigMode::Ionian;
    // Minor quality → detection requires Major quality; this must NOT produce aug6
    const std::string label = ChordSymbolFormatter::formatRomanNumeral(r);
    EXPECT_NE(label, "It+6");
    EXPECT_NE(label, "Fr+6");
    EXPECT_NE(label, "Ger+6");
}
