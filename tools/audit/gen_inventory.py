#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# MuseScore-Studio-CLA-applies
"""
gen_inventory.py — the machine-generated audit inventory for the EG-7 layer
certification audits (OI-84). ONE PASS-1 instrument, layer-selected by --layer
(l1l2 default — the original L1/L2 audit; l3 — the Layer-3 key/mode audit; l4 — the
Layer-4 chord audit; l5 — the Layer-5 function + measurement-instruments audit).
One path per concern (#6): the same enumeration + extraction serves every layer;
--layer picks the deep-audited tag set, the output dir, and the per-layer tag
refinement.

  --layer l5 adds a SECOND scope root beside src/composing: the measurement
  INSTRUMENTS under tools/ (the regression-stop chain, the corpus generators/
  validators, the ground-truth parser, the comparison/grading tools, the fit
  manifest, and batch_analyze as the shared harness). Because most instruments are
  PYTHON, l5 extraction routes each deep file by extension — the C++ scan (below)
  for .cpp/.h, and a Python `ast` scan for .py (functions/literals/branches/class
  fields/internal-imports/file-IO). One instrument, two language front-ends; the
  row schema is shared. See L5_REFINE (the L5-source population tags) and
  INSTRUMENT_RULES (the tools/ instrument enumeration).

WHAT THIS IS (protocol P1, cowork_audit_protocol.md; #17(f) applied to audit SCOPE):
  The audit domain is generated MECHANICALLY from the code, never chosen by hand.
  For the ENTIRE src/composing/ tree (tracked files at HEAD) it produces:
    (1) a FILE TABLE — every tracked file tagged L1 / L2 / L3+ / RETIRES with a
        one-line reason. The tag map is authored (a classification, verified against
        ARCHITECTURE.md + the roadmap layer definitions — see TAG_RULES below), but
        the ENUMERATION is total: the script EXITS NONZERO if any tracked file lacks
        a disposition (P1 totality — nothing silently skipped).
    (2) for every L1/L2-tagged file, the complete row lists:
          (a) functions/methods       -> l1l2_functions.csv
          (b) numeric literals         -> l1l2_literals.csv   (trivial 0/1 excluded)
          (c) struct/class fields on   -> l1l2_fields.csv     (header-declared = visible
              types visible outside                              outside the file)
          (d) branches (if/switch/?:)  -> l1l2_branches.csv
          (e) cross-layer calls/deps   -> l1l2_crosslayer.csv (includes crossing a
                                                                 layer/dir boundary)
    (3) a stamped manifest.json (HEAD commit, this script's blob sha, corpus hash,
        per-table row counts) — #16 reproducibility.

EXTRACTION METHOD (stated so the instrument is ESTABLISHED, #19 — not a black box):
  C++ is scanned, not compiled. Comments (// and /* */), string/char literal bodies,
  and preprocessor lines are blanked (line numbers preserved) before pattern matching,
  so nothing inside a comment or string is ever counted. Function DEFINITIONS are
  found by a brace-depth walk (an identifier '(' ... ')' [qualifiers/init-list] '{'
  that opens a body), which also yields each function's [start,end) line span so
  literals/branches can be attributed to their enclosing function. Header function
  DECLARATIONS (ending ';') are found by regex. The method is HEURISTIC and biased to
  OVER-capture (a false extra row gets a 'no issue' disposition; a missed row is the
  real risk) — known limits: macro-generated code, function-pointer typedefs, and
  deeply-nested lambdas may be mis-attributed. A constructor whose member-initializer
  list stands between its parameter list and its body is counted once, but named by its
  last initializer and dated from the line its body opens (found 2026-12-16 at
  src/composing/analysis/decode/chordpathdecoder.h, where ChordPathDecoder at line 89 is
  the row m_level at line 91). In the three files of the 2026-12-16 hand check no lambda
  was counted as a function. --self-check prints per-file counts for the
  establish-the-instrument cross-check (#19).

RUN:
  python tools/audit/gen_inventory.py                    # L1/L2 audit → tools/audit/l1l2/
  python tools/audit/gen_inventory.py --layer l3         # L3 audit    → tools/audit/l3/
  python tools/audit/gen_inventory.py --layer l4         # L4 audit    → tools/audit/l4/
  python tools/audit/gen_inventory.py --layer l5         # L5+instr    → tools/audit/l5/
  python tools/audit/gen_inventory.py --self-check       # + per-file extraction counts
  python tools/audit/gen_inventory.py --layer specaudit  # the audit against the derived specifications:
                                                         # every file, no July tag → tools/audit/specaudit/
  python tools/audit/gen_inventory.py --layer specaudit --tags <table> [--second <table>]
                                                         # + counts per tag and status (see main_specaudit)
  python tools/audit/gen_inventory.py --layer specaudit --calls
                                                         # the caller scan over the whole of src/ (main_spec_calls):
                                                         # writes only calls_*.csv and calls_manifest.json
  python tools/audit/gen_inventory.py --out-dir <scratch># override the artifact dir (byte-id check)
  (exit 0 iff every tracked file in scope received a tag; nonzero on any untagged file — P1.)
"""

import csv
import json
import os
import re
import subprocess
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SCOPE_DIR = "src/composing"
CORPUS_HASH = "c50002fee1"   # the pinned corpus for these audits (instruction Task 1.3)

# ── Which layer's audit this run generates (P1 scope selector) ────────────────
# The SAME instrument serves every EG-7 layer audit (one path per concern, #6). A
# --layer flag selects (a) which tag set is "deep-audited", (b) the output dir, and
# (c) an optional per-layer tag REFINEMENT applied over the base TAG_RULES below.
#
#   --layer l1l2 (default): the original L1/L2 certification inventory. The base
#     TAG_RULES are used verbatim, DEEP_TAGS = (L1, L2), artifacts under
#     tools/audit/l1l2/. Byte-identical to the committed L1/L2 run — the L3_REFINE
#     step is NOT applied, so this file's L1/L2 output is unchanged.
#   --layer l3: the Layer-3 (key/mode) certification inventory. The L3_REFINE
#     overrides below refine the base L3+ tags on the key/mode files into L3 /
#     L3-MIXED (and correct the mis-tags that audit found), DEEP_TAGS = (L3, L3-MIXED),
#     artifacts under tools/audit/l3/. Everything else is unchanged.
#   --layer l4: the Layer-4 (chord) certification inventory (this instruction). The
#     L4_REFINE overrides below refine the base L3+/RETIRES tags on the chord/decode
#     files into the THREE populations the instruction names — L4-SCORER (c, the LIVE
#     surviving scorer core the dormant decoder reuses), L4-DECODER (b, the DORMANT
#     ChordSliceDecoder), L4-RETIRES (a, the legacy competition tail + Gates A-L that
#     retire at engagement) — plus L4-MIXED (in-scope L4 content beside other-layer
#     types) and DEFERRED (verified NOT L4). DEEP_TAGS = (L4-SCORER, L4-DECODER,
#     L4-MIXED); L4-RETIRES gets a file-level interpretation-check note only (NO deep
#     rows); DEFERRED and non-chord files are out of scope. Artifacts under
#     tools/audit/l4/. Every tag re-verified at the code + call sites (a mis-tag is a
#     finding, not inherited) — see L4_REFINE.
def _selected_layer(argv):
    if "--layer" in argv:
        i = argv.index("--layer")
        if i + 1 < len(argv):
            return argv[i + 1]
    return "l1l2"

AUDIT_LAYER = _selected_layer(sys.argv)
if AUDIT_LAYER not in ("l1l2", "l3", "l4", "l5", "oi199", "specaudit"):
    sys.stderr.write("unknown --layer %r (expected l1l2 | l3 | l4 | l5 | oi199 | specaudit)\n" % AUDIT_LAYER)
    sys.exit(2)

# ── The instruments scope (l5 only): a SECOND enumeration root beside src/composing ─
# The measurement chain lives under tools/. The enumeration DOMAIN is mechanical and
# total: TOP-LEVEL tracked tools/*.{py,cpp,json} + tools/tests/*.py. Subtrees that are
# the audit's OWN artifacts or committed reference/fitted DATA (tools/audit/,
# tools/robust_stop/, tools/calibration_maps/, tools/reports/, tools/refresh_divergence_*/,
# tools/fonttools/, tools/jsdoc/, gitignored corpus dirs) are EXCLUDED — they are
# instrument OUTPUTS or unrelated build tooling, not instruments under audit. The
# exclusion is documented here so the boundary is auditable (nothing silently dropped).
# NOTE: git pathspec `*` spans `/`, so the depth filter is applied in Python, not the glob.
INSTRUMENT_SCOPE_EXTS = (".py", ".cpp", ".json")


def _selected_out_dir(argv, default):
    # --out-dir <dir> overrides the artifact directory (used to re-generate into a
    # scratch dir for a byte-identity check without touching the committed artifacts).
    if "--out-dir" in argv:
        i = argv.index("--out-dir")
        if i + 1 < len(argv):
            return os.path.abspath(argv[i + 1])
    return default

OUT_DIR = _selected_out_dir(sys.argv, os.path.join(REPO_ROOT, "tools", "audit", AUDIT_LAYER))
PREFIX = AUDIT_LAYER   # row-list CSV filename prefix (l1l2_* / l3_*)

# ── The tag map (P1 file table) ──────────────────────────────────────────────
# Ordered rules; FIRST match wins. Each rule: (matcher, tag, reason).
#   matcher: a path (exact, repo-relative, forward-slash) OR a "dir/" prefix.
# Tags: L1 / L2 (deep-audited here) ; L3+ (out of THIS audit's scope, own layer
# audit later) ; RETIRES (on the R1-R10 retirement map — #12 interpretation-check at
# deletion only, per EG-7/OI-84, NOT deep-audited).
# Authority: ARCHITECTURE.md §"Layer 1/2"; cowork_layer1_note_model_design.md §3/§5;
# cowork_layer2_slicing_design.md §3; roadmap retirement map R1-R10 (docs/
# implementation_roadmap.md:138-145); the instruction's L1/L2 definition.
TAG_RULES = [
    # ---- L1: the fact layer (note model + L1.5 notation-derived views) ----
    ("src/composing/analysis/notemodel/note_model.h",  "L1",
     "Note-model core (NoteModel/NoteQueryIndex) — Architectural Layer 1 fact layer (layer1 design §3/§5)"),
    ("src/composing/analysis/notemodel/note_model.cpp", "L1",
     "Note-model core impl (build/tie-resolve/eligibility/query index) — Architectural Layer 1 (layer1 design §4/§6)"),
    ("src/composing/analysis/engravingbridge/regiontonecollector.h", "L1",
     "Derived summary views over the note model (weightedPcView/soundingAt) — L1 §3/§5; check for legacy collectRegionTones residue"),
    ("src/composing/analysis/engravingbridge/regiontonecollector.cpp", "L1",
     "Derived summary views impl — L1 §3/§5; check for legacy collectRegionTones residue (R-note)"),
    ("src/composing/analysis/engravingbridge/regiontoneprimitives.cpp", "L1",
     "weightedPcView/soundingAt primitive impl — L1 derived views (layer1 design §3)"),
    ("src/composing/analysis/engravingbridge/spellingview.h", "L1",
     "Spelling view — L1.5 notation-derived reader (instruction L1 def; R4 shared-spelling-view survivor)"),
    ("src/composing/analysis/engravingbridge/spellingview.cpp", "L1",
     "Spelling view impl — L1.5 notation-derived reader (R4 survivor)"),
    ("src/composing/analysis/engravingbridge/phraseboundaryview.h", "L1",
     "Phrase-boundary primitive — L1.5 notation-derived view (cowork_phrase_boundary_design.md)"),
    ("src/composing/analysis/engravingbridge/phraseboundaryview.cpp", "L1",
     "Phrase-boundary primitive impl — L1.5 notation-derived view"),
    ("src/composing/analysis/scoreharvest/metricweights.h", "L1",
     "Metric-weight primitive (regionMetricWeightForOnsetTick) — L1.5 (layer2 design §8 metric-weight contract)"),
    ("src/composing/analysis/scoreharvest/metricweights.cpp", "L1",
     "Metric-weight primitive impl — L1.5 notation-derived value (layer2 design §8)"),

    # ---- L2: segmentation (the SURVIVING change-point slicer) ----
    ("src/composing/analysis/slicing/slicer.h", "L2",
     "Change-point slicer (changePointSlices/Slice) — Architectural Layer 2 survivor (layer2 design §3)"),
    ("src/composing/analysis/slicing/slicer.cpp", "L2",
     "Change-point slicer impl — Architectural Layer 2 survivor (layer2 design §4/§5)"),

    # ---- RETIRES: the L2-legacy segmenter (segment-first spine) ----
    ("src/composing/analysis/harmony/harmonicsegmenter.h", "RETIRES",
     "L2-LEGACY greedy-expand segmenter — retires R6 (segment-first spine), superseded by the change-point slicer; #12-check the anchor thresholds"),
    ("src/composing/analysis/harmony/harmonicsegmenter.cpp", "RETIRES",
     "L2-LEGACY greedy-expand segmenter impl — retires R6; #12-check kAnchorMinScore/kRound2MinScore + greedy-expand interpretation"),

    # ---- RETIRES: R1 legacy chord competition + Gates A-L (+ R9 file split) ----
    ("src/composing/analysis/chord/chordanalyzer.cpp", "RETIRES",
     "R1 legacy chord competition + Gates A-L; R9 file-split — retires at E4 (roadmap R1/R9)"),
    ("src/composing/analysis/chord/postscoringgates.cpp", "RETIRES",
     "R1 legacy post-scoring Gates I/K/L — retires with the legacy competition at E4"),

    # ---- L3+ : out of THIS audit's scope, deferred to the owning layer's audit ----
    # chord/decode (L4)
    ("src/composing/analysis/chord/", "L3+",
     "chord/decode layer (L4) — deferred to the L4 certification audit (chordslicedecoder is the L4 survivor; chordanalyzer.h types consumed cross-layer)"),
    ("src/composing/analysis/decode/", "L3+",
     "L3 key-mode decoder scaffolding — deferred to the L3 audit"),
    ("src/composing/analysis/function/", "L3+",
     "function layer (L5) — deferred to the L5 audit (harmonicfunctionlayer rename R7; forwardoverride/resolver are Tier-1 armed traps)"),
    ("src/composing/analysis/grouping/", "L3+",
     "grouping for display (L6) — deferred to the L6 audit"),
    ("src/composing/analysis/joint/", "L3+",
     "joint estimator module — deferred to the OI-199 comprehensive review (this module postdates the L1-L5 inventories)"),
    ("src/composing/analysis/key/", "L3+",
     "key/mode layer (L3) — deferred to the L3 audit (keyresolver shrinks R5; keymodesequence is the L3 survivor)"),
    ("src/composing/analysis/param/", "L3+",
     "param-override infrastructure — deferred (cross-cutting, not L1/L2)"),
    ("src/composing/analysis/progression/", "L3+",
     "progression recognizer (L5 input) — deferred to the L5 audit"),
    ("src/composing/analysis/region/", "L3+",
     "region orchestration (L3 seam); regionanalyzer.cpp EMBEDS the legacy greedy-expand segmenter retiring R6 — deferred to the L3 audit"),
    ("src/composing/analysis/section/", "L3+",
     "section / cadence / joint-key (L3-L5); cadencekeyanchor R3 diagnostic — deferred"),
    ("src/composing/analysis/types/", "L3+",
     "shared analysis types (cross-layer) — deferred; note: carries metric/spelling/tone type decls consumed by L1"),
    ("src/composing/analysis/vocabulary/", "L3+",
     "harmonic vocabulary (L4) — deferred to the L4 audit"),
    ("src/composing/analysis/voiceleading/", "L3+",
     "voice-leading analysis (L4/L5); voicelinearview is a derived view but serves L4+ selection — deferred (boundary note in report P3)"),
    ("src/composing/intonation/", "L3+",
     "tuning subsystem — outside the harmonic-analysis layer stack (separate concern), not L1/L2"),
    # module wiring / config / interfaces / top-level
    ("src/composing/composingmodule.h", "L3+", "module registration/wiring — not L1/L2 analysis"),
    ("src/composing/composingmodule.cpp", "L3+", "module registration/wiring — not L1/L2 analysis"),
    ("src/composing/composingconfiguration.h", "L3+", "module configuration — not L1/L2 analysis"),
    ("src/composing/composingconfiguration.cpp", "L3+", "module configuration — not L1/L2 analysis"),
    ("src/composing/analyzed_section.h", "L3+", "public output DTO — not L1/L2 analysis"),
    ("src/composing/icomposinganalysisconfiguration.h", "L3+", "config interface — not L1/L2 analysis"),
    ("src/composing/icomposingchordstaffconfiguration.h", "L3+", "config interface — not L1/L2 analysis"),
    ("src/composing/icomposingconfiguration.h", "L3+", "config interface — not L1/L2 analysis"),

    # tests + build + fixtures (out of L1/L2 SOURCE scope; L1/L2 test coverage noted in report P3)
    ("src/composing/tests/", "L3+", "test / fixture / test-data — out of L1/L2 source scope (L1/L2 regression tests noted in report P3)"),
    ("src/composing/CMakeLists.txt", "L3+", "build file — non-source"),
    ("src/composing/analysis/CMakeLists.txt", "L3+", "build file — non-source"),
    ("src/composing/intonation/CMakeLists.txt", "L3+", "build file — non-source"),
]

