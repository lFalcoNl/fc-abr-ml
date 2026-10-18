# PREREG6 confirm6: h1

Windows: 1500, recordings (clusters): 1336, bootstrap seed 8000. Claim: claim6.PREREG6_SPEC (PREREG6.md section 3).

**Overall PASS (every unit, comparator and test): True.** 5-seed mean only: True. Confirm bootstrap seed PASS: True.

## Registered tests

### 5-seed mean: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | NI | +0.0278 | -0.2643 | [+0.0169, +0.0393] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0373 | +0.0000 | [+0.0218, +0.0538] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0225 | +0.0000 | [+0.0134, +0.0321] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | NI | +0.0361 | -0.0500 | [+0.0215, +0.0521] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | NI | +0.0002 | -0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | NI | +0.0305 | -0.0500 | [+0.0181, +0.0448] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0296 | +0.0000 | [+0.0187, +0.0413] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0140 | +0.0000 | [+0.0043, +0.0244] | 0.0009 | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0092 | +0.0000 | [+0.0024, +0.0160] | 0.0030 | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0080 | -0.0500 | [-0.0028, +0.0188] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0000 | -0.0000 | [-0.0000, +0.0001] | 0.0080 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0069 | -0.0500 | [-0.0030, +0.0162] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2534 | +0.0000 | [+0.2308, +0.2767] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.0943 | +0.0000 | [+0.0663, +0.1241] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0005 | +0.0000 | [+0.0003, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1547 | +0.0000 | [+0.1165, +0.1963] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0519 | +0.0000 | [+0.0335, +0.0704] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0652 | +0.0000 | [+0.0514, +0.0794] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [-0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3976 | +0.0000 | [+0.3504, +0.4487] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2218 | +0.0000 | [+0.1459, +0.3064] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0011 | +0.0000 | [+0.0007, +0.0015] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.2840 | +0.0000 | [+0.1891, +0.3938] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0603 | +0.0000 | [+0.0386, +0.0823] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0465 | +0.0000 | [+0.0341, +0.0598] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.0951 | -0.2500 | [+0.0896, +0.1006] | 1e-4 (floor) | PASS |

### ml_s0: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | NI | +0.0300 | -0.2643 | [+0.0183, +0.0417] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0347 | +0.0000 | [+0.0192, +0.0519] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0207 | +0.0000 | [+0.0114, +0.0302] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | NI | +0.0307 | -0.0500 | [+0.0170, +0.0463] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | NI | +0.0002 | -0.0000 | [+0.0001, +0.0002] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | NI | +0.0265 | -0.0500 | [+0.0146, +0.0398] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0319 | +0.0000 | [+0.0205, +0.0440] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0113 | +0.0000 | [+0.0013, +0.0220] | 0.0149 | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0073 | +0.0000 | [+0.0000, +0.0147] | 0.0279 | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0025 | -0.0500 | [-0.0073, +0.0122] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0000 | -0.0000 | [-0.0000, +0.0001] | 0.0480 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0029 | -0.0500 | [-0.0068, +0.0118] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2556 | +0.0000 | [+0.2327, +0.2793] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.0889 | +0.0000 | [+0.0612, +0.1186] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0004 | +0.0000 | [+0.0003, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1520 | +0.0000 | [+0.1135, +0.1930] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0479 | +0.0000 | [+0.0301, +0.0656] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0633 | +0.0000 | [+0.0497, +0.0777] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3998 | +0.0000 | [+0.3526, +0.4511] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2164 | +0.0000 | [+0.1403, +0.3001] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0010 | +0.0000 | [+0.0007, +0.0014] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.2813 | +0.0000 | [+0.1878, +0.3867] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0563 | +0.0000 | [+0.0336, +0.0782] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0447 | +0.0000 | [+0.0316, +0.0584] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.0951 | -0.2500 | [+0.0898, +0.1009] | 1e-4 (floor) | PASS |

### ml_s1: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | NI | +0.0319 | -0.2643 | [+0.0201, +0.0443] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0380 | +0.0000 | [+0.0223, +0.0552] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0227 | +0.0000 | [+0.0135, +0.0324] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | NI | +0.0388 | -0.0500 | [+0.0230, +0.0568] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | NI | +0.0002 | -0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | NI | +0.0324 | -0.0500 | [+0.0188, +0.0480] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0338 | +0.0000 | [+0.0224, +0.0459] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0147 | +0.0000 | [+0.0040, +0.0259] | 0.0035 | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0093 | +0.0000 | [+0.0020, +0.0167] | 0.0066 | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0106 | -0.0500 | [-0.0015, +0.0241] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0001 | -0.0000 | [-0.0000, +0.0001] | 0.0036 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0089 | -0.0500 | [-0.0017, +0.0196] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2576 | +0.0000 | [+0.2349, +0.2818] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.0970 | +0.0000 | [+0.0675, +0.1293] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0005 | +0.0000 | [+0.0003, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1553 | +0.0000 | [+0.1171, +0.1971] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0538 | +0.0000 | [+0.0345, +0.0723] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0653 | +0.0000 | [+0.0512, +0.0795] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.4017 | +0.0000 | [+0.3533, +0.4518] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2245 | +0.0000 | [+0.1470, +0.3099] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0011 | +0.0000 | [+0.0007, +0.0015] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.2847 | +0.0000 | [+0.1900, +0.3880] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0622 | +0.0000 | [+0.0405, +0.0837] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0467 | +0.0000 | [+0.0339, +0.0597] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.0951 | -0.2500 | [+0.0898, +0.1006] | 1e-4 (floor) | PASS |

