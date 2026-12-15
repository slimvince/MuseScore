# Extract (i): from records/cowork/rulings/cowork_rulings_log.md (the working-tree file as staged, since it holds
# entries not yet committed), every entry from the one headed "2026-12-09, 09:33" on: its heading line, and its
# "The user's words" paragraph whole (to the next blank line). An entry with no such paragraph is reported.
import sys, re
src, dst = sys.argv[1], sys.argv[2]
L = open(src, encoding='utf-8').read().split('\n')
start = next(i for i, l in enumerate(L) if l.startswith('## 2026-12-09, 09:33'))
heads = [i for i in range(start, len(L)) if L[i].startswith('## ')]
out = []
for n, h in enumerate(heads):
    end = heads[n + 1] if n + 1 < len(heads) else len(L)
    out.append(f'== {h+1}: {L[h]}')
    found = 0
    for i in range(h, end):
        if re.match(r"\*\*The user's words", L[i]) or "*The user's words" in L[i][:25]:
            found += 1
            j = i
            while j < end and L[j].strip():
                out.append(f'{j+1}: {L[j]}'); j += 1
    if not found: out.append('   (no "The user\'s words" paragraph)')
open(dst, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(heads), 'entries;', sum(1 for o in out if 'no "The user' in o), 'without the paragraph')
