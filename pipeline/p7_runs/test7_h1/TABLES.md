# PREREG7 test7: h1

Windows: 3000, recordings (clusters): 2340, bootstrap seed 9500. Claim: claim7.PRIMARY (PREREG7.md).

**Overall PASS (every unit, comparator and test): True.** 5-seed mean only: True. Confirm bootstrap seed PASS: True.

## Registered tests

### 5-seed mean: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | sup | +0.0269 | +0.0000 | [+0.0166, +0.0378] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | sup | +0.0293 | +0.0000 | [+0.0149, +0.0453] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | sup | +0.0001 | +0.0000 | [+0.0001, +0.0002] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0446 | +0.0000 | [+0.0333, +0.0571] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | sup | +0.0230 | +0.0000 | [+0.0098, +0.0373] | 0.0006 | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0258 | +0.0000 | [+0.0191, +0.0326] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0293 | +0.0000 | [+0.0194, +0.0395] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0186 | +0.0000 | [+0.0106, +0.0272] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0121 | +0.0000 | [+0.0063, +0.0180] | 0.0002 | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0061 | -0.0500 | [-0.0113, +0.0238] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0000 | -0.0001 | [-0.0000, +0.0001] | 0.0034 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0050 | -0.0500 | [-0.0103, +0.0196] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2427 | +0.0000 | [+0.2227, +0.2623] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.0936 | +0.0000 | [+0.0577, +0.1265] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0005 | +0.0000 | [+0.0003, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1626 | +0.0000 | [+0.1381, +0.1884] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0459 | +0.0000 | [+0.0256, +0.0653] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0705 | +0.0000 | [+0.0604, +0.0811] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3985 | +0.0000 | [+0.3628, +0.4352] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2215 | +0.0000 | [+0.1557, +0.2949] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0011 | +0.0000 | [+0.0008, +0.0014] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.3053 | +0.0000 | [+0.2245, +0.3944] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0468 | +0.0000 | [+0.0225, +0.0700] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0441 | +0.0000 | [+0.0347, +0.0539] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.1060 | -0.2500 | [+0.1014, +0.1105] | 1e-4 (floor) | PASS |

### ml_s0: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | sup | +0.0280 | +0.0000 | [+0.0171, +0.0393] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | sup | +0.0221 | +0.0000 | [+0.0064, +0.0385] | 0.0030 | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | sup | +0.0001 | +0.0000 | [+0.0000, +0.0002] | 0.0016 | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0430 | +0.0000 | [+0.0314, +0.0554] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | sup | +0.0148 | +0.0000 | [-0.0027, +0.0308] | 0.0468 | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0250 | +0.0000 | [+0.0181, +0.0321] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0304 | +0.0000 | [+0.0199, +0.0415] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0170 | +0.0000 | [+0.0083, +0.0263] | 0.0002 | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0113 | +0.0000 | [+0.0056, +0.0173] | 0.0005 | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | -0.0012 | -0.0500 | [-0.0200, +0.0170] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | -0.0000 | -0.0001 | [-0.0001, +0.0001] | 0.0321 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | -0.0033 | -0.0500 | [-0.0222, +0.0133] | 0.0002 | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2438 | +0.0000 | [+0.2240, +0.2638] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.0863 | +0.0000 | [+0.0509, +0.1192] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0004 | +0.0000 | [+0.0003, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1610 | +0.0000 | [+0.1368, +0.1878] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0376 | +0.0000 | [+0.0141, +0.0590] | 0.0010 | PASS |
| MPC (+startup rule) | stalled | sup | +0.0697 | +0.0000 | [+0.0596, +0.0802] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3996 | +0.0000 | [+0.3639, +0.4376] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2143 | +0.0000 | [+0.1472, +0.2883] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0010 | +0.0000 | [+0.0007, +0.0014] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.3037 | +0.0000 | [+0.2224, +0.3947] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0386 | +0.0000 | [+0.0112, +0.0635] | 0.0032 | PASS |
| Pensieve-Puffer | stalled | sup | +0.0433 | +0.0000 | [+0.0342, +0.0529] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.1060 | -0.2500 | [+0.1015, +0.1105] | 1e-4 (floor) | PASS |

