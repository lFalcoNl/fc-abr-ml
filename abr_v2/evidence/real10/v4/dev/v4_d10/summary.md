# v4 development run v4_d10

Sessions: 879 (easy 37, medium 507, hard 335), 24 scenarios. Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean session QoE (bold = best)

| controller | easy | medium | hard | pooled |
|---|---|---|---|---|
| dashjs_throughput | 10.924 | 3.089 | -0.539 | 2.036 |
| bola | 10.020 | 3.807 | 0.637 | 2.860 |
| dashjs_dynamic | 9.539 | 2.490 | -0.738 | 1.557 |
| bba0 | 11.503 | -4.783 | -8.451 | -5.496 |
| hlsjs | 9.815 | 0.822 | -2.804 | -0.182 |
| festive | 0.238 | -0.570 | -1.759 | -0.989 |
| robustmpc | 10.519 | 3.930 | 0.457 | 2.884 |
| pensieve_v12 | 10.466 | 2.989 | -0.305 | 2.048 |
| pensieve_ctrl13 | 10.612 | 2.980 | -0.419 | 2.006 |
| t15 | 12.132 | 4.785 | 1.043 | 3.668 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| t1 | 12.228 | 4.872 | **1.161** | 3.767 |
| t2 | 11.732 | 4.628 | 0.835 | 3.481 |
| t15_s0 | 12.123 | 4.838 | 1.033 | 3.695 |
| t15_fas | 12.067 | 4.747 | 1.072 | 3.655 |
| t15_s0_fas | 12.061 | 4.796 | 1.077 | 3.684 |
| t15_ff1 | 11.862 | 4.650 | 1.039 | 3.578 |
| t15_sf15 | 12.129 | 4.782 | 1.023 | 3.659 |
| t2_fas | 11.684 | 4.504 | 0.854 | 3.415 |

## Mean QoE per scenario

| controller | belgium_4g:car (easy, n=6) | belgium_4g:bus (easy, n=5) | belgium_4g:tram (medium, n=6) | ireland_5g:static (medium, n=41) | norway_3g:bus (medium, n=11) | norway_3g:train (hard, n=19) | ireland_5g:driving (hard, n=37) | norway_3g:ferry (hard, n=21) | norway_3g:metro (hard, n=14) | norway_3g:car (hard, n=3) | belgium_4g:bicycle (medium, n=4) | belgium_4g:foot (medium, n=9) | belgium_4g:train (medium, n=6) | norway_3g:tram (medium, n=107) | ireland_4g:static_B (easy, n=8) | ireland_4g:pedestrian_B (easy, n=18) | ireland_4g:bus_B (medium, n=12) | ireland_4g:car_B (medium, n=75) | ireland_4g:car_A (medium, n=236) | ireland_4g:bus_A (hard, n=17) | ireland_4g:static_A (hard, n=50) | ireland_4g:train_B (hard, n=18) | ireland_4g:pedestrian_A (hard, n=114) | ireland_4g:train_A (hard, n=42) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 13.386 | 13.728 | 10.777 | 11.180 | -1.529 | -3.001 | 5.134 | -4.054 | -7.366 | -1.441 | 10.464 | 11.909 | 7.293 | -2.127 | 14.307 | 7.821 | 5.870 | 7.943 | 1.816 | 0.762 | 0.612 | -1.314 | 1.643 | -7.810 |
| bola | 12.156 | 12.722 | 9.547 | 9.722 | 0.071 | -1.670 | 4.630 | -2.418 | -5.991 | 0.588 | 10.224 | 11.171 | 5.642 | -1.015 | 13.407 | 7.052 | 5.475 | 7.254 | 3.378 | 2.701 | 1.853 | 0.091 | 2.551 | -5.340 |
| dashjs_dynamic | 12.150 | 12.892 | 9.301 | 9.363 | -1.536 | -2.873 | 4.175 | -4.054 | -7.367 | -1.441 | 9.649 | 10.883 | 4.493 | -2.127 | 12.922 | 6.234 | 4.535 | 6.571 | 1.511 | 0.909 | 0.546 | -0.866 | 1.242 | -7.697 |
| bba0 | 13.240 | 13.966 | 10.857 | 10.774 | -11.291 | -25.385 | 5.205 | -21.737 | -34.421 | -10.438 | 11.309 | 12.498 | 7.680 | -33.252 | 13.843 | 9.200 | 5.264 | 7.433 | -0.315 | -1.719 | -4.324 | -5.840 | -4.461 | -16.964 |
| hlsjs | 12.701 | 13.084 | 7.254 | 9.827 | -2.308 | -4.075 | 0.954 | -5.837 | -7.731 | -0.277 | 8.370 | 9.971 | 5.555 | -2.896 | 12.755 | 6.638 | -0.501 | 4.444 | -0.756 | 0.590 | -0.081 | -2.472 | -1.076 | -12.009 |
| festive | 0.112 | 0.184 | 0.232 | -0.746 | 0.045 | -2.279 | 0.845 | -2.512 | -6.392 | 0.525 | 0.319 | 0.220 | 0.097 | -1.278 | 0.148 | 0.335 | 0.686 | 0.079 | -0.599 | 0.593 | 0.661 | -1.177 | -1.073 | -8.002 |
| robustmpc | 12.940 | 12.847 | 9.622 | 10.525 | -0.346 | -1.716 | 4.552 | -2.654 | -6.470 | 0.579 | 10.140 | 11.391 | 5.906 | -1.181 | 13.745 | 7.632 | 6.030 | 7.594 | 3.445 | 1.888 | 1.573 | 0.596 | 2.646 | -6.221 |
| pensieve_v12 | 14.041 | 13.962 | 10.710 | 10.907 | 0.213 | -1.244 | 3.654 | -2.003 | -5.879 | 0.187 | 10.976 | 11.490 | 8.723 | -0.961 | 14.250 | 6.621 | 5.526 | 7.019 | 1.322 | 0.505 | 0.977 | -1.729 | 2.030 | -8.279 |
| pensieve_ctrl13 | 14.100 | 13.941 | 9.908 | 10.042 | 0.274 | -1.455 | 3.708 | -2.232 | -5.967 | 0.324 | 11.464 | 10.943 | 8.808 | -0.926 | 14.268 | 6.900 | 4.470 | 7.046 | 1.510 | 0.474 | 1.266 | -0.498 | 1.687 | -8.931 |
| t15 | 14.488 | 14.210 | 11.561 | 12.161 | 0.711 | -1.505 | 6.219 | -1.983 | -5.850 | 0.661 | 11.287 | 12.582 | 8.149 | -0.916 | 14.797 | 9.585 | 7.080 | 9.229 | 4.084 | 2.551 | 1.792 | 0.206 | 3.200 | -5.522 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| t1 | 14.522 | 14.239 | 11.691 | 12.162 | 0.775 | -1.492 | 6.513 | -1.940 | -5.850 | 0.661 | 11.409 | 12.738 | 8.077 | -0.912 | 14.807 | 9.757 | 7.246 | 9.374 | 4.201 | 2.870 | 2.045 | -0.150 | 3.343 | -5.536 |
| t2 | 14.355 | 14.158 | 11.254 | 12.154 | 0.710 | -1.521 | 5.892 | -2.008 | -5.850 | 0.661 | 11.057 | 12.448 | 7.583 | -0.918 | 14.685 | 8.872 | 6.647 | 8.894 | 3.909 | 2.084 | 1.527 | -0.233 | 3.017 | -5.689 |
| t15_s0 | 14.488 | 14.210 | 11.539 | 12.124 | 0.711 | -1.508 | 6.161 | -1.983 | -5.850 | 0.661 | 11.287 | 12.582 | 8.149 | -0.916 | 14.797 | 9.567 | 6.982 | 9.226 | 4.211 | 2.475 | 1.792 | 0.169 | 3.186 | -5.466 |
| t15_fas | 14.488 | 14.210 | 11.622 | 12.147 | 0.711 | -1.436 | 6.096 | -2.005 | -5.857 | 0.661 | 11.402 | 12.817 | 8.098 | -0.918 | 14.797 | 9.452 | 7.071 | 9.086 | 4.041 | 2.653 | 1.784 | 0.474 | 3.251 | -5.486 |
| t15_s0_fas | 14.488 | 14.210 | 11.554 | 12.126 | 0.711 | -1.441 | 5.948 | -2.007 | -5.860 | 0.661 | 11.595 | 12.802 | 8.075 | -0.920 | 14.797 | 9.439 | 6.970 | 8.948 | 4.199 | 2.529 | 1.784 | 0.391 | 3.354 | -5.510 |
| t15_ff1 | 14.332 | 14.194 | 11.310 | 11.895 | 0.711 | -1.505 | 6.038 | -1.983 | -5.850 | 0.661 | 11.160 | 12.735 | 7.778 | -0.916 | 14.782 | 9.093 | 6.774 | 8.919 | 3.967 | 2.626 | 1.790 | 0.352 | 3.117 | -5.261 |
| t15_sf15 | 14.488 | 14.210 | 11.561 | 12.161 | 0.442 | -1.582 | 6.197 | -1.991 | -5.861 | 0.404 | 11.287 | 12.582 | 8.149 | -0.911 | 14.797 | 9.579 | 7.066 | 9.233 | 4.088 | 2.523 | 1.736 | 0.237 | 3.194 | -5.519 |
| t2_fas | 14.355 | 14.158 | 11.228 | 11.997 | 0.710 | -1.456 | 5.752 | -2.030 | -5.857 | 0.661 | 10.984 | 12.456 | 7.476 | -0.920 | 14.685 | 8.774 | 6.649 | 8.531 | 3.789 | 2.127 | 1.519 | 0.195 | 3.015 | -5.616 |

t15: above the best competitor in 17/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:train_A)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
t1: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B, ireland_4g:train_A)
t2: above the best competitor in 14/24 scenarios (not in: norway_3g:train, norway_3g:ferry, belgium_4g:bicycle, belgium_4g:foot, belgium_4g:train, ireland_4g:pedestrian_B, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:train_A)
t15_s0: above the best competitor in 17/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:train_A)
t15_fas: above the best competitor in 16/24 scenarios (not in: norway_3g:train, norway_3g:ferry, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:train_A)
t15_s0_fas: above the best competitor in 17/24 scenarios (not in: norway_3g:train, norway_3g:ferry, belgium_4g:train, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:train_A)
t15_ff1: above the best competitor in 17/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:pedestrian_B, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B)
t15_sf15: above the best competitor in 16/24 scenarios (not in: norway_3g:train, norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:train_A)
t2_fas: above the best competitor in 14/24 scenarios (not in: norway_3g:train, norway_3g:ferry, belgium_4g:bicycle, belgium_4g:foot, belgium_4g:train, ireland_4g:pedestrian_B, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:train_A)

