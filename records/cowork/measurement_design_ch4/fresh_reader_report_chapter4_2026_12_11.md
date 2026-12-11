# Fresh-reader report on chapter 4, 2026-12-11 (as returned, before any finding was checked)

> The report of the fresh subagent started by the Cowork sitting of 2026-12-11, 11:33 (`claude-opus-5-5`), under the
> standing file §1 item 24, given only the chapter, its cited objects and the question "is each statement supported by
> the defense and sources it cites, and is anything claimed wider than its check?". Line numbers are those of
> `cowork_derived_specification_measurement_design_2026_12_09.md` at 196,401 bytes (chapter 4 at lines 1585 to 2037,
> §C4.5 written, §C4.6 not). An untrusted draft: each finding is checked at the object before anything changes; the
> dispositions are in the chapter's §C4.6. Kept in substance, findings in the reader's order.

1. 1685-1686, 1731-1732, 1977-1978: "native analyses name an analyst and two proofreaders". Read headers of all 100
   chorale `analysis.txt` with BCMH beside: all name an analyst; 19 name two proofreaders, 51 one, 30 none (most of these
   Tymoczko as analyst). Desk simulation's five (Andrew Jones) are not typical. SUBSTANCE.
2. 1725: "The shares of M-S11 are the same in either orientation" is false: the acceptable share credits only the
   reference side's alternatives (M-S33 (b)); the applied-target share is graded only where the reference has a target
   (M-S24 (d), M-S14); M-S16 (d) is asymmetric (unreadable ground-truth label left out, unreadable other side counted as
   disagreement). These also need both orientations. SUBSTANCE.
3. 1640-1654 against 1720-1730 and 1829-1830: M-S31 says one side is graded "exactly" as the analysis is, falsifier
   bars any other crediting; M-S33 (b) switches off M-S15 (a) inside a pair while M-S33 (d) keeps it for the analysis
   (credited with either annotator). M-S38 (a) pairs the analysis's value with the compared side's "with the same
   reference side" without requiring the analysis's acceptable share to leave out the compared side's readings: not
   like for like; an analysis copying BCMH scores 100 %. SUBSTANCE (contradiction).
4. 1799: "No rule of ours flags, discounts or leaves out a passage (ruling 10:40)": the ruling says "flags or
   discounts"; "leaves out" added, and as an absolute it contradicts M-S16 (c), (d) and M-S35 (b)'s "is not graded
   (M-S16 (c))". §C4.5 item 4 (1985-1986) repeats it, labelled [reading]. WIDTH, contradiction.
5. 1663-1664, 1690-1697: M-S32 (b) grades the original where held; the DCML originals are held
   (`tools/dcml/mozart_piano_sonatas/harmonies/K279-1.harmonies.tsv`, `tools/dcml/beethoven_piano_sonatas/harmonies/01-1.harmonies.tsv`),
   yet pairs 3 and 4 describe only the converted files. SUBSTANCE (omission).
6. 1667-1669, 1937-1938: TAVERN conversion described as "beats adjusted, time-signature changes removed"; that note is in
   K025's files only. Across 54 TAVERN files the `Note:` lines also record label replacements ("replaced unsupported
   'Cto7/V' with 'viio7/V'", 14 lines), "moved modulation to Bb earlier" (2), "V-V7 simplified to V7" (2), moved time
   signatures. Bears on M-S39 on TAVERN. SUBSTANCE / WIDTH.
7. 1875-1877: "the two documents agree on what a pivot is ... differ only on whether `||` may stand inside one": in the
   guide `||` occurs only at lines 95-96, as a pivot marker, no pivot shown without it, no phrase meaning; unlabelled
   inference; conflicts with M-S3's kept defense (234-235) "differ ... on the meaning of `||`". WIDTH, contradiction.
8. 1890: "or at the end of a measure's line, it marks a phrase boundary": paper §2.4 shows only before a beat token; the
   guide lacks it; desk simulation's places are before a beat token. The corpus has 3,393 lines ending in `||` (git
   grep), not cited. WIDTH.
