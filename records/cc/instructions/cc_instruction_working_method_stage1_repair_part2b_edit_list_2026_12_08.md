# Edit list — the working method's stage 1, repair part 2b: the delegation bar, the reading re-pack and the prune check read `CLAUDE.md`'s ruled text in `docs/rules`

Applied by `tools/audit/stretch_verify/apply_edit_list.py` under act 3 of
`records/cc/instructions/cc_instruction_working_method_stage1_repair_part2b_2026_12_08.md`. Written 2026-12-08 by the
Cowork sitting started on `records/cowork/progress.md` ("Next", items 1 and 2). Each current text was found exactly
once in its file as it stands at the commit `09214b695a`, and the list was applied by the same applier to container
copies, giving the blobs the dispatch states. **Algorithm: none.**

### Edit 1 — one home for the set of `docs/rules` files

**File:** `tools/audit/claude_md_rule_triage.py`

````
    return document == "CLAUDE.md" or document.startswith("docs/rules/")
````

````
    return document == "CLAUDE.md" or document.startswith("docs/rules/")


def governing_rules_files() -> list[str]:
    """The `docs/rules/` files, sorted, as they stand in the tree: the files that `CLAUDE.md`'s
    ruled text was moved to, unchanged, on 2026-12-08 (the same ruling as above). The one place a
    tool takes this file set from (#6): `decisions/gen_phase1p_delegation_bar.py` reads its
    user-ratified surfaces through it, and `prune_at_amendment_lint.py` its enrolled scope. Added
    in the stage-1 repair, part 2b."""
    folder = os.path.join(ROOT, "docs", "rules")
    return sorted(f"docs/rules/{name}" for name in os.listdir(folder) if name.endswith(".md"))
````

### Edit 2 — the delegation bar reads `CLAUDE.md`'s ruled text in `docs/rules`

**File:** `tools/audit/decisions/gen_phase1p_delegation_bar.py`

````
# The three surfaces whose USER ratification is not in question — the same three phases 1l
# and 1m searched, and the only places a delegation can come from under the criterion.
RATIFIED_SURFACES = ["ARCHITECTURE.md", "CLAUDE.md", "cowork_engage_arc_plan.md"]
````

````
# The three surfaces whose USER ratification is not in question — the same three phases 1l
# and 1m searched, and the only places a delegation can come from under the criterion.
# Since 2026-12-08 (the stage-1 repair, part 2b) the `CLAUDE.md` surface is read in the
# `docs/rules/` files its ruled text was moved to unchanged (Ruling 1 of
# `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`). The
# file set comes from `claude_md_rule_triage.governing_rules_files()`, its one home (#6).
import claude_md_rule_triage as rule_files       # noqa: E402  (path set above)

RATIFIED_SURFACES = ["ARCHITECTURE.md", *rule_files.governing_rules_files(),
                     "cowork_engage_arc_plan.md"]
````

### Edit 3 — the scoring-model delegation is located in `docs/rules`

**File:** `tools/audit/decisions/gen_phase1p_delegation_bar.py`

````
        CLAUSE, "CLAUDE.md",
        "Read `docs/scoring_model.md` at the start of any session",
````

````
        CLAUSE, "docs/rules/scoring_model_rules.md",
        "Read `docs/scoring_model.md` at the start of any session",
````

### Edit 4 — the order-of-work delegation is located in `docs/rules`

**File:** `tools/audit/decisions/gen_phase1p_delegation_bar.py`

````
        CLAUSE, "CLAUDE.md",
        "The ratified contract for the ORDER OF WORK from here to the precision phase",
````

````
        CLAUSE, "docs/rules/guiding_principles.md",
        "The ratified contract for the ORDER OF WORK from here to the precision phase",
````

### Edit 5 — the reading re-pack counts namings in the same surfaces as the delegation bar

**File:** `tools/audit/decisions/gen_reads5_repack.py`

````
import gen_phase1m_measurements as p1m           # noqa: E402
````

````
import gen_phase1m_measurements as p1m           # noqa: E402
import gen_phase1p_delegation_bar as bar         # noqa: E402  the user-ratified surfaces (#6)
````

### Edit 6 — the naming count reads those surfaces

**File:** `tools/audit/decisions/gen_reads5_repack.py`

