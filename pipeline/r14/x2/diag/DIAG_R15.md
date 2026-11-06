# DIAG R15: where N3c κ5.59 @ R15-0 still loses, the remaining headroom, startup

X2, 2026-11-06. Descriptive only (LEDGER_X2.md section DIAG). Windows: cand15/lists/d300.json (200 slow + 100 normal SEL windows), instance i mod 5, K76.
N3c rows: W3 runs/m/d300_r15c_r150k76 (reproduced by the X2 harness). Comparators: RobustMPC runs/sel_v2k76imod; Fugu (mode c) runs/sel_v2_x1ck76.
Pooled = 0.5 slow + 0.5 normal. Advantage orientation: + = ML better. CIs are recording-clustered bootstrap (B = 2000).
Regime = mean capacity bin | CV of per-second capacity | outage runs (seconds < 360.5 kb/s), from the first 100 s of the true trace.

## D1: where we still lose

Pooled advantage of N3c (+ = ML better):

| vs | Yin | VMAF | rebuffer | switch part |
|---|---|---|---|---|
| robustmpc | +699.7 [+643, +762] | +1.93 [+1.71, +2.16] | +0.01674 [+0.0144, +0.0192] | +0.153 [+0.137, +0.17] |
| fugu | +518.3 [+417, +669] | -0.03633 [-0.24, +0.149] | +0.03466 [+0.0299, +0.0402] | +0.141 [+0.126, +0.157] |

Regime counts: 2-6M|cv<0.5|out0 75, >=20M|cv<0.5|out0 51, >=20M|cv>=0.5|out0 24, 2-6M|cv>=0.5|out>=1 21, 2-6M|cv<0.5|out>=1 21, 6-20M|cv<0.5|out0 20, <2M|cv<0.5|out0 14, 6-20M|cv>=0.5|out>=1 14, >=20M|cv<0.5|out>=1 13, 2-6M|cv>=0.5|out0 12, 6-20M|cv>=0.5|out0 9, <2M|cv>=0.5|out>=1 9, 6-20M|cv<0.5|out>=1 6, >=20M|cv>=0.5|out>=1 6, <2M|cv<0.5|out>=1 4, <2M|cv>=0.5|out0 1

Top losing regimes per metric × comparator. The contribution is the regime's share of the pooled advantage; the loss share is its share of all negative regime contributions.

**robustmpc:yin**: pooled +699.7; negative regimes sum +0; positive regimes sum +699.7

**robustmpc:vmaf**: pooled +1.93; negative regimes sum -0.035; positive regimes sum +1.965
- >=20M|cv<0.5|out0 (n=51): -0.03464 = 99% of losses. Worst: SEL 189 (slow, 23.58 Mb/s, cv 0.42, outages 0) -0.6818; SEL 614 (normal, 34.07 Mb/s, cv 0.37, outages 0) -0.6818; SEL 644 (normal, 60.17 Mb/s, cv 0.22, outages 0) -0.6818
- >=20M|cv<0.5|out>=1 (n=13): -0.0003595 = 1% of losses. Worst: SEL 762 (normal, 42.16 Mb/s, cv 0.4, outages 2) -0.6818; SEL 917 (normal, 42.53 Mb/s, cv 0.35, outages 1) -0.6818; SEL 714 (normal, 30.29 Mb/s, cv 0.45, outages 1) -0.2253

**robustmpc:reb**: pooled +0.01674; negative regimes sum +0; positive regimes sum +0.01674

**robustmpc:swp**: pooled +0.153; negative regimes sum -0.003289; positive regimes sum +0.1563
- <2M|cv>=0.5|out>=1 (n=9): -0.002661 = 81% of losses. Worst: SEL 549 (slow, 0.29 Mb/s, cv 0.64, outages 15) -0.6301; SEL 434 (slow, 0.61 Mb/s, cv 0.81, outages 6) -0.583; SEL 478 (slow, 1.99 Mb/s, cv 1.26, outages 5) -0.23
- <2M|cv<0.5|out>=1 (n=4): -0.0006279 = 19% of losses. Worst: SEL 59 (slow, 0.22 Mb/s, cv 0.3, outages 2) -0.2362; SEL 418 (slow, 0.2 Mb/s, cv 0.43, outages 3) -0.2106; SEL 22 (slow, 0.36 Mb/s, cv 0.27, outages 9) -0.1496