if AUDIT_LAYER == "l1l2":
    DEEP_TAGS = ("L1", "L2")
elif AUDIT_LAYER == "l3":
    DEEP_TAGS = ("L3", "L3-MIXED")
elif AUDIT_LAYER == "l4":
    DEEP_TAGS = ("L4-SCORER", "L4-DECODER", "L4-MIXED")
elif AUDIT_LAYER == "l5":
    # L5-DORMANT = the dormant-but-surviving resolver pipeline (deep, C++);
    # INSTRUMENT = the Python measurement chain (deep, Python);
    # INSTRUMENT-HARNESS = batch_analyze.cpp (deep, C++).
    # L5-RETIRES / DEFERRED / NON-INSTRUMENT / INSTRUMENT-MANIFEST / INSTRUMENT-TEST
    # get file-level rows only (see L5_REFINE + INSTRUMENT_RULES for the reasons).
    DEEP_TAGS = ("L5-DORMANT", "INSTRUMENT", "INSTRUMENT-HARNESS")
elif AUDIT_LAYER == "specaudit":
    DEEP_TAGS = ()   # no tag selects a file: main_specaudit extracts from every code file
else:  # oi199 — the OI-199 comprehensive review, four areas (see OI199_REFINE + OI199 scope)
    # (a) JOINT           = the joint estimator module source (deep, C++);
    # (c) CODEGEN         = the embedded-table generator (.py) + accessor surface (.h) (deep);
    # (b) RECORD-SEAM     = the record-arm consumers + section record adapter (deep, C++);
    # (d) INSTRUMENT-JOINT = tools/joint_estimator/*.py (deep, Python);
    # (d) INSTRUMENT-SEAMS = tools/notation_seams/*.py (deep, Python).
    # File-level (NOT deep): CODEGEN-GENERATED (the 180 KB generated .cpp — a generated
    # DATA population established by its drift guard, not by row disposition, per the
    # dispatch), CODEGEN-GUARD (the drift-guard test), JOINT-TEST (the joint module's own
    # tests — P4 characterization inputs, not deep source rows).
    DEEP_TAGS = ("JOINT", "CODEGEN", "RECORD-SEAM", "INSTRUMENT-JOINT", "INSTRUMENT-SEAMS")

# ── L3 (key/mode) tag refinement (applied over the base TAG_RULES iff --layer l3) ─
# The base map coarsely tags the key/mode files L3+ ("deferred to the L3 audit").
# THIS audit refines them. Verified at the code (instruction Task 1.1 — a mis-tag is
# a finding, not inherited): each file was read and its layer(s) confirmed at source.
# Tags:
#   L3        — whole file is Layer-3 key/mode inference.
#   L3-MIXED  — file mixes layers; its Layer-3 parts are in scope, the rest deferred
#               to the owning layer's audit (the split is recorded per row in Task 2).
#   L4        — a mis-tag correction: the file is Layer-4 (chord), NOT L3 (finding).
# Ordered; FIRST match wins; exact repo-relative paths (forward slash).
L3_REFINE = [
    # ---- Core L3: key/mode inference proper (whole file) ----
    ("src/composing/analysis/key/keymodesequence.h", "L3",
     "L3 key/mode SEQUENCE DECODER public surface (survivor, LIVE production region key path)"),
    ("src/composing/analysis/key/keymodesequence.cpp", "L3",
     "L3 key/mode sequence decoder impl (Viterbi + change cost + confidence over the lattice)"),
    ("src/composing/analysis/key/keymodeanalyzer.h", "L3",
     "L3 key/mode EMISSION scorer surface (analyzeKeyMode, 21-mode table helpers, KeyCandidateScore)"),
    ("src/composing/analysis/key/keymodeanalyzer.cpp", "L3",
     "L3 emission scorer impl (six scoring terms + pairwise disambiguation + family selection)"),
    ("src/composing/analysis/key/keyresolver.h", "L3",
     "L3 windowed resolver surface (resolveKeyAndModeRanked + shared resolveKeySignatureContext) — R5 shrink target"),
    ("src/composing/analysis/key/keyresolver.cpp", "L3",
     "L3 windowed resolver impl (dynamic lookahead, hysteresis, partial-signature correction) — serves S2 seed + P4 + diagnostic"),
    ("src/composing/analysis/key/keymodeformatting.cpp", "L3",
     "L3 key/mode label formatting (tonic-name tables + mode suffix)"),
    ("src/composing/analysis/key/modepriorpresets.h", "L3",
     "L3 mode-prior presets surface (5 named presets over 21 modes)"),
    ("src/composing/analysis/key/modepriorpresets.cpp", "L3",
     "L3 mode-prior preset table impl (duplicates KeyModeAnalyzerPreferences mode-prior defaults — sync-test-guarded)"),
    # ---- L3 key-evidence detectors (section/, key-agnostic + the joint key axis) ----
    ("src/composing/analysis/section/cadencekeyanchor.h", "L3",
     "L3 key-evidence: key-agnostic authentic-cadence anchor surface (R3 diagnostic; retire post-E5)"),
    ("src/composing/analysis/section/cadencekeyanchor.cpp", "L3",
     "L3 key-evidence impl: key-agnostic cadence detection + salience-weighted global tonic anchor"),
    ("src/composing/analysis/section/localmodulationdetector.h", "L3",
     "L3 key-evidence: key-agnostic local-modulation detector surface (4d-i diagnostic; not wired)"),
    ("src/composing/analysis/section/localmodulationdetector.cpp", "L3",
     "L3 key-evidence impl: establishment + cadence-confirmation local-key span commit"),
    ("src/composing/analysis/section/jointkeydecision.h", "L3",
     "L3 key-axis joint decision surface + the J-key-iii production wiring flag (gated OFF)"),
    ("src/composing/analysis/section/jointkeydecision.cpp", "L3",
     "L3 key-axis joint decision impl (home-pair backbone + soft re-rank Viterbi + scoped joint)"),
    # ---- Mixed: L3 parts in scope, the rest deferred (split recorded per row) ----
    ("src/composing/analysis/region/regionanalyzer.h", "L3-MIXED",
     "L3 seam surface (analyzeRegions + ReachBackOptions) mixed with L4 chord orchestration options"),
    ("src/composing/analysis/region/regionanalyzer.cpp", "L3-MIXED",
     "L3 seam (whole-score decode wiring / reach-back loop / localKeyForRegion / applyJointKeyWiring) + L4 chord orchestration + L2-legacy greedyExpand call — split recorded"),
    ("src/composing/analysis/region/harmonicrhythm.h", "L3-MIXED",
     "region DTO — carries L3 published key facts (keyModeResult/keyConfidence/keyAlternatives) alongside L4 chord fields — split recorded"),
    ("src/composing/analysis/section/sectionanalyzer.h", "L3-MIXED",
     "L3 key/mode stabilization surface mixed with L5 cadence/pivot labeling surface — split recorded"),
    ("src/composing/analysis/section/sectionanalyzer.cpp", "L3-MIXED",
     "L3 key/mode stabilization + gap-region key context + L5 cadence/pivot labeling — split recorded"),
    ("src/composing/analysis/section/sectioncadencedetection.cpp", "L3-MIXED",
     "L5 cadence/pivot labeling impl (reads L3 key confidence via the 0.8 gate) — L5-deferred, split recorded"),
    ("src/composing/analysis/types/analysistypes.h", "L3-MIXED",
     "cross-layer types leaf — holds L3 KeyModeAnalyzerPreferences/PitchContext/KeySigMode (in scope) + L4 ChordAnalyzerPreferences and other types (deferred to L4) — split recorded"),
    # ---- Mis-tag corrections found by this audit (Task 1.1) ----
    ("src/composing/analysis/decode/chordpathdecoder.h", "L4",
     "MIS-TAG (L1/L2 file table said 'L3 key-mode decoder scaffolding') — it is the beam-1 CHORD-path decoder (Stage 3.1), Layer 4; deferred to the L4 audit (pass-1 finding)"),
    ("src/composing/analysis/region/sparsechordrefinement.h", "L4",
     "L4 chord-quality refinement surface (consumes the L3 key as a prior) — deferred to the L4 audit"),
    ("src/composing/analysis/region/sparsechordrefinement.cpp", "L4",
     "L4 chord-quality refinement impl (diatonic-triad promotion from key context) — deferred to the L4 audit"),
]


def refine_l3(path, tag, reason):
    """In --layer l3 mode, override the base tag for the key/mode files. Returns the
    (possibly refined) (tag, reason); base tag unchanged for files L3_REFINE omits."""
    for matcher, l3tag, l3reason in L3_REFINE:
        if path == matcher:
            return l3tag, l3reason
    return tag, reason


# ── L4 (chord) tag refinement (applied over the base TAG_RULES iff --layer l4) ─
# The base map coarsely tags the chord/decode files L3+ / RETIRES. THIS audit refines
# them into the THREE populations the instruction names — each RE-VERIFIED at the code
# with call sites traced (a mis-tag is a finding, not inherited):
#   L4-SCORER  — (c) the LIVE surviving scorer core + its live in-scope satellites: the
#                vertical oracle analyzeChord the dormant decoder REUSES, its stable
#                contract header, the shared symbol formatter, the shared utility
#                header, the live beam-1 commit-chain, the live sparse-quality
#                refinement. Deep-audited. Any open survive/retire OR layer-boundary
#                question is FLAGGED in the reason (a pass-1 finding).
#   L4-DECODER — (b) the DORMANT-but-surviving per-slice ChordSliceDecoder (the
#                engagement's clean target; runs only under --decode-chords). Deep.
#   L4-MIXED   — a file whose L4-in-scope content sits beside other-layer content; the
#                split is recorded per row in Task 2. Deep.
#   L4-RETIRES — (a) code that RETIRES at the decoder engagement (roadmap R1: the legacy
#                competition tail + Gates A-L). File-level interpretation-check note
#                only; NO deep rows.
#   DEFERRED   — verified NOT Layer 4 (belongs to another layer's audit); NOT deep.
# Ordered; FIRST match wins; exact repo-relative paths (forward slash). Authority:
# ARCHITECTURE.md §"Layer 4"/§4.1/§7; docs/scoring_model.md §"File layout after refactor
# #1"/§11; roadmap retirement map R1/R9 (docs/implementation_roadmap.md:138-145); the
# chordslicedecoder.h header (decoder REUSES analyzeChord: chordslicedecoder.cpp:453).
L4_REFINE = [
    # ---- (c) LIVE surviving scorer core + live in-scope satellites (deep) ----
    ("src/composing/analysis/chord/chordanalyzer.cpp", "L4-SCORER",
     "MIS-TAG (inherited RETIRES) — the LIVE surviving vertical scoring ORACLE (analyzeChord @regionanalyzer.cpp:987, buildChordResult/detectExtensions, TemplateDef/templates/score matrices, factory) that the DORMANT decoder REUSES (chordslicedecoder.cpp:453); only the competition (function/) + Gates A-L retire (R1); R9 file-SPLITS this file, does not delete it (pass-1 finding)"),
    ("src/composing/analysis/chord/chordanalyzer.h", "L4-SCORER",
     "L4 scorer CONTRACT surface (stable integration boundary): kTemplateCount/kTemplateIntervals, ChordIdentity/ChordAnalysisResult/RawCandidate, IChordAnalyzer/RuleBasedChordAnalyzer/factory; also declares PostScoringGateContext/PromotionTarget consumed by the retiring gates (split recorded in Task 2)"),
    ("src/composing/analysis/chord/chordsymbolformatter.cpp", "L4-SCORER",
     "LIVE shared chord-symbol formatter (formatSymbol/formatRomanNumeral/formatNashvilleNumber) — production notation render (notationcomposingbridge.cpp:490..); survives the engagement. FLAG: formatRomanNumeral is L5-flavored output on an L4 TU (boundary note)"),
    ("src/composing/analysis/chord/analysisutils.h", "L4-SCORER",
     "LIVE cross-cutting chord helper header (normalizePc/diatonicMaskFromFifths/collectionMask/ionianTonicPcFromFifths) reused by the surviving oracle+formatter; survives. FLAG: cross-cutting (also serves L3/L5)"),
    ("src/composing/analysis/decode/chordpathdecoder.h", "L4-SCORER",
     "LIVE beam-1 chord-path commit-chain re-expression (Stage 3.1, byte-identical; replaces advanceTemporalContext on the production region path). FLAG: retire-vs-survive at engagement is OPEN (Stage-3.2 wider-beam scaffolding vs legacy plumbing) — pass-1"),
    ("src/composing/analysis/region/sparsechordrefinement.h", "L4-SCORER",
     "LIVE L4 diatonic chord-QUALITY refinement surface on the region path (regionanalyzer.cpp:1003/1005; consumes the L3 key as a prior). FLAG: L4/L5 BOUNDARY — overwrites identity.quality (L4) from resolved-key (L5-flavored) post-commit; layer home OPEN, declare to Cowork (pass-1)"),
    ("src/composing/analysis/region/sparsechordrefinement.cpp", "L4-SCORER",
     "LIVE L4 diatonic chord-QUALITY refinement impl (refineSparseChordQualityFromKeyContext/applyTonicPriorToSparseChord/forceChordTrackQualityFromKeyContext). FLAG: L4/L5 boundary (see .h) — layer home OPEN"),
    # ---- (b) DORMANT-but-surviving decoder — the engagement's clean target (deep) ----
    ("src/composing/analysis/chord/chordslicedecoder.h", "L4-DECODER",
     "DORMANT per-slice chord-symbol decoder surface (ChordSliceDecoder + preferences/DTOs) — the Layer-4 rebuild target; runs analyzeChord over each L2 slice; NOT wired (batch_analyze --decode-chords diagnostic only)"),
    ("src/composing/analysis/chord/chordslicedecoder.cpp", "L4-DECODER",
     "DORMANT per-slice chord-symbol decoder impl (decideSlice/classifyMembership/applyCommitDecision/spellingPinnedRoot/computeConfidence/nameOpenQuestion + decode/redecodeRange/decodeSelection)"),
    # ---- L4-MIXED — L4-in-scope content beside other-layer types (deep, split recorded) ----
    ("src/composing/analysis/types/analysistypes.h", "L4-MIXED",
     "cross-layer types leaf — the L4 chord types are IN SCOPE (ChordAnalyzerPreferences, ChordAnalysisTone, ChordTemporalContext, DecodeQualityLevel, ChordQuality) beside L3/L5 types (KeyModeAnalyzerPreferences/PitchContext/KeySigMode) covered by the L3 audit; only the L4-type rows are dispositioned here — split recorded per row in Task 2"),
    # ---- (a) RETIRES at engagement — file-level interpretation-check note only (NO deep rows) ----
    ("src/composing/analysis/chord/postscoringgates.cpp", "L4-RETIRES",
     "RETIRES — literally roadmap R1 (Gates A-L / applyPostScoringGates; LIVE now @regionanalyzer.cpp:1000). #12 interpretation-check on deletion: Gate J (viio->V7), Gate L (Major-over-aug), Gate I (first-inv-Major-over-Minor), the enharmonic Maj-add6<->m7 flip/FM2, and the bias correction are the ONLY site of several key-function chord RESELECTIONS — L5 must consciously re-home or reject EACH before deletion"),
    ("src/composing/analysis/chord/chordpostpasses.cpp", "L4-RETIRES",
     "RETIRES — legacy competition late-promotion tail (applyIter8691Pedal: Iter-86 bass-b7 + Iter-91 bass-as-root promotions + two-pass pedal-point; LIVE now @regionanalyzer.cpp:999 but NOT reused by the dormant decoder). #12 interpretation-check on deletion: the pedal-point detection + bass-root late promotions are legacy-winner corrections the decoder must be confirmed to cover/reject before deletion"),
    # ---- DEFERRED — verified NOT Layer 4 (belongs to another layer's audit; NOT deep) ----
    ("src/composing/analysis/chord/chordvoicing.cpp", "DEFERRED",
     "MIS-IMPLIED-L4 — chord-tone/voicing utility (chordTonePitchClasses/closePositionVoicing) serving notation IMPLODE + display stabilization (arrangement concern, ARCHITECTURE §voicing), NOT chord decoding; no decode/competition caller — deferred to the arrangement/notation concern (pass-1 finding)"),
    ("src/composing/analysis/chord/chorddiagnose.cpp", "DEFERRED",
     "DIAGNOSTIC satellite (diagnoseChord replays analyzeChord+applyIter8691Pedal+applyPostScoringGates) reached only via batch_analyze --diagnose-measures; NOT production, NOT the decoder. FLAG: coupled to R1 (rewrites/retires WITH Gates A-L) — deferred to the instruments audit (pass-1)"),
    ("src/composing/analysis/vocabulary/harmonicvocabulary.h", "DEFERRED",
     "NOT L4 (inherited '(L4)' imprecise) — ARCHITECTURE §7 Harmonic Vocabulary, a queried reference catalog consumed by the L5 progression/function machinery (progressionrecognizer/functionresolver); DORMANT (no production consumer) — deferred to the L5-consumer/progression-schema audit (pass-1 finding)"),
    ("src/composing/analysis/vocabulary/harmonicvocabulary.cpp", "DEFERRED",
     "NOT L4 (see .h) — ARCHITECTURE §7 Harmonic Vocabulary impl; DORMANT L5-consumer catalog — deferred"),
    ("src/composing/analysis/voiceleading/textureclassifier.h", "DEFERRED",
     "NOT L4 (inherited '(L4/L5)' imprecise) — voice-leading AXIS 2 (orthogonal to the harmonic spine), VL-C texture classifier; DORMANT (no production consumer) — deferred to the voice-leading-axis audit"),
    ("src/composing/analysis/voiceleading/textureclassifier.cpp", "DEFERRED",
     "NOT L4 — voice-leading axis-2 VL-C impl; DORMANT — deferred to the voice-leading-axis audit"),
    ("src/composing/analysis/voiceleading/textureclassifierreference.h", "DEFERRED",
     "NOT L4 — voice-leading axis-2 generated reference set (VL-C centroids); deferred to the voice-leading-axis audit"),
    ("src/composing/analysis/voiceleading/voicelinearview.h", "DEFERRED",
     "NOT L4 — voice-leading axis-2 VL-A per-voice linear FACT view over the L1 note model; deferred to the voice-leading-axis audit"),
    ("src/composing/analysis/voiceleading/voicelinearview.cpp", "DEFERRED",
     "NOT L4 — voice-leading axis-2 VL-A impl; deferred to the voice-leading-axis audit"),
    ("src/composing/analysis/voiceleading/voiceleadingprofiles.h", "DEFERRED",
     "NOT L4 — voice-leading axis-2 VL-B motion/interval profiles; DORMANT — deferred to the voice-leading-axis audit"),
    ("src/composing/analysis/voiceleading/voiceleadingprofiles.cpp", "DEFERRED",
     "NOT L4 — voice-leading axis-2 VL-B impl; DORMANT — deferred to the voice-leading-axis audit"),
]


