# V_sim map: exact-DP clairvoyant optima, all 40 (scenario, seed) pairs

Source: `_work/feasibility/realizability_map/dp_full_grid.json` (mu=R_max=16, grid_h=0.01, n_ticks=120, with --stability grid-vs-grid/2 brackets). Generated 2026-07-23.

V_sim(s) = exec_qoe = linear QoE (mu=16, committed scorer code path) of the executable floor-grid DP schedule re-simulated through exact continuous dynamics. Certified two-sided by dp_lower <= V_sim, OPT <= dp_upper.

Bracket columns: `bkt(h=.01)` = dp_upper - V_sim (proof tolerance at grid h=0.01); `bkt(h=.005)` = dp_upper_halfgrid - exec_qoe_halfgrid (proof tolerance after one grid halving, from the stability pass); `stab` = |V_sim - V_sim_halfgrid| (grid-vs-grid/2 stability). KILL threshold = 0.01 QoE.

Flags: **B** proof bracket > 0.01 at h=0.01; **b** proof bracket still > 0.01 after h=0.005 refinement (not grid-refinable); **S** grid-stability > 0.01. No flagged pair is dropped (per pre-registration).

| Scenario | Family | Seed | V_sim | dp_lo | dp_up | bkt(h=.01) | bkt(h=.005) | stab | stall_s | sw | util Mb/s | flag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stable_wifi_easy | easy | 8 | 16.0000 | 16.0000 | 16.0000 | 0.00000 | 0.00000 | 0.00000 | 0.000 | 0 | 16.00 | . |
| stable_wifi_easy | easy | 29 | 16.0000 | 16.0000 | 16.0000 | 0.00000 | 0.00000 | 0.00000 | 0.000 | 0 | 16.00 | . |
| stable_wifi_easy | easy | 47 | 16.0000 | 16.0000 | 16.0000 | 0.00000 | 0.00000 | 0.00000 | 0.000 | 0 | 16.00 | . |
| stable_wifi_easy | easy | 61 | 16.0000 | 16.0000 | 16.0000 | 0.00000 | 0.00000 | 0.00000 | 0.000 | 0 | 16.00 | . |
| office_wifi_easy | easy | 8 | 15.8333 | 15.8333 | 15.8500 | 0.01667 | 0.01667 | 0.00000 | 0.000 | 1 | 15.92 | Bb |
| office_wifi_easy | easy | 29 | 15.8333 | 15.8333 | 15.8500 | 0.01667 | 0.01667 | 0.00000 | 0.000 | 1 | 15.92 | Bb |
| office_wifi_easy | easy | 47 | 15.8333 | 15.8333 | 15.8500 | 0.01667 | 0.01667 | 0.00000 | 0.000 | 1 | 15.92 | Bb |
| office_wifi_easy | easy | 61 | 15.8500 | 15.8333 | 15.8500 | 0.00000 | 0.00000 | 0.00000 | 0.000 | 1 | 15.90 | . |
| fake_recovery_mobile | recovery-trap | 8 | 4.6758 | 4.6758 | 4.6800 | 0.00417 | 0.00417 | 0.00000 | 0.000 | 20 | 5.14 | . |
| fake_recovery_mobile | recovery-trap | 29 | 4.6872 | 4.6790 | 4.6900 | 0.00282 | 0.00282 | 0.00000 | 0.009 | 20 | 5.15 | . |
| fake_recovery_mobile | recovery-trap | 47 | 4.6742 | 4.6696 | 4.6776 | 0.00347 | 0.00000 | 0.00000 | 0.000 | 19 | 5.13 | . |
| fake_recovery_mobile | recovery-trap | 61 | 4.6858 | 4.6858 | 4.6858 | 0.00000 | 0.00000 | 0.00000 | 0.000 | 19 | 5.14 | . |
| home_evening_mild_congestion | congestion-ramp | 8 | 9.6506 | 9.6433 | 9.6558 | 0.00527 | 0.00527 | 0.00000 | 0.040 | 15 | 10.02 | . |
| home_evening_mild_congestion | congestion-ramp | 29 | 9.6433 | 9.6433 | 9.6558 | 0.01250 | 0.00660 | 0.00590 | 0.000 | 13 | 10.01 | B |
| home_evening_mild_congestion | congestion-ramp | 47 | 9.6475 | 9.6473 | 9.6558 | 0.00833 | 0.00316 | 0.00000 | 0.000 | 14 | 10.01 | . |
| home_evening_mild_congestion | congestion-ramp | 61 | 9.6433 | 9.6433 | 9.6616 | 0.01827 | 0.00093 | 0.01157 | 0.000 | 13 | 10.01 | BS |
| lte_5g_handover | handover-fade | 8 | 4.0825 | 4.0825 | 4.0958 | 0.01333 | 0.00530 | 0.00747 | 0.000 | 19 | 4.51 | B |
| lte_5g_handover | handover-fade | 29 | 4.0967 | 4.0967 | 4.1008 | 0.00417 | 0.00417 | 0.00000 | 0.000 | 18 | 4.52 | . |
| lte_5g_handover | handover-fade | 47 | 4.0933 | 4.0933 | 4.0967 | 0.00333 | 0.00333 | 0.00000 | 0.000 | 19 | 4.49 | . |
| lte_5g_handover | handover-fade | 61 | 4.0908 | 4.0908 | 4.0967 | 0.00583 | 0.00000 | 0.00583 | 0.000 | 19 | 4.52 | . |
| wifi_roam_congested_ap | oscillation | 8 | 4.0850 | 4.0850 | 4.0883 | 0.00333 | 0.00182 | 0.00101 | 0.000 | 26 | 4.53 | . |
| wifi_roam_congested_ap | oscillation | 29 | 4.0983 | 4.0983 | 4.0983 | -0.00000 | -0.00000 | 0.00000 | 0.000 | 24 | 4.54 | . |
| wifi_roam_congested_ap | oscillation | 47 | 4.0983 | 4.0904 | 4.1000 | 0.00167 | 0.00167 | 0.00000 | 0.000 | 25 | 4.54 | . |
| wifi_roam_congested_ap | oscillation | 61 | 4.0942 | 4.0942 | 4.0958 | 0.00167 | -0.00000 | 0.00000 | 0.000 | 25 | 4.54 | . |
| dsl_crosstalk_retrain | oscillation | 8 | 4.0075 | 4.0068 | 4.0169 | 0.00942 | 0.00193 | 0.00249 | 0.000 | 20 | 4.51 | . |
| dsl_crosstalk_retrain | oscillation | 29 | 4.0132 | 4.0038 | 4.0158 | 0.00267 | 0.00088 | 0.00000 | 0.020 | 18 | 4.51 | . |
| dsl_crosstalk_retrain | oscillation | 47 | 4.0104 | 4.0061 | 4.0145 | 0.00411 | 0.00344 | 0.00000 | 0.029 | 21 | 4.51 | . |
| dsl_crosstalk_retrain | oscillation | 61 | 4.0102 | 4.0041 | 4.0129 | 0.00274 | 0.00207 | 0.00000 | 0.042 | 19 | 4.52 | . |
| stadium_congestion_collapse | congestion-collapse | 8 | 7.8181 | 7.8119 | 7.8280 | 0.00990 | 0.00590 | 0.00000 | 0.108 | 15 | 8.40 | . |
| stadium_congestion_collapse | congestion-collapse | 29 | 7.8042 | 7.8042 | 7.8200 | 0.01583 | 0.00500 | 0.01083 | 0.000 | 17 | 8.41 | BS |
| stadium_congestion_collapse | congestion-collapse | 47 | 7.8181 | 7.8050 | 7.8273 | 0.00919 | 0.00586 | 0.00000 | 0.108 | 15 | 8.40 | . |
| stadium_congestion_collapse | congestion-collapse | 61 | 7.8050 | 7.8050 | 7.8203 | 0.01532 | 0.00500 | 0.01000 | 0.000 | 19 | 8.41 | B |
| starlink_obstruction_cluster | abrupt-fade | 8 | 3.9075 | 3.9075 | 3.9092 | 0.00167 | 0.00083 | 0.00000 | 0.000 | 24 | 4.28 | . |
| starlink_obstruction_cluster | abrupt-fade | 29 | 3.9108 | 3.9100 | 3.9108 | -0.00000 | -0.00000 | 0.00000 | 0.000 | 24 | 4.38 | . |
| starlink_obstruction_cluster | abrupt-fade | 47 | 3.9092 | 3.9092 | 3.9092 | -0.00000 | -0.00000 | 0.00000 | 0.000 | 23 | 4.28 | . |
| starlink_obstruction_cluster | abrupt-fade | 61 | 3.9100 | 3.9100 | 3.9108 | 0.00083 | -0.00000 | 0.00083 | 0.000 | 24 | 4.29 | . |
| train_tunnel_fades | abrupt-fade | 8 | 4.7075 | 4.7075 | 4.7092 | 0.00167 | 0.00000 | 0.00000 | 0.000 | 14 | 5.05 | . |
| train_tunnel_fades | abrupt-fade | 29 | 4.7050 | 4.7050 | 4.7135 | 0.00849 | 0.00316 | 0.00000 | 0.000 | 15 | 5.05 | . |
| train_tunnel_fades | abrupt-fade | 47 | 4.7008 | 4.6967 | 4.7050 | 0.00421 | 0.00417 | 0.00004 | 0.032 | 14 | 5.05 | . |
| train_tunnel_fades | abrupt-fade | 61 | 4.7050 | 4.7050 | 4.7175 | 0.01254 | 0.00571 | 0.00000 | 0.000 | 15 | 5.05 | B |
