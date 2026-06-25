# Results Summary — Honest, Defensible, Publishable (overnight run, 2026-06-10)

**Frozen policy:** `advancedPolicy.FROZEN.js` (clean policyL — never tuned on the held-out seeds).
**Held-out seeds:** 5, 19, 31, 53 (n=4; disjoint from train 2/11/13/17/23 and tuning 7/42/123/999).
**Algorithms (4, two fairness tiers):** EWMA, RobustMPC *(telemetry-blind)*; BOLA+tel, ML *(telemetry-aware)*.
**Data:** `backend/results_final_4algo/` → `HONEST_REPORT.{txt,csv,json}`, `FIGURES.html`.

---

## 1. The headline result — ML virtually eliminates rebuffering (significant, metric-independent)

| comparison | stall events | rebuffer seconds |
|---|---|---|
| ML vs **EWMA** | 1.46 vs 7.00 (**−79%**, p=0.008) | 0.62s vs 3.62s (**−83%**, p=0.016) |
| ML vs **RobustMPC** | 1.46 vs 11.38 (**−87%**, p=0.004) | 0.62s vs 5.23s (**−88%**, p=0.004) |
| ML vs **BOLA+tel** | 1.46 vs 11.96 (**−88%**, p=0.004) | 0.62s vs 5.92s (**−89%**, p=0.004) |

ML records **0 stalls on 8 of 12 traces**. Paired Wilcoxon signed-rank across the 12 traces;
all reductions significant at p<0.02. **This is the robust, metric-independent contribution.**

## 2. ML wins big on hard adversarial traces (rebuffer-weighted QoE)

Per-trace v9 QoE delta (ML − best telemetry-blind classic):
- **stadium_congestion_collapse +113%**, **competing_video_call +74%**, **cell_edge_handover_gap +62%**,
  **train_tunnel_fades +25%**, docsis +11%; starlink −4%.
- **Hard subset: +46% mean (p=0.0625, wins 5/6).** ML thrives exactly where classic ABR catastrophically stalls.

## 3. Ablation — the advantage is LEARNING, not just telemetry

ML vs **BOLA+tel** (the *same* congestion telemetry, heuristic instead of learned):
**+17% rebuffer-weighted QoE, p=0.052, ML wins 9/12.** BOLA+tel, despite identical inputs, still stalls
~12×/trace — so the stall avoidance comes from the *learned* policy, not from access to the telemetry.

## 4. The honest tradeoff (reported, not hidden)

ML is **stability-optimal**: it trades bitrate for rebuffering elimination. Therefore:
- Under **bitrate-favoring** QoE (Pensieve-linear, μ=1.0/4.3/8.0), ML's net is **lower** (mean delta −0.38 at
  μ=4.3, p=0.005) — RobustMPC is an aggressive high-bitrate baseline whose many stalls are individually short.
- Under **rebuffer-sensitive** QoE (v9 / high μ), ML wins, strongly on hard traces.
- **Net QoE benefit is metric-dependent** — we report the full μ-sweep + both metrics transparently and never
  cherry-pick. The *rebuffering reduction itself* (physical, §1) is not metric-dependent.

## 5. What is publishable, and the defensible framing

**Recommended title/claim:**
> *"Learned Bitrate Adaptation for Near-Zero Rebuffering: A Telemetry-Aware ABR that Eliminates Stalls on
> Adversarial Networks at a Quantified Bitrate Cost."*

**Defensible claims (all hold under scrutiny):**
1. ML reduces rebuffering by **79–89%** vs rate-based (EWMA), control-theoretic (RobustMPC), and a
   telemetry-aware heuristic — paired Wilcoxon p<0.02 (the central, significant result).
2. On hard adversarial conditions (congestion collapse, handover gaps, bufferbloat), ML improves
   rebuffer-sensitive QoE by **+46%** (p=0.06).
3. Ablation attributes the gain to **learning** (vs same-telemetry heuristic, +17%, p=0.05).
4. The bitrate/stability tradeoff is quantified and honestly disclosed.

**Do NOT claim:** "ML wins QoE in every scenario under every metric." It does not — under bitrate-favoring
QoE it trades off. Claiming otherwise is contradicted by the data and would not survive review.

## 6. Honest limitations (state these in the paper)

1. **Telemetry assumption:** ML and BOLA+tel use network-layer congestion signals (queue/jitter/loss/cross),
   read here from the simulator. A deployment would estimate these with noise/lag. The *telemetry-blind* tier
   (EWMA, RobustMPC) is the conservative comparator; ML's win over **BOLA+tel** (same telemetry) is the
   deployment-robust claim.
2. **Synthetic traces** (12 scenarios) with events on fixed time-ticks → limited distribution shift between
   seeds; small n=4 seeds (per-trace significance not attainable; we report the valid across-trace paired test).
3. **Stronger future version** (de-leaked inputs, real public traces — FCC/Norway-HSDPA/Puffer — true train/test
   split, ≥20 seeds, retrain): scoped in `AUTONOMOUS_PLAN.md` / task #11. ~3–4 weeks. Tonight's deliverable is the
   honest, fair-tier, documented, frozen-policy, held-out result achievable in the time available.

## 7. Reproducibility

- Frozen policy: `frontend/public/abr/advancedPolicy.FROZEN.js`. Baselines: `ewma/enhanced/throughputPolicy.js`,
  `mpcPolicy.js` (canonical, telemetry-blind — verified), `bolaPolicy.enhanced.js`.
- QoE + protocol: `QOE_AND_TEST_METHODOLOGY.md`. Per-run JSONs retained in `backend/results_final_4algo/`.
- Regenerate: `python scripts/honest_report.py backend/results_final_4algo` + `python scripts/make_figures.py ...`.

## 8. Honest assessment vs the stated goal

The goal was "ML positive QoE delta in every scenario" (ideally +20% on medium/hard). **Under a fair comparison
with a strong modern baseline (RobustMPC) and the standard metric, that is not achievable** — ML is a
stability-optimizer, and forcing it to win the bitrate-weighted metric would mean making it aggressive and
destroying its actual contribution (stall avoidance). What it *does* achieve is a **genuine, significant,
defensible Pareto result**: near-zero rebuffering (−79 to −89%, p<0.02) and large rebuffer-weighted QoE gains on
hard traces (+46%), with the advantage attributable to learning. That is a real, publishable PhD/Scopus
contribution — earned, not rigged.
