#!/usr/bin/env python3
"""The audit's second pass (P8, the catalogue sweep) over the third portion (L3): the MECHANICAL catalogue types.

Written 2026-12-19 by Claude Code for `records/cc/instructions/cc_instruction_audit_pass2_portion3_2026_12_19.md`
(§4, the sweep piece), modeled on the second portion's `p2_pass2_sweep.py` and with its guarantees. One script for the
seven types the instruction classes MECHANICAL (DT-3, DT-4, DT-5, DT-12, DT-16, DT-26, DT-27). It decides nothing: it
lists candidates, reconciles counts, and writes the dispositions its author recorded after reading the candidates.

What it does, at <commit> only (never the working tree):
  * reads the portion's 1,179 rows from `tools/audit/specaudit/portion3_rows.csv` with `git show`, and stops unless the
    rows' distinct `file` values are exactly the 33 paths written out below (PORTION_FILES, copied once from the row
    list at the landing commit 52e326c578), so that a changed row list stops the script;
  * the portion's exclusion is EXACT and by path: a hit anywhere in one of the 33 files is in scope, whether or not its
    line is a row's; every other hit is the remainder, derived from that same set;
  * runs every pattern with `git grep -P` over the whole tree its question concerns (`src/`, and
    `tools/batch_analyze.cpp` where the pattern concerns a caller, a writer or a reader), and re-checks every line git
    grep returns with Python's `re` (the regex written to patterns.csv); a line the two engines disagree on is a STOP;
  * a hit is one matching line; the reconciliation tree - scope == remainder is asserted per pattern;
  * every remainder hit gets a disposition: from the per-place readings (DISPOSITION_AT), else from the per-pattern
    rule for its path (RULES), else, for the reference patterns of DT-12, from a mechanical resolution of the
    referenced file in the tree at <commit>. A remainder hit with no disposition is a STOP.

Run:
    python p3_pass2_sweep.py --repo <repository> --commit <commit> --out <tables folder> --candidates <file>

Writes patterns.csv and remainder.csv into --out, and the full candidate list (scope and remainder, with each line's
text) to --candidates. EXIT STATUS: 0 when both tables are written; 2 on a usage error or a failing git command; 3 when
a pattern cannot run, the engines disagree, a reconciliation fails, the row list is not the expected one, or a
remainder hit has no disposition (the candidate list is still written, the tables are not).
"""
import argparse
import csv
import os
import re
import subprocess
import sys

ROWS = "tools/audit/specaudit/portion3_rows.csv"
OTHER_ROWS = ("tools/audit/specaudit/portion1_rows.csv", "tools/audit/specaudit/portion2_rows.csv")
N_ROWS = 1179
BATCH = "tools/batch_analyze.cpp"
A = "src/composing/analysis/"
NI = "src/notation/internal/"
PORTION_FILES = {
    A + "chord/chordanalyzer.h",
    A + "function/functioncadence.cpp", A + "function/functioncadence.h", A + "function/functionmodulation.cpp",
    A + "function/functionmodulation.h", A + "function/functionoutput.cpp", A + "function/functionoutput.h",
    A + "grouping/groupinglayer.cpp", A + "grouping/groupinglayer.h",
    A + "joint/jointdecoder.cpp", A + "joint/jointdecoder.h", A + "joint/jointnotationrecord.cpp",
    A + "joint/jointnotationrecord.h", A + "joint/jointprimitives.cpp", A + "joint/jointprimitives.h",
    A + "joint/jointrender.cpp", A + "joint/jointrender.h",
    A + "key/keymodeanalyzer.h",
    A + "progression/progressionrecognizer.cpp", A + "progression/progressionrecognizer.h",
    A + "region/sparsechordrefinement.cpp", A + "region/sparsechordrefinement.h",
    A + "section/sectionanalyzer.cpp", A + "section/sectionanalyzer.h", A + "section/sectioncadencedetection.cpp",
    A + "section/sectionrecordadapter.cpp", A + "section/sectionrecordadapter.h",
    A + "vocabulary/harmonicvocabulary.cpp", A + "vocabulary/harmonicvocabulary.h",
    "src/composing/analyzed_section.h",
    NI + "notationcomposingbridge.cpp", NI + "notationcomposingbridgehelpers.cpp", NI + "notationimplodebridge.cpp",
}
assert len(PORTION_FILES) == 33

SRC = ["src/"]
SRC_AND_BATCH = ["src/", BATCH]
# The C++ sources of src/ (a symbol reference in a C++ comment names a C++ symbol): the tree of the symbol pattern.
CXX = [":(glob)src/**/*.cpp", ":(glob)src/**/*.h"]

COMMENT = r"(//|/\*|^\s*\*)"

