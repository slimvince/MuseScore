#!/usr/bin/env python3
"""The audit's second pass (P8, the catalogue sweep) over the first portion: the MECHANICAL catalogue types.

Written 2026-12-16 by Claude Code for `records/cc/instructions/cc_instruction_audit_pass2_portion1_2026_12_16.md`
(act 3). One script for every catalogue type judged MECHANICAL for this portion (`catalog.csv` beside the tables
says which and why). It decides nothing: it lists candidates, reconciles counts, and writes the dispositions its
author recorded after reading every candidate at its line.

What it does, at <commit> only (never the working tree):
  * reads the portion's 293 rows from `tools/audit/specaudit/portion1_rows.csv` with `git show`;
  * the portion's exclusion is EXACT: the rows' (file, line) pairs in the 14 files the rows name; the script checks
    that the rows name exactly the 14 files of the instruction's section 2 and stops otherwise;
  * runs every pattern with `git grep -P` over the whole tree its question concerns (`src/`, and
    `tools/batch_analyze.cpp` where the pattern concerns a caller or a consumer), and re-checks every line git grep
    returns with Python's `re` (the regex written to patterns.csv); a line the two engines disagree on is a STOP;
  * a hit is one matching line; a scope hit is a hit at a row's (file, line); every other hit is the remainder,
    derived from that same exclusion, and the reconciliation tree - scope == remainder is asserted per pattern;
  * every remainder hit gets a disposition: from the per-place readings below (DISPOSITION_AT), else from the
    per-pattern rule for its path (RULES), else, for the reference patterns of DT-12, from a mechanical resolution
    of the referenced file in the tree at <commit>. A remainder hit with no disposition is a STOP.

Run:
    python pass2_sweep.py --repo <repository> --commit <commit> --out <tables folder> --candidates <file>

Writes patterns.csv and remainder.csv into --out, and the full candidate list (scope and remainder, with each
line's text) to --candidates. EXIT STATUS: 0 when both tables are written; 2 on a usage error or a failing git
command; 3 when a pattern cannot run, the engines disagree, a reconciliation fails, the row list is not the
expected one, or a remainder hit has no disposition (the candidate list is still written, the tables are not).
"""
import argparse
import csv
import os
import re
import subprocess
import sys

ROWS = "tools/audit/specaudit/portion1_rows.csv"
BATCH = "tools/batch_analyze.cpp"
PORTION_FILES = {
    "src/composing/analysis/engravingbridge/regiontonecollector.h",
    "src/composing/analysis/engravingbridge/regiontoneprimitives.cpp",
    "src/composing/analysis/joint/jointdecoder.cpp",
    "src/composing/analysis/joint/jointdecoder.h",
    "src/composing/analysis/joint/jointfactadapter.cpp",
    "src/composing/analysis/joint/jointfactadapter.h",
    "src/composing/analysis/notemodel/note_model.cpp",
    "src/composing/analysis/notemodel/note_model.h",
    "src/composing/analysis/scoreharvest/metricweights.cpp",
    "src/composing/analysis/scoreharvest/metricweights.h",
    "src/composing/analysis/section/sectionrecordadapter.cpp",
    "src/composing/analysis/slicing/slicer.cpp",
    "src/composing/analysis/slicing/slicer.h",
    "src/notation/internal/notationcomposingbridgehelpers.h",
}

SRC = ["src/"]
SRC_AND_BATCH = ["src/", BATCH]

