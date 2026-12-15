#!/usr/bin/env python3
"""R-1's check of added text: each British spelling and each bare use of a reserved word.

Ruled by R-1 of `cowork_measurement_design_phase_retrospective_2026_12_15.md` (the rulings log,
2026-12-15, 18:52); its wording adopted at 19:15 (question 3 of
`ratification_surfaces/cowork_pre_audit_cleanup_surface_2026_12_15.md`), to be written as the
standing file's section 2, item 9. The sitting that writes a wordings surface or an edit list runs
this script over the text the surface or list adds. For each hit the writer either qualifies the
word, records it as musical, or (a spelling) writes it in American English. Existing text is not
checked.

Run:
    python3 added_text_check.py <file holding only the added text>
Prints one row per hit, tab-separated: line number, kind, token, and the line with the token
marked [[ ]] (cut to 80 characters on each side). Then one count line. A hit is for the writer to
settle, so the exit status is 0 with or without hits; 2 on a usage error.

THE RESERVED WORDS. The twenty words of `docs/rules/conventions.md` lines 50 to 59. Their forms
and the rules for what counts as bare (CODE, JOINED, QUALIFIED, BARE) are those of
`records/cowork/reserved_words/remaining_words_count.py`, imported, not copied (one path, #6): its
WORDS, FORMS, pattern() and classify(). That script leaves *figure* out; this one adds it, in its
own process only, by the same form rule (the singular and the -s form) and with no qualifier,
since `conventions.md` line 71 names replacement words for figure's other sense, not a qualifier.
Only bare uses are printed (kind "reserved"). Whether a bare use is musical is not decided here.

BRITISH SPELLINGS. `docs/rules/conventions.md` line 8: American English throughout. The script
holds no dictionary. It prints the British forms of the fixed families below, each a rule of the
token's form; a British spelling outside them is not found. A token inside an inline code span is
printed too, with the kind "British (in code)", because it may be a name the writer cannot change.
  ISE   a token ending -is or -ys + e, es, ed, ing, er, ers, ation, ations or able, with at least
        two letters before -is/-ys (organised, normalisation, analyser), except the words whose
        -ise ending is also the American spelling (the endings of ISE_SAME_ENDINGS, such as
        -wise, -cise and -vise, and the words of ISE_SAME, such as premise and expertise).
        "analyses" is printed with the kind "British, or the plural of analysis"; "crises" is not
        printed.
  OUR   the base words of OUR, with any letters before or after (colour, behaviour, unfavourable).
  RE    the base words of RE, with any letters before, then nothing, s or d (centre, centimetres).
  LL    the words of LL, with any letters before, + l + ed, ing, er, ers, or or ors (modelled,
        mislabelled, counsellor).
  WORD  the single words of WORDS (grey, programme, catalogue, judgement, whilst, ...), and the
        prefixes of PREFIXES (paed-, anaesth-, haem-, ...).
  TWO   "per cent" as two words.
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "reserved_words"))
import remaining_words_count as rwc  # noqa: E402  (the counting script: its form rules, one path)

RESERVED = ["figure"] + rwc.WORDS  # conventions.md lines 50 to 59 hold all twenty
rwc.FORMS.setdefault("figure", ["figure", "figures"])

ISE = re.compile(r"^([a-z]{2,})(is|ys)(e|es|ed|ing|er|ers|ation|ations|able)$")
ISE_SAME_ENDINGS = ("wise", "cise", "vise", "prise", "oise", "aise", "chise", "uise")
ISE_SAME = {"rise", "arise", "sunrise", "moonrise", "uprise", "expertise", "advertise", "chastise",
            "mortise", "treatise", "merchandise", "paradise", "valise", "anise", "premise",
            "promise", "compromise", "demise", "surmise", "remise", "chemise", "despise", "cerise"}
OUR = ["colour", "behaviour", "favour", "honour", "neighbour", "labour", "harbour", "humour",
       "rumour", "vigour", "flavour", "odour", "armour", "endeavour", "savour", "parlour", "rigour",
       "tumour", "valour", "vapour", "clamour", "demeanour", "splendour", "ardour", "fervour",
       "candour", "saviour"]
RE = ["centre", "metre", "litre", "theatre", "fibre", "calibre", "spectre", "sombre", "lustre",
      "sabre", "meagre", "sceptre", "manoeuvre"]
LL = ["model", "label", "travel", "cancel", "signal", "level", "fuel", "total", "channel",
      "tunnel", "marshal", "counsel", "equal", "quarrel", "dial", "funnel", "panel", "parcel",
      "pencil", "spiral", "rival", "trial", "shovel", "duel", "jewel", "initial", "libel", "marvel",
      "bevel", "chisel", "grovel", "kennel", "revel", "towel", "unravel", "ravel", "swivel"]
WORDS = {"grey", "greys", "greyed", "greyer", "greyish", "programme", "programmes", "catalogue",
         "catalogues", "catalogued", "cataloguing", "analogue", "analogues", "judgement",
         "judgements", "acknowledgement", "acknowledgements", "whilst", "amongst", "learnt",
         "spelt", "spoilt", "artefact", "artefacts", "fulfil", "fulfils", "fulfilment", "enrol",
         "enrols", "enrolment", "instil", "instils", "distil", "distils", "instalment",
         "instalments", "skilful", "wilful", "jewellery", "marvellous", "woollen", "ageing",
         "orientated", "focussed", "focusses", "focussing", "benefitted", "benefitting",
         "defence", "defences", "offence", "offences", "pretence", "licence", "licences",
         "practise", "practised", "practises", "practising", "cheque", "cheques", "storey",
         "storeys", "tyre", "tyres", "mould", "moulds", "moulded", "plough", "draught",
         "aluminium", "sceptic", "sceptical", "scepticism", "sulphur", "cosy", "pyjamas",
         "aeroplane", "gaol", "kerb", "speciality", "specialities", "maths", "tonne", "tonnes"}
PREFIXES = ("paed", "anaem", "anaesth", "haem", "oesoph", "oestr", "foet", "palaeo", "mediaev",
            "encyclopaed", "orthopaed", "leukaem", "gynaec")

OUR_RE = re.compile(r"^[a-z]*(?:" + "|".join(OUR) + r")[a-z]*$")
RE_RE = re.compile(r"^[a-z]*(?:" + "|".join(RE) + r")[sd]?$")
LL_RE = re.compile(r"^[a-z]*(?:" + "|".join(LL) + r")l(?:ed|ing|er|ers|or|ors)$")
TOKEN = re.compile(r"[A-Za-z]+")
PER_CENT = re.compile(r"(?<![A-Za-z])per\s+cent(?![A-Za-z])", re.I)


def british(tok: str):
    """The kind for a British token, or None."""
    t = tok.lower()
    if t == "analyses":
        return "British, or the plural of analysis"
    if t == "crises":
        return None
    m = ISE.match(t)
    if m:
        base = m.group(1) + m.group(2) + "e"
        if not (base in ISE_SAME or base.endswith(ISE_SAME_ENDINGS)):
            return "British"
    if (t in WORDS or t.startswith(PREFIXES) or OUR_RE.match(t) or RE_RE.match(t)
            or LL_RE.match(t)):
        return "British"
    return None


def in_code(line: str, s: int, e: int) -> bool:
    return any(a < s and e <= b for a, b in rwc.code_spans(line))


def marked(line: str, s: int, e: int) -> str:
    return (line[max(0, s - 80):s] + "[[" + line[s:e] + "]]" + line[e:e + 80]).replace("\t", " ")


def check(lines):
    """Rows (line number, kind, token, marked line), in line order, then column order."""
    rows = []
    for n, line in enumerate(lines, 1):
        hits = []
        for w in RESERVED:
            for m in rwc.pattern(w).finditer(line):
                if rwc.classify(w, line, m) == "bare":
                    hits.append((m.start(), m.end(), "reserved"))
        for m in TOKEN.finditer(line):
            kind = british(m.group(0))
            if kind:
                hits.append((m.start(), m.end(), kind + (" (in code)" if in_code(line, m.start(), m.end()) else "")))
        for m in PER_CENT.finditer(line):
            hits.append((m.start(), m.end(), "British" + (" (in code)" if in_code(line, m.start(), m.end()) else "")))
        for s, e, kind in sorted(hits):
            rows.append((n, kind, line[s:e], marked(line, s, e)))
    return rows


def main() -> int:
    if len(sys.argv) != 2:
        print(next(p for p in __doc__.split("\n\n") if p.startswith("Run:")), file=sys.stderr)
        return 2
    with open(sys.argv[1], encoding="utf-8") as fh:
        lines = [l.rstrip("\r") for l in fh.read().split("\n")]
    rows = check(lines)
    for n, kind, tok, text in rows:
        print(f"{n}\t{kind}\t{tok}\t{text}")
    reserved = sum(1 for r in rows if r[1] == "reserved")
    print(f"{len(rows)} hits: {reserved} bare uses of reserved words, {len(rows) - reserved} British spellings")
    return 0


if __name__ == "__main__":
    sys.exit(main())
