# Edit list — the working method's stage 1, repair part 1: six checks pointed at `docs/rules`

Applied by `tools/audit/stretch_verify/apply_edit_list.py` under act 4 of
`records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md`, which states what each edit is
for and the result it must give. Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md`
("Next", item 2). Each current text was found exactly once in the file at the current commit `b1403bcadb`, and the
list was applied by the same applier to container copies of the six files, giving the blobs the dispatch states.
No edit builds on another. **Algorithm: none.**

### Edit 1 — tools/audit/claude_md_rule_triage.py

**File:** `tools/audit/claude_md_rule_triage.py`

````
    rules = [e for e in b["decisions"]
             if e["home"].split(":")[0].replace("\\", "/") == "CLAUDE.md"]
````

````
    rules = [e for e in b["decisions"]
             if is_governing_rules_home(e["home"].split(":")[0].replace("\\", "/"))]
````

### Edit 2 — tools/audit/claude_md_rule_triage.py

**File:** `tools/audit/claude_md_rule_triage.py`

````


def main() -> int:
````

````


def is_governing_rules_home(document: str) -> bool:
    """True for `CLAUDE.md` and for the `docs/rules/` files its sections moved to, unchanged, on
    2026-12-08 (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`).
    The rules this triage classifies are the same rules wherever they now stand, so the population
    follows them. `decisions/gen_retired_subject_moves.py` imports this predicate rather than
    restating it (#6)."""
    return document == "CLAUDE.md" or document.startswith("docs/rules/")


def main() -> int:
````

### Edit 3 — tools/audit/claude_md_rule_triage.py

**File:** `tools/audit/claude_md_rule_triage.py`

````
        "population_derivation": "Every register entry whose home is CLAUDE.md, taken from "
````

````
        "population_derivation": "Every register entry whose home is CLAUDE.md or one of the "
                                 "docs/rules/ files its sections moved to on 2026-12-08, taken from "
````

### Edit 4 — tools/audit/decisions/gen_retired_subject_moves.py

**File:** `tools/audit/decisions/gen_retired_subject_moves.py`

````
    claude_live = {e["id"] for e in live if home_document(e) == "CLAUDE.md"}
````

````
    claude_live = {e["id"] for e in live if triage.is_governing_rules_home(home_document(e))}
````

### Edit 5 — tools/audit/local_patches_check.py

**File:** `tools/audit/local_patches_check.py`

````
CLAUDE_MD = os.path.join(ROOT, "CLAUDE.md")
````

````
CLAUDE_MD = os.path.join(ROOT, "docs", "rules", "local_patches.md")
````

### Edit 6 — tools/audit/decisions/gen_true_half_reach.py

**File:** `tools/audit/decisions/gen_true_half_reach.py`

````
CLAUDE_MD = os.path.join(ROOT, "CLAUDE.md")
````

````
CLAUDE_MD = os.path.join(ROOT, "docs", "rules", "conventions.md")
````

### Edit 7 — tools/audit/gen_specification_document_set.py

**File:** `tools/audit/gen_specification_document_set.py`

````
CLAUDE = ROOT / "CLAUDE.md"
````

````
CLAUDE = ROOT / "docs" / "rules" / "decisions_register.md"
````

### Edit 8 — tools/audit/gen_specification_document_set.py

**File:** `tools/audit/gen_specification_document_set.py`

````
# ── AUTHORED — the clauses of `CLAUDE.md` that decide a grade, located there on every run ─────────
````

````
# ── AUTHORED — the clauses of `docs/rules/decisions_register.md` (formerly in `CLAUDE.md`) that decide a grade, located there on every run
````

### Edit 9 — tools/audit/gen_specification_document_set.py

**File:** `tools/audit/gen_specification_document_set.py`

````
    # ── DERIVED: the deciding clauses, located in CLAUDE.md on every run ─────────────────────────
    clauses = {}
    for name, anchor in DECIDING_CLAUSES.items():
        ln = locate(claude, anchor, f"CLAUDE.md deciding clause {name}")
        clauses[name] = {"citation": f"CLAUDE.md:{ln}", "text": claude[ln - 1].strip()}
````

````
    # ── DERIVED: the deciding clauses, located in docs/rules/decisions_register.md on every run ───
    clauses = {}
    for name, anchor in DECIDING_CLAUSES.items():
        ln = locate(claude, anchor, f"docs/rules/decisions_register.md deciding clause {name}")
        clauses[name] = {"citation": f"docs/rules/decisions_register.md:{ln}",
                         "text": claude[ln - 1].strip()}
````

### Edit 10 — tools/audit/gen_phase3_gate_partition.py

**File:** `tools/audit/gen_phase3_gate_partition.py`

````
RULE_SOURCE = {
    "file": "CLAUDE.md",
````

````
RULE_SOURCE = {
    "file": "docs/rules/conventions.md",
    # Re-aimed 2026-12-08: CLAUDE.md's Conventions section moved, unchanged, to docs/rules/conventions.md
    # (the working-method redesign, stage 1); the quote stands there at line 207 (in CLAUDE.md it stood at
    # line 1639, while this record still expected 1149).
````

### Edit 11 — tools/audit/gen_phase3_gate_partition.py

**File:** `tools/audit/gen_phase3_gate_partition.py`

````
    "expected_line": 1149,
````

````
    "expected_line": 207,
````

### Edit 12 — tools/audit/gen_phase3_gate_partition.py

**File:** `tools/audit/gen_phase3_gate_partition.py`

````
            "file": "CLAUDE.md",
            # re-aimed 2026-08-03
````

````
            "file": "docs/rules/conventions.md",
            # re-aimed 2026-12-08 to docs/rules/conventions.md line 212, where the Conventions section
            # moved unchanged (in CLAUDE.md the quote stood at line 1644, while this record still expected 1154);
            # re-aimed 2026-08-03
````

### Edit 13 — tools/audit/gen_phase3_gate_partition.py

**File:** `tools/audit/gen_phase3_gate_partition.py`

````
            "expected_line": 1154,
````

````
            "expected_line": 212,
````
