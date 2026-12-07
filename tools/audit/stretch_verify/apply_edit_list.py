"""Apply an edit list (one family ruling's edits) to the files under a base folder.

Usage: python3 -I apply_edit_list.py <edit list> <base folder> <report file>

ESTABLISHED by the Cowork verification of its pilot, recorded in
records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_five.md §2,
within the bound stated there (README, "The applier"). The refusal of a colon in a path was
added in the first applier run (2026-11-30; made by its second run, commit d048d8c540, its first run
having stopped before this change); it rests on that run's negative test and on the
Cowork verification of that run (#19).
(Former wording, kept (#12): "NOT YET ESTABLISHED (README, "The applier"): nothing may rest on
this script until a Cowork sitting has verified its pilot (#19).")
The admission of edits that build on one another (WHAT IT DOES, its second paragraph) was added on
Ruling 1 of records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md by the
run of records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md, with its
tests in test_apply_edit_list.py. It is NOT YET ESTABLISHED: nothing may rest on it until a Cowork
sitting has verified that run at the objects (#19).

THE EDIT-LIST FORMAT IT READS
  The edit list is read as UTF-8 text with line feeds only.
  An edit begins at a line that starts "### Edit <number> — " and ends just before the next
  line that starts "### " or "## ", or at the end of the file. The numbers must run 1, 2, 3, ...
  in file order without a gap.
  In each edit, the first line that starts "**File:**" names the file the edit changes:
    - "**File:** `<path>` ..." : the text between the first two backticks is the path, and the
      rest of the line is ignored;
    - "**File:** as Edit <number> ..." : the same path as that earlier edit.
  A path is relative to the base folder, uses forward slashes, does not start with "/", and has
  no ".." part, no backslash and no colon (so no Windows drive prefix such as "C:").
  In each edit a fence is a line that is exactly four backticks. There must be exactly two
  fenced blocks: the first is the CURRENT TEXT, the second is the NEW TEXT. A block's text is
  the lines between its fences joined by line feeds, with no line feed after the last line.
  Every other line (the header, any prose) is not read.

WHAT IT DOES
  Each named file is read under the base folder as UTF-8. The edits are applied in number
  order, each to its file's text as it stands after the earlier edits: the one occurrence of
  the current text is replaced by the new text, and the 1-based line number where the current
  text began is recorded.
  An edit whose current text lies inside, or across, new text that earlier edits of the same run
  placed in the same file is admitted: the edits concerned become one combined change, whose
  current text is the stretch of the file's text before the run that they replace together, and
  whose new text is what stands there after this edit. Each edit's own current text must still
  occur exactly once in its turn. A change is an edit that was not combined, or a combined change.
  Before anything is written it checks:
    C1 each change's new text stands in the final text of its file at the place the change put it;
    C2 replacing every change's new text by its current text, the last in the file first, gives
       back the file's text before any edit, character for character;
    C3 each file's length after equals its length before plus, over its changes, the length of
       the new text minus the length of the current text, in characters;
    C4 the files changed are exactly the files the edits name.
  Only then does it write each changed file, as UTF-8 with line feeds, and the report.

WHAT IT REFUSES (the whole list; a refusal changes no file under the base folder and writes
only the report, except as LIMITS below states: two cases where files can be changed although
the run does not end "applied", and cases where temporary files can be left behind)
  - a carriage return anywhere in the edit list or in a named file;
  - an edit list or a named file that is missing or is not valid UTF-8;
  - an edit list with no edit, or edit numbers that do not run 1, 2, 3, ... without a gap;
  - an edit with no "**File:**" line, a "**File:**" line of neither form, an unclosed
    backtick, an "as Edit <number>" that names no earlier edit, or a path that breaks the
    rules above;
  - an edit without exactly two fenced blocks, or with an empty current text;
  - a current text that occurs other than exactly once (overlapping occurrences counted) in
    its file's text at the time it is applied;
  - any of the checks C1 to C4 failing;
  - any other error while reading, applying or writing.

LIMITS (not closed in code; stated so that nothing above claims more than the code does)
  - If moving the changed files into place fails after one or more has been moved, the files
    already moved stay changed, the temporary files not yet moved (named
    "<file>.apply_edit_list.tmp") stay beside their files, and the run ends "refused" with an
    unexpected error; the report then shows "after" as null for every file, although some
    were written.
  - If writing the report fails after the files were moved into place, the files stay
    changed; the run prints that the report could not be written and exits 2.
  - Temporary files can be left behind with no file changed: if the first move into place
    fails, every temporary file stays; and if writing a temporary file fails, the temporary
    files written before it are removed, a removal that fails is not reported, and the
    temporary file whose writing failed, if it was created, is not removed.
  So a run that exits 2 is followed by a check of the working tree for changed files and for
  files named "<file>.apply_edit_list.tmp".

THE REPORT (JSON, UTF-8), written in every outcome
  edit_list   : the path as given, its git blob identity (SHA-1 of "blob <size>", a zero byte,
                then the bytes) and its size in bytes;
  base_folder : as given;
  outcome     : "applied" or "refused"; refusal: the reason in plain words, or null;
  files       : per file, its path, and before and after: blob identity, size in bytes and
                number of line feeds ("after" is null when the list is refused: nothing is
                written);
  edits       : per edit, its number, its file, the line counts of its current and new texts,
                the occurrence count found and the line number recorded (null where the run
                stopped before reaching that edit), and combined_with: the earlier edits it was
                combined with in its turn (empty when none);
  combined    : each combined change as the list of its edit numbers, or null when the run stopped
                before the checks;
  checks      : C1 to C4, each true or false, or null when the run stopped before the checks.
It also prints one line per edit, one line per file, then the outcome. The report file is tested
for writing before anything else is done, and written before anything is printed.

EXIT CODES: 0 when applied; 2 when refused (1 is not used).
"""
import sys, os, re, json, hashlib

