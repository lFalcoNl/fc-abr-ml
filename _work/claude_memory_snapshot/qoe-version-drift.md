---
name: qoe-version-drift
description: "Three QoE versions coexist across data/docs/code (v5 published results, v6 in docs, v7 in code+dataset) — a reproducibility hazard."
metadata: 
  node_type: memory
  type: project
  originSessionId: 606c452d-c71d-4758-aaa0-baef7e7143b3
---

QoE objective version is inconsistent across the repo:
- Published evaluation JSONs (scopus_legit_files, scopus_json): `qoe_0_100_v5`
- docs/research_novelty.md: `qoe_0_100_v6_publication`
- Current code backend/experiments/qoe.js + ml/dataset_manifest.json:
  `qoe_0_100_v7_balanced_opportunity`

So the deployed model (frontend/public/models/v1, v7-trained 2026-06-05) and the
current code emit v7, but the paper's tables use v5 numbers. Re-running current
code does NOT reproduce the published v5 numbers (verified: under v7, EWMA on
home_evening_mild_congestion seed7 = 8.30 vs ~34 under v5; Advanced margin on
that trace dropped from +79% to +31.5%).

**Why:** The paper is not reproducible from current code as-is. **How to apply:**
Pin ONE QoE version, regenerate the full 120-file matrix under it, and re-derive
all charts/tables. See [[qoe-metric-dependence]].