# (pattern id, catalogue type, regex, tree). Each regex is valid for both git grep -P and Python re.
PATTERNS = [
    # DT-3 value-copied constants: the tables and sentinel values of the portion's constant rows that a definition
    # held elsewhere fixes. The chord symbol's root-name table; the Roman-numeral tables; the key-signature option
    # table of the enharmonic tonics; the cadence vocabulary; tick-unit literals standing for Constants::DIVISION;
    # the configuration defaults restated as fallbacks; the record arm's exposure gaps; mode indices written as
    # literals; the idiom count; the cadence-vote seeds that mirror the anchor's weights.
    ("P-1", "DT-3", r"\"C\",\s*\"(Db|C#)\",\s*\"D\"", SRC),
    ("P-2", "DT-3", r"\{\s*\"I\",\s*[01]\s*\}|\"I\",\s*\"II\",\s*\"III\"|\"i\",\s*\"ii\",\s*\"iii\"", SRC),
    ("P-3", "DT-3", r"\{\s*\{?\s*7,\s*-5\s*\}|\b0,\s*-5,\s*2,\s*-3,\s*4,\s*-1\b", SRC),
    ("P-4", "DT-3", r"\"(PAC|IAC|HC|DC|PC|PHC)\"", SRC_AND_BATCH),
    ("P-5", "DT-3", r"(=|\*)\s*(480|960|1920)(\.0)?\s*[;,)]|\b(480|960|1920)(\.0)?\s*\*", SRC),
    ("P-6", "DT-3", r"\b(modeNameConfidenceThreshold|minimumDisplayDurationBeats|minKeyStabilityBeats)\(\)\s*:\s*[0-9.]+"
                    r"|^\s*:\s*(0\.35|0\.5|8\.0)\s*;|\bVal\((0\.35|0\.5|8\.0)\)"
                    r"|\bminimumDisplayDurationBeats\s*=\s*[\w:]*Fraction\(1,\s*2\)", SRC),
    ("P-7", "DT-3", r"\b(1\.055757|0\.975911)\b", SRC),
    ("P-8", "DT-3", r"\b(mi|modeIndex|modeIdx)\s*(==|!=)\s*\d+\b", SRC),
    ("P-9", "DT-3", r"\bkIdiomCount\b", SRC_AND_BATCH),
    ("P-10", "DT-3", r"\b(wBase|wPhraseBoundary|wFinalBar|kWeightBase|kWeightStructural|kWeightFinality)\s*=\s*-?\d",
     SRC),
    # DT-4 post-commit mutation sites: writes to the fields of the portion's published L3 records (the notation
    # record's chord facts and modal reading, the key areas and their region index, the cadence and pivot labels).
    ("P-11", "DT-4", r"\.\s*(chordSymbol|romanNumeral|augSixthSubType|rootSpellingLof|memberPcs|bassPerEvent|"
                     r"modalReading|keyAreaId|keyAreas)\s*(=(?!=)|\+=|\|=|\.push_back|\.emplace_back|\.clear\b)",
     SRC_AND_BATCH),
    ("P-12", "DT-4", r"\.\s*(keyFifths|confidence|label)\s*(=(?!=)|\+=)", SRC_AND_BATCH),
    # DT-5 consumer count: member reads of the portion's published derived fields whose names are distinctive (the
    # per-event bass facts, the modal reading's cells, the key areas, the cadence and pivot labels, the grouping,
    # progression, vocabulary and function outputs).
    ("P-13", "DT-5", r"(\.|->)\s*(bassPerEvent|eventIndex|spellingLof|notatedLofOffset|durationTicks|onsetCount|"
                     r"inflections|degrees|pcOffset|keyAreas|keyAreaId)\b", SRC_AND_BATCH),
    ("P-14", "DT-5", r"\b(marker|pv|pivot|m)\.\s*(label|tick)\b", SRC_AND_BATCH),
    ("P-15", "DT-5", r"(\.|->)\s*(punctuationSpans|keyAreaSpans|cadenceAlignments|schemaSpans|extensionCue|"
                     r"carriesOpenMark|structuralEndTick|codettaEndTick|closingCadenceIndex|abstainedFeatures|"
                     r"overrideContributions|harmonicSequences|priorStrength|substitutedMembers|underlyingFunction|"
                     r"voiceLeadingDefined|chromaticism|tonicVote|sixFourCollapsed|slicesReread|newTonicPc|newMinorMode)\b",
     SRC_AND_BATCH),
    # DT-12 anchors and references: file:line anchors, bare :line anchors, references to documents, scripts and data,
    # and file references in comments.
    ("P-16", "DT-12", r"[A-Za-z0-9_./-]+\.(cpp|h|py|md|json):\d+", SRC),
    ("P-17", "DT-12", r"(^|[\s(,]):\d{2,5}\b", SRC),
    ("P-18", "DT-12", r"\b[A-Za-z0-9_./-]*[A-Za-z0-9_-]\.(md|py|json)\b", SRC),
    ("P-19", "DT-12", COMMENT + r".*\b[A-Za-z0-9_]+\.(cpp|h)\b(?!:\d)", SRC),
    # The named constants (k...) and the called functions (name()) a comment refers to: each is resolved against the
    # code (not the comments) of src/ and the batch tool at the commit.
    ("P-20", "DT-12", COMMENT + r".*(\bk[A-Z][A-Za-z0-9_]*\b|\b[a-z][a-z0-9]*[A-Z][A-Za-z0-9_]*\(\))", CXX),
    # DT-16 raw score reads: the note-level reads a raw walk needs, the measure, segment and signature lookups, the
    # selection's notes, and the staff-eligibility rules applied to the raw score.
    ("P-21", "DT-16", r"->(ppitch|playTicksFraction|firstTiedNote|graceNotes|tpc1|tpc2|keySigEvent)\(\)", SRC),
    ("P-22", "DT-16", r"\b(tick2measure|tick2segment|keySigEvent)\s*\(", SRC),
    ("P-23", "DT-16", r"toChord\([^)]*\)->notes\(\)|(\.|->)noteList\(\)|\b(isChordTrackStaff|staffIsEligible)\s*\(", SRC),
    # DT-26 caller enumerations the rows, the findings, the adjudication's arm (rule 8) and the comments rest on, and
    # the comments' own completeness claims.
    ("P-24", "DT-26", r"\b(recognizeProgressions|recognise)\s*\(|\bHarmonicVocabulary\b", SRC_AND_BATCH),
    ("P-25", "DT-26", r"\bassembleGrouping\s*\(", SRC_AND_BATCH),
    ("P-26", "DT-26", r"\b(detectFunctionalCadences|cadenceTonicVote|detectAndDecideModulations|"
                      r"decideTonicizationVsModulation|modulationRecompute|assembleFunctionOutput)\s*\(", SRC_AND_BATCH),
    ("P-27", "DT-26", r"\b(groupKeyAreas|detectCadences|detectPivotChords|hasAssertiveKeyConfidence|"
                      r"analyzeSectionFromRecord|regionFromRecordSegment|chordResultFromRecordSegment)\s*\(",
     SRC_AND_BATCH),
    ("P-28", "DT-26", r"\b(jointChordSymbol|jointRenderRn|jointOursQuality|recordDiatonicToKey|recordAugSixthSubType|"
                      r"computeModalReading|assembleNotationRecord|emitImplodedChordTrack|emitHarmonicAnnotations)\s*\(",
     SRC_AND_BATCH),
    ("P-29", "DT-26", r"\b(pcKeyName|keySignatureFifths|rootSpellingLof|factorSpellingLof|diatonicDegreeForRootPc|"
                      r"chromaticRootPc)\s*\(", SRC_AND_BATCH),
    ("P-30", "DT-26", COMMENT + r".*\b(nothing (in src/ |else )?(calls|reads|consumes)|no (other |second )?"
                      r"(caller|consumer|reader|writer|copy)|only (caller|consumer|reader|writer)|"
                      r"ONE (caller|consumer|assembly|path|site|source|thresholding site|grouping definition)|"
                      r"single(-| )sourced?|SINGLE SOURCE|SINGLE record-segment|exercised only by|tests only|test-only|"
                      r"[Tt]he only caller)\b", SRC),
    # DT-27 wrong-arm comments: comment lines carrying a reach word, compared with rule 8's arms at the code.
    ("P-31", "DT-27", COMMENT + r".*\b(DORMAN(T|CY)|[Dd]orman(t|cy)|LIVE|[Ll]ive (on|in|path|paths|pipeline|bridge|"
                      r"notation|analysis|arm|production|key)|WIRED|[Ww]ired|[Pp]roduction|PRODUCTION|"
                      r"[Ll]egacy[- ](arm|path|only|analysis)|LEGACY|[Uu]nused|UNUSED|no (production )?(caller|consumer)s?|"
                      r"[Cc]anonical (entry point|implementation)|driven directly by)\b", SRC),
]

