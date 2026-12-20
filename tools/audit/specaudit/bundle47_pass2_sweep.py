#!/usr/bin/env python3
"""The audit's second pass (P8, the catalogue sweep) over portions 4 to 7: the MECHANICAL catalogue types.

Written 2026-12-20 by Claude Code for `records/cc/instructions/cc_instruction_audit_bundle47_pass2_p4_2026_12_20.md`
(section 4, the sweep piece), modeled on the third portion's `p3_pass2_sweep.py` and with its guarantees. One script for
the eight types the instruction classes MECHANICAL (DT-3, DT-4, DT-5, DT-12, DT-16, DT-26, DT-27, DT-32). It decides
nothing: it lists candidates, reconciles counts, and writes the dispositions its author recorded after reading the
candidates.

What it does, at <commit> only (never the working tree):
  * reads the row list's 7,070 rows from `tools/audit/specaudit/bundle47_rows.csv` with `git show`, and stops unless the
    rows' distinct `file` values are exactly the 122 paths written out below (SCOPE_FILES: 76 under src/, 46 under
    tools/, copied once from the row list at the landing commit 8d97f3cb5c), so that a changed row list stops it;
  * the scope is EXACT and by path: a hit anywhere in one of the 122 files is in scope, whether or not its line is a
    row's; every other hit is the remainder, derived from that same set;
  * runs every pattern with `git grep -P` over the whole tree the run's questions concern, `src/` and `tools/` outside
    `tools/audit/` (pathspec ':(exclude)tools/audit'), and re-checks every line git grep returns with Python's `re` (the
    regex written to patterns.csv); a line the two engines disagree on is a STOP;
  * a hit is one matching line; the reconciliation tree - scope == remainder is asserted per pattern;
  * for the types whose subject is a comment (DT-12, DT-27, DT-32, and DT-26's completeness claims), each hit is
    classed as comment or code: C and C++ comments (// and /* */), Python comments and Python docstrings (a string
    that is a statement of its own, the docstring form), and `#` comments of build files; a hit whose every match lies
    outside such a comment is code or data text;
  * every remainder hit gets a disposition: from the per-place readings (DISPOSITION_AT), else from the per-pattern
    rule for its path (RULES), else from a mechanical class (a comment line for a code pattern, a code line for a
    comment pattern), else, for the reference patterns of DT-12, from a mechanical resolution of the referenced file or
    symbol in the tree at <commit>. A remainder hit with no disposition is a STOP.

Run:
    python bundle47_pass2_sweep.py --repo <repository> --commit <commit> --out <tables folder> --candidates <file>

Writes patterns.csv and remainder.csv into --out, and the full candidate list (scope and remainder, with each line's
class and text) to --candidates. EXIT STATUS: 0 when both tables are written; 2 on a usage error or a failing git
command; 3 when a pattern cannot run, the engines disagree, a reconciliation fails, the row list is not the expected
one, or a remainder hit has no disposition (the candidate list is still written, the tables are not).
"""
import argparse
import csv
import io
import os
import re
import subprocess
import sys
import tokenize

ROWS = "tools/audit/specaudit/bundle47_rows.csv"
OTHER_ROWS = ("tools/audit/specaudit/portion1_rows.csv", "tools/audit/specaudit/portion2_rows.csv",
              "tools/audit/specaudit/portion3_rows.csv")