def refine_l4(path, tag, reason):
    """In --layer l4 mode, override the base tag for the chord/decode files into the
    three populations (a/b/c) + L4-MIXED + DEFERRED. Returns the (possibly refined)
    (tag, reason); base tag unchanged for files L4_REFINE omits."""
    for matcher, l4tag, l4reason in L4_REFINE:
        if path == matcher:
            return l4tag, l4reason
    return tag, reason


# ── L5 (function) tag refinement (applied over the base TAG_RULES iff --layer l5) ─
# The base map coarsely tags the function/, progression/, section/ files L3+ ("deferred
# to the L5 audit"). THIS audit refines them into the instruction's three populations —
# each RE-VERIFIED at the code with call sites traced (a mis-tag is a finding, not
# inherited):
#   L5-DORMANT — (b) the DORMANT-but-surviving resolver pipeline (Phase-5c, built +
#                unit-tested, NOT wired to production: no non-test .cpp/.h includes it;
#                its only non-test reference is the batch_analyze --decode diagnostic).
#                The engagement's clean target. Deep-audited.
#   L5-RETIRES — (a) LIVE-now-and-retiring function machinery on the roadmap retirement
#                map. File-level interpretation-check note only (NO deep rows), per the
#                L4-RETIRES precedent.
#   L5-MIXED   — a file whose L5-in-scope content sits beside another layer's (already
#                audited) content; the L5 part is a RETIRES note, the rest is elsewhere.
#                File-level note only.
#   DEFERRED   — verified NOT in L5's deep scope: already deep-audited by the L3 audit
#                (do not duplicate, #6), or belongs to the L6 audit.
# Ordered; FIRST match wins; exact repo-relative paths (forward slash). Authority:
# cowork_layer5_function_design.md (SIGNED) §1/§13; ARCHITECTURE.md §"Layer 5"/§"Layer 6";
# roadmap retirement map R1/R2/R7 (docs/implementation_roadmap.md:138-145); the file
# headers themselves (harmonicfunctionlayer.h:25 "Competition pipeline"); call-site trace
# (detectCadences reached from src/notation/internal/notationcomposingbridge.cpp — LIVE).
L5_REFINE = [
    # ---- (a) RETIRES — legacy competition pipeline mis-named "function" (R1/R7) ----
    ("src/composing/analysis/function/harmonicfunctionlayer.h", "L5-RETIRES",
     "MIS-TAG (inherited 'function layer (L5)') — this is the LEGACY L4 CHORD-COMPETITION pipeline "
     "(harmonicfunctionlayer.h:25 'Competition pipeline — the SINGLE owner of winner selection'; "
     "applyHarmonicFunction runs the per-bass competition + winner selection, LIVE via chordanalyzer/"
     "regionanalyzer), NOT the Layer-5 function machinery; its functional labeling is 'E4 (planned)'. "
     "Retires R1 (legacy competition) + R7 (rename). #12-check on deletion: it is the SOLE owner of "
     "winner selection + progression-signal application (pass-1 finding)"),
    ("src/composing/analysis/function/harmonicfunctionlayer.cpp", "L5-RETIRES",
     "MIS-TAG (see .h) — legacy L4 competition pipeline impl (applyHarmonicFunction winner selection); "
     "retires R1/R7; #12-check the winner-selection + progression-signal ownership on deletion"),
    ("src/composing/analysis/section/sectioncadencedetection.cpp", "L5-RETIRES",
     "LIVE-and-retiring — the legacy KEY-DEPENDENT (circular) cadence + pivot detection "
     "(detectCadences/detectPivotChords), reached from the notation bridge (notationcomposingbridge.cpp) "
     "= production; roadmap R2 (legacy circular cadence detector) + the L6 rebuild target. The dormant "
     "key-agnostic replacement is function/functioncadence. #12-check on deletion: the cadence-type + "
     "pivot interpretations L5/L6 must consciously re-home (pass-1)"),
    # ---- (a) MIXED — L3-audited file whose L5 cadence/pivot part is LIVE-and-retiring ----
    ("src/composing/analysis/section/sectionanalyzer.h", "L5-MIXED",
     "L3-audited (L3-MIXED) — its L5 content (detectCadences/detectPivotChords surface, LIVE via the "
     "notation bridge) is the R2 legacy circular detector; file-level RETIRES note only, deep rows NOT "
     "re-generated (the L3 audit already inventoried this file — #6 no-duplication)"),
    ("src/composing/analysis/section/sectionanalyzer.cpp", "L5-MIXED",
     "L3-audited (L3-MIXED) — its L5 cadence/pivot labeling (LIVE, R2-retiring) noted at file level; "
     "deep rows NOT re-generated (#6; the L3 inventory holds this file's rows)"),
    # ---- (b) DORMANT-but-surviving resolver pipeline — the engagement target (deep) ----
    ("src/composing/analysis/function/forwardoverride.h", "L5-DORMANT",
     "DORMANT §8/§9-D7 confidence-weighted forward-override mechanism surface (the ONE reusable "
     "override the resolver + modulation recompute reuse); not wired"),
    ("src/composing/analysis/function/forwardoverride.cpp", "L5-DORMANT",
     "DORMANT forward-override impl (localized/forward/convergence-bounded recompute; one-pass closure)"),
    ("src/composing/analysis/function/functioncadence.h", "L5-DORMANT",
     "DORMANT §5.2 key-agnostic event-pair cadence DETECTOR surface (replaces the retiring "
     "sectioncadencedetection); not wired"),
    ("src/composing/analysis/function/functioncadence.cpp", "L5-DORMANT",
     "DORMANT §5.2 cadence detector impl (cadential-6/4 collapse, family gate, phrase gate, tonic-vote)"),
    ("src/composing/analysis/function/functionmodulation.h", "L5-DORMANT",
     "DORMANT §5.3/§5.4 tonicization-vs-modulation + cadence-confirmed modulation recompute surface "
     "(reuses the L3-audited localmodulationdetector substrate); not wired"),
    ("src/composing/analysis/function/functionmodulation.cpp", "L5-DORMANT",
     "DORMANT §5.3/§5.4 impl (persistence hysteresis over committed spans; §8 case-4 channel #1)"),
    ("src/composing/analysis/function/functionoutput.h", "L5-DORMANT",
     "DORMANT §7 output-assembly surface (Roman numeral + cadence + local-key markers + open marks); not wired"),
    ("src/composing/analysis/function/functionoutput.cpp", "L5-DORMANT",
     "DORMANT §7 output-assembly impl (additive over the L4 result; verbatim carried-identity emit)"),
    ("src/composing/analysis/function/functionprogression.h", "L5-DORMANT",
     "DORMANT §5.0 progression MODEL surface — the GRAMMAR owner isLicensedProgression (D5); not wired"),
    ("src/composing/analysis/function/functionprogression.cpp", "L5-DORMANT",
     "DORMANT §5.0 progression impl (licensed-motion test; §15-12 grammar-completion is spec-ahead-of-code)"),
    ("src/composing/analysis/function/functionrelationallabel.h", "L5-DORMANT",
     "DORMANT §5.6 relational labels (aug6/Neapolitan/applied/mixture precedence) + unified tonicization "
     "emitter surface; not wired"),
    ("src/composing/analysis/function/functionrelationallabel.cpp", "L5-DORMANT",
     "DORMANT §5.6 relational-label impl (chromaticism trigger + false-positive guard; V/iv over-trigger is inference-deferred)"),
    ("src/composing/analysis/function/functionresolver.h", "L5-DORMANT",
     "DORMANT §5.5 RESOLVER surface (select-among-carried-readings by ambiguity kind) + §5.5/§10 "
     "fine-grain override (§8 channel #2); not wired"),
    ("src/composing/analysis/function/functionresolver.cpp", "L5-DORMANT",
     "DORMANT §5.5 resolver impl (six ambiguity kinds; verbatim carried-identity selection; soft bass prior)"),
    ("src/composing/analysis/function/functionromannumeral.h", "L5-DORMANT",
     "DORMANT §5.1 base Roman-numeral derivation surface (degree/quality/inversion/chromatic alteration); not wired"),
    ("src/composing/analysis/function/functionromannumeral.cpp", "L5-DORMANT",
     "DORMANT §5.1 base Roman-numeral derivation impl (deterministic reading from key + committed chord)"),
    ("src/composing/analysis/function/tonicizationlabeler.h", "L5-DORMANT",
     "DORMANT applied-chord labeler (§13 the dormant tonicizationlabeler; Stage-6-tonic-i narrow slice; "
     "the reused labeler §5.6 references); not wired"),
    ("src/composing/analysis/function/tonicizationlabeler.cpp", "L5-DORMANT",
     "DORMANT applied-chord labeler impl (secondary-dominant / applied-leading-tone recognition)"),
    ("src/composing/analysis/progression/progressionrecognizer.h", "L5-DORMANT",
     "DORMANT L5-consumer progression-schema recognizer surface (reads the Harmonic Vocabulary catalog; "
     "one-way consistency test with the D5 grammar); batch_analyze --diagnostic only, no production consumer"),
    ("src/composing/analysis/progression/progressionrecognizer.cpp", "L5-DORMANT",
     "DORMANT progression-schema recognizer impl (multi-chord pattern/substitution recognition over the committed progression)"),
    # ---- DEFERRED — already deep-audited elsewhere, or another layer's audit (NOT deep here) ----
    ("src/composing/analysis/section/localmodulationdetector.h", "DEFERRED",
     "ALREADY L3-AUDITED (L3 file table: 'L3 key-evidence: local-modulation detector') — it is ALSO the "
     "dormant modulation-span substrate the L5 functionmodulation reuses (§13); the L5 SEAM (what "
     "functionmodulation reads from it) is audited via functionmodulation's rows, the file internals NOT "
     "re-audited here (#6 no-duplication)"),
    ("src/composing/analysis/section/localmodulationdetector.cpp", "DEFERRED",
     "ALREADY L3-AUDITED — L5-reused substrate; seam checked via functionmodulation (#6)"),
    ("src/composing/analysis/grouping/groupinglayer.h", "DEFERRED",
     "Layer 6 (grouping) — the design-only rebuild of the live cadence/pivot/KeyArea machinery; deferred to the L6 audit"),
    ("src/composing/analysis/grouping/groupinglayer.cpp", "DEFERRED",
     "Layer 6 (grouping) — deferred to the L6 audit"),
]


def refine_l5_source(path, tag, reason):
    """In --layer l5 mode, override the base tag for the src/composing function/,
    progression/, section/, grouping/ files. Returns the (possibly refined)
    (tag, reason); base tag unchanged for files L5_REFINE omits."""
    for matcher, l5tag, l5reason in L5_REFINE:
        if path == matcher:
            return l5tag, l5reason
    return tag, reason


