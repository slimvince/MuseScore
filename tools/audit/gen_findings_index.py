#!/usr/bin/env python3
"""One index of every finding from the 25 December reports, by id, with its step or a written reason.

Rule 1 (the user, 2026-12-25 17:13, via the plan's section 16): every finding has a step of 12 or a written
reason for leaving it out. Rule 2: no step counts as finished while a finding assigned to it is unhandled.

The index points to the source files; it never copies their content and is not a second register. The
register (OPEN_ITEMS.md) stays the home of open items; bug rows go there when it is next generated.

  python tools/audit/gen_findings_index.py            # write records/cowork/fix_plan/findings_index.csv
  python tools/audit/gen_findings_index.py --check    # rule 1: fails if any finding lacks step and reason,
                                                      # or if the written index differs from a fresh build
  python tools/audit/gen_findings_index.py --step N   # rule 2: fails if a finding assigned to step N is not
                                                      # handled in findings_status.csv
Status of each finding lives in records/cowork/fix_plan/findings_status.csv (id,status,where), status one of
fixed | tried-and-decided | left-out; a missing line means open.
"""
import csv, re, sys, os, argparse

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = os.environ.get('FINDINGS_BASE', os.path.join(ROOT, 'records', 'cowork', 'fix_plan'))
OUT = os.path.join(ROOT, 'records', 'cowork', 'fix_plan', 'findings_index.csv')
STATUS = os.path.join(ROOT, 'records', 'cowork', 'fix_plan', 'findings_status.csv')
# folder names under BASE (the landing copies the project-file folders here under these names)
F = dict(err='error_causes_2026_12_25', bug='bug_hunt_2026_12_25', des='step5_designs_2026_12_25',
         s34='steps3_4_prep_2026_12_25', sec='second_check_2026_12_25', lp='loss_proof_2026_12_25',
         lc='loss_check_2026_12_25', ide='ideas_check_2026_12_25', tex='texture_2026_12_25',
         fm='free_music_2026_12_25')

def p(key, name): return os.path.join(BASE, F[key], name)
def load(key, name): return list(csv.DictReader(open(p(key, name), encoding='utf-8-sig')))
def nonestep(v): return bool(re.match(r'^\s*(none|no)\b', v or '', re.I))
def steps_of(v):
    s = sorted(set(int(m) for m in re.findall(r'(?<![\d.\-])(1[0-2]|[1-9])(?=[a-c]?(?:\.\d+)?\b)', v or '')))
    return ' '.join(str(x) for x in s)

rows = []
def add(src, fid, step, reason, pointer):
    rows.append(dict(source=src, id=fid, step=steps_of(step) if step else '', reason=(reason or '').strip()[:300],
                     pointer=pointer))

# Error causes: causes (shares.csv) and trials (trials.csv). Mapping written by the plan's owner.
CAUSE = {
 'boundaries (held too long or wrong moment)': '3 6', 'held too long': '3 6', 'missed_change': '6', 'chord held too long: real change missed': '6',
 'chord held too long: new bass (inversion) missed': '6', 'change at the wrong moment': '5 6', 'shifted_change': '5 6', 'late_or_early': '6',
 'bass_wrong': '4 6', 'bass wrong for another reason': '4 6', 'held_note': '4 6', 'held note ignored': '4 6',
 'seventh dropped': '6 7', 'seventh_left_out': '6 7', 'sevenths': '6 7', 'seventh invented': '6 7', 'seventh chord named as another chord': '6 7',
 'passing note taken as chord note': '6', 'nonchord_note': '6', 'thin or broken texture': '5 6', 'spread_chord': '5 6', 'pedal point': '6',
 'needless applied numeral (V/IV for I)': '6 7', 'chord not in the list': '5 6', 'mode': '10',
 'invented_modulation': '5 6', 'missed_modulation': '6', 'wrong_whole_passage': '6', 'opening': '4 6', 'wrong key pulled the chord': '6',
 'grading': '3', 'notation or grading': '3', 'human answer debatable or slip': '3', 'human_slip': '3', 'human_misplaced': '3',
 'human_choice': '3', 'both_ok': '3', 'same_thing': '3', 'program_better': '3', 'not clearly a program error': '3', 'human_right': '6',
}
LEFT = {'': 'blank cause label in the table (rows of totals)', 'other': 'small remainder, no single cause; read in step 5.2'}
for c in sorted(set(x['cause'] for x in load('err', 'shares.csv'))):
    add('error_causes', 'cause:' + c, CAUSE.get(c, ''), LEFT.get(c, ''), F['err'] + '/shares.csv')
