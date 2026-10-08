# v4 development run v4_d11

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
| w_sf2_ff1 | 12.184 | 4.786 | 1.208 | 3.734 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| s1_ff15 | 11.991 | 4.739 | 1.182 | 3.688 |
| w_sf2_ff15 | 12.046 | 4.718 | 1.172 | 3.675 |
| w_sf25_ff15 | 12.047 | 4.713 | 1.178 | 3.674 |
| w_sf2_ff075 | 12.285 | 4.867 | 1.175 | 3.772 |
| w_sf3_ff1 | 12.189 | 4.782 | 1.220 | 3.736 |
| w_sf2_ff1_s0 | 12.178 | 4.834 | 1.253 | 3.778 |
| w_sf2_ff1_fas | 12.180 | 4.776 | 1.207 | 3.727 |
| w_sf2_ff1_s0_fas | 12.180 | 4.810 | **1.277** | 3.773 |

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
| w_sf2_ff1 | 14.502 | 14.214 | 11.637 | 12.100 | 0.346 | -1.494 | 6.312 | -1.922 | -5.850 | 0.637 | 11.270 | 12.962 | 7.873 | -0.912 | 14.777 | 9.696 | 7.118 | 9.230 | 4.100 | 2.950 | 2.048 | -0.358 | 3.372 | -5.015 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| s1_ff15 | 14.284 | 14.190 | 11.431 | 11.835 | 0.705 | -1.408 | 6.082 | -1.991 | -5.907 | 0.508 | 11.402 | 12.654 | 6.815 | -0.865 | 14.639 | 9.440 | 6.970 | 8.988 | 4.133 | 2.840 | 2.007 | -0.150 | 3.325 | -4.866 |
| w_sf2_ff15 | 14.427 | 14.190 | 11.769 | 11.884 | 0.346 | -1.494 | 6.124 | -1.922 | -5.850 | 0.637 | 11.400 | 12.767 | 6.982 | -0.912 | 14.639 | 9.504 | 7.001 | 9.014 | 4.091 | 2.877 | 2.046 | -0.138 | 3.304 | -5.016 |
| w_sf25_ff15 | 14.427 | 14.196 | 11.769 | 11.887 | 0.542 | -1.478 | 6.138 | -1.864 | -5.850 | 0.676 | 11.400 | 12.767 | 6.982 | -0.911 | 14.639 | 9.504 | 7.013 | 9.023 | 4.066 | 2.924 | 2.077 | -0.118 | 3.291 | -5.049 |
| w_sf2_ff075 | 14.522 | 14.214 | 11.657 | 12.174 | 0.346 | -1.494 | 6.372 | -1.922 | -5.850 | 0.637 | 11.380 | 12.686 | 8.091 | -0.912 | 14.807 | 9.882 | 7.300 | 9.399 | 4.201 | 2.934 | 2.051 | -0.554 | 3.362 | -5.219 |
| w_sf3_ff1 | 14.502 | 14.243 | 11.637 | 12.108 | 0.566 | -1.478 | 6.338 | -1.872 | -5.850 | 0.668 | 11.270 | 12.962 | 7.943 | -0.911 | 14.777 | 9.698 | 7.148 | 9.231 | 4.076 | 3.013 | 2.119 | -0.415 | 3.358 | -5.024 |
| w_sf2_ff1_s0 | 14.502 | 14.214 | 11.637 | 12.096 | 0.346 | -1.502 | 6.223 | -1.933 | -5.850 | 0.637 | 11.188 | 12.956 | 7.873 | -0.912 | 14.777 | 9.682 | 7.107 | 9.181 | 4.221 | 2.925 | 2.044 | -0.177 | 3.477 | -4.921 |
| w_sf2_ff1_fas | 14.502 | 14.214 | 11.627 | 12.073 | 0.346 | -1.506 | 6.317 | -1.940 | -5.855 | 0.637 | 11.499 | 12.962 | 7.822 | -0.912 | 14.777 | 9.688 | 7.118 | 9.131 | 4.112 | 2.896 | 2.048 | -0.295 | 3.365 | -4.997 |
| w_sf2_ff1_s0_fas | 14.502 | 14.214 | 11.627 | 12.014 | 0.344 | -1.487 | 6.220 | -1.944 | -5.859 | 0.637 | 11.688 | 12.956 | 7.810 | -0.914 | 14.777 | 9.688 | 7.106 | 9.034 | 4.225 | 2.837 | 2.043 | 0.336 | 3.456 | -4.846 |

w_sf2_ff1: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
s1_ff15: above the best competitor in 18/24 scenarios (not in: norway_3g:train, norway_3g:metro, norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
w_sf2_ff15: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
w_sf25_ff15: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
w_sf2_ff075: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
w_sf3_ff1: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
w_sf2_ff1_s0: above the best competitor in 20/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
w_sf2_ff1_fas: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
w_sf2_ff1_s0_fas: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)

## w_sf2_ff1 minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.697 | [+1.555, +1.848] | 765/879 | 3.7e-88 | 1.7e-117 | BETTER |
| pooled | bola | +0.873 | [+0.708, +1.021] | 657/879 | 4e-26 | 2.9e-64 | BETTER |
| pooled | dashjs_dynamic | +2.177 | [+2.002, +2.347] | 816/879 | 6.4e-102 | 1.2e-127 | BETTER |
| pooled | bba0 | +9.229 | [+8.335, +10.155] | 738/879 | 3e-72 | 2.5e-104 | BETTER |
| pooled | hlsjs | +3.915 | [+3.390, +4.468] | 726/879 | 9.2e-41 | 6.3e-99 | BETTER |
| pooled | festive | +4.723 | [+4.332, +5.103] | 767/879 | 1.3e-97 | 2e-110 | BETTER |
| pooled | robustmpc | +0.850 | [+0.685, +0.994] | 737/879 | 6.5e-25 | 1.5e-82 | BETTER |
| pooled | pensieve_v12 | +1.685 | [+1.416, +1.982] | 709/879 | 2e-28 | 6.6e-67 | BETTER |
| pooled | pensieve_ctrl13 | +1.728 | [+1.439, +2.027] | 713/879 | 2e-28 | 5.2e-65 | BETTER |
| easy | dashjs_throughput | +1.260 | [+0.937, +1.582] | 33/37 | 5e-09 | 5.4e-09 | BETTER |
| easy | bola | +2.164 | [+1.714, +2.645] | 37/37 | 8.5e-11 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.645 | [+2.141, +3.157] | 36/37 | 4.6e-12 | 5.6e-11 | BETTER |
| easy | bba0 | +0.682 | [+0.318, +1.057] | 30/37 | 0.0011 | 0.0013 | BETTER |
| easy | hlsjs | +2.370 | [+1.525, +3.282] | 28/37 | 1.1e-05 | 2e-05 | BETTER |
| easy | festive | +11.946 | [+10.898, +12.928] | 37/37 | 2.1e-22 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.665 | [+1.326, +2.016] | 36/37 | 3.4e-11 | 9e-11 | BETTER |
| easy | pensieve_v12 | +1.719 | [+0.870, +2.716] | 35/37 | 0.0011 | 4.7e-06 | BETTER |
| easy | pensieve_ctrl13 | +1.572 | [+0.752, +2.516] | 33/37 | 0.0015 | 0.00011 | BETTER |
| medium | dashjs_throughput | +1.697 | [+1.520, +1.892] | 439/507 | 1.1e-54 | 7.5e-67 | BETTER |
| medium | bola | +0.979 | [+0.740, +1.176] | 387/507 | 6.7e-17 | 1.1e-40 | BETTER |
| medium | dashjs_dynamic | +2.296 | [+2.045, +2.525] | 474/507 | 3.1e-59 | 5.4e-75 | BETTER |
| medium | bba0 | +9.569 | [+8.381, +10.821] | 421/507 | 1.3e-43 | 3.4e-60 | BETTER |
| medium | hlsjs | +3.964 | [+3.318, +4.638] | 411/507 | 1.4e-27 | 1.9e-55 | BETTER |
| medium | festive | +5.355 | [+4.826, +5.874] | 441/507 | 5.5e-67 | 2.1e-65 | BETTER |
| medium | robustmpc | +0.856 | [+0.622, +1.051] | 424/507 | 3.9e-14 | 2.8e-46 | BETTER |
| medium | pensieve_v12 | +1.797 | [+1.401, +2.220] | 390/507 | 1.9e-16 | 5.6e-34 | BETTER |
| medium | pensieve_ctrl13 | +1.806 | [+1.408, +2.227] | 392/507 | 1e-16 | 4.4e-31 | BETTER |
| hard | dashjs_throughput | +1.747 | [+1.487, +2.013] | 293/335 | 2.5e-31 | 1.7e-47 | BETTER |
| hard | bola | +0.571 | [+0.344, +0.787] | 233/335 | 1.1e-06 | 3e-18 | BETTER |
| hard | dashjs_dynamic | +1.946 | [+1.687, +2.204] | 306/335 | 2.5e-37 | 5.8e-49 | BETTER |
| hard | bba0 | +9.659 | [+8.212, +11.148] | 287/335 | 3e-30 | 6.4e-44 | BETTER |
| hard | hlsjs | +4.012 | [+3.083, +5.100] | 287/335 | 4.8e-14 | 1.9e-41 | BETTER |
| hard | festive | +2.967 | [+2.437, +3.496] | 289/335 | 2.2e-23 | 3.2e-40 | BETTER |
| hard | robustmpc | +0.751 | [+0.495, +0.970] | 277/335 | 5.4e-09 | 2e-32 | BETTER |
| hard | pensieve_v12 | +1.513 | [+1.112, +1.937] | 284/335 | 3.5e-12 | 1.3e-30 | BETTER |
| hard | pensieve_ctrl13 | +1.627 | [+1.179, +2.078] | 288/335 | 8.7e-12 | 9.5e-33 | BETTER |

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
| w_sf2_ff1 | 3.734 | 2.421 | -1.716 | -11.222 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| s1_ff15 | 3.688 | 2.444 | -1.540 | -11.013 |
| w_sf2_ff15 | 3.675 | 2.462 | -1.692 | -11.227 |
| w_sf25_ff15 | 3.674 | 2.513 | -1.716 | -11.258 |
| w_sf2_ff075 | 3.772 | 2.421 | -1.798 | -11.436 |
| w_sf3_ff1 | 3.736 | 2.458 | -1.759 | -11.243 |
| w_sf2_ff1_s0 | 3.778 | 2.462 | -1.716 | -10.648 |
| w_sf2_ff1_fas | 3.727 | 2.447 | -1.699 | -11.208 |
| w_sf2_ff1_s0_fas | 3.773 | 2.462 | -1.735 | -10.572 |