ANCHOR_FILE, ANCHOR_BARE, REFERENCE, FILEREF, SYMBOL = "P-16", "P-17", "P-18", "P-19", "P-20"   # the DT-12 patterns
assert [p[0] for p in PATTERNS if p[1] == "DT-12"] == [ANCHOR_FILE, ANCHOR_BARE, REFERENCE, FILEREF, SYMBOL]
SYMBOL_ID = re.compile(r"\bk[A-Z][A-Za-z0-9_]*\b|\b[a-z][a-z0-9]*[A-Z][A-Za-z0-9_]*(?=\(\))")

TEST = r"(^|/)tests?/|_tests?\.(cpp|h)$"
OUTSIDE_ANALYSIS = (r"^src/(engraving|importexport|notationscene|project|braille|web|preferences|inspector|app|"
                    r"framework|appshell|palette|instrumentsscene|playback|print|converter|context|learn|"
                    r"multiinstances|cloud|update|workspace|musesounds|autobot|diagnostics|stubs)/")

CSF = "src/composing/analysis/chord/chordsymbolformatter.cpp"
CFG = "src/composing/composingconfiguration.cpp"
CKA = "src/composing/analysis/section/cadencekeyanchor.cpp"
CKAH = "src/composing/analysis/section/cadencekeyanchor.h"
NTB = NI + "notationtuningbridge.cpp"
JNP = A + "joint/jointnotationproducer.cpp"
JNPH = A + "joint/jointnotationproducer.h"
CML = A + "CMakeLists.txt"
FS = "runFullSpine (--dump-fullspine, default off)"

