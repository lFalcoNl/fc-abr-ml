# R20 candidate development result (simulator only)

Date: 2026-11-12. Plan: `/home/user/main-wt/pipeline/r20/R20_CANDIDATE_PLAN.md` (criterion of section 4 used as registered; no threshold, setting or selection rule changed).
Scope executed: steps 0, 2, 3 (R20c only), 4, 5. Not done: R20d (no `util_alpha` run of any kind), step 6 (timeout model, T20), step 7 (browser).
Everything below is simulator evidence on already-used R19 windows. Half B was not untouched before these runs (plan 4.1).

## 1. Outcome

- **R20b (`r20b_5`) is the only candidate that passes the clean criterion 4.2** on half B, with the half-A sign condition met and no kill rule fired. Under 4.4 it is the provisional simulator choice.
- **R20a (`r20a`) fails 4.2**: slow share of sessions with a stall +1.23 points [+0.69, +1.83] (limit +1.0) and stalls per slow session +0.027 [+0.014, +0.041] (limit +0.02). Its kill rule did not fire (limit +0.03).
- **R20c (`r20c_e`) fails 4.2**: slow VMAF p5 -0.614 [-0.779, -0.459] against R19n (limit -0.5). Its own kill rule (against the weights-only candidate) did not fire, so it is alive as an add-on, but it is not a clean passer.
- There is **no second-ranked passer** for the browser pilot of 4.4 rule 4.

Key half-B numbers, slow stratum (1463 windows), candidate minus R19n [95% CI]:

| | R20a | R20b | R20c |
|---|---|---|---|
| Yin QoE | +151.9 (+5.99%) | +197.5 (+7.79%) | +199.6 (+7.87%) |
| mean VMAF | +0.225 | +0.216 | +0.165 |
| share with a stall (points) | +1.23 [+0.69, +1.83] | +0.82 [-0.20, +1.83] | +0.00 [-1.07, +1.08] |
| stalls per session | +0.027 | -0.011 | -0.095 |
| VMAF p5 | +0.02 | -0.33 | -0.61 |
| switches per session | +0.20 | +0.54 | +0.61 |

Normal stratum, half B (1537 windows): Yin QoE +12.3 (+0.22%) for R20a and +14.2 (+0.25%) for R20b and R20c; no stall, start-up or switch margin is touched; R20c's normal rows are identical to R20b's.

Points the owner should weigh before using the R20b pass:

- R20b's stall share on half B is above R19n at the point estimate (+0.82 points; the interval's upper end, +1.83, is close to the +2.0 limit). On half A it was -0.26 points. So R20b is not in the preferred group of 4.4 rule 2; it is chosen only because it is the single passer.
- The stall cost sits in the 1-3 Mbit/s bin on half B: share with a stall +2.87 points [0.00, +5.94], stall time +0.086 s [0.000, +0.190].
- B-unseen sensitivity (676 slow windows, no pass/fail role): R20b's share over 5 s of stall is +0.59 points [+0.15, +1.20] and stall time +0.054 s [+0.009, +0.107]; on the full half these are +0.14 points and +0.012 s. The full-half criterion lines pass, the unseen subset looks worse on stall tails.
- R20b costs worst-segment quality (VMAF p5 -0.33 on B, -0.23 on A), +0.5 switches and +8% bytes.
- The p99 stall-time line (limit 1.10 x R19n) passes on half B for all three (ratios 1.00, 0.90, 0.90) but would have failed on half A (1.10, 1.22, 1.22). The threshold applies to half B only; the statistic is unstable.

## 2. What was built (step 0)

- Work directory `/home/user/r20_work/cand20`: `tree` (copy of `simrun/tree`), `run_variant.sh`, `score_variant.py`, `tools/` (copied), `env.sh` pointing at this directory (python from the simrun venv).
- New module `tree/pipeline/r14/fcabr/fcabr/variants/r20.py` with levers `set`, `bufw`, `lowcap`, `util_alpha`, `rescue.t20`; two lines added to `variants/named.py`; overlays in `variants/configs/r20c/`. No top-level `fcabr/*.py` edited. R19n's identity tree hash in this tree is 4c6f982e.
- New tools: `tools/tails.py`, `tools/crit.py` (lines of 4.2 and kill rules), `tools/report.py`, `tools/cmp_port.py`, `tools/latency.py`; wrappers `go.sh` (ledger entry, then run) and `sc.sh` (score).
- Not exercised: `util_alpha` (R20d not allowed) and `rescue.t20` (copied unchanged from `r20_robust.py`; off until step 6). Both are untested in the merged module.

Identity (400 windows: 100 slow + 100 normal per half, `ids_ident400.txt`):

| overlay | content | rows differing from committed R19n |
|---|---|---|
| `r20_off` | no lever | 0 of 400 |
| `r20_same` | R19n's own values through `set`, `bufw` (w_lo = w_hi = R19n weights) and `lowcap` (per-second price 40) | 0 of 400 |