# ── The INSTRUMENTS enumeration (l5 only; over the tools/ scope) ──────────────
# The measurement chain the project's regression stops, corpus generation, ground-truth
# parsing, and fitting depend on (guiding principle 19: what does each instrument measure,
# what validates it, what would silently break it). The INSTRUMENT set is the IMPORT
# CLOSURE of the named entry points (verified: `grep '^import' + import-chase`), plus
# batch_analyze (the shared harness) and param_manifest.json (the fit manifest). Every
# other tracked file in the INSTRUMENT_SCOPE_GLOBS domain is tagged NON-INSTRUMENT (a
# one-off diagnostic / injection helper / registry / config) with a reason, so the domain
# is TOTAL (P1) and the instrument boundary is auditable. Ordered; FIRST match wins.
INSTRUMENT_RULES = [
    # ---- the deep-audited measurement chain (Python) ----
    ("tools/compare_analyses.py", "INSTRUMENT",
     "base COMPARISON module — three-level batch_analyze-vs-music21 region compare; imported by ~all "
     "the stops. Reads .ours.json + .music21.json; writes nothing (library)"),
    ("tools/dcml_parser.py", "INSTRUMENT",
     "the GROUND-TRUTH PARSER — DCML TSV + RomanText → WiR roots (the corrected-parser, 2026-06-13). "
     "Reads .harmonies.tsv / DCML; writes nothing (library)"),
    ("tools/compare_rn.py", "INSTRUMENT",
     "the robust-unit ROMAN-NUMERAL grid compare (grid_score_regions; a8 self-validates variant-(b) "
     "decomposition byte-identical to this). Reads .ours.json + DCML GT"),
    ("tools/characterise_bir_false.py", "INSTRUMENT",
     "the BATCH-STOP diagnostic + validate_corpus_dir (the corpus-integrity guard the a8 instrument "
     "imports). Reads a per-preset corpus dir + its manifest; writes stdout characterization"),
    ("tools/a8_rebaseline_measure.py", "INSTRUMENT",
     "the ROBUST-STOP measurement instrument (variant-(b) root-fail enumerations; self-validates "
     "grid==oracle per piece). Reads the corpus; writes tools/robust_stop/<preset>/* + summary/manifest"),
    ("tools/robust_stop_diff.py", "INSTRUMENT",
     "the ROBUST-STOP GATE (exit 0 iff every preset's class-(b) duration non-increases vs the committed "
     "reference). Reads a candidate a8 dir + tools/robust_stop/ reference; writes the explained diff"),
    ("tools/run_bach_preset.py", "INSTRUMENT",
     "the CORPUS GENERATOR/VALIDATOR — clean-slates + regenerates a per-preset dir, stamps "
     "corpus_manifest.json, exits nonzero unless complete. Runs batch_analyze; writes .ours.json + manifest"),
    ("tools/analyze_inversion_errors.py", "INSTRUMENT",
     "the SECONDARY bassIsRoot metric (three-way music21_dcml_agree split). Reads a validated per-preset dir"),
    ("tools/music21_batch.py", "INSTRUMENT",
     "the music21 GROUND-TRUTH GENERATOR — exports the corpus to MusicXML + .music21.json (v9.9.1 pin). "
     "Reads music21 corpus; writes tools/corpus/*.xml + *.music21.json"),
    ("tools/oracle_root_metric.py", "INSTRUMENT",
     "the STANDING per-event tiered ORACLE-ROOT metric (reuses compare_analyses + dcml_parser + "
     "validate_corpus_dir). Reads a validated per-preset dir + DCML GT"),
    ("tools/calibration_fit.py", "INSTRUMENT",
     "the FITTING instrument — Stage-5 Class-M→Class-P reliability maps (isotonic/logistic). Reads the "
     "corpus + c1 substrate; writes tools/calibration_maps/*.json"),
    ("tools/c1_reliability.py", "INSTRUMENT",
     "the C1 reliability instrumentation primitives (cell-join + squash + PRESETS) reused by the fitter"),
    ("tools/stage5_fit_driver.py", "INSTRUMENT",
     "the Stage-5 FITTER HARNESS (fitter design §4.3/§7). Reads DCML GT; drives the calibration fit"),
    # ---- the shared harness (C++) ----
    ("tools/batch_analyze.cpp", "INSTRUMENT-HARNESS",
     "the SHARED HARNESS — the standalone score→analysis driver every corpus run + diagnostic path uses "
     "(--decode-chords, --section-level, --diagnose-measures, --dump-regions). Reads a score; writes .ours.json"),
    # ---- the fit manifest (JSON; file-level, establishment-checked in Task 2) ----
    ("tools/param_manifest.json", "INSTRUMENT-MANIFEST",
     "the FIT MANIFEST — the param provenance ledger the constants ESTABLISHED/UNFIT/DEAD check reads "
     "(CLAUDE.md). File-level row; its coverage of L5 + scorer constants is a Task-2 establishment check"),
]

# NON-INSTRUMENT sub-classification (reasons for the file-table; first prefix match wins).
# Applied to any INSTRUMENT_SCOPE_GLOBS file NOT matched by INSTRUMENT_RULES, so the tools/
# domain is totally tagged. These get file-level rows only.
NONINSTRUMENT_PREFIX_REASONS = [
    ("tools/tests/", "INSTRUMENT-TEST",
     "regression test for a measurement instrument (dcml_parser / metric primitives / oracle_root_metric "
     "/ snapshot sources) — the establishment cross-check; file-level"),
    ("tools/diag_", "NON-INSTRUMENT", "one-off diagnostic script (per-iteration/gate triage) — not the standing measurement chain"),
    ("tools/iter", "NON-INSTRUMENT", "one-off per-iteration diagnostic script — not the standing measurement chain"),
    ("tools/analyze_", "NON-INSTRUMENT", "one-off analysis/triage script — not the standing measurement chain"),
    ("tools/check_", "NON-INSTRUMENT", "one-off score/tick check script — not the standing measurement chain"),
    ("tools/diff_", "NON-INSTRUMENT", "one-off classification-diff script — not the standing measurement chain"),
    ("tools/compare_", "NON-INSTRUMENT", "corpus/oracle comparison helper — not in the core regression-stop import closure (own audit if promoted)"),
    ("tools/cc_", "NON-INSTRUMENT", "a specific measurement-run driver (baseline / sweep / full-spine / step-M) — a run, not the standing chain"),
    ("tools/decode_", "NON-INSTRUMENT", "dormant-decoder corpus run driver — a run, not the standing chain"),
    ("tools/run_", "NON-INSTRUMENT", "per-corpus validation runner (composer-specific) — wraps the chain; not itself the stop"),
    ("tools/inject_", "NON-INSTRUMENT", "ground-truth-injection helper (writes RN into scores for QA) — not a measurement instrument"),
    ("tools/pdmx_", "NON-INSTRUMENT", "PDMX dataset candidate/spot-check helper — corpus acquisition, not measurement"),
    ("tools/", "NON-INSTRUMENT", "tools/ script/registry/config NOT in the measurement-chain import closure — file-level, out of instrument deep scope"),
]


def resolve_instrument_tag(path):
    for matcher, tag, reason in INSTRUMENT_RULES:
        if path == matcher:
            return tag, reason
    for prefix, tag, reason in NONINSTRUMENT_PREFIX_REASONS:
        if path.startswith(prefix):
            return tag, reason
    return "NON-INSTRUMENT", "tools/ file — out of instrument deep scope (file-level)"


# ── OI-199 comprehensive-review scope (applied over the base TAG_RULES iff --layer oi199) ─
# The user-directed comprehensive review of everything the L1-L5 certifications predate: the
# joint estimator module (production on both surfaces, NOT retiring), the notation record path
# and seams, the codegen machinery, and the new instruments. FOUR areas (dispatch
# cc_instruction_oi199_pass1.md):
#   (a) JOINT              — src/composing/analysis/joint/ source (deep, C++). The engagement's
#                            production inference module; first claim on the deep dispositions.
#   (a) JOINT-TEST         — the joint module's own tests (file-level; P4 characterization input).
#   (c) CODEGEN            — the embedded-table GENERATOR (gen_embedded_tables.py) + the accessor
#                            surface (jointembeddedartifacts.h) (deep).
#   (c) CODEGEN-GENERATED  — jointembeddedartifacts.cpp: a GENERATED DATA population (180 KB of
#                            verbatim-embedded JSON bytes on a few long lines), established by its
#                            drift guard, NOT dispositioned row-by-row (file-level, per dispatch).
#   (c) CODEGEN-GUARD      — the drift-guard test (joint_embedded_tests.cpp) (file-level).
#   (b) RECORD-SEAM        — the record-arm consumers (notation bridges + accessibility) + the
#                            section record adapter (deep, C++). NOTE: these files are largely
#                            LEGACY-ARM / SHARED; only the record-arm rows are in the OI-199 scope.
#                            The per-row record-arm / legacy-arm / shared split is a DEEP-PASS task
#                            (its own partition); this inventory counts the FILE rows and the
#                            record-arm entry sites, and flags the arm split as owed.
#   (d) INSTRUMENT-JOINT   — tools/joint_estimator/*.py (deep, Python ast).
#   (d) INSTRUMENT-SEAMS   — tools/notation_seams/*.py (deep, Python ast).
# Ordered; FIRST match wins; exact repo-relative paths (forward slash). The generated .cpp, the
# accessor .h, the section adapter, and the joint tests are named explicitly; every OTHER file in
# src/composing/analysis/joint/ falls to the prefix catch (deep JOINT).
OI199_REFINE = [
    # ---- (c) codegen: the generated data population + accessor surface + drift guard ----
    ("src/composing/analysis/joint/jointembeddedartifacts.cpp", "CODEGEN-GENERATED",
     "GENERATED DATA population — 180 KB of verbatim-embedded JSON bytes (gen_embedded_tables.py, "
     "Decision D1); established by byte-equality vs the committed artifacts (the joint_embedded_tests "
     "drift guard), NOT by row disposition — file-level (dispatch area c)"),
    ("src/composing/analysis/joint/jointembeddedartifacts.h", "CODEGEN",
     "codegen ACCESSOR surface (EmbeddedBlob / bytes() / sha256 declarations) over the generated .cpp "
     "— deep (dispatch area c)"),
    # ---- (b) the section record adapter (joint record -> section output) ----
    ("src/composing/analysis/section/sectionrecordadapter.h", "RECORD-SEAM",
     "the SECTION RECORD ADAPTER surface — bridges the joint notation record to the section output "
     "(analyzeSectionFromRecord); deep (dispatch area b)"),
    ("src/composing/analysis/section/sectionrecordadapter.cpp", "RECORD-SEAM",
     "the section record adapter impl (record -> AnalyzedSection: key areas via groupKeyAreas, "
     "cadence/pivot via detectCadences/detectPivotChords over the stored exposure); deep (area b)"),
    # ---- (a) the joint module's own tests (file-level; P4 route A) ----
    ("src/composing/tests/joint_embedded_tests.cpp", "CODEGEN-GUARD",
     "the CODEGEN DRIFT GUARD — asserts the generated jointembeddedartifacts bytes equal the committed "
     "artifacts (LF-normalized, OI-195); file-level (dispatch area c)"),
    ("src/composing/tests/joint_adapter_tests.cpp", "JOINT-TEST", "joint module test — P4 characterization input (file-level)"),
    ("src/composing/tests/joint_decoder_tests.cpp", "JOINT-TEST", "joint module test — P4 characterization input (file-level)"),
    ("src/composing/tests/joint_modal_tests.cpp", "JOINT-TEST", "joint module test — P4 characterization input (file-level)"),
    ("src/composing/tests/joint_primitives_tests.cpp", "JOINT-TEST", "joint module test — P4 characterization input (file-level)"),
    ("src/composing/tests/joint_producer_tests.cpp", "JOINT-TEST", "joint module test — P4 characterization input (file-level)"),
    ("src/composing/tests/joint_record_tests.cpp", "JOINT-TEST", "joint module test — P4 characterization input (file-level)"),
    ("src/composing/tests/joint_slice_tests.cpp", "JOINT-TEST", "joint module test — P4 characterization input (file-level)"),
    ("src/composing/tests/joint_spelling_tests.cpp", "JOINT-TEST", "joint module test — P4 characterization input (file-level)"),
    ("src/composing/tests/joint_tables_tests.cpp", "JOINT-TEST", "joint module test — P4 characterization input (file-level)"),
    ("src/composing/tests/jointkeydecision_tests.cpp", "JOINT-TEST", "joint (key-decision) test — P4 characterization input (file-level)"),
]

# The curated src/notation record-arm scope (dispatch area b). The notation module is large; only
# the record-path consumers the dispatch names are in scope. Each is a SECOND scope root (not in
# the base src/composing list_tracked); tagged RECORD-SEAM.
OI199_NOTATION_FILES = [
    "src/notation/internal/notationcomposingbridge.cpp",
    "src/notation/internal/notationcomposingbridge.h",
    "src/notation/internal/notationcomposingbridgehelpers.cpp",
    "src/notation/internal/notationcomposingbridgehelpers.h",
    "src/notation/internal/notationimplodebridge.cpp",
    "src/notation/internal/notationimplodebridge.h",
    "src/notation/internal/notationtuningbridge.cpp",
    "src/notation/internal/notationtuningbridge.h",
    "src/notation/internal/notationaccessibility.cpp",
    "src/notation/internal/notationaccessibility.h",
]

# The new-instrument scope roots (dispatch area d): every tracked .py under these two dirs.
OI199_INSTRUMENT_DIRS = (
    ("tools/joint_estimator/", "INSTRUMENT-JOINT",
     "joint-estimator instrument (fitting / parity / probe / codegen-source generator) — deep (area d)"),
    ("tools/notation_seams/", "INSTRUMENT-SEAMS",
     "notation-seams instrument (call-path facts / dual-arm classify / cost profile / golden reconcile) — deep (area d)"),
)


def refine_oi199(path, tag, reason):
    """In --layer oi199 mode, override the base tag for the src/composing review files. The
    explicit OI199_REFINE list wins; every other src/composing/analysis/joint/ file is deep JOINT."""
    for matcher, t, r in OI199_REFINE:
        if path == matcher:
            return t, r
    if path.startswith("src/composing/analysis/joint/"):
        return "JOINT", "joint estimator module source (OI-199 area a) — deep"
    return tag, reason


def list_oi199_extra_scope():
    """The OI-199 scope roots BEYOND src/composing (which base list_tracked already covers):
    the curated src/notation record-arm files + every tracked .py under the two instrument dirs.
    Returns a list of (path, tag, reason). Mechanical + total over those roots (P1)."""
    rows = []
    for p in OI199_NOTATION_FILES:
        rows.append((p, "RECORD-SEAM",
                     "record-arm consumer / shared bridge (OI-199 area b) — largely LEGACY-ARM/SHARED, "
                     "only the record-arm rows are in scope; per-row arm split is a deep-pass task"))
    for l in sh(["git", "ls-files", "tools/joint_estimator/", "tools/notation_seams/"]).splitlines():
        p = l.replace("\\", "/").strip()
        if not p.endswith(".py"):
            continue
        # The embedded-table SOURCE generator is the area-(c) codegen machinery (it produces the
        # compiled-in jointembeddedartifacts.cpp), NOT an area-(d) fitting/parity instrument — it
        # lives in tools/joint_estimator/ only because that is where the fitted artifacts sit.
        if p == "tools/joint_estimator/gen_embedded_tables.py":
            rows.append((p, "CODEGEN",
                         "the EMBEDDED-TABLE SOURCE GENERATOR (Decision D1) — turns the committed fitted "
                         "artifacts into the compiled-in jointembeddedartifacts.{h,cpp}; deep (area c)"))
            continue
        for prefix, tag, reason in OI199_INSTRUMENT_DIRS:
            if p.startswith(prefix):
                rows.append((p, tag, reason))
                break
    return rows

# control keywords that precede '(' but are NOT function names
CTRL_KW = {"if", "for", "while", "switch", "catch", "return", "sizeof", "and", "or",
           "not", "do", "else", "case", "constexpr", "static_assert", "decltype",
           "alignof", "noexcept", "throw"}
QUAL_KW = ("const", "noexcept", "override", "final", "mutable", "volatile", "&", "&&")


def sh(args):
    return subprocess.check_output(args, cwd=REPO_ROOT, text=True).strip()


def list_tracked():
    out = sh(["git", "ls-files", SCOPE_DIR])
    return [l.replace("\\", "/") for l in out.splitlines() if l.strip()]


def list_instrument_scope():
    """The tools/ instruments enumeration domain (l5 only): TOP-LEVEL tracked
    tools/*.{py,cpp,json} + tools/tests/*.py. Mechanical + total over that domain (P1).
    Depth is filtered in Python because a git pathspec `*` spans `/`."""
    out = sh(["git", "ls-files", "tools/"])
    files = []
    for l in out.splitlines():
        p = l.replace("\\", "/").strip()
        if not p:
            continue
        rest = p[len("tools/"):]
        ext = os.path.splitext(p)[1]
        top_level = ("/" not in rest) and ext in INSTRUMENT_SCOPE_EXTS
        tests_py = rest.startswith("tests/") and rest.count("/") == 1 and ext == ".py"
        if top_level or tests_py:
            files.append(p)
    return sorted(set(files))


