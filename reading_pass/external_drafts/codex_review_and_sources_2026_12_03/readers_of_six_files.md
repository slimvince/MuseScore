Every finding below is Codex's own reading of the code; none is established, and no script was run.

All file names and code locators below are relative to C:\s\MS\tools\audit unless another directory is named. Guard line numbers refer to gen_guard_state.py. The table counts a script once per access route. The two repository-wide text scans open the six files by built paths. Their evidence quotes the path construction or byte read because neither scan names individual inputs.

| Reading script | File it reads | How it reads it | What it does with it | Is it a guard? | Evidence |
|---|---|---|---|---|---|
| `gen_period_stratum_split.py` | `specification_document_set.json` | Built path in IN_DOCSET | records its hash and selects a population by it. Loads membership at 309–314 and records the SHA-256, members and count at 407–412. | yes (189) | `IN_DOCSET = ROOT / "tools" / "audit" / "specification_document_set.json"` (gen_period_stratum_split.py:136) |
| `gen_l0_l1_outgoing_population.py` | `specification_document_set.json` | Built path in SPEC_SET | selects a population by it and copies values into its own output. Reads member paths at 299–312, divides the hits by membership at 413–416 and copies the member list at 487–490. | yes (228) | `SPEC_SET = os.path.join(HERE, "specification_document_set.json")` (gen_l0_l1_outgoing_population.py:71) |
| `gen_l2_outgoing_population.py` | `specification_document_set.json` | Imported load_specification_document_set uses the L0/L1 generator’s SPEC_SET | selects a population by it. Marks and prioritizes paths by exact membership at 343–344, 378, 437 and 670–672. Its output is a historical record. | not found as a running guard (911 registers it, 1320–1326 marks it historical, 1388–1392 skips it) | `spec_members = load_specification_document_set()       # l0l1.Stop if unreadable` (gen_l2_outgoing_population.py:343) |
| `gen_l3_outgoing_population.py` | `specification_document_set.json` | Imported load_specification_document_set uses the L0/L1 generator’s SPEC_SET | selects a population by it. Classifies paths and orders the cut by membership at 279–280, 379 and 627–629. | yes (927) | `spec_members = load_specification_document_set()       # l0l1.Stop if unreadable` (gen_l3_outgoing_population.py:279) |
| `check_reference_map.py` | `specification_document_set.json` | Built path ap from os.walk(ROOT) at 203–213 | other — reads bytes as text at 136–155 for report-expression counts and coverage. The main routine calls walk at 824. No target filename literal exists. | not found | `data, state = load_bytes(ap)` (check_reference_map.py:213) |
| `gen_ratification_surface_set.py` | `specification_document_set.json` | Built path full from os.walk(REPO) at 188–202 | other — scans eligible JSON text for cited ratification-surface names and records matched paths and lines at 202–215. The extension list is at 87. No target filename literal exists. | not found as a running guard (940–945 lists it with no invocation, 1393–1395 skips it) | `full = os.path.join(root, fn)` (gen_ratification_surface_set.py:193) |
| `gen_l2_outgoing_population.py` | `l0_l1_outgoing_population.json` | Imports the L0/L1 generator’s functions | other — reuses class loading, document-set loading, section location and term-search code (89–96). It computes the L2 population. The L0/L1 JSON is not opened. | not found as a running guard (911 registers it, 1320–1326 marks it historical, 1388–1392 skips it) | `from gen_l0_l1_outgoing_population import (      # noqa: E402  (path set above)` (gen_l2_outgoing_population.py:89) |
| `gen_l3_outgoing_population.py` | `l0_l1_outgoing_population.json` | Imports the L0/L1 generator’s functions | other — reuses the L0/L1 population helpers at 101–108 to compute the L3 population. A byte rewrite of the L0/L1 JSON does not change those helpers. | yes (927) | `from gen_l0_l1_outgoing_population import (      # noqa: E402  (path set above)` (gen_l3_outgoing_population.py:101) |
| `check_reference_map.py` | `l0_l1_outgoing_population.json` | Built path ap from os.walk(ROOT) at 203–213 | other — reads bytes as text at 136–155 for report-expression counts and coverage. The main routine calls walk at 824. No target filename literal exists. | not found | `data, state = load_bytes(ap)` (check_reference_map.py:213) |
| `gen_ratification_surface_set.py` | `l0_l1_outgoing_population.json` | Built path full from os.walk(REPO) at 188–202 | other — scans eligible JSON text for cited ratification-surface names and records matched paths and lines at 202–215. The extension list is at 87. No target filename literal exists. | not found as a running guard (940–945 lists it with no invocation, 1393–1395 skips it) | `full = os.path.join(root, fn)` (gen_ratification_surface_set.py:193) |
| `check_reference_map.py` | `l3_outgoing_population.json` | Built path ap from os.walk(ROOT) at 203–213 | other — reads bytes as text at 136–155 for report-expression counts and coverage. The main routine calls walk at 824. No target filename literal exists. | not found | `data, state = load_bytes(ap)` (check_reference_map.py:213) |
| `gen_ratification_surface_set.py` | `l3_outgoing_population.json` | Built path full from os.walk(REPO) at 188–202 | other — scans eligible JSON text for cited ratification-surface names and records matched paths and lines at 202–215. The extension list is at 87. No target filename literal exists. | not found as a running guard (940–945 lists it with no invocation, 1393–1395 skips it) | `full = os.path.join(root, fn)` (gen_ratification_surface_set.py:193) |
| `gen_defense_share.py` | `session_start_read_size.json` | Imports gen_session_start_read_size as reader | imports the generator's measurement. Calls claude_md_reading and measure at 394–396 for the spans and ordinary-read denominator. | yes (754) | `import gen_session_start_read_size as reader             # noqa: E402  (path set above)` (gen_defense_share.py:120) |
| `gen_per_session_reading.py` | `session_start_read_size.json` | Imports gen_session_start_read_size as ssr | imports the generator's measurement. Calls measure at 625, then publishes per-member counts and the total at 879–889. | yes (780) | `import gen_session_start_read_size as ssr          # noqa: E402` (gen_per_session_reading.py:158) |
| `gen_per_session_reading.py` | `session_start_read_size.json` | Literal path passed to read | compares against its own output. Compares the committed at_the_tree total to its freshly computed ordinary-read total at 625–630 and stops on a difference. | yes (780) | `committed = json.loads(read("tools/audit/session_start_read_size.json"))` (gen_per_session_reading.py:626) |
| `check_reference_map.py` | `session_start_read_size.json` | Built path ap from os.walk(ROOT) at 203–213 | other — reads bytes as text at 136–155 for report-expression counts and coverage. The main routine calls walk at 824. No target filename literal exists. | not found | `data, state = load_bytes(ap)` (check_reference_map.py:213) |
| `gen_ratification_surface_set.py` | `session_start_read_size.json` | Built path full from os.walk(REPO) at 188–202 | other — scans eligible JSON text for cited ratification-surface names and records matched paths and lines at 202–215. The extension list is at 87. No target filename literal exists. | not found as a running guard (940–945 lists it with no invocation, 1393–1395 skips it) | `full = os.path.join(root, fn)` (gen_ratification_surface_set.py:193) |
| `gen_per_session_reading.py` | `defense_share.json` | Imports gen_defense_share as defense | imports the generator's measurement and copies values into its own output. Calls defense.build at 850, checks the denominator and publishes totals and per-span values at 922–929. It does not open defense_share.json. | yes (780) | `import gen_defense_share as defense                # noqa: E402` (gen_per_session_reading.py:159) |
| `check_reference_map.py` | `defense_share.json` | Built path ap from os.walk(ROOT) at 203–213 | other — reads bytes as text at 136–155 for report-expression counts and coverage. The main routine calls walk at 824. No target filename literal exists. | not found | `data, state = load_bytes(ap)` (check_reference_map.py:213) |
| `gen_ratification_surface_set.py` | `defense_share.json` | Built path full from os.walk(REPO) at 188–202 | other — scans eligible JSON text for cited ratification-surface names and records matched paths and lines at 202–215. The extension list is at 87. No target filename literal exists. | not found as a running guard (940–945 lists it with no invocation, 1393–1395 skips it) | `full = os.path.join(root, fn)` (gen_ratification_surface_set.py:193) |
| `check_reference_map.py` | `per_session_reading.json` | Built path ap from os.walk(ROOT) at 203–213 | other — reads bytes as text at 136–155 for report-expression counts and coverage. The main routine calls walk at 824. No target filename literal exists. | not found | `data, state = load_bytes(ap)` (check_reference_map.py:213) |
| `gen_ratification_surface_set.py` | `per_session_reading.json` | Built path full from os.walk(REPO) at 188–202 | other — scans eligible JSON text for cited ratification-surface names and records matched paths and lines at 202–215. The extension list is at 87. No target filename literal exists. | not found as a running guard (940–945 lists it with no invocation, 1393–1395 skips it) | `full = os.path.join(root, fn)` (gen_ratification_surface_set.py:193) |

