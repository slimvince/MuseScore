# Log of the sitting whose handoff entry is 1529 — 2026-12-06

## The user's words

- 21:11 (Stockholm): "Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_twenty_eight.md:
  do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first." followed by
  the allowed-tools paragraph of entry 1528 §4.
- 21:17: "continue". 21:17: "yes". 21:19: "ratified". 21:20: "yes". 21:21: "yes".

## Files staged

From `C:\s\MS`: entries 1525 and 1528 and 1528's log; the standing file; `STATUS.md`, `DECISIONS.md`,
`tools/audit/nongating_apparatus_rows.json`; the axis file (after each landing, to prove it); surface 2 and its ruling
record; the outer-lines and catalog-key ruling records; `FRAMEWORK.md`; the L3 specification;
`cowork_progression_schema_design.md`; `cowork_progression_schema_dictionary.md`; `reading_pass/axis_slice_reading_progress.md`;
row 18's PDF (`docs/research_papers/mto.21.27.4.carterenyi-rabinovitch.pdf`); surface 3 and this sitting's ruling record
(to prove them). Directory listings: the handoff folder, the rulings folder.

## Shell use

Container only, on staged copies: read-only searches (`grep`, `sed -n`); `pdftotext` on row 18's staged paper; `python3 -I`
editing copies of the axis file, the ruling record and the standing file in the container, each edit asserting its old
text occurs once; `diff`, `sha256sum`. Nothing in the device shell. Every write to the device by the commit tool, each
proved by staging back and comparing SHA-256.
