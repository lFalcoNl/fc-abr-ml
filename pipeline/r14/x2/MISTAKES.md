# ML mistake audit: the pick (srch_abm + rq bins1 + never-abandon + j2) at K=76 on SEL 1200 (instance i mod 5)

X2, 2026-11-05. Data: pipeline/r14/x2/audit_collect.py rows (all 58,800 decisions; the pick's own rows reproduce W3's sel_v2k76ms rows bit for bit).
Analysis: audit_analyze.py, results/audit_sel.json. Diagnosis only: nothing was trained on SEL.

**Measure.** Regret c = max_r Jt[r] − Jt[pick]: the one-step clairvoyant regret in the pick's OWN objective (J = VMAF-sum of the unplayed segments − 40 × (stall + startup) s,
H6 + j2 + tv2). Jt is computed by the pick's own search on the TRUE future, from the decider's state.
Units are J (VMAF points summed over segments). For scale, the same search with the true trace gains +2.09 slow / +1.07 pooled VMAF (D1, K50).
Slow regret is 195 J/window; normal regret is 11.5 J/window. Where the text converts a regret share to VMAF, the number is an upper bound and shares are not additive.

## 1. Headline numbers
- The pick takes the oracle's rung in 67.3% of slow and 96.5% of normal decisions. 64% of slow regret comes from picks that are too low; 36% from picks that are too high.
- **Player model (M): 0 errors in 58,800 decisions.** With the true capacity, the pick's rebuilt-state model predicts the realized stall and the arrival time of the new segment exactly (|error| ≤ 0.05 s on every decision).
- **Bugs (B): none found.** The pick equals argmax(comb) in 100% of decisions, the executed rung equals the chosen rung in 100%, and no ABANDON_LOAD refusals occur.
- **8-s forecast band.** Share of decisions with the true 8-s mean below the scenario's 8-s mean:
  - slow: P05 0.047, P20 0.205, P50 0.512 (calibrated);
  - normal: 0.029 / 0.149 / 0.449 (conservative);
  - startup k ≤ 4, slow: 0.063 / 0.237 / 0.594 (optimistic); normal: 0.099 / 0.239 / 0.478.
- **Stall.** Slow windows stall 1.06 s/window (normal 0.009). Of the slow stall:
  - 0.30 s (28%) is charged to decisions whose fastSwitch chain wasted a replacement (392 of 2444 slow replacements, 16%, landed too late);
  - 0.42 s comes from up-switch decisions, 0.24 s of it at a buffer of 3–9 s;
  - 0.23 s (21%) is startup (k ≤ 4).
  The oracle's first step would avoid 0.55 s/window.

## 2. Mistake types (exclusive, assigned in this order; share of total regret; causes as a share of total slow regret)
Cause rule, per decision, in this order:
- M: the model on the true trace differs from the realized outcome.
- C/L: one of the pick's own scenarios (P05, P20 or P50) has the oracle's rung as its argmax, but the 0.5/0.3/0.2 weighting chose otherwise.
- F-tail: the true 8-s mean is outside the band in the direction of the error (below P05 for a too-high pick, above P50 for a too-low pick).
- F/L-shape: everything else. The 8-s level is inside the band, but the timing or shape of the future decides.

| type | n slow / normal | share slow | share normal | slow C/L | slow F-tail | slow F/L-shape | slow stall on these decisions (s/win) |
|---|---|---|---|---|---|---|---|
| startup: startup k<=4 | 1406 / 212 | 0.191 | 0.233 | 0.084 | 0.080 | 0.026 | 0.157 |
| end: end of session k>=44 | 1087 / 76 | 0.091 | 0.092 | 0.045 | 0.035 | 0.011 | 0.049 |
| U1: wrong up-switch that starts a fastSwitch chain | 140 / 4 | 0.075 | 0.004 | 0.027 | 0.031 | 0.016 | 0.247 |
| U2: wrong up-switch, no chain | 109 / 5 | 0.019 | 0.003 | 0.004 | 0.010 | 0.006 | 0.036 |
| D1: late / missed down-switch (pick too high, no up-switch) | 1719 / 73 | 0.185 | 0.052 | 0.030 | 0.054 | 0.101 | 0.092 |
| D2: unnecessary or too-deep down-switch | 796 / 45 | 0.074 | 0.030 | 0.053 | 0.015 | 0.006 | 0.007 |
| H1: missed / too-small up-switch (pick too low, no down-switch) | 4024 / 594 | 0.365 | 0.586 | 0.204 | 0.148 | 0.013 | 0.009 |
| **total** | | 1 | 1 | **0.448** | **0.373** | **0.179** | 1.06 |

