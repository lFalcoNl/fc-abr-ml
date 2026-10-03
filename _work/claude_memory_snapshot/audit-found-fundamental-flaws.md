---
name: audit-found-fundamental-flaws
description: "Adversarial Scopus audit (Jun 9) — the ML \"win\" is largely a setup artifact; not publishable as-is"
metadata: 
  node_type: memory
  type: project
  originSessionId: 1f6d04fc-f11e-4474-bf40-a8376d372743
---

An 8-agent adversarial peer-review audit (workflow wn8xt7bsf) returned
**needs_major_revision**; 5/7 reviewers said reject/major. The "ML wins all 12"
headline is largely an artifact of the experimental setup, not a real algorithmic
advantage. THREE FATAL design issues (not fixable by reporting):

1. **Runtime oracle leakage** — advancedPolicy.decide() reads ground-truth
   `queue_delay_ms/jitter_ms/packet_loss/cross_traffic` straight from the trace
   sample (via abrController.js), noise-free, while EWMA/BOLA are denied those
   fields. capacityCappedRung re-derives the loader's exact shaping constants. The
   margin concentrates exactly where those leaked signals lead the bandwidth drop.
   (No FUTURE look-ahead — present tick only — but asymmetric present-tick oracle.)
2. **Traces engineered to favor it** — generate_traces.py comments admit calibrating
   to "keep apparent capacity high during warnings" so throughput-only baselines stay
   blind while RTT/queue/loss rise. Circular benchmark.
3. **Cosmetic seed split** — cliff/precursor events hardcoded at fixed time-ticks; all
   seeds (train/tune/held-out) share an identical event timeline (bw differs 0.4-0.6%).
   No distribution shift; tuning-seeds ≈ test-set.

Fixable reporting issues: win is metric-dependent (v9 +16.7% suite → avgQoe +2.1%,
sign flips 6/12; Pensieve-linear ML loses 4/12); "wins all 12" false even under v9
(lte_5g -4%, fcc -34.5%); BOLA mis-parameterized (rebuffers MORE than EWMA → absurd
+9802% margins); no inferential stats (n=4, per-trace significance impossible; stadium
CI crosses 0); false claims ("byte-identical qoe.py", frozen-policy timestamp,
"no test-set tuning" vs trace-named fixes).

Salvageable: QoE fn is algorithm-agnostic (no per-policy branching); no future
look-ahead; EWMA fair (best classic 9/12); across-trace paired test under v9 reaches
t(11)=2.87, p≈0.034; all per-seed JSONs retained (stats computable w/o re-running).

**Why:** publishing as-is risks rejection or retraction. **How to apply:** the strong
legit claim requires fixing leakage (ML estimates congestion from observed download
behavior, or level inputs across all algos + ablate), REAL traces (FCC/Norway-HSDPA/
Puffer/Lumos5G) with a true train/test split, ≥20 seeds + paired tests/CIs/FDR,
standard Pensieve-linear QoE as primary. Full audit: tasks/wn8xt7bsf.output.
See [[scopus-publishing-goal]] (the win-all goal must be reconciled with this).