Port checks (100 half-A windows each, exact equality of row fields m, st, alt against the authors' stored rows):

| merged overlay | author rows | differ | rows differing from R19n (lever active) |
|---|---|---|---|
| `r20a` | design_forecast `fc_bufw_p80_A` | 0 of 100 | 35 |
| `r20b_5` | design_forecast `fc_bufw5_A` | 0 of 100 | 49 |
| `pc_evt15_l700` | design_robust `As/rb_evt15_l700` | 0 of 100 | 17 |
| `pc_q_bw` (3 scenarios, min_k 0) | design_planner `devA/q_bw` | 0 of 100 | 42 |

Decision latency (`tools/latency.py`: wall time of `decide()` over the first 2,000 decisions of simulator sessions, one process, one thread, idle machine):

| config | scenarios | mean ms | p50 | p99 | max |
|---|---|---|---|---|---|
| r19n | 3 | 16.4 | 15.3 | 32.6 | 43.6 |
| r20a | 4 | 17.2 | 16.4 | 34.5 | 38.0 |
| r20b_5 | 4 | 15.9 | 14.6 | 34.1 | 39.7 |
| pc_evt15_l700 | 3 | 15.2 | 13.9 | 31.6 | 41.1 |
| r19n (repeat) | 3 | 13.7 | 13.1 | 30.0 | 35.6 |

p99 with 4 scenarios is 34.5 ms, under the 45 ms limit, so the four-scenario form stands. The two R19n timings (32.6 and 30.0 ms) show about 2.5 ms of run-to-run noise, the same size as the 3-to-4-scenario difference. This times the controller in the simulator on simulated observations, not the browser decider with its HTTP round trip, and not the logged browser decisions (I did not load `sel_logs.pkl.gz`).

## 3. Half A (even ids): results and selections

Seven settings were tried on half A. Slow stratum (1537 windows), candidate minus R19n:

| setting | Yin QoE | mean VMAF | stalls / session | share with a stall (pt) | VMAF p5 | share over 5 s (pt) | switches |
|---|---|---|---|---|---|---|---|
| r20a | +156 (+6.43%) | +0.233 | +0.015 [+0.003, +0.027] | +0.52 [0.00, +1.11] | +0.01 | +0.26 | +0.20 |
| r20b_4 | +157 (+6.44%) | +0.167 | -0.077 [-0.114, -0.044] | -1.17 [-2.06, -0.26] | -0.27 | 0.00 | +0.33 |
| r20b_5 | +201 (+8.25%) | +0.219 | -0.051 [-0.088, -0.017] | -0.26 [-1.24, +0.73] | -0.23 | +0.20 | +0.55 |
| r20b_5h | +201 (+8.26%) | +0.287 | +0.034 [+0.020, +0.048] | +1.43 [+0.71, +2.19] | -0.01 | +0.33 | +0.43 |
| r20c_e (full) | +204 (+8.39%) | +0.137 | -0.212 [-0.316, -0.122] | -1.50 [-2.64, -0.33] | -0.56 | -0.52 | +0.65 |

Normal stratum, half A (1463 windows): Yin QoE +13.7 (r20a), +13.3 (r20b_4), +15.9 (r20b_5), +16.1 (r20b_5h); no stall change except r20b_5h, where one normal session gained a stall (+0.07 points).

- **R20b selection** (stalls <= 0, stall share <= +0.5 points, VMAF p5 loss < 0.3; then largest slow QoE gain): r20b_4 and r20b_5 qualify, r20b_5h does not. **Selected: r20b_5.**
- **Weights for R20c.** The plan says "chosen weights (a or b)" without a half-A rule. I applied the R20b-versus-R20a test of the R20b kill rule on half A: r20b_5 beats r20a by +1.82 points of QoE and -0.066 stalls per session, so R20c was built on r20b_5. This is my reading, written to RUNS.md before the R20c runs.
- **R20c form**, slow half A, form minus weights-only (r20b_5):

| form | share with a stall (pt) | stalls / session | stall time (s) | mean VMAF | VMAF p5 | eligible |
|---|---|---|---|---|---|---|
| r20c_s (hm3 < 1000, 120 per stall second) | -5.20 [-6.44, -4.04] | -0.277 | -0.161 | -0.203 | -1.104 | no (p5 loss >= 0.4, VMAF loss >= 0.10) |
| r20c_e (level8 < 700, 15 per stall event) | -1.24 [-1.94, -0.57] | -0.161 | -0.087 | -0.082 | -0.334 | yes |

  **Selected: r20c_e.** The per-second form removes far more stalls (under 1 Mbit/s: share with a stall -31.5 points) but breaks both quality limits of the selection rule.
- Full half-A run of r20c_e: slow rows equal the slow-only run (0 of 1537 differ); normal rows equal r20b_5 (0 of 1463 differ).
- Half-A kill rules: none fired for R20a or R20b.

## 4. Half B (odd ids), tables per stratum, criterion and kill rules

Settings were frozen in RUNS.md before the half-B runs; each candidate was run once and scored once.
Estimator: paired candidate minus R19n per window, mean per stratum, recording-clustered bootstrap, B = 10,000, seed 20050 (p99 rows: 2,000 draws). Table intervals come from `tools/tails.py`; the pass/fail lines use the intervals of the plan's `score_variant.py` command. Both use the same estimator with different random streams, so interval ends can differ in the last digit; no verdict depends on that.
Shares are shown as fractions (0.0123 = 1.23 points) unless marked "pt".

### Stratum: slow


**Half A (even ids), slow: 1537 windows, 1318 recordings. Candidate - R19n, mean difference [95% CI].**

| metric | R19n | R20a (r20a) | R20b (r20b_5) | R20c (r20c_e) |
|---|---|---|---|---|
| share with a stall | 0.2219 | +0.0052 [+0.0000, +0.0111] | -0.0026 [-0.0124, +0.0073] | -0.0150 [-0.0264, -0.0033] |
| mean VMAF | 88.873 | +0.233 [+0.211, +0.257] | +0.219 [+0.187, +0.250] | +0.137 [+0.092, +0.180] |
| P.1203 (O.46) | 3.6455 | +0.0181 [+0.0138, +0.0223] | +0.0199 [+0.0143, +0.0256] | +0.0240 [+0.0176, +0.0305] |
| stalls / session | 0.855 | +0.015 [+0.003, +0.027] | -0.051 [-0.088, -0.017] | -0.212 [-0.316, -0.122] |
| start-up (s) | 1.1097 | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| switches / session | 6.73 | +0.20 [+0.10, +0.30] | +0.55 [+0.43, +0.68] | +0.65 [+0.52, +0.78] |
| Yin QoE | 2433.8 | +156.4 [+140.8, +172.6] (+6.43%) | +200.8 [+182.5, +219.4] (+8.25%) | +204.1 [+186.0, +222.5] (+8.39%) |
| stall time (s) | 0.922 | -0.001 [-0.089, +0.055] | -0.011 [-0.102, +0.056] | -0.098 [-0.200, -0.017] |
| VMAF p5 | 75.130 | +0.007 [-0.065, +0.082] | -0.226 [-0.342, -0.106] | -0.560 [-0.735, -0.393] |
| delivered bitrate (kbit/s) | 2684.6 | +167.7 [+153.0, +183.0] (+6.25%) | +222.9 [+205.0, +241.5] (+8.30%) | +221.6 [+203.7, +240.1] (+8.25%) |
| bytes (MB) | 33.74 | +2.11 [+1.92, +2.30] (+6.24%) | +2.81 [+2.58, +3.04] (+8.31%) | +2.80 [+2.57, +3.03] (+8.29%) |
| share over 5 s of stall | 0.0416 | +0.0026 [+0.0006, +0.0053] | +0.0020 [-0.0026, +0.0065] | -0.0052 [-0.0121, +0.0013] |
| p99 stall time (s) | 15.175 | 16.757 (+1.581 [+0.000, +6.071]) | 18.469 (+3.294 [-1.151, +6.492]) | 18.469 (+3.294 [-3.021, +6.492]) |
| p99 start-up (s) | 8.924 | 8.924 (+0.000 [+0.000, +0.000]) | 8.924 (+0.000 [+0.000, +0.000]) | 8.924 (+0.000 [+0.000, +0.000]) |
| longest stall (s) | 108.3 | 79.6 | 79.6 | 79.6 |
| rows differing from R19n | - | 1043 | 1274 | 1297 |

**Half B (odd ids), slow: 1463 windows, 1286 recordings. Candidate - R19n, mean difference [95% CI].**

| metric | R19n | R20a (r20a) | R20b (r20b_5) | R20c (r20c_e) |
|---|---|---|---|---|
| share with a stall | 0.2133 | +0.0123 [+0.0069, +0.0183] | +0.0082 [-0.0014, +0.0183] | +0.0000 [-0.0107, +0.0108] |
| mean VMAF | 89.435 | +0.225 [+0.203, +0.247] | +0.216 [+0.185, +0.246] | +0.165 [+0.130, +0.199] |
| P.1203 (O.46) | 3.6962 | +0.0171 [+0.0128, +0.0211] | +0.0182 [+0.0127, +0.0237] | +0.0211 [+0.0153, +0.0268] |
| stalls / session | 0.634 | +0.027 [+0.014, +0.041] | -0.011 [-0.042, +0.018] | -0.095 [-0.155, -0.045] |
| start-up (s) | 1.0670 | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| switches / session | 6.68 | +0.20 [+0.10, +0.30] | +0.54 [+0.41, +0.66] | +0.61 [+0.48, +0.74] |
| Yin QoE | 2536.6 | +151.9 [+137.5, +166.5] (+5.99%) | +197.5 [+180.4, +215.1] (+7.79%) | +199.6 [+182.4, +217.4] (+7.87%) |
| stall time (s) | 0.745 | +0.040 [+0.008, +0.078] | +0.012 [-0.020, +0.045] | -0.031 [-0.069, +0.008] |
| VMAF p5 | 76.256 | +0.024 [-0.041, +0.085] | -0.332 [-0.458, -0.212] | -0.614 [-0.776, -0.456] |
| delivered bitrate (kbit/s) | 2776.6 | +167.1 [+152.5, +182.6] (+6.02%) | +220.5 [+202.7, +239.4] (+7.94%) | +220.5 [+202.5, +239.7] (+7.94%) |
| bytes (MB) | 34.91 | +2.09 [+1.91, +2.28] (+5.99%) | +2.77 [+2.55, +3.00] (+7.93%) | +2.77 [+2.55, +3.00] (+7.94%) |
| share over 5 s of stall | 0.0287 | +0.0021 [-0.0007, +0.0054] | +0.0014 [-0.0020, +0.0048] | -0.0021 [-0.0062, +0.0020] |
| p99 stall time (s) | 11.811 | 11.811 (+0.000 [-1.396, +5.888]) | 10.657 (-1.154 [-3.602, +0.306]) | 10.657 (-1.154 [-3.750, +0.381]) |
| p99 start-up (s) | 8.473 | 8.473 (+0.000 [+0.000, +0.000]) | 8.473 (+0.000 [+0.000, +0.000]) | 8.473 (+0.000 [+0.000, +0.000]) |
| longest stall (s) | 153.2 | 153.2 | 153.2 | 153.2 |
| rows differing from R19n | - | 991 | 1195 | 1229 |

**Half B, slow: arm means on the same windows (R19n, candidates, four comparators; committed simulator rows).**

| metric | R19n | R20a | R20b | R20c | ThroughputRule | BOLA | RobustMPC | Fugu |
|---|---|---|---|---|---|---|---|---|
| share with a stall | 0.2133 | 0.2256 | 0.2215 | 0.2133 | 0.5769 | 0.5482 | 0.8442 | 0.8927 |
| mean VMAF | 89.435 | 89.659 | 89.650 | 89.600 | 84.242 | 81.712 | 85.256 | 88.762 |
| P.1203 (O.46) | 3.6962 | 3.7133 | 3.7144 | 3.7173 | 3.1328 | 3.0327 | 2.8457 | 2.6975 |
| stalls / session | 0.634 | 0.660 | 0.623 | 0.539 | 1.357 | 1.021 | 3.107 | 6.605 |
| start-up (s) | 1.0670 | 1.0670 | 1.0670 | 1.0670 | 1.0161 | 1.0161 | 1.0670 | 1.0670 |
| switches / session | 6.68 | 6.88 | 7.22 | 7.30 | 9.54 | 11.86 | 17.89 | 19.81 |
| Yin QoE | 2536.6 | 2688.5 | 2734.1 | 2736.2 | 1945.1 | 1831.0 | 1636.9 | 1603.5 |
| stall time (s) | 0.745 | 0.786 | 0.757 | 0.715 | 1.249 | 0.914 | 4.645 | 12.519 |
| VMAF p5 | 76.256 | 76.280 | 75.924 | 75.643 | 64.973 | 48.016 | 65.970 | 76.833 |
| delivered bitrate (kbit/s) | 2776.6 | 2943.7 | 2997.1 | 2997.1 | 2313.6 | 2211.9 | 2348.7 | 2884.3 |
| bytes (MB) | 34.91 | 37.01 | 37.68 | 37.69 | 36.09 | 34.61 | 37.96 | 42.24 |
| share over 5 s of stall | 0.0287 | 0.0308 | 0.0301 | 0.0267 | 0.0499 | 0.0314 | 0.3260 | 0.6179 |
| p99 stall time (s) | 11.811 | 11.811 | 10.657 | 10.657 | 13.851 | 9.506 | 26.713 | 62.004 |
| p99 start-up (s) | 8.473 | 8.473 | 8.473 | 8.473 | 7.524 | 7.524 | 8.473 | 8.473 |

**Half B, slow: candidate - comparator, paired mean difference [95% CI] (six criterion metrics and Yin QoE).**

| candidate | comparator | share with a stall | mean VMAF | P.1203 | stalls / session | start-up (s) | switches | Yin QoE |
|---|---|---|---|---|---|---|---|---|
| R20a | ThroughputRule | -0.3513 [-0.3824, -0.3189] | +5.418 [+5.134, +5.704] | +0.5805 [+0.5534, +0.6070] | -0.697 [-0.800, -0.591] | +0.0509 [+0.0205, +0.0831] | -2.66 [-2.97, -2.36] | +743.4 [+706.1, +780.7] |
| R20a | BOLA | -0.3226 [-0.3550, -0.2905] | +7.947 [+7.635, +8.266] | +0.6806 [+0.6503, +0.7120] | -0.361 [-0.452, -0.265] | +0.0509 [+0.0212, +0.0824] | -4.98 [-5.38, -4.58] | +857.5 [+816.5, +899.3] |
| R20a | RobustMPC | -0.6186 [-0.6459, -0.5910] | +4.403 [+4.179, +4.624] | +0.8676 [+0.8416, +0.8940] | -2.446 [-2.576, -2.310] | +0.0000 [+0.0000, +0.0000] | -11.01 [-11.37, -10.64] | +1051.6 [+1020.3, +1082.2] |
| R20a | Fugu | -0.6671 [-0.6920, -0.6418] | +0.897 [+0.748, +1.044] | +1.0158 [+0.9832, +1.0486] | -5.945 [-6.144, -5.747] | +0.0000 [+0.0000, +0.0000] | -12.93 [-13.27, -12.58] | +1085.0 [+896.7, +1320.0] |
| R20b | ThroughputRule | -0.3554 [-0.3863, -0.3237] | +5.409 [+5.125, +5.690] | +0.5816 [+0.5551, +0.6078] | -0.735 [-0.831, -0.635] | +0.0509 [+0.0205, +0.0831] | -2.32 [-2.62, -2.02] | +789.0 [+750.2, +828.2] |
| R20b | BOLA | -0.3267 [-0.3585, -0.2956] | +7.938 [+7.628, +8.255] | +0.6817 [+0.6517, +0.7129] | -0.398 [-0.482, -0.311] | +0.0509 [+0.0212, +0.0824] | -4.64 [-5.04, -4.24] | +903.1 [+861.1, +946.1] |
| R20b | RobustMPC | -0.6227 [-0.6495, -0.5956] | +4.394 [+4.175, +4.610] | +0.8687 [+0.8429, +0.8946] | -2.484 [-2.611, -2.354] | +0.0000 [+0.0000, +0.0000] | -10.67 [-11.03, -10.31] | +1097.2 [+1064.7, +1129.4] |
| R20b | Fugu | -0.6712 [-0.6965, -0.6456] | +0.888 [+0.738, +1.033] | +1.0169 [+0.9843, +1.0495] | -5.982 [-6.178, -5.787] | +0.0000 [+0.0000, +0.0000] | -12.59 [-12.93, -12.24] | +1130.5 [+941.4, +1365.1] |
| R20c | ThroughputRule | -0.3636 [-0.3936, -0.3326] | +5.358 [+5.079, +5.635] | +0.5844 [+0.5580, +0.6103] | -0.819 [-0.901, -0.738] | +0.0509 [+0.0205, +0.0831] | -2.25 [-2.55, -1.93] | +791.1 [+752.5, +830.2] |
| R20c | BOLA | -0.3349 [-0.3661, -0.3043] | +7.888 [+7.580, +8.203] | +0.6846 [+0.6547, +0.7155] | -0.483 [-0.548, -0.417] | +0.0509 [+0.0212, +0.0824] | -4.56 [-4.97, -4.16] | +905.2 [+863.5, +947.9] |
| R20c | RobustMPC | -0.6309 [-0.6575, -0.6041] | +4.343 [+4.130, +4.555] | +0.8715 [+0.8461, +0.8971] | -2.568 [-2.693, -2.443] | +0.0000 [+0.0000, +0.0000] | -10.59 [-10.96, -10.23] | +1099.3 [+1066.9, +1131.5] |
| R20c | Fugu | -0.6794 [-0.7043, -0.6535] | +0.838 [+0.691, +0.979] | +1.0198 [+0.9875, +1.0521] | -6.066 [-6.265, -5.871] | +0.0000 [+0.0000, +0.0000] | -12.51 [-12.85, -12.17] | +1132.6 [+943.7, +1367.7] |

**Half B, slow: by mean capacity of the window (Mbit/s). Candidate - R19n; stall time (s) with 95% CI, then share with a stall (points), Yin QoE, mean VMAF, VMAF p5.**

| bin | n | R19n stall time | candidate | stall time diff | share with a stall (pt) | Yin QoE | mean VMAF | VMAF p5 |
|---|---|---|---|---|---|---|---|---|
| <1 | 163 | 3.670 | R20a | +0.036 [-0.006, +0.094] | +1.84 [+0.00, +4.24] | -1.0 [-5.3, +2.5] | +0.040 [-0.006, +0.095] | -0.007 [-0.020, +0.000] |
| <1 | 163 | 3.670 | R20b | -0.071 [-0.202, +0.050] | -2.45 [-6.63, +1.82] | +3.6 [-4.5, +12.2] | -0.126 [-0.225, -0.034] | -0.311 [-0.661, +0.018] |
| <1 | 163 | 3.670 | R20c | -0.427 [-0.643, -0.239] | -9.20 [-14.37, -4.29] | +16.9 [+5.3, +29.5] | -0.504 [-0.666, -0.356] | -2.225 [-3.136, -1.451] |
| 1-3 | 314 | 0.606 | R20a | +0.131 [+0.023, +0.295] | +2.55 [+0.95, +4.47] | +29.0 [+15.2, +41.5] | +0.203 [+0.148, +0.262] | -0.095 [-0.244, +0.016] |
| 1-3 | 314 | 0.606 | R20b | +0.086 [+0.000, +0.190] | +2.87 [+0.00, +5.94] | +24.2 [+11.0, +37.7] | +0.107 [+0.029, +0.184] | -0.677 [-1.012, -0.376] |
| 1-3 | 314 | 0.606 | R20c | +0.071 [-0.016, +0.177] | +2.23 [-0.95, +5.41] | +25.2 [+12.0, +38.7] | +0.088 [+0.015, +0.160] | -0.870 [-1.257, -0.511] |
| 3-6.6 | 669 | 0.267 | R20a | +0.019 [-0.014, +0.048] | +0.75 [+0.15, +1.48] | +207.1 [+185.4, +229.9] | +0.272 [+0.244, +0.303] | +0.027 [-0.068, +0.119] |
| 3-6.6 | 669 | 0.267 | R20b | +0.015 [-0.022, +0.047] | +0.90 [-0.29, +2.10] | +277.2 [+251.6, +303.7] | +0.319 [+0.280, +0.358] | -0.334 [-0.505, -0.178] |
| 3-6.6 | 669 | 0.267 | R20c | +0.016 [-0.021, +0.047] | +1.05 [+0.00, +2.22] | +278.2 [+252.4, +305.3] | +0.312 [+0.273, +0.351] | -0.371 [-0.545, -0.214] |
| 6.6-20 | 202 | 0.319 | R20a | -0.003 [-0.106, +0.071] | +0.50 [+0.00, +1.50] | +348.0 [+290.8, +407.3] | +0.355 [+0.292, +0.420] | +0.203 [-0.031, +0.447] |
| 6.6-20 | 202 | 0.319 | R20b | -0.041 [-0.148, +0.037] | +0.00 [-1.98, +1.98] | +447.9 [+383.1, +515.4] | +0.418 [+0.346, +0.494] | -0.050 [-0.427, +0.318] |
| 6.6-20 | 202 | 0.319 | R20c | -0.041 [-0.148, +0.037] | +0.00 [-1.98, +1.98] | +447.3 [+383.0, +514.8] | +0.411 [+0.337, +0.487] | -0.120 [-0.535, +0.280] |
| >20 | 115 | 0.511 | R20a | +0.002 [+0.000, +0.005] | +0.87 [+0.00, +2.63] | +38.8 [+20.9, +59.7] | +0.037 [+0.016, +0.061] | +0.056 [-0.127, +0.281] |
| >20 | 115 | 0.511 | R20b | +0.002 [-0.001, +0.005] | +0.87 [+0.00, +2.63] | +42.3 [+24.5, +63.1] | +0.037 [+0.004, +0.066] | +0.093 [-0.201, +0.400] |
| >20 | 115 | 0.511 | R20c | +0.002 [-0.001, +0.005] | +0.87 [+0.00, +2.63] | +42.3 [+24.5, +63.1] | +0.037 [+0.004, +0.066] | +0.093 [-0.201, +0.400] |

**B-unseen sensitivity, slow (odd ids not in design_forecast/out/ids_B_fc.txt or design_planner/ids_devB.txt; no pass/fail role). Candidate - R19n.**

| metric | R20a (n=676) | R20b (n=676) | R20c (n=676) |
|---|---|---|---|
| share with a stall | +0.0104 [+0.0030, +0.0191] | +0.0104 [-0.0044, +0.0254] | +0.0030 [-0.0133, +0.0194] |
| mean VMAF | +0.235 [+0.206, +0.264] | +0.224 [+0.181, +0.266] | +0.177 [+0.127, +0.226] |
| P.1203 (O.46) | +0.0202 [+0.0141, +0.0264] | +0.0169 [+0.0083, +0.0255] | +0.0181 [+0.0088, +0.0271] |
| stalls / session | +0.024 [+0.010, +0.040] | -0.007 [-0.056, +0.035] | -0.098 [-0.201, -0.018] |
| start-up (s) | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| switches / session | +0.25 [+0.10, +0.39] | +0.62 [+0.43, +0.81] | +0.67 [+0.47, +0.87] |
| Yin QoE | +153.6 [+132.8, +175.2] (+5.96%) | +198.5 [+172.9, +225.5] (+7.70%) | +201.6 [+175.8, +228.8] (+7.82%) |
| stall time (s) | +0.041 [+0.016, +0.074] | +0.054 [+0.009, +0.107] | +0.005 [-0.052, +0.064] |
| VMAF p5 | +0.051 [-0.038, +0.141] | -0.254 [-0.434, -0.080] | -0.473 [-0.690, -0.268] |
| delivered bitrate (kbit/s) | +170.7 [+149.5, +192.2] | +227.5 [+201.3, +254.5] | +228.0 [+201.6, +255.2] |
| bytes (MB) | +2.13 [+1.86, +2.39] | +2.85 [+2.53, +3.19] | +2.86 [+2.53, +3.20] |
| share over 5 s of stall | +0.0030 [+0.0000, +0.0075] | +0.0059 [+0.0015, +0.0120] | +0.0000 [-0.0074, +0.0074] |

### Stratum: normal


**Half A (even ids), normal: 1463 windows, 1429 recordings. Candidate - R19n, mean difference [95% CI].**

| metric | R19n | R20a (r20a) | R20b (r20b_5) | R20c (r20c_e) |
|---|---|---|---|---|
| share with a stall | 0.0014 | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| mean VMAF | 97.226 | +0.012 [+0.008, +0.017] | +0.013 [+0.009, +0.018] | +0.013 [+0.009, +0.018] |
| P.1203 (O.46) | 4.4918 | +0.0010 [+0.0006, +0.0014] | +0.0009 [+0.0005, +0.0014] | +0.0009 [+0.0005, +0.0014] |
| stalls / session | 0.001 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| start-up (s) | 0.1329 | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| switches / session | 1.31 | -0.02 [-0.04, -0.01] | -0.03 [-0.05, -0.01] | -0.03 [-0.05, -0.01] |
| Yin QoE | 5702.1 | +13.7 [+9.1, +19.0] (+0.24%) | +15.9 [+10.9, +21.6] (+0.28%) | +15.9 [+10.9, +21.6] (+0.28%) |
| stall time (s) | 0.001 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| VMAF p5 | 94.910 | +0.004 [+0.001, +0.009] | -0.018 [-0.050, +0.006] | -0.018 [-0.050, +0.006] |
| delivered bitrate (kbit/s) | 5791.8 | +13.0 [+8.5, +17.7] (+0.22%) | +15.2 [+10.3, +20.3] (+0.26%) | +15.2 [+10.3, +20.3] (+0.26%) |
| bytes (MB) | 72.67 | +0.16 [+0.11, +0.22] (+0.22%) | +0.19 [+0.13, +0.26] (+0.26%) | +0.19 [+0.13, +0.26] (+0.26%) |
| share over 5 s of stall | 0.0000 | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| p99 stall time (s) | 0.000 | 0.000 (+0.000 [+0.000, +0.000]) | 0.000 (+0.000 [+0.000, +0.000]) | 0.000 (+0.000 [+0.000, +0.000]) |
| p99 start-up (s) | 1.003 | 1.003 (+0.000 [+0.000, +0.000]) | 1.003 (+0.000 [+0.000, +0.000]) | 1.003 (+0.000 [+0.000, +0.000]) |
| longest stall (s) | 0.5 | 0.5 | 0.5 | 0.5 |
| rows differing from R19n | - | 68 | 92 | 92 |

**Half B (odd ids), normal: 1537 windows, 1497 recordings. Candidate - R19n, mean difference [95% CI].**

| metric | R19n | R20a (r20a) | R20b (r20b_5) | R20c (r20c_e) |
|---|---|---|---|---|
| share with a stall | 0.0013 | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| mean VMAF | 97.242 | +0.011 [+0.007, +0.016] | +0.012 [+0.008, +0.018] | +0.012 [+0.008, +0.018] |
| P.1203 (O.46) | 4.4934 | +0.0008 [+0.0004, +0.0011] | +0.0008 [+0.0005, +0.0012] | +0.0008 [+0.0005, +0.0012] |
| stalls / session | 0.002 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| start-up (s) | 0.1280 | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| switches / session | 1.24 | -0.01 [-0.03, -0.00] | -0.02 [-0.04, -0.01] | -0.02 [-0.04, -0.01] |
| Yin QoE | 5716.6 | +12.3 [+7.6, +17.9] (+0.22%) | +14.2 [+9.1, +20.0] (+0.25%) | +14.2 [+9.1, +20.0] (+0.25%) |
| stall time (s) | 0.001 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| VMAF p5 | 95.031 | +0.005 [+0.000, +0.012] | -0.014 [-0.044, +0.006] | -0.014 [-0.044, +0.006] |
| delivered bitrate (kbit/s) | 5804.5 | +12.1 [+7.4, +17.5] (+0.21%) | +13.7 [+8.6, +19.3] (+0.24%) | +13.7 [+8.6, +19.3] (+0.24%) |
| bytes (MB) | 72.82 | +0.15 [+0.09, +0.22] (+0.21%) | +0.17 [+0.11, +0.24] (+0.24%) | +0.17 [+0.11, +0.24] (+0.24%) |
| share over 5 s of stall | 0.0000 | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| p99 stall time (s) | 0.000 | 0.000 (+0.000 [+0.000, +0.000]) | 0.000 (+0.000 [+0.000, +0.000]) | 0.000 (+0.000 [+0.000, +0.000]) |
| p99 start-up (s) | 1.003 | 1.003 (+0.000 [+0.000, +0.000]) | 1.003 (+0.000 [+0.000, +0.000]) | 1.003 (+0.000 [+0.000, +0.000]) |
| longest stall (s) | 0.8 | 0.8 | 0.8 | 0.8 |
| rows differing from R19n | - | 58 | 72 | 72 |

**Half B, normal: arm means on the same windows (R19n, candidates, four comparators; committed simulator rows).**

| metric | R19n | R20a | R20b | R20c | ThroughputRule | BOLA | RobustMPC | Fugu |
|---|---|---|---|---|---|---|---|---|
| share with a stall | 0.0013 | 0.0013 | 0.0013 | 0.0013 | 0.0247 | 0.0208 | 0.0228 | 0.0267 |
| mean VMAF | 97.242 | 97.254 | 97.255 | 97.255 | 97.111 | 96.952 | 97.103 | 97.275 |
| P.1203 (O.46) | 4.4934 | 4.4942 | 4.4943 | 4.4943 | 4.4709 | 4.4604 | 4.4476 | 4.4715 |
| stalls / session | 0.002 | 0.002 | 0.002 | 0.002 | 0.031 | 0.025 | 0.059 | 0.091 |
| start-up (s) | 0.1280 | 0.1280 | 0.1280 | 0.1280 | 0.1281 | 0.1281 | 0.1280 | 0.1280 |
| switches / session | 1.24 | 1.23 | 1.22 | 1.22 | 1.45 | 1.64 | 5.92 | 5.18 |
| Yin QoE | 5716.6 | 5728.9 | 5730.8 | 5730.8 | 5684.1 | 5664.7 | 5474.7 | 5578.3 |
| stall time (s) | 0.001 | 0.001 | 0.001 | 0.001 | 0.011 | 0.006 | 0.039 | 0.052 |
| VMAF p5 | 95.031 | 95.037 | 95.018 | 95.018 | 94.326 | 93.083 | 94.471 | 95.405 |
| delivered bitrate (kbit/s) | 5804.5 | 5816.6 | 5818.2 | 5818.2 | 5786.4 | 5771.0 | 5726.5 | 5806.9 |
| bytes (MB) | 72.82 | 72.97 | 72.99 | 72.99 | 72.95 | 72.75 | 72.96 | 72.70 |
| share over 5 s of stall | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0020 | 0.0046 |
| p99 stall time (s) | 0.000 | 0.000 | 0.000 | 0.000 | 0.246 | 0.188 | 1.027 | 1.492 |
| p99 start-up (s) | 1.003 | 1.003 | 1.003 | 1.003 | 1.004 | 1.004 | 1.003 | 1.003 |

**Half B, normal: candidate - comparator, paired mean difference [95% CI] (six criterion metrics and Yin QoE).**

| candidate | comparator | share with a stall | mean VMAF | P.1203 | stalls / session | start-up (s) | switches | Yin QoE |
|---|---|---|---|---|---|---|---|---|
| R20a | ThroughputRule | -0.0234 [-0.0313, -0.0163] | +0.143 [+0.071, +0.225] | +0.0233 [+0.0164, +0.0309] | -0.029 [-0.039, -0.019] | -0.0001 [-0.0003, -0.0000] | -0.22 [-0.29, -0.15] | +44.8 [+27.9, +63.3] |
| R20a | BOLA | -0.0195 [-0.0266, -0.0130] | +0.302 [+0.212, +0.401] | +0.0338 [+0.0251, +0.0433] | -0.023 [-0.034, -0.014] | -0.0001 [-0.0003, -0.0000] | -0.41 [-0.54, -0.29] | +64.3 [+43.8, +86.9] |
| R20a | RobustMPC | -0.0215 [-0.0294, -0.0143] | +0.151 [+0.113, +0.195] | +0.0466 [+0.0377, +0.0560] | -0.057 [-0.091, -0.032] | +0.0000 [+0.0000, +0.0000] | -4.69 [-4.81, -4.58] | +254.2 [+239.3, +270.1] |
| R20a | Fugu | -0.0254 [-0.0340, -0.0175] | -0.021 [-0.034, -0.009] | +0.0227 [+0.0154, +0.0310] | -0.089 [-0.132, -0.052] | +0.0000 [+0.0000, +0.0000] | -3.95 [-4.02, -3.89] | +150.6 [+143.1, +158.0] |
| R20b | ThroughputRule | -0.0234 [-0.0313, -0.0163] | +0.144 [+0.072, +0.226] | +0.0234 [+0.0165, +0.0309] | -0.029 [-0.039, -0.019] | -0.0001 [-0.0003, -0.0000] | -0.23 [-0.30, -0.15] | +46.6 [+29.5, +65.3] |
| R20b | BOLA | -0.0195 [-0.0266, -0.0130] | +0.303 [+0.213, +0.402] | +0.0339 [+0.0252, +0.0434] | -0.023 [-0.034, -0.014] | -0.0001 [-0.0003, -0.0000] | -0.41 [-0.54, -0.29] | +66.1 [+45.6, +88.9] |
| R20b | RobustMPC | -0.0215 [-0.0294, -0.0143] | +0.152 [+0.114, +0.197] | +0.0467 [+0.0377, +0.0561] | -0.057 [-0.091, -0.032] | +0.0000 [+0.0000, +0.0000] | -4.70 [-4.82, -4.59] | +256.1 [+240.8, +272.4] |
| R20b | Fugu | -0.0254 [-0.0340, -0.0175] | -0.020 [-0.032, -0.008] | +0.0228 [+0.0155, +0.0311] | -0.089 [-0.132, -0.052] | +0.0000 [+0.0000, +0.0000] | -3.96 [-4.03, -3.90] | +152.5 [+145.0, +159.9] |
| R20c | ThroughputRule | -0.0234 [-0.0313, -0.0163] | +0.144 [+0.072, +0.226] | +0.0234 [+0.0165, +0.0309] | -0.029 [-0.039, -0.019] | -0.0001 [-0.0003, -0.0000] | -0.23 [-0.30, -0.15] | +46.6 [+29.5, +65.3] |
| R20c | BOLA | -0.0195 [-0.0266, -0.0130] | +0.303 [+0.213, +0.402] | +0.0339 [+0.0252, +0.0434] | -0.023 [-0.034, -0.014] | -0.0001 [-0.0003, -0.0000] | -0.41 [-0.54, -0.29] | +66.1 [+45.6, +88.9] |
| R20c | RobustMPC | -0.0215 [-0.0294, -0.0143] | +0.152 [+0.114, +0.197] | +0.0467 [+0.0377, +0.0561] | -0.057 [-0.091, -0.032] | +0.0000 [+0.0000, +0.0000] | -4.70 [-4.82, -4.59] | +256.1 [+240.8, +272.4] |
| R20c | Fugu | -0.0254 [-0.0340, -0.0175] | -0.020 [-0.032, -0.008] | +0.0228 [+0.0155, +0.0311] | -0.089 [-0.132, -0.052] | +0.0000 [+0.0000, +0.0000] | -3.96 [-4.03, -3.90] | +152.5 [+145.0, +159.9] |

**Half B, normal: by mean capacity of the window (Mbit/s). Candidate - R19n; stall time (s) with 95% CI, then share with a stall (points), Yin QoE, mean VMAF, VMAF p5.**

| bin | n | R19n stall time | candidate | stall time diff | share with a stall (pt) | Yin QoE | mean VMAF | VMAF p5 |
|---|---|---|---|---|---|---|---|---|
| <1 | 0 | - | R20a | - | - | - | - | - |
| <1 | 0 | - | R20b | - | - | - | - | - |
| <1 | 0 | - | R20c | - | - | - | - | - |
| 1-3 | 0 | - | R20a | - | - | - | - | - |
| 1-3 | 0 | - | R20b | - | - | - | - | - |
| 1-3 | 0 | - | R20c | - | - | - | - | - |
| 3-6.6 | 5 | 0.000 | R20a | +0.000 [+0.000, +0.000] | +0.00 [+0.00, +0.00] | +444.0 [+0.0, +1092.0] | +0.395 [+0.000, +1.025] | +0.000 [+0.000, +0.000] |
| 3-6.6 | 5 | 0.000 | R20b | +0.000 [+0.000, +0.000] | +0.00 [+0.00, +0.00] | +534.0 [+90.0, +1092.0] | +0.462 [+0.067, +1.025] | +0.000 [+0.000, +0.000] |
| 3-6.6 | 5 | 0.000 | R20c | +0.000 [+0.000, +0.000] | +0.00 [+0.00, +0.00] | +534.0 [+90.0, +1092.0] | +0.462 [+0.067, +1.025] | +0.000 [+0.000, +0.000] |
| 6.6-20 | 132 | 0.006 | R20a | +0.000 [+0.000, +0.000] | +0.00 [+0.00, +0.00] | +116.2 [+68.4, +171.8] | +0.108 [+0.065, +0.160] | +0.042 [+0.007, +0.088] |
| 6.6-20 | 132 | 0.006 | R20b | +0.000 [+0.000, +0.000] | +0.00 [+0.00, +0.00] | +132.1 [+81.2, +189.4] | +0.117 [+0.071, +0.170] | -0.057 [-0.234, +0.063] |
| 6.6-20 | 132 | 0.006 | R20c | +0.000 [+0.000, +0.000] | +0.00 [+0.00, +0.00] | +132.1 [+81.2, +189.4] | +0.117 [+0.071, +0.170] | -0.057 [-0.234, +0.063] |
| >20 | 1400 | 0.000 | R20a | +0.000 [+0.000, +0.000] | +0.00 [+0.00, +0.00] | +1.0 [+0.3, +1.9] | +0.001 [+0.000, +0.002] | +0.002 [-0.002, +0.008] |
| >20 | 1400 | 0.000 | R20b | +0.000 [+0.000, +0.000] | +0.00 [+0.00, +0.00] | +1.2 [+0.5, +2.2] | +0.001 [+0.000, +0.002] | -0.010 [-0.037, +0.006] |
| >20 | 1400 | 0.000 | R20c | +0.000 [+0.000, +0.000] | +0.00 [+0.00, +0.00] | +1.2 [+0.5, +2.2] | +0.001 [+0.000, +0.002] | -0.010 [-0.037, +0.006] |

**B-unseen sensitivity, normal (odd ids not in design_forecast/out/ids_B_fc.txt or design_planner/ids_devB.txt; no pass/fail role). Candidate - R19n.**

| metric | R20a (n=1170) | R20b (n=1170) | R20c (n=1170) |
|---|---|---|---|
| share with a stall | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| mean VMAF | +0.011 [+0.006, +0.017] | +0.012 [+0.007, +0.018] | +0.012 [+0.007, +0.018] |
| P.1203 (O.46) | +0.0007 [+0.0003, +0.0011] | +0.0007 [+0.0004, +0.0011] | +0.0007 [+0.0004, +0.0011] |
| stalls / session | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| start-up (s) | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |
| switches / session | -0.01 [-0.03, +0.00] | -0.02 [-0.04, -0.00] | -0.02 [-0.04, -0.00] |
| Yin QoE | +11.9 [+6.5, +18.4] (+0.21%) | +13.6 [+7.8, +20.4] (+0.24%) | +13.6 [+7.8, +20.4] (+0.24%) |
| stall time (s) | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| VMAF p5 | +0.006 [+0.001, +0.012] | -0.020 [-0.057, +0.006] | -0.020 [-0.057, +0.006] |
| delivered bitrate (kbit/s) | +11.7 [+6.5, +17.9] | +13.2 [+7.7, +19.7] | +13.2 [+7.7, +19.7] |
| bytes (MB) | +0.15 [+0.08, +0.22] | +0.16 [+0.09, +0.24] | +0.16 [+0.09, +0.24] |
| share over 5 s of stall | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] | +0.0000 [+0.0000, +0.0000] |

