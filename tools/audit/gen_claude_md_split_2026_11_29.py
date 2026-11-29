"""The CLAUDE.md split of 2026-11-29: move 29 passages word for word into CLAUDE_ARCHIVE.md.

Written by the Cowork sitting booted on entry 1306, for the dispatch
records/cc/instructions/cc_instruction_claude_md_split_2026_11_29.md, which says how it is run.

Usage (from the repository root):
    python -I tools/audit/gen_claude_md_split_2026_11_29.py --check   # does everything in memory, writes nothing
    python -I tools/audit/gen_claude_md_split_2026_11_29.py --apply   # same checks, then writes the three files

What it does, in order, and it STOPS (exit 1, nothing written) at the first failure:
  1. Refuses unless CLAUDE.md and CLAUDE_ARCHIVE.md are byte-identical to the blobs of commit d7b7756b66
     (git blob hashes computed here, compared with the two constants below).
  2. Finds each passage by its opening run and closing run (white space inside a run matches any run of
     white space). The opening run must occur exactly once in CLAUDE.md. The passage ends at the first
     match of the closing run after the opening. The passage must start and end on the lines the
     classification gives, and the passages must be in order and must not overlap.
  3. Builds the new CLAUDE.md: each passage replaced by its pointer; two added texts (the amended
     convention and the conditional read of CLAUDE_ARCHIVE.md) inserted at their places.
  4. Builds the new CLAUDE_ARCHIVE.md: the old file unchanged, then one appended section holding each
     moved passage word for word between its two marker comments.
  5. Checks both ways, from the built texts alone:
       (a) the new archive starts with the old archive, byte for byte;
       (b) the texts between the marker comments, in order, equal the removed texts, character for
           character, and there are exactly 29 of them;
       (c) the new CLAUDE.md, with each pointer replaced by its moved text and the two added texts
           removed, equals the old CLAUDE.md, byte for byte; each pointer and each added text occurs once.
  6. With --apply only: writes CLAUDE.md, CLAUDE_ARCHIVE.md and tools/audit/claude_md_split_2026_11_29.json,
     then reads the three files back from disk and repeats check 5 on what was read.
Documentation only; no algorithm is defined, decided or changed.
"""
import hashlib, json, re, sys

CLAUDE = 'CLAUDE.md'
ARCHIVE = 'CLAUDE_ARCHIVE.md'
REPORT = 'tools/audit/claude_md_split_2026_11_29.json'
BASE_COMMIT = 'd7b7756b66b6faaa063e503c84adab246610daef'
CLAUDE_BLOB = 'e644b47d53c645e3695dbf4280971cf4bab14770'
ARCHIVE_BLOB = 'bd6433803a76879ceeaed58d400e931fd094ec90'
DISPATCH = 'records/cc/instructions/cc_instruction_claude_md_split_2026_11_29.md'

SECTIONS = {'M1': 'Guiding principles', 'M2': 'The open-items register', 'M3': 'The decisions register',
            'M4': 'The session-start read block in "Build and test commands"', 'M5': 'Conventions'}