**fugu:yin**: pooled +518.3; negative regimes sum -18.14; positive regimes sum +536.5
- 6-20M|cv<0.5|out>=1 (n=6): -9.262 = 51% of losses. Worst: SEL 453 (slow, 15.24 Mb/s, cv 0.41, outages 1) -896.2; SEL 641 (normal, 7.54 Mb/s, cv 0.37, outages 2) -565.4; SEL 1184 (normal, 8.66 Mb/s, cv 0.34, outages 1) -410.2
- 6-20M|cv>=0.5|out>=1 (n=14): -8.245 = 45% of losses. Worst: SEL 301 (slow, 12.73 Mb/s, cv 0.5, outages 2) -1153; SEL 214 (slow, 6.14 Mb/s, cv 0.6, outages 2) -545; SEL 352 (slow, 6.92 Mb/s, cv 0.56, outages 3) -526.2
- 6-20M|cv>=0.5|out0 (n=9): -0.6292 = 3% of losses. Worst: SEL 41 (slow, 8.72 Mb/s, cv 0.75, outages 0) -550; SEL 394 (slow, 9.54 Mb/s, cv 0.64, outages 0) -420; SEL 749 (normal, 12.95 Mb/s, cv 1.07, outages 0) -377.1

**fugu:vmaf**: pooled -0.03633; negative regimes sum -0.3405; positive regimes sum +0.3041
- <2M|cv>=0.5|out>=1 (n=9): -0.08052 = 24% of losses. Worst: SEL 463 (slow, 0.74 Mb/s, cv 0.87, outages 2) -23.27; SEL 478 (slow, 1.99 Mb/s, cv 1.26, outages 5) -12.55; SEL 379 (slow, 1.43 Mb/s, cv 1.08, outages 8) -7.518
- >=20M|cv<0.5|out0 (n=51): -0.052 = 15% of losses. Worst: SEL 471 (slow, 23.34 Mb/s, cv 0.47, outages 0) -2.381; SEL 189 (slow, 23.58 Mb/s, cv 0.42, outages 0) -0.6818; SEL 614 (normal, 34.07 Mb/s, cv 0.37, outages 0) -0.6818
- 6-20M|cv<0.5|out0 (n=20): -0.05136 = 15% of losses. Worst: SEL 855 (normal, 9.64 Mb/s, cv 0.3, outages 0) -1.603; SEL 447 (slow, 6.35 Mb/s, cv 0.44, outages 0) -1.18; SEL 863 (normal, 12.84 Mb/s, cv 0.34, outages 0) -1.171

**fugu:reb**: pooled +0.03466; negative regimes sum -3.908e-05; positive regimes sum +0.0347
- >=20M|cv<0.5|out0 (n=51): -3.908e-05 = 100% of losses. Worst: SEL 471 (slow, 23.34 Mb/s, cv 0.47, outages 0) -0.0156; SEL 189 (slow, 23.58 Mb/s, cv 0.42, outages 0) -0; SEL 614 (normal, 34.07 Mb/s, cv 0.37, outages 0) -0

**fugu:swp**: pooled +0.141; negative regimes sum +0; positive regimes sum +0.141

## D2: headroom with the new action (clairvoyant, same rules)

Check: N3c through the X2 harness reproduces W3's rows on 300/300 windows (copies).

| clairvoyant − N3c | Yin | VMAF | rebuffer (+ = less) | switch part (+ = less) |
|---|---|---|---|---|
| clv_n3c | +134 [+107, +164] (slow +238, normal +29.7) | +0.4409 [+0.349, +0.544] (slow +0.851, normal +0.0305) | +0.000312 [-0.000567, +0.00118] (slow +0.000624, normal +0) | -0.00267 [-0.00971, +0.0045] (slow +0.000935, normal -0.00627) |
| clv_pick | +120.6 [+86.2, +154] (slow +61.4, normal +180) | +0.6212 [+0.522, +0.728] (slow +0.857, normal +0.385) | +0.000997 [+0.000266, +0.00179] (slow +0.002, normal -3.12e-06) | -0.0653 [-0.0789, -0.0522] (slow -0.119, normal -0.0116) |

Clairvoyant N3c − N3c by regime (mean per window; Yin / VMAF):

- 2-6M|cv<0.5|out0 (n=75): Yin +165.6, VMAF +0.44, rebuffer +0.0001
- >=20M|cv<0.5|out0 (n=51): Yin +3.8, VMAF +0.00, rebuffer +0.0008
- >=20M|cv>=0.5|out0 (n=24): Yin +16.2, VMAF +0.01, rebuffer +0.0000
- 2-6M|cv>=0.5|out>=1 (n=21): Yin +359.2, VMAF +1.06, rebuffer +0.0148
- 2-6M|cv<0.5|out>=1 (n=21): Yin +267.1, VMAF +0.89, rebuffer -0.0008
- 6-20M|cv<0.5|out0 (n=20): Yin +238.4, VMAF +0.42, rebuffer -0.0000
- <2M|cv<0.5|out0 (n=14): Yin -3.8, VMAF +0.43, rebuffer -0.0046
- 6-20M|cv>=0.5|out>=1 (n=14): Yin +351.8, VMAF +0.87, rebuffer +0.0021
- >=20M|cv<0.5|out>=1 (n=13): Yin +9.6, VMAF +0.04, rebuffer +0.0000
- 2-6M|cv>=0.5|out0 (n=12): Yin +429.8, VMAF +0.80, rebuffer +0.0020
- 6-20M|cv>=0.5|out0 (n=9): Yin +592.9, VMAF +0.62, rebuffer -0.0006
- <2M|cv>=0.5|out>=1 (n=9): Yin +224.8, VMAF +4.34, rebuffer -0.0118
- 6-20M|cv<0.5|out>=1 (n=6): Yin +447.7, VMAF +0.70, rebuffer +0.0029
- >=20M|cv>=0.5|out>=1 (n=6): Yin +10.3, VMAF +0.46, rebuffer -0.0000
- <2M|cv<0.5|out>=1 (n=4): Yin -152.0, VMAF +2.49, rebuffer -0.0272
- <2M|cv>=0.5|out0 (n=1): Yin +32.8, VMAF +0.51, rebuffer +0.0009