N_ROWS = 7070
BATCH = "tools/batch_analyze.cpp"
A = "src/composing/analysis/"
NI = "src/notation/internal/"
NS = "src/notationscene/qml/MuseScore/NotationScene/"
PREF = "src/preferences/qml/MuseScore/Preferences/"
IN = "src/composing/intonation/"
VL = A + "voiceleading/"
SCOPE_FILES = {
    "src/app/appfactory.cpp", "src/appshell/qml/MuseScore/AppShell/appmenumodel.cpp",
    "src/appshell/qml/MuseScore/AppShell/appmenumodel.h",
    A + "chord/analysisutils.h", A + "chord/chordanalyzer.cpp", A + "chord/chordanalyzer.h",
    A + "chord/chorddiagnose.cpp", A + "chord/chordslicedecoder.cpp", A + "chord/chordsymbolformatter.cpp",
    A + "chord/chordvoicing.cpp", A + "chord/keycollectionprobe.cpp", A + "chord/keycollectionprobe.h",
    A + "chord/postscoringgates.cpp",
    A + "engravingbridge/phraseboundaryview.cpp", A + "engravingbridge/phraseboundaryview.h",
    A + "function/functionrelationallabel.cpp", A + "function/functionrelationallabel.h",
    A + "function/functionromannumeral.cpp", A + "function/functionromannumeral.h",
    A + "function/tonicizationlabeler.cpp", A + "function/tonicizationlabeler.h",
    A + "joint/jointdecoder.cpp", A + "joint/jointdecoder.h", A + "joint/jointfactadapter.cpp",
    A + "joint/jointnotationproducer.cpp", A + "joint/jointnotationproducer.h", A + "joint/jointrender.cpp",
    A + "key/keymodeanalyzer.h", A + "key/keymodeformatting.cpp", A + "key/modepriorpresets.h",
    A + "param/paramoverride.cpp", A + "param/paramoverride.h",
    A + "region/harmonicrhythm.h", A + "region/regionanalyzer.cpp", A + "region/sparsechordrefinement.cpp",
    A + "section/sectionanalyzer.cpp", A + "types/analysistypes.h",
    A + "vocabulary/harmonicvocabulary.cpp", A + "vocabulary/harmonicvocabulary.h",
    VL + "textureclassifier.cpp", VL + "textureclassifier.h", VL + "textureclassifierreference.h",
    VL + "voiceleadingprofiles.cpp", VL + "voiceleadingprofiles.h", VL + "voicelinearview.cpp", VL + "voicelinearview.h",
    "src/composing/analyzed_section.h", "src/composing/composingconfiguration.cpp", "src/composing/composingconfiguration.h",
    "src/composing/composingmodule.cpp", "src/composing/composingmodule.h",
    "src/composing/icomposinganalysisconfiguration.h", "src/composing/icomposingchordstaffconfiguration.h",
    "src/composing/icomposingconfiguration.h",
    IN + "equal_temperament.h", IN + "just_intonation.h", IN + "kirnberger.h", IN + "pythagorean.h",
    IN + "quarter_comma_meantone.h", IN + "tuning_registry.cpp", IN + "tuning_system.h", IN + "tuning_utils.h",
    IN + "werckmeister.h",
    NI + "notationanalysisinternal.h", NI + "notationcomposingbridge.cpp", NI + "notationcomposingbridgehelpers.cpp",
    NI + "notationharmonicrhythmbridge.cpp", NI + "notationimplodebridge.cpp", NI + "notationimplodebridge.h",
    NI + "notationinteraction.cpp", NI + "notationtuningbridge.cpp", NI + "notationtuningbridge.h",
    NS + "notationcontextmenumodel.cpp", NS + "notationcontextmenumodel.h",
    PREF + "composingpreferencesmodel.cpp", PREF + "composingpreferencesmodel.h",
    "tools/a8_rebaseline_measure.py", "tools/analyze_inversion_errors.py", BATCH, "tools/bir_false_baseline.json",
    "tools/bir_true_baseline.json", "tools/c1_reliability.py", "tools/calibration_fit.py", "tools/cc_eg2_probe.py",
    "tools/cc_oi125_extrapolation_probe.py", "tools/characterise_bir_false.py", "tools/check_corelli_raw.json",
    "tools/check_parity.py", "tools/classify_key_disagreement.py", "tools/compare_analyses.py",
    "tools/compare_omnibook.py", "tools/compare_rn.py", "tools/conformal_check.py", "tools/corpus_registry.json",
    "tools/dcml_parser.py", "tools/extra_scores_registry.json", "tools/inject_m21_rn.py", "tools/measure_fanout.py",
    "tools/measure_joint_probe.py", "tools/mode_grading_adjudication_probe.py", "tools/music21_batch.py",
    "tools/open_items_split_check.py", "tools/oracle_root_metric.py", "tools/param_manifest.json",
    "tools/producer_key_modes.py", "tools/robust_stop_diff.py", "tools/robust_stop_restamp.py",
    "tools/run_bach_preset.py", "tools/run_validation.py", "tools/score_census_registry.json",
    "tools/snapshot_sources_manifest.json", "tools/stage5_fit_driver.py", "tools/stage5_split_registry.json",
    "tools/status_archive_sweep_check.py", "tools/test_batch_analyze_regressions.py",
    "tools/tests/test_cross_language_constants.py", "tools/tests/test_dcml_parser_figbass_pedal.py",
    "tools/tests/test_metric_primitives_l0l1.py", "tools/tests/test_metric_scripts.py",
    "tools/tests/test_oracle_root_metric.py", "tools/tests/test_snapshot_sources.py", "tools/theta_fit.py",
}
assert len(SCOPE_FILES) == 122
assert sum(f.startswith("src/") for f in SCOPE_FILES) == 76 and sum(f.startswith("tools/") for f in SCOPE_FILES) == 46

TREE = ["src/", "tools/", ":(exclude)tools/audit"]

# The patterns. (id, type, regex, subject): subject "code" for a pattern about code (a value, a write, a read, a call,
# a raw score read), "comment" for a pattern about the text of comments and docstrings. Each regex is valid for both
# git grep -P and Python re.
NAMES_Q = r"(Major|Minor|Diminished|Augmented|Dominant7|Major7|Minor7|HalfDiminished|Diminished7|MinorMajor7|" \
          r"Suspended2|Suspended4|Power)"
CFG_NAMES = (r"useRegionalAccumulation|onsetBoundaryThreshold|modeNameConfidenceThreshold|minimumDisplayDurationBeats|"
             r"minKeyStabilityBeats|annotateTuningOffsets|annotateDriftAtBoundaries|minimizeTuningDeviation|"
             r"allowSplitSlurOfSustainedEvents|tonicAnchoredTuning|analysisAlternatives|inferKeyMode|"
             r"analyzeForChordFunction|analyzeForChordSymbols|chordStaffHighlightNonDiatonic|"
             r"chordStaffWriteCadenceMarkers|chordStaffWriteKeyAnnotations|chordStaffFunctionNotation|"
             r"chordStaffWriteChordSymbols|showNashvilleNumbersInStatusBar|showRomanNumeralsInStatusBar|"
             r"showChordSymbolsInStatusBar|showKeyModeInStatusBar|useJointNotationRecord|tuningSystemKey|tuningMode")
