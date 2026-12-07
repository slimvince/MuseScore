"""Tests of apply_edit_list.py: every refusal its docstring lists, and the admission of edits that
build on one another (Ruling 1 of
records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md).

Usage: python3 -I test_apply_edit_list.py <empty scratch folder>

Each case builds its own folder under the scratch folder, runs the applier in this script's folder
as a separate process (python -I), and compares exit code, outcome, refusal text, files and report
with what the case expects. A refused case must leave every file under its base folder byte for byte
as it was. It prints one line per case, then the number passed, and exits 0 only if all passed.

Not tested: the refusal "unexpected error" (no input provokes it without changing the applier), and
the LIMITS of the docstring (a failure while moving files into place, or while writing the final
report, after files were moved).
"""
import sys, os, json, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
APPLIER = os.path.join(HERE, 'apply_edit_list.py')
F = '````'


def edit(n, path_line, cur, new, fences=None):
    if fences is None:
        body = [path_line, '', 'Current text:', '', F, cur, F, '', 'New text:', '', F, new, F, '']
    else:
        body = [path_line, ''] + fences
    return '\n'.join(['### Edit %d — case' % n, ''] + body)


def lst(*edits):
    return '# Edit list for a test\n\n## 2. The edits\n\n' + '\n'.join(edits)