# Dispositions recorded at a place after reading it: (pattern, path, line) -> text.
DISPOSITION_AT = {
    # DT-3
    ("P-3", A + "key/keymodeanalyzer.cpp", 172): (
        "the legacy key analyzer's possibleIonianFifthsForPc (170-183), the table jointprimitives.cpp:303-306 "
        "restates value for value: the other half of hit H-S-1"),
    ("P-5", A + "joint/jointfactadapter.cpp", 53): (
        "the first portion's kTicksPerQuarter = 480: recorded as a value copy by the first portion's second pass and "
        "again by the second portion's (H-4-16)"),
    ("P-5", A + "joint/jointfactadapter.h", 54): "a comment stating the tick unit (480 per quarter): no stored value",
    ("P-5", A + "voiceleading/textureclassifier.h", 165): (
        "the voice-leading texture classifier's bars-to-ticks default (1920, four quarters at 480): a value equal to "
        "4 x Constants::DIVISION in a file of no audited portion's row list; reported, not this portion's instance"),
    ("P-6", CFG, 158): "the configuration's own default of modeNameConfidenceThreshold, the definition the implode "
                       "fallback copies: the other half of hit H-S-2",
    ("P-6", CFG, 163): "the configuration's own default of minimumDisplayDurationBeats, the definition the two "
                       "emitters' fallbacks copy: the other half of hits H-S-2 and H-S-3",
    ("P-6", CFG, 168): "the configuration's own default of minKeyStabilityBeats, the definition the implode fallback "
                       "copies: the other half of hit H-S-2",
    ("P-10", CKA, 115): "the cadence anchor's base weight, which the cadence-vote seed wBase mirrors: the other half of "
                        "hit H-S-9",
    ("P-10", CKA, 116): "the cadence anchor's structural weight, which the seed wPhraseBoundary mirrors: the other half "
                        "of hit H-S-9",
    ("P-10", CKA, 118): "the cadence anchor's finality weight, which the seed wFinalBar mirrors: the other half of hit "
                        "H-S-9",
    # DT-4
    ("P-12", A + "chord/chordslicedecoder.h", 120): "a comment defining the slice decoder's confidence: no write",
    # DT-5
    ("P-15", A + "function/functionresolver.cpp", 80): (
        "the function resolver summing the cadences' tonic votes into its own evidence (functionresolver.cpp:72-80): "
        "a reader of tonicVote in the function folder, reached by no production path; F-2-3 lists the modulation "
        "arbiter's sum but not this one (batch 2's self-check point 13), the reader is the second portion's"),
    # DT-12
    ("P-17", A + "slicing/slicer.h", 68): (
        "the first portion's file: ':634' holds; ':705' is stale, the second call is at 706 (the first portion's hit "
        "H-36)"),
    # DT-16
    ("P-22", A + "engravingbridge/phraseboundaryview.cpp", 135): (
        "the phrase-boundary view (engravingbridge) reading the initial signature from the score: the first "
        "portion's fact-layer question, not a consumer of this portion"),
    # DT-26
    ("P-24", CML, 336): "a build-file comment naming HarmonicVocabulary::recognise",
    ("P-24", BATCH, 3678): (
        "the batch tool's runFullSpine with --dump-progressions (default off) building the catalog: a diagnostic "
        "caller; with the tests the only caller, so the vocabulary folder is unreached (rule 8); "
        "harmonicvocabulary.h:42-44 omits it (hit H-S-17)"),
    ("P-24", BATCH, 3679): (
        "the batch tool's runFullSpine with --dump-progressions calling recognizeProgressions: a diagnostic caller, "
        "the one progressionrecognizer.h:47-50 names; the progression folder stays unreached"),
    ("P-25", BATCH, 3641): (
        f"the batch tool's {FS} calling assembleGrouping: a diagnostic caller, so the grouping folder stays "
        "unreached; groupinglayer.h:49-50's 'exercised only by grouping_tests.cpp' omits it (hit H-S-16)"),
    ("P-26", BATCH, 1327): (
        "the batch tool's writeL5Json, run by the default pipeline's --dump-l5: the caller that makes "
        "assembleFunctionOutput legacy-only by rule 8 (the settle table's exempt); functionoutput.h:66-67 omits it "
        "(hit H-S-15)"),
    ("P-26", BATCH, 3235): (
        f"the batch tool's {FS} calling detectFunctionalCadences: a diagnostic caller, the cadence detector stays "
        "unreached; functioncadence.h:99-100 omits it (hit H-S-13)"),
    ("P-26", BATCH, 3259): (
        f"the batch tool's {FS} calling detectAndDecideModulations: a diagnostic caller, the arbiter stays "
        "unreached; functionmodulation.h:90-91 omits it (hit H-S-14)"),
    ("P-26", BATCH, 3283): (
        f"the batch tool's {FS} calling modulationRecompute: a diagnostic caller (hit H-S-14)"),
    ("P-26", BATCH, 3401): (
        f"the batch tool's {FS} calling assembleFunctionOutput: a diagnostic caller (hit H-S-15)"),
    ("P-27", CML, 100): "a build-file comment calling detectCadences the production detector: agrees (live)",
    ("P-27", CKAH, 34): (
        "a comment placing detectCadences in sectionanalyzer.cpp; it is defined in sectioncadencedetection.cpp: "
        "stated by F-6-17 and F-7-45 (and the second portion's H-9-29)"),
    ("P-27", CKAH, 59): "a comment naming detectCadences' circularity: no caller and no arm claim",
    ("P-27", NTB, 55): "the tuning bridge's include of the record adapter",
    ("P-27", NTB, 783): (
        "the tuning bridge's record path calling analyzeSectionFromRecord: a third production caller beside the two "
        "emitters; the record adapter and groupKeyAreas are live"),
    ("P-28", JNP, 58): "produceNotationRecord calling assembleNotationRecord: the production caller (live)",
    ("P-28", NI + "notationimplodebridge.h", 78): "the declaration of emitImplodedChordTrack",
    ("P-28", BATCH, 4736): (
        "writeJointInferenceJson (--joint-inference, production by the second portion's adjudication section 1) "
        "calling jointOursQuality: the batch render, live"),
    ("P-28", BATCH, 4737): "writeJointInferenceJson calling jointChordSymbol: the batch render, live",
    ("P-28", BATCH, 4738): "writeJointInferenceJson calling jointRenderRn: the batch render, live",
    ("P-29", NI + "notationcomposingbridgehelpers.h", 186): (
        "the declaration of the notation-side diatonicDegreeForRootPc wrapper"),
    ("P-29", BATCH, 116): "the batch tool's include of the scale-degree helper",
    ("P-29", BATCH, 1313): (
        "the batch tool's writeL5Json (--dump-l5 on the default pipeline) calling diatonicDegreeForRootPc: a "
        "legacy-only caller; the helper's live callers are detectPivotChords and the implode emitter"),
    ("P-29", BATCH, 4243): "a batch-tool comment naming factorSpellingLof",
    ("P-29", BATCH, 4300): "a batch-tool string naming rootSpellingLof and factorSpellingLof",
    ("P-29", BATCH, 4326): (
        "runJointSpellingParity (a joint diagnostic option, production by the second portion's adjudication "
        "section 1) calling rootSpellingLof: live"),
    ("P-29", BATCH, 4336): "runJointSpellingParity calling factorSpellingLof: live",
    # DT-27
    ("P-31", A + "section/localmodulationdetector.h", 49): (
        "a comment that neither the production key resolver nor the key-area grouping (KeyArea, groupKeyAreas) calls "
        "the local-modulation detector: agrees (groupKeyAreas, read at sectionanalyzer.cpp:772-820, calls none)"),
    ("P-31", JNP, 26): "an include comment calling the selected weights the production vector: agrees (live)",
    ("P-31", JNP, 37): "a comment calling the embedded tables the production fitted values: agrees (live)",
    ("P-31", JNP, 40): (
        "'this increment is dormant' in produceNotationRecord, which is live: recorded by the second portion's pass "
        "(H-4-57); the file is not this portion's"),
    ("P-31", JNPH, 45): "LIVE on the in-app path: agrees (live)",
    ("P-31", JNPH, 72): "a comment naming the legacy arm's input parity: no arm claim",
    ("P-31", JNPH, 78): "a comment naming the embedded production tables: agrees (live)",
    ("P-31", NI + "notationimplodebridge.h", 75): (
        "a comment that the legacy arm runs when emitImplodedChordTrack is given no record: agrees"),
    ("P-31", NTB, 765): "a comment calling the record path the production notation analysis: agrees with the default",
    ("P-31", NI + "notationharmonicrhythmbridge.cpp", 82): "'live notation-side configuration': no arm claim",
    ("P-31", CFG, 174): "the configuration's comment that the record is the production notation analysis: agrees",
    ("P-31", CFG, 175): "the configuration's comment that false selects the legacy path, dormant: agrees with the default",
    ("P-31", "src/composing/icomposinganalysisconfiguration.h", 141): (
        "the interface comment that the record is the production notation analysis: agrees"),
    ("P-31", "src/composing/icomposinganalysisconfiguration.h", 143): (
        "the interface comment that the legacy path is dormant: agrees with the default"),
}

