# Reviewer 1, run 3 — piece D (`D.patch` against 58412e001f), 2026-12-22

Read: `D.patch`; the changed files in `wt-D`; base versions through `git show 58412e001f:<path>`; the brief
(`cc_instruction_fix_plan_run3_2026_12_22.md` §4 "### D —", lines 393–410); `D\prediction.md`; `D\runs\*`.
My own checks (all under `V1\`):
- `test_run.txt`: D's test passes in the worktree (10/10).
- `mutants.py` → `mut_patched.txt` (0 failing), `mut_identity.txt` (the helper made the identity, so the correction
  is dropped in all three readers: 8 of 10 fail), `mut_base.txt` (base `dcml_parser` and base layer-3 module:
  9 of 10 fail or error).
- `shared_paths.py` → `shared_paths.txt` (7 When in Rome chorale files are each reached by more than one stem; none
  of those stems is transposed).
- `quoted.txt` (the committed records and docs that name each script).

Each point gives its line and says whether it changes what the change decides. Here "decides" means a grading
outcome: which regions match, which figures a script prints, which stems are graded.

## A. Does each change do what the brief says, and only that?

**A1. `tools/dcml_parser.py:714-721`, `wir_transposed_pc(stem, pc)`. Does what the brief says.**
It is one helper, placed directly after `wir_transposition_offset` (711) and before `_transpose_key_string` (724).
W's hunks in `dcml_parser.py` start at base lines 13, 42 and 737; D's hunk ends at base line 716, so the two do not
overlap. The brief let D choose between a helper that changes a parse and one that moves pitch classes, and asked for
the reason. The reason is given (docstring and `prediction.md` item 1): the layer-3 and layer-4 readers take only
pitch classes plus a mode, and a transposition keeps the mode. The music21 parse is not replaced. **Does not change
what the change decides.**
*Wording:* line 718 says "the readers that use it take only pitch classes from the parse". That is not quite true for
`compare_when_in_rome.parse_analysis`, which also takes `rn.key` and `rn.figure` as text. They are only displayed,
never compared (see B3). Docstring accuracy only.

**A2. `tools/cc_layer3_keymode_baseline.py:534`. The raw parse is replaced by `dcml.load_wir_regions(str(wir_base), stem)`. Does what the brief says (ruling (1)).**
At the base commit, `load_wir_regions` (`dcml_parser.py:750-767`) is `parse_rntxt_file(find_wir_file(...))` plus the
OI-142 shift. So this line changes only the 12 transposed stems. The run-2 comment that explained the raw read
(base lines 528-530) is removed. The module-header comment (37-41, 78) is updated to match. **Changes what the change
decides, as intended:** source 1 now reads the transposed edition.
*Interaction with W (not a defect of D):* once W lands, this line also brings W's leave-out list into layer 3
(it returns `[]`, and `if not wir_regions: continue` skips the stem). It also brings W's
`WirPlacementStop`/`WirScoreMissing`, which the bare `except Exception: continue` at 535 swallows (W's exit report
still names those stems), and W's `abs_tick` placement and repeat unfolding. W keeps `measure_number` and `beat`
unchanged (W.patch lines 273-274), so the music21 index, keyed by raw (measure, beat), still lines up, and an
unfolded copy looks up the same music21 label. Layer 3's covered-stem count will therefore fall by the left-out and
stopped stems after W. That is the ruling's "one reading everywhere" taking effect, but the session should expect it
when it combines D's and W's figures.

**A3. `cc_layer3_keymode_baseline.py:322-347` (`m21_local_index(wir_path, stem)`) and 540 (the call). Does what the brief says (ruling (2)).**
The key's tonic pitch class is moved through the helper (339-340). The mode is unchanged. The cache key is now
`(path, stem)`. **Changes what the change decides, as intended:** source 2 reads the same edition as source 1, so the
two-parser concurrence is kept. D's runs confirm this: `stable`, `concur` and `unamb` are unchanged. The match
figures move only on the 12 stems (`per_stem_cmp.txt` lines 1-28).
*Cache key:* this does not change any output today. Of the 7 files that more than one stem reaches, none is reached by
a transposed stem (`shared_paths.txt`). It is still the right key: without it, a shared file read first under one
stem would hand its shifted result to the other stem. The cost is that those 7 files are parsed twice.

**A4. `tools/cc_layer4_chord_baseline.py:61-85` (`m21_chordtone_index(wir_path, stem)`) and 239 (the call). Does what the brief says.**
The root (77) and every chord tone (78) are moved through the helper, and the cache key is `(path, stem)`.
**Changes what the change decides, as intended.** At the base commit layer 4 mixed two editions on the 12 stems:
`wir_regions` came through `load_wir_regions` (shifted, base 232) while the music21 ground truth was not shifted.
The 12 stems' root matches before D were 0 or 1 each (`per_stem_cmp.txt` 33-56).

**A5. `tools/compare_when_in_rome.py:19` (new module-level `import dcml_parser as dcml`) and 87-118 (`parse_analysis(analysis_path, stem=None)`). Does what the brief says.**
The root is moved only when a stem is given (105-107). The script's own call at 189 passes none, so its own output
cannot move. That holds structurally: `build_analysis_index` (71-80) takes only folders that hold `score.mxl`, and no
Bach chorale folder holds one. I checked: no `Chorales/*/score.mxl` exists under `tools/dcml/when_in_rome/Corpus`,
and the only Bach `score.mxl` files there are the Well-Tempered Clavier I and two variation sets. The new import has
no import-time side effects (`dcml_parser` runs no top-level statements), and the script's own folder is on
`sys.path` when it is run. **Does not change what the script's own run decides.**
*Design note, does not change what is decided now:* `stem` is optional and defaults to `None`. A future caller that
reads a chorale and forgets the stem gets uncorrected roots without any warning. Making the argument required, with
line 189 passing `None` explicitly, would make the omission visible. This is a choice for the session, not a defect.

**A6. `tools/compare_bach_wir.py:60`: `parse_analysis(analysis_path, stem)`. A file the brief does not name (see section E).**
The `stem` is the one the file already uses for `find_wir_file` (42-43), and it matches the offsets file's keys:
all 12 offset stems moved and no other stem did (`per_stem_cmp.txt` 57-72). **Changes what the change decides:**
root agreement for compare_bach_wir goes from 9596 to 9965 of 18356. Total, matched and no-match counts are
unchanged (`text_diffs.txt` 19-39).

## B. Is any behavior changed that the brief does not name?

**B1. Every movement is confined to the 12 transposed stems.**
Layer 3, layer 4 and compare_bach_wir each have 652/652/352 keys before and after. No key was added or lost, and no
stem outside the offsets file moved (`per_stem_cmp.txt` 1-4, 29-32, 57-60). **No unnamed behavior.**

**B2. compare_when_in_rome's own full run is not byte-identical in D's evidence.**
`cwr_diff.txt` shows "Files compared 334→333" and "parse failures 1→2". The cause is a Kinkel *Nachgefühl* file that
failed with "Error -5 while decompressing data". D re-ran that one file before and after, and the two outputs are
identical (`cwr_kinkel_before.txt` and `cwr_kinkel_after.txt`). The code path with `stem=None` is unchanged apart
from the import, so the failure is almost certainly transient and outside D. But the prediction's claim of a
"byte-identical output" is not yet shown at the object (#15, #19 reproduce-check). **Does not change what the change
decides.** One clean full re-run of the after-state, run alone, would close it.

**B3. Mixed editions in compare_bach_wir's disagreement lines (`compare_bach_wir.py:186-191`, fed by `compare_when_in_rome.py:114-115`).**
For a transposed stem, a disagreement line prints the annotation's `figure` and `key` as When in Rome writes them,
but `ann_pc` in our edition. For bwv115.6 that reads like "I in E- major ann_pc=7". D documented this
(`compare_when_in_rome.py:91-93`, "display only, never compared"). With the default `--show-disagreements 5`, none of the 12 stems is printed
(`cbw_after.txt`). It appears only with a larger value or with `--json-file`. **Does not change what is decided**
(it is a display inconsistency). Fixing it would mean transposing the key text for display, which is outside the
brief.

## C. Is the test a real check?

**C1. `tools/tests/test_wir_transposed_pc.py`. It is a real check of the helper and the three readers.**
- On the base code, 9 of 10 tests fail (`mut_base.txt`). The helper is missing and `m21_local_index` takes one
  argument. Only `test_committed_offsets` (314-316) passes, as it should: it pins the offsets file that already
  exists.
- With the patched code but the correction dropped (the helper made the identity), 8 of 10 fail (`mut_identity.txt`).
  That covers every reader test (layer 3, layer 4, compare_when_in_rome roots), the per-stem cache tests and the
  two-parser concurrence test.
- I checked the made-up fixture's expectations (286-291) by hand: Eb I = {3,7,10}; V = {10,2,5}; c: V = {7,11,2}
  with key tonic 0, minor. All are correct.
**Does not change what is decided.**

**C2. Coverage gap: none of the three call sites is tested (`compare_bach_wir.py:60`, `cc_layer3_keymode_baseline.py:534` and 540, `cc_layer4_chord_baseline.py:239`).**
The test calls the reader functions directly. If `compare_bach_wir.py:60` went back to `parse_analysis(analysis_path)`,
the test would still pass: the argument is optional, so dropping it is silent. The same holds if line 534 went back
to `parse_rntxt_file`. The layer-3 and layer-4 calls would fail at run time if the stem were dropped (it is a
positional argument), but not in this test. The only evidence that the call sites work is D's measurement runs
(`per_stem_cmp.txt`). Under #11 a small test of `compare_bach_wir.compare_file` would close this. It would need a
temporary `Corpus/Early_Choral/Bach,_Johann_Sebastian/Chorales/<folder>/{remote.json, analysis.txt}`, a
`bwv115.6.ours.json` with a single region, and a check that `agree` flips. **Does not change what the change decides
today.** It leaves the extra file's one line unguarded.

**C3. Fragility, minor (test lines 266-270, 325-327).**
The test imports private `dcml._transpose_region` and constructs `DcmlRegion` by keyword. W adds only a defaulted
field, so it keeps working after W. The reader tests need music21 and fail rather than skip without it. They pass on
this machine. **Does not change what is decided.**

## D. The prediction (#17(b))

**D1. Direction and population are right; the magnitude is under-predicted on two scripts (prediction lines 36-38 and 46-48).**
- Layer 3, on the `all` split, `unamb_full + amb_top1`: predicted about 150 (50 to 400). Measured: per-region
  baseline +405 (226 + 179) in both presets; decoder +606 (baroque) and +594 (jazz) (`text_diffs_l34.txt` 14-27,
  55-70, 159-170).
- Layer 4 root matches, `all` split, per preset: predicted 150 to 300. Measured +433, the sum of the per-stem deltas
  in `per_stem_cmp.txt` 33-44.
- compare_bach_wir: +369, within the predicted 200 to 400.

The likely reason is that before D the 12 stems scored about 0 key and root matches each (every `unamb_full` "before"
is 0), so nearly every region of theirs that our analysis gets right was being counted wrong. Some movements were
not named in the prediction: in layer 4 `nct_tp` fell (1565→1542) and `ct_fn` rose (1538→1561). These are expected
when the ground-truth chord-tone set moves, but they were not predicted.
**Does not change what the change decides.** Under #3 and #13 the session's report should state the miss and its
cause, not only "as predicted".

## E. The extra file: is `compare_bach_wir.py` needed, and could the brief's files alone reach that reader?

**E1. Yes, it is needed for ruling (2) to take effect on `compare_when_in_rome.py:87`.**
`git grep` finds only two callers of `parse_analysis`: `compare_when_in_rome.py:189` (no stem) and
`compare_bach_wir.py:60`. compare_when_in_rome's own run can never reach a chorale (A5). Without the one-line change
to `compare_bach_wir.py`, the corrected `parse_analysis` is never called with a stem. The brief's item for this
reader would then be met in letter and do nothing in effect.

**E2. There is no clean route inside the brief's files.**
The only alternative is for `parse_analysis` to infer the stem from `analysis_path`, by reversing `dcml_parser`'s
When in Rome index. That has three problems:
- (a) It needs `wir_base`, recovered by walking up the path.
- (b) It is a second path-to-stem mapping beside `find_wir_file` (#6).
- (c) It is ambiguous: 7 chorale files are each reached by more than one stem (`shared_paths.txt`). None of them is
  transposed today, so it would work now, but the mapping is not defined in principle.

Every other route, such as a wrapper in `compare_when_in_rome.py`, still needs `compare_bach_wir.py` to call it.
Passing the stem the file already holds (`compare_bach_wir.py:42`) is the smallest change, and it keeps #6.
**This is the ratification question the session held the patch for. My reading: the extra line is required, and it
is the right form.**

## F. Note for D's report (outside the four questions)

**F1. compare_bach_wir's figures are also quoted at `tools/corpus_registry.json:1282`, outside `records docs`.**
That entry quotes root agreement of 50.0% / 49.7%, already marked "superseded". The brief's search
(`git grep -l <script> -- records docs`) does not reach it. **Does not change what is decided.**

## Verdict

The patch does what the brief says and nothing else. It fixes the stated defect: the second ground-truth source and
the layer-4 ground truth read the WiR edition for the 12 transposed stems. All measured movement is on those 12 stems.
The extra file is necessary and minimal.

Open items for the session:
1. C2: no test guards the call sites, including the extra file's line.
2. D1: the magnitude misses in the prediction should be stated in the report.
3. B2: the full compare_when_in_rome after-run has not been shown byte-identical; one clean re-run.
4. A2: the effect on layer 3 once W lands.
