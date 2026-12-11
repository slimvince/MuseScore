#!/usr/bin/env python3
"""Checks the research lines as applied against the READABLE edit list, not against the generator's internals.
Written 2026-12-11 by the Cowork session started 00:54 that day, to check the applier form
(`reading_pass/research_edit_list_2026_12_10_applier.md`) that gen_research_edit_list.py writes beside the readable list.

Usage: python3 -I reading_pass/tools/check_applied_research_lines.py <readable edit list> <dir: the six files before> <dir: the six files after>

For each specification file the readable list names: a line diff (difflib, no junk heuristic) of before against after
must hold insertions only; the non-blank inserted lines must equal in number the lines the readable list inserts; each
"Insert after line N" block must stand, once, after original line N and before the next non-blank original line, with
or without a blank line before it as the list says; the paragraph of candidates must precede §8.7's Research bullet and
the open question of 21:52 must stand between them; the line near the top must follow the last non-blank line above
the file's first "## " heading, with a blank line before it. Prints per file; exit 1 on any failure.
Checked once 2026-12-11: passes on the applier's result; fails when a blank line before a bullet is removed.
"""
# Independent check: the applier's result against the READABLE list (not the generator's internals).
import sys, re, difflib, os
RL, ORIG, NEW = sys.argv[1:4]
rl = open(RL, encoding='utf-8').read().split('\n')
# cut readable list into file sections, stop at '## Points settled'
secs = {}; cur = None
for l in rl:
    if l.startswith('## Points settled'): break
    m = re.match(r'^## `(.+)`$', l)
    if m: cur = m.group(1); secs[cur] = []; continue
    if cur: secs[cur].append(l)
bad = 0
def fail(m):
    global bad; bad += 1; print('FAIL', m)
total_expected = 0
for f, ls in secs.items():
    o = open(os.path.join(ORIG, f), encoding='utf-8').read().split('\n')
    n = open(os.path.join(NEW, f), encoding='utf-8').read().split('\n')
    sm = difflib.SequenceMatcher(None, o, n, autojunk=False)
    o2n = {}
    ins = {}  # original index after which lines were inserted -> inserted lines
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for k in range(i2 - i1): o2n[i1 + k] = j1 + k
            continue
        if tag != 'insert': fail('%s: %s at orig %d-%d' % (f, tag, i1+1, i2)); continue
        ins[i1] = n[j1:j2]
    # expected items: (after-line (1-based) or None, blank_before, content lines)
    items = []; i = 0
    while i < len(ls):
        l = ls[i]
        if l.startswith('**Once, near its top**'):
            top = int(re.search(r'before line (\d+)', l).group(1))
            txt = ls[i+2][2:]
            items.append(('top', top, txt)); i += 3; continue
        m = re.match(r'^(Insert (directly )?after line (\d+)|Insert after the paragraph of candidates|Insert after line (\d+), before the Research bullet)', l)
        if m:
            j = i + 1
            while j < len(ls) and not ls[j].startswith('    '): j += 1
            block = []
            while j < len(ls) and ls[j].startswith('    '): block.append(ls[j][4:]); j += 1
            items.append(('ins', l, block)); i = j; continue
        i += 1
    exp_lines = 0
    allins = [x for v in ins.values() for x in v]
    for it in items:
        if it[0] == 'top':
            top = it[1]; txt = it[2]
            # inserted before line `top`: there must be an insertion at orig index top-1 or earlier blank, containing txt then a blank
            k = top - 2
            while k >= 0 and o[k].strip() == '': k -= 1
            blk = ins.get(k + 1, [])
            if txt not in blk: fail('%s: top text not inserted after orig line %d' % (f, k+1))
            else:
                p = blk.index(txt)
                if not (p >= 1 and blk[p-1] == ''): fail('%s: top text without blank before' % f)
                if p == len(blk) - 1 and o[k+1] != '': fail('%s: no blank after top text' % f)
            exp_lines += 1
            continue
        l, block = it[1], it[2]
        exp_lines += len(block)
        m = re.search(r'after line (\d+)', l)
        if m:
            e = int(m.group(1))   # 1-based original line; block must lie after it and before the next non-blank original line
            a = o2n[e - 1]
            nx = e
            while nx < len(o) and o[nx].strip() == '': nx += 1
            b = o2n[nx] if nx < len(o) else len(n)
            hits = [s_ for s_ in range(a + 1, b) if n[s_:s_+len(block)] == block and s_ + len(block) <= b]
            if len(hits) != 1: fail('%s: block after line %d found %d times there: %s' % (f, e, len(hits), block[0][:60])); continue
            pos = hits[0]; before = n[pos - 1]
            wants_blank = 'with a blank line before it' in l or 'before the Research bullet above' in l
            if wants_blank and before != '': fail('%s: no blank before block after %d' % (f, e))
            if (('directly after' in l) or ('no blank line between' in l)) and before == '': fail('%s: blank before block after %d' % (f, e))
            if 'before the Research bullet' in l:
                rb = [q for q in range(pos, b) if n[q].startswith('- Research')]
                if not rb: fail('%s: candidates not before Research bullet' % f)
        else:  # after the paragraph of candidates
            hit = [(e, s) for e, blk in ins.items() for s in range(len(blk)) if blk[s:s+len(block)] == block]
            if len(hit) != 1: fail('%s: 21:52 block found %d times' % (f, len(hit))); continue
            e, s = hit[0]; blk = ins[e]
            cand = [q for q in range(len(blk)) if blk[q].startswith('A candidate parallel method listed')]
            rb = [q for q in range(len(blk)) if blk[q].startswith('- Research')]
            if not (cand and rb and cand[0] < s < rb[0]): fail('%s: 21:52 block not between candidates and Research bullet' % f)
            if blk[s-1] != '': fail('%s: no blank before 21:52 block' % f)
    nonblank_inserted = sum(1 for x in allins if x != '')
    print('%s: inserted lines %d (non-blank %d), expected non-blank %d, items %d' % (f, len(allins), nonblank_inserted, exp_lines, len(items)))
    if nonblank_inserted != exp_lines: fail('%s: inserted non-blank %d != expected %d' % (f, nonblank_inserted, exp_lines))
print('FAILURES', bad)
sys.exit(1 if bad else 0)