### Pass/fail of every line of section 4.2 (half B) and the half-A sign condition (4.1)

| group | line | R20a | R20b | R20c |
|---|---|---|---|---|
| slow better | mean VMAF: diff >= +0.15 and CI low > 0 | PASS: +0.225 [+0.203, +0.247] | PASS: +0.216 [+0.185, +0.246] | PASS: +0.165 [+0.130, +0.199] |
| slow better | Yin QoE: diff >= +4% of R19n slow mean and CI low > 0 | PASS: +151.9 [+137.1, +166.6] = +5.99% | PASS: +197.5 [+179.8, +215.0] = +7.79% | PASS: +199.6 [+181.6, +217.2] = +7.87% |
| slow better | P.1203: CI low > -0.01 | PASS: +0.0171 [+0.0128, +0.0214] | PASS: +0.0182 [+0.0126, +0.0238] | PASS: +0.0211 [+0.0153, +0.0269] |
| slow no harm | share with a stall: diff <= +1.0 pt and CI high <= +2.0 pt | **FAIL**: +1.23 pt [+0.69, +1.83] | PASS: +0.82 pt [-0.20, +1.83] | PASS: +0.00 pt [-1.07, +1.08] |
| slow no harm | stalls per session: diff <= +0.02 and CI high <= +0.05 | **FAIL**: +0.027 [+0.014, +0.041] | PASS: -0.011 [-0.042, +0.018] | PASS: -0.095 [-0.155, -0.045] |
| slow no harm | stall time: CI high <= +0.10 s | PASS: +0.040 [+0.009, +0.077] | PASS: +0.012 [-0.020, +0.044] | PASS: -0.031 [-0.068, +0.007] |
| slow no harm | share over 5 s of stall: diff <= +0.5 pt | PASS: +0.21 pt [-0.07, +0.54] (R19n 2.87%) | PASS: +0.14 pt [-0.20, +0.48] (R19n 2.87%) | PASS: -0.21 pt [-0.62, +0.20] (R19n 2.87%) |
| slow no harm | p99 stall time <= 1.10 x R19n's | PASS: 11.811 s vs R19n 11.811 s (ratio 1.000) | PASS: 10.657 s vs R19n 11.811 s (ratio 0.902) | PASS: 10.657 s vs R19n 11.811 s (ratio 0.902) |
| slow no harm | start-up: CI high <= +0.02 s | PASS: +0.0000 [+0.0000, +0.0000] | PASS: +0.0000 [+0.0000, +0.0000] | PASS: +0.0000 [+0.0000, +0.0000] |
| slow no harm | p99 start-up <= R19n's + 0.10 s | PASS: 8.473 s vs R19n 8.473 s (+0.000) | PASS: 8.473 s vs R19n 8.473 s (+0.000) | PASS: 8.473 s vs R19n 8.473 s (+0.000) |
| slow no harm | switches per session: diff <= +1.0 | PASS: +0.20 [+0.10, +0.30] | PASS: +0.54 [+0.41, +0.67] | PASS: +0.61 [+0.48, +0.75] |
| slow no harm | VMAF p5: diff >= -0.5 | PASS: +0.024 [-0.040, +0.085] | PASS: -0.332 [-0.458, -0.212] | **FAIL**: -0.614 [-0.779, -0.459] |
| normal no harm | mean VMAF: CI low >= -0.02 | PASS: +0.0113 [+0.0070, +0.0165] | PASS: +0.0124 [+0.0078, +0.0177] | PASS: +0.0124 [+0.0078, +0.0177] |
| normal no harm | P.1203: CI low >= -0.005 | PASS: +0.00075 [+0.00044, +0.00111] | PASS: +0.00081 [+0.00048, +0.00118] | PASS: +0.00081 [+0.00048, +0.00118] |
| normal no harm | share with a stall: diff <= +0.1 pt | PASS: +0.000 pt [+0.000, +0.000] | PASS: +0.000 pt [+0.000, +0.000] | PASS: +0.000 pt [+0.000, +0.000] |
| normal no harm | stalls per session: diff <= +0.002 | PASS: +0.0000 [+0.0000, +0.0000] | PASS: +0.0000 [+0.0000, +0.0000] | PASS: +0.0000 [+0.0000, +0.0000] |
| normal no harm | start-up: CI high <= +0.01 s | PASS: +0.0000 [+0.0000, +0.0000] | PASS: +0.0000 [+0.0000, +0.0000] | PASS: +0.0000 [+0.0000, +0.0000] |
| normal no harm | switches: diff <= +0.1 | PASS: -0.014 [-0.027, -0.001] | PASS: -0.021 [-0.037, -0.006] | PASS: -0.021 [-0.037, -0.006] |
| normal no harm | Yin QoE: CI low >= -5 | PASS: +12.3 [+7.5, +18.0] = +0.22% | PASS: +14.2 [+9.0, +20.1] = +0.25% | PASS: +14.2 [+9.0, +20.1] = +0.25% |
| comparator signs | slow: keep R19n's advantage over ThroughputRule on any_stall | PASS: cand 0.2256, R19n 0.2133, ThroughputRule 0.5769 | PASS: cand 0.2215, R19n 0.2133, ThroughputRule 0.5769 | PASS: cand 0.2133, R19n 0.2133, ThroughputRule 0.5769 |
| comparator signs | slow: keep R19n's advantage over ThroughputRule on stall_count | PASS: cand 0.6603, R19n 0.6336, ThroughputRule 1.3575 | PASS: cand 0.6227, R19n 0.6336, ThroughputRule 1.3575 | PASS: cand 0.5386, R19n 0.6336, ThroughputRule 1.3575 |
| comparator signs | slow: keep R19n's advantage over ThroughputRule on vmaf_mean | PASS: cand 89.6591, R19n 89.4346, ThroughputRule 84.2415 | PASS: cand 89.6501, R19n 89.4346, ThroughputRule 84.2415 | PASS: cand 89.5998, R19n 89.4346, ThroughputRule 84.2415 |
| comparator signs | slow: keep R19n's advantage over ThroughputRule on switches | PASS: cand 6.8831, R19n 6.6849, ThroughputRule 9.5441 | PASS: cand 7.2242, R19n 6.6849, ThroughputRule 9.5441 | PASS: cand 7.2980, R19n 6.6849, ThroughputRule 9.5441 |
| comparator signs | slow: keep R19n's advantage over BOLA on any_stall | PASS: cand 0.2256, R19n 0.2133, BOLA 0.5482 | PASS: cand 0.2215, R19n 0.2133, BOLA 0.5482 | PASS: cand 0.2133, R19n 0.2133, BOLA 0.5482 |
| comparator signs | slow: keep R19n's advantage over BOLA on stall_count | PASS: cand 0.6603, R19n 0.6336, BOLA 1.0212 | PASS: cand 0.6227, R19n 0.6336, BOLA 1.0212 | PASS: cand 0.5386, R19n 0.6336, BOLA 1.0212 |
| comparator signs | slow: keep R19n's advantage over BOLA on vmaf_mean | PASS: cand 89.6591, R19n 89.4346, BOLA 81.7117 | PASS: cand 89.6501, R19n 89.4346, BOLA 81.7117 | PASS: cand 89.5998, R19n 89.4346, BOLA 81.7117 |
| comparator signs | slow: keep R19n's advantage over BOLA on switches | PASS: cand 6.8831, R19n 6.6849, BOLA 11.8626 | PASS: cand 7.2242, R19n 6.6849, BOLA 11.8626 | PASS: cand 7.2980, R19n 6.6849, BOLA 11.8626 |
| comparator signs | normal: keep R19n's advantage over ThroughputRule on any_stall | PASS: cand 0.0013, R19n 0.0013, ThroughputRule 0.0247 | PASS: cand 0.0013, R19n 0.0013, ThroughputRule 0.0247 | PASS: cand 0.0013, R19n 0.0013, ThroughputRule 0.0247 |
| comparator signs | normal: keep R19n's advantage over ThroughputRule on stall_count | PASS: cand 0.0020, R19n 0.0020, ThroughputRule 0.0306 | PASS: cand 0.0020, R19n 0.0020, ThroughputRule 0.0306 | PASS: cand 0.0020, R19n 0.0020, ThroughputRule 0.0306 |
| comparator signs | normal: keep R19n's advantage over ThroughputRule on vmaf_mean | PASS: cand 97.2538, R19n 97.2425, ThroughputRule 97.1113 | PASS: cand 97.2548, R19n 97.2425, ThroughputRule 97.1113 | PASS: cand 97.2548, R19n 97.2425, ThroughputRule 97.1113 |
| comparator signs | normal: keep R19n's advantage over ThroughputRule on switches | PASS: cand 1.2284, R19n 1.2420, ThroughputRule 1.4463 | PASS: cand 1.2212, R19n 1.2420, ThroughputRule 1.4463 | PASS: cand 1.2212, R19n 1.2420, ThroughputRule 1.4463 |
| comparator signs | normal: keep R19n's advantage over BOLA on any_stall | PASS: cand 0.0013, R19n 0.0013, BOLA 0.0208 | PASS: cand 0.0013, R19n 0.0013, BOLA 0.0208 | PASS: cand 0.0013, R19n 0.0013, BOLA 0.0208 |
| comparator signs | normal: keep R19n's advantage over BOLA on stall_count | PASS: cand 0.0020, R19n 0.0020, BOLA 0.0254 | PASS: cand 0.0020, R19n 0.0020, BOLA 0.0254 | PASS: cand 0.0020, R19n 0.0020, BOLA 0.0254 |
| comparator signs | normal: keep R19n's advantage over BOLA on vmaf_mean | PASS: cand 97.2538, R19n 97.2425, BOLA 96.9521 | PASS: cand 97.2548, R19n 97.2425, BOLA 96.9521 | PASS: cand 97.2548, R19n 97.2425, BOLA 96.9521 |
| comparator signs | normal: keep R19n's advantage over BOLA on switches | PASS: cand 1.2284, R19n 1.2420, BOLA 1.6357 | PASS: cand 1.2212, R19n 1.2420, BOLA 1.6357 | PASS: cand 1.2212, R19n 1.2420, BOLA 1.6357 |
| half A sign | slow mean VMAF point estimate > 0 on half A | PASS: +0.233 | PASS: +0.219 | PASS: +0.137 |
| half A sign | slow Yin QoE point estimate > 0 on half A | PASS: +156.4 (+6.43%) | PASS: +200.8 (+8.25%) | PASS: +204.1 (+8.39%) |
| half A sign | slow P.1203 point estimate not worse on half A (> -0.01; strict reading >= 0 shown in value) | PASS: +0.0181 (strict >= 0: yes) | PASS: +0.0199 (strict >= 0: yes) | PASS: +0.0240 (strict >= 0: yes) |
| **4.2 clean pass** | all lines above | **FAIL** (2 line(s)) | **PASS** | **FAIL** (1 line(s)) |

