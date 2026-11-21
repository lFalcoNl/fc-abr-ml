# PREREG5 dev-confirm5: c2r

Windows: 1500, recordings (clusters): 1201, bootstrap seed 5000. QoE mode: {"ttp_mpc": "NI", "mpc": "superior", "pensieve_puffer": "superior"}.

**Overall PASS (every unit, comparator and test): True.** 5-seed mean only: True. Confirm bootstrap seed PASS: True.

## Registered tests

### Unit: 5-seed mean (PASS)

| comparator | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | qoe_lin_NI | -0.0631 | -0.2537 | [-0.0792, -0.0471] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_s_sup | +0.0390 | +0.0000 | [+0.0211, +0.0596] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_ratio_sup | +0.0002 | +0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stall_count_sup | +0.0441 | +0.0000 | [+0.0273, +0.0624] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | longest_stall_s_sup | +0.0284 | +0.0000 | [+0.0139, +0.0460] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stalled_sup | +0.0268 | +0.0000 | [+0.0177, +0.0365] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin_sup | +0.1466 | +0.0000 | [+0.1241, +0.1704] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s_sup | +0.1429 | +0.0000 | [+0.1027, +0.1887] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio_sup | +0.0007 | +0.0000 | [+0.0005, +0.0009] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count_sup | +0.1968 | +0.0000 | [+0.1542, +0.2467] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s_sup | +0.0894 | +0.0000 | [+0.0611, +0.1218] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled_sup | +0.0895 | +0.0000 | [+0.0740, +0.1052] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin_sup | +0.3366 | +0.0000 | [+0.2871, +0.3904] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s_sup | +0.2948 | +0.0000 | [+0.1978, +0.4031] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio_sup | +0.0014 | +0.0000 | [+0.0010, +0.0019] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count_sup | +0.3661 | +0.0000 | [+0.2484, +0.5008] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s_sup | +0.0717 | +0.0000 | [+0.0456, +0.0975] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled_sup | +0.0588 | +0.0000 | [+0.0458, +0.0727] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_NI | +0.1091 | -0.2500 | [+0.1024, +0.1157] | 1e-4 (floor) | PASS |

### Unit: ml_s0 (PASS)

| comparator | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | qoe_lin_NI | -0.0650 | -0.2537 | [-0.0822, -0.0478] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_s_sup | +0.0355 | +0.0000 | [+0.0147, +0.0593] | 0.0002 | PASS |
| TTP-MPC (+startup rule) | rebuffer_ratio_sup | +0.0002 | +0.0000 | [+0.0001, +0.0003] | 0.0004 | PASS |
| TTP-MPC (+startup rule) | stall_count_sup | +0.0427 | +0.0000 | [+0.0253, +0.0621] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | longest_stall_s_sup | +0.0253 | +0.0000 | [+0.0100, +0.0434] | 0.0007 | PASS |
| TTP-MPC (+startup rule) | stalled_sup | +0.0273 | +0.0000 | [+0.0179, +0.0375] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin_sup | +0.1446 | +0.0000 | [+0.1210, +0.1699] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s_sup | +0.1395 | +0.0000 | [+0.0970, +0.1888] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio_sup | +0.0007 | +0.0000 | [+0.0005, +0.0009] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count_sup | +0.1953 | +0.0000 | [+0.1520, +0.2444] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s_sup | +0.0863 | +0.0000 | [+0.0564, +0.1194] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled_sup | +0.0900 | +0.0000 | [+0.0744, +0.1066] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin_sup | +0.3347 | +0.0000 | [+0.2852, +0.3865] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s_sup | +0.2914 | +0.0000 | [+0.1955, +0.4015] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio_sup | +0.0014 | +0.0000 | [+0.0010, +0.0019] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count_sup | +0.3647 | +0.0000 | [+0.2484, +0.5013] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s_sup | +0.0686 | +0.0000 | [+0.0422, +0.0939] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled_sup | +0.0593 | +0.0000 | [+0.0458, +0.0735] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_NI | +0.1091 | -0.2500 | [+0.1025, +0.1158] | 1e-4 (floor) | PASS |

### Unit: ml_s1 (PASS)

