# Round 2 Step A: g8 (seed 0) vs released_mpc / released_bba, 'hard' even windows (n 150)

## 1. VMAF accounting (per-window mean over segments of VMAF(g8) - VMAF(comparator), by segment category; sums to the mean-VMAF difference)

| comparator | total diff | startup segments (g8 not yet playing) | a stall in either | g8 rung < comp, no stall | g8 rung > comp, no stall | equal rung |
|---|---|---|---|---|---|---|
| released_mpc | -3.187 | +0.124 (3.0 seg/win) | -0.099 (3.4 seg/win) | -4.243 (32.1 seg/win) | +1.031 (19.6 seg/win) | +0.000 (42.0 seg/win) |
| released_bba | -2.240 | +0.376 (3.0 seg/win) | -0.500 (3.5 seg/win) | -3.346 (24.8 seg/win) | +1.230 (18.9 seg/win) | +0.000 (49.8 seg/win) |

(the per-segment unit is VMAF points x segments / 100; 'startup' = segments before g8's first playing decision, i.e. the startup fill at rung 0 or the dp6 startup choice.)

## 2. Rung distribution per decision-buffer level (share of playing decisions; buffer = state buffer at decision)

| buffer (s) | arm | n | share at top (7) | share 5-6 | share 3-4 | share 0-2 | mean rung | mean VMAF |
|---|---|---|---|---|---|---|---|---|
| [2,4) | g8 | 438 | 0.030 | 0.096 | 0.041 | 0.833 | 0.96 | 48.4 |
| [2,4) | released_mpc | 3165 | 0.073 | 0.263 | 0.344 | 0.320 | 3.39 | 81.4 |
| [2,4) | released_bba | 1888 | 0.000 | 0.000 | 0.001 | 0.999 | 0.46 | 49.2 |
| [4,8) | g8 | 4380 | 0.137 | 0.357 | 0.340 | 0.166 | 4.43 | 87.8 |
| [4,8) | released_mpc | 7951 | 0.165 | 0.308 | 0.313 | 0.214 | 4.20 | 87.6 |
| [4,8) | released_bba | 6129 | 0.000 | 0.165 | 0.732 | 0.103 | 3.68 | 88.3 |
| [8,12) | g8 | 7033 | 0.126 | 0.450 | 0.300 | 0.124 | 4.57 | 90.3 |
| [8,12) | released_mpc | 2682 | 0.285 | 0.300 | 0.271 | 0.144 | 4.78 | 90.9 |
| [8,12) | released_bba | 5019 | 0.000 | 0.991 | 0.009 | 0.000 | 5.48 | 95.3 |
| [12,20) | g8 | 2371 | 0.174 | 0.038 | 0.043 | 0.745 | 1.96 | 62.4 |
| [12,20) | released_mpc | 547 | 0.762 | 0.112 | 0.104 | 0.022 | 6.37 | 96.1 |
| [12,20) | released_bba | 1062 | 1.000 | 0.000 | 0.000 | 0.000 | 7.00 | 97.3 |
| [20,31) | g8 | 328 | 0.973 | 0.027 | 0.000 | 0.000 | 6.97 | 97.9 |
| [20,31) | released_mpc | 205 | 0.951 | 0.049 | 0.000 | 0.000 | 6.95 | 97.5 |
| [20,31) | released_bba | 452 | 1.000 | 0.000 | 0.000 | 0.000 | 7.00 | 97.8 |

## 3. Playing decisions where g8's rung < comparator's rung at the same segment index, neither stalling (share of such decisions in the g8-buffer bin)

| comparator | [0,2) | [2,4) | [4,8) | [8,12) | [12,20) | [20,31) | all | mean rungs below | comp at top when g8 below |
|---|---|---|---|---|---|---|---|---|---|
| released_mpc | - | 0.373 (n 158) | 0.390 (n 4292) | 0.262 (n 6942) | 0.538 (n 2332) | 0.015 (n 323) | 0.343 | 1.38 | 0.22 |
| released_bba | - | 0.446 (n 148) | 0.293 (n 4328) | 0.202 (n 6996) | 0.435 (n 2223) | 0.028 (n 327) | 0.265 | 1.46 | 0.06 |

## 4. Oscillation (per session means over the 150 windows)

| arm | switches | reversals (up-down or down-up within 3 segments) | switches inside a reversal | mean |switch| (rungs) | segments below top |
|---|---|---|---|---|---|
| g8 | 21.0 | 7.7 | 12.1 | 1.40 | 85.0 |
| released_mpc | 42.6 | 22.7 | 34.4 | 1.20 | 80.5 |
| released_bba | 41.5 | 27.9 | 36.8 | 1.30 | 89.9 |

Playing decisions 14550; g8 switching decisions 2937 (rung != last). Under a one-decision counterfactual the share of switching decisions that would stay on the last rung: sw0: 0.039, sw2: 0.172, sw4: 0.255, lam2: 0.074, lam4: 0.122, mu24lam2: 0.064

## 5. Which planner term holds g8 below the comparator's rung T (decisions as in 3; one-decision counterfactual: the term is removed/changed and the argmax is re-taken over the same allowed-set logic; flip = argmax >= T)

### vs released_mpc: 4814 below-comparator decisions

By g8 buffer bin: share of below-comparator decisions whose exclusive blocker is stall_weight / stall_price / none-single, and mu0 flip share

| buffer | n below | stall_weight | stall_price | switch | none of single | mu0 flips | lam4 flips | sw4 flips |
|---|---|---|---|---|---|---|---|---|
| [2,4) | 59 | 0.322 | 0.051 | 0.000 | 0.576 (0.017 of them: no-drain cap) | 0.356 | 0.153 | 0.153 |
| [4,8) | 1674 | 0.720 | 0.157 | 0.001 | 0.121 (0.013 of them: no-drain cap) | 0.861 | 0.186 | 0.163 |
| [8,12) | 1821 | 0.770 | 0.130 | 0.002 | 0.097 (0.036 of them: no-drain cap) | 0.891 | 0.150 | 0.080 |
| [12,20) | 1255 | 0.306 | 0.030 | 0.006 | 0.657 (0.453 of them: no-drain cap) | 0.335 | 0.050 | 0.009 |
| [20,31) | 5 | 0.600 | 0.400 | 0.000 | 0.000 (0.000 of them: no-drain cap) | 1.000 | 0.400 | 0.400 |

exclusive attribution (in this order): stall_weight (DP): 3015 (0.626), low-rung no-drain cap (low_dl_ratio 0.75): 655 (0.136), none of the single changes flips it: 583 (0.121), stall_price * p_stall: 543 (0.113), switch cost: 13 (0.003), chance_constraint (risk_tau 0.1): 5 (0.001)

| counterfactual | flips to >= T (share) | argmax rung up (share of all playing decisions) | down | mean VMAF change at the decision (all playing) |
|---|---|---|---|---|
| noprice | 0.113 | 0.081 | 0.022 | +0.777 |
| nochance | 0.014 | 0.005 | 0.000 | +0.261 |
| tau02 | 0.010 | 0.004 | 0.000 | +0.204 |
| mu0 | 0.729 | 0.691 | 0.000 | +5.223 |
| mu24 | 0.008 | 0.004 | 0.049 | -0.081 |
| sw0 | 0.230 | 0.234 | 0.234 | -0.407 |
| sw2 | 0.060 | 0.038 | 0.015 | +0.329 |
| sw4 | 0.091 | 0.063 | 0.026 | +0.420 |
| lam2 | 0.072 | 0.043 | 0.003 | +0.579 |
| lam4 | 0.137 | 0.086 | 0.004 | +0.954 |
| mu24lam2 | 0.038 | 0.023 | 0.034 | +0.336 |
| cap_real | 0.013 | 0.007 | 0.057 | -0.138 |
| cap_real_lam2 | 0.054 | 0.032 | 0.035 | +0.356 |
| nodrain | 0.228 | 0.148 | 0.019 | +2.975 |

Value gap v[chosen]-v[T] (DP, before price): median 0.56, p90 4.47; price[T]-price[chosen] median 0.17, p90 2.24; p_stall[T] median 0.0015, p90 0.0127; chance forbids T in 0.021; g8 buffer median 8.9s, share > 12 s: 0.262; T is top: 0.224

### vs released_bba: 3722 below-comparator decisions

By g8 buffer bin: share of below-comparator decisions whose exclusive blocker is stall_weight / stall_price / none-single, and mu0 flip share

| buffer | n below | stall_weight | stall_price | switch | none of single | mu0 flips | lam4 flips | sw4 flips |
|---|---|---|---|---|---|---|---|---|
| [2,4) | 66 | 0.288 | 0.106 | 0.000 | 0.591 (0.000 of them: no-drain cap) | 0.348 | 0.182 | 0.167 |
| [4,8) | 1266 | 0.650 | 0.213 | 0.001 | 0.136 (0.007 of them: no-drain cap) | 0.854 | 0.268 | 0.260 |
| [8,12) | 1413 | 0.712 | 0.185 | 0.000 | 0.103 (0.023 of them: no-drain cap) | 0.889 | 0.216 | 0.127 |
| [12,20) | 968 | 0.418 | 0.050 | 0.009 | 0.523 (0.249 of them: no-drain cap) | 0.467 | 0.063 | 0.011 |
| [20,31) | 9 | 0.889 | 0.111 | 0.000 | 0.000 (0.000 of them: no-drain cap) | 1.000 | 0.222 | 0.111 |

exclusive attribution (in this order): stall_weight (DP): 2261 (0.607), stall_price * p_stall: 587 (0.158), none of the single changes flips it: 580 (0.156), low-rung no-drain cap (low_dl_ratio 0.75): 283 (0.076), switch cost: 10 (0.003), chance_constraint (risk_tau 0.1): 1 (0.000)

| counterfactual | flips to >= T (share) | argmax rung up (share of all playing decisions) | down | mean VMAF change at the decision (all playing) |
|---|---|---|---|---|
| noprice | 0.158 | 0.081 | 0.022 | +0.777 |
| nochance | 0.017 | 0.005 | 0.000 | +0.261 |
| tau02 | 0.014 | 0.004 | 0.000 | +0.204 |
| mu0 | 0.758 | 0.691 | 0.000 | +5.223 |
| mu24 | 0.012 | 0.004 | 0.049 | -0.081 |
| sw0 | 0.226 | 0.234 | 0.234 | -0.407 |
| sw2 | 0.092 | 0.038 | 0.015 | +0.329 |
| sw4 | 0.143 | 0.063 | 0.026 | +0.420 |
| lam2 | 0.097 | 0.043 | 0.003 | +0.579 |
| lam4 | 0.193 | 0.086 | 0.004 | +0.954 |
| mu24lam2 | 0.049 | 0.023 | 0.034 | +0.336 |
| cap_real | 0.020 | 0.007 | 0.057 | -0.138 |
| cap_real_lam2 | 0.074 | 0.032 | 0.035 | +0.356 |
| nodrain | 0.210 | 0.148 | 0.019 | +2.975 |

Value gap v[chosen]-v[T] (DP, before price): median 0.20, p90 3.72; price[T]-price[chosen] median 0.36, p90 2.83; p_stall[T] median 0.0023, p90 0.0150; chance forbids T in 0.034; g8 buffer median 8.9s, share > 12 s: 0.262; T is top: 0.061

## 6. Planner cap: 2699/14550 playing decisions (0.185) have real buffer > 12 s (the planner's grid ends at 12 s, buffer index clipped); g8 at top there: 0.271; cap_real flips the action in 0.017 of them (up 0.016, down 0.001).

## 7. Stalls per session (hard)

- g8: stalled segments/session 1.860, sessions with a stall 0.053
- released_mpc: stalled segments/session 3.240, sessions with a stall 0.547
- released_bba: stalled segments/session 3.333, sessions with a stall 0.207