# Per-pattern rules on the path: (pattern, path regex, text). The first rule that matches gives the disposition.
RULES = []
for _pid, _dt, _rx, _tree in PATTERNS:
    RULES.append((_pid, TEST, f"test code or test data: not production ({_dt} applies to production code)"))
    RULES.append((_pid, OUTSIDE_ANALYSIS, f"a module outside the harmonic analysis (the engraving model, an importer "
                                          f"or exporter, the user interface): a different subject, not a {_dt} "
                                          f"instance of this portion"))
NO_PORTION = (r"^src/composing/analysis/(chord/keycollectionprobe\.h|param/|voiceleading/|function/functionromannumeral)"
              r"|^src/composing/intonation/|^src/composing/analysis/engravingbridge/phraseboundaryview\.h$")
RULES += [
    ("P-1", "^" + re.escape(CSF) + "$", (
        "the write-back formatter's own note-name tables (sharp, flat and German, chosen by the spelled pitch): "
        "spelled display names, a different table from pcKeyName's one fixed name per pitch class (F# against Gb), "
        "not a copy of it")),
    ("P-2", "^" + re.escape(CSF) + "$", (
        "the write-back formatter's own numeral tables: another portion's copy, recorded by the second portion's pass "
        "(H-6-47); no numeral table of this portion's rows")),
    ("P-2", r"^src/composing/analysis/function/tonicizationlabeler\.cpp$", (
        "the tonicization labeler's numeral tables (the second portion's file): recorded by the second portion's "
        "pass (H-6-47)")),
    ("P-12", r"^src/composing/analysis/(function/functionromannumeral|voiceleading/textureclassifier)\.cpp$", (
        "another record's field of the same name (a Roman-numeral result's label, a texture span's confidence): not "
        "a write to the key areas or labels this portion publishes")),
    ("P-12", r"^tools/batch_analyze\.cpp$", (
        "the batch tool filling its own dump records or a function-layer input: a measurement path's first write, "
        "not a write to the key areas or labels this portion publishes")),
    ("P-13", r"^src/notation/internal/notationelements\.cpp$", (
        "a different struct's durationTicks (the note-input pattern): not the modal reading")),
    ("P-13", r"^tools/batch_analyze\.cpp$", (
        f"the batch tool's {FS} grouping dump (fsGroupingJson) reading the grouping layer's key areas: a diagnostic "
        "reader, not production")),
    ("P-15", r"^tools/batch_analyze\.cpp$", (
        f"the batch tool's {FS} and --dump-progressions dumps reading the grouping, progression and function "
        "outputs: a diagnostic reader, not production (the blind pass's consumer cells, from searches over src/ "
        "only, say tests only)")),
    ("P-21", "^" + re.escape(NTB) + "$", (
        "the tuning bridge (intonation write-back) reading pitches and spellings to set tuning: not a "
        "harmonic-analysis consumer")),
    ("P-22", "^" + re.escape(NTB) + "$", (
        "the tuning bridge locating segments and measures to write tuning: write-back placement, not a consumer of "
        "this portion")),
    ("P-22", r"^src/notation/internal/notationinteraction\.cpp$", (
        "notation interaction (editing commands) locating measures or copying a key signature: not an analysis "
        "consumer")),
    ("P-23", r"^src/notation/internal/notationanalysisinternal\.h$", (
        "the notation-side definitions of isChordTrackStaff and staffIsEligible (the shared staff-eligibility rule): "
        "the definition, read by this portion's emitters only to choose the staves they write")),
    ("P-23", r"^src/notation/internal/(notationinteraction|notationselection)\.cpp$", (
        "notation interaction or selection reading a selection's or a chord's notes for an editing command: not an "
        "analysis consumer")),
    ("P-23", "^" + re.escape(NTB) + "$", (
        "the tuning bridge reading notes and staff eligibility to write tuning: not a harmonic-analysis consumer")),
    ("P-29", r"^src/composing/analysis/function/", (
        "a caller or comment of diatonicDegreeForRootPc in the function folder, reached by no production path: does "
        "not change the helper's live arm (its live callers are detectPivotChords and the implode emitter)")),
    ("P-30", NO_PORTION, (
        "a completeness claim in a file of no audited portion's row list (a measurement probe, the parameter "
        "registry, the voice-leading axis, the function folder's Roman-numeral unit): about its own unit, not this "
        "portion's DT-26 question")),
    ("P-31", NO_PORTION, (
        "a reach word in a file of no audited portion's row list (a measurement probe, the parameter registry, the "
        "voice-leading axis, intonation, the function folder's Roman-numeral unit, the phrase-boundary view's "
        "header): it names no unit of this portion")),
]


