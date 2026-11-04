# Startup diagnosis (seed 0; first 3 segments = the 6-s fill)

## hard (n 150)

| arm | startup s | rung seg1 / seg2 / seg3 (mean) | dl s seg1 / seg2 / seg3 | kbit fetched in fill | effective kb/s in fill | hard-window VMAF | rebuffer ratio | stalls |
|---|---|---|---|---|---|---|---|---|
| n1 | 3.24 | 0.00 / 2.37 / 3.83 | 0.44 / 1.10 / 1.69 | 7100 | 2195 | 85.23 | 0.00923 | 1.88 |
| h0 | 1.38 | 0.00 / 0.00 / 0.00 | 0.44 / 0.48 / 0.45 | 838 | 606 | 84.19 | 0.00936 | 1.88 |
| released_bba | 2.48 | 0.00 / 0.00 / 2.00 | 0.44 / 0.48 / 1.55 | 2021 | 816 | 85.10 | 0.01950 | 3.33 |
| released_robustmpc | 1.90 | 0.00 / 1.46 / 1.07 | 0.44 / 0.80 / 0.66 | 2405 | 1264 | 82.19 | 0.00922 | 1.90 |
| released_mpc | 2.14 | 0.00 / 1.46 / 2.05 | 0.44 / 0.80 / 0.90 | 3283 | 1532 | 86.05 | 0.01550 | 3.24 |

Startup diff, ML minus comparator [95% CI] (s):

| ML arm | released_bba | released_robustmpc | released_mpc | n1 |
|---|---|---|---|---|
| n1 | +0.76 [0.29, 1.16] | +1.33 [1.22, 1.44] | +1.09 [0.99, 1.19] | - |
| h0 | -1.09 [-1.48, -0.79] | -0.52 [-0.60, -0.44] | -0.76 [-0.85, -0.67] | -1.85 [-1.99, -1.71] |

## all (n 150)

| arm | startup s | rung seg1 / seg2 / seg3 (mean) | dl s seg1 / seg2 / seg3 | kbit fetched in fill | effective kb/s in fill | hard-window VMAF | rebuffer ratio | stalls |
|---|---|---|---|---|---|---|---|---|
| n1 | 0.90 | 0.00 / 5.45 / 6.81 | 0.10 / 0.32 / 0.47 | 19430 | 21692 | 96.46 | 0.00000 | 0.00 |
| h0 | 0.29 | 0.00 / 0.00 / 0.00 | 0.10 / 0.10 / 0.09 | 838 | 2844 | 94.98 | 0.00000 | 0.00 |
| released_bba | 0.37 | 0.00 / 0.00 / 2.00 | 0.10 / 0.10 / 0.17 | 2021 | 5446 | 95.27 | 0.00008 | 0.01 |
| released_robustmpc | 0.53 | 0.00 / 4.45 / 3.86 | 0.10 / 0.24 / 0.19 | 10988 | 20611 | 95.39 | 0.00002 | 0.01 |
| released_mpc | 0.66 | 0.00 / 4.45 / 5.99 | 0.10 / 0.24 / 0.32 | 15453 | 23250 | 96.38 | 0.00060 | 0.13 |

Startup diff, ML minus comparator [95% CI] (s):

| ML arm | released_bba | released_robustmpc | released_mpc | n1 |
|---|---|---|---|---|
| n1 | +0.52 [0.44, 0.62] | +0.36 [0.29, 0.44] | +0.23 [0.17, 0.30] | - |
| h0 | -0.08 [-0.12, -0.05] | -0.24 [-0.28, -0.20] | -0.37 [-0.42, -0.32] | -0.60 [-0.70, -0.51] |

Gap n1 - bba by first-10-s median capacity: capacity < 1500 kb/s (37 windows) -2.06 s; >= 1500 (113) +1.68 s.
Windows where n1 picks rung >= 1 for seg 2 or 3: 0.91; bba 1.00; robustmpc 0.79.
