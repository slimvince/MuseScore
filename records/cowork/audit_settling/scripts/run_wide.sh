#!/bin/sh
# reading wide: the diagnostic options (main 5380-5602) are the legacy arm
R=/home/user/slimvince/musescore
export NEUTRAL_UNITS='^X:src/notation/internal/notationcomposingbridge.cpp:765:' TRUE_ROOTS=1
POLICY=${POLICY:-all} python3 settle2.py $R batch_analyze.cpp legacy_segments_wide.tsv cg "$1"