def git(repo, *args, ok=(0,)):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if r.returncode not in ok:
        sys.stderr.write(f"git {' '.join(args)} failed ({r.returncode}): {r.stderr.decode(errors='replace')}\n")
        sys.exit(2)
    return r.returncode, r.stdout


def stop(msg):
    sys.stderr.write(f"STOP: {msg}\n")
    sys.exit(3)


def read_rows(repo, commit):
    _, data = git(repo, "show", f"{commit}:{ROWS}")
    rows = list(csv.DictReader(data.decode("utf-8").splitlines()))
    if len(rows) != N_ROWS:
        stop(f"{ROWS} has {len(rows)} rows, not {N_ROWS}")
    files = {r["file"] for r in rows}
    if files != PORTION_FILES:
        stop(f"the rows name {sorted(files ^ PORTION_FILES)} beyond or short of the 33 files written out here")
    return rows


def other_portion_files(repo, commit):
    """The files of the first and second portions' row lists, read at <commit> (for the per-pattern path rules)."""
    out = set()
    for path in OTHER_ROWS:
        _, data = git(repo, "show", f"{commit}:{path}")
        out |= {r["file"] for r in csv.DictReader(data.decode("utf-8").splitlines())}
    return out - PORTION_FILES


def run_pattern(repo, commit, regex, tree):
    rc, out = git(repo, "grep", "-P", "-n", "-I", "-e", regex, commit, "--", *tree, ok=(0, 1))
    if rc == 1:
        return []
    py = re.compile(regex)
    hits = []
    prefix = f"{commit}:"
    for raw in out.decode("utf-8", errors="replace").splitlines():
        if not raw.startswith(prefix):
            stop(f"unexpected git grep line: {raw[:120]}")
        rest = raw[len(prefix):]
        m = re.match(r"^(.*?):(\d+):(.*)$", rest)
        if not m:
            stop(f"unparsed git grep line: {raw[:120]}")
        path, line, text = m.group(1), int(m.group(2)), m.group(3)
        if not py.search(text):
            stop(f"the engines disagree on {path}:{line} for /{regex}/")
        hits.append((path, line, text))
    return hits


def tree_files(repo, commit):
    _, out = git(repo, "ls-tree", "-r", "--name-only", commit)
    names = out.decode("utf-8").splitlines()
    by_base = {}
    for n in names:
        by_base.setdefault(n.rsplit("/", 1)[-1], []).append(n)
    return set(names), by_base


