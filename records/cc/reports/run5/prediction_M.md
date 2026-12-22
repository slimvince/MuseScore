# Piece M — prediction (written before any change, #17b)

Target: `tools/robust_stop_restamp.py` (re-stamp of the robust-stop manifest), plus one new test file.

## What changes in the re-stamp's output

1. `generated_by.offsets_file_sha256` is derived on every run from
   `tools/robust_stop/corpus_transposition_offsets.json`: sha256 of the file's bytes with CRLF replaced by LF.
   - At the landing (38ffc3b577), the derived value equals the carried value
     `f1bc3e3765fe266735d6808e32202ccbc54915dd500a21800feaccf751dce10d` **if** that value was taken over the LF
     (git-stored) content. I put this at about 60 %: the record does not say how it was taken. If it differs, the
     working-tree file being CRLF (core.autocrlf=true, `text=auto`) is the expected cause; then the raw-bytes sha256
     of the working-tree file should equal it instead. Either way, no figure in `presets` moves.
   - After T changes the offsets file, the derived value equals the value T writes into the manifest by hand-script
     (same derivation).
2. `generated_by.leave_out_list` (`tools/wir_placement_exclusions.json`) and `generated_by.leave_out_list_sha256`:
   absent at the landing (the file does not exist there); present once W lands.
3. `generated_by.hash_note`: one sentence saying both hashes are over CRLF→LF bytes (the git-stored content).
4. `generated_by.music21_version`: `9.9.1` in this environment (the installed package's version).
5. `generated_by.self_validation`: the same sentence with the count derived from the summary's `wir_covered`
   per preset: `326x3` on the start-state a8 output (`G0/a8_start`), `316x3` after W (the 10 left out, OI-405).
6. Each preset's `coverage` gains `wir_score_sha256`, `wir_left_out`, `wir_left_out_stems` only when the candidate
   summary carries them: **none** on `G0/a8_start` (keys absent there), all three after W.

## What does not change

- `--dry-run` on `G0/a8_start` prints the `presets` JSON byte-identical to the pre-change script's dry-run output
  (no key added at the start state, since the summary has none of the three coverage keys).
- `--dry-run` writes nothing (no file under the reference folder or anywhere else changes).
- No other manifest field, no per-preset figure, no copying behavior changes.
- No existing test changes; the new test file passes; it reads no committed data file (fixtures built in a temp
  folder; git is asked only for `.gitattributes`-driven normalization of fixture bytes via `git hash-object --path`).
</content>
</invoke>
