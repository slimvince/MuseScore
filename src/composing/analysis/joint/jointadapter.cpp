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

#include "jointadapter.h"

#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iterator>
#include <set>

#include "jointembeddedartifacts.h"
#include "serialization/json.h"
#include "types/bytearray.h"
#include "composing/analysis/auditfirecounter.h"

namespace mu::composing::analysis::joint {
static const double kAlpha = 1.0;   // glt.ALPHA

double safeLog(double p)
{
    return mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:40:branches:1", (p > 0.0)) ? std::log(p) : log0Floor();
}

namespace {
double distSum(const Dist& d)
{
    // BIT-IDENTICAL to Python sum(dist.values()) (the emission-floor denominator) — CPython 3.12+ sum()
    // is Neumaier-compensated, so a naive accumulation drifts ~1 ULP (see jointprimitives.neumaierSum).
    // The emission dists this floor uses were verified order-invariant (their values sum with no
    // rounding regardless of order), so iterating the unordered_map's hash order matches Python's dict
    // order here; a future order-sensitive dist hitting the floor would need Python-dict-order iteration.
    std::vector<double> vals;
    vals.reserve(d.size());
    for (const auto& kv : d) {
        vals.push_back(kv.second);
    }
    return neumaierSum(vals.data(), vals.size());
}

double distGet(const Dist& d, const std::string& k, double def = 0.0)
{
    const auto it = d.find(k);
    return mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:62:branches:1", it != d.end()) ? it->second : def;
}

// _ROLE_TO_FIGURES (probe_decoder): the WiR inversion figures that place a chord factor-role in the
// bass, per family. Several figures can denote one role; the bass query sums whichever the row stored.
const std::vector<std::string>& roleFigures(const std::string& family, const std::string& role)
{
    static const std::vector<std::string> empty;
    static const std::unordered_map<std::string, std::vector<std::string> > triad = {
        { "root", { "" } }, { "third", { "6" } }, { "fifth", { "6/4" } }
    };
    static const std::unordered_map<std::string, std::vector<std::string> > seventh = {
        { "root", { "7" } }, { "third", { "6/5" } }, { "fifth", { "4/3" } }, { "seventh", { "2", "4/2" } }
    };
    const auto& m = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:76:branches:1", (family == "seventh")) ? seventh : triad;
    const auto it = m.find(role);
    return mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:78:branches:1", it != m.end()) ? it->second : empty;
}

// Parse mode_marginal.json bytes (file OR embedded) into a root object — the ONE parse used
// by both FittedAdapter loaders (#6).
bool parseMarginalRoot(const std::string& bytes, muse::JsonObject& out, std::string& err)
{
    std::string jerr;
    const muse::ByteArray ba(bytes.data(), bytes.size());
    const muse::JsonDocument doc = muse::JsonDocument::fromJson(ba, &jerr);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:88:branches:1", !jerr.empty())) {
        err = "JSON parse error: " + jerr;
        return false;
    }
    out = doc.rootObject();
    return true;
}

// Fill the per-mode class marginals from the mode_marginal root object (shared by both loaders).
void fillModeMarginal(const muse::JsonObject& root,
                      std::unordered_map<std::string, double>& margMajor,
                      std::unordered_map<std::string, double>& margMinor)
{
    for (const auto& modePair : { std::make_pair(std::string("major"), &margMajor),
                                  std::make_pair(std::string("minor"), &margMinor) }) {
        const muse::JsonObject o = root.value(modePair.first).toObject();
        for (const std::string& k : o.keys()) {
            (*modePair.second)[k] = o.value(k).toDouble();
        }
    }
}
} // namespace

const std::string& FittedAdapter::modeName(bool isMajor)
{
    static const std::string maj = "major";
    static const std::string min = "minor";
    return mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:115:branches:1", isMajor) ? maj : min;
}

const std::unordered_map<std::string, double>& FittedAdapter::modeMarginal(bool isMajor) const
{
    return mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:120:branches:1", isMajor) ? m_margMajor : m_margMinor;
}

bool FittedAdapter::anyCadenceWeight() const
{
    for (const std::string& f : { "leading_tone", "tritone_pair", "dominant_tonic_bass", "fermata_location" }) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:126:branches:1", cadenceWeight(f) != 0.0)) {
            return true;
        }
    }
    return false;
}