9. 1889 against 1900-1902, and 1636: amended M-S3 (e) makes any `||` between two numerals with no beat token part of a
   pivot; amended M-S28 (f) also needs a new key token. Corpus cases between: `m4 V || V`, `m21 I || I`,
   `m46 I || V/IV`; and `m64 || v6 b3 iv6` (`||` opens the line, none of M-S3 (e)'s places). SUBSTANCE (gap, few cases).
10. 1775, 1983-1984: "found it so on five chorales": desk simulation §1 staged full-texture sources for 001-003 only;
    §3 (a): 004 and 005 "read off the two annotations only"; its finding 4 says five. WIDTH.
11. 1716-1717, 1728: "the annotation M-S10 names in advance": M-S10 (420-422) requires one named but names none; §C1.4
    item 3 (488-492) says the file is not stated; M-S33 (a) does the naming; "the gate's existing source" (1732) draws
    on today's design, outside the declared reads, unlabelled. SUBSTANCE / WIDTH.
12. 1826-1846: OI-179 228-234 (and M-S32 (c)'s defense) owe validation before a proxy value "bounds a residual"; M-S38
    (b), (c) read residuals against the chorale ceiling with no such precondition. "Never irreducible" is wider than
    #21 (guiding_principles line 133) and M-S10's falsifier (441-442), which expect irreducible verdicts read against
    the measured ceiling; the narrowing is undeclared. SUBSTANCE (tension).
13. 1995-2003: "two of the draft's tests are not stated": the draft's §4 lists five; reproduction check and the tool's
    commit stamp are unstated too (the writer's own search found no reproduc/hash; M-S9 (b) pins the corpus only): at
    least four of five unstated. SUBSTANCE (count).
14. 1795: "21 Beethoven and 51 Mozart movements" as sizes; the resampling unit is the work (M-S18 (a)); the census TSV
    gives 51 Mozart movements from 17 sonatas; 21 Beethoven first movements of 21 sonatas. WIDTH.
15. 1735-1736, 1885-1888: desk simulation §5 finding 1 asks that BCMH's `**harm` spines be read under a pinned reading
    (`V(64)`, `%`, inline key prefixes); no statement pins it; M-S3 (e) covers DCML and RomanText only; M-S35 (a)
    borrows M-S3 (a). SUBSTANCE (gap).
16. 1812: "as declared bounds": §0 (line 120) and #24 define a declared bound as a condition not establishable at an
    inspectable object; repertoire, conversion and reduction are established at headers. WORDING (defined term).
17. 1635 against 1672-1673, 1732, 1971: terms-table **source** = an annotation's origin, also used for a document and
    for today's graded file. WORDING.
18. 1864: "in the chorale files of When in Rome `||` marks a phrase end": desk simulation says "in these five". WIDTH.
19. 1867: "he did not object [relayed: progress.md]": the current progress.md and the log's 2026-12-11 entries hold no
    such record. UNCHECKABLE.
20. 1880: "the atom branches at lines 719 to 830": the final else-branch 832-834 omitted; only the beat (774) and
    no-chord (799) branches stop a pivot; "not established" can be narrowed. WIDTH (minor).
21. 1666-1667: "checked there on four of five chorales": 001-003 whole, 005 to m16, 004's spine not read. WIDTH (minor).
22. 1682-1684: 27 sets, 17/10, 1765-1810 are on p. 730, not 731; "18 sets each" [reading] is stated on p. 731. WORDING.
23. 2022-2024: clause (iii) "no self-annotation" is about our outputs; the rule bearing on OQ-M8 is line 180. WIDTH.
24. 1974-1976: "none of the four asked about the native analyses [checked: 133-141]": those lines are the answers, not
    the questions; the re-ask's two further questions (302-312) not mentioned. WIDTH (minor).
25. 1620: "M-S34 ... is put to the user" stale (ruled 11:30). WORDING (staleness).
26. 1965: "counts the same 100 folders [checked: its summary]": the summary gives a count, not which folders. WIDTH.
27. Reserved words, non-musical, unqualified: *figure(s)* ~53 (first 1595, 1622); *interval* 1791, 1793, 1794, 1809,
    1831, 1833; *note* 1649, 1687, 1757, 1820, 1841; *part* 1594, 1674, 1736, and "part of a pivot" 1636, 1889, 1893;
    *measure* 1839; *rest* 1807 (1699 the paper's); *stem* 1962 (quoting the draft).

On §C4.3: the pivot definition follows from §2.2 and music21 900-922, 1612-1628; the phrase reading before a beat token
from §2.4; not covered: the end-of-line clause (8), "agree" (7), the case without key token (9). Nothing changes the
analysis's algorithm, but the M-S28 (f) amendment changes the measurement (side-by-side pivots now give contested spans
and a placed key change), which its "Algorithm: none" line does not say.

Checked and found to match (the reader's list): census summary counts; the Corelli, K025, K279/1 and Op002_No1/1
headers; TAVERN p. 731; Dilemmadata Figure 1 and §2.3; RomanText 2019 §2.2, §2.4, Figure 1; guide 95-96; music21
900-922, 1612-1628; OI-179 lines 7, 97-98, 133-141, 167-175, 183-188, 228-234, 254-257, 261-264; the draft §1-§6;
gate policy 180-192, 268-271, 393; rulings of 10:40, 10:41, 11:30; BCMH 100 files, chorale 002 `V(64)` vs `Cad64` (m4,
m12); git grep `analysis_BCMH` 5 files; §C4.3's former wordings; desk simulation's nine pivots, 002 m1, chorale 003,
the `||` places; standing file §4 item 3.
