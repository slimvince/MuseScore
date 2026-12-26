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

// ── composing/analysis/engravingbridge ───────────────────────────────────────
//
// The staff rule (which staves the analysis reads), and what the sustain pedal holds: the ONE
// pedal-tail rule over the note model's notes.
//
// The module depends only on the engraving layer, the composing value types and the scoreharvest
// metric weights — never on notation/internal, the chord (L4) or the key (L3) headers.

#include <cstddef>
#include <map>
#include <vector>

#include "composing/analysis/notemodel/note_model.h"
#include "composing/analysis/scoreharvest/metricweights.h"   // PedalWindow
#include "engraving/dom/part.h"
#include "engraving/dom/score.h"
#include "engraving/dom/staff.h"
#include "engraving/types/constants.h"
#include "engraving/types/fraction.h"

namespace mu::composing::analysis::engravingbridge {

// ── Staff-eligibility predicates ─────────────────────────────────────────────
//
// The functions are trivial and live in the header so they remain inline.

inline bool isChordTrackStaff(const mu::engraving::Score* sc, std::size_t si)
{
    static const muse::String CHORD_TRACK_MARKER = u"Chord Track";
    if (si >= sc->nstaves()) {
        return false;
    }
    const mu::engraving::Part* part = sc->staff(si)->part();
    if (!part) {
        return false;
    }
    if (part->partName().contains(CHORD_TRACK_MARKER)) {
        return true;
    }
    const mu::engraving::Instrument* instrument = part->instrument();
    return instrument && instrument->trackName().contains(CHORD_TRACK_MARKER);
}

/// Is this staff eligible for harmonic analysis at the given tick?
/// Excludes hidden staves, percussion instruments, and chord-track staves.
inline bool staffIsEligible(const mu::engraving::Score* sc, std::size_t si,
                            const mu::engraving::Fraction& tick)
{
    const mu::engraving::Staff* st = sc->staff(si);
    if (!st->show()) {
        return false;
    }
    if (st->part()->instrument(tick)->useDrumset()) {
        return false;
    }
    if (isChordTrackStaff(sc, si)) {
        return false;
    }
    return true;
}

// ── What the sustain pedal holds ─────────────────────────────────────────────

/// Whether a note counts toward the tones of a stretch: it plays, is visible, stands on an eligible staff and is no
/// grace note. The lossless note model keeps the others, flagged.
inline bool countsAsSounding(const mu::composing::analysis::notemodel::NoteEvent& n)
{
    return n.staffEligible && n.plays && n.visible && !n.isGrace;
}

/// The sustain-pedal spans of each staff, by (start, end).
using PedalWindowsByStaff = std::map<std::size_t, std::vector<mu::composing::analysis::scoreharvest::PedalWindow>>;

/// A note of the note model with the metric weight of its onset (scoreharvest::regionMetricWeightForBeatType).
struct WeighedNote : mu::composing::analysis::notemodel::NoteEvent {
    double attackWeight = 0.0;
};

/// How far before a stretch a note may be struck and still sound in it by the pedal: four whole notes.
inline constexpr int kPedalTailLookBackTicks = 16 * mu::engraving::Constants::DIVISION;

/// The discount on what the pedal holds after a note's written end: in [0,1]; 0 would count nothing of it, 1 as much as
/// the written attack's weight.
inline constexpr double kPedalTailWeight = 0.3;

/// The notes of a part of the score and the pedal spans over it: what the tones of any stretch of it are made from.
struct SoundingNotes {
    std::vector<WeighedNote> notes;     ///< by onset; `attackWeight` is set only where a staff has a pedal span (else 0)
    PedalWindowsByStaff pedals;
};

/// A note the pedal holds in a stretch after its written end.
struct PedalTail {
    int pitch = 0;
    int tpc = -1;
    int duration = 0;        ///< ticks of the stretch it sounds in after its written end
    double weight = 0.0;     ///< duration / the stretch's length × the attack's weight × kPedalTailWeight
};

/// The notes the sustain pedal holds in [startTick, endTick) after their written end, in the order of `notes`. The ONE
/// pedal-tail rule; the record's tones (section/sectionrecordadapter.h, recordTones) use it. A note struck at most
/// kPedalTailLookBackTicks before the stretch, whose written end lies in a pedal span of its staff, sounds on to the end of that span (of several, the one that ends first). No written release is changed.
/// `notes`: by onset. `pedals`: every span that overlaps the stretch; others may be among them.
std::vector<PedalTail> pedalTails(const std::vector<WeighedNote>& notes, const PedalWindowsByStaff& pedals,
                                  int startTick, int endTick);

} // namespace mu::composing::analysis::engravingbridge
