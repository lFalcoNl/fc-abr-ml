# Neutral-Metric Cross-Check of the +30% Claim

Generated 2026-06-06 from existing per-second telemetry in the published result
JSONs (`scopus_legit_files/advanced_best_by_seed_v5` + `scopus_json`).
Reproduce with:

```bash
python scripts/standard_qoe_crosscheck.py --mu 4.3   # standard Pensieve weight
python scripts/standard_qoe_crosscheck.py --mu 1.0   # bitrate-favouring weight
```

## Why this exists

The project's headline result (Advanced beats the best classic by +30% on
medium and +50–100% on hard traces) is measured under the bespoke
`qoe_0_100_v7_balanced_opportunity` metric. That metric applies **hard quality
ceilings** (low bitrate capped at 36/100; low-buffer-under-pressure capped at
25/45/58) and rewards buffer/latency stability. Those terms structurally
penalise exactly the behaviours classic throughput/buffer ABR exhibits. A
Scopus reviewer will (correctly) ask whether the advantage is real or an
artifact of a metric tuned toward the proposed policy.

This cross-check recomputes the **canonical Pensieve linear QoE** per chunk:

```
QoE_lin(t) = R_t(Mbps)  -  mu * rebuffer_seconds(t)  -  |R_t - R_{t-1}|
```

No ceilings, no buffer reward, no tuning. Same telemetry, same traces, same
seeds, same aggregation and same +30% gate.

## Result (mean of per-trace seed-means)

| difficulty | metric | Advanced | best classic | improvement | gate |
|---|---|---|---|---|---|
| easy   | v7 custom | 99.87 | 90.01 | +10.9% | (easy target is +1%) PASS |
| medium | v7 custom | 63.56 | 37.15 | **+71.1%** | PASS |
| hard   | v7 custom | 61.26 | 29.64 | **+106.6%** | PASS |
| easy   | linear mu=4.3 | 7.435 | 5.704 | +30.3% | PASS |
| medium | linear mu=4.3 | 1.057 | 1.104 | **-4.2%** | **FAIL** |
| hard   | linear mu=4.3 | 0.797 | 0.554 | +43.9% | PASS (driven by 2 worst traces) |
| medium | linear mu=1.0 | 1.057 | 1.421 | **-25.6%** | **FAIL** |
| hard   | linear mu=1.0 | 0.806 | 0.883 | **-8.7%** | **FAIL** |

Per-trace under mu=4.3, Advanced still wins clearly only where classics stall
badly: `competing_video_call` (+1924%), `starlink_jitter_dropouts` (+78%),
`docsis_bufferbloat_upload` (+31%). It loses or ties on
`home_evening_mild_congestion`, `lte_5g_handover`, `fake_recovery_mobile`,
`train_tunnel_fades`.

## Honest interpretation

1. The robust, metric-independent contribution is **stall avoidance under the
   hardest adversarial conditions**. Advanced wins there under every metric.
2. The uniform "+30% on every medium and hard trace" headline holds **only**
   under the custom v7 QoE. It does not survive a neutral linear QoE on the
   medium traces.
3. This is not fraud and not worthless — it is a **metric-sensitivity** result.
   The proposed policy deliberately trades raw bitrate for stability; whether
   that "wins" depends on how much the QoE model values stalls/stability vs
   bitrate. The custom metric values stability highly; the bitrate-favouring
   metric does not.

## What the paper must do

- Report results under **at least two QoE models**: the proposed objective and a
  standard literature metric (Pensieve-linear and/or ITU-T P.1203).
- Reframe the contribution as **robust stall/stability-aware ABR under
  adversarial network conditions**, with quantified stall reduction, rather than
  a uniform "+30% QoE everywhere".
- Run a QoE-weight sensitivity sweep (this script supports `--mu`) and report it
  as a figure. Honest sensitivity analysis is a strength, not a weakness.
