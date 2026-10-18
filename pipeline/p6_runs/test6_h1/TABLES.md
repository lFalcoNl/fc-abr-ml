# PREREG6 test6: h1

Windows: 3000, recordings (clusters): 2249, bootstrap seed 9000. Claim: claim6.PREREG6_SPEC (PREREG6.md section 3).

**Overall PASS (every unit, comparator and test): True.** 5-seed mean only: True. Confirm bootstrap seed PASS: True.

## Registered tests

### 5-seed mean: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | NI | +0.0182 | -0.2650 | [+0.0057, +0.0326] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0383 | +0.0000 | [+0.0270, +0.0508] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0259 | +0.0000 | [+0.0194, +0.0327] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | NI | +0.0486 | -0.0500 | [+0.0240, +0.0818] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | NI | +0.0002 | -0.0001 | [+0.0001, +0.0004] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | NI | +0.0425 | -0.0500 | [+0.0198, +0.0756] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | -0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0217 | +0.0000 | [+0.0100, +0.0352] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0223 | +0.0000 | [+0.0141, +0.0310] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0173 | +0.0000 | [+0.0114, +0.0234] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0287 | -0.0500 | [+0.0065, +0.0611] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0001 | -0.0000 | [+0.0000, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0284 | -0.0500 | [+0.0068, +0.0604] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | -0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2237 | +0.0000 | [+0.2048, +0.2438] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.1168 | +0.0000 | [+0.0829, +0.1574] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0006 | +0.0000 | [+0.0004, +0.0008] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1673 | +0.0000 | [+0.1343, +0.2037] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0732 | +0.0000 | [+0.0480, +0.1070] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0636 | +0.0000 | [+0.0534, +0.0742] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | -0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3917 | +0.0000 | [+0.3545, +0.4297] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.3008 | +0.0000 | [+0.2231, +0.3848] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0014 | +0.0000 | [+0.0011, +0.0018] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.3757 | +0.0000 | [+0.2864, +0.4758] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0670 | +0.0000 | [+0.0489, +0.0852] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0476 | +0.0000 | [+0.0379, +0.0578] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.1136 | -0.2500 | [+0.1090, +0.1181] | 1e-4 (floor) | PASS |

### ml_s0: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | NI | +0.0223 | -0.2650 | [+0.0096, +0.0365] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0363 | +0.0000 | [+0.0250, +0.0487] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0250 | +0.0000 | [+0.0183, +0.0319] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | NI | +0.0446 | -0.0500 | [+0.0194, +0.0789] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | NI | +0.0002 | -0.0001 | [+0.0001, +0.0004] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | NI | +0.0402 | -0.0500 | [+0.0166, +0.0736] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0258 | +0.0000 | [+0.0140, +0.0396] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0203 | +0.0000 | [+0.0117, +0.0290] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0163 | +0.0000 | [+0.0101, +0.0228] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0247 | -0.0500 | [+0.0010, +0.0568] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0001 | -0.0000 | [+0.0000, +0.0003] | 0.0012 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0262 | -0.0500 | [+0.0033, +0.0593] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2278 | +0.0000 | [+0.2091, +0.2479] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.1129 | +0.0000 | [+0.0784, +0.1541] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0006 | +0.0000 | [+0.0004, +0.0007] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1653 | +0.0000 | [+0.1327, +0.2019] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0709 | +0.0000 | [+0.0449, +0.1043] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0627 | +0.0000 | [+0.0521, +0.0735] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3958 | +0.0000 | [+0.3590, +0.4344] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2968 | +0.0000 | [+0.2184, +0.3847] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0014 | +0.0000 | [+0.0011, +0.0018] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.3737 | +0.0000 | [+0.2797, +0.4714] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0647 | +0.0000 | [+0.0465, +0.0836] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0467 | +0.0000 | [+0.0367, +0.0569] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.1136 | -0.2500 | [+0.1092, +0.1183] | 1e-4 (floor) | PASS |