EDIT_HEAD = re.compile(r'^### Edit (\d+) — ')
AS_EDIT = re.compile(r'^\*\*File:\*\* as Edit (\d+)\b')
FENCE = '````'
FILE_PREFIX = '**File:**'
FILE_PREFIX_SP = '**File:** '


class Refusal(Exception):
    pass


def blob_id(data):
    return hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()


def describe(data):
    return {'blob': blob_id(data), 'size': len(data), 'line_feeds': data.count(b'\n')}


def decode_utf8(data, what):
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError as e:
        raise Refusal('%s is not valid UTF-8 (%s)' % (what, e))
    if '\r' in text:
        raise Refusal('%s contains a carriage return' % what)
    return text


def check_path(path, number):
    if path == '':
        raise Refusal('Edit %d: the file path is empty' % number)
    if '\\' in path:
        raise Refusal('Edit %d: the file path %r contains a backslash' % (number, path))
    if path.startswith('/'):
        raise Refusal('Edit %d: the file path %r begins with "/"' % (number, path))
    if '..' in path.split('/'):
        raise Refusal('Edit %d: the file path %r contains a ".." part' % (number, path))
    if ':' in path:
        raise Refusal('Edit %d: the file path %r contains a colon (a Windows drive prefix such as "C:" is refused)'
                      % (number, path))


def parse_edit_list(text):
    lines = text.split('\n')
    starts = []
    for i, line in enumerate(lines):
        m = EDIT_HEAD.match(line)
        if m:
            starts.append((i, int(m.group(1))))
    if not starts:
        raise Refusal('the edit list holds no edit (no line beginning "### Edit <number> — ")')
    numbers = [n for _, n in starts]
    if numbers != list(range(1, len(numbers) + 1)):
        raise Refusal('the edit numbers do not run 1, 2, 3, ... without a gap: %s' % numbers)
    edits = []
    paths = {}
    for i, number in starts:
        j = i + 1
        while j < len(lines) and not (lines[j].startswith('### ') or lines[j].startswith('## ')):
            j += 1
        body = lines[i + 1:j]
        # F3: the file
        file_lines = [l for l in body if l.startswith(FILE_PREFIX)]
        if not file_lines:
            raise Refusal('Edit %d has no "**File:**" line' % number)
        fl = file_lines[0]
        rest = fl[len(FILE_PREFIX_SP):] if fl.startswith(FILE_PREFIX_SP) else None
        m = AS_EDIT.match(fl)
        if rest is not None and rest.startswith('`'):
            close = rest.find('`', 1)
            if close < 0:
                raise Refusal('Edit %d: the "**File:**" line opens a backtick and does not close it' % number)
            path = rest[1:close]
        elif m:
            ref = int(m.group(1))
            if ref not in paths:
                raise Refusal('Edit %d: "**File:** as Edit %d" names no earlier edit' % (number, ref))
            path = paths[ref]
        else:
            raise Refusal('Edit %d: the "**File:**" line is of neither form: %r' % (number, fl))
        check_path(path, number)
        paths[number] = path
        # F4: the two fenced blocks
        fences = [k for k, l in enumerate(body) if l == FENCE]
        if len(fences) != 4:
            raise Refusal('Edit %d: %d fence line(s) found, so not exactly two fenced blocks' % (number, len(fences)))
        cur_lines = body[fences[0] + 1:fences[1]]
        new_lines = body[fences[2] + 1:fences[3]]
        cur = '\n'.join(cur_lines)
        new = '\n'.join(new_lines)
        if cur == '':
            raise Refusal('Edit %d: the current text is empty' % number)
        edits.append({'number': number, 'file': path, 'current': cur, 'new': new,
                      'current_lines': len(cur_lines), 'new_lines': len(new_lines)})
    return edits


