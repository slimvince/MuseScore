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

#include "chordanalyzer.h"
#include "analysisutils.h"
#include "composing/analysis/auditfirecounter.h"

#include <algorithm>
#include <array>
#include <cctype>
#include <cstddef>
#include <cstdint>
#include <string>
#include <vector>

namespace mu::composing::analysis {
namespace {

/// Return the standard English name for a pitch class, choosing flat vs sharp
/// based on the key signature.  Applies German B/H mapping when spelling requires it.
/// German mapping mirrors tpc2name() GERMAN case (pitchspelling.cpp:343-356):
///   Rule 1: B natural → "H"
///   Rule 2: Bb → "B"
/// All other note names are unchanged.
const char* csfPitchClassName(int pc, int keySignatureFifths,
                           ChordSymbolFormatter::NoteSpelling spelling = ChordSymbolFormatter::NoteSpelling::Standard)
{
    static constexpr std::array<const char*, 12> SHARP_NAMES = {
        "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"
    };
    static constexpr std::array<const char*, 12> FLAT_NAMES = {
        "C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"
    };
    // German/Nordic: SHARP_NAMES[11]="B" → "H", FLAT_NAMES[10]="Bb" → "B"
    static constexpr std::array<const char*, 12> SHARP_NAMES_GERMAN = {
        "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "H"
    };
    static constexpr std::array<const char*, 12> FLAT_NAMES_GERMAN = {
        "C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "B", "H"
    };
    const size_t idx = static_cast<size_t>(normalizePc(pc));
    const bool isGerman = (spelling == ChordSymbolFormatter::NoteSpelling::German
                        || spelling == ChordSymbolFormatter::NoteSpelling::GermanPure);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:62:branches:1", keySignatureFifths < 0)) {
        return mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:63:branches:1", isGerman) ? FLAT_NAMES_GERMAN[idx] : FLAT_NAMES[idx];
    }
    return mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:65:branches:1", isGerman) ? SHARP_NAMES_GERMAN[idx] : SHARP_NAMES[idx];
}

/// Name a pitch class using TPC spelling rather than key-signature convention.
/// Covers cases like Eb (tpc=12), Bb (tpc=13), Ab (tpc=11) in C major (keyFifths=0).
///
/// TPC encoding note: two TPC encodings coexist in this codebase.
///   • MuseScore internal (from n->tpc()): F=13, C=14, G=15…, B=19, Bb=12, Cb=7, Fb=6.
///   • Test-file encoding (+1 offset):       F=14, C=15, G=16…, B=20, Bb=13, Cb=8, Fb=7.
/// Absolute-value checks below handle both by pairing TPC range with pitch class (pc).
///
/// TPC is consulted in four scenarios:
///   1. Explicit Cb/Fb spelling (pc 11/4 with TPC in the double-flat range): always use
///      the flat name regardless of key, since the standard name tables return B/E.
///   2. keySignatureFifths == 0 (C major / A minor): key signature gives no preference;
///      TPC in the flat range 7..13 (or 8..14 for the +1 encoding) → flat spelling.
///   3. Very flat key contexts (keyFifths ≤ −5): B natural (pc 11, high-TPC) → Cb.
///   4. Very flat key contexts (keyFifths ≤ −6): E natural (pc 4,  high-TPC) → Fb.
///
/// German mapping mirrors tpc2name() GERMAN case (pitchspelling.cpp:343-356).
const char* csfPitchClassNameFromTpc(int pc, int tpc, int keySignatureFifths,
                                  ChordSymbolFormatter::NoteSpelling spelling = ChordSymbolFormatter::NoteSpelling::Standard)
{
    static constexpr std::array<const char*, 12> SHARP_NAMES = {
        "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"
    };
    static constexpr std::array<const char*, 12> FLAT_NAMES = {
        "C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"
    };
    static constexpr std::array<const char*, 12> SHARP_NAMES_GERMAN = {
        "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "H"
    };
    static constexpr std::array<const char*, 12> FLAT_NAMES_GERMAN = {
        "C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "B", "H"
    };
    const bool isGerman = (spelling == ChordSymbolFormatter::NoteSpelling::German
                        || spelling == ChordSymbolFormatter::NoteSpelling::GermanPure);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:102:branches:1", tpc >= 0)) {
        // Cb (pc=11): TPC_C_B=7 in MuseScore internal, 8 in +1 test encoding.
        // Fb (pc=4):  TPC_F_B=6 in MuseScore internal, 7 in +1 test encoding.
        // Both are not representable in the standard 12-entry name tables (FLAT_NAMES
        // maps pc=11→"B" and pc=4→"E"), so return the explicit flat name here.
        // Use pc to disambiguate TPC=7 (which is Cb in MuseScore internal vs Fb in +1 encoding).
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:108:branches:1", pc == 11 && (tpc == 7 || tpc == 8))) return mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:108:branches:2", isGerman) ? "Ces" : "Cb";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:109:branches:1", pc == 4  && (tpc == 6 || tpc == 7))) return mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:109:branches:2", isGerman) ? "Fes" : "Fb";

        // Sharp-spelled chromatic note in flat or mildly-sharp key contexts: normalise to
        // the conventional flat chord-symbol name used in jazz/pop.  A sharp TPC (≥20,
        // covering both MuseScore-internal and +1-offset encodings) means the score writer
        // used a sharp accidental; below the diatonic-at key threshold the flat name is the
        // canonical chord-symbol spelling.
        //   Eb (pc=3)  diatonic at E major (keyFifths=4) → D# in C/G/D/A major becomes Eb
        //   Bb (pc=10) diatonic at B major (keyFifths=5) → A# in C through 4 sharps → Bb
        //
        // G# (pc=8): Iter 78/84/89 — the pc=8 normalisation is intentionally
        // omitted here.  G# is the leading tone of A in every minor-mode
        // regime, the third of E (V/V in flat-key Baroque writing), and the
        // raised 4th of D major (also V/V).  A corpus survey of 533 sharp-
        // authored pc=8 bass tones across Baroque + Jazz Bach chorales found
        // zero false-positive risk to honoring the composer's sharp TPC.
        // Iter 78's blanket flattening produced 155/277 wrong "E/Ab", "Bm/Ab"
        // etc. spellings in the Baroque corpus at keyFifths<0 and keyFifths==2.
        // pc=8 falls through to the explicit TPC-disambiguation block below,
        // which spells pc=8 sharp or flat per the authored TPC across all
        // key signatures.  D# (pc=3) and A# (pc=10) have no analogous
        // leading-tone status and still normalise to Eb / Bb.
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:131:branches:1", tpc >= 20)) {
            const size_t idx = static_cast<size_t>(normalizePc(pc));
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:133:branches:1", (pc == 3  && keySignatureFifths < 4)                          // D# → Eb
             || (pc == 10 && keySignatureFifths < 5)))                         // A# → Bb
            {
                return mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:136:branches:1", isGerman) ? FLAT_NAMES_GERMAN[idx] : FLAT_NAMES[idx];
            }
        }

        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:140:branches:1", keySignatureFifths == 0
            || (keySignatureFifths == 1 && pc == 8)
            || (keySignatureFifths < 0 && pc == 6)
            || (keySignatureFifths < 0 && pc == 8)
            || (keySignatureFifths == 2 && pc == 8))) {
            // Key signature gives no decisive flat/sharp preference, or the
            // composer's TPC is the only reliable signal:
            //   • fifths==0 (C major / A minor): no key preference at all.
            //   • fifths==1 && pc==8: A melodic minor mapped to its Dorian
            //     parent slot at +1 fifths; G# is the leading tone.
            //   • fifths<0 && pc==6 (Iter 88): F# is the leading tone in
            //     G minor and a frequent secondary leading tone (V/V third,
            //     tonicized V6) in flat-key Baroque writing.  csfPitchClassName()
            //     unconditionally returns "Gb" for any keyFifths<0, but a
            //     score-authored sharp TPC (e.g. F#=20/21) means the composer
            //     wrote F# explicitly and the chord symbol must honor that.
            //     Gb-authored TPCs (tpc=8/9) still fall through to "Gb" via
            //     the flat range below, so deep flat keys (Ab/Db/Gb major,
            //     where pc=6 is the diatonic Gb) are unaffected.
            //   • fifths<0 && pc==8 and fifths==2 && pc==8 (Iter 89): G# is
            //     the M3 of E (V/V in flat-key Baroque, V/V in D major),
            //     the M7 of A (leading tone), or the chromatic V/V leading
            //     tone in various flat- and mildly-sharp-key contexts.
            //     The Iter 78 sharp-TPC flattening for pc=8 mis-spelled
            //     ~155/277 sharp-authored Baroque cases and ~95/256 Jazz
            //     cases as "E/Ab", "Bm/Ab", etc. when the composer wrote
            //     G# explicitly.  Flat-authored Ab (tpc=10/11) in these
            //     keys (Fm/Ab, Bbm7/Ab, Ab root chords) still falls through
            //     to "Ab" via the flat range below.  Survey: 0 sharp-
            //     authored cases in either corpus where Ab is the correct
            //     spelling (every flat-correct case is flat-authored).
            // Flat range covers both encodings: MuseScore [7,13] and +1
            // encoding [8,14].  Union [7,14] is safe because natural notes
            // (FLAT==SHARP).
            const bool preferFlat = (tpc >= 7 && tpc <= 14);
            const size_t idx = static_cast<size_t>(normalizePc(pc));
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:176:branches:1", preferFlat)) {
                return mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:177:branches:1", isGerman) ? FLAT_NAMES_GERMAN[idx] : FLAT_NAMES[idx];
            }
            return mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:179:branches:1", isGerman) ? SHARP_NAMES_GERMAN[idx] : SHARP_NAMES[idx];
        }

        // Very flat key contexts: natural notes whose enharmonic flat spelling is
        // more appropriate than what the standard flat-key table provides.
        //
        // B natural (pc=11, TPC=19 MuseScore or 20 +1-encoding) in keys with 5+ flats → Cb.
        // E natural (pc=4,  TPC=18 MuseScore or 19 +1-encoding) in keys with 6+ flats → Fb.
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:187:branches:1", keySignatureFifths <= -5 && pc == 11 && (tpc == 19 || tpc == 20)))
            return mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:188:branches:1", isGerman) ? "Ces" : "Cb";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:189:branches:1", keySignatureFifths <= -6 && pc == 4  && (tpc == 18 || tpc == 19)))
            return mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:190:branches:1", isGerman) ? "Fes" : "Fb";
    }
    return csfPitchClassName(pc, keySignatureFifths, spelling);
}

