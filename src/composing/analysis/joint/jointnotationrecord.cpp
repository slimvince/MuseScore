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

#include "jointnotationrecord.h"

#include <array>
#include <map>

#include "jointembeddedartifacts.h"   // §2 provenance constants (Decision D1 — dormancy discharged)
#include "jointrender.h"              // the §3.2/§5.6 presentation derivations (single-sourced, Task 1)
#include "composing/analysis/auditfirecounter.h"

namespace mu::composing::analysis::joint {

// The (tonic, mode) -> key-signature fifths mapping AND the root/bass tonal-spelling derivation live
// in jointprimitives (keySignatureFifths / rootSpellingLof / factorSpellingLof) — key/pitch primitives
// reused here (#6/#7). The full line-of-fifths derivation is documented at those definitions.

// ── §3.2 derived: the class-native diatonicToKey answer ───────────────────────────────────────────
// TRUE iff the class is a plain diatonic-degree chord of the key's mode. A purely STRUCTURAL read of
// the class — never a pitch-collection recomputation (the OI-173 lesson: that had four inequivalent
// definitions). The joint state's degree is expressed relative to (tonic, mode), so:
//   * an applied/secondary chord (target non-empty) is chromatic to the home key -> false;
//   * the augmented-sixth and Neapolitan families are chromatic predefined sonorities -> false;
//   * a degree carrying an explicit ♭/♯ accidental (e.g. "bVII") is a chromatic inflection of the
//     mode's own diatonic degree -> false;
//   * an UNaltered degree ("I".."VII") sits on the mode's own diatonic scale (major or minor, incl.
//     the harmonic/melodic-minor leading-tone forms the decoder resolves) -> true.
bool recordDiatonicToKey(const LabelClass& cls)
{
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:49:branches:1", !cls.target().empty())) {
        return false;                                   // applied / secondary
    }
    const std::string& q = cls.quality();
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:53:branches:1", q == "AugSixth" || q == "Neapolitan")) {
        return false;                                   // chromatic predefined family
    }
    const std::string& d = cls.degreeBase();
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:57:branches:1", !d.empty() && (d[0] == 'b' || d[0] == '#'))) {
        return false;                                   // chromatically-altered degree
    }
    return true;
}

// ── §3.2 derived: the augmented-sixth display sub-type from the SOUNDING content ──────────────────
// The fitted vocabulary collapsed the augmented-sixth family to Italian pitch content (2 corpus
// tokens), so the class cannot carry Italian/German/French — it is read from the pitch classes
// SOUNDING over the segment. All three share the ♭6̂ bass and the ♯4̂; the DISTINGUISHING added tone is
// the fourth voice (relative to the local tonic t):
//   * German adds ♭3̂ = (t + 3) — the perfect fifth above the ♭6̂ bass  -> "German"
//   * French adds  2̂ = (t + 2)                                          -> "French"
//   * neither -> "Italian" (only ♭6̂, 1̂, ♯4̂)
// German is tested first (its added tone is the more common and the ♭3̂/2̂ distinction is exclusive in
// the standard chord). Empty for a non-AugSixth segment; the caller only invokes it for AugSixth.
std::string recordAugSixthSubType(const Piece& piece, int i, int j, int tonicPc)
{
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:75:branches:1", i < 0 || j <= i || j > static_cast<int>(piece.events.size()))) {
        return std::string();
    }
    const PcMask sounding = piece.overlapPcs(i, j);
    const int t = ((tonicPc % 12) + 12) % 12;
    const bool hasFlat3 = (sounding >> (((t + 3) % 12))) & 1u;
    const bool has2 = (sounding >> (((t + 2) % 12))) & 1u;
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:82:branches:1", hasFlat3)) {
        return "German";
    }
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:85:branches:1", has2)) {
        return "French";
    }
    return "Italian";
}

