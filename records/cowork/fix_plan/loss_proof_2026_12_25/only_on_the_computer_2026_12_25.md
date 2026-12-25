# What exists only on Vincent's computer (25 December 2026)

Read only, in C:\s\MS after run 12. Nothing was changed, fetched or deleted there.

**Answer: no musical idea of high or medium worth exists only there.** One small idea and one test passage were not on any list. Both are written out below, so the deletion of the old analysis needn't wait for this check.

## What was looked at

- **Branches.** `ai-assistant-mvp` and `ms-core-api` hold only the AI assistant, no analysis. `submission-phase1` equals the copy on GitHub. `llm-triage` is 5 commits ahead of GitHub; its extra documents (planned scope, README, cost log) were read.
- **The one stash** (25 June, 23 changed files and some untracked ones). Compared line by line with master. Its measured ideas (key judged from note spelling, the guard on moves to the subdominant, chords scored under the local key) have their reports on master.
- **5 checkpoints of 27 November.** Four hold no change from the fifth, their starting point. The starting point itself was not compared with master of that day.
- **52 commits that were later rewritten.** What isn't on master is earlier wording or earlier versions of what landed.
- **307 leftover commits that nothing points to any more,** including dropped stashes from April to June. Every code line in src and the tools that isn't on current master was printed. Those from April to June were read. Those from July to December were judged from their titles and the files they touch: grading tools and engineering of the present analysis.
- **Uncommitted files** in src/composing, src/notation/internal, tools (without the score collections), docs and records/cowork: no analysis code. There are three untracked items in docs/research_papers (a downloaded C program, `polyph9-release`; a folder, `rowe`; a Windows settings file), one untracked score in tools/audit, and one changed audit file.

## New: one small idea (low worth, never measured as far as I found)

**A passing fifth in the bass is not an inversion.** Everything saved so far says that a bass moving by step makes an inverted chord likelier. This is the exception. When the bass comes by step, goes on by step, and is the fifth of the chord, the stepwise movement points to a passing note under the chord, and shouldn't count in favor of a six-four chord. A third in the bass is not affected (Corelli, C minor over E flat stays an inversion).
- Rule: if the bass is reached and left by 1 or 2 semitones and lies 7 semitones above the root, give no credit for the stepwise bass.
- Source: commit a61aa955db, 14 May 2026 (also 49f7e9ccdd), chordanalyzer.cpp. Never landed. The problem it answers is on master: docs/quality_observations_iter76.md, theme R1.
- Place: beside idea group A2 (the bass line), step 5.

## New: one test passage (low worth)

**Pachelbel's Canon in Hiromi Uehara's arrangement, bar 9 beat 3 to bar 11 beat 1.** The old analysis heard one long A over F sharp where three language models heard about five chords, changing every half note. No person has checked it. The cause suggested was that the old analysis only split a stretch at a bass change if the stretch was at least four quarter notes long. It is one more sign of the main finding: too few chord changes. Source: local `llm-triage`, docs/llm_triage_planned_scope.md.

## Found there, and already known

| Leftover code | Where it is already recorded |
|---|---|
| Bass taken as root when the chord above lacks it (Iteration 90) | docs/iter90_bass_as_root_promotion_shelved.md: tried and shelved |
| Bass struck at the start preferred, later one penalized (Iteration 93) | branches_and_earlier_deletions.csv; STATUS_ARCHIVE.md: three variants shelved |
| Small credit for a stepwise bass, measured from the whole chord (Iteration 94) | landed; R03-21, R11-16 |
| Refusing chords whose root doesn't sound | tried, did harm: H1-02, H16-04 |
| An augmented chord needs its root to sound | landed; scoring_model.md |
| Joining a short chord to the one before only if the root is the same | landed, later lost; branches_and_earlier_deletions.csv |
| A bare tonic or dominant gets its third from the key; the dominant in minor is major | R01-20, R06-06, R09-02 |
| Six-chord against seventh-chord exceptions (C6 and Am7) | the two chord tests that go back into the plan |
| Is the right key among the candidates, and can the chord pick it? | OI-43, OI-44, OI-159 on master |

## Not seen

- Uncommitted changes in the two side folders C:\s\MS-core-api and C:\s\MS-llm-triage. Reading them needs Vincent's permission. Their branches were read.
- Uncommitted files outside the folders named above.

## If someone cleans up git on the computer

The stash and the leftover commits can disappear at a clean-up. Nothing in them is needed for the reasons above, so keeping them is optional.