PATTERNS = [
    # DT-3 value-copied constants: tables and values these portions hold that another file holds again.
    ("P-1", "DT-3", r"[\"']C[\"'],\s*[\"'](Db|C#|D-|C\+|Des|Cis)[\"'],\s*[\"']D[\"']", "code"),
    ("P-2", "DT-3", r"[\"']I[\"'],\s*[\"']II[\"'],\s*[\"']III[\"']|[\"']i[\"'],\s*[\"']ii[\"'],\s*[\"']iii[\"']"
                    r"|[\"']I[\"']\s*:\s*0\s*,\s*[\"'](II|ii)[\"']\s*:\s*2\b", "code"),
    ("P-3", "DT-3", r"[\"']C[\"']\s*:\s*0\s*,\s*[\"'](C#|Db|D|C-|C\+)[\"']\s*:\s*[12]\b", "code"),
    ("P-4", "DT-3", r"[\"'](Dor|dor)[\"']\s*[,:].{0,60}[\"'](Phryg|phryg|Phr|phr)[\"']", "code"),
    ("P-5", "DT-3", r"(=|\*|/)\s*(480|960|1920)(\.0)?\s*([;,)#]|$)|\b(480|960|1920)(\.0)?\s*(\*|/)", "code"),
    ("P-6", "DT-3", r"^\s*[+-]?\s*(0\.0|11\.7|3\.9|15\.6|13\.7|2\.0|17\.6|9\.8|7\.8|6\.8|5\.9|3\.4|10\.3|5\.4|10\.8|"
                    r"19\.6|21\.5|23\.5|1\.96?|6\.3|8\.2|16\.4|3\.5|17\.1|20\.5)\s*,\s*//", "code"),
    ("P-7", "DT-3", r"\b(1\.055757|0\.975911|0\.649691)\b", "code"),
    ("P-8", "DT-3", r"\b(kWStepIn|kStepBudget|kWSeq|kWDim|kWStepOut|kGateIMargin|kGateLMargin|kHalfDimFirstInversionBonus|"
                    r"kContradictionPenalty|kForeignPenalty|kDom7FlatFiveTpcPenalty|stepwiseBassInversionBonus|"
                    r"completeTriadInversionBonus|inversionSuspicionMargin|pedalConfidenceThreshold)\b", "code"),
    ("P-9", "DT-3", r"(=|<|>|\*)\s*9600\b|\b(64\.98|65\.93|66\.04)\b", "code"),
    ("P-10", "DT-3", r"\b(GateGE|GateGB|GateGC|GateGD|BiasCorrection)\b", "code"),
    ("P-11", "DT-3", r"([\"']" + NAMES_Q + r"[\"'].*){3}", "code"),
    # DT-4 post-commit mutation sites: writes to the fields of a published result after it is set.
    ("P-12", "DT-4", r"\.\s*(identity|function|keyModeResult|chordResults|alternatives|hasAssertiveExposure|"
                     r"keyExposureBucket|romanNumeral|chordSymbol|nashvilleNumber)\s*(\.\s*\w+\s*)?"
                     r"(=(?!=)|\+=|\.push_back|\.emplace_back|\.insert|\.erase|\.clear\b)", "code"),
    ("P-13", "DT-4", r"\[\s*[\"'](rootPitchClass|chordSymbol|romanNumeral|key|keyConfidence|quality|regions|root_pc|"
                     r"global_key|local_key)[\"']\s*\]\s*=(?!=)|\.(root_pc|global_key|local_key|roman_numeral|"
                     r"chord_symbol|abs_tick)\s*=(?!=)", "code"),
    # DT-5 consumer count: member reads of these portions' published fields and settings.
    ("P-14", "DT-5", r"(\.|->)\s*(harmonicIntervalBefore|harmonicIntervalAfter|eligibleVoiceCount|voicePairCount|"
                     r"motionSampleCount|evidenceStartTick|evidenceEndTick|clippedBySelectionEdge|cueDenied|"
                     r"intervalCount|staffEligible|chordal|sampleTick|treblePitches|bassPitch|incrementBars|ticksPerBar|"
                     r"enableExtension)\b", "code"),
    ("P-15", "DT-5", r"(\.|->)\s*(nextRootPc|diatonicToKey|keyTonicPc|hasAssertiveExposure|keyExposureBucket|"
                     r"segmentIndex|prefsFields|rulesDisabled|aboveThreshold|distinctRootsTotal|distinctRootsAbove|"
                     r"fanout|isManual|ignoreDeclaredMode|ticksPerQuarter)\b", "code"),
    ("P-16", "DT-5", r"(\.|->)\s*(sparseRefineEntries|sparseGuardShapeMatched|sparseAeolianGuardFires|"
                     r"analyzeChordCalls\w*|regionCommitCalls\w*|decoderWindowCalls\w*|diatonicFlag\w+|gate[IL]\w+|"
                     r"gateGEFires|tonicPrior\w+)\b", "code"),
    ("P-17", "DT-5", r"\b(" + CFG_NAMES + r")(Changed)?\(\)", "code"),
    ("P-18", "DT-5", r"\.(tick_diff|exact_start_match|exact_span_match|tone_set_match|chord_score_margin|bass_is_root|"
                     r"note_count|pitch_class_set|key_runner_up|three_way_cat|key_confidence|diatonic_to_key|"
                     r"qe_quality_pairs|qe_rn_pairs|kd_eq_global|kd_ne_global|kd_keyfail|keyparse_fail|root_aligned|"
                     r"bucket_dur|unscored_dur|figbass|pedal|phraseend)\b", "code"),
    # DT-12 anchors and references in comments and docstrings.
    ("P-19", "DT-12", r"[A-Za-z0-9_./-]+\.(cpp|h|py|md|json|qml|txt):\d+", "comment"),
    ("P-20", "DT-12", r"(^|[\s(,]):\d{2,5}\b", "comment"),
    ("P-21", "DT-12", r"\b[A-Za-z0-9_./-]*[A-Za-z0-9_-]\.(md|py|json|csv|tsv)\b", "comment"),
    ("P-22", "DT-12", r"\b[A-Za-z0-9_]+\.(cpp|h)\b(?!:\d|[\"'>])", "comment"),
    ("P-23", "DT-12", r"(//|/\*|^\s*\*).*(\bk[A-Z][A-Za-z0-9_]*\b|\b[a-z][a-z0-9]*[A-Z][A-Za-z0-9_]*\(\))", "comment"),
    ("P-24", "DT-12", r"\b_?[a-z][a-z0-9]*(_[a-z0-9]+)+\(\)", "comment"),
    # DT-16 raw score reads outside the fact layer.
    ("P-25", "DT-16", r"->(ppitch|tpc1|tpc2|playTicksFraction|firstTiedNote|lastTiedNote|tieFor|tieBack|graceNotes|"
                      r"keySigEvent)\(\)", "code"),
    ("P-26", "DT-16", r"\b(tick2measure|tick2segment|tick2leftSegment|keySigEvent|nextChordRest)\s*\(", "code"),
    ("P-27", "DT-16", r"toChord\([^)]*\)->notes\(\)|(\.|->)noteList\(\)|\b(isChordTrackStaff|staffIsEligible)\s*\(", "code"),
    # DT-26 caller enumerations the arms rest on, and the comments' own completeness claims.
    ("P-28", "DT-26", r"\b(buildVoiceLinearView|computeMotionProfile|computeIntervalProfile\w*|classifySelection\w*|"
                      r"classifyTexture\w*|computePhraseBoundaryProfile|phraseBoundaryTicks|closePositionVoicing|"
                      r"chordTonePitchClasses)\s*\(", "code"),
    ("P-29", "DT-26", r"\b(formatSymbol|formatRomanNumeral|formatNashvilleNumber|formatChordResultForStatusBar|"
                      r"keyModeSuffix|keyModeTonicName|deriveBaseRomanNumeral|classifyRelationalLabel|"
                      r"labelTonicizations)\s*\(", "code"),
    ("P-30", "DT-26", r"\b(applyGlobalOverride|loadAndApply|applyModePriorPreset|currentModePriorPreset|"
                      r"produceNotationRecord|noteView|spanViewSegments|isRegisteredGlobal)\s*\(|\bHarmonicVocabulary\b"
                      r"|\bTuningRegistry::\w+\s*\(", "code"),
    ("P-31", "DT-26", r"\b(applyTuningAtNote|applyRegionTuning|computeTieChainOffset|preferredTuningSystem)\s*\(", "code"),
    ("P-32", "DT-26", r"\b(decodePiece|loadCorpus|jointOursQuality|diagnoseChord|keyCollectionProbe)\s*\(", "code"),
    ("P-33", "DT-26", r"\b(load_wir_regions|parse_rntxt_file|find_wir_file|parse_abc_harmonies_file|classify_pair|"
                      r"_our_key_ident|_our_key_tonic|_dcml_key_tonic|three_way_classify|roots_agree|"
                      r"grid_score_regions|bin_curve|match_points)\s*\(", "code"),
    ("P-34", "DT-26", r"(nothing (in src/ |else |in tools/ )?(calls|reads|consumes|uses)\b|\bno (other |second |"
                      r"production |live )?(caller|consumer|reader|writer|copy|user)s?\b|\bonly (caller|consumer|reader|"
                      r"writer|user)s?\b|exercised only by|\btests? only\b|\btest-only\b|\bonly (by|from|in) (the |its )?"
                      r"(unit )?tests\b|[Tt]he only caller|\bONLY (writer|reader|caller)|\bONE (reader|caller|writer|"
                      r"path|source|consumer)\b|[Ss]ingle source|SINGLE SOURCE|\bevery (caller|reader|consumer|call site)\b)",
     "comment"),
    # DT-27 wrong-arm comments: comment lines carrying a reach word.
    ("P-35", "DT-27", r"\b(DORMAN(T|CY)|[Dd]orman(t|cy)|LIVE|[Ll]ive (on|in|path|paths|pipeline|bridge|notation|analysis|"
                      r"arm|production|key|code|caller|surface)|WIRED|[Ww]ired|[Pp]roduction|PRODUCTION|[Ll]egacy[- ]"
                      r"(arm|path|paths|only|analysis|pipeline|code|branch)|LEGACY|[Uu]nused|UNUSED|no (production )?"
                      r"(caller|consumer)s?|[Uu]nreached|[Dd]ead code)\b", "comment"),
    # DT-32 layers named by number.
    ("P-36", "DT-32", r"\b(Layers?[ -]?[0-9](\.[0-9])?([/,-] ?[0-9](\.[0-9])?)*|L[0-9](\.[0-9])?(/L?[0-9](\.[0-9])?)*)\b",
     "comment"),
]

