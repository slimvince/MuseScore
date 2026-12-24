"""Run every check mode over the decisions data and the register checks in a worktree.

usage: python run_checks.py <worktree> <out_dir>
Writes one <name>.txt per check (stdout+stderr, exit code on the last line) and summary.txt.
"""
import os, subprocess, sys, time
from pathlib import Path

wt = Path(sys.argv[1])
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8")

checks = [
    ("register_lint", ["tools/audit/register_lint.py"]),
    ("index_status_lint", ["tools/audit/index_status_lint.py", "--check"]),
    ("open_items_split_check", ["tools/open_items_split_check.py"]),
    ("gen_nongating_apparatus_rows", ["tools/audit/gen_nongating_apparatus_rows.py", "--check"]),
    ("size_cap_check", ["tools/audit/size_cap_check.py"]),
    ("gen_decisions_register", ["tools/audit/decisions/gen_decisions_register.py", "--check"]),
    ("gen_cluster_dispositions_verify", ["tools/audit/decisions/gen_cluster_dispositions.py", "--verify"]),
    ("gen_cluster_dispositions_check", ["tools/audit/decisions/gen_cluster_dispositions.py", "--check"]),
    ("gen_cluster_dispositions_producible", ["tools/audit/decisions/gen_cluster_dispositions.py", "--producible"]),
]
more = """tools/audit/claude_md_rule_triage.py
tools/audit/decisions/apply_residue_discard.py
tools/audit/decisions/apply_soft_discard.py
tools/audit/decisions/gen_home_classification.py
tools/audit/decisions/gen_live_prohibition_pointers.py
tools/audit/decisions/gen_outstanding_delegations.py
tools/audit/decisions/gen_phase1m_measurements.py
tools/audit/decisions/gen_phase1n_reading_regime.py
tools/audit/decisions/gen_phase1p_delegation_bar.py
tools/audit/decisions/gen_phase1w_legacy_verification.py
tools/audit/decisions/gen_r1_superseded_reach.py
tools/audit/decisions/gen_reads1_yield.py
tools/audit/decisions/gen_reads2_yield.py
tools/audit/decisions/gen_reads3_yield.py
tools/audit/decisions/gen_reads4_oi326_application.py
tools/audit/decisions/gen_reads4_yield.py
tools/audit/decisions/gen_reads5_repack.py
tools/audit/decisions/gen_reads5_yield.py
tools/audit/decisions/gen_reads6_yield.py
tools/audit/decisions/gen_retired_subject_moves.py
tools/audit/decisions/reaim_home_anchors.py
tools/audit/gen_census_movement_classification.py
tools/audit/gen_deciding_act_recovery.py
tools/audit/gen_decisions_filter.py
tools/audit/gen_derivation_boot_pack.py
tools/audit/gen_discard_reach_split.py
tools/audit/gen_doc_change_candidates.py
tools/audit/gen_filing_convention_application.py
tools/audit/gen_governing_surface_readers.py
tools/audit/gen_governing_surface_split.py
tools/audit/gen_l2_outgoing_population.py
tools/audit/gen_l2_withheld_documents.py
tools/audit/gen_l3_outgoing_population.py
tools/audit/gen_phase1_completion_inventory.py
tools/audit/gen_post_split_archive.py
tools/audit/gen_ratified_document_check.py
tools/audit/gen_retirement_census_movement.py
tools/audit/gen_rulings_sort.py
tools/audit/gen_sole_carrier_subclass.py
tools/audit/process_check.py
tools/audit/shell_read_guard.py""".split()
for p in more:
    checks.append((Path(p).stem + "_check", [p, "--check"]))

summary = []
for name, argv in checks:
    t0 = time.time()
    try:
        r = subprocess.run([sys.executable] + argv, cwd=wt, env=env, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=900,
                           stdin=subprocess.DEVNULL)
        text = (r.stdout or "") + (r.stderr or "")
        code = r.returncode
    except subprocess.TimeoutExpired:
        text, code = "TIMEOUT", "timeout"
    dt = time.time() - t0
    (out / f"{name}.txt").write_text(text + f"\nexit:{code}\n", encoding="utf-8")
    summary.append(f"{name}\texit:{code}\t{dt:.1f}s")
    print(summary[-1], flush=True)
(out / "summary.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")