| comparator | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | qoe_lin_NI | -0.0574 | -0.2537 | [-0.0738, -0.0412] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_s_sup | +0.0429 | +0.0000 | [+0.0226, +0.0672] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_ratio_sup | +0.0002 | +0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stall_count_sup | +0.0453 | +0.0000 | [+0.0283, +0.0643] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | longest_stall_s_sup | +0.0286 | +0.0000 | [+0.0123, +0.0466] | 0.0005 | PASS |
| TTP-MPC (+startup rule) | stalled_sup | +0.0260 | +0.0000 | [+0.0164, +0.0362] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin_sup | +0.1522 | +0.0000 | [+0.1287, +0.1765] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s_sup | +0.1469 | +0.0000 | [+0.1055, +0.1961] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio_sup | +0.0007 | +0.0000 | [+0.0005, +0.0009] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count_sup | +0.1980 | +0.0000 | [+0.1551, +0.2467] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s_sup | +0.0896 | +0.0000 | [+0.0604, +0.1224] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled_sup | +0.0887 | +0.0000 | [+0.0732, +0.1043] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin_sup | +0.3423 | +0.0000 | [+0.2923, +0.3932] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s_sup | +0.2987 | +0.0000 | [+0.2002, +0.4077] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio_sup | +0.0014 | +0.0000 | [+0.0010, +0.0019] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count_sup | +0.3673 | +0.0000 | [+0.2490, +0.5071] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s_sup | +0.0719 | +0.0000 | [+0.0447, +0.0985] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled_sup | +0.0580 | +0.0000 | [+0.0445, +0.0721] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_NI | +0.1091 | -0.2500 | [+0.1025, +0.1155] | 1e-4 (floor) | PASS |

### Unit: ml_s2 (PASS)

| comparator | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | qoe_lin_NI | -0.0581 | -0.2537 | [-0.0748, -0.0413] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_s_sup | +0.0418 | +0.0000 | [+0.0209, +0.0657] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_ratio_sup | +0.0002 | +0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stall_count_sup | +0.0453 | +0.0000 | [+0.0287, +0.0644] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | longest_stall_s_sup | +0.0300 | +0.0000 | [+0.0142, +0.0478] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stalled_sup | +0.0273 | +0.0000 | [+0.0180, +0.0372] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin_sup | +0.1516 | +0.0000 | [+0.1278, +0.1767] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s_sup | +0.1458 | +0.0000 | [+0.1031, +0.1959] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio_sup | +0.0007 | +0.0000 | [+0.0005, +0.0009] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count_sup | +0.1980 | +0.0000 | [+0.1547, +0.2475] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s_sup | +0.0910 | +0.0000 | [+0.0620, +0.1238] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled_sup | +0.0900 | +0.0000 | [+0.0744, +0.1061] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin_sup | +0.3416 | +0.0000 | [+0.2924, +0.3959] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s_sup | +0.2977 | +0.0000 | [+0.2011, +0.4046] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio_sup | +0.0014 | +0.0000 | [+0.0010, +0.0019] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count_sup | +0.3673 | +0.0000 | [+0.2517, +0.5010] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s_sup | +0.0732 | +0.0000 | [+0.0460, +0.0994] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled_sup | +0.0593 | +0.0000 | [+0.0459, +0.0733] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_NI | +0.1091 | -0.2500 | [+0.1028, +0.1157] | 1e-4 (floor) | PASS |

### Unit: ml_s3 (PASS)

| comparator | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | qoe_lin_NI | -0.0693 | -0.2537 | [-0.0872, -0.0515] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_s_sup | +0.0452 | +0.0000 | [+0.0255, +0.0682] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_ratio_sup | +0.0002 | +0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stall_count_sup | +0.0453 | +0.0000 | [+0.0286, +0.0645] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | longest_stall_s_sup | +0.0330 | +0.0000 | [+0.0184, +0.0504] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | stalled_sup | +0.0267 | +0.0000 | [+0.0173, +0.0365] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin_sup | +0.1403 | +0.0000 | [+0.1170, +0.1651] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s_sup | +0.1492 | +0.0000 | [+0.1058, +0.1989] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio_sup | +0.0007 | +0.0000 | [+0.0005, +0.0009] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count_sup | +0.1980 | +0.0000 | [+0.1555, +0.2462] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s_sup | +0.0940 | +0.0000 | [+0.0654, +0.1258] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled_sup | +0.0893 | +0.0000 | [+0.0734, +0.1058] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin_sup | +0.3304 | +0.0000 | [+0.2814, +0.3832] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s_sup | +0.3010 | +0.0000 | [+0.2044, +0.4080] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio_sup | +0.0015 | +0.0000 | [+0.0010, +0.0020] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count_sup | +0.3673 | +0.0000 | [+0.2485, +0.5020] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s_sup | +0.0763 | +0.0000 | [+0.0502, +0.1021] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled_sup | +0.0587 | +0.0000 | [+0.0450, +0.0727] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_NI | +0.1091 | -0.2500 | [+0.1025, +0.1157] | 1e-4 (floor) | PASS |

### Unit: ml_s4 (PASS)

