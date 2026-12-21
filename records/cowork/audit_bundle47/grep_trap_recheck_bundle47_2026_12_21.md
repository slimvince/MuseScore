# The Grep trap: the claims of portions 4 to 7 re-judged with `git grep` (2026-12-21)

> Cowork, Opus. The adjudication of paste 2 (`records/cowork/audit_bundle47/pass2_adjudication_bundle47_2026_12_21.md`,
> §4 item 6), ruled 2026-12-21, 11:45. Done by this side on a clone of `10f6d91245`, not by the closing run. Nothing
> here edits a frozen table.

**The trap.** The Grep tool honors `.gitignore`, whose rule `tools/cc_*` hides nine tracked files:
`tools/cc_e0_fullspine_measure.py`, `cc_eg2_probe.py`, `cc_layer3_keymode_baseline.py`, `cc_layer3_sweep_grade.py`,
`cc_layer4_chord_baseline.py`, `cc_oi125_extrapolation_probe.py`, `cc_oi168_probe_report.py`,
`cc_oi170_measure_artifact.sh` and `cc_stepM_l5_measure.py` (`git ls-files 'tools/cc_*'`). They are one-off probes
of earlier sessions: a reader there makes nothing production.

**The method.** Every table of the blind pass, the catch-up blind batches and pass 2 over portions 4 to 7 was searched
for a Grep-based claim (`Grep of X`, `Grep for X`): 248 claims over 67 names. Each name was searched with `git grep -w`
in the nine files. 58 names occur in none of them, so their claims stand as written. The nine names that occur were
read at each place:

| Claim | Name | Where it occurs in the nine files | Judgment |
|---|---|---|---|
| H-7.6-32 (no document mentions the probe output) | `MU_KEY_COLLECTION_PROBE` | `cc_oi168_probe_report.py:7, 112` and `cc_oi170_measure_artifact.sh:36-37` describe the mode in their own comments | Stands: the claim is about the help text and the build documents, which still say nothing |
| `theta_fit.py:36:crosslayer:1`, PUBLISHED (no second copy of the path) | `WIR_DIR` | `cc_eg2_probe.py:49` defines the path again | The row's verdict stands (it is about `theta_fit.py` reading the path, not redefining it); the probe holds one more copy, in a record script, no class |
| H-7.1-1 (callers of the chord scorer) | `analyzeChord` | `cc_oi168_probe_report.py:133`, a label in a print string, no call | Stands |
| H-7.11-24 (`special` never read) | `dcml_parser` | the probes import the parser | Stands: the claim is a search of `dcml_parser.py` alone |
| H-7.11-49 (about 30 tools call the plain When in Rome parser) | `parse_rntxt_file` | `cc_eg2_probe.py:182, 217` (already named) and `cc_e0_fullspine_measure.py:157` | Stands; the count is one higher |
| H-7.11-33 (a second RomanText reader) | `romanText` | `cc_layer3_keymode_baseline.py:328` reads the same files through music21 | Stands, stronger: a third reader |
| `batch_analyze.cpp:1381:branches:1`, ASSUMPTION | `uncertainThreshold` | `cc_layer3_keymode_baseline.py:686`, a comment | Stands |
| H-7.7-34 (eight tools call the corpus guard) | `validate_corpus_dir` | `cc_eg2_probe.py:197, 331` calls it | Stands; nine callers, not eight |
| 7.1's `analysistypes.h` rows (`bounds`) | `bounds` | `cc_eg2_probe.py:90-99, 357-362`, a local variable | Stands: an unrelated name |

**Result.** No verdict, finding or hit changes; two counts are one higher and one reader more exists. The error
estimate of the adjudication's §2 is unchanged. Later dispatches search the whole tree with `git grep`.
