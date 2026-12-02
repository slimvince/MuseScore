# Log of Cowork handoff entry 1388 — 2026-12-01

Kept beside `cowork_handoff_entry_one_thousand_three_hundred_eighty_eight.md` under §1 item 2 of the standing file; not
read by default.

## The user's words to this sitting

> Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_eighty_seven.md: do the first step of its §3 and continue as it says. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, a read-only python3 -I reading staged copies, and pdftotext and page rendering on staged papers; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.

(The message was sent 2026-12-01, 17:48 Stockholm.)

## Device acts

- The device-info call: no connected folders. `C:\s` listed (names only) to confirm `MS` exists; folder access to
  `C:\s\MS` requested once and granted.
- Listings: `C:\s\MS` and `C:\s\MS\tools\audit` (the three compares); `C:\s\MS\reading_pass` (recursive);
  `C:\s\MS\records\cowork\handoff` (searched in the container for the entry and log names only).
- Staged: entry 1387; the standing file (alone); the row 5 partial extract; `docs/research_papers/2012-015.pdf`;
  `reading_pass/axis_slice_reading_progress.md`; and each written file again to prove its landing.
- Committed, each guarded by the modification time from staging: the extract (once, proved identical); the progress file
  (twice: the first wrote the earlier copy; the second, guarded by the new modification time, proved identical); the
  standing file (once, proved identical); this entry and this log.
- Nothing in the device shell.

## Container shell use

- `pdfinfo`, `pdftotext` (per page, pp. 50–82, for word counts, entry locations and quotation checks) and `pdftoppm`
  (pp. 50–60 at 110 dpi; one crop of p. 58 at 300 dpi, rendered twice to find the formula) on a `cp` of the staged
  paper.
- `grep`, `wc`, `diff`, `cmp` on staged copies and container copies.
- Two `python3 -I` scripts: one read-only (quotation check against the text layer); **one writing**, applying nine
  text replacements to the container's copy of the extract (declared in the entry, §2 item 8).