// ── §3.4 the un-rounded modal reading ─────────────────────────────────────────────────────────────
// The scale degree (1..7) of a note is its LETTER's position in the key — read from the line of
// fifths: adding a perfect fifth (+1 lof) advances the scale degree by +4 (mod 7), so the fifths
// distance from the tonic (lofDiff mod 7) maps to a degree via {0->1,1->5,2->2,3->6,4->3,5->7,6->4}.
// This is mode-independent (the LETTER is the same in major/minor; only which inflection is diatonic
// differs), and it correctly separates e.g. ♭7 (G) from the raised leading tone (G#) — both letter G,
// degree 7 — while a ♭6 (Ab) lands on degree 6 as its letter demands.
namespace {
int degreeFromLofDiff(int lofDiff)
{
    static const std::array<int, 7> kDegForResidue = { 1, 5, 2, 6, 3, 7, 4 };
    const int r = ((lofDiff % 7) + 7) % 7;
    return kDegForResidue[static_cast<size_t>(r)];
}
} // namespace

std::vector<ModalKeyRun> computeModalReading(const Piece& piece, const DecodeResult& result,
                                             int referenceFifths)
{
    std::vector<ModalKeyRun> runs;
    // group consecutive committed segments sharing one (tonicPc, isMajor) into key runs.
    for (size_t si = 0; si < result.segments.size();) {
        const SegmentSummary& first = result.segments[si];
        size_t sj = si + 1;
        while (sj < result.segments.size()
               && result.segments[sj].tonicPc == first.tonicPc
               && result.segments[sj].isMajor == first.isMajor) {
            ++sj;
        }
        ModalKeyRun run;
        run.tonicPc = first.tonicPc;
        run.isMajor = first.isMajor;
        run.startTick = first.startTick;
        run.endTick = result.segments[sj - 1].endTick;

        const int keyTonicLof = keySignatureFifths(run.tonicPc, run.isMajor, referenceFifths)
                                + (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:127:branches:1", run.isMajor) ? 0 : 3);
        // accumulate degree -> pcOffset -> (duration, onsetCount, notatedLofOffset) over notes ONSETTING
        // in the run span (non-anacrusis).
        std::map<int, std::map<int, ModalInflection> > acc;   // degree -> pcOffset -> cell
        for (const NoteRec& n : piece.notes) {
            if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:132:branches:1", n.measure == 0 || n.onset < run.startTick || n.onset >= run.endTick)) {
                continue;
            }
            const int lofDiff = n.lof - keyTonicLof;
            const int degree = degreeFromLofDiff(lofDiff);
            const int pcOffset = (((n.pc - run.tonicPc) % 12) + 12) % 12;
            ModalInflection& cell = acc[degree][pcOffset];
            cell.pcOffset = pcOffset;
            cell.notatedLofOffset = lofDiff;
            cell.durationTicks += n.dur;
            cell.onsetCount += 1;
        }
        for (const auto& degEntry : acc) {
            ModalDegree md;
            md.degree = degEntry.first;
            for (const auto& infEntry : degEntry.second) {
                md.inflections.push_back(infEntry.second);
            }
            run.degrees.push_back(std::move(md));
        }
        runs.push_back(std::move(run));
        si = sj;
    }
    return runs;
}

// ── the assembly ──────────────────────────────────────────────────────────────────────────────────
namespace {
// The factor role of `bassPc` among the ordered chord factors, or "" when it is not a member (or the
// class carries no standard factors — a chromatic AugSixth/Neapolitan whose chordFactorPcs is null).
std::string bassFactorRole(const ChordInfo& info, std::optional<int> bassPc)
{
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:164:branches:1", !bassPc.has_value() || !info.fac.has_value())) {
        return std::string();
    }
    for (const ChordFactor& f : *info.fac) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:168:branches:1", f.pc == *bassPc)) {
            return f.role;
        }
    }
    return std::string();
}
} // namespace