## t15 minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.632 | [+1.490, +1.783] | 749/879 | 5.4e-85 | 1.9e-109 | BETTER |
| pooled | bola | +0.808 | [+0.638, +0.960] | 576/879 | 1.4e-21 | 1.2e-37 | BETTER |
| pooled | dashjs_dynamic | +2.112 | [+1.943, +2.280] | 797/879 | 4.4e-99 | 2.6e-124 | BETTER |
| pooled | bba0 | +9.164 | [+8.264, +10.087] | 708/879 | 9.6e-71 | 4.1e-93 | BETTER |
| pooled | hlsjs | +3.850 | [+3.327, +4.401] | 707/879 | 6.7e-40 | 1.5e-91 | BETTER |
| pooled | festive | +4.657 | [+4.260, +5.041] | 736/879 | 4.2e-94 | 3.1e-102 | BETTER |
| pooled | robustmpc | +0.785 | [+0.626, +0.924] | 692/879 | 2.1e-23 | 9.3e-70 | BETTER |
| pooled | pensieve_v12 | +1.620 | [+1.358, +1.905] | 714/879 | 4e-28 | 3.8e-69 | BETTER |
| pooled | pensieve_ctrl13 | +1.662 | [+1.390, +1.952] | 712/879 | 1.1e-28 | 3.1e-67 | BETTER |
| easy | dashjs_throughput | +1.208 | [+0.862, +1.566] | 31/37 | 1.2e-07 | 7.8e-08 | BETTER |
| easy | bola | +2.112 | [+1.610, +2.644] | 36/37 | 2.4e-09 | 1.8e-07 | BETTER |
| easy | dashjs_dynamic | +2.593 | [+2.051, +3.156] | 36/37 | 9.1e-11 | 5.8e-11 | BETTER |
| easy | bba0 | +0.629 | [+0.194, +1.074] | 29/37 | 0.0087 | 0.0056 | BETTER |
| easy | hlsjs | +2.317 | [+1.445, +3.260] | 27/37 | 2.6e-05 | 0.00014 | BETTER |
| easy | festive | +11.894 | [+10.785, +12.925] | 37/37 | 1.5e-21 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.613 | [+1.228, +1.998] | 34/37 | 1.4e-09 | 8e-10 | BETTER |
| easy | pensieve_v12 | +1.666 | [+0.887, +2.603] | 34/37 | 0.00082 | 4.9e-06 | BETTER |
| easy | pensieve_ctrl13 | +1.520 | [+0.768, +2.403] | 32/37 | 0.0011 | 5.4e-05 | BETTER |
| medium | dashjs_throughput | +1.696 | [+1.511, +1.897] | 437/507 | 7.5e-51 | 6.4e-65 | BETTER |
| medium | bola | +0.978 | [+0.732, +1.182] | 350/507 | 2.1e-16 | 2.8e-30 | BETTER |
| medium | dashjs_dynamic | +2.295 | [+2.037, +2.534] | 470/507 | 1.5e-56 | 1.2e-74 | BETTER |
| medium | bba0 | +9.568 | [+8.384, +10.819] | 410/507 | 2.5e-43 | 4.3e-55 | BETTER |
| medium | hlsjs | +3.963 | [+3.317, +4.647] | 402/507 | 2.4e-27 | 4.1e-53 | BETTER |
| medium | festive | +5.355 | [+4.822, +5.877] | 437/507 | 5e-66 | 3.7e-65 | BETTER |
| medium | robustmpc | +0.855 | [+0.616, +1.054] | 407/507 | 7.3e-14 | 2.8e-43 | BETTER |
| medium | pensieve_v12 | +1.796 | [+1.405, +2.217] | 404/507 | 1e-16 | 2.8e-40 | BETTER |
| medium | pensieve_ctrl13 | +1.805 | [+1.415, +2.222] | 401/507 | 4.5e-17 | 1.9e-36 | BETTER |
| hard | dashjs_throughput | +1.582 | [+1.350, +1.825] | 281/335 | 1.3e-31 | 7.5e-42 | BETTER |
| hard | bola | +0.406 | [+0.164, +0.627] | 190/335 | 0.0008 | 4.5e-05 | BETTER |
| hard | dashjs_dynamic | +1.781 | [+1.554, +2.011] | 291/335 | 2.5e-39 | 2.2e-45 | BETTER |
| hard | bba0 | +9.494 | [+8.027, +11.003] | 269/335 | 4.6e-29 | 1.1e-38 | BETTER |
| hard | hlsjs | +3.847 | [+2.943, +4.915] | 278/335 | 1.9e-13 | 3.5e-37 | BETTER |
| hard | festive | +2.802 | [+2.274, +3.328] | 262/335 | 2.8e-21 | 4.1e-31 | BETTER |
| hard | robustmpc | +0.586 | [+0.377, +0.779] | 251/335 | 5.6e-08 | 1.4e-22 | BETTER |
| hard | pensieve_v12 | +1.348 | [+0.984, +1.736] | 276/335 | 1e-11 | 3.7e-26 | BETTER |
| hard | pensieve_ctrl13 | +1.462 | [+1.062, +1.873] | 279/335 | 8.3e-12 | 3e-29 | BETTER |

Significantly better than every competitor: pooled: YES, easy: YES, medium: YES, hard: YES

## Session QoE distribution (pooled): the worst sessions matter

| controller | mean | median | p10 | CVaR10 (mean of worst 10%) |
|---|---|---|---|---|
| dashjs_throughput | 2.036 | 0.871 | -4.568 | -15.004 |
| bola | 2.860 | 2.437 | -1.864 | -10.959 |
| dashjs_dynamic | 1.557 | 0.942 | -4.388 | -14.306 |
| bba0 | -5.496 | 1.078 | -33.452 | -48.067 |
| hlsjs | -0.182 | 0.139 | -11.335 | -24.389 |
| festive | -0.989 | 0.152 | -3.074 | -12.244 |
| robustmpc | 2.884 | 1.599 | -2.074 | -10.379 |
| pensieve_v12 | 2.048 | 0.509 | -4.393 | -15.557 |
| pensieve_ctrl13 | 2.006 | 0.672 | -5.058 | -16.088 |
| t15 | 3.668 | 2.131 | -1.802 | -11.116 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| t1 | 3.767 | 2.424 | -1.741 | -11.559 |
| t2 | 3.481 | 1.390 | -1.804 | -10.277 |
| t15_s0 | 3.695 | 2.124 | -1.804 | -10.786 |
| t15_fas | 3.655 | 2.130 | -1.802 | -10.980 |
| t15_s0_fas | 3.684 | 2.115 | -1.834 | -10.297 |
| t15_ff1 | 3.578 | 2.149 | -1.762 | -11.028 |
| t15_sf15 | 3.659 | 2.115 | -1.791 | -11.011 |
| t2_fas | 3.415 | 1.381 | -1.805 | -10.123 |

t15 CVaR10 minus each competitor's: dashjs_throughput +3.887, bola -0.158, dashjs_dynamic +3.190, bba0 +36.951, hlsjs +13.273, festive +1.128, robustmpc -0.737, pensieve_v12 +4.441, pensieve_ctrl13 +4.972

## Every benchmark metric, pooled (mean per session; last columns: t15 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | t15 | E | t1 | t2 | t15_s0 | t15_fas | t15_s0_fas | t15_ff1 | t15_sf15 | t2_fas | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.668 | 3.785 | 3.767 | 3.481 | 3.695 | 3.655 | 3.684 | 3.578 | 3.659 | 3.415 | +0.785 | 6.2e-70 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 5.104 | 5.497 | 5.266 | 4.817 | 5.097 | 5.043 | 5.015 | 4.936 | 5.076 | 4.699 | +0.815 | 3.2e-73 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -0.503 | -1.189 | -0.588 | -0.401 | -0.380 | -0.379 | -0.183 | -0.371 | -0.460 | -0.316 | +0.696 | 8.4e-46 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.022 | 2.073 | 2.064 | 1.939 | 2.021 | 2.014 | 2.012 | 2.020 | 2.000 | 1.921 | +0.073 | 2.6e-25 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.162 | 8.862 | 8.579 | 7.499 | 8.148 | 8.115 | 8.088 | 8.125 | 8.107 | 7.370 | +0.399 | 6.1e-31 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.815 | 2.916 | 2.887 | 2.690 | 2.809 | 2.812 | 2.803 | 2.825 | 2.804 | 2.672 | +0.041 | 8.6e-08 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.131 | 6.741 | 6.391 | 5.745 | 6.117 | 6.037 | 6.001 | 5.916 | 6.090 | 5.581 | +0.964 | 8.4e-89 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.550 | 0.641 | 0.592 | 0.501 | 0.548 | 0.538 | 0.535 | 0.534 | 0.535 | 0.484 | +0.073 | 3.7e-82 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 50.4% | 58.6% | 55.7% | 43.9% | 50.2% | 50.1% | 49.8% | 50.3% | 49.9% | 43.0% | +0.001 | 0.65 | tie |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 4.342 | 5.499 | 4.606 | 3.925 | 4.202 | 4.143 | 3.904 | 4.020 | 4.266 | 3.707 | +0.805 | 8.5e-06 | worse |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.689 | 0.999 | 0.750 | 0.660 | 0.685 | 0.654 | 0.647 | 0.628 | 0.678 | 0.625 | +0.090 | 0.00037 | worse |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 34.1% | 46.8% | 37.1% | 32.3% | 34.1% | 34.1% | 34.1% | 30.5% | 33.1% | 32.3% | +0.053 | 0.00063 | worse |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.016 | 0.021 | 0.017 | 0.014 | 0.016 | 0.015 | 0.014 | 0.015 | 0.016 | 0.014 | +0.003 | 8.5e-06 | worse |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 2.1e-107 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 9.034 | 10.453 | 10.346 | 8.010 | 9.142 | 8.860 | 9.094 | 8.919 | 8.797 | 7.757 | +1.860 | 3e-32 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.500 | 0.615 | 0.575 | 0.437 | 0.505 | 0.484 | 0.497 | 0.481 | 0.492 | 0.411 | +0.138 | 8.9e-52 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.131 | 6.741 | 6.391 | 5.745 | 6.117 | 6.037 | 6.001 | 5.916 | 6.090 | 5.581 | +0.964 | 8.4e-89 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.963 | 2.341 | 2.049 | 1.827 | 1.917 | 1.898 | 1.820 | 1.858 | 1.938 | 1.756 | +0.041 | 3.6e-17 | worse |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.500 | 0.615 | 0.575 | 0.437 | 0.505 | 0.484 | 0.497 | 0.481 | 0.492 | 0.411 | +0.138 | 8.9e-52 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.074 | 3.251 | 3.174 | 2.917 | 3.066 | 3.062 | 3.050 | 3.071 | 3.058 | 2.887 | +0.071 | 3.4e-13 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.316 | 4.197 | 4.290 | 4.330 | 4.318 | 4.328 | 4.330 | 4.345 | 4.320 | 4.342 | -0.035 | 8.5e-06 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.211 | 0.305 | 0.229 | 0.202 | 0.209 | 0.200 | 0.198 | 0.192 | 0.207 | 0.191 | +0.027 | 0.00021 | worse |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.817 | 4.324 | 3.932 | 3.505 | 3.742 | 3.673 | 3.524 | 3.564 | 3.757 | 3.332 | +0.087 | 9.8e-26 | worse |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.169 | 3.533 | 3.270 | 2.804 | 3.152 | 3.118 | 3.087 | 2.996 | 3.154 | 2.737 | +0.866 | 3.9e-17 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 13.0% | 13.0% | 12.9% | 13.0% | 13.0% | 13.0% | 13.2% | 13.0% | 13.0% | 13.1% | +0.012 | 1.7e-18 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.808 | 1.849 | 1.776 | 1.862 | 1.807 | 1.812 | 1.807 | 1.785 | 1.799 | 1.866 | +0.416 | 8.4e-89 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 2.867 | 3.785 | 3.724 | 2.372 | 2.935 | 2.778 | 2.954 | 2.817 | 2.686 | 2.272 | +1.705 | 4.3e-62 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 150.369 | 165.317 | 156.737 | 140.900 | 150.025 | 148.055 | 147.176 | 145.093 | 149.342 | 136.876 | +23.643 | 8.4e-89 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.401 | 10.756 | 11.171 | 11.654 | 11.417 | 11.480 | 11.508 | 11.541 | 11.493 | 11.754 | -0.368 | 4.5e-58 | worse |
| decision time ms | 0.021 | 0.025 | 0.028 | 0.020 | 0.023 | 0.027 | 2.156 | 0.591 | 0.585 | 25.931 | 25.823 | 25.956 | 25.955 | 25.876 | 25.952 | 25.881 | 25.908 | 25.936 | 25.981 | +23.775 | 5.6e-144 | worse |

## Per part: mean QoE / share of sessions with a stall / rebuffer s