## Effect of a rewrite

A byte-only rewrite of specification_document_set.json changes the SHA-256 recorded by gen_period_stratum_split.py if the bytes differ. Its population can stay identical while its check becomes stale. The population generators depend on parsed member paths. The per-session reader checks one stored session-start total against its own measurement. The import-only routes trace generator code, so changing only the corresponding JSON does not change those calculations. The two tree scans read the text for references or search counts. Their results depend on the expressions and matching text.

The L2 population is historically pinned by policy: gen_guard_state.py:1320–1326 records why re-deriving and replacing its output would change numbered references. The ratification census has no verify-only invocation in the guard list.

## Matching lines set aside

The six-name search returned 1,055 distinct file/line matches. Of those, 38 are operational evidence in the identified scripts. The remaining 1,017 are listed below. Each line number is one hit. Lines with the same explanation are grouped. Writer references to their own output are included in these counts and excluded from the reader table.

- artifact_inventory.json:6928, 6940, 8289, 8305 — Inventory metadata recording a path and file size.
- changed_paths_defense_authored_ends_task0.json:433 — A saved changed-path entry.
- changed_paths_defense_sizing_second_task0.json:437, 441, 1641 — A saved changed-path entry.
- changed_paths_defense_sizing_task0.json:437 — A saved changed-path entry.
- changed_paths_defense_sizing_third_task0.json:437, 1637 — A saved changed-path entry.
- changed_paths_defense_sizing_third_task1.json:9 — A saved changed-path entry.
- defense_share.json:3, 4, 44 — Recorded JSON data, including names, output fields or provenance. A JSON field does not open a file.
- evidence_pin_membership.json:245, 299, 311 — Recorded JSON data, including names, output fields or provenance. A JSON field does not open a file.
- gen_defense_share.py:15, 495, 497, 499, 602 — Documentation, provenance, field label or explanatory output. The dependency, where present, is counted at its operational code.
- gen_defense_share.py:671 — Status message about an output or the writer’s own check.
- gen_defense_share.py:103, 104, 116 — Writer’s output declaration or usage example.
- gen_derivation_boot_pack.py:10, 144, 4216, 9127 — Documentation or comment naming a precedent or dispatch.
- gen_guard_classification.py:166, 167, 168, 435, 436, 826, 827, 842, 845, 846, 847, 851 — Authored classification or explanation for a generator. It does not read the generator’s JSON.
- gen_guard_state.py:209, 228, 735, 748, 754, 757, 774, 780, 907, 911, 922, 927, 1318, 1320 — Guard registration, historical disposition or explanatory text. A delegated check belongs to the invoked script.
- gen_l0_l1_outgoing_population.py:37, 91, 93, 295, 485 — Documentation, provenance, field label or explanatory output. The dependency, where present, is counted at its operational code.
- gen_l0_l1_outgoing_population.py:602, 606, 608 — Status message about an output or the writer’s own check.
- gen_l0_l1_outgoing_population.py:305, 310 — Validation error message in an already counted loader.
- gen_l0_l1_outgoing_population.py:57, 58, 69 — Writer’s output declaration or usage example.
- gen_l2_outgoing_population.py:5, 45, 112, 114, 786, 789, 790, 823, 826 — Documentation, provenance, field label or explanatory output. The dependency, where present, is counted at its operational code.
- gen_l2_outgoing_population.py:925, 929, 931 — Status message about an output or the writer’s own check.
- gen_l2_outgoing_population.py:66, 67, 78 — Writer’s output declaration or usage example.
- gen_l3_outgoing_population.py:7, 54, 56, 138, 140, 253, 754, 757, 758, 761, 798, 801 — Documentation, provenance, field label or explanatory output. The dependency, where present, is counted at its operational code.
- gen_l3_outgoing_population.py:99, 109 — Import of L2 helpers, outside the six target generators.
- gen_l3_outgoing_population.py:897, 901, 903 — Status message about an output or the writer’s own check.
- gen_l3_outgoing_population.py:79, 80, 90 — Writer’s output declaration or usage example.
- gen_per_session_reading.py:6, 9, 26, 42, 45, 78, 81, 84, 864, 865, 867, 878, 880, 881, 913, 923, 980 — Documentation, provenance, field label or explanatory output. The dependency, where present, is counted at its operational code.
- gen_per_session_reading.py:973 — Status message about an output or the writer’s own check.
- gen_per_session_reading.py:126, 127, 142 — Writer’s output declaration or usage example.
- gen_period_stratum_split.py:146 — Documentation, provenance, field label or explanatory output. The dependency, where present, is counted at its operational code.
- gen_session_start_read_size.py:678 — Documentation, provenance, field label or explanatory output. The dependency, where present, is counted at its operational code.
- gen_session_start_read_size.py:758 — Status message about an output or the writer’s own check.
- gen_session_start_read_size.py:105, 106, 119 — Writer’s output declaration or usage example.
- gen_specification_document_set.py:982, 983 — Documentation, provenance, field label or explanatory output. The dependency, where present, is counted at its operational code.
- gen_specification_document_set.py:1070 — Field written by the target’s own generator.
- gen_specification_document_set.py:1117 — Status message about an output or the writer’s own check.
- gen_specification_document_set.py:92, 93, 111 — Writer’s output declaration or usage example.
- gen_status_batch_bound.py:243, 260, 281, 604, 646, 670, 1362, 1411, 1440, 2343, 2375, 2391, 2453, 2523, 2525, 2527, 2625, 2627, 2629, 2718, 2720, 2721, 2722, 2723, 2725, 2736, 2738, 2740, 2773, 2775, 2880, 2882, 3005, 3007, 3009, 3011, 3029, 3031, 3065, 3067, 3070, 3104, 3199, 3302, 3305 — Comment recounting an earlier dispatch.
- gen_status_batch_bound.py:3617, 3623, 3625, 3631, 3633, 3643, 3721, 3727, 3833, 3839, 3957, 3961, 3963, 3967, 3981, 3987 — Historical dispatch metadata in the batch record.
- guard_classification.json:613, 615, 629, 631 — Stored guard registration, classification or explanation.
- guard_state.json:54, 68, 69, 71, 73, 86, 88, 184, 656, 672, 679, 1168, 1208, 1231, 1234, 1359, 1366 — Stored guard registration, classification or explanation.
- l0_l1_outgoing_population.json:7, 8, 263, 271, 2389, 2449, 2749, 2983, 3012, 3294, 3342, 3408, 3594, 3918, 3954, 3995, 4018, 4047, 4082, 4160, 4183, 4248, 4271, 4300, 4672, 4966, 4989, 5043, 5091, 5108, 5354, 5377, 5413, 5587, 5719, 5814, 5868, 5981, 5998, 6057, 6243, 6477, 6542, 6770, 6787, 6823, 7075, 7164, 7172, 7195, 7212, 7247, 7294, 7354, 7371, 7388, 7436, 7489, 7525, 7566, 7614, 7746, 7859, 7876, 7942, 8014, 8055, 8192, 8342, 8474, 8552, 8588, 8617, 8719, 9073, 9253, 9703, 10291, 10975, 11100, 11250, 11315, 11993, 12118, 12430, 13168, 13264, 13300, 13510, 13575, 13610, 13645, 13813, 13873, 13921, 13956, 13991, 14045, 14153, 14207, 14681, 14759, 14987, 15107, 15227, 15268, 15285, 15339, 15368, 15416, 15446, 15488, 15577, 15643, 15720, 15743, 15971, 16295, 16625, 16697, 16756, 16773, 16850, 17024, 17108, 17125, 17226, 17243, 17260, 17397, 17733, 17750, 17828, 17845, 17899, 17916, 18420, 18473, 18496, 18622, 18639, 18656, 18722, 18757, 18823, 18864, 19026, 19043, 19085, 19193, 19294, 19486, 19527, 19586, 19603, 19644, 19890, 19920, 19962, 19998, 20046, 20100, 20154, 20196, 20328, 20376, 20393, 20471, 20512, 20536, 20553, 20601, 20643, 20805, 20835, 21069, 21092, 21326, 21386, 21440, 21476, 21572, 21589, 21612 — Saved population fields, membership flags or provenance.
- l2_outgoing_population.json:5, 7, 9, 10, 74, 83, 92, 101, 110, 119, 128, 137, 146, 155, 164, 173, 182, 191, 200, 209, 218, 227, 236, 245, 254, 263, 272, 281, 290, 299, 308, 317, 326, 335, 344, 353, 362, 371, 380, 389, 398, 407, 416, 425, 434, 443, 452, 465, 476, 489, 500, 511, 522, 533, 544, 555, 566, 577, 588, 599, 610, 621, 632, 643, 654, 665, 728, 729, 810, 11873, 12537, 12841, 13750, 13864, 14503, 15307, 15601, 17235, 19064, 21688, 22812, 26736, 28355, 28864, 29368, 31017, 31201, 31435, 31839, 32148, 33082, 34656, 35255, 35384, 37913, 38052, 38575, 39242, 39303, 40132, 40163, 40248, 40393, 40688, 41901, 41980, 42029, 42078, 42151, 42188, 42249, 42292, 42395, 42714, 42751, 42842, 42999, 43198, 43241, 45720, 47239, 47348, 47583, 47650, 47687, 47748, 47917, 48122, 48267, 48298, 48329, 48354, 48523, 48554, 48621, 49048, 49667, 49746, 49819, 49892, 50475, 50650, 50699, 50814, 50863, 50984, 51057, 51148, 51287, 51372, 51451, 51680, 51927, 52228, 52439, 52602, 52735, 52904, 53151, 53254, 53297, 53334, 53545, 53828, 54387, 54616, 54791, 54912, 55105, 55610, 55677, 55852, 56009, 56076, 56143, 56192, 56343, 56476, 56579, 56904, 57133, 57476, 57795, 58114, 58145, 58164, 58447, 58514, 58551, 58690, 58733, 58956, 59011, 59174, 59241, 59260, 59519, 59610, 59653, 59834, 60057, 60226, 60329, 60516, 60535, 60584, 60663, 60946, 61019, 61098, 61117, 61436, 61773, 61846, 61889, 61998, 62053, 62186, 62271, 62302, 62441, 62538, 62869, 63500, 63519, 63628, 63959, 64002, 64021, 64466, 64545, 64666, 64883, 65328, 65407, 65654, 66075, 66394, 66473, 66582, 66715, 66776, 66969, 66988, 67037, 67110, 67399, 67586, 67941, 68110, 68543, 68634, 68737, 68810, 68847, 68890, 68987, 69204, 69505, 69626, 69783, 69814, 70002 — Saved population fields, membership flags or provenance.
- l3_keyword_count_measurement.json:2, 4 — Recorded JSON data, including names, output fields or provenance. A JSON field does not open a file.
- l3_outgoing_population.json:5, 7, 14, 15, 103, 112, 121, 130, 139, 148, 157, 166, 175, 184, 193, 202, 211, 220, 229, 238, 247, 256, 265, 274, 283, 292, 301, 313, 326, 337, 348, 359, 370, 381, 392, 403, 414, 425, 477, 478, 540, 6436, 6480, 6709, 7168, 7252, 7381, 7660, 7779, 7978, 8247, 8731, 9265, 11789, 13738, 13812, 13946, 15170, 15199, 15423, 15612, 16046, 16520, 17174, 17828, 17957, 19011, 19126, 19259, 19674, 19711, 20084, 20103, 20134, 20219, 20490, 20665, 20762, 20781, 20818, 20891, 20952, 20977, 21110, 21279, 21334, 21359, 21402, 21595, 21842, 21999, 22030, 22073, 22104, 22189, 22214, 22395, 22414, 22433, 22452, 22471, 22514, 22677, 22708, 22727, 23016, 23197, 23282, 23319, 23410, 23453, 23520, 23569, 23594, 23667, 23704, 23777, 23874, 24055, 24110, 24183, 24220, 24275, 24294, 24319, 24344, 24393, 24412, 24431, 24462, 24799, 24908, 25383, 25402, 25433, 25476, 25513, 25580, 25641, 25666, 25889, 26058, 26323, 26498, 26679, 26944, 26963, 26994, 27145, 27170, 27195, 27214, 27407, 27456, 27511, 27542, 27573, 27730, 27839, 27870, 27913, 27938, 27957, 27982, 28055, 28116, 28141, 28220, 28413, 28510, 28613, 28662, 28681, 28742, 28767, 28864, 28889, 29148, 29173, 29270, 29439, 29488, 29507, 29724, 29767, 29828, 29847, 29872, 29927, 30030, 30049, 30224, 30285, 30346, 30449, 30492, 30547, 30572, 30621, 30892, 30935, 31002, 31153, 31280, 31347, 31492, 31535, 31644, 31675, 31706, 31899, 32008, 32105, 32166, 32377, 32414, 32512, 32996 — Saved population fields, membership flags or provenance.
- per_session_reading.json:3, 4, 13, 15, 1288, 1290, 1483, 3818 — Recorded JSON data, including names, output fields or provenance. A JSON field does not open a file.
- period_stratum_split.json:2272, 2274, 2275, 2374, 2375 — Recorded JSON data, including names, output fields or provenance. A JSON field does not open a file.
- recognizer_establishment_sort.json:150, 153, 2735, 2736 — Recorded JSON data, including names, output fields or provenance. A JSON field does not open a file.
- reference_map_check.json:2450, 2453, 2461, 2464, 2472, 2475, 2483, 2486, 2540, 2725, 2728, 2736, 2739, 3308, 3311, 3319, 3322, 3464, 3480, 3496, 3504, 3712, 3728, 3744, 3752, 7794, 8218, 8282, 8612, 8620, 8628, 8636, 9564, 9572, 12412, 13140, 13500, 13772, 13860, 14004, 14020, 14746, 14754, 14786, 15770, 16770, 16778, 16786, 16826, 17122, 20346, 20386, 21234, 21266, 21450, 21466, 21634, 21818, 24044, 24068, 24100, 24108, 26244, 28124, 28132, 28140, 28148, 28484, 32644, 32756, 34524, 34812, 34836, 34924, 35108, 35140, 37158, 37198, 37206, 37214, 40454, 40470, 40478, 40486, 40822, 47078, 48398, 48838, 48878, 49142, 49278, 49374 — Stored reference-map evidence, including paths, code excerpts and report counts.
- session_start_read_size.json:3 — Recorded JSON data, including names, output fields or provenance. A JSON field does not open a file.
- specification_document_set.json:5, 6, 2149 — Recorded JSON data, including names, output fields or provenance. A JSON field does not open a file.
- status_batch_bound.json:314, 320, 322, 326, 328, 334, 404, 412, 572, 580, 758, 764, 766, 772, 794, 802 — Recorded JSON data, including names, output fields or provenance. A JSON field does not open a file.

