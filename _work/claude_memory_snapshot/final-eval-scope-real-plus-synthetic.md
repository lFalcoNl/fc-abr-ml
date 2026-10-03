---
name: final-eval-scope-real-plus-synthetic
description: User directive Jun25 — final eval/paper must compare advanced_full vs the 3 classics on BOTH the real held-out suite AND the synthetic suite.
metadata: 
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
---

User directive (Jun25): the headline comparison must cover **both** suites, in this order:
1. **Real held-out suite** (`backend/experiments/traces/heldout_suite/`, 10 recording-disjoint real traces) — the honest generalization test; the PRIMARY bar. advanced_full must win here first.
2. **Synthetic suite** (the controlled scenario profiles: stable/office wifi, fake_recovery, stadium, starlink, 3g/lte fades, etc.) — ADD this comparison AFTER the real win, so the paper shows both honest generalization AND controlled-trap behavior.

Roster is fixed at advanced_full + 3 classics (ewma_throughput, bola, robust_mpc_tel) per the Jun25 "only advanced full and classics" directive. Run both suites through the same fair roster + same metric (v9 survival primary; linear QoE as the cited cross-check).

**MULTI-SEED + FULLY DEFENSIBLE (user, Jun26) — non-negotiable for the paper:** the FINAL results must be (a) MULTI-SEED on the synthetic suite (headline train-disjoint seeds {8,29,47,61}; single-seed is iteration-only, never a paper number); (b) DEFENSIBLE — no oracle leakage, isolated-reproducible via docker-compose.isolated.yml + committed scorer, train/val/test seed disjointness enforced; (c) STATISTICALLY VALIDATED — paired Wilcoxon + BH-FDR + 95% CIs across seeds (stats_report.py); (d) the WIN expressed as Pareto dominance (>=bitrate AND <=stall, ideally 0 stall). NOTE: the real held-out traces are deterministic recordings — seeds don't vary them, so multi-seed robustness comes from the SYNTHETIC suite; the real suite is the single-run generalization check. Workflow: iterate FAST on single-seed real to FIX the ML, then run the full multi-seed + stats eval for the paper numbers. Reason: the old "wins near 100%" was synthetic-only + tuned; real held-out is what proves it generalizes, and showing BOTH is far more convincing than either alone. See [[realsuite-eval-runner]] (real runner) and [[predictive-advantage-scoped-study]] / [[heldout-suite-for-paper]] (synthetic suites). Relates to [[final-honest-result]], [[audit-found-fundamental-flaws]].