for x in load('err', 'trials.csv'):
    arm = x['arm']; st = '5'
    if arm.startswith(('5k',)): st = '4 5'
    if arm.startswith(('5a', '5b', '5c', '5d', '5e', '5h', '5l', '5m', '5n', '5o')): st = '5 6'
    if arm.startswith(('7', '11a', '11b')): st = '6 7'
    if arm.startswith('10'): st = '5 7'
    add('error_causes', 'trial:' + arm, st, '', F['err'] + '/trials.csv')

for name in ('1_faults_new_or_larger.csv', '2_checked_but_already_noted.csv'):
    for x in load('bug', name):
        add('bug_hunt', x['id'], '' if nonestep(x['step']) else x['step'], x['step'] if nonestep(x['step']) else '', F['bug'] + '/' + name)

for x in load('sec', '1_faults_new_or_larger.csv'): add('second_check', x['id'], x['step'], '', F['sec'] + '/1_faults_new_or_larger.csv')
for x in load('sec', '2_good_parts_to_write_down.csv'): add('second_check', x['id'], x['proposed_step'], '', F['sec'] + '/2_good_parts_to_write_down.csv')
for x in load('sec', '3_rejected_ideas_for_a_fair_trial.csv'): add('second_check', x['id'], '5', '', F['sec'] + '/3_rejected_ideas_for_a_fair_trial.csv')
OVR = {'CH-187': ('1', ''), 'CL-007': ('1 2 3 4 5 6 7', '')}
wish = {x['id']: x for x in load('sec', '4_wishes_without_a_step_or_contradicted.csv')}
def wish_step(i, seen=()):
    if i in OVR: return OVR[i][0]
    v = wish[i]['proposed_step']
    m = re.match(r'\s*(?:See|As)\s+([A-Z]+-\d+)', v)
    if m and m.group(1) in wish and m.group(1) not in seen: return wish_step(m.group(1), seen + (i,))
    return '' if v.lower().startswith('none') else v
for i, x in wish.items():
    st = wish_step(i); add('second_check', i, st, x['proposed_step'] if not steps_of(st) else '', F['sec'] + '/4_wishes_without_a_step_or_contradicted.csv')
for x in load('sec', '5_academia_overlooked.csv'):
    add('second_check', x['id'], '' if nonestep(x['proposed_step']) else x['proposed_step'], (x['note'] or x['proposed_step']) if nonestep(x['proposed_step']) else '', F['sec'] + '/5_academia_overlooked.csv')

for x in load('lp', 'additions_from_second_reading.csv'):
    st = '1 5' if x['worth'] in ('low', 'medium') else ''
    add('loss_proof', x['id'], st, 'judged of no worth; ' + x['verdict'] if not st else '', F['lp'] + '/additions_from_second_reading.csv')
for x in load('lp', 'history_every_find.csv'):
    if x['verdict'] == 'NOT_OLD': add('loss_proof', x['id'], '', 'not in the code to be deleted: a find about the present analysis or history, read in step 5 (' + x['status'] + ')', F['lp'] + '/history_every_find.csv'); continue
    st = '1 5' if x['saved'].strip() or x['verdict'] in ('SAVED', 'PART') else '5'
    add('loss_proof', x['id'], st, '', F['lp'] + '/history_every_find.csv')

