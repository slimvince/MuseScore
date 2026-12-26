# SPDX-License-Identifier: GPL-3.0-only
# MuseScore-Studio-CLA-applies
#
# MuseScore Studio
# Music Composition & Notation
#
# Copyright (C) 2025 MuseScore Limited and others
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

set(MODULE_TEST notation_tests)

set(MODULE_TEST_SRC
    ${CMAKE_CURRENT_LIST_DIR}/test_helpers.h
    ${CMAKE_CURRENT_LIST_DIR}/environment.cpp
    ${CMAKE_CURRENT_LIST_DIR}/notation_human_answers_tests.cpp
    ${CMAKE_CURRENT_LIST_DIR}/notationannotate_tests.cpp
    ${CMAKE_CURRENT_LIST_DIR}/notationdecodecache_tests.cpp
    ${CMAKE_CURRENT_LIST_DIR}/notationimplode_sounding_tests.cpp
    ${CMAKE_CURRENT_LIST_DIR}/notationimplode_tests.cpp
    ${CMAKE_CURRENT_LIST_DIR}/notationinteraction_harmony_pinning_tests.cpp
    ${CMAKE_CURRENT_LIST_DIR}/notationnoteseam_record_tests.cpp
    ${CMAKE_CURRENT_LIST_DIR}/notationnoteseam_recordcache_tests.cpp
    ${CMAKE_CURRENT_LIST_DIR}/notationnoteseam_skipdecode_tests.cpp
    ${CMAKE_CURRENT_LIST_DIR}/notationstatusbar_passage_tests.cpp
    ${CMAKE_CURRENT_LIST_DIR}/notationtuning_tests.cpp
    ${CMAKE_CURRENT_LIST_DIR}/notationtuning_producecount_tests.cpp
    ${CMAKE_CURRENT_LIST_DIR}/notationtuning_splitcapture_tests.cpp

    ${PROJECT_SOURCE_DIR}/src/engraving/tests/utils/scorerw.cpp
    ${PROJECT_SOURCE_DIR}/src/engraving/tests/utils/scorerw.h
    ${PROJECT_SOURCE_DIR}/src/engraving/tests/mocks/engravingconfigurationmock.h

    ${CMAKE_CURRENT_LIST_DIR}/mocks/notationconfigurationmock.h
    ${CMAKE_CURRENT_LIST_DIR}/mocks/notationinteractionmock.h
    ${CMAKE_CURRENT_LIST_DIR}/mocks/notationselectionmock.h
    ${CMAKE_CURRENT_LIST_DIR}/mocks/notationselectionrangemock.h
)

set(MODULE_TEST_DATA_ROOT "${CMAKE_CURRENT_LIST_DIR}/notationtuning_data")

set(MODULE_TEST_LINK
    notation
    composing
    engraving
)

include(SetupGTest)

# Phase 1b pipeline snapshot harness — builds a second notation-level test
# binary that pins current P1/P2/P3/P4 output against a DCML-backed corpus.
# See docs/unified_analysis_pipeline.md and
# pipeline_snapshot_tests/corpus/README.md.
add_subdirectory(pipeline_snapshot_tests)
