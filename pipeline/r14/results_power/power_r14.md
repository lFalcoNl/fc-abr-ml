# R14 power analysis (DRAFT; T3; development data only)

Primary tests: linear QoE and rebuffer time against each of K = 10 comparators (2K = 20 one-sided superiority tests), Holm-corrected at familywise alpha 0.05. Smallest Holm threshold alpha/2K = 0.0025; per-test power below is at that level (a lower bound for the same test under Holm's step-down).

**Dev margins.** D3 (`pipeline/r14/results_comparator_hardening/full/rows_rp9.tgz`): 2500 rp9 windows in 1991 recordings, the r11c 5 seeds against every comparator arm. D3 arm names: fugu = pool_fugu, bba = pool_bba, mpc = pool_mpc, robustmpc = pool_robustmpc, bola = pool_bola, pensieve_puffer = pool_pensieve_puffer, ttp_mpc = ttpmpc_a1, cons_robustmpc_h8 = robustmpc_h8, cons_mpc_h8 = mpc_h8, cons_bola_bt12 = bola_bt12. ttp_mpc is D3's `ttpmpc_a1` (TTP-MPC with rule A1).

**Browser effect** = D3 diff x min(shrinkage, 1) of the matching RP13 comparator (ttp_mpc and cons_mpc_h8 use `mpc`, cons_robustmpc_h8 `robustmpc`, cons_bola_bt12 `bola`); a shrinkage above 1 (the browser favouring the ML more than the simulator) is NOT credited (`raw` in the sensitivity row uses it). 'pess.' = the LOWER 95% limit of the shrinkage (capped at 1, floored at 0). **Browser SE** at n = the recording-clustered SE of the D3 single-seed-per-window difference (the browser plays seed i mod 5 on window i) x RP13's real/sim SE ratio x sqrt(2500 / n). **ICC assumption:** the design effect (windows per recording and within-recording correlation) of the D3 sample is held fixed as n grows, so every SE scales as 1/sqrt(n); D3 has 1.26 windows per recording, RP13 1.56. SEs are the plug-in clustered covariance, which matches the bootstrap SD. Point estimates are treated as the truth (no uncertainty in the D3 margin is propagated: that is the optimism of any plug-in power).

## Browser look (rp14): per-test power

| comparator | test | D3 diff | shrink used | browser diff | n=1500 | n=3000 | n=4800 | n=6000 | n for 90% | n for 90% (pess.) | power n=6000 at alpha 0.05 | n for 90% at alpha 0.05 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fugu | qoe_lin | +9.0051 | 1.00 | +9.0051 | 1.000 | 1.000 | 1.000 | 1.000 | 1 | 1 | 1.000 | 1 |
| fugu | rebuffer_s | +0.1929 | 1.00 | +0.1929 | 0.965 | 1.000 | 1.000 | 1.000 | 1,176 | 1,242 | 1.000 | 603 |
| bba | qoe_lin | +1.1957 | 1.00 | +1.1957 | 1.000 | 1.000 | 1.000 | 1.000 | 50 | 52 | 1.000 | 26 |
| bba | rebuffer_s | +0.3502 | 1.00 | +0.3502 | 0.917 | 0.999 | 1.000 | 1.000 | 1,428 | 1,942 | 1.000 | 732 |
| mpc | qoe_lin | +0.3085 | 1.00 | +0.3085 | 1.000 | 1.000 | 1.000 | 1.000 | 145 | 145 | 1.000 | 74 |
| mpc | rebuffer_s | +0.1048 | 1.00 | +0.1048 | 1.000 | 1.000 | 1.000 | 1.000 | 621 | 714 | 1.000 | 318 |
| robustmpc | qoe_lin | +0.9003 | 1.00 | +0.9003 | 1.000 | 1.000 | 1.000 | 1.000 | 44 | 44 | 1.000 | 23 |
| robustmpc | rebuffer_s | +0.0221 | 0.83 | +0.0183 | 0.219 | 0.527 | 0.797 | 0.896 | 6,067 | 88,650 | 0.992 | 3,108 |
| bola | qoe_lin | +0.7469 | 1.00 | +0.7469 | 1.000 | 1.000 | 1.000 | 1.000 | 37 | 37 | 1.000 | 19 |
| bola | rebuffer_s | +0.0231 | 1.00 | +0.0231 | 0.243 | 0.571 | 0.834 | 0.921 | 5,628 | 10,273 | 0.995 | 2,883 |
| pensieve_puffer | qoe_lin | +0.4638 | 1.00 | +0.4638 | 1.000 | 1.000 | 1.000 | 1.000 | 89 | 89 | 1.000 | 46 |
| pensieve_puffer | rebuffer_s | +0.2518 | 0.80 | +0.2004 | 1.000 | 1.000 | 1.000 | 1.000 | 622 | 853 | 1.000 | 319 |
| ttp_mpc | qoe_lin | +0.0684 | 1.00 | +0.0684 | 0.953 | 1.000 | 1.000 | 1.000 | 1,250 | 1,250 | 1.000 | 640 |
| ttp_mpc | rebuffer_s | +0.0817 | 1.00 | +0.0817 | 0.977 | 1.000 | 1.000 | 1.000 | 1,090 | 1,253 | 1.000 | 558 |
| cons_robustmpc_h8 | qoe_lin | +1.2805 | 1.00 | +1.2805 | 1.000 | 1.000 | 1.000 | 1.000 | 38 | 38 | 1.000 | 19 |
| cons_robustmpc_h8 | rebuffer_s | +0.0198 | 0.83 | +0.0164 | 0.109 | 0.281 | 0.503 | 0.633 | 10,122 | 147,910 | 0.934 | 5,185 |
| cons_mpc_h8 | qoe_lin | +0.4821 | 1.00 | +0.4821 | 1.000 | 1.000 | 1.000 | 1.000 | 93 | 93 | 1.000 | 48 |
| cons_mpc_h8 | rebuffer_s | +0.0597 | 1.00 | +0.0597 | 0.948 | 1.000 | 1.000 | 1.000 | 1,274 | 1,465 | 1.000 | 653 |
| cons_bola_bt12 | qoe_lin | +1.1809 | 1.00 | +1.1809 | 1.000 | 1.000 | 1.000 | 1.000 | 26 | 26 | 1.000 | 13 |
| cons_bola_bt12 | rebuffer_s | +0.0150 | 1.00 | +0.0150 | 0.139 | 0.354 | 0.606 | 0.737 | 8,474 | 15,470 | 0.964 | 4,341 |

Columns n=... and 'n for 90%' are at the smallest Holm threshold alpha/2K = 0.0025 (worst case, every other test unrejected); the last two columns are at alpha 0.05, the level Holm gives the last remaining test once all others have rejected. The joint table below is the actual Holm procedure.

## Browser look: joint power (all 20 tests must reject under Holm)

| n | Boole lower bound 1 - sum(1 - power) | Monte Carlo, Holm step-down, D3 covariance | pess. shrinkage (MC) | raw shrinkage (MC) | without cons_* (MC) |
|---|---|---|---|---|---|
| 1500 | 0.000 | 0.307 | 0.048 | 0.347 | 0.530 |
| 3000 | 0.000 | 0.609 | 0.079 | 0.657 | 0.840 |
| 4800 | 0.000 | 0.830 | 0.113 | 0.860 | 0.965 |
| 6000 | 0.188 | 0.908 | 0.134 | 0.926 | 0.988 |

Monte Carlo: 200,000 Gaussian draws from the D3 recording-clustered covariance (correlations between the 20 statistics included), the actual Holm step-down; Monte Carlo SE about 0.001. The Boole bound ignores the correlations and is nearly useless with 20 tests, the Monte Carlo value is the one to read.
Weakest test (largest n for 90%): **cons_robustmpc_h8 rebuffer_s, n = 10,122** (pess. shrinkage: cons_robustmpc_h8 rebuffer_s, n = 147,910). Without the three cons_* comparators the weakest is robustmpc rebuffer_s, n = 6,067.
Smallest n (step 500) at which the Monte Carlo joint power reaches 90%: 6,000 (capped shrinkage), none up to 30,000 (pess. shrinkage).

## Simulator looks (confirm14 n = 1500, test14 n = 3000): unshrunk D3 effect, simulator SE, 5-seed-mean unit

| comparator | test | D3 5-seed-mean diff | power n=1500 | n=3000 | worst single seed n=1500 | n=3000 |
|---|---|---|---|---|---|---|
| fugu | qoe_lin | +9.0034 | 1.000 | 1.000 | 1.000 | 1.000 |
| fugu | rebuffer_s | +0.1922 | 0.872 | 0.997 | 0.860 | 0.996 |
| bba | qoe_lin | +1.1940 | 1.000 | 1.000 | 1.000 | 1.000 |
| bba | rebuffer_s | +0.3494 | 0.671 | 0.963 | 0.660 | 0.960 |
| mpc | qoe_lin | +0.3067 | 1.000 | 1.000 | 1.000 | 1.000 |
| mpc | rebuffer_s | +0.1041 | 0.999 | 1.000 | 0.999 | 1.000 |
| robustmpc | qoe_lin | +0.8986 | 1.000 | 1.000 | 1.000 | 1.000 |
| robustmpc | rebuffer_s | +0.0213 | 0.581 | 0.927 | 0.360 | 0.745 |
| bola | qoe_lin | +0.7451 | 1.000 | 1.000 | 1.000 | 1.000 |
| bola | rebuffer_s | +0.0224 | 0.428 | 0.817 | 0.307 | 0.674 |
| pensieve_puffer | qoe_lin | +0.4621 | 1.000 | 1.000 | 1.000 | 1.000 |
| pensieve_puffer | rebuffer_s | +0.2510 | 0.998 | 1.000 | 0.997 | 1.000 |
| ttp_mpc | qoe_lin | +0.0666 | 0.997 | 1.000 | 0.992 | 1.000 |
| ttp_mpc | rebuffer_s | +0.0809 | 0.948 | 1.000 | 0.936 | 1.000 |
| cons_robustmpc_h8 | qoe_lin | +1.2788 | 1.000 | 1.000 | 1.000 | 1.000 |
| cons_robustmpc_h8 | rebuffer_s | +0.0190 | 0.306 | 0.671 | 0.154 | 0.391 |
| cons_mpc_h8 | qoe_lin | +0.4804 | 1.000 | 1.000 | 1.000 | 1.000 |
| cons_mpc_h8 | rebuffer_s | +0.0590 | 0.899 | 0.998 | 0.873 | 0.997 |
| cons_bola_bt12 | qoe_lin | +1.1792 | 1.000 | 1.000 | 1.000 | 1.000 |
| cons_bola_bt12 | rebuffer_s | +0.0142 | 0.260 | 0.600 | 0.111 | 0.285 |

Joint power of a simulator look (Monte Carlo, Holm within each unit):

| rule | n=1500 | n=3000 |
|---|---|---|
| 5-seed-mean unit passes all 20 after Holm | 0.526 | 0.879 |
| ... and every seed passes all 20 after its own Holm (rule A) | 0.295 | 0.637 |
| ... and every seed has a positive estimate on all 20 tests (rule B) | 0.524 | 0.878 |
| (the five seed units alone under rule A) | 0.297 | 0.640 |
| mean unit + rule B, without the three cons_* comparators | 0.747 | 0.976 |

Smallest simulator-look n (step 500) with joint power >= 90% for the 5-seed-mean unit: 3,500 (all 20 tests), 2,500 (without cons_*).

## Three looks in sequence (confirm14 -> test14 -> rp14; independent weeks; each look gates the next)

P(all three looks pass) = product of the look powers (mean unit + rule B at 1500 and 3000, browser Monte Carlo, capped shrinkage):

| rp14 n | all 20 tests | without cons_* |
|---|---|---|
| 1500 | 0.141 | 0.386 |
| 3000 | 0.280 | 0.612 |
| 4800 | 0.382 | 0.703 |
| 6000 | 0.418 | 0.721 |


## The 8-hour cap on the browser look: N(K) and power at N (owner's addendum 20:34Z)

Calibration: RP13 took ~6.7 h per machine for 120 windows x 7 slots (6 comparators + 1 ML slot) on 8 lanes (coordinator's figure for the RP13 relaunch; `pipeline/r14/audit_operations.md` section 7.3 plans ~5.5 h for 100 windows, the same 226 s), i.e. 6.7 x 3600 x 8 / 840 = **230 s of lane-time per slot-window**. Measured in the RP13 browser logs (`pipeline/p13_runs/sealed_rp13/shards/m*.logs.jsonl.gz`, field `t_end`, 34,300 sessions): median 183 s, mean 184 s, 99th percentile 196 s of playback per slot; the other ~45 s per slot is init, teardown and lane waiting. Windows per machine W(K) = floor(8 h x 3600 x 8 / (230 s x (K + 1))), N = 50 x W rounded DOWN to a multiple of 250 (so (i // 5) % 50 gives each machine equal seeds). **A window plays 1 ML slot (seed i mod 5) + K comparator slots = K + 1 slots**, as in the drafted design and in RP13 (7 slots = 6 + 1); the addendum's wording '5 ML seeds + K' would be K + 5 slots (K = 10: 15 slots, W = 61, N = 3,000) and is NOT what the gate plays. Pool for K = the first K of `claim14.comparators()`, the last dropped first (so the three cons_* go first, then ttp_mpc). Power = capped shrinkage, Holm family 2K, same model as above.

| K | slots | windows / machine | N raw (50 x W) | N (multiple of 250) | weakest primary test | its power at alpha/2K | at alpha 0.05 | joint (MC, Holm) | joint, pess. shrinkage |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 11 | 91 | 4,550 | 4,500 | cons_robustmpc_h8 rebuffer_s | 0.468 | 0.860 | 0.804 | 0.107 |
| 9 | 10 | 100 | 5,000 | 5,000 | cons_robustmpc_h8 rebuffer_s | 0.540 | 0.890 | 0.878 | 0.117 |
| 8 | 9 | 111 | 5,550 | 5,500 | cons_robustmpc_h8 rebuffer_s | 0.610 | 0.915 | 0.907 | 0.127 |
| 7 | 8 | 125 | 6,250 | 6,250 | robustmpc rebuffer_s | 0.928 | 0.994 | 0.990 | 0.288 |
| 6 | 7 | 143 | 7,150 | 7,000 | robustmpc rebuffer_s | 0.960 | 0.997 | 0.995 | 0.311 |
| 5 | 6 | 167 | 8,350 | 8,250 | robustmpc rebuffer_s | 0.986 | 0.999 | 0.999 | 0.345 |
| 4 | 5 | 200 | 10,000 | 10,000 | robustmpc rebuffer_s | 0.997 | 1.000 | 1.000 | 0.393 |
