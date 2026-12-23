# B3 — prediction (written before any change; #17b)

Base: the landing `002bda6af78dccbe13925a6bc26494ca8c3daff2`. Worktree `C:/w7/B3`. 26 rows.

## What I will change, per row

### Patch B3-1 — comments, names, dead code, one #6 reference set (neutral)
- **H-7.1-14** (`jointrender.cpp:33`, and the same claim in `jointrender.h`'s doc comment): the comment
  names the wrong grader. I will say that `compare_analyses` (`_quality_matches`) compares the field with
  the music21 reading, that `compare_rn` grades the numeral's letter case and never reads the field, and
  that `a8_rebaseline_measure` copies it into its output. Comment only.
- **H-S-7** (`jointrender.cpp:33-41` against `probe_run._QUAL_STR`): a new test,
  `tools/test_batch_analyze_B3.py`, reads the C++ map from `jointOursQuality` and `_QUAL_STR` from
  `probe_run.py` (ast, no import) and checks they are equal. It passes before and after (it is a drift
  guard; no behavior changes). The comment at the map names the test.
- **H-S-9** (`jointdecoder.cpp:40` `4 * 480`; the batch writer's `/ 480.0`): a named constant
  `kJointTicksPerQuarter = 480` in `jointdecoder.h` (the module's pinned corpus tick convention, which
  the fact adapter's comment already states), used at both places; a `static_assert` in
  `batch_analyze.cpp` ties it to `mu::engraving::Constants::DIVISION`. The same value, so no output moves.
- **H-7.2-54, H-7.6-7** (the `chordDecoderPrefs` declaration comment and the `--chord-*` help text say
  "read only on --decode-chords"): corrected to name `--dump-fullspine` and `--dump-joint-probe` too.
  The help text changes in those lines (not an analysis output).
- **H-7.6-5** (`--section-level` help: "Only affects --dump-regions batch"): corrected to name
  `--dump-fullspine` too. Help text only.
- **H-7.6-11** (preset names by hand in the error text, the `applyPreset` comment and the help usage):
  one helper builds the list from `modePriorPresets()` and `modePriorAppDefaults().name`; the error text
  and the help usage read it. The printed strings are byte-identical to today's (same names, same order).
- **H-7.6-12** (the value 0.125 of `kWStepIn` written three times): the Baroque and Default carriers read
  the global's initializer through `params::getRegisteredGlobal("kWStepIn")` before any write, instead
  of a literal copy. Same value (0.125), so no output moves.
- **H-7.6-14** (0.70 of `bassNoteRootBonus` written in four branches beside the struct default): the
  four no-op writes are removed (the prefs are default-constructed, so the field already holds the
  struct default); the header comment records that every carrier delivers the struct default. Same value.
- **H-7.6-31** (the post-merge → final fallback written twice): main's second fallback is dead
  (`analyzeScoreNotation` already copies the final regions when the capture is empty, and its
  conversion is one-to-one), so it is removed. Same output.

### Patch B3-2 — an argument that matches no option fails (behavior of the tool's command line)
- **H-7.6-10**: an argument beginning with `-` that is no option, or a third positional argument, prints
  one `ERROR:` line and exits 1, before any score is loaded. Test in `tools/test_batch_analyze_B3.py`:
  `<score> <out> --dump-fanuot` and `<score> <out> extra.json` exit 0 on the code before (the test FAILS
  there) and exit 1 after. Callers checked: no tracked caller under `tools/` or `src/` passes an option
  batch_analyze does not parse (scan in my scratch folder).

### Patch B3-3 — an output that cannot be written fails (behavior on an I/O failure only)
- **H-7.6-23**: the nine diagnostic writers in `main` go through one helper that checks the stream and
  exits 1 with one `ERROR:` line when the file cannot be opened or written; the standard writer and the
  `--joint-inference` writer check `QFile::write`/`flush` and exit 1. Test: `--decode-keymode` and
  `--validate-slices` with an output path in a folder that does not exist exit 0 (resp. 0 or 2) before
  (the test FAILS there) and exit 1 after.

### Rows I expect to mark, not fix
- **H-7.5-38**: `already-fixed`, `17543b70fb` (HEAD shows `kExitJointEmptyAnalysis`).
- **held, G3 (changes what the joint arm computes or writes; waits for group 3):** F-7.1-2 (the quality
  map and HalfDim's content), F-7.5-3 (seg_cap 4's value; its named single source also needs
  `jointnotationproducer.cpp`, not mine), F-7.5-4 and F-7.5-5 (spelled root/bass/key in the .ours.json:
  every output moves), H-7.5-37 (excluded staves into the decode; outputs may move; the adapter side is
  `jointfactadapter.cpp`), H-7.1-9 and H-7.1-10 (load-time layout checks in the `src/` loader are
  behavior).
- **held, fix lies elsewhere:** H-7.1-11 (the comparison of the loaded ticks per quarter belongs in the
  `src/` loader (behavior, G3) or the parity drivers in batch_analyze.cpp's B2 range; the naming half is
  done under H-S-9), H-7.6-17 (`tools/param_manifest.json`), H-7.6-22 (one derivation function needs
  `harmonicfunctionlayer.h` and `paramoverride.cpp`), H-7.6-25 (`referenceStaffForAnalysis`, B1's range).
- **held, needs a decision:** H-7.6-26 (which of the three key-signature mode fallbacks is right; each
  choice changes a diagnostic decoder's input on a modal signature), H-7.6-29 (preset accepted but not
  applied on the joint path: a fix changes the corpus's recorded preset field or its three-folder layout,
  a measurement-design decision).

## Expected effect on figures
- **a8:** no figure moves (no Python measurement tool changes; the .ours.json bytes do not change).
- **Analysis outputs** (the act 2 baselines: joint, legacy, dumps): byte-identical for every valid
  invocation, all three patches.
- **Goldens / snapshot expectations:** none moves (no `src/` behavior change: only a comment, a doc
  comment, a named constant of the same value).
- **Other tools' recorded figures:** none. The `--help` text changes in the `--section-level`, `--chord-*`
  and `--joint-inference` exit-code lines only; the preset usage string stays byte-identical.
