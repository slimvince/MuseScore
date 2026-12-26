# SPDX-License-Identifier: GPL-3.0-only
# MuseScore-Studio-CLA-applies
#
# MuseScore Studio
# Music Composition & Notation
#
# Copyright (C) 2026 MuseScore Limited
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 3 as
# published by the Free Software Foundation.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

muse_create_module(composing_analysis NO_QT)

target_sources(composing_analysis PRIVATE
    # types/ — LEAF cross-layer value types; depends on nothing from chord/ or key/.
    # See cowork_types_header_design.md.
    ${CMAKE_CURRENT_LIST_DIR}/types/analysistypes.h

    # chord/ — chord result types, their words (chord symbol, Roman numeral, Nashville number), voicing
    ${CMAKE_CURRENT_LIST_DIR}/chord/analysisutils.h
    ${CMAKE_CURRENT_LIST_DIR}/chord/chordanalyzer.h
    ${CMAKE_CURRENT_LIST_DIR}/chord/chordsymbolformatter.h
    ${CMAKE_CURRENT_LIST_DIR}/chord/chordsymbolformatter.cpp
    ${CMAKE_CURRENT_LIST_DIR}/chord/chordvoicing.cpp

    # vocabulary/ — THE HARMONIC VOCABULARY (v1): the curated reference catalog of harmonic
    # conventions (named chord PROGRESSIONS + chord SUBSTITUTIONS), queried by the analysis
    # tool (recognise/disambiguate) and a future composition tool (suggest). Holds the §5
    # in-code catalog and answers the four §4 queries — browse / recognise / suggest /
    # expand — each a ranked list of candidates carrying a structural match score; it
    # DECIDES nothing (the firewall — threshold/weighting/decision are the consumer's).
    # REUSES ChordQuality + Extension (no second quality vocabulary). DORMANT — no
    # production consumer (exercised only by its unit tests); the recognition consumer is a
    # LATER step (step 9 of the fix plan).
    # Spec: cowork_progression_schema_dictionary.md; design: cowork_progression_schema_design.md.
    ${CMAKE_CURRENT_LIST_DIR}/vocabulary/harmonicvocabulary.h
    ${CMAKE_CURRENT_LIST_DIR}/vocabulary/harmonicvocabulary.cpp

    # key/ — the mode table and the display words of a key
    ${CMAKE_CURRENT_LIST_DIR}/key/keymodeanalyzer.cpp
    ${CMAKE_CURRENT_LIST_DIR}/key/keymodeanalyzer.h
    ${CMAKE_CURRENT_LIST_DIR}/key/keymodeformatting.cpp
    ${CMAKE_CURRENT_LIST_DIR}/key/modepriorpresets.cpp
    ${CMAKE_CURRENT_LIST_DIR}/key/modepriorpresets.h

    # section/ — the section read from the notation record.
    # sectioncadencedetection — the interim cadence and pivot-chord detectors, called by the notation bridges.
    ${CMAKE_CURRENT_LIST_DIR}/section/sectioncadencedetection.h
    ${CMAKE_CURRENT_LIST_DIR}/section/sectioncadencedetection.cpp
    # keyareagrouping — groupKeyAreas, called by the section builder.
    ${CMAKE_CURRENT_LIST_DIR}/section/keyareagrouping.h
    ${CMAKE_CURRENT_LIST_DIR}/section/keyareagrouping.cpp
    # sectionrecordadapter — analyzeSectionFromRecord derives the shared AnalyzedSection from the joint
    # estimator's notation output-surface record (jointnotationrecord.h), taking per-segment tones from
    # the record's own notes. A consumer of the published record: it never reads the score, never
    # re-decodes, computes no inference. This is what the in-app notation analysis runs. Spec:
    # cowork_notation_output_contract.md §3/§4; dispatch cc_instruction_notation_seams_2.md.
    ${CMAKE_CURRENT_LIST_DIR}/section/sectionrecordadapter.h
    ${CMAKE_CURRENT_LIST_DIR}/section/sectionrecordadapter.cpp

    # region/ — the harmonic region type region intonation reads; the diatonic degree of a root
    ${CMAKE_CURRENT_LIST_DIR}/region/harmonicrhythm.h
    ${CMAKE_CURRENT_LIST_DIR}/region/sparsechordrefinement.h
    ${CMAKE_CURRENT_LIST_DIR}/region/sparsechordrefinement.cpp

    # scoreharvest/ — the metric weight of a beat and of an onset
    ${CMAKE_CURRENT_LIST_DIR}/scoreharvest/metricweights.h
    ${CMAKE_CURRENT_LIST_DIR}/scoreharvest/metricweights.cpp

    # notemodel/ — LAYER 1: the lossless, annotated, tie-resolved note model
    # (the single source of truth for "what sounds"). Read once per score,
    # queryable by tick range via true-span overlap (no horizon). The
    # engravingbridge tone views derive over it. See
    # cowork_layer1_note_model_design.md + cc_layer1_audit_dossier.md.
    ${CMAKE_CURRENT_LIST_DIR}/notemodel/note_model.h
    ${CMAKE_CURRENT_LIST_DIR}/notemodel/note_model.cpp
    # notatedmarks — the marks on the page for a tick range (fermatas, breath marks, bar lines, tempo
    # marks, key-signature changes, pedal marks) and the change points a pedal mark holds. The joint fact
    # adapter takes the pedal marks; the rest is DORMANT: no consumer yet (the L1 surface of the fix plan's
    # step 4); exercised by notated_marks_tests.cpp.
    ${CMAKE_CURRENT_LIST_DIR}/notemodel/notatedmarks.h
    ${CMAKE_CURRENT_LIST_DIR}/notemodel/notatedmarks.cpp

    # engravingbridge/ — the staff rule and the one pedal-tail rule
    ${CMAKE_CURRENT_LIST_DIR}/engravingbridge/regiontonecollector.h
    ${CMAKE_CURRENT_LIST_DIR}/engravingbridge/regiontonecollector.cpp
    # phraseboundaryview — the single owned phrase-boundary primitive (Layer 1.5).
    # Reads, from the notated surface alone (key-/chord-/function-agnostic), where a
    # phrase ends: the graded surface-cue + marker model (design §4). No consumer.
    # See cowork_phrase_boundary_design.md.
    ${CMAKE_CURRENT_LIST_DIR}/engravingbridge/phraseboundaryview.h
    ${CMAKE_CURRENT_LIST_DIR}/engravingbridge/phraseboundaryview.cpp

    # slicing/ — LAYER 2: the deterministic CHANGE-POINT SLICER. Enumerates the
    # constant-tonal-sonority slices over the layer-1 note model as a covering,
    # lossless, zero-interpretation FACT (boundaries at every eligible onset AND
    # release; all-rest interior spans are explicit empty slices). Read by
    # phraseboundaryview and batch_analyze --validate-slices only. See
    # cowork_layer2_slicing_design.md + cc_layer2_audit_dossier.md.
    ${CMAKE_CURRENT_LIST_DIR}/slicing/slicer.h
    ${CMAKE_CURRENT_LIST_DIR}/slicing/slicer.cpp

    # joint/ — THE JOINT KEY/MODE/CHORD ESTIMATOR (the OI-180 sanctioned dual path). The
    # C++ re-expression of the ratified factorization (cowork_joint_estimator_factorization.md),
    # built to decode byte-equivalently to the established Python probe (probe_corpus_decode.json).
    # Reads ONLY the L1/L1.5 published fact surface + the dependency-free pitch primitive
    # normalizePc. Frozen tables
    # and weights are LOADED AT RUNTIME from the committed artifacts under tools/joint_estimator/.
    # LIVE: this module IS the production inference layer. On the batch/corpus surface since the
    # OI-178 adoption (2026-07-26, `batch_analyze --joint-inference`), and on the in-app NOTATION
    # surface since the user-ratified notation switch (2026-07-27) — the notation bridges call the
    # record producer. Dispatch: the joint-estimator C++ module build.
    ${CMAKE_CURRENT_LIST_DIR}/joint/labelclass.h
    ${CMAKE_CURRENT_LIST_DIR}/joint/labelclass.cpp
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointprimitives.h
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointprimitives.cpp
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointadapter.h
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointadapter.cpp
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointdecoder.h
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointdecoder.cpp
    # jointfactadapter — the "score -> facts" build step (Task C): builds the decoder's Piece inputs
    # from the L1 published notatedNotes() surface + the score's structural facts (measure/meter/
    # signature). The C++ counterpart of tools/joint_estimator/gen_note_events.py; input parity grades
    # it against note_events.json field by field. Still DORMANT (driven only by --joint-* diagnostics).
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointfactadapter.h
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointfactadapter.cpp
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointtables.h
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointtables.cpp
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointweights.h
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointweights.cpp
    # jointrender — the presentation-derivation primitives (chord-symbol / Roman-numeral / grading
    # quality strings) single-sourced from the batch render (the notation output-surface contract
    # §3.2 derived chord facts + §5.6 formatter continuity; #6 one path). Pure functions of a class +
    # bass role; read by BOTH tools/batch_analyze --joint-inference and the §3.2 notation record.
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointrender.h
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointrender.cpp
    # jointnotationrecord — the A-native NOTATION OUTPUT-SURFACE RECORD (contract §3): the one output
    # surface the in-app notation path will read (Decision A2). ONE assembly function over the decode
    # outputs + the compiled-in provenance; §3.1 piece block, §3.2 committed + derived chord facts,
    # §3.3 the established posterior slice, §3.4 the modal reading. LIVE — the named consumer (the
    # seams dispatch) landed at the notation switch, and the notation bridges read this record. It
    # NEVER re-decodes and never reads the score.
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointnotationrecord.h
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointnotationrecord.cpp
    # jointnotationproducer — the record-producing ENTRY + the two §1 seam views (notation
    # output-surface contract §1). The one-call score->record producer (buildAdapterFacts ->
    # embedded tables/adapter + SELECTED weights -> decodePiece -> assembleNotationRecord) plus its
    # facts->record core, the span view (segments overlapping a span) and the note view (the segment
    # containing a tick). DORMANT (declared dormancy — named consumer: seams part 2, the re-plumbed
    # notation consumers). It composes only established parts; no inference, no new derivation.
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointnotationproducer.h
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointnotationproducer.cpp
    # jointboundedspan — a selection's growth (D-030, D-260 to D-264): the loop that analyzes a selection
    # with more music on each side, through the producer's span request, until the reading inside it settles,
    # with its four settings. Its parts are shared with tools/batch_analyze --span-study; the
    # status bar's reading of a selected note calls it.
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointboundedspan.h
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointboundedspan.cpp
    # jointembeddedartifacts — GENERATED (tools/joint_estimator/gen_embedded_tables.py, Decision
    # D1): the five committed table artifacts + the SELECTED weight vector embedded VERBATIM as
    # compiled-in bytes, provenance-locked at build time. loadEmbedded() parses these through the
    # SAME parser as the filesystem path (#6). This is the PRODUCTION table/weight source; the
    # filesystem JointTables::load stays for the tests/diagnostics that establish it.
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointembeddedartifacts.h
    ${CMAKE_CURRENT_LIST_DIR}/joint/jointembeddedartifacts.cpp

    # voiceleading/ — AXIS 2 (VOICE LEADING), the dormant FOUNDATION build. The second,
    # orthogonal analysis dimension (cross-ARI(VL, harmonic) = 0.030, findings v2.0): the
    # linear reading of the same L1 notes. VL-A voicelinearview (the lossless per-voice
    # view; FACT) -> VL-B voiceleadingprofiles (motion & interval profiles + the per-sample
    # motion-event series; FACT, study-parity duty) -> VL-C textureclassifier (the ONE v1
    # judgment: texture-of-span, Class M, whole-selection granularity, nearest-centroid in
    # the measured winning feature space ABz) + its bounded-context extension requester.
    # The reference set is GENERATED (textureclassifierreference.h, run_vl_feature_space.py).
    # DORMANT: no production consumer — nothing in src/ calls any voiceleading symbol; it is
    # exercised only by voiceleading_tests.cpp and the default-OFF diagnostic
    # tools/batch_analyze --dump-vl. Byte-identical on production by construction; every
    # numeric value is a declared precision-phase default (the firewall). Spec:
    # cowork_voiceleading_axis_design.md (SIGNED) §5.1-§5.3, §7, §8; measurement +
    # feature-space decision: cc_vl_foundation_build_report.md.
    ${CMAKE_CURRENT_LIST_DIR}/voiceleading/voicelinearview.h
    ${CMAKE_CURRENT_LIST_DIR}/voiceleading/voicelinearview.cpp
    ${CMAKE_CURRENT_LIST_DIR}/voiceleading/voiceleadingprofiles.h
    ${CMAKE_CURRENT_LIST_DIR}/voiceleading/voiceleadingprofiles.cpp
    ${CMAKE_CURRENT_LIST_DIR}/voiceleading/textureclassifierreference.h
    ${CMAKE_CURRENT_LIST_DIR}/voiceleading/textureclassifier.h
    ${CMAKE_CURRENT_LIST_DIR}/voiceleading/textureclassifier.cpp
)