w_sf2_ff1 CVaR10 minus each competitor's: dashjs_throughput +3.782, bola -0.263, dashjs_dynamic +3.084, bba0 +36.845, hlsjs +13.167, festive +1.022, robustmpc -0.843, pensieve_v12 +4.335, pensieve_ctrl13 +4.866

## Every benchmark metric, pooled (mean per session; last columns: w_sf2_ff1 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | w_sf2_ff1 | E | s1_ff15 | w_sf2_ff15 | w_sf25_ff15 | w_sf2_ff075 | w_sf3_ff1 | w_sf2_ff1_s0 | w_sf2_ff1_fas | w_sf2_ff1_s0_fas | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.734 | 3.785 | 3.688 | 3.675 | 3.674 | 3.772 | 3.736 | 3.778 | 3.727 | 3.773 | +0.850 | 6.6e-83 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 5.181 | 5.497 | 5.033 | 5.070 | 5.078 | 5.272 | 5.199 | 5.169 | 5.159 | 5.136 | +0.892 | 3.9e-105 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -0.473 | -1.189 | -0.219 | -0.378 | -0.404 | -0.588 | -0.514 | -0.264 | -0.432 | -0.187 | +0.727 | 5.2e-52 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.069 | 2.073 | 2.055 | 2.067 | 2.071 | 2.067 | 2.076 | 2.070 | 2.064 | 2.061 | +0.120 | 2.7e-56 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.611 | 8.862 | 8.543 | 8.578 | 8.626 | 8.617 | 8.712 | 8.589 | 8.573 | 8.541 | +0.848 | 4.6e-92 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.904 | 2.916 | 2.907 | 2.911 | 2.918 | 2.891 | 2.916 | 2.897 | 2.899 | 2.891 | +0.130 | 3.8e-70 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.267 | 6.741 | 6.109 | 6.165 | 6.182 | 6.385 | 6.300 | 6.241 | 6.241 | 6.204 | +1.099 | 2.6e-134 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.583 | 0.641 | 0.558 | 0.578 | 0.583 | 0.592 | 0.593 | 0.581 | 0.579 | 0.575 | +0.107 | 1.2e-134 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 56.0% | 58.6% | 55.4% | 55.9% | 56.7% | 56.0% | 57.7% | 55.7% | 55.7% | 55.4% | +0.058 | 1.3e-53 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 4.392 | 5.499 | 3.961 | 4.172 | 4.208 | 4.614 | 4.456 | 4.156 | 4.325 | 4.037 | +0.856 | 3.4e-07 | worse |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.694 | 0.999 | 0.581 | 0.645 | 0.659 | 0.762 | 0.721 | 0.685 | 0.678 | 0.653 | +0.094 | 0.00013 | worse |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 33.9% | 46.8% | 27.0% | 30.5% | 30.8% | 37.5% | 34.8% | 33.9% | 33.9% | 33.9% | +0.051 | 0.0006 | worse |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.016 | 0.021 | 0.014 | 0.015 | 0.015 | 0.017 | 0.016 | 0.015 | 0.016 | 0.015 | +0.003 | 3.1e-07 | worse |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 5.9e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.286 | 10.453 | 10.414 | 10.601 | 10.677 | 10.288 | 10.403 | 10.444 | 10.278 | 10.535 | +3.111 | 4.8e-67 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.554 | 0.615 | 0.582 | 0.582 | 0.588 | 0.562 | 0.563 | 0.561 | 0.556 | 0.567 | +0.191 | 9.2e-83 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.267 | 6.741 | 6.109 | 6.165 | 6.182 | 6.385 | 6.300 | 6.241 | 6.241 | 6.204 | +1.099 | 2.6e-134 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.980 | 2.341 | 1.839 | 1.908 | 1.919 | 2.052 | 2.000 | 1.902 | 1.957 | 1.864 | +0.058 | 1.5e-17 | worse |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.554 | 0.615 | 0.582 | 0.582 | 0.588 | 0.562 | 0.563 | 0.561 | 0.556 | 0.567 | +0.191 | 9.2e-83 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.179 | 3.251 | 3.157 | 3.172 | 3.181 | 3.182 | 3.198 | 3.168 | 3.169 | 3.154 | +0.177 | 5.3e-85 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.314 | 4.197 | 4.362 | 4.338 | 4.333 | 4.286 | 4.304 | 4.317 | 4.319 | 4.327 | -0.037 | 3.9e-05 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.212 | 0.305 | 0.178 | 0.197 | 0.201 | 0.233 | 0.221 | 0.209 | 0.207 | 0.200 | +0.029 | 7.4e-05 | worse |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.786 | 4.324 | 3.498 | 3.612 | 3.618 | 3.912 | 3.800 | 3.672 | 3.774 | 3.649 | +0.056 | 6.6e-25 | worse |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.266 | 3.533 | 2.992 | 3.126 | 3.131 | 3.344 | 3.283 | 3.238 | 3.235 | 3.190 | +0.963 | 1.6e-26 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 13.0% | 13.0% | 13.1% | 13.0% | 13.0% | 12.9% | 13.0% | 13.0% | 13.0% | 13.2% | +0.011 | 3.5e-18 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.758 | 1.849 | 1.639 | 1.702 | 1.705 | 1.773 | 1.767 | 1.758 | 1.758 | 1.759 | +0.367 | 1.8e-77 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.747 | 3.785 | 3.692 | 3.866 | 3.883 | 3.716 | 3.811 | 3.862 | 3.739 | 3.936 | +2.586 | 2.5e-95 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 153.689 | 165.317 | 149.822 | 151.189 | 151.604 | 156.599 | 154.499 | 153.063 | 153.049 | 152.141 | +26.964 | 2.7e-134 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.264 | 10.756 | 11.478 | 11.328 | 11.289 | 11.164 | 11.191 | 11.284 | 11.294 | 11.327 | -0.506 | 1.3e-111 | worse |
| decision time ms | 0.020 | 0.025 | 0.027 | 0.020 | 0.022 | 0.025 | 2.109 | 0.569 | 0.571 | 25.294 | 25.361 | 25.367 | 25.348 | 25.441 | 25.422 | 25.362 | 25.391 | 25.377 | 25.297 | +23.185 | 5.6e-144 | worse |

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
| s1_ff15 | 4.655 / 0.247 / 3.15 | 0.856 / 0.198 / 1.34 | 5.041 / 0.233 / 4.84 | 3.967 / 0.293 / 4.49 |
| w_sf2_ff15 | 4.670 / 0.288 / 3.42 | 0.832 / 0.278 / 1.54 | 5.068 / 0.278 / 5.22 | 3.947 / 0.317 / 4.67 |
| w_sf25_ff15 | 4.713 / 0.274 / 3.34 | 0.832 / 0.278 / 1.54 | 5.083 / 0.278 / 5.24 | 3.938 / 0.324 / 4.73 |
| w_sf2_ff1 | 4.803 / 0.315 / 3.43 | 0.885 / 0.278 / 1.57 | 5.133 / 0.300 / 5.38 | 3.996 / 0.361 / 4.96 |
| w_sf2_ff075 | 4.833 / 0.342 / 3.50 | 0.879 / 0.278 / 1.65 | 5.170 / 0.322 / 5.38 | 4.045 / 0.408 / 5.27 |
| w_sf3_ff1 | 4.843 / 0.315 / 3.38 | 0.888 / 0.278 / 1.57 | 5.160 / 0.300 / 5.40 | 3.990 / 0.375 / 5.06 |
| w_sf2_ff1_s0 | 4.778 / 0.315 / 3.42 | 0.881 / 0.278 / 1.59 | 5.111 / 0.300 / 5.38 | 4.070 / 0.361 / 4.61 |
| w_sf2_ff1_fas | 4.778 / 0.315 / 3.43 | 0.889 / 0.278 / 1.52 | 5.135 / 0.300 / 5.25 | 3.989 / 0.361 / 4.89 |
| w_sf2_ff1_s0_fas | 4.745 / 0.315 / 3.40 | 0.892 / 0.278 / 1.49 | 5.097 / 0.300 / 5.32 | 4.067 / 0.361 / 4.46 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| s1_ff15 | 3.688 | 11.991 | 4.739 | 1.182 | 18/24 | 11 | 23 | 5 |
| w_sf2_ff15 | 3.675 | 12.046 | 4.718 | 1.172 | 20/24 | 5 | 27 | 3 |
| w_sf25_ff15 | 3.674 | 12.047 | 4.713 | 1.178 | 20/24 | 5 | 29 | 1 |
| w_sf2_ff1 | 3.734 | 12.184 | 4.786 | 1.208 | 20/24 | 5 | 30 | 3 |
| w_sf2_ff075 | 3.772 | 12.285 | 4.867 | 1.175 | 20/24 | 4 | 34 | 1 |
| w_sf3_ff1 | 3.736 | 12.189 | 4.782 | 1.220 | 20/24 | 5 | 31 | 3 |
| w_sf2_ff1_s0 | 3.778 | 12.178 | 4.834 | 1.253 | 20/24 | 5 | 29 | 4 |
| w_sf2_ff1_fas | 3.727 | 12.180 | 4.776 | 1.207 | 21/24 | 4 | 30 | 3 |
| w_sf2_ff1_s0_fas | 3.773 | 12.180 | 4.810 | 1.277 | 21/24 | 4 | 30 | 3 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | s1_ff15 | w_sf2_ff15 | w_sf25_ff15 | w_sf2_ff1 | w_sf2_ff075 | w_sf3_ff1 | w_sf2_ff1_s0 | w_sf2_ff1_fas | w_sf2_ff1_s0_fas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 3.961 | 4.172 | 4.208 | 4.392 | 4.614 | 4.456 | 4.156 | 4.325 | 4.037 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.581 | 0.645 | 0.659 | 0.694 | 0.762 | 0.721 | 0.685 | 0.678 | 0.653 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.270 | 0.305 | 0.308 | 0.339 | 0.375 | 0.348 | 0.339 | 0.339 | 0.339 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 3.498 | 3.612 | 3.618 | 3.786 | 3.912 | 3.800 | 3.672 | 3.774 | 3.649 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.414 | 10.601 | 10.677 | 10.286 | 10.288 | 10.403 | 10.444 | 10.278 | 10.535 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.582 | 0.582 | 0.588 | 0.554 | 0.562 | 0.563 | 0.561 | 0.556 | 0.567 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.692 | 3.866 | 3.883 | 3.747 | 3.716 | 3.811 | 3.862 | 3.739 | 3.936 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.109 | 6.165 | 6.182 | 6.267 | 6.385 | 6.300 | 6.241 | 6.241 | 6.204 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.907 | 2.911 | 2.918 | 2.904 | 2.891 | 2.916 | 2.897 | 2.899 | 2.891 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.219 | -0.378 | -0.404 | -0.473 | -0.588 | -0.514 | -0.264 | -0.432 | -0.187 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.055 | 2.067 | 2.071 | 2.069 | 2.067 | 2.076 | 2.070 | 2.064 | 2.061 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.106 | 3.093 | 3.086 | 3.180 | 3.210 | 3.173 | 3.217 | 3.172 | 3.207 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 1.943 | 1.928 | 1.909 | 2.073 | 2.087 | 2.046 | 2.095 | 2.060 | 2.074 |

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