def run_case(root, name, files, listing, expect_exit, expect_refusal=None, expect_files=None,
             expect_combined=None, list_bytes=None, report_in_missing_folder=False, prepare=None):
    d = os.path.join(root, name)
    base = os.path.join(d, 'base')
    os.makedirs(base)
    for p, data in files.items():
        full = os.path.join(base, *p.split('/'))
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, 'wb') as fh:
            fh.write(data if isinstance(data, bytes) else data.encode('utf-8'))
    lp = os.path.join(d, 'list.md')
    if listing is not None or list_bytes is not None:
        with open(lp, 'wb') as fh:
            fh.write(list_bytes if list_bytes is not None else listing.encode('utf-8'))
    if prepare:
        prepare(base)
    before = snapshot(base)
    rp = os.path.join(d, 'no_such_folder', 'report.json') if report_in_missing_folder else os.path.join(d, 'report.json')
    proc = subprocess.run([sys.executable, '-I', APPLIER, lp, base, rp],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = proc.stdout.decode('utf-8', 'replace')
    problems = []
    if proc.returncode != expect_exit:
        problems.append('exit %d, expected %d' % (proc.returncode, expect_exit))
    report = None
    if not report_in_missing_folder:
        try:
            report = json.load(open(rp, encoding='utf-8'))
        except Exception as ex:
            problems.append('report unreadable: %s' % ex)
    else:
        if 'the report file cannot be written' not in out:
            problems.append('no report-file refusal printed')
    if report is not None:
        if expect_exit == 0:
            if report['outcome'] != 'applied':
                problems.append('outcome %r' % report['outcome'])
            if any(v is not True for v in report['checks'].values()):
                problems.append('checks %r' % report['checks'])
        else:
            if report['outcome'] != 'refused':
                problems.append('outcome %r' % report['outcome'])
            if expect_refusal and (report['refusal'] is None or expect_refusal not in report['refusal']):
                problems.append('refusal %r, expected it to contain %r' % (report['refusal'], expect_refusal))
        if expect_combined is not None and report.get('combined') != expect_combined:
            problems.append('combined %r, expected %r' % (report.get('combined'), expect_combined))
    after = snapshot(base)
    if expect_exit != 0:
        if after != before:
            problems.append('a refused run changed the base folder')
    if expect_files is not None:
        for p, text in expect_files.items():
            got = after.get(p)
            if got != text.encode('utf-8'):
                problems.append('file %s is %r, expected %r' % (p, got, text))
    print('%s  %s%s' % ('PASS' if not problems else 'FAIL', name, '' if not problems else '  ' + '; '.join(problems)))
    return not problems


def snapshot(base):
    snap = {}
    for dp, _ds, fs in os.walk(base):
        for f in fs:
            full = os.path.join(dp, f)
            snap[os.path.relpath(full, base).replace('\\', '/')] = open(full, 'rb').read()
    return snap


def main(argv):
    if len(argv) != 2:
        print(__doc__.split('\n\n')[1])
        return 2
    root = argv[1]
    if os.path.exists(root) and os.listdir(root):
        print('the scratch folder must be empty or absent')
        return 2
    os.makedirs(root, exist_ok=True)
    T = 'alpha beta gamma\ndelta\n'
    one = lambda cur, new: lst(edit(1, '**File:** `a.md`', cur, new))
    cases = [
        # --- every refusal the docstring lists ---
        ('refuse_cr_in_list', {'a.md': T}, None, 2, 'the edit list contains a carriage return',
         dict(list_bytes=one('beta', 'BETA').replace('\n', '\r\n').encode('utf-8'))),
        ('refuse_cr_in_file', {'a.md': 'alpha beta\r\n'}, one('beta', 'BETA'), 2, 'the file a.md contains a carriage return', {}),
        ('refuse_list_missing', {'a.md': T}, None, 2, 'the edit list cannot be read', {}),
        ('refuse_file_missing', {}, one('beta', 'BETA'), 2, 'the file a.md cannot be read under the base folder', {}),
        ('refuse_list_not_utf8', {'a.md': T}, None, 2, 'the edit list is not valid UTF-8',
         dict(list_bytes=one('beta', 'BETA').encode('utf-8') + b'\xff')),
        ('refuse_file_not_utf8', {'a.md': b'beta \xff\n'}, one('beta', 'BETA'), 2, 'the file a.md is not valid UTF-8', {}),
        ('refuse_no_edit', {'a.md': T}, '# nothing\n', 2, 'holds no edit', {}),
        ('refuse_number_gap', {'a.md': T}, lst(edit(1, '**File:** `a.md`', 'beta', 'B'), edit(3, '**File:** `a.md`', 'delta', 'D')),
         2, 'do not run 1, 2, 3', {}),
        ('refuse_no_file_line', {'a.md': T}, lst(edit(1, 'File: a.md', 'beta', 'B')), 2, 'has no "**File:**" line', {}),
        ('refuse_file_line_neither_form', {'a.md': T}, lst(edit(1, '**File:** a.md', 'beta', 'B')), 2, 'is of neither form', {}),
        ('refuse_unclosed_backtick', {'a.md': T}, lst(edit(1, '**File:** `a.md', 'beta', 'B')), 2, 'opens a backtick and does not close it', {}),
        ('refuse_as_edit_unknown', {'a.md': T}, lst(edit(1, '**File:** as Edit 4', 'beta', 'B')), 2, 'names no earlier edit', {}),
        ('refuse_path_empty', {'a.md': T}, lst(edit(1, '**File:** ``', 'beta', 'B')), 2, 'the file path is empty', {}),
        ('refuse_path_backslash', {'a.md': T}, lst(edit(1, '**File:** `x\\a.md`', 'beta', 'B')), 2, 'contains a backslash', {}),
        ('refuse_path_leading_slash', {'a.md': T}, lst(edit(1, '**File:** `/a.md`', 'beta', 'B')), 2, 'begins with "/"', {}),
        ('refuse_path_dotdot', {'a.md': T}, lst(edit(1, '**File:** `x/../a.md`', 'beta', 'B')), 2, 'contains a ".." part', {}),
        ('refuse_path_colon', {'a.md': T}, lst(edit(1, '**File:** `C:/a.md`', 'beta', 'B')), 2, 'contains a colon', {}),
        ('refuse_three_fences', {'a.md': T}, lst(edit(1, '**File:** `a.md`', None, None, fences=[F, 'beta', F, F, 'B'])),
         2, 'fence line(s) found, so not exactly two fenced blocks', {}),
        ('refuse_heading_inside_fence', {'a.md': T}, lst(edit(1, '**File:** `a.md`', 'beta\n## S8.', 'B\n## S8.')),
         2, 'fence line(s) found, so not exactly two fenced blocks', {}),
        ('refuse_empty_current', {'a.md': T}, one('', 'B'), 2, 'the current text is empty', {}),
        ('refuse_not_found', {'a.md': T}, one('omega', 'B'), 2, 'occurs 0 time(s)', {}),
        ('refuse_found_twice', {'a.md': 'beta beta\n'}, one('beta', 'B'), 2, 'occurs 2 time(s)', {}),
        ('refuse_found_twice_overlapping', {'a.md': 'aaa\n'}, one('aa', 'B'), 2, 'occurs 2 time(s)', {}),
        ('refuse_check_c4', {'a.md': T}, one('beta', 'beta'), 2, 'check(s) failed: C4', {}),
        ('refuse_write_failure', {'a.md': T}, one('beta', 'B'), 2, 'a changed file could not be written',
         dict(prepare=lambda base: os.makedirs(os.path.join(base, 'a.md.apply_edit_list.tmp')))),
        ('refuse_report_not_writable', {'a.md': T}, one('beta', 'B'), 2, None, dict(report_in_missing_folder=True)),
        # --- the admission of edits that build on one another, and what still holds ---
        ('chain_inside', {'a.md': 'A B C\n'},
         lst(edit(1, '**File:** `a.md`', 'B', 'X Y Z'), edit(2, '**File:** as Edit 1', 'Y', 'W')),
         0, None, dict(expect_files={'a.md': 'A X W Z C\n'}, expect_combined=[[1, 2]])),
        ('chain_across', {'a.md': 'A B C\n'},
         lst(edit(1, '**File:** `a.md`', 'B', 'X Y'), edit(2, '**File:** as Edit 1', 'Y C', 'Q')),
         0, None, dict(expect_files={'a.md': 'A X Q\n'}, expect_combined=[[1, 2]])),
        ('chain_three_and_one_apart', {'a.md': 'one\ntwo\nthree\nfour\n'},
         lst(edit(1, '**File:** `a.md`', 'two', 'two\nnote 1'), edit(2, '**File:** as Edit 1', 'note 1', 'note 1\nnote 2'),
             edit(3, '**File:** as Edit 1', 'note 2\nthree', 'note 2\nnote 3\nthree'), edit(4, '**File:** as Edit 1', 'four', 'FOUR')),
         0, None, dict(expect_files={'a.md': 'one\ntwo\nnote 1\nnote 2\nnote 3\nthree\nFOUR\n'}, expect_combined=[[1, 2, 3]])),
        ('touching_not_combined', {'a.md': 'A B C\n'},
         lst(edit(1, '**File:** `a.md`', 'B', 'XY'), edit(2, '**File:** as Edit 1', ' C', '-C')),
         0, None, dict(expect_files={'a.md': 'A XY-C\n'}, expect_combined=[])),
        ('later_edit_before_a_combined_change', {'a.md': 'A B C\n'},
         lst(edit(1, '**File:** `a.md`', 'C', 'X Y'), edit(2, '**File:** as Edit 1', 'Y', 'Z'), edit(3, '**File:** as Edit 1', 'A', 'AAA')),
         0, None, dict(expect_files={'a.md': 'AAA B X Z\n'}, expect_combined=[[1, 2]])),
        ('two_files_each_chained', {'a.md': 'A B\n', 'd/b.md': 'P Q\n'},
         lst(edit(1, '**File:** `a.md`', 'B', 'B1'), edit(2, '**File:** `d/b.md`', 'Q', 'Q1'),
             edit(3, '**File:** as Edit 1', 'B1', 'B2'), edit(4, '**File:** as Edit 2', 'Q1', 'Q2')),
         0, None, dict(expect_files={'a.md': 'A B2\n', 'd/b.md': 'P Q2\n'}, expect_combined=[[1, 3], [2, 4]])),
        ('chain_current_text_twice_still_refused', {'a.md': 'A B C\n'},
         lst(edit(1, '**File:** `a.md`', 'B', 'X X'), edit(2, '**File:** as Edit 1', 'X', 'W')),
         2, 'occurs 2 time(s)', {}),
        ('chain_undoing_to_no_change_still_refused', {'a.md': 'A B C\n'},
         lst(edit(1, '**File:** `a.md`', 'B', 'X'), edit(2, '**File:** as Edit 1', 'X', 'B')),
         2, 'check(s) failed: C4', {}),
    ]
    passed = 0
    for name, files, listing, code, refusal, extra in cases:
        extra = dict(extra)
        ok = run_case(root, name, files, listing, code, refusal,
                      expect_files=extra.pop('expect_files', None),
                      expect_combined=extra.pop('expect_combined', None), **extra)
        passed += ok
    print('%d of %d cases passed' % (passed, len(cases)))
    return 0 if passed == len(cases) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