### ml_s2: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | NI | +0.0283 | -0.2643 | [+0.0173, +0.0400] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0360 | +0.0000 | [+0.0204, +0.0537] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0220 | +0.0000 | [+0.0127, +0.0315] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | NI | +0.0319 | -0.0500 | [+0.0178, +0.0476] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | NI | +0.0002 | -0.0000 | [+0.0001, +0.0002] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | NI | +0.0278 | -0.0500 | [+0.0160, +0.0408] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0302 | +0.0000 | [+0.0189, +0.0423] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0127 | +0.0000 | [+0.0033, +0.0227] | 0.0046 | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0087 | +0.0000 | [+0.0020, +0.0159] | 0.0089 | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0037 | -0.0500 | [-0.0065, +0.0134] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0000 | -0.0000 | [-0.0000, +0.0001] | 0.0315 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0042 | -0.0500 | [-0.0055, +0.0130] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2540 | +0.0000 | [+0.2318, +0.2775] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.0901 | +0.0000 | [+0.0620, +0.1199] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0005 | +0.0000 | [+0.0003, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1533 | +0.0000 | [+0.1149, +0.1946] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0491 | +0.0000 | [+0.0311, +0.0668] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0647 | +0.0000 | [+0.0504, +0.0789] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3982 | +0.0000 | [+0.3486, +0.4489] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2175 | +0.0000 | [+0.1405, +0.3019] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0010 | +0.0000 | [+0.0007, +0.0014] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.2827 | +0.0000 | [+0.1860, +0.3872] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0575 | +0.0000 | [+0.0353, +0.0802] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0460 | +0.0000 | [+0.0332, +0.0594] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.0951 | -0.2500 | [+0.0895, +0.1007] | 1e-4 (floor) | PASS |

### ml_s3: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | NI | +0.0252 | -0.2643 | [+0.0127, +0.0381] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0387 | +0.0000 | [+0.0232, +0.0558] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0233 | +0.0000 | [+0.0140, +0.0326] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | NI | +0.0420 | -0.0500 | [+0.0251, +0.0614] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | NI | +0.0002 | -0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | NI | +0.0350 | -0.0500 | [+0.0203, +0.0514] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0271 | +0.0000 | [+0.0148, +0.0403] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0153 | +0.0000 | [+0.0053, +0.0262] | 0.0020 | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0100 | +0.0000 | [+0.0027, +0.0172] | 0.0039 | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0139 | -0.0500 | [+0.0006, +0.0286] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0001 | -0.0000 | [+0.0000, +0.0001] | 0.0016 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0114 | -0.0500 | [-0.0009, +0.0243] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2509 | +0.0000 | [+0.2274, +0.2751] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.1002 | +0.0000 | [+0.0704, +0.1326] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0005 | +0.0000 | [+0.0003, +0.0007] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1560 | +0.0000 | [+0.1180, +0.1980] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0563 | +0.0000 | [+0.0360, +0.0780] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0660 | +0.0000 | [+0.0516, +0.0807] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3950 | +0.0000 | [+0.3463, +0.4464] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2277 | +0.0000 | [+0.1533, +0.3134] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0011 | +0.0000 | [+0.0007, +0.0015] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.2853 | +0.0000 | [+0.1903, +0.3910] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0647 | +0.0000 | [+0.0422, +0.0875] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0473 | +0.0000 | [+0.0346, +0.0605] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.0951 | -0.2500 | [+0.0896, +0.1008] | 1e-4 (floor) | PASS |

### ml_s4: PASS

