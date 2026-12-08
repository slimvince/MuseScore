# Edit list — the working method's stage 1, repair part 2a: retire the two session-start measurements; the boot pack's member (2) reads `docs/rules`

Applied by `tools/audit/stretch_verify/apply_edit_list.py` under act 3 of
`records/cc/instructions/cc_instruction_working_method_stage1_repair_part2a_2026_12_08.md`. Written 2026-12-08 by the
Cowork sitting started on `records/cowork/progress.md` ("Next", item 1). Each current text was found exactly once in
its file as it stands at the current commit `e3914ee356`, and the list was applied by the same applier to container
copies, giving the blobs the dispatch states. **Algorithm: none.**

### Edit 1 — the session-start read size becomes a point-in-time record

**File:** `tools/audit/gen_guard_classification.py`

````
    "tools/audit/gen_session_start_read_size.py": (
        LIVE, "gen_session_start_read_size.py, THE STOPS of its module docstring; "
              "`rule_a_pointer()`, which parses the pointer out of rule (a)'s own clause; "
              "`key_span_characters()`, which resolves that pointer inside the artifact it names",
        "LIVE. Its subject is the tree AS IT STANDS: every character count is re-measured on every "
        "run, and the pointer rule (a) sends a session to is PARSED FROM THE CLAUSE rather than "
        "listed, so a narrowing or a widening of that clause moves the measurement without the "
        "tool being edited, and a pointer that has stopped resolving in the artifact it names "
        "STOPS the run. It goes red when a governing surface changes — that is the invariant "
        "working, not noise: the session-start read moved and the record does not yet say so, and "
        "the remedy is the same regeneration the other CLAUDE.md-derived checks take. The one "
        "reading it does NOT re-measure is the recorded earlier one, which is read at an explicit "
        "git OBJECT and is therefore stable forever — the epoch pattern (D-646). ★ WHAT IT DOES "
        "NOT ASSERT: that the membership is complete, it being AUTHORED with each member's own "
        "clause cited; or that the read is small enough, which is [[OI-370]]'s subject."),
````

````
    "tools/audit/gen_session_start_read_size.py": (
        POINT, "records/cowork/rulings/cowork_rulings_2026_12_08_session_start_tools_sitting.md, Ruling 1; "
               "`measure()`, which reads rule (a) first and STOPS if it is absent",
        "★ CLASSIFIED 2026-12-08, ON THE USER'S RULING (his answer \"1\", 18:47). Its subject is three "
        "clauses of `CLAUDE.md` — rule (a), the \"Always read these two files\" list and the six-span "
        "membership block — and the core `CLAUDE.md` of 2026-12-08 carries none of them; they stand in "
        "`docs/rules/`, which the core makes conditional reads. After that swap the tool STOPS at rule (a): "
        "the subject is removed, not moved. Its last artifact stays on disk as committed (#12); git keeps "
        "the former LIVE verdict and its reason."),
````

### Edit 2 — the defense share becomes a point-in-time record

**File:** `tools/audit/gen_guard_classification.py`

````
    "tools/audit/gen_defense_share.py": (
        LIVE, "gen_defense_share.py, WHERE THE SPANS COME FROM and THE STOPS of its module "
              "docstring; `build()`, which re-measures every character on every run; "
              "`clauses_in()`, which re-matches every marker against the file as it stands",
        "LIVE. Its subject is the tree AS IT STANDS. Nothing about the spans is listed here: they "
        "are IMPORTED from `gen_session_start_read_size.py`, which parses them out of `CLAUDE.md`'s "
        "own membership block, so an amendment of that membership moves this measurement without "
        "the tool being edited — the same property that keeps its sibling on this side of the "
        "ruling. Every match, every extent and every count is re-derived on every run, and its "
        "STOPs are demands about the tree rather than a dated reading: other than six session-start "
        "spans, a marker row matching nothing, a clause outside its span, two clauses overlapping, "
        "a span's clause characters exceeding the span, a re-derived total disagreeing with the "
        "reader's, and the known unemphasised miss no longer locatable exactly once. It goes red "
        "when the six spans change, which is the invariant working rather than noise: the defense "
        "share moved and the record does not yet say so. ★ WHAT IT DOES NOT ASSERT: that the "
        "marker table is COMPLETE — its reach is UNMEASURED, which is why the artifact publishes a "
        "LOWER BOUND and declares that of itself (D-673); that any marked clause is MOVABLE, which "
        "is the 2026-09-08 satellite ruling's question and not this tool's; or that any unmarked "
        "passage is not a defense."),
````

