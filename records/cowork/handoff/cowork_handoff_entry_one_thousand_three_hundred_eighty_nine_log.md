# Log of Cowork handoff entry 1389 — 2026-12-01

Kept beside `cowork_handoff_entry_one_thousand_three_hundred_eighty_nine.md` under §1 item 2 of the standing file; not
read by default.

## The user's words to this sitting

> Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_eighty_eight.md: do the first step of its §3 and continue as it says. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, a read-only python3 -I reading staged copies, and pdftotext and page rendering on staged papers; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.

(The message was sent 2026-12-01, 17:58 Stockholm.)

## Device acts

- The device-info call: no connected folders. Folder access to `C:\s\MS` requested once and granted.
- Listings: `C:\s\MS` and `C:\s\MS\tools\audit` (the three compares); `C:\s\MS\records\cowork\handoff` (searched in the
  container for the entry and log names only).
- Staged: entry 1388; the standing file (alone); the row 5 partial extract; `docs/research_papers/2012-015.pdf`;
  `reading_pass/axis_slice_reading_progress.md`; entry 1388's log (for the log's form); and each written file again to
  prove its landing.
- Committed, each guarded by the modification time from staging: the extract, the progress file and the standing file
  (each once, each proved identical); this entry and this log.
- Nothing in the device shell.

## Container shell use

- `pdfinfo`, `pdftotext` (per page, pp. 61–82, for word counts; pp. 61–74 whole, for entry locations and quotation
  checks) and `pdftoppm` (pp. 61–74 at 100 dpi and again at 140 dpi) on the staged paper, writing in the container.
- `grep`, `wc`, `diff`, `cmp`, `cp` on staged copies and container copies.
- Read-only `python3 -I` runs: quotation checks against the text layer, and reading the handoff folder's listing (a
  tool-result file in the container). No writing script.