Overlays (not exclusive):
- stall on its own segment (> 0.05 s): 466 decisions (209 with regret). Regret share: slow 0.118, normal 0.035. Stall: 1.059 s/win slow.
- oscillation (reverses the previous switch): 1297 decisions (863 with regret). Regret share: slow 0.119, normal 0.059. Stall: 0.141 s/win slow.
- wasted fastSwitch replacement: 292 decisions (163 with regret). Regret share: slow 0.078, normal 0.031. Stall: 0.301 s/win slow.
- contradicts own forecast (stalled; P05 predicted no stall; true8 >= P05): 52 decisions (39 with regret). Regret share: slow 0.011, normal 0.010. Stall: 0.065 s/win slow.
- Oscillation, slow: 1224 decisions, of which 802 are down-then-up and 422 are up-then-down. Half of its regret (0.057 of 0.119) is forecast-supported.
- Contradicts own forecast: 52 decisions, 19 of them inside a replacement chain. In all of them the 8-s mean was at or above P05, but a dip fell inside the download or chain interval (timing). The model itself is exact (M = 0), so this is the comonotone-path / timing limit (F/L-shape).
- End of session (k ≥ 44) is not a separate mechanism. Its cause mix matches the rest. K=76 is bound to the video, and the oracle doesn't know about the 100-s cut either.