Replacement copies per session: N3c 5.51, clairvoyant N3c 5.80.

## D3: startup (first 4 decisions)

Regret uses the N3-extended oracle: per rung, max over fastSwitch on/off of the cell's search on the true future, minus κ·switch dB. Regret = oracle max − the chosen (rung, fs).

Regret per window: slow 146.2, normal 9.2 J. Share in k ≤ 4: slow 16.5%, normal 63.0%. fastSwitch-off share of playing decisions: 5.6%.

| stratum, k | N3c mean rung | oracle mean rung | oracle higher | oracle lower | mean regret J | buffer s |
|---|---|---|---|---|---|---|
| slow k1 | 2.02 | 2.18 | 24% | 10% | 4.7 | 2.0 |
| slow k2 | 2.12 | 2.48 | 28% | 8% | 3.9 | 3.2 |
| slow k3 | 3.17 | 3.40 | 38% | 24% | 9.1 | 4.4 |
| slow k4 | 3.85 | 3.99 | 30% | 19% | 6.4 | 4.6 |
| normal k1 | 2.03 | 2.03 | 2% | 4% | 0.9 | 2.0 |
| normal k2 | 2.03 | 2.11 | 3% | 0% | 0.1 | 3.8 |
| normal k3 | 2.84 | 2.66 | 22% | 32% | 3.1 | 5.7 |
| normal k4 | 3.18 | 3.19 | 14% | 10% | 1.7 | 7.2 |
- slow: first-copy rung of segments 1–4, clairvoyant [2.18, 2.62, 3.65, 4.38] vs N3c [2.02, 2.12, 3.17, 3.86]; segment-4 arrival 7.37 s vs 6.26 s; startup 0.88 vs 0.88 s
- normal: first-copy rung of segments 1–4, clairvoyant [2.03, 2.09, 2.77, 3.27] vs N3c [2.03, 2.03, 2.84, 3.18]; segment-4 arrival 1.65 s vs 1.48 s; startup 0.19 vs 0.19 s

## Reading (for steering, descriptive)
1. **Where we lose (D1).** On d300, N3c already beats RobustMPC on all four metrics. Against Fugu it wins Yin, rebuffer and switch part. The only open cell is VMAF vs Fugu, at −0.036 [−0.24, +0.15]. Its negative contributions are spread across regimes:
   - outage-heavy, highly variable windows below 2 Mb/s (24% of the losses; for example SEL 463 at −23 VMAF);
   - high-capacity windows at 20 Mb/s or more with no outages (15%). Many of these lose exactly −0.68 VMAF, which is one segment's worth: segment 0 stays at the start rung, as both comparator tables show;
   - 6–20 Mb/s stable windows (15%).
   Yin losses vs Fugu are small (−18 of +518) and sit in 6–20 Mb/s windows with outages.
2. **Headroom (D2).** With the true future under the same rules (N3 action and κ), N3c still gains +0.44 VMAF [+0.35, +0.54] (slow +0.85) and +134 Yin, with rebuffer and switch part unchanged.
   - The headroom sits in 2–6 Mb/s and variable or outage windows (Yin +165 to +430, VMAF +0.4 to +1.1). Windows at 20 Mb/s or more have almost none (VMAF ≤ +0.05), so they are decision-saturated.
   - The clairvoyant pick (no N3/κ) gains more VMAF (+0.62) but pays switch part −0.065. So N3c's κ term already buys the smoothness, and what remains for N3c is information: a perfect forecast would put it about +0.4 VMAF ahead of Fugu.
3. **Startup (D3).** k ≤ 4 holds 16.5% of slow regret (146 J/window) and 63% of normal regret, but normal regret is small (9 J/window).
   - On slow windows the clairvoyant starts higher at every one of k1–k4: first-copy rungs 2.18/2.62/3.65/4.38 vs N3c 2.02/2.12/3.17/3.86. It accepts a later segment-4 arrival (7.37 vs 6.26 s) with the same startup time.
   - N3c is too cautious in the ramp on slow windows, consistent with the R14 audit (optimistic forecasts at startup have made caution the safe choice there).
