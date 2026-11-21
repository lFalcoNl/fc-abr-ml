# Result-set provenance ledger (DO NOT mix metric/testbed versions in one table)

| dir | date | what | QoE curve | testbed | usable for |
|---|---|---|---|---|---|
| iter2_125207 | Jun11 12:52 | 40-run, iter-2 model, suite v4 ORIGINAL (180s, unbounded blackouts) | OLD blend (log+linear) | 8s buffer, broken floor | history only |
| zerofix_1615 | Jun11 16:15 | 24-run (4 algos x 6 zero-traces), round-1 ML fixes | CALIBRATED 0.30+floor | 24s buffer, 320k floor, 120s | classic baselines for those 6 traces (superseded by full40_0722) |
| mlonly_1709 | Jun11 17:09 | 6 ML-only runs, round-1 fixes | CALIBRATED | same | history (round-2 superseded) |
| fixedtraces_partial_1346 / round2_partial_0111 / full40_0111 | — | partial/aborted runs | mixed | mixed | discard |
| **full40_0722** | **Jun12 07:22** | **40-run, 4 algos x 10 traces, round-2 ML fixes** | **CALIBRATED** | **24s, 320k floor, 120s certified windows** | **current classic baselines + pre-retrain ML reference** |
| iter2_<next> | pending | 40-run with the calibrated-label RETRAINED model | CALIBRATED | same | **goal verdict + paper (if green)** |

PAPER SOURCE (ledger row added by the 2026-07-02 provenance audit): **backend/heldout_isolated** = the isolated
reproducible run of 2026-06-23 (4 algos x 10 scenarios x seeds 8/29/47/61, model 968f1aa80453458e, image
01fa487ab9ba) — the ONLY source of the FINAL_20260617 papers' numbers; scored by scripts/score_linear_qoe.py
-> scopus/heldout_scores.json; exact model+policy pinned in paper_artifacts/; full chain in
backend/heldout_isolated/PROVENANCE.md. FROZEN evidence — never re-run into that directory.

Older roots: backend/results_final_4algo = the OLD 4-rung synthetic-suite study (qoe v9 pre-calibration) — basis of the
fallback paper in snapshots/20260610_pre4k_rebuild; do not mix with the 4K/real-suite study.
Legacy analysis scripts (scripts/loop_compare.py, stats_report.py, playback_experience_score.py, generate_scopus_draft_package.py)
belong to the OLD study; current single source of truth = scripts/score_linear_qoe.py + _work/scripts/isolated_paper_stats.py on backend/heldout_isolated (see PAPER SOURCE row).