## 3. Examples (largest regret per type; window = SEL i and name, k = new segment, rates in kb/s)
**startup** (startup k<=4)
- SEL 289 puffer/qPf8vzEg2EKvlzqqOVoXRLrOWQK+kS8wHNHF82TNFCg=#5.0, k=1: buffer 2.0 s, last 2 -> pick 4, oracle 0, regret 447.5 J. True 8-s mean 1770 vs P05/P20/P50 [2618, 3487, 4162]; scenario argmax [3, 4, 5]. Stall 0.0 s, replacements 0 (wasted 0). Cause F-tail.
- SEL 289 puffer/qPf8vzEg2EKvlzqqOVoXRLrOWQK+kS8wHNHF82TNFCg=#5.0, k=4: buffer 3.42 s, last 3 -> pick 3, oracle 0, regret 320.1 J. True 8-s mean 556 vs P05/P20/P50 [1953, 2694, 3399]; scenario argmax [3, 3, 3]. Stall 12.8 s, replacements 0 (wasted 0). Cause F-tail.
- SEL 270 puffer/qs90slHhyOtqn8RAP9NeG2yrMac96Xa0Yl3Lz2ozRR4=#0.11, k=1: buffer 2.0 s, last 2 -> pick 0, oracle 2, regret 216.5 J. True 8-s mean 1201 vs P05/P20/P50 [252, 371, 631]; scenario argmax [0, 0, 1]. Stall 0.0 s, replacements 0 (wasted 0). Cause F-tail.
**end** (end of session k>=44)
- SEL 270 puffer/qs90slHhyOtqn8RAP9NeG2yrMac96Xa0Yl3Lz2ozRR4=#0.11, k=47: buffer 6.29 s, last 2 -> pick 3, oracle 2, regret 517.6 J. True 8-s mean 1071 vs P05/P20/P50 [1960, 3110, 4715]; scenario argmax [3, 4, 5]. Stall 9.84 s, replacements 2 (wasted 2). Cause F-tail.
- SEL 399 puffer/2jrI+420/AFUTuoCLbuAs10TLbtzLMS5xiQP20KLMPU=#3.32, k=45: buffer 13.48 s, last 4 -> pick 5, oracle 4, regret 181.5 J. True 8-s mean 2335 vs P05/P20/P50 [3607, 4829, 5851]; scenario argmax [5, 5, 5]. Stall 4.48 s, replacements 5 (wasted 5). Cause F-tail.
- SEL 534 puffer/89xi7HrRmukgvqCcL0LAsisIwkgpG1P6oLIa+Y1RxKY=#2.0, k=44: buffer 2.76 s, last 4 -> pick 1, oracle 3, regret 153.7 J. True 8-s mean 931 vs P05/P20/P50 [362, 704, 1449]; scenario argmax [0, 1, 2]. Stall 3.69 s, replacements 0 (wasted 0). Cause F/L-shape.
**U1** (wrong up-switch that starts a fastSwitch chain)
- SEL 270 puffer/qs90slHhyOtqn8RAP9NeG2yrMac96Xa0Yl3Lz2ozRR4=#0.11, k=11: buffer 3.34 s, last 2 -> pick 3, oracle 1, regret 450.9 J. True 8-s mean 1085 vs P05/P20/P50 [2395, 3648, 5171]; scenario argmax [3, 4, 4]. Stall 11.79 s, replacements 1 (wasted 1). Cause F-tail.
- SEL 468 puffer/DPacEtMUg4Nlqisz7uXLUlcWGYQTwdTv6SXFTV1r5kk=#0.1, k=32: buffer 3.11 s, last 0 -> pick 1, oracle 0, regret 394.6 J. True 8-s mean 426 vs P05/P20/P50 [340, 543, 817]; scenario argmax [1, 0, 0]. Stall 1.66 s, replacements 1 (wasted 1). Cause C/L.
- SEL 389 puffer/u6cYjo0IXbskTJByckh/N2Lux1+tHWyl2MPkR1NoY+s=#0.8, k=28: buffer 13.32 s, last 5 -> pick 6, oracle 5, regret 379.3 J. True 8-s mean 2849 vs P05/P20/P50 [4814, 6164, 7172]; scenario argmax [5, 6, 7]. Stall 8.91 s, replacements 5 (wasted 5). Cause C/L.
**U2** (wrong up-switch, no chain)
- SEL 468 puffer/DPacEtMUg4Nlqisz7uXLUlcWGYQTwdTv6SXFTV1r5kk=#0.1, k=34: buffer 2.85 s, last 0 -> pick 1, oracle 0, regret 292.0 J. True 8-s mean 222 vs P05/P20/P50 [301, 468, 705]; scenario argmax [1, 1, 1]. Stall 2.76 s, replacements 0 (wasted 0). Cause F-tail.
- SEL 590 puffer/m3fGGpJdsu09fcZN4qIBihFXb6jkbGgQuqy2e86cR10=#1.4, k=29: buffer 7.58 s, last 1 -> pick 2, oracle 0, regret 225.3 J. True 8-s mean 199 vs P05/P20/P50 [494, 707, 948]; scenario argmax [2, 2, 1]. Stall 7.36 s, replacements 0 (wasted 0). Cause F-tail.
- SEL 590 puffer/m3fGGpJdsu09fcZN4qIBihFXb6jkbGgQuqy2e86cR10=#1.4, k=25: buffer 12.25 s, last 2 -> pick 3, oracle 0, regret 129.5 J. True 8-s mean 865 vs P05/P20/P50 [1153, 1458, 1751]; scenario argmax [3, 0, 0]. Stall 0.0 s, replacements 0 (wasted 0). Cause C/L.
**D1** (late / missed down-switch (pick too high, no up-switch))
- SEL 270 puffer/qs90slHhyOtqn8RAP9NeG2yrMac96Xa0Yl3Lz2ozRR4=#0.11, k=40: buffer 11.2 s, last 3 -> pick 3, oracle 0, regret 562.0 J. True 8-s mean 1231 vs P05/P20/P50 [1067, 1824, 3135]; scenario argmax [3, 3, 2]. Stall 0.0 s, replacements 0 (wasted 0). Cause F/L-shape.
- SEL 270 puffer/qs90slHhyOtqn8RAP9NeG2yrMac96Xa0Yl3Lz2ozRR4=#0.11, k=41: buffer 12.74 s, last 3 -> pick 3, oracle 0, regret 545.7 J. True 8-s mean 1231 vs P05/P20/P50 [1757, 3163, 5106]; scenario argmax [3, 4, 5]. Stall 0.0 s, replacements 0 (wasted 0). Cause F-tail.
- SEL 270 puffer/qs90slHhyOtqn8RAP9NeG2yrMac96Xa0Yl3Lz2ozRR4=#0.11, k=42: buffer 8.54 s, last 3 -> pick 3, oracle 2, regret 524.3 J. True 8-s mean 287 vs P05/P20/P50 [208, 483, 1018]; scenario argmax [1, 2, 3]. Stall 0.0 s, replacements 0 (wasted 0). Cause C/L.
**D2** (unnecessary or too-deep down-switch)
- SEL 270 puffer/qs90slHhyOtqn8RAP9NeG2yrMac96Xa0Yl3Lz2ozRR4=#0.11, k=43: buffer 3.73 s, last 3 -> pick 0, oracle 3, regret 221.8 J. True 8-s mean 2572 vs P05/P20/P50 [153, 330, 746]; scenario argmax [0, 1, 2]. Stall 0.0 s, replacements 0 (wasted 0). Cause F-tail.
- SEL 315 puffer/gLNJWKJ3vETh5NXy1K5mcOhpPqjLcNtU8IGf9VdYgJo=#0.0, k=30: buffer 13.36 s, last 5 -> pick 4, oracle 7, regret 154.8 J. True 8-s mean 11261 vs P05/P20/P50 [5191, 7285, 9701]; scenario argmax [5, 7, 7]. Stall 0.0 s, replacements 0 (wasted 0). Cause C/L.
- SEL 270 puffer/qs90slHhyOtqn8RAP9NeG2yrMac96Xa0Yl3Lz2ozRR4=#0.11, k=12: buffer 2.0 s, last 3 -> pick 0, oracle 3, regret 114.6 J. True 8-s mean 2091 vs P05/P20/P50 [356, 848, 1891]; scenario argmax [0, 1, 3]. Stall 0.0 s, replacements 0 (wasted 0). Cause C/L.
**H1** (missed / too-small up-switch (pick too low, no down-switch))
- SEL 270 puffer/qs90slHhyOtqn8RAP9NeG2yrMac96Xa0Yl3Lz2ozRR4=#0.11, k=33: buffer 11.17 s, last 0 -> pick 0, oracle 1, regret 267.1 J. True 8-s mean 3043 vs P05/P20/P50 [516, 730, 1078]; scenario argmax [0, 1, 0]. Stall 0.0 s, replacements 0 (wasted 0). Cause C/L.
- SEL 466 puffer/VRg8S2YwO3FroFUasvoL7ngdwB6P+Vc7FbBZ7ceT+Ts=#1.17, k=31: buffer 12.64 s, last 5 -> pick 5, oracle 6, regret 174.7 J. True 8-s mean 8291 vs P05/P20/P50 [4217, 6389, 8159]; scenario argmax [5, 5, 7]. Stall 0.0 s, replacements 0 (wasted 0). Cause F-tail.
- SEL 359 puffer/UlFzWZIjgIhrxlvTvRfamwhCSIbyQ0AMFnW/R7IYX2Q=#5.11, k=33: buffer 10.16 s, last 0 -> pick 0, oracle 1, regret 172.2 J. True 8-s mean 354 vs P05/P20/P50 [94, 141, 196]; scenario argmax [0, 0, 0]. Stall 0.0 s, replacements 0 (wasted 0). Cause F-tail.
**contradicts own forecast** (largest stalls)
- SEL 279 puffer/V9wKfA4w8AQ3Zt/SdYCBORqYG0JM+mvgPeZn8KLkNsY=#14.1, k=16: buffer 13.54, last 5 -> 7, 5 replacements. P05 predicted stall 0.0 s, real 5.42 s. True 8-s mean 9604 ≥ P05 8357. New-segment download 2.02 s.
- SEL 352 puffer/b5IKhihjSniQ9CHYw79BTkrfTWKHRf+7HfKlw+bljPQ=#0.11, k=42: buffer 13.35, last 5 -> 6, 5 replacements. P05 predicted stall 0.0 s, real 4.69 s. True 8-s mean 7708 ≥ P05 6077. New-segment download 6.42 s.
- SEL 270 puffer/qs90slHhyOtqn8RAP9NeG2yrMac96Xa0Yl3Lz2ozRR4=#0.11, k=13: buffer 3.46, last 0 -> 3, 1 replacements. P05 predicted stall 0.0 s, real 3.42 s. True 8-s mean 2091 ≥ P05 1967. New-segment download 0.42 s.

