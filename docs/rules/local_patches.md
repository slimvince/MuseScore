> Moved here unchanged from `CLAUDE.md` on 2026-12-08 (Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`, stage 1, R1). The text below is
> the section as it stood in `CLAUDE.md`; references in it to "this file" mean the former whole `CLAUDE.md`. Its
> wording governs; the core `CLAUDE.md` only points here.

## Local patches — do not revert

The following changes have been made intentionally to fix bugs unrelated to the
composing module. Do **not** revert them, and do not let build scripts or
dependency updates overwrite them without explicit approval.

**★ THIS SECTION IS A CHECK'S INPUT (2026-08-03).** `tools/audit/local_patches_check.py` derives
its patch list from the `###` subsections below and their `**File:**` lines, and verifies each
patch is still present at HEAD — the silent failure a dependency update produces, which nothing
else here would catch. Two things follow for whoever edits this section. **(1) A new patch needs a
`###` subsection with a `**File:**` line**, and the check then STOPS until a presence marker for
it is added to the tool: a recorded patch that is not tested must never read as a clean run.
**(2) A patch upstream later fixes is RETIRED by one line in its own subsection**, in this form —
`**★ SUPERSEDED UPSTREAM (YYYY-MM-DD):** <what upstream did>; upstream <commit-or-release>.` The
marking must name the upstream commit or release that supersedes the patch; a marking without one
is a STOP, so a patch cannot be retired by assertion. A retired patch is reported RETIRED and its
marker is no longer tested.

### Windows Snap fix — `muse` submodule (applied 2026-05-14)

**File:** `muse/framework/ui/internal/platform/windows/winwindowscontroller.cpp`  
**Function:** `calculateWindowSize()`

Two lines were removed that set `ptMinTrackSize` equal to the full monitor work
area inside the `WM_GETMINMAXINFO` handler. This told Windows the minimum
allowed window size was the entire screen, which prevented Windows Snap from
resizing a maximised MuseScore window into a chosen snap zone (the window
stayed full-screen and lost its title-bar controls).

The fix: `ptMaxSize` and `ptMaxPosition` are kept (they correctly constrain the
maximised position); `ptMinTrackSize` is intentionally left unset.

Upstream issue: musescore/MuseScore#25823 (related cousins: #21344, #16794).  
Introduced by upstream commit `4ad218709` (5 Aug 2025).  
**Do not restore the `ptMinTrackSize` lines.**

### MusicXML declared-mode import fix (Stage 4a, applied 2026-06-14)

**File:** `src/importexport/musicxml/internal/import/importmusicxmlpass2.cpp`  
**Function:** `addKey()` (the `KeySig`-dedup guard, ~line 5976)

The dedup guarded the `KeySig` creation on **fifths only**:
`if (oldkey != key.key() || key.custom() || key.isAtonal())`. At score start the
prevailing key defaults to `{C, KeyMode::UNKNOWN}` (`KeyList::key()` →
`setConcertKey(Key::C)`), so a **0-fifths** key signature carrying an explicit
`<mode>` (e.g. `<fifths>0</fifths><mode>minor</mode>`) matched the prevailing fifths,
the whole `KeySig` was dropped, and the declared `<mode>` went with it →
`KeyMode::UNKNOWN` downstream. Export *does* write `<mode>`
(`exportmusicxml.cpp:2473`), so this broke export/import round-trip of `<mode>` and,
in our pipeline, dropped the declared-mode anchor on ~79 zero-signature Bach stems
(`records/cc/reports/cc_key_emission_headroom_dossier.md` — `declaredModeOrdinal=-1`). The maintainers'
own `// TODO only if different custom key ?` flags the dedup as known-incomplete.

The fix: fetch the prevailing `KeySigEvent` (not just the `Key` fifths) and add an
`oldKeySig.mode() != key.mode()` term to the guard, so a mode-bearing key at matching
fifths is retained. A key matching the prevailing one in **both** fifths and mode (and
not custom/atonal) still produces **no** `KeySig`, so plain mode-less C-major scores are
unaffected. Verified isolated to empty-signature scores (exactly 79 zero-sig `.ours.json`
changed, 0 non-empty-signature stems); BIR gate byte-identical on all three presets
(Baroque 57 / Jazz 23 / Default 57); key-inference S2 −378 (Default). Round-trip of
`bwv254` (0-fifths `<mode>minor</mode>`) now preserves `<mode>`.

Upstream issue: musescore/MuseScore#9444. The buggy fifths-only dedup is upstream-unchanged
code (the `// TODO only if different custom key ?` line). Stage-4a discrete step; the
graded-prior / KeyArea work that softens the resolver's −7 declared-mode wall is a later
Stage-4 step (see `records/cc/reports/cc_stage4a_mode_import_report.md`).
**Do not revert; do not let dependency updates overwrite without approval.**

**★ DISTRIBUTION CONSTRAINT (user, 2026-06-15): FORK-LOCAL ONLY — NEVER merge upstream / to the
MuseScore community.** This patch (`cfc7eb5e39`) is fine to have in the **central repo = the user's
fork** (`origin` = `slimvince/MuseScore`) and may be pushed there, but it must **NEVER** be pushed or
merged to `upstream` (`musescore/MuseScore`) or otherwise contributed to the MuseScore community.
`upstream` push is disabled in this repo; keep it so. Any future push/PR/merge that would carry
`cfc7eb5e39` (or its content) toward `musescore/MuseScore` is a HARD STOP — surface, do not proceed.
(The #9444 reference above is the upstream *bug report*; it does NOT authorize contributing THIS patch.)

### Chord-symbol parser "sussus" fix — `ParsedChord::parse` (applied 2026-04-15; recorded 2026-08-02)

**File:** `src/engraving/dom/chordlist.cpp`
**Function:** `ParsedChord::parse()` (~line 990)
**Commit:** `b1ba7464`

One line removed: the redundant case-sensitive `tok1 = u"sus"` assignment beside the correct
lowercase `tok1L = u"sus"` path. The redundant assignment was the underlying cause of the
"sussus" double-rendering defect in chord-symbol display. Found unrecorded by the phase-1f
enumeration (`OPEN_ITEMS.md` OI-273) and recorded here under the MuseScore-dependency rule
(`ARCHITECTURE.md` §3.3, D-229: every edit to MuseScore's own code recorded with a per-instance
distribution disposition).

**★ DISTRIBUTION DISPOSITION (user-ratified 2026-08-02): UPSTREAMABLE** — a general parser
defect fix with no fork-specific content; contributing it to `musescore/MuseScore` is permitted
and consistent with the §1.2 contribution intent (contrast the MusicXML mode-import patch above,
which stays fork-local). **Do not revert; do not let dependency updates overwrite without
approval.** Register entries **D-315** — the fix itself, that it was made and is live in this fork
— and **D-316**, its distribution disposition. *(D-315 homed here 2026-08-08: until then it was
recorded ONLY in `STATUS_ARCHIVE.md`, which is reference-only and not among the session-start
reads, while the record that a live edit to MuseScore's own code exists is exactly what this section
is for. Its own provenance said this section carried two subsections and not this one — true when
written, and closed by the subsection above, which was added the same day it was found. The archive
is untouched.)*
