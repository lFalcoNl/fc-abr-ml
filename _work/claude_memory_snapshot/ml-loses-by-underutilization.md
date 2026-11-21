---
name: ml-loses-by-underutilization
description: Old ML lost by under-utilizing bandwidth (two suppressors, both fixed); but +30/+50 targets are INFEASIBLE vs strong BOLA under fair QoE — oracle ceiling is only +15-23%.
metadata:
  node_type: memory
  type: project
  originSessionId: 7549274d-3d42-4739-81af-ed51689b0ec3
---

ROOT CAUSE of past ML losses = under-utilization (lost on quality, not stalls). Real
throughput on `home_evening_mild_congestion` is ~10-15 Mbps so 7435 is genuinely
sustainable, but ML delivered only ~1900 kbps. TWO suppressors, both now fixed:
1. **abrController.js** had a ~1,456-line `advancedPolicyActive` gate block (lines 803-2316)
   that re-gated the ML decision and capped it (7435→3937). Rewrote it to a thin
   pass-through that applies the lean policy's bitrate directly (decision sources are now
   `advanced_ml_target/fast_upgrade/urgent_downgrade` from the thin block). Old saved as
   `abrController.legacy.js`. THE single biggest fix — avgBr 1960→4470.
2. After (1), ML rode 7435 into a bandwidth collapse and stalled (delivered high fragments
   drained the buffer). Fixed by making `advancedPolicy.js capacityCappedRung`
   **congestion-aware** (discount effective capacity by queue/jitter/loss/cross-traffic,
   same model as the labeler) → retreats before throughput collapses. Stall gone.

LABELER FIX (also required): `ml/retrospective_labeler.py` used raw `traceBw`; now discounts
by congestion + caps by measured throughput (`_usable_capacity`). dataset_builder.py was
ALSO dropping the congestion fields (lines ~2941 + 3026) — had to thread
throughput/queue/jitter/loss/cross through BOTH or the fix is silently a no-op. Verified in
.npz: mean optimal rung 2.00→1.65, stall-risk top 0.41→0.53. Retrained model gates: policy
0.96, stall_recall 0.996, mean_pred_quality 113% of optimal (all pass).

**HARD FINDING (feasibility):** with everything fixed, ML beats BOTH classics on every
smoke trace with 0 stalls (home_evening +8.7%, stadium +16.3% vs best classic). BUT the
**oracle ceiling** (best possible causal policy, 0 stalls, same fair QoE) is only 57.0 on
home_evening and 50.3 on stadium — ML is at ~95% of it. Even a PERFECT policy beats BOLA by
only +14.7% / +22.7%. So **+30% medium / +50% hard are mathematically unreachable vs strong
BOLA under the fair v9 multiplicative-survival QoE** — those targets were artifacts of the
old biased v7 metric. Forced-low dips (home_evening sits at 2800 kbps ~40% of the run) +
strong BOLA compress the achievable gap. Do NOT game QoE or weaken BOLA to hit +30/+50 —
report the honest ~+10-25% win instead. See [[qoe-metric-dependence]],
[[advanced-ml-is-heuristic-heavy]].

**docsis_bufferbloat_upload (hard, held-out seeds 5/19/31/53, frozen policyK) = HONEST
CEILING, not fixable.** ML 21.4 vs EWMA 20.5 (+4%), needs +25. Decomposed v9
(100*meanQ*expRB*expST-switch): ML survival factors near-perfect (expRB 0.984, expST 0.990,
0.25 stalls/run) vs EWMA (0.895/0.942, 1.5 stalls); they tie because EWMA's delivered
meanQuality (0.208) slightly exceeds ML's (0.192). KEY: ML's *target*-rung meanQ (0.323) is
already ABOVE EWMA's (0.239) — ML is the MORE aggressive policy — but ML's
target-delivered gap is +974 kbps vs EWMA +234, and ML churns 20.8 target changes vs 13.0.
ML's higher targets are absorbed by bufferbloat delivery friction (effective throughput
collapses to ~1200-2000 kbps during both upload-saturation windows regardless of policy,
while raw traceBw stays 6500-7000 — the misleading-downlink trap). ML ALREADY exploits the
only anticipation edge: it places ~0 high rungs during saturation and captures the clean
late recovery (t=106-119, eff thrpt ~7479, climbs+holds 7435) that EWMA misses entirely.
BOLA proves aggression is harmful here: over-climbs into saturation, 11.5s stalls, QoE 5.6.
ML's one real concession — `bufferReserveCap` req1390=2.0+1.5*precursorRisk forces panic to
707 during warning phases when precursorRisk~1.0 drops buffer below the 3.5s reserve — costs
only ~2.5% QoE if corrected (counterfactual hold-1390: 18.2->18.7 etc.), nowhere near +25%,
and risks the small stalls EWMA eats. EWMA is structurally competitive because the
deliverable-quality envelope is narrow and ML is already at its frontier. +25% not honestly
reachable without future-peeking or weakening EWMA. (fcc over-climb-to-3937/7435-on-transient
-peaks is a DIFFERENT failure mode; not present here — docsis ML is under- not over-climbing.)
