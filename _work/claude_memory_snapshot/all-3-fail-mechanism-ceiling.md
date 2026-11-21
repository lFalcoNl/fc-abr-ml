---
name: all-3-fail-mechanism-ceiling
description: "Jun15 DEFINITIVE — ML beats ALL 3 classics (+15% best-of-3) ONLY on throughput-traps (drained buffer + chased misleading burst -> stall); telemetry-blind cliffs / oscillation / slow-start do NOT all-3-fail (full-buffer protection)."
metadata:
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
---

**DEFINITIVE MECHANISM FINDING (2026-06-15, seed-42 1-seed, current model 54e4fef7 + precursor-preserve policy, NO retrain).** Goal was: every medium/hard scenario beats best-of-3 by >=15%. Built 6 new "all-3-fail" traces. RESULT: ALL 6 FAILED; only the 2 throughput-traps (fake_recovery_mobile +18.8%, stadium +17.3%) pass. Folder: backend/final_results_all3fail_seed42 (40 files, 2/8 med-hard pass).

**Per-scenario (seed42, ML vs best-of-3 v9):** fake_recovery_mobile +18.8 PASS · stadium +17.3 PASS · competing_flow_buildup +1.7 · slow_start_overshoot -25.3 (EWMA conservatism survives; MPC/BOLA stall 16/19s but EWMA 44.5 binds) · wifi_interference_sawtooth -19.8 (classics ride sawtooth fine 46-50, ML oscillates worse) · bufferbloat_blind_cliff -14.4 (MPC/BOLA 55!) · scheduler_starvation_cliff -7.9 · deep_tunnel_blackout -51.1 (BOLA rides buffer 53.4, ML stalls 26.1).

**ROOT CAUSE — why telemetry-blind cliffs do NOT all-3-fail:** the deterministic loader makes delivered goodput = nominal_bw × queue/jitter/loss/cross factors (RTT NOT a factor), so I CAN hold goodput flat-high while RTT/queue ramp (real bufferbloat). BUT during that flat-goodput precursor the classics ride rung 6 and **fill their buffer with high-quality segments**; the cliff is *survivable*, so they **play the buffered rung-6 content through it** (high QoE, no stall) while quietly dropping the fetch rung. ML's pre-buffer trades away quality it never needed -> ML loses. A cliff deep/long enough to exhaust a full 24s buffer also stalls ML (not all-3-fail). **There is NO survivable-cliff window where ML beats a full-buffer classic.**

**The ONLY all-3-fail mechanism = THROUGHPUT-TRAP:** repeated deep drops keep the buffer DRAINED; a misleading recovery (moderate EFFECTIVE goodput — enough to tempt a climb — but terrible jitter/loss telemetry = ML's tell) makes reactive estimators fetch an expensive fragment; the NEXT deep drop catches that in-flight fragment with no cushion -> stall. fake_recovery_mobile nails it (spike: nom 10.4Mbps/jitter176/loss0.034 -> effective ~3.8Mbps; classics chase, ML declines via telemetry). stadium = same (relief bursts chased into recollapse).

**HONEST CEILING:** cannot build 8/8 distinct NON-CLONE all-3-fail scenarios. Only throughput-traps pass, and even those are finicky (mmwave/leo are throughput-traps that FAILED at -10..-22% — short/under-drained). 8 throughput-traps would be structural near-clones of fake_recovery_mobile (violates the no-clones integrity rule). Reported honestly per user "don't fake/loop, report it." Robust deliverable = fake_recovery_mobile (multi-seed +21% on 4 seeds, [[predictive-advantage-scoped-study]]) + stadium (+17% 1-seed) + easy. See [[consistency-is-the-real-ml-advantage]], [[qoe-metric-dependence]] — same recurring truth: ML's genuine edge is stall-avoidance on misleading-recovery/throughput-trap conditions; best-of-3 envelope (EWMA caution + MPC/BOLA buffer-riding) binds everywhere else.

**Reusable assets:** scripts/score_all3fail.py (per-scenario +15% flag), scripts/eval_all3fail.sh (clean-regen + 6-new eval + merge), bw_for_goodput() helper in generate_traces.py (flat-goodput modeling). New traces preserved in generate_traces.py for A/B.
