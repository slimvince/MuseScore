#!/bin/sh
# the settling run, reading C: legacy arm = the flag-false arms and the batch default pipeline; the test-only A/B helper and
# the batch tool's diagnostic options neither confer reach nor count as the legacy arm (like tests)
R=/home/user/slimvince/musescore
export NEUTRAL_SEGS='tools/batch_analyze.cpp:5380:5602'
export NEUTRAL_UNITS='^X:tools/batch_analyze.cpp:[0-9]+:(runSliceValidation|runKeyModeDecode|runChordDecode|runReachBackAB|runVlDump|runFullSpine|runJointProbe|writeRegionKeyMarginJson|writeFanoutJson)$;^X:src/notation/internal/notationcomposingbridge.cpp:765:'
export EXCLUDE_ROOTS=''
export TRUE_ROOTS=1
POLICY=${POLICY:-all} python3 settle2.py $R batch_analyze.cpp legacy_segments.tsv cg "$1"