NotationRecord assembleNotationRecord(const Piece& piece, const DecodeResult& result,
                                      std::optional<int> sigFifths, const std::string& declaredMode,
                                      const FittedAdapter& adapter, const Vocabulary& vocab,
                                      ChordCache& cache)
{
    NotationRecord rec;
    rec.stem = piece.stem;

    // §3.1 piece block ────────────────────────────────────────────────────────────────────────────
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:185:branches:1", !piece.events.empty())) {
        rec.spanStartTick = piece.events.front().start;
        rec.spanEndTick = piece.events.back().end;
    }
    rec.sigFifths = sigFifths;
    rec.declaredMode = declaredMode;
    // §2 provenance — the compiled-in D1 embedded constants (discharges their declared dormancy).
    for (const embedded::EmbeddedBlob* b : embedded::kTableArtifacts) {
        rec.provenance.tableArtifacts.emplace_back(std::string(b->name), std::string(b->sha256));
    }
    rec.provenance.weightVectorIdentity = embedded::kWeightVectorIdentity;
    rec.provenance.decoderVersion = embedded::kDecoderVersion;
    rec.provenance.corpusGitHash = embedded::kCorpusGitHash;

    // the reference for the enharmonic key-signature spelling: the notated initial signature (0 when
    // no signature is notated — C major / A minor).
    const int sigRef = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:201:branches:1", sigFifths.has_value()) ? *sigFifths : 0;

    // §3.2 committed segments + derived chord facts ───────────────────────────────────────────────
    rec.segments.reserve(result.segments.size());
    for (const SegmentSummary& s : result.segments) {
        RecordSegment rs;
        // committed reading, verbatim
        rs.startTick = s.startTick;
        rs.endTick = s.endTick;
        rs.tonicPc = s.tonicPc;
        rs.isMajor = s.isMajor;
        rs.key = s.key;
        rs.classKey = s.classKey;
        rs.degree = s.degree;
        rs.quality = s.quality;
        rs.inversion = s.inversion;
        rs.target = s.target;
        rs.rootPc = s.rootPc;

        const LabelClass* cls = vocab.find(s.classKey);
        const LabelClass resolved = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:221:branches:1", cls) ? *cls : classFromKey(s.classKey);
        const ChordInfo& info = cache.get(resolved, s.tonicPc, s.isMajor);

        // derived facts
        rs.keySignatureFifths = keySignatureFifths(s.tonicPc, s.isMajor, sigRef);
        rs.rootSpellingLof = rootSpellingLof(resolved, s.tonicPc, s.isMajor, sigRef);
        rs.memberPcs = info.mem;
        if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:228:branches:1", info.fac.has_value())) {
            rs.members = *info.fac;
        }
        rs.chordSymbol = jointChordSymbol(info.root, resolved.quality());
        rs.diatonicToKey = recordDiatonicToKey(resolved);

        // per-event bass facts over [i, j) — the bass factor role and, where it IS a chord factor and
        // the root is spellable, the bass factor's tonal spelling (§3.2 bass spelling).
        const bool hasSeventh = info.fac.has_value() && info.fac->size() == 4;
        for (int e = s.i; e < s.j && e >= 0 && e < static_cast<int>(piece.evBass.size()); ++e) {
            EventBassFact bf;
            bf.eventIndex = e;
            bf.bassPc = piece.evBass[e];
            bf.role = bassFactorRole(info, piece.evBass[e]);
            if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:242:branches:1", !bf.role.empty() && rs.rootSpellingLof.has_value() && info.root.has_value()
                && bf.bassPc.has_value())) {
                bf.spellingLof = factorSpellingLof(*rs.rootSpellingLof, *info.root, *bf.bassPc);
            }
            rs.bassPerEvent.push_back(std::move(bf));
        }
        // the Roman numeral uses the FIRST event's bass role (the batch-render form, §5.6 continuity).
        const std::optional<int> firstBass =
            mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:250:branches:1", s.i >= 0 && s.i < static_cast<int>(piece.evBass.size())) ? piece.evBass[s.i] : std::nullopt;
        rs.romanNumeral = jointRenderRn(resolved, bassFactorRole(info, firstBass), hasSeventh);

        if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointnotationrecord.cpp:253:branches:1", resolved.quality() == "AugSixth")) {
            rs.augSixthSubType = recordAugSixthSubType(piece, s.i, s.j, s.tonicPc);
        }

        rec.segments.push_back(std::move(rs));
    }

    // §3.3 group (i) — the established posterior slice (attached, NOT recomputed inline).
    rec.slices = computePosteriorSlice(piece, result.segments, adapter, vocab, cache);

    // §3.4 the un-rounded modal reading over the decode's key runs.
    rec.modalReading = computeModalReading(piece, result, sigRef);

    return rec;
}

} // namespace mu::composing::analysis::joint