### ml_s1: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | sup | +0.0316 | +0.0000 | [+0.0209, +0.0429] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | sup | +0.0254 | +0.0000 | [+0.0098, +0.0416] | 0.0006 | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | sup | +0.0001 | +0.0000 | [+0.0001, +0.0002] | 0.0005 | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0440 | +0.0000 | [+0.0321, +0.0563] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | sup | +0.0213 | +0.0000 | [+0.0076, +0.0353] | 0.0014 | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0253 | +0.0000 | [+0.0185, +0.0322] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0340 | +0.0000 | [+0.0233, +0.0452] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0180 | +0.0000 | [+0.0098, +0.0270] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0117 | +0.0000 | [+0.0059, +0.0178] | 0.0002 | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0022 | -0.0500 | [-0.0165, +0.0206] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0000 | -0.0001 | [-0.0001, +0.0001] | 0.0161 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0032 | -0.0500 | [-0.0122, +0.0178] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2474 | +0.0000 | [+0.2273, +0.2679] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.0897 | +0.0000 | [+0.0529, +0.1234] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0004 | +0.0000 | [+0.0003, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1620 | +0.0000 | [+0.1364, +0.1882] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0442 | +0.0000 | [+0.0238, +0.0635] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0700 | +0.0000 | [+0.0595, +0.0809] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.4032 | +0.0000 | [+0.3672, +0.4397] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2176 | +0.0000 | [+0.1522, +0.2913] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0010 | +0.0000 | [+0.0007, +0.0014] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.3047 | +0.0000 | [+0.2230, +0.3942] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0451 | +0.0000 | [+0.0201, +0.0690] | 0.0005 | PASS |
| Pensieve-Puffer | stalled | sup | +0.0437 | +0.0000 | [+0.0344, +0.0532] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.1060 | -0.2500 | [+0.1016, +0.1106] | 1e-4 (floor) | PASS |

### ml_s2: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | sup | +0.0280 | +0.0000 | [+0.0175, +0.0394] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | sup | +0.0284 | +0.0000 | [+0.0119, +0.0454] | 0.0002 | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | sup | +0.0001 | +0.0000 | [+0.0001, +0.0002] | 0.0002 | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0460 | +0.0000 | [+0.0340, +0.0586] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | sup | +0.0204 | +0.0000 | [+0.0026, +0.0374] | 0.0137 | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0263 | +0.0000 | [+0.0194, +0.0333] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0304 | +0.0000 | [+0.0203, +0.0411] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0200 | +0.0000 | [+0.0114, +0.0290] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0127 | +0.0000 | [+0.0067, +0.0187] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0051 | -0.0500 | [-0.0144, +0.0241] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0000 | -0.0001 | [-0.0001, +0.0001] | 0.0079 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0024 | -0.0500 | [-0.0167, +0.0202] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2438 | +0.0000 | [+0.2242, +0.2632] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.0927 | +0.0000 | [+0.0559, +0.1256] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0005 | +0.0000 | [+0.0003, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1640 | +0.0000 | [+0.1396, +0.1907] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0433 | +0.0000 | [+0.0201, +0.0647] | 0.0003 | PASS |
| MPC (+startup rule) | stalled | sup | +0.0710 | +0.0000 | [+0.0606, +0.0816] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3996 | +0.0000 | [+0.3630, +0.4370] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2206 | +0.0000 | [+0.1552, +0.2946] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0011 | +0.0000 | [+0.0008, +0.0014] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.3067 | +0.0000 | [+0.2256, +0.3999] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0442 | +0.0000 | [+0.0191, +0.0684] | 0.0005 | PASS |
| Pensieve-Puffer | stalled | sup | +0.0447 | +0.0000 | [+0.0349, +0.0544] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.1060 | -0.2500 | [+0.1014, +0.1105] | 1e-4 (floor) | PASS |

### ml_s3: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | sup | +0.0223 | +0.0000 | [+0.0118, +0.0332] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | sup | +0.0326 | +0.0000 | [+0.0169, +0.0495] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | sup | +0.0002 | +0.0000 | [+0.0001, +0.0002] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0437 | +0.0000 | [+0.0319, +0.0560] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | sup | +0.0272 | +0.0000 | [+0.0133, +0.0427] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0260 | +0.0000 | [+0.0190, +0.0331] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0247 | +0.0000 | [+0.0147, +0.0354] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0177 | +0.0000 | [+0.0090, +0.0269] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0123 | +0.0000 | [+0.0064, +0.0185] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0093 | -0.0500 | [-0.0097, +0.0283] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0000 | -0.0001 | [-0.0000, +0.0001] | 0.0012 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0091 | -0.0500 | [-0.0066, +0.0250] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2381 | +0.0000 | [+0.2189, +0.2579] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.0968 | +0.0000 | [+0.0609, +0.1311] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0005 | +0.0000 | [+0.0003, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1617 | +0.0000 | [+0.1369, +0.1874] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0501 | +0.0000 | [+0.0299, +0.0696] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0707 | +0.0000 | [+0.0602, +0.0816] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3939 | +0.0000 | [+0.3574, +0.4303] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2248 | +0.0000 | [+0.1596, +0.2976] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0011 | +0.0000 | [+0.0008, +0.0014] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.3043 | +0.0000 | [+0.2226, +0.3964] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0510 | +0.0000 | [+0.0276, +0.0734] | 0.0002 | PASS |
| Pensieve-Puffer | stalled | sup | +0.0443 | +0.0000 | [+0.0348, +0.0543] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.1060 | -0.2500 | [+0.1015, +0.1106] | 1e-4 (floor) | PASS |

