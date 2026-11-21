# Audited real-player campaign: 8 runs, 8 controllers, 1/1 scenarios complete for every controller

QoE from the player's own measurements (mu 16, startup excluded by testbed design).

| L | scenario | fcabr_v22 | fcabr_safe | ewma_sim | bola_sim | robust_mpc_sim | pensieve_v12 | pensieve_v11 | comyco_v12 | best |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 4G Belgium car | 10.96 | 13.57 | 14.20 | 13.95 | 13.85 | 13.68 | 12.54 | 13.61 | ewma_sim |

| controller | mean QoE | Mb/s | stall s (total) | sessions with a stall | switches | HLS fatal | mean inference ms |
|---|---|---|---|---|---|---|---|
| fcabr_v22 | 10.955 | 12.67 | 0.0 | 0/1 | 11.0 | 0 | 24.25 |
| fcabr_safe | 13.565 | 15.20 | 2.0 | 1/1 | 9.0 | 0 | 0.22 |
| ewma_sim | 14.199 | 15.30 | 0.0 | 0/1 | 6.0 | 0 | 0.17 |
| bola_sim | 13.949 | 15.25 | 0.0 | 0/1 | 6.0 | 0 | 0.11 |
| robust_mpc_sim | 13.849 | 15.28 | 0.0 | 0/1 | 7.0 | 0 | 0.19 |
| pensieve_v12 | 13.682 | 14.92 | 0.0 | 0/1 | 7.0 | 0 | 3.00 |
| pensieve_v11 | 12.537 | 15.12 | 5.9 | 1/1 | 7.0 | 0 | 0.43 |
| comyco_v12 | 13.607 | 15.04 | 0.0 | 0/1 | 6.0 | 0 | 2.42 |

Browser vs simulation ranking agreement per scenario (Spearman rho over the shared baselines; simulation = test_scoring_1, fixed physics):
L1: -0.39
mean rho -0.39
