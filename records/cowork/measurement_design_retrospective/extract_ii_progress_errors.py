# Extract (ii): from every committed version of records/cowork/progress.md since the phase opened
# (sources_progress_versions.txt, from `git log --since='2026-12-09 09:33:00'`), the "Errors of this session"
# bullet (also worded "Errors of the session from ..." or "Errors made and classed this sitting"), whole (to the next bullet, heading or blank line). A version without that bullet is reported.
import subprocess, sys, os
os.chdir(os.path.expanduser('~/mnt/MS'))
here = 'records/cowork/measurement_design_retrospective/'
out = []
for line in open(here + 'sources_progress_versions.txt', encoding='utf-8'):
    h, date = line.split()
    txt = subprocess.run(['git', 'show', f'{h}:records/cowork/progress.md'], capture_output=True, check=True).stdout.decode('utf-8')
    L = txt.split('\n')
    import re
    hits = [i for i, l in enumerate(L) if re.search(r'Errors (of this session|of the session|made and classed)', l)]
    out.append(f'== {h[:10]} {date} hits={len(hits)}')
    for i in hits:
        j = i
        block = [L[j]]
        j += 1
        while j < len(L) and L[j].startswith('  ') and L[j].strip():
            block.append(L[j]); j += 1
        out.extend(f'{i+1+k}: {b}' for k, b in enumerate(block))
open(here + 'extract_ii_progress_errors.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(sum(1 for o in out if o.startswith('==')), 'versions;', sum(1 for o in out if 'hits=0' in o), 'without the bullet;', os.path.getsize(here + 'extract_ii_progress_errors.txt'), 'bytes')