# (identifier, class, opening run, closing run, first line, last line, what the pointer says it is)
PASSAGES = [
 ("M1-1", "history", "**★ AND THE ENTRY IS D-172, ONCE (user's ruling, 2026-08-04,",
  "and had been living in the wrong document until that date.", 35, 39,
  "which register entry this principle keeps (D-172, with D-557 recorded superseded into it), and the true date of its three-clause width"),
 ("M1-2", "reason", "It was established on two cases of exactly that",
  "a comparison of a carried number against a threshold.", 77, 79,
  "the two cases this clause was established on"),
 ("M1-3", "reason", "*Why:* visible in the traces the rule governs",
  "carried forward to the capacity and pooling gate.", 106, 108,
  "the evidence for this rule in the traces it governs"),
 ("M1-4", "reason", "The laboratory states one annotator",
  "duplicate or superseded readings.", 181, 183,
  "the laboratory's answer: one annotator, no independent annotation, no duplicate or superseded readings"),
 ("M1-5", "history and reason",
  "**★ THAT PARAGRAPH REPLACED A NARROWER ONE, AND THE FORMER WORDING STANDS IN PLACE (#12;",
  "which is exactly what D-474 exists to prevent.", 202, 220,
  "the narrower paragraph the one above replaced, why it was replaced, and the two alternatives declined (user-ruled 2026-08-11; `OPEN_ITEMS.md` OI-375)"),
 ("M1-6", "reason", "Evidence for why this needs stating:",
  "`cowork_adjudication_dossier.md` Part B.", 254, 255,
  "the evidence for why this needs stating"),
 ("M2-1", "history", "*★ RULE (a) AMENDED 2026-08-17 on the user's Ruling 1 of",
  "`records/cowork/rulings/cowork_rulings_2026_08_16_preparation_return.md`).*", 338, 343,
  "rule (a) amended 2026-08-17, Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_08_17_session_start_read_sitting.md`, and how it was executed"),
 ("M2-2", "history", "*★ AND RULE (a)'s POINTER NARROWED AGAIN 2026-08-18, on the user's Ruling 3 of",
  "moved, was deleted, split or regenerated in the artifact itself; ONE clause changed.*", 345, 350,
  "rule (a)'s pointer narrowed 2026-08-18, Ruling 3 of `records/cowork/rulings/cowork_rulings_2026_08_17_ninth_return.md`, and what did not change"),
 ("M2-3", "reason", "*Why:* stated with the ruling — the apparatus is now",
  "propagates mechanically.", 400, 413,
  "the ground for this ruling, the reading declined, the costs the user accepted, and why resolving the rows outright was not available"),
 ("M2-4", "reason", "*Why the rule is worth a lettered place beside the others.*",
  "forbidding the mark in prose, which is one symptom of three.", 437, 445,
  "why this rule has a lettered place: the three faces of its one cause, why the parser stops, and the two alternatives declined"),
 ("M3-1", "reason", "*Why the granularity clause:*",
  "rather than refining.", 516, 519,
  "the strict reading declined for the granularity clause"),
 ("M3-2", "reason", "*Why (h) itself:*",
  "excludes the block along with it.", 520, 523,
  "the measured case that refutes the document-level form of (h)"),
 ("M3-3", "reason and history", "*Why:* the canonical document distinguishes the two acts",
  "preserved in D-432's provenance, #12.)*", 544, 553,
  "the evidence for (i), whose two lines are located and quoted at `tools/audit/decisions/phase1p_delegation_bar.json` → `the_defense`, and the note on the former wording, which is at D-432's provenance"),
 ("M3-4", "history", "*(Corrected on the user's ruling of 2026-08-03.",
  "in D-435's provenance, #12.)*", 568, 574,
  "the correction of (j) on 2026-08-03; the former wording is at D-435's provenance"),
 ("M3-5", "reason", "*Measured before it was applied, on the",
  "no figure is restated here (#17f, D-431).", 590, 593,
  "the measurement taken before (k) was applied, at `tools/audit/decisions/reads4_oi326_application.json`"),
 ("M3-6", "reason", "*Founding instance, and the reason the",
  "already carried at the table the adoption happened in.", 631, 634,
  "the founding instance of (m)"),
 ("M4-1", "history", "*★ `BUILD_AND_TEST.md` WAS DEMOTED",
  "`records/cowork/rulings/cowork_rulings_2026_08_16_preparation_return.md`).*", 714, 720,
  "`BUILD_AND_TEST.md` demoted to a conditional read 2026-08-17, Ruling 3 of `records/cowork/rulings/cowork_rulings_2026_08_17_session_start_read_sitting.md`, and how it was executed"),
 ("M4-2", "reason", "*★ AND `DECISIONS.md` WAS CONSIDERED FOR THE SAME TREATMENT",
  "never-work-from-memory rule's own failure shape and #19's silent-failure direction.", 722, 727,
  "`DECISIONS.md` was considered for the same demotion and ruled out; the ground"),
 ("M4-3", "history and reason", "The membership is the user's ruling of",
  "**none of them names `CLAUDE.md` itself**.", 758, 765,
  "how this membership was ruled on 2026-09-07, and that until then the whole-file read was a practice no clause of this file mandated"),
 ("M5-1", "reason", "**Founding instance:** on 2026-07-28 Cowork reasoned about note",
  "documented decision the implementation contradicts.", 1553, 1559,
  "the founding instance of 2026-07-28, where a session reasoned from its memory of the Layer-2 specification without opening it"),
 ("M5-2", "reason", "Founding instances of the",
  "boundary-tick-belongs-to-the-segment-it-starts convention — each recorded with no derivation.", 1651, 1653,
  "the three founding instances of a derivation not recorded"),
 ("M5-3", "reason", "*(First application, 2026-08-04, at",
  "no verdict is restated here, #17f, D-431.)*", 1703, 1706,
  "the first application of this test, 2026-08-04, at `OPEN_ITEMS.md` OI-332, generated at `tools/audit/decisions/true_half_reach.json`"),
 ("M5-4", "reason", "*Why, in the user's own recorded ground:*",
  "probes, not from apparatus repair.", 1734, 1737,
  "the user's recorded ground for Ruling 65"),
 ("M5-5", "reason", "Rationale: #3/#5/#13 generalized",
  "unshipped, so carrying known defects while knowledge completes costs no user anything.", 1751, 1752,
  "the reason for this ordering"),
 ("M5-6", "history", "*(Former text, preserved under #12 — recorded 2026-08-03 at phase 1u",
  "owed.\"*)*", 1789, 1804,
  "the former text of this note, recorded 2026-08-03 at phase 1u, one wave before the D-439 ratification"),
 ("M5-7", "reason", "The instance that produced the rule:",
  "neither visible from the first symptom (OI-215).", 1832, 1834,
  "the founding instance: `OPEN_ITEMS.md` OI-215, with OI-227 and OI-228"),
 ("M5-8", "reason", "Its first application is on the record: the 2026-07-05",
  "ratifications were re-presented and re-confirmed.", 1847, 1848,
  "the first application, 2026-07-05"),
 ("M5-9", "reason", "His words with the ruling:",
  "surface that should exclude a recommendation.\"*", 1893, 1894,
  "the user's words with clause 4"),
 ("M5-10", "reason", "*Evidence:* the fifty-eighth session skipped the read on that",
  "ground and counted five errors of one shape; the fifty-ninth performed it and counted one.", 1982, 1983,
  "the evidence for this ruling"),
]

