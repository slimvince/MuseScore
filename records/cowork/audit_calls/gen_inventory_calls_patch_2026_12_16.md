# The caller scan's patch to the inventory generator, 2026-12-16

> Written 2026-12-16 by the Cowork session started 09:08 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, for act 2 of `records/cc/instructions/cc_instruction_audit_calls_and_units_run_2026_12_16.md`.
> Two replacements to `tools/audit/gen_inventory.py` at blob `2bbbf6af4fdf552ac21a7435b672f952299cad39` (the start
> commit's), applied in this order, give blob `21a029c16fb1e36cb5832f3b5c6950d399a3a313` [checked: the writer's clone
> of the central repository at `65c6a95e60…`, Python 3.13]. They add the option `--calls` to `--layer specaudit`
> (the function `main_spec_calls` and its helpers, and one branch in `main`), and one usage line in the docstring.
> Nothing else in the file changes; the five July modes and `--layer specaudit` without `--calls` give the same
> folders and standard output before and after [checked: the same clone]. What the option does is written in the
> comment block the second replacement adds. **Algorithm: none**; a measurement tool of the audit.

Each replacement gives its current text and its new text, each between two lines `~~~`.

## Replacement 1 — the usage lines

Current text:

~~~
                                                         # + counts per tag and status (see main_specaudit)
~~~

New text:

~~~
                                                         # + counts per tag and status (see main_specaudit)
  python tools/audit/gen_inventory.py --layer specaudit --calls
                                                         # the caller scan over the whole of src/ (main_spec_calls):
                                                         # writes only calls_*.csv and calls_manifest.json
~~~

## Replacement 2 — the caller scan, and its branch in `main`

Current text:

~~~
    return 3 if mism else 0


def main():
    self_check = "--self-check" in sys.argv
    os.makedirs(OUT_DIR, exist_ok=True)
    if AUDIT_LAYER == "specaudit":
        return main_specaudit(self_check)
~~~

New text:

~~~
    return 3 if mism else 0


# ── --layer specaudit --calls: the caller scan (the rulings log, 2026-12-16, 09:05, question 3) ──
# Written 2026-12-16 for the code audit. It finds the functions under src/ outside src/composing/
# that NAME the module (a name, not a resolved call), over the whole of src/ as the ruling reads
# DT-26's "whole tree" (the scan's pattern over the whole tree, the two sets compared, every hit
# outside the first scope listed), not over population C alone. Code outside src/ is not scanned:
# tools/batch_analyze.cpp, which includes the module, is in population B. It writes only calls_*.csv and calls_manifest.json, and leaves every other artifact of
# --layer specaudit as it is. Mechanical, in three steps:
#   (1) the include closure. Every tracked file under src/ with an extension in SPEC_SEAM_EXTS is
#       read for its #include lines (<...> and "..."); each is resolved relative to the file, then
#       from src/, then by path suffix among those files (every match, if several). A file outside
#       the module REACHES it directly when one of its includes resolves into src/composing/, and
#       through a header when one resolves to a header outside the module that reaches it (to a
#       fixed point). Population C is compared with the direct set.
#   (2) the module's names: every function name of extract_functions and every declaration name of
#       extract_fields_and_decls in population A's .cpp and .h files outside src/composing/tests/,
#       and every class, struct, enum or using-alias name in its headers. A name is SPECIFIC when no
#       file under src/ outside the module that does not reach it has it as an identifier of its
#       blanked code, and no file under src/ outside the module defines or declares it (as a function
#       of extract_functions, a declaration of extract_fields_and_decls in a header, or a class,
#       struct or enum with a body); otherwise it is AMBIGUOUS (code outside the module uses or
#       defines it in a sense of its own). Data members and namespace-scope constants are not names
#       of the module here, so a unit that only reads a module type's fields through an object it
#       did not name is not a caller (a known limit).
#   (3) the hits. In each reaching file, every identifier of blanked code that is a module name,
#       and every `composing` followed by `::`, with the innermost function holding its line (or
#       <file-scope>). A unit (function or <file-scope>) with a specific or qualified hit is a
#       CALLER; one with ambiguous hits only is listed apart. Inside the module the same match gives
#       candidate call edges: in population A's .cpp and .h files outside its tests, every
#       identifier inside a function's lines that names a function defined there, with the number
#       of such definitions. A name, not a resolved call: for the settling step of the ruling of
#       2026-12-16, 09:05, question 1, which reads the code at each edge it uses.
SPEC_CALLS_INCLUDE = re.compile(r'^\s*#\s*include\s*[<"]([^>"]+)[>"]')
SPEC_CALLS_TYPE = re.compile(r"\b(?:class|struct|enum(?:\s+class)?|using)\s+([A-Za-z_]\w*)")
SPEC_CALLS_MODULE = SCOPE_DIR + "/"
SPEC_CALLS_TYPE_DEF = re.compile(r"\b(?:class|struct|enum(?:\s+class)?)\s+([A-Za-z_]\w*)\s*(?:final\s*)?(?::[^;{]*)?\{")