def resolve_tag(path):
    for matcher, tag, reason in TAG_RULES:
        if matcher.endswith("/"):
            if path.startswith(matcher):
                return tag, reason
        elif path == matcher:
            return tag, reason
    return None, None


# ── C++ blanking: kill comments / string bodies / preprocessor, keep line count ──
def blank_code(text):
    """Return text with // and /* */ comments, string/char literal BODIES, and
    preprocessor lines replaced by spaces. Newlines preserved (line numbers intact)."""
    out = []
    i, n = 0, len(text)
    state = "code"   # code | line_comment | block_comment | string | char
    while i < n:
        c = text[i]
        nxt = text[i + 1] if i + 1 < n else ""
        if state == "code":
            if c == "/" and nxt == "/":
                state = "line_comment"; out.append("  "); i += 2; continue
            if c == "/" and nxt == "*":
                state = "block_comment"; out.append("  "); i += 2; continue
            if c == '"':
                state = "string"; out.append('"'); i += 1; continue
            if c == "'":
                state = "char"; out.append("'"); i += 1; continue
            out.append(c); i += 1; continue
        if state == "line_comment":
            if c == "\n":
                state = "code"; out.append("\n")
            else:
                out.append(" ")
            i += 1; continue
        if state == "block_comment":
            if c == "*" and nxt == "/":
                state = "code"; out.append("  "); i += 2; continue
            out.append("\n" if c == "\n" else " "); i += 1; continue
        if state == "string":
            if c == "\\":
                out.append("  "); i += 2; continue
            if c == '"':
                state = "code"; out.append('"'); i += 1; continue
            out.append("\n" if c == "\n" else " "); i += 1; continue
        if state == "char":
            if c == "\\":
                out.append("  "); i += 2; continue
            if c == "'":
                state = "code"; out.append("'"); i += 1; continue
            out.append("\n" if c == "\n" else " "); i += 1; continue
    blanked = "".join(out)
    # blank preprocessor lines (keep the newline)
    lines = blanked.split("\n")
    for k, ln in enumerate(lines):
        if ln.lstrip().startswith("#"):
            lines[k] = " " * len(ln)
    return "\n".join(lines)


def line_of(text, idx):
    return text.count("\n", 0, idx) + 1


IDENT = re.compile(r"[A-Za-z_]\w*")


def extract_functions(blanked):
    """Brace-depth walk. Returns list of dicts {name, start_line, end_line}.
    A '{' opens a function body when, scanning back over whitespace / a member-init
    list / trailing qualifiers, we reach a ')' whose matching '(' is preceded by an
    identifier that is not a control keyword and not 'namespace/struct/class/enum/union'."""
    funcs = []
    n = len(blanked)
    depth = 0
    stack = []   # frames: (name, start_line, depth_before)
    i = 0
    while i < n:
        c = blanked[i]
        if c == "{":
            name, sl = _funcname_before(blanked, i)
            if name is not None:
                stack.append((name, sl, depth))
            else:
                stack.append((None, None, depth))
            depth += 1
            i += 1
            continue
        if c == "}":
            depth -= 1
            if stack:
                fr = stack.pop()
                if fr[0] is not None and fr[2] == depth:
                    funcs.append({"name": fr[0], "start_line": fr[1],
                                  "end_line": line_of(blanked, i)})
            i += 1
            continue
        i += 1
    return funcs


def _funcname_before(blanked, brace_idx):
    """Given index of a '{', decide if it opens a function body and return (name, line)."""
    j = brace_idx - 1
    # skip whitespace
    while j >= 0 and blanked[j] in " \t\r\n":
        j -= 1
    # skip a member-init list ": a(b), c{d}" or trailing qualifiers, back to ')'
    # heuristic: if we don't land on ')' directly, walk back over init-list chars
    if j < 0:
        return None, None
    if blanked[j] != ")":
        # try to skip an init list / qualifiers: scan back to the matching ')' that
        # is followed (ignoring init-list) by this '{'. Look back for ')' before a ';' or '{' or '}'.
        k = j
        while k >= 0 and blanked[k] not in ";{}":
            if blanked[k] == ")":
                j = k
                break
            k -= 1
        if j < 0 or blanked[j] != ")":
            return None, None
    # match the ')' back to its '('
    pd = 0
    k = j
    while k >= 0:
        if blanked[k] == ")":
            pd += 1
        elif blanked[k] == "(":
            pd -= 1
            if pd == 0:
                break
        k -= 1
    if k < 0:
        return None, None
    # identifier immediately before '('
    m = k - 1
    while m >= 0 and blanked[m] in " \t\r\n":
        m -= 1
    end = m + 1
    while m >= 0 and (blanked[m].isalnum() or blanked[m] == "_"):
        m -= 1
    name = blanked[m + 1:end]
    if not name or name in CTRL_KW:
        return None, None
    if name in ("namespace", "struct", "class", "enum", "union"):
        return None, None
    # reject macro-ish ALLCAPS with no lowercase that are likely control macros? keep — over-capture ok
    return name, line_of(blanked, k)


def enclosing(funcs, ln):
    best = None
    for f in funcs:
        if f["start_line"] <= ln <= f["end_line"]:
            if best is None or (f["end_line"] - f["start_line"]) < (best["end_line"] - best["start_line"]):
                best = f
    return best["name"] if best else "<file-scope>"


NUM = re.compile(
    r"(?<![\w.])(?:0[xX][0-9a-fA-F]+|\d+\.\d+(?:[eE][+-]?\d+)?|\.\d+|\d+(?:[eE][+-]?\d+)?)(?![\w.])")


def extract_literals(blanked, orig_lines, funcs):
    rows = []
    for k, bl in enumerate(blanked.split("\n")):
        ln = k + 1
        for m in NUM.finditer(bl):
            tok = m.group(0)
            if tok in ("0", "1"):    # trivial 0/1 excluded (P1 rule, in-script)
                continue
            rows.append({"line": ln, "value": tok, "func": enclosing(funcs, ln),
                         "context": orig_lines[k].strip()[:160]})
    return rows


BRANCH_PATTERNS = [
    ("if", re.compile(r"\bif\s*\(")),
    ("else-if", re.compile(r"\belse\s+if\s*\(")),
    ("switch", re.compile(r"\bswitch\s*\(")),
    ("case", re.compile(r"\bcase\b")),
    ("ternary", re.compile(r"\?")),
]


def extract_branches(blanked, orig_lines, funcs):
    rows = []
    for k, bl in enumerate(blanked.split("\n")):
        ln = k + 1
        for kind, pat in BRANCH_PATTERNS:
            for m in pat.finditer(bl):
                # avoid double-counting 'else if' as both else-if and if: skip only the `if` that an `else` precedes,
                # so a plain `if` on a line that also holds an `else if` keeps its row (the fix of 2026-12-19, ruled
                # 10:58; before it, every `if` on such a line was skipped)
                if kind == "if" and re.search(r"\belse\s+$", bl[:m.start()]):
                    continue
                rows.append({"line": ln, "kind": kind, "func": enclosing(funcs, ln),
                             "context": orig_lines[k].strip()[:160]})
    return rows


# a field statement inside a struct/class body in a header (several declarators, a brace initializer and an array
# bound admitted: the fix of 2026-12-18, ruled 12:31, question 4)
FIELD = re.compile(
    r"^\s*(?:mutable\s+|static\s+|constexpr\s+|inline\s+)*"
    r"(?P<type>[A-Za-z_][\w:<>,\s\*&]*?)\s+"
    r"(?P<name>[A-Za-z_]\w*)\s*(?:\[[^\]]*\]\s*)?(?:=[^,;]+|\{\})?"
    r"(?P<rest>(?:\s*,\s*[A-Za-z_]\w*\s*(?:\[[^\]]*\]\s*)?(?:=[^,;]+|\{\})?)*)\s*;\s*$")
# a function declaration; several trailing qualifiers admitted (`const override`; the fix of 2026-12-18)
DECL_FUNC = re.compile(r"(?:\boperator\s*(?:\(\)|[^\s\w(]+|\w+)|\b[A-Za-z_]\w*)\s*\([^;{]*\)\s*(?:(?:const|noexcept|override|final|&&|&|=\s*0|=\s*default|=\s*delete|->\s*[\w:<>,\s\*&]+?)\s*)*;")


def _strip_angles(t):
    """A statement with each template argument list `<...>` removed (innermost first), so a type such as
    std::function<bool(int)> carries no parentheses outside its brackets."""
    prev = None
    while prev != t:
        prev = t
        t = re.sub(r"<[^<>;{}]*>", "", t)
    return t


def _field_names(stmt):
    """The declarator names of a field statement (`T a;`, `T a = 1, b{2};`, `T a[3];`), or [] if it is not one."""
    if re.match(r"^\s*(enum|using|typedef|friend|return|public|private|protected|template|namespace|static_assert)\b", stmt):
        return []
    t = _strip_angles(stmt)
    t = re.sub(r"\{[^;{}]*\}", "{}", t)
    if "(" in t or ")" in t:
        return []
    m = FIELD.match(t)
    if not m:
        return []
    return [m.group("name")] + re.findall(r",\s*([A-Za-z_]\w*)\s*(?:\[[^\]]*\]\s*)?(?:=[^,;]+|\{\})?", m.group("rest") or "")


def extract_fields_and_decls(blanked, orig_lines, path):
    """Header-only: struct/class fields (visible outside the file) + function declarations.
    Tracks a simple class/struct stack so a field row carries its enclosing type.
    Fixed 2026-12-18 (ruled 12:31, question 4) for forms the first version missed: a class or struct whose opening
    brace is on a later line than its name; a one-line struct (`struct X { int a; int b; };`); a field with a brace
    initializer or an array bound; a field whose type has parentheses inside template brackets (std::function); a
    field or a function declaration written over several lines (joined until it ends; a field's row is its first
    line, a declaration's the line that holds its name). A
    field statement declaring several names (`int a = 0, b = 0;`) is one row, named by its first name. Enum, using,
    typedef, friend and return lines are not fields; lines inside an inline function's body give no row; a declaration
    may carry several trailing qualifiers (`const override`), and an operator is a declared name. Reconciled against a compiler's list of record members
    (records/cowork/audit_portion2/pass2_adjudication_portion2_2026_12_18.md §5); the rows the first version missed are
    listed by records/cowork/audit_portion2/scripts/gap_rows.py."""
    fields = []
    decls = []
    if not path.endswith(".h"):
        return fields, decls
    type_stack = []   # (kind_name, brace_depth_at_open)
    depth = 0
    pending = None    # a type named on a line with no '{' yet
    # lines inside an inline function's body hold statements, not members or declarations
    bodies = [(f["start_line"], f["end_line"]) for f in extract_functions(blanked)]
    lines = blanked.split("\n")
    k = 0
    while k < len(lines):
        bl = lines[k]
        ln = k + 1
        stripped = bl.strip()
        m = re.match(r"^(?:template\s*<[^>]*>\s*)?(struct|class)\s+([A-Za-z_]\w*)", stripped)
        cur_type = type_stack[-1][0] if type_stack else None
        text, span = bl, 1
        if any(s0 < ln <= e0 for s0, e0 in bodies):
            depth += bl.count("{") - bl.count("}")
            while type_stack and depth <= type_stack[-1][1]:
                type_stack.pop()
            k += 1
            continue
        # a statement over several lines: join until it ends with ';' (parentheses and brackets balanced) or opens '{'
        if stripped and not m and ";" not in bl and "{" not in bl and "}" not in bl and not stripped.startswith("#") \
                and (bl.count("(") > bl.count(")") or (cur_type is not None and re.search(r"[,<>=]\s*$", bl))):
            j, acc = k, bl
            while j + 1 < len(lines) and j - k < 30 and not acc.rstrip().endswith(";") \
                    and "{" not in acc.replace("{}", "") and "}" not in acc.replace("{}", ""):
                j += 1
                acc += " " + lines[j].strip()
            if acc.count("(") == acc.count(")") and acc.rstrip().endswith(";") and "{" not in acc.replace("{}", ""):
                text, span = acc, j - k + 1
        if m and "{" in bl and "}" in bl[bl.index("{"):]:
            # a one-line struct: its member statements, each a row on this line
            body = bl[bl.index("{") + 1:bl.rindex("}")]
            for st in body.split(";"):
                names = _field_names(st + ";") if st.strip() else []
                if names:
                    fields.append({"line": ln, "type_owner": m.group(2), "field_type": "",
                                   "name": names[0], "context": orig_lines[k].strip()[:160]})
        elif cur_type is not None:
            names = _field_names(text)
            if names:
                fields.append({"line": ln, "type_owner": cur_type,
                               "field_type": _strip_angles(text).strip().split()[0] if text.strip() else "",
                               "name": names[0],
                               "context": orig_lines[k].strip()[:160]})
        dtext = re.sub(r"\{\s*\}", "", text)   # a default argument `= {}` is not a body
        # a one-line inline definition (a body after the parameters) or an initialized variable is not a declaration
        if DECL_FUNC.search(dtext) and "{" not in dtext and not re.match(r"^[^(]*[^=!<>]=[^=]", dtext):
            dm = re.search(r"(\boperator\s*(?:\(\)|[^\s\w(]+|\w+)|[A-Za-z_]\w*)\s*\(", dtext)
            if dm and dm.group(1) not in CTRL_KW:
                # the row is the line that holds the declared name
                kn = next((kk for kk in range(span) if re.search(re.escape(dm.group(1)) + r"\s*\(", lines[k + kk])), 0)
                decls.append({"line": ln + kn, "type_owner": cur_type or "<namespace>",
                              "name": dm.group(1),
                              "context": orig_lines[k + kn].strip()[:160]})
        # update the stack after processing the line(s)
        if m and "{" in bl:
            type_stack.append((m.group(2), depth))
        elif m and ";" not in bl:
            pending = m.group(2)
        elif pending and "{" in bl:
            type_stack.append((pending, depth))
            pending = None
        elif pending and ";" in bl:
            pending = None
        for kk in range(span):
            b2 = lines[k + kk]
            depth += b2.count("{") - b2.count("}")
        while type_stack and depth <= type_stack[-1][1]:
            type_stack.pop()
        k += span
    return fields, decls


# cross-layer include: an include of a header outside this file's own directory
def extract_crosslayer(orig_text, path):
    rows = []
    own_dir = os.path.dirname(path)
    for k, ln in enumerate(orig_text.split("\n")):
        m = re.match(r'\s*#\s*include\s*"([^"]+)"', ln)
        if not m:
            continue
        inc = m.group(1)
        # resolve relative includes to compare layer/dir
        target = os.path.normpath(os.path.join(own_dir, inc)).replace("\\", "/") if inc.startswith(".") \
            else inc.replace("\\", "/")
        # a cross-layer dep = include that resolves outside the file's own analysis subdir
        tdir = os.path.dirname(target)
        crosses = tdir != own_dir
        # classify the target layer heuristically by its path segment
        seg = None
        for key in ("notemodel", "slicing", "engravingbridge", "scoreharvest", "harmony",
                    "chord", "decode", "function", "grouping", "key", "param",
                    "progression", "region", "section", "types", "vocabulary", "voiceleading"):
            if "/" + key + "/" in "/" + target or target.endswith("/" + key) or ("/" + key + "/") in target:
                seg = key
                break
        if crosses:
            rows.append({"line": k + 1, "include": inc, "resolved": target,
                         "target_area": seg or "external"})
    return rows


# ── Python extraction (l5 instruments): an `ast` scan, parallel to the C++ scan ──
# Row schema shared with the C++ path: functions, literals (trivial 0/1 excluded),
# branches, fields (class-body attributes = the Python analogue of visible struct
# fields), crosslayer (internal-module imports = the instrument's dependency edges),
# and — instrument-specific, per the instruction — an IO list (open()/json.load/
# json.dump/glob/read_text/write_text calls = what each instrument reads and writes).
# decls is C++-only (empty for Python). ESTABLISHED (#19): Python is PARSED (ast), not
# regex-scanned, so the extraction is exact, not heuristic.
import ast as _ast

