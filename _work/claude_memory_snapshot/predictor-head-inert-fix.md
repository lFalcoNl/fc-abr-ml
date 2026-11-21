---
name: predictor-head-inert-fix
description: "Jun25 — the LSTM predictor (foresight) head was inert + unused by the policy; fixed the broken loss so anticipation can be model-driven, not gate-driven."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
---

The 5-head LSTM's PREDICTOR head (future_drop_flag / future_recovery_flag — the "foresight" weapon) was **inert and never consumed**. Confirmed Jun25 by replaying the ONNX: drop_flag spread 0.085, **AUC<0.5** (below chance, slightly inverted — a maxed "collapse imminent" window gave LOWER P(drop) than a calm one). And `advancedPolicy.js` has **zero** references to `output.future`/`collapseRisk` — the "anticipation" was a hand-built `precursorRisk` heuristic (raw RTT/tp trends), NOT the model. This is the audit's "gates do the work" at the deepest level.

**Root cause** (train_models.py): all 6 predictor targets shared ONE `smooth_l1_loss` — L1 regression on the two BINARY flags, no class weighting, diluted 1/6. With drop base-rate ~26% it collapsed to the mean (reported collapse_acc 0.87 was a base-rate artifact). The LABEL is good (dataset_builder ~3585: future_drop=1 when tp 8 steps ahead < 0.72× next-step tp, ~8s foresight); the LOSS wasted it.

**Fix implemented Jun25** — note TWO separate loss sites, easy to fix only one: the TRAINING loop (~1634, vars pred_future/future, batch_sample_weights, 20/24-sp indent) AND validation `evaluate()` (~856, vars future/future_targets, normalized_weights). (1) `forward()` now sigmoids future dims 4-5 so flags ∈ (0,1) consistently for train/metrics/ONNX export (no mlRuntime change). (2) split predictor loss — smooth_l1 on regression dims 0-3 (keeps PREDICTOR_COEF=0.26) + a SEPARATE `weighted_bce` flag term, PREDICTOR_POS_WEIGHT=2.85, PREDICTOR_FLAG_COEF=2.0 (both env-tunable). (3) added `drop_auc` (Mann-Whitney) to per-epoch log + best_metrics so a dead head can't ship silently.

**Next**: retrain on optimal-blend with the fix → verify drop_auc climbs toward ~0.9 → then the predictor-DRIVEN policy (design from subagent a0f592c): model foresight (fused with precursor telemetry as a safe floor) tightens the stall-veto + anticipatory buffer-bank, dissolving the FIX-13..9z gate stack (advancedPolicy.js ~1301-2369); advanced_model_only then becomes the pure model decision. Ship Step A (anticipation) + D (stall-veto floor) first; enable Step B (utilization climb) only after AUC clears — it is the historically stall-prone piece ([[stadium-fix-mutual-exclusion]]). Relates to [[advanced-ml-is-heuristic-heavy]], [[volatility-cap-stallgate-win]], [[robustmpc-lookahead-teacher]], [[realsuite-eval-runner]].