line_counts = {}


def lines_of(repo, commit, path):
    if path not in line_counts:
        _, data = git(repo, "show", f"{commit}:{path}")
        line_counts[path] = data.count(b"\n") + 1
    return line_counts[path]


REF_RX = {
    ANCHOR_FILE: r"[A-Za-z0-9_./-]+\.(cpp|h|py|md|json):\d+",
    REFERENCE: r"\b[A-Za-z0-9_./-]*[A-Za-z0-9_-]\.(md|py|json)\b",
    FILEREF: r"\b[A-Za-z0-9_]+\.(cpp|h)\b(?!:\d)",
}


def comment_part(text):
    """The comment text of a line: after its first // or /*, or the whole line when it continues a block comment."""
    s = text.lstrip()
    if s.startswith("*") or s.startswith("/*") or s.startswith("//"):
        return text
    cut = [i for i in (text.find("//"), text.find("/*")) if i >= 0]
    return text[min(cut):] if cut else ""


def code_part(text):
    """The code text of a line: before its first // or /*, nothing when the line continues a block comment."""
    s = text.lstrip()
    if s.startswith("*") or s.startswith("/*") or s.startswith("//"):
        return ""
    cut = [i for i in (text.find("//"), text.find("/*")) if i >= 0]
    return text[:min(cut)] if cut else text


SYMBOLS_IN_CODE = set()


def resolve_symbols(repo, commit, lines, scratch):
    """Every symbol a comment names (SYMBOL_ID): the set of those that occur in code (not comments) of src/ or the
    batch tool at <commit>. One git grep over the whole name list; each matching line's code part is checked."""
    ids = sorted({m.group(0) for t in lines for m in SYMBOL_ID.finditer(comment_part(t))})
    if not ids:
        return
    with open(scratch, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(ids) + "\n")
    rc, out = git(repo, "grep", "-n", "-I", "-w", "-F", "-f", scratch, commit, "--", *CXX, BATCH, ok=(0, 1))
    os.remove(scratch)
    if rc == 1:
        return
    idset = set(ids)
    word = re.compile(r"\b[A-Za-z_][A-Za-z0-9_]*\b")
    prefix = f"{commit}:"
    for raw in out.decode("utf-8", errors="replace").splitlines():
        m = re.match(r"^(.*?):(\d+):(.*)$", raw[len(prefix):] if raw.startswith(prefix) else raw)
        if not m:
            stop(f"unparsed git grep line: {raw[:120]}")
        for w in word.findall(code_part(m.group(3))):
            if w in idset:
                SYMBOLS_IN_CODE.add(w)


def resolve_symbol_line(text):
    ids = []
    for m in SYMBOL_ID.finditer(comment_part(text)):
        if m.group(0) not in ids:
            ids.append(m.group(0))
    if not ids:
        return None
    missing = [i for i in ids if i not in SYMBOLS_IN_CODE]
    if missing:
        return "; ".join(f"{i}: no occurrence in the code of src/ or the batch tool (does not resolve)" for i in missing)
    return f"{', '.join(ids)}: each occurs in the code of src/ or the batch tool (resolves)"


def resolve_reference(repo, commit, pid, text, names, by_base):
    """The mechanical disposition of a DT-12 reference: does every file the line names resolve in the tree?"""
    if pid == ANCHOR_BARE:
        return None
    if pid == SYMBOL:
        return resolve_symbol_line(text)
    parts = []
    for m in re.finditer(REF_RX[pid], text):
        ref = m.group(0)
        name, _, lno = ref.partition(":") if pid == ANCHOR_FILE else (ref, "", "")
        name = name.lstrip("./")
        cands = [name] if name in names else by_base.get(name.rsplit("/", 1)[-1], [])
        if not cands:
            parts.append(f"{ref}: no file of that name in the tree at the commit (does not resolve)")
        elif pid == ANCHOR_FILE:
            n = int(lno)
            within = [c for c in cands if n <= lines_of(repo, commit, c)]
            if len(cands) == 1 and within:
                parts.append(f"{ref}: resolves to {cands[0]}, line {n} within its length (content at the line not read here)")
            elif len(cands) == 1:
                parts.append(f"{ref}: resolves to {cands[0]}, but line {n} is past its end (does not resolve)")
            else:
                parts.append(f"{ref}: {len(cands)} files of that name; line {n} within {len(within)} of them (not resolved to one)")
        else:
            parts.append(f"{ref}: resolves to {cands[0]}" if len(cands) == 1 else f"{ref}: {len(cands)} files of that name, first {cands[0]}")
    return "; ".join(parts) if parts else None


