# FC-ABR 2.0: modern mechanism upgrade for the best-possible publication

Date 2026-07-24. Mandate: best publishing possible, most modern approaches. Decision: NOT a literal
rebuild (same ceiling, discards validated assets). Instead a modern mechanism upgrade on the validated
infrastructure, with the current papers kept as the submittable floor. Style: no em dash, no en dash.

## 0. What we keep (validated assets, non-negotiable)
Isolated reproducible testbed, held-out seed discipline ({7,42,123,999} train/calib; {8,29,47,61,13,37,71,91}
eval), committed scorer, from-scratch Pensieve baseline, exact-DP feasibility bounds, browser HLS.js loop.
These make results believed. FC-ABR 2.0 changes the CONTROLLER and the LEARNED objects, not the evidence base.

## 1. The bottleneck 2.0 must beat (from the data, not a guess)
FC-ABR is the MOST conservative controller in the browser (bitrate 3.38 Mb/s, lowest of six) while being
NO safer than the hand-tuned advanced_full (rebuffer ratio 0.0055 vs 0.0056, tie). The metric-robustness
sweep proved this is not a metric artifact. So the ONLY path to a stronger result is: raise bitrate toward
the safe heuristic WITHOUT adding stalls. Everything below targets that.

## 2. The four modern upgrades (each honest, each held-out-gated)

### U1. Soft bounded-rebuffer certificate (HIGHEST IMPACT, cheapest test)
Generalize the guarantee from stall-freedom (buffer >= 0) to an operator rebuffer-budget: a rung is
certified iff its worst-case buffer trajectory under the LCB stays above a budget floor -B_budget over
horizon H, where B_budget maps to a certified rebuffer-time budget tau with confidence 1 - delta. The
operator SLO becomes (delta, tau). Admits higher rungs (less conservative) at a small, bounded, certified
stall. Novelty: "certified QoE-optimal control under an operator rebuffer-budget SLO" generalizes the
whole framework and subsumes the stall-freedom certificate as tau = 0. Modern lineage: chance-constrained
/ risk-budgeted control. GATE: at some tau > 0, held-out seed-999 QoE@16 rises toward advanced_full while
empirical rebuffer stays <= tau at coverage 1 - delta.

### U2. Constrained / safe RL in-set selector (HIGHEST NOVELTY for the ML claim)
Replace greedy-top-rung with a small learned policy that picks the rung maximizing QoE + smoothness +
buffer-health WITHIN the certified-safe set (a hard action mask). The guarantee is preserved by
construction (action always in the safe set); the learned selector only improves quality/smoothness.
Framing: "constrained RL with an online conformal certificate as the feasible set" (safe-RL / shielded-RL,
current). This is the honest way to add real learned decisions and it directly answers "make the ML
smarter". RISK: trades the current paper's "no learned selector / non-overfittable" selling point, so it
must be gated hard on held-out (no eval-seed leakage) and reported with the tradeoff stated. GATE: held-out
QoE up vs greedy at equal safety, with anti-overfit disjoint-seed check.

### U3. Tighter LCB via a modern predictor + adaptive conformal (MEDIUM, low risk)
Replace the quantile-MLP with a small temporal model (GRU or tiny Transformer) over the cross-layer
telemetry, and calibrate with adaptive conformal inference under distribution shift (Gibbs-Candes) so the
LCB is tight on predictable segments and loose only where genuinely uncertain. Lower-variance LCB -> higher
certified rungs at equal coverage -> less conservatism on abundant/medium links. GATE: held-out coverage
still >= 1 - delta AND mean certified rung up vs the current LCB.

### U4. Causal sim-to-real bridge (attacks the paper's honest weakness directly)
Learn a counterfactual correction (CausalSim lineage) from paired sim/browser logs so the browser
certificate need not over-deflate. Targets the 94% -> 53% bitrate collapse. Hardest; do only if U1 to U3
land. GATE: browser bitrate up at held-out equal safety.

## 3. Execution order (cheapest, highest-leverage first; each gates the next)
Phase 2A (sim, days): U1 soft certificate + U2 constrained selector, prototyped and gated on held-out
  seed 999. This is the make-or-break signal.
Phase 2B (sim, days): U3 modern LCB, if 2A shows headroom.
Phase 2C (browser, campaign): port the winning 2A/2B config, held-out {13,37,71,91}, full roster.
Phase 2D (conditional): U4 causal bridge only if the browser gap persists and 2A to 2C justify it.
Each phase pre-registered; each has an honest KILL (if the held-out signal is absent, stop and ship the
current papers).

## 4. Honest expected outcome (stated up front)
2.0 will not beat the safe heuristic on sudden unpredictable collapse (physics). The realistic, publishable
win is: the certified controller becomes competitive on mean QoE with advanced_full on the easy-to-medium
tier WHILE keeping a (now operator-tunable, soft) guarantee, plus a genuinely modern ML story (constrained
RL under a conformal certificate). That is a stronger paper at a better venue. If even that does not
materialize on held-out, the current papers are the floor and remain submittable.

## 5. Integrity (unchanged, enforced)
No tuning on eval seeds. Every gate on held-out. Pre-register before each run. No metric-shopping; report
under the committed linear QoE + the multi-axis scorecard. Disclose every place 2.0 does not beat a
baseline. Quarantine any run that violates parity, as with the P7 control.

## 6. Paper impact if 2A lands
Paper A becomes "FC-ABR 2.0: certified constrained-RL adaptive streaming with an operator rebuffer-budget
SLO", headline = the soft certificate + constrained selector closing the QoE gap at a kept guarantee.
Paper B (deployment) inherits the richer (delta, tau) SLO dial. If 2A does NOT land, both papers ship as-is.
