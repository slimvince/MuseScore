# Reviewer 1, run 5: commits W (`b47dee4afd`) and T (`02c03eda21`) against their source patches and briefs

**Sources.** I read the briefs (`cc_instruction_fix_plan_run5_2026_12_22.md` §4 W and T, §1 rule 3, §5), the ruling
of 2026-12-22 13:18 (`cowork_rulings_log.md` line 4606), run 4's report §3 (W, T) and §8, and run 4's reviewer 2
(points 4, 6, 8). I used the two source patches as git stores them at W's parent `2e3337550d`. Run 4's `W.patch` was
last changed in `e812a20dc0` and run 3's `T.patch` in `def1008c09`.

**Method.** All work was in two worktrees of my own under V1, both removed afterwards.
- **W:** worktree at W's parent `2e3337550d`. I applied run 4's `W.patch` with `git apply --3way` (exit 0, 45 files),
  took `git write-tree` (`621b9274a1`), then ran `git diff 621b9274a1 b47dee4afd`.
- **T:** worktree at W `b47dee4afd`. I applied run 3's `T.patch` with `--3way` (exit 0), took the tree (`b9c5909254`),
  then ran `git diff b9c5909254 02c03eda21`.

The diffs are `V1/Wpatch_vs_Wcommit.diff` and `V1/Tpatch_vs_Tcommit.diff`. Test and mutation output are in V1
(`tests_*.txt`, `mut_*.txt`, `mutations.txt`, `T_test_on_W.txt`). Line numbers below are the file as committed.

## Verdict