### ml_s1: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | NI | +0.0212 | -0.2650 | [+0.0082, +0.0357] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0370 | +0.0000 | [+0.0257, +0.0493] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0263 | +0.0000 | [+0.0197, +0.0333] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | NI | +0.0450 | -0.0500 | [+0.0208, +0.0782] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | NI | +0.0002 | -0.0001 | [+0.0001, +0.0004] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | NI | +0.0408 | -0.0500 | [+0.0181, +0.0739] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0247 | +0.0000 | [+0.0124, +0.0385] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0210 | +0.0000 | [+0.0127, +0.0298] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0177 | +0.0000 | [+0.0117, +0.0236] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0251 | -0.0500 | [+0.0026, +0.0579] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0001 | -0.0000 | [+0.0000, +0.0003] | 0.0005 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0267 | -0.0500 | [+0.0048, +0.0596] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2266 | +0.0000 | [+0.2069, +0.2470] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.1132 | +0.0000 | [+0.0788, +0.1536] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0006 | +0.0000 | [+0.0004, +0.0007] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1660 | +0.0000 | [+0.1331, +0.2034] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0714 | +0.0000 | [+0.0460, +0.1060] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0640 | +0.0000 | [+0.0534, +0.0748] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3947 | +0.0000 | [+0.3571, +0.4328] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2972 | +0.0000 | [+0.2197, +0.3816] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0014 | +0.0000 | [+0.0011, +0.0018] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.3743 | +0.0000 | [+0.2842, +0.4746] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0652 | +0.0000 | [+0.0474, +0.0839] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0480 | +0.0000 | [+0.0381, +0.0581] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.1136 | -0.2500 | [+0.1092, +0.1181] | 1e-4 (floor) | PASS |

### ml_s2: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | NI | +0.0185 | -0.2650 | [+0.0055, +0.0330] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0400 | +0.0000 | [+0.0287, +0.0524] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0263 | +0.0000 | [+0.0198, +0.0332] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | NI | +0.0504 | -0.0500 | [+0.0253, +0.0838] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | NI | +0.0002 | -0.0001 | [+0.0001, +0.0004] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | NI | +0.0433 | -0.0500 | [+0.0203, +0.0761] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0220 | +0.0000 | [+0.0101, +0.0358] | 0.0002 | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0240 | +0.0000 | [+0.0154, +0.0330] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0177 | +0.0000 | [+0.0113, +0.0242] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0305 | -0.0500 | [+0.0084, +0.0629] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0001 | -0.0000 | [+0.0000, +0.0003] | 0.0002 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0293 | -0.0500 | [+0.0073, +0.0619] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2239 | +0.0000 | [+0.2048, +0.2441] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.1186 | +0.0000 | [+0.0841, +0.1597] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0006 | +0.0000 | [+0.0004, +0.0008] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1690 | +0.0000 | [+0.1368, +0.2065] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0740 | +0.0000 | [+0.0486, +0.1091] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0640 | +0.0000 | [+0.0539, +0.0743] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3920 | +0.0000 | [+0.3546, +0.4306] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.3026 | +0.0000 | [+0.2259, +0.3871] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0014 | +0.0000 | [+0.0011, +0.0019] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.3773 | +0.0000 | [+0.2873, +0.4783] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0678 | +0.0000 | [+0.0499, +0.0869] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0480 | +0.0000 | [+0.0381, +0.0582] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.1136 | -0.2500 | [+0.1090, +0.1181] | 1e-4 (floor) | PASS |

### ml_s3: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | NI | +0.0144 | -0.2650 | [+0.0017, +0.0290] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0387 | +0.0000 | [+0.0269, +0.0514] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0260 | +0.0000 | [+0.0191, +0.0331] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | NI | +0.0533 | -0.0500 | [+0.0278, +0.0871] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | NI | +0.0003 | -0.0001 | [+0.0001, +0.0004] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | NI | +0.0457 | -0.0500 | [+0.0220, +0.0798] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0179 | +0.0000 | [+0.0055, +0.0315] | 0.0015 | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0227 | +0.0000 | [+0.0140, +0.0317] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0173 | +0.0000 | [+0.0113, +0.0235] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0334 | -0.0500 | [+0.0110, +0.0653] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0002 | -0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0316 | -0.0500 | [+0.0091, +0.0647] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2198 | +0.0000 | [+0.2012, +0.2398] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.1216 | +0.0000 | [+0.0881, +0.1620] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0006 | +0.0000 | [+0.0004, +0.0008] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1677 | +0.0000 | [+0.1344, +0.2061] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0763 | +0.0000 | [+0.0511, +0.1103] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0637 | +0.0000 | [+0.0532, +0.0745] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3879 | +0.0000 | [+0.3514, +0.4261] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.3056 | +0.0000 | [+0.2283, +0.3921] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0015 | +0.0000 | [+0.0011, +0.0019] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.3760 | +0.0000 | [+0.2851, +0.4754] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0702 | +0.0000 | [+0.0510, +0.0893] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0477 | +0.0000 | [+0.0376, +0.0578] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.1136 | -0.2500 | [+0.1091, +0.1180] | 1e-4 (floor) | PASS |

