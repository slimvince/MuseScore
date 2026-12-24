# Piece R, run 10: the commands for act 5

All paths under `<scratchpad>` = `C:/Users/vince/AppData/Local/Temp/claude/s/712743335681/scratchpad`. Put the project's
Python first and set `PYTHONDONTWRITEBYTECODE=1`.

## Run the ten flags with one program
```
python <scratchpad>/R/R_flag_dumps.py --exe <batch_analyze.exe> --out-dir <new folder> --processes <n>
```
- 200 processes (10 flags, 20 chorales), preset Baroque, one output per flag and score, exit 0 when all are good.
- One flag only (attribution builds): add `--flags dump-fullspine` (comma-separated list, names without `--`).
- Optional: `--quota-file <scratchpad>/load/quota.json --quota-key R` keeps to a load quota.
- The program must have its DLLs beside it. The launch goes through Git Bash with `run_bach_preset.py`'s helpers,
  read from `C:/s/MS/tools` (`--repo-root` to change it).

## Compare two folders
```
python <scratchpad>/R/R_compare_flags.py <folder A> <folder B> --report <file.md>
```
Exit 0 identical, 1 different, 2 an output or record missing or unreadable. `--flags` as above. Put the old program's
folder first (A): the two intended patterns are recognized only as additions in B.

## Act 5 in order
1. Control, start commit's build in `C:/b10/old`: run it, compare with `<scratchpad>/R/start1`. A flag that differs is
   not established.
2. Old state `bb9bb1dae7` rebuilt: run it, compare as A with `<scratchpad>/R/start1` as B.
3. Expected result of step 2: `--diagnose-measures` differs on 9 chorales and `--dump-key-candidates` on 6, every one
   marked "all of the pattern"; the other eight flags identical. To confirm the attribution, build `28b050e76d` and
   its parent `bc2f85900b` and run `--flags diagnose-measures,dump-key-candidates` on both.
4. Any other difference: `R_commit_list.md` lists, per flag, which commits to build first.

## The flags, their arguments and the fields removed
Lines are of `tools/batch_analyze.cpp` at the start commit / at the old state.

| Flag | Argument | Removed (value blanked, name kept) |
|---|---|---|
| `--dump-fullspine` | - | `wallTimeLegacyMs` (3859 / 3474), `wallTimeDecodeMs` (3860 / 3475) |
| `--decode-keymode` | - | none |
| `--decode-chords` | - | none |
| `--reachback-ab` | - | `offMs`, `onMs` (2961 / 2685), `offMsTotal` (2967 / 2691), `onMsTotal` (2968 / 2692) |
| `--diagnose-measures` | every number from 0 to the measure count | none |
| `--dump-key-candidates` | every quarter tick from 0 to the score's end | none |
| `--dump-region-keymargin` | - | none |
| `--dump-vl` | - | none |
| `--dump-fanout` | - | none |
| `--dump-joint-probe` | - | none |

Everything else is compared byte for byte after CRLF to LF. No dump writes a path. The arguments come from the MusicXML,
so they are the same for every program.