def count_overlapping(text, sub):
    n = 0
    k = text.find(sub)
    first = k
    while k >= 0:
        n += 1
        k = text.find(sub, k + 1)
    return n, first


def run(edit_list_path, base, report):
    try:
        raw = open(edit_list_path, 'rb').read()
    except OSError as e:
        raise Refusal('the edit list cannot be read (%s)' % e)
    report['edit_list'].update({'blob': blob_id(raw), 'size': len(raw)})
    text = decode_utf8(raw, 'the edit list')
    edits = parse_edit_list(text)
    for e in edits:
        report['edits'].append({'number': e['number'], 'file': e['file'],
                                'current_text_lines': e['current_lines'],
                                'new_text_lines': e['new_lines'],
                                'occurrences': None, 'line': None, 'combined_with': []})
    # A1: read every named file
    order = []
    files = {}
    for e in edits:
        p = e['file']
        if p in files:
            continue
        full = os.path.join(base, *p.split('/'))
        try:
            data = open(full, 'rb').read()
        except OSError as ex:
            raise Refusal('the file %s cannot be read under the base folder (%s)' % (p, ex))
        t = decode_utf8(data, 'the file %s' % p)
        files[p] = {'full': full, 'before_bytes': data, 'original': t, 'text': t, 'placements': []}
        order.append(p)
        report['files'].append({'path': p, 'before': describe(data), 'after': None})
    # A2 to A5: apply in number order
    for e, rep in zip(edits, report['edits']):
        f = files[e['file']]
        t = f['text']
        cur, new = e['current'], e['new']
        n, idx = count_overlapping(t, cur)
        rep['occurrences'] = n
        if n != 1:
            raise Refusal('Edit %d: the current text occurs %d time(s) in %s, not exactly once'
                          % (e['number'], n, e['file']))
        end = idx + len(cur)
        # the earlier placements in this file whose new text this edit's current text lies inside or across
        hit = [p for p in f['placements']
               if max(idx, p['start']) < min(end, p['start'] + len(p['new']))
               or (len(p['new']) == 0 and idx < p['start'] < end)]
        rep['line'] = t.count('\n', 0, idx) + 1
        f['text'] = t[:idx] + new + t[end:]
        delta = len(new) - len(cur)
        if hit:
            # one combined change: the span [a, b) of the text before this edit that covers this edit's current
            # text and every placement it touches, measured back to the file's text before the run
            a = min([idx] + [p['start'] for p in hit])
            b = max([end] + [p['start'] + len(p['new']) for p in hit])
            for p in f['placements']:
                if any(p is q for q in hit):
                    continue
                if not (p['start'] + len(p['new']) <= a or p['start'] >= b):
                    raise Refusal('Edit %d: internal position error against Edit %d' % (e['number'], p['number']))
            before_run = t[a:b]
            for p in sorted(hit, key=lambda q: q['start'], reverse=True):
                s = p['start'] - a
                before_run = before_run[:s] + p['current'] + before_run[s + len(p['new']):]
            numbers = sorted([e['number']] + [n for p in hit for n in p['numbers']])
            f['placements'] = [p for p in f['placements'] if not any(p is q for q in hit)]
            placed = {'number': e['number'], 'numbers': numbers, 'start': a, 'current': before_run,
                      'new': f['text'][a:b + delta]}
            rep['combined_with'] = [n for n in numbers if n != e['number']]
        else:
            a, b = idx, end
            placed = {'number': e['number'], 'numbers': [e['number']], 'start': idx, 'current': cur, 'new': new}
        for p in f['placements']:
            if p['start'] + len(p['new']) <= a:
                continue
            if p['start'] >= b:
                p['start'] += delta
            else:
                raise Refusal('Edit %d: internal position error against Edit %d' % (e['number'], p['number']))
        f['placements'].append(placed)
    # C1 to C4
    c1 = all(f['text'][p['start']:p['start'] + len(p['new'])] == p['new']
             for f in files.values() for p in f['placements'])
    c2 = True
    for f in files.values():
        t = f['text']
        for p in sorted(f['placements'], key=lambda q: q['start'], reverse=True):
            t = t[:p['start']] + p['current'] + t[p['start'] + len(p['new']):]
        if t != f['original']:
            c2 = False
    c3 = all(len(f['text']) == len(f['original']) +
             sum(len(p['new']) - len(p['current']) for p in f['placements'])
             for f in files.values())
    changed = set(p for p, f in files.items() if f['text'] != f['original'])
    c4 = changed == set(files)
    report['combined'] = [p['numbers'] for f in files.values() for p in f['placements'] if len(p['numbers']) > 1]
    report['checks'] = {'C1': c1, 'C2': c2, 'C3': c3, 'C4': c4}
    failed = [k for k, v in report['checks'].items() if not v]
    if failed:
        raise Refusal('check(s) failed: %s' % ', '.join(failed))
    # write: every file to a temporary name first, then all moved into place
    outs = {p: files[p]['text'].encode('utf-8') for p in order}
    temps = []
    try:
        for p in order:
            tmp = files[p]['full'] + '.apply_edit_list.tmp'
            with open(tmp, 'wb') as fh:
                fh.write(outs[p])
            temps.append((tmp, files[p]['full']))
    except OSError as ex:
        for tmp, _ in temps:
            try:
                os.remove(tmp)
            except OSError:
                pass
        raise Refusal('a changed file could not be written (%s); nothing was moved into place' % ex)
    for tmp, full in temps:
        os.replace(tmp, full)
    for rf in report['files']:
        rf['after'] = describe(outs[rf['path']])


