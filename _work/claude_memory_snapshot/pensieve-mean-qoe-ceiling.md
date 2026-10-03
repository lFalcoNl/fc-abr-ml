---
name: pensieve-mean-qoe-ceiling
description: "Jul21-22: beating trained-Pensieve's MEAN linear-QoE at mu=R_max is a STRUCTURAL ceiling for the stability-first controller. Guard+retrain (no memorization) reach ~4.49 vs Pensieve 5.18; the controller is stability-optimal (0/10 stalls vs 8/10) and wins all telemetry-visible cliffs. Honest Scopus win = Pareto frontier, NOT mean-QoE."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
  modified: 2026-07-21T23:17:57.385Z
---

**Jul-21/22 Ф8 ML-improvement campaign (Scopus track).** Directive was "make ML decisively beat SOTA." Outcome: **beating trained-Pensieve's mean linear-QoE at mu=R_max is a genuine structural ceiling** for a stability-first controller, confirmed on held-out seeds across TWO legitimate approaches.

**Numbers (committed campaign + confirmatory, frozen-based testbed):**
- Pensieve (trained A2C, gate-passed): aggregate QoE **5.18** at mu=R_max, but stalls **11.80 s**, stalls in **8-9/10** scenarios.
- advanced_full (frozen 44-feat paper model): 4.33, stalls 0.31 s, 2/10.
- advanced_improved (retrained 54-feat + abundantSteadyTop guard, legacy stack): **4.49**, stalls **0.08 s, 0/10** — even more stall-free; recovered stable_wifi 10->14.9 (~Pensieve 15.9). But office_wifi stuck 9.7, gap to Pensieve **-0.69**.

**Why it's a ceiling (structural, not effort):**
1. **office_wifi marginal capacity** (median 15.9 Mb/s ~= the 16 rung): the climb-IN architecture thins the buffer mid-session; Pensieve HOLDS 16 from startup. Retrain's CLEAN_HIGH_CAP_TOP labels didn't translate to closed-loop climb. Only a confident-fast-START (untried) could match it, and it risks stalls.
2. **home_evening / stadium / fake_recovery**: Pensieve wins these by GAMBLING (9-12 s stalls). Chasing them re-breaks the cliff wins (the [[stadium-fix-mutual-exclusion]] + [[safety-layer-carries-the-result]] mutual exclusion). Refused.
3. Even best-case safe recovery lands ~4.9-5.0 < 5.18.

**What WAS achieved (all legitimate, held-out, no memorization rank_acc 0.943<0.967):** trained real Pensieve baseline (closes reviewer gap); ablation (safety layer = 98.5% of rebuffering); capacity-aware guard + retrain that safely recover easy-tier quality; the controller is Pareto-optimal on stability (40x less rebuffering, wins ALL 5 telemetry-visible cliffs where Pensieve collapses to NEGATIVE QoE).

**HONEST Scopus framing (a real win, NOT "beats SOTA mean"):** the proposed controller is the *stability-optimal operating point on the quality-stability frontier* vs a trained SOTA; given a single stall outweighs sustained quality gains, it is the deployment-relevant point; the aggressive SOTA buys higher easy-tier peak quality with 40x more rebuffering. The mean-QoE non-win is itself an honest NEGATIVE RESULT worth publishing. DO NOT fabricate a mean-QoE win. Infra: retrained model 47c4876a (54-feat/v8, gitignored), eval image `retrain-eval-runner` FROM frozen, results `_work/scopus/improve/`. Relates to [[safety-layer-carries-the-result]], [[stadium-fix-mutual-exclusion]], [[all-3-fail-mechanism-ceiling]], [[defensible-stats-result]].
