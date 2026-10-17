# Sealed-test audit of the frozen c2 controller (PREREG4), 2026-10-17

Written on the PREREG3 branch after merging the PREREG4 line. **No sealed-test rerun was made and none is permitted**: PREREG4 section 8 allows one test run plus a confirm run with a new bootstrap seed, and `TEST_LOOKS.jsonl` shows exactly one test look (logged 2026-10-17T10:59:44Z, result 12:21:12Z). Everything below is recomputed from the committed per-window rows by `pipeline/audit_prereg4.py` (independent of the gate code).

## Integrity checks

| check | result |
|---|---|
| Looks used | 1 dev-confirm (of at most 3 allowed) and 1 sealed test; both logged before running (TEST_LOOKS) |
| Frozen candidate | `pipeline/candidates4/c2.json` sha256 2befaa30...bec887 = the hash logged in both looks and in the manifest |
| Lock | `python pipeline/lock4.py check`: `PREREG4.lock OK` (lock hash 5a6cf91a...cdb6 in both looks) |
| Code or candidate changed after the looks | none (git diff of code, candidate, models and lock between the dev-confirm look, the test look and the latest push is empty) |
| Manifest | 30 of 31 files match; the 31st is the train-window file, not committed (rebuilt from the public release) |
| Data leakage | session ids (full ids): train 21,449, dev 2,040, test 2,109; overlap train/dev 0, train/test 0, dev/test 0 |
| Post-test tuning | none: no commit after the test look touches code, candidate, models or the lock |

## Verdicts

