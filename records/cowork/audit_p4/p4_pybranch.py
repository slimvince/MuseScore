#!/usr/bin/env python3
"""p4_pybranch.py: the audit's P4 branch counter for the measurement tools' Python rows (portions 4 to 7, paste 2).

Written 2026-12-20. It runs one Python program (a script with its arguments, or `-m <module>` with its arguments)
in this process under sys.monitoring (Python 3.14 or later: the events BRANCH_LEFT, BRANCH_RIGHT and LINE), and
counts, for every Python branch row of the row lists it is given, how often the row's branch went each way:
  if, while, ternary   the conditional jumps whose instruction starts on a line of the row's test expression
                       (the innermost row whose test span holds the line); `left` and `right` are the two ways
                       (CPython guarantees only that they are distinct: they are not read as true and false);
  for                  the loop's FOR_ITER jumps (on the lines from `for` to the end of its iterable): left = one
                       more iteration, right = the loop ended;
  try                  left = the `try` line executed (the block entered), right = an exception reached the first
                       `except` line of that try (a LINE event there).
`mixed` is 1 when one instruction of the row went both ways (for a try: right > 0 and right < left). Rows that share
a file, a line and a kind get the same counts (`shared` 1). Only the program's own process is counted: a child
process it starts is not. Counting never changes what the program does; the program's exit status is returned.

Run (from the repository's root):
    python -P p4_pybranch.py --rows <rows.csv>[,<rows.csv>...] --out <counts.csv> [--cwd <dir>] -- <script.py> [args...]
    python -P p4_pybranch.py --rows ... --out ... -- -m pytest [args...]
The row lists are CSV files with the columns file, line, kind, n (the row list's); only rows of kind `branches` in
a `.py` file are counted. <counts.csv> gets `address,left,right,mixed,shared`, one line per such row (0 if never
reached), written when the program ends (also on SystemExit and on an exception, which is re-raised after).
"""
import ast
import csv
import os
import runpy
import sys