std::string csfQualitySuffix(ChordQuality quality, bool hasMin7, bool hasMaj7, bool hasDim7,
                           bool hasAdd6,
                           bool hasNinth, bool hasNinthNatural, bool hasEleventh, bool hasThirteenth,
                           bool hasNinthFlat, bool hasNinthSharp, bool hasEleventhSharp,
                           bool hasThirteenthFlat, bool hasThirteenthSharp,
                           bool hasSharpFifth, bool hasFlatFifth,
                           bool isSixNine)
{
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:203:branches:1", isSixNine)) {
        const auto auditSwitchValue = quality;
        mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:204:branches:1", true);
        mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:205:branches:1", auditSwitchValue == ChordQuality::Minor);
        mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:206:branches:1", auditSwitchValue == ChordQuality::Suspended2);
        mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:207:branches:1", auditSwitchValue == ChordQuality::Suspended4);
        switch (auditSwitchValue) {
        case ChordQuality::Minor:      return "m69";
        case ChordQuality::Suspended2: return "sus269";
        case ChordQuality::Suspended4: return "sus69";
        default:                       return "69";
        }
    }

    const bool hasExtended = hasThirteenth || hasEleventh || hasNinth;
    std::string suffix;

    const auto auditSwitchValue = quality;
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:215:branches:1", true);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:216:branches:1", auditSwitchValue == ChordQuality::Major);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:269:branches:1", auditSwitchValue == ChordQuality::Minor);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:304:branches:1", auditSwitchValue == ChordQuality::Diminished);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:308:branches:1", auditSwitchValue == ChordQuality::HalfDiminished);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:322:branches:1", auditSwitchValue == ChordQuality::Augmented);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:351:branches:1", auditSwitchValue == ChordQuality::Suspended2);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:360:branches:1", auditSwitchValue == ChordQuality::Suspended4);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:402:branches:1", auditSwitchValue == ChordQuality::Power);
    switch (auditSwitchValue) {
    case ChordQuality::Major:
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:217:branches:1", hasMaj7 && hasThirteenth)) {
            // "Maj13" implies 9th; use "Maj7add13" when 9th is absent.
            suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:219:branches:1", hasNinth) ? "Maj13" : "Maj7add13";
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:220:branches:1", hasEleventhSharp)) { suffix += "#11"; }
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:221:branches:1", hasMaj7 && hasEleventh)) {
            suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:222:branches:1", hasEleventhSharp) ? "Maj#11" : "Maj11";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:223:branches:1", hasMaj7 && hasNinth)) {
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:224:branches:1", hasNinthNatural)) {
                suffix = "Maj9";
            } else {
                suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:227:branches:1", hasNinthFlat) ? "Maj7b9" : "Maj7#9";
            }
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:229:branches:1", hasEleventhSharp)) { suffix += "#11"; }
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:230:branches:1", hasMin7 && hasThirteenth)) {
            suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:231:branches:1", hasThirteenthFlat) ? "b13" : "13";
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:232:branches:1", hasEleventhSharp)) { suffix += "#11"; }
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:233:branches:1", hasNinthFlat))  { suffix += "b9"; }
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:234:branches:1", hasNinthSharp)) { suffix += "#9"; }
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:235:branches:1", hasMin7 && hasEleventh)) {
            suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:236:branches:1", hasEleventhSharp) ? "#11" : "11";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:237:branches:1", hasMin7 && hasNinth)) {
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:238:branches:1", hasNinthNatural)) {
                suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:239:branches:1", hasNinthFlat) ? "b9" : mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:239:branches:2", hasNinthSharp) ? "#9" : "9";
            } else {
                suffix = "7";
                if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:242:branches:1", hasNinthFlat))  { suffix += "b9"; }
                if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:243:branches:1", hasNinthSharp)) { suffix += "#9"; }
            }
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:245:branches:1", hasEleventhSharp)) { suffix += "#11"; }
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:246:branches:1", hasMaj7)) {
            suffix = "Maj7";
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:248:branches:1", hasEleventhSharp)) { suffix += "#11"; }
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:249:branches:1", hasMin7)) {
            suffix = "7";
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:251:branches:1", hasNinthFlat))   { suffix += "b9"; }
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:252:branches:1", hasNinthSharp))  { suffix += "#9"; }
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:253:branches:1", hasEleventhSharp)) { suffix += "#11"; }
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:254:branches:1", hasAdd6)) {
            suffix = "6";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:256:branches:1", hasEleventh)) {
            suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:257:branches:1", hasEleventhSharp) ? "add#11" : "add11";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:258:branches:1", hasNinth)) {
            suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:259:branches:1", hasNinthFlat) ? "addb9" : mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:259:branches:2", hasNinthSharp) ? "add#9" : "add9";
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:260:branches:1", hasThirteenthSharp)) { suffix += "add#13"; }
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:261:branches:1", hasThirteenthSharp)) {
            // When a #11 is also present, embed it before #13.
            suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:263:branches:1", hasEleventhSharp) ? "add#11#13" : "add#13";
        } else {
            suffix = "";  // plain major triad: "C" not "CMaj"
        }
        break;

    case ChordQuality::Minor:
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:270:branches:1", hasMaj7 && hasExtended)) {
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:271:branches:1", hasThirteenth)) {
                suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:272:branches:1", hasNinth) ? "mMaj13" : "mMaj7add13";
            } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:273:branches:1", hasEleventh)) {
                suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:274:branches:1", hasNinth) ? "mMaj11" : "mMaj7add11";
            } else {
                suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:276:branches:1", hasNinthNatural) ? "mMaj9" : "mMaj7";
            }
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:278:branches:1", hasMin7 && hasThirteenth)) {
            suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:279:branches:1", hasThirteenthFlat) ? "mb13" : "m13";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:280:branches:1", hasMin7 && hasEleventh)) {
            // "m11" implies 9th; use "m7add11" when 9th is absent.
            suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:282:branches:1", hasEleventhSharp) ? "m#11" : (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:282:branches:2", hasNinth) ? "m11" : "m7add11");
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:283:branches:1", hasMin7 && hasNinth)) {
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:284:branches:1", hasNinthNatural)) {
                suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:285:branches:1", hasNinthFlat) ? "mb9" : mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:285:branches:2", hasNinthSharp) ? "m#9" : "m9";
            } else {
                suffix = "m7";
                if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:288:branches:1", hasNinthFlat))  { suffix += "b9"; }
                if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:289:branches:1", hasNinthSharp)) { suffix += "#9"; }
            }
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:291:branches:1", hasMin7)) {
            suffix = "m7";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:293:branches:1", hasMaj7)) {
            suffix = "mMaj7";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:295:branches:1", hasAdd6)) {
            suffix = "m6";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:297:branches:1", hasNinth)) {
            suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:298:branches:1", hasNinthFlat) ? "maddb9" : mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:298:branches:2", hasNinthSharp) ? "madd#9" : "madd9";
        } else {
            suffix = "m";
        }
        break;

    case ChordQuality::Diminished:
        suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:305:branches:1", hasDim7) ? "dim7" : "dim";
        break;

    case ChordQuality::HalfDiminished:
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:309:branches:1", hasNinthNatural && hasEleventh)) {
            suffix = "m11b5";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:311:branches:1", hasNinthNatural)) {
            suffix = "m9b5";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:313:branches:1", hasNinthFlat)) {
            suffix = "m7b5b9";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:315:branches:1", hasEleventh)) {
            suffix = "m7b5add11";
        } else {
            suffix = "m7b5";
        }
        break;

    case ChordQuality::Augmented:
        // Catalog convention: "#5" suffix notation (e.g. "7#5", "9#5", "Maj7#5"),
        // not "aug" prefix.  Order: [7|9|13] [#5] [b9|#9] [#11].
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:325:branches:1", hasMaj7)) {
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:326:branches:1", hasNinthNatural)) {
                suffix = "Maj9#5";
            } else {
                suffix = "Maj7#5";
                if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:330:branches:1", hasNinthFlat))  { suffix += "b9"; }
                if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:331:branches:1", hasNinthSharp)) { suffix += "#9"; }
            }
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:333:branches:1", hasMin7)) {
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:334:branches:1", hasThirteenth)) {
                suffix = "13#5";
                if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:336:branches:1", hasNinthFlat))  { suffix += "b9"; }
                if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:337:branches:1", hasNinthSharp)) { suffix += "#9"; }
            } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:338:branches:1", hasNinth && hasNinthNatural)) {
                suffix = "9#5";
            } else {
                suffix = "7#5";
                if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:342:branches:1", hasNinthFlat))  { suffix += "b9"; }
                if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:343:branches:1", hasNinthSharp)) { suffix += "#9"; }
            }
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:345:branches:1", hasEleventhSharp)) { suffix += "#11"; }
        } else {
            suffix = "+";
        }
        break;

    case ChordQuality::Suspended2:
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:352:branches:1", hasMin7)) {
            suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:353:branches:1", hasThirteenth) ? "13sus2" : mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:353:branches:2", hasEleventh) ? "11sus2" : mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:353:branches:3", hasNinth) ? "9sus2" : "7sus2";
        } else {
            // Natural eleventh in a bare sus2 chord = added 4th.
            suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:356:branches:1", hasEleventh) ? "sus2(add4)" : "sus2";
        }
        break;

    case ChordQuality::Suspended4:
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:361:branches:1", hasMaj7 && hasNinthNatural)) {
            suffix = "Maj9sus";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:363:branches:1", hasMaj7)) {
            suffix = "Maj7sus";
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:365:branches:1", hasNinthFlat))  { suffix += "b9"; }
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:366:branches:1", hasNinthSharp)) { suffix += "#9"; }
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:367:branches:1", hasMin7)) {
            // Base: highest implied extension.  Natural 9th only → "9sus".  Altered 9th or
            // no 9th → "7sus" (alteration appended below).  13th → "13sus".
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:370:branches:1", hasThirteenth)) {
                suffix = "13sus";
            } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:372:branches:1", hasNinthNatural && !hasNinthFlat && !hasNinthSharp)) {
                suffix = "sus(add9)";
            } else {
                suffix = "7sus";
            }
            // Catalog ordering: [b5|#5] [b9|#9] [#11] [b13]
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:378:branches:1", hasFlatFifth))       { suffix += "b5"; }
            else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:379:branches:1", hasSharpFifth)) { suffix += "#5"; }
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:380:branches:1", hasNinthFlat))       { suffix += "b9"; }
            else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:381:branches:1", hasNinthSharp)) { suffix += "#9"; }
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:382:branches:1", hasEleventhSharp))   { suffix += "#11"; }
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:383:branches:1", hasThirteenthFlat))  { suffix += "b13"; }
        } else {
            // MuseScore treats "sus" and "sus4" as synonymous; "sus" is the canonical
            // form that renders without doubling.  Augmented fourth uses "sus#4".
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:387:branches:1", hasNinthFlat || hasNinthSharp)) {
                suffix = "sus";
                if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:389:branches:1", hasNinthFlat))       { suffix += "b9"; }
                else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:390:branches:1", hasNinthSharp)) { suffix += "#9"; }
            } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:391:branches:1", hasEleventhSharp)) {
                suffix = "sus#4";
            } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:393:branches:1", hasNinthNatural)) {
                // Natural 9th in a bare sus4 chord = added 2nd.
                suffix = "sus(add9)";
            } else {
                suffix = "sus";
            }
        }
        break;

    case ChordQuality::Power:
        suffix = "5";
        break;

    default:
        suffix = "";
        break;
    }

    // Append flat 13th when natural 5th is present alongside pc+8, and not already
    // covered by a hasThirteenth branch above (e.g. Maj7b13, bare 7b13 forms).
    // When no seventh is present (e.g. minor triad + b6), use "addb13" to match
    // notation (e.g. "Cmaddb13" = C minor add flat-13; this suffix form is used throughout the catalog).
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:415:branches:1", hasThirteenthFlat && !hasThirteenth && !endsWith(suffix, "b13")
            && quality != ChordQuality::Augmented)) {
        const bool hasAnySeventh = hasMin7 || hasMaj7;
        suffix += mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:418:branches:1", hasAnySeventh) ? "b13" : "addb13";
    }

    // For Suspended4, #5 is already appended inline above (before #11/b13 to match catalog
    // ordering).  Use contains-check to avoid double-appending for all other qualities.
    // b5 is suppressed when hasSharpFifth is true (mutually exclusive via detectExtensions).
    // Diminished/HalfDiminished are excluded: their suffix already asserts a diminished
    // fifth ("dim", "m7b5"), so appending "#5" would yield a self-contradictory symbol
    // (e.g. "m7b5#5") — mirrors the HalfDiminished guard on the b5 block below.
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:427:branches:1", hasSharpFifth && quality != ChordQuality::Augmented
            && quality != ChordQuality::Diminished
            && quality != ChordQuality::HalfDiminished
            && suffix.find("#5") == std::string::npos)) {
        suffix += "#5";
    }
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:433:branches:1", hasFlatFifth && !hasSharpFifth && quality != ChordQuality::Diminished
               && quality != ChordQuality::HalfDiminished
               && suffix.find("b5") == std::string::npos)) {
        // MuseScore convention: a plain major triad with flat 5 uses "5b" (e.g. "C5b"),
        // but when a seventh is already present the accidental precedes the interval ("C7b5").
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:438:branches:1", suffix.empty() && quality == ChordQuality::Major)) {
            suffix = "5b";
        } else {
            suffix += "b5";
        }
    }

    return suffix;
}

