# Piece N, run 6 — the gate's three open questions, measured (summary)

Nothing in the repository was changed; everything is under
`C:\Users\vince\AppData\Local\Temp\claude\s\080889888503\scratchpad\N\`. Landing f2a87b67e19bff8a4795b5654c365bb6e9a02bae.
The grader used is piece N's own copy of the landing's a8 and the modules it imports, pointed at `C:\s\MS`; before any
alternative it reproduced the session's start a8 byte for byte (all 16 files, CRLF→LF). Every interval: run 4's method
(percentile, 2,000 draws, chorales resampled with replacement, seed 20261222, paired). The three presets give the same
number on every figure below (inference is preset-independent; checked chorale by chorale). Details, commands and
seeds: `D1.md`, `D2.md`, `D3.md`; the prediction written first: `prediction.md`.

## D1 — what "home key" means on a When in Rome file

Plainly: a When in Rome (RomanText) file has no home key of its own. Our parser takes the file's first key token and
calls it the home key; every graded chorale is a When in Rome file, so the gate's whole "key vs HOME/global" column is
graded against that guess. On 41 % of the scored time the guessed home key differs from the key the annotator wrote
for that moment.

| alternative | home-key figure | local-key figure | other effects |
|---|---|---|---|
| (a) as the specification says (M-S5, settled, ruled "A" 2026-12-09): home key "not covered" on When in Rome files | no value — 0 of 316 chorales covered | 82.57 % [81.26, 83.84], unchanged | the variant-(a) key figure (240,360 ticks), stage5's key share, the key-disagreement classifier's failing set, compare_rn's S1/S2 split (619 / 1,099 region pairs) and the L3 calibration's correctness label lose their ground truth on the chorales; switching that label to the local key changes it on 37 % of the time (2,998,080 ticks) |
| (b) keep the first key token, labeled "first key of the file", not ground truth | 56.44 % [53.72, 58.96] (same number, new name) | unchanged | the one chorale where the parser's guess is not even the first key token (bwv365: first token C, guess a) would need its label settled |
| (c) as today | 56.44 % [53.72, 58.96] | unchanged | nothing |
| (d) a home key from another annotation | no value — 0 of 316 covered: the DCML Bach chorale corpus held has no harmony labels and no annotated key | unchanged | as (a) |

For scale (not alternatives): holding the annotator's own most-used local key over each whole chorale would match the
annotation 61.62 % of the time (M-S27 (d)'s reference); our key matches that longest local key 59.51 % of the time; the
first key token is the longest local key on 275 of 316 chorales.

## D2 — what counts and what is left out

Plainly: today only one thing is left out inside the graded chorales — 40,320 ticks (0.5 %) in 42 chorales where the
annotator's chord label runs over a rest and our analysis publishes nothing; every one of those stretches is silent in
the score. Nothing else is left out: no key of ours fails to read, no annotation key fails to read, and no annotation
chord fails to read (because the parser silently folds the 10 chord labels it cannot read — 8 Neapolitans, one German
and one French sixth; 11 skipped tokens in 9 files, the eleventh a repeat sign — into the label before them, which no count shows).

| convention | root | RN | key home / local | hard-stop class (b) | what it publishes |
|---|---|---|---|---|---|
| today | 86.59 % [85.98, 87.22] | 72.53 % [71.45, 73.56] | 56.44 % / 82.57 % | 1,009,320 [942,240, 1,078,080] | 40,320 left out, one total |
| C2 rests and other unanalyzed annotated time charged on root | 86.16 % (−0.43 [−0.57, −0.30]) | 72.17 % (−0.36 [−0.48, −0.25]) | unchanged | 1,049,640 (+40,320 [+27,840, +53,760]) | 40,320 as declined time on the key axis |
| C3 our unreadable key charged as a disagreement | unchanged | unchanged | unchanged (none today) | unchanged | — |
| C4 an unreadable annotation key left out of the key denominator | unchanged | unchanged | unchanged (none today) | unchanged | — |
| C5 all left-out time published by cause | unchanged | unchanged | unchanged | unchanged | the causes (above), plus 10 left-out chorales 332,160 ticks and 26 chorales with no annotation 751,680 ticks |
| all five | as C2 | as C2 | unchanged | as C2 | as C2 and C5 |
| C1 (side tools) duration instead of region counts | region-pair tools read 1.95 to 2.73 points higher than duration, one-per-label tools 0.6 to 2.2 points lower (each difference outside its interval) | | | | |

The alternatives: **(a)** all five in the gate and every tool — the gate reads as "all five" above and the side tools
move by the C1 differences; **(b)** side tools only — the gate stays at today's figures, the side tools move; **(c)** as
today. C3 and C4 change no number today; they decide how a future decline or unreadable key would count. Note: the
published key share already divides by all scored time (C3's arithmetic), while OI-33's text and stage5's formula leave
a declined key out; all three give the same number today.

## D3 — how the hard stop decides

Plainly: today a change passes if the class-(b) duration does not rise. The specification asks instead whether the
change's paired interval excludes zero, in the direction declared beforehand.

How large a change the specification's test can see (M-S18 (d), measured on today's 316 chorales):

| setting | smallest class-(b) change seen in ≥ 80 % of 500 draws (n = 10 / 40 / 160 chorales touched) |
|---|---|
| as the brief asks: d added to n chorales, nothing else moving (by chorale, and by work: same) | 5 / 4 / 4 ticks — the test counts how many chorales moved, not by how much |
| added for realism: the same, on top of a both-ways background as large as the OI-178 adoption's | about 288,000 / 192,000 / 192,000 ticks (thresholds lie above 192,000 / 144,000 / 144,000), i.e. 14 to 29 % of today's 1,009,320 |

| change | class-(b) change [paired 95 %] | (c) today | (b) today + interval | (a) specification |
|---|---|---|---|---|
| run 4's W (placement repair) | −766,680 [−937,560, −622,440] | pass | pass | counts (declared fall, seen) |
| run 4's T (bwv226.2 transposition) | −40,320 [−161,280, +0] | pass | pass | **no finding** — one chorale can never exclude zero |
| OI-178 adoption (baroque; jazz, default alike) | −898,640 [−1,056,760, −753,400] | pass | pass | counts (declared fall, seen) |

The class-(a) flag (9,600 ticks) fires in none. The per-chorale class split cannot be recovered exactly from the run
lists of run 4's P and of both OI-178 snapshots (off by 960 ticks; the root-disagree total per chorale is exact).
And the split itself rests on an unvalidated proxy (H-7.2-5): re-tested on the pitch classes the score sounds in each
cell, 94,200 ticks move from (b) to (a) and 47,760 from (a) to (b).

## Prediction against what was measured (#3, #17 (b))

| predicted (`prediction.md`) | measured | |
|---|---|---|
| D1 (a)/(d): 0 of 316 covered; (b) = (c) = 56.44 %; local unchanged | as predicted | held |
| C sentinel fires on 1 to 3 chorales; first key = longest local key on ~90 % | 1 (bwv365); 275 of 316 (87 %) | held |
| left-out time: ~60 % unreadable labels, ~30 % before the first label, ~10 % (≤ 5,000 ticks) unanalyzed | 100 % (40,320 ticks) unanalyzed annotated time, all of it rests; no unreadable label reaches the grid (the parser folds them away) | **missed** |
| C2: root falls by ≤ 0.06 pp | −0.43 pp | **missed** (follows from the line above) |
| C3, C4: no change; C5: no figure moves | as predicted | held |
| C1: region-count values 1 to 5 pp from duration, all lower | 0.6 to 2.7 pp away; region-pair tools higher, one-per-label tools lower | **direction partly missed** |
| D3 as written: a handful of ticks for every n and unit | 4 to 5 ticks | held |
| D3 with a both-ways background: 0.5 % to 2 % of class (b) | 14 % to 29 % (with the OI-178 background) | **missed** (the background chosen is architecture-scale) |
| decisions: W, OI-178 pass everywhere; T no finding under (a); no class-(a) flag | as predicted | held |
| run lists give per-chorale class split exactly iff their sums match the summary | they do not match for P and both OI-178 snapshots (960 ticks) | held (the condition failed) |