````
        for s in p1m.RATIFIED_SURFACES:
````

````
        for s in bar.RATIFIED_SURFACES:
````

### Edit 7 — the artifact says where `CLAUDE.md`'s lines are now counted

**File:** `tools/audit/decisions/gen_reads5_repack.py`

````
            "`cowork_engage_arc_plan.md` that name a document. The user wrote six delegations on "
````

````
            "`cowork_engage_arc_plan.md` that name a document; since 2026-12-08 the lines of "
            "`CLAUDE.md`'s ruled text are counted in the `docs/rules/` files it was moved to "
            "unchanged. The user wrote six delegations on "
````

### Edit 8 — the prune check's docstring states the `docs/rules` files

**File:** `tools/audit/prune_at_amendment_lint.py`

````
a finding for the user to rule on.  Widening the scope is the user's.
````

````
a finding for the user to rule on.  Widening the scope is the user's.

★ `CLAUDE.md`'S RULED TEXT NOW STANDS IN `docs/rules/` (the stage-1 repair, part 2b, 2026-12-08).
It was moved there unchanged by Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`, so those
files are scanned too, cut at `CLAUDE.md`'s own finer unit, and their breaches count in the
`CLAUDE.md` scope: the check follows the text the order named rather than widening the scope.
The file set comes from `claude_md_rule_triage.governing_rules_files()`, its one home (#6).
````

### Edit 9 — the prune check takes the file set

**File:** `tools/audit/prune_at_amendment_lint.py`

````
# The scope the user's order of 2026-09-07 names. A hit outside it is reported, never acted on.
ENROLLED_SCOPE = "CLAUDE.md"
````

````
# The scope the user's order of 2026-09-07 names. A hit outside it is reported, never acted on.
ENROLLED_SCOPE = "CLAUDE.md"

# The files that carry `CLAUDE.md`'s ruled text since 2026-12-08 (see the docstring).
import claude_md_rule_triage as rule_files               # noqa: E402  the docs/rules file set (#6)
RULE_FILES = tuple(rule_files.governing_rules_files())


def enrolled(scope: str) -> tuple[str, ...]:
    """The files whose breaches decide the exit code: the scope file and, for `CLAUDE.md`, the
    `docs/rules/` files that carry its ruled text."""
    return (scope, *RULE_FILES) if scope == "CLAUDE.md" else (scope,)
````

### Edit 10 — the `docs/rules` files are cut at `CLAUDE.md`'s unit

**File:** `tools/audit/prune_at_amendment_lint.py`

````
    mod = finer if name == "CLAUDE.md" else coarse
````

````
    mod = finer if name == "CLAUDE.md" or name in RULE_FILES else coarse
````

### Edit 11 — the `docs/rules` files are scanned, after `CLAUDE.md`

**File:** `tools/audit/prune_at_amendment_lint.py`

````
    per_file = {name: scan(name) for name in coarse.FILES}
````

````
    names = ("CLAUDE.md", *RULE_FILES, *(f for f in coarse.FILES if f != "CLAUDE.md"))
    per_file = {name: scan(name) for name in names}
    in_scope = enrolled(scope)
````

### Edit 12 — the verdict counts every file of the scope

**File:** `tools/audit/prune_at_amendment_lint.py`

````
            "scope": scope,
            "breaches_in_the_enrolled_scope": len(breaches[scope]),
            "passes": not breaches[scope],
````

````
            "scope": scope,
            "the_files_the_scope_covers": list(in_scope),
            "breaches_in_the_enrolled_scope": sum(len(breaches[n]) for n in in_scope),
            "passes": not any(breaches[n] for n in in_scope),
````

### Edit 13 — the other governing documents are those outside the scope

**File:** `tools/audit/prune_at_amendment_lint.py`

````
                {name: len(b) for name, b in breaches.items() if name != scope and b},
````

````
                {name: len(b) for name, b in breaches.items() if name not in in_scope and b},
````

### Edit 14 — every file of the scope is marked in the report

**File:** `tools/audit/prune_at_amendment_lint.py`

````
        mark = "  <= enrolled scope" if name == args.scope else ""
````

````
        mark = "  <= enrolled scope" if name in enrolled(args.scope) else ""
````
