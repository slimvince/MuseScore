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
#pragma once

// ── composing/analysis/notemodel — the notated marks ─────────────────────────
//
// The marks on the page that are evidence of where the music pauses, stops or changes, for a stated tick range:
// fermatas, breath marks and caesuras, bar lines other than normal ones, tempo marks, key-signature changes and
// pedal marks (the L0/L1 derivation's positioned marks list, S-41; its kinds, S-39 and S-43; pedal, S-54). It
// decides nothing: one mark on the page is one item here (S-40), and nothing is weighed, merged or named a phrase end.
//
// Establishment (S-52): every NotatedMark is *notated*, except that a tempo mark with `recognizedByWords` is
// *computed* (a list of words, see tempoWords in the .cpp); every ChangePoint field is *computed*.
//
// NOT here though the statements name them: a normal bar line, a time-signature change, the endings of a repeat, a
// rehearsal letter, a voice's rest, and the metric strength class of a mark's position.
//
// WHAT IS READ: the measures the range touches, and the spanners MuseScore's own index gives for the range. The
// whole score is read only through readNotatedMarks(score) or a range that covers it. The joint estimator's fact adapter
// takes the pedal marks from here; the other kinds and the change points have no caller in the analysis yet (declared
// dormancy: their consumer is the L1 surface of the fix plan's step 4).

#include <string>
#include <vector>

#include "engraving/types/types.h"

namespace mu::engraving {
class Score;
}

namespace mu::composing::analysis::notemodel {

enum class NotatedMarkKind {
    Fermata,
    BreathMark,
    Caesura,
    BarLine,              ///< double, final, start repeat, end repeat, or any other type but the normal one
    Tempo,                ///< a tempo marking or a text or line that changes the tempo
    KeySignatureChange,   ///< the fact that the signature in force changes, never its value (S-43)
    Pedal,
};

/// What a fermata stands on.
enum class MarkAttachment {
    Position,   ///< no note, rest or bar line found at its place
    Notes,
    Rest,
    BarLine,
};

enum class PedalKind {
    Damper,
    Sostenuto,
};

// One mark. Ticks are absolute.
struct NotatedMark {
    NotatedMarkKind kind = NotatedMarkKind::Fermata;
    int  tick    = 0;      ///< Its written position; a line's start.
    int  endTick = 0;      ///< A pedal's or tempo line's end. A fermata: the release of the note it sits on (tie-resolved;
                           ///  the latest one of its chord) or the end of its rest, where S-39 places it. Else == tick.
    int  staff   = -1;     ///< The staff it is written on; -1: the whole texture.
    int  voice   = -1;     ///< A fermata's, breath mark's or caesura's voice; -1 otherwise.
    bool visible = true;

    MarkAttachment attachment = MarkAttachment::Position;                                  ///< Fermata.

    mu::engraving::BarLineType barLineType = mu::engraving::BarLineType::NORMAL;           ///< BarLine.
    int  repeatCount = 0;                                                                  ///< BarLine, an end repeat: times played.
    bool drawnByLayout = false;   ///< BarLine: MuseScore's layout chose the type, the file does not hold it (the last bar
                                  ///  line; a double one before a new signature). A score not laid out has none of these.

    mu::engraving::GradualTempoChangeType tempoChange
        = mu::engraving::GradualTempoChangeType::Undefined;                                ///< Tempo: the written slowing or quickening, if one
                                                                                           ///  ("senza rallentare" is none).
    bool recognizedByWords = false;                                                        ///< Tempo: a plain text or line, not a tempo element.
    std::string text;                                                                      ///< Tempo: its words (UTF-8).

    PedalKind pedal = PedalKind::Damper;                                                   ///< Pedal.
};

bool operator==(const NotatedMark& a, const NotatedMark& b);

// A change point of the range: a tick where an eligible note begins or ends (slicing::changePointSlices). A note
// sounding across the range's start makes that start one too (the range's edge, not an onset).
struct ChangePoint {
    int  tick = 0;
    bool allSilent = false;         ///< ALL-SILENT (S-39): no eligible note sounds from here to the next one.
    std::vector<int> pedalMarks;    ///< The pedal marks whose span [tick, endTick) this point lies in: indices into `marks`.

    bool pedalHeld() const { return !pedalMarks.empty(); }   ///< PEDAL-HELD (S-54). No release is changed by it.
};

struct NotatedMarks {
    int startTick = 0;
    int endTick   = 0;
    std::vector<NotatedMark> marks;          ///< By tick, then kind, staff, voice.
    std::vector<ChangePoint> changePoints;   ///< By tick.
};

/// The marks of [startTick, endTick). A mark that stands on a note or opens what follows it (a start repeat, a key
/// signature, a tempo text) is in the range when startTick <= tick < endTick; one that closes what precedes it (any
/// other bar line, a breath mark, a caesura, a text after the last note of its measure) when startTick < tick <= endTick,
/// since the measure that ends there holds it. So two ranges side by side give each of these once. A pedal or tempo line is in every range it overlaps, with
/// its own whole span.
NotatedMarks readNotatedMarks(const mu::engraving::Score* score, int startTick, int endTick);

/// The same marks without the change points (`changePoints` stays empty). The change points need a note model, which
/// readNotatedMarks builds for them; a caller that has its own, as the joint estimator's fact adapter, asks here, so that
/// one request builds one note model.
NotatedMarks readMarksOnly(const mu::engraving::Score* score, int startTick, int endTick);

/// The marks of the WHOLE score, for a caller that asks for exactly that.
NotatedMarks readNotatedMarks(const mu::engraving::Score* score);

} // namespace mu::composing::analysis::notemodel