### all / s1_ff15: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario norway_3g:train: -1.408 vs best competitor -1.244
* scenario norway_3g:metro: -5.907 vs best competitor -5.879
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.402 vs best competitor 11.464
* scenario belgium_4g:train: 6.815 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.044 (p 0.0024)
* secondary, significantly worse: longest stall s vs bola: +0.393 (p 0.0014)
* secondary, significantly worse: longest stall s vs festive: +0.562 (p 0.0051)
* secondary, significantly worse: switches vs dashjs_throughput: +3.548 (p 5.3e-109)
* secondary, significantly worse: switches vs hlsjs: +8.164 (p 4.9e-135)
* secondary, significantly worse: switches vs festive: +6.989 (p 1.6e-139)
* secondary, significantly worse: switches vs robustmpc: +3.240 (p 2.1e-80)
* secondary, significantly worse: switches vs pensieve_v12: +1.883 (p 1.7e-34)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.625 (p 7e-27)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.209 (p 5.1e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.444 (p 6.4e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.532 (p 1e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.220 (p 1.7e-102)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.202 (p 1.3e-79)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.187 (p 2.4e-58)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.131 (p 1.1e-78)
* secondary, significantly worse: oscillations vs hlsjs: +3.580 (p 5.9e-126)
* secondary, significantly worse: oscillations vs festive: +3.491 (p 8.8e-126)
* secondary, significantly worse: oscillations vs robustmpc: +2.530 (p 6.2e-97)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.416 (p 1.3e-06)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.165 (p 0.00039)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.192 (p 1.4e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.652 (p 1.1e-52)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.258 (p 0.75)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.154 (p 0.73)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.425 (p 0.3)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.125 (p 0.18)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.31)

### all / w_sf2_ff15: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.982 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.138 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.469 (p 0.01)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.636 (p 0.0012)
* secondary, significantly worse: sessions with a stall vs bola: +0.025 (p 0.043)
* secondary, significantly worse: sessions with a stall vs festive: +0.080 (p 8.5e-08)
* secondary, significantly worse: longest stall s vs bola: +0.507 (p 3.9e-06)
* secondary, significantly worse: longest stall s vs festive: +0.676 (p 0.00018)
* secondary, significantly worse: switches vs dashjs_throughput: +3.735 (p 4.2e-106)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.312 (p 0.041)
* secondary, significantly worse: switches vs hlsjs: +8.350 (p 4.4e-134)
* secondary, significantly worse: switches vs festive: +7.175 (p 3.3e-139)
* secondary, significantly worse: switches vs robustmpc: +3.427 (p 9.6e-80)
* secondary, significantly worse: switches vs pensieve_v12: +2.069 (p 1.6e-39)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.811 (p 8.4e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.209 (p 4.5e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.444 (p 1e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.533 (p 5.2e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.220 (p 1.9e-99)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.202 (p 2.1e-80)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.187 (p 4.8e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.305 (p 6.2e-83)
* secondary, significantly worse: oscillations vs hlsjs: +3.754 (p 2.1e-124)
* secondary, significantly worse: oscillations vs festive: +3.666 (p 2.3e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.704 (p 3.1e-99)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.590 (p 3.6e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.339 (p 1.8e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.136 (p 3.9e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.596 (p 2.6e-45)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.365 (p 0.084)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.046 (p 0.053)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.017 (p 0.25)

### all / w_sf25_ff15: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.982 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.118 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.505 (p 0.0025)
* secondary, significantly worse: rebuffer s vs festive: +0.401 (p 0.038)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.672 (p 0.00029)
* secondary, significantly worse: stall events vs robustmpc: +0.059 (p 0.013)
* secondary, significantly worse: sessions with a stall vs bola: +0.028 (p 0.024)
* secondary, significantly worse: sessions with a stall vs festive: +0.083 (p 3.7e-08)
* secondary, significantly worse: longest stall s vs bola: +0.513 (p 2.6e-06)
* secondary, significantly worse: longest stall s vs festive: +0.682 (p 0.00015)
* secondary, significantly worse: switches vs dashjs_throughput: +3.811 (p 9.2e-106)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.388 (p 0.02)
* secondary, significantly worse: switches vs hlsjs: +8.427 (p 5.2e-134)
* secondary, significantly worse: switches vs festive: +7.251 (p 5.7e-139)
* secondary, significantly worse: switches vs robustmpc: +3.503 (p 7.1e-81)
* secondary, significantly worse: switches vs pensieve_v12: +2.146 (p 1.3e-40)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.887 (p 1.5e-33)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.215 (p 2.4e-108)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.450 (p 8.1e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.539 (p 4e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.226 (p 4e-101)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.208 (p 1.2e-81)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.193 (p 4.7e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.322 (p 5.5e-83)
* secondary, significantly worse: oscillations vs hlsjs: +3.771 (p 2.7e-124)
* secondary, significantly worse: oscillations vs festive: +3.683 (p 1.8e-124)
* secondary, significantly worse: oscillations vs robustmpc: +2.721 (p 1.3e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.608 (p 1.5e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.356 (p 1.3e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.119 (p 6.1e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.580 (p 3.2e-44)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.020 (p 0.16)

### all / w_sf2_ff1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.270 vs best competitor 11.464
* scenario belgium_4g:train: 7.873 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.358 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.689 (p 6.7e-06)
* secondary, significantly worse: rebuffer s vs festive: +0.585 (p 0.0014)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.856 (p 3.6e-07)
* secondary, significantly worse: stall events vs robustmpc: +0.094 (p 0.00015)
* secondary, significantly worse: sessions with a stall vs bola: +0.059 (p 1.3e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.114 (p 1.2e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.051 (p 0.00066)
* secondary, significantly worse: longest stall s vs bola: +0.681 (p 5.1e-10)
* secondary, significantly worse: longest stall s vs festive: +0.850 (p 8.6e-07)
* secondary, significantly worse: longest stall s vs robustmpc: +0.056 (p 7.3e-25)
* secondary, significantly worse: switches vs dashjs_throughput: +3.420 (p 2.5e-92)
* secondary, significantly worse: switches vs hlsjs: +8.035 (p 2.7e-131)
* secondary, significantly worse: switches vs festive: +6.860 (p 5.8e-138)
* secondary, significantly worse: switches vs robustmpc: +3.111 (p 6.7e-67)
* secondary, significantly worse: switches vs pensieve_v12: +1.754 (p 3.7e-30)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.496 (p 5.4e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.180 (p 3.2e-90)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.416 (p 1e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.504 (p 7.4e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.191 (p 1.3e-82)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.173 (p 4.3e-70)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.159 (p 1.3e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.187 (p 2.5e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.636 (p 3.3e-122)
* secondary, significantly worse: oscillations vs festive: +3.547 (p 3.7e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.586 (p 2.7e-95)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.472 (p 3.3e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.221 (p 0.00017)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.034 (p 0.049)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.494 (p 4.9e-32)
* secondary, worse mean (n.s.): stall events vs bola: +0.028 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.019 (p 0.17)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.007 (p 0.28)

### all / w_sf2_ff075: failed checks

* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.380 vs best competitor 11.464
* scenario belgium_4g:train: 8.091 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.554 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.910 (p 4.1e-10)
* secondary, significantly worse: rebuffer s vs festive: +0.807 (p 8.9e-06)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.078 (p 1.1e-10)
* secondary, significantly worse: stall events vs bola: +0.097 (p 5.7e-05)
* secondary, significantly worse: stall events vs festive: +0.023 (p 0.019)
* secondary, significantly worse: stall events vs robustmpc: +0.163 (p 5e-09)
* secondary, significantly worse: sessions with a stall vs bola: +0.096 (p 2e-10)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.056 (p 0.0002)
* secondary, significantly worse: sessions with a stall vs festive: +0.150 (p 1.7e-18)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.088 (p 3.2e-08)
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.034 (p 0.02)
* secondary, significantly worse: longest stall s vs bola: +0.807 (p 5.8e-14)
* secondary, significantly worse: longest stall s vs festive: +0.976 (p 1.2e-08)
* secondary, significantly worse: longest stall s vs robustmpc: +0.182 (p 1.4e-18)
* secondary, significantly worse: switches vs dashjs_throughput: +3.422 (p 2.2e-91)
* secondary, significantly worse: switches vs hlsjs: +8.038 (p 1.8e-130)
* secondary, significantly worse: switches vs festive: +6.862 (p 1.5e-137)
* secondary, significantly worse: switches vs robustmpc: +3.114 (p 2.7e-66)
* secondary, significantly worse: switches vs pensieve_v12: +1.757 (p 9e-31)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.498 (p 2.3e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.188 (p 1.1e-89)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.424 (p 4.1e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.512 (p 5e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.199 (p 1e-81)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.181 (p 2.1e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.167 (p 1.4e-60)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.155 (p 1.5e-73)
* secondary, significantly worse: oscillations vs hlsjs: +3.604 (p 1.6e-120)
* secondary, significantly worse: oscillations vs festive: +3.515 (p 1.8e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.554 (p 4.9e-93)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.440 (p 2.4e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.189 (p 0.00094)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.376 (p 3e-20)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.019 (p 0.044)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.005 (p 0.94)

### all / w_sf3_ff1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.270 vs best competitor 11.464
* scenario belgium_4g:train: 7.943 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.415 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.753 (p 1.3e-07)
* secondary, significantly worse: rebuffer s vs festive: +0.649 (p 0.00015)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.920 (p 3.9e-09)
* secondary, significantly worse: stall events vs bola: +0.056 (p 0.0088)
* secondary, significantly worse: stall events vs robustmpc: +0.122 (p 1.7e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.068 (p 1e-06)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.028 (p 0.046)
* secondary, significantly worse: sessions with a stall vs festive: +0.123 (p 5.6e-14)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.060 (p 8.8e-05)
* secondary, significantly worse: longest stall s vs bola: +0.695 (p 5e-11)
* secondary, significantly worse: longest stall s vs festive: +0.864 (p 2.5e-07)
* secondary, significantly worse: longest stall s vs robustmpc: +0.070 (p 2.3e-23)
* secondary, significantly worse: switches vs dashjs_throughput: +3.537 (p 3.1e-93)
* secondary, significantly worse: switches vs hlsjs: +8.152 (p 5e-131)
* secondary, significantly worse: switches vs festive: +6.977 (p 3.8e-138)
* secondary, significantly worse: switches vs robustmpc: +3.229 (p 1.5e-68)
* secondary, significantly worse: switches vs pensieve_v12: +1.871 (p 2.9e-31)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.613 (p 3.5e-27)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.190 (p 1.3e-93)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.425 (p 5.4e-131)
* secondary, significantly worse: smoothness penalty vs festive: +0.514 (p 5.6e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.201 (p 6.5e-86)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.183 (p 2e-72)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.168 (p 4.8e-60)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.250 (p 1.3e-78)
* secondary, significantly worse: oscillations vs hlsjs: +3.700 (p 2.8e-122)
* secondary, significantly worse: oscillations vs festive: +3.611 (p 1.5e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.650 (p 7.4e-97)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.536 (p 2.1e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.284 (p 1e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.461 (p 3.5e-30)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.007 (p 0.69)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.114 (p 0.22)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.001 (p 0.56)

### all / w_sf2_ff1_s0: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.188 vs best competitor 11.464
* scenario belgium_4g:train: 7.873 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.177 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.452 (p 3.9e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.349 (p 0.0044)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.619 (p 4e-06)
* secondary, significantly worse: stall events vs robustmpc: +0.085 (p 0.00066)
* secondary, significantly worse: sessions with a stall vs bola: +0.059 (p 1.3e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.114 (p 1.3e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.051 (p 0.00066)
* secondary, significantly worse: longest stall s vs bola: +0.566 (p 5.2e-09)
* secondary, significantly worse: longest stall s vs festive: +0.735 (p 2e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.578 (p 1.7e-96)
* secondary, significantly worse: switches vs hlsjs: +8.193 (p 2.3e-131)
* secondary, significantly worse: switches vs festive: +7.018 (p 5.7e-138)
* secondary, significantly worse: switches vs robustmpc: +3.270 (p 4.4e-70)
* secondary, significantly worse: switches vs pensieve_v12: +1.912 (p 2.5e-34)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.654 (p 3.8e-27)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.188 (p 2.1e-92)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.423 (p 1e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.511 (p 7.4e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.199 (p 1.8e-84)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.181 (p 2e-72)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.166 (p 1.8e-58)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.301 (p 3.8e-80)
* secondary, significantly worse: oscillations vs hlsjs: +3.751 (p 2.6e-122)
* secondary, significantly worse: oscillations vs festive: +3.662 (p 2.1e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.701 (p 1e-96)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.587 (p 5.2e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.336 (p 3.2e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.060 (p 0.002)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.520 (p 6e-34)
* secondary, worse mean (n.s.): stall events vs bola: +0.019 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.019 (p 0.17)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.155 (p 0.13)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.014 (p 0.071)

### all / w_sf2_ff1_fas: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.506 vs best competitor -1.244
* scenario belgium_4g:train: 7.822 vs best competitor 8.808
* scenario ireland_4g:train_B: -0.295 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.621 (p 2.8e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.517 (p 0.0041)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.788 (p 2.5e-06)
* secondary, significantly worse: stall events vs robustmpc: +0.078 (p 0.00087)
* secondary, significantly worse: sessions with a stall vs bola: +0.059 (p 1.4e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.114 (p 1.3e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.051 (p 0.00067)
* secondary, significantly worse: longest stall s vs bola: +0.669 (p 1.8e-09)
* secondary, significantly worse: longest stall s vs festive: +0.838 (p 9.2e-07)
* secondary, significantly worse: longest stall s vs robustmpc: +0.044 (p 2.2e-26)
* secondary, significantly worse: switches vs dashjs_throughput: +3.412 (p 2.9e-94)
* secondary, significantly worse: switches vs hlsjs: +8.027 (p 2.9e-131)
* secondary, significantly worse: switches vs festive: +6.852 (p 5.4e-138)
* secondary, significantly worse: switches vs robustmpc: +3.104 (p 1.2e-67)
* secondary, significantly worse: switches vs pensieve_v12: +1.746 (p 1.6e-30)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.488 (p 1e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.183 (p 1.7e-92)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.418 (p 1.3e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.506 (p 7.4e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.194 (p 1.2e-84)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.175 (p 9.6e-71)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.161 (p 1.8e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.179 (p 1.7e-77)
* secondary, significantly worse: oscillations vs hlsjs: +3.628 (p 1.8e-122)
* secondary, significantly worse: oscillations vs festive: +3.539 (p 1.9e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.578 (p 5.1e-96)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.464 (p 3e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.213 (p 0.00024)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.060 (p 0.00096)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.521 (p 7.3e-35)
* secondary, worse mean (n.s.): stall events vs bola: +0.013 (p 0.35)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.019 (p 0.17)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.012 (p 0.1)

### all / w_sf2_ff1_s0_fas: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.487 vs best competitor -1.244
* scenario belgium_4g:train: 7.810 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.336 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.334 (p 0.00036)
* secondary, significantly worse: rebuffer s vs festive: +0.230 (p 0.018)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.501 (p 9.3e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.053 (p 0.02)
* secondary, significantly worse: sessions with a stall vs bola: +0.059 (p 1.3e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.114 (p 1.3e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.051 (p 0.00068)
* secondary, significantly worse: longest stall s vs bola: +0.544 (p 7e-08)
* secondary, significantly worse: longest stall s vs festive: +0.713 (p 6.1e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.669 (p 8.4e-99)
* secondary, significantly worse: switches vs hlsjs: +8.284 (p 1.7e-131)
* secondary, significantly worse: switches vs festive: +7.109 (p 9.4e-138)
* secondary, significantly worse: switches vs robustmpc: +3.361 (p 2e-73)
* secondary, significantly worse: switches vs pensieve_v12: +2.003 (p 1.8e-36)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.745 (p 9.1e-29)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.193 (p 2.9e-94)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.429 (p 1.1e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.517 (p 7.4e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.204 (p 1.6e-87)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.186 (p 5.1e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.172 (p 2.9e-59)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.375 (p 8.1e-82)
* secondary, significantly worse: oscillations vs hlsjs: +3.825 (p 7.2e-123)
* secondary, significantly worse: oscillations vs festive: +3.736 (p 1.1e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.775 (p 1.2e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.661 (p 3.1e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.410 (p 2.4e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.097 (p 5.9e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.558 (p 4.8e-38)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.019 (p 0.023)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.019 (p 0.17)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.246 (p 0.052)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.005 (p 1)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| s1_ff15 | 3.967 | 11.040 | 5.366 | 1.330 | 9/10 | 4 | 25 | 5 |
| w_sf2_ff15 | 3.947 | 11.084 | 5.342 | 1.306 | 9/10 | 1 | 29 | 3 |
| w_sf25_ff15 | 3.938 | 11.084 | 5.327 | 1.305 | 9/10 | 1 | 31 | 1 |
| w_sf2_ff1 | 3.996 | 11.259 | 5.403 | 1.327 | 9/10 | 1 | 34 | 1 |
| w_sf2_ff075 | 4.045 | 11.397 | 5.523 | 1.272 | 9/10 | 1 | 35 | 2 |
| w_sf3_ff1 | 3.990 | 11.260 | 5.387 | 1.334 | 9/10 | 1 | 32 | 2 |
| w_sf2_ff1_s0 | 4.070 | 11.250 | 5.480 | 1.404 | 9/10 | 1 | 34 | 1 |
| w_sf2_ff1_fas | 3.989 | 11.254 | 5.389 | 1.328 | 9/10 | 1 | 34 | 1 |
| w_sf2_ff1_s0_fas | 4.067 | 11.254 | 5.449 | 1.439 | 9/10 | 1 | 32 | 2 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | s1_ff15 | w_sf2_ff15 | w_sf25_ff15 | w_sf2_ff1 | w_sf2_ff075 | w_sf3_ff1 | w_sf2_ff1_s0 | w_sf2_ff1_fas | w_sf2_ff1_s0_fas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 4.487 | 4.668 | 4.728 | 4.964 | 5.266 | 5.062 | 4.608 | 4.893 | 4.465 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.592 | 0.639 | 0.659 | 0.703 | 0.786 | 0.742 | 0.690 | 0.686 | 0.658 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.293 | 0.317 | 0.324 | 0.361 | 0.408 | 0.375 | 0.361 | 0.361 | 0.361 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 3.592 | 3.683 | 3.697 | 3.915 | 4.126 | 3.940 | 3.746 | 3.918 | 3.725 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 11.003 | 11.090 | 11.180 | 10.754 | 10.781 | 10.893 | 10.973 | 10.754 | 11.097 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.686 | 0.686 | 0.694 | 0.658 | 0.669 | 0.669 | 0.667 | 0.661 | 0.676 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 3.780 | 3.875 | 3.924 | 3.761 | 3.708 | 3.871 | 3.917 | 3.761 | 4.014 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 6.614 | 6.653 | 6.671 | 6.771 | 6.930 | 6.809 | 6.738 | 6.743 | 6.696 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 3.042 | 3.045 | 3.052 | 3.034 | 3.016 | 3.048 | 3.026 | 3.027 | 3.018 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | -0.200 | -0.346 | -0.397 | -0.502 | -0.663 | -0.576 | -0.182 | -0.461 | -0.085 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.281 | 2.288 | 2.290 | 2.288 | 2.285 | 2.293 | 2.290 | 2.282 | 2.281 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.282 | 3.260 | 3.244 | 3.339 | 3.376 | 3.321 | 3.402 | 3.328 | 3.391 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 1.911 | 1.888 | 1.857 | 2.024 | 2.037 | 1.982 | 2.067 | 2.006 | 2.039 |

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

### irish4g / s1_ff15: failed checks

* mean easy vs bba0: tie (+0.411, p 0.061)
* per-session easy vs bba0: won 19/26, median +0.301, p 0.066
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.595 (p 0.0054)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.675 (p 0.0054)
* secondary, significantly worse: sessions with a stall vs festive: +0.098 (p 6.8e-08)
* secondary, significantly worse: longest stall s vs bola: +0.662 (p 1.9e-05)
* secondary, significantly worse: longest stall s vs festive: +0.818 (p 8.2e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.488 (p 2.5e-73)
* secondary, significantly worse: switches vs hlsjs: +8.725 (p 4.7e-92)
* secondary, significantly worse: switches vs festive: +7.598 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.341 (p 3.7e-56)
* secondary, significantly worse: switches vs pensieve_v12: +2.237 (p 1.1e-30)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.632 (p 3.2e-42)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.240 (p 3.3e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.533 (p 2e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.631 (p 7.2e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.255 (p 2.1e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.259 (p 2.2e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.273 (p 7e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.076 (p 9.9e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.661 (p 2e-86)
* secondary, significantly worse: oscillations vs festive: +3.590 (p 2.7e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.593 (p 1e-67)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.714 (p 3e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.798 (p 4.6e-13)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.213 (p 2.7e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.735 (p 2.1e-35)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.497 (p 0.074)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.025 (p 0.42)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.024 (p 0.11)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.010 (p 0.57)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.067)

### irish4g / w_sf2_ff15: failed checks

* scenario ireland_4g:train_B: -0.138 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.775 (p 0.00013)
* secondary, significantly worse: rebuffer s vs festive: +0.678 (p 0.0012)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.855 (p 7.4e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.073 (p 0.018)
* secondary, significantly worse: sessions with a stall vs bola: +0.047 (p 0.0022)
* secondary, significantly worse: sessions with a stall vs festive: +0.122 (p 4.5e-11)
* secondary, significantly worse: longest stall s vs bola: +0.753 (p 3.5e-07)
* secondary, significantly worse: longest stall s vs festive: +0.909 (p 3.6e-06)
* secondary, significantly worse: longest stall s vs robustmpc: +0.002 (p 1.6e-20)
* secondary, significantly worse: switches vs dashjs_throughput: +3.575 (p 3.5e-72)
* secondary, significantly worse: switches vs hlsjs: +8.812 (p 4.7e-92)
* secondary, significantly worse: switches vs festive: +7.685 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.427 (p 5.5e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.324 (p 5.8e-33)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.719 (p 5.3e-45)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.241 (p 2.5e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.534 (p 4.7e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.631 (p 4.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.256 (p 6.8e-73)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.259 (p 1e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.273 (p 2.9e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.171 (p 6.4e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.756 (p 7.1e-86)
* secondary, significantly worse: oscillations vs festive: +3.685 (p 5.8e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.688 (p 8.5e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.808 (p 3.8e-13)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.893 (p 9e-15)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.175 (p 3.3e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.696 (p 1.6e-32)
* secondary, worse mean (n.s.): stall events vs bola: +0.015 (p 0.37)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.034 (p 0.055)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.28)

### irish4g / w_sf25_ff15: failed checks

* scenario ireland_4g:train_B: -0.118 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.836 (p 1.1e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.739 (p 0.00018)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.916 (p 6.4e-06)
* secondary, significantly worse: stall events vs robustmpc: +0.093 (p 0.0024)
* secondary, significantly worse: sessions with a stall vs bola: +0.054 (p 0.00064)
* secondary, significantly worse: sessions with a stall vs festive: +0.129 (p 8.1e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.041 (p 0.022)
* secondary, significantly worse: longest stall s vs bola: +0.768 (p 1.8e-07)
* secondary, significantly worse: longest stall s vs festive: +0.924 (p 1.9e-06)
* secondary, significantly worse: longest stall s vs robustmpc: +0.017 (p 1.2e-19)
* secondary, significantly worse: switches vs dashjs_throughput: +3.664 (p 1.7e-71)
* secondary, significantly worse: switches vs hlsjs: +8.902 (p 6.7e-92)
* secondary, significantly worse: switches vs festive: +7.775 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.517 (p 1e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.414 (p 9.7e-34)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.808 (p 6.4e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.248 (p 2e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.541 (p 4.3e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.639 (p 3.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.263 (p 6.1e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.267 (p 6.9e-69)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.281 (p 8.3e-70)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.220 (p 8.1e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.805 (p 4.6e-86)
* secondary, significantly worse: oscillations vs festive: +3.734 (p 2.2e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.737 (p 5.2e-69)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.858 (p 3.1e-14)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.942 (p 8.4e-16)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.156 (p 3e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.677 (p 1e-31)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.011 (p 0.0029)
* secondary, worse mean (n.s.): stall events vs bola: +0.036 (p 0.11)

### irish4g / w_sf2_ff1: failed checks

* scenario ireland_4g:train_B: -0.358 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +1.071 (p 1e-08)
* secondary, significantly worse: rebuffer s vs festive: +0.974 (p 2.6e-06)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.151 (p 3.3e-09)
* secondary, significantly worse: stall events vs bola: +0.080 (p 0.0022)
* secondary, significantly worse: stall events vs festive: +0.031 (p 0.0097)
* secondary, significantly worse: stall events vs robustmpc: +0.137 (p 1.4e-05)
* secondary, significantly worse: sessions with a stall vs bola: +0.092 (p 1.4e-07)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.036 (p 0.041)
* secondary, significantly worse: sessions with a stall vs festive: +0.166 (p 2.9e-16)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.078 (p 3e-05)
* secondary, significantly worse: longest stall s vs bola: +0.986 (p 2.4e-11)
* secondary, significantly worse: longest stall s vs festive: +1.141 (p 1e-08)
* secondary, significantly worse: longest stall s vs robustmpc: +0.235 (p 4.2e-13)
* secondary, significantly worse: switches vs dashjs_throughput: +3.239 (p 1.1e-61)
* secondary, significantly worse: switches vs hlsjs: +8.476 (p 1.7e-90)
* secondary, significantly worse: switches vs festive: +7.349 (p 2.2e-94)
* secondary, significantly worse: switches vs robustmpc: +3.092 (p 7.8e-45)
* secondary, significantly worse: switches vs pensieve_v12: +1.988 (p 1.2e-25)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.383 (p 2.2e-37)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.212 (p 2.4e-62)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.505 (p 6.7e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.603 (p 4.8e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.227 (p 9.4e-62)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.231 (p 1.6e-60)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.245 (p 1.4e-62)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.058 (p 5.1e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.642 (p 3.4e-84)
* secondary, significantly worse: oscillations vs festive: +3.571 (p 3e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.575 (p 2e-65)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.695 (p 1.2e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.780 (p 2.2e-12)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.057 (p 0.004)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.578 (p 3.1e-22)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.017 (p 0.028)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.006 (p 0.41)

### irish4g / w_sf2_ff075: failed checks

* scenario ireland_4g:train_B: -0.554 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +1.374 (p 2.1e-13)
* secondary, significantly worse: rebuffer s vs festive: +1.276 (p 2.7e-09)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.453 (p 2.8e-13)
* secondary, significantly worse: stall events vs bola: +0.163 (p 1.4e-07)
* secondary, significantly worse: stall events vs festive: +0.114 (p 3.5e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.220 (p 3.8e-10)
* secondary, significantly worse: sessions with a stall vs bola: +0.139 (p 1.3e-12)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.083 (p 1.6e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.214 (p 2.3e-22)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.125 (p 3.8e-10)
* secondary, significantly worse: longest stall s vs bola: +1.197 (p 9.5e-16)
* secondary, significantly worse: longest stall s vs festive: +1.352 (p 2.9e-11)
* secondary, significantly worse: longest stall s vs robustmpc: +0.446 (p 6.2e-08)
* secondary, significantly worse: switches vs dashjs_throughput: +3.266 (p 1.1e-61)
* secondary, significantly worse: switches vs hlsjs: +8.503 (p 1.1e-89)
* secondary, significantly worse: switches vs festive: +7.376 (p 1.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.119 (p 7.6e-45)
* secondary, significantly worse: switches vs pensieve_v12: +2.015 (p 5.5e-27)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.410 (p 1.4e-38)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.224 (p 1.2e-62)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.517 (p 1.5e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.615 (p 3.3e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.239 (p 2.4e-61)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.242 (p 9.4e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.256 (p 2.6e-66)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.005 (p 1.2e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.590 (p 7.8e-83)
* secondary, significantly worse: oscillations vs festive: +3.519 (p 6.4e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.522 (p 1.1e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.642 (p 1.7e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.727 (p 7.4e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.419 (p 2.7e-12)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.035 (p 0.0016)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.024 (p 0.019)
* secondary, significantly worse: QoE mu 50 vs bola: -0.040 (p 1.7e-13)
* secondary, worse mean (n.s.): sessions with a stall vs hlsjs: +0.017 (p 0.42)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.37)

### irish4g / w_sf3_ff1: failed checks

* scenario ireland_4g:train_B: -0.415 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +1.169 (p 5.1e-11)
* secondary, significantly worse: rebuffer s vs festive: +1.072 (p 5.2e-08)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.249 (p 7.2e-12)
* secondary, significantly worse: stall events vs bola: +0.119 (p 1.6e-05)
* secondary, significantly worse: stall events vs festive: +0.069 (p 0.00038)
* secondary, significantly worse: stall events vs robustmpc: +0.176 (p 4.3e-08)
* secondary, significantly worse: sessions with a stall vs bola: +0.105 (p 4.3e-09)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.049 (p 0.0056)
* secondary, significantly worse: sessions with a stall vs festive: +0.180 (p 4.5e-18)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.092 (p 1.8e-06)
* secondary, significantly worse: longest stall s vs bola: +1.010 (p 1.7e-12)
* secondary, significantly worse: longest stall s vs festive: +1.166 (p 1.5e-09)
* secondary, significantly worse: longest stall s vs robustmpc: +0.259 (p 9.9e-12)
* secondary, significantly worse: switches vs dashjs_throughput: +3.378 (p 3.5e-62)
* secondary, significantly worse: switches vs hlsjs: +8.615 (p 2.5e-90)
* secondary, significantly worse: switches vs festive: +7.488 (p 1.2e-94)
* secondary, significantly worse: switches vs robustmpc: +3.231 (p 6e-46)
* secondary, significantly worse: switches vs pensieve_v12: +2.127 (p 1.4e-26)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.522 (p 2.7e-41)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.224 (p 3.2e-65)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.517 (p 4.8e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.615 (p 3.4e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.239 (p 5.5e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.242 (p 6.5e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.256 (p 1.3e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.168 (p 1.1e-51)
* secondary, significantly worse: oscillations vs hlsjs: +3.753 (p 1.8e-84)
* secondary, significantly worse: oscillations vs festive: +3.681 (p 6.6e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.685 (p 3.5e-67)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.805 (p 1.2e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.890 (p 1.6e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.540 (p 9.1e-21)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.019 (p 0.6)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.71)

### irish4g / w_sf2_ff1_s0: failed checks

* scenario ireland_4g:train_B: -0.177 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.716 (p 1.3e-07)
* secondary, significantly worse: rebuffer s vs festive: +0.619 (p 1.4e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.796 (p 7.6e-08)
* secondary, significantly worse: stall events vs bola: +0.066 (p 0.0092)
* secondary, significantly worse: stall events vs festive: +0.017 (p 0.018)
* secondary, significantly worse: stall events vs robustmpc: +0.124 (p 7.3e-05)
* secondary, significantly worse: sessions with a stall vs bola: +0.092 (p 1.4e-07)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.036 (p 0.041)
* secondary, significantly worse: sessions with a stall vs festive: +0.166 (p 2.9e-16)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.078 (p 3.1e-05)
* secondary, significantly worse: longest stall s vs bola: +0.817 (p 4e-10)
* secondary, significantly worse: longest stall s vs festive: +0.972 (p 2.8e-08)
* secondary, significantly worse: longest stall s vs robustmpc: +0.066 (p 1.4e-14)
* secondary, significantly worse: switches vs dashjs_throughput: +3.458 (p 2.4e-65)
* secondary, significantly worse: switches vs hlsjs: +8.695 (p 1.6e-90)
* secondary, significantly worse: switches vs festive: +7.568 (p 3e-94)
* secondary, significantly worse: switches vs robustmpc: +3.310 (p 4.9e-48)
* secondary, significantly worse: switches vs pensieve_v12: +2.207 (p 1.1e-29)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.602 (p 3.4e-41)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.222 (p 1e-63)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.515 (p 6.8e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.613 (p 4.8e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.237 (p 1.3e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.241 (p 2.1e-62)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.255 (p 3.1e-64)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.214 (p 2.9e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.798 (p 3e-84)
* secondary, significantly worse: oscillations vs festive: +3.727 (p 1.7e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.731 (p 7.4e-67)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.851 (p 6.2e-14)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.936 (p 1.9e-15)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.090 (p 6.2e-05)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.611 (p 8.5e-24)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.025 (p 0.0041)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.014 (p 0.13)

### irish4g / w_sf2_ff1_fas: failed checks

* scenario ireland_4g:train_B: -0.295 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +1.001 (p 3.6e-08)
* secondary, significantly worse: rebuffer s vs festive: +0.904 (p 1e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.081 (p 2.2e-08)
* secondary, significantly worse: stall events vs bola: +0.063 (p 0.01)
* secondary, significantly worse: stall events vs festive: +0.014 (p 0.022)
* secondary, significantly worse: stall events vs robustmpc: +0.120 (p 6.8e-05)
* secondary, significantly worse: sessions with a stall vs bola: +0.092 (p 1.4e-07)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.036 (p 0.041)
* secondary, significantly worse: sessions with a stall vs festive: +0.166 (p 2.9e-16)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.078 (p 3.1e-05)
* secondary, significantly worse: longest stall s vs bola: +0.989 (p 5.8e-11)
* secondary, significantly worse: longest stall s vs festive: +1.144 (p 6.3e-09)
* secondary, significantly worse: longest stall s vs robustmpc: +0.238 (p 6.1e-14)
* secondary, significantly worse: switches vs dashjs_throughput: +3.239 (p 3.5e-63)
* secondary, significantly worse: switches vs hlsjs: +8.476 (p 1.8e-90)
* secondary, significantly worse: switches vs festive: +7.349 (p 2.3e-94)
* secondary, significantly worse: switches vs robustmpc: +3.092 (p 1.4e-45)
* secondary, significantly worse: switches vs pensieve_v12: +1.988 (p 3.3e-26)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.383 (p 2.3e-37)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.215 (p 1.6e-63)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.509 (p 8.1e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.606 (p 4.8e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.230 (p 1.4e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.234 (p 3.5e-61)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.248 (p 1.1e-62)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.058 (p 4.6e-50)
* secondary, significantly worse: oscillations vs hlsjs: +3.642 (p 2e-84)
* secondary, significantly worse: oscillations vs festive: +3.571 (p 1.6e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.575 (p 5.9e-66)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.695 (p 1e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.780 (p 2.5e-12)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.084 (p 0.00014)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.605 (p 4e-24)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.024 (p 0.0063)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.013 (p 0.14)

### irish4g / w_sf2_ff1_s0_fas: failed checks

* scenario ireland_4g:train_B: 0.336 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.573 (p 1e-06)
* secondary, significantly worse: rebuffer s vs festive: +0.475 (p 8.5e-05)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.652 (p 1.6e-06)
* secondary, significantly worse: stall events vs robustmpc: +0.092 (p 0.0021)
* secondary, significantly worse: sessions with a stall vs bola: +0.092 (p 1.5e-07)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.036 (p 0.042)
* secondary, significantly worse: sessions with a stall vs festive: +0.166 (p 3e-16)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.078 (p 3.1e-05)
* secondary, significantly worse: longest stall s vs bola: +0.795 (p 2.7e-09)
* secondary, significantly worse: longest stall s vs festive: +0.951 (p 5.7e-08)
* secondary, significantly worse: longest stall s vs robustmpc: +0.044 (p 3.4e-16)
* secondary, significantly worse: switches vs dashjs_throughput: +3.581 (p 1.4e-67)
* secondary, significantly worse: switches vs hlsjs: +8.819 (p 1.8e-90)
* secondary, significantly worse: switches vs festive: +7.692 (p 2.8e-94)
* secondary, significantly worse: switches vs robustmpc: +3.434 (p 5.2e-51)
* secondary, significantly worse: switches vs pensieve_v12: +2.331 (p 7e-32)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.725 (p 3.6e-43)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.230 (p 3.8e-65)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.524 (p 7.7e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.621 (p 4.8e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.245 (p 6.8e-66)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.249 (p 1.5e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.263 (p 1.1e-64)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.310 (p 9.3e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.895 (p 6.8e-85)
* secondary, significantly worse: oscillations vs festive: +3.824 (p 7.1e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.827 (p 2.5e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.947 (p 3.1e-15)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +1.032 (p 2.4e-17)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.131 (p 4.1e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.652 (p 1.1e-26)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.033 (p 0.00087)
* secondary, worse mean (n.s.): stall events vs bola: +0.034 (p 0.11)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.022 (p 0.058)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| s1_ff15 | 3.119 | 14.241 | 3.638 | 0.801 | 9/14 | 12 | 17 | 4 |
| w_sf2_ff15 | 3.121 | 14.319 | 3.622 | 0.829 | 11/14 | 6 | 18 | 9 |
| w_sf25_ff15 | 3.136 | 14.322 | 3.635 | 0.851 | 11/14 | 6 | 17 | 10 |
| w_sf2_ff1 | 3.197 | 14.371 | 3.702 | 0.902 | 11/14 | 5 | 17 | 10 |
| w_sf2_ff075 | 3.214 | 14.382 | 3.715 | 0.926 | 11/14 | 3 | 17 | 12 |
| w_sf3_ff1 | 3.217 | 14.384 | 3.719 | 0.928 | 11/14 | 4 | 17 | 9 |
| w_sf2_ff1_s0 | 3.183 | 14.371 | 3.699 | 0.863 | 11/14 | 5 | 17 | 10 |
| w_sf2_ff1_fas | 3.194 | 14.371 | 3.699 | 0.897 | 12/14 | 4 | 17 | 9 |
| w_sf2_ff1_s0_fas | 3.175 | 14.371 | 3.687 | 0.861 | 12/14 | 4 | 17 | 10 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | s1_ff15 | w_sf2_ff15 | w_sf25_ff15 | w_sf2_ff1 | w_sf2_ff075 | w_sf3_ff1 | w_sf2_ff1_s0 | w_sf2_ff1_fas | w_sf2_ff1_s0_fas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 2.888 | 3.160 | 3.146 | 3.226 | 3.283 | 3.220 | 3.232 | 3.164 | 3.165 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.561 | 0.657 | 0.657 | 0.675 | 0.713 | 0.678 | 0.675 | 0.661 | 0.644 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.221 | 0.280 | 0.277 | 0.294 | 0.308 | 0.294 | 0.294 | 0.294 | 0.294 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.307 | 3.468 | 3.456 | 3.523 | 3.475 | 3.516 | 3.519 | 3.479 | 3.495 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.211 | 9.602 | 9.651 | 9.329 | 9.280 | 9.401 | 9.363 | 9.304 | 9.388 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.370 | 0.370 | 0.373 | 0.342 | 0.342 | 0.347 | 0.344 | 0.342 | 0.344 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.512 | 3.848 | 3.799 | 3.720 | 3.730 | 3.689 | 3.751 | 3.696 | 3.779 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.078 | 5.168 | 5.182 | 5.238 | 5.273 | 5.261 | 5.228 | 5.214 | 5.198 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.631 | 2.638 | 2.643 | 2.637 | 2.636 | 2.647 | 2.632 | 2.636 | 2.632 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.257 | -0.444 | -0.419 | -0.413 | -0.436 | -0.389 | -0.432 | -0.373 | -0.394 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.595 | 1.616 | 1.622 | 1.623 | 1.622 | 1.631 | 1.619 | 1.619 | 1.611 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.748 | 2.751 | 2.763 | 2.856 | 2.872 | 2.871 | 2.839 | 2.852 | 2.831 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.007 | 2.011 | 2.017 | 2.173 | 2.189 | 2.177 | 2.151 | 2.169 | 2.144 |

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

### v3pool / s1_ff15: failed checks

* mean easy vs hlsjs: tie (+1.366, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.213, p 0.21)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:train: -1.408 vs best competitor -1.244
* scenario norway_3g:metro: -5.907 vs best competitor -5.879
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.402 vs best competitor 11.464
* scenario belgium_4g:train: 6.815 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.671 (p 8e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.090 (p 0.00057)
* secondary, significantly worse: switches vs hlsjs: +7.017 (p 4.3e-43)
* secondary, significantly worse: switches vs festive: +5.744 (p 7.5e-45)
* secondary, significantly worse: switches vs robustmpc: +3.035 (p 1.5e-25)
* secondary, significantly worse: switches vs pensieve_v12: +1.159 (p 4.8e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.145 (p 2.5e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.261 (p 1e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.331 (p 5.3e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.148 (p 1e-29)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.085 (p 1.7e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.242 (p 1.9e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.415 (p 8.6e-41)
* secondary, significantly worse: oscillations vs festive: +3.291 (p 1e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.401 (p 1.5e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.148 (p 1.4e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.484 (p 3e-22)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.039 (p 0.33)
* secondary, worse mean (n.s.): switches vs bola: +0.176 (p 0.37)
* secondary, worse mean (n.s.): smoothness penalty vs pensieve_ctrl13: +0.012 (p 0.51)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.128 (p 0.27)

### v3pool / w_sf2_ff15: failed checks

* mean easy vs hlsjs: tie (+1.444, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.291, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.982 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.062 (p 3.3e-35)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.481 (p 8.4e-05)
* secondary, significantly worse: switches vs hlsjs: +7.408 (p 3.7e-42)
* secondary, significantly worse: switches vs festive: +6.135 (p 1.9e-44)
* secondary, significantly worse: switches vs robustmpc: +3.426 (p 4.1e-26)
* secondary, significantly worse: switches vs pensieve_v12: +1.550 (p 1.9e-08)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.144 (p 1.1e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.261 (p 4.2e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.331 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.148 (p 4.4e-29)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.085 (p 3.7e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.012 (p 0.00095)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.578 (p 2.5e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.464 (p 0.039)
* secondary, significantly worse: oscillations vs hlsjs: +3.751 (p 1.3e-39)
* secondary, significantly worse: oscillations vs festive: +3.626 (p 1.7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.737 (p 1.1e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.393 (p 1.7e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.188 (p 0.95)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.73)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.005 (p 0.85)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.200 (p 0.86)
* secondary, worse mean (n.s.): switches vs bola: +0.567 (p 0.09)
* secondary, worse mean (n.s.): oscillations vs bola: +0.277 (p 0.13)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.145 (p 0.28)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.058 (p 0.89)

### v3pool / w_sf25_ff15: failed checks

* mean easy vs hlsjs: tie (+1.447, p 0.054)
* mean easy vs pensieve_ctrl13: tie (+0.294, p 0.13)
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.127
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.400 vs best competitor 11.464
* scenario belgium_4g:train: 6.982 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +4.111 (p 1.7e-35)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.529 (p 5.7e-05)
* secondary, significantly worse: switches vs hlsjs: +7.457 (p 3.6e-42)
* secondary, significantly worse: switches vs festive: +6.183 (p 2.1e-44)
* secondary, significantly worse: switches vs robustmpc: +3.474 (p 1.5e-26)
* secondary, significantly worse: switches vs pensieve_v12: +1.599 (p 9.9e-09)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.147 (p 6.2e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.264 (p 3.9e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.334 (p 7.7e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.151 (p 4.1e-30)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.088 (p 2.7e-17)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.015 (p 0.00053)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.529 (p 1.6e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.702 (p 2.3e-39)
* secondary, significantly worse: oscillations vs festive: +3.578 (p 2.6e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.689 (p 6e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.380 (p 3.8e-16)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.173 (p 0.8)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.038 (p 0.15)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.007 (p 0.82)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.188 (p 0.76)
* secondary, worse mean (n.s.): switches vs bola: +0.616 (p 0.069)
* secondary, worse mean (n.s.): switches vs pensieve_ctrl13: +0.007 (p 0.6)
* secondary, worse mean (n.s.): oscillations vs bola: +0.228 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.415 (p 0.063)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.097 (p 0.45)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.044 (p 0.39)

### v3pool / w_sf2_ff1: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.343, p 0.052)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.270 vs best competitor 11.464
* scenario belgium_4g:train: 7.873 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.055 (p 0.028)
* secondary, significantly worse: switches vs dashjs_throughput: +3.789 (p 6.7e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.208 (p 0.0014)
* secondary, significantly worse: switches vs hlsjs: +7.135 (p 6e-41)
* secondary, significantly worse: switches vs festive: +5.862 (p 1.5e-43)
* secondary, significantly worse: switches vs robustmpc: +3.152 (p 3e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.277 (p 2.2e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.116 (p 1e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.232 (p 3.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.303 (p 8.5e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.119 (p 9.4e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.056 (p 1.1e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.450 (p 1.2e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.623 (p 3.2e-39)
* secondary, significantly worse: oscillations vs festive: +3.498 (p 4.4e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.609 (p 3.9e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.324 (p 1.7e-13)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.254 (p 0.93)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.007 (p 0.74)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.007 (p 0.84)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.024 (p 0.34)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.059 (p 0.57)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.255 (p 0.99)
* secondary, worse mean (n.s.): switches vs bola: +0.294 (p 0.27)
* secondary, worse mean (n.s.): oscillations vs bola: +0.149 (p 0.23)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.336 (p 0.096)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.017 (p 0.69)

### v3pool / w_sf2_ff075: failed checks

* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.380 vs best competitor 11.464
* scenario belgium_4g:train: 8.091 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.069 (p 0.0045)
* secondary, significantly worse: switches vs dashjs_throughput: +3.740 (p 5e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.159 (p 0.0016)
* secondary, significantly worse: switches vs hlsjs: +7.087 (p 9.9e-41)
* secondary, significantly worse: switches vs festive: +5.813 (p 4.6e-43)
* secondary, significantly worse: switches vs robustmpc: +3.104 (p 1.2e-22)
* secondary, significantly worse: switches vs pensieve_v12: +1.228 (p 5.4e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.116 (p 1.1e-31)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.233 (p 8.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.303 (p 8.5e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.119 (p 2.3e-23)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.057 (p 6e-15)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.460 (p 4.2e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.633 (p 7.1e-39)
* secondary, significantly worse: oscillations vs festive: +3.509 (p 9.4e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.619 (p 1.2e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.289 (p 1.2e-11)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.310 (p 0.81)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.045 (p 0.29)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.007 (p 0.8)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.021 (p 0.49)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.010 (p 0.73)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.038 (p 0.11)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.012 (p 0.58)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.207 (p 0.98)
* secondary, worse mean (n.s.): switches vs bola: +0.246 (p 0.29)
* secondary, worse mean (n.s.): oscillations vs bola: +0.159 (p 0.2)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.346 (p 0.077)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.028 (p 0.69)

### v3pool / w_sf3_ff1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.478 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.270 vs best competitor 11.464
* scenario belgium_4g:train: 7.943 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.055 (p 0.028)
* secondary, significantly worse: switches vs dashjs_throughput: +3.862 (p 2.9e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.280 (p 0.00084)
* secondary, significantly worse: switches vs hlsjs: +7.208 (p 7e-41)
* secondary, significantly worse: switches vs festive: +5.934 (p 1.5e-43)
* secondary, significantly worse: switches vs robustmpc: +3.225 (p 8.4e-24)
* secondary, significantly worse: switches vs pensieve_v12: +1.349 (p 1.4e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.121 (p 4.8e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.238 (p 2.6e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.308 (p 7.8e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.124 (p 3.4e-25)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.061 (p 6.1e-15)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.419 (p 2.8e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.592 (p 6.2e-39)
* secondary, significantly worse: oscillations vs festive: +3.467 (p 7.2e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.578 (p 5.6e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.301 (p 7.3e-13)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.248 (p 0.99)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.010 (p 0.7)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.007 (p 0.85)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.024 (p 0.34)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.053 (p 0.54)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.248 (p 1)
* secondary, worse mean (n.s.): switches vs bola: +0.367 (p 0.2)
* secondary, worse mean (n.s.): oscillations vs bola: +0.118 (p 0.3)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.304 (p 0.13)

### v3pool / w_sf2_ff1_s0: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.343, p 0.052)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.502 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.188 vs best competitor 11.464
* scenario belgium_4g:train: 7.873 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.055 (p 0.028)
* secondary, significantly worse: switches vs dashjs_throughput: +3.824 (p 1.9e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.242 (p 0.00092)
* secondary, significantly worse: switches vs hlsjs: +7.170 (p 6.2e-41)
* secondary, significantly worse: switches vs festive: +5.896 (p 1.7e-43)
* secondary, significantly worse: switches vs robustmpc: +3.187 (p 2.9e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.311 (p 1e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.118 (p 1e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.235 (p 3.5e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.305 (p 8.5e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.121 (p 9e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.059 (p 9.4e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.481 (p 2.9e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.654 (p 3.5e-39)
* secondary, significantly worse: oscillations vs festive: +3.529 (p 4.7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.640 (p 3.9e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.334 (p 5.4e-14)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.260 (p 0.93)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.007 (p 0.81)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.007 (p 0.85)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.024 (p 0.34)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.056 (p 0.57)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.251 (p 0.99)
* secondary, worse mean (n.s.): switches vs bola: +0.329 (p 0.24)
* secondary, worse mean (n.s.): oscillations vs bola: +0.180 (p 0.2)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.367 (p 0.084)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.048 (p 0.53)

### v3pool / w_sf2_ff1_fas: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.343, p 0.052)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.506 vs best competitor -1.244
* scenario belgium_4g:train: 7.822 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.055 (p 0.028)
* secondary, significantly worse: switches vs dashjs_throughput: +3.765 (p 2.3e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.183 (p 0.0012)
* secondary, significantly worse: switches vs hlsjs: +7.111 (p 7.1e-41)
* secondary, significantly worse: switches vs festive: +5.837 (p 1.5e-43)
* secondary, significantly worse: switches vs robustmpc: +3.128 (p 3.2e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.253 (p 2.6e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.116 (p 3.3e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.232 (p 4.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.303 (p 1.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.119 (p 1.2e-23)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.056 (p 1.6e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.426 (p 8.4e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.599 (p 3.4e-39)
* secondary, significantly worse: oscillations vs festive: +3.474 (p 4.6e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.585 (p 2.5e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.348 (p 3.7e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.191 (p 0.98)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.007 (p 0.85)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.024 (p 0.34)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.016 (p 0.77)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.211 (p 0.93)
* secondary, worse mean (n.s.): switches vs bola: +0.270 (p 0.26)
* secondary, worse mean (n.s.): oscillations vs bola: +0.125 (p 0.25)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.311 (p 0.11)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.012 (p 0.55)

### v3pool / w_sf2_ff1_s0_fas: failed checks

* mean easy vs pensieve_ctrl13: tie (+0.343, p 0.052)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.487 vs best competitor -1.244
* scenario belgium_4g:train: 7.810 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs pensieve_v12: +0.055 (p 0.028)
* secondary, significantly worse: switches vs dashjs_throughput: +3.848 (p 1.3e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.266 (p 0.00061)
* secondary, significantly worse: switches vs hlsjs: +7.194 (p 6e-41)
* secondary, significantly worse: switches vs festive: +5.920 (p 2e-43)
* secondary, significantly worse: switches vs robustmpc: +3.211 (p 1.2e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.336 (p 7.1e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.118 (p 3.2e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.235 (p 3.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.305 (p 1.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.121 (p 3.3e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.058 (p 1e-15)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.509 (p 2.2e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.682 (p 4.4e-39)
* secondary, significantly worse: oscillations vs festive: +3.557 (p 6e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.668 (p 1.4e-31)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.364 (p 2e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.193 (p 0.87)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.007 (p 0.86)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.024 (p 0.34)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.031 (p 0.87)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.227 (p 0.86)
* secondary, worse mean (n.s.): switches vs bola: +0.353 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs bola: +0.208 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.394 (p 0.059)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.076 (p 0.41)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.028 (p 0.95)