def disposition(repo, commit, pid, path, line, text, names, by_base):
    d = DISPOSITION_AT.get((pid, path, line))
    if d:
        return d
    for rp, rx, rtext in RULES:
        if rp == pid and re.search(rx, path):
            return rtext
    if pid in (ANCHOR_FILE, REFERENCE, FILEREF, SYMBOL):
        r = resolve_reference(repo, commit, pid, text, names, by_base)
        if r:
            return f"DT-12 reference outside the portion's files; mechanical resolution: {r}"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--commit", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--candidates", required=True)
    a = ap.parse_args()

    read_rows(a.repo, a.commit)
    others = other_portion_files(a.repo, a.commit)
    other_rx = "^(" + "|".join(re.escape(f) for f in sorted(others)) + ")$"
    for pid, dt, _, _ in PATTERNS:
        if pid in OTHER_PORTION_RULE:
            RULES.append((pid, other_rx, OTHER_PORTION_RULE[pid]))
    names, by_base = tree_files(a.repo, a.commit)
    for pid, _, regex, _ in PATTERNS:
        try:
            re.compile(regex)
        except re.error as e:
            stop(f"{pid} does not compile in Python: {e}")
    known = {p[0] for p in PATTERNS}
    for key in DISPOSITION_AT:
        if key[0] not in known:
            stop(f"a disposition names an unknown pattern: {key}")

    pattern_lines = []
    remainder_lines = []
    candidate_lines = []
    missing = []
    used = set()
    all_hits = {pid: run_pattern(a.repo, a.commit, regex, tree) for pid, _, regex, tree in PATTERNS}
    resolve_symbols(a.repo, a.commit, [t for _, _, t in all_hits[SYMBOL]], a.candidates + ".ids")
    for pid, dt, regex, tree in PATTERNS:
        hits = all_hits[pid]
        scope = [h for h in hits if h[0] in PORTION_FILES]
        rest = [h for h in hits if h[0] not in PORTION_FILES]
        if len(hits) - len(scope) != len(rest):
            stop(f"{pid}: tree {len(hits)} - scope {len(scope)} != remainder {len(rest)}")
        pattern_lines.append([pid, dt, regex, str(len(hits)), str(len(scope)), str(len(rest))])
        for path, line, text in scope:
            res = ""
            if pid in (ANCHOR_FILE, REFERENCE, FILEREF, SYMBOL):
                res = "\t" + (resolve_reference(a.repo, a.commit, pid, text, names, by_base) or "(no reference)")
            candidate_lines.append(f"{pid}\t{dt}\tSCOPE\t{path}:{line}\t{text.strip()}{res}")
        for path, line, text in rest:
            d = disposition(a.repo, a.commit, pid, path, line, text, names, by_base)
            if (pid, path, line) in DISPOSITION_AT:
                used.add((pid, path, line))
            candidate_lines.append(f"{pid}\t{dt}\tREMAINDER\t{path}:{line}\t{text.strip()}\t{d or '(none)'}")
            if d is None:
                missing.append(f"{pid} {path}:{line}")
            else:
                remainder_lines.append([pid, f"{path}:{line}", d])

    with open(a.candidates, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(candidate_lines) + "\n")
    unused = sorted(set(DISPOSITION_AT) - used)
    if unused:
        stop(f"{len(unused)} per-place dispositions match no remainder hit; first: {unused[0]}")
    listed = {}
    for r in remainder_lines:
        listed[r[0]] = listed.get(r[0], 0) + 1
    if missing:
        stop(f"{len(missing)} remainder hits have no disposition (candidate list written to {a.candidates}); "
             f"first: {missing[0]}")
    for p in pattern_lines:
        if int(p[5]) != listed.get(p[0], 0):
            stop(f"{p[0]}: remainder {p[5]} but {listed.get(p[0], 0)} listed")

    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "patterns.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["pattern", "dt", "regex", "tree_hits", "scope_hits", "remainder"])
        w.writerows(pattern_lines)
    with open(os.path.join(a.out, "remainder.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["pattern", "where", "disposition"])
        w.writerows(remainder_lines)
    total = sum(int(p[3]) for p in pattern_lines)
    scope = sum(int(p[4]) for p in pattern_lines)
    print(f"p3 pass2 sweep: patterns {len(pattern_lines)}, tree hits {total}, scope hits {scope}, "
          f"remainder {len(remainder_lines)}, reconciled")
    sys.exit(0)


# Per-pattern rules for a file of the first or second portion's row list (outside this portion's 33 files): its rows
# were swept and reviewed by that portion's own passes. Filled in for the patterns whose remainder is that portion's
# question rather than this portion's; a pattern absent here gets per-place readings instead.
OTHER_PORTION_RULE = {
    "P-12": ("a file of the first or second portion writing a field of the same name on another record (a chord-slice "
             "choice, a relational label, a segmenter region, a key sequence, an anchor, a span): not a write to the "
             "key areas or labels this portion publishes; that portion's DT-4 question"),
    "P-21": ("a file of the first or second portion: its raw score reads were swept by that portion's own pass "
             "(the fact layer itself, or that portion's DT-16 question), not a consumer of this portion"),
    "P-22": ("a file of the first or second portion: its measure, segment and signature lookups were swept by that "
             "portion's own pass (its DT-16 question), not a consumer of this portion"),
    "P-23": ("a file of the first or second portion: its note and staff-eligibility reads were swept by that "
             "portion's own pass (its DT-16 question), not a consumer of this portion"),
    "P-30": ("a completeness claim in a file of the first or second portion about that portion's own units: that "
             "portion's DT-26 question, swept by its own pass"),
    "P-31": ("a reach word in a file of the first or second portion: its arm claims were compared by that portion's "
             "own second pass; the line names no unit of this portion"),
}


if __name__ == "__main__":
    main()
