---
name: easy-tier-is-instability-not-underutilization
description: "Easy/medium ML losses are model INSTABILITY (oscillation to floor), not under-utilization; capacity bonus was counterproductive and is now disabled."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
---

**Major strategy reset, 2026-06-13 (from ml3x_153958 forensics).**

The long-held belief that ML loses the easy tier by "under-utilizing" bandwidth (see [[ml-loses-by-underutilization]]) is WRONG. Held-out per-tick forensics on belgium_lte easy traces (17-30 Mbps links):

- ML delivers ~7148 kbps avg, **comparable** to robust_mpc's 9508 and reaches similar top-rung time (e.g. belgium_stable: ML 60% vs robust 58% time at ≥10000). It does NOT under-utilize.
- The killer: ML spends **20-34% of the session pinned at the FLOOR (200/707 kbps)**, vs robust_mpc's 0.8-13.6%. It oscillates 200↔16000: over-reacts to 1-tick trace dips by crashing to the floor, then is slow to recover even as throughput returns to 30 Mbps. QoE v9 (concave ^0.30 quality + switch penalty) punishes this volatility hard.
- robust_mpc (QoE 72) wins by ramping its target SMOOTHLY (1500→3000→6000→10000) and HOLDING — never overshooting, never crashing.

**The teachers are already optimal and stable.** `teacher_clean_easy_top_hold_stable_wifi_easy` holds 6000 kbps for all 120 ticks (0 switches, 0 floor) on a 17 Mbps link. A stable 6000-hold scores ~73 — beats robust_mpc. The model just fits the teachers poorly (rank_acc 0.59-0.69) and oscillates.

**The capacity bonus was counterproductive and is now DISABLED** (dataset_builder.py `apply_clean_state_capacity_bonus` → no-op, v4). It inflated high-rung scores, shifting the chosen action toward the top rung → overshoot + instability → it fought the already-stable teachers. v3 (20.0/1.1) regressed every tier vs v2 (10.0/1.3): easy -15.5→-17.4%, medium -7.7→-21.7%, hard +8.2→+7.3%; rank_acc 0.694→0.588. Updates [[qoe-metric-dependence]].

**Next levers (in priority):** (1) fit the stable teachers better — raise rank_acc above ~0.69 (conflicting scenario-teachers for similar states may cap it; investigate). (2) If the model still oscillates after removing the bonus, a CLEAN uniform downswitch damper in advancedPolicy.js (don't crash multiple rungs on a single-tick dip when buffer is healthy) is a defensible ABR fix — but the file already has 25+ forensic FIX-13..25 patches doing this and failing, so prefer the training-side fix. Hard tier (+7-8%) is the only ML win; it needs +25% which may hit physics ceilings on 0.3-1.6 Mbps traces. See [[final-honest-result]], [[audit-found-fundamental-flaws]].