# OI-127(e). This was a HAND-LISTED set of "not an internal module" names, and it silently
# mis-resolved every stdlib module it forgot: `import platform` (run_bach_preset) was not in the
# list, so it was resolved to a nonexistent tools/platform.py and tagged an `instrument`
# dependency edge — a crosslayer false positive in the audit's OWN tool.
#
# Two fixes, both structural rather than another hand-list:
#   1. the stdlib set is ASKED OF THE INTERPRETER (sys.stdlib_module_names, authoritative and
#      complete) instead of enumerated here;
#   2. an edge is only claimed when the resolved file ACTUALLY EXISTS — so a name that is
#      neither stdlib nor a real tools/ module can no longer be reported as an instrument
#      dependency on a file that was never there.
# Together these close the class, not just the one instance. "np" is the conventional numpy
# alias; the rest are the third-party packages the instruments genuinely import.
_PY_THIRD_PARTY_MODS = {"numpy", "np", "sklearn", "music21", "pytest"}
_PY_STDLIB_MODS = set(sys.stdlib_module_names) | {"__future__"} | _PY_THIRD_PARTY_MODS

# Where an instrument's own modules live. tools/ holds the measurement chain; tools/audit/ holds
# the audit tooling, which imports its siblings (e.g. register_lint) directly.
_PY_MODULE_DIRS = (
    ("tools/%s.py", os.path.join(REPO_ROOT, "tools")),
    ("tools/audit/%s.py", os.path.join(REPO_ROOT, "tools", "audit")),
)


def _py_internal_module(top):
    """The repo-relative path of the tools/ module a top-level import name refers to, or None
    when the name is stdlib/third-party or names no file we ship (OI-127(e))."""
    if not top or top in _PY_STDLIB_MODS:
        return None
    for rel_fmt, abs_dir in _PY_MODULE_DIRS:
        if os.path.isfile(os.path.join(abs_dir, top + ".py")):
            return rel_fmt % top
    return None
_PY_IO_CALLS = {"open", "load", "loads", "dump", "dumps", "glob", "iglob",
                "read_text", "write_text", "read_bytes", "write_bytes",
                "read_csv", "to_csv", "makedirs", "mkdir", "walk", "listdir"}


def _py_enclosing(func_spans, ln):
    best = None
    for name, sl, el in func_spans:
        if sl <= ln <= el:
            if best is None or (el - sl) < (best[2] - best[1]):
                best = (name, sl, el)
    return best[0] if best else "<module-scope>"


def extract_python(orig, path):
    """ast scan of a Python instrument. Returns (funcs, lits, branches, fields, cross, io)."""
    funcs, lits, branches, fields, cross, io = [], [], [], [], [], []
    orig_lines = orig.split("\n")
    try:
        tree = _ast.parse(orig)
    except SyntaxError as e:
        sys.stderr.write("  PY-PARSE-FAIL %s: %s\n" % (path, e))
        return funcs, lits, branches, fields, cross, io

    func_spans = []
    for node in _ast.walk(tree):
        if isinstance(node, (_ast.FunctionDef, _ast.AsyncFunctionDef)):
            el = getattr(node, "end_lineno", node.lineno)
            func_spans.append((node.name, node.lineno, el))
            funcs.append({"name": node.name, "start_line": node.lineno, "end_line": el})

    def ctx(ln):
        return orig_lines[ln - 1].strip()[:160] if 0 < ln <= len(orig_lines) else ""

    # class-body attributes (visible fields) — track the enclosing class per node
    for node in _ast.walk(tree):
        if isinstance(node, _ast.ClassDef):
            for stmt in node.body:
                if isinstance(stmt, _ast.AnnAssign) and isinstance(stmt.target, _ast.Name):
                    fields.append({"line": stmt.lineno, "type_owner": node.name,
                                   "field_type": _ast.unparse(stmt.annotation)[:60]
                                   if hasattr(_ast, "unparse") else "",
                                   "name": stmt.target.id, "context": ctx(stmt.lineno)})
                elif isinstance(stmt, _ast.Assign):
                    for t in stmt.targets:
                        if isinstance(t, _ast.Name):
                            fields.append({"line": stmt.lineno, "type_owner": node.name,
                                           "field_type": "", "name": t.id,
                                           "context": ctx(stmt.lineno)})

    for node in _ast.walk(tree):
        # literals (exclude trivial 0/1 and booleans)
        if isinstance(node, _ast.Constant) and isinstance(node.value, (int, float)) \
                and not isinstance(node.value, bool):
            if type(node.value) is int and node.value in (0, 1):   # int 0/1 only (ruled 2026-12-20 09:05)
                continue
            ln = getattr(node, "lineno", 0)
            lits.append({"line": ln, "value": repr(node.value),
                         "func": _py_enclosing(func_spans, ln), "context": ctx(ln)})
        # branches
        kind = None
        if isinstance(node, _ast.If):
            kind = "if"
        elif isinstance(node, (_ast.For, _ast.AsyncFor)):
            kind = "for"
        elif isinstance(node, _ast.While):
            kind = "while"
        elif isinstance(node, _ast.IfExp):
            kind = "ternary"
        elif isinstance(node, _ast.Try):
            kind = "try"
        elif hasattr(_ast, "match_case") and isinstance(node, _ast.match_case):
            kind = "case"
        if kind:
            ln = getattr(node, "lineno", 0)
            branches.append({"line": ln, "kind": kind,
                             "func": _py_enclosing(func_spans, ln), "context": ctx(ln)})
        # internal-module imports (dependency edges = the instrument's crosslayer).
        # _py_internal_module (OI-127(e)) resolves a top-level name to a REAL tools/ module or to
        # None; a name that resolves to nothing is not an edge, and is not invented as one.
        if isinstance(node, _ast.Import):
            for a in node.names:
                resolved = _py_internal_module(a.name.split(".")[0])
                if resolved:
                    cross.append({"line": node.lineno, "include": a.name,
                                  "resolved": resolved, "target_area": "instrument"})
        elif isinstance(node, _ast.ImportFrom):
            resolved = _py_internal_module((node.module or "").split(".")[0])
            if resolved:
                cross.append({"line": node.lineno, "include": node.module,
                              "resolved": resolved, "target_area": "instrument"})
        # file IO (reads/writes — the instrument's surface)
        if isinstance(node, _ast.Call):
            fname = None
            if isinstance(node.func, _ast.Name):
                fname = node.func.id
            elif isinstance(node.func, _ast.Attribute):
                fname = node.func.attr
            if fname in _PY_IO_CALLS:
                ln = getattr(node, "lineno", 0)
                io.append({"line": ln, "call": fname,
                           "func": _py_enclosing(func_spans, ln), "context": ctx(ln)})
    return funcs, lits, branches, fields, cross, io


def write_csv(path, rows, cols):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow(r)


# ── --layer specaudit: the inventory of the audit against the derived specifications ──
# Written 2026-12-16 for the sizing run of the code audit (the sixth phase). It reuses the
# extraction above unchanged and the tools/ enumeration of list_instrument_scope(), and it
# reads NO tag table of this file: TAG_RULES, the *_REFINE lists and INSTRUMENT_RULES are the
# July layers' authored tags, and a later audit must not inherit them (a tag is decided at the
# code). What it does, in two steps:
#   (1) `--layer specaudit`: enumerates three populations and extracts rows from EVERY code
#       file in them (no file is selected by a tag):
#         A  every tracked file under src/composing/;
#         B  the tools/ domain list_instrument_scope() enumerates (top-level tools/*.py, *.cpp,
#            *.json and tools/tests/*.py), counted apart;
#         C  every tracked C++ file under src/ outside src/composing/ with an #include line
#            naming a path that contains "composing/", counted apart (the scope check: code
#            outside the module that reaches into it).
#       It writes file_list.csv (per file: its population, kind, whether it lies under
#       src/composing/tests/, and its row counts), the row lists specaudit_*.csv, and
#       manifest.json. Nothing in them is a layer tag.
#   (2) `--layer specaudit --tags <tag table> [--second <second tag table>]`: runs (1), then
#       reads a tag table written by judgment for population A's files outside
#       src/composing/tests/ (header: file, tag, charters, status, reason; tab-separated),
#       validates it, tags the files under src/composing/tests/ `test` mechanically, and
#       writes tag_table.csv and counts.csv (files and rows per tag, per status class, per
#       tag and status class), with an arithmetic reconciliation of every sum against the
#       population's totals: exit 3 on any mismatch, exit 2 on an invalid table. With
#       --second, it compares a second tag table over a sample of the same files and writes
#       second_tagger_agreement.csv, printing each agreement with its 95% Wilson interval.
SPEC_TAGS = ("L0", "L1", "L2", "L3", "voice-leading", "measurement", "write-back", "outside", "mixed")
SPEC_CHARTERS = ("L0", "L1", "L2", "L3", "voice-leading", "measurement", "write-back", "outside")
SPEC_STATUS = re.compile(r"^(survives|unclear|(partly )?retires R(10|[1-9])(,R(10|[1-9]))*)$")
SPEC_CODE_EXTS = (".cpp", ".h", ".py")
SPEC_SEAM_EXTS = (".cpp", ".h", ".hpp", ".cc", ".cxx", ".mm")
SPEC_SEAM_INCLUDE = re.compile(r'^\s*#\s*include\s*[<"][^>"]*composing/')
SPEC_TESTS_DIR = "src/composing/tests/"
SPEC_ROW_KINDS = ("functions", "literals", "branches", "fields", "decls", "crosslayer", "io")


def spec_list_seam_scope():
    out = sh(["git", "ls-files", "src/"])
    found = []
    for l in out.splitlines():
        p = l.replace("\\", "/").strip()
        if not p or p.startswith(SCOPE_DIR + "/") or os.path.splitext(p)[1] not in SPEC_SEAM_EXTS:
            continue
        with open(os.path.join(REPO_ROOT, p), encoding="utf-8", errors="replace") as f:
            if any(SPEC_SEAM_INCLUDE.match(ln) for ln in f):
                found.append(p)
    return sorted(found)


def spec_extract(p):
    ext = os.path.splitext(p)[1]
    if ext not in SPEC_CODE_EXTS:
        return None
    with open(os.path.join(REPO_ROOT, p), encoding="utf-8") as f:
        orig = f.read()
    if ext == ".py":
        funcs, lits, branches, fields, cross, io = extract_python(orig, p)
        decls = []
    else:
        blanked = blank_code(orig)
        orig_lines = orig.split("\n")
        funcs = extract_functions(blanked)
        lits = extract_literals(blanked, orig_lines, funcs)
        branches = extract_branches(blanked, orig_lines, funcs)
        fields, decls = extract_fields_and_decls(blanked, orig_lines, p)
        cross = extract_crosslayer(orig, p)
        io = []
    return {"functions": funcs, "literals": lits, "branches": branches, "fields": fields,
            "decls": decls, "crosslayer": cross, "io": io}


def spec_wilson(k, n):
    if n == 0:
        return (0.0, 0.0)
    z = 1.959963984540054
    ph = k / n
    d = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / d
    h = z * ((ph * (1 - ph) / n + z * z / (4 * n * n)) ** 0.5) / d
    return (max(0.0, c - h), min(1.0, c + h))


def spec_read_tags(path):
    rows, bad = {}, []
    with open(path, encoding="utf-8", newline="") as f:
        lines = [l.rstrip("\r\n") for l in f if l.strip()]
    if not lines or lines[0].split("\t") != ["file", "tag", "charters", "status", "reason"]:
        return rows, ["header is not: file, tag, charters, status, reason (tab-separated)"]
    for n, l in enumerate(lines[1:], 2):
        c = l.split("\t")
        if len(c) != 5:
            bad.append("line %d: %d columns, not 5" % (n, len(c)))
            continue
        fp, tag, charters, status, reason = [x.strip() for x in c]
        ch = [x.strip() for x in charters.split(",") if x.strip()]
        if tag not in SPEC_TAGS:
            bad.append("line %d: tag %r not in %s" % (n, tag, ", ".join(SPEC_TAGS)))
        if tag == "mixed" and (len(ch) < 2 or len(set(ch)) != len(ch) or any(x not in SPEC_CHARTERS for x in ch)):
            bad.append("line %d: a mixed file names two or more distinct charters from %s" % (n, ", ".join(SPEC_CHARTERS)))
        if tag != "mixed" and ch:
            bad.append("line %d: charters given for a file that is not mixed" % n)
        if not SPEC_STATUS.match(status):
            bad.append("line %d: status %r is not survives, unclear, retires R<n>[,R<n>] or partly retires R<n>[,R<n>]" % (n, status))
        if not reason:
            bad.append("line %d: empty reason" % n)
        if fp in rows:
            bad.append("line %d: %s tagged twice" % (n, fp))
        rows[fp] = {"tag": tag, "charters": ",".join(ch), "status": status, "reason": reason}
    return rows, bad


def spec_status_class(status):
    if status.startswith("partly retires"):
        return "partly retires"
    if status.startswith("retires"):
        return "retires"
    return status