````
    "tools/audit/gen_defense_share.py": (
        POINT, "records/cowork/rulings/cowork_rulings_2026_12_08_session_start_tools_sitting.md, Ruling 1; "
               "`build()`, which takes its six spans from `gen_session_start_read_size.py`",
        "★ CLASSIFIED 2026-12-08, ON THE USER'S RULING (his answer \"1\", 18:47), with the tool its spans "
        "come from. It measures marked defense inside the six session-start spans of `CLAUDE.md`, which the "
        "core `CLAUDE.md` of 2026-12-08 no longer defines; after that swap it fails through "
        "`gen_session_start_read_size.py`. Its last artifact stays on disk as committed (#12); git keeps the "
        "former LIVE verdict and its reason."),
````

### Edit 3 — the two tools join HISTORICAL

**File:** `tools/audit/gen_guard_state.py`

````
    "tools/audit/gen_per_session_reading.py":
        "HISTORICAL RECORD: a measurement only, by its own description; its populations include every handoff "
        "entry, so it measured the clock. The artifact stays on disk as committed (#12).",
}
````

````
    "tools/audit/gen_per_session_reading.py":
        "HISTORICAL RECORD: a measurement only, by its own description; its populations include every handoff "
        "entry, so it measured the clock. The artifact stays on disk as committed (#12).",
    # ── THE TWO SESSION-START MEASUREMENTS ─────────────────────────────────────────────────────
    # RECLASSIFIED on the user's Ruling 1 of
    # `records/cowork/rulings/cowork_rulings_2026_12_08_session_start_tools_sitting.md` (his answer "1").
    "tools/audit/gen_session_start_read_size.py":
        "HISTORICAL RECORD: what an ordinary session read at session start, derived from rule (a), the "
        "\"Always read these two files\" list and the six-span membership block of `CLAUDE.md`. The core "
        "`CLAUDE.md` of 2026-12-08 carries none of the three, so the subject is removed. The artifact stays "
        "on disk as committed (#12).",
    "tools/audit/gen_defense_share.py":
        "HISTORICAL RECORD: the share of marked defense inside the six session-start spans of `CLAUDE.md`, "
        "whose spans it took from `gen_session_start_read_size.py`; retired with that tool, its subject "
        "removed in the same way. The artifact stays on disk as committed (#12).",
}
````

### Edit 4 — member (2) reads its spans in docs/rules

**File:** `tools/audit/gen_derivation_boot_pack.py`

````
        "number": 2,
        "filename": "02_the_guiding_principles_and_the_conventions.md",
        "title": "The guiding principles and the conventions",
        "source": "CLAUDE.md",
        "rendered_from": "the file itself, quoted — TWO spans only",
        "spans": [
            {"kind": "heading-to-paragraph",
             "start": "## Guiding principles",
             "end": "**Delegation pointer"},
            {"kind": "heading-to-eof",
             "start": "## Conventions"},
        ],
````

````
        "number": 2,
        "filename": "02_the_guiding_principles_and_the_conventions.md",
        "title": "The guiding principles and the conventions",
        # ★ 2026-12-08: the two ruled spans of `CLAUDE.md` moved, unchanged, to `docs/rules/` (Ruling 1 of
        # `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`), and the
        # core `CLAUDE.md` carries neither. Each span now names its own file. The second ruled span ran
        # from "## Conventions" to the end of `CLAUDE.md`, which closed with the self-check section; that
        # section is now its own file, so the span is taken in two parts. Joined, the three render the
        # same text the two did (checked by the writer of the stage-1 repair, part 2a).
        "source": "docs/rules/guiding_principles.md + docs/rules/conventions.md + docs/rules/self_check.md",
        "rendered_from": "the files themselves, quoted — the two ruled spans, as they stand in docs/rules/",
        "spans": [
            {"kind": "heading-to-paragraph",
             "file": "docs/rules/guiding_principles.md",
             "start": "## Guiding principles",
             "end": "**Delegation pointer"},
            {"kind": "heading-to-eof",
             "file": "docs/rules/conventions.md",
             "start": "## Conventions"},
            {"kind": "heading-to-eof",
             "file": "docs/rules/self_check.md",
             "start": "## The self-check after every coding exercise"},
        ],
````

### Edit 5 — a span may name its own file

**File:** `tools/audit/gen_derivation_boot_pack.py`

````
            for spec in m["spans"]:
                body, srec = span_lines(m["source"], spec)
                spans.append(srec)
````

````
            for spec in m["spans"]:
                # A span may name its own file (member (2), since 2026-12-08); otherwise the member's.
                body, srec = span_lines(spec.get("file", m["source"]), spec)
                if "file" in spec:
                    srec = {"file": spec["file"], **srec}
                spans.append(srec)
````