### Kill rules

| candidate | where | rule | value | fired |
|---|---|---|---|---|
| R20a | half A base | slow QoE gain under +4% | +6.43% | no |
| R20a | half A base | slow VMAF difference CI not above 0 | +0.233 [+0.211, +0.257] | no |
| R20a | half A base | stalls per slow session up by more than 0.03 | +0.015 | no |
| R20a | half A base | share over 5 s of stall higher by more than 0.5 pt | +0.26 pt | no |
| R20a | half A base | any normal do-no-harm margin of 4.2 broken | none broken | no |
| R20a | half B base | slow QoE gain under +4% | +5.99% | no |
| R20a | half B base | slow VMAF difference CI not above 0 | +0.225 [+0.203, +0.247] | no |
| R20a | half B base | stalls per slow session up by more than 0.03 | +0.027 | no |
| R20a | half B base | share over 5 s of stall higher by more than 0.5 pt | +0.21 pt | no |
| R20a | half B base | any normal do-no-harm margin of 4.2 broken | none broken | no |
| R20b | half A base | slow QoE gain under +4% | +8.25% | no |
| R20b | half A base | slow VMAF difference CI not above 0 | +0.219 [+0.187, +0.250] | no |
| R20b | half A base | stalls per slow session up by more than 0.03 | -0.051 | no |
| R20b | half A base | share over 5 s of stall higher by more than 0.5 pt | +0.20 pt | no |
| R20b | half A base | any normal do-no-harm margin of 4.2 broken | none broken | no |
| R20b | half B base | slow QoE gain under +4% | +7.79% | no |
| R20b | half B base | slow VMAF difference CI not above 0 | +0.216 [+0.185, +0.246] | no |
| R20b | half B base | stalls per slow session up by more than 0.03 | -0.011 | no |
| R20b | half B base | share over 5 s of stall higher by more than 0.5 pt | +0.14 pt | no |
| R20b | half B base | any normal do-no-harm margin of 4.2 broken | none broken | no |
| R20b | half B extra | slow VMAF p5 falls by more than 0.5 on half B | -0.332 | no |
| R20b | half B extra | not better than R20a on half B by >= +1% slow QoE or >= -0.02 stalls per slow session | R20b - R20a: QoE +45.6 [+38.2, +53.2] = +1.80% of R19n's slow mean (+1.69% of R20a's); stalls -0.038 [-0.067, -0.010] | no |
| R20c | half B vs weights only | slow share with a stall does not fall by >= 0.5 pt AND stalls per session by >= 0.05 | any-stall -0.82 pt [-1.42, -0.28]; stalls -0.084 [-0.130, -0.045] | no |
| R20c | half B vs weights only | mean slow VMAF falls by more than 0.10 | -0.050 [-0.067, -0.035] | no |
| R20c | half B vs weights only | slow VMAF p5 falls by more than 0.4 | -0.281 [-0.397, -0.180] | no |
| R20c | half B vs weights only | any normal row differs from the weights-only candidate | 0 of 1537 rows differ | no |

