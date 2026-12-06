# The check of Codex's research-file survey and sorting check, at the files (2026-12-03)

> **What this is.** The check that entry 1440 §3 item 1 asks for, made by the Cowork sitting booted on that entry,
> before anything rests on Codex's output (#19). Codex's output is in
> `reading_pass/external_drafts/codex_research_file_survey_2026_12_03/` and is unchanged by this check. **[checked]**
> means read at the file by this sitting; **[reading]** means this sitting's judgment, open to the user.
>
> **No algorithm is defined, decided or changed here.** Nothing in this file corrects the sorting file or the ledger;
> the corrections owed are listed in §4.

## 1. Did both tasks finish?

- **Task 1, the survey:** `survey_progress.md` carries "Task 1 complete", 555 of 555 rows; written by Sol 6.2 at
  medium effort by its own account, which says the chat could not confirm the variant [checked].
- **Task 2, the sorting check:** `sorting_check_progress.md` carries "Task 2 complete", 203 of 203 lines, 24
  disagreements; Astra 6.2 High by its own account [checked].

## 2. The survey table

**What was checked mechanically, on all 555 rows** [checked]: the table has 9 columns on every row and numbers 1 to
555 without a gap; its 555 paths are exactly the ledger's "not yet covered" rows, in the ledger's order; the identifier
list Codex matched against has the ledger's 163 entries; the counts per kind and per answer in the progress file
equal the table's.

**A random sample of 20 rows** (seed 1440; rows 15, 22, 24, 35, 143, 160, 164, 171, 190, 219, 241, 269, 283, 300, 345,
349, 368, 399, 477, 527), each checked at the research file [checked]: every quotation stands word for word at the line
the row gives; every identifier list equals an independent re-run of the match the instruction defines; the kind and
the papers named fit every file read. **The sample's size, judged:** 20 rows find a systematic fault in quotations,
line numbers or matching; they cannot certify each of the 555 rows' judgments [reading].

**What holds against the table** [checked]:
- No row puts its quotation in double quotes, against the instruction's form (§4.3). Harmless: each is located by line.
- The progress file's three corrections hold, and the table was not updated with them: row 1's quotation is at line
  41, not 43; rows 444 and 446 are byte-identical to rows 338 and 356 but are still kinded "full text of a paper".
- **"yes" in `proposes_or_decides` does not mean the research proposes something.** All 45 rows kinded "full text of
  a paper" answer "yes" because the paper itself proposes its method; and many one-paper summaries answer "yes" for a
  reading direction the summary gives. The count of 429 "yes" is not a count of the research's own proposals
  [reading].

