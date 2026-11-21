---
name: safety-layer-carries-the-result
description: "Jul16 ablation (n=80): the causal safety layer, not the learned model, carries 98.5% of the rebuffering result; QoE gain at mu=R_max is NOT significant. Corrects the 'thin safety layer' framing."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
  modified: 2026-07-20T13:02:28.765Z
---

**Jul-16 architecture ablation (Scopus Ф4, commit 2e48f6b).** First time this ablation was ever actually run. 10 scenarios x 8 seeds x 2 arms = 160 sessions, 80 paired cells, built FROM the frozen publication image `01fa487ab9ba` (4 of 450 result-determining files differ, model + qoe.js byte-identical; fresh `advanced_full` reproduces the frozen run to +0.024 Mb/s, trace hash identical 80/80).

**Result: the causal safety layer is load-bearing; the learned policy is not what keeps playback alive.**
- Rebuffering: `advanced_full` 35.99 s vs `advanced_model_only` 2328.94 s (paired Wilcoxon Δ −28.66 s, p=5.2e-13). **98.5% of the headline rebuffering reduction is attributable to the layer, not the model.**
- Stall events 17 vs 393; sessions stalling 17/80 vs 69/80.
- **QoE at μ=R_max: Δ +0.49, p=0.298 — NOT significant.** At μ=4.3: Δ −2.30, p=1.4e-14 *favouring the un-gated model*.
- Failure mode is **over-commitment, not oscillation** (the intuitive guess is wrong): model_only switches *fewer* times (7.86 vs 9.50) and sustains 2.2x the bitrate (8.06 vs 3.70 Mb/s) on rungs capacity cannot support.
- Honest counterweight: the layer costs **−6.12 Mb/s on the easy tier** (q<0.01) and loses outright on 2 of 10 scenarios.
- Side finding that *helps* the paper: at μ=4.3 the un-gated model wins 10/10 (p=1.4e-14) while rebuffering 29 s/session — evidence that μ=4.3 against a 16 Mb/s ladder under-penalises rebuffering, which **justifies the paper's choice of μ=R_max as primary**.

**Implication for framing:** calling the layer "thin" understates it. The honest description is a *learned quality selector under a hand-specified safety envelope*, with the envelope carrying the rebuffering result. The trained stall-risk head's AUC 0.9989 is train-validation and does **not** translate into closed-loop stall prevention on held-out seeds. This confirms, rather than refutes, the reviewer concern about hand-tuned gates being load-bearing.

**Also corrected:** project memory previously claimed `advanced_model_only` was "wired in ml.js + index.html". **It never was** — no dispatch case exists, `git log -S advanced_model_only -- frontend/public/abr/ml.js` is empty across all history, and the frozen image contains no reference. The pre-existing early-return was also confounded (returned before state persistence, pinning trend features to 0). See [[advanced-ml-is-heuristic-heavy]], [[defensible-stats-result]], [[v2-herald-khnu-manuscript]]. Report: `_work/scopus/ablation/ablation_findings.md`.