### Verdict per candidate

| candidate | config | 4.2 on half B | half-A signs | kill rules fired | passes |
|---|---|---|---|---|---|
| R20a | r20a | FAIL | ok | 0 | **no** |
| R20b | r20b_5 | pass | ok | 0 | **yes** |
| R20c | r20c_e | FAIL | ok | 0 | **no** |

## 5. Choice under section 4.4

- Clean passers: R20b only. Rule 2's preferred group (slow stall share not above R19n) is empty among passers; R20b is chosen as the single passer. Rule 3 (within one standard error) does not arise.
- The choice is provisional: the plan requires the browser smoke and pilot (section 5) before any freeze, and there is no second-ranked passer to send with it.
- R20c against R20b on half B (slow): share with a stall -0.82 points [-1.42, -0.28], stalls -0.084 [-0.130, -0.045], mean VMAF -0.050, VMAF p5 -0.281, QoE about equal. It does what it was built for and stays inside its own kill limits, but its total VMAF p5 loss against R19n (-0.61) breaks the registered -0.5 line. I did not change the line.
- R20d was not run. Section 4.5 ("R19n goes unchanged") does not apply at the simulator stage because one candidate passes; it still applies if R20b fails the pilot.

## 6. Every run

The full ledger with commands, ids, tree hashes and times is `/home/user/r20_work/cand20/RUNS.md` (17 rows).

