#!/usr/bin/env python3
"""rival_chains.py - list the rival chains of the sorting file and where each went.

Group E, sitting 3 of the whole-architecture coherence review (the standing file's Next line; procedure A of
`ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md` sec. 5). Written 2026-12-07.

What it reads: `reading_pass/research_sorting.md`, the live rows of its two class-carrying table forms only:
  | Identifier | Part | Path | Class | Destinations | Reason | Claim traced |            (ledger entries)
  | New item | Name | Stated at | Path | Class | Destinations | Reason | Claim traced |   (new items)
A table is read from its header line to the first line that does not begin with '|'. Indented lines ('  | ...'),
which the file uses for former wordings kept, are therefore not live rows and are not read.

What it does, per row PART whose class is "Our current method rules otherwise" or "Alternative path or building
block" (a "[reading]" mark on the class is kept and reported):
  * A new-item row whose Class cell holds several parts, "(a) X; (b) Y", is split at "; (" before a part letter, and
    its Path and Destinations cells are split the same way; a part's destination is the part of the Destinations
    cell with the same letter, or the whole cell where that cell carries no part letters.
  * It marks the destination text of the part:
      P  a declared or candidate parallel method: one of the destination's items (the text split at ';', a part
         letter removed) BEGINS with "`FRAMEWORK.md` §8.7", "§8.7" (FRAMEWORK.md's admission statement, where
         parallel methods are declared) or "candidate parallel method". A mention of §8.7 inside another item -- "the
         question `FRAMEWORK.md` §8.7 leaves open", a ground that "under `FRAMEWORK.md` §8.7 binds a parallel
         method", "no candidate parallel method" -- does not mark P. (Rule fixed after the hand check found the
         first, substring rule crediting I-01 wrongly; checked over every in-scope item naming §8.7 or "parallel".)
      M  the measurement list: the text names "measurement list".
      K  kept out, with the reason written, by pattern only: "no candidate parallel method", "kept out", "product-wide
         rule" or "separate workflow". A K mark is a candidate for the hand reading, not a verdict.
  * FLAGGED: a part with none of P, M, K. Each flagged part is to be read by hand at its row, Reason cell included.
  * Also reported, as facts and not as flags: parts that carry P but not M, or M but not P (the placement procedure's
    sec. 3 owes both classes the measurement list, and a parallel-method place).

Output: a Markdown report on stdout. No file is written. Run: python3 -I rival_chains.py <research_sorting.md>
"""
import re
import sys

H7 = '| Identifier | Part | Path | Class | Destinations | Reason | Claim traced |'
H8 = '| New item | Name | Stated at | Path | Class | Destinations | Reason | Claim traced |'
IN_SCOPE = ('Our current method rules otherwise', 'Alternative path or building block')
PART_SPLIT = re.compile(r';\s*(?=\([a-z]\)\s)')
PART_HEAD = re.compile(r'^\(([a-z])\)\s*')


def split_parts(cell):
    """Return {letter: text} if the cell is written in parts, else {None: cell}."""
    pieces = PART_SPLIT.split(cell)
    if len(pieces) > 1 and all(PART_HEAD.match(p) for p in pieces):
        return {PART_HEAD.match(p).group(1): PART_HEAD.sub('', p, count=1) for p in pieces}
    m = PART_HEAD.match(cell)
    if m and len(pieces) == 1:
        return {m.group(1): PART_HEAD.sub('', cell, count=1)}
    return {None: cell}


P_STARTS = ('`FRAMEWORK.md` §8.7', '§8.7', 'candidate parallel method')


def marks(dest):
    d = dest
    items = [PART_HEAD.sub('', it, count=1) for it in re.split(r';\s*', d)]
    p = any(it.startswith(P_STARTS) for it in items)
    m = 'measurement list' in d
    k = any(s in d for s in ('no candidate parallel method', 'kept out', 'product-wide rule', 'separate workflow'))
    return p, m, k