REFERENCE_PATTERNS = {"P-19": "anchor", "P-21": "reference", "P-22": "fileref", "P-23": "symbol", "P-24": "pysymbol"}
SYMBOL_ID = re.compile(r"\bk[A-Z][A-Za-z0-9_]*\b|\b[a-z][a-z0-9]*[A-Z][A-Za-z0-9_]*(?=\(\))")
PYSYMBOL_ID = re.compile(r"\b_?[a-z][a-z0-9]*(?:_[a-z0-9]+)+(?=\(\))")

TEST = r"(^|/)tests?/|_tests?\.(cpp|h)$|(^|/)test_[^/]*\.py$"
OUTSIDE_ANALYSIS = (r"^src/(engraving|importexport|notationscene|project|braille|web|preferences|inspector|app|"
                    r"framework|appshell|palette|instrumentsscene|playback|print|converter|context|learn|"
                    r"multiinstances|cloud|update|workspace|musesounds|autobot|diagnostics|stubs)/")
DATA = (r"\.(json|jsonl|txt|md|csv|tsv|xml|musicxml|mscx|svg|qml|ui|mss|cti|utb|dis|ctb|uti|xsd|tmpl|css|html|js|in|"
        r"cmake|yml|yaml|toml|sh|bat|ps1|rntxt|krn|abc|bww|ts|qrc|plist|ini|cfg|rc|h\.in)$|CMakeLists\.txt$|"
        r"(^|/)thirdparty/|(^|/)Doxyfile$|(^|/)(NEWS|HACKING|README|LICENSE|COPYING)")