| stage | unit | verdict |
|---|---|---|
| Sealed test, 3,000 windows, 2,109 recordings | 5-seed mean (registered) | **PASS** (all 7 tests against TTP-MPC, Pensieve-Puffer and MPC, p = 0.0001) |
| Sealed test | each of the 5 seeds alone | **PASS** x5 |
| Dev-confirm, 1,500 windows | 5-seed mean | **PASS** |
| Dev-confirm | each seed alone | **PASS** x5 |
| BOLA (secondary, not in the claim) | all | **FAIL** on the 5 stall metrics: BOLA stalls less (stalled share 2.0% vs the ML's 3.3%) |

What the registered claim is (PREREG4 section 6): QoE linear **non-inferior** (margin 2% of the comparator's mean), the **five stall metrics superior**, startup non-inferior. A QoE lead is not part of it. See `REVIEW_PREREG4.md`: the observed QoE lead over TTP-MPC and MPC is the startup term; with the same startup rule given to the comparators (dev-select) the ML is 0.053 below TTP-MPC in QoE, within the non-inferiority margin of 0.23, and still significantly better on all five stall metrics.

# Audit of the frozen c2 controller (PREREG4), recomputed from the committed per-window rows

## dev-confirm: 1500 windows, 1207 recordings, ML seeds 5

| controller | QoE linear | rebuffer s | rebuffer ratio | stall count | longest stall s | stalled share | startup s |
|---|---|---|---|---|---|---|---|
| ML (5-seed mean) | 11.5693 | 0.7531 | 0.0019 | 0.1744 | 0.1054 | 0.0453 | 0.4412 |
| ml_s0 | 11.5644 | 0.7564 | 0.0019 | 0.1767 | 0.1074 | 0.0467 | 0.4412 |
| ml_s1 | 11.5737 | 0.7526 | 0.0019 | 0.1713 | 0.1043 | 0.0447 | 0.4412 |
| ml_s2 | 11.5726 | 0.7549 | 0.0019 | 0.1760 | 0.1090 | 0.0453 | 0.4412 |
| ml_s3 | 11.5659 | 0.7440 | 0.0019 | 0.1720 | 0.0976 | 0.0440 | 0.4412 |
| ml_s4 | 11.5700 | 0.7574 | 0.0019 | 0.1760 | 0.1086 | 0.0460 | 0.4412 |
| ttp_mpc | 11.3263 | 0.7928 | 0.0021 | 0.2247 | 0.1344 | 0.0780 | 1.6864 |
| pensieve_puffer | 11.2245 | 1.0638 | 0.0034 | 0.5733 | 0.1936 | 0.1180 | 0.5574 |
| mpc | 11.1872 | 0.9745 | 0.0030 | 0.4660 | 0.2325 | 0.1680 | 1.3838 |
| bola | 10.8246 | 0.7050 | 0.0017 | 0.1400 | 0.0639 | 0.0193 | 0.4412 |

### dev-confirm, 5-seed mean (registered unit)

| comparator | test | ML better by | 95% CI | boundary | p | verdict |
|---|---|---|---|---|---|---|
| ttp_mpc | qoe_lin_NI | +0.2431 | [+0.1992, +0.2870] | -0.2265 | 0.0001 | PASS |
| ttp_mpc | rebuffer_s_sup | +0.0397 | [+0.0115, +0.0693] | +0.0000 | 0.0030 | PASS |
| ttp_mpc | rebuffer_ratio_sup | +0.0002 | [+0.0001, +0.0003] | +0.0000 | 0.0029 | PASS |
| ttp_mpc | stall_count_sup | +0.0503 | [+0.0319, +0.0698] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | longest_stall_s_sup | +0.0290 | [+0.0047, +0.0525] | +0.0000 | 0.0102 | PASS |
| ttp_mpc | stalled_sup | +0.0327 | [+0.0201, +0.0455] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | startup_NI | +1.2451 | [+1.1738, +1.3209] | -0.2500 | 0.0001 | PASS |
| **ttp_mpc** | **all 7** | | | | | **PASS** |
| pensieve_puffer | qoe_lin_NI | +0.3448 | [+0.2943, +0.3973] | -0.2245 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_s_sup | +0.3107 | [+0.2235, +0.4102] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_ratio_sup | +0.0015 | [+0.0011, +0.0020] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stall_count_sup | +0.3989 | [+0.2929, +0.5171] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | longest_stall_s_sup | +0.0882 | [+0.0575, +0.1190] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stalled_sup | +0.0727 | [+0.0563, +0.0889] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | startup_NI | +0.1162 | [+0.1093, +0.1232] | -0.2500 | 0.0001 | PASS |
| **pensieve_puffer** | **all 7** | | | | | **PASS** |
| mpc | qoe_lin_NI | +0.3821 | [+0.3277, +0.4413] | -0.2237 | 0.0001 | PASS |
| mpc | rebuffer_s_sup | +0.2214 | [+0.1686, +0.2775] | +0.0000 | 0.0001 | PASS |
| mpc | rebuffer_ratio_sup | +0.0011 | [+0.0008, +0.0013] | +0.0000 | 0.0001 | PASS |
| mpc | stall_count_sup | +0.2916 | [+0.2437, +0.3433] | +0.0000 | 0.0001 | PASS |
| mpc | longest_stall_s_sup | +0.1271 | [+0.0931, +0.1595] | +0.0000 | 0.0001 | PASS |
| mpc | stalled_sup | +0.1227 | [+0.1038, +0.1416] | +0.0000 | 0.0001 | PASS |
| mpc | startup_NI | +0.9425 | [+0.9031, +0.9830] | -0.2500 | 0.0001 | PASS |
| **mpc** | **all 7** | | | | | **PASS** |
| bola (secondary, not part of the claim) | qoe_lin_NI | +0.7447 | [+0.6927, +0.7978] | -0.2165 | 0.0001 | PASS |
| bola (secondary, not part of the claim) | rebuffer_s_sup | -0.0481 | [-0.0784, -0.0223] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | rebuffer_ratio_sup | -0.0002 | [-0.0004, -0.0001] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | stall_count_sup | -0.0344 | [-0.0449, -0.0247] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | longest_stall_s_sup | -0.0415 | [-0.0668, -0.0191] | +0.0000 | 0.9999 | FAIL |
| bola (secondary, not part of the claim) | stalled_sup | -0.0260 | [-0.0343, -0.0181] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | startup_NI | -0.0000 | [-0.0000, +0.0000] | -0.2500 | 0.0001 | PASS |
| **bola** | **all 7** | | | | | **FAIL** |

**Registered claim (ttp_mpc, pensieve_puffer, mpc): PASS**

### dev-confirm, ml_s0

| comparator | test | ML better by | 95% CI | boundary | p | verdict |
|---|---|---|---|---|---|---|
| ttp_mpc | qoe_lin_NI | +0.2381 | [+0.1957, +0.2824] | -0.2265 | 0.0001 | PASS |
| ttp_mpc | rebuffer_s_sup | +0.0364 | [+0.0058, +0.0681] | +0.0000 | 0.0098 | PASS |
| ttp_mpc | rebuffer_ratio_sup | +0.0002 | [+0.0000, +0.0003] | +0.0000 | 0.0085 | PASS |
| ttp_mpc | stall_count_sup | +0.0480 | [+0.0289, +0.0686] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | longest_stall_s_sup | +0.0270 | [+0.0014, +0.0517] | +0.0000 | 0.0205 | PASS |
| ttp_mpc | stalled_sup | +0.0313 | [+0.0180, +0.0448] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | startup_NI | +1.2451 | [+1.1733, +1.3207] | -0.2500 | 0.0001 | PASS |
| **ttp_mpc** | **all 7** | | | | | **PASS** |
| pensieve_puffer | qoe_lin_NI | +0.3399 | [+0.2902, +0.3921] | -0.2245 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_s_sup | +0.3073 | [+0.2193, +0.4069] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_ratio_sup | +0.0015 | [+0.0011, +0.0020] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stall_count_sup | +0.3967 | [+0.2932, +0.5115] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | longest_stall_s_sup | +0.0862 | [+0.0552, +0.1177] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stalled_sup | +0.0713 | [+0.0553, +0.0879] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | startup_NI | +0.1162 | [+0.1092, +0.1230] | -0.2500 | 0.0001 | PASS |
| **pensieve_puffer** | **all 7** | | | | | **PASS** |
| mpc | qoe_lin_NI | +0.3772 | [+0.3222, +0.4348] | -0.2237 | 0.0001 | PASS |
| mpc | rebuffer_s_sup | +0.2181 | [+0.1633, +0.2757] | +0.0000 | 0.0001 | PASS |
| mpc | rebuffer_ratio_sup | +0.0011 | [+0.0008, +0.0013] | +0.0000 | 0.0001 | PASS |
| mpc | stall_count_sup | +0.2893 | [+0.2407, +0.3416] | +0.0000 | 0.0001 | PASS |
| mpc | longest_stall_s_sup | +0.1251 | [+0.0894, +0.1596] | +0.0000 | 0.0001 | PASS |
| mpc | stalled_sup | +0.1213 | [+0.1024, +0.1409] | +0.0000 | 0.0001 | PASS |
| mpc | startup_NI | +0.9425 | [+0.9030, +0.9831] | -0.2500 | 0.0001 | PASS |
| **mpc** | **all 7** | | | | | **PASS** |
| bola (secondary, not part of the claim) | qoe_lin_NI | +0.7398 | [+0.6876, +0.7945] | -0.2165 | 0.0001 | PASS |
| bola (secondary, not part of the claim) | rebuffer_s_sup | -0.0514 | [-0.0837, -0.0239] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | rebuffer_ratio_sup | -0.0003 | [-0.0004, -0.0001] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | stall_count_sup | -0.0367 | [-0.0489, -0.0253] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | longest_stall_s_sup | -0.0435 | [-0.0699, -0.0199] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | stalled_sup | -0.0273 | [-0.0367, -0.0185] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | startup_NI | +0.0000 | [+0.0000, +0.0000] | -0.2500 | 0.0001 | PASS |
| **bola** | **all 7** | | | | | **FAIL** |

**Registered claim (ttp_mpc, pensieve_puffer, mpc): PASS**

### dev-confirm, ml_s1

| comparator | test | ML better by | 95% CI | boundary | p | verdict |
|---|---|---|---|---|---|---|
| ttp_mpc | qoe_lin_NI | +0.2474 | [+0.2040, +0.2931] | -0.2265 | 0.0001 | PASS |
| ttp_mpc | rebuffer_s_sup | +0.0402 | [+0.0083, +0.0711] | +0.0000 | 0.0066 | PASS |
| ttp_mpc | rebuffer_ratio_sup | +0.0002 | [+0.0000, +0.0003] | +0.0000 | 0.0058 | PASS |
| ttp_mpc | stall_count_sup | +0.0533 | [+0.0346, +0.0731] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | longest_stall_s_sup | +0.0301 | [+0.0033, +0.0554] | +0.0000 | 0.0149 | PASS |
| ttp_mpc | stalled_sup | +0.0333 | [+0.0207, +0.0465] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | startup_NI | +1.2451 | [+1.1722, +1.3198] | -0.2500 | 0.0001 | PASS |
| **ttp_mpc** | **all 7** | | | | | **PASS** |
| pensieve_puffer | qoe_lin_NI | +0.3492 | [+0.2986, +0.4015] | -0.2245 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_s_sup | +0.3112 | [+0.2230, +0.4072] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_ratio_sup | +0.0015 | [+0.0011, +0.0020] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stall_count_sup | +0.4020 | [+0.2980, +0.5187] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | longest_stall_s_sup | +0.0893 | [+0.0562, +0.1208] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stalled_sup | +0.0733 | [+0.0564, +0.0901] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | startup_NI | +0.1162 | [+0.1093, +0.1230] | -0.2500 | 0.0001 | PASS |
| **pensieve_puffer** | **all 7** | | | | | **PASS** |
| mpc | qoe_lin_NI | +0.3865 | [+0.3296, +0.4446] | -0.2237 | 0.0001 | PASS |
| mpc | rebuffer_s_sup | +0.2219 | [+0.1666, +0.2791] | +0.0000 | 0.0001 | PASS |
| mpc | rebuffer_ratio_sup | +0.0011 | [+0.0008, +0.0014] | +0.0000 | 0.0001 | PASS |
| mpc | stall_count_sup | +0.2947 | [+0.2460, +0.3464] | +0.0000 | 0.0001 | PASS |
| mpc | longest_stall_s_sup | +0.1282 | [+0.0935, +0.1630] | +0.0000 | 0.0001 | PASS |
| mpc | stalled_sup | +0.1233 | [+0.1042, +0.1434] | +0.0000 | 0.0001 | PASS |
| mpc | startup_NI | +0.9425 | [+0.9029, +0.9849] | -0.2500 | 0.0001 | PASS |
| **mpc** | **all 7** | | | | | **PASS** |
| bola (secondary, not part of the claim) | qoe_lin_NI | +0.7491 | [+0.6952, +0.8040] | -0.2165 | 0.0001 | PASS |
| bola (secondary, not part of the claim) | rebuffer_s_sup | -0.0476 | [-0.0807, -0.0196] | +0.0000 | 0.9999 | FAIL |
| bola (secondary, not part of the claim) | rebuffer_ratio_sup | -0.0002 | [-0.0004, -0.0001] | +0.0000 | 0.9999 | FAIL |
| bola (secondary, not part of the claim) | stall_count_sup | -0.0313 | [-0.0420, -0.0214] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | longest_stall_s_sup | -0.0404 | [-0.0670, -0.0163] | +0.0000 | 0.9998 | FAIL |
| bola (secondary, not part of the claim) | stalled_sup | -0.0253 | [-0.0344, -0.0168] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | startup_NI | +0.0000 | [+0.0000, +0.0000] | -0.2500 | 0.0001 | PASS |
| **bola** | **all 7** | | | | | **FAIL** |

**Registered claim (ttp_mpc, pensieve_puffer, mpc): PASS**

### dev-confirm, ml_s2

| comparator | test | ML better by | 95% CI | boundary | p | verdict |
|---|---|---|---|---|---|---|
| ttp_mpc | qoe_lin_NI | +0.2463 | [+0.2039, +0.2920] | -0.2265 | 0.0001 | PASS |
| ttp_mpc | rebuffer_s_sup | +0.0378 | [+0.0071, +0.0697] | +0.0000 | 0.0080 | PASS |
| ttp_mpc | rebuffer_ratio_sup | +0.0002 | [+0.0000, +0.0003] | +0.0000 | 0.0075 | PASS |
| ttp_mpc | stall_count_sup | +0.0487 | [+0.0292, +0.0692] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | longest_stall_s_sup | +0.0253 | [-0.0018, +0.0502] | +0.0000 | 0.0322 | PASS |
| ttp_mpc | stalled_sup | +0.0327 | [+0.0192, +0.0461] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | startup_NI | +1.2451 | [+1.1729, +1.3209] | -0.2500 | 0.0001 | PASS |
| **ttp_mpc** | **all 7** | | | | | **PASS** |
| pensieve_puffer | qoe_lin_NI | +0.3481 | [+0.2986, +0.4009] | -0.2245 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_s_sup | +0.3088 | [+0.2187, +0.4092] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_ratio_sup | +0.0015 | [+0.0011, +0.0020] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stall_count_sup | +0.3973 | [+0.2917, +0.5132] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | longest_stall_s_sup | +0.0845 | [+0.0510, +0.1174] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stalled_sup | +0.0727 | [+0.0562, +0.0899] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | startup_NI | +0.1162 | [+0.1093, +0.1232] | -0.2500 | 0.0001 | PASS |
| **pensieve_puffer** | **all 7** | | | | | **PASS** |
| mpc | qoe_lin_NI | +0.3854 | [+0.3304, +0.4434] | -0.2237 | 0.0001 | PASS |
| mpc | rebuffer_s_sup | +0.2195 | [+0.1660, +0.2752] | +0.0000 | 0.0001 | PASS |
| mpc | rebuffer_ratio_sup | +0.0011 | [+0.0008, +0.0013] | +0.0000 | 0.0001 | PASS |
| mpc | stall_count_sup | +0.2900 | [+0.2412, +0.3418] | +0.0000 | 0.0001 | PASS |
| mpc | longest_stall_s_sup | +0.1235 | [+0.0888, +0.1572] | +0.0000 | 0.0001 | PASS |
| mpc | stalled_sup | +0.1227 | [+0.1042, +0.1413] | +0.0000 | 0.0001 | PASS |
| mpc | startup_NI | +0.9425 | [+0.9027, +0.9845] | -0.2500 | 0.0001 | PASS |
| **mpc** | **all 7** | | | | | **PASS** |
| bola (secondary, not part of the claim) | qoe_lin_NI | +0.7480 | [+0.6943, +0.8021] | -0.2165 | 0.0001 | PASS |
| bola (secondary, not part of the claim) | rebuffer_s_sup | -0.0500 | [-0.0813, -0.0232] | +0.0000 | 0.9999 | FAIL |
| bola (secondary, not part of the claim) | rebuffer_ratio_sup | -0.0003 | [-0.0004, -0.0001] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | stall_count_sup | -0.0360 | [-0.0487, -0.0243] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | longest_stall_s_sup | -0.0452 | [-0.0728, -0.0203] | +0.0000 | 0.9999 | FAIL |
| bola (secondary, not part of the claim) | stalled_sup | -0.0260 | [-0.0354, -0.0173] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | startup_NI | +0.0000 | [+0.0000, +0.0000] | -0.2500 | 0.0001 | PASS |
| **bola** | **all 7** | | | | | **FAIL** |

**Registered claim (ttp_mpc, pensieve_puffer, mpc): PASS**

### dev-confirm, ml_s3

| comparator | test | ML better by | 95% CI | boundary | p | verdict |
|---|---|---|---|---|---|---|
| ttp_mpc | qoe_lin_NI | +0.2397 | [+0.1957, +0.2847] | -0.2265 | 0.0001 | PASS |
| ttp_mpc | rebuffer_s_sup | +0.0487 | [+0.0218, +0.0785] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | rebuffer_ratio_sup | +0.0002 | [+0.0001, +0.0004] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | stall_count_sup | +0.0527 | [+0.0348, +0.0719] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | longest_stall_s_sup | +0.0368 | [+0.0127, +0.0600] | +0.0000 | 0.0014 | PASS |
| ttp_mpc | stalled_sup | +0.0340 | [+0.0212, +0.0474] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | startup_NI | +1.2451 | [+1.1735, +1.3208] | -0.2500 | 0.0001 | PASS |
| **ttp_mpc** | **all 7** | | | | | **PASS** |
| pensieve_puffer | qoe_lin_NI | +0.3414 | [+0.2922, +0.3934] | -0.2245 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_s_sup | +0.3197 | [+0.2308, +0.4150] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_ratio_sup | +0.0016 | [+0.0011, +0.0020] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stall_count_sup | +0.4013 | [+0.2995, +0.5184] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | longest_stall_s_sup | +0.0960 | [+0.0662, +0.1259] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stalled_sup | +0.0740 | [+0.0582, +0.0903] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | startup_NI | +0.1162 | [+0.1094, +0.1231] | -0.2500 | 0.0001 | PASS |
| **pensieve_puffer** | **all 7** | | | | | **PASS** |
| mpc | qoe_lin_NI | +0.3787 | [+0.3229, +0.4385] | -0.2237 | 0.0001 | PASS |
| mpc | rebuffer_s_sup | +0.2304 | [+0.1753, +0.2864] | +0.0000 | 0.0001 | PASS |
| mpc | rebuffer_ratio_sup | +0.0011 | [+0.0009, +0.0014] | +0.0000 | 0.0001 | PASS |
| mpc | stall_count_sup | +0.2940 | [+0.2455, +0.3444] | +0.0000 | 0.0001 | PASS |
| mpc | longest_stall_s_sup | +0.1349 | [+0.1025, +0.1673] | +0.0000 | 0.0001 | PASS |
| mpc | stalled_sup | +0.1240 | [+0.1047, +0.1435] | +0.0000 | 0.0001 | PASS |
| mpc | startup_NI | +0.9425 | [+0.9027, +0.9840] | -0.2500 | 0.0001 | PASS |
| **mpc** | **all 7** | | | | | **PASS** |
| bola (secondary, not part of the claim) | qoe_lin_NI | +0.7413 | [+0.6898, +0.7955] | -0.2165 | 0.0001 | PASS |
| bola (secondary, not part of the claim) | rebuffer_s_sup | -0.0391 | [-0.0668, -0.0152] | +0.0000 | 0.9997 | FAIL |
| bola (secondary, not part of the claim) | rebuffer_ratio_sup | -0.0002 | [-0.0003, -0.0001] | +0.0000 | 0.9997 | FAIL |
| bola (secondary, not part of the claim) | stall_count_sup | -0.0320 | [-0.0425, -0.0222] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | longest_stall_s_sup | -0.0337 | [-0.0562, -0.0136] | +0.0000 | 0.9995 | FAIL |
| bola (secondary, not part of the claim) | stalled_sup | -0.0247 | [-0.0335, -0.0164] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | startup_NI | +0.0000 | [+0.0000, +0.0000] | -0.2500 | 0.0001 | PASS |
| **bola** | **all 7** | | | | | **FAIL** |

**Registered claim (ttp_mpc, pensieve_puffer, mpc): PASS**

### dev-confirm, ml_s4

| comparator | test | ML better by | 95% CI | boundary | p | verdict |
|---|---|---|---|---|---|---|
| ttp_mpc | qoe_lin_NI | +0.2438 | [+0.2013, +0.2881] | -0.2265 | 0.0001 | PASS |
| ttp_mpc | rebuffer_s_sup | +0.0354 | [+0.0057, +0.0660] | +0.0000 | 0.0100 | PASS |
| ttp_mpc | rebuffer_ratio_sup | +0.0002 | [+0.0000, +0.0003] | +0.0000 | 0.0102 | PASS |
| ttp_mpc | stall_count_sup | +0.0487 | [+0.0293, +0.0690] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | longest_stall_s_sup | +0.0257 | [-0.0004, +0.0506] | +0.0000 | 0.0267 | PASS |
| ttp_mpc | stalled_sup | +0.0320 | [+0.0193, +0.0456] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | startup_NI | +1.2451 | [+1.1725, +1.3205] | -0.2500 | 0.0001 | PASS |
| **ttp_mpc** | **all 7** | | | | | **PASS** |
| pensieve_puffer | qoe_lin_NI | +0.3455 | [+0.2940, +0.3981] | -0.2245 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_s_sup | +0.3064 | [+0.2143, +0.4051] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_ratio_sup | +0.0015 | [+0.0011, +0.0020] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stall_count_sup | +0.3973 | [+0.2936, +0.5137] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | longest_stall_s_sup | +0.0849 | [+0.0527, +0.1165] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stalled_sup | +0.0720 | [+0.0553, +0.0892] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | startup_NI | +0.1162 | [+0.1094, +0.1232] | -0.2500 | 0.0001 | PASS |
| **pensieve_puffer** | **all 7** | | | | | **PASS** |
| mpc | qoe_lin_NI | +0.3828 | [+0.3270, +0.4420] | -0.2237 | 0.0001 | PASS |
| mpc | rebuffer_s_sup | +0.2171 | [+0.1625, +0.2732] | +0.0000 | 0.0001 | PASS |
| mpc | rebuffer_ratio_sup | +0.0011 | [+0.0008, +0.0013] | +0.0000 | 0.0001 | PASS |
| mpc | stall_count_sup | +0.2900 | [+0.2424, +0.3398] | +0.0000 | 0.0001 | PASS |
| mpc | longest_stall_s_sup | +0.1239 | [+0.0880, +0.1578] | +0.0000 | 0.0001 | PASS |
| mpc | stalled_sup | +0.1220 | [+0.1032, +0.1415] | +0.0000 | 0.0001 | PASS |
| mpc | startup_NI | +0.9425 | [+0.9021, +0.9831] | -0.2500 | 0.0001 | PASS |
| **mpc** | **all 7** | | | | | **PASS** |
| bola (secondary, not part of the claim) | qoe_lin_NI | +0.7454 | [+0.6937, +0.8000] | -0.2165 | 0.0001 | PASS |
| bola (secondary, not part of the claim) | rebuffer_s_sup | -0.0524 | [-0.0854, -0.0246] | +0.0000 | 0.9999 | FAIL |
| bola (secondary, not part of the claim) | rebuffer_ratio_sup | -0.0003 | [-0.0004, -0.0001] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | stall_count_sup | -0.0360 | [-0.0479, -0.0246] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | longest_stall_s_sup | -0.0448 | [-0.0716, -0.0214] | +0.0000 | 0.9999 | FAIL |
| bola (secondary, not part of the claim) | stalled_sup | -0.0267 | [-0.0362, -0.0180] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | startup_NI | +0.0000 | [+0.0000, +0.0000] | -0.2500 | 0.0001 | PASS |
| **bola** | **all 7** | | | | | **FAIL** |

**Registered claim (ttp_mpc, pensieve_puffer, mpc): PASS**

## sealed test: 3000 windows, 2109 recordings, ML seeds 5

| controller | QoE linear | rebuffer s | rebuffer ratio | stall count | longest stall s | stalled share | startup s |
|---|---|---|---|---|---|---|---|
| ML (5-seed mean) | 12.9558 | 0.1432 | 0.0006 | 0.0744 | 0.0738 | 0.0328 | 0.3764 |
| ml_s0 | 12.9513 | 0.1444 | 0.0006 | 0.0757 | 0.0755 | 0.0343 | 0.3764 |
| ml_s1 | 12.9620 | 0.1434 | 0.0006 | 0.0747 | 0.0738 | 0.0327 | 0.3764 |
| ml_s2 | 12.9620 | 0.1432 | 0.0006 | 0.0767 | 0.0725 | 0.0330 | 0.3764 |
| ml_s3 | 12.9481 | 0.1424 | 0.0006 | 0.0740 | 0.0734 | 0.0323 | 0.3764 |
| ml_s4 | 12.9558 | 0.1426 | 0.0006 | 0.0710 | 0.0739 | 0.0317 | 0.3764 |
| ttp_mpc | 12.7982 | 0.1939 | 0.0009 | 0.1177 | 0.1168 | 0.0630 | 1.4817 |
| pensieve_puffer | 12.6014 | 0.4664 | 0.0022 | 0.4393 | 0.1638 | 0.0803 | 0.4853 |
| mpc | 12.7241 | 0.2855 | 0.0013 | 0.2490 | 0.1615 | 0.1077 | 1.1296 |
| bola | 12.2647 | 0.1192 | 0.0005 | 0.0543 | 0.0555 | 0.0197 | 0.3764 |

### sealed test, 5-seed mean (registered unit)

| comparator | test | ML better by | 95% CI | boundary | p | verdict |
|---|---|---|---|---|---|---|
| ttp_mpc | qoe_lin_NI | +0.1577 | [+0.1325, +0.1831] | -0.2560 | 0.0001 | PASS |
| ttp_mpc | rebuffer_s_sup | +0.0507 | [+0.0271, +0.0765] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | rebuffer_ratio_sup | +0.0002 | [+0.0001, +0.0004] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | stall_count_sup | +0.0433 | [+0.0314, +0.0559] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | longest_stall_s_sup | +0.0430 | [+0.0231, +0.0640] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | stalled_sup | +0.0302 | [+0.0224, +0.0383] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | startup_NI | +1.1053 | [+1.0636, +1.1476] | -0.2500 | 0.0001 | PASS |
| **ttp_mpc** | **all 7** | | | | | **PASS** |
| pensieve_puffer | qoe_lin_NI | +0.3545 | [+0.3095, +0.4011] | -0.2520 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_s_sup | +0.3232 | [+0.2362, +0.4199] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_ratio_sup | +0.0016 | [+0.0011, +0.0020] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stall_count_sup | +0.3649 | [+0.2664, +0.4711] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | longest_stall_s_sup | +0.0900 | [+0.0689, +0.1129] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stalled_sup | +0.0475 | [+0.0377, +0.0579] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | startup_NI | +0.1089 | [+0.1041, +0.1139] | -0.2500 | 0.0001 | PASS |
| **pensieve_puffer** | **all 7** | | | | | **PASS** |
| mpc | qoe_lin_NI | +0.2317 | [+0.2071, +0.2572] | -0.2545 | 0.0001 | PASS |
| mpc | rebuffer_s_sup | +0.1423 | [+0.1118, +0.1737] | +0.0000 | 0.0001 | PASS |
| mpc | rebuffer_ratio_sup | +0.0007 | [+0.0006, +0.0009] | +0.0000 | 0.0001 | PASS |
| mpc | stall_count_sup | +0.1746 | [+0.1473, +0.2028] | +0.0000 | 0.0001 | PASS |
| mpc | longest_stall_s_sup | +0.0876 | [+0.0673, +0.1097] | +0.0000 | 0.0001 | PASS |
| mpc | stalled_sup | +0.0749 | [+0.0633, +0.0865] | +0.0000 | 0.0001 | PASS |
| mpc | startup_NI | +0.7532 | [+0.7296, +0.7775] | -0.2500 | 0.0001 | PASS |
| **mpc** | **all 7** | | | | | **PASS** |
| bola (secondary, not part of the claim) | qoe_lin_NI | +0.6912 | [+0.6534, +0.7306] | -0.2453 | 0.0001 | PASS |
| bola (secondary, not part of the claim) | rebuffer_s_sup | -0.0240 | [-0.0394, -0.0105] | +0.0000 | 0.9999 | FAIL |
| bola (secondary, not part of the claim) | rebuffer_ratio_sup | -0.0001 | [-0.0002, -0.0001] | +0.0000 | 0.9999 | FAIL |
| bola (secondary, not part of the claim) | stall_count_sup | -0.0201 | [-0.0265, -0.0142] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | longest_stall_s_sup | -0.0183 | [-0.0287, -0.0086] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | stalled_sup | -0.0131 | [-0.0180, -0.0086] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | startup_NI | +0.0000 | [-0.0000, +0.0000] | -0.2500 | 0.0001 | PASS |
| **bola** | **all 7** | | | | | **FAIL** |

**Registered claim (ttp_mpc, pensieve_puffer, mpc): PASS**

### sealed test, ml_s0

| comparator | test | ML better by | 95% CI | boundary | p | verdict |
|---|---|---|---|---|---|---|
| ttp_mpc | qoe_lin_NI | +0.1531 | [+0.1272, +0.1790] | -0.2560 | 0.0001 | PASS |
| ttp_mpc | rebuffer_s_sup | +0.0495 | [+0.0257, +0.0749] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | rebuffer_ratio_sup | +0.0002 | [+0.0001, +0.0004] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | stall_count_sup | +0.0420 | [+0.0301, +0.0546] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | longest_stall_s_sup | +0.0413 | [+0.0204, +0.0626] | +0.0000 | 0.0003 | PASS |
| ttp_mpc | stalled_sup | +0.0287 | [+0.0206, +0.0370] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | startup_NI | +1.1053 | [+1.0632, +1.1482] | -0.2500 | 0.0001 | PASS |
| **ttp_mpc** | **all 7** | | | | | **PASS** |
| pensieve_puffer | qoe_lin_NI | +0.3499 | [+0.3068, +0.3957] | -0.2520 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_s_sup | +0.3220 | [+0.2353, +0.4207] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_ratio_sup | +0.0015 | [+0.0011, +0.0020] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stall_count_sup | +0.3637 | [+0.2656, +0.4715] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | longest_stall_s_sup | +0.0883 | [+0.0671, +0.1110] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stalled_sup | +0.0460 | [+0.0361, +0.0566] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | startup_NI | +0.1089 | [+0.1041, +0.1139] | -0.2500 | 0.0001 | PASS |
| **pensieve_puffer** | **all 7** | | | | | **PASS** |
| mpc | qoe_lin_NI | +0.2272 | [+0.2018, +0.2533] | -0.2545 | 0.0001 | PASS |
| mpc | rebuffer_s_sup | +0.1411 | [+0.1097, +0.1740] | +0.0000 | 0.0001 | PASS |
| mpc | rebuffer_ratio_sup | +0.0007 | [+0.0005, +0.0009] | +0.0000 | 0.0001 | PASS |
| mpc | stall_count_sup | +0.1733 | [+0.1454, +0.2020] | +0.0000 | 0.0001 | PASS |
| mpc | longest_stall_s_sup | +0.0859 | [+0.0634, +0.1089] | +0.0000 | 0.0001 | PASS |
| mpc | stalled_sup | +0.0733 | [+0.0621, +0.0854] | +0.0000 | 0.0001 | PASS |
| mpc | startup_NI | +0.7532 | [+0.7303, +0.7775] | -0.2500 | 0.0001 | PASS |
| **mpc** | **all 7** | | | | | **PASS** |
| bola (secondary, not part of the claim) | qoe_lin_NI | +0.6866 | [+0.6485, +0.7253] | -0.2453 | 0.0001 | PASS |
| bola (secondary, not part of the claim) | rebuffer_s_sup | -0.0252 | [-0.0414, -0.0108] | +0.0000 | 0.9998 | FAIL |
| bola (secondary, not part of the claim) | rebuffer_ratio_sup | -0.0001 | [-0.0002, -0.0001] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | stall_count_sup | -0.0213 | [-0.0280, -0.0151] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | longest_stall_s_sup | -0.0200 | [-0.0316, -0.0091] | +0.0000 | 0.9998 | FAIL |
| bola (secondary, not part of the claim) | stalled_sup | -0.0147 | [-0.0198, -0.0098] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | startup_NI | +0.0000 | [+0.0000, +0.0000] | -0.2500 | 0.0001 | PASS |
| **bola** | **all 7** | | | | | **FAIL** |

**Registered claim (ttp_mpc, pensieve_puffer, mpc): PASS**

### sealed test, ml_s1

| comparator | test | ML better by | 95% CI | boundary | p | verdict |
|---|---|---|---|---|---|---|
| ttp_mpc | qoe_lin_NI | +0.1638 | [+0.1383, +0.1901] | -0.2560 | 0.0001 | PASS |
| ttp_mpc | rebuffer_s_sup | +0.0506 | [+0.0265, +0.0757] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | rebuffer_ratio_sup | +0.0002 | [+0.0001, +0.0004] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | stall_count_sup | +0.0430 | [+0.0307, +0.0557] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | longest_stall_s_sup | +0.0430 | [+0.0229, +0.0642] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | stalled_sup | +0.0303 | [+0.0225, +0.0383] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | startup_NI | +1.1053 | [+1.0622, +1.1490] | -0.2500 | 0.0001 | PASS |
| **ttp_mpc** | **all 7** | | | | | **PASS** |
| pensieve_puffer | qoe_lin_NI | +0.3606 | [+0.3165, +0.4069] | -0.2520 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_s_sup | +0.3230 | [+0.2371, +0.4191] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_ratio_sup | +0.0015 | [+0.0011, +0.0020] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stall_count_sup | +0.3647 | [+0.2681, +0.4748] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | longest_stall_s_sup | +0.0900 | [+0.0689, +0.1128] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stalled_sup | +0.0477 | [+0.0376, +0.0579] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | startup_NI | +0.1089 | [+0.1041, +0.1138] | -0.2500 | 0.0001 | PASS |
| **pensieve_puffer** | **all 7** | | | | | **PASS** |
| mpc | qoe_lin_NI | +0.2379 | [+0.2118, +0.2638] | -0.2545 | 0.0001 | PASS |
| mpc | rebuffer_s_sup | +0.1421 | [+0.1115, +0.1751] | +0.0000 | 0.0001 | PASS |
| mpc | rebuffer_ratio_sup | +0.0007 | [+0.0006, +0.0009] | +0.0000 | 0.0001 | PASS |
| mpc | stall_count_sup | +0.1743 | [+0.1471, +0.2037] | +0.0000 | 0.0001 | PASS |
| mpc | longest_stall_s_sup | +0.0876 | [+0.0664, +0.1101] | +0.0000 | 0.0001 | PASS |
| mpc | stalled_sup | +0.0750 | [+0.0636, +0.0868] | +0.0000 | 0.0001 | PASS |
| mpc | startup_NI | +0.7532 | [+0.7299, +0.7775] | -0.2500 | 0.0001 | PASS |
| **mpc** | **all 7** | | | | | **PASS** |
| bola (secondary, not part of the claim) | qoe_lin_NI | +0.6973 | [+0.6593, +0.7360] | -0.2453 | 0.0001 | PASS |
| bola (secondary, not part of the claim) | rebuffer_s_sup | -0.0242 | [-0.0405, -0.0097] | +0.0000 | 0.9997 | FAIL |
| bola (secondary, not part of the claim) | rebuffer_ratio_sup | -0.0001 | [-0.0002, -0.0000] | +0.0000 | 0.9995 | FAIL |
| bola (secondary, not part of the claim) | stall_count_sup | -0.0203 | [-0.0274, -0.0138] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | longest_stall_s_sup | -0.0183 | [-0.0304, -0.0067] | +0.0000 | 0.9996 | FAIL |
| bola (secondary, not part of the claim) | stalled_sup | -0.0130 | [-0.0183, -0.0080] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | startup_NI | +0.0000 | [+0.0000, +0.0000] | -0.2500 | 0.0001 | PASS |
| **bola** | **all 7** | | | | | **FAIL** |

**Registered claim (ttp_mpc, pensieve_puffer, mpc): PASS**

### sealed test, ml_s2

| comparator | test | ML better by | 95% CI | boundary | p | verdict |
|---|---|---|---|---|---|---|
| ttp_mpc | qoe_lin_NI | +0.1638 | [+0.1384, +0.1908] | -0.2560 | 0.0001 | PASS |
| ttp_mpc | rebuffer_s_sup | +0.0507 | [+0.0243, +0.0767] | +0.0000 | 0.0003 | PASS |
| ttp_mpc | rebuffer_ratio_sup | +0.0002 | [+0.0001, +0.0004] | +0.0000 | 0.0002 | PASS |
| ttp_mpc | stall_count_sup | +0.0410 | [+0.0289, +0.0537] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | longest_stall_s_sup | +0.0443 | [+0.0246, +0.0652] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | stalled_sup | +0.0300 | [+0.0221, +0.0384] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | startup_NI | +1.1053 | [+1.0629, +1.1487] | -0.2500 | 0.0001 | PASS |
| **ttp_mpc** | **all 7** | | | | | **PASS** |
| pensieve_puffer | qoe_lin_NI | +0.3606 | [+0.3162, +0.4076] | -0.2520 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_s_sup | +0.3232 | [+0.2363, +0.4188] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_ratio_sup | +0.0016 | [+0.0011, +0.0020] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stall_count_sup | +0.3627 | [+0.2659, +0.4742] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | longest_stall_s_sup | +0.0914 | [+0.0698, +0.1145] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stalled_sup | +0.0473 | [+0.0374, +0.0580] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | startup_NI | +0.1089 | [+0.1041, +0.1138] | -0.2500 | 0.0001 | PASS |
| **pensieve_puffer** | **all 7** | | | | | **PASS** |
| mpc | qoe_lin_NI | +0.2379 | [+0.2121, +0.2633] | -0.2545 | 0.0001 | PASS |
| mpc | rebuffer_s_sup | +0.1422 | [+0.1122, +0.1734] | +0.0000 | 0.0001 | PASS |
| mpc | rebuffer_ratio_sup | +0.0007 | [+0.0006, +0.0009] | +0.0000 | 0.0001 | PASS |
| mpc | stall_count_sup | +0.1723 | [+0.1450, +0.2004] | +0.0000 | 0.0001 | PASS |
| mpc | longest_stall_s_sup | +0.0890 | [+0.0684, +0.1111] | +0.0000 | 0.0001 | PASS |
| mpc | stalled_sup | +0.0747 | [+0.0633, +0.0866] | +0.0000 | 0.0001 | PASS |
| mpc | startup_NI | +0.7532 | [+0.7297, +0.7770] | -0.2500 | 0.0001 | PASS |
| **mpc** | **all 7** | | | | | **PASS** |
| bola (secondary, not part of the claim) | qoe_lin_NI | +0.6973 | [+0.6582, +0.7360] | -0.2453 | 0.0001 | PASS |
| bola (secondary, not part of the claim) | rebuffer_s_sup | -0.0240 | [-0.0405, -0.0097] | +0.0000 | 0.9999 | FAIL |
| bola (secondary, not part of the claim) | rebuffer_ratio_sup | -0.0001 | [-0.0002, -0.0000] | +0.0000 | 0.9998 | FAIL |
| bola (secondary, not part of the claim) | stall_count_sup | -0.0223 | [-0.0301, -0.0152] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | longest_stall_s_sup | -0.0169 | [-0.0277, -0.0067] | +0.0000 | 0.9995 | FAIL |
| bola (secondary, not part of the claim) | stalled_sup | -0.0133 | [-0.0184, -0.0085] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | startup_NI | +0.0000 | [+0.0000, +0.0000] | -0.2500 | 0.0001 | PASS |
| **bola** | **all 7** | | | | | **FAIL** |

**Registered claim (ttp_mpc, pensieve_puffer, mpc): PASS**

### sealed test, ml_s3

| comparator | test | ML better by | 95% CI | boundary | p | verdict |
|---|---|---|---|---|---|---|
| ttp_mpc | qoe_lin_NI | +0.1500 | [+0.1244, +0.1763] | -0.2560 | 0.0001 | PASS |
| ttp_mpc | rebuffer_s_sup | +0.0515 | [+0.0274, +0.0768] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | rebuffer_ratio_sup | +0.0003 | [+0.0001, +0.0004] | +0.0000 | 0.0002 | PASS |
| ttp_mpc | stall_count_sup | +0.0437 | [+0.0314, +0.0565] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | longest_stall_s_sup | +0.0434 | [+0.0239, +0.0635] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | stalled_sup | +0.0307 | [+0.0227, +0.0387] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | startup_NI | +1.1053 | [+1.0628, +1.1486] | -0.2500 | 0.0001 | PASS |
| **ttp_mpc** | **all 7** | | | | | **PASS** |
| pensieve_puffer | qoe_lin_NI | +0.3468 | [+0.3014, +0.3934] | -0.2520 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_s_sup | +0.3240 | [+0.2376, +0.4207] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_ratio_sup | +0.0016 | [+0.0012, +0.0020] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stall_count_sup | +0.3653 | [+0.2669, +0.4759] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | longest_stall_s_sup | +0.0905 | [+0.0694, +0.1131] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stalled_sup | +0.0480 | [+0.0384, +0.0583] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | startup_NI | +0.1089 | [+0.1041, +0.1140] | -0.2500 | 0.0001 | PASS |
| **pensieve_puffer** | **all 7** | | | | | **PASS** |
| mpc | qoe_lin_NI | +0.2240 | [+0.1987, +0.2498] | -0.2545 | 0.0001 | PASS |
| mpc | rebuffer_s_sup | +0.1431 | [+0.1122, +0.1757] | +0.0000 | 0.0001 | PASS |
| mpc | rebuffer_ratio_sup | +0.0007 | [+0.0006, +0.0009] | +0.0000 | 0.0001 | PASS |
| mpc | stall_count_sup | +0.1750 | [+0.1477, +0.2039] | +0.0000 | 0.0001 | PASS |
| mpc | longest_stall_s_sup | +0.0881 | [+0.0663, +0.1111] | +0.0000 | 0.0001 | PASS |
| mpc | stalled_sup | +0.0753 | [+0.0639, +0.0872] | +0.0000 | 0.0001 | PASS |
| mpc | startup_NI | +0.7532 | [+0.7297, +0.7772] | -0.2500 | 0.0001 | PASS |
| **mpc** | **all 7** | | | | | **PASS** |
| bola (secondary, not part of the claim) | qoe_lin_NI | +0.6835 | [+0.6453, +0.7218] | -0.2453 | 0.0001 | PASS |
| bola (secondary, not part of the claim) | rebuffer_s_sup | -0.0232 | [-0.0398, -0.0087] | +0.0000 | 0.9998 | FAIL |
| bola (secondary, not part of the claim) | rebuffer_ratio_sup | -0.0001 | [-0.0002, -0.0000] | +0.0000 | 0.9997 | FAIL |
| bola (secondary, not part of the claim) | stall_count_sup | -0.0197 | [-0.0263, -0.0132] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | longest_stall_s_sup | -0.0178 | [-0.0300, -0.0065] | +0.0000 | 0.9981 | FAIL |
| bola (secondary, not part of the claim) | stalled_sup | -0.0127 | [-0.0176, -0.0079] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | startup_NI | +0.0000 | [+0.0000, +0.0000] | -0.2500 | 0.0001 | PASS |
| **bola** | **all 7** | | | | | **FAIL** |

**Registered claim (ttp_mpc, pensieve_puffer, mpc): PASS**

### sealed test, ml_s4

| comparator | test | ML better by | 95% CI | boundary | p | verdict |
|---|---|---|---|---|---|---|
| ttp_mpc | qoe_lin_NI | +0.1576 | [+0.1321, +0.1842] | -0.2560 | 0.0001 | PASS |
| ttp_mpc | rebuffer_s_sup | +0.0514 | [+0.0268, +0.0776] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | rebuffer_ratio_sup | +0.0003 | [+0.0001, +0.0004] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | stall_count_sup | +0.0467 | [+0.0345, +0.0595] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | longest_stall_s_sup | +0.0429 | [+0.0222, +0.0643] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | stalled_sup | +0.0313 | [+0.0232, +0.0395] | +0.0000 | 0.0001 | PASS |
| ttp_mpc | startup_NI | +1.1053 | [+1.0628, +1.1491] | -0.2500 | 0.0001 | PASS |
| **ttp_mpc** | **all 7** | | | | | **PASS** |
| pensieve_puffer | qoe_lin_NI | +0.3544 | [+0.3109, +0.4018] | -0.2520 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_s_sup | +0.3239 | [+0.2387, +0.4214] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | rebuffer_ratio_sup | +0.0016 | [+0.0012, +0.0020] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stall_count_sup | +0.3683 | [+0.2705, +0.4792] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | longest_stall_s_sup | +0.0899 | [+0.0673, +0.1138] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | stalled_sup | +0.0487 | [+0.0387, +0.0595] | +0.0000 | 0.0001 | PASS |
| pensieve_puffer | startup_NI | +0.1089 | [+0.1040, +0.1139] | -0.2500 | 0.0001 | PASS |
| **pensieve_puffer** | **all 7** | | | | | **PASS** |
| mpc | qoe_lin_NI | +0.2316 | [+0.2062, +0.2581] | -0.2545 | 0.0001 | PASS |
| mpc | rebuffer_s_sup | +0.1429 | [+0.1133, +0.1757] | +0.0000 | 0.0001 | PASS |
| mpc | rebuffer_ratio_sup | +0.0007 | [+0.0006, +0.0009] | +0.0000 | 0.0001 | PASS |
| mpc | stall_count_sup | +0.1780 | [+0.1515, +0.2066] | +0.0000 | 0.0001 | PASS |
| mpc | longest_stall_s_sup | +0.0876 | [+0.0667, +0.1107] | +0.0000 | 0.0001 | PASS |
| mpc | stalled_sup | +0.0760 | [+0.0645, +0.0876] | +0.0000 | 0.0001 | PASS |
| mpc | startup_NI | +0.7532 | [+0.7295, +0.7772] | -0.2500 | 0.0001 | PASS |
| **mpc** | **all 7** | | | | | **PASS** |
| bola (secondary, not part of the claim) | qoe_lin_NI | +0.6911 | [+0.6530, +0.7293] | -0.2453 | 0.0001 | PASS |
| bola (secondary, not part of the claim) | rebuffer_s_sup | -0.0233 | [-0.0386, -0.0100] | +0.0000 | 0.9996 | FAIL |
| bola (secondary, not part of the claim) | rebuffer_ratio_sup | -0.0001 | [-0.0002, -0.0001] | +0.0000 | 0.9999 | FAIL |
| bola (secondary, not part of the claim) | stall_count_sup | -0.0167 | [-0.0227, -0.0110] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | longest_stall_s_sup | -0.0183 | [-0.0291, -0.0087] | +0.0000 | 0.9999 | FAIL |
| bola (secondary, not part of the claim) | stalled_sup | -0.0120 | [-0.0170, -0.0072] | +0.0000 | 1.0000 | FAIL |
| bola (secondary, not part of the claim) | startup_NI | +0.0000 | [+0.0000, +0.0000] | -0.2500 | 0.0001 | PASS |
| **bola** | **all 7** | | | | | **FAIL** |

**Registered claim (ttp_mpc, pensieve_puffer, mpc): PASS**