**The rows kinded "full text of a paper", all 45 checked** [checked]: each opens with a paper's own title page (title,
authors, venue); 42 carry an abstract and 43 a reference list; all are `.txt` outside `external_documents/` and
`all_extracted/` (32 under `scratch/`, 8 under `temp_pdfs/`, 5 under `reading_pass/`). Rows 444 and 446 are the
duplicates above. **Three more rows are a paper's own text in part, kinded "one-paper summary or extract"**: row 516
(`scratch/masada_references.txt`, Masada and Bunescu's bibliography and appendices) and rows 532 and 533
(`scratch/section_5_3_8.txt`, `scratch/section_6_4_5.txt`, sections of Granroth-Wilding's thesis); the lines tested
were found word for word in the full texts the survey also lists. So 48 of the 555 listed files are papers' texts, and
46 distinct texts once the two duplicates are counted once [checked].

## 3. The 24 disagreements of the sorting check

Each was checked at the sorting line, the research row and our statement. All 24 sorting lines are quoted correctly
[checked].

**Holds, and changes what the line says or where it points (5)** [checked at the sources named]:
1. **Batch 1, T27 (b).** OQ-L2-9 is ANSWERED (the L2 file, beside OQ-L2-9: L1 publishes no note-to-note link inside a
   chordal voice, and the elaboration term is inactive there). The line's class "Candidate answer" is wrong; the
   research's lookups meet a rule of ours, not an open question [reading: which class replaces it].
2. **Batch 1, T30 (b).** The tie order is declared beside L2-S43 ("fewer spans first, then the earlier boundary
   sequence, then a fixed order of the readings' contents"), as this side's derivation from D-565; only the fixed
   order over the note assignments is left open. The line's "a statement that leaves its tie rule undeclared" is false.
3. **Batch 6, NC-04 (b).** L2-S38's and L3-S14's Defense says a shipped value is fitted "only on public-domain, CC0 and
   CC-BY music" (D-292). The word "only" settles that MIT or GPLv3 music does not enter a shipped fit; what the two
   statements leave open is that their Falsifier would not catch it. The line's question is answered as worded
   [reading: whether a question remains, about the Falsifier or about widening D-292].
4. **Batch 1, T19.** `FRAMEWORK.md` §3.3 says the analysis does not depend "on any preset a user may have chosen". The
   line's "no mention in L2 or `FRAMEWORK.md`" is false; §3.3 grounds the line's Confirmation instead.
5. **Batch 1, T3 (b)** [reading]. Beside L2-S10, the ruling of 2026-10-07 declined "Alternative C (a weighed-spelling
   cost …)" and left the enharmonic allowance to the closure measurement OQ-L2-1. The research's prior over spelling
   alternatives resembles that declined alternative; the line names neither the ruling nor the decline.

**Holds, a qualifier or condition dropped from a quotation or paraphrase (14)** [checked]: T5 (L2-S12 and L2-S32's
"metric-weighted forms" already use metric evidence in two terms, so the line's question is partly answered by our
method [reading]); T28 (L2-S2's named ruling applies to a reading type "some analyst writes"); L2-04 (b) (L2-S36's
bound protects only readings "whose final candidate score could exceed a kept reading's"); L2-09 (b) and C5 (a) (the
single method is "selected on development data", not "best"); L2-12 (the "alternative" status is dropped); L2-20
("Unless calibrated" is dropped); NC-03 (a) (57 is the work list's count; the archive's contents are not inspected);
NC-07 (the grammar generates the labels; two `music21` derivations decide which are kept); NC-10 (b) (the research's
"never" has an exception for a separately documented descriptive annotation); SEILS (the register says "do not
currently fill a priority … gap"); #154 Willingham (an aligned source "has yet to be established", not "no aligned
source"); PRIMA (the register calls them MIDI, not performance MIDI; the line's conclusion, outside our layers, stands);
BS-1 (a) (only the Bach test gives an expected result; the Chopin and Beethoven tests describe textures).

**Does not hold (5)** [checked; reading where marked]:
- **Batch 1, T21 (a).** P-X0's frozen specification §3.3 constrains its fitted parameter values themselves
  (`a(o) ≥ b(o)`, `I_rel ≥ 0`), so "a sign constraint on a fitted weight" is true of the research.
- **Batch 1, T27 (a).** The chordal exception Codex names is the subject of line (b) beside it.
- **Batch 3, L2-08** [reading]. "Cut-off" is a fair paraphrase of the registry's "tail mass … and search bounds".
- **Batch 5, S3.** The line's identifiers are the ledger's interface contracts leaving L0 or L1, marked as a reading;
  that S7 uses I-05 to I-07 does not bear on which contracts "L0/L1 contracts" names.
- **Batch 6, Auto_NCT.** The line already marks its claim a reading; it rests on the entry's name only, which is worth
  knowing but is not an error of the line.

**What this check does not cover:** the 179 lines Codex agreed with are not checked by this sitting; Codex's
agreement is an untrusted source, not a verification [reading].

## 4. What is owed from this check

- The 19 sorting lines that §3 says hold are corrected in `reading_pass/research_sorting.md`, each with its former
  wording kept beside it, by a later sitting; the five of the first list change a class or a destination and are
  settled from the record first, put to the user only where a real choice remains [reading].
- The survey's judgments may be used as pointers for the sorting's later batches, never as evidence; a row is read at
  its file before anything rests on it.

*Written 2026-12-03 by the Cowork sitting booted on handoff entry 1440 (model `claude-opus-5-5`).*