def pointer(pid, cls, what):
    return f"*(★ ARCHIVED 2026-11-29 → `CLAUDE_ARCHIVE.md`, {pid} — {cls}: {what}.)*"

# Added text 1: the amended 2026-08-01 convention, inserted directly after M5-2's pointer (end of that bullet).
ADD_CONVENTION = (
    "\n  **★ AND FOR A RULE OF THIS FILE, ITS DEFENSE MAY STAND IN `CLAUDE_ARCHIVE.md` BEHIND A POINTER (2026-11-29;"
    "\n  ruling 4 of 2026-11-27, with Ruling 1 (\"1a\") of"
    "\n  `records/cowork/rulings/cowork_rulings_2026_11_29_claude_md_split_sitting.md` and Ruling 1 of"
    "\n  `records/cowork/rulings/cowork_rulings_2026_09_08_defense_satellite_sitting.md`).** For a rule of `CLAUDE.md`"
    "\n  itself, its history and its reasons (a declined alternative, an accepted cost, and the research, measurement or"
    "\n  constraint that decided it, with its evidence and founding instances) may stand word for word in"
    "\n  `CLAUDE_ARCHIVE.md`, behind a dated `★ ARCHIVED` pointer at the rule's place. The rule, its scope, every caveat a"
    "\n  session acts on, and what the rule is FOR stay here. A session that intends to change such a rule reads its"
    "\n  archived defense first."
)
# Added text 2: the conditional read of CLAUDE_ARCHIVE.md, inserted after the membership block's provenance paragraph.
ADD_READ_ANCHOR = "heading, where the amendment is recorded.\n"
ADD_READ = (
    "\n**★ AND ONE CONDITIONAL READ OF ANOTHER FILE (2026-11-29; ruling 4 of 2026-11-27 and Ruling 1 of"
    "\n`records/cowork/rulings/cowork_rulings_2026_09_08_defense_satellite_sitting.md`).** `CLAUDE_ARCHIVE.md` is read,"
    "\nat the `★ ARCHIVED` pointer a rule's place carries, by a session that intends to change that rule, or for which"
    "\nthat rule is challenged or its scope is unclear. It is not part of the session-start read.\n"
)