LC_PLACE = {'R03-02': '6', 'R03-15': '6', 'R03-16': '6', 'R03-34': '5 6', 'R04-11': '7', 'R09-05': '3', 'R10-14': '10',
            'R10-18': '3', 'R10-19': '3', 'R10-22': '9', 'R12-09': '10', 'R13-09': '2', 'R13-20': '5', 'R15-07': '11',
            'R15-14': '3', 'R16-07': '9'}  # the 16 of section F without a step, placed by the plan's owner 2026-12-25
for x in load('lc', 'all_ideas_2026_12_25.csv'):
    if x['id'] in LC_PLACE: add('loss_check', x['id'], LC_PLACE[x['id']], '', F['lc'] + '/all_ideas_2026_12_25.csv'); continue
    if x['place_in_report'].strip() == 'G' or nonestep(x['proposed_step']):
        add('loss_check', x['id'], '', 'judged not worth keeping (report section G): ' + (x['proposed_step'] or x['name']), F['lc'] + '/all_ideas_2026_12_25.csv')
    else: add('loss_check', x['id'], x['proposed_step'], '', F['lc'] + '/all_ideas_2026_12_25.csv')

for x in load('ide', 'good_ideas_placed.csv'):
    st = x['proposed step of 12']
    add('ideas_check', x['identifier'], st, '' if steps_of(st) else x['standing'] + ': ' + x['reason'], F['ide'] + '/good_ideas_placed.csv')
for n, x in enumerate(load('ide', 'bad_ideas_traced.csv'), 1):
    cur = x['cured in']; add('ideas_check', 'BAD-%03d' % n, cur if steps_of(cur) else '', '' if steps_of(cur) else 'rejected: ' + x['why bad'] + ' (' + x['ground'] + ')', F['ide'] + '/bad_ideas_traced.csv')
for x in load('ide', 'antigravity_blocks_2026_12_25.csv'): add('ideas_check', 'AG-' + x['block'], '5', '', F['ide'] + '/antigravity_blocks_2026_12_25.csv')
for x in load('ide', 'second_reading_every_find.csv'):
    w = x['what became of it']; rej = w.startswith('rejected')
    if w.startswith(('already in our lists', 'detail or variant')):
        add('ideas_check', 'SRF-' + x['document group'] + '-' + x['number'], '', 'COVERED by an existing row: ' + (x['nearest idea named by the reader'] or w), F['ide'] + '/second_reading_every_find.csv'); continue
    add('ideas_check', 'SRF-' + x['document group'] + '-' + x['number'], '' if rej else '5', w if rej else '', F['ide'] + '/second_reading_every_find.csv')

for wl, stp in (('step3_worklist_2026_12_25.md', '3'), ('step4_worklist_2026_12_25.md', '4')):
    for m in re.finditer(r'^### ((?:3|4)-\d\d)\.', open(p('s34', wl), encoding='utf-8').read(), re.M):
        add('steps3_4_prep', m.group(1), stp, '', F['s34'] + '/' + wl)
add('steps3_4_prep', 'choice-1-part', '2', '', F['s34'] + '/choices_for_vincent_2026_12_25.md')
add('steps3_4_prep', 'choice-2-xhead', '4', '', F['s34'] + '/choices_for_vincent_2026_12_25.md')

for d in 'ABCDEF': add('step5_designs', 'design-' + d, '5', '', F['des'] + '/README_designs_compared_2026_12_25.md')
for k in ('measure-1-outside-pieces', 'measure-2-grow-to-F', 'measure-3-quick-changes', 'measure-4-echo', 'measure-5-key-outside', 'measure-6-time', 'measure-7-untouched'):
    add('step5_designs', k, '5', '', F['des'] + '/README_designs_compared_2026_12_25.md')
if os.path.exists(p('des', 'ideas/ideas_weighed_all_223.csv')):
    pass  # the 223 ideas are the ideas_check rows for step 5, weighed there; not counted twice

