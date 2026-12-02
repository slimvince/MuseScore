# Log of the Cowork sitting that wrote entry 1381 — 2026-12-01

*Kept beside `cowork_handoff_entry_one_thousand_three_hundred_eighty_one.md` under the standing file's §1 item 2; not
read by default.*

## The user's words to the sitting

> Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_eighty.md: do the first step of its §3 and continue as it says. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, a read-only python3 -I reading staged copies, and pdftotext and page rendering on staged papers; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.

No further words from the user during the sitting.

## Files staged

- `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_eighty.md`
- `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (and again after landing, to prove it)
- `reading_pass/axis_slice_reading_progress.md` (and again after landing, to prove it)
- `reading_pass/extracts/rodriguezlopez-volk-bountouridis-2014-multi-strategy-segmentation-of-melodies.md`
- `reading_pass/extracts/cenkerova-hartmann-toiviainen-2018-crossing-phrase-boundaries-in-music.md` (searched, not read
  whole)
- `docs/research_papers/entropy-27-00460.pdf`
- `FRAMEWORK.md` (searched; read at lines 321–323, 592–606 and 937–950)
- `cowork_axis_slice_derivation_2026_12_01.md` (searched for row 62 only)
- `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_eighty_log.md` (for the log's form)
- `reading_pass/extracts/guan-dong-liu-li-2025-improving-phrase-segmentation-in-symbolic-folk-music.md` (after landing,
  to prove it)

The three session-start values were compared at the directory listings of `C:\s\MS` and `C:\s\MS\tools\audit`, not
staged. `docs/research_papers/` and `reading_pass/` were listed.

## Shell use, declared

Container shell only, on staged copies: `grep`, `sed -n`, `awk`, `cut` and `wc` for read-only searches; `pdfinfo`,
`pdftotext` and `pdftoppm` on the staged paper; `cp` and `cmp` inside the container; the file tools on the container's
own copies in its outputs folder; a read-only `python3 -I` script checking quotations against the text layer, one
computing F1 from printed precision and recall, and one cropping the two table images. Nothing in the device shell.
`gitobj.py` and `blobout.py` were not run. Writes to the device only through the commit tool.
