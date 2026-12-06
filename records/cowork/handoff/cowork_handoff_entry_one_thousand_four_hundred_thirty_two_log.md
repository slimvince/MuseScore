# Log of the sitting whose handoff entry is 1432 — 2026-12-02

## The user's words

The opening message (23:42 Stockholm): entry 1431 §4 item 3's opening line, exactly as written there, followed by
Claude Code's closing message of the regeneration run, pasted. Its points, as given: the landing, the regeneration
and the report committed and pushed (`a6826368d5`, `aece897ab3`, `3a57bf4cfd`); the end-state guard run at 83 run, 69
passing, 14 failing against 83 / 70 / 13 expected, the difference being `tools/audit/gen_period_stratum_split.py
--check`, passing at the start commit and now giving 1; `period_stratum_split.json` left untouched and its cause not
looked into; `tools/audit/guard_state.json` restored to its committed blob `9b9102f8…`; and the note that the
instruction's sentence *"as the report says"* does not fit, since act 5 ran after the report was committed.

## Files staged

Entry 1431; the standing file; the regeneration instruction; the run's report; the three git reference files; the
commit and tree objects of `5c5ec2588c` to `3a57bf4cfd` down to each changed path; the old and new blobs of the six
artifacts; the eight landed files, the six artifacts, `guard_state.json` and `period_stratum_split.json` on disk;
`gen_period_stratum_split.py`; `STATUS.md`, `DECISIONS.md` and `nongating_apparatus_rows.json` for the session-start
compare; `gitobj.py` and `blobout.py`.

## Shell use, declared

Container only, on staged copies: `gitobj.py` and `blobout.py` with `python3 -I`; read-only `python3 -I` scripts in
the container comparing trees, blob hashes and the JSON values of the two blobs; `grep` and `sha256sum`; a
`python3 -I` editing a container copy of the standing file. Nothing in the device shell.

## The user's words after the entry was landed (23:50)

*"No, first:"*, then three rulings, verbatim in the standing file §2 items 22 to 24 (the ledger first, in the same
sitting; an applier run regenerates and commits what its own application makes stale, the lighter applier-run
instruction to say so before its next use; Claude Code used rarely, research-derived specification edits gathered
and landed together every so often). They change procedure only. He asked that they be recorded in the standing file
and followed, which lifts this sitting's read-only state for the ledger.