| comparator | metric | test | mean diff (good dir.) | boundary | 95% CI | p (one-sided) | result |
|---|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | qoe_lin | NI | +0.0234 | -0.2643 | [+0.0121, +0.0348] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stall_count | sup | +0.0393 | +0.0000 | [+0.0239, +0.0567] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | stalled | sup | +0.0240 | +0.0000 | [+0.0147, +0.0336] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_s | NI | +0.0373 | -0.0500 | [+0.0216, +0.0544] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | rebuffer_ratio | NI | +0.0002 | -0.0000 | [+0.0001, +0.0003] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | longest_stall_s | NI | +0.0309 | -0.0500 | [+0.0181, +0.0463] | 1e-4 (floor) | PASS |
| TTP-MPC (Fugu approx., +startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | qoe_lin | sup | +0.0253 | +0.0000 | [+0.0137, +0.0378] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | stall_count | sup | +0.0160 | +0.0000 | [+0.0060, +0.0267] | 0.0007 | PASS |
| TTP-MPC6 (data-parity predictor) | stalled | sup | +0.0107 | +0.0000 | [+0.0040, +0.0178] | 0.0016 | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_s | NI | +0.0091 | -0.0500 | [-0.0029, +0.0220] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | rebuffer_ratio | NI | +0.0000 | -0.0000 | [-0.0000, +0.0001] | 0.0050 | PASS |
| TTP-MPC6 (data-parity predictor) | longest_stall_s | NI | +0.0073 | -0.0500 | [-0.0033, +0.0177] | 1e-4 (floor) | PASS |
| TTP-MPC6 (data-parity predictor) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | qoe_lin | sup | +0.2491 | +0.0000 | [+0.2262, +0.2723] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_s | sup | +0.0954 | +0.0000 | [+0.0666, +0.1266] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | rebuffer_ratio | sup | +0.0005 | +0.0000 | [+0.0003, +0.0006] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stall_count | sup | +0.1567 | +0.0000 | [+0.1181, +0.1989] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | longest_stall_s | sup | +0.0522 | +0.0000 | [+0.0332, +0.0713] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | stalled | sup | +0.0667 | +0.0000 | [+0.0527, +0.0811] | 1e-4 (floor) | PASS |
| MPC (+startup rule) | startup_s | NI | +0.0000 | -0.2500 | [+0.0000, +0.0000] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | qoe_lin | sup | +0.3932 | +0.0000 | [+0.3454, +0.4443] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_s | sup | +0.2229 | +0.0000 | [+0.1460, +0.3073] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | rebuffer_ratio | sup | +0.0011 | +0.0000 | [+0.0007, +0.0015] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stall_count | sup | +0.2860 | +0.0000 | [+0.1931, +0.3894] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | longest_stall_s | sup | +0.0606 | +0.0000 | [+0.0391, +0.0819] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | stalled | sup | +0.0480 | +0.0000 | [+0.0351, +0.0612] | 1e-4 (floor) | PASS |
| Pensieve-Puffer | startup_s | NI | +0.0951 | -0.2500 | [+0.0897, +0.1007] | 1e-4 (floor) | PASS |

## Descriptive means per window

| policy | qoe_lin | rebuffer_s | rebuffer_ratio | stall_count | longest_stall_s | stalled | startup_s | bitrate_mbps | switches |
|---|---|---|---|---|---|---|---|---|---|
| ML 5-seed mean | 13.2446 | 0.0492 | 0.0002 | 0.0300 | 0.0387 | 0.0208 | 0.3816 | 13.9233 | 3.4907 |
| ml_s0 | 13.2469 | 0.0546 | 0.0003 | 0.0327 | 0.0427 | 0.0227 | 0.3816 | 13.9300 | 3.5040 |
| ml_s1 | 13.2488 | 0.0465 | 0.0002 | 0.0293 | 0.0368 | 0.0207 | 0.3816 | 13.9251 | 3.4660 |
| ml_s2 | 13.2452 | 0.0534 | 0.0003 | 0.0313 | 0.0414 | 0.0213 | 0.3816 | 13.9235 | 3.4673 |
| ml_s3 | 13.2421 | 0.0433 | 0.0002 | 0.0287 | 0.0342 | 0.0200 | 0.3816 | 13.9178 | 3.5133 |
| ml_s4 | 13.2403 | 0.0480 | 0.0002 | 0.0280 | 0.0383 | 0.0193 | 0.3816 | 13.9202 | 3.5027 |
| TTP-MPC (Fugu approx., +startup rule) | 13.2169 | 0.0853 | 0.0004 | 0.0673 | 0.0692 | 0.0433 | 0.3816 | 13.9219 | 3.4853 |
| TTP-MPC6 (data-parity predictor) | 13.2150 | 0.0571 | 0.0003 | 0.0440 | 0.0456 | 0.0300 | 0.3816 | 13.9211 | 3.5020 |
| MPC (+startup rule) | 12.9912 | 0.1435 | 0.0007 | 0.1847 | 0.0906 | 0.0860 | 0.3816 | 13.7090 | 4.3633 |
| Pensieve-Puffer | 12.8471 | 0.2710 | 0.0013 | 0.3140 | 0.0990 | 0.0673 | 0.4767 | 13.6325 | 4.2993 |

## Descriptive (not registered): where the QoE difference comes from (5-seed mean minus comparator)

Linear QoE = mean bitrate - 16 x (rebuffer + startup) / 49 - switches x mean switch size / 49.

| comparator | QoE diff | quality | rebuffering | startup | smoothness | residual |
|---|---|---|---|---|---|---|
| TTP-MPC (Fugu approx., +startup rule) | +0.0278 | +0.0014 | +0.0118 | +0.0000 | +0.0146 | +0.0000 |
| TTP-MPC6 (data-parity predictor) | +0.0296 | +0.0023 | +0.0026 | +0.0000 | +0.0248 | +0.0000 |
| MPC (+startup rule) | +0.2534 | +0.2143 | +0.0308 | +0.0000 | +0.0083 | +0.0000 |
| Pensieve-Puffer | +0.3976 | +0.2908 | +0.0724 | +0.0311 | +0.0033 | +0.0000 |
