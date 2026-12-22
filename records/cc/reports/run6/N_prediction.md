# Piece N, run 6 — prediction (written before any measurement of this piece; not edited after)

Written 2026-12-22 by piece N, at the landing f2a87b67e19bff8a4795b5654c365bb6e9a02bae, before any alternative
was measured. What was read before writing: the instruction's §1 and §4 N; M-S5, M-S11, M-S16, M-S17, M-S18,
M-S19, M-S21, M-S27 of the specification; block (A) of `docs/rules/gate_and_preset_policy.md`; `open_items/OI-33.md`
and `open_items/OI-155.md`; the 63 worklist rows with their texts; the landing's a8, compare_rn, compare_analyses,
dcml_parser, robust_stop_restamp (its `preset_block`) and wir_placement_check (`bootstrap`); the session's start a8
`summary.json` (the "today" values below come from it, not from any run of mine); the listing of `tools/dcml/` and
`tools/dcml/bach_chorales/metadata.tsv` (its `label_count` column reads 0 on all 361 rows; the folder has no
`harmonies/` table).

N changes no figure in the repository; every value below is a prediction of what a measurement will show.

## D1 — the global key of a When in Rome file

Today (start a8, every preset): key vs home 4,559,160 / 8,078,400 = 56.44 %; key vs local 82.57 %; variant (a)
`a_key_dis_dur` 240,360 ticks (graded against the same home key).

| alternative | prediction |
|---|---|
| (a) home key "not covered" on When in Rome files | a8's home-key figure has 0 of 316 graded chorales covered, so it publishes no value (coverage 0/316, the whole 8,078,400 scored ticks not covered on that column); the local figure stays 82.57 % exactly; `a_key_dis_dur` (240,360) loses its ground truth too. Every other tool that grades against the first-key `global_key` loses that figure on the chorales: I expect at least these readers — a8 (`key_verdict`), robust_stop_restamp / robust_stop_diff (`key_agree_pct`), stage5_fit_driver (`key_pct`, read from `b_key_agree`), c1_reliability and calibration_fit (correctness from the home verdict), cc_eg2_probe, conformal_check, classify_key_disagreement (its `eq_global` S1/S2 split), compare_rn (`key_disagree_subtag`, `--wir-bach` key breakdown), measure_joint_probe, mode_grading_adjudication_probe, oracle_root_metric. |
| (b) keep the first key token, labeled "first key of the file", not ground truth | every value identical to (c) (56.44 %, 240,360), only the label changes. |
| (c) as today | 56.44 % on every preset. |
| (d) a home key from another annotation | 0 of 316 graded chorales covered: the DCML Bach chorale corpus held in `tools/dcml/bach_chorales/` carries no harmony labels and no annotated key (label_count 0 on all 361 rows), so no home-key agreement can be computed there. |

Also expected: the "C sentinel" (F-7.11-4: a file opening in C and changing key inside its first measure line takes
the later key) fires on 1 to 3 of the 316 graded chorales; the first key token equals the local key that covers the
most duration on about 90 % of the chorales.

## D2 — the counting conventions

Today's unscored duration is 40,320 ticks per preset (of 8,118,720 graded + unscored). I expect its causes to split
roughly: a ground-truth label whose root the parser cannot read (augmented sixths, Neapolitan, cadential 6-4) ~60 %;
time before the first label (no annotation span) ~30 %; annotated time with no analysis span ~10 % (at most ~5,000
ticks).

| convention | prediction (same on all three presets, inference being preset-independent) |
|---|---|
| C2 annotated time with no analysis span charged on root | root agreement falls by at most 0.06 pp; class-(b) duration rises by that duration (at most ~5,000 ticks, these cells have no region of ours and so are class (b) by the default rule); the paired interval of the change excludes zero if four or more chorales carry such time, else it includes zero. RN moves the same way and by the same amount if charged there too. |
| C3 our unmappable key charged as a disagreement | no change at all (b_key_fail is 0 today). Note: the manifest's key share already divides by scored_dur, which holds keyfail, so today's published arithmetic is already C3's; OI-33's prose and stage5_fit_driver exclude it. |
| C4 a ground-truth key the tool cannot read left out of the key denominator | no change at all (b_dcml_keyfail is 0 today). |
| C5 all left-out duration published by cause | no agreement figure moves; new figures appear (the causes above, plus the duration of the 10 left-out chorales and of the 26 chorales with no When in Rome file). |
| all together | equal to C2's change. |
| (a) all five in the gate and every tool | the gate's figures change as C2; the side tools' figures change as C1 below. |
| (b) all five in the side tools only | the gate's figures stay as today; the side tools change as C1. |
| (c) as today | nothing changes. |

C1 (side tools, chorales): each region-count share differs from the duration share of the same tool on the same
chorales by 1 to 5 pp, the region-count root share lower (short regions are wrong more often).

## D3 — the hard stop's form

- **The detectable change, as written** (d added at random over n chorales, paired 95 % interval, 500 draws, 80 %):
  because every added amount has one sign and every other chorale's paired difference is exactly zero, the paired
  interval excludes zero as soon as about four or more resampling units carry part of d, whatever d's size. I expect
  the smallest detectable d to be a handful of ticks for every n (10, 40, 160) and for both units (chorale; work =
  the BWV number's integer part), i.e. the measurement as written shows that the paired interval of a same-sign
  change measures how many pieces moved, not by how much.
- **With a realistic background of per-chorale moves in both directions** (an added variant, labeled as such): the
  smallest detectable d is 0.5 % to 2 % of the class-(b) duration for n = 160 and larger for n = 10; work resampling
  needs a somewhat larger d than chorale resampling.
- **Decisions.** Run 4's W (the placement repair): today's rule would PASS it (its class-(b) duration falls a lot);
  (b) the same, with an interval excluding zero; (a) counts the fall as a move in its declared direction. Run 4's T
  (one transposed chorale): today's rule PASS if its class-(b) duration falls; under (a) its paired interval
  includes zero (one chorale is left out of about 37 % of resamples), so (a) would record no finding for T. The
  OI-178 adoption: today's rule PASS (class-(b) fell, 2.7 M → 1.8 M on the old reference); (a) and (b) agree; the
  class-(a) INVESTIGATE flag (9,600 ticks) does not fire (class-(a) duration falls).
- Per-chorale durations: I expect the run lists to give each chorale's class-(b) duration exactly when every run is
  of one class (the summed class-(b) runs equal the summary's `b_cls_b_dur`); if they do not, the run lists give it
  only approximately and I say so.
