# Audited real-player campaign: 80 runs, 8 controllers, 10/10 scenarios complete for every controller

QoE from the player's own measurements (mu 16, startup excluded by testbed design).

| L | scenario | fcabr_v22 | fcabr_safe | ewma_sim | bola_sim | robust_mpc_sim | pensieve_v12 | pensieve_v11 | comyco_v12 | best |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4G Belgium car | 13.09 | 12.70 | 14.20 | 8.21 | 12.81 | 14.10 | 13.24 | 14.34 | comyco_v12 |
| 2 | 5G Ireland static | 15.37 | 15.50 | 15.60 | 15.70 | 15.60 | 15.50 | 15.60 | 15.37 | bola_sim |
| 3 | 5G Ireland driving | 0.70 | 1.15 | 0.59 | 1.12 | 1.04 | 1.00 | 0.95 | 1.05 | fcabr_safe |
| 4 | 4G Belgium bus | 7.25 | 7.43 | 9.56 | 7.65 | 7.40 | 7.86 | 8.35 | 7.04 | ewma_sim |
| 5 | 4G Belgium train | 12.05 | 10.34 | 12.22 | 11.65 | 11.41 | 11.71 | 11.47 | 11.57 | ewma_sim |
| 6 | 3G Norway train | -1.06 | 0.58 | 0.58 | 0.54 | 0.58 | 0.80 | 0.32 | 0.57 | pensieve_v12 |
| 7 | 3G Norway ferry | 0.06 | 0.47 | 0.49 | 0.47 | 0.47 | 0.49 | 0.46 | 0.47 | pensieve_v12 |
| 8 | 4G Belgium foot | 2.29 | 3.94 | 2.87 | 6.11 | 5.29 | 3.49 | 4.50 | 2.02 | bola_sim |
| 9 | 3G Norway bus | -0.75 | 0.76 | 0.74 | 1.04 | 1.02 | 1.01 | 0.77 | 1.03 | bola_sim |
| 10 | 3G Norway metro | -13.70 | -20.19 | -20.05 | -21.38 | -20.05 | -20.28 | -20.57 | -20.06 | fcabr_v22 |

| controller | mean QoE | Mb/s | stall s (total) | sessions with a stall | switches | HLS fatal | mean inference ms |
|---|---|---|---|---|---|---|---|
| fcabr_v22 | 3.531 | 6.11 | 72.7 | 6/10 | 9.7 | 0 | 11.51 |
| fcabr_safe | 3.269 | 6.78 | 100.5 | 7/10 | 11.1 | 0 | 0.23 |
| ewma_sim | 3.681 | 6.96 | 91.5 | 5/10 | 11.9 | 0 | 0.44 |
| bola_sim | 3.111 | 6.32 | 89.3 | 4/10 | 11.4 | 0 | 0.30 |
| robust_mpc_sim | 3.559 | 6.89 | 91.0 | 6/10 | 12.7 | 0 | 0.36 |
| pensieve_v12 | 3.568 | 6.80 | 88.6 | 3/10 | 10.7 | 0 | 0.75 |
| pensieve_v11 | 3.509 | 6.80 | 92.8 | 5/10 | 11.0 | 0 | 0.53 |
| comyco_v12 | 3.340 | 6.92 | 102.8 | 5/10 | 11.7 | 0 | 0.61 |

Ours (fcabr_v22) vs each, paired over scenarios (Wilcoxon signed-rank; n = scenarios):
| baseline | mean diff | scenarios won | p |
|---|---|---|---|
| fcabr_safe | +0.263 | 3/10 | 0.625 |
| ewma_sim | -0.149 | 2/10 | 0.105 |
| bola_sim | +0.421 | 3/10 | 0.625 |
| robust_mpc_sim | -0.027 | 3/10 | 0.432 |
| pensieve_v12 | -0.037 | 2/10 | 0.16 |
| pensieve_v11 | +0.022 | 2/10 | 0.232 |
| comyco_v12 | +0.192 | 4/10 | 0.557 |

Browser vs simulation ranking agreement per scenario (Spearman rho over the shared baselines; simulation = test_scoring_1, fixed physics):
L1: +0.79 L2: -0.28 L3: -0.14 L4: +0.93 L5: +0.21 L6: -0.04 L7: -0.02 L8: +0.79 L9: +0.25 L10: -0.39
mean rho +0.21