for k, st in (('texture-trial', '5'), ('voice-movement-facts', '4'), ('classifier-saved-then-removed', '1'), ('label-as-value-chooser', '10')):
    add('texture', k, st, '', F['tex'] + '/does_texture_help_2026_12_25.md')
for k, st, r in (('wir-own-analyses', '3', ''), ('tavern', '3', ''), ('ddmal-textbook', '3', ''), ('leone-duos', '3', ''),
                 ('keys-only-sets', '3 5', ''), ('dcml-piano-v1', '3', ''), ('still-missing-piano-oneline-modal', '3', ''),
                 ('corrections-to-our-list', '3', ''), ('making-our-own', '3', '')):
    add('free_music', k, st, r, F['fm'] + '/free_music_summary_2026_12_25.md')

# Prose findings without an id, found by two independent full readings per report (2026-12-25)
PF = os.path.join(ROOT, 'records', 'cowork', 'fix_plan', 'prose_findings_2026_12_25.csv')
if os.path.exists(PF):
    for x in csv.DictReader(open(PF, encoding='utf-8')):
        add('prose_reads', x['id'], x['step'], '', 'fix_plan/prose_findings_2026_12_25.csv')
# Left out on a reason that a fresh reader found not to hold for precision: moved to step 5's trials (2026-12-25)
TO_TRIAL = {'R01-09', 'R11-24', 'R12-26', 'R12-32', 'R16-17', 'PA-019', 'PA-022', 'BAD-040',
            'R-15', 'Z-17', 'PA-154', 'Z-26', 'PA-018', 'R-14', 'Z-29',
            'H15-92', 'H16-106', 'H16-109', 'H16-17', 'H8-15'}  # the five H rows: empty source rows, recovered from git in step 5.6
for r in rows:
    if r['id'] in TO_TRIAL and not r['step']:
        r['step'] = '5'; r['reason'] = 'moved to step 5 trials: left-out reason did not hold (leftout check 2026-12-25)'

def build(): return rows
def write(rs):
    with open(OUT, 'w', newline='\n', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['source', 'id', 'step', 'reason', 'pointer'], lineterminator='\n'); w.writeheader(); w.writerows(rs)

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('--check', action='store_true'); a.add_argument('--step', type=int); a.add_argument('--summary', action='store_true')
    o = a.parse_args(); rs = build()
    bad = [r for r in rs if not r['step'] and not r['reason']]
    if o.summary:
        from collections import defaultdict
        d = defaultdict(lambda: [0, 0, 0])
        for r in rs:
            d[r['source']][0] += 1
            if r['step']: d[r['source']][1] += 1
            elif r['reason'].startswith('COVERED'): d[r['source']].append(1)
            else: d[r['source']][2] += 1
        for k, v in d.items(): print(f'{k}: {v[0]} findings, {v[1]} with a step, {len(v)-3} covered by another row, {v[2]} left out with a reason')
        print('without step or reason:', len(bad)); [print('  ', r['source'], r['id']) for r in bad]
        sys.exit(0)
    if o.step:
        st = {}
        if os.path.exists(STATUS):
            st = {x['id']: x['status'] for x in csv.DictReader(open(STATUS, encoding='utf-8'))}
        open_ = [r for r in rs if str(o.step) in r['step'].split() and st.get(r['source'] + ':' + r['id']) not in ('fixed', 'tried-and-decided', 'left-out')]
        print(f'step {o.step}: {len(open_)} findings not yet handled'); [print('  ', r['source'], r['id']) for r in open_[:50]]
        sys.exit(1 if open_ else 0)
    if o.check:
        if bad: print('FAIL: findings without step or reason:'); [print('  ', r['source'], r['id']) for r in bad]; sys.exit(1)
        if os.path.exists(OUT):
            cur = list(csv.DictReader(open(OUT, encoding='utf-8')))
            if cur != rs: print('FAIL: findings_index.csv differs from a fresh build; regenerate'); sys.exit(1)
        print('PASS:', len(rs), 'findings, each with a step or a reason'); sys.exit(0)
    write(rs); print('wrote', OUT, len(rs))