### ml_s4: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | NI | +0.0147 | -0.2650 | [+0.0020, +0.0290] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0397 | +0.0000 | [+0.0282, +0.0524] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0260 | +0.0000 | [+0.0195, +0.0328] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | NI | +0.0497 | -0.0500 | [+0.0245, +0.0835] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | NI | +0.0002 | -0.0001 | [+0.0001, +0.0004] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | NI | +0.0426 | -0.0500 | [+0.0197, +0.0753] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0182 | +0.0000 | [+0.0063, +0.0319] | 0.0009 | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0237 | +0.0000 | [+0.0153, +0.0322] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0173 | +0.0000 | [+0.0113, +0.0235] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0298 | -0.0500 | [+0.0074, +0.0634] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0001 | -0.0000 | [+0.0000, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0285 | -0.0500 | [+0.0063, +0.0603] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2201 | +0.0000 | [+0.2006, +0.2409] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.1179 | +0.0000 | [+0.0839, +0.1579] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0006 | +0.0000 | [+0.0004, +0.0008] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1687 | +0.0000 | [+0.1362, +0.2049] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0732 | +0.0000 | [+0.0478, +0.1074] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0637 | +0.0000 | [+0.0535, +0.0741] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3882 | +0.0000 | [+0.3515, +0.4278] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.3019 | +0.0000 | [+0.2234, +0.3864] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0014 | +0.0000 | [+0.0011, +0.0018] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.3770 | +0.0000 | [+0.2868, +0.4760] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0670 | +0.0000 | [+0.0482, +0.0859] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0477 | +0.0000 | [+0.0379, +0.0580] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.1136 | -0.2500 | [+0.1091, +0.1181] | 1e-4 (floor) | PASS |

## Descriptive means per window

| policy | qoe_lin | rebuffer_s | rebuffer_ratio | stall_count | longest_stall_s | stalled | startup_s | bitrate_mbps | switches |
|---|---|---|---|---|---|---|---|---|---|
| ML 5-seed mean | 13.2689 | 0.0547 | 0.0003 | 0.0310 | 0.0488 | 0.0247 | 0.3308 | 13.9410 | 3.5232 |
| ml_s0 | 13.2730 | 0.0587 | 0.0003 | 0.0330 | 0.0511 | 0.0257 | 0.3308 | 13.9458 | 3.5073 |
| ml_s1 | 13.2718 | 0.0583 | 0.0003 | 0.0323 | 0.0506 | 0.0243 | 0.3308 | 13.9452 | 3.5050 |
| ml_s2 | 13.2691 | 0.0529 | 0.0003 | 0.0293 | 0.0480 | 0.0243 | 0.3308 | 13.9403 | 3.5277 |
| ml_s3 | 13.2650 | 0.0499 | 0.0002 | 0.0307 | 0.0456 | 0.0247 | 0.3308 | 13.9352 | 3.5390 |
| ml_s4 | 13.2653 | 0.0536 | 0.0003 | 0.0297 | 0.0488 | 0.0247 | 0.3308 | 13.9387 | 3.5370 |
| TTP-MPC (Fugu approx., +startup rule) | 13.2506 | 0.1033 | 0.0005 | 0.0693 | 0.0913 | 0.0507 | 0.3308 | 13.9523 | 3.4683 |
| TTP-MPC6 (data-parity predictor) | 13.2471 | 0.0834 | 0.0004 | 0.0533 | 0.0772 | 0.0420 | 0.3308 | 13.9482 | 3.4647 |
| MPC (+startup rule) | 13.0452 | 0.1715 | 0.0008 | 0.1983 | 0.1220 | 0.0883 | 0.3308 | 13.7676 | 4.2987 |
| Pensieve-Puffer | 12.8771 | 0.3555 | 0.0017 | 0.4067 | 0.1158 | 0.0723 | 0.4444 | 13.6926 | 4.3780 |

## Descriptive (not registered): where the QoE difference comes from (5-seed mean minus comparator)

Linear QoE = mean bitrate - 16 x (rebuffer + startup) / 49 - switches x mean switch size / 49.

| comparator | QoE diff | quality | rebuffering | startup | smoothness | residual |
|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | +0.0182 | -0.0112 | +0.0159 | +0.0000 | +0.0136 | -0.0000 |
| TTP-MPC6 (data-parity predictor) | +0.0217 | -0.0071 | +0.0094 | +0.0000 | +0.0195 | -0.0000 |
| MPC (+startup rule) | +0.2237 | +0.1734 | +0.0382 | +0.0000 | +0.0121 | +0.0000 |
| Pensieve-Puffer | +0.3917 | +0.2485 | +0.0982 | +0.0371 | +0.0080 | -0.0000 |