# (pattern id, catalogue type, regex, tree). Each regex is valid for both git grep -P and Python re.
PATTERNS = [
    # DT-3 value-copied constants: the values among the portion's constant rows that are not fixed by a definition
    # (480 and its multiples, the Jaccard 0.25, the two-quarter gap, the round-to-four scale, the metric and melodic
    # enumeration codes, the grid guard). Definitional values (2, 3, 4, 8, 12, 1.0, 0.0) agree by definition and
    # are not DT-3 candidates.
    ("P-1", "DT-3", r"(constexpr|const)\b[^;=(]*=\s*(\d+\s*\*\s*)?480\b", SRC),
    ("P-2", "DT-3", r"=\s*0\.25\b", SRC),
    ("P-3", "DT-3", r"=\s*\d+\s*\*\s*(mu::engraving::)?(Constants::)?DIVISION\b", SRC),
    ("P-4", "DT-3", r"\b10000\.0\b", SRC),
    ("P-5", "DT-3", r"\bMC_(DOWNBEAT|MID_STRONG|OTHER_TACTUS|SUB_TACTUS)\s*=\s*\d|\bMV_(NONE|STEP|LEAP)\s*=\s*\d|\bk(Mc|Mv)Name\s*=", SRC),
    ("P-6", "DT-3", r"\b1000000\b", SRC),
    # DT-4 post-commit mutation sites: writes to the fields of the portion's published records whose names are
    # distinctive enough for a text search (the short note-record codes included).
    ("P-7", "DT-4", r"\.\s*(staffEligible|tieContinuation|hasFermata|resolvedIndex|evBass|evOnsetPcs|evFermCtx|notesByEvent|liveNotes|sigFifths|declaredMode|meterBeats|meterBeatType|multiMeter|mc|ap|dp|ferm|tied|lof)\s*(=(?!=)|\+=|\|=)", SRC_AND_BATCH),
    # DT-5 consumer count: member reads of the portion's published fields whose names are distinctive.
    ("P-8", "DT-5", r"(\.|->)(resolvedIndex|tieContinuation|hasFermata|evBass|evOnsetPcs|evFermCtx|notesByEvent|liveNotes|nQuarter|meterBeats|meterBeatType|multiMeter|sigFifths|declaredMode|notatedNotes)\b", SRC_AND_BATCH),
    # DT-12 anchors and references: file:line anchors, bare :line anchors, and references to documents and scripts.
    ("P-9", "DT-12", r"[A-Za-z0-9_./-]+\.(cpp|h|py|md):\d+", SRC),
    ("P-10", "DT-12", r"(^|[\s(,]):\d{2,5}\b", SRC),
    ("P-11", "DT-12", r"\b[A-Za-z0-9_./-]*[A-Za-z0-9_-]\.(md|py)\b", SRC),
    # DT-16 raw note-level reads of the record: the pitch, the tie-resolved span, the tie start, the grace notes.
    ("P-12", "DT-16", r"->(ppitch|playTicksFraction|firstTiedNote|graceNotes)\(\)", SRC_AND_BATCH),
    # DT-26 caller enumerations some rows, findings and comments rest on.
    ("P-13", "DT-26", r"\bNoteModel::build\(\s*[^,()]+,", SRC_AND_BATCH),
    ("P-14", "DT-26", r"\.extend\(\s*[\w:]*Direction::", SRC_AND_BATCH),
    ("P-15", "DT-26", r"\bchangePointSlices\(", SRC_AND_BATCH),
    ("P-16", "DT-26", r"\bdetect(Onset|BassMovement)SubBoundaries\(", SRC_AND_BATCH),
    ("P-17", "DT-26", r"\breachBack\.enabled\s*=", SRC_AND_BATCH),
]

JFA = "src/composing/analysis/joint/jointfactadapter.cpp"
JDC = "src/composing/analysis/joint/jointdecoder.cpp"
NMC = "src/composing/analysis/notemodel/note_model.cpp"
RTP = "src/composing/analysis/engravingbridge/regiontoneprimitives.cpp"
RA = "src/composing/analysis/region/regionanalyzer.cpp"
NCBH = "src/notation/internal/notationcomposingbridgehelpers.cpp"

FIRST_WRITE_ADAPTER = ("buildAdapterFacts writing the field once while it builds the record, before the Piece is "
                       "assembled and returned: a first write, not a change after publication")
FIRST_WRITE_LOADER = ("loadPiecesFromNoteEvents (the batch path's loader) filling the record once from the committed "
                      "note_events.json before prepare(): a first write, not a change after publication")
FIRST_WRITE_NM = ("makeEvent or makeNotatedNote building the record before the walk retains it: a first write, not "
                  "a change after publication")
OWN_READ_NM = ("the note model's own read of the record, the fact layer itself (L0 and L1), not a consumer "
               "re-reading the score")
RAW_WALK_RTP = ("a raw read of the record inside a legacy-only walk of this file (collectPitchContext, "
                "detectOnsetSubBoundaries or detectBassMovementSubBoundaries) beside the note model: the instance "
                "F-29 states, recorded as a hit")