// Returns a chromatic Roman numeral (e.g. "bVII", "bIII") for a chord whose
// root is not a diatonic scale degree in the current mode.
// semitone: (rootPc - keyTonicPc + 12) % 12 — interval from tonic to root.
// modeIdx:  0 = Ionian … 6 = Locrian.
// isMinorQuality: true → lower-case numeral (bvii, biii); false → upper-case.
// Returns "" if the root is more than 1 semitone from every scale degree
// (should not occur in standard 12-tone music).
static std::string csfChromaticRoman(int semitone, int modeIdx, bool isMinorQuality)
{
    static constexpr std::array<int, 7> SCALES[7] = {
        { 0, 2, 4, 5, 7, 9, 11 }, // Ionian
        { 0, 2, 3, 5, 7, 9, 10 }, // Dorian
        { 0, 1, 3, 5, 7, 8, 10 }, // Phrygian
        { 0, 2, 4, 6, 7, 9, 11 }, // Lydian
        { 0, 2, 4, 5, 7, 9, 10 }, // Mixolydian
        { 0, 2, 3, 5, 7, 8, 10 }, // Aeolian
        { 0, 1, 3, 5, 6, 8, 10 }, // Locrian
    };
    static constexpr const char* UPPER[7] = { "I","II","III","IV","V","VI","VII" };
    static constexpr const char* LOWER[7] = { "i","ii","iii","iv","v","vi","vii" };

    const std::array<int, 7>& scale = SCALES[modeIdx];

    // Prefer flat notation (one semitone below a scale degree) over sharp.
    for (int i = 0; i < 7; ++i) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:473:branches:1", (scale[i] - 1 + 12) % 12 == semitone)) {
            return std::string("b") + (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:474:branches:1", isMinorQuality) ? LOWER[i] : UPPER[i]);
        }
    }
    // Fall back to sharp (one semitone above a scale degree).
    for (int i = 0; i < 7; ++i) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:479:branches:1", (scale[i] + 1) % 12 == semitone)) {
            return std::string("#") + (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:480:branches:1", isMinorQuality) ? LOWER[i] : UPPER[i]);
        }
    }
    return "";
}

