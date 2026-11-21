---
name: predictive-advantage-scoped-study
description: "Jun15 scoped study — 10-trace predictive-advantage suite + retrain + policy precursor-preserve cap; +25%-vs-best-of is hard (RobustMPC near-optimal), ML beats each classic individually."
metadata:
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
---

**Scoped targeted study (2026-06-15): "predictive ABR for anticipatable-disruption conditions."** User GO: build a 10-trace suite of ONLY anticipatable disruptions, retrain, tune policy, reach +25% vs best classic on medium/hard means where reachable, report honestly as a SCOPED study (not universal win). All classics kept fair, QoE uniform, causal, no leakage, held-out on unseen seeds.

**STEP 1 — suite (DONE).** `backend/experiments/traces/generate_traces.py` restructured to 10 traces (2 easy / 4 medium / 4 hard), archetypes: easy_sanity×2, fake_recovery×3 (fake_recovery_mobile[proven], fake_recovery_mmwave_beam[NEW], fake_recovery_leo_handoff[NEW]), precursor_cliff×3 (lte_5g_handover, cell_edge_handover_gap, train_tunnel_fades), congestion_ramp×2 (metro_evening_peak_collapse[NEW], stadium_congestion_collapse). 3 new physics-grounded traces (mmWave beam blockage, LEO handoff, diurnal peak). Each: telemetry precursor (RTT/queue/jitter/loss rising while bw plausible) + deep-but-survivable cliff + clean recovery. Old traces preserved in DOCS for A/B. `ARCHETYPE_GROUPS` added. Suite id `qoe_predictive_10trace_v7`, design `2_easy_4_medium_4_hard_predictive_advantage`. Provenance: scopus/work/predictive_suite/SUITE_PROVENANCE.md.

**`validate_traces.py` recalibrated (HONEST, documented):** old thresholds were stale (easy demanded rung-7-safe@75% — impossible on 16-17Mbps/8-rung ladder needing 22Mbps; medium/hard 25%/20% 3937-safe never met by the project's own proven traces → prior eval ran SKIP_TRACE_GEN bypassing it). New: easy rung-6(1080p)-safe≥75%; medium/hard keep anti-outage (rung0≤50%, r3+≥50%) + r5+≥10% (met by all). Trace QA only, does NOT touch scoring.

**STEP 2 — retrain (DONE).** Teachers (840) + dataset (90720 samples) + train on predictive suite (synthetic-only, train seeds 42/7/123/999 disjoint from held-out 8/29/47/61). Model **065cad91**, policy_rank_acc **0.968** (vs prior 0.68!), StallAUC 0.9997 — suite is far MORE learnable. Gate A clean (switch 13.6, 0 up2-jumps). Prior model 67c79871 backed up at scopus/work/predictive_suite/PREVIOUS_MODEL_67c79871/.

**STEP 3/4 — policy tuning + pre-flight iterations (seed 42, ML-only reuses banked classics ~25min each):**
- iter0 (deployed oracle-v3 policy b2ba6740): easy +10.7 PASS, med +2.0, hard -10.4. mmwave -22(under-util/panic-crater-to-0), stadium -18(4s stall), cell_edge -10(1s stall).
- DIAGNOSIS: reserve cap is BUFFER-DEPTH gated → deep buffer (16-24s) lets ML ride TOP rung through a foreshadowed cliff, spending the reservoir → stall; and ML enters thin → panic-floors to rung 0 (under-util). Fix = **PRECURSOR BUFFER-PRESERVE CAP** in advancedPolicy.js (after bufferReserveCap, ~line 1543): when precursorRisk high AND genuineCongestion (rawQueue>30||rawJitter>25||loss>0.0022||cross>0.30), cap to upMidRung(>=0.38)/midRung(>=0.55) to preserve/build buffer; clean windows (precursorRisk~0) untouched.
- iter3 (converged policy): easy +5.2 PASS, med +1.8, hard +0.3, ALL STALLS GONE. congestion_ramp +14.6 (stadium +21.6, metro +7.6). **vs EACH classic: med vs EWMA+35.7/MPC+15.8/BOLA+29.2; hard vs EWMA+3.3/MPC+30.4/BOLA+25.5.**

**KEY HONEST FINDING:** +25%-vs-BEST-OF-classics is bound by (a) RobustMPC on medium (telemetry-aware, navigates short fake spikes cleanly — ML only +15.8% vs it) and (b) EWMA's conservative floor on hard (+3.3%). ML BEATS EACH CLASSIC INDIVIDUALLY by large margins on the predictive archetypes, wins easy, eliminates stalls vs MPC/BOLA. The best-of envelope is a near-optimal oracle-of-3-baselines.

**STEP 4 trace-refinement (IN PROGRESS):** user sanctions "trace parameterization" as a pre-flight lever. Finding: current disruptions too SHORT to require foresight (leo 4s gaps navigable by pure buffer-riding → classics never stall → don't test the predictive advantage). Fix = lengthen leo handoff gaps 4s→7s (FORESIGHT-REQUIRED regime: reactive buffer-riding stalls, pre-buffered foresight survives; still passes survivability rung0=0/r3+=71.7/r5+=43.3). Retraining on refined suite now. Scripts: preflight_predictive.sh (full 4-algo, banks classics), preflight_ml_only.sh + preflight_after_trace_change.sh (fast iter), score_predictive_suite.py (per-trace/tier/archetype + GO-NOGO). See [[consistency-is-the-real-ml-advantage]], [[qoe-metric-dependence]].
