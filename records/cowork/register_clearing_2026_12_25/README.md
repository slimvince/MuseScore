# Clearing the open-items register, 2026-12-25

The user, 2026-12-25, 11:38: "When you feel it is safe to clear the register without loss of useful knowledge - do so".

- `clear_register.py`: makes the change; its first lines say how. Part 1 now, part 2 only after the old analysis is deleted AND the user has settled what that deletion would lose. It stops before writing when an item has changed since the review, when an open item has no mark in `plan.json`, or when `records/cowork/fix_plan/fix_plan_2026_12_25.md` is not in the repository.
- `plan.json`: marks, reasons, saved facts and new items.
- `where_each_fact_lives.csv`: one line per fact of the 259 finished and obsolete items, all read in full: where it lives, or where it was saved.
- `fresh_reader.csv`: a second reader's 102 checks (40 items drawn with seed 20261225, every item in doubt, every item closed that day). No loss; 2 wrong texts and 6 smaller points, all corrected here. Its numbers OI-455 to OI-485 are those of the trial copy; if other items land first, `numbers_given.json` holds the real ones.
- `prove.py <repo> <commit before>`: shows that every old row and detail file is still there word for word.
- `numbers_given.json`: written by part 1; part 2 needs it.
- `gen_known_bugs.py`: becomes `tools/audit/gen_known_bugs.py`.

A new open item that arrives before landing needs a mark in `plan.json` ("marks"), for example "[TO DO, step 4]"; the marks are explained in `gen_known_bugs.py`.

After each part run: index_status_lint --check, register_lint, open_items_split_check, gen_nongating_apparatus_rows --check, gen_governing_surface_split --check --pair OPEN_ITEMS.md, size_cap_check, gen_known_bugs --check, gen_discard_records --check.
