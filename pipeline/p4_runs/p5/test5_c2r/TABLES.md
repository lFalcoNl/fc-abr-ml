# PREREG5 test5: c2r

Windows: 3000, recordings (clusters): 2242, bootstrap seed 6000. QoE mode: {"ttp_mpc": "NI", "mpc": "superior", "pensieve_puffer": "superior"}.

**Overall PASS (every unit, comparator and test): True.** 5-seed mean only: True. Confirm bootstrap seed PASS: True.

## Registered tests

### Unit: 5-seed mean (PASS)

| comparator | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | qoe_lin_NI | -0.0625 | -0.2653 | [-0.0736, -0.0518] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_s_sup | +0.0378 | +0.0000 | [+0.0241, +0.0528] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_ratio_sup | +0.0002 | +0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stall_count_sup | +0.0449 | +0.0000 | [+0.0331, +0.0581] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | longest_stall_s_sup | +0.0305 | +0.0000 | [+0.0187, +0.0438] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stalled_sup | +0.0269 | +0.0000 | [+0.0203, +0.0338] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin_sup | +0.1494 | +0.0000 | [+0.1345, +0.1646] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s_sup | +0.1048 | +0.0000 | [+0.0833, +0.1281] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio_sup | +0.0005 | +0.0000 | [+0.0004, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count_sup | +0.1689 | +0.0000 | [+0.1389, +0.2018] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s_sup | +0.0642 | +0.0000 | [+0.0491, +0.0795] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled_sup | +0.0679 | +0.0000 | [+0.0575, +0.0786] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin_sup | +0.2643 | +0.0000 | [+0.2316, +0.2978] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s_sup | +0.2530 | +0.0000 | [+0.1837, +0.3264] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio_sup | +0.0012 | +0.0000 | [+0.0009, +0.0016] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count_sup | +0.3449 | +0.0000 | [+0.2597, +0.4387] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s_sup | +0.0530 | +0.0000 | [+0.0316, +0.0727] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled_sup | +0.0449 | +0.0000 | [+0.0361, +0.0545] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_NI | +0.1091 | -0.2500 | [+0.1046, +0.1136] | 1e-4 (floor) | PASS |

### Unit: ml_s0 (PASS)

| comparator | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | qoe_lin_NI | -0.0650 | -0.2653 | [-0.0766, -0.0533] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_s_sup | +0.0414 | +0.0000 | [+0.0266, +0.0582] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_ratio_sup | +0.0002 | +0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stall_count_sup | +0.0463 | +0.0000 | [+0.0341, +0.0599] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | longest_stall_s_sup | +0.0334 | +0.0000 | [+0.0205, +0.0476] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stalled_sup | +0.0277 | +0.0000 | [+0.0206, +0.0349] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin_sup | +0.1469 | +0.0000 | [+0.1316, +0.1626] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s_sup | +0.1084 | +0.0000 | [+0.0859, +0.1322] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio_sup | +0.0005 | +0.0000 | [+0.0004, +0.0007] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count_sup | +0.1703 | +0.0000 | [+0.1395, +0.2033] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s_sup | +0.0671 | +0.0000 | [+0.0524, +0.0826] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled_sup | +0.0687 | +0.0000 | [+0.0580, +0.0796] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin_sup | +0.2618 | +0.0000 | [+0.2296, +0.2962] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s_sup | +0.2565 | +0.0000 | [+0.1877, +0.3289] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio_sup | +0.0012 | +0.0000 | [+0.0009, +0.0016] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count_sup | +0.3463 | +0.0000 | [+0.2624, +0.4390] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s_sup | +0.0559 | +0.0000 | [+0.0350, +0.0755] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled_sup | +0.0457 | +0.0000 | [+0.0366, +0.0550] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_NI | +0.1091 | -0.2500 | [+0.1047, +0.1136] | 1e-4 (floor) | PASS |

### Unit: ml_s1 (PASS)

| comparator | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | qoe_lin_NI | -0.0572 | -0.2653 | [-0.0684, -0.0464] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_s_sup | +0.0381 | +0.0000 | [+0.0244, +0.0530] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_ratio_sup | +0.0002 | +0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stall_count_sup | +0.0450 | +0.0000 | [+0.0327, +0.0585] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | longest_stall_s_sup | +0.0304 | +0.0000 | [+0.0183, +0.0433] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stalled_sup | +0.0263 | +0.0000 | [+0.0196, +0.0337] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin_sup | +0.1547 | +0.0000 | [+0.1391, +0.1702] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s_sup | +0.1051 | +0.0000 | [+0.0832, +0.1280] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio_sup | +0.0005 | +0.0000 | [+0.0004, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count_sup | +0.1690 | +0.0000 | [+0.1382, +0.2015] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s_sup | +0.0641 | +0.0000 | [+0.0494, +0.0797] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled_sup | +0.0673 | +0.0000 | [+0.0567, +0.0783] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin_sup | +0.2696 | +0.0000 | [+0.2364, +0.3035] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s_sup | +0.2533 | +0.0000 | [+0.1859, +0.3270] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio_sup | +0.0012 | +0.0000 | [+0.0009, +0.0016] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count_sup | +0.3450 | +0.0000 | [+0.2614, +0.4358] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s_sup | +0.0529 | +0.0000 | [+0.0312, +0.0733] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled_sup | +0.0443 | +0.0000 | [+0.0351, +0.0537] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_NI | +0.1091 | -0.2500 | [+0.1046, +0.1135] | 1e-4 (floor) | PASS |

### Unit: ml_s2 (PASS)

| comparator | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | qoe_lin_NI | -0.0605 | -0.2653 | [-0.0720, -0.0494] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_s_sup | +0.0365 | +0.0000 | [+0.0214, +0.0526] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_ratio_sup | +0.0002 | +0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stall_count_sup | +0.0453 | +0.0000 | [+0.0329, +0.0592] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | longest_stall_s_sup | +0.0298 | +0.0000 | [+0.0168, +0.0434] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stalled_sup | +0.0273 | +0.0000 | [+0.0202, +0.0348] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin_sup | +0.1514 | +0.0000 | [+0.1355, +0.1672] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s_sup | +0.1034 | +0.0000 | [+0.0806, +0.1271] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio_sup | +0.0005 | +0.0000 | [+0.0004, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count_sup | +0.1693 | +0.0000 | [+0.1392, +0.2014] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s_sup | +0.0635 | +0.0000 | [+0.0480, +0.0798] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled_sup | +0.0683 | +0.0000 | [+0.0576, +0.0791] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin_sup | +0.2663 | +0.0000 | [+0.2335, +0.3000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s_sup | +0.2516 | +0.0000 | [+0.1825, +0.3262] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio_sup | +0.0012 | +0.0000 | [+0.0009, +0.0016] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count_sup | +0.3453 | +0.0000 | [+0.2623, +0.4384] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s_sup | +0.0523 | +0.0000 | [+0.0303, +0.0725] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled_sup | +0.0453 | +0.0000 | [+0.0360, +0.0549] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_NI | +0.1091 | -0.2500 | [+0.1046, +0.1135] | 1e-4 (floor) | PASS |

### Unit: ml_s3 (PASS)

| comparator | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | qoe_lin_NI | -0.0673 | -0.2653 | [-0.0787, -0.0560] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_s_sup | +0.0392 | +0.0000 | [+0.0241, +0.0554] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_ratio_sup | +0.0002 | +0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stall_count_sup | +0.0460 | +0.0000 | [+0.0334, +0.0599] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | longest_stall_s_sup | +0.0323 | +0.0000 | [+0.0202, +0.0456] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stalled_sup | +0.0283 | +0.0000 | [+0.0213, +0.0358] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin_sup | +0.1445 | +0.0000 | [+0.1295, +0.1600] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s_sup | +0.1062 | +0.0000 | [+0.0836, +0.1303] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio_sup | +0.0005 | +0.0000 | [+0.0004, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count_sup | +0.1700 | +0.0000 | [+0.1398, +0.2034] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s_sup | +0.0660 | +0.0000 | [+0.0509, +0.0818] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled_sup | +0.0693 | +0.0000 | [+0.0585, +0.0805] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin_sup | +0.2594 | +0.0000 | [+0.2268, +0.2923] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s_sup | +0.2544 | +0.0000 | [+0.1865, +0.3275] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio_sup | +0.0012 | +0.0000 | [+0.0009, +0.0016] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count_sup | +0.3460 | +0.0000 | [+0.2607, +0.4391] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s_sup | +0.0549 | +0.0000 | [+0.0326, +0.0755] | 0.0002 | PASS |
| Pensieve-Puffer | stalled_sup | +0.0463 | +0.0000 | [+0.0369, +0.0562] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_NI | +0.1091 | -0.2500 | [+0.1047, +0.1136] | 1e-4 (floor) | PASS |

### Unit: ml_s4 (PASS)

| comparator | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | qoe_lin_NI | -0.0625 | -0.2653 | [-0.0736, -0.0514] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_s_sup | +0.0340 | +0.0000 | [+0.0198, +0.0492] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_ratio_sup | +0.0002 | +0.0000 | [+0.0001, +0.0002] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stall_count_sup | +0.0420 | +0.0000 | [+0.0289, +0.0557] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | longest_stall_s_sup | +0.0266 | +0.0000 | [+0.0141, +0.0399] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stalled_sup | +0.0250 | +0.0000 | [+0.0181, +0.0321] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin_sup | +0.1494 | +0.0000 | [+0.1337, +0.1652] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s_sup | +0.1009 | +0.0000 | [+0.0787, +0.1242] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio_sup | +0.0005 | +0.0000 | [+0.0004, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count_sup | +0.1660 | +0.0000 | [+0.1353, +0.1984] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s_sup | +0.0603 | +0.0000 | [+0.0450, +0.0759] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled_sup | +0.0660 | +0.0000 | [+0.0554, +0.0769] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin_sup | +0.2643 | +0.0000 | [+0.2313, +0.2988] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s_sup | +0.2491 | +0.0000 | [+0.1805, +0.3232] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio_sup | +0.0012 | +0.0000 | [+0.0009, +0.0016] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count_sup | +0.3420 | +0.0000 | [+0.2598, +0.4335] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s_sup | +0.0491 | +0.0000 | [+0.0270, +0.0690] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled_sup | +0.0430 | +0.0000 | [+0.0338, +0.0524] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_NI | +0.1091 | -0.2500 | [+0.1047, +0.1136] | 1e-4 (floor) | PASS |

## Descriptive means per window

| policy | qoe_lin | rebuffer_s | rebuffer_ratio | stall_count | longest_stall_s | stalled | startup_s | bitrate_mbps | switches |
|---|---|---|---|---|---|---|---|---|---|
| ML 5-seed mean | 13.2028 | 0.0582 | 0.0003 | 0.0334 | 0.0499 | 0.0247 | 0.3274 | 13.8213 | 3.0832 |
| ml_s0 | 13.2003 | 0.0547 | 0.0003 | 0.0320 | 0.0470 | 0.0240 | 0.3274 | 13.8182 | 3.1053 |
| ml_s1 | 13.2081 | 0.0579 | 0.0003 | 0.0333 | 0.0500 | 0.0253 | 0.3274 | 13.8284 | 3.0743 |
| ml_s2 | 13.2049 | 0.0596 | 0.0003 | 0.0330 | 0.0506 | 0.0243 | 0.3274 | 13.8231 | 3.0773 |
| ml_s3 | 13.1980 | 0.0568 | 0.0003 | 0.0323 | 0.0481 | 0.0233 | 0.3274 | 13.8143 | 3.0833 |
| ml_s4 | 13.2028 | 0.0621 | 0.0003 | 0.0363 | 0.0538 | 0.0267 | 0.3274 | 13.8226 | 3.0757 |
| TTP-MPC (+startup rule) | 13.2653 | 0.0961 | 0.0005 | 0.0783 | 0.0804 | 0.0517 | 0.3274 | 13.9803 | 3.5973 |
| MPC (+startup rule) | 13.0535 | 0.1630 | 0.0008 | 0.2023 | 0.1141 | 0.0927 | 0.3274 | 13.7828 | 4.3900 |
| Pensieve-Puffer | 12.9385 | 0.3112 | 0.0015 | 0.3783 | 0.1029 | 0.0697 | 0.4364 | 13.7272 | 4.2777 |

## Descriptive (not registered): bitrate and switches, 5-seed mean minus comparator

Two-sided 95% interval of the recording-clustered paired bootstrap (10,000 resamples).

| comparator | metric | mean diff | 95% CI |
|---|---|---|---|
| TTP-MPC (+startup rule) | bitrate_mbps | -0.1590 | [-0.1746, -0.1439] |
| TTP-MPC (+startup rule) | switches | -0.5141 | [-0.6087, -0.4221] |
| MPC (+startup rule) | bitrate_mbps | +0.0385 | [+0.0203, +0.0566] |
| MPC (+startup rule) | switches | -1.3068 | [-1.4232, -1.1979] |
| Pensieve-Puffer | bitrate_mbps | +0.0941 | [+0.0721, +0.1168] |
| Pensieve-Puffer | switches | -1.1945 | [-1.2963, -1.0972] |

## Descriptive (not registered): where the QoE difference comes from (5-seed mean minus comparator)

Linear QoE per window = mean bitrate - 16 x (rebuffer + startup) / 49 - switches x mean switch size / 49 (49 segments; `residual` is what these terms leave unexplained).

| comparator | QoE diff | quality (bitrate) | rebuffering | startup | smoothness | residual |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | -0.0625 | -0.1590 | +0.0124 | +0.0000 | +0.0841 | -0.0000 |
| MPC (+startup rule) | +0.1494 | +0.0385 | +0.0342 | +0.0000 | +0.0767 | +0.0000 |
| Pensieve-Puffer | +0.2643 | +0.0941 | +0.0826 | +0.0356 | +0.0519 | +0.0000 |
