#!/bin/sh
# reading strict: the diagnostic options are production callers; the test-only A/B helper confers no reach
R=/home/user/slimvince/musescore
export NEUTRAL_UNITS='^X:src/notation/internal/notationcomposingbridge.cpp:765:' TRUE_ROOTS=1
POLICY=${POLICY:-all} python3 settle2.py $R batch_analyze.cpp legacy_segments.tsv cg "$1"