# Dispositions recorded at a place after reading it: (pattern, path, line) -> text. Filled in below the rules.
DISPOSITION_AT = {}
# Per-pattern rules on the path: (pattern, path regex, text). The first rule that matches gives the disposition.
RULES = []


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
    if files != SCOPE_FILES:
        stop(f"the rows name {sorted(files ^ SCOPE_FILES)} beyond or short of the 122 files written out here")
    return rows


def other_portion_files(repo, commit):
    """The files of the first, second and third portions' row lists at <commit>, less this run's 122."""
    out = set()
    for path in OTHER_ROWS:
        _, data = git(repo, "show", f"{commit}:{path}")
        out |= {r["file"] for r in csv.DictReader(data.decode("utf-8").splitlines())}
    return out - SCOPE_FILES


def run_pattern(repo, commit, regex):
    rc, out = git(repo, "grep", "-P", "-n", "-I", "-e", regex, commit, "--", *TREE, ok=(0, 1))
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


FILE_TEXT = {}


def file_text(repo, commit, path):
    if path not in FILE_TEXT:
        _, data = git(repo, "show", f"{commit}:{path}")
        FILE_TEXT[path] = data.decode("utf-8", errors="replace")
    return FILE_TEXT[path]


def lines_of(repo, commit, path):
    return file_text(repo, commit, path).count("\n") + 1


CXX_LIKE = re.compile(r"\.(cpp|cc|c|h|hpp|hh|mm|qml|js|cs|java)$")
HASH_LIKE = re.compile(r"(CMakeLists\.txt|\.cmake|\.sh|\.yml|\.yaml|\.toml|\.ps1)$")
SPANS = {}


def comment_spans_cxx(text):
    """Per line (1-based), the column spans that are C/C++ comments. Strings and character literals are skipped."""
    spans = {}
    i, n, line, col0 = 0, len(text), 1, 0
    state = None
    start = None

    def add(ln, a, b):
        spans.setdefault(ln, []).append((a, b))

    while i < n:
        c = text[i]
        if state is None:
            if c == "\n":
                line += 1
                col0 = i + 1
            elif text.startswith("//", i):
                j = text.find("\n", i)
                j = n if j < 0 else j
                add(line, i - col0, j - col0)
                i = j
                continue
            elif text.startswith("/*", i):
                state, start = "block", i - col0
                i += 2
                continue
            elif c == '"' or c == "'":
                q = c
                i += 1
                while i < n and text[i] != q and text[i] != "\n":
                    i += 2 if text[i] == "\\" else 1
        elif state == "block":
            if c == "\n":
                add(line, start, i - col0)
                line += 1
                col0 = i + 1
                start = 0
            elif text.startswith("*/", i):
                add(line, start, i + 2 - col0)
                state = None
                i += 2
                continue
        i += 1
    if state == "block":
        add(line, start, n - col0)
    return spans