def main_specaudit(self_check):
    pops = [("A", p) for p in list_tracked()]
    pops += [("B", p) for p in list_instrument_scope()]
    pops += [("C", p) for p in spec_list_seam_scope()]
    file_rows, all_rows, per_pop = [], {k: [] for k in SPEC_ROW_KINDS}, {}
    for pop, p in pops:
        ext = os.path.splitext(p)[1]
        rec = spec_extract(p)
        counts = {k: (len(rec[k]) if rec else 0) for k in SPEC_ROW_KINDS}
        if rec:
            for k in SPEC_ROW_KINDS:
                for r in rec[k]:
                    all_rows[k].append({"file": p, **r})
        file_rows.append({"file": p, "population": pop, "kind": ext.lstrip(".") or "none",
                          "under_tests": "yes" if p.startswith(SPEC_TESTS_DIR) else "no", **counts})
        t = per_pop.setdefault(pop, {"files": 0, "code_files": 0, **{k: 0 for k in SPEC_ROW_KINDS}})
        t["files"] += 1
        t["code_files"] += 1 if rec else 0
        for k in SPEC_ROW_KINDS:
            t[k] += counts[k]
    write_csv(os.path.join(OUT_DIR, "file_list.csv"), file_rows,
              ["file", "population", "kind", "under_tests"] + list(SPEC_ROW_KINDS))
    cols = {"functions": ["file", "name", "start_line", "end_line"],
            "literals": ["file", "line", "value", "func", "context"],
            "branches": ["file", "line", "kind", "func", "context"],
            "fields": ["file", "line", "type_owner", "field_type", "name", "context"],
            "decls": ["file", "line", "type_owner", "name", "context"],
            "crosslayer": ["file", "line", "include", "resolved", "target_area"],
            "io": ["file", "line", "call", "func", "context"]}
    for k in SPEC_ROW_KINDS:
        write_csv(os.path.join(OUT_DIR, "specaudit_" + k + ".csv"), all_rows[k], cols[k])
    a_tests = [r for r in file_rows if r["population"] == "A" and r["under_tests"] == "yes"]
    a_rest = [r for r in file_rows if r["population"] == "A" and r["under_tests"] == "no"]
    manifest = {
        "instrument": "tools/audit/gen_inventory.py",
        "audit": "the code audit against the derived specifications: the inventory that sizes it (no tag of the July layers is read or written)",
        "audit_layer": AUDIT_LAYER,
        "head_commit": sh(["git", "rev-parse", "HEAD"]),
        "script_blob_sha": sh(["git", "hash-object", "tools/audit/gen_inventory.py"]),
        "corpus_hash": None,
        "corpus_note": "no corpus is read: the fire rates of P4 are not part of this inventory",
        "populations": {
            "A": "every tracked file under src/composing/",
            "B": "list_instrument_scope(): top-level tracked tools/*.py, *.cpp, *.json and tools/tests/*.py",
            "C": "every tracked file under src/ outside src/composing/ with an extension in %s and an #include line matching %s"
                 % (", ".join(SPEC_SEAM_EXTS), SPEC_SEAM_INCLUDE.pattern),
        },
        "extraction_method": "C++ (.cpp/.h, and in population C also .hpp/.cc/.cxx/.mm): regex/brace-depth scan over comment/string/preproc-blanked source (heuristic, over-capture-biased). Python (.py): exact `ast` scan. Other files: no rows. The same extraction as every other --layer; see the module docstring.",
        "totals": per_pop,
        "population_A_split": {
            "under_tests": {"files": len(a_tests), **{k: sum(r[k] for r in a_tests) for k in SPEC_ROW_KINDS}},
            "outside_tests": {"files": len(a_rest), **{k: sum(r[k] for r in a_rest) for k in SPEC_ROW_KINDS}},
        },
    }
    status = 0
    if "--tags" in sys.argv:
        status = spec_tags(file_rows, manifest)
    with open(os.path.join(OUT_DIR, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1)
    print("gen_inventory specaudit: populations (files / code files / functions literals branches fields decls crosslayer io):")
    for pop in ("A", "B", "C"):
        t = per_pop.get(pop, {"files": 0, "code_files": 0, **{k: 0 for k in SPEC_ROW_KINDS}})
        print("  %s %d / %d / %s" % (pop, t["files"], t["code_files"], " ".join(str(t[k]) for k in SPEC_ROW_KINDS)))
    for part in ("outside_tests", "under_tests"):
        t = manifest["population_A_split"][part]
        print("  A %s %d / %s" % (part, t["files"], " ".join(str(t[k]) for k in SPEC_ROW_KINDS)))
    if self_check:
        print("\n-- per-file extraction counts (establish-the-instrument cross-check) --")
        for r in file_rows:
            if r["kind"] in ("cpp", "h", "py", "hpp", "cc", "cxx", "mm"):
                print("  %s %-70s f=%3d lit=%4d br=%4d fld=%3d dcl=%3d x=%3d io=%3d" %
                      (r["population"], r["file"], r["functions"], r["literals"], r["branches"],
                       r["fields"], r["decls"], r["crosslayer"], r["io"]))
    sys.exit(status)


def spec_tags(file_rows, manifest):
    tags, bad = spec_read_tags(sys.argv[sys.argv.index("--tags") + 1])
    a = {r["file"]: r for r in file_rows if r["population"] == "A"}
    to_tag = sorted(p for p, r in a.items() if r["under_tests"] == "no")
    bad += ["untagged: %s" % p for p in to_tag if p not in tags]
    bad += ["tagged but not a file of population A outside src/composing/tests/: %s" % p
            for p in sorted(tags) if p not in to_tag]
    if bad:
        for b in bad:
            sys.stderr.write("TAG TABLE INVALID: " + b + "\n")
        return 2
    table = []
    for p in sorted(a):
        r = a[p]
        t = tags.get(p, {"tag": "test", "charters": "", "status": "n/a", "reason": "under src/composing/tests/ (tagged by the tool)"})
        table.append({"file": p, "tag": t["tag"], "charters": t["charters"], "status": t["status"],
                      "reason": t["reason"], **{k: r[k] for k in SPEC_ROW_KINDS}})
    write_csv(os.path.join(OUT_DIR, "tag_table.csv"), table,
              ["file", "tag", "charters", "status", "reason"] + list(SPEC_ROW_KINDS))
    groups = {}
    for r in table:
        sc = spec_status_class(r["status"])
        for gk, g in (("tag", r["tag"]), ("status", sc), ("tag+status", r["tag"] + " / " + sc)):
            t = groups.setdefault((gk, g), {"files": 0, **{k: 0 for k in SPEC_ROW_KINDS}})
            t["files"] += 1
            for k in SPEC_ROW_KINDS:
                t[k] += r[k]
    count_rows = [{"group_kind": gk, "group": g, **v} for (gk, g), v in sorted(groups.items())]
    write_csv(os.path.join(OUT_DIR, "counts.csv"), count_rows,
              ["group_kind", "group", "files"] + list(SPEC_ROW_KINDS))
    total = manifest["totals"]["A"]
    mism = []
    for gk in ("tag", "status", "tag+status"):
        for k in ("files",) + SPEC_ROW_KINDS:
            s = sum(v[k] for (g0, _), v in groups.items() if g0 == gk)
            if s != total[k]:
                mism.append("%s sum of %s is %d, population A has %d" % (gk, k, s, total[k]))
    manifest["tag_counts"] = {gk + ": " + g: v for (gk, g), v in sorted(groups.items())}
    manifest["reconciliation"] = "every sum equals population A's total" if not mism else mism
    print("tag table: %d files tagged by judgment, %d tagged test by the tool" %
          (len(to_tag), len(a) - len(to_tag)))
    for (gk, g), v in sorted(groups.items()):
        if gk != "tag+status":
            print("  %s %s: files %d functions %d branches %d" % (gk, g, v["files"], v["functions"], v["branches"]))
    print("reconciliation: " + ("ok" if not mism else "MISMATCH"))
    for m in mism:
        print("  " + m)
    if "--second" in sys.argv:
        second, bad2 = spec_read_tags(sys.argv[sys.argv.index("--second") + 1])
        bad2 += ["not tagged in the first table: %s" % p for p in sorted(second) if p not in tags]
        if bad2:
            for b in bad2:
                sys.stderr.write("SECOND TABLE INVALID: " + b + "\n")
            return 2
        out, kt, ks = [], 0, 0
        for p in sorted(second):
            f, s = tags[p], second[p]
            same_tag = f["tag"] == s["tag"] and set(f["charters"].split(",")) == set(s["charters"].split(","))
            same_status = f["status"] == s["status"]
            kt += same_tag
            ks += same_status
            out.append({"file": p, "first_tag": f["tag"], "first_charters": f["charters"],
                        "second_tag": s["tag"], "second_charters": s["charters"],
                        "tag_agrees": "yes" if same_tag else "no",
                        "first_status": f["status"], "second_status": s["status"],
                        "status_agrees": "yes" if same_status else "no"})
        write_csv(os.path.join(OUT_DIR, "second_tagger_agreement.csv"), out, list(out[0].keys()) if out else ["file"])
        n = len(second)
        lt, ht = spec_wilson(kt, n)
        ls, hs = spec_wilson(ks, n)
        manifest["second_tagger"] = {"files": n, "tag_agreements": kt, "status_agreements": ks,
                                     "tag_wilson95": [round(lt, 3), round(ht, 3)],
                                     "status_wilson95": [round(ls, 3), round(hs, 3)]}
        print("second tagger: files %d tag agreements %d (95%% Wilson %.3f to %.3f) status agreements %d (95%% Wilson %.3f to %.3f)"
              % (n, kt, lt, ht, ks, ls, hs))
    return 3 if mism else 0


# ── --layer specaudit --calls: the caller scan (the rulings log, 2026-12-16, 09:05, question 3) ──
# Written 2026-12-16 for the code audit. It finds the functions under src/ outside src/composing/
# that NAME the module (a name, not a resolved call), over the whole of src/ as the ruling reads
# DT-26's "whole tree" (the scan's pattern over the whole tree, the two sets compared, every hit
# outside the first scope listed), not over population C alone. Code outside src/ is not scanned:
# tools/batch_analyze.cpp, which includes the module, is in population B. It writes only calls_*.csv and calls_manifest.json, and leaves every other artifact of
# --layer specaudit as it is. Mechanical, in three steps:
#   (1) the include closure. Every tracked file under src/ with an extension in SPEC_SEAM_EXTS is
#       read for its #include lines (<...> and "..."); each is resolved relative to the file, then
#       from src/, then by path suffix among those files (every match, if several). A file outside
#       the module REACHES it directly when one of its includes resolves into src/composing/, and
#       through a header when one resolves to a header outside the module that reaches it (to a
#       fixed point). Population C is compared with the direct set.
#   (2) the module's names: every function name of extract_functions and every declaration name of
#       extract_fields_and_decls in population A's .cpp and .h files outside src/composing/tests/,
#       and every class, struct, enum or using-alias name in its headers. A name is SPECIFIC when no
#       file under src/ outside the module that does not reach it has it as an identifier of its
#       blanked code, and no file under src/ outside the module defines or declares it (as a function
#       of extract_functions, a declaration of extract_fields_and_decls in a header, or a class,
#       struct or enum with a body); otherwise it is AMBIGUOUS (code outside the module uses or
#       defines it in a sense of its own). Data members and namespace-scope constants are not names
#       of the module here, so a unit that only reads a module type's fields through an object it
#       did not name is not a caller (a known limit).
#   (3) the hits. In each reaching file, every identifier of blanked code that is a module name,
#       and every `composing` followed by `::`, with the innermost function holding its line (or
#       <file-scope>). A unit (function or <file-scope>) with a specific or qualified hit is a
#       CALLER; one with ambiguous hits only is listed apart. Inside the module the same match gives
#       candidate call edges: in population A's .cpp and .h files outside its tests, every
#       identifier inside a function's lines that names a function defined there, with the number
#       of such definitions. A name, not a resolved call: for the settling step of the ruling of
#       2026-12-16, 09:05, question 1, which reads the code at each edge it uses.
SPEC_CALLS_INCLUDE = re.compile(r'^\s*#\s*include\s*[<"]([^>"]+)[>"]')
SPEC_CALLS_TYPE = re.compile(r"\b(?:class|struct|enum(?:\s+class)?|using)\s+([A-Za-z_]\w*)")
SPEC_CALLS_MODULE = SCOPE_DIR + "/"
SPEC_CALLS_TYPE_DEF = re.compile(r"\b(?:class|struct|enum(?:\s+class)?)\s+([A-Za-z_]\w*)\s*(?:final\s*)?(?::[^;{]*)?\{")


def spec_calls_units(funcs):
    """Innermost function (name, start, end) holding each line, as enclosing() decides it."""
    def unit(ln):
        best = None
        for f in funcs:
            if f["start_line"] <= ln <= f["end_line"]:
                if best is None or (f["end_line"] - f["start_line"]) < (best["end_line"] - best["start_line"]):
                    best = f
        return (best["name"], best["start_line"], best["end_line"]) if best else ("<file-scope>", "", "")
    return unit


def spec_calls_read(p):
    with open(os.path.join(REPO_ROOT, p), encoding="utf-8", errors="replace") as f:
        return f.read()


def main_spec_calls():
    src = sorted(l.replace("\\", "/").strip() for l in sh(["git", "ls-files", "src/"]).splitlines()
                 if l.strip() and os.path.splitext(l.strip())[1] in SPEC_SEAM_EXTS)
    srcset = set(src)
    by_suffix = {}
    for p in src:
        parts = p.split("/")
        for i in range(len(parts)):
            by_suffix.setdefault("/".join(parts[i:]), []).append(p)
    texts = {p: spec_calls_read(p) for p in src}
    includes = {}
    for p in src:
        rows = []
        for k, ln in enumerate(texts[p].split("\n")):
            m = SPEC_CALLS_INCLUDE.match(ln)
            if not m:
                continue
            s = m.group(1).replace("\\", "/")
            rel = os.path.normpath(os.path.join(os.path.dirname(p), s)).replace("\\", "/")
            if rel in srcset:
                targets = [rel]
            elif "src/" + s in srcset:
                targets = ["src/" + s]
            else:
                targets = sorted(by_suffix.get(s, []))
            rows.append((k + 1, s, targets))
        includes[p] = rows
    outside = [p for p in src if not p.startswith(SPEC_CALLS_MODULE)]
    via = {}
    for p in outside:
        for ln, s, targets in includes[p]:
            if any(t.startswith(SPEC_CALLS_MODULE) for t in targets):
                via[p] = ("direct", "%d: %s" % (ln, s))
                break
    changed = True
    while changed:
        changed = False
        for p in outside:
            if p in via:
                continue
            for ln, s, targets in includes[p]:
                if any(t in via and not t.endswith(".cpp") for t in targets):
                    via[p] = ("through-header", "%d: %s" % (ln, s))
                    changed = True
                    break
    reach = sorted(via)
    direct = {p for p in reach if via[p][0] == "direct"}
    pop_c = set(spec_list_seam_scope())
    # (2) the module's names
    a_code = [p for p in list_tracked() if not p.startswith(SPEC_TESTS_DIR) and os.path.splitext(p)[1] in (".cpp", ".h")]
    kinds, mod_funcs, a_blank = {}, {}, {}
    for p in a_code:
        orig = spec_calls_read(p)
        b = blank_code(orig)
        funcs = extract_functions(b)
        a_blank[p] = (b, funcs)
        for f in funcs:
            kinds.setdefault(f["name"], set()).add("function")
            mod_funcs[f["name"]] = mod_funcs.get(f["name"], 0) + 1
        for d in extract_fields_and_decls(b, orig.split("\n"), p)[1]:
            kinds.setdefault(d["name"], set()).add("function")
        if p.endswith(".h"):
            for m in SPEC_CALLS_TYPE.finditer(b):
                kinds.setdefault(m.group(1), set()).add("type")
    seen, defined_outside = set(), set()
    blanked = {}
    for p in outside:
        b = blank_code(texts[p])
        if p in via:
            blanked[p] = b
        else:
            seen.update(IDENT.findall(b))
        defined_outside.update(f["name"] for f in extract_functions(b))
        defined_outside.update(m.group(1) for m in SPEC_CALLS_TYPE_DEF.finditer(b))
        if os.path.splitext(p)[1] in (".h", ".hpp"):
            defined_outside.update(d["name"] for d in extract_fields_and_decls(b, texts[p].split("\n"), p[:-4] + ".h" if p.endswith(".hpp") else p)[1])
    specific = {n for n in kinds if n not in seen and n not in defined_outside}
    write_csv(os.path.join(OUT_DIR, "calls_names.csv"),
              [{"name": n, "kinds": ";".join(sorted(kinds[n])), "class": "specific" if n in specific else "ambiguous"}
               for n in sorted(kinds)], ["name", "kinds", "class"])
    # (3) the hits outside the module
    hits, units, files = [], {}, []
    for p in reach:
        b = blanked[p]
        orig_lines = texts[p].split("\n")
        funcs = extract_functions(b)
        unit = spec_calls_units(funcs)
        per = {"specific": 0, "qualified": 0, "ambiguous": 0}
        for k, ln in enumerate(b.split("\n")):
            for m in IDENT.finditer(ln):
                n = m.group(0)
                if n == "composing" and ln[m.end():].lstrip().startswith("::"):
                    cl = "qualified"
                elif n in kinds:
                    cl = "specific" if n in specific else "ambiguous"
                else:
                    continue
                u = unit(k + 1)
                hits.append({"file": p, "line": k + 1, "name": n, "class": cl, "func": u[0], "func_start": u[1]})
                rec = units.setdefault((p,) + u, {"specific": 0, "qualified": 0, "ambiguous": 0})
                rec[cl] += 1
                per[cl] += 1
        lits = extract_literals(b, orig_lines, funcs)
        brs = extract_branches(b, orig_lines, funcs)
        for key in [k for k in units if k[0] == p]:
            units[key]["branches"] = sum(1 for r in brs if unit(r["line"]) == key[1:])
            units[key]["literals"] = sum(1 for r in lits if unit(r["line"]) == key[1:])
        n_caller = sum(1 for k, v in units.items() if k[0] == p and v["specific"] + v["qualified"] > 0)
        n_amb = sum(1 for k, v in units.items() if k[0] == p and v["specific"] + v["qualified"] == 0)
        files.append({"file": p, "reach": via[p][0], "via": via[p][1], "in_population_C": "yes" if p in pop_c else "no",
                      "caller_units": n_caller, "ambiguous_only_units": n_amb, **per})
    for p in sorted(pop_c - set(reach)):
        files.append({"file": p, "reach": "none", "via": "", "in_population_C": "yes", "caller_units": 0,
                      "ambiguous_only_units": 0, "specific": 0, "qualified": 0, "ambiguous": 0})
    write_csv(os.path.join(OUT_DIR, "calls_files.csv"), files,
              ["file", "reach", "via", "in_population_C", "caller_units", "ambiguous_only_units",
               "specific", "qualified", "ambiguous"])
    write_csv(os.path.join(OUT_DIR, "calls_hits.csv"), hits, ["file", "line", "name", "class", "func", "func_start"])
    callers = []
    for key in sorted(units, key=lambda k: (k[0], str(k[2]).zfill(6), k[1])):
        v = units[key]
        callers.append({"file": key[0], "func": key[1], "start_line": key[2], "end_line": key[3],
                        "unit": "caller" if v["specific"] + v["qualified"] > 0 else "ambiguous-only",
                        "specific": v["specific"], "qualified": v["qualified"], "ambiguous": v["ambiguous"],
                        "branches": v["branches"], "literals": v["literals"]})
    write_csv(os.path.join(OUT_DIR, "calls_callers.csv"), callers,
              ["file", "func", "start_line", "end_line", "unit", "specific", "qualified", "ambiguous", "branches", "literals"])
    # inside the module: candidate call edges
    edges = []
    for p in a_code:
        b, funcs = a_blank[p]
        unit = spec_calls_units(funcs)
        for k, ln in enumerate(b.split("\n")):
            for m in IDENT.finditer(ln):
                n = m.group(0)
                if n not in mod_funcs:
                    continue
                u = unit(k + 1)
                if u[0] == "<file-scope>" or (n == u[0] and k + 1 == u[1]):
                    continue
                edges.append({"file": p, "line": k + 1, "caller": u[0], "caller_start": u[1], "callee": n,
                              "callee_definitions": mod_funcs[n], "callee_class": "specific" if n in specific else "ambiguous"})
    write_csv(os.path.join(OUT_DIR, "calls_module_edges.csv"), edges,
              ["file", "line", "caller", "caller_start", "callee", "callee_definitions", "callee_class"])
    # the arithmetic identities, kept against a slip in the code (DT-26's comparison is the lists printed)
    caller_units = [c for c in callers if c["unit"] == "caller"]
    cfiles = {c["file"] for c in caller_units}
    through = set(reach) - direct
    checks = [
        ("reaching = direct + through-header", len(reach), len(direct) + len(through)),
        ("population C = (C and direct) + (C not direct)", len(pop_c), len(pop_c & direct) + len(pop_c - direct)),
        ("direct = (direct and C) + (direct not C)", len(direct), len(direct & pop_c) + len(direct - pop_c)),
        ("reaching files = files with a caller + files without", len(reach), len(cfiles) + len(set(reach) - cfiles)),
        ("files with a caller = in C + not in C", len(cfiles), len(cfiles & pop_c) + len(cfiles - pop_c)),
        ("hits = specific + qualified + ambiguous, summed by unit", len(hits),
         sum(c["specific"] + c["qualified"] + c["ambiguous"] for c in callers)),
        ("hits = specific + qualified + ambiguous, summed by file", len(hits),
         sum(f["specific"] + f["qualified"] + f["ambiguous"] for f in files)),
        ("names = specific + ambiguous", len(kinds), len(specific) + len(set(kinds) - specific)),
    ]
    mism = ["%s: %d against %d" % (t, a, b) for t, a, b in checks if a != b]
    manifest = {
        "instrument": "tools/audit/gen_inventory.py --layer specaudit --calls",
        "ruling": "the rulings log, 2026-12-16, 09:05, question 3 (A); DT-26's reconciliation",
        "head_commit": sh(["git", "rev-parse", "HEAD"]),
        "script_blob_sha": sh(["git", "hash-object", "tools/audit/gen_inventory.py"]),
        "src_files_read": len(src),
        "reaching": {"direct": len(direct), "through_header": len(through), "total": len(reach)},
        "population_C": {"files": len(pop_c), "direct": len(pop_c & direct), "not_direct": sorted(pop_c - direct)},
        "direct_not_in_C": sorted(direct - pop_c),
        "through_header": sorted(through),
        "names": {"total": len(kinds), "specific": len(specific)},
        "callers": {"files": len(cfiles), "files_not_in_C": sorted(cfiles - pop_c), "units": len(caller_units),
                    "branches": sum(c["branches"] for c in caller_units),
                    "literals": sum(c["literals"] for c in caller_units),
                    "units_under_tests": sum(1 for c in caller_units if "/tests/" in c["file"])},
        "ambiguous_only_units": len(callers) - len(caller_units),
        "ambiguous_only_rows": {"branches": sum(c["branches"] for c in callers if c["unit"] != "caller"),
                                "literals": sum(c["literals"] for c in callers if c["unit"] != "caller")},
        "reaching_files_without_caller": sorted(set(reach) - cfiles),
        "module_edges": len(edges),
        "arithmetic": ("every sum holds (identities kept against a slip in the code; the comparison DT-26 asks "
                       "for is the lists above)") if not mism else mism,
    }
    with open(os.path.join(OUT_DIR, "calls_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1)
    print("gen_inventory specaudit --calls: src files read %d" % len(src))
    print("  reaching the module: %d (direct %d, through a header %d); population C %d, of them direct %d"
          % (len(reach), len(direct), len(through), len(pop_c), len(pop_c & direct)))
    for p in sorted(through):
        print("    through a header: %s (%s)" % (p, via[p][1]))
    print("  module names %d: specific %d, ambiguous %d" % (len(kinds), len(specific), len(kinds) - len(specific)))
    amb_units = [c for c in callers if c["unit"] != "caller"]
    print("  hits %d; caller units %d (functions %d, file scopes %d) in %d files (%d of them outside population C)"
          % (len(hits), len(caller_units), sum(1 for c in caller_units if c["func"] != "<file-scope>"),
             sum(1 for c in caller_units if c["func"] == "<file-scope>"), len(cfiles), len(cfiles - pop_c)))
    for p in sorted(cfiles - pop_c):
        print("    a caller outside population C: %s" % p)
    print("  ambiguous-only units %d (functions %d, file scopes %d)"
          % (len(amb_units), sum(1 for c in amb_units if c["func"] != "<file-scope>"),
             sum(1 for c in amb_units if c["func"] == "<file-scope>")))
    print("  ambiguous-only units' rows: branches %d, literals %d (each to be read at the code before its portion is cut)"
          % (sum(c["branches"] for c in amb_units), sum(c["literals"] for c in amb_units)))
    print("  caller units' rows: branches %d, literals %d" % (sum(c["branches"] for c in caller_units),
                                                             sum(c["literals"] for c in caller_units)))
    in_tests = [c for c in caller_units if "/tests/" in c["file"]]
    print("  of the caller units, under a tests/ folder: %d in %d files (branches %d, literals %d)"
          % (len(in_tests), len({c["file"] for c in in_tests}), sum(c["branches"] for c in in_tests),
             sum(c["literals"] for c in in_tests)))
    for p in sorted(set(reach) - cfiles):
        print("    reaching, no caller: %s" % p)
    print("  module edges %d" % len(edges))
    print("arithmetic: " + ("ok" if not mism else "MISMATCH"))
    for m in mism:
        print("  " + m)
    return 3 if mism else 0


def main():
    self_check = "--self-check" in sys.argv
    os.makedirs(OUT_DIR, exist_ok=True)
    if AUDIT_LAYER == "specaudit" and "--calls" in sys.argv:
        return main_spec_calls()
    if AUDIT_LAYER == "specaudit":
        return main_specaudit(self_check)
    files = list_tracked()

    # (1) FILE TABLE — total tagging or fail
    file_rows = []
    untagged = []
    for p in files:
        tag, reason = resolve_tag(p)
        if tag is None:
            untagged.append(p)
        elif AUDIT_LAYER == "l3":
            tag, reason = refine_l3(p, tag, reason)
        elif AUDIT_LAYER == "l4":
            tag, reason = refine_l4(p, tag, reason)
        elif AUDIT_LAYER == "l5":
            tag, reason = refine_l5_source(p, tag, reason)
        elif AUDIT_LAYER == "oi199":
            tag, reason = refine_oi199(p, tag, reason)
        file_rows.append({"file": p, "tag": tag or "UNTAGGED", "reason": reason or ""})
    # l5: the SECOND scope root — the tools/ instruments domain (mechanically total)
    if AUDIT_LAYER == "l5":
        for p in list_instrument_scope():
            tag, reason = resolve_instrument_tag(p)
            file_rows.append({"file": p, "tag": tag, "reason": reason})
    # oi199: the ADDITIONAL scope roots — the record-arm notation files + the new instruments
    if AUDIT_LAYER == "oi199":
        for p, tag, reason in list_oi199_extra_scope():
            file_rows.append({"file": p, "tag": tag, "reason": reason})
    if untagged:
        sys.stderr.write("P1 TOTALITY FAILURE — untagged files (add a TAG_RULES entry):\n")
        for u in untagged:
            sys.stderr.write("  " + u + "\n")
        # still write the file table for inspection, then fail
        write_csv(os.path.join(OUT_DIR, "file_table.csv"), file_rows, ["file", "tag", "reason"])
        sys.exit(2)
    write_csv(os.path.join(OUT_DIR, "file_table.csv"), file_rows, ["file", "tag", "reason"])

    deep = [r["file"] for r in file_rows if r["tag"] in DEEP_TAGS]

    all_funcs, all_lits, all_branches, all_fields, all_decls, all_cross = [], [], [], [], [], []
    all_io = []   # l5-instruments: what each Python instrument reads/writes
    per_file = {}
    for p in deep:
        with open(os.path.join(REPO_ROOT, p), encoding="utf-8") as f:
            orig = f.read()
        orig_lines = orig.split("\n")
        io = []
        if p.endswith(".py"):
            # Python instrument — exact ast scan (no C++ blanking/brace walk)
            funcs, lits, branches, fields, cross, io = extract_python(orig, p)
            decls = []
        else:
            blanked = blank_code(orig)
            funcs = extract_functions(blanked)
            lits = extract_literals(blanked, orig_lines, funcs)
            branches = extract_branches(blanked, orig_lines, funcs)
            fields, decls = extract_fields_and_decls(blanked, orig_lines, p)
            cross = extract_crosslayer(orig, p)
        for f_ in funcs:
            all_funcs.append({"file": p, **f_})
        for r in lits:
            all_lits.append({"file": p, **r})
        for r in branches:
            all_branches.append({"file": p, **r})
        for r in fields:
            all_fields.append({"file": p, **r})
        for r in decls:
            all_decls.append({"file": p, **r})
        for r in cross:
            all_cross.append({"file": p, **r})
        for r in io:
            all_io.append({"file": p, **r})
        per_file[p] = {"functions": len(funcs), "literals": len(lits),
                       "branches": len(branches), "fields": len(fields),
                       "decls": len(decls), "crosslayer": len(cross), "io": len(io)}

    write_csv(os.path.join(OUT_DIR, PREFIX + "_functions.csv"), all_funcs,
              ["file", "name", "start_line", "end_line"])
    write_csv(os.path.join(OUT_DIR, PREFIX + "_literals.csv"), all_lits,
              ["file", "line", "value", "func", "context"])
    write_csv(os.path.join(OUT_DIR, PREFIX + "_branches.csv"), all_branches,
              ["file", "line", "kind", "func", "context"])
    write_csv(os.path.join(OUT_DIR, PREFIX + "_fields.csv"), all_fields,
              ["file", "line", "type_owner", "field_type", "name", "context"])
    write_csv(os.path.join(OUT_DIR, PREFIX + "_decls.csv"), all_decls,
              ["file", "line", "type_owner", "name", "context"])
    write_csv(os.path.join(OUT_DIR, PREFIX + "_crosslayer.csv"), all_cross,
              ["file", "line", "include", "resolved", "target_area"])
    if AUDIT_LAYER in ("l5", "oi199"):
        write_csv(os.path.join(OUT_DIR, PREFIX + "_io.csv"), all_io,
                  ["file", "line", "call", "func", "context"])

    inventory = {
        "file_table": file_rows,
        "functions": all_funcs, "literals": all_lits, "branches": all_branches,
        "fields": all_fields, "decls": all_decls, "crosslayer": all_cross,
    }
    if AUDIT_LAYER in ("l5", "oi199"):
        inventory["io"] = all_io
    with open(os.path.join(OUT_DIR, "inventory.json"), "w", encoding="utf-8") as f:
        json.dump(inventory, f, indent=1)

    # (3) MANIFEST — stamp (no wall-clock: excluded per byte-identity precedent)
    head = sh(["git", "rev-parse", "HEAD"])
    script_rel = "tools/audit/gen_inventory.py"
    script_sha = sh(["git", "hash-object", script_rel])
    tag_counts = {}
    for r in file_rows:
        tag_counts[r["tag"]] = tag_counts.get(r["tag"], 0) + 1
    manifest = {
        "instrument": "tools/audit/gen_inventory.py",
        "audit": {
            "l1l2": "EG-7 L1/L2 certification, PASS 1 (blind enumerative)",
            "l3": "EG-7 Layer-3 (key/mode) certification, PASS 1 (blind enumerative)",
            "l4": "EG-7 Layer-4 (chord) certification, PASS 1 (blind enumerative)",
            "l5": "EG-7 Layer-5 (function) + instruments certification, PASS 1 (blind enumerative)",
            "oi199": "OI-199 comprehensive review (joint module + record path/seams + codegen + new instruments), PASS 1 (blind enumerative)",
        }[AUDIT_LAYER],
        "audit_layer": AUDIT_LAYER,
        "head_commit": head,
        "script_blob_sha": script_sha,
        "corpus_hash": CORPUS_HASH,
        "scope_dir": (
            SCOPE_DIR + " + tools/ (instruments)" if AUDIT_LAYER == "l5"
            else SCOPE_DIR + " + src/notation/internal (record arm) + tools/joint_estimator + tools/notation_seams" if AUDIT_LAYER == "oi199"
            else SCOPE_DIR),
        # extraction_method + the io total are Python-scan-conditional (l5/oi199) so the
        # prior C++-only-layer manifests regenerate byte-identically (only the self-referential
        # script_blob_sha evolves).
        "extraction_method": (
            "C++ (.cpp/.h): regex/brace-depth scan over comment/string/preproc-blanked source (heuristic, over-capture-biased). Python instruments (.py): exact `ast` scan (functions/literals/branches/class-fields/internal-imports/file-IO). See module docstring."
            if AUDIT_LAYER in ("l5", "oi199") else
            "regex/brace-depth scan over comment/string/preproc-blanked C++; heuristic, over-capture-biased; see module docstring"
        ),
        "totals": {
            "tracked_files": len(files) + (len(list_instrument_scope()) if AUDIT_LAYER == "l5" else (len(list_oi199_extra_scope()) if AUDIT_LAYER == "oi199" else 0)),
            "file_table_rows": len(file_rows),
            "tag_counts": tag_counts,
            "deep_audited_files": len(deep),
            "functions": len(all_funcs),
            "literals": len(all_lits),
            "branches": len(all_branches),
            "fields": len(all_fields),
            "decls": len(all_decls),
            "crosslayer": len(all_cross),
            **({"io": len(all_io)} if AUDIT_LAYER in ("l5", "oi199") else {}),
        },
        "deep_audited_file_list": deep,
    }
    with open(os.path.join(OUT_DIR, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1)

    n_tracked = len(files) + (len(list_instrument_scope()) if AUDIT_LAYER == "l5" else 0)
    print("gen_inventory OK — %d tracked files in scope, %d deep-audited (%s)" %
          (n_tracked, len(deep), "/".join(DEEP_TAGS)))
    print("  tag counts:", tag_counts)
    print("  rows: funcs=%d lits=%d branches=%d fields=%d decls=%d cross=%d io=%d" %
          (len(all_funcs), len(all_lits), len(all_branches), len(all_fields),
           len(all_decls), len(all_cross), len(all_io)))
    if self_check:
        print("\n-- per-file extraction counts (establish-the-instrument cross-check) --")
        for p in deep:
            c = per_file[p]
            print("  %-62s f=%2d lit=%3d br=%3d fld=%2d dcl=%2d x=%2d io=%2d" %
                  (p, c["functions"], c["literals"], c["branches"], c["fields"],
                   c["decls"], c["crosslayer"], c.get("io", 0)))


if __name__ == "__main__":
    main()
