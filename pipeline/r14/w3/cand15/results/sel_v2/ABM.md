# srch_abm: srch's rollout model uses the ML's own abandonment rule (LEDGER 1f36d371)
Anchor srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2 vs + srch_abm; SEL 1200 (600 slow + 600 normal), main metrics 53b0c107, on-screen scoring, calibrated comparators (SCREEN_abm_cal.json).
Off-path bit-identical (10/10 replays); memoised exact rule identical to uncached (10/10); latency p99 27 ms under load (anchor 13 ms).

## 12 calibrated one-sided z (order: Thr Yin/rebuf/VMAF, BOLA Yin/rebuf/VMAF, RobustMPC Yin/rebuf/VMAF, Fugu Yin/rebuf/VMAF)
| cell | passed | z |
|---|---|---|
| anchor | 9/12 | 7.52, 6.09, 8.99, 26.46, 1.91, 27.83, 20.26, 19.87, 1.62, 2.72, 22.34, -15.27 |
| + srch_abm | 11/12 | 10.76, 6.51, 10.91, 28.34, 1.97, 28.56, 22.23, 20.08, 4.55, 3.25, 22.29, -14.05 |
Fugu VMAF advantage -1.58 [-1.80, -1.39] -> -1.33 [-1.52, -1.15]; RobustMPC VMAF +0.12 -> +0.38 [+0.21, +0.54].

## Paired abm - anchor (recording-clustered 95% CI)
| stratum | VMAF | rebuffer | Yin QoE |
|---|---|---|---|
| slow | +0.48 [+0.26, +0.70] | -0.0000 [-0.0011, +0.0011] | +70 [+44, +96] |
| normal | +0.03 [-0.02, +0.08] | 0 | +36 [+22, +52] |
subB with the TRUE trace (F0 harness): +0.74 [+0.18, +1.17] vs Fugu (A1 model: -1.38; A1 world: +0.47), i.e. the mismatch is removed.