EXTEND_CALLER = ("a gated extend() caller, one of the three production files note_model.h:194-196 names; the "
                 "comment's list is complete over src/ and the batch tool")

# Dispositions recorded at a place after reading it: (pattern, path, line) -> text.
DISPOSITION_AT = {
    # DT-3, P-1: 480 and its multiples
    ("P-1", JDC, 40): ("kCadenceApproachTicks = 4 * 480: a second literal copy of the tick division in the joint arm, "
                       "beside kTicksPerQuarter at jointfactadapter.cpp:53; recorded with that scope hit as a hit"),
    ("P-1", "src/engraving/types/constants.h", 105): ("Constants::DIVISION = 480, the record's own division: the "
                                                      "definition the copies agree with by value, not a copy"),
    ("P-1", "src/notation/internal/notationimplodebridge.cpp", 94): (
        "kSameChordReannotationGap = 2 * 480, a value copy of two divisions in the implode bridge (its own comment "
        "names Constants::DIVISION): an instance of the type in another portion's code, not this portion's"),
    # DT-3, P-2: 0.25
    ("P-2", "src/composing/analysis/types/analysistypes.h", 94): (
        "kDefaultOnsetBoundaryThreshold = 0.25, the named home of the onset sub-boundary threshold (read by "
        "regionanalyzer.h:132 and composingconfiguration.cpp:153); the two portion defaults copy its value instead "
        "of naming it; recorded with those scope hits as a hit"),
    ("P-2", "src/composing/analysis/types/analysistypes.h", 620): (
        "scaleScoreInCandidateOnly = 0.25, a key-scoring preference: a different decision equal in value, not a copy"),
    ("P-2", "src/composing/analysis/types/analysistypes.h", 714): (
        "tonalCenterDeltaThreshold = 0.25, a key-decision preference: a different decision equal in value, not a copy"),
    ("P-2", "src/notation/internal/masternotation.cpp", 417): ("tempo arithmetic in the notation module (qpm *= 0.25): "
                                                               "a different quantity, outside the analysis"),
    ("P-2", "src/notationscene/qml/MuseScore/NotationScene/noteinputcursor.cpp", 89): (
        "a cursor geometry constant of the notation scene: a different quantity, outside the analysis"),
    # DT-3, P-3: multiples of the division
    ("P-3", RTP, 344): ("const int minGapTicks = 2 * Constants::DIVISION inside detectOnsetSubBoundaries (legacy-only): "
                        "a third statement of the two-quarter gap the defaults at regiontonecollector.h:207 and "
                        "notationcomposingbridgehelpers.h:136 state; recorded with those scope hits as a hit"),
    ("P-3", "src/composing/analysis/harmony/harmonicsegmenter.h", 47): (
        "kAnchorMinDurationTicks = 1 * DIVISION, the legacy segmenter's anchor length: a different decision, not "
        "a copy of the two-quarter gap"),
    ("P-3", RA, 67): ("kPass2MinRegionTicks = 4 * DIVISION, the legacy Pass-2 minimum parent region; equal in value "
                      "to kPass2bMinRegionTicks (metricweights.h:69), and neither says whether the two passes share "
                      "one decision; legacy (R6); named in the report"),
    ("P-3", "src/composing/analysis/scoreharvest/metricweights.h", 69): (
        "kPass2bMinRegionTicks = 4 * DIVISION, in a portion file outside the rows: the legacy Pass-2b minimum "
        "parent region, equal in value to kPass2MinRegionTicks (regionanalyzer.cpp:67); whether one decision is "
        "not recorded; legacy (R6); named in the report"),
    ("P-3", "src/importexport/bww/internal/bww/importbww.cpp", 341): (
        "note-length arithmetic of the bagpipe importer: outside the analysis"),
    # DT-3, P-5: the metric and melodic codes
    ("P-5", JDC, 44): ("kMcName, the decoder's code-to-name array: the other half of the MC_* codes at "
                       "jointfactadapter.cpp:56, agreeing with them by position only; recorded with that scope hit"),
    ("P-5", JDC, 45): ("kMvName, the decoder's code-to-name array: the other half of the MV_* codes at "
                       "jointfactadapter.cpp:58, agreeing with them by position only; recorded with that scope hit"),
    # DT-3, P-6: 1000000
    ("P-6", "src/composing/analysis/chord/chordslicedecoder.cpp", 615): (
        "kContradictedLof = -1000000, a sentinel of the chord-slice decoder: a different decision, not a copy of the "
        "grid guard"),
    # DT-4, P-7
    ("P-7", JFA, 415): ("placeholder MV_NONE written before the per-part pass fills ap at line 440; no reader sees it "
                        "before the Piece is assembled: a first write"),
    ("P-7", JFA, 416): ("placeholder MV_NONE written before the per-part pass fills dp at line 441; no reader sees it "
                        "before the Piece is assembled: a first write"),
    ("P-7", JFA, 440): ("fills ap over the placeholder of line 415 before the Piece is assembled and published: not a "
                        "change after publication"),
    ("P-7", JFA, 441): ("fills dp over the placeholder of line 416 before the Piece is assembled and published: not a "
                        "change after publication"),
    ("P-7", NMC, 108): ("sets resolvedIndex to -1 at construction; the phase-2 link at line 276 fills it before "
                        "m_notated is published: a first write"),
    ("P-7", "src/composing/analysis/joint/jointnotationrecord.cpp", 189): (
        "assembleNotationRecord copying the adapter's sigFifths into the record once: a first write"),
    ("P-7", "src/composing/analysis/joint/jointnotationrecord.cpp", 190): (
        "assembleNotationRecord copying the adapter's declaredMode into the record once: a first write"),
    ("P-7", "src/composing/analysis/voiceleading/voicelinearview.cpp", 77): (
        "the voice-linear view copying staffEligible into its own note record once: a first write of another record"),
    ("P-7", "src/composing/analysis/voiceleading/voicelinearview.cpp", 119): (
        "the voice-linear view copying staffEligible into its own event record once: a first write of another record"),
    # DT-5, P-8
    ("P-8", JDC, 918): ("the batch loader writing nQuarter from note_events.json: a write, not a consumer"),
    ("P-8", JFA, 391): "buildAdapterFacts reading notatedNotes(): the production consumer of the notated surface",
    ("P-8", JFA, 392): "buildAdapterFacts reading notatedNotes(): the production consumer of the notated surface",
    ("P-8", "src/composing/analysis/joint/jointnotationproducer.cpp", 74): (
        "produceNotationRecord reading sigFifths and declaredMode: their production consumer (the decode and the "
        "record)"),
    ("P-8", "src/composing/analysis/section/sectionrecordadapter.cpp", 332): (
        "analyzeSectionFromRecord reading the record's sigFifths as the spelling reference: a production consumer"),
    ("P-8", "src/notation/internal/notationcomposingbridge.cpp", 598): (
        "the notation bridge reading the record's sigFifths: a production consumer"),
    # DT-12, P-9 and P-10: the portion's own anchors, read at their targets
    ("P-9", "src/composing/analysis/notemodel/note_model.h", 194): (
        "stale anchor: regionanalyzer.cpp:702 is a 'break;' line; the gated extend() call is at line 704; recorded "
        "as a hit"),
    ("P-9", "src/composing/analysis/notemodel/note_model.h", 195): (
        "stale anchor: chordslicedecoder.cpp:1387/1393 are a condition and a comment line; the two extend() calls "
        "are at lines 1398 and 1404; recorded as a hit"),
    ("P-9", "src/composing/analysis/notemodel/note_model.h", 196): (
        "textureclassifier.cpp:183/187: read at the lines, the two extend() calls are there; the anchor holds"),
    ("P-10", "src/composing/analysis/slicing/slicer.h", 68): (
        "bare anchors into regionanalyzer.cpp: ':634' holds (the first changePointSlices call); ':705' is stale, the "
        "second call is at line 706; recorded as a hit"),
    # DT-16, P-12
    ("P-12", RTP, 183): RAW_WALK_RTP,
    ("P-12", RTP, 330): RAW_WALK_RTP,
    ("P-12", RTP, 416): RAW_WALK_RTP,
    ("P-12", "src/composing/analysis/key/keyresolver.cpp", 170): (
        "a raw ppitch read in the key resolver's own note walk (legacy, R5): an instance of the type in another "
        "portion's code, not this portion's"),
    ("P-12", NMC, 53): OWN_READ_NM,
    ("P-12", NMC, 61): OWN_READ_NM,
    ("P-12", NMC, 96): OWN_READ_NM,
    ("P-12", NMC, 235): OWN_READ_NM,
    ("P-12", NMC, 274): OWN_READ_NM,
    ("P-12", "src/composing/analysis/scoreharvest/metricweights.cpp", 120): (
        "a comment naming ppitch in distinctPitchClasses: no read of the record"),
    # DT-26, P-13 to P-17
    ("P-13", RA, 592): ("the one non-test caller of the span build: taken only when opts.reachBack.enabled, which is "
                        "false on production and set true by the batch tool's --reachback-ab mode "
                        "(batch_analyze.cpp:2646) and by reachback_tests.cpp:91; legacy region path"),
    ("P-14", "src/composing/analysis/chord/chordslicedecoder.cpp", 1398): EXTEND_CALLER,
    ("P-14", "src/composing/analysis/chord/chordslicedecoder.cpp", 1404): EXTEND_CALLER,
    ("P-14", RA, 704): EXTEND_CALLER,
    ("P-14", "src/composing/analysis/voiceleading/textureclassifier.cpp", 183): EXTEND_CALLER,
    ("P-14", "src/composing/analysis/voiceleading/textureclassifier.cpp", 187): EXTEND_CALLER,
    ("P-15", "src/composing/analysis/chord/chordslicedecoder.cpp", 1336): (
        "the chord-slice decoder calling the slicer on its model (legacy-only under reading C)"),
    ("P-15", "src/composing/analysis/engravingbridge/phraseboundaryview.cpp", 199): (
        "the phrase-boundary view calling the slicer on a whole-score model built at line 293 (legacy-only)"),
    ("P-15", RA, 634): "the region analyzer's first call of the slicer (legacy region path)",
    ("P-15", RA, 706): ("the region analyzer's call after extend(), over a span model, on the reach-back path only "
                        "(legacy region path)"),
    ("P-15", "src/composing/analysis/slicing/slicer.cpp", 29): "the slicer's own definition (legacy-only)",
    ("P-16", "src/composing/analysis/engravingbridge/regiontonecollector.h", 190): (
        "the declaration whose default 0.25 is the scope hit at line 194"),
    ("P-16", "src/composing/analysis/engravingbridge/regiontonecollector.h", 203): (
        "the declaration whose default two-quarter gap is the scope hit at line 207"),
    ("P-16", RTP, 280): "the definition of detectOnsetSubBoundaries (legacy-only by the adjudication's correction)",
    ("P-16", RTP, 371): "the definition of detectBassMovementSubBoundaries (legacy-only by the adjudication's correction)",
    ("P-16", RA, 1095): ("the legacy region path's call of detectOnsetSubBoundaries; it passes "
                         "opts.onsetBoundaryThreshold, so the default 0.25 is not read here"),
    ("P-16", RA, 1294): ("the legacy region path's call of detectBassMovementSubBoundaries without minGapTicks, so "
                         "the default two quarters is read here (F-28)"),
    ("P-16", NCBH, 211): "the notation wrapper's definition (no unit in the settling table; called by no production code)",
    ("P-16", NCBH, 217): "the notation wrapper forwarding its own threshold to the composing detector",
    ("P-16", NCBH, 221): "the notation wrapper's definition (no unit in the settling table; called by no production code)",
    ("P-16", NCBH, 227): "the notation wrapper forwarding its own minGapTicks to the composing detector",
    ("P-16", "src/notation/internal/notationcomposingbridgehelpers.h", 117): (
        "the wrapper's declaration whose default 0.25 is the scope hit at line 121"),
    ("P-16", "src/notation/internal/notationcomposingbridgehelpers.h", 132): (
        "the wrapper's declaration whose default two-quarter gap is the scope hit at line 136"),
    ("P-17", RA, 586): "a comment of the region analyzer stating the production default (reach-back off)",
    ("P-17", RA, 641): "a comment of the region analyzer stating the production default (reach-back off)",
    ("P-17", "tools/batch_analyze.cpp", 2646): (
        "the batch tool's --reachback-ab mode setting reach-back on: a tooling path that builds a span note model "
        "and runs the slicer's clip and extend(), against slicer.cpp:78's 'every production/tooling caller builds a "
        "whole-score model'; recorded as a hit"),
}

