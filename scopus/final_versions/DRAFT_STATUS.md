# STATUS (updated 2026-06-12): ALL current files in this folder are STALE drafts

The two *_DRAFT_tuning-seeds.docx + AUDIT_REPORT.md + ML_IMPROVEMENT_PLAN.md + charts/ were built on 2026-06-10 from the
OLD 4-rung synthetic-suite study (tuning seeds, pre-calibration metric). Since then the project moved to the
144p-4K ladder + real-trace held-out suite v4 (120s certified windows, bounded blackouts, 24s buffer, calibrated QoE
bands easy~90 / medium 30-60 / hard 10-30, no-zero floor).

The FINAL paper will be regenerated from the goal-verdict run recorded in backend/heldout_results_SAFE (see its README
ledger) via: scripts/paper_metrics.py <dir> -> scripts/paper_charts.py <dir> -> scripts/build_final_paper.py.
Keep these drafts only as structure/prose reference.