std::string csfDiatonicRoman(const ChordAnalysisResult& r)
{
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:488:branches:1", r.function.degree < 0 || r.function.degree > 6)) {
        return "";
    }

    static constexpr std::array<const char*, 7> UPPER = { "I", "II", "III", "IV", "V", "VI", "VII" };
    static constexpr std::array<const char*, 7> LOWER = { "i", "ii", "iii", "iv", "v", "vi", "vii" };

    const auto quality = r.identity.quality;
    std::string rn;

    // ── Base numeral (upper = major/aug/power/sus; lower = minor/dim/halfdim) ──
    const auto auditSwitchValue = quality;
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:499:branches:1", true);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:500:branches:1", auditSwitchValue == ChordQuality::Major);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:501:branches:1", auditSwitchValue == ChordQuality::Augmented);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:502:branches:1", auditSwitchValue == ChordQuality::Power);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:503:branches:1", auditSwitchValue == ChordQuality::Suspended2);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:504:branches:1", auditSwitchValue == ChordQuality::Suspended4);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:507:branches:1", auditSwitchValue == ChordQuality::Minor);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:508:branches:1", auditSwitchValue == ChordQuality::Diminished);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:509:branches:1", auditSwitchValue == ChordQuality::HalfDiminished);
    switch (auditSwitchValue) {
    case ChordQuality::Major:
    case ChordQuality::Augmented:
    case ChordQuality::Power:
    case ChordQuality::Suspended2:
    case ChordQuality::Suspended4:
        rn = UPPER[static_cast<size_t>(r.function.degree)];
        break;
    case ChordQuality::Minor:
    case ChordQuality::Diminished:
    case ChordQuality::HalfDiminished:
        rn = LOWER[static_cast<size_t>(r.function.degree)];
        break;
    default:
        return "";
    }

    // ── Quality decoration ──
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:517:branches:1", quality == ChordQuality::Augmented)) {
        rn += "+";
    } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:519:branches:1", quality == ChordQuality::Diminished)) {
        rn += "o";
    }

    // ── Added-sixth / 6/9 (no 7th by definition) ──
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:524:branches:1", hasExtension(r.identity.extensions, Extension::AddedSixth) && (quality == ChordQuality::Major || quality == ChordQuality::Minor))) {
        rn += mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:525:branches:1", hasExtension(r.identity.extensions, Extension::NaturalNinth)) ? "69" : "(add6)";
        return rn;
    }

    // ── Determine 7th presence and extension level ──
    // HalfDiminished structurally includes a minor 7th (suppressed in the flag
    // by detectExtensions), so treat it as having a 7th for level purposes.
    const bool hasAnySeventh = hasExtension(r.identity.extensions, Extension::MinorSeventh) || hasExtension(r.identity.extensions, Extension::MajorSeventh)
                               || (hasExtension(r.identity.extensions, Extension::DiminishedSeventh) && quality == ChordQuality::Diminished)
                               || quality == ChordQuality::HalfDiminished;

    // Extension level = highest natural extension when a 7th is present.
    // Natural 9th/11th/13th elevate the level number; altered forms (b9, #11, etc.)
    // are appended as suffixes without elevating it.
    int level = 0;
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:540:branches:1", hasAnySeventh)) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:541:branches:1", hasExtension(r.identity.extensions, Extension::NaturalThirteenth)))        level = 13;
        else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:542:branches:1", hasExtension(r.identity.extensions, Extension::NaturalEleventh)))     level = 11;
        else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:543:branches:1", hasExtension(r.identity.extensions, Extension::NaturalNinth))) level = 9;
        else                        level = 7;
    }

    // ── Half-diminished: "ø" + level + alterations ──
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:548:branches:1", quality == ChordQuality::HalfDiminished)) {
        rn += "\xc3\xb8";  // ø (U+00F8)
        rn += std::to_string(level);
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:551:branches:1", hasExtension(r.identity.extensions, Extension::FlatNinth)))       rn += "b9";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:552:branches:1", hasExtension(r.identity.extensions, Extension::SharpNinth)))      rn += "#9";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:553:branches:1", hasExtension(r.identity.extensions, Extension::SharpEleventh)))   rn += "#11";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:554:branches:1", hasExtension(r.identity.extensions, Extension::FlatThirteenth)))  rn += "b13";
        return rn;
    }

    // ── Fully diminished 7th (no higher extensions in standard usage) ──
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:559:branches:1", quality == ChordQuality::Diminished && hasExtension(r.identity.extensions, Extension::DiminishedSeventh))) {
        rn += "7";
        return rn;
    }

    // ── Suspended chords: level + alterations + susN ──
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:565:branches:1", quality == ChordQuality::Suspended2 || quality == ChordQuality::Suspended4)) {
        const char* susTag = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:566:branches:1", (quality == ChordQuality::Suspended2)) ? "sus2" : "sus4";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:567:branches:1", level > 0)) {
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:568:branches:1", hasExtension(r.identity.extensions, Extension::MajorSeventh))) rn += "M";
            rn += std::to_string(level);
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:570:branches:1", hasExtension(r.identity.extensions, Extension::FlatFifth)))       rn += "b5";
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:571:branches:1", hasExtension(r.identity.extensions, Extension::SharpFifth)))      rn += "#5";
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:572:branches:1", hasExtension(r.identity.extensions, Extension::FlatNinth)))       rn += "b9";
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:573:branches:1", hasExtension(r.identity.extensions, Extension::SharpNinth)))      rn += "#9";
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:574:branches:1", hasExtension(r.identity.extensions, Extension::SharpEleventh)))   rn += "#11";
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:575:branches:1", hasExtension(r.identity.extensions, Extension::FlatThirteenth)))  rn += "b13";
            rn += susTag;
        } else {
            rn += susTag;
        }
        return rn;
    }

    // ── Extension level for major/minor/augmented ──
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:584:branches:1", level > 0)) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:585:branches:1", hasExtension(r.identity.extensions, Extension::MajorSeventh))) rn += "M";
        rn += std::to_string(level);
    }

    // ── Altered extensions as suffixes (only with a 7th present) ──
    // Suppress structural alterations: b5 is inherent to Diminished, #5 to Augmented.
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:591:branches:1", hasAnySeventh)) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:592:branches:1", hasExtension(r.identity.extensions, Extension::FlatFifth) && quality != ChordQuality::Diminished))  rn += "b5";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:593:branches:1", hasExtension(r.identity.extensions, Extension::SharpFifth) && quality != ChordQuality::Augmented))  rn += "#5";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:594:branches:1", hasExtension(r.identity.extensions, Extension::FlatNinth)))       rn += "b9";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:595:branches:1", hasExtension(r.identity.extensions, Extension::SharpNinth)))      rn += "#9";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:596:branches:1", hasExtension(r.identity.extensions, Extension::SharpEleventh)))   rn += "#11";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:597:branches:1", hasExtension(r.identity.extensions, Extension::FlatThirteenth)))  rn += "b13";
    }

    // ── "add" notation for extensions without a 7th ──
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:601:branches:1", !hasAnySeventh && quality != ChordQuality::Diminished)) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:602:branches:1", hasExtension(r.identity.extensions, Extension::NaturalThirteenth))) {
            rn += "(add13)";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:604:branches:1", hasExtension(r.identity.extensions, Extension::SharpEleventh))) {
            rn += "(add#11)";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:606:branches:1", hasExtension(r.identity.extensions, Extension::NaturalEleventh))) {
            rn += "(add11)";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:608:branches:1", hasExtension(r.identity.extensions, Extension::FlatNinth))) {
            rn += "(addb9)";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:610:branches:1", hasExtension(r.identity.extensions, Extension::SharpNinth))) {
            rn += "(add#9)";
        } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:612:branches:1", hasExtension(r.identity.extensions, Extension::NaturalNinth))) {
            rn += "(add9)";
        }
    }

    return rn;
}