FittedAdapter FittedAdapter::load(const std::string& artifactDir, const std::string& tableSet,
                                  WeightVector weights, const std::string& leftoverMode)
{
    FittedAdapter a;
    a.m_weights = std::move(weights);
    a.m_leftoverMode = leftoverMode;
    a.m_tables = JointTables::load(artifactDir, tableSet);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:140:branches:1", !a.m_tables.loaded)) {
        a.m_error = a.m_tables.error;
        return a;
    }
    // mode_marginal.json
    const std::string path = artifactDir + "/mode_marginal.json";
    std::ifstream f(path, std::ios::binary);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:147:branches:1", !f)) {
        a.m_error = "cannot open " + path;
        return a;
    }
    const std::string s((std::istreambuf_iterator<char>(f)), std::istreambuf_iterator<char>());
    muse::JsonObject root;
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:153:branches:1", !parseMarginalRoot(s, root, a.m_error))) {
        a.m_error += " in " + path;
        return a;
    }
    fillModeMarginal(root, a.m_margMajor, a.m_margMinor);
    a.m_loaded = true;
    return a;
}

FittedAdapter FittedAdapter::loadEmbedded(WeightVector weights, const std::string& leftoverMode)
{
    FittedAdapter a;
    a.m_weights = std::move(weights);
    a.m_leftoverMode = leftoverMode;
    a.m_tables = JointTables::loadEmbedded("all");
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:168:branches:1", !a.m_tables.loaded)) {
        a.m_error = a.m_tables.error;
        return a;
    }
    muse::JsonObject root;
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:173:branches:1", !parseMarginalRoot(embedded::kModeMarginal.bytes(), root, a.m_error))) {
        return a;
    }
    fillModeMarginal(root, a.m_margMajor, a.m_margMinor);
    a.m_loaded = true;
    return a;
}

// ── the ratified below-threshold (Katz leftover) rule ──────────────────────────────────────

std::optional<std::string> FittedAdapter::firstBucket(const Dist& dist, Node start, ParentFn parentFn) const
{
    Node cur = std::move(start);
    std::set<std::string> seen;
    while (true) {
        const std::string ck = cur.keyStr();
        if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:189:branches:1", dist.find(ck) != dist.end())) {
            return ck;
        }
        if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:192:branches:1", seen.find(ck) != seen.end())) {
            return std::nullopt;
        }
        seen.insert(ck);
        const std::optional<std::string> par = parentFn(cur);
        if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:197:branches:1", !par.has_value())) {
            return std::nullopt;
        }
        cur = Node::ofStr(*par);
    }
}

std::pair<double, int> FittedAdapter::apportion(const Dist& dist, const std::string& bucket,
                                                ParentFn parentFn, bool isMajor) const
{
    const std::string key = std::to_string(reinterpret_cast<uintptr_t>(&dist)) + "\x1f" + bucket
                            + "\x1f" + modeName(isMajor);
    const auto cached = m_apportionCache.find(key);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:210:branches:1", cached != m_apportionCache.end())) {
        return cached->second;
    }
    const std::unordered_map<std::string, double>& marg = modeMarginal(isMajor);
    double tot = 0.0;
    int cnt = 0;
    for (const auto& kv : marg) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:217:branches:1", firstBucket(dist, Node::ofClass(classFromKey(kv.first)), parentFn) == bucket)) {
            tot += kv.second + kAlpha;
            ++cnt;
        }
    }
    const std::pair<double, int> v = { mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:222:branches:1", tot > 0.0) ? tot : kAlpha, cnt };
    m_apportionCache.emplace(key, v);
    return v;
}

