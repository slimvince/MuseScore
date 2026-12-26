"""S6: every whole-score run of the run, from its logs."""
import os, re, datetime
S = 'C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad/'
rows = []
for dp, dn, fn in os.walk(S):
    dn[:] = [d for d in dn if d not in ('bin', 'bin_end', 'bin_end2', 'clicks', 'moved_reports', 'legacy_pass', 'V1', 'V2', 'V3')]
    for f in fn:
        q = os.path.join(dp, f).replace('\\', '/')
        if not f.endswith(('.log', '.out', '.txt', '.md')) or os.path.getsize(q) > 3e6: continue
        rel = q[len(S):]
        if re.match(r'act4/.*/suite.log|act5/main_suite.log|act5/X-10/suite.log|G0/suite_start.log', rel): continue   # quoted in the log above it
        t = open(q, encoding='utf-8', errors='replace').read()
        when = datetime.datetime.fromtimestamp(os.path.getmtime(q)).isoformat(timespec='minutes')
        for m in re.finditer(r'(\d+) jobs, bad .*?wall (\d+) s, ([\d.]+) cores', t): rows.append((rel, 'selection or clicks', m[1] + ' jobs', m[2], m[3], when))
        for m in re.finditer(r'^\| ((?:start|end|legacy|X-10)[^|]*) \| 0 \| ([\d.]+) \| PYTHON_CPU_COUNT=(\d+)', t, re.M): rows.append((rel, m[1], '705 scores', m[2], m[3] + ' at most', when))
        for m in re.finditer(r'^TOTAL ([\d.]+) FAILED', t, re.M): rows.append((rel, 'the suite', '', m[1], '', when))
rows.sort(key=lambda r: r[5])
open(S + 'S6_whole_score_runs.tsv', 'w', encoding='utf-8', newline='\n').write('log\trun\tsize\twall s\tcores\tlog last written\n' + '\n'.join('\t'.join(r) for r in rows) + '\n')
print(len(rows)); print(open(S + 'S6_whole_score_runs.tsv', encoding='utf-8').read())