def main():
    argv = sys.argv[1:]
    if "--" not in argv:
        sys.stderr.write("usage: p4_pybranch.py --rows <csv> --out <csv> [--cwd <dir>] -- <program> [args]\n")
        return 2
    i = argv.index("--")
    opts, prog = argv[:i], argv[i + 1:]
    o = dict(zip(opts[0::2], opts[1::2]))
    if "--rows" not in o or "--out" not in o or not prog:
        sys.stderr.write("p4_pybranch: --rows, --out and a program are required\n")
        return 2
    if sys.version_info < (3, 14):
        sys.stderr.write("p4_pybranch: Python 3.14 or later is required (BRANCH_LEFT and BRANCH_RIGHT)\n")
        return 2
    root = os.path.abspath(os.getcwd())
    out = os.path.abspath(o["--out"])
    rows = []
    for p in o["--rows"].split(","):
        with open(p, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                if r["kind"] == "branches" and r["file"].endswith(".py"):
                    rows.append(r)
    # the inventory's kind per row: read again from each file's syntax tree
    files = sorted({r["file"] for r in rows})
    spans = {}        # normalized abs path -> list of (lo, hi, rowline, kind)
    tryheads = {}     # normalized abs path -> {try line: first except line}
    kinds_at = {}     # (file, line) -> set of syntax kinds at the line
    for f in files:
        absf = os.path.normcase(os.path.join(root, f))
        with open(os.path.join(root, f), encoding="utf-8") as fh:
            tree = ast.parse(fh.read(), filename=f)
        sp, th = [], {}
        for node in ast.walk(tree):
            if isinstance(node, (ast.If, ast.While, ast.IfExp)):
                sp.append((node.test.lineno, node.test.end_lineno, node.lineno, "cond"))
                kinds_at.setdefault((f, node.lineno), set()).add(type(node).__name__)
            elif isinstance(node, (ast.For, ast.AsyncFor)):
                sp.append((node.lineno, node.iter.end_lineno, node.lineno, "for"))
                kinds_at.setdefault((f, node.lineno), set()).add("For")
            elif isinstance(node, ast.Try) or (hasattr(ast, "TryStar") and isinstance(node, ast.TryStar)):
                if node.handlers:
                    th[node.lineno] = node.handlers[0].lineno
                kinds_at.setdefault((f, node.lineno), set()).add("Try")
        spans[absf] = sp
        tryheads[absf] = th
    counts = {}       # (absf, rowline) -> [left, right, mixed]
    perinstr = {}     # (absf, code id, offset) -> [left, right]
    linemaps = {}
    trylines = {}     # (absf, line) -> ("try", rowline) or ("except", rowline)
    for absf, th in tryheads.items():
        for t, e in th.items():
            trylines[(absf, t)] = ("try", t)
            trylines[(absf, e)] = ("except", t)

    def rowline_of(absf, line, want):
        best = None
        for lo, hi, rl, k in spans.get(absf, ()):
            if k == want and lo <= line <= hi and (best is None or (hi - lo, -lo) < (best[1] - best[0], -best[0])):
                best = (lo, hi, rl)
        return best[2] if best else None

    def line_of(code, offset):
        m = linemaps.get(code)
        if m is None:
            m = {}
            for k, pos in enumerate(code.co_positions()):
                m[2 * k] = pos[0]
            linemaps[code] = m
        return m.get(offset)

    mon = sys.monitoring
    TOOL = mon.COVERAGE_ID
    E = mon.events
    DISABLE = mon.DISABLE
    norm = {}

    def fkey(code):
        k = norm.get(code.co_filename)
        if k is None:
            k = os.path.normcase(os.path.abspath(code.co_filename))
            norm[code.co_filename] = k
        return k

    def on_branch(code, offset, dest, way):
        absf = fkey(code)
        if absf not in spans:
            return DISABLE
        ln = line_of(code, offset)
        if ln is None:
            return DISABLE
        op = code.co_code[offset]
        is_for = op in FOR_OPS
        rl = rowline_of(absf, ln, "for" if is_for else "cond")
        if rl is None:
            return DISABLE
        c = counts.setdefault((absf, rl), [0, 0, 0])
        c[way] += 1
        pi = perinstr.setdefault((absf, id(code), offset), [0, 0])
        pi[way] += 1
        if pi[0] and pi[1]:
            c[2] = 1
        return None

    def on_left(code, offset, dest):
        return on_branch(code, offset, dest, 0)

    def on_right(code, offset, dest):
        return on_branch(code, offset, dest, 1)

    def on_line(code, line):
        absf = fkey(code)
        t = trylines.get((absf, line))
        if t is None:
            return DISABLE
        c = counts.setdefault((absf, t[1]), [0, 0, 0])
        c[0 if t[0] == "try" else 1] += 1
        return None

    import dis
    FOR_OPS = {dis.opmap[n] for n in ("FOR_ITER",) if n in dis.opmap}
    mon.use_tool_id(TOOL, "p4_pybranch")
    mon.register_callback(TOOL, E.BRANCH_LEFT, on_left)
    mon.register_callback(TOOL, E.BRANCH_RIGHT, on_right)
    mon.register_callback(TOOL, E.LINE, on_line)
    mon.set_events(TOOL, E.BRANCH_LEFT | E.BRANCH_RIGHT | E.LINE)

    def write():
        mon.set_events(TOOL, 0)
        shared = {}
        for r in rows:
            shared[(r["file"], r["line"])] = shared.get((r["file"], r["line"]), 0) + 1
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["address", "left", "right", "mixed", "shared"])
            for r in rows:
                absf = os.path.normcase(os.path.join(root, r["file"]))
                c = counts.get((absf, int(r["line"])), [0, 0, 0])
                mixed = c[2]
                if "Try" in kinds_at.get((r["file"], int(r["line"])), set()) and not (kinds_at[(r["file"], int(r["line"]))] - {"Try"}):
                    mixed = 1 if 0 < c[1] < c[0] else 0
                w.writerow(["%s:%s:branches:%s" % (r["file"], r["line"], r["n"]), c[0], c[1], mixed,
                            1 if shared[(r["file"], r["line"])] > 1 else 0])

    if "--cwd" in o:
        os.chdir(o["--cwd"])
    status = 0
    try:
        if prog[0] == "-m":
            sys.argv = [prog[1]] + prog[2:]
            runpy.run_module(prog[1], run_name="__main__", alter_sys=True)
        else:
            sys.argv = prog[:]
            sys.path.insert(0, os.path.dirname(os.path.abspath(prog[0])))
            runpy.run_path(prog[0], run_name="__main__")
    except SystemExit as e:
        status = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    finally:
        write()
    return status


if __name__ == "__main__":
    sys.exit(main())