std::optional<double> FittedAdapter::katzQuery(const Dist& dist, const Node& outcome, ParentFn parentFn,
                                               bool isMajor, bool isClass) const
{
    const std::string ck = outcome.keyStr();
    const auto direct = dist.find(ck);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:232:branches:1", direct != dist.end())) {
        return direct->second;             // stored exact cell
    }
    const std::optional<std::string> bucket = firstBucket(dist, outcome, parentFn);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:236:branches:1", !bucket.has_value())) {
        return std::nullopt;
    }
    const double mass = distGet(dist, *bucket, 0.0);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:240:branches:1", mass <= 0.0)) {
        return std::nullopt;
    }
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:243:branches:1", !isClass)) {
        return mass;                       // the reserved mass for a terminal semantic cell
    }
    const std::pair<double, int> ap = apportion(dist, *bucket, parentFn, isMajor);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:247:branches:1", m_leftoverMode == "even")) {
        return mass / std::max(1, ap.second);
    }
    const std::unordered_map<std::string, double>& marg = modeMarginal(isMajor);
    const auto mIt = marg.find(ck);
    const double margCk = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:252:branches:1", (mIt != marg.end())) ? mIt->second : 0.0;
    return mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:253:branches:1", ap.first > 0.0) ? (mass * (margCk + kAlpha) / ap.first) : mass;
}

const Dist* FittedAdapter::firstPresentDist(const std::vector<std::string>& chain,
                                            const std::unordered_map<std::string, Dist>& levels)
{
    for (const std::string& k : chain) {
        const auto it = levels.find(k);
        if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:261:branches:1", it != levels.end())) {
            return &it->second;
        }
    }
    return nullptr;                          // == levels.get(chain.back(), {}) with an empty dist
}

// ── factor 10: signature / declared-mode prior (initial state only) ─────────────────────────

double FittedAdapter::priorLogp(int tonic, bool isMajor, std::optional<int> sigFifths,
                                const std::string& declaredMode) const
{
    const std::string dmode = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:273:branches:1", (declaredMode == "major" || declaredMode == "minor")) ? declaredMode : "none";
    const auto t5it = m_tables.t5.find(dmode);
    static const Dist kFallback = { { "BASE", 1.0 } };
    const Dist* dist = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:276:branches:1", (t5it != m_tables.t5.end())) ? &t5it->second
                       : (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:277:branches:1", m_tables.t5.count("none")) ? &m_tables.t5.at("none") : &kFallback);

    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:279:branches:1", !sigFifths.has_value())) {
        return safeLog(distGet(*dist, "BASE", 1.0 / 24.0));
    }
    const int coll = collectionFifths(tonic, isMajor);
    const int diff = foldFifthsDiff(coll - *sigFifths);
    const std::string band = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:284:branches:1", (std::abs(diff) <= 1)) ? std::to_string(diff) : "far";
    const std::string lm = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:285:branches:1", isMajor) ? "M" : "m";
    const std::string cell = band + "|" + lm;
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:287:branches:1", dist->find(cell) != dist->end())) {
        return safeLog(dist->at(cell));
    }
    const std::string mcell = "mode:" + lm;
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:291:branches:1", dist->find(mcell) != dist->end())) {
        return safeLog(dist->at(mcell));
    }
    const double base = distGet(*dist, "BASE", 0.0);
    int concrete = 0;
    for (const auto& kv : *dist) {
        if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:297:branches:1", kv.first.find('|') != std::string::npos && !startsWith(kv.first, "mode:")
            && !startsWith(kv.first, "mp:"))) {
            ++concrete;
        }
    }
    const int residual = std::max(1, 24 - concrete);
    return safeLog(mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:303:branches:1", base > 0.0) ? base / residual : 1e-6);
}

std::pair<double, double> FittedAdapter::priorTerms(int tonic, bool isMajor, std::optional<int> sigFifths,
                                                    const std::string& declaredMode) const
{
    const double sigOnly = priorLogp(tonic, isMajor, sigFifths, "");
    const double full = priorLogp(tonic, isMajor, sigFifths, declaredMode);
    return { sigOnly, full - sigOnly };
}

// ── factor 6: entry chord ───────────────────────────────────────────────────────────────────

double FittedAdapter::entryLogp(const LabelClass& cls, bool isMajor) const
{
    const std::optional<double> p = katzQuery(m_tables.t3, Node::ofClass(cls), &t3EntryParent, isMajor, true);
    return mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:319:branches:1", p.has_value()) ? safeLog(*p) : log0Floor();
}

// ── factor 5: key transition ─────────────────────────────────────────────────────────────────