## 4. Ranked AVOIDABLE mistakes (C/L/M/B/P), fix and expected gain
1. **L: committing to whole fastSwitch replacement chains on the comonotone paths** (types U1 and D1 inside chains, plus the wasted-replacement overlay).
   - Evidence: 16% of slow replacements are wasted, and those decisions carry 0.30 s/window of stall (28% of slow stall). Up-switches at 3–9 s of buffer carry 0.24 s/window. Replacements are never abandoned (svc), so a 5-segment chain at a high rung is a 10–12-s commitment that the P05 path prices only on average.
   - Examples: SEL 389 k28 (5→6, 5 of 5 replacements wasted, 8.9 s stall), SEL 279 k16 (5→7, 5 replacements, 5.4 s stall with the 8-s mean ≥ P05), SEL 399 k45.
   - Fix: the chain-feasibility rule srch_rw, measured by W3 (FRONTIER_r2). **rw without j2 beats the lam frontier**: VMAF vs Fugu −0.708, reb-vs-BOLA z 2.56 / 4.24 against a frontier of 1.77 / 3.36 at that VMAF. The rw-soft follow-up (W3, a7e22257) should recover VMAF.
   - Expected: reb-vs-BOLA z about +0.8 at matched VMAF (measured). Upper bound from regret: about 8% of slow regret (≤ 0.16 slow VMAF-eq).
