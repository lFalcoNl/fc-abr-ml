# Round 4 lever check: hard windows (n 150), seed 0

| arm | VMAF | VMAF - k3 [CI] | VMAF - fugu [CI] | rebuf - robustmpc [CI] | startup s | stalls/session | switches |
|---|---|---|---|---|---|---|---|
| k3 | 85.41 | +0.000 [0, 0] | -1.419 [-1.92, -0.992] | -2.23e-05 [-0.000808, 0.000682] | 4.04 | 1.89 | 18.3 |
| m1 | 86.56 | +1.155 [0.741, 1.6] | -0.264 [-0.647, 0.0273] | +0.000316 [-0.000561, 0.00114] | 4.38 | 2.01 | 14.3 |
| m2 | 86.62 | +1.208 [0.779, 1.67] | -0.210 [-0.607, 0.0885] | +0.000306 [-0.000541, 0.00115] | 4.55 | 2.00 | 14.0 |
| m3 | 86.62 | +1.207 [0.785, 1.69] | -0.212 [-0.594, 0.084] | +0.000314 [-0.000528, 0.00114] | 4.56 | 2.01 | 14.0 |
| m7 | 86.54 | +1.128 [0.692, 1.6] | -0.291 [-0.68, 0.00813] | +0.000442 [-0.000464, 0.0014] | 3.89 | 2.01 | 14.0 |

## Gate view (hard, seed 0; lower is better; flag = CI wholly above 0, or point estimate worse than k3 for the same comparator)

| arm | comparator | rebuffer diff [CI] | flag | startup diff [CI] | flag |
|---|---|---|---|---|---|
| k3 | dashjs_throughput | -9.317e-05 [-0.000862, 0.000621] | tie | 0.2727 [0.103, 0.453] | LOSS |
| k3 | dashjs_bola | 0.0002543 [-5.75e-05, 0.000664] | tie | 0.4525 [0.291, 0.623] | LOSS |
| k3 | released_robustmpc | -2.229e-05 [-0.000827, 0.000647] | tie | 2.138 [1.95, 2.32] | LOSS |
| k3 | released_fugu | -0.01001 [-0.0163, -0.0053] | WIN | -0.6736 [-0.889, -0.47] | WIN |
| k3 | released_bba | -0.0103 [-0.015, -0.00621] | WIN | 1.564 [1.05, 2.02] | LOSS |
| k3 | released_mpc | -0.006299 [-0.00838, -0.00434] | WIN | 1.898 [1.73, 2.07] | LOSS |
| m1 | dashjs_throughput | 0.0002451 [-0.000595, 0.0011] | tie (worse than k3) | 0.6145 [0.434, 0.797] | LOSS (worse than k3) |
| m1 | dashjs_bola | 0.0005926 [0.00011, 0.00126] | LOSS (worse than k3) | 0.7943 [0.612, 0.979] | LOSS (worse than k3) |
| m1 | released_robustmpc | 0.000316 [-0.000556, 0.00117] | tie (worse than k3) | 2.48 [2.33, 2.64] | LOSS (worse than k3) |
| m1 | released_fugu | -0.009667 [-0.0159, -0.00492] | WIN (worse than k3) | -0.3318 [-0.498, -0.171] | WIN (worse than k3) |
| m1 | released_bba | -0.00996 [-0.0145, -0.00606] | WIN (worse than k3) | 1.905 [1.43, 2.33] | LOSS (worse than k3) |
| m1 | released_mpc | -0.00596 [-0.00788, -0.0041] | WIN (worse than k3) | 2.24 [2.09, 2.39] | LOSS (worse than k3) |
| m2 | dashjs_throughput | 0.0002348 [-0.000612, 0.00113] | tie (worse than k3) | 0.7801 [0.566, 1] | LOSS (worse than k3) |
| m2 | dashjs_bola | 0.0005823 [0.0001, 0.00122] | LOSS (worse than k3) | 0.9599 [0.748, 1.18] | LOSS (worse than k3) |
| m2 | released_robustmpc | 0.0003057 [-0.000551, 0.00112] | tie (worse than k3) | 2.646 [2.47, 2.83] | LOSS (worse than k3) |
| m2 | released_fugu | -0.009677 [-0.0161, -0.00495] | WIN (worse than k3) | -0.1661 [-0.337, -0.00277] | WIN (worse than k3) |
| m2 | released_bba | -0.00997 [-0.0144, -0.00581] | WIN (worse than k3) | 2.071 [1.58, 2.49] | LOSS (worse than k3) |
| m2 | released_mpc | -0.005971 [-0.00795, -0.00408] | WIN (worse than k3) | 2.406 [2.24, 2.59] | LOSS (worse than k3) |
| m3 | dashjs_throughput | 0.0002435 [-0.000623, 0.00115] | tie (worse than k3) | 0.7955 [0.574, 1.03] | LOSS (worse than k3) |
| m3 | dashjs_bola | 0.0005909 [0.000104, 0.00122] | LOSS (worse than k3) | 0.9753 [0.755, 1.19] | LOSS (worse than k3) |
| m3 | released_robustmpc | 0.0003144 [-0.000552, 0.00115] | tie (worse than k3) | 2.661 [2.49, 2.84] | LOSS (worse than k3) |
| m3 | released_fugu | -0.009669 [-0.0161, -0.00501] | WIN (worse than k3) | -0.1508 [-0.313, 0.0129] | tie (worse than k3) |
| m3 | released_bba | -0.009961 [-0.0145, -0.00599] | WIN (worse than k3) | 2.087 [1.6, 2.5] | LOSS (worse than k3) |
| m3 | released_mpc | -0.005962 [-0.00803, -0.00406] | WIN (worse than k3) | 2.421 [2.26, 2.59] | LOSS (worse than k3) |
| m7 | dashjs_throughput | 0.0003714 [-0.00057, 0.00135] | tie (worse than k3) | 0.1176 [-0.0552, 0.291] | tie |
| m7 | dashjs_bola | 0.0007189 [0.000144, 0.00141] | LOSS (worse than k3) | 0.2974 [0.138, 0.467] | LOSS |
| m7 | released_robustmpc | 0.0004423 [-0.000504, 0.00137] | tie (worse than k3) | 1.983 [1.86, 2.1] | LOSS |
| m7 | released_fugu | -0.009541 [-0.0157, -0.00493] | WIN (worse than k3) | -0.8287 [-0.984, -0.688] | WIN |
| m7 | released_bba | -0.009833 [-0.0144, -0.00576] | WIN (worse than k3) | 1.409 [0.927, 1.81] | LOSS |
| m7 | released_mpc | -0.005834 [-0.00787, -0.00408] | WIN (worse than k3) | 1.743 [1.63, 1.86] | LOSS |