double FittedAdapter::keyTransLogp(int tonicPrev, bool majorPrev, int tonic, bool isMajor) const
{
    const Dist& t2 = m_tables.t2;
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:327:branches:1", tonicPrev == tonic && majorPrev == isMajor)) {
        return safeLog(distGet(t2, "stay", 1e-6));
    }
    const std::string kind = keyChangeKind(tonicPrev, majorPrev, tonic, isMajor);
    std::string cell;
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:332:branches:1", kind == "parallel" || kind == "relative")) {
        cell = kind;
    } else {
        const int dist = cofDistance(tonicPrev, tonic);
        const std::string mp = std::string(mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:336:branches:1", majorPrev) ? "M" : "m") + (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:336:branches:2", isMajor) ? "M" : "m");
        const std::string band = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:337:branches:1", (dist <= 2)) ? ("cof" + std::to_string(dist)) : "cofFar";
        cell = band + "|" + mp;
    }
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:340:branches:1", t2.find(cell) != t2.end())) {
        return safeLog(t2.at(cell));
    }
    const size_t bar = cell.find('|');
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:344:branches:1", bar != std::string::npos)) {
        const std::string mpCell = "mp:" + cell.substr(bar + 1);
        if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:346:branches:1", t2.find(mpCell) != t2.end())) {
            return safeLog(t2.at(mpCell));
        }
    }
    return safeLog(distGet(t2, "BASE", 1e-6));
}

// ── factor 4: same-key chord transition (with the applied-relation override) ─────────────────

double FittedAdapter::chordTransLogp(const LabelClass& prev, const LabelClass& cls, bool isMajor) const
{
    const KatzTable& t1 = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:357:branches:1", isMajor) ? m_tables.t1Major : m_tables.t1Minor;
    const std::string pk = prev.key();
    // `dist` MUST point at the table's OWN dist (the row's, or a shared level dist) — never a local
    // copy: the apportionment cache is keyed by the dist's address, matching Python's id(dist), so a
    // stable, shared object is required (a copied local address would alias across calls).
    const Dist* dist = nullptr;
    std::string contextUsed;
    static const Dist kEmpty;
    const auto rit = t1.rows.find(pk);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:366:branches:1", rit != t1.rows.end())) {
        dist = &rit->second.dist;
        contextUsed = rit->second.contextUsed;
    } else {
        const std::vector<std::string> chain = t1CtxChain(prev);
        // _first_present returns a level KEY; the row's context_used is that chosen key.
        std::string chosen = chain.back();
        for (const std::string& k : chain) {
            if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:374:branches:1", t1.levels.find(k) != t1.levels.end())) {
                chosen = k;
                break;
            }
        }
        contextUsed = chosen;
        const auto lit = t1.levels.find(chosen);
        dist = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:381:branches:1", (lit != t1.levels.end())) ? &lit->second : &kEmpty;
    }
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:383:branches:1", startsWith(contextUsed, kRel))) {
        const std::string relCell = relationCell(prev, cls);
        const std::optional<double> p = katzQuery(*dist, Node::ofStr(relCell), &appliedRelParent,
                                                  isMajor, /*isClass=*/false);
        return mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:387:branches:1", p.has_value()) ? safeLog(*p) : log0Floor();
    }
    const std::optional<double> p = katzQuery(*dist, Node::ofClass(cls), &t1OutcomeParent,
                                              isMajor, /*isClass=*/true);
    return mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:391:branches:1", p.has_value()) ? safeLog(*p) : log0Floor();
}

// ── factor 1: pitch emission ─────────────────────────────────────────────────────────────────

double FittedAdapter::emissionLogp(const std::string& category, const std::string& mc,
                                   const std::string& ap, const std::string& dp, bool tied) const
{
    const std::string dk = emitDisplay(mc, ap, dp, tied);
    const Dist* dist = nullptr;
    const auto rit = m_tables.emission.rows.find(dk);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:402:branches:1", rit != m_tables.emission.rows.end())) {
        dist = &rit->second.dist;
    } else {
        dist = firstPresentDist(emitContextChain(mc, ap, dp, tied), m_tables.emission.levels);
    }
    static const Dist kEmpty;
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:408:branches:1", dist == nullptr)) {
        dist = &kEmpty;
    }
    const auto it = dist->find(category);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:412:branches:1", it == dist->end() || it->second <= 0.0)) {
        return safeLog(mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:413:branches:1", !dist->empty()) ? 1.0 / (distSum(*dist) + 3.0) : 1e-4);
    }
    return safeLog(it->second);
}