def rows(text):
    lines = text.split('\n')
    mode = None
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if line == H7 or line == H8:
            mode = 7 if line == H7 else 8
            continue
        if mode is None:
            continue
        if not line.startswith('|'):
            mode = None
            continue
        if set(s.replace('|', '').strip()) <= set('-: '):
            continue
        cells = [c.strip() for c in s[1:-1].split('|')]
        if len(cells) != mode:
            sys.exit(f'STOP: line {i} has {len(cells)} cells, expected {mode}')
        if mode == 7:
            yield i, cells[0], cells[1], cells[2], cells[3], cells[4], cells[5]
        else:
            yield i, cells[0], '', cells[3], cells[4], cells[5], cells[6]


def main(path):
    text = open(path, encoding='utf-8').read()
    out = []
    n_rows = 0
    for line, ident, part, pth, cls, dest, reason in rows(text):
        n_rows += 1
        cparts = split_parts(cls)
        dparts = split_parts(dest)
        pparts = split_parts(pth)
        for letter, c in cparts.items():
            if not any(c.startswith(s) for s in IN_SCOPE):
                continue
            if letter is None:
                d = dest
                pt = pth
                label = part if part not in ('', '—') else ''
            else:
                d = dparts.get(letter, dparts.get(None))
                pt = pparts.get(letter, pparts.get(None))
                if d is None:
                    sys.exit(f'STOP: line {line} ({ident}) part ({letter}) has no destination part')
                label = f'({letter})'
            p, m, k = marks(d)
            out.append(dict(line=line, ident=ident, part=label, cls=c, path=pt, dest=d, p=p, m=m, k=k,
                            reason=reason))
    flagged = [r for r in out if not (r['p'] or r['m'] or r['k'])]
    kept = [r for r in out if r['k']]
    p_not_m = [r for r in out if r['p'] and not r['m']]
    m_not_p = [r for r in out if r['m'] and not r['p']]
    ro = [r for r in out if r['cls'].startswith(IN_SCOPE[0])]
    al = [r for r in out if r['cls'].startswith(IN_SCOPE[1])]
    print('# Rival chains of `reading_pass/research_sorting.md`, by tool\n')
    print(f'- Live rows read: {n_rows}. In-scope parts: {len(out)} '
          f'({len(ro)} "{IN_SCOPE[0]}", {len(al)} "{IN_SCOPE[1]}").')
    print(f'- Marked P: {sum(r["p"] for r in out)}; M: {sum(r["m"] for r in out)}; K by pattern: {len(kept)}; '
          f'FLAGGED (none of the three): {len(flagged)}.')
    print(f'- Facts, not flags: P without M: {len(p_not_m)}; M without P: {len(m_not_p)}.\n')
    print('## Every in-scope part\n')
    print('| Identifier | Part | Line | Class | P | M | K | Flagged | Path |')
    print('|---|---|---|---|---|---|---|---|---|')
    for r in out:
        f = 'FLAGGED' if r in flagged else ''
        print(f"| {r['ident']} | {r['part']} | {r['line']} | {r['cls']} | {'P' if r['p'] else ''} | "
              f"{'M' if r['m'] else ''} | {'K' if r['k'] else ''} | {f} | {r['path']} |")
    print('\n## Flagged parts, with destination and reason, for reading at the row\n')
    for r in flagged:
        print(f"- **{r['ident']} {r['part']}** (line {r['line']}; {r['cls']}; path: {r['path']})")
        print(f"  - Destinations: {r['dest']}")
        print(f"  - Reason: {r['reason']}")
    print('\n## Parts marked K by pattern, for reading at the row\n')
    for r in kept:
        print(f"- **{r['ident']} {r['part']}** (line {r['line']}): {r['dest']}")
    print('\n## P without M\n')
    print(', '.join(f"{r['ident']} {r['part']}".strip() for r in p_not_m) or 'none')
    print('\n## M without P\n')
    print(', '.join(f"{r['ident']} {r['part']}".strip() for r in m_not_p) or 'none')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('usage: python3 -I rival_chains.py <research_sorting.md>')
    main(sys.argv[1])