TEST = r"(^|/)tests?/|_tests?\.(cpp|h)$|/tests/"

# Per-pattern rules on the path: (pattern, path regex, text). The first rule that matches gives the disposition.
RULES = [
    ("P-1", TEST, "test code: a literal 480 (one quarter at the record's division) in a test, not production"),
    ("P-2", TEST, "test code: a literal 0.25 in a test or its comment, not production"),
    ("P-2", r"^src/engraving/", "engraving layout or rendering geometry (fractions of a spatium and the like): a "
                                "different quantity, outside the analysis"),
    ("P-4", r"^src/importexport/mei/thirdparty/", "the third-party MEI library's own four-decimal rounding: outside "
                                                  "the analysis; round4 has no copy in the analysis"),
    ("P-6", TEST, "test code: a literal 1000000 in a test, not production"),
    ("P-6", r"^src/braille/thirdparty/", "a third-party formatting setting: outside the analysis"),
    ("P-6", r"^src/(engraving|converter|importexport)/", "microsecond, bitrate, random-name or sentinel arithmetic "
                                                         "outside the analysis: a different quantity"),
    ("P-7", r"^" + re.escape(JDC) + "$", FIRST_WRITE_LOADER),
    ("P-7", r"^" + re.escape(JFA) + "$", FIRST_WRITE_ADAPTER),
    ("P-7", r"^src/composing/analysis/joint/jointfactadapter\.h$", "a comment line describing the adapter's field "
                                                                    "derivations: no write"),
    ("P-7", r"^src/composing/analysis/key/keyresolver\.cpp$", "the key resolver's own KeySigContext.declaredMode "
                                                               "(legacy, R5), written once in a switch: another "
                                                               "record's first write"),
    ("P-7", r"^" + re.escape(NMC) + "$", FIRST_WRITE_NM),
    ("P-7", TEST, "test code building a record: not production"),
    ("P-7", r"^src/importexport/", "an importer's own note record: outside the analysis"),
    ("P-8", r"^" + re.escape(JDC) + "$", "a production consumer of the field inside the decoder (segmentFeatures, "
                                         "cadenceFired, candidateStates)"),
    ("P-8", r"^" + re.escape(JFA) + "$", "buildAdapterFacts writing the field it publishes: the producer, not a "
                                         "consumer"),
    ("P-8", r"^src/composing/analysis/joint/jointfactadapter\.h$", "a comment line describing the adapter's field "
                                                                    "derivations"),
    ("P-8", r"^src/composing/analysis/joint/jointnotationrecord\.cpp$", "assembleNotationRecord: a write into the "
                                                                         "record (lines 189-190) or the production "
                                                                         "consumer of evBass in the record's bass "
                                                                         "factor (lines 237-250)"),
    ("P-8", r"^src/composing/analysis/key/keyresolver\.cpp$", "the key resolver's own declaredMode (legacy, R5): "
                                                               "another record's field of the same name"),
    ("P-8", r"^" + re.escape(NMC) + "$", "the note model writing the field it publishes: the producer, not a "
                                         "consumer"),
    ("P-8", r"^" + re.escape(RA) + "$", "the region analyzer's keySigCtx.declaredMode (legacy): another record's "
                                        "field of the same name"),
    ("P-8", TEST, "test code reading or writing the field: a test consumer, not production"),
    ("P-8", r"^tools/batch_analyze\.cpp$", "the batch tool reading the field for its dumps, its input-parity check "
                                           "or its decode call: a measurement consumer, not production; the only "
                                           "consumer of meterBeats, meterBeatType, nQuarter and multiMeter"),
    ("P-12", TEST, "test code reading the record directly: not production"),
    ("P-12", r"^src/engraving/", "the engraving module, the record's own implementation: not an analysis consumer"),
    ("P-12", r"^src/importexport/", "an import or export module: not an analysis consumer"),
    ("P-12", r"^src/notation/internal/notationtuningbridge\.cpp$", "the tuning bridge (intonation write-back): not "
                                                                    "a harmonic-analysis consumer"),
    ("P-12", r"^src/notationscene/", "the notation scene's piano keyboard view: a user-interface reader, not an "
                                     "analysis consumer"),
    ("P-12", r"^src/project/", "the project migrator: not an analysis consumer"),
    ("P-13", TEST, "test code building a span note model: not production"),
    ("P-14", TEST, "test code calling extend(): not production"),
    ("P-15", TEST, "test code calling the slicer: not production"),
    ("P-15", r"^tools/batch_analyze\.cpp$", "the batch tool calling the slicer on a whole-score model "
                                            "(NoteModel::build(score) in the same function): a measurement caller"),
    ("P-16", TEST, "test code calling a sub-boundary detector: not production"),
    ("P-17", TEST, "test code turning reach-back on: not production"),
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
    if len(rows) != 293:
        stop(f"{ROWS} has {len(rows)} rows, not 293")
    files = {r["file"] for r in rows}
    if files != PORTION_FILES:
        stop(f"the rows name {sorted(files ^ PORTION_FILES)} beyond or short of the 14 files of section 2")
    return {(r["file"], int(r["line"])) for r in rows}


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
    if pid == "P-10":
        return None
    parts = []
    regex = r"[A-Za-z0-9_./-]+\.(cpp|h|py|md):\d+" if pid == "P-9" else r"\b[A-Za-z0-9_./-]*[A-Za-z0-9_-]\.(md|py)\b"
    for m in re.finditer(regex, text):
        ref = m.group(0)
        name, _, lno = ref.partition(":") if pid == "P-9" else (ref, "", "")
        name = name.lstrip("./")
        cands = [name] if name in names else by_base.get(name.rsplit("/", 1)[-1], [])
        if not cands:
            parts.append(f"{ref}: no file of that name in the tree at the commit (does not resolve)")
        elif pid == "P-9":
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
    if pid in ("P-9", "P-11"):
        r = resolve_reference(repo, commit, pid, text, names, by_base)
        if r:
            in_portion = path in PORTION_FILES
            where = "in a portion file, outside the rows" if in_portion else "outside the portion's files"
            return f"DT-12 reference {where}; mechanical resolution: {r}"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--commit", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--candidates", required=True)
    a = ap.parse_args()

    rows = read_rows(a.repo, a.commit)
    names, by_base = tree_files(a.repo, a.commit)
    for pid, _, regex, _ in PATTERNS:
        try:
            re.compile(regex)
        except re.error as e:
            stop(f"{pid} does not compile in Python: {e}")

    pattern_lines = []
    remainder_lines = []
    candidate_lines = []
    missing = []
    for pid, dt, regex, tree in PATTERNS:
        hits = run_pattern(a.repo, a.commit, regex, tree)
        scope = [h for h in hits if (h[0], h[1]) in rows]
        rest = [h for h in hits if (h[0], h[1]) not in rows]
        if len(hits) - len(scope) != len(rest):
            stop(f"{pid}: tree {len(hits)} - scope {len(scope)} != remainder {len(rest)}")
        pattern_lines.append([pid, dt, regex, str(len(hits)), str(len(scope)), str(len(rest))])
        for path, line, text in scope:
            candidate_lines.append(f"{pid}\t{dt}\tSCOPE\t{path}:{line}\t{text.strip()}")
        for path, line, text in rest:
            d = disposition(a.repo, a.commit, pid, path, line, text, names, by_base)
            candidate_lines.append(f"{pid}\t{dt}\tREMAINDER\t{path}:{line}\t{text.strip()}\t{d or '(none)'}")
            if d is None:
                missing.append(f"{pid} {path}:{line}")
            else:
                remainder_lines.append([pid, f"{path}:{line}", d])

    with open(a.candidates, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(candidate_lines) + "\n")
    listed = {}
    for r in remainder_lines:
        listed[r[0]] = listed.get(r[0], 0) + 1
    for p in pattern_lines:
        if int(p[5]) != listed.get(p[0], 0) and not missing:
            stop(f"{p[0]}: remainder {p[5]} but {listed.get(p[0], 0)} listed")
    if missing:
        stop(f"{len(missing)} remainder hits have no disposition (candidate list written to {a.candidates}); "
             f"first: {missing[0]}")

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
    print(f"pass2 sweep: patterns {len(pattern_lines)}, tree hits {total}, scope hits {scope}, "
          f"remainder {len(remainder_lines)}, reconciled")
    sys.exit(0)


if __name__ == "__main__":
    main()