// ── factor 2: spelling emission ──────────────────────────────────────────────────────────────

double FittedAdapter::spellingLogp(const std::string& sbin, bool isMajor) const
{
    const auto sit = m_tables.spelling.find(modeName(isMajor));
    static const Dist kEmpty;
    const Dist& dist = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:424:branches:1", (sit != m_tables.spelling.end())) ? sit->second : kEmpty;
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:425:branches:1", dist.find(sbin) != dist.end())) {
        return safeLog(dist.at(sbin));
    }
    std::optional<std::string> cur = sbin;
    std::set<std::string> seen;
    while (cur.has_value() && seen.find(*cur) == seen.end()) {
        const auto it = dist.find(*cur);
        if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:432:branches:1", it != dist.end())) {
            return safeLog(it->second);
        }
        seen.insert(*cur);
        cur = spellingParent(*cur);
    }
    return safeLog(distGet(dist, "BASE", 1e-4));
}

// ── factor 3: bass / inversion ───────────────────────────────────────────────────────────────

double FittedAdapter::bassLogp(const std::string* role, const std::string& family,
                               const std::string& degreeBase, const std::string& quality, bool isMajor) const
{
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:446:branches:1", role == nullptr)) {
        return safeLog(0.02);              // a non-chord-factor bass — a floor
    }
    const std::string mode = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:449:branches:1", isMajor) ? "M" : "m";
    const std::string dk = degreeBase + "|" + quality + "|" + mode;
    const Dist* dist = nullptr;
    const auto rit = m_tables.t4.rows.find(dk);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:453:branches:1", rit != m_tables.t4.rows.end())) {
        dist = &rit->second.dist;
    } else {
        dist = firstPresentDist(t4CtxChain(degreeBase, quality, mode), m_tables.t4.levels);
    }
    static const Dist kEmpty;
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:459:branches:1", dist == nullptr)) {
        dist = &kEmpty;
    }
    double p = 0.0;
    for (const std::string& fig : roleFigures(family, *role)) {
        p += distGet(*dist, fig, 0.0);
    }
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:466:branches:1", p <= 0.0)) {
        return safeLog(0.01);
    }
    return safeLog(p);
}

double FittedAdapter::factorAbsentLogp(const std::string& role, const std::string& family) const
{
    const std::string cell = role + "|" + family;
    const auto it = m_tables.factorAbsent.find(cell);
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:476:branches:1", it == m_tables.factorAbsent.end())) {
        return safeLog(0.05);
    }
    return safeLog(it->second);
}

// ── factor 7 (+8): boundary ──────────────────────────────────────────────────────────────────

double FittedAdapter::boundaryLogp(const std::string& beatClass, bool isBoundary, bool fermCtx) const
{
    const auto& fermMap = mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:486:branches:1", fermCtx) ? m_tables.fermBoundaryFerm : m_tables.fermBoundaryNoFerm;
    const auto fit = fermMap.find(beatClass);
    bool haveP = false;
    double p = 0.0;
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:490:branches:1", fit != fermMap.end() && fit->second.present && fit->second.reliable)) {
        p = fit->second.prob;
        haveP = true;
    }
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:494:branches:1", !haveP)) {
        const auto bit = m_tables.boundaryProb.find(beatClass);
        if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:496:branches:1", bit != m_tables.boundaryProb.end())) {
            p = bit->second;
            haveP = true;
        }
    }
    if (mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:501:branches:1", !haveP)) {
        return 0.0;
    }
    p = std::min(std::max(p, 1e-6), 1.0 - 1e-6);
    return std::log(mu::composing::analysis::audit::fire("src/composing/analysis/joint/jointadapter.cpp:505:branches:1", isBoundary) ? p : (1.0 - p));
}
} // namespace mu::composing::analysis::joint