std::vector<int> csfCoreIntervals(ChordQuality quality, bool hasMinorSeventh, bool hasMajorSeventh,
                                bool hasDiminishedSeventh)
{
    std::vector<int> intervals;

    const auto auditSwitchValue = quality;
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:625:branches:1", true);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:626:branches:1", auditSwitchValue == ChordQuality::Major);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:629:branches:1", auditSwitchValue == ChordQuality::Minor);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:632:branches:1", auditSwitchValue == ChordQuality::HalfDiminished);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:635:branches:1", auditSwitchValue == ChordQuality::Diminished);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:638:branches:1", auditSwitchValue == ChordQuality::Augmented);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:641:branches:1", auditSwitchValue == ChordQuality::Suspended2);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:644:branches:1", auditSwitchValue == ChordQuality::Suspended4);
    mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:647:branches:1", auditSwitchValue == ChordQuality::Power);
    switch (auditSwitchValue) {
    case ChordQuality::Major:
        intervals = { 0, 4, 7 };
        break;
    case ChordQuality::Minor:
        intervals = { 0, 3, 7 };
        break;
    case ChordQuality::HalfDiminished:
        intervals = { 0, 3, 6, 10 };
        return intervals;  // fixed structure — no further 7th appended
    case ChordQuality::Diminished:
        intervals = { 0, 3, 6 };
        break;
    case ChordQuality::Augmented:
        intervals = { 0, 4, 8 };
        break;
    case ChordQuality::Suspended2:
        intervals = { 0, 2, 7 };
        break;
    case ChordQuality::Suspended4:
        intervals = { 0, 5, 7 };
        break;
    case ChordQuality::Power:
        intervals = { 0, 7 };
        break;
    default:
        intervals = { 0, 4, 7 };
        break;
    }

    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:655:branches:1", hasDiminishedSeventh && quality == ChordQuality::Diminished)) {
        intervals.push_back(9);
    } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:657:branches:1", hasMajorSeventh)) {
        intervals.push_back(11);
    } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:659:branches:1", hasMinorSeventh)) {
        intervals.push_back(10);
    }

    return intervals;
}

