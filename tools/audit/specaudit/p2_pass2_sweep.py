#!/usr/bin/env python3
"""The audit's second pass (P8, the catalog sweep) over the second portion (L2): the MECHANICAL catalog types.

Written 2026-12-18 by Claude Code for `records/cc/instructions/cc_instruction_audit_pass2_portion2_run1_2026_12_17.md`
(act 3), run 1 of 9. One script for every catalog type judged MECHANICAL for this portion (`catalog.csv` in
`tools/audit/specaudit/pass2_portion2/run1/` says which and why). It decides nothing: it lists candidates, reconciles
counts, and writes the dispositions its author recorded after reading the candidates.

What it does, at <commit> only (never the working tree):
  * reads the portion's 2,643 rows from `tools/audit/specaudit/portion2_rows.csv` with `git show`, and stops unless the
    rows name exactly the 72 files of the instruction's act 3 (PORTION_FILES below);
  * the portion's exclusion is EXACT and by path: a hit anywhere in one of the 72 files is in scope, whether or not its
    line is a row's (the instruction's rule 4); every other hit is the remainder, derived from that same set;
  * runs every pattern with `git grep -P` over the whole tree its question concerns (`src/`, and
    `tools/batch_analyze.cpp` where the pattern concerns a caller, a writer or a reader), and re-checks every line git
    grep returns with Python's `re` (the regex written to patterns.csv); a line the two engines disagree on is a STOP;
  * a hit is one matching line; the reconciliation tree - scope == remainder is asserted per pattern;
  * every remainder hit gets a disposition: from the per-place readings (DISPOSITION_AT), else from the per-pattern
    rule for its path (RULES), else, for the reference patterns of DT-12, from a mechanical resolution of the
    referenced file in the tree at <commit>. A remainder hit with no disposition is a STOP.

Run:
    python p2_pass2_sweep.py --repo <repository> --commit <commit> --out <tables folder> --candidates <file>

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

ROWS = "tools/audit/specaudit/portion2_rows.csv"
N_ROWS = 2643
BATCH = "tools/batch_analyze.cpp"
A = "src/composing/analysis/"
PORTION_FILES = {
    A + "chord/analysisutils.h", A + "chord/chordanalyzer.cpp", A + "chord/chordanalyzer.h",
    A + "chord/chorddiagnose.cpp", A + "chord/chordpostpasses.cpp", A + "chord/chordslicedecoder.cpp",
    A + "chord/chordslicedecoder.h", A + "chord/postscoringgates.cpp", A + "decode/chordpathdecoder.h",
    A + "engravingbridge/regiontonecollector.cpp", A + "engravingbridge/regiontoneprimitives.cpp",
    A + "engravingbridge/spellingview.cpp", A + "engravingbridge/spellingview.h",
    A + "function/forwardoverride.cpp", A + "function/forwardoverride.h", A + "function/functionprogression.cpp",
    A + "function/functionprogression.h", A + "function/functionrelationallabel.cpp",
    A + "function/functionrelationallabel.h", A + "function/functionresolver.cpp", A + "function/functionresolver.h",
    A + "function/harmonicfunctionlayer.cpp", A + "function/harmonicfunctionlayer.h",
    A + "function/tonicizationlabeler.cpp", A + "function/tonicizationlabeler.h",
    A + "harmony/harmonicsegmenter.cpp", A + "harmony/harmonicsegmenter.h",
    A + "joint/jointadapter.cpp", A + "joint/jointadapter.h", A + "joint/jointdecoder.cpp", A + "joint/jointdecoder.h",
    A + "joint/jointembeddedartifacts.cpp", A + "joint/jointembeddedartifacts.h", A + "joint/jointnotationrecord.h",
    A + "joint/jointprimitives.cpp", A + "joint/jointprimitives.h", A + "joint/jointtables.cpp",
    A + "joint/jointtables.h", A + "joint/jointweights.cpp", A + "joint/jointweights.h", A + "joint/labelclass.cpp",
    A + "joint/labelclass.h", A + "key/keymodeanalyzer.cpp", A + "key/keymodeanalyzer.h",
    A + "key/keymodesequence.cpp", A + "key/keymodesequence.h", A + "key/keyresolver.cpp", A + "key/keyresolver.h",
    A + "key/modepriorpresets.cpp", A + "key/modepriorpresets.h", A + "region/harmonicrhythm.h",
    A + "region/regionanalyzer.cpp", A + "region/regionanalyzer.h", A + "region/sparsechordrefinement.cpp",
    A + "region/sparsechordrefinement.h", A + "scoreharvest/metricweights.cpp", A + "scoreharvest/metricweights.h",
    A + "section/cadencekeyanchor.cpp", A + "section/cadencekeyanchor.h", A + "section/jointkeydecision.cpp",
    A + "section/jointkeydecision.h", A + "section/localmodulationdetector.cpp",
    A + "section/localmodulationdetector.h", A + "section/sectionanalyzer.cpp", A + "section/sectionanalyzer.h",
    A + "section/sectionrecordadapter.cpp", A + "section/sectionrecordadapter.h", A + "types/analysistypes.h",
    "src/composing/analyzed_section.h", "src/notation/internal/notationcomposingbridge.cpp",
    "src/notation/internal/notationcomposingbridge.h", "src/notation/internal/notationcomposingbridgehelpers.cpp",
}

SRC = ["src/"]
SRC_AND_BATCH = ["src/", BATCH]

MODE_NAMES = ("ionian|dorian|phrygian|lydian|mixolydian|aeolian|locrian|melodicMinor|dorianB2|lydianAugmented|"
              "lydianDominant|mixolydianB6|aeolianB5|altered|harmonicMinor|locrianSharp6|ionianSharp5|dorianSharp4|"
              "phrygianDominant|lydianSharp2|alteredDomBB7")

# (pattern id, catalog type, regex, tree). Each regex is valid for both git grep -P and Python re.
PATTERNS = [
    # DT-3 value-copied constants. The values of the portion's constant rows that a decision fixes, or a table that
    # restates a definition held elsewhere: the 21 mode priors, the scale collections, the chord templates, the
    # numeral-to-degree map, the mode count, the record arm's two exposure gaps, the beat-class weights, the top-K
    # caps, and the 0.8 key-confidence threshold.
    ("P-1", "DT-3", r"\b(modePrior\w+|" + MODE_NAMES + r")\s*=\s*-?\d+\.\d+", SRC),
    ("P-2", "DT-3", r"\{\s*0,\s*2,\s*[34],\s*5,\s*7,\s*[89],\s*1[01]\b", SRC),
    ("P-3", "DT-3", r"\{\s*0,\s*[34],\s*[678]\s*[,}]", SRC),
    ("P-4", "DT-3", r"\{\s*\"I\",\s*[01]\s*\}", SRC),
    ("P-5", "DT-3", r"std::array<[^>]*,\s*21\s*>|=\s*21\s*;", SRC),
    ("P-6", "DT-3", r"\b(1\.055757|0\.975911)\b", SRC),
    ("P-7", "DT-3", r"return\s+0\.(85|75)\s*;", SRC),
    ("P-8", "DT-3", r"\b[A-Za-z_]*[Tt]op[Kk]\w*\s*=\s*\d+", SRC),
    ("P-9", "DT-3", r"=\s*0\.8\s*;", SRC),
    # DT-4 post-commit mutation sites: writes to the fields of the portion's published chord, function, key and
    # region records.
    ("P-10", "DT-4", r"\.\s*identity\.(quality|rootPc|bassPc|rootTpc|bassTpc|extensions)\s*(=(?!=)|\|=|&=)",
     SRC_AND_BATCH),
    ("P-11", "DT-4", r"\.\s*function\.(degree|keyTonicPc|keyMode|diatonicToKey)\s*(=(?!=)|\+=)", SRC_AND_BATCH),
    ("P-12", "DT-4", r"\.\s*(isPedalPoint|pedalBassPc|keyExposureBucket|hasAssertiveExposure|keyAreaId|"
                     r"hasAnalyzedChord|normalizedConfidence)\s*(=(?!=)|\+=|\|=)", SRC_AND_BATCH),
    ("P-13", "DT-4", r"\.\s*keyModeResult\.(keySignatureFifths|mode|tonicPc|normalizedConfidence|score)\s*=(?!=)",
     SRC_AND_BATCH),
    # DT-5 consumer count: member reads of the portion's published derived fields whose names are distinctive and
    # whose tree-wide count is low; and the data member `stem` (not the engraving's stem() call), which settles the
    # blind pass's conditional verdict on DecodeResult::stem.
    ("P-14", "DT-5", r"(\.|->)\s*(nEvents|totalScore|complete|decoderVersion|weightVectorIdentity|corpusGitHash|"
                     r"tableArtifacts|memberPcs|modalReading|augSixthSubType|chordSymbol|rootSpellingLof|"
                     r"leadingTonePc|targetIsMajor|spellingConsulted|winnerMargin|winnerScore|aboveThreshold|"
                     r"distinctRootsAbove|distinctRootsTotal|lofCentroid|simultaneousVoiceCount|"
                     r"distinctMetricPositions|onsetAtRegionStart|chunkCount|chunks|byteLen|sha256)\b", SRC_AND_BATCH),
    ("P-15", "DT-5", r"\.\s*stem\b(?!\s*\()", SRC_AND_BATCH),
    # DT-12 anchors and references: file:line anchors, bare :line anchors, and references to documents and scripts.
    ("P-16", "DT-12", r"[A-Za-z0-9_./-]+\.(cpp|h|py|md):\d+", SRC),
    ("P-17", "DT-12", r"(^|[\s(,]):\d{2,5}\b", SRC),
    ("P-18", "DT-12", r"\b[A-Za-z0-9_./-]*[A-Za-z0-9_-]\.(md|py)\b", SRC),
    # DT-16 raw score reads: the note-level reads a raw walk needs, and the measure, segment and signature lookups.
    ("P-19", "DT-16", r"->(ppitch|playTicksFraction|firstTiedNote|graceNotes|tpc1|tpc2|keySigEvent)\(\)", SRC),
    ("P-20", "DT-16", r"\b(tick2measure|tick2segment|keySigEvent)\s*\(", SRC),
    # DT-26 caller enumerations the rows, the findings, the adjudication's arm and the comments rest on.
    ("P-21", "DT-26", r"\b(decodeSelection|decodeWindowed|redecodeRange)\s*\(", SRC_AND_BATCH),
    ("P-22", "DT-26", r"\b(classifyRelationalLabel|labelTonicizations|resolveCarriedReadings\w*|tryOverride)\s*\(",
     SRC_AND_BATCH),
    ("P-23", "DT-26", r"\b(decideJointKey|applyJointKeyWiring|jointKeyWiringEnabled)\s*\(", SRC_AND_BATCH),
    ("P-24", "DT-26", r"\b([Ss]et)?[Uu]seJointNotationRecord\b|\bUSE_JOINT_NOTATION_RECORD\b", SRC_AND_BATCH),
    ("P-25", "DT-26", r"\bapplyPostScoringGates\s*\(", SRC_AND_BATCH),
    ("P-26", "DT-26", r"\bionianTonicPcForMode\s*\(", SRC_AND_BATCH),
    ("P-27", "DT-26", r"\bweightedPcView\s*\(", SRC_AND_BATCH),
    ("P-28", "DT-26", r"\bkAnnotateKeyConfidenceThreshold\b", SRC_AND_BATCH),
    ("P-29", "DT-26", r"\btemporalExtensions\b", SRC_AND_BATCH),
    # DT-27 wrong-arm comments: comment lines carrying a reach word, compared with the settling table at the code.
    ("P-30", "DT-27", r"(//|/\*|^\s*\*).*\b(DORMAN(T|CY)|[Dd]orman(t|cy)|no production (consumer|caller|path|reader)|"
                      r"production[- ](only|path|paths|site|sites|caller|callers)|production status|"
                      r"live (analysis )?(pipeline|path|key path|segmenters?|bridge)|LIVE|WIRED|"
                      r"LEGACY-ARM|[Ll]egacy[- ]arm|legacy-only|never called|not wired|IS wired|is wired|IS the live|"
                      r"ONLY from a diagnostic|nothing reads|nothing in src/ calls)\b", SRC),
]

ANCHOR_FILE, ANCHOR_BARE, REFERENCE = "P-16", "P-17", "P-18"   # the three DT-12 patterns
assert [p[0] for p in PATTERNS if p[1] == "DT-12"] == [ANCHOR_FILE, ANCHOR_BARE, REFERENCE]

TEST = r"(^|/)tests?/|_tests?\.(cpp|h)$"

CSF = "src/composing/analysis/chord/chordsymbolformatter.cpp"
SCD = "src/composing/analysis/section/sectioncadencedetection.cpp"
NIB = "src/notation/internal/notationimplodebridge.cpp"
NTB = "src/notation/internal/notationtuningbridge.cpp"
JNR = "src/composing/analysis/joint/jointnotationrecord.cpp"
CML = "src/composing/analysis/CMakeLists.txt"
CFG = "src/composing/composingconfiguration.cpp"

# Dispositions recorded at a place after reading it: (pattern, path, line) -> text.
DISPOSITION_AT = {
    # DT-3
    ("P-9", SCD, 80): "a comment restating the legacy 0.8 assertive rule; not a named literal",
    # DT-4
    ("P-11", CSF, 854): "the formatter writing a local copy (tmp) it formats; not a committed record",
    ("P-11", NIB, 1035): ("the implode emitter writing a local pivot-label copy (pivotInNew) re-expressed in the "
                          "new key; not a committed record"),
    ("P-12", NIB, 199): "the implode emitter copying the stored flag into its own run record: a first write",
    ("P-12", NIB, 225): "the implode emitter copying its run's flag into a candidate record: a first write",
    ("P-12", NIB, 258): "the implode emitter setting its own run record's flag: not the published region",
    # DT-5
    ("P-14", JNR, 193): "assembleNotationRecord writing the record's provenance: the producer, not a consumer",
    ("P-14", JNR, 195): "assembleNotationRecord writing the record's provenance: the producer, not a consumer",
    ("P-14", JNR, 196): "assembleNotationRecord writing the record's provenance: the producer, not a consumer",
    ("P-14", JNR, 197): "assembleNotationRecord writing the record's provenance: the producer, not a consumer",
    ("P-14", JNR, 226): "assembleNotationRecord writing rootSpellingLof: the producer",
    ("P-14", JNR, 227): ("assembleNotationRecord writing memberPcs; its only readers are tests "
                         "(joint_producer_tests.cpp:113): carried and readable, P2's preserved verdict"),
    ("P-14", JNR, 231): ("assembleNotationRecord writing chordSymbol; its only readers are tests: carried and "
                         "readable, P2's preserved verdict"),
    ("P-14", JNR, 242): "assembleNotationRecord reading rootSpellingLof for the bass factor's spelling: a production consumer",
    ("P-14", JNR, 244): "assembleNotationRecord reading rootSpellingLof for the bass factor's spelling: a production consumer",
    ("P-14", JNR, 254): ("assembleNotationRecord writing augSixthSubType; no production consumer reads it, so the "
                         "write-back shows an augmented sixth as Major: recorded as a hit (F-8-3, F-6-11)"),
    ("P-14", JNR, 264): ("assembleNotationRecord writing modalReading; its only reader is a test "
                         "(joint_producer_tests.cpp:91): carried and readable, P2's preserved verdict"),
    ("P-15", "src/composing/analysis/joint/jointfactadapter.cpp", 494): "the fact adapter writing the Piece's stem: a write",
    ("P-15", "src/composing/analysis/joint/jointnotationproducer.h", 79): "a comment naming piece.stem",
    ("P-15", JNR, 182): ("assembleNotationRecord copying the Piece's stem (not DecodeResult::stem) into the record: "
                         "DecodeResult::stem has no reader"),
    # DT-12
    ("P-16", CML, 194): ("a build-file comment anchoring 'WIRED into the live pipeline' at regionanalyzer.cpp:581 "
                         "(a comment line; the note-model build is at 592); the region analyzer it calls live is "
                         "the legacy arm: a stale anchor and a wrong-arm comment in a build file, reported"),
    ("P-16", CML, 245): ("a build-file comment anchoring applyJointKeyWiring at regionanalyzer.cpp:1369; the call is "
                         "at 1485: a stale anchor into the portion, in a build file, reported"),
    ("P-16", CML, 315): ("a build-file comment anchoring changePointSlices at regionanalyzer.cpp:579; the calls are at "
                         "634 and 706: a stale anchor into the portion, in a build file, reported"),
    ("P-16", CSF, 39): ("pitchspelling.cpp:343-356: read at the target, tpc2name's German case (343-358); the anchor "
                        "holds"),
    ("P-16", CSF, 84): ("pitchspelling.cpp:343-356: read at the target, tpc2name's German case (343-358); the anchor "
                        "holds"),
    ("P-16", "src/composing/analysis/notemodel/note_model.h", 194): (
        "the first portion's file: regionanalyzer.cpp:702 is stale, the extend() call is at 704 (the first portion's "
        "hit H-34)"),
    ("P-16", "src/composing/analysis/notemodel/note_model.h", 195): (
        "the first portion's file: chordslicedecoder.cpp:1387/1393 are stale, the extend() calls are at 1398 and "
        "1404 (the first portion's hit H-35)"),
    ("P-16", "src/composing/analysis/notemodel/note_model.h", 196): (
        "the first portion's file: textureclassifier.cpp:183/187, read by the first portion's pass: the anchor holds"),
    ("P-16", "src/notation/tests/pipeline_snapshot_tests/pipeline_snapshot_tests.cpp", 2147): (
        "test code: jointdecoder.cpp:444-445 read at the target, the member-overlap filter: the anchor holds"),
    ("P-17", "src/composing/analysis/slicing/slicer.h", 68): (
        "the first portion's file: ':634' holds; ':705' is stale, the second call is at 706 (the first portion's hit "
        "H-36)"),
    # DT-16
    ("P-20", "src/composing/analysis/engravingbridge/phraseboundaryview.cpp", 135): (
        "the phrase-boundary view (engravingbridge, another portion) reading the initial signature from the score; "
        "that portion's question"),
    ("P-20", "src/composing/analysis/joint/jointfactadapter.cpp", 359): (
        "the joint arm's fact adapter (the first portion, L1) reading the initial signature and its mode tag: the "
        "fact layer itself; the mode tag's use is F-2-1 and F-3-2"),
    # DT-26
    ("P-22", "src/composing/analysis/function/functionmodulation.cpp", 136): (
        "a caller of tryOverride inside the function folder (functionmodulation, F-5-21): reached by no production "
        "path; contradicts forwardoverride.h:65's 'nothing in src/ calls' (F-5-4)"),
    ("P-22", "src/composing/analysis/function/functionmodulation.h", 202): "a comment naming tryOverride",
    ("P-22", BATCH, 1213): ("the batch tool's writeTonicizationJson (the default pipeline's JSON, the legacy arm): "
                            "a measurement caller"),
    ("P-22", BATCH, 1289): "the batch tool's writeL5Json (the default pipeline's JSON, the legacy arm): a measurement caller",
    ("P-22", BATCH, 3321): "the batch tool's runFullSpine diagnostic: a measurement caller",
    ("P-22", BATCH, 3397): "the batch tool's runFullSpine diagnostic: a measurement caller",
    ("P-23", CML, 245): "a build-file comment naming applyJointKeyWiring (its stale anchor is under P-16)",
    ("P-23", CML, 246): "a build-file comment naming jointKeyWiringEnabled, default off",
    ("P-23", "src/composing/analysis/engravingbridge/phraseboundaryview.h", 64): (
        "a comment naming applyJointKeyWiring and its gate"),
    ("P-23", BATCH, 1127): ("the batch tool's writeJointKeyJson (--dump-joint-key): a measurement caller; the "
                            "other caller is regionanalyzer.cpp:495 (F-8-8)"),
    ("P-27", "src/composing/analysis/engravingbridge/regiontonecollector.h", 163): "the declaration of weightedPcView",
    ("P-27", "src/composing/analysis/engravingbridge/regiontonecollector.h", 173): "a comment naming weightedPcView",
    ("P-27", BATCH, 122): "the batch tool's include of the tone view",
    ("P-27", BATCH, 2757): "the batch tool's runChordDecode diagnostic: a measurement caller",
    ("P-28", SCD, 56): ("hasAssertiveKeyConfidence, the one reader, whose one caller is the legacy analyzeSection "
                        "(sectionanalyzer.cpp:755): F-8-11's list holds"),
    # DT-27
    ("P-30", "src/composing/analysis/chord/keycollectionprobe.h", 31): (
        "a measurement probe's comment that an unset environment leaves the production path untouched: no arm claim "
        "about a unit of this portion"),
    ("P-30", "src/composing/analysis/chord/keycollectionprobe.h", 48): (
        "the probe's comment that the ChordSliceDecoder is not on the production path: agrees with the adjudication "
        "(the slice decoder is reached by no production path)"),
    ("P-30", "src/composing/analysis/chord/keycollectionprobe.h", 64): (
        "the probe's comment calling two counted sites LIVE: Gate G-E's degree test (the post-scoring gates, "
        "legacy-only) and applyTonicPriorToSparseChord (settled live); half of the claim disagrees with the settling "
        "table: a wrong-arm word in the measurement portion's file, reported"),
    ("P-30", "src/composing/analysis/engravingbridge/phraseboundaryview.h", 63): (
        "a comment that the joint-key re-key pass is dormant or gated off on the production path: agrees (legacy-only, "
        "default off)"),
    ("P-30", "src/composing/analysis/engravingbridge/phraseboundaryview.h", 172): (
        "a comment naming the dormant or gated consumers of the phrase-end fact: another portion's file"),
    ("P-30", "src/composing/analysis/joint/jointfactadapter.h", 68): (
        "DORMANT (no production consumer) on the joint arm's fact adapter, which is live: a founding instance of "
        "DT-27 (the first portion's pass)"),
    ("P-30", "src/composing/analysis/joint/jointnotationproducer.cpp", 40): (
        "'this increment is dormant' in produceNotationRecord, which is live: stated by F-2-21 (another portion's "
        "file)"),
    ("P-30", "src/composing/analysis/joint/jointnotationproducer.h", 45): "LIVE on the in-app path: agrees (live)",
    ("P-30", "src/composing/analysis/joint/jointnotationproducer.h", 72): "a comment naming the legacy arm's input parity: no arm claim",
    ("P-30", JNR, 28): "an include comment ('dormancy discharged'): agrees (the provenance constants are read)",
    ("P-30", JNR, 191): "a comment that the provenance constants' dormancy is discharged: agrees",
    ("P-30", "src/composing/analysis/notemodel/note_model.h", 190): (
        "the first portion's file: the span build and extend() are gated off on production; its arm claims were "
        "judged by the first portion's pass"),
    ("P-30", "src/composing/analysis/notemodel/note_model.h", 192): (
        "the first portion's file: the span build and extend() are gated off on production; its arm claims were "
        "judged by the first portion's pass"),
    ("P-30", "src/composing/analysis/notemodel/note_model.h", 193): (
        "the first portion's file: the span build and extend() are gated off on production; its arm claims were "
        "judged by the first portion's pass"),
    ("P-30", "src/composing/analysis/param/paramoverride.h", 46): (
        "the fitter's override registry stating it does not reach the dormant chain: a measurement file's claim, "
        "not a unit of this portion"),
    ("P-30", "src/composing/analysis/param/paramoverride.h", 48): (
        "the fitter's override registry stating it does not reach the dormant chain: a measurement file's claim, "
        "not a unit of this portion"),
    ("P-30", SCD, 86): "a comment naming the legacy arm's regions: no wrong arm",
    ("P-30", "src/composing/analysis/slicing/slicer.cpp", 74): (
        "the first portion's file: 'the degenerate live path' in changePointSlices, which is legacy-only; judged "
        "with slicer.h:67 by the first portion's pass"),
    ("P-30", "src/composing/analysis/slicing/slicer.cpp", 79): (
        "the first portion's file: 'the live path' in changePointSlices, which is legacy-only; judged with "
        "slicer.h:67 by the first portion's pass"),
    ("P-30", "src/composing/analysis/slicing/slicer.h", 67): (
        "'It IS wired into the live analysis pipeline' on the slicer, reached only through the legacy arm: a "
        "founding instance of DT-27 (the first portion's pass)"),
    ("P-30", "src/composing/analysis/slicing/slicer.h", 69): (
        "the first portion's file: 'the whole-score live path', the same claim as slicer.h:67"),
    ("P-30", "src/composing/analysis/vocabulary/harmonicvocabulary.h", 42): (
        "DORMANT, no production consumer, on the vocabulary module; the settling table reaches some of its types "
        "(Mode, IdiomSet) through file-scope chains and a same-named type: another portion's comparison, reported"),
    ("P-30", "src/composing/analysis/voiceleading/textureclassifier.h", 162): (
        "a default-off switch called DORMANT: the voice-leading portion's file; the settling table lists no unit there"),
    ("P-30", CFG, 175): "the configuration's own comment that false selects the legacy path, dormant: agrees with the default",
    ("P-30", "src/composing/icomposinganalysisconfiguration.h", 143): (
        "the interface comment that the legacy path is dormant: agrees with the default"),
    ("P-30", NIB, 87): "a comment naming the legacy-arm-only bucket: agrees",
    ("P-30", NIB, 101): "a comment naming legacy-arm-only behaviour: agrees",
    ("P-30", NIB, 553): "a comment naming the legacy arm: agrees",
    ("P-30", NIB, 1163): "a comment naming the legacy arm: agrees",
    ("P-30", NIB, 1263): "a comment naming legacy-arm-only behaviour: agrees",
    ("P-30", NIB, 1264): "a comment naming the legacy arm: agrees",
    ("P-30", "src/notation/internal/notationimplodebridge.h", 75): "a comment naming the legacy arm: agrees",
}

OUTSIDE_ANALYSIS = (r"^src/(engraving|importexport|notationscene|project|braille|web|preferences|inspector|app|"
                    r"framework|appshell|palette|instrumentsscene|playback|print|converter|context|learn|"
                    r"multiinstances|cloud|update|workspace|musesounds|autobot|diagnostics|stubs)/")
DORMANT_MODULE = (r"^src/composing/analysis/(function|grouping|progression|vocabulary|voiceleading)/")

# Per-pattern rules on the path: (pattern, path regex, text). The first rule that matches gives the disposition.
RULES = []
for _pid, _dt, _rx, _tree in PATTERNS:
    RULES.append((_pid, TEST, f"test code or test data: not production ({_dt} applies to production code)"))
    RULES.append((_pid, OUTSIDE_ANALYSIS, f"a module outside the harmonic analysis (the engraving model, an importer "
                                          f"or exporter, the user interface): a different subject, not a {_dt} "
                                          f"instance of this portion"))
RULES += [
    ("P-2", "^" + re.escape(CSF) + "$", (
        "the write-back formatter's own mode-scale table, typed twice in its file (458-463 and 789-794): a value copy "
        "in another portion's code; named in the DT-3 hit on the scale tables and reported")),
    ("P-3", "^" + re.escape(CSF) + "$", (
        "the write-back formatter's own chord intervals: a value copy in another portion's code; named in the DT-3 "
        "hit on the chord templates and reported")),
    ("P-5", "^" + re.escape(CSF) + "$", (
        "a 21-mode array of the write-back formatter sized by the literal 21: listed in the places of the DT-3 hit "
        "on the mode count (another portion's file)")),
    ("P-10", r"^tools/batch_analyze\.cpp$", (
        "the batch tool building its own result records from its candidate lists (runChordDecode, runFullSpine): "
        "a measurement path's first write")),
    ("P-11", r"^src/composing/analysis/function/functionromannumeral\.cpp$", (
        "the function folder's Roman-numeral builder writing a new result (unreached): a first write")),
    ("P-11", "^" + re.escape(SCD) + "$", (
        "cadence detection writing a local pivot-label copy (pivotInNew) in the new key: not a committed record")),
    ("P-11", r"^tools/batch_analyze\.cpp$", (
        "the batch tool writing a copy of a region's chord for its L5 dump (writeL5Json): a measurement copy")),
    ("P-12", r"^tools/batch_analyze\.cpp$", (
        "the batch tool converting a region into its own record (analyzeScore, convertNotationRegion): a first "
        "write of another record")),
    ("P-14", r"^tools/batch_analyze\.cpp$", (
        "the batch tool writing the field into a dump, or reading totalScore in runJointDecodeCorpus's parity "
        "check: a measurement consumer, not a production one")),
    ("P-15", r"^src/engraving/", "an engraving symbol-name comment: a different subject"),
    ("P-19", r"^src/composing/analysis/notemodel/note_model\.cpp$", (
        "the note model's own read of the record: the fact layer itself (L0 and L1), not a consumer re-reading "
        "the score")),
    ("P-19", "^" + re.escape(NTB) + "$", (
        "the tuning bridge (intonation write-back) reading pitches to set tuning: not a harmonic-analysis consumer")),
    ("P-20", "^" + re.escape(NIB) + "$", (
        "the implode emitter locating measures and segments to write the chord track, or reading the notated "
        "signature for the text it writes: write-back placement in another portion's file")),
    ("P-20", "^" + re.escape(NTB) + "$", (
        "the tuning bridge locating segments to write tuning: write-back placement in another portion's file")),
    ("P-20", r"^src/notation/internal/notationinteraction\.cpp$", (
        "notation interaction (editing commands) locating measures or copying a key signature: not an analysis "
        "consumer")),
    ("P-24", r"^src/composing/analysis/CMakeLists\.txt$", "a build-file comment naming the flag and its default"),
    ("P-24", r"^src/composing/analysis/joint/jointnotationproducer\.h$", "a comment naming the flag's default"),
    ("P-24", "^" + re.escape(CFG) + "$", (
        "the configuration's key, default (true, line 178), getter and setter; the setter's only callers are tests "
        "(Grep over src/ and the batch tool)")),
    ("P-24", r"^src/composing/(composingconfiguration\.h|icomposinganalysisconfiguration\.h)$", (
        "the flag's getter or setter declaration")),
    ("P-24", "^(" + re.escape(NIB) + "|" + re.escape(NTB) + ")$", (
        "a notation bridge reading the flag (record arm when true) or naming it in a comment")),
    ("P-24", r"^tools/batch_analyze\.cpp$", "a batch-tool comment naming the flag's default"),
    ("P-25", r"^src/composing/analysis/param/", "a comment of the fitter's override registry naming the gates"),
    ("P-30", DORMANT_MODULE, (
        "a DORMANT or no-production-consumer claim in a module the settling table reaches by no production path "
        "(the function folder by the adjudication; grouping, progression and voice-leading files with no live unit): "
        "agrees")),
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
        stop(f"the rows name {sorted(files ^ PORTION_FILES)} beyond or short of the 72 files of act 3")
    return rows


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


def resolve_reference(repo, commit, pid, text, names, by_base):
    """The mechanical disposition of a DT-12 reference: does every file the line names resolve in the tree?"""
    if pid == ANCHOR_BARE:
        return None
    parts = []
    regex = r"[A-Za-z0-9_./-]+\.(cpp|h|py|md):\d+" if pid == ANCHOR_FILE else r"\b[A-Za-z0-9_./-]*[A-Za-z0-9_-]\.(md|py)\b"
    for m in re.finditer(regex, text):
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
    if pid in (ANCHOR_FILE, REFERENCE):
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
    for pid, dt, regex, tree in PATTERNS:
        hits = run_pattern(a.repo, a.commit, regex, tree)
        scope = [h for h in hits if h[0] in PORTION_FILES]
        rest = [h for h in hits if h[0] not in PORTION_FILES]
        if len(hits) - len(scope) != len(rest):
            stop(f"{pid}: tree {len(hits)} - scope {len(scope)} != remainder {len(rest)}")
        pattern_lines.append([pid, dt, regex, str(len(hits)), str(len(scope)), str(len(rest))])
        for path, line, text in scope:
            candidate_lines.append(f"{pid}\t{dt}\tSCOPE\t{path}:{line}\t{text.strip()}")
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
    print(f"p2 pass2 sweep: patterns {len(pattern_lines)}, tree hits {total}, scope hits {scope}, "
          f"remainder {len(remainder_lines)}, reconciled")
    sys.exit(0)


if __name__ == "__main__":
    main()
