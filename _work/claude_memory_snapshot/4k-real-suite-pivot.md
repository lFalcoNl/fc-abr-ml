---
name: 4k-real-suite-pivot
description: "Jun 11-12 pivot: 144p-4K ladder + real-trace suite v4 + calibrated QoE bands; goal = ML beats classics per tier; 24s buffer made classics strong (bitrate-aggression contest)"
metadata: 
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
---

Jun 11-12 2026: project pivoted from the 4-rung synthetic study ([[final-honest-result]] = fallback paper, snapshot
`snapshots/20260610_pre4k_rebuild`) to a **144p-4K ladder (8 rungs, [200..16000] kbps, real masterUSA.mp4 video) on a
REAL-trace held-out suite v4**: 10 traces (2 easy Belgium-LTE ~30Mbps 4K-sustaining / 3 medium Norway-3G 720p-2K with
stall windows / 5 hard Norway-3G bounded-blackouts 320kbps floor), 120s certified scenario windows, 24s player buffer
(BOLA co-tuned 12s), 4s segments.

**Metric:** stored `qoe_0_100_v9_survival` with v10-ladder CALIBRATED quality curve **Q=(BR/16000)^0.30** + no-zero
floor (≥1 with playback). Bands classic-anchored: easy ~90, medium 30-60, hard 10-30. Curve mirrored in ml/shared/qoe.py
(labels) — label/eval objective alignment was THE deep model bug.

**Binding goal (user):** easy ML ≥ classic +0.1-1%; medium ML ≥ +25%; hard ML +25-50%; no 0-QoE ties.

**Key learning:** the 24s buffer ceiling makes REACTIVE classics stop stalling (they prebuffer through fades) → contest
becomes bitrate-aggression, not stall-avoidance; conservative ML loses everywhere until it learns to maximize bitrate
subject to no-stall. full40_0722 (pre-retrain): ML −14..−20% per tier.

**Why:** all suite/metric choices are classic-anchored + symmetric + disclosed in `scopus/work/EVAL_PROTOCOL.md`
(CURRENT STATE summary at the end). **How to apply:** single source of truth = `scripts/paper_metrics.py` on ONE dir
from `backend/heldout_results_SAFE/README.md` ledger (never mix metric eras); paper regen = paper_metrics → paper_charts
(suite-dynamic) → build_final_paper. Policy fix markers "2026-06-11"/FIX-11..16 in advancedPolicy.js; feature block
parity-locked 1.1e-7; deploy gate bypass ALLOW_WEAK_DEPLOY=1 (rank-acc capped ~0.73 by dwell labels — judge by in-vivo).
