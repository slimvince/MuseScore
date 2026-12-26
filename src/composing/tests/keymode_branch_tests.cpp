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

// The words of a key and the mode table. Each assertion pins the THEORY/CONTRACT-correct value (the oracle),
// re-derived at source, never echoed from the implementation:
//   * keymodeformatting.cpp — keyModeTonicName / keyModeSuffix: the user-visible
//     display-label contract (one assert per mode case). The tonic name of each
//     mode at a key signature is derived from music theory (white-key modal tonic
//     at 0 fifths; documented offset rules for the altered/family modes); the suffix
//     is the project's documented label vocabulary.
//   * keymodeanalyzer.cpp — the scale of each mode.
//   * analysisutils.h — the major tonic of a key signature.

#include <gtest/gtest.h>

#include <array>

#include "composing/analysis/chord/analysisutils.h"
#include "composing/analysis/key/keymodeanalyzer.h"

using namespace mu::composing::analysis;

// ============================================================================
// keymodeformatting.cpp — keyModeTonicName
// ============================================================================
//
// keyModeTonicName(fifths, mode) -> the human-readable tonic of `mode` whose
// associated key signature is `fifths`. At fifths = 0 (no sharps/flats) the
// diatonic modes resolve to their white-key tonics (theory: the church mode whose
// scale uses no accidentals); the melodic/harmonic-minor family reuses the parent
// diatonic mode's name array at the same signature (documented in source + the
// cluster instruction: "harmonic/melodic-minor reuse Aeolian/Dorian names"); the
// two genuinely-distinct families use the documented tonic offsets — Altered is one
// semitone above the Ionian tonic (C -> C#), AlteredDomBB7 an augmented fifth above
// (C -> G#).

TEST(Composing_KeyModeFormatting, TonicNameAtZeroFifths_AllModes)
{
    // Diatonic: white-key modal tonics at 0 sharps/flats
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::Ionian),     "C");   // C major scale
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::Dorian),     "D");   // D-E-F-G-A-B-C
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::Phrygian),   "E");   // E-F-G-A-B-C-D
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::Lydian),     "F");   // F-G-A-B-C-D-E
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::Mixolydian), "G");   // G-A-B-C-D-E-F
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::Aeolian),    "A");   // A natural minor
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::Locrian),    "B");   // B-C-D-E-F-G-A

    // Melodic-minor family: reuse the parent diatonic name array at idx 7
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::MelodicMinor),    "D");   // ~Dorian name
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::DorianB2),        "E");   // ~Phrygian name
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::LydianAugmented), "F");   // ~Lydian name
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::LydianDominant),  "G");   // ~Mixolydian name
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::MixolydianB6),    "A");   // ~Aeolian name
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::AeolianB5),       "B");   // ~Locrian name
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::Altered),         "C#");  // 1 semitone above Ionian C

    // Harmonic-minor family: reuse the parent diatonic name array at idx 7
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::HarmonicMinor),    "A");  // ~Aeolian name
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::LocrianSharp6),    "B");  // ~Locrian name
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::IonianSharp5),     "C");  // ~Ionian name
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::DorianSharp4),     "D");  // ~Dorian name
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::PhrygianDominant), "E");  // ~Phrygian name
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::LydianSharp2),     "F");  // ~Lydian name
    EXPECT_STREQ(keyModeTonicName(0, KeySigMode::AlteredDomBB7),    "G#"); // aug5 above Ionian C
}

TEST(Composing_KeyModeFormatting, TonicNameAtNonZeroFifths)
{
    // Theory: signature -> Ionian tonic, then offset by the mode.
    EXPECT_STREQ(keyModeTonicName(-3, KeySigMode::Aeolian), "C");   // 3 flats -> C minor (instruction example)
    EXPECT_STREQ(keyModeTonicName(2,  KeySigMode::Dorian),  "E");   // 2 sharps Dorian -> E Dorian
    EXPECT_STREQ(keyModeTonicName(-2, KeySigMode::Ionian),  "Bb");  // 2 flats major -> Bb
    EXPECT_STREQ(keyModeTonicName(1,  KeySigMode::Ionian),  "G");   // 1 sharp major -> G
    EXPECT_STREQ(keyModeTonicName(-1, KeySigMode::Ionian),  "F");   // 1 flat major -> F
    EXPECT_STREQ(keyModeTonicName(7,  KeySigMode::Ionian),  "C#");  // 7 sharps -> C# major
    EXPECT_STREQ(keyModeTonicName(-7, KeySigMode::Ionian),  "Cb");  // 7 flats -> Cb major
}

