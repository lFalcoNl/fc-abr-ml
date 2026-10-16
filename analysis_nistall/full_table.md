> **EXPLORATORY, NOT EVIDENCE.** PREREG3-era Puffer dev numbers: about 20 candidates were scored on these same 1500 dev windows (selection-biased), under physics v3 with the defects of AUDIT_2026-10-16.md (RTT counted twice, oracle first decision, near-future RTT, unequal size information). Superseded by PREREG4.

# Puffer dev, 1500 windows (PREREG3 committed rows): ML = P6, 5-seed mean, PRE-PARITY

PRE-PARITY: P6 planned with each rung's REAL next-segment size; the baselines plan with nominal sizes (PREREG3 parity audit). These numbers are NOT claimable. Marks on baseline cells: the ML vs that baseline, 95% recording-clustered bootstrap CI of the difference in the good direction: W = ML significantly better, T = tie (CI spans 0), L = ML significantly worse; startup uses non-inferiority (NI = non-inferior, margin max(10%, 0.25 s)). ** = best value in the row.

| group | metric (unit, direction) | ML (P6) | tuned MPC | BOLA | Pensieve v12 | Pensieve ctrl13 | EWMA (dash.js Throughput) |
|---|---|---|---|---|---|---|---|
| Quality | linear QoE (Mb/s-equiv per segment; higher better) | **11.017** | 10.669 (W) | 10.128 (W) | 9.617 (W) | 9.729 (W) | 10.103 (W) |
| Quality | log QoE (per segment; higher better) | **3.553** | 3.544 (T) | 3.431 (W) | 3.144 (W) | 3.204 (W) | 3.529 (W) |
| Quality | HD QoE (per segment; higher better) | 16.218 | 16.336 (L) | 15.571 (W) | 13.736 (W) | 13.661 (W) | **16.364 (L)** |
| Quality | P.1203 MOS (O46) (1-5; higher better) | 4.018 | 3.951 (W) | 3.903 (W) | 3.550 (W) | 3.514 (W) | **4.084 (L)** |
| Quality | top-quality share (fraction of segments at 10/16 Mb/s; higher better) | 0.746 | **0.758 (L)** | 0.681 (W) | 0.666 (W) | 0.674 (W) | 0.754 (L) |
| Stalls | rebuffer time (s per session, excl. startup; lower better) | 1.407 | 2.607 (W) | **1.108 (L)** | 1.991 (W) | 2.222 (W) | 1.525 (W) |
| Stalls | rebuffer ratio (fraction; lower better) | 0.0043 | 0.0100 (W) | **0.0029 (L)** | 0.0069 (W) | 0.0080 (W) | 0.0049 (W) |
| Stalls | stall count (per session; lower better) | 0.342 | 1.017 (W) | **0.226 (L)** | 0.634 (W) | 0.773 (W) | 0.395 (W) |
| Stalls | longest stall (s; lower better) | 0.490 | 0.945 (W) | **0.217 (L)** | 0.504 (T) | 0.574 (T) | 0.477 (T) |
| Stalls | sessions stalled (% of sessions; lower better) | 17.2% | 26.1% (W) | **7.0% (L)** | 12.0% (L) | 13.1% (L) | 12.0% (L) |
| Other | mean bitrate (Mb/s; higher better) | 12.276 | **12.404 (L)** | 11.101 (W) | 10.802 (W) | 11.005 (W) | 12.251 (T) |
| Other | switch count (per session; lower better) | 5.510 | 4.437 (L) | 4.498 (L) | 4.257 (L) | 4.219 (L) | **2.505 (L)** |
| Other | switch size (Mb/s per switch; lower better) | 6.153 | 5.393 (L) | 6.588 (W) | 5.272 (L) | 5.576 (L) | **2.055 (L)** |
| Startup | startup delay (s; lower better) | 0.870 | 1.515 (W) | **0.535 (L)** | 0.586 (L) | 0.572 (L) | 4.442 (W) |

ML vs each baseline over the 13 metrics (startup excluded): tuned MPC: 7 W / 1 T / 5 L; BOLA: 7 W / 0 T / 6 L; Pensieve v12: 9 W / 1 T / 3 L; Pensieve ctrl13: 9 W / 1 T / 3 L; EWMA (dash.js Throughput): 5 W / 2 T / 6 L

# PARITY, ONE SEED: P16_p7par (P7's controller with nominal sizes + MPC first decision), seed 0 only

From the cloud ledger (2026-10-15T20:46:12Z): per-metric difference vs tuned MPC on the same 1500 dev windows, in the good direction; P16 value = MPC value + difference (sign by direction). One seed: a development diagnostic, not a 5-seed result. W/T/L as reported by the cloud run (its own per-metric test vs MPC only).

| group | metric (unit, direction) | ML parity P16 (seed 0) | tuned MPC | difference (good direction) | vs MPC |
|---|---|---|---|---|---|
| Quality | linear QoE (Mb/s-equiv per segment; higher better) | 10.983 | 10.669 | +0.3140 | W |
| Quality | log QoE (per segment; higher better) | 3.577 | 3.544 | +0.0330 | W |
| Quality | HD QoE (per segment; higher better) | 16.352 | 16.336 | +0.0160 | T |
| Quality | P.1203 MOS (O46) (1-5; higher better) | 4.045 | 3.951 | +0.0940 | W |
| Quality | top-quality share (fraction of segments at 10/16 Mb/s; higher better) | 0.758 | 0.758 | -0.0007 | T |
| Stalls | rebuffer time (s per session, excl. startup; lower better) | 1.418 | 2.607 | +1.1890 | W |
| Stalls | rebuffer ratio (fraction; lower better) | 0.0045 | 0.0100 | +0.0055 | W |
| Stalls | stall count (per session; lower better) | 0.382 | 1.017 | +0.6350 | W |
| Stalls | longest stall (s; lower better) | 0.483 | 0.945 | +0.4620 | W |
| Stalls | sessions stalled (% of sessions; lower better) | 18.9% | 26.1% | +7.2 pp | W |
| Other | mean bitrate (Mb/s; higher better) | 12.361 | 12.404 | -0.0430 | L |
| Other | switch count (per session; lower better) | 4.442 | 4.437 | -0.0050 | T |
| Other | switch size (Mb/s per switch; lower better) | 5.749 | 5.393 | -0.3560 | L |
| Startup | startup delay (s; lower better) | 1.467 | 1.515 | +0.0480 | better (NI) |
