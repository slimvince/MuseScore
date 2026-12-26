# Item 1c: a chord change in the middle of a tuplet moves to the tuplet's start

Saved from code that run 14 deletes. Harvest row 6 (`records/cowork/audit_close_2026_12_21.md` section 3).

## What it does, in plain words

The right hand plays a triplet C-E-G over a held bass, and the bass changes under the second note. The search for chord changes would put a change inside the triplet. This rule moves it back to the triplet's first note.

## The rule

After all possible change points are collected, look at each one:

1. Find the chords that start there, in every staff that takes part and in every voice. Grace notes are passed over.
2. If such a chord belongs to a tuplet, take the start of the **outermost** tuplet around it (a triplet inside a quintuplet: the quintuplet's start).
3. Move the change point to the earliest of these starts, but never before the start of the passage.
4. Change points that now fall together become one.

There is **no numeric constant**. A point where no tuplet note starts is left alone, even if another voice's tuplet is running: the rule sees only notes that begin at that point.

## What is known about it

- The reason was practical, not musical: chords written on the chord track cannot start inside a tuplet without overlapping it. It mended a passage by Dvorak (op. 8 no. 6, `PopulateChordTrackHandlesTupletedDvorakOp08n06`; origin `docs/prompts/iteration_71_greedy_expand_pattern2_tuplet.md`, "Fix B").
- As a **musical** idea (a change inside a tuplet is unlikely) it is **untested**. As a fixed rule it is wrong wherever harmony really changes inside a tuplet, for example in a slow bar of 6 notes in the time of 4 with two chords.

## Does the code that stays have it?

No. `notationimplodebridge.cpp` copies tuplets that are there into the chord track; it moves no chord change. The slicer has no special treatment of tuplets. In a rebuild it is best tried as a small cost for a change inside a tuplet, together with item A32 of the plan (uneven tuplets create false moments, step 4).

Already saved before: R01-12 (the rule in words). New here: the code whole.

## The code

`src/composing/analysis/harmony/harmonicsegmenter.cpp` lines 274-317 (tag `pre-deletion-2026-12-25`, commit `2c4a93dc01387244cd1428beabdffd259711153a`):

```cpp
    // Iter 71 — Fix B: tuplet alignment.
    //
    // populateChordTrack must emit chord-track entries at beat-aligned ticks;
    // a tick inside a tuplet group (not its first element) is not beat-aligned
    // on the chord-track staff and causes overlapping chord/rest insertions.
    // Snap any mid-tuplet tick to the start tick of its (outermost) enclosing
    // tuplet group, then deduplicate. The boundary at startTick is never
    // snapped below itself — the caller's range is authoritative.
    if (score) {
        std::set<int> snapped;
        const int startTickI = startTick.ticks();
        for (int t : tickSet) {
            const Fraction tickF = Fraction::fromTicks(t);
            const Segment* seg = score->tick2segment(tickF, true, SegmentType::ChordRest);
            int snapTick = t;
            if (seg) {
                for (size_t staffIdx = 0; staffIdx < score->nstaves(); ++staffIdx) {
                    if (excludeStaves.count(staffIdx) || !staffIsEligible(staffIdx)) {
                        continue;
                    }
                    for (voice_idx_t v = 0; v < VOICES; ++v) {
                        const EngravingItem* e = seg->element(staff2track(staffIdx, v));
                        if (!e || !e->isChord()) {
                            continue;
                        }
                        const Chord* chord = toChord(e);
                        if (chord->isGrace()) {
                            continue;
                        }
                        const Tuplet* top = chord->topTuplet();
                        if (!top) {
                            continue;
                        }
                        const int tupletStart = top->tick().ticks();
                        if (tupletStart < snapTick && tupletStart >= startTickI) {
                            snapTick = tupletStart;
                        }
                    }
                }
            }
            snapped.insert(snapTick);
        }
        tickSet.swap(snapped);
    }
```
