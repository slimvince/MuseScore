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

// ── The audit's P4 fire counter (records/cc/instructions/cc_instruction_audit_p4_portion1_2026_12_16.md) ──
//
// TEMPORARY, DEFAULT-OFF audit instrumentation (the OI-110 disposition): added in its own commit and
// removed again by reverting that commit at the end of the same run. fire(id, cond) returns `cond`
// unchanged; only while the flag is on does it add one to the true or false count of `id`. The count is
// keyed by the id's STRING CONTENT (the same literal is compiled into several translation units); a
// per-thread table from the literal's address to its counter only speeds the lookup, and every address
// carrying the same text reaches the same counter. While the flag is off, no allocation, lock or I/O
// happens: one relaxed atomic load.

#include <array>
#include <atomic>
#include <cstddef>
#include <cstdint>
#include <map>
#include <memory>
#include <mutex>
#include <string>
#include <utility>

namespace mu::composing::analysis::audit {

struct FireCount {
    std::uint64_t trueCount = 0;
    std::uint64_t falseCount = 0;
};

namespace detail {
struct Slot {
    std::atomic<std::uint64_t> trueCount{ 0 };
    std::atomic<std::uint64_t> falseCount{ 0 };
};

inline std::atomic<bool>& enabledFlag()
{
    static std::atomic<bool> flag{ false };
    return flag;
}

inline std::mutex& storeMutex()
{
    static std::mutex m;
    return m;
}

// id text -> counter. Slots are never erased (reset() zeroes them), so a Slot* stays valid.
inline std::map<std::string, std::unique_ptr<Slot> >& store()
{
    static std::map<std::string, std::unique_ptr<Slot> > s;
    return s;
}

inline Slot* slotForText(const char* id)
{
    std::lock_guard<std::mutex> lock(storeMutex());
    auto& s = store();
    auto it = s.find(id);
    if (it == s.end()) {
        it = s.emplace(std::string(id), std::make_unique<Slot>()).first;
    }
    return it->second.get();
}

// Per-thread open-addressed cache: literal address -> the Slot of its TEXT.
// 4096 (a power of two): this run compiles up to 1,498 ids, and string literals in headers can give one id
// several addresses (one per translation unit), so 1024 could fill; a full cache would send every uncached
// fire() through the mutex (cc_instruction_audit_bundle47_pass2_p4_2026_12_20.md §6.5 item 1).
constexpr std::size_t kCacheSize = 4096;
struct CacheEntry {
    const char* id = nullptr;
    Slot* slot = nullptr;
};

inline Slot* slotFor(const char* id)
{
    thread_local std::array<CacheEntry, kCacheSize> cache{};
    std::size_t h = (reinterpret_cast<std::uintptr_t>(id) >> 3) & (kCacheSize - 1);
    for (std::size_t probe = 0; probe < kCacheSize; ++probe) {
        CacheEntry& e = cache[h];
        if (e.id == id) {
            return e.slot;
        }
        if (!e.id) {
            e.id = id;
            e.slot = slotForText(id);
            return e.slot;
        }
        h = (h + 1) & (kCacheSize - 1);
    }
    return slotForText(id);   // cache full: still correct, keyed by text
}
} // namespace detail

/// Returns `cond` unchanged; counts it under `id` (by text) only while the counter is enabled.
inline bool fire(const char* id, bool cond)
{
    if (detail::enabledFlag().load(std::memory_order_relaxed)) {
        detail::Slot* s = detail::slotFor(id);
        if (cond) {
            s->trueCount.fetch_add(1, std::memory_order_relaxed);
        } else {
            s->falseCount.fetch_add(1, std::memory_order_relaxed);
        }
    }
    return cond;
}

inline void setEnabled(bool on)
{
    detail::enabledFlag().store(on, std::memory_order_relaxed);
}

/// Zeroes every count (the counters themselves are kept, so cached lookups stay valid).
inline void reset()
{
    std::lock_guard<std::mutex> lock(detail::storeMutex());
    for (auto& kv : detail::store()) {
        kv.second->trueCount.store(0, std::memory_order_relaxed);
        kv.second->falseCount.store(0, std::memory_order_relaxed);
    }
}

/// All counts by id text. An id never reached while enabled is absent.
inline std::map<std::string, FireCount> readCounts()
{
    std::lock_guard<std::mutex> lock(detail::storeMutex());
    std::map<std::string, FireCount> out;
    for (const auto& kv : detail::store()) {
        FireCount c;
        c.trueCount = kv.second->trueCount.load(std::memory_order_relaxed);
        c.falseCount = kv.second->falseCount.load(std::memory_order_relaxed);
        out.emplace(kv.first, c);
    }
    return out;
}

} // namespace mu::composing::analysis::audit