ARCHIVE_HEAD = (
    "\n---\n\n"
    "## The split of 2026-11-29 — histories and reasons moved out of the six session-start sections\n\n"
    "> **What moved, and under which rulings.** Ruling 4 of 2026-11-27 (as\n"
    "> `records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_sixty.md` §0 item 4 carries it), carried\n"
    "> out as ruled by Rulings 1 (\"1a\") and\n"
    "> 2 (\"2a\") of `records/cowork/rulings/cowork_rulings_2026_11_29_claude_md_split_sitting.md` and Ruling 1 of\n"
    "> `records/cowork/rulings/cowork_rulings_2026_11_29_split_speed_sitting.md`. The passages are those of\n"
    "> `ratification_surfaces/cowork_claude_md_split_classification_2026_11_29.md`, checked in\n"
    "> `ratification_surfaces/cowork_claude_md_split_check_2026_11_29.md`, and were moved by\n"
    f"> `{DISPATCH}` with `tools/audit/gen_claude_md_split_2026_11_29.py`.\n"
    f"> Each was cut from `CLAUDE.md` as it stood at commit `{BASE_COMMIT[:10]}` (blob `{CLAUDE_BLOB[:10]}`), and stands\n"
    "> below word for word between its two marker comments, in the order it stood in `CLAUDE.md`; the pointer at its\n"
    "> place names it by its identifier. The line numbers are at that blob. Nothing was edited in transit; the check,\n"
    "> both ways, is recorded in `tools/audit/claude_md_split_2026_11_29.json`. **Read when** a session intends to\n"
    "> change a rule of `CLAUDE.md`, or a rule there is challenged or its scope is unclear.\n"
)

def git_blob(b): return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()
def rx(run): return re.compile(r'\s+'.join(re.escape(w) for w in run.split()))
def stop(msg): print('STOP:', msg); sys.exit(1)
def begin(pid): return f"<!-- {pid} begin -->\n"
def end(pid): return f"\n<!-- {pid} end -->\n"

def locate(old):
    found, prev = [], -1
    for pid, cls, o, c, l1, l2, what in PASSAGES:
        om = list(rx(o).finditer(old))
        if len(om) != 1: stop(f'{pid}: opening run found {len(om)} times, not once')
        s = om[0].start()
        cm = next((m for m in rx(c).finditer(old) if m.start() > s), None)
        if cm is None: stop(f'{pid}: closing run not found after the opening')
        e = cm.end()
        a, b = old.count('\n', 0, s) + 1, old.count('\n', 0, e) + 1
        if (a, b) != (l1, l2): stop(f'{pid}: found on lines {a}-{b}, the classification gives {l1}-{l2}')
        if s <= prev: stop(f'{pid}: out of order or overlapping the passage before it')
        prev = e
        found.append(dict(pid=pid, cls=cls, what=what, start=s, end=e, l1=l1, l2=l2, text=old[s:e]))
    if len(found) != 29: stop(f'{len(found)} passages, not 29')
    return found

def build(old, old_arch, found):
    out, pos = [], 0
    for f in found:
        out.append(old[pos:f['start']]); out.append(pointer(f['pid'], f['cls'], f['what']))
        if f['pid'] == 'M5-2': out.append(ADD_CONVENTION)
        pos = f['end']
    out.append(old[pos:])
    new = ''.join(out)
    if new.count(ADD_READ_ANCHOR) != 1: stop('the anchor for the conditional read is not found once')
    i = new.index(ADD_READ_ANCHOR) + len(ADD_READ_ANCHOR)
    new = new[:i] + ADD_READ + new[i:]
    arch = [old_arch, ARCHIVE_HEAD]
    for f in found:
        sec = SECTIONS[f['pid'].split('-')[0]]
        arch.append(f"\n### {f['pid']} — {sec} — {f['cls']} — lines {f['l1']}–{f['l2']} at `{BASE_COMMIT[:10]}`\n\n")
        arch.append(begin(f['pid']) + f['text'] + end(f['pid']))
    return new, ''.join(arch)