std::string csfRomanWithInversion(const std::string& roman, ChordQuality quality, int rootPc, int bassPc,
                               bool hasMinorSeventh, bool hasMajorSeventh, bool hasDiminishedSeventh)
{
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:669:branches:1", roman.empty() || bassPc == rootPc)) {
        return roman;
    }

    const int bassInterval = normalizePc(bassPc - rootPc);
    const std::vector<int> intervals = csfCoreIntervals(quality, hasMinorSeventh, hasMajorSeventh,
                                                     hasDiminishedSeventh);

    auto intervalIt = std::find(intervals.begin(), intervals.end(), bassInterval);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:678:branches:1", intervalIt == intervals.end())) {
        return roman;
    }

    const int inversion = static_cast<int>(std::distance(intervals.begin(), intervalIt));
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:683:branches:1", inversion <= 0)) {
        return roman;
    }

    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:687:branches:1", intervals.size() <= 3)) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:688:branches:1", inversion == 1)) {
            return roman + "6";
        }
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:691:branches:1", inversion == 2)) {
            return roman + "64";
        }
        return roman;
    }

    static constexpr std::array<const char*, 4> FIGURED_BASS = { "", "65", "43", "42" };
    const char* suffix = FIGURED_BASS[static_cast<size_t>(std::min(inversion, 3))];
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:699:branches:1", endsWith(roman, "M7"))) {
        return roman.substr(0, roman.size() - 2) + suffix;
    }
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:702:branches:1", endsWith(roman, "7"))) {
        return roman.substr(0, roman.size() - 1) + suffix;
    }

    return roman + suffix;
}

} // namespace

/// Returns true if bass is a valid plain note name: 1–3 chars,
/// uppercase letter followed only by ASCII accidentals ('#' or 'b').
/// Guards against chord symbol strings accidentally appearing in the
/// bass field of slash chords (e.g. "C7b9/Bb" instead of "Bb").
static bool csfIsValidBassNoteName(const char* bass)
{
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:717:branches:1", !bass || bass[0] == '\0')) return false;
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:718:branches:1", !std::isupper(static_cast<unsigned char>(bass[0])))) return false;
    size_t len = 1;
    for (; bass[len] != '\0'; ++len) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:721:branches:1", bass[len] != '#' && bass[len] != 'b')) return false;
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:722:branches:1", len >= 3)) return false;   // max 3 chars
    }
    return true;
}

std::string ChordSymbolFormatter::formatSymbol(const ChordAnalysisResult& result,
                                               int keySignatureFifths,
                                               const Options& opts)
{
    // Sus4+Maj7 chords are requalified to Major+omitsThird internally.
    // Render them as "Maj7sus"/"Maj9sus" — the notation used for this chord type in the catalog.
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:733:branches:1", hasExtension(result.identity.extensions, Extension::OmitsThird) && hasExtension(result.identity.extensions, Extension::MajorSeventh)
            && hasExtension(result.identity.extensions, Extension::NaturalEleventh) && !hasExtension(result.identity.extensions, Extension::SharpEleventh))) {
        std::string symbol = std::string(csfPitchClassNameFromTpc(result.identity.rootPc, result.identity.rootTpc, keySignatureFifths, opts.spelling));
        symbol += mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:736:branches:1", hasExtension(result.identity.extensions, Extension::NaturalNinth)) ? "Maj9sus" : "Maj7sus";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:737:branches:1", result.identity.bassPc != result.identity.rootPc
                && result.identity.bassPc >= 0 && result.identity.bassPc < 12)) {
            const char* bassName = csfPitchClassNameFromTpc(result.identity.bassPc, result.identity.bassTpc, keySignatureFifths, opts.spelling);
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:740:branches:1", csfIsValidBassNoteName(bassName))) {
                symbol += "/";
                symbol += bassName;
            }
        }
        return symbol;
    }

    std::string symbol = std::string(csfPitchClassNameFromTpc(result.identity.rootPc, result.identity.rootTpc, keySignatureFifths, opts.spelling))
                        + csfQualitySuffix(result.identity.quality,
                                        hasExtension(result.identity.extensions, Extension::MinorSeventh),
                                        hasExtension(result.identity.extensions, Extension::MajorSeventh),
                                        hasExtension(result.identity.extensions, Extension::DiminishedSeventh),
                                        hasExtension(result.identity.extensions, Extension::AddedSixth),
                                        hasExtension(result.identity.extensions, Extension::NaturalNinth)
                                            || hasExtension(result.identity.extensions, Extension::FlatNinth)
                                            || hasExtension(result.identity.extensions, Extension::SharpNinth),
                                        hasExtension(result.identity.extensions, Extension::NaturalNinth),
                                        hasExtension(result.identity.extensions, Extension::NaturalEleventh),
                                        hasExtension(result.identity.extensions, Extension::NaturalThirteenth),
                                        hasExtension(result.identity.extensions, Extension::FlatNinth),
                                        hasExtension(result.identity.extensions, Extension::SharpNinth),
                                        hasExtension(result.identity.extensions, Extension::SharpEleventh),
                                        hasExtension(result.identity.extensions, Extension::FlatThirteenth),
                                        hasExtension(result.identity.extensions, Extension::SharpThirteenth),
                                        hasExtension(result.identity.extensions, Extension::SharpFifth),
                                        hasExtension(result.identity.extensions, Extension::FlatFifth),
                                        hasExtension(result.identity.extensions, Extension::SixNine));

    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:769:branches:1", hasExtension(result.identity.extensions, Extension::OmitsThird))) {
        symbol += "(no 3)";
    }

    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:773:branches:1", result.identity.bassPc != result.identity.rootPc
            && result.identity.bassPc >= 0 && result.identity.bassPc < 12)) {
        const char* bassName = csfPitchClassNameFromTpc(result.identity.bassPc, result.identity.bassTpc, keySignatureFifths, opts.spelling);
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:776:branches:1", csfIsValidBassNoteName(bassName))) {
            symbol += "/";
            symbol += bassName;
        }
    }

    return symbol;
}

// ── Tonicization helpers ──────────────────────────────────────────────────────

/// Diatonic scale intervals for the seven diatonic modes (semitones from tonic).
static constexpr std::array<int, 7> csfTonicizationScales[7] = {
    { 0, 2, 4, 5, 7, 9, 11 }, // Ionian
    { 0, 2, 3, 5, 7, 9, 10 }, // Dorian
    { 0, 1, 3, 5, 7, 8, 10 }, // Phrygian
    { 0, 2, 4, 6, 7, 9, 11 }, // Lydian
    { 0, 2, 4, 5, 7, 9, 10 }, // Mixolydian
    { 0, 2, 3, 5, 7, 8, 10 }, // Aeolian
    { 0, 1, 3, 5, 6, 8, 10 }, // Locrian
};