def spec_calls_units(funcs):
    """Innermost function (name, start, end) holding each line, as enclosing() decides it."""
    def unit(ln):
        best = None
        for f in funcs:
            if f["start_line"] <= ln <= f["end_line"]:
                if best is None or (f["end_line"] - f["start_line"]) < (best["end_line"] - best["start_line"]):
                    best = f
        return (best["name"], best["start_line"], best["end_line"]) if best else ("<file-scope>", "", "")
    return unit


def spec_calls_read(p):
    with open(os.path.join(REPO_ROOT, p), encoding="utf-8", errors="replace") as f:
        return f.read()


def main_spec_calls():
    src = sorted(l.replace("\\", "/").strip() for l in sh(["git", "ls-files", "src/"]).splitlines()
                 if l.strip() and os.path.splitext(l.strip())[1] in SPEC_SEAM_EXTS)
    srcset = set(src)
    by_suffix = {}
    for p in src:
        parts = p.split("/")
        for i in range(len(parts)):
            by_suffix.setdefault("/".join(parts[i:]), []).append(p)
    texts = {p: spec_calls_read(p) for p in src}
    includes = {}
    for p in src:
        rows = []
        for k, ln in enumerate(texts[p].split("\n")):
            m = SPEC_CALLS_INCLUDE.match(ln)
            if not m:
                continue
            s = m.group(1).replace("\\", "/")
            rel = os.path.normpath(os.path.join(os.path.dirname(p), s)).replace("\\", "/")
            if rel in srcset:
                targets = [rel]
            elif "src/" + s in srcset:
                targets = ["src/" + s]
            else:
                targets = sorted(by_suffix.get(s, []))
            rows.append((k + 1, s, targets))
        includes[p] = rows
    outside = [p for p in src if not p.startswith(SPEC_CALLS_MODULE)]
    via = {}
    for p in outside:
        for ln, s, targets in includes[p]:
            if any(t.startswith(SPEC_CALLS_MODULE) for t in targets):
                via[p] = ("direct", "%d: %s" % (ln, s))
                break
    changed = True
    while changed:
        changed = False
        for p in outside:
            if p in via:
                continue
            for ln, s, targets in includes[p]:
                if any(t in via and not t.endswith(".cpp") for t in targets):
                    via[p] = ("through-header", "%d: %s" % (ln, s))
                    changed = True
                    break
    reach = sorted(via)
    direct = {p for p in reach if via[p][0] == "direct"}
    pop_c = set(spec_list_seam_scope())
    # (2) the module's names
    a_code = [p for p in list_tracked() if not p.startswith(SPEC_TESTS_DIR) and os.path.splitext(p)[1] in (".cpp", ".h")]
    kinds, mod_funcs, a_blank = {}, {}, {}
    for p in a_code:
        orig = spec_calls_read(p)
        b = blank_code(orig)
        funcs = extract_functions(b)
        a_blank[p] = (b, funcs)
        for f in funcs:
            kinds.setdefault(f["name"], set()).add("function")
            mod_funcs[f["name"]] = mod_funcs.get(f["name"], 0) + 1
        for d in extract_fields_and_decls(b, orig.split("\n"), p)[1]:
            kinds.setdefault(d["name"], set()).add("function")
        if p.endswith(".h"):
            for m in SPEC_CALLS_TYPE.finditer(b):
                kinds.setdefault(m.group(1), set()).add("type")
    seen, defined_outside = set(), set()
    blanked = {}
    for p in outside:
        b = blank_code(texts[p])
        if p in via:
            blanked[p] = b
        else:
            seen.update(IDENT.findall(b))
        defined_outside.update(f["name"] for f in extract_functions(b))
        defined_outside.update(m.group(1) for m in SPEC_CALLS_TYPE_DEF.finditer(b))
        if os.path.splitext(p)[1] in (".h", ".hpp"):
            defined_outside.update(d["name"] for d in extract_fields_and_decls(b, texts[p].split("\n"), p[:-4] + ".h" if p.endswith(".hpp") else p)[1])
    specific = {n for n in kinds if n not in seen and n not in defined_outside}
    write_csv(os.path.join(OUT_DIR, "calls_names.csv"),
              [{"name": n, "kinds": ";".join(sorted(kinds[n])), "class": "specific" if n in specific else "ambiguous"}
               for n in sorted(kinds)], ["name", "kinds", "class"])
    # (3) the hits outside the module
    hits, units, files = [], {}, []
    for p in reach:
        b = blanked[p]
        orig_lines = texts[p].split("\n")
        funcs = extract_functions(b)
        unit = spec_calls_units(funcs)
        per = {"specific": 0, "qualified": 0, "ambiguous": 0}
        for k, ln in enumerate(b.split("\n")):
            for m in IDENT.finditer(ln):
                n = m.group(0)
                if n == "composing" and ln[m.end():].lstrip().startswith("::"):
                    cl = "qualified"
                elif n in kinds:
                    cl = "specific" if n in specific else "ambiguous"
                else:
                    continue
                u = unit(k + 1)
                hits.append({"file": p, "line": k + 1, "name": n, "class": cl, "func": u[0], "func_start": u[1]})
                rec = units.setdefault((p,) + u, {"specific": 0, "qualified": 0, "ambiguous": 0})
                rec[cl] += 1
                per[cl] += 1
        lits = extract_literals(b, orig_lines, funcs)
        brs = extract_branches(b, orig_lines, funcs)
        for key in [k for k in units if k[0] == p]:
            units[key]["branches"] = sum(1 for r in brs if unit(r["line"]) == key[1:])
            units[key]["literals"] = sum(1 for r in lits if unit(r["line"]) == key[1:])
        n_caller = sum(1 for k, v in units.items() if k[0] == p and v["specific"] + v["qualified"] > 0)
        n_amb = sum(1 for k, v in units.items() if k[0] == p and v["specific"] + v["qualified"] == 0)
        files.append({"file": p, "reach": via[p][0], "via": via[p][1], "in_population_C": "yes" if p in pop_c else "no",
                      "caller_units": n_caller, "ambiguous_only_units": n_amb, **per})
    for p in sorted(pop_c - set(reach)):
        files.append({"file": p, "reach": "none", "via": "", "in_population_C": "yes", "caller_units": 0,
                      "ambiguous_only_units": 0, "specific": 0, "qualified": 0, "ambiguous": 0})
    write_csv(os.path.join(OUT_DIR, "calls_files.csv"), files,
              ["file", "reach", "via", "in_population_C", "caller_units", "ambiguous_only_units",
               "specific", "qualified", "ambiguous"])
    write_csv(os.path.join(OUT_DIR, "calls_hits.csv"), hits, ["file", "line", "name", "class", "func", "func_start"])
    callers = []
    for key in sorted(units, key=lambda k: (k[0], str(k[2]).zfill(6), k[1])):
        v = units[key]
        callers.append({"file": key[0], "func": key[1], "start_line": key[2], "end_line": key[3],
                        "unit": "caller" if v["specific"] + v["qualified"] > 0 else "ambiguous-only",
                        "specific": v["specific"], "qualified": v["qualified"], "ambiguous": v["ambiguous"],
                        "branches": v["branches"], "literals": v["literals"]})
    write_csv(os.path.join(OUT_DIR, "calls_callers.csv"), callers,
              ["file", "func", "start_line", "end_line", "unit", "specific", "qualified", "ambiguous", "branches", "literals"])
    # inside the module: candidate call edges
    edges = []
    for p in a_code:
        b, funcs = a_blank[p]
        unit = spec_calls_units(funcs)
        for k, ln in enumerate(b.split("\n")):
            for m in IDENT.finditer(ln):
                n = m.group(0)
                if n not in mod_funcs:
                    continue
                u = unit(k + 1)
                if u[0] == "<file-scope>" or (n == u[0] and k + 1 == u[1]):
                    continue
                edges.append({"file": p, "line": k + 1, "caller": u[0], "caller_start": u[1], "callee": n,
                              "callee_definitions": mod_funcs[n], "callee_class": "specific" if n in specific else "ambiguous"})
    write_csv(os.path.join(OUT_DIR, "calls_module_edges.csv"), edges,
              ["file", "line", "caller", "caller_start", "callee", "callee_definitions", "callee_class"])
    # the arithmetic identities, kept against a slip in the code (DT-26's comparison is the lists printed)
    caller_units = [c for c in callers if c["unit"] == "caller"]
    cfiles = {c["file"] for c in caller_units}
    through = set(reach) - direct
    checks = [
        ("reaching = direct + through-header", len(reach), len(direct) + len(through)),
        ("population C = (C and direct) + (C not direct)", len(pop_c), len(pop_c & direct) + len(pop_c - direct)),
        ("direct = (direct and C) + (direct not C)", len(direct), len(direct & pop_c) + len(direct - pop_c)),
        ("reaching files = files with a caller + files without", len(reach), len(cfiles) + len(set(reach) - cfiles)),
        ("files with a caller = in C + not in C", len(cfiles), len(cfiles & pop_c) + len(cfiles - pop_c)),
        ("hits = specific + qualified + ambiguous, summed by unit", len(hits),
         sum(c["specific"] + c["qualified"] + c["ambiguous"] for c in callers)),
        ("hits = specific + qualified + ambiguous, summed by file", len(hits),
         sum(f["specific"] + f["qualified"] + f["ambiguous"] for f in files)),
        ("names = specific + ambiguous", len(kinds), len(specific) + len(set(kinds) - specific)),
    ]
    mism = ["%s: %d against %d" % (t, a, b) for t, a, b in checks if a != b]
    manifest = {
        "instrument": "tools/audit/gen_inventory.py --layer specaudit --calls",
        "ruling": "the rulings log, 2026-12-16, 09:05, question 3 (A); DT-26's reconciliation",
        "head_commit": sh(["git", "rev-parse", "HEAD"]),
        "script_blob_sha": sh(["git", "hash-object", "tools/audit/gen_inventory.py"]),
        "src_files_read": len(src),
        "reaching": {"direct": len(direct), "through_header": len(through), "total": len(reach)},
        "population_C": {"files": len(pop_c), "direct": len(pop_c & direct), "not_direct": sorted(pop_c - direct)},
        "direct_not_in_C": sorted(direct - pop_c),
        "through_header": sorted(through),
        "names": {"total": len(kinds), "specific": len(specific)},
        "callers": {"files": len(cfiles), "files_not_in_C": sorted(cfiles - pop_c), "units": len(caller_units),
                    "branches": sum(c["branches"] for c in caller_units),
                    "literals": sum(c["literals"] for c in caller_units),
                    "units_under_tests": sum(1 for c in caller_units if "/tests/" in c["file"])},
        "ambiguous_only_units": len(callers) - len(caller_units),
        "ambiguous_only_rows": {"branches": sum(c["branches"] for c in callers if c["unit"] != "caller"),
                                "literals": sum(c["literals"] for c in callers if c["unit"] != "caller")},
        "reaching_files_without_caller": sorted(set(reach) - cfiles),
        "module_edges": len(edges),
        "arithmetic": ("every sum holds (identities kept against a slip in the code; the comparison DT-26 asks "
                       "for is the lists above)") if not mism else mism,
    }
    with open(os.path.join(OUT_DIR, "calls_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1)
    print("gen_inventory specaudit --calls: src files read %d" % len(src))
    print("  reaching the module: %d (direct %d, through a header %d); population C %d, of them direct %d"
          % (len(reach), len(direct), len(through), len(pop_c), len(pop_c & direct)))
    for p in sorted(through):
        print("    through a header: %s (%s)" % (p, via[p][1]))
    print("  module names %d: specific %d, ambiguous %d" % (len(kinds), len(specific), len(kinds) - len(specific)))
    amb_units = [c for c in callers if c["unit"] != "caller"]
    print("  hits %d; caller units %d (functions %d, file scopes %d) in %d files (%d of them outside population C)"
          % (len(hits), len(caller_units), sum(1 for c in caller_units if c["func"] != "<file-scope>"),
             sum(1 for c in caller_units if c["func"] == "<file-scope>"), len(cfiles), len(cfiles - pop_c)))
    for p in sorted(cfiles - pop_c):
        print("    a caller outside population C: %s" % p)
    print("  ambiguous-only units %d (functions %d, file scopes %d)"
          % (len(amb_units), sum(1 for c in amb_units if c["func"] != "<file-scope>"),
             sum(1 for c in amb_units if c["func"] == "<file-scope>")))
    print("  ambiguous-only units' rows: branches %d, literals %d (each to be read at the code before its portion is cut)"
          % (sum(c["branches"] for c in amb_units), sum(c["literals"] for c in amb_units)))
    print("  caller units' rows: branches %d, literals %d" % (sum(c["branches"] for c in caller_units),
                                                             sum(c["literals"] for c in caller_units)))
    in_tests = [c for c in caller_units if "/tests/" in c["file"]]
    print("  of the caller units, under a tests/ folder: %d in %d files (branches %d, literals %d)"
          % (len(in_tests), len({c["file"] for c in in_tests}), sum(c["branches"] for c in in_tests),
             sum(c["literals"] for c in in_tests)))
    for p in sorted(set(reach) - cfiles):
        print("    reaching, no caller: %s" % p)
    print("  module edges %d" % len(edges))
    print("arithmetic: " + ("ok" if not mism else "MISMATCH"))
    for m in mism:
        print("  " + m)
    return 3 if mism else 0


def main():
    self_check = "--self-check" in sys.argv
    os.makedirs(OUT_DIR, exist_ok=True)
    if AUDIT_LAYER == "specaudit" and "--calls" in sys.argv:
        return main_spec_calls()
    if AUDIT_LAYER == "specaudit":
        return main_specaudit(self_check)
~~~