## Repeat the search

From either directory, search the full C:\s\MS\tools tree with ripgrep in fixed-string, case-sensitive, line-number mode. Include hidden and ignored files, with the normal binary-file exclusion. First use the glob *.py and then its complement !*.py. Pass each of the following strings as its own -e argument. A line matching several strings counts once.

- `specification_document_set.json`
- `specification_document_set`
- `tools/audit/specification_document_set.json`
- `tools\audit\specification_document_set.json`
- `gen_specification_document_set`
- `l0_l1_outgoing_population.json`
- `l0_l1_outgoing_population`
- `tools/audit/l0_l1_outgoing_population.json`
- `tools\audit\l0_l1_outgoing_population.json`
- `gen_l0_l1_outgoing_population`
- `l3_outgoing_population.json`
- `l3_outgoing_population`
- `tools/audit/l3_outgoing_population.json`
- `tools\audit\l3_outgoing_population.json`
- `gen_l3_outgoing_population`
- `session_start_read_size.json`
- `session_start_read_size`
- `tools/audit/session_start_read_size.json`
- `tools\audit\session_start_read_size.json`
- `gen_session_start_read_size`
- `defense_share.json`
- `defense_share`
- `tools/audit/defense_share.json`
- `tools\audit\defense_share.json`
- `gen_defense_share`
- `per_session_reading.json`
- `per_session_reading`
- `tools/audit/per_session_reading.json`
- `tools\audit\per_session_reading.json`
- `gen_per_session_reading`
- `document_set`
- `outgoing_population`
- `read_size`

For the built-path cross-check, follow the constants, imports, JSON loads and use sites in the matching scripts. Search for directory walks (os.walk and rglob) and JSON glob/extension tests. Inspect the root, exclusions and read operation of each plausible scan. For guard status, search gen_guard_state.py for each reading script and follow AUTHORED, HISTORICAL and the invocation loop at 1387–1398. A matching name can be a retired invocation or a tool with no check mode. Tree searches pinned to an earlier commit and path/size inventories do not establish a dependency on the current working file’s contents.

Task 3 complete — 6 files, 8 distinct reading scripts, 21 script/file pairs, 22 access routes, 1,017 matching lines set aside.