**Both commits do what their briefs and the 13:18 ruling say.** Every behavior change is one the brief names. The
tests are real checks. One point is a principle finding (#6, point W-5): the session had already found it, and I
confirm it independently. It does not change any hash, figure or verdict. No other point changes what either commit
decides.

## W: every difference from run 4's `W.patch`

W equals `W.patch` in 44 of its 47 files. The other three:
- `tools/wir_placement_check.py`: +55 lines, −30 lines;
- new `tools/tests/test_wir_placement_check_verdict.py` (152 lines);
- new `tools/tests/test_wir_placement_check_input_hashes.py` (62 lines).

So `a8_rebaseline_measure.py`, `dcml_parser.py`, `compare_analyses.py` and `robust_stop_diff.py` are byte-identical
to `W.patch`'s state. **The brief's proof (the a8 code path unchanged) holds.**

The differences in `tools/wir_placement_check.py`:

| # | Line(s) | Difference | Named by | Changes what is decided? |
|---|---|---|---|---|
| D1 | 31–32 (module docstring) | The fingerprint description adds "(the last two over their bytes with CRLF replaced by LF …)". | Item 3 (documentation of it) | No |
| D2 | 543–558 | New `LF_HASH_NOTE`, `sha256_file_lf(p)` (`read_bytes().replace(b"\r\n", b"\n")`) and `input_file_record(path)` → `{"path", "sha256", "sha256_of"}`. | Item 3 | No (see W-5 for #6) |
| D3 | 890–914 | New `decide_check3(after, sa, before, sb, corpus_root)`. It is the old inline try/except of `main`, moved word for word: `h3 = not outside` (909), the same record, the same ImportError branch. The old inline comment ("lists, it does not judge … Q6") became the docstring. | Item 1 ("or the function that decides check 3") | No: same verdict, same record, same exceptions |
| D4 | 1206 | `main` replaces the 19-line block with `result["check3"], m21v, held["3"] = decide_check3(...)`. | Item 1 | No |
| D5 | 1239–1240 | The fingerprints call `input_file_record(...)` for `offsets_file` and `leave_out_list`. These hashes are now LF-normalized, and each record gains the key `sha256_of`. | Item 3 ("the JSON says so beside the hash") | No figure or verdict. The `fingerprints` JSON gains one key per record; `git grep` at T finds no reader outside the script and its tests. |
| D6 | 1281–1282 | The summary label for check 3 becomes "judged on music21's whole-file placement alone; the root test only lists the chorales under 85 %, it does not judge". | Item 2 | No |
| D7 | 1504–1506 | The Markdown "Inputs (#16)" line adds a sentence that the two files' hashes are taken with CRLF replaced by LF. | Not named literally. Item 3 asks for this only in the JSON. Documentation of item 3. | No |

Not changed: `sha256_file` (539) still hashes raw bytes, for the scores and the When in Rome analysis files. That is
as the brief scopes it ("for the offsets file and the leave-out list"). The section heading at line 1375 ("Check 3 —
music21's whole-file placement and the root test") is unchanged. The brief names only the summary line, and the
section body (1395–1401) already says the root test lists and assigns no cause.

### W points

- **W-1 (item 1, real check, does not change what is decided).** `test_wir_placement_check_verdict.py` tests at two
  levels: `decide_check3` directly, and a whole `main` run with every check except 3 stubbed. I mutated W's script in
  my worktree:
  - `h3 = not outside` → `h3 = not outside and not under` (line 909): 2 failures. `held` is False at test line 63, and
    `rc` is 1 at test line 131.
  - In `main`, a line after 1206 that clears `held["3"]` when `under_threshold` is non-empty: 1 failure (`rc` 1).

  So the test fails if the verdict depends on the root test, in the function or in `main`, as the brief requires.
  This closes reviewer 2's point 4. On run 4's script the new tests error, because `decide_check3` and
  `input_file_record` are missing (7 errors).
- **W-2 (item 2, real check, does not change what is decided).** The `main`-run test asserts the summary line's two
  phrases. Restoring run 4's wording fails it. This closes reviewer 2's point 6. Note: the label spells out "85 %"
  while the threshold is the constant `ROOT_TEST_THRESHOLD`, so the text would go stale if the constant changed. This
  is a wording note only.
- **W-3 (item 3, real check, does not change what is decided).** `test_wir_placement_check_input_hashes.py` shows that
  a CRLF copy and an LF copy give the same `sha256_file_lf`, equal to sha256 of the LF bytes. It also asserts that the
  raw `sha256_file` differs, so the fixture really differs.
  - Mutating `input_file_record` back to `sha256_file` fails 2 tests.
  - Making `main` record the offsets file's raw hash fails the `main`-run test, whose before-side offsets file is
    CRLF.

  The note "the git object's content" is true for both files. Their blobs at W and T hold 0 CR bytes, and
  `.gitattributes` gives `text: auto`. The leave-out list's LF hash `dac4f092…` equals the hash the re-baseline commit
  `80662992f9` records as `leave_out_list_sha256`. This closes reviewer 2's point 8 for the check script.
- **W-4 (D7, not named, does not change what is decided).** The added Markdown sentence on line 1504 goes beyond the
  brief's "the JSON says so". It states what item 3 does, and nothing reads it.
- **W-5 (#6, a second CRLF→LF canonicalization; does not change any hash, figure or verdict; confirmed).** Line 550,
  `return hashlib.sha256(Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()`, is a second implementation of
  `tools/joint_estimator/gen_embedded_tables.py:104` `canonicalize_lf` (`data.replace(b"\r\n", b"\n")`, OI-195).
  - It also duplicates M's `tools/robust_stop_restamp.py:59–61` `sha256_lf`. That function already imports
    `canonicalize_lf`, under a comment calling it "The one CRLF -> LF canonicalization the tools use for git-stored
    content (OI-195; #6)" (lines 39–40).
  - M (`2e3337550d`) is W's parent, so the shared function existed when W was committed. W's commit makes M's
    "the one" comment untrue.
  - The bytes are the same. The re-stamp's `leave_out_list_sha256` equals the check script's LF hash (`dac4f092…`),
    so no recorded value differs.
  - The fix is out of W's scope. `wir_placement_check.py` would import `canonicalize_lf`, or better, both scripts
    would share one sha256-of-LF helper. This is for an `OPEN_ITEMS.md` row (the self-check rule).
- **W-6 (D3/D4, a refactor the brief allows, does not change what is decided).** Moving the check-3 block into
  `decide_check3` is behavior-neutral. ImportError from `check3` or either `root_test` call still yields
  `{"music21": None, "error": …}` with `held["3"] = False`. Any other exception still propagates. `m21v` still reaches
  `render_md`.

Test run at W, in my worktree: `test_wir_placement*.py` gives `Ran 36 tests … OK`, with no skips.

## T: every difference from run 3's `T.patch` applied on W

T equals "W + `T.patch`" in `T.patch`'s new test file: `test_wir_transposition_bwv226_2.py` is byte-identical. T
then differs in five files. `git show --stat` names exactly six files: the five below and T.patch's test. That is
exactly the brief's list.

| # | File:line | Difference | Named by | Changes what is decided? |
|---|---|---|---|---|
| E1 | `tools/dcml_parser.py:684` | "12 of 326 WiR-covered" → "13 of 326". | Item 2 | No (comment) |
| E2 | `tools/dcml_parser.py:703` | "the 314 untouched pieces" → "313". | Item 2 | No (docstring) |
| E3 | `tools/dcml_parser.py:765` | `load_wir_regions` docstring: "the 12 transposed editions" → "13". | Item 2 | No (docstring) |
| E4 | `tools/robust_stop/README.md:42` | Files table: "the 12 transposed stems" → "13". Lines 13 and 58 still say 12, as the brief requires (#12). | Item 2 | No |
| E5 | `corpus_transposition_offsets.json:9` | `independent_reverification` gains the closing sentence "13 verified in all." The earlier text is kept, including "All 12 re-verified" (2026-07) and the bwv226.2 sentence at the old placement. `artifact` (line 3) already reads 13 from `T.patch` and is left alone. | Item 2 | No (text) |
| E6 | `corpus_transposition_offsets.json:186–202` | New `verification_on_new_placement_2026_12_22` in bwv226.2's entry, beside the kept `verification_by_preset` (0.792 on 77). For `Baroque`, `Jazz` and `Default`: `modal_offset` 3, `coverage_frac` 0.923, `n_aligned_regions` 78. | Item 1 | No: no code reads the field (the loader reads `offset`) |
| E7 | `tools/robust_stop/manifest.json:15` | `generated_by.offsets_file_sha256` `f1bc3e…` → `f2284e92de994749bf78054e1dabc19b6f957ad0f438df18430a68f723f2f652`. | Item 3 | No (see T-3) |
| E8 | `tools/tests/test_wir_transposed_pc.py:6` | "the 12 transposed" → "13". | Item 2 | No (docstring) |

Not edited, as the brief requires: `tools/joint_estimator/wir_alignment_probe.json`.

### T points

- **T-1 (E6 values, as the brief says, does not change what is decided).** The three triples equal
  `records/cc/reports/run4_wir/T_coverage.json` `by_preset` (3, 0.923, 78 in each preset). The `source` sentence
  claims more than the brief asks: it adds "_piece_transposition over load_wir_regions at the When in Rome alignment
  repair's placement (OI-390), before this offset was applied". `T_coverage.py` and the JSON confirm this:
  `_piece_transposition(load_analysis(...)[1], load_wir_regions(..., score_root=...))` at state W, with
  `"offset_applied_by_loader": 0`. The values are copied, not regenerated. #17f is met through the named generated
  artifact, which is what the brief asks.
- **T-2 (E5, as the brief says).** The count is made to read 13 by adding a sentence, not by changing "All 12
  re-verified". This keeps what was verified in 2026-07 as it was verified. That is what the brief and run 4's §8
  note ask.
- **T-3 (E7, correct value, does not change what is decided).** I checked the hashes against the git blobs.
  - At T, the offsets blob holds 0 CR bytes, and its raw and LF sha256 are both `f2284e92…`, the recorded value.
  - The value it replaces, `f1bc3e…`, is the sha256 of W's 12-edition offsets blob with LF→CRLF. The old record was
    a CRLF working-tree hash, as reviewer 2's point 8 described.
  - The re-baseline commit `80662992f9` re-derives `f2284e92…` with `robust_stop_restamp.py`, as the brief predicted.
  - `git grep offsets_file_sha256` at T finds no reader outside `robust_stop_restamp.py`, the manifests and M's test.
    So `robust_stop_diff.py` cannot be affected by the value. I did not re-run its no-flag check: rule 3 limits my
    Python to tests and my own scripts.
- **T-4 (transient wording, not a T defect).** Between T and the re-baseline commit, two things in the manifest are
  out of step with T's commit:
  - its `instrument_note` still says the offsets file is "byte-identical to the OI-132/OI-144 reference";
  - it carries no `hash_note` for the new LF convention.

  The brief forbids any other manifest change in T ("nothing else in the manifest changes"). The re-stamp writes both
  in `80662992f9`. Recorded so that no one counts it against T.
- **T-5 (tests).**
  - T's test `test_wir_transposition_bwv226_2.py` is a real check. Run at W without T's offsets it gives 3 failures
    (`0 != 3`, `7 != 10`, `2 != 5`).
  - At T, `test_wir_*.py` gives `Ran 49 tests … OK` with no skips, and M's `test_robust_stop_restamp_hashes.py` gives
    `Ran 7 … OK`.
  - T adds no test of E6 or E7, and the brief asks for none. M's test reads no committed data by design. So nothing
    pins the manifest's hash to the offsets file between re-stamps. This does not change what is decided.

## Summary of the points

| Point | Line | Changes what is decided? |
|---|---|---|
| W-1 verdict test real (both mutants fail) | `wir_placement_check.py:909`, `:1206` | No |
| W-2 summary wording + test | `:1281–1282` | No |
| W-3 LF hashes + test; blobs are LF | `:543–558`, `:1239–1240` | No |
| W-4 Markdown inputs sentence not named | `:1504–1506` | No |
| W-5 #6: second CRLF→LF canonicalization beside `canonicalize_lf` / `sha256_lf` | `:550` vs `gen_embedded_tables.py:104`, `robust_stop_restamp.py:39–61` | No (same bytes, same hashes). A principle violation for an open-items row. |
| W-6 `decide_check3` refactor behavior-neutral | `:890–914` | No |
| T-1 new-placement figures equal `T_coverage.json`; source sentence accurate | offsets `:186–202` | No |
| T-2 "13 verified in all." keeps 2026-07 text | offsets `:9` | No |
| T-3 manifest hash = LF blob hash; old value was CRLF; re-stamp re-derives it | `manifest.json:15` | No |
| T-4 manifest `instrument_note` and missing `hash_note` until the re-baseline | `manifest.json` | No |
| T-5 T's test real; no test of E6/E7 (none asked) | test file | No |
