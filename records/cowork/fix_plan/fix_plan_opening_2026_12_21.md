# The fix plan (phase 5 of 5): its inputs, its groups, and how it starts, 2026-12-21

> Cowork, Opus. Prepared when the audit closed (`records/cowork/audit_close_2026_12_21.md`). A proposal: nothing here
> is ruled until the user answers. Its draft inventory is `records/cowork/fix_plan/fix_inventory_draft_2026_12_21.csv`.

## 1. What the fix plan carries

**The draft inventory** collects, mechanically, every adjudicated finding and new pass-2 hit that the audit's rulings
routed somewhere other than "covered", "apparatus" or "no action", from the six adjudication tables (portion 1; portion
2 and its pass 2; portion 3; portions 4 to 7 and their pass 2). One line per finding or hit, with its route, place and
first words. It is a draft: clusters are not merged (one mechanism can hold dozens of lines), the third portion's
pass-2 hits (35 class 1, kept only in its Markdown record) are not in it, and 15 lines have a route the script could not
sort (`other`).

| Track | Portion 1 | Portion 2 | Portion 3 | Portions 4-7 | Total | What it means |
|---|---|---|---|---|---|---|
| **fix-code**: live code against its specification (class 1) | 36 | 105 | 45 (+35 pass 2) | 484 | 670 (+35) | fixed, each with a measured before and after |
| **fix-build**: a published part nothing builds (MISSING, class 2) | 23 | 24 | 49 | 107 | 203 | built as each layer's surface |
| **fix-comment**: a comment, docstring or test claim the code contradicts | – | 28 | 12 | 164 | 204 | corrected with its code, no behavior change |
| before-wiring: code with no production caller (class 6) | – | 63 | 51 | 109 | 223 | no fix now; owed before any wiring |
| retire-after-harvest: legacy arm only (class 6) | 8 | 116 | – | 37 | 161 | no fix; goes with the legacy arm (OI-180) |
| spec-question (classes 4 and 5, phase-3 list) | 2 | 17 | – | 89 | 108 | to the user with the phase-3 list |

Of the fix-code lines, 402 are routed to the measurement group and 20 to the write-back group; of fix-build, 89 to
measurement. **Beside the tables:** the open items rowed 2026-12-21 (OI-386 to OI-397, and OI-390 as corrected); the
two Schulhoff inputs (the rulings log, 2026-12-20, 01:26); the AnalysisGNN review's lessons (the plan, §4 item 4); the
thirteen harvest candidates (phase-3 list, not fixes).

## 2. The groups, and the order proposed

1. **Measurement first, because every later fix is proved by a measurement.** A grader error would make a right fix
   look wrong or a wrong one look right. In order: the DCML parser's roots in minor (`_compute_root_pc`; ruled first on
   2026-12-20, 09:05); the numeral pattern that reads IV, iv and It6 as I and i (`compare_analyses.py:176`); the
   numeral suffix cut at its first slash (`compare_rn.py:179`); the When in Rome alignment, measuring the joint arm's
   split measures before OI-184's pickup repair (OI-390); the joint estimator's result files overwritten with no build
   check (OI-391); then the other measurement lines (about 490). Each grader change is re-baselined once, and its
   effect on the recorded numbers is shown to the user.
2. **Performance, in parallel with group 1** (it touches the notation bridges, not the graders): region tuning's
   whole-score decode per tied-note chain (OI-386), the decode on every note click and menu (OI-387), and the abort on
   three large scores (OI-388). Proved by unchanged snapshot goldens; a golden that moves goes to the user.
3. **Live code against the specifications, layer by layer** (L1, L2, L3, write-back), after group 1 so each fix is
   measured on correct graders. First the plain bugs: the note model's spelling under Concert Pitch (OI-389, `tpc1()`
   at `note_model.cpp:54, 97`), the chord symbol erased while its segment's annotations are iterated (OI-397), the
   record arm's augmented sixth written as a tonic triad (`notationimplodebridge.cpp:1109`).
4. **The builds**: each layer's published surface (L1, L2, L3, measurement), in layer order. The largest group, and
   the one that most needs its specification read again before it starts.
5. **Comment rows** travel with the code they describe; no separate pass.

Before-wiring lines wait for their wiring; legacy-only lines go when the legacy arm retires (its harvest is complete,
so OI-180 can be scheduled); spec questions go to the user with the phase-3 list.

## 3. How it starts

1. **Cowork turns group 1 and group 2 into reviewed fix lists:** clusters merged, each item read again at the code,
   a test or measurement named for each, and the expected effect written before any change.
2. **One Claude Code run carries both groups at once** (parallel by the user's rule of 2026-12-18, 22:28): the
   performance fixes and the first measurement fixes as independent pieces, each proved on its own, with one
   re-baseline at the end.
3. The user sees each grader change's effect on the headline numbers before the next group starts.
