# Beam-4 round: oracle headroom surviving realistic prediction (subB slow windows, n=150; fixed rules)

| cell | slow VMAF | adv vs Fugu [95% CI] | slow rebuffer | rebuffer adv vs BOLA raw [95% CI] |
|---|---|---|---|---|
| oracle B b4 l40 (true trace) (n=150) | 89.83 | +0.81 [+0.27, +1.22] | 0.0075 | -0.0003 [-0.0019, +0.0013] |
| oracle B b4 l80 (n=150) | 89.63 | +0.60 [+0.06, +1.00] | 0.0053 | +0.0019 [+0.0007, +0.0032] |
| oracle B b1 l40 (n=150) | 89.26 | +0.23 [-0.31, +0.63] | 0.0082 | -0.0011 [-0.0028, +0.0004] |
| srch b4 l40 rq (n=150) | 84.96 | -4.06 [-4.86, -3.31] | 0.0126 | -0.0054 [-0.0083, -0.0028] |
| srch b4 l40 rq_tv2 (n=150) | 86.08 | -2.94 [-3.68, -2.29] | 0.0098 | -0.0026 [-0.0046, -0.0008] |
| srch b4 l40 rq_tv5 (n=150) | 86.15 | -2.87 [-3.56, -2.27] | 0.0089 | -0.0018 [-0.0039, -0.0000] |
| srch b4 l80 rq (n=150) | 84.90 | -4.12 [-4.92, -3.38] | 0.0112 | -0.0041 [-0.0068, -0.0017] |
| srch b4 l80 rq_tv2 (n=150) | 85.94 | -3.08 [-3.82, -2.41] | 0.0079 | -0.0007 [-0.0023, +0.0007] |
| srch b4 l80 rq_tv5 (n=150) | 85.89 | -3.13 [-3.83, -2.48] | 0.0089 | -0.0017 [-0.0041, +0.0003] |
| srch b1 l40 rq_tv2 (n=150) | 86.16 | -2.86 [-3.56, -2.23] | 0.0094 | -0.0023 [-0.0043, -0.0005] |

## Gap decomposition (slow VMAF, subB slow windows, lambda 40)
- Oracle B, beam 4, true trace: 89.83. Oracle beam 1: 89.26. Search width with a perfect forecast: +0.57.
- Same search (beam 4, tv 0) on the ML's own recalibrated forecast quantile paths instead of the true trace: 84.96. Forecast error: -4.87.
- Terminal value on forecasts: tv2 +1.12 (86.08), tv5 +1.19 (86.15). Partly offsets the forecast loss; the oracle needs none.
- Search width on forecasts: beam 4 vs beam 1 (tv2): -0.08 (86.08 vs 86.16), i.e. none.
- Horizon: fixed at H6 in this round (not decomposed).
Net: of the ~3.7 VMAF between the realistic best (86.16) and the beam-4 oracle (89.83), almost all is forecast error (the oracle's exact knowledge of when bandwidth dips and when a fastSwitch upgrade will land in time); search width only pays with an accurate forecast.
SEL (1200) calibrated min z: b4 cells -16.2 to -18.0 vs the b1 tv2 anchor -15.3 (SCREEN_b4_cal.json).