### ml_s4: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | sup | +0.0246 | +0.0000 | [+0.0139, +0.0360] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | sup | +0.0382 | +0.0000 | [+0.0236, +0.0546] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | sup | +0.0002 | +0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0463 | +0.0000 | [+0.0346, +0.0587] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | sup | +0.0315 | +0.0000 | [+0.0193, +0.0454] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0263 | +0.0000 | [+0.0194, +0.0335] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0270 | +0.0000 | [+0.0163, +0.0378] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0203 | +0.0000 | [+0.0121, +0.0293] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0127 | +0.0000 | [+0.0065, +0.0188] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0149 | -0.0500 | [-0.0022, +0.0326] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0001 | -0.0001 | [-0.0000, +0.0002] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0135 | -0.0500 | [+0.0003, +0.0270] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2404 | +0.0000 | [+0.2198, +0.2611] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.1024 | +0.0000 | [+0.0665, +0.1364] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0005 | +0.0000 | [+0.0003, +0.0007] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1643 | +0.0000 | [+0.1388, +0.1908] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0544 | +0.0000 | [+0.0352, +0.0737] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0710 | +0.0000 | [+0.0606, +0.0821] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3962 | +0.0000 | [+0.3612, +0.4342] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2304 | +0.0000 | [+0.1647, +0.3036] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0011 | +0.0000 | [+0.0008, +0.0014] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.3070 | +0.0000 | [+0.2279, +0.3973] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0553 | +0.0000 | [+0.0313, +0.0777] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0447 | +0.0000 | [+0.0352, +0.0546] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.1060 | -0.2500 | [+0.1016, +0.1106] | 1e-4 (floor) | PASS |

## Secondary claim (claim7.SECONDARY, bootstrap seed 59500): FAIL (5-seed mean only: False)

### 5-seed mean: FAIL

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0293 | +0.0000 | [+0.0193, +0.0394] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | sup | +0.0061 | +0.0000 | [-0.0118, +0.0240] | 0.2504 | FAIL |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | sup | +0.0000 | +0.0000 | [-0.0000, +0.0001] | 0.2065 | FAIL |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0186 | +0.0000 | [+0.0106, +0.0275] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | sup | +0.0050 | +0.0000 | [-0.0102, +0.0195] | 0.2525 | FAIL |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0121 | +0.0000 | [+0.0064, +0.0178] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |

### ml_s0: FAIL

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0304 | +0.0000 | [+0.0199, +0.0410] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | sup | -0.0012 | +0.0000 | [-0.0202, +0.0177] | 0.5366 | FAIL |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | sup | -0.0000 | +0.0000 | [-0.0001, +0.0001] | 0.5083 | FAIL |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0170 | +0.0000 | [+0.0082, +0.0262] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | sup | -0.0033 | +0.0000 | [-0.0224, +0.0133] | 0.6306 | FAIL |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0113 | +0.0000 | [+0.0054, +0.0173] | 0.0002 | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |

### ml_s1: FAIL

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0340 | +0.0000 | [+0.0233, +0.0453] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | sup | +0.0022 | +0.0000 | [-0.0165, +0.0207] | 0.4105 | FAIL |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | sup | +0.0000 | +0.0000 | [-0.0001, +0.0001] | 0.3790 | FAIL |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0180 | +0.0000 | [+0.0098, +0.0271] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | sup | +0.0032 | +0.0000 | [-0.0123, +0.0180] | 0.3351 | FAIL |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0117 | +0.0000 | [+0.0057, +0.0176] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |

