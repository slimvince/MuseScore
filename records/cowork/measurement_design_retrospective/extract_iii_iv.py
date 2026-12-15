# Extracts (iii) and (iv), on the git objects of the commit in sources_commit.txt.
# (iii) From each Claude Code report in sources_reports.txt: its title line; every line using the word "stop" in
#       any form; and, whole, every section whose heading names findings, departures, deviations, what was not done,
#       what was left, recommendations, or the self-check (where most reports put their findings).
# (iv) From each report and each surface in sources_surfaces.txt: every line that sets something aside for a later
#      act (for the retrospective, for the audit, carried, held, owed, deferred, set aside, later, waits, at the build,
#      future, not yet, open question). Widened after a hand check found set-asides worded "later", "waits", "at the build".
import subprocess, re, os
os.chdir(os.path.expanduser('~/mnt/MS'))
here = 'records/cowork/measurement_design_retrospective/'
C = open(here + 'sources_commit.txt').read().strip()
def show(p): return subprocess.run(['git', 'show', f'{C}:{p}'], capture_output=True, check=True).stdout.decode('utf-8').split('\n')
reports = open(here + 'sources_reports.txt').read().split()
surfaces = open(here + 'sources_surfaces.txt').read().split()
SEC = re.compile(r'^#+ .*(finding|departure|deviation|not done|did not|was left|is left|left behind|untracked|recommend|stopped|stop|self-check)', re.I)
STOP = re.compile(r'\bstop(s|ped|ping)?\b', re.I)
ASIDE = re.compile(r'\b(retrospective|the audit|audit phase|audit question|carried|carry|held|hold|owed|deferred|set aside|later (act|run|sitting|step|ruling)|for later|open question|not settled|unsettled|not decided|left open|next gathered|later|waits?( on)?|postpone\w*|quarantin\w*|future|next phase|at the build|when .{0,40}(is|are) built|before the audit|to be decided|not yet)\b', re.I)
o3, o4 = [], []
for p in reports:
    L = show(p); o3.append(f'=== {p}'); o3.append(f'1: {L[0]}')
    insec = False
    for i, l in enumerate(L):
        if l.startswith('#'): insec = bool(SEC.match(l))
        if insec or (i and STOP.search(l)): o3.append(f'{i+1}: {l}')
for p in reports + surfaces:
    L = show(p); hits = [(i, l) for i, l in enumerate(L) if ASIDE.search(l)]
    o4.append(f'=== {p} ({len(hits)} lines)'); o4.extend(f'{i+1}: {l}' for i, l in hits)
for name, o in (('extract_iii_report_stops_findings.txt', o3), ('extract_iv_set_aside_lines.txt', o4)):
    open(here + name, 'w', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')
    print(name, os.path.getsize(here + name), 'bytes', len(o), 'lines')
