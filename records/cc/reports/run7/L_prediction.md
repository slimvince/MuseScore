# Piece L — prediction (written before any change; not edited afterwards)

Base: the landing 002bda6af7 with R-1, X2-2, X2-3, X2-4 applied (worktree commit 465c7ccfd4, "base for L").
My patches are made on that base (they follow R's and X2's patches on run_bach_preset.py,
run_validation.py and measure_joint_probe.py).

## H-7.14-19 — the launcher's byte-identity claims (first, establish)

Measured with scratchpad/bin/batch_analyze.exe only, on the 20 chorales of F/sample20.txt, both
arms (legacy: no --joint-inference; joint: --joint-inference C:/s/MS/tools/joint_estimator),
presets Baroque, Jazz, Default, Standard. Reference launch = run_bach_preset._run_batch_analyze
(Git Bash, unix exe path, C:/ forward-slash args, QT_QPA_PLATFORM=offscreen).

(a) Argument path form (forward / back slashes, absolute / relative, different working folder):
    PREDICT byte-identical outputs (after CRLF->LF) on every file. Ground: the writer records only
    QFileInfo(...).fileName() / completeBaseName() of the input (batch_analyze.cpp 5740-5808).
    Also predict a native (no Git Bash) launch from Python returns 0 and writes identical bytes
    (OI-388's forced exit on both paths).
(b) Offscreen Qt platform on vs off (variable removed => the windows platform):
    PREDICT byte-identical on both arms and every preset. Also for --dump-regions batch /
    notation / notation-premerge (check_parity's three modes), PREDICT byte-identical.
(c) Each dump flag run_bach_preset can pass (cadence-anchor, tonicization, l5, modulation,
    joint-key, fullspine, fullspine+fullspine-no-override):
    - legacy arm, the five append flags: PREDICT the analysis text (everything before the
      appended keys) is byte-identical to the no-flag output; only the "  ]\n}\n" tail becomes
      "  ],\n<extra>\n}\n" (writeJson, batch_analyze.cpp 1561-1601).
    - joint arm, the five append flags: PREDICT the output is byte-identical to the no-flag
      output, i.e. the flags write NOTHING (runJointInference returns at 5735-5756, before the
      append writers; it takes no dump flag). The help texts' "appends ... to each .ours.json"
      is then false under --joint-inference.
    - --dump-fullspine (either arm): PREDICT the file at the .ours.json path is the full-spine
      report, not the analysis (5651-5665 returns before the joint path and analyzeScore), so
      "byte-identical" holds only of the analysis that is never produced; two runs of the same
      binary differ in wallTimeLegacyMs / wallTimeDecodeMs (the session's finding), equal with
      those removed.
(d) run_validation's own launch vs run_bach_preset's, every score run_validation launches
    (tools/corpus's 352 .xml copied to <scratch>/L/rv/corpus; preset Standard, legacy arm, its
    default): PREDICT 352/352 byte-identical .ours.json.

If (a)-(d) hold: the claims are reworded to what is established, with the record named; and
H-7.14-25 / H-7.14-26 / H-7.8-18 are fixed by routing the launches through run_bach_preset's.
Where any fails: the claim it concerns is corrected to what was measured and the routing rows
stay held with the evidence.

Figures: none moves. a8: unchanged (no a8 code touched). Analysis outputs / goldens: unchanged
(no C++). Side figures: none (wording, and a launcher refactor of run_validation / check_parity
whose outputs are predicted byte-identical by (a)-(d)).

## H-7.14-25, H-7.14-26 — run_validation's launch helpers and literals

Change: run_validation's _find_batch_analyze / _to_unix_path / _to_win_path / _find_git_bash /
_run_batch_analyze copies replaced by run_bach_preset's (one launcher, #6); the 120 s timeout and
200-character cut go with them. run_validation's executable search becomes run_bach_preset's
(repository-root build folders, not the working folder; the hint warning kept); the docstring
says so. Behavior change in the search only (documented); outputs byte-identical (by (d)).
Test: a new tools/tests file checks run_validation calls run_bach_preset's launcher (fails before).
Figures: none moves.

## H-7.8-18 — check_parity's launch

Change: check_parity._run_batch_analyze routes through run_bach_preset._run_batch_analyze with
extra_args "--dump-regions <mode>", its stderr captured into the error it raises, its 180 s
timeout kept (a timeout parameter on the shared launcher, default 120 = unchanged for every
other caller). Outputs predicted byte-identical by (a)/(b) for the three --dump-regions modes.
Test: new tools/tests file (fails before). Figures: none moves.

## H-7.12-15 — the pedal check reads pedalBassPc

Change: measure_joint_probe's row reads the probe's pedalBassPc (written at batch_analyze.cpp
3891) and the pedal owed-P1 check compares prodRoot with it, not with bassPc (the upper-voice
bass after a confirmed pedal). Test: new tools/tests file (fails before).
MOVES the recorded pedal_owed_p1 figure of tools/reports/joint_probe_measure.json (not written;
computed before and after from one --dump-joint-probe dump of 3 presets x 352 scores, legacy
batch path, K = 8 processes, under <scratch>/L/).
PREDICT: n_production_pedal_regions unchanged by the fix (same rows); n_carry_already_holds_
pedal_root after >= before, per preset (the before condition pr != bassPc additionally drops
every pedal region whose upper-voice bass is its own root; the after condition pr != pedalBassPc
is true for every confirmed pedal, since the pedal pitch class is removed before Pass 2).
Magnitude: the committed file has 5 / 2 / 5 pedal regions with 1 / 1 / 1 holding; PREDICT after
in [before, n_pedal], likely +1 to +3 per preset. Committed recorded values may differ from my
fresh "before" if the analysis has moved since edd4d3e4cf; both are reported.
No a8, analysis output or golden moves.