def main(argv):
    if len(argv) != 4:
        print(__doc__.split('\n\n')[0])
        print('Usage: python3 -I apply_edit_list.py <edit list> <base folder> <report file>')
        return 2
    edit_list_path, base, report_path = argv[1:4]
    report = {'edit_list': {'path': edit_list_path, 'blob': None, 'size': None},
              'base_folder': base, 'outcome': None, 'refusal': None,
              'files': [], 'edits': [], 'combined': None,
              'checks': {'C1': None, 'C2': None, 'C3': None, 'C4': None}}
    # the report file must be writable before any file under the base folder can be written
    try:
        with open(report_path, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write('')
    except OSError as ex:
        print('refused: the report file cannot be written (%s); nothing was done' % ex)
        return 2
    try:
        run(edit_list_path, base, report)
        report['outcome'] = 'applied'
    except Refusal as r:
        report['outcome'] = 'refused'
        report['refusal'] = str(r)
    except Exception as ex:  # any other error is a refusal too, surfaced with its type
        report['outcome'] = 'refused'
        report['refusal'] = 'unexpected error: %s: %s' % (type(ex).__name__, ex)
    if report['outcome'] == 'refused':
        for rf in report['files']:
            rf['after'] = None
    # the report is written before anything is printed, so that a console unable to show a
    # character cannot stop it being written; printing then replaces such a character
    try:
        with open(report_path, 'w', encoding='utf-8', newline='\n') as fh:
            json.dump(report, fh, ensure_ascii=False, indent=1)
            fh.write('\n')
        report_written = True
    except OSError as ex:
        report_written = False
        report_error = str(ex)
    try:
        sys.stdout.reconfigure(errors='backslashreplace')
    except (AttributeError, ValueError):
        pass
    for e in report['edits']:
        print('edit %d  %s  lines %d -> %d  occurrences %s  at line %s'
              % (e['number'], e['file'], e['current_text_lines'], e['new_text_lines'],
                 e['occurrences'], e['line']))
    for f in report['files']:
        b, a = f['before'], f['after']
        print('file %s  before %s %d bytes %d LF  after %s'
              % (f['path'], b['blob'], b['size'], b['line_feeds'],
                 'unwritten' if a is None else '%s %d bytes %d LF' % (a['blob'], a['size'], a['line_feeds'])))
    print('checks', ' '.join('%s=%s' % kv for kv in report['checks'].items()))
    print('outcome', report['outcome'] + ('' if report['refusal'] is None else ': ' + report['refusal']))
    if not report_written:
        print('the report could not be written: %s' % report_error)
        return 2
    return 0 if report['outcome'] == 'applied' else 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