| controller | v1_val (n=73) | external (n=126) | v1_test (n=90) | irish4g (n=590) |
|---|---|---|---|---|
| dashjs_throughput | 3.428 / 0.329 / 4.55 | -0.276 / 0.357 / 2.26 | 3.836 / 0.300 / 7.13 | 2.083 / 0.451 / 7.32 |
| bola | 3.415 / 0.356 / 3.48 | 0.529 / 0.310 / 1.68 | 3.896 / 0.244 / 5.48 | 3.132 / 0.269 / 3.89 |
| dashjs_dynamic | 2.583 / 0.329 / 4.19 | -0.508 / 0.341 / 2.16 | 3.099 / 0.244 / 6.50 | 1.635 / 0.325 / 5.80 |
| bba0 | -5.585 / 0.603 / 31.93 | -26.620 / 0.881 / 82.60 | -3.553 / 0.533 / 29.75 | -1.269 / 0.634 / 19.97 |
| hlsjs | 0.706 / 0.329 / 10.98 | -1.217 / 0.421 / 6.55 | 2.637 / 0.333 / 10.23 | -0.500 / 0.392 / 15.10 |
| festive | -0.792 / 0.288 / 3.62 | -1.055 / 0.310 / 1.98 | -1.356 / 0.256 / 5.33 | -0.943 / 0.195 / 3.99 |
| robustmpc | 3.517 / 0.329 / 3.06 | 0.414 / 0.317 / 1.49 | 4.020 / 0.244 / 4.97 | 3.159 / 0.283 / 3.81 |
| pensieve_v12 | 3.905 / 0.260 / 5.01 | 0.768 / 0.190 / 1.93 | 4.117 / 0.289 / 7.72 | 1.776 / 0.392 / 9.95 |
| pensieve_ctrl13 | 3.786 / 0.315 / 5.53 | 0.779 / 0.198 / 2.08 | 3.691 / 0.333 / 8.08 | 1.791 / 0.449 / 11.16 |
| E | 5.072 / 0.370 / 3.54 | 0.924 / 0.278 / 1.68 | 5.331 / 0.344 / 5.45 | 4.001 / 0.539 / 6.56 |
| t1 | 4.936 / 0.274 / 3.27 | 0.882 / 0.278 / 1.63 | 5.192 / 0.322 / 5.30 | 4.021 / 0.410 / 5.30 |
| t15 | 4.865 / 0.274 / 3.26 | 0.867 / 0.278 / 1.63 | 5.096 / 0.322 / 5.29 | 3.901 / 0.366 / 4.91 |
| t2 | 4.759 / 0.233 / 3.05 | 0.821 / 0.278 / 1.58 | 5.002 / 0.300 / 5.10 | 3.659 / 0.347 / 4.36 |
| t15_s0 | 4.846 / 0.274 / 3.26 | 0.867 / 0.278 / 1.63 | 5.068 / 0.322 / 5.29 | 3.946 / 0.366 / 4.70 |
| t15_fas | 4.849 / 0.274 / 3.15 | 0.883 / 0.278 / 1.53 | 5.064 / 0.322 / 5.21 | 3.884 / 0.366 / 4.66 |
| t15_s0_fas | 4.808 / 0.274 / 3.19 | 0.886 / 0.278 / 1.50 | 5.020 / 0.322 / 5.24 | 3.939 / 0.366 / 4.30 |
| t15_ff1 | 4.727 / 0.274 / 3.24 | 0.856 / 0.278 / 1.54 | 4.984 / 0.300 / 5.34 | 3.802 / 0.315 / 4.45 |
| t15_sf15 | 4.825 / 0.301 / 3.28 | 0.872 / 0.270 / 1.60 | 5.058 / 0.311 / 5.20 | 3.897 / 0.351 / 4.81 |
| t2_fas | 4.740 / 0.233 / 2.97 | 0.813 / 0.278 / 1.52 | 4.894 / 0.300 / 5.19 | 3.581 / 0.347 / 4.04 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| t1 | 3.767 | 12.228 | 4.872 | 1.161 | 19/24 | 5 | 33 | 3 |
| t15 | 3.668 | 12.132 | 4.785 | 1.043 | 17/24 | 11 | 30 | 3 |
| t2 | 3.481 | 11.732 | 4.628 | 0.835 | 14/24 | 23 | 31 | 5 |
| t15_s0 | 3.695 | 12.123 | 4.838 | 1.033 | 17/24 | 11 | 31 | 2 |
| t15_fas | 3.655 | 12.067 | 4.747 | 1.072 | 16/24 | 12 | 29 | 2 |
| t15_s0_fas | 3.684 | 12.061 | 4.796 | 1.077 | 17/24 | 11 | 29 | 2 |
| t15_ff1 | 3.578 | 11.862 | 4.650 | 1.039 | 17/24 | 12 | 24 | 7 |
| t15_sf15 | 3.659 | 12.129 | 4.782 | 1.023 | 16/24 | 15 | 30 | 4 |
| t2_fas | 3.415 | 11.684 | 4.504 | 0.854 | 14/24 | 23 | 29 | 9 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | t1 | t15 | t2 | t15_s0 | t15_fas | t15_s0_fas | t15_ff1 | t15_sf15 | t2_fas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 4.606 | 4.342 | 3.925 | 4.202 | 4.143 | 3.904 | 4.020 | 4.266 | 3.707 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.750 | 0.689 | 0.660 | 0.685 | 0.654 | 0.647 | 0.628 | 0.678 | 0.625 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.371 | 0.341 | 0.323 | 0.341 | 0.341 | 0.341 | 0.305 | 0.331 | 0.323 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 3.932 | 3.817 | 3.505 | 3.742 | 3.673 | 3.524 | 3.564 | 3.757 | 3.332 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.346 | 9.034 | 8.010 | 9.142 | 8.860 | 9.094 | 8.919 | 8.797 | 7.757 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.575 | 0.500 | 0.437 | 0.505 | 0.484 | 0.497 | 0.481 | 0.492 | 0.411 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.724 | 2.867 | 2.372 | 2.935 | 2.778 | 2.954 | 2.817 | 2.686 | 2.272 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.391 | 6.131 | 5.745 | 6.117 | 6.037 | 6.001 | 5.916 | 6.090 | 5.581 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.887 | 2.815 | 2.690 | 2.809 | 2.812 | 2.803 | 2.825 | 2.804 | 2.672 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.588 | -0.503 | -0.401 | -0.380 | -0.379 | -0.183 | -0.371 | -0.460 | -0.316 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.064 | 2.022 | 1.939 | 2.021 | 2.014 | 2.012 | 2.020 | 2.000 | 1.921 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.192 | 3.168 | 3.044 | 3.189 | 3.170 | 3.187 | 3.097 | 3.167 | 3.004 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 2.043 | 2.167 | 2.171 | 2.178 | 2.202 | 2.194 | 2.135 | 2.182 | 2.182 |

### all / E: failed checks

* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:train: 8.762 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.795 (p 5.2e-29)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.279 (p 7.2e-05)
* secondary, significantly worse: rebuffer s vs festive: +1.691 (p 5.2e-19)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.962 (p 1.3e-31)
* secondary, significantly worse: stall events vs bola: +0.333 (p 1.1e-23)
* secondary, significantly worse: stall events vs festive: +0.259 (p 1.2e-13)
* secondary, significantly worse: stall events vs robustmpc: +0.399 (p 2.5e-30)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.056 (p 0.00016)
* secondary, significantly worse: sessions with a stall vs bola: +0.188 (p 3.1e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.148 (p 1.3e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.083 (p 2.3e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.242 (p 1e-36)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.180 (p 7.5e-24)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.126 (p 1.1e-13)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.077 (p 1.6e-06)
* secondary, significantly worse: longest stall s vs bola: +1.219 (p 7.2e-27)
* secondary, significantly worse: longest stall s vs festive: +1.387 (p 4e-20)
* secondary, significantly worse: longest stall s vs robustmpc: +0.593 (p 0.00062)
* secondary, significantly worse: switches vs dashjs_throughput: +3.587 (p 9.2e-90)
* secondary, significantly worse: switches vs hlsjs: +8.203 (p 1.3e-129)
* secondary, significantly worse: switches vs festive: +7.027 (p 2.7e-137)
* secondary, significantly worse: switches vs robustmpc: +3.279 (p 9.1e-67)
* secondary, significantly worse: switches vs pensieve_v12: +1.922 (p 1e-29)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.663 (p 1.1e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.242 (p 1.1e-100)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.477 (p 3.6e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.565 (p 3.8e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.253 (p 6.1e-92)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.235 (p 1.2e-82)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.220 (p 2.5e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.224 (p 7.6e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.673 (p 2e-120)
* secondary, significantly worse: oscillations vs festive: +3.585 (p 2.7e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.623 (p 2.3e-95)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.510 (p 3.3e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.258 (p 4.4e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.020 (p 0.0078)
* secondary, significantly worse: QoE mu 50 vs bola: -0.321 (p 8.7e-12)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.164 (p 0.11)

### all / t1: failed checks

* scenario norway_3g:train: -1.492 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.409 vs best competitor 11.464
* scenario belgium_4g:train: 8.077 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.536 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.903 (p 8.6e-10)
* secondary, significantly worse: rebuffer s vs festive: +0.799 (p 1.6e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.070 (p 2.3e-10)
* secondary, significantly worse: stall events vs bola: +0.084 (p 0.00019)
* secondary, significantly worse: stall events vs festive: +0.010 (p 0.043)
* secondary, significantly worse: stall events vs robustmpc: +0.150 (p 1.9e-08)
* secondary, significantly worse: sessions with a stall vs bola: +0.091 (p 5.5e-10)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.051 (p 0.00048)
* secondary, significantly worse: sessions with a stall vs festive: +0.146 (p 9e-18)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.083 (p 1.8e-07)
* secondary, significantly worse: longest stall s vs bola: +0.827 (p 9.6e-14)
* secondary, significantly worse: longest stall s vs festive: +0.996 (p 6.7e-09)
* secondary, significantly worse: longest stall s vs robustmpc: +0.202 (p 2.3e-20)
* secondary, significantly worse: switches vs dashjs_throughput: +3.480 (p 3.3e-94)
* secondary, significantly worse: switches vs hlsjs: +8.096 (p 1.4e-130)
* secondary, significantly worse: switches vs festive: +6.920 (p 2.3e-137)
* secondary, significantly worse: switches vs robustmpc: +3.172 (p 1.7e-68)
* secondary, significantly worse: switches vs pensieve_v12: +1.815 (p 3.5e-32)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.556 (p 8.9e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.201 (p 9.4e-96)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.437 (p 4.8e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.525 (p 1.1e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.213 (p 5.6e-85)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.194 (p 4.4e-77)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.180 (p 1.3e-64)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.163 (p 1.8e-74)
* secondary, significantly worse: oscillations vs hlsjs: +3.612 (p 5e-121)
* secondary, significantly worse: oscillations vs festive: +3.523 (p 2.5e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.562 (p 3.6e-94)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.448 (p 1.2e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.197 (p 0.00041)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.370 (p 4.9e-20)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.023 (p 0.011)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.030 (p 0.054)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.057 (p 0.18)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.009 (p 0.41)

### all / t15: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.217
* scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* scenario ireland_4g:train_B per-session vs bola: won 6/18, median -0.214
* scenario norway_3g:train: -1.505 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.287 vs best competitor 11.464
* scenario belgium_4g:train: 8.149 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.551 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.792 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.206 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.522 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.638 (p 5.8e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.534 (p 0.0073)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.805 (p 8.9e-06)
* secondary, significantly worse: stall events vs robustmpc: +0.090 (p 0.00039)
* secondary, significantly worse: sessions with a stall vs bola: +0.061 (p 5.2e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.116 (p 6.7e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.053 (p 0.00069)
* secondary, significantly worse: longest stall s vs bola: +0.712 (p 2.8e-08)
* secondary, significantly worse: longest stall s vs festive: +0.881 (p 1.8e-05)
* secondary, significantly worse: longest stall s vs robustmpc: +0.087 (p 9.2e-26)
* secondary, significantly worse: switches vs dashjs_throughput: +2.168 (p 8.5e-51)
* secondary, significantly worse: switches vs hlsjs: +6.784 (p 9.2e-129)
* secondary, significantly worse: switches vs festive: +5.609 (p 2.1e-131)
* secondary, significantly worse: switches vs robustmpc: +1.860 (p 2.8e-32)
* secondary, significantly worse: switches vs pensieve_v12: +0.503 (p 6e-05)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.245 (p 0.014)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.127 (p 3.3e-51)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.362 (p 2.4e-128)
* secondary, significantly worse: smoothness penalty vs festive: +0.451 (p 5.7e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.138 (p 9.8e-52)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.120 (p 1.4e-50)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.105 (p 2e-39)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.306 (p 1e-38)
* secondary, significantly worse: oscillations vs hlsjs: +2.755 (p 6.6e-112)
* secondary, significantly worse: oscillations vs festive: +2.667 (p 1.5e-112)
* secondary, significantly worse: oscillations vs robustmpc: +1.705 (p 4.2e-62)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.170 (p 5.1e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.630 (p 8.7e-34)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.096 (p 4.4e-28)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.081 (p 2.1e-25)
* secondary, worse mean (n.s.): stall events vs bola: +0.024 (p 0.17)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.022 (p 0.16)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.020 (p 0.13)

### all / t2: failed checks

* mean easy vs bba0: tie (+0.230, p 0.44)
* per-session easy vs bba0: won 25/37, median +0.327, p 0.18
* mean hard vs bola: tie (+0.198, p 0.1)
* per-session hard vs bola: won 158/335, median -0.039, p 0.97
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.343
* scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.555
* scenario ireland_4g:bus_A per-session vs robustmpc: won 8/17, median -0.068
* scenario ireland_4g:static_A per-session vs bola: won 15/50, median -0.134
* scenario ireland_4g:static_A per-session vs robustmpc: won 23/50, median -0.017
* scenario ireland_4g:train_B per-session vs bola: won 5/18, median -0.257
* scenario ireland_4g:pedestrian_A per-session vs bola: won 54/114, median -0.081
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.017
* scenario norway_3g:train: -1.521 vs best competitor -1.244
* scenario norway_3g:ferry: -2.008 vs best competitor -2.003
* scenario belgium_4g:bicycle: 11.057 vs best competitor 11.464
* scenario belgium_4g:foot: 12.448 vs best competitor 12.498
* scenario belgium_4g:train: 7.583 vs best competitor 8.808
* scenario ireland_4g:pedestrian_B: 8.872 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.084 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.527 vs best competitor 1.853
* scenario ireland_4g:train_B: -0.233 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.689 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs robustmpc: +0.389 (p 0.017)
* secondary, significantly worse: stall events vs robustmpc: +0.060 (p 0.019)
* secondary, significantly worse: sessions with a stall vs bola: +0.043 (p 0.0052)
* secondary, significantly worse: sessions with a stall vs festive: +0.098 (p 4.8e-09)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.035 (p 0.026)
* secondary, significantly worse: longest stall s vs bola: +0.400 (p 0.00018)
* secondary, significantly worse: longest stall s vs festive: +0.569 (p 0.0004)
* secondary, significantly worse: switches vs dashjs_throughput: +1.144 (p 3.1e-12)
* secondary, significantly worse: switches vs hlsjs: +5.760 (p 8.8e-124)
* secondary, significantly worse: switches vs festive: +4.585 (p 1.5e-114)
* secondary, significantly worse: switches vs robustmpc: +0.836 (p 4.6e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.064 (p 5.3e-14)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.299 (p 2.1e-123)
* secondary, significantly worse: smoothness penalty vs festive: +0.387 (p 3.3e-131)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.075 (p 3.2e-13)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.057 (p 7.1e-13)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.042 (p 2.2e-08)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.811 (p 8.7e-14)
* secondary, significantly worse: oscillations vs hlsjs: +2.261 (p 4.9e-97)
* secondary, significantly worse: oscillations vs festive: +2.172 (p 4.5e-97)
* secondary, significantly worse: oscillations vs robustmpc: +1.210 (p 2.5e-32)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.556 (p 4.1e-57)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.189 (p 8.1e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.016 (p 9.2e-53)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.164 (p 0.0043)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.220 (p 5.5e-57)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.145 (p 1.3e-25)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.206 (p 2.8e-54)
* secondary, significantly worse: P.1203 O46 MOS vs robustmpc: -0.083 (p 1.3e-14)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.041 (p 8.4e-10)
* secondary, significantly worse: log QoE vs bola: -0.061 (p 2.4e-06)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.222 (p 0.057)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.118 (p 0.13)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.88)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.033 (p 0.91)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.010 (p 0.94)

### all / t15_s0: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.302
* scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* scenario ireland_4g:train_B per-session vs bola: won 6/18, median -0.251
* scenario norway_3g:train: -1.508 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.287 vs best competitor 11.464
* scenario belgium_4g:train: 8.149 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.475 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.792 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.169 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.466 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.499 (p 0.00017)
* secondary, significantly worse: rebuffer s vs festive: +0.395 (p 0.011)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.666 (p 2.4e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.085 (p 0.00063)
* secondary, significantly worse: sessions with a stall vs bola: +0.061 (p 5.1e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.116 (p 6.7e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.053 (p 0.00069)
* secondary, significantly worse: longest stall s vs bola: +0.637 (p 8.1e-08)
* secondary, significantly worse: longest stall s vs festive: +0.806 (p 1.2e-05)
* secondary, significantly worse: longest stall s vs robustmpc: +0.012 (p 4.8e-27)
* secondary, significantly worse: switches vs dashjs_throughput: +2.276 (p 1e-54)
* secondary, significantly worse: switches vs hlsjs: +6.892 (p 8.6e-129)
* secondary, significantly worse: switches vs festive: +5.717 (p 1.8e-131)
* secondary, significantly worse: switches vs robustmpc: +1.968 (p 2.3e-35)
* secondary, significantly worse: switches vs pensieve_v12: +0.611 (p 1.6e-06)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.353 (p 0.0011)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.132 (p 5.1e-53)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.367 (p 2.4e-128)
* secondary, significantly worse: smoothness penalty vs festive: +0.456 (p 5.7e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.143 (p 5.8e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.125 (p 3.2e-54)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.111 (p 2.4e-41)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.374 (p 2.6e-41)
* secondary, significantly worse: oscillations vs hlsjs: +2.824 (p 5.2e-112)
* secondary, significantly worse: oscillations vs festive: +2.735 (p 5e-113)
* secondary, significantly worse: oscillations vs robustmpc: +1.774 (p 1.1e-64)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.184 (p 1.4e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.644 (p 1.1e-34)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.101 (p 2.5e-30)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.026 (p 0.037)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.087 (p 2.8e-27)
* secondary, worse mean (n.s.): stall events vs bola: +0.019 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.022 (p 0.17)

### all / t15_fas: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.347
* scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.214
* scenario norway_3g:train: -1.436 vs best competitor -1.244
* scenario norway_3g:ferry: -2.005 vs best competitor -2.003
* scenario belgium_4g:bicycle: 11.402 vs best competitor 11.464
* scenario belgium_4g:train: 8.098 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.653 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.784 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.474 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.486 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.440 (p 0.0062)
* secondary, significantly worse: rebuffer s vs festive: +0.336 (p 0.049)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.607 (p 0.0032)
* secondary, significantly worse: stall events vs robustmpc: +0.055 (p 0.015)
* secondary, significantly worse: sessions with a stall vs bola: +0.061 (p 5.2e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.116 (p 6.6e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.053 (p 0.00071)
* secondary, significantly worse: longest stall s vs bola: +0.568 (p 6.2e-06)
* secondary, significantly worse: longest stall s vs festive: +0.737 (p 0.00018)
* secondary, significantly worse: switches vs dashjs_throughput: +1.994 (p 6.3e-45)
* secondary, significantly worse: switches vs hlsjs: +6.610 (p 1.1e-128)
* secondary, significantly worse: switches vs festive: +5.435 (p 1e-130)
* secondary, significantly worse: switches vs robustmpc: +1.686 (p 5.4e-28)
* secondary, significantly worse: switches vs pensieve_v12: +0.329 (p 0.0055)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.111 (p 2.2e-44)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.346 (p 3.1e-128)
* secondary, significantly worse: smoothness penalty vs festive: +0.435 (p 6.1e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.122 (p 4.7e-47)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.104 (p 2.4e-43)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.090 (p 3.5e-30)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.217 (p 4.4e-35)
* secondary, significantly worse: oscillations vs hlsjs: +2.667 (p 7.1e-112)
* secondary, significantly worse: oscillations vs festive: +2.578 (p 1.4e-112)
* secondary, significantly worse: oscillations vs robustmpc: +1.617 (p 5.8e-60)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.264 (p 2.2e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.724 (p 5.9e-42)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.099 (p 6.8e-30)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.024 (p 0.026)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.085 (p 1.2e-27)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.022 (p 0.17)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.071 (p 0.25)

### all / t15_s0_fas: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.378
* scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.214
* scenario norway_3g:train: -1.441 vs best competitor -1.244
* scenario norway_3g:ferry: -2.007 vs best competitor -2.003
* scenario belgium_4g:train: 8.075 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.529 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.784 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.391 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.510 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.201 (p 0.025)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.368 (p 0.0089)
* secondary, significantly worse: stall events vs robustmpc: +0.048 (p 0.032)
* secondary, significantly worse: sessions with a stall vs bola: +0.061 (p 5.3e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.116 (p 6.6e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.053 (p 0.00071)
* secondary, significantly worse: longest stall s vs bola: +0.419 (p 6.2e-05)
* secondary, significantly worse: longest stall s vs festive: +0.588 (p 0.00065)
* secondary, significantly worse: switches vs dashjs_throughput: +2.229 (p 2e-53)
* secondary, significantly worse: switches vs hlsjs: +6.844 (p 7e-129)
* secondary, significantly worse: switches vs festive: +5.669 (p 4.8e-131)
* secondary, significantly worse: switches vs robustmpc: +1.920 (p 8.2e-35)
* secondary, significantly worse: switches vs pensieve_v12: +0.563 (p 1.7e-05)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.305 (p 0.0061)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.124 (p 1.1e-47)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.359 (p 3.5e-128)
* secondary, significantly worse: smoothness penalty vs festive: +0.447 (p 5.9e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.135 (p 1.8e-50)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.117 (p 7.5e-47)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.102 (p 4.6e-33)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.394 (p 2.8e-42)
* secondary, significantly worse: oscillations vs hlsjs: +2.843 (p 8.6e-113)
* secondary, significantly worse: oscillations vs festive: +2.754 (p 2.4e-113)
* secondary, significantly worse: oscillations vs robustmpc: +1.793 (p 5.1e-66)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.300 (p 1.7e-35)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.760 (p 5.1e-45)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.108 (p 2.8e-32)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.032 (p 0.0022)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.093 (p 7.1e-30)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.097 (p 0.077)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.022 (p 0.17)

### all / t15_ff1: failed checks

* mean easy vs bba0: tie (+0.359, p 0.087)
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.116
* scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.302
* scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.214
* scenario norway_3g:train: -1.505 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.160 vs best competitor 11.464
* scenario belgium_4g:train: 7.778 vs best competitor 8.808
* scenario ireland_4g:pedestrian_B: 9.093 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.626 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.790 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.352 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.484 (p 0.028)
* secondary, significantly worse: sessions with a stall vs festive: +0.080 (p 4.8e-07)
* secondary, significantly worse: longest stall s vs bola: +0.458 (p 0.00034)
* secondary, significantly worse: longest stall s vs festive: +0.627 (p 0.0028)
* secondary, significantly worse: switches vs dashjs_throughput: +2.053 (p 7.8e-46)
* secondary, significantly worse: switches vs hlsjs: +6.669 (p 3.1e-130)
* secondary, significantly worse: switches vs festive: +5.494 (p 6.3e-132)
* secondary, significantly worse: switches vs robustmpc: +1.745 (p 1.1e-28)
* secondary, significantly worse: switches vs pensieve_v12: +0.388 (p 0.0011)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.107 (p 3.7e-43)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.343 (p 6.6e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.431 (p 5.9e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.119 (p 8.7e-48)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.100 (p 3.1e-43)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.086 (p 1.1e-28)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.256 (p 2.3e-36)
* secondary, significantly worse: oscillations vs hlsjs: +2.705 (p 3.5e-114)
* secondary, significantly worse: oscillations vs festive: +2.617 (p 1.1e-114)
* secondary, significantly worse: oscillations vs robustmpc: +1.655 (p 1.4e-59)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.385 (p 6.1e-59)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.018 (p 0.00059)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.845 (p 6.6e-56)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.085 (p 3.3e-26)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.071 (p 1.7e-24)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.317 (p 0.19)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.213 (p 0.41)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.028 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.025 (p 0.076)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.26)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.130 (p 0.12)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bola: -0.010 (p 0.97)

### all / t15_sf15: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.161
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.012
* scenario norway_3g:ferry per-session vs bola: won 10/21, median -0.014
* scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.261
* scenario ireland_4g:static_A per-session vs bola: won 16/50, median -0.150
* scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.197
* scenario norway_3g:train: -1.582 vs best competitor -1.244
* scenario norway_3g:car: 0.404 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.287 vs best competitor 11.464
* scenario belgium_4g:train: 8.149 vs best competitor 8.808
* scenario ireland_4g:bus_A: 2.523 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.736 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.237 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.519 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.562 (p 0.00091)
* secondary, significantly worse: rebuffer s vs festive: +0.459 (p 0.029)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.730 (p 0.0005)
* secondary, significantly worse: stall events vs robustmpc: +0.078 (p 0.0019)
* secondary, significantly worse: sessions with a stall vs bola: +0.051 (p 0.00074)
* secondary, significantly worse: sessions with a stall vs festive: +0.106 (p 3e-10)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.043 (p 0.0058)
* secondary, significantly worse: longest stall s vs bola: +0.652 (p 1.5e-06)
* secondary, significantly worse: longest stall s vs festive: +0.821 (p 8.6e-05)
* secondary, significantly worse: longest stall s vs robustmpc: +0.027 (p 6.1e-29)
* secondary, significantly worse: switches vs dashjs_throughput: +1.932 (p 5.1e-44)
* secondary, significantly worse: switches vs hlsjs: +6.547 (p 1.9e-128)
* secondary, significantly worse: switches vs festive: +5.372 (p 1.9e-128)
* secondary, significantly worse: switches vs robustmpc: +1.623 (p 1.3e-26)
* secondary, significantly worse: switches vs pensieve_v12: +0.266 (p 0.016)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.119 (p 3.5e-43)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.354 (p 2.1e-127)
* secondary, significantly worse: smoothness penalty vs festive: +0.443 (p 2.1e-140)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.130 (p 1.7e-44)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.112 (p 2.6e-46)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.097 (p 4.2e-32)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.125 (p 4.8e-31)
* secondary, significantly worse: oscillations vs hlsjs: +2.575 (p 1.8e-108)
* secondary, significantly worse: oscillations vs festive: +2.486 (p 1.8e-109)
* secondary, significantly worse: oscillations vs robustmpc: +1.524 (p 7.7e-55)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.211 (p 1.1e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.672 (p 4.7e-36)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.106 (p 6.2e-35)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.031 (p 0.00048)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.092 (p 2.6e-32)
* secondary, worse mean (n.s.): stall events vs bola: +0.013 (p 0.31)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.011 (p 0.48)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.008 (p 0.38)
* secondary, worse mean (n.s.): log QoE vs bola: -0.001 (p 0.43)

### all / t2_fas: failed checks

* mean easy vs bba0: tie (+0.182, p 0.55)
* per-session easy vs bba0: won 24/37, median +0.265, p 0.28
* mean hard vs bola: tie (+0.217, p 0.072)
* per-session hard vs bola: won 150/335, median -0.071, p 0.75
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.080
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.449
* scenario ireland_4g:car_A per-session vs bola: won 117/236, median -0.052
* scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.555
* scenario ireland_4g:static_A per-session vs bola: won 15/50, median -0.134
* scenario ireland_4g:static_A per-session vs robustmpc: won 23/50, median -0.017
* scenario ireland_4g:train_B per-session vs bola: won 6/18, median -0.231
* scenario ireland_4g:pedestrian_A per-session vs bola: won 51/114, median -0.134
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.035
* scenario norway_3g:train: -1.456 vs best competitor -1.244
* scenario norway_3g:ferry: -2.030 vs best competitor -2.003
* scenario belgium_4g:bicycle: 10.984 vs best competitor 11.464
* scenario belgium_4g:foot: 12.456 vs best competitor 12.498
* scenario belgium_4g:train: 7.476 vs best competitor 8.808
* scenario ireland_4g:pedestrian_B: 8.774 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.127 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.519 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.195 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.616 vs best competitor -5.340
* secondary, significantly worse: sessions with a stall vs bola: +0.043 (p 0.0054)
* secondary, significantly worse: sessions with a stall vs festive: +0.098 (p 4.8e-09)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.035 (p 0.027)
* secondary, significantly worse: longest stall s vs bola: +0.227 (p 0.0074)
* secondary, significantly worse: longest stall s vs festive: +0.395 (p 0.0075)
* secondary, significantly worse: switches vs dashjs_throughput: +0.891 (p 3.3e-07)
* secondary, significantly worse: switches vs hlsjs: +5.506 (p 1.6e-123)
* secondary, significantly worse: switches vs festive: +4.331 (p 5.2e-113)
* secondary, significantly worse: switches vs robustmpc: +0.582 (p 0.014)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.038 (p 1.1e-06)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.273 (p 4.6e-123)
* secondary, significantly worse: smoothness penalty vs festive: +0.361 (p 4.7e-130)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.049 (p 1.9e-07)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.031 (p 1.1e-06)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.016 (p 0.014)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.711 (p 1.3e-10)
* secondary, significantly worse: oscillations vs hlsjs: +2.160 (p 3.2e-95)
* secondary, significantly worse: oscillations vs festive: +2.072 (p 3.2e-95)
* secondary, significantly worse: oscillations vs robustmpc: +1.110 (p 1.9e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.720 (p 1.1e-69)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.353 (p 6.6e-24)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.180 (p 1.5e-64)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.057 (p 1.7e-11)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.238 (p 1.9e-61)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.163 (p 3.3e-30)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.224 (p 4e-58)
* secondary, significantly worse: P.1203 O46 MOS vs robustmpc: -0.102 (p 7.2e-22)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.059 (p 4.9e-14)
* secondary, significantly worse: log QoE vs bola: -0.079 (p 8.2e-11)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.003 (p 0.49)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.170 (p 0.32)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.025 (p 0.28)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.86)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.328 (p 0.4)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.052 (p 0.34)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs hlsjs: -0.005 (p 0.84)
* secondary, worse mean (n.s.): log QoE vs dashjs_dynamic: -0.001 (p 0.26)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.028 (p 0.065)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| t1 | 4.021 | 11.311 | 5.515 | 1.232 | 8/10 | 2 | 35 | 2 |
| t15 | 3.901 | 11.189 | 5.390 | 1.118 | 6/10 | 10 | 34 | 1 |
| t2 | 3.659 | 10.661 | 5.168 | 0.882 | 5/10 | 18 | 31 | 8 |
| t15_s0 | 3.946 | 11.176 | 5.478 | 1.113 | 6/10 | 11 | 34 | 1 |
| t15_fas | 3.884 | 11.097 | 5.325 | 1.174 | 6/10 | 9 | 31 | 3 |
| t15_s0_fas | 3.939 | 11.087 | 5.404 | 1.204 | 6/10 | 9 | 31 | 2 |
| t15_ff1 | 3.802 | 10.843 | 5.221 | 1.140 | 6/10 | 9 | 29 | 3 |
| t15_sf15 | 3.897 | 11.184 | 5.393 | 1.105 | 6/10 | 11 | 30 | 5 |
| t2_fas | 3.581 | 10.592 | 4.996 | 0.927 | 5/10 | 17 | 32 | 6 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | t1 | t15 | t2 | t15_s0 | t15_fas | t15_s0_fas | t15_ff1 | t15_sf15 | t2_fas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 5.301 | 4.909 | 4.355 | 4.701 | 4.662 | 4.303 | 4.446 | 4.815 | 4.037 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.778 | 0.690 | 0.658 | 0.688 | 0.649 | 0.642 | 0.608 | 0.668 | 0.615 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.410 | 0.366 | 0.347 | 0.366 | 0.366 | 0.366 | 0.315 | 0.351 | 0.347 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 4.193 | 4.025 | 3.596 | 3.885 | 3.830 | 3.600 | 3.625 | 3.962 | 3.339 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 10.871 | 9.097 | 7.703 | 9.227 | 8.922 | 9.200 | 8.915 | 8.851 | 7.397 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.688 | 0.588 | 0.505 | 0.593 | 0.568 | 0.584 | 0.557 | 0.578 | 0.470 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 3.744 | 2.614 | 1.953 | 2.697 | 2.534 | 2.741 | 2.532 | 2.420 | 1.851 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 6.936 | 6.587 | 6.082 | 6.570 | 6.470 | 6.424 | 6.307 | 6.543 | 5.865 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 3.012 | 2.915 | 2.753 | 2.908 | 2.912 | 2.902 | 2.931 | 2.904 | 2.732 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | -0.711 | -0.559 | -0.417 | -0.369 | -0.405 | -0.101 | -0.337 | -0.498 | -0.274 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.279 | 2.223 | 2.116 | 2.225 | 2.215 | 2.217 | 2.224 | 2.203 | 2.096 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.333 | 3.313 | 3.155 | 3.353 | 3.315 | 3.355 | 3.245 | 3.318 | 3.110 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 1.956 | 2.138 | 2.146 | 2.167 | 2.179 | 2.186 | 2.131 | 2.162 | 2.170 |

### irish4g / E: failed checks

* mean hard vs bola: tie (+0.261, p 0.19)
* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.671 (p 7.7e-34)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.759 (p 1.6e-08)
* secondary, significantly worse: rebuffer s vs festive: +2.574 (p 4.6e-26)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.751 (p 4.8e-36)
* secondary, significantly worse: stall events vs bola: +0.497 (p 3.5e-30)
* secondary, significantly worse: stall events vs dashjs_dynamic: +0.085 (p 0.012)
* secondary, significantly worse: stall events vs festive: +0.447 (p 9.7e-21)
* secondary, significantly worse: stall events vs robustmpc: +0.554 (p 2.7e-33)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.088 (p 2.1e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.269 (p 3e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.214 (p 2.3e-22)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.147 (p 3.9e-12)
* secondary, significantly worse: sessions with a stall vs festive: +0.344 (p 4.5e-42)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.256 (p 2.3e-28)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.147 (p 5.1e-11)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.090 (p 2.8e-05)
* secondary, significantly worse: longest stall s vs bola: +1.816 (p 1.3e-29)
* secondary, significantly worse: longest stall s vs festive: +1.971 (p 8.7e-25)
* secondary, significantly worse: switches vs dashjs_throughput: +3.525 (p 6.6e-61)
* secondary, significantly worse: switches vs hlsjs: +8.763 (p 1.1e-89)
* secondary, significantly worse: switches vs festive: +7.636 (p 7.1e-95)
* secondary, significantly worse: switches vs robustmpc: +3.378 (p 7.6e-47)
* secondary, significantly worse: switches vs pensieve_v12: +2.275 (p 3e-27)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.669 (p 3.2e-42)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.296 (p 3.6e-72)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.589 (p 1.3e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.687 (p 2.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.311 (p 1.5e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.314 (p 8.6e-71)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.328 (p 5.1e-73)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.136 (p 1e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.720 (p 3.9e-83)
* secondary, significantly worse: oscillations vs festive: +3.649 (p 3.2e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.653 (p 2.4e-66)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.773 (p 1.8e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.858 (p 4.7e-15)
* secondary, significantly worse: QoE mu 50 vs bola: -0.984 (p 0.008)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.598 (p 3.9e-07)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.090 (p 0.019)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +1.065 (p 0.58)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.85)

### irish4g / t1: failed checks

* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.536 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.409 (p 3.4e-14)
* secondary, significantly worse: rebuffer s vs festive: +1.311 (p 1.1e-09)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.488 (p 4.9e-14)
* secondary, significantly worse: stall events vs bola: +0.154 (p 8.5e-08)
* secondary, significantly worse: stall events vs festive: +0.105 (p 4.6e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.212 (p 3.2e-10)
* secondary, significantly worse: sessions with a stall vs bola: +0.141 (p 1.6e-13)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.085 (p 5.8e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.215 (p 4.5e-23)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.127 (p 2.6e-10)
* secondary, significantly worse: longest stall s vs bola: +1.264 (p 1.6e-16)
* secondary, significantly worse: longest stall s vs festive: +1.419 (p 2.2e-12)
* secondary, significantly worse: longest stall s vs robustmpc: +0.513 (p 1.7e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +3.356 (p 4.9e-64)
* secondary, significantly worse: switches vs hlsjs: +8.593 (p 8.2e-90)
* secondary, significantly worse: switches vs festive: +7.466 (p 3.2e-94)
* secondary, significantly worse: switches vs robustmpc: +3.208 (p 3.5e-47)
* secondary, significantly worse: switches vs pensieve_v12: +2.105 (p 1.4e-28)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.500 (p 6.3e-41)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.243 (p 6.5e-67)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.536 (p 1.4e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.633 (p 3.3e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.258 (p 8.7e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.261 (p 6.2e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.275 (p 2e-71)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.041 (p 6e-48)
* secondary, significantly worse: oscillations vs hlsjs: +3.625 (p 1.3e-83)
* secondary, significantly worse: oscillations vs festive: +3.554 (p 4.3e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.558 (p 5.4e-65)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.678 (p 2.9e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.763 (p 3.1e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.413 (p 2e-12)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.039 (p 0.00017)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.028 (p 0.002)
* secondary, significantly worse: QoE mu 50 vs bola: -0.088 (p 1.1e-13)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.019 (p 0.39)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.019 (p 0.36)

### irish4g / t15: failed checks

* mean easy vs bba0: tie (+0.561, p 0.069)
* per-session easy vs bba0: won 19/26, median +0.592, p 0.082
* mean hard vs bola: tie (+0.260, p 0.091)
* scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.217
* scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* scenario ireland_4g:train_B per-session vs bola: won 6/18, median -0.214
* scenario ireland_4g:bus_A: 2.551 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.792 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.206 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.522 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.016 (p 1.4e-07)
* secondary, significantly worse: rebuffer s vs festive: +0.919 (p 2.8e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.096 (p 6.6e-08)
* secondary, significantly worse: stall events vs bola: +0.066 (p 0.014)
* secondary, significantly worse: stall events vs festive: +0.017 (p 0.044)
* secondary, significantly worse: stall events vs robustmpc: +0.124 (p 9.1e-05)
* secondary, significantly worse: sessions with a stall vs bola: +0.097 (p 1.2e-06)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.041 (p 0.04)
* secondary, significantly worse: sessions with a stall vs festive: +0.171 (p 2.5e-15)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.083 (p 2.2e-05)
* secondary, significantly worse: longest stall s vs bola: +1.096 (p 4.7e-10)
* secondary, significantly worse: longest stall s vs festive: +1.251 (p 7.6e-08)
* secondary, significantly worse: longest stall s vs robustmpc: +0.345 (p 1.2e-12)
* secondary, significantly worse: switches vs dashjs_throughput: +1.581 (p 1.7e-25)
* secondary, significantly worse: switches vs hlsjs: +6.819 (p 7e-89)
* secondary, significantly worse: switches vs festive: +5.692 (p 1.2e-89)
* secondary, significantly worse: switches vs robustmpc: +1.434 (p 1.8e-15)
* secondary, significantly worse: switches vs pensieve_v12: +0.331 (p 0.0093)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.725 (p 1.5e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.142 (p 9.9e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.435 (p 2.5e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.533 (p 9.2e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.157 (p 1.1e-35)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.161 (p 5.3e-43)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.175 (p 1e-49)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.910 (p 1.2e-17)
* secondary, significantly worse: oscillations vs hlsjs: +2.495 (p 2.4e-75)
* secondary, significantly worse: oscillations vs festive: +2.424 (p 2.4e-76)
* secondary, significantly worse: oscillations vs robustmpc: +1.427 (p 6.7e-36)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.240 (p 3.8e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.762 (p 3.1e-25)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.136 (p 7.8e-34)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.060 (p 1.9e-09)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.125 (p 5.1e-35)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.005 (p 0.85)

### irish4g / t2: failed checks

* mean easy vs bba0: tie (+0.032, p 0.93)
* per-session easy vs bba0: won 16/26, median +0.397, p 0.69
* mean hard vs bola: tie (+0.024, p 0.9)
* per-session hard vs bola: won 97/241, median -0.139, p 0.085
* mean hard vs robustmpc: tie (+0.211, p 0.13)
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 8/18, median -0.343
* scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.555
* scenario ireland_4g:bus_A per-session vs robustmpc: won 8/17, median -0.068
* scenario ireland_4g:static_A per-session vs bola: won 15/50, median -0.134
* scenario ireland_4g:static_A per-session vs robustmpc: won 23/50, median -0.017
* scenario ireland_4g:train_B per-session vs bola: won 5/18, median -0.257
* scenario ireland_4g:pedestrian_A per-session vs bola: won 54/114, median -0.081
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.017
* scenario ireland_4g:pedestrian_B: 8.872 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.084 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.527 vs best competitor 1.853
* scenario ireland_4g:train_B: -0.233 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.689 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.463 (p 0.0008)
* secondary, significantly worse: rebuffer s vs festive: +0.366 (p 0.001)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.543 (p 0.00067)
* secondary, significantly worse: stall events vs robustmpc: +0.092 (p 0.0048)
* secondary, significantly worse: sessions with a stall vs bola: +0.078 (p 0.00011)
* secondary, significantly worse: sessions with a stall vs festive: +0.153 (p 1.2e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.064 (p 0.001)
* secondary, significantly worse: longest stall s vs bola: +0.667 (p 6.9e-06)
* secondary, significantly worse: longest stall s vs festive: +0.822 (p 2.7e-06)
* secondary, significantly worse: switches vs hlsjs: +5.425 (p 1.1e-85)
* secondary, significantly worse: switches vs festive: +4.298 (p 4.2e-74)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.059 (p 3.7e-05)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.352 (p 1.8e-84)
* secondary, significantly worse: smoothness penalty vs festive: +0.450 (p 1.1e-86)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.074 (p 6.2e-06)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.078 (p 1.1e-08)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.092 (p 3.2e-13)
* secondary, significantly worse: oscillations vs hlsjs: +1.834 (p 2.4e-61)
* secondary, significantly worse: oscillations vs festive: +1.763 (p 5.7e-62)
* secondary, significantly worse: oscillations vs robustmpc: +0.766 (p 5.4e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.745 (p 2.1e-55)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.326 (p 6.2e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.267 (p 1.1e-40)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.298 (p 5.9e-61)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.223 (p 1.4e-40)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.287 (p 2.2e-61)
* secondary, significantly worse: P.1203 O46 MOS vs bba0: -0.167 (p 2.1e-10)
* secondary, significantly worse: P.1203 O46 MOS vs robustmpc: -0.139 (p 2.7e-24)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.067 (p 1.4e-13)
* secondary, significantly worse: log QoE vs bola: -0.097 (p 3.3e-09)
* secondary, significantly worse: log QoE vs robustmpc: -0.045 (p 0.0068)
* secondary, worse mean (n.s.): stall events vs bola: +0.034 (p 0.2)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.022 (p 0.28)
* secondary, worse mean (n.s.): switches vs dashjs_throughput: +0.188 (p 0.44)
* secondary, worse mean (n.s.): switches vs robustmpc: +0.041 (p 0.2)
* secondary, worse mean (n.s.): oscillations vs dashjs_throughput: +0.249 (p 0.079)
* secondary, worse mean (n.s.): bitrate Mb/s vs pensieve_ctrl13: -0.261 (p 0.46)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs hlsjs: -0.015 (p 0.47)
* secondary, worse mean (n.s.): log QoE vs dashjs_dynamic: -0.009 (p 0.062)

### irish4g / t15_s0: failed checks

* mean easy vs bba0: tie (+0.548, p 0.076)
* per-session easy vs bba0: won 19/26, median +0.592, p 0.082
* mean hard vs bola: tie (+0.256, p 0.094)
* per-session hard vs bola: won 122/241, median +0.018, p 0.051
* scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.302
* scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* scenario ireland_4g:train_B per-session vs bola: won 6/18, median -0.251
* scenario ireland_4g:bus_A: 2.475 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.792 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.169 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.466 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.808 (p 6e-07)
* secondary, significantly worse: rebuffer s vs festive: +0.711 (p 5.2e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.888 (p 3.3e-07)
* secondary, significantly worse: stall events vs bola: +0.064 (p 0.017)
* secondary, significantly worse: stall events vs festive: +0.015 (p 0.048)
* secondary, significantly worse: stall events vs robustmpc: +0.122 (p 0.00011)
* secondary, significantly worse: sessions with a stall vs bola: +0.097 (p 1.1e-06)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.041 (p 0.041)
* secondary, significantly worse: sessions with a stall vs festive: +0.171 (p 2.5e-15)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.083 (p 2.2e-05)
* secondary, significantly worse: longest stall s vs bola: +0.955 (p 2.5e-09)
* secondary, significantly worse: longest stall s vs festive: +1.111 (p 1.1e-07)
* secondary, significantly worse: longest stall s vs robustmpc: +0.204 (p 1.8e-13)
* secondary, significantly worse: switches vs dashjs_throughput: +1.712 (p 1.3e-28)
* secondary, significantly worse: switches vs hlsjs: +6.949 (p 7e-89)
* secondary, significantly worse: switches vs festive: +5.822 (p 1e-89)
* secondary, significantly worse: switches vs robustmpc: +1.564 (p 6.4e-18)
* secondary, significantly worse: switches vs pensieve_v12: +0.461 (p 0.00069)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.856 (p 1.6e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.147 (p 4.8e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.441 (p 2.5e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.538 (p 9.1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.162 (p 7.7e-37)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.166 (p 3.1e-45)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.180 (p 3.5e-51)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.993 (p 1.5e-19)
* secondary, significantly worse: oscillations vs hlsjs: +2.578 (p 1.7e-75)
* secondary, significantly worse: oscillations vs festive: +2.507 (p 1.2e-76)
* secondary, significantly worse: oscillations vs robustmpc: +1.510 (p 2.8e-38)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.257 (p 1.3e-22)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.778 (p 5.5e-26)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.143 (p 1.3e-35)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.067 (p 8.2e-11)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.132 (p 8.5e-37)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.012 (p 0.59)

### irish4g / t15_fas: failed checks

* mean easy vs bba0: tie (+0.468, p 0.14)
* per-session easy vs bba0: won 17/26, median +0.592, p 0.19
* scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.347
* scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.214
* scenario ireland_4g:bus_A: 2.653 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.784 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.474 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.486 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.770 (p 4.6e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.672 (p 0.00028)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.849 (p 8.6e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.083 (p 0.004)
* secondary, significantly worse: sessions with a stall vs bola: +0.097 (p 1.2e-06)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.041 (p 0.041)
* secondary, significantly worse: sessions with a stall vs festive: +0.171 (p 2.6e-15)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.083 (p 2.3e-05)
* secondary, significantly worse: longest stall s vs bola: +0.901 (p 1.3e-07)
* secondary, significantly worse: longest stall s vs festive: +1.056 (p 8.5e-07)
* secondary, significantly worse: longest stall s vs robustmpc: +0.150 (p 5.8e-16)
* secondary, significantly worse: switches vs dashjs_throughput: +1.407 (p 2.2e-21)
* secondary, significantly worse: switches vs hlsjs: +6.644 (p 5.6e-89)
* secondary, significantly worse: switches vs festive: +5.517 (p 2.2e-89)
* secondary, significantly worse: switches vs robustmpc: +1.259 (p 8e-13)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.551 (p 0.00025)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.123 (p 3.3e-25)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.416 (p 3.1e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.514 (p 9.4e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.138 (p 2.4e-32)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.141 (p 2.9e-36)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.155 (p 4.4e-41)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.831 (p 2.8e-15)
* secondary, significantly worse: oscillations vs hlsjs: +2.415 (p 2.1e-75)
* secondary, significantly worse: oscillations vs festive: +2.344 (p 2.1e-76)
* secondary, significantly worse: oscillations vs robustmpc: +1.347 (p 2.3e-34)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.357 (p 2.1e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.879 (p 1.8e-31)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.139 (p 2.9e-35)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.064 (p 1e-10)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.128 (p 7.5e-37)
* secondary, worse mean (n.s.): stall events vs bola: +0.025 (p 0.16)
* secondary, worse mean (n.s.): switches vs pensieve_v12: +0.156 (p 0.14)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.008 (p 0.73)

### irish4g / t15_s0_fas: failed checks

* mean easy vs bba0: tie (+0.459, p 0.15)
* per-session easy vs bba0: won 17/26, median +0.592, p 0.21
* scenario ireland_4g:bus_A per-session vs bola: won 4/17, median -0.378
* scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* scenario ireland_4g:train_B per-session vs bola: won 8/18, median -0.214
* scenario ireland_4g:bus_A: 2.529 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.784 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.391 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.510 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.411 (p 0.00039)
* secondary, significantly worse: rebuffer s vs festive: +0.313 (p 0.00053)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.490 (p 0.00035)
* secondary, significantly worse: stall events vs robustmpc: +0.076 (p 0.0085)
* secondary, significantly worse: sessions with a stall vs bola: +0.097 (p 1.2e-06)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.041 (p 0.041)
* secondary, significantly worse: sessions with a stall vs festive: +0.171 (p 2.5e-15)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.083 (p 2.3e-05)
* secondary, significantly worse: longest stall s vs bola: +0.671 (p 2.1e-06)
* secondary, significantly worse: longest stall s vs festive: +0.826 (p 4.4e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +1.685 (p 8.9e-28)
* secondary, significantly worse: switches vs hlsjs: +6.922 (p 5.5e-89)
* secondary, significantly worse: switches vs festive: +5.795 (p 1.3e-89)
* secondary, significantly worse: switches vs robustmpc: +1.537 (p 9.8e-18)
* secondary, significantly worse: switches vs pensieve_v12: +0.434 (p 0.0027)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.829 (p 1.3e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.139 (p 2.1e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.432 (p 3e-89)
* secondary, significantly worse: smoothness penalty vs festive: +0.529 (p 9.2e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.154 (p 6.8e-35)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.157 (p 3.9e-39)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.171 (p 2.2e-43)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.037 (p 2.1e-20)
* secondary, significantly worse: oscillations vs hlsjs: +2.622 (p 2.7e-76)
* secondary, significantly worse: oscillations vs festive: +2.551 (p 4.2e-77)
* secondary, significantly worse: oscillations vs robustmpc: +1.554 (p 2e-39)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.403 (p 3.9e-34)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.924 (p 6.8e-34)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.149 (p 3.5e-37)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.074 (p 6.3e-13)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.138 (p 1e-38)
* secondary, worse mean (n.s.): stall events vs bola: +0.019 (p 0.23)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.018 (p 0.42)

### irish4g / t15_ff1: failed checks

* mean easy vs bba0: tie (+0.215, p 0.42)
* per-session easy vs bba0: won 18/26, median +0.310, p 0.34
* scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.302
* scenario ireland_4g:static_A per-session vs bola: won 22/50, median -0.029
* scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.214
* scenario ireland_4g:pedestrian_B: 9.093 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.626 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.790 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.352 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.554 (p 0.013)
* secondary, significantly worse: rebuffer s vs festive: +0.457 (p 0.023)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.634 (p 0.0031)
* secondary, significantly worse: sessions with a stall vs bola: +0.046 (p 0.01)
* secondary, significantly worse: sessions with a stall vs festive: +0.120 (p 1.3e-09)
* secondary, significantly worse: longest stall s vs bola: +0.696 (p 3.4e-05)
* secondary, significantly worse: longest stall s vs festive: +0.851 (p 8.3e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +1.400 (p 1.7e-20)
* secondary, significantly worse: switches vs hlsjs: +6.637 (p 9.9e-90)
* secondary, significantly worse: switches vs festive: +5.510 (p 9.9e-90)
* secondary, significantly worse: switches vs robustmpc: +1.253 (p 8e-12)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.544 (p 0.00031)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.111 (p 4.5e-23)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.405 (p 1e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.502 (p 1.4e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.126 (p 6.2e-30)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.130 (p 6.1e-34)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.144 (p 3.7e-35)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.829 (p 1.7e-15)
* secondary, significantly worse: oscillations vs hlsjs: +2.414 (p 4.3e-77)
* secondary, significantly worse: oscillations vs festive: +2.342 (p 4.3e-78)
* secondary, significantly worse: oscillations vs robustmpc: +1.346 (p 5.5e-33)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.521 (p 5.5e-61)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.101 (p 3.6e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.042 (p 2.6e-43)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.036 (p 0.016)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.121 (p 6.2e-32)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.045 (p 8.3e-06)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.109 (p 1.4e-33)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.042 (p 0.18)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.032 (p 0.076)
* secondary, worse mean (n.s.): switches vs pensieve_v12: +0.149 (p 0.12)

### irish4g / t15_sf15: failed checks

* mean easy vs bba0: tie (+0.556, p 0.071)
* per-session easy vs bba0: won 19/26, median +0.592, p 0.089
* mean hard vs bola: tie (+0.247, p 0.11)
* per-session hard vs bola: won 114/241, median -0.018, p 0.13
* scenario ireland_4g:bus_A per-session vs bola: won 5/17, median -0.261
* scenario ireland_4g:static_A per-session vs bola: won 16/50, median -0.150
* scenario ireland_4g:train_B per-session vs bola: won 7/18, median -0.197
* scenario ireland_4g:bus_A: 2.523 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.736 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.237 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.519 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.923 (p 6.5e-06)
* secondary, significantly worse: rebuffer s vs festive: +0.825 (p 0.00025)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.002 (p 1.2e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.102 (p 0.0011)
* secondary, significantly worse: sessions with a stall vs bola: +0.081 (p 4.6e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.156 (p 5.1e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.068 (p 0.00048)
* secondary, significantly worse: longest stall s vs bola: +1.033 (p 5e-08)
* secondary, significantly worse: longest stall s vs festive: +1.188 (p 5.5e-07)
* secondary, significantly worse: longest stall s vs robustmpc: +0.282 (p 5.6e-15)
* secondary, significantly worse: switches vs dashjs_throughput: +1.336 (p 1e-20)
* secondary, significantly worse: switches vs hlsjs: +6.573 (p 1e-88)
* secondary, significantly worse: switches vs festive: +5.446 (p 1.9e-88)
* secondary, significantly worse: switches vs robustmpc: +1.188 (p 7.1e-12)
* secondary, significantly worse: switches vs pensieve_ctrl13: +0.480 (p 0.00054)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.133 (p 5.7e-25)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.426 (p 1e-88)
* secondary, significantly worse: smoothness penalty vs festive: +0.523 (p 2.1e-94)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.148 (p 9.5e-31)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.151 (p 3.1e-39)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.165 (p 2.3e-43)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.717 (p 2.3e-12)
* secondary, significantly worse: oscillations vs hlsjs: +2.302 (p 8.5e-73)
* secondary, significantly worse: oscillations vs festive: +2.231 (p 3e-74)
* secondary, significantly worse: oscillations vs robustmpc: +1.234 (p 6.8e-31)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.284 (p 3.4e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.806 (p 6.6e-27)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.148 (p 1.5e-38)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.072 (p 1.5e-13)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.136 (p 1.2e-39)
* secondary, worse mean (n.s.): stall events vs bola: +0.044 (p 0.057)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.025 (p 0.21)
* secondary, worse mean (n.s.): switches vs pensieve_v12: +0.085 (p 0.24)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs bba0: -0.017 (p 0.43)
* secondary, worse mean (n.s.): log QoE vs bola: -0.010 (p 0.63)

### irish4g / t2_fas: failed checks

* mean easy vs bba0: tie (-0.036, p 0.93)
* per-session easy vs bba0: won 15/26, median +0.347, p 0.85
* mean hard vs bola: tie (+0.069, p 0.67)
* per-session hard vs bola: won 95/241, median -0.161, p 0.097
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 7/18, median -0.449
* scenario ireland_4g:car_A per-session vs bola: won 117/236, median -0.052
* scenario ireland_4g:bus_A per-session vs bola: won 3/17, median -0.555
* scenario ireland_4g:static_A per-session vs bola: won 15/50, median -0.134
* scenario ireland_4g:static_A per-session vs robustmpc: won 23/50, median -0.017
* scenario ireland_4g:train_B per-session vs bola: won 6/18, median -0.231
* scenario ireland_4g:pedestrian_A per-session vs bola: won 51/114, median -0.134
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.035
* scenario ireland_4g:pedestrian_B: 8.774 vs best competitor 9.200
* scenario ireland_4g:bus_A: 2.127 vs best competitor 2.701
* scenario ireland_4g:static_A: 1.519 vs best competitor 1.853
* scenario ireland_4g:train_B: 0.195 vs best competitor 0.596
* scenario ireland_4g:train_A: -5.616 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +0.145 (p 0.041)
* secondary, significantly worse: rebuffer s vs festive: +0.047 (p 0.022)
* secondary, significantly worse: sessions with a stall vs bola: +0.078 (p 0.00012)
* secondary, significantly worse: sessions with a stall vs festive: +0.153 (p 1.2e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.064 (p 0.0011)
* secondary, significantly worse: longest stall s vs bola: +0.410 (p 0.00068)
* secondary, significantly worse: longest stall s vs festive: +0.565 (p 0.00011)
* secondary, significantly worse: switches vs hlsjs: +5.119 (p 9.5e-86)
* secondary, significantly worse: switches vs festive: +3.992 (p 7e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.318 (p 2.6e-84)
* secondary, significantly worse: smoothness penalty vs festive: +0.416 (p 3.9e-86)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.040 (p 0.024)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.043 (p 0.0018)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.057 (p 4e-05)
* secondary, significantly worse: oscillations vs hlsjs: +1.732 (p 6.7e-60)
* secondary, significantly worse: oscillations vs festive: +1.661 (p 2.1e-60)
* secondary, significantly worse: oscillations vs robustmpc: +0.664 (p 1.8e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.962 (p 1.3e-63)
* secondary, significantly worse: bitrate Mb/s vs bola: -0.029 (p 0.022)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.543 (p 1.7e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -1.483 (p 4.8e-50)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.082 (p 0.0003)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.478 (p 0.0097)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.320 (p 1.9e-64)
* secondary, significantly worse: P.1203 O46 MOS vs bola: -0.244 (p 1.7e-44)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.308 (p 1.1e-64)
* secondary, significantly worse: P.1203 O46 MOS vs bba0: -0.189 (p 2.2e-12)
* secondary, significantly worse: P.1203 O46 MOS vs robustmpc: -0.161 (p 1.9e-31)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.088 (p 2.8e-17)
* secondary, significantly worse: log QoE vs bola: -0.118 (p 1.4e-13)
* secondary, significantly worse: log QoE vs dashjs_dynamic: -0.030 (p 0.00098)
* secondary, significantly worse: log QoE vs robustmpc: -0.066 (p 5.1e-06)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.224 (p 0.052)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.049 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.022 (p 0.28)
* secondary, worse mean (n.s.): smoothness penalty vs dashjs_throughput: +0.025 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs dashjs_throughput: +0.147 (p 0.54)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs hlsjs: -0.036 (p 0.17)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| t1 | 3.248 | 14.393 | 3.742 | 0.978 | 11/14 | 3 | 17 | 8 |
| t15 | 3.194 | 14.362 | 3.723 | 0.851 | 11/14 | 6 | 17 | 7 |
| t2 | 3.118 | 14.266 | 3.680 | 0.713 | 9/14 | 10 | 16 | 7 |
| t15_s0 | 3.180 | 14.362 | 3.714 | 0.827 | 11/14 | 6 | 17 | 8 |
| t15_fas | 3.187 | 14.362 | 3.733 | 0.810 | 10/14 | 7 | 16 | 7 |
| t15_s0_fas | 3.164 | 14.362 | 3.728 | 0.750 | 11/14 | 6 | 18 | 7 |
| t15_ff1 | 3.119 | 14.269 | 3.648 | 0.779 | 11/14 | 7 | 16 | 7 |
| t15_sf15 | 3.174 | 14.362 | 3.710 | 0.815 | 10/14 | 10 | 17 | 8 |
| t2_fas | 3.076 | 14.266 | 3.639 | 0.665 | 9/14 | 10 | 17 | 10 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | t1 | t15 | t2 | t15_s0 | t15_fas | t15_s0_fas | t15_ff1 | t15_sf15 | t2_fas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 3.189 | 3.184 | 3.048 | 3.184 | 3.084 | 3.090 | 3.150 | 3.145 | 3.032 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.692 | 0.689 | 0.664 | 0.678 | 0.664 | 0.657 | 0.668 | 0.699 | 0.644 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.291 | 0.291 | 0.273 | 0.291 | 0.291 | 0.291 | 0.284 | 0.291 | 0.273 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.399 | 3.393 | 3.318 | 3.450 | 3.352 | 3.370 | 3.438 | 3.339 | 3.317 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.273 | 8.907 | 8.637 | 8.969 | 8.734 | 8.879 | 8.927 | 8.689 | 8.491 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.343 | 0.322 | 0.299 | 0.327 | 0.313 | 0.319 | 0.325 | 0.317 | 0.289 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.682 | 3.384 | 3.228 | 3.422 | 3.277 | 3.391 | 3.398 | 3.228 | 3.131 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.278 | 5.201 | 5.058 | 5.193 | 5.153 | 5.137 | 5.119 | 5.163 | 5.001 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.632 | 2.610 | 2.562 | 2.607 | 2.606 | 2.601 | 2.610 | 2.602 | 2.551 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.336 | -0.388 | -0.369 | -0.401 | -0.325 | -0.352 | -0.439 | -0.381 | -0.400 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.626 | 1.610 | 1.578 | 1.605 | 1.603 | 1.594 | 1.603 | 1.584 | 1.564 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.905 | 2.872 | 2.819 | 2.853 | 2.874 | 2.845 | 2.794 | 2.857 | 2.787 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.219 | 2.228 | 2.221 | 2.200 | 2.248 | 2.208 | 2.144 | 2.223 | 2.208 |

### v3pool / E: failed checks

* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:train: 8.762 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.083 (p 0.00078)
* secondary, significantly worse: sessions with a stall vs pensieve_ctrl13: +0.052 (p 0.026)
* secondary, significantly worse: switches vs dashjs_throughput: +3.713 (p 4e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.131 (p 0.0024)
* secondary, significantly worse: switches vs hlsjs: +7.059 (p 5.5e-40)
* secondary, significantly worse: switches vs festive: +5.785 (p 1.9e-42)
* secondary, significantly worse: switches vs robustmpc: +3.076 (p 2.1e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.201 (p 4.7e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.131 (p 6.8e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.248 (p 5.6e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.318 (p 7.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.135 (p 2.1e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.072 (p 1.3e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.405 (p 2.5e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.578 (p 1.8e-38)
* secondary, significantly worse: oscillations vs festive: +3.453 (p 3e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.564 (p 2.4e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.130 (p 0.00011)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.006 (p 1)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.351 (p 0.5)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.083 (p 0.096)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.44)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.25)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.43)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.000 (p 0.58)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.196 (p 1)
* secondary, worse mean (n.s.): switches vs bola: +0.218 (p 0.31)
* secondary, worse mean (n.s.): oscillations vs bola: +0.104 (p 0.34)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.291 (p 0.15)

### v3pool / t1: failed checks

* scenario norway_3g:train: -1.492 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.409 vs best competitor 11.464
* scenario belgium_4g:train: 8.077 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.052 (p 0.038)
* secondary, significantly worse: switches vs dashjs_throughput: +3.734 (p 1.8e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.152 (p 0.0014)
* secondary, significantly worse: switches vs hlsjs: +7.080 (p 1.3e-40)
* secondary, significantly worse: switches vs festive: +5.806 (p 4.7e-43)
* secondary, significantly worse: switches vs robustmpc: +3.097 (p 1.3e-22)
* secondary, significantly worse: switches vs pensieve_v12: +1.221 (p 6.8e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.117 (p 2.3e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.234 (p 7.9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.304 (p 1.2e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.121 (p 9.2e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.058 (p 4.8e-15)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.412 (p 9.2e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.585 (p 1.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.460 (p 1.8e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.571 (p 1.8e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.284 (p 3.6e-11)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.216 (p 0.79)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.024 (p 0.54)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.003 (p 0.94)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.021 (p 0.41)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.131 (p 0.55)
* secondary, worse mean (n.s.): switches vs bola: +0.239 (p 0.28)
* secondary, worse mean (n.s.): oscillations vs bola: +0.111 (p 0.28)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.298 (p 0.11)

### v3pool / t15: failed checks

* mean easy vs hlsjs: tie (+1.487, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.334, p 0.062)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* scenario norway_3g:train: -1.505 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.287 vs best competitor 11.464
* scenario belgium_4g:train: 8.149 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.052 (p 0.038)
* secondary, significantly worse: switches vs dashjs_throughput: +3.367 (p 5.3e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.785 (p 0.023)
* secondary, significantly worse: switches vs hlsjs: +6.713 (p 3.5e-40)
* secondary, significantly worse: switches vs festive: +5.439 (p 2.8e-42)
* secondary, significantly worse: switches vs robustmpc: +2.730 (p 5.3e-19)
* secondary, significantly worse: switches vs pensieve_v12: +0.855 (p 0.0013)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.096 (p 4.6e-26)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.213 (p 6.9e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.283 (p 3.6e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.100 (p 7.2e-20)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.037 (p 2.3e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.114 (p 6.1e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.287 (p 7.8e-38)
* secondary, significantly worse: oscillations vs festive: +3.163 (p 1.3e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.273 (p 4.6e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.361 (p 5.5e-13)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.211 (p 0.83)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.021 (p 0.61)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.003 (p 0.94)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.021 (p 0.41)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.125 (p 0.52)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.025 (p 0.83)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.013 (p 0.86)

### v3pool / t2: failed checks

* mean easy vs bba0: tie (+0.696, p 0.067)
* mean easy vs hlsjs: tie (+1.390, p 0.067)
* per-session easy vs hlsjs: won 7/11, median +0.282, p 0.1
* mean easy vs pensieve_ctrl13: tie (+0.238, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.521 vs best competitor -1.244
* scenario norway_3g:ferry: -2.008 vs best competitor -2.003
* scenario belgium_4g:bicycle: 11.057 vs best competitor 11.464
* scenario belgium_4g:foot: 12.448 vs best competitor 12.498
* scenario belgium_4g:train: 7.583 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.097 (p 3.6e-22)
* secondary, significantly worse: switches vs hlsjs: +6.443 (p 1.7e-39)
* secondary, significantly worse: switches vs festive: +5.170 (p 3e-41)
* secondary, significantly worse: switches vs robustmpc: +2.460 (p 1.8e-15)
* secondary, significantly worse: switches vs pensieve_v12: +0.585 (p 0.024)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.073 (p 1e-19)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.190 (p 1e-39)
* secondary, significantly worse: smoothness penalty vs festive: +0.260 (p 1.9e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.076 (p 2.1e-15)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.014 (p 1.4e-08)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.958 (p 5e-19)
* secondary, significantly worse: oscillations vs hlsjs: +3.131 (p 6.5e-37)
* secondary, significantly worse: oscillations vs festive: +3.007 (p 1.7e-36)
* secondary, significantly worse: oscillations vs robustmpc: +2.118 (p 2.3e-24)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.168 (p 0.0067)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.504 (p 2e-17)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.076 (p 0.38)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.035 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.003 (p 0.93)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.050 (p 0.28)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.516 (p 0.1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.061 (p 0.13)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.041 (p 0.72)

### v3pool / t15_s0: failed checks

* mean easy vs hlsjs: tie (+1.487, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.334, p 0.062)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* scenario norway_3g:train: -1.508 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.287 vs best competitor 11.464
* scenario belgium_4g:train: 8.149 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.052 (p 0.039)
* secondary, significantly worse: switches vs dashjs_throughput: +3.429 (p 1.3e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.848 (p 0.015)
* secondary, significantly worse: switches vs hlsjs: +6.775 (p 3.5e-40)
* secondary, significantly worse: switches vs festive: +5.502 (p 3.5e-42)
* secondary, significantly worse: switches vs robustmpc: +2.792 (p 2.3e-19)
* secondary, significantly worse: switches vs pensieve_v12: +0.917 (p 0.00055)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.101 (p 1e-26)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.218 (p 6.9e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.288 (p 3.6e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.104 (p 6.6e-20)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.042 (p 1.8e-13)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.152 (p 1.9e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.325 (p 7.9e-38)
* secondary, significantly worse: oscillations vs festive: +3.201 (p 9.3e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.311 (p 2.5e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.369 (p 3.7e-13)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.212 (p 0.85)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.010 (p 0.73)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.003 (p 0.93)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.021 (p 0.41)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.182 (p 0.71)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.038 (p 0.43)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.033 (p 0.72)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.016 (p 0.62)

### v3pool / t15_fas: failed checks

* mean easy vs hlsjs: tie (+1.487, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.334, p 0.062)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* scenario norway_3g:train: -1.436 vs best competitor -1.244
* scenario norway_3g:ferry: -2.005 vs best competitor -2.003
* scenario belgium_4g:bicycle: 11.402 vs best competitor 11.464
* scenario belgium_4g:train: 8.098 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.052 (p 0.038)
* secondary, significantly worse: switches vs dashjs_throughput: +3.194 (p 1e-25)
* secondary, significantly worse: switches vs hlsjs: +6.540 (p 5.6e-40)
* secondary, significantly worse: switches vs festive: +5.266 (p 6.7e-42)
* secondary, significantly worse: switches vs robustmpc: +2.557 (p 2.1e-17)
* secondary, significantly worse: switches vs pensieve_v12: +0.682 (p 0.0086)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.087 (p 9.3e-26)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.204 (p 8.5e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.274 (p 3.6e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.091 (p 5.6e-18)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.028 (p 9.3e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.007 (p 5.7e-22)
* secondary, significantly worse: oscillations vs hlsjs: +3.180 (p 8.5e-38)
* secondary, significantly worse: oscillations vs festive: +3.055 (p 1.4e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.166 (p 1.9e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.409 (p 6.6e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.112 (p 0.53)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.003 (p 0.95)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.021 (p 0.41)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.084 (p 0.35)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.612 (p 0.062)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.073 (p 0.054)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.017 (p 0.69)

### v3pool / t15_s0_fas: failed checks

* mean easy vs hlsjs: tie (+1.487, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.334, p 0.062)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* scenario norway_3g:train: -1.441 vs best competitor -1.244
* scenario norway_3g:ferry: -2.007 vs best competitor -2.003
* scenario belgium_4g:train: 8.075 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.052 (p 0.038)
* secondary, significantly worse: switches vs dashjs_throughput: +3.339 (p 2.4e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.758 (p 0.027)
* secondary, significantly worse: switches vs hlsjs: +6.685 (p 3.8e-40)
* secondary, significantly worse: switches vs festive: +5.412 (p 3.7e-42)
* secondary, significantly worse: switches vs robustmpc: +2.702 (p 5.8e-19)
* secondary, significantly worse: switches vs pensieve_v12: +0.827 (p 0.0016)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.093 (p 4.5e-27)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.210 (p 8.3e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.280 (p 3.6e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.096 (p 4.4e-19)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.033 (p 5.7e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.121 (p 2.1e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.294 (p 9.8e-38)
* secondary, significantly worse: oscillations vs festive: +3.170 (p 1.6e-37)
* secondary, significantly worse: oscillations vs robustmpc: +2.280 (p 1.7e-27)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.089 (p 0.028)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.425 (p 3.8e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.118 (p 0.5)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.003 (p 0.94)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.021 (p 0.41)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.102 (p 0.31)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.007 (p 0.48)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.022 (p 0.49)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.002 (p 0.58)

### v3pool / t15_ff1: failed checks

* mean easy vs hlsjs: tie (+1.394, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.241, p 0.16)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.265, p 0.054
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.116
* scenario norway_3g:train: -1.505 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.160 vs best competitor 11.464
* scenario belgium_4g:train: 7.778 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.388 (p 2.3e-27)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.806 (p 0.026)
* secondary, significantly worse: switches vs hlsjs: +6.734 (p 1.3e-40)
* secondary, significantly worse: switches vs festive: +5.460 (p 8.4e-43)
* secondary, significantly worse: switches vs robustmpc: +2.751 (p 1.5e-19)
* secondary, significantly worse: switches vs pensieve_v12: +0.875 (p 0.00075)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.099 (p 5.5e-26)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.216 (p 3.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.286 (p 2.5e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.103 (p 2.4e-23)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.040 (p 5.7e-13)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.128 (p 9.9e-23)
* secondary, significantly worse: oscillations vs hlsjs: +3.301 (p 2e-38)
* secondary, significantly worse: oscillations vs festive: +3.176 (p 4.7e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.287 (p 2.3e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.443 (p 7.6e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.178 (p 0.71)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.045 (p 0.073)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.014 (p 0.61)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.170 (p 0.51)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.014 (p 0.47)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.107 (p 0.054)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.013 (p 0.88)

### v3pool / t15_sf15: failed checks

* mean easy vs hlsjs: tie (+1.487, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.334, p 0.062)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.023
* scenario norway_3g:bus per-session vs bola: won 3/11, median -0.161
* scenario norway_3g:bus per-session vs festive: won 4/11, median -0.012
* scenario norway_3g:ferry per-session vs bola: won 10/21, median -0.014
* scenario norway_3g:train: -1.582 vs best competitor -1.244
* scenario norway_3g:car: 0.404 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.287 vs best competitor 11.464
* scenario belgium_4g:train: 8.149 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.052 (p 0.038)
* secondary, significantly worse: switches vs dashjs_throughput: +3.149 (p 2.5e-25)
* secondary, significantly worse: switches vs hlsjs: +6.495 (p 7.9e-40)
* secondary, significantly worse: switches vs festive: +5.221 (p 5.6e-41)
* secondary, significantly worse: switches vs robustmpc: +2.512 (p 5.9e-17)
* secondary, significantly worse: switches vs pensieve_v12: +0.637 (p 0.015)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.091 (p 2e-24)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.208 (p 1.8e-39)
* secondary, significantly worse: smoothness penalty vs festive: +0.278 (p 6.8e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.094 (p 3.4e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.032 (p 2.8e-11)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.958 (p 3.5e-21)
* secondary, significantly worse: oscillations vs hlsjs: +3.131 (p 5.9e-37)
* secondary, significantly worse: oscillations vs festive: +3.007 (p 1.6e-36)
* secondary, significantly worse: oscillations vs robustmpc: +2.118 (p 5.4e-25)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.063 (p 0.011)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.399 (p 1e-13)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.173 (p 0.72)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.031 (p 0.51)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.003 (p 0.94)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.021 (p 0.43)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.071 (p 0.45)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.567 (p 0.078)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.022 (p 0.18)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.001 (p 1)

### v3pool / t2_fas: failed checks

* mean easy vs bba0: tie (+0.696, p 0.067)
* mean easy vs hlsjs: tie (+1.390, p 0.067)
* per-session easy vs hlsjs: won 7/11, median +0.282, p 0.1
* mean easy vs pensieve_ctrl13: tie (+0.238, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.080
* scenario norway_3g:train: -1.456 vs best competitor -1.244
* scenario norway_3g:ferry: -2.030 vs best competitor -2.003
* scenario belgium_4g:bicycle: 10.984 vs best competitor 11.464
* scenario belgium_4g:foot: 12.456 vs best competitor 12.498
* scenario belgium_4g:train: 7.476 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +2.952 (p 1.1e-20)
* secondary, significantly worse: switches vs hlsjs: +6.298 (p 2.7e-39)
* secondary, significantly worse: switches vs festive: +5.024 (p 6.5e-41)
* secondary, significantly worse: switches vs robustmpc: +2.315 (p 2.3e-14)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.063 (p 2e-18)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.180 (p 1.2e-39)
* secondary, significantly worse: smoothness penalty vs festive: +0.250 (p 2e-45)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.067 (p 6.3e-14)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.004 (p 6.5e-08)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.862 (p 3.4e-18)
* secondary, significantly worse: oscillations vs hlsjs: +3.035 (p 1.7e-36)
* secondary, significantly worse: oscillations vs festive: +2.910 (p 4.2e-36)
* secondary, significantly worse: oscillations vs robustmpc: +2.021 (p 1.6e-23)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.225 (p 3.6e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.561 (p 7.4e-19)
* secondary, significantly worse: bitrate Mb/s vs pensieve_v12: -0.006 (p 6.8e-13)
* secondary, significantly worse: bitrate Mb/s vs pensieve_ctrl13: -0.022 (p 1.8e-10)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.060 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.035 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.003 (p 0.92)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.049 (p 0.21)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.370 (p 0.19)
* secondary, worse mean (n.s.): switches vs pensieve_v12: +0.439 (p 0.078)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.073 (p 0.065)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.052 (p 0.54)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.000 (p 0.84)
* secondary, worse mean (n.s.): log QoE vs bola: -0.002 (p 0.81)