### ml_s2: FAIL

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0304 | +0.0000 | [+0.0200, +0.0415] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | sup | +0.0051 | +0.0000 | [-0.0144, +0.0248] | 0.3086 | FAIL |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | sup | +0.0000 | +0.0000 | [-0.0001, +0.0001] | 0.2469 | FAIL |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0200 | +0.0000 | [+0.0117, +0.0291] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | sup | +0.0024 | +0.0000 | [-0.0172, +0.0200] | 0.3784 | FAIL |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0127 | +0.0000 | [+0.0067, +0.0186] | 0.0002 | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |

### ml_s3: FAIL

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0247 | +0.0000 | [+0.0143, +0.0350] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | sup | +0.0093 | +0.0000 | [-0.0091, +0.0282] | 0.1662 | FAIL |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | sup | +0.0000 | +0.0000 | [-0.0000, +0.0001] | 0.1442 | FAIL |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0177 | +0.0000 | [+0.0091, +0.0268] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | sup | +0.0091 | +0.0000 | [-0.0072, +0.0253] | 0.1302 | FAIL |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0123 | +0.0000 | [+0.0064, +0.0185] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |

### ml_s4: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0270 | +0.0000 | [+0.0161, +0.0380] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | sup | +0.0149 | +0.0000 | [-0.0021, +0.0323] | 0.0431 | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | sup | +0.0001 | +0.0000 | [-0.0000, +0.0002] | 0.0310 | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0203 | +0.0000 | [+0.0119, +0.0292] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | sup | +0.0135 | +0.0000 | [-0.0004, +0.0274] | 0.0293 | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0127 | +0.0000 | [+0.0066, +0.0188] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |

## Descriptive means per window

| policy | qoe_lin | rebuffer_s | rebuffer_ratio | stall_count | longest_stall_s | stalled | startup_s | bitrate_mbps | switches |
|---|---|---|---|---|---|---|---|---|---|
| ML 5-seed mean | 12.8668 | 0.2092 | 0.0008 | 0.0711 | 0.0972 | 0.0355 | 0.3641 | 13.6243 | 3.9701 |
| ml_s0 | 12.8679 | 0.2164 | 0.0008 | 0.0727 | 0.1055 | 0.0363 | 0.3641 | 13.6287 | 3.9723 |
| ml_s1 | 12.8715 | 0.2131 | 0.0008 | 0.0717 | 0.0989 | 0.0360 | 0.3641 | 13.6286 | 3.9313 |
| ml_s2 | 12.8679 | 0.2101 | 0.0008 | 0.0697 | 0.0998 | 0.0350 | 0.3641 | 13.6248 | 3.9643 |
| ml_s3 | 12.8622 | 0.2059 | 0.0008 | 0.0720 | 0.0931 | 0.0353 | 0.3641 | 13.6187 | 4.0020 |
| ml_s4 | 12.8645 | 0.2003 | 0.0008 | 0.0693 | 0.0887 | 0.0350 | 0.3641 | 13.6206 | 3.9807 |
| TTP-MPC (Fugu approx., +startup rule) | 12.8399 | 0.2385 | 0.0010 | 0.1157 | 0.1202 | 0.0613 | 0.3641 | 13.6232 | 3.9133 |
| TTP-MPC6 (data-parity predictor) | 12.8375 | 0.2152 | 0.0008 | 0.0897 | 0.1022 | 0.0477 | 0.3641 | 13.6195 | 3.9010 |
| MPC (+startup rule) | 12.6241 | 0.3027 | 0.0013 | 0.2337 | 0.1431 | 0.1060 | 0.3641 | 13.4152 | 4.7323 |
| Pensieve-Puffer | 12.4683 | 0.4307 | 0.0019 | 0.3763 | 0.1440 | 0.0797 | 0.4701 | 13.3160 | 4.5207 |

## Descriptive (not registered): where the QoE difference comes from (5-seed mean minus comparator)

Linear QoE = mean bitrate - 16 x (rebuffer + startup) / 49 - switches x mean switch size / 49.

| comparator | QoE diff | quality | rebuffering | startup | smoothness | residual |
|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | +0.0269 | +0.0011 | +0.0096 | +0.0000 | +0.0162 | -0.0000 |
| TTP-MPC6 (data-parity predictor) | +0.0293 | +0.0047 | +0.0020 | +0.0000 | +0.0226 | +0.0000 |
| MPC (+startup rule) | +0.2427 | +0.2090 | +0.0306 | +0.0000 | +0.0031 | +0.0000 |
| Pensieve-Puffer | +0.3985 | +0.3083 | +0.0723 | +0.0346 | -0.0167 | +0.0000 |