def check_both_ways(old, old_arch, new, new_arch, found):
    if not new_arch.startswith(old_arch): stop('(a) the new archive does not start with the old archive')
    tail = new_arch[len(old_arch):]
    blocks = re.findall(r'<!-- (M\d-\d+) begin -->\n(.*?)\n<!-- \1 end -->\n', tail, flags=re.S)
    if [p for p, _ in blocks] != [f['pid'] for f in found]: stop('(b) the marker comments are not the 29 passages in order')
    for (p, txt), f in zip(blocks, found):
        if txt != f['text']: stop(f'(b) {p}: the archived text differs from the removed text')
    back = new
    for f in found:
        ptr = pointer(f['pid'], f['cls'], f['what'])
        if back.count(ptr) != 1: stop(f"(c) {f['pid']}: its pointer occurs {back.count(ptr)} times, not once")
        back = back.replace(ptr, f['text'])
    for add in (ADD_CONVENTION, ADD_READ):
        if back.count(add) != 1: stop('(c) an added text does not occur once')
        back = back.replace(add, '')
    if back != old: stop('(c) the new CLAUDE.md, with the pointers reversed and the added texts removed, differs from the old')
    return len(blocks)

def main():
    mode = sys.argv[1] if len(sys.argv) == 2 else ''
    if mode not in ('--check', '--apply'): stop('give exactly one of --check or --apply')
    ob, ab = open(CLAUDE, 'rb').read(), open(ARCHIVE, 'rb').read()
    if git_blob(ob) != CLAUDE_BLOB: stop(f'{CLAUDE} is not the blob of {BASE_COMMIT[:10]}')
    if git_blob(ab) != ARCHIVE_BLOB: stop(f'{ARCHIVE} is not the blob of {BASE_COMMIT[:10]}')
    old, old_arch = ob.decode('utf-8'), ab.decode('utf-8')
    if '\r' in old or '\r' in old_arch: stop('a carriage return was found; the script expects LF line ends')
    found = locate(old)
    new, new_arch = build(old, old_arch, found)
    n = check_both_ways(old, old_arch, new, new_arch, found)
    moved = sum(len(f['text']) for f in found)
    pointers = sum(len(pointer(f['pid'], f['cls'], f['what'])) for f in found)
    report = {
        'what': 'The CLAUDE.md split of 2026-11-29: 29 passages moved word for word to CLAUDE_ARCHIVE.md.',
        'produced_by': 'tools/audit/gen_claude_md_split_2026_11_29.py --apply', 'dispatch': DISPATCH,
        'base_commit': BASE_COMMIT, 'old_claude_md_blob': CLAUDE_BLOB, 'old_archive_blob': ARCHIVE_BLOB,
        'new_claude_md_blob': git_blob(new.encode('utf-8')), 'new_archive_blob': git_blob(new_arch.encode('utf-8')),
        'old_claude_md_characters': len(old), 'new_claude_md_characters': len(new),
        'characters_moved': moved, 'characters_of_pointers': pointers,
        'characters_added_convention_and_read': len(ADD_CONVENTION) + len(ADD_READ),
        'checks_both_ways': {'a_archive_prefix_unchanged': True, 'b_archived_texts_equal_removed_texts': n,
                             'c_reversed_claude_md_equals_old': True},
        'passages': [dict(id=f['pid'], cls=f['cls'], lines_at_base=[f['l1'], f['l2']], characters=len(f['text']),
                          sha256=hashlib.sha256(f['text'].encode('utf-8')).hexdigest()) for f in found],
    }
    print(f"all checks pass: {n} passages; moved {moved} characters; pointers {pointers}; added "
          f"{len(ADD_CONVENTION) + len(ADD_READ)}; CLAUDE.md {len(old)} -> {len(new)} characters")
    print('new CLAUDE.md blob', report['new_claude_md_blob'], '; new CLAUDE_ARCHIVE.md blob', report['new_archive_blob'])
    if mode == '--check':
        print('--check: nothing written'); return
    with open(CLAUDE, 'w', encoding='utf-8', newline='\n') as fh: fh.write(new)
    with open(ARCHIVE, 'w', encoding='utf-8', newline='\n') as fh: fh.write(new_arch)
    with open(REPORT, 'w', encoding='utf-8', newline='\n') as fh: json.dump(report, fh, indent=1, ensure_ascii=False); fh.write('\n')
    nb, nab = open(CLAUDE, 'rb').read().decode('utf-8'), open(ARCHIVE, 'rb').read().decode('utf-8')
    if nb != new or nab != new_arch: stop('what was read back from disk differs from what was built')
    check_both_ways(old, old_arch, nb, nab, found)
    print('--apply: written, read back, and checked again both ways; report at', REPORT)

if __name__ == '__main__':
    main()