| # | config | ids | purpose |
|---|---|---|---|
| 1-2 | r20_off, r20_same | 400 identity windows | identity |
| 3-6 | r20a, r20b_5, pc_evt15_l700, pc_q_bw | 100 half-A windows each | port checks |
| 7 | r19n, r20a, r20b_5, pc_evt15_l700, r19n again | first 2,000 decisions on the 100 forecast port windows | latency timing, no rows written |
| 8-11 | r20a, r20b_4, r20b_5, r20b_5h | half A full | step 2 |
| 12-13 | r20c_s, r20c_e | half A slow | step 3 |
| 14 | r20c_e | half A full | step 3 |
| 15-17 | r20a, r20b_5, r20c_e | half B full | step 4 |

About 11-12 minutes of wall time per full half on 4 cores (the plan estimated 23-25).

## 7. Deviations and things to know

- **Overlay names.** `configs/r20/r20_off.json` and `r20_same.json` (the `r20_params` family) were moved out of the cand20 tree copy to `cand20/removed_from_tree/`, so that `r20_off` / `r20_same` resolve to the merged module. `r20_same` is stronger than the old one: it also goes through `bufw` and `lowcap` with R19n's values.
- **Extra overlays, not candidate settings:** `pc_evt15_l700` and `pc_q_bw` exist only for the port checks. `pc_q_bw` uses `min_k` 0 because the planner author's lever had no `min_k`.
- **Latency run.** The first attempt of ledger row 7 crashed before timing anything (missing list file); I fixed the script and re-ran under the same row. The main timing file was rebuilt from the log (`runs/latency_main.json`). It used simulated observations, not logged browser decisions.
- **Interpretive decisions** (each written down before the dependent run): the half-A rule for R20c's weights (section 3); the half-A condition for P.1203 read as "point estimate > -0.01" (the strict reading, >= 0, also holds for all three); "+1% slow QoE" in the R20b kill rule read as 1% of R19n's slow mean (R20b - R20a is +1.80% that way, +1.69% of R20a's mean); the comparator guard read as "wherever R19n is better than ThroughputRule or BOLA, the candidate must be too".
- **B-unseen** follows the plan's definition (two id lists). The robust author's full slow half-B runs (`rb_evt15_l700`, `rb_t20`, `rb_combo`) are not excluded by it, so no slow half-B window was truly unseen by the event-price lever.
- The R20c kill rule has no base (R20a-type) part in the plan; I applied only its own four lines.
- Nothing under `/home/user/r20_work/simrun`, `/home/user/desc_work` or any git repo was modified; nothing was committed. No sealed path was read. cand20 uses 585 MB; 4.6 GB of disk remain.

Files: `dev_result.json` (all numbers, per candidate, half and stratum, with comparator arm means), `runs/<cfg>_<half>/score.json|tails.json|*.txt`, `runs/tables.md`, `RUNS.md`.