| comparator | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | qoe_lin_NI | -0.0655 | -0.2537 | [-0.0820, -0.0494] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | rebuffer_s_sup | +0.0293 | +0.0000 | [+0.0074, +0.0511] | 0.0063 | PASS |
| TTP-MPC (+startup rule) | rebuffer_ratio_sup | +0.0002 | +0.0000 | [+0.0000, +0.0003] | 0.0014 | PASS |
| TTP-MPC (+startup rule) | stall_count_sup | +0.0420 | +0.0000 | [+0.0250, +0.0617] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | longest_stall_s_sup | +0.0252 | +0.0000 | [+0.0096, +0.0436] | 0.0007 | PASS |
| TTP-MPC (+startup rule) | stalled_sup | +0.0267 | +0.0000 | [+0.0170, +0.0366] | 1e-4 (floor) | PASS |
| TTP-MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin_sup | +0.1442 | +0.0000 | [+0.1226, +0.1667] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s_sup | +0.1333 | +0.0000 | [+0.0990, +0.1696] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio_sup | +0.0007 | +0.0000 | [+0.0005, +0.0008] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count_sup | +0.1947 | +0.0000 | [+0.1517, +0.2443] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s_sup | +0.0862 | +0.0000 | [+0.0600, +0.1144] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled_sup | +0.0893 | +0.0000 | [+0.0736, +0.1053] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin_sup | +0.3342 | +0.0000 | [+0.2836, +0.3885] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s_sup | +0.2851 | +0.0000 | [+0.1822, +0.3970] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio_sup | +0.0014 | +0.0000 | [+0.0009, +0.0019] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count_sup | +0.3640 | +0.0000 | [+0.2471, +0.5010] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s_sup | +0.0685 | +0.0000 | [+0.0400, +0.0963] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled_sup | +0.0587 | +0.0000 | [+0.0453, +0.0724] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_NI | +0.1091 | -0.2500 | [+0.1025, +0.1158] | 1e-4 (floor) | PASS |

## Descriptive means per window

| policy | qoe_lin | rebuffer_s | rebuffer_ratio | stall_count | longest_stall_s | stalled | startup_s | bitrate_mbps | switches |
|---|---|---|---|---|---|---|---|---|---|
| ML 5-seed mean | 12.6198 | 0.2129 | 0.0008 | 0.0805 | 0.0797 | 0.0339 | 0.3668 | 13.3049 | 3.3351 |
| ml_s0 | 12.6179 | 0.2163 | 0.0008 | 0.0820 | 0.0828 | 0.0333 | 0.3668 | 13.3009 | 3.3433 |
| ml_s1 | 12.6255 | 0.2090 | 0.0008 | 0.0793 | 0.0796 | 0.0347 | 0.3668 | 13.3118 | 3.3407 |
| ml_s2 | 12.6248 | 0.2101 | 0.0008 | 0.0793 | 0.0782 | 0.0333 | 0.3668 | 13.3098 | 3.3327 |
| ml_s3 | 12.6135 | 0.2067 | 0.0008 | 0.0793 | 0.0752 | 0.0340 | 0.3668 | 13.2959 | 3.3433 |
| ml_s4 | 12.6174 | 0.2226 | 0.0008 | 0.0827 | 0.0829 | 0.0340 | 0.3668 | 13.3064 | 3.3153 |
| TTP-MPC (+startup rule) | 12.6829 | 0.2519 | 0.0010 | 0.1247 | 0.1082 | 0.0607 | 0.3668 | 13.4781 | 4.0913 |
| MPC (+startup rule) | 12.4732 | 0.3558 | 0.0015 | 0.2773 | 0.1692 | 0.1233 | 0.3668 | 13.3043 | 4.9193 |
| Pensieve-Puffer | 12.2832 | 0.5077 | 0.0022 | 0.4467 | 0.1514 | 0.0927 | 0.4759 | 13.1576 | 4.5833 |

## Descriptive (not registered): bitrate and switches, 5-seed mean minus comparator

Two-sided 95% interval of the recording-clustered paired bootstrap (10,000 resamples).

| comparator | metric | mean diff | 95% CI |
|---|---|---|---|
| TTP-MPC (+startup rule) | bitrate_mbps | -0.1732 | [-0.1930, -0.1536] |
| TTP-MPC (+startup rule) | switches | -0.7563 | [-0.9041, -0.6149] |
| MPC (+startup rule) | bitrate_mbps | +0.0007 | [-0.0253, +0.0262] |
| MPC (+startup rule) | switches | -1.5843 | [-1.7691, -1.4045] |
| Pensieve-Puffer | bitrate_mbps | +0.1474 | [+0.1143, +0.1813] |
| Pensieve-Puffer | switches | -1.2483 | [-1.4107, -1.0899] |

## Descriptive (not registered): where the QoE difference comes from (5-seed mean minus comparator)

Linear QoE per window = mean bitrate - 16 x (rebuffer + startup) / 49 - switches x mean switch size / 49 (49 segments; `residual` is what these terms leave unexplained).

| comparator | QoE diff | quality (bitrate) | rebuffering | startup | smoothness | residual |
|---|---|---|---|---|---|---|
| TTP-MPC (+startup rule) | -0.0631 | -0.1732 | +0.0127 | -0.0000 | +0.0974 | +0.0000 |
| MPC (+startup rule) | +0.1466 | +0.0007 | +0.0467 | -0.0000 | +0.0992 | +0.0000 |
| Pensieve-Puffer | +0.3366 | +0.1474 | +0.0963 | +0.0356 | +0.0574 | +0.0000 |