def comment_spans_py(text):
    """Per line, the spans of Python comments and of docstring-form strings (a string that is a statement)."""
    spans = {}

    def add(ln, a, b):
        spans.setdefault(ln, []).append((a, b))

    try:
        toks = list(tokenize.generate_tokens(io.StringIO(text).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        for k, L in enumerate(text.split("\n"), start=1):
            j = L.find("#")
            if j >= 0:
                add(k, j, len(L))
        return spans
    lines = text.split("\n")
    prev = tokenize.NEWLINE
    for t in toks:
        if t.type == tokenize.COMMENT:
            add(t.start[0], t.start[1], t.end[1])
        elif t.type == tokenize.STRING or (hasattr(tokenize, "FSTRING_START") and t.type == tokenize.FSTRING_START):
            if prev in (tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT, tokenize.NL, tokenize.ENCODING):
                (l0, c0), (l1, c1) = t.start, t.end
                if t.type != tokenize.STRING:
                    l1, c1 = l0, len(lines[l0 - 1])
                for ln in range(l0, l1 + 1):
                    a = c0 if ln == l0 else 0
                    b = c1 if ln == l1 else len(lines[ln - 1])
                    add(ln, a, b)
        if t.type not in (tokenize.COMMENT, tokenize.NL):
            prev = t.type
    return spans


def comment_spans_hash(text):
    spans = {}
    for k, L in enumerate(text.split("\n"), start=1):
        j = L.find("#")
        if j >= 0:
            spans.setdefault(k, []).append((j, len(L)))
    return spans


def line_class(repo, commit, path, line, text, regex):
    """'comment' when a match of regex on the line lies in a comment or docstring; 'code' when the file has a comment
    form and none does; 'data' for a file with no comment form (data, documents, markup)."""
    if path.endswith(".py"):
        kind = "py"
    elif CXX_LIKE.search(path):
        kind = "cxx"
    elif HASH_LIKE.search(path):
        kind = "hash"
    else:
        return "data"
    if path not in SPANS:
        t = file_text(repo, commit, path)
        SPANS[path] = (comment_spans_py if kind == "py" else comment_spans_cxx if kind == "cxx" else comment_spans_hash)(t)
    spans = SPANS[path].get(line, [])
    for m in re.finditer(regex, text):
        a, b = m.start(), m.end()
        for s, e in spans:
            if a < e and b > s:
                return "comment"
    return "code"


def tree_files(repo, commit):
    _, out = git(repo, "ls-tree", "-r", "--name-only", commit)
    names = out.decode("utf-8").splitlines()
    by_base = {}
    for n in names:
        by_base.setdefault(n.rsplit("/", 1)[-1], []).append(n)
    return set(names), by_base


REF_RX = {
    "anchor": r"[A-Za-z0-9_./-]+\.(cpp|h|py|md|json|qml|txt):\d+",
    "reference": r"\b[A-Za-z0-9_./-]*[A-Za-z0-9_-]\.(md|py|json|csv|tsv)\b",
    "fileref": r"\b[A-Za-z0-9_]+\.(cpp|h)\b(?!:\d|[\"'>])",
}
SYMBOLS_IN_CODE = set()


def resolve_symbols(repo, commit, ids, scratch):
    """Of the symbols comments name, those that occur in code (not comments) of src/ or tools/ (outside tools/audit/)
    at <commit>. One git grep over the whole name list; each matching line's code part is checked."""
    ids = sorted(ids)
    if not ids:
        return
    with open(scratch, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(ids) + "\n")
    rc, out = git(repo, "grep", "-n", "-I", "-w", "-F", "-f", scratch, commit, "--",
                  ":(glob)src/**/*.cpp", ":(glob)src/**/*.h", ":(glob)tools/**/*.cpp", ":(glob)tools/**/*.h",
                  ":(glob)tools/**/*.py", ":(exclude)tools/audit", ok=(0, 1))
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
        path, ln, text = m.group(1), int(m.group(2)), m.group(3)
        found = [w for w in word.findall(text) if w in idset and w not in SYMBOLS_IN_CODE]
        if not found:
            continue
        kind = "py" if path.endswith(".py") else "cxx"
        if path not in SPANS:
            t = file_text(repo, commit, path)
            SPANS[path] = comment_spans_py(t) if kind == "py" else comment_spans_cxx(t)
        spans = SPANS[path].get(ln, [])
        for w in found:
            for mm in re.finditer(r"\b" + re.escape(w) + r"\b", text):
                if not any(mm.start() < e and mm.end() > s for s, e in spans):
                    SYMBOLS_IN_CODE.add(w)
                    break


def symbol_ids(kind, text):
    rx = SYMBOL_ID if kind == "symbol" else PYSYMBOL_ID
    out = []
    for m in rx.finditer(text):
        if m.group(0) not in out:
            out.append(m.group(0))
    return out


def resolve_reference(repo, commit, pid, text, names, by_base):
    """The mechanical resolution of a DT-12 reference: does every file or symbol the line names resolve?"""
    kind = REFERENCE_PATTERNS.get(pid)
    if kind is None:
        return None
    if kind in ("symbol", "pysymbol"):
        ids = symbol_ids(kind, text)
        if not ids:
            return None
        missing = [i for i in ids if i not in SYMBOLS_IN_CODE]
        if missing:
            return "; ".join(f"{i}: no occurrence in the code of src/ or tools/ (does not resolve)" for i in missing)
        return f"{', '.join(ids)}: each occurs in the code of src/ or tools/ (resolves)"
    parts = []
    for m in re.finditer(REF_RX[kind], text):
        ref = m.group(0)
        name, _, lno = ref.partition(":") if kind == "anchor" else (ref, "", "")
        name = name.lstrip("./")
        cands = [name] if name in names else by_base.get(name.rsplit("/", 1)[-1], [])
        if not cands:
            parts.append(f"{ref}: no file of that name in the tree at the commit (does not resolve)")
        elif kind == "anchor":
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


def disposition(repo, commit, pid, subject, path, line, text, cls, names, by_base):
    d = DISPOSITION_AT.get((pid, path, line))
    if d:
        return d
    for rp, rx, rtext in RULES:
        if rp == pid and re.search(rx, path):
            return rtext
    if subject == "comment" and cls != "comment":
        return ("the match lies in code or data text, not in a comment or docstring: the type's subject is the text of "
                "comments (mechanical class)")
    if subject == "code" and cls == "comment":
        return "the match lies in a comment or docstring, not in code: no value, write, read or call (mechanical class)"
    if pid in REFERENCE_PATTERNS:
        r = resolve_reference(repo, commit, pid, text, names, by_base)
        if r:
            return f"DT-12 reference outside these portions' files; mechanical resolution: {r}"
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
    build_rules(other_rx)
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

    all_hits = {pid: run_pattern(a.repo, a.commit, regex) for pid, _, regex, _ in PATTERNS}
    classes = {}
    for pid, _, regex, _ in PATTERNS:
        for path, line, text in all_hits[pid]:
            classes[(pid, path, line)] = line_class(a.repo, a.commit, path, line, text, regex)
    ids = set()
    for pid, kind in REFERENCE_PATTERNS.items():
        if kind in ("symbol", "pysymbol"):
            for path, line, text in all_hits[pid]:
                if classes[(pid, path, line)] == "comment":
                    ids |= set(symbol_ids(kind, text))
    resolve_symbols(a.repo, a.commit, ids, a.candidates + ".ids")

    pattern_lines, remainder_lines, candidate_lines, missing, used = [], [], [], [], set()
    for pid, dt, regex, subject in PATTERNS:
        hits = all_hits[pid]
        scope = [h for h in hits if h[0] in SCOPE_FILES]
        rest = [h for h in hits if h[0] not in SCOPE_FILES]
        if len(hits) - len(scope) != len(rest):
            stop(f"{pid}: tree {len(hits)} - scope {len(scope)} != remainder {len(rest)}")
        pattern_lines.append([pid, dt, regex, str(len(hits)), str(len(scope)), str(len(rest))])
        for path, line, text in scope:
            cls = classes[(pid, path, line)]
            res = ""
            if pid in REFERENCE_PATTERNS and cls == "comment":
                res = "\t" + (resolve_reference(a.repo, a.commit, pid, text, names, by_base) or "(no reference)")
            candidate_lines.append(f"{pid}\t{dt}\tSCOPE\t{cls}\t{path}:{line}\t{text.strip()}{res}")
        for path, line, text in rest:
            cls = classes[(pid, path, line)]
            d = disposition(a.repo, a.commit, pid, subject, path, line, text, cls, names, by_base)
            if (pid, path, line) in DISPOSITION_AT:
                used.add((pid, path, line))
            candidate_lines.append(f"{pid}\t{dt}\tREMAINDER\t{cls}\t{path}:{line}\t{text.strip()[:200]}\t{d or '(none)'}")
            if d is None:
                missing.append(f"{pid} {path}:{line}")
            else:
                remainder_lines.append([pid, f"{path}:{line}", d])

    with open(a.candidates, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(candidate_lines) + "\n")
    unused = sorted(set(DISPOSITION_AT) - used)
    if unused:
        stop(f"{len(unused)} per-place dispositions match no remainder hit; first: {unused[0]}")
    if missing:
        stop(f"{len(missing)} remainder hits have no disposition (candidate list written to {a.candidates}); "
             f"first: {missing[0]}")
    listed = {}
    for r in remainder_lines:
        listed[r[0]] = listed.get(r[0], 0) + 1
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
    print(f"bundle47 pass2 sweep: patterns {len(pattern_lines)}, tree hits {total}, scope hits {scope}, "
          f"remainder {len(remainder_lines)}, reconciled")
    sys.exit(0)


def build_rules(other_rx):
    """The per-pattern path rules, in order: the pattern's own rules, test code, modules outside the harmonic analysis,
    data and markup files, other portions' files, tools outside the row list, the rest of src/. The caller patterns of
    DT-26 (NO_CATCHALL) get no rule for the last three: each of their remainder hits there is read at its place."""
    for pid, dt, _, subject in PATTERNS:
        for rx, rtext in PATTERN_RULES.get(pid, []):
            RULES.append((pid, rx, rtext))
        RULES.append((pid, TEST, f"test code outside these portions' files: a test's own text, not a {dt} instance of "
                                 f"portions 4 to 7 (and, for a caller or reader, tests are not production for src/ "
                                 f"units, rule 8)"))
        RULES.append((pid, OUTSIDE_ANALYSIS, f"a module outside the harmonic analysis (the engraving model, an importer "
                                             f"or exporter, the user interface): a different subject, not a {dt} "
                                             f"instance of these portions"))
        RULES.append((pid, DATA, f"a data, document, build or markup file (no code of these portions): not a {dt} "
                                 f"instance"))
        if pid in NO_CATCHALL:
            continue
        RULES.append((pid, other_rx, OTHER_PORTION.get(pid, f"a file of the first, second or third portion's row list: "
                                                            f"its {dt} question was swept by that portion's own pass")))
        RULES.append((pid, r"^tools/", NONROW_TOOL.get(pid, f"a tool outside these portions' row list (no audited "
                                                            f"portion's file): not a {dt} instance of these portions")))
        RULES.append((pid, r"^src/", NONROW_SRC.get(pid, f"a file of src/ in no audited portion's row list: not a {dt} "
                                                          f"instance of these portions")))


NO_CATCHALL = {"P-28", "P-29", "P-30", "P-31", "P-32"}
GEN = "^tools/notation_seams/gen_callpath_facts\\.py$"
# Pattern-specific path rules: pattern -> [(path regex, text)], tried before the generic rules.
PATTERN_RULES = {
    "P-30": [(GEN, "a measurement tool's table of the producer's call sites, held as strings: names the call, makes none")],
    "P-31": [(GEN, "a measurement tool's table of the tuning bridge's call sites, held as strings: names the function, "
                   "calls none")],
}
OTHER_PORTION = {
    "P-1": ("a pitch-name table in a file of the first, second or third portion (the joint record's one name per pitch "
            "class, kPcKeyName): that portion's own table, swept by its pass; not a copy of the write-back's spelled "
            "tables, which choose the name by the spelled pitch"),
}
NONROW_TOOL = {
    "P-1": ("a tool outside the row list holding its own pitch-class name table: a further copy of the table the sweep's "
            "hit on the row-list tools (characterise_bir_false, mode_grading_adjudication_probe, oracle_root_metric) "
            "names; not a row of these portions"),
    "P-3": ("a tool outside the row list holding its own letter-to-pitch-class map, as dcml_parser does: copies in "
            "one-off diagnostics of no audited portion; not a row of these portions"),
    "P-33": ("a tool outside the row list calling the shared grading or loading function: one more caller, which only "
             "widens the reach of a function the row-list tools and their tests already reach (portion 7's production "
             "is any option of any tool or any test, rule 8); no arm of these portions changes"),
}
NONROW_SRC = {}

DISPOSITION_AT.update({
    ("P-11", "tools/joint_estimator/probe_run.py", 40): (
        "the Python probe's _QUAL_STR, the original that jointrender.cpp's jointOursQuality map copies value for value "
        "(its comment at jointrender.cpp:33 says so): the other half of the sweep's hit on that map"),
    ("P-11", "tools/joint_estimator/probe_run.py", 41): "the second line of probe_run._QUAL_STR: the same pair",
    ("P-11", "tools/joint_estimator/probe_run.py", 43): "the fourth line of probe_run._QUAL_STR: the same pair",
    ("P-11", "tools/cc_e0_fullspine_measure.py", 42): (
        "the full-spine measurement's _SYM_QUALITIES, equal set for set to theta_fit.py:43: the other half of the "
        "sweep's hit on theta_fit's copy"),
    ("P-29", A + "section/sectioncadencedetection.cpp", 247): (
        "detectPivotChords formatting the pivot's old-key numeral with formatRomanNumeral (F-5.1-11 names this "
        "caller): one more live caller of the formatter; its arm stands"),
    ("P-29", A + "section/sectioncadencedetection.cpp", 256): "the same pivot labeling, the new-key numeral",
    ("P-29", NI + "notationcomposingbridge.h", 189): "the declaration of formatChordResultForStatusBar",
    ("P-30", A + "progression/progressionrecognizer.cpp", 200): (
        "the progression recognizer's parameter of type HarmonicVocabulary, the caller F-6.1-4 names; the recognizer "
        "itself is reached only by its tests and the batch tool's --dump-progressions diagnostic"),
    ("P-30", A + "progression/progressionrecognizer.h", 325): "the declaration of the same parameter",
    ("P-32", A + "joint/jointrender.h", 51): "the declaration of jointOursQuality",
    ("P-32", A + "section/sectionrecordadapter.cpp", 210): (
        "the record adapter turning jointOursQuality's grading string into the published alternative's ChordQuality "
        "(F-7.1-3): a live caller, so jointOursQuality's arm is live"),
    ("P-32", A + "section/sectionrecordadapter.cpp", 254): (
        "the record adapter turning jointOursQuality's string into the committed reading's ChordQuality (F-7.1-3): "
        "a live caller"),
})


if __name__ == "__main__":
    main()