/// Maps all 21 KeySigMode ordinals to their diatonic parent index (0..6).
static constexpr std::array<size_t, 21> csfTonicizationParent = {
    0, 1, 2, 3, 4, 5, 6,   // diatonic: identity
    1, 2, 3, 4, 5, 6, 0,   // melodic minor family
    5, 6, 0, 1, 2, 3, 4    // harmonic minor family
};

/// Return the diatonic scale degree (0..6) for pitch class `pc` relative to
/// `tonicPc` in `scale`, or -1 if `pc` is not a scale member.
static int csfDiatonicDegreeForPc(int pc, int tonicPc, const std::array<int, 7>& scale)
{
    const int interval = (pc - tonicPc + 12) % 12;
    for (int d = 0; d < 7; ++d) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:811:branches:1", scale[d] == interval)) {
            return d;
        }
    }
    return -1;
}

/// Returns true if the natural triad built on scale degree `d` has a major
/// third (4 semitones), meaning the Roman numeral target label is upper-case.
static bool csfIsDegreeMajorThird(int d, const std::array<int, 7>& scale)
{
    const int rootInterval  = scale[d];
    const int thirdInterval = scale[(d + 2) % 7];
    return (thirdInterval - rootInterval + 12) % 12 == 4;
}

std::string ChordSymbolFormatter::formatRomanNumeral(const ChordAnalysisResult& result)
{
    std::string romanNumeral;

    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:831:branches:1", result.function.degree < 0)) {
        // Non-diatonic root: generate a chromatic numeral (e.g. bVII, bIII, bVI).
        using Q = ChordQuality;
        const bool isMinorQuality = (result.identity.quality == Q::Minor
                                     || result.identity.quality == Q::Diminished
                                     || result.identity.quality == Q::HalfDiminished);
        const int semitone = (result.identity.rootPc - result.function.keyTonicPc + 12) % 12;
        // csfChromaticRoman() only knows the 7 diatonic modes (SCALES[0..6]).
        // Map non-diatonic modes to their diatonic parent before calling it.
        static constexpr std::array<int, 21> CHR_DIATONIC_PARENT = {
            0, 1, 2, 3, 4, 5, 6,  // diatonic: identity
            1, 2, 3, 4, 5, 6, 0,  // melodic minor family
            5, 6, 0, 1, 2, 3, 4   // harmonic minor family
        };
        const int modeIdx = CHR_DIATONIC_PARENT[static_cast<size_t>(keyModeIndex(result.function.keyMode))];
        const std::string chrBase = csfChromaticRoman(semitone, modeIdx, isMinorQuality);
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:847:branches:1", chrBase.empty())) {
            return "";  // Should not occur in standard 12-tone music
        }
        // Reuse csfDiatonicRoman with degree = 0 to get the quality/extension suffix
        // (e.g. "o", "+", "ø7", "M7", "(add6)").  degree = 0 always yields a
        // single-character base "I"/"i" that we strip, leaving only the suffix.
        ChordAnalysisResult tmp = result;
        tmp.function.degree = 0;
        const std::string diatonized = csfDiatonicRoman(tmp);
        const std::string suffix = mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:856:branches:1", diatonized.size() > 1) ? diatonized.substr(1) : "";
        romanNumeral = chrBase + suffix;
    } else {
        romanNumeral = csfDiatonicRoman(result);
    }

    romanNumeral = csfRomanWithInversion(romanNumeral, result.identity.quality,
                                      result.identity.rootPc, result.identity.bassPc,
                                      hasExtension(result.identity.extensions, Extension::MinorSeventh), hasExtension(result.identity.extensions, Extension::MajorSeventh),
                                      hasExtension(result.identity.extensions, Extension::DiminishedSeventh));

    // ── Augmented sixth label (It+6, Fr+6, Ger+6) — replaces chromatic Roman numeral ─
    //
    // Condition: root is ♭6̂ of the current key AND the note at interval 10 above root
    // is spelled as an augmented sixth (TPC delta +10 from root), which the analysis
    // phase encodes as SharpThirteenth (not MinorSeventh).  When TPC data is absent,
    // SharpThirteenth is not set and detection is suppressed — this correctly avoids
    // false positives on enharmonically identical dominant seventh chords (e.g. Ab7).
    //
    // Type determination (after confirming aug6 family):
    //   French (+6): SharpEleventh set — note at interval 6 above root (D above Ab in C)
    //                is spelled in the sharp direction (TPC delta +6 from root).
    //   German (+6): naturalFifthPresent — the perfect fifth above root (Eb in C) is present.
    //   Italian (+6): neither French nor German.
    //
    // The aug6 label REPLACES the diatonic/chromatic Roman numeral entirely.
    // Preset gating (Standard/Baroque only): deferred — formatRomanNumeral() has no
    // preset context; gating may be added when preset is threaded through the formatter.
    {
        using Q = ChordQuality;
        const int rootPc     = result.identity.rootPc;
        const int keyTonicPc = result.function.keyTonicPc;
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:888:branches:1", result.identity.quality == Q::Major
            && rootPc == (keyTonicPc + 8) % 12
            && hasExtension(result.identity.extensions, Extension::SharpThirteenth))) {
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:891:branches:1", hasExtension(result.identity.extensions, Extension::SharpEleventh))) {
                romanNumeral = "Fr+6";
            } else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:893:branches:1", result.identity.naturalFifthPresent)) {
                romanNumeral = "Ger+6";
            } else {
                romanNumeral = "It+6";
            }
        }
    }

    // ── Tonicization label (V7/x, vii°/x) — replaces normal Roman numeral ───
    //
    // Only fires when nextRootPc was populated by a two-pass sequential analysis
    // (chord staff population). Status-bar single-note analysis leaves
    // nextRootPc = -1 and shows the plain diatonic/chromatic label.
    //
    // When tonicization is detected the ENTIRE label is replaced, not appended.
    // "V7/ii" is standard notation; "VI7/ii" (degree-in-home-key + /target) is not.
    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:909:branches:1", result.function.nextRootPc >= 0 && !romanNumeral.empty())) {
        using Q = ChordQuality;
        const Q quality  = result.identity.quality;
        const int rootPc = result.identity.rootPc;
        const int nextPc = result.function.nextRootPc;

        // V/x: dominant seventh quality (major triad + minor seventh).
        // rootPc must be a perfect fifth above nextPc.
        const bool isDom7 = (quality == Q::Major)
                            && hasExtension(result.identity.extensions, Extension::MinorSeventh);
        // vii°/x: diminished or half-diminished.
        // nextPc must be a semitone above rootPc.
        const bool isDim = (quality == Q::Diminished || quality == Q::HalfDiminished);

        const int upAFifth    = (rootPc - nextPc + 12) % 12; // 7 = rootPc is P5 above nextPc
        const int upASemitone = (nextPc - rootPc + 12) % 12; // 1 = nextPc is semitone above rootPc

        const bool isCandidateV    = isDom7 && (upAFifth == 7);
        const bool isCandidateViio = isDim  && (upASemitone == 1);

        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:929:branches:1", isCandidateV || isCandidateViio)) {
            const size_t modeScaleIdx = csfTonicizationParent[keyModeIndex(result.function.keyMode)];
            const std::array<int, 7>& scale = csfTonicizationScales[modeScaleIdx];

            const int nextDegree = csfDiatonicDegreeForPc(nextPc, result.function.keyTonicPc, scale);

            // nextDegree > 0: exclude the tonic so plain V→I stays labeled "V7", not "V7/I".
            if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:936:branches:1", nextDegree > 0)) {
                static constexpr const char* UPPER[7] = { "I","II","III","IV","V","VI","VII" };
                static constexpr const char* LOWER[7] = { "i","ii","iii","iv","v","vi","vii" };

                std::string tonicLabel;
                if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:941:branches:1", isCandidateV)) {
                    // Dominant seventh: always "V7" (dom7 quality guaranteed by detection)
                    tonicLabel = "V7";
                } else {
                    // Diminished leading-tone chord
                    const bool isHalfDim = (quality == Q::HalfDiminished);
                    tonicLabel = "vii";
                    tonicLabel += mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:948:branches:1", isHalfDim) ? "\xc3\xb8" : "o"; // ø or °
                    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:949:branches:1", isHalfDim
                            || hasExtension(result.identity.extensions, Extension::DiminishedSeventh)
                            || hasExtension(result.identity.extensions, Extension::MinorSeventh))) {
                        tonicLabel += "7";
                    }
                }

                const bool upper = csfIsDegreeMajorThird(nextDegree, scale);
                tonicLabel += "/";
                tonicLabel += (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:958:branches:1", upper) ? UPPER[nextDegree] : LOWER[nextDegree]);
                romanNumeral = tonicLabel; // replace the diatonic/chromatic label
            }
        }
    }

    return romanNumeral;
}