TEST(Composing_KeyModeFormatting, TonicNameClampsOutOfRangeFifths)
{
    // The index is std::clamp(fifths + 7, 0, 14): an out-of-range signature pins
    // to the boundary name (defensive clamp on the name table).
    EXPECT_STREQ(keyModeTonicName(-10, KeySigMode::Ionian), "Cb");  // clamps to idx 0
    EXPECT_STREQ(keyModeTonicName(10,  KeySigMode::Ionian), "C#");  // clamps to idx 14
}

// ============================================================================
// keymodeformatting.cpp — keyModeSuffix
// ============================================================================
//
// The project's documented display-label vocabulary (the contract this cluster
// pins, one assert per mode). The "#N" shorthand means "the Nth degree of the
// parent mode raised one semitone" (internally consistent: AeolianB5 = Locrian's
// flat-2 raised to natural-2 = "Loc#2"). The flat glyph below is U+266D; under the
// build's /utf-8 it encodes to the same bytes as the source's ♭ escape.

TEST(Composing_KeyModeFormatting, SuffixContract_AllModes)
{
    // Diatonic
    EXPECT_STREQ(keyModeSuffix(KeySigMode::Ionian),     "maj");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::Dorian),     "Dor");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::Phrygian),   "Phryg");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::Lydian),     "Lyd");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::Mixolydian), "Mixolyd");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::Aeolian),    "min");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::Locrian),    "Loc");
    // Melodic-minor family
    EXPECT_STREQ(keyModeSuffix(KeySigMode::MelodicMinor),    "mel");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::DorianB2),        "Dor♭2");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::LydianAugmented), "Lyd+");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::LydianDominant),  "Lyd♭7");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::MixolydianB6),    "Mix♭6");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::AeolianB5),       "Loc#2");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::Altered),         "alt");
    // Harmonic-minor family
    EXPECT_STREQ(keyModeSuffix(KeySigMode::HarmonicMinor),    "harm");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::LocrianSharp6),    "Loc#6");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::IonianSharp5),     "Ion+");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::DorianSharp4),     "Dor#4");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::PhrygianDominant), "PhrygDom");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::LydianSharp2),     "Lyd#2");
    EXPECT_STREQ(keyModeSuffix(KeySigMode::AlteredDomBB7),    "altDom");
}

// The major-key tonic pitch class of each notated key signature. Oracle = the circle of fifths:
// (7·fifths) mod 12, over the whole table −7..+7, and the out-of-range default.
TEST(Composing_KeySignatures, IonianTonicPcFromFifths_FullTable)
{
    struct Case { int fifths; int expectedPc; };
    // (7·fifths) mod 12, the Ionian tonic for each signature.
    const Case cases[] = {
        { -7, 11 }, // Cb
        { -6,  6 }, // Gb
        { -5,  1 }, // Db
        { -4,  8 }, // Ab
        { -3,  3 }, // Eb
        { -2, 10 }, // Bb
        { -1,  5 }, // F
        {  0,  0 }, // C
        {  1,  7 }, // G
        {  2,  2 }, // D
        {  3,  9 }, // A
        {  4,  4 }, // E
        {  5, 11 }, // B
        {  6,  6 }, // F#
        {  7,  1 }, // C#
    };
    for (const Case& c : cases) {
        EXPECT_EQ(ionianTonicPcFromFifths(c.fifths), c.expectedPc)
            << "fifths=" << c.fifths;
        // Cross-check against the closed-form circle-of-fifths identity.
        EXPECT_EQ(c.expectedPc, ((7 * c.fifths) % 12 + 12) % 12) << "fifths=" << c.fifths;
    }
    // Out-of-range signatures fall back to C (pc 0).
    EXPECT_EQ(ionianTonicPcFromFifths(8), 0);
    EXPECT_EQ(ionianTonicPcFromFifths(-8), 0);
}

// keyModeScaleIntervals(mode): the canonical scale-degree intervals of each mode
// (theory). Oracle = the mode's scale in semitones from the tonic.
TEST(Composing_KeyModeAnalyzerBranch, ScaleIntervals_Contract)
{
    using A7 = std::array<int, 7>;
    EXPECT_EQ(keyModeScaleIntervals(KeySigMode::Ionian),        (A7{ 0, 2, 4, 5, 7, 9, 11 }));
    EXPECT_EQ(keyModeScaleIntervals(KeySigMode::Aeolian),       (A7{ 0, 2, 3, 5, 7, 8, 10 }));
    EXPECT_EQ(keyModeScaleIntervals(KeySigMode::Dorian),        (A7{ 0, 2, 3, 5, 7, 9, 10 }));
    EXPECT_EQ(keyModeScaleIntervals(KeySigMode::HarmonicMinor), (A7{ 0, 2, 3, 5, 7, 8, 11 }));
    EXPECT_EQ(keyModeScaleIntervals(KeySigMode::MelodicMinor),  (A7{ 0, 2, 3, 5, 7, 9, 11 }));
}