2. **C: startup forecast miscalibrated** (type startup, k ≤ 4).
   - Evidence: on slow windows P50 coverage is 0.594 and P05 0.063 at k ≤ 4 (vs 0.505 / 0.046 later), so the forecast is optimistic. On normal windows P05 coverage is 0.099. Startup holds 19% of slow and 23% of normal regret, and 0.23 s/window of slow stall (21%).
   - Errors run in both directions:
     - SEL 289 k1 picks 4: true 1770 vs P05 2618, and 12.8 s of stall follows at k4;
     - SEL 289 k4 holds 3 at a buffer of 3.4 s while true is 556;
     - SEL 270 k1 picks 0 while true is 1201, above P50 631.
   - Fix: rq calibration conditioned on the number of observations (own bins for k ≤ 4), refit on the train6 cal list. W3's rq tooling.
   - Expected: slow startup stall −0.05 to −0.10 s/window, VMAF about 0 ± 0.05. The audit's V3 bound for the VMAF side is +0.01 to +0.04.
3. **C: normal windows are conservatively calibrated** (P05/P20/P50 coverage 0.029 / 0.149 / 0.449; type H1 is 59% of normal regret).
   - Fix: rq bins refit per level bin (data-driven, no slow flag).
   - Expected: small, because normal regret is only 6% of slow per window. ≤ +0.03 pooled VMAF, at no stall cost (normal stall is 0.009 s/window).
4. **L: oscillation** (12% of slow regret, 1224 reversals, mostly down-then-up; 0.14 s/window of stall).
   - About half is forecast-supported, so a small switch/hysteresis term in J could help.
   - Expected: ≤ 0.1 slow VMAF-eq. Unproven: it must beat the lam frontier, because a hysteresis term usually only moves along the frontier.
- **M: 0** (the model is exact given capacity). **B: 0** found. **P (sim vs browser): not measurable here.** W1 facts: Chrome stalls with 0.10–0.12 s still buffered, while the sim stalls at 0; ML stalls in the browser come from replacement bursts. This favours fix 1. W1's r_ml calibration run on burned windows is the measurement.

## 5. Not avoidable with the current inputs (most of the regret)
- **C/L "risk weighting", 45% of slow regret** (a P20- or P50-scenario argmax matched the oracle). The slow band is calibrated (4.7 / 20.5 / 51.2%), so this is hindsight. Which scenario to trust is not identifiable from the inputs.
  - X2 tested exactly this: a student trained on the pick's per-scenario values plus history and state, cross-fit on train6.
  - The student alone added +2.04 J of regret per decision [+1.70, +2.39]; the top-3 restriction gave −0.002 [−0.036, +0.036].
  - Every risk variant that W3 or the audit tried lies on the lam frontier.
- **F-tail 37%** (capacity outside the band in the error's direction) and **F/L-shape 18%** (dip timing inside the band) are future information. The D1 ladder needs about 50% of the truth to reach +0.2 VMAF vs Fugu.
- Conclusion: about 0% of the regret is model or bug error, and at most about 15–20% of slow regret is avoidable by calibration or logic (fixes 1–4). The rest is forecast information. The binding Fugu VMAF gap cannot be closed by decision-rule fixes alone. The rebuffer-vs-BOLA cell can be moved by fix 1, which already beats the frontier.