// ───────────── Nashville Number Formatter and Helpers ─────────────
namespace ChordSymbolFormatter {

namespace {
    std::string nashvilleDegree(int degree) {
        static const char* numbers[] = { "1", "2", "3", "4", "5", "6", "7" };
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:973:branches:1", degree >= 0 && degree < 7))
            return numbers[degree];
        return "?";
    }

    std::string nashvilleQualitySuffix(const ChordAnalysisResult& result) {
        using Q = ChordQuality;
        const auto auditSwitchValue = result.identity.quality;
        mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:980:branches:1", true);
        mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:981:branches:1", auditSwitchValue == Q::Major);
        mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:982:branches:1", auditSwitchValue == Q::Minor);
        mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:983:branches:1", auditSwitchValue == Q::Diminished);
        mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:984:branches:1", auditSwitchValue == Q::Augmented);
        mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:985:branches:1", auditSwitchValue == Q::HalfDiminished);
        mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:986:branches:1", auditSwitchValue == Q::Suspended2);
        mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:987:branches:1", auditSwitchValue == Q::Suspended4);
        mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:988:branches:1", auditSwitchValue == Q::Power);
        switch (auditSwitchValue) {
            case Q::Major:        return "";
            case Q::Minor:        return "m";
            case Q::Diminished:   return "°";
            case Q::Augmented:    return "+";
            case Q::HalfDiminished: return "ø";
            case Q::Suspended2:   return "sus2";
            case Q::Suspended4:   return "sus4";
            case Q::Power:        return "5";
            default:              return "";
        }
    }

    std::string nashvilleExtensionSuffix(const ChordAnalysisResult& result) {
        std::string ext;
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:995:branches:1", hasExtension(result.identity.extensions, Extension::MajorSeventh)))      ext += "maj7";
        else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:996:branches:1", hasExtension(result.identity.extensions, Extension::MinorSeventh))) ext += "7";
        else if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:997:branches:1", hasExtension(result.identity.extensions, Extension::DiminishedSeventh))) ext += "°7";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:998:branches:1", hasExtension(result.identity.extensions, Extension::AddedSixth)))        ext += "6";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:999:branches:1", hasExtension(result.identity.extensions, Extension::NaturalNinth)))             ext += "9";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:1000:branches:1", hasExtension(result.identity.extensions, Extension::NaturalEleventh)))          ext += "11";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:1001:branches:1", hasExtension(result.identity.extensions, Extension::NaturalThirteenth)))        ext += "13";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:1002:branches:1", hasExtension(result.identity.extensions, Extension::FlatFifth)))         ext += "♭5";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:1003:branches:1", hasExtension(result.identity.extensions, Extension::SharpFifth)))        ext += "♯5";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:1004:branches:1", hasExtension(result.identity.extensions, Extension::FlatNinth)))         ext += "♭9";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:1005:branches:1", hasExtension(result.identity.extensions, Extension::SharpNinth)))        ext += "♯9";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:1006:branches:1", hasExtension(result.identity.extensions, Extension::SharpEleventh)))     ext += "#11";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:1007:branches:1", hasExtension(result.identity.extensions, Extension::FlatThirteenth)))    ext += "♭13";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:1008:branches:1", hasExtension(result.identity.extensions, Extension::SharpThirteenth)))   ext += "♯13";
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:1009:branches:1", hasExtension(result.identity.extensions, Extension::SixNine)))            ext += "6/9";
        return ext;
    }

    std::string nashvilleBassSuffix(const ChordAnalysisResult& result) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:1014:branches:1", result.identity.bassPc != result.identity.rootPc)) {
            int bassDegree = (result.identity.bassPc - result.function.keyTonicPc + 12) % 12;
            // For now, just show as "/[bassDegree+1]"; refine as needed
            return "/" + std::to_string((bassDegree % 7) + 1);
        }
        return "";
    }
}

std::string formatNashvilleNumber(const ChordAnalysisResult& result, int keySignatureFifths) {
    std::string nashville;

    if (mu::composing::analysis::audit::fire("src/composing/analysis/chord/chordsymbolformatter.cpp:1026:branches:1", result.function.degree >= 0 && result.function.degree < 7)) {
        nashville = nashvilleDegree(result.function.degree);
    } else {
        // Chromatic: add accidental prefix (♭ or ♯) based on semitone offset from diatonic degree
        // For now, just show as "?"; refine as needed
        nashville = "?";
    }

    nashville += nashvilleQualitySuffix(result);
    nashville += nashvilleExtensionSuffix(result);

    // Deduplication: if quality suffix ("°") and extension suffix ("°7") are both
    // appended for a fully diminished chord, the combined string contains "°°7".
    // Collapse any run of two or more consecutive "°" (U+00B0, 2-byte UTF-8 \xc2\xb0)
    // to a single "°" so the output is "°7" not "°°7".
    static const std::string kDegreeSymbol = "\xc2\xb0";  // UTF-8 for U+00B0 (°)
    static const std::string kDoubleDegree = "\xc2\xb0\xc2\xb0";
    while (nashville.find(kDoubleDegree) != std::string::npos) {
        nashville.replace(nashville.find(kDoubleDegree), kDoubleDegree.size(), kDegreeSymbol);
    }

    nashville += nashvilleBassSuffix(result);

    return nashville;
}

} // namespace ChordSymbolFormatter

} // namespace mu::composing::analysis
