# D's joint whole-score figures against the DCML tables (E2; HEAD's build `C:/s/MS/ninja_build_rel/batch_analyze.exe`, sha256 c23398916ad5…)

E2: jobs 586, wall 2027.5 s, K 8, timeout 1800 s, threads env MUSE_JOINT_DECODE_THREADS=1, exit codes {'0': 534, '3': 52}

Duration-weighted grid (dcml_joint_grade `grid`): root = root_agree_dur / scored_dur; RN exact = bucket exact / scored; RN exact+partial; key (local, identity) agree / scored. Region-count root agree = region_count.root_agree / root_aligned.

| corpus | pieces | scored dur | root % | RN exact % | RN exact+partial % | key local % | region root agree % |
|---|---|---|---|---|---|---|---|
| bach_suites | 83 | 5686560 | 58.66 | 17.02 | 41.80 | 61.75 | 57.50 |
| beethoven | 49 | 15851880 | 64.18 | 20.17 | 43.24 | 62.22 | 63.96 |
| chopin | 49 | 6163440 | 68.68 | 20.45 | 44.02 | 53.95 | 68.54 |
| corelli | 147 | 8474520 | 64.49 | 25.90 | 46.98 | 72.08 | 65.55 |
| cpe_bach | 60 | 6068094 | 56.95 | 17.57 | 38.27 | 62.57 | 57.04 |
| dvorak | 12 | 881520 | 68.40 | 24.87 | 46.53 | 61.83 | 69.03 |
| grieg | 64 | 7640760 | 60.26 | 16.55 | 37.17 | 52.40 | 58.19 |
| mozart | 46 | 9036360 | 60.58 | 21.69 | 42.28 | 71.45 | 60.31 |
| schumann | 13 | 444360 | 70.27 | 32.53 | 52.30 | 77.26 | 73.05 |
| tchaikovsky | 11 | 1701680 | 61.45 | 22.15 | 42.04 | 64.00 | 63.20 |
| **all** | 534 | 61949174 | 62.48 | 20.42 | 42.40 | 63.02 | 61.80 |

## The 52 empty analyses (exit 3) by corpus

- bach_suites: 6
- beethoven: 21
- chopin: 6
- corelli: 2
- cpe_bach: 6
- grieg: 2
- mozart: 8
- tchaikovsky: 1

Pieces (E2's job key): bach_suites/BWV807_07_Gigue, bach_suites/BWV811_06_Gavotte_I, bach_suites/BWV811_07_Gavotte_II, bach_suites/BWV814_01_Allemande, bach_suites/BWV815_04_Gavotte, bach_suites/BWV815_05_Air, beethoven/n01op18-1_02, beethoven/n01op18-1_03, beethoven/n01op18-1_04, beethoven/n02op18-2_03, beethoven/n04op18-4_02, beethoven/n05op18-5_01, beethoven/n05op18-5_04, beethoven/n06op18-6_03, beethoven/n07op59-1_02, beethoven/n09op59-3_01, beethoven/n10op74_03, beethoven/n10op74_04, beethoven/n11op95_01, beethoven/n11op95_04, beethoven/n12op127_02, beethoven/n12op127_04, beethoven/n13op130_05, beethoven/n13op130_06, beethoven/n15op132_01, beethoven/n16op135_02, beethoven/n16op135_04, chopin/BI105-3op30-3, chopin/BI153-3op56-3, chopin/BI60-2op06-2, chopin/BI61-5op07-5, chopin/BI73, chopin/BI89-4op24-4, corelli/op01n09a, corelli/op04n01c, cpe_bach/wq50n03a, cpe_bach/wq55n03a, cpe_bach/wq55n03c, cpe_bach/wq55n04c, cpe_bach/wq57n02c, cpe_bach/wq57n03, grieg/op43n04, grieg/op54n01, mozart/K279-2, mozart/K280-3, mozart/K281-1, mozart/K284-3, mozart/K309-3, mozart/K310-2, mozart/K333-1, mozart/K457-2, tchaikovsky/op37a09

First stderr tail of an empty one: 'joint-inference: EMPTY ANALYSIS for BI105-3op30-3: the decode is not complete (403 events; no state reaches the end of the piece)\r\n'

Skipped by the grader: 52: chopin/BI105-3op30-3 (no regions); chopin/BI153-3op56-3 (no regions); chopin/BI60-2op06-2 (no regions); chopin/BI61-5op07-5 (no regions); chopin/BI73 (no regions); chopin/BI89-4op24-4 (no regions); corelli/op01n09a (no regions); corelli/op04n01c (no regions); mozart/K279-2 (no regions); mozart/K280-3 (no regions); mozart/K281-1 (no regions); mozart/K284-3 (no regions); mozart/K309-3 (no regions); mozart/K310-2 (no regions); mozart/K333-1 (no regions); mozart/K457-2 (no regions); tchaikovsky/op37a09 (no regions); grieg/op43n04 (no regions); grieg/op54n01 (no regions); beethoven/n01op18-1_02 (no regions); beethoven/n01op18-1_03 (no regions); beethoven/n01op18-1_04 (no regions); beethoven/n02op18-2_03 (no regions); beethoven/n04op18-4_02 (no regions); beethoven/n05op18-5_01 (no regions); beethoven/n05op18-5_04 (no regions); beethoven/n06op18-6_03 (no regions); beethoven/n07op59-1_02 (no regions); beethoven/n09op59-3_01 (no regions); beethoven/n10op74_03 (no regions); beethoven/n10op74_04 (no regions); beethoven/n11op95_01 (no regions); beethoven/n11op95_04 (no regions); beethoven/n12op127_02 (no regions); beethoven/n12op127_04 (no regions); beethoven/n13op130_05 (no regions); beethoven/n13op130_06 (no regions); beethoven/n15op132_01 (no regions); beethoven/n16op135_02 (no regions); beethoven/n16op135_04 (no regions); cpe_bach/wq50n03a (no regions); cpe_bach/wq55n03a (no regions); cpe_bach/wq55n03c (no regions); cpe_bach/wq55n04c (no regions); cpe_bach/wq57n02c (no regions); cpe_bach/wq57n03 (no regions); bach_suites/BWV807_07_Gigue (no regions); bach_suites/BWV811_06_Gavotte_I (no regions); bach_suites/BWV811_07_Gavotte_II (no regions); bach_suites/BWV814_01_Allemande (no regions); bach_suites/BWV815_04_Gavotte (no regions); bach_suites/BWV815_05_Air (no regions)
