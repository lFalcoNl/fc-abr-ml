# v4 development run v4_d17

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
| o3_t2 | 12.061 | 4.803 | 1.216 | 3.742 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| c_rb8 | 12.063 | 4.741 | 1.221 | 3.708 |
| o2_t2 | 12.061 | 4.812 | 1.179 | 3.732 |
| o1_t2 | 12.063 | 4.733 | 1.216 | 3.701 |
| o3_t3 | 11.924 | 4.792 | **1.232** | 3.735 |
| o2_t3 | 11.924 | 4.794 | 1.208 | 3.727 |
| o3_t2_ff2 | 11.974 | 4.757 | 1.197 | 3.704 |
| o3_t2_norc | 12.059 | 4.821 | 1.211 | 3.750 |
| o2_t2_sf15 | 12.051 | 4.828 | 1.181 | 3.742 |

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
| o3_t2 | 14.427 | 14.214 | 11.704 | 12.022 | 0.499 | -1.439 | 5.958 | -1.945 | -5.858 | 0.672 | 11.672 | 12.951 | 7.257 | -0.910 | 14.700 | 9.501 | 6.978 | 8.935 | 4.251 | 2.805 | 2.027 | 1.322 | 3.294 | -5.074 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| c_rb8 | 14.427 | 14.214 | 11.704 | 12.061 | 0.498 | -1.487 | 6.060 | -1.922 | -5.850 | 0.672 | 11.672 | 12.951 | 7.257 | -0.923 | 14.700 | 9.505 | 6.978 | 8.998 | 4.097 | 2.811 | 2.037 | 0.381 | 3.393 | -4.997 |
| o2_t2 | 14.427 | 14.214 | 11.704 | 12.023 | 0.499 | -1.493 | 5.961 | -1.938 | -5.858 | 0.672 | 11.672 | 12.951 | 7.257 | -0.913 | 14.700 | 9.501 | 6.978 | 8.942 | 4.269 | 2.806 | 2.037 | 1.349 | 3.203 | -5.133 |
| o1_t2 | 14.427 | 14.214 | 11.704 | 12.048 | 0.498 | -1.488 | 6.060 | -1.923 | -5.858 | 0.672 | 11.672 | 12.951 | 7.257 | -0.924 | 14.700 | 9.505 | 6.978 | 8.942 | 4.100 | 2.811 | 2.037 | 1.413 | 3.227 | -5.031 |
| o3_t3 | 14.427 | 14.214 | 11.704 | 12.019 | 0.499 | -1.401 | 5.957 | -1.945 | -5.858 | 0.672 | 11.672 | 12.951 | 7.257 | -0.911 | 14.700 | 9.219 | 6.978 | 8.887 | 4.243 | 2.805 | 2.027 | 1.333 | 3.353 | -5.134 |
| o2_t3 | 14.427 | 14.214 | 11.704 | 12.019 | 0.499 | -1.494 | 5.961 | -1.938 | -5.858 | 0.672 | 11.672 | 12.951 | 7.257 | -0.913 | 14.700 | 9.219 | 6.978 | 8.894 | 4.246 | 2.806 | 2.037 | 1.362 | 3.295 | -5.151 |
| o3_t2_ff2 | 14.284 | 14.190 | 11.472 | 11.952 | 0.499 | -1.439 | 5.897 | -1.945 | -5.858 | 0.672 | 11.631 | 12.792 | 6.635 | -0.910 | 14.639 | 9.404 | 6.894 | 8.841 | 4.227 | 2.781 | 2.027 | 1.351 | 3.267 | -5.104 |
| o3_t2_norc | 14.427 | 14.214 | 11.722 | 12.072 | 0.499 | -1.439 | 5.886 | -1.945 | -5.858 | 0.672 | 11.139 | 12.956 | 7.302 | -0.910 | 14.700 | 9.497 | 7.017 | 9.026 | 4.258 | 2.815 | 2.027 | 1.317 | 3.302 | -5.075 |
| o2_t2_sf15 | 14.427 | 14.214 | 11.704 | 12.023 | 0.731 | -1.507 | 5.960 | -1.982 | -5.856 | 0.508 | 11.672 | 12.951 | 7.257 | -0.903 | 14.700 | 9.481 | 6.978 | 8.938 | 4.291 | 2.786 | 2.026 | 1.359 | 3.230 | -5.132 |

o3_t2: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
E: above the best competitor in 19/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
c_rb8: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:train, ireland_4g:train_B)
o2_t2: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
o1_t2: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
o3_t3: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
o2_t3: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
o3_t2_ff2: above the best competitor in 22/24 scenarios (not in: norway_3g:train, belgium_4g:train)
o3_t2_norc: above the best competitor in 21/24 scenarios (not in: norway_3g:train, belgium_4g:bicycle, belgium_4g:train)
o2_t2_sf15: above the best competitor in 21/24 scenarios (not in: norway_3g:train, norway_3g:car, belgium_4g:train)

## o3_t2 minus each competitor (paired; t-test with BH over 36 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.705 | [+1.533, +1.893] | 735/879 | 1e-64 | 3.6e-104 | BETTER |
| pooled | bola | +0.881 | [+0.758, +1.004] | 629/879 | 1.8e-40 | 1.8e-56 | BETTER |
| pooled | dashjs_dynamic | +2.185 | [+2.036, +2.348] | 803/879 | 1.1e-119 | 3.5e-126 | BETTER |
| pooled | bba0 | +9.237 | [+8.334, +10.178] | 719/879 | 8.5e-71 | 4.4e-96 | BETTER |
| pooled | hlsjs | +3.923 | [+3.419, +4.466] | 728/879 | 1.2e-43 | 1.6e-100 | BETTER |
| pooled | festive | +4.731 | [+4.369, +5.086] | 763/879 | 1.2e-108 | 2.7e-112 | BETTER |
| pooled | robustmpc | +0.858 | [+0.758, +0.957] | 725/879 | 5.4e-55 | 8.5e-82 | BETTER |
| pooled | pensieve_v12 | +1.693 | [+1.431, +1.983] | 687/879 | 2.9e-30 | 1.9e-59 | BETTER |
| pooled | pensieve_ctrl13 | +1.736 | [+1.460, +2.035] | 682/879 | 4e-30 | 6.7e-56 | BETTER |
| easy | dashjs_throughput | +1.137 | [+0.832, +1.441] | 32/37 | 1.2e-08 | 1.6e-08 | BETTER |
| easy | bola | +2.041 | [+1.621, +2.507] | 37/37 | 1.2e-10 | 1.3e-07 | BETTER |
| easy | dashjs_dynamic | +2.522 | [+2.044, +3.013] | 36/37 | 4.5e-12 | 5.6e-11 | BETTER |
| easy | bba0 | +0.558 | [+0.204, +0.932] | 28/37 | 0.0055 | 0.0055 | BETTER |
| easy | hlsjs | +2.246 | [+1.429, +3.136] | 27/37 | 1.5e-05 | 4e-05 | BETTER |
| easy | festive | +11.823 | [+10.764, +12.831] | 37/37 | 3.9e-22 | 1.3e-07 | BETTER |
| easy | robustmpc | +1.542 | [+1.214, +1.881] | 36/37 | 9.6e-11 | 1.3e-10 | BETTER |
| easy | pensieve_v12 | +1.595 | [+0.754, +2.578] | 31/37 | 0.0019 | 5.7e-05 | BETTER |
| easy | pensieve_ctrl13 | +1.449 | [+0.633, +2.365] | 29/37 | 0.0028 | 0.00077 | BETTER |
| medium | dashjs_throughput | +1.714 | [+1.484, +1.990] | 422/507 | 1.6e-34 | 1.9e-59 | BETTER |
| medium | bola | +0.996 | [+0.845, +1.146] | 374/507 | 7.2e-33 | 2.3e-37 | BETTER |
| medium | dashjs_dynamic | +2.313 | [+2.117, +2.520] | 470/507 | 2.9e-76 | 1.7e-74 | BETTER |
| medium | bba0 | +9.586 | [+8.382, +10.851] | 413/507 | 7.4e-43 | 1.3e-55 | BETTER |
| medium | hlsjs | +3.982 | [+3.374, +4.641] | 418/507 | 3.2e-30 | 9.2e-58 | BETTER |
| medium | festive | +5.373 | [+4.897, +5.850] | 446/507 | 2.9e-75 | 1.2e-68 | BETTER |
| medium | robustmpc | +0.873 | [+0.742, +1.001] | 424/507 | 3.6e-34 | 1.2e-47 | BETTER |
| medium | pensieve_v12 | +1.814 | [+1.429, +2.239] | 383/507 | 6.1e-17 | 1.5e-29 | BETTER |
| medium | pensieve_ctrl13 | +1.823 | [+1.425, +2.256] | 382/507 | 1.5e-16 | 2.6e-27 | BETTER |
| hard | dashjs_throughput | +1.755 | [+1.489, +2.042] | 281/335 | 1.6e-29 | 9e-42 | BETTER |
| hard | bola | +0.579 | [+0.367, +0.794] | 218/335 | 2.1e-07 | 1.6e-13 | BETTER |
| hard | dashjs_dynamic | +1.954 | [+1.699, +2.218] | 297/335 | 1.1e-37 | 7.8e-48 | BETTER |
| hard | bba0 | +9.667 | [+8.205, +11.183] | 278/335 | 9e-30 | 4.8e-41 | BETTER |
| hard | hlsjs | +4.020 | [+3.128, +5.085] | 283/335 | 9.2e-15 | 4.8e-41 | BETTER |
| hard | festive | +2.975 | [+2.483, +3.473] | 280/335 | 1.5e-26 | 1.7e-38 | BETTER |
| hard | robustmpc | +0.759 | [+0.594, +0.926] | 265/335 | 6.1e-17 | 4.9e-30 | BETTER |
| hard | pensieve_v12 | +1.522 | [+1.160, +1.912] | 273/335 | 3.1e-14 | 7e-29 | BETTER |
| hard | pensieve_ctrl13 | +1.635 | [+1.250, +2.052] | 271/335 | 1.5e-14 | 1.2e-28 | BETTER |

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
| o3_t2 | 3.742 | 2.447 | -1.801 | -10.234 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| c_rb8 | 3.708 | 2.462 | -1.713 | -10.937 |
| o2_t2 | 3.732 | 2.455 | -1.801 | -10.459 |
| o1_t2 | 3.701 | 2.462 | -1.726 | -10.981 |
| o3_t3 | 3.735 | 2.421 | -1.801 | -10.094 |
| o2_t3 | 3.727 | 2.447 | -1.801 | -10.388 |
| o3_t2_ff2 | 3.704 | 2.455 | -1.801 | -10.254 |
| o3_t2_norc | 3.750 | 2.424 | -1.798 | -10.204 |
| o2_t2_sf15 | 3.742 | 2.447 | -1.798 | -10.379 |

o3_t2 CVaR10 minus each competitor's: dashjs_throughput +4.769, bola +0.724, dashjs_dynamic +4.072, bba0 +37.833, hlsjs +14.155, festive +2.010, robustmpc +0.145, pensieve_v12 +5.323, pensieve_ctrl13 +5.854

## Every benchmark metric, pooled (mean per session; last columns: o3_t2 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | o3_t2 | E | c_rb8 | o2_t2 | o1_t2 | o3_t3 | o2_t3 | o3_t2_ff2 | o3_t2_norc | o2_t2_sf15 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 2.048 | 2.006 | 3.742 | 3.785 | 3.708 | 3.732 | 3.701 | 3.735 | 3.727 | 3.704 | 3.750 | 3.742 | +0.858 | 4.9e-82 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 4.395 | 4.571 | 5.040 | 5.497 | 5.086 | 5.055 | 5.071 | 5.015 | 5.037 | 4.982 | 5.057 | 5.051 | +0.751 | 6.1e-92 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -0.032 | -1.189 | -0.299 | -0.113 | -0.280 | 0.017 | -0.078 | -0.011 | -0.047 | -0.062 | +1.168 | 2.1e-62 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.033 | 2.073 | 2.043 | 2.037 | 2.040 | 2.031 | 2.036 | 2.036 | 2.052 | 2.035 | +0.084 | 3.4e-30 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 6.287 | 6.231 | 8.424 | 8.862 | 8.528 | 8.455 | 8.503 | 8.408 | 8.442 | 8.424 | 8.466 | 8.442 | +0.660 | 5.3e-68 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.880 | 2.916 | 2.898 | 2.885 | 2.895 | 2.875 | 2.882 | 2.887 | 2.885 | 2.882 | +0.106 | 2.6e-47 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.073 | 6.741 | 6.175 | 6.104 | 6.148 | 6.035 | 6.077 | 6.024 | 6.088 | 6.090 | +0.906 | 2.6e-110 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.421 | 0.475 | 0.554 | 0.641 | 0.577 | 0.562 | 0.572 | 0.551 | 0.560 | 0.552 | 0.555 | 0.556 | +0.078 | 2.1e-100 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 40.5% | 37.7% | 54.0% | 58.6% | 55.5% | 54.4% | 55.2% | 53.9% | 54.3% | 54.1% | 54.2% | 54.1% | +0.038 | 2.5e-27 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 3.768 | 5.499 | 4.104 | 3.871 | 4.067 | 3.689 | 3.814 | 3.685 | 3.802 | 3.813 | +0.232 | 0.17 | tie |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.604 | 0.999 | 0.647 | 0.617 | 0.639 | 0.603 | 0.615 | 0.579 | 0.619 | 0.612 | +0.005 | 0.66 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 34.1% | 39.0% | 31.2% | 46.8% | 32.5% | 31.5% | 32.3% | 31.3% | 31.5% | 29.0% | 31.2% | 30.9% | +0.024 | 0.12 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.031 | 0.035 | 0.014 | 0.021 | 0.015 | 0.014 | 0.015 | 0.014 | 0.014 | 0.013 | 0.014 | 0.014 | +0.001 | 0.16 | tie |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 8.3e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.185 | 10.453 | 10.659 | 10.319 | 10.524 | 10.124 | 10.289 | 10.334 | 10.157 | 10.224 | +3.011 | 1.3e-65 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.556 | 0.615 | 0.582 | 0.562 | 0.574 | 0.550 | 0.559 | 0.572 | 0.551 | 0.558 | +0.193 | 1.4e-77 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.073 | 6.741 | 6.175 | 6.104 | 6.148 | 6.035 | 6.077 | 6.024 | 6.088 | 6.090 | +0.906 | 2.6e-110 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 3.209 | 3.508 | 1.776 | 2.341 | 1.885 | 1.809 | 1.873 | 1.750 | 1.791 | 1.748 | 1.787 | 1.790 | -0.146 | 1.5e-33 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.556 | 0.615 | 0.582 | 0.562 | 0.574 | 0.550 | 0.559 | 0.572 | 0.551 | 0.558 | +0.193 | 1.4e-77 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 2.830 | 2.837 | 3.130 | 3.251 | 3.158 | 3.138 | 3.153 | 3.125 | 3.135 | 3.131 | 3.141 | 3.133 | +0.127 | 6e-51 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.119 | 4.044 | 4.348 | 4.197 | 4.332 | 4.343 | 4.335 | 4.348 | 4.344 | 4.360 | 4.343 | 4.346 | -0.003 | 1.3e-13 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.447 | 0.533 | 0.185 | 0.305 | 0.198 | 0.189 | 0.196 | 0.184 | 0.188 | 0.177 | 0.189 | 0.187 | +0.001 | 0.53 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 3.409 | 4.324 | 3.598 | 3.470 | 3.580 | 3.373 | 3.457 | 3.341 | 3.430 | 3.437 | -0.321 | 4.6e-36 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.592 | 2.547 | 3.174 | 3.533 | 3.185 | 3.176 | 3.187 | 3.175 | 3.179 | 3.046 | 3.249 | 3.172 | +0.871 | 3e-16 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.5% | 15.5% | 13.9% | 13.0% | 13.7% | 13.8% | 13.7% | 13.9% | 13.8% | 13.8% | 13.2% | 13.8% | +0.020 | 5.2e-27 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.570 | 1.701 | 1.794 | 1.849 | 1.804 | 1.799 | 1.803 | 1.796 | 1.801 | 1.745 | 1.744 | 1.789 | +0.403 | 4.9e-76 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.744 | 3.785 | 3.916 | 3.790 | 3.851 | 3.720 | 3.780 | 3.792 | 3.725 | 3.699 | +2.582 | 6.1e-92 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 138.270 | 144.918 | 148.934 | 165.317 | 151.430 | 149.693 | 150.777 | 148.014 | 149.038 | 147.741 | 149.309 | 149.357 | +22.208 | 2.6e-110 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 12.075 | 11.743 | 11.435 | 10.756 | 11.337 | 11.400 | 11.357 | 11.448 | 11.408 | 11.466 | 11.418 | 11.442 | -0.335 | 1.9e-70 | worse |
| decision time ms | 0.017 | 0.021 | 0.022 | 0.016 | 0.018 | 0.021 | 1.861 | 0.445 | 0.446 | 20.643 | 20.987 | 20.541 | 20.604 | 20.629 | 20.677 | 20.630 | 20.672 | 21.060 | 20.611 | +18.782 | 5.6e-144 | worse |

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
| c_rb8 | 4.738 / 0.301 / 3.34 | 0.857 / 0.278 / 1.53 | 5.086 / 0.267 / 5.28 | 3.979 / 0.347 / 4.57 |
| o3_t2 | 4.715 / 0.288 / 3.25 | 0.868 / 0.246 / 1.45 | 5.048 / 0.244 / 5.27 | 4.035 / 0.339 / 4.10 |
| o2_t2 | 4.701 / 0.288 / 3.33 | 0.866 / 0.254 / 1.48 | 5.052 / 0.244 / 5.27 | 4.023 / 0.342 / 4.24 |
| o1_t2 | 4.736 / 0.301 / 3.34 | 0.857 / 0.278 / 1.53 | 5.080 / 0.267 / 5.28 | 3.970 / 0.344 / 4.51 |
| o3_t3 | 4.726 / 0.288 / 3.23 | 0.868 / 0.246 / 1.45 | 5.045 / 0.244 / 5.27 | 4.025 / 0.341 / 3.98 |
| o2_t3 | 4.702 / 0.288 / 3.33 | 0.865 / 0.254 / 1.48 | 5.049 / 0.244 / 5.27 | 4.016 / 0.342 / 4.15 |
| o3_t2_ff2 | 4.627 / 0.260 / 3.24 | 0.826 / 0.246 / 1.45 | 5.036 / 0.233 / 5.16 | 4.001 / 0.312 / 3.99 |
| o3_t2_norc | 4.727 / 0.288 / 3.25 | 0.854 / 0.246 / 1.45 | 5.032 / 0.244 / 5.37 | 4.052 / 0.339 / 4.13 |
| o2_t2_sf15 | 4.730 / 0.260 / 3.21 | 0.874 / 0.254 / 1.45 | 5.037 / 0.244 / 5.27 | 4.035 / 0.337 / 4.17 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 19/24 | 5 | 38 | 1 |
| c_rb8 | 3.708 | 12.063 | 4.741 | 1.221 | 21/24 | 4 | 29 | 3 |
| o3_t2 | 3.742 | 12.061 | 4.803 | 1.216 | 22/24 | 3 | 25 | 5 |
| o2_t2 | 3.732 | 12.061 | 4.812 | 1.179 | 22/24 | 4 | 26 | 6 |
| o1_t2 | 3.701 | 12.063 | 4.733 | 1.216 | 22/24 | 3 | 27 | 6 |
| o3_t3 | 3.735 | 11.924 | 4.792 | 1.232 | 22/24 | 5 | 25 | 4 |
| o2_t3 | 3.727 | 11.924 | 4.794 | 1.208 | 22/24 | 6 | 26 | 5 |
| o3_t2_ff2 | 3.704 | 11.974 | 4.757 | 1.197 | 22/24 | 4 | 24 | 5 |
| o3_t2_norc | 3.750 | 12.059 | 4.821 | 1.211 | 21/24 | 4 | 25 | 5 |
| o2_t2_sf15 | 3.742 | 12.051 | 4.828 | 1.181 | 21/24 | 5 | 25 | 6 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | c_rb8 | o3_t2 | o2_t2 | o1_t2 | o3_t3 | o2_t3 | o3_t2_ff2 | o3_t2_norc | o2_t2_sf15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 8.159 | 9.074 | 5.499 | 4.104 | 3.768 | 3.871 | 4.067 | 3.689 | 3.814 | 3.685 | 3.802 | 3.813 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 1.461 | 1.742 | 0.999 | 0.647 | 0.604 | 0.617 | 0.639 | 0.603 | 0.615 | 0.579 | 0.619 | 0.612 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.341 | 0.390 | 0.468 | 0.325 | 0.312 | 0.315 | 0.323 | 0.313 | 0.315 | 0.290 | 0.312 | 0.309 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.834 | 5.260 | 4.324 | 3.598 | 3.409 | 3.470 | 3.580 | 3.373 | 3.457 | 3.341 | 3.430 | 3.437 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 8.531 | 8.790 | 10.453 | 10.659 | 10.185 | 10.319 | 10.524 | 10.124 | 10.289 | 10.334 | 10.157 | 10.224 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.380 | 0.395 | 0.615 | 0.582 | 0.556 | 0.562 | 0.574 | 0.550 | 0.559 | 0.572 | 0.551 | 0.558 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.275 | 3.527 | 3.785 | 3.916 | 3.744 | 3.790 | 3.851 | 3.720 | 3.780 | 3.792 | 3.725 | 3.699 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 5.638 | 5.909 | 6.741 | 6.175 | 6.073 | 6.104 | 6.148 | 6.035 | 6.077 | 6.024 | 6.088 | 6.090 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.505 | 2.482 | 2.916 | 2.898 | 2.880 | 2.885 | 2.895 | 2.875 | 2.882 | 2.887 | 2.885 | 2.882 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -4.772 | -5.449 | -1.189 | -0.299 | -0.032 | -0.113 | -0.280 | 0.017 | -0.078 | -0.011 | -0.047 | -0.062 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 1.529 | 1.587 | 2.073 | 2.043 | 2.033 | 2.037 | 2.040 | 2.031 | 2.036 | 2.036 | 2.052 | 2.035 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 1.668 | 1.611 | 3.170 | 3.126 | 3.186 | 3.170 | 3.127 | 3.185 | 3.168 | 3.132 | 3.199 | 3.185 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 0.907 | 0.822 | 1.940 | 1.963 | 2.075 | 2.046 | 1.979 | 2.084 | 2.050 | 1.988 | 2.096 | 2.070 |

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

### all / c_rb8: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.487 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* scenario ireland_4g:train_B: 0.381 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.401 (p 0.0062)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.568 (p 0.0017)
* secondary, significantly worse: stall events vs robustmpc: +0.048 (p 0.032)
* secondary, significantly worse: sessions with a stall vs bola: +0.046 (p 0.00065)
* secondary, significantly worse: sessions with a stall vs festive: +0.100 (p 2.3e-10)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.038 (p 0.013)
* secondary, significantly worse: longest stall s vs bola: +0.493 (p 1.2e-05)
* secondary, significantly worse: longest stall s vs festive: +0.662 (p 0.00012)
* secondary, significantly worse: switches vs dashjs_throughput: +3.793 (p 4.6e-103)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.370 (p 0.015)
* secondary, significantly worse: switches vs hlsjs: +8.408 (p 8.6e-132)
* secondary, significantly worse: switches vs festive: +7.233 (p 1.3e-137)
* secondary, significantly worse: switches vs robustmpc: +3.485 (p 4.8e-77)
* secondary, significantly worse: switches vs pensieve_v12: +2.127 (p 2.5e-39)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.869 (p 4e-31)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.208 (p 2.7e-102)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.443 (p 1.1e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.532 (p 5.7e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.219 (p 2.8e-92)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.201 (p 2.5e-79)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.187 (p 4.5e-64)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.355 (p 1.3e-81)
* secondary, significantly worse: oscillations vs hlsjs: +3.804 (p 6.7e-123)
* secondary, significantly worse: oscillations vs festive: +3.716 (p 9.4e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.754 (p 8e-98)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.641 (p 6.5e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.389 (p 6e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.126 (p 2.5e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.587 (p 7.8e-42)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.297 (p 0.061)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.006 (p 0.71)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.012 (p 0.15)

### all / o3_t2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.439 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs bola: +0.032 (p 0.02)
* secondary, significantly worse: sessions with a stall vs festive: +0.086 (p 2.7e-08)
* secondary, significantly worse: longest stall s vs bola: +0.304 (p 0.00041)
* secondary, significantly worse: longest stall s vs festive: +0.473 (p 0.00048)
* secondary, significantly worse: switches vs dashjs_throughput: +3.320 (p 2.4e-84)
* secondary, significantly worse: switches vs hlsjs: +7.935 (p 2.1e-131)
* secondary, significantly worse: switches vs festive: +6.760 (p 1.1e-135)
* secondary, significantly worse: switches vs robustmpc: +3.011 (p 1.6e-65)
* secondary, significantly worse: switches vs pensieve_v12: +1.654 (p 6.1e-26)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.396 (p 1e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.182 (p 6.4e-77)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.418 (p 4.2e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.506 (p 1.4e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.193 (p 1.6e-77)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.175 (p 2.8e-63)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.161 (p 4.3e-48)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.183 (p 3.2e-73)
* secondary, significantly worse: oscillations vs hlsjs: +3.633 (p 3.4e-121)
* secondary, significantly worse: oscillations vs festive: +3.544 (p 6.7e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.582 (p 5.7e-92)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.469 (p 3e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.217 (p 0.00075)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.228 (p 2.9e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.688 (p 7.5e-45)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.031 (p 0.00024)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.065 (p 0.44)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.232 (p 0.16)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.005 (p 0.67)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.11)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.017 (p 0.12)

### all / o2_t2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* scenario norway_3g:train: -1.493 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: rebuffer s vs robustmpc: +0.335 (p 0.03)
* secondary, significantly worse: sessions with a stall vs bola: +0.035 (p 0.0093)
* secondary, significantly worse: sessions with a stall vs festive: +0.090 (p 6.9e-09)
* secondary, significantly worse: longest stall s vs bola: +0.365 (p 3.2e-05)
* secondary, significantly worse: longest stall s vs festive: +0.534 (p 0.00011)
* secondary, significantly worse: switches vs dashjs_throughput: +3.453 (p 4.6e-88)
* secondary, significantly worse: switches vs hlsjs: +8.068 (p 1.6e-131)
* secondary, significantly worse: switches vs festive: +6.893 (p 5.1e-136)
* secondary, significantly worse: switches vs robustmpc: +3.144 (p 1.1e-68)
* secondary, significantly worse: switches vs pensieve_v12: +1.787 (p 3.3e-29)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.529 (p 7.6e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.189 (p 4.3e-82)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.424 (p 3e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.512 (p 7.8e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.200 (p 2e-81)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.182 (p 2e-66)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.167 (p 4.4e-52)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.229 (p 2.5e-75)
* secondary, significantly worse: oscillations vs hlsjs: +3.678 (p 2.4e-121)
* secondary, significantly worse: oscillations vs festive: +3.589 (p 3.5e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.628 (p 1.5e-93)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.514 (p 3.3e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.263 (p 0.00012)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.197 (p 2.8e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.657 (p 1.5e-43)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.025 (p 0.0041)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.168 (p 0.082)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.064 (p 0.26)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.017 (p 0.41)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.027 (p 0.07)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.030 (p 0.43)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.011 (p 0.49)

### all / o1_t2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.488 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: rebuffer s vs bola: +0.363 (p 0.021)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.530 (p 0.0053)
* secondary, significantly worse: sessions with a stall vs bola: +0.043 (p 0.0012)
* secondary, significantly worse: sessions with a stall vs festive: +0.098 (p 5.9e-10)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.035 (p 0.019)
* secondary, significantly worse: longest stall s vs bola: +0.475 (p 1.9e-05)
* secondary, significantly worse: longest stall s vs festive: +0.644 (p 0.0001)
* secondary, significantly worse: switches vs dashjs_throughput: +3.659 (p 3.4e-97)
* secondary, significantly worse: switches vs hlsjs: +8.274 (p 1.1e-131)
* secondary, significantly worse: switches vs festive: +7.099 (p 4.8e-137)
* secondary, significantly worse: switches vs robustmpc: +3.350 (p 4.9e-74)
* secondary, significantly worse: switches vs pensieve_v12: +1.993 (p 2.7e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.735 (p 1.4e-27)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.201 (p 6.5e-94)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.436 (p 1.8e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.524 (p 1.9e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.212 (p 5.6e-88)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.194 (p 4.2e-74)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.179 (p 5.4e-60)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.290 (p 6.9e-79)
* secondary, significantly worse: oscillations vs hlsjs: +3.739 (p 2.1e-122)
* secondary, significantly worse: oscillations vs festive: +3.651 (p 2.9e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.689 (p 8.4e-96)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.576 (p 4.2e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.324 (p 8e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.153 (p 6.1e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.613 (p 1.4e-42)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.260 (p 0.1)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.040 (p 0.071)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.84)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.235 (p 0.077)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.016 (p 0.06)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.001 (p 0.7)

### all / o3_t3: failed checks

* mean easy vs bba0: tie (+0.421, p 0.089)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* scenario norway_3g:train: -1.401 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs bola: +0.033 (p 0.015)
* secondary, significantly worse: sessions with a stall vs festive: +0.088 (p 1.6e-08)
* secondary, significantly worse: longest stall s vs bola: +0.268 (p 0.00067)
* secondary, significantly worse: longest stall s vs festive: +0.437 (p 0.0014)
* secondary, significantly worse: switches vs dashjs_throughput: +3.258 (p 2.5e-81)
* secondary, significantly worse: switches vs hlsjs: +7.874 (p 9.8e-131)
* secondary, significantly worse: switches vs festive: +6.699 (p 2e-134)
* secondary, significantly worse: switches vs robustmpc: +2.950 (p 2.4e-62)
* secondary, significantly worse: switches vs pensieve_v12: +1.593 (p 5e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.334 (p 2.8e-18)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.177 (p 1.3e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.412 (p 7.9e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.501 (p 2.5e-140)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.188 (p 1.9e-72)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.170 (p 2.1e-60)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.156 (p 5.1e-45)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.159 (p 8e-72)
* secondary, significantly worse: oscillations vs hlsjs: +3.609 (p 4.3e-120)
* secondary, significantly worse: oscillations vs festive: +3.520 (p 5.9e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.559 (p 5e-91)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.445 (p 7.2e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.193 (p 0.0016)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.266 (p 9e-17)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.726 (p 4.1e-45)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.036 (p 6.6e-05)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.153 (p 0.25)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.003 (p 0.71)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.025 (p 0.096)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.022 (p 0.054)

### all / o2_t3: failed checks

* mean easy vs bba0: tie (+0.421, p 0.089)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: rebuffer s vs robustmpc: +0.278 (p 0.036)
* secondary, significantly worse: sessions with a stall vs bola: +0.035 (p 0.0093)
* secondary, significantly worse: sessions with a stall vs festive: +0.090 (p 6.9e-09)
* secondary, significantly worse: longest stall s vs bola: +0.352 (p 5.1e-05)
* secondary, significantly worse: longest stall s vs festive: +0.521 (p 0.00015)
* secondary, significantly worse: switches vs dashjs_throughput: +3.423 (p 1.9e-86)
* secondary, significantly worse: switches vs hlsjs: +8.039 (p 6.3e-131)
* secondary, significantly worse: switches vs festive: +6.863 (p 1.4e-135)
* secondary, significantly worse: switches vs robustmpc: +3.115 (p 4.8e-67)
* secondary, significantly worse: switches vs pensieve_v12: +1.758 (p 3.8e-28)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.499 (p 4e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.186 (p 2.8e-80)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.421 (p 3.6e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.509 (p 1.5e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.197 (p 4.1e-78)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.179 (p 1.1e-64)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.164 (p 4.1e-50)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.220 (p 2.5e-74)
* secondary, significantly worse: oscillations vs hlsjs: +3.669 (p 6.6e-121)
* secondary, significantly worse: oscillations vs festive: +3.580 (p 7.7e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.619 (p 6.5e-93)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.505 (p 4.5e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.254 (p 0.00015)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.224 (p 1.2e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.684 (p 8.4e-44)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.028 (p 0.0022)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.111 (p 0.096)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.007 (p 0.28)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.016 (p 0.43)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.027 (p 0.07)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.014 (p 0.37)

### all / o3_t2_ff2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.184
* scenario norway_3g:train: -1.439 vs best competitor -1.244
* scenario belgium_4g:train: 6.635 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs festive: +0.065 (p 1.1e-05)
* secondary, significantly worse: longest stall s vs bola: +0.236 (p 0.0096)
* secondary, significantly worse: longest stall s vs festive: +0.404 (p 0.005)
* secondary, significantly worse: switches vs dashjs_throughput: +3.469 (p 1.6e-90)
* secondary, significantly worse: switches vs hlsjs: +8.084 (p 1.3e-133)
* secondary, significantly worse: switches vs festive: +6.909 (p 2.3e-136)
* secondary, significantly worse: switches vs robustmpc: +3.160 (p 2.8e-72)
* secondary, significantly worse: switches vs pensieve_v12: +1.803 (p 7.9e-30)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.545 (p 6.2e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.199 (p 5.5e-85)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.434 (p 2.2e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.522 (p 1.4e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.210 (p 9.1e-88)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.192 (p 2.2e-68)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.177 (p 1.1e-52)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.231 (p 2.6e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.680 (p 6e-124)
* secondary, significantly worse: oscillations vs festive: +3.592 (p 1.7e-123)
* secondary, significantly worse: oscillations vs robustmpc: +2.630 (p 5.8e-95)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.516 (p 1.9e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.265 (p 0.00012)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.277 (p 1.9e-24)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.737 (p 3e-52)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.023 (p 0.0011)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.148 (p 0.7)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.010 (p 0.45)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.002 (p 0.92)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.046 (p 0.42)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.009 (p 0.42)

### all / o3_t2_norc: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.439 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.139 vs best competitor 11.464
* scenario belgium_4g:train: 7.302 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs bola: +0.032 (p 0.02)
* secondary, significantly worse: sessions with a stall vs festive: +0.086 (p 2.7e-08)
* secondary, significantly worse: longest stall s vs bola: +0.325 (p 0.00011)
* secondary, significantly worse: longest stall s vs festive: +0.493 (p 0.00028)
* secondary, significantly worse: switches vs dashjs_throughput: +3.291 (p 1.5e-84)
* secondary, significantly worse: switches vs hlsjs: +7.907 (p 2.3e-131)
* secondary, significantly worse: switches vs festive: +6.732 (p 6.5e-136)
* secondary, significantly worse: switches vs robustmpc: +2.983 (p 1.2e-65)
* secondary, significantly worse: switches vs pensieve_v12: +1.626 (p 1.5e-25)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.367 (p 1.5e-19)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.178 (p 5.7e-77)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.413 (p 4.1e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.502 (p 1.4e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.189 (p 3e-75)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.171 (p 1.4e-62)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.157 (p 1.7e-47)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.164 (p 2e-73)
* secondary, significantly worse: oscillations vs hlsjs: +3.613 (p 5e-121)
* secondary, significantly worse: oscillations vs festive: +3.524 (p 9e-121)
* secondary, significantly worse: oscillations vs robustmpc: +2.563 (p 3.5e-92)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.449 (p 3.1e-07)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.198 (p 0.00071)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.213 (p 1.3e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.673 (p 8.4e-43)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.026 (p 0.00066)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.099 (p 0.27)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.266 (p 0.11)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.019 (p 0.3)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.11)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.011 (p 0.23)

### all / o2_t2_sf15: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario norway_3g:train: -1.507 vs best competitor -1.244
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: sessions with a stall vs bola: +0.030 (p 0.027)
* secondary, significantly worse: sessions with a stall vs festive: +0.084 (p 4.5e-08)
* secondary, significantly worse: longest stall s vs bola: +0.332 (p 0.00021)
* secondary, significantly worse: longest stall s vs festive: +0.501 (p 0.00035)
* secondary, significantly worse: switches vs dashjs_throughput: +3.358 (p 2.5e-87)
* secondary, significantly worse: switches vs hlsjs: +7.974 (p 1.1e-131)
* secondary, significantly worse: switches vs festive: +6.799 (p 7.8e-136)
* secondary, significantly worse: switches vs robustmpc: +3.050 (p 1.4e-66)
* secondary, significantly worse: switches vs pensieve_v12: +1.693 (p 4e-27)
* secondary, significantly worse: switches vs pensieve_ctrl13: +1.435 (p 4.4e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.184 (p 1.7e-80)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.420 (p 3.4e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.508 (p 3.6e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.195 (p 2.3e-78)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.177 (p 6.2e-65)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.163 (p 5.1e-49)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.138 (p 1.2e-72)
* secondary, significantly worse: oscillations vs hlsjs: +3.587 (p 9.7e-121)
* secondary, significantly worse: oscillations vs festive: +3.498 (p 2e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.537 (p 5.1e-91)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.423 (p 4.4e-06)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.172 (p 0.002)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.211 (p 7e-17)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.671 (p 1.6e-44)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.029 (p 0.00057)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.109 (p 0.23)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.006 (p 0.55)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.277 (p 0.1)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.013 (p 0.56)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.022 (p 0.15)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.014 (p 0.2)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 39 | 2 |
| c_rb8 | 3.979 | 11.103 | 5.342 | 1.383 | 9/10 | 3 | 30 | 3 |
| o3_t2 | 4.035 | 11.101 | 5.440 | 1.391 | 10/10 | 2 | 30 | 2 |
| o2_t2 | 4.023 | 11.101 | 5.454 | 1.342 | 10/10 | 3 | 31 | 2 |
| o1_t2 | 3.970 | 11.103 | 5.331 | 1.376 | 10/10 | 2 | 30 | 3 |
| o3_t3 | 4.025 | 10.905 | 5.423 | 1.409 | 10/10 | 3 | 29 | 2 |
| o2_t3 | 4.016 | 10.905 | 5.427 | 1.383 | 10/10 | 4 | 30 | 2 |
| o3_t2_ff2 | 4.001 | 11.015 | 5.397 | 1.373 | 10/10 | 2 | 26 | 5 |
| o3_t2_norc | 4.052 | 11.098 | 5.467 | 1.395 | 10/10 | 2 | 31 | 2 |
| o2_t2_sf15 | 4.035 | 11.087 | 5.470 | 1.352 | 10/10 | 3 | 30 | 2 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | c_rb8 | o3_t2 | o2_t2 | o1_t2 | o3_t3 | o2_t3 | o3_t2_ff2 | o3_t2_norc | o2_t2_sf15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 9.947 | 11.158 | 6.564 | 4.570 | 4.099 | 4.237 | 4.514 | 3.984 | 4.152 | 3.991 | 4.135 | 4.170 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.737 | 2.119 | 1.120 | 0.654 | 0.615 | 0.625 | 0.642 | 0.615 | 0.624 | 0.585 | 0.629 | 0.622 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.392 | 0.449 | 0.539 | 0.347 | 0.339 | 0.342 | 0.344 | 0.341 | 0.342 | 0.312 | 0.339 | 0.337 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 5.283 | 5.834 | 4.745 | 3.664 | 3.381 | 3.471 | 3.638 | 3.328 | 3.452 | 3.287 | 3.407 | 3.438 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 8.766 | 8.371 | 11.041 | 11.263 | 10.700 | 10.822 | 11.076 | 10.631 | 10.792 | 10.854 | 10.675 | 10.747 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.427 | 0.413 | 0.741 | 0.692 | 0.658 | 0.666 | 0.681 | 0.652 | 0.663 | 0.675 | 0.654 | 0.662 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.066 | 2.981 | 3.839 | 3.975 | 3.766 | 3.803 | 3.893 | 3.749 | 3.797 | 3.820 | 3.766 | 3.729 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 5.947 | 6.343 | 7.382 | 6.659 | 6.528 | 6.569 | 6.621 | 6.474 | 6.531 | 6.476 | 6.552 | 6.554 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 2.522 | 2.504 | 3.042 | 3.025 | 3.000 | 3.007 | 3.020 | 2.992 | 3.003 | 3.012 | 3.008 | 3.004 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -6.180 | -7.005 | -1.607 | -0.246 | 0.137 | 0.029 | -0.217 | 0.206 | 0.082 | 0.178 | 0.129 | 0.088 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 1.638 | 1.727 | 2.282 | 2.257 | 2.249 | 2.253 | 2.252 | 2.245 | 2.251 | 2.254 | 2.274 | 2.251 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 1.349 | 1.378 | 3.260 | 3.287 | 3.377 | 3.357 | 3.289 | 3.373 | 3.354 | 3.326 | 3.398 | 3.373 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 0.495 | 0.552 | 1.777 | 1.903 | 2.060 | 2.025 | 1.927 | 2.070 | 2.029 | 1.975 | 2.091 | 2.050 |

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

### irish4g / c_rb8: failed checks

* mean easy vs bba0: tie (+0.475, p 0.054)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* scenario ireland_4g:train_B: 0.381 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.678 (p 6.2e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.580 (p 0.0005)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.757 (p 9e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.088 (p 0.0033)
* secondary, significantly worse: sessions with a stall vs bola: +0.078 (p 4.1e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.153 (p 1.7e-14)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.064 (p 0.00053)
* secondary, significantly worse: longest stall s vs bola: +0.734 (p 8.9e-07)
* secondary, significantly worse: longest stall s vs festive: +0.890 (p 1.3e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.747 (p 2.8e-71)
* secondary, significantly worse: switches vs hlsjs: +8.985 (p 1.8e-90)
* secondary, significantly worse: switches vs festive: +7.858 (p 2.6e-94)
* secondary, significantly worse: switches vs robustmpc: +3.600 (p 9.4e-55)
* secondary, significantly worse: switches vs pensieve_v12: +2.497 (p 6.4e-35)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.892 (p 2.4e-46)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.246 (p 2.4e-71)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.540 (p 8.8e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.637 (p 3.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.261 (p 4e-70)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.265 (p 4.5e-67)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.279 (p 7.6e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.271 (p 6.9e-54)
* secondary, significantly worse: oscillations vs hlsjs: +3.856 (p 3.4e-85)
* secondary, significantly worse: oscillations vs festive: +3.785 (p 3.4e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.788 (p 1.8e-68)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.908 (p 8.7e-15)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.993 (p 2.3e-16)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.168 (p 1.2e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.690 (p 8.2e-30)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.026 (p 0.011)
* secondary, worse mean (n.s.): stall events vs bola: +0.031 (p 0.14)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.022 (p 0.21)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.015 (p 0.23)

### irish4g / o3_t2: failed checks

* mean easy vs bba0: tie (+0.473, p 0.055)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* secondary, significantly worse: rebuffer s vs bola: +0.207 (p 0.023)
* secondary, significantly worse: rebuffer s vs festive: +0.109 (p 0.047)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.286 (p 0.022)
* secondary, significantly worse: sessions with a stall vs bola: +0.069 (p 4.5e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.144 (p 3.7e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.056 (p 0.0022)
* secondary, significantly worse: longest stall s vs bola: +0.452 (p 6.3e-05)
* secondary, significantly worse: longest stall s vs festive: +0.608 (p 8e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.185 (p 4.6e-55)
* secondary, significantly worse: switches vs hlsjs: +8.422 (p 4.4e-90)
* secondary, significantly worse: switches vs festive: +7.295 (p 3.1e-93)
* secondary, significantly worse: switches vs robustmpc: +3.037 (p 6.7e-45)
* secondary, significantly worse: switches vs pensieve_v12: +1.934 (p 3.7e-23)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.329 (p 6.8e-34)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.213 (p 2.5e-51)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.506 (p 2.8e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.604 (p 1.5e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.228 (p 2.3e-58)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.231 (p 7.7e-53)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.245 (p 7.6e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.063 (p 1e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.647 (p 6.1e-84)
* secondary, significantly worse: oscillations vs festive: +3.576 (p 5.8e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.580 (p 3.7e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.700 (p 1.3e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.785 (p 1.8e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.299 (p 9.8e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.821 (p 3.8e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.051 (p 6.3e-07)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.040 (p 0.00011)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.049 (p 0.081)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.46)

### irish4g / o2_t2: failed checks

* mean easy vs bba0: tie (+0.473, p 0.055)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* secondary, significantly worse: rebuffer s vs bola: +0.345 (p 0.0015)
* secondary, significantly worse: rebuffer s vs festive: +0.248 (p 0.0051)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.425 (p 0.0022)
* secondary, significantly worse: stall events vs robustmpc: +0.059 (p 0.047)
* secondary, significantly worse: sessions with a stall vs bola: +0.073 (p 1.8e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.147 (p 1e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.059 (p 0.0013)
* secondary, significantly worse: longest stall s vs bola: +0.541 (p 3.3e-06)
* secondary, significantly worse: longest stall s vs festive: +0.697 (p 1.2e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.307 (p 7.1e-58)
* secondary, significantly worse: switches vs hlsjs: +8.544 (p 2.8e-90)
* secondary, significantly worse: switches vs festive: +7.417 (p 2e-93)
* secondary, significantly worse: switches vs robustmpc: +3.159 (p 2.3e-47)
* secondary, significantly worse: switches vs pensieve_v12: +2.056 (p 1.8e-25)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.451 (p 1.5e-36)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.220 (p 1.1e-54)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.514 (p 1.9e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.611 (p 1.5e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.235 (p 3.5e-61)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.239 (p 1.6e-55)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.253 (p 1.3e-58)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.100 (p 5e-48)
* secondary, significantly worse: oscillations vs hlsjs: +3.685 (p 4.3e-84)
* secondary, significantly worse: oscillations vs festive: +3.614 (p 4.3e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.617 (p 1.3e-64)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.737 (p 2.3e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.822 (p 2.3e-12)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.258 (p 2.2e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.780 (p 4.3e-31)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.044 (p 3.1e-05)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.033 (p 0.0028)
* secondary, worse mean (n.s.): stall events vs bola: +0.002 (p 0.64)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.017 (p 0.35)

### irish4g / o1_t2: failed checks

* mean easy vs bba0: tie (+0.475, p 0.054)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.066
* secondary, significantly worse: rebuffer s vs bola: +0.622 (p 0.0004)
* secondary, significantly worse: rebuffer s vs festive: +0.525 (p 0.0013)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.702 (p 0.00043)
* secondary, significantly worse: stall events vs robustmpc: +0.076 (p 0.01)
* secondary, significantly worse: sessions with a stall vs bola: +0.075 (p 1.1e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.149 (p 6.6e-14)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.061 (p 0.00095)
* secondary, significantly worse: longest stall s vs bola: +0.708 (p 1.4e-06)
* secondary, significantly worse: longest stall s vs festive: +0.864 (p 1.1e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.561 (p 1.4e-65)
* secondary, significantly worse: switches vs hlsjs: +8.798 (p 2.1e-90)
* secondary, significantly worse: switches vs festive: +7.671 (p 7.7e-94)
* secondary, significantly worse: switches vs robustmpc: +3.414 (p 9.1e-52)
* secondary, significantly worse: switches vs pensieve_v12: +2.310 (p 7.1e-31)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.705 (p 1.9e-41)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.236 (p 4.7e-64)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.529 (p 1.3e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.626 (p 8.7e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.250 (p 1.8e-66)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.254 (p 1.2e-61)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.268 (p 4.3e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.190 (p 3.1e-51)
* secondary, significantly worse: oscillations vs hlsjs: +3.775 (p 1e-84)
* secondary, significantly worse: oscillations vs festive: +3.703 (p 1e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.707 (p 2.1e-66)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.827 (p 1.2e-12)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.912 (p 1.4e-14)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.206 (p 1e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.728 (p 1.5e-30)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.031 (p 0.0025)
* secondary, worse mean (n.s.): stall events vs bola: +0.019 (p 0.28)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.019 (p 0.29)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.020 (p 0.083)

### irish4g / o3_t3: failed checks

* mean easy vs bba0: tie (+0.277, p 0.39)
* per-session easy vs bba0: won 17/26, median +0.301, p 0.17
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* secondary, significantly worse: rebuffer s vs bola: +0.092 (p 0.024)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.172 (p 0.037)
* secondary, significantly worse: sessions with a stall vs bola: +0.071 (p 2.7e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.146 (p 1.6e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.058 (p 0.0017)
* secondary, significantly worse: longest stall s vs bola: +0.399 (p 0.00011)
* secondary, significantly worse: longest stall s vs festive: +0.554 (p 3.2e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.115 (p 1.6e-52)
* secondary, significantly worse: switches vs hlsjs: +8.353 (p 4.3e-90)
* secondary, significantly worse: switches vs festive: +7.225 (p 3.1e-92)
* secondary, significantly worse: switches vs robustmpc: +2.968 (p 2.2e-42)
* secondary, significantly worse: switches vs pensieve_v12: +1.864 (p 1.3e-21)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.259 (p 2.9e-32)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.206 (p 1.2e-48)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.499 (p 4.3e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.597 (p 8.9e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.221 (p 1.9e-54)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.225 (p 3.5e-50)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.239 (p 1.2e-52)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.046 (p 8.2e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.631 (p 3.4e-83)
* secondary, significantly worse: oscillations vs festive: +3.559 (p 3e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.563 (p 9e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.683 (p 2.1e-09)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.768 (p 4.3e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.354 (p 3.1e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.875 (p 2e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.059 (p 9.3e-08)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.048 (p 1.8e-05)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.049 (p 0.082)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.015 (p 0.4)

### irish4g / o2_t3: failed checks

* mean easy vs bba0: tie (+0.277, p 0.39)
* per-session easy vs bba0: won 17/26, median +0.301, p 0.17
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.016
* scenario ireland_4g:train_A per-session vs bola: won 20/42, median -0.013
* secondary, significantly worse: rebuffer s vs bola: +0.260 (p 0.0021)
* secondary, significantly worse: rebuffer s vs festive: +0.162 (p 0.006)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.339 (p 0.0029)
* secondary, significantly worse: sessions with a stall vs bola: +0.073 (p 1.8e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.147 (p 1e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.059 (p 0.0013)
* secondary, significantly worse: longest stall s vs bola: +0.522 (p 6.2e-06)
* secondary, significantly worse: longest stall s vs festive: +0.678 (p 1.8e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.276 (p 1.1e-56)
* secondary, significantly worse: switches vs hlsjs: +8.514 (p 3.4e-90)
* secondary, significantly worse: switches vs festive: +7.386 (p 3.6e-93)
* secondary, significantly worse: switches vs robustmpc: +3.129 (p 2.9e-46)
* secondary, significantly worse: switches vs pensieve_v12: +2.025 (p 1.1e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.420 (p 6.5e-36)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.217 (p 3.3e-53)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.510 (p 2.9e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.608 (p 2e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.232 (p 9.4e-59)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.236 (p 6.5e-54)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.250 (p 1.1e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.093 (p 1.9e-47)
* secondary, significantly worse: oscillations vs hlsjs: +3.678 (p 7.1e-84)
* secondary, significantly worse: oscillations vs festive: +3.607 (p 6.7e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.610 (p 2.4e-64)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.731 (p 2.9e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.815 (p 2.7e-12)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.297 (p 9e-15)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.818 (p 2.4e-31)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.048 (p 1.1e-05)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.037 (p 0.0013)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.058 (p 0.055)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.017 (p 0.35)

### irish4g / o3_t2_ff2: failed checks

* mean easy vs bba0: tie (+0.386, p 0.07)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.094
* secondary, significantly worse: sessions with a stall vs bola: +0.042 (p 0.0077)
* secondary, significantly worse: sessions with a stall vs festive: +0.117 (p 3.4e-10)
* secondary, significantly worse: longest stall s vs bola: +0.358 (p 0.0015)
* secondary, significantly worse: longest stall s vs festive: +0.513 (p 0.00015)
* secondary, significantly worse: switches vs dashjs_throughput: +3.339 (p 2.8e-59)
* secondary, significantly worse: switches vs hlsjs: +8.576 (p 1.9e-91)
* secondary, significantly worse: switches vs festive: +7.449 (p 1.4e-93)
* secondary, significantly worse: switches vs robustmpc: +3.192 (p 2.2e-50)
* secondary, significantly worse: switches vs pensieve_v12: +2.088 (p 2.7e-26)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.483 (p 2.8e-37)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.230 (p 3.1e-57)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.523 (p 7.2e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.621 (p 1.5e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.245 (p 3.8e-65)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.248 (p 8.6e-57)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.262 (p 8.5e-59)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.117 (p 2.1e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.702 (p 6e-86)
* secondary, significantly worse: oscillations vs festive: +3.631 (p 7.1e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.634 (p 8e-66)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.754 (p 5.5e-11)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.839 (p 9.2e-13)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.352 (p 7.5e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.873 (p 4.7e-38)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.039 (p 9.9e-06)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.028 (p 0.0037)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.099 (p 0.15)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.002 (p 0.22)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.179 (p 0.18)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.019 (p 0.54)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.029 (p 0.1)

### irish4g / o3_t2_norc: failed checks

* mean easy vs bba0: tie (+0.470, p 0.057)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.073
* secondary, significantly worse: rebuffer s vs bola: +0.242 (p 0.012)
* secondary, significantly worse: rebuffer s vs festive: +0.145 (p 0.039)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.322 (p 0.012)
* secondary, significantly worse: stall events vs robustmpc: +0.063 (p 0.031)
* secondary, significantly worse: sessions with a stall vs bola: +0.069 (p 4.4e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.144 (p 3.7e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.056 (p 0.0022)
* secondary, significantly worse: longest stall s vs bola: +0.478 (p 1.9e-05)
* secondary, significantly worse: longest stall s vs festive: +0.634 (p 5.8e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.159 (p 2.3e-55)
* secondary, significantly worse: switches vs hlsjs: +8.397 (p 4.4e-90)
* secondary, significantly worse: switches vs festive: +7.269 (p 2.5e-93)
* secondary, significantly worse: switches vs robustmpc: +3.012 (p 2.8e-45)
* secondary, significantly worse: switches vs pensieve_v12: +1.908 (p 5.8e-23)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.303 (p 6.5e-34)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.208 (p 1.8e-51)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.501 (p 2.8e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.599 (p 1.5e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.223 (p 4.3e-57)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.227 (p 1.2e-52)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.241 (p 6.1e-56)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.063 (p 2.2e-47)
* secondary, significantly worse: oscillations vs hlsjs: +3.647 (p 8.9e-84)
* secondary, significantly worse: oscillations vs festive: +3.576 (p 8.5e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.580 (p 1.1e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.700 (p 4.2e-10)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.785 (p 3.4e-12)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.276 (p 4.6e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.797 (p 2.2e-30)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.044 (p 3.2e-06)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.032 (p 0.00044)
* secondary, worse mean (n.s.): stall events vs bola: +0.005 (p 0.57)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.46)

### irish4g / o2_t2_sf15: failed checks

* mean easy vs bba0: tie (+0.458, p 0.062)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.078
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* secondary, significantly worse: rebuffer s vs bola: +0.277 (p 0.0065)
* secondary, significantly worse: rebuffer s vs festive: +0.180 (p 0.017)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.357 (p 0.0085)
* secondary, significantly worse: sessions with a stall vs bola: +0.068 (p 4.4e-05)
* secondary, significantly worse: sessions with a stall vs festive: +0.142 (p 3.8e-13)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.054 (p 0.0026)
* secondary, significantly worse: longest stall s vs bola: +0.508 (p 1.4e-05)
* secondary, significantly worse: longest stall s vs festive: +0.664 (p 2.9e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.232 (p 7.7e-58)
* secondary, significantly worse: switches vs hlsjs: +8.469 (p 2.2e-90)
* secondary, significantly worse: switches vs festive: +7.342 (p 2.5e-93)
* secondary, significantly worse: switches vs robustmpc: +3.085 (p 2.3e-46)
* secondary, significantly worse: switches vs pensieve_v12: +1.981 (p 3.2e-24)
* secondary, significantly worse: switches vs pensieve_ctrl13: +2.376 (p 1.1e-34)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.216 (p 1.3e-53)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.509 (p 2.2e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.607 (p 3.1e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.231 (p 1.3e-59)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.235 (p 9.1e-55)
* secondary, significantly worse: smoothness penalty vs pensieve_ctrl13: +0.249 (p 3e-57)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.025 (p 1.8e-46)
* secondary, significantly worse: oscillations vs hlsjs: +3.610 (p 9.4e-84)
* secondary, significantly worse: oscillations vs festive: +3.539 (p 1.8e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.542 (p 4.9e-63)
* secondary, significantly worse: oscillations vs pensieve_v12: +0.663 (p 1.8e-08)
* secondary, significantly worse: oscillations vs pensieve_ctrl13: +0.747 (p 7.7e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.273 (p 1.6e-17)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.795 (p 9.7e-32)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.047 (p 3.8e-06)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.036 (p 0.00054)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.056 (p 0.069)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.012 (p 0.51)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 12/14 | 2 | 18 | 12 |
| c_rb8 | 3.154 | 14.330 | 3.686 | 0.806 | 12/14 | 5 | 16 | 10 |
| o3_t2 | 3.142 | 14.330 | 3.685 | 0.769 | 12/14 | 5 | 16 | 8 |
| o2_t2 | 3.138 | 14.330 | 3.684 | 0.761 | 12/14 | 5 | 16 | 9 |
| o1_t2 | 3.152 | 14.330 | 3.683 | 0.804 | 12/14 | 5 | 16 | 10 |
| o3_t3 | 3.143 | 14.330 | 3.684 | 0.776 | 12/14 | 5 | 16 | 8 |
| o2_t3 | 3.137 | 14.330 | 3.682 | 0.760 | 12/14 | 5 | 16 | 9 |
| o3_t2_ff2 | 3.097 | 14.241 | 3.633 | 0.745 | 12/14 | 7 | 17 | 8 |
| o3_t2_norc | 3.134 | 14.330 | 3.687 | 0.740 | 11/14 | 6 | 16 | 8 |
| o2_t2_sf15 | 3.145 | 14.330 | 3.703 | 0.743 | 11/14 | 6 | 17 | 6 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | pensieve_v12 | pensieve_ctrl13 | E | c_rb8 | o3_t2 | o2_t2 | o1_t2 | o3_t3 | o2_t3 | o3_t2_ff2 | o3_t2_norc | o2_t2_sf15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 4.510 | 4.821 | 3.324 | 3.153 | 3.093 | 3.125 | 3.153 | 3.087 | 3.125 | 3.059 | 3.123 | 3.085 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.896 | 0.972 | 0.751 | 0.633 | 0.581 | 0.599 | 0.633 | 0.578 | 0.599 | 0.567 | 0.599 | 0.592 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.239 | 0.270 | 0.322 | 0.280 | 0.256 | 0.260 | 0.280 | 0.256 | 0.260 | 0.246 | 0.256 | 0.253 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.919 | 4.089 | 3.464 | 3.464 | 3.466 | 3.469 | 3.464 | 3.465 | 3.469 | 3.450 | 3.475 | 3.437 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 8.052 | 9.644 | 9.253 | 9.426 | 9.135 | 9.291 | 9.398 | 9.090 | 9.263 | 9.273 | 9.100 | 9.156 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.285 | 0.358 | 0.357 | 0.356 | 0.346 | 0.350 | 0.355 | 0.344 | 0.348 | 0.361 | 0.342 | 0.345 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.702 | 4.640 | 3.675 | 3.796 | 3.699 | 3.761 | 3.765 | 3.661 | 3.747 | 3.734 | 3.640 | 3.637 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.007 | 5.023 | 5.432 | 5.186 | 5.143 | 5.154 | 5.182 | 5.140 | 5.151 | 5.103 | 5.142 | 5.143 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.472 | 2.436 | 2.657 | 2.640 | 2.634 | 2.636 | 2.639 | 2.634 | 2.636 | 2.633 | 2.634 | 2.633 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -1.898 | -2.272 | -0.334 | -0.406 | -0.376 | -0.402 | -0.408 | -0.371 | -0.403 | -0.397 | -0.406 | -0.368 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.307 | 1.301 | 1.647 | 1.608 | 1.592 | 1.597 | 1.607 | 1.592 | 1.596 | 1.590 | 1.598 | 1.595 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.318 | 2.088 | 2.987 | 2.798 | 2.796 | 2.788 | 2.797 | 2.800 | 2.789 | 2.736 | 2.791 | 2.799 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 1.748 | 1.372 | 2.273 | 2.086 | 2.104 | 2.088 | 2.086 | 2.113 | 2.094 | 2.015 | 2.107 | 2.109 |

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

### v3pool / c_rb8: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.487 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.886 (p 5e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.304 (p 0.00043)
* secondary, significantly worse: switches vs hlsjs: +7.232 (p 6.3e-41)
* secondary, significantly worse: switches vs festive: +5.958 (p 3.5e-43)
* secondary, significantly worse: switches vs robustmpc: +3.249 (p 1.2e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.374 (p 8.8e-07)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.130 (p 1.7e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.247 (p 4.9e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.317 (p 9.4e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.134 (p 7.6e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.071 (p 1.1e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.526 (p 6.1e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.699 (p 8.1e-39)
* secondary, significantly worse: oscillations vs festive: +3.574 (p 1.1e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.685 (p 1e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.376 (p 2.3e-14)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.181 (p 0.83)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.1)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.71)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.000 (p 1)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.196 (p 0.72)
* secondary, worse mean (n.s.): switches vs bola: +0.391 (p 0.17)
* secondary, worse mean (n.s.): oscillations vs bola: +0.225 (p 0.16)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.412 (p 0.064)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.093 (p 0.4)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.040 (p 0.57)

### v3pool / o3_t2: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.439 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.595 (p 1.7e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.014 (p 0.0032)
* secondary, significantly worse: switches vs hlsjs: +6.941 (p 7.4e-41)
* secondary, significantly worse: switches vs festive: +5.668 (p 1.1e-42)
* secondary, significantly worse: switches vs robustmpc: +2.958 (p 7.4e-22)
* secondary, significantly worse: switches vs pensieve_v12: +1.083 (p 8e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.120 (p 3.1e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.237 (p 7.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.307 (p 1.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.124 (p 2.1e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.061 (p 1.8e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.429 (p 8.8e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.602 (p 1.8e-38)
* secondary, significantly worse: oscillations vs festive: +3.478 (p 3.7e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.588 (p 5e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.419 (p 2.6e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.120 (p 0.36)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.003 (p 1)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.199 (p 0.72)
* secondary, worse mean (n.s.): switches vs bola: +0.100 (p 0.45)
* secondary, worse mean (n.s.): oscillations vs bola: +0.128 (p 0.28)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.315 (p 0.1)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.083 (p 0.099)

### v3pool / o2_t2: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.493 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.751 (p 2.4e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.170 (p 0.0013)
* secondary, significantly worse: switches vs hlsjs: +7.097 (p 7.1e-41)
* secondary, significantly worse: switches vs festive: +5.824 (p 8e-43)
* secondary, significantly worse: switches vs robustmpc: +3.114 (p 1.4e-22)
* secondary, significantly worse: switches vs pensieve_v12: +1.239 (p 8.9e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.124 (p 7.2e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.241 (p 6.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.311 (p 1.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.128 (p 3.1e-23)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.065 (p 3.7e-15)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.491 (p 1.6e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.664 (p 1.8e-38)
* secondary, significantly worse: oscillations vs festive: +3.540 (p 2.7e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.651 (p 3.3e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.408 (p 4.5e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.152 (p 0.51)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.021 (p 0.4)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.005 (p 0.97)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.201 (p 0.75)
* secondary, worse mean (n.s.): switches vs bola: +0.256 (p 0.29)
* secondary, worse mean (n.s.): oscillations vs bola: +0.190 (p 0.2)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.377 (p 0.073)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.059 (p 0.58)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.072 (p 0.44)

### v3pool / o1_t2: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.488 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.858 (p 8.2e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.277 (p 0.00055)
* secondary, significantly worse: switches vs hlsjs: +7.204 (p 6.3e-41)
* secondary, significantly worse: switches vs festive: +5.931 (p 3.6e-43)
* secondary, significantly worse: switches vs robustmpc: +3.221 (p 1.4e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.346 (p 1.4e-06)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.129 (p 1.9e-36)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.246 (p 5.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.316 (p 9.6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.133 (p 8.6e-24)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.070 (p 2e-16)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.495 (p 6.9e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.668 (p 8e-39)
* secondary, significantly worse: oscillations vs festive: +3.543 (p 1.1e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.654 (p 1.1e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.380 (p 1.8e-14)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.181 (p 0.83)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.042 (p 0.1)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_ctrl13: +0.010 (p 0.71)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.000 (p 1)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.196 (p 0.72)
* secondary, worse mean (n.s.): switches vs bola: +0.363 (p 0.19)
* secondary, worse mean (n.s.): oscillations vs bola: +0.194 (p 0.2)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.381 (p 0.076)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.062 (p 0.49)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.044 (p 0.69)

### v3pool / o3_t3: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.401 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.550 (p 5.4e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.969 (p 0.0045)
* secondary, significantly worse: switches vs hlsjs: +6.896 (p 2.1e-40)
* secondary, significantly worse: switches vs festive: +5.623 (p 3.5e-42)
* secondary, significantly worse: switches vs robustmpc: +2.913 (p 3.5e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.038 (p 0.0002)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.118 (p 4.8e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.234 (p 6.8e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.305 (p 2e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.121 (p 1.2e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.058 (p 4.5e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.391 (p 2.7e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.564 (p 4.6e-38)
* secondary, significantly worse: oscillations vs festive: +3.439 (p 7.6e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.550 (p 1.8e-29)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.421 (p 2.5e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.114 (p 0.3)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.001 (p 0.99)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.197 (p 0.7)
* secondary, worse mean (n.s.): switches vs bola: +0.055 (p 0.51)
* secondary, worse mean (n.s.): oscillations vs bola: +0.090 (p 0.31)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.277 (p 0.13)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.085 (p 0.078)

### v3pool / o2_t3: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.494 vs best competitor -1.244
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.723 (p 6.9e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.142 (p 0.0017)
* secondary, significantly worse: switches vs hlsjs: +7.069 (p 1.9e-40)
* secondary, significantly worse: switches vs festive: +5.796 (p 1.6e-42)
* secondary, significantly worse: switches vs robustmpc: +3.087 (p 4.9e-22)
* secondary, significantly worse: switches vs pensieve_v12: +1.211 (p 1.6e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.122 (p 1.1e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.239 (p 6.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.309 (p 1.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.125 (p 1.7e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.063 (p 7.3e-15)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.478 (p 4.2e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.651 (p 3.3e-38)
* secondary, significantly worse: oscillations vs festive: +3.526 (p 4.1e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.637 (p 7.5e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.411 (p 4.4e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.152 (p 0.5)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.021 (p 0.4)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.005 (p 0.97)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.201 (p 0.75)
* secondary, worse mean (n.s.): switches vs bola: +0.228 (p 0.32)
* secondary, worse mean (n.s.): oscillations vs bola: +0.176 (p 0.21)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.363 (p 0.08)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.045 (p 0.6)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.075 (p 0.4)

### v3pool / o3_t2_ff2: failed checks

* mean easy vs hlsjs: tie (+1.366, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.213, p 0.21)
* per-session easy vs pensieve_ctrl13: won 10/11, median +0.296, p 0.051
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.184
* scenario norway_3g:train: -1.439 vs best competitor -1.244
* scenario belgium_4g:train: 6.635 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.734 (p 2.8e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.152 (p 0.001)
* secondary, significantly worse: switches vs hlsjs: +7.080 (p 1.2e-41)
* secondary, significantly worse: switches vs festive: +5.806 (p 5e-43)
* secondary, significantly worse: switches vs robustmpc: +3.097 (p 2.9e-23)
* secondary, significantly worse: switches vs pensieve_v12: +1.221 (p 1.4e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.135 (p 2e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.252 (p 1e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.322 (p 1.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.139 (p 1.6e-25)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.076 (p 1.7e-15)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.464 (p 3.3e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.637 (p 4.5e-39)
* secondary, significantly worse: oscillations vs festive: +3.512 (p 9.7e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.623 (p 2e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.123 (p 0.0084)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.459 (p 3.9e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.086 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.007 (p 0.8)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.182 (p 0.58)
* secondary, worse mean (n.s.): switches vs bola: +0.239 (p 0.26)
* secondary, worse mean (n.s.): smoothness penalty vs pensieve_ctrl13: +0.003 (p 0.067)
* secondary, worse mean (n.s.): oscillations vs bola: +0.163 (p 0.22)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.349 (p 0.084)
* secondary, worse mean (n.s.): oscillations vs pensieve_v12: +0.031 (p 0.69)

### v3pool / o3_t2_norc: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.439 vs best competitor -1.244
* scenario belgium_4g:bicycle: 11.139 vs best competitor 11.464
* scenario belgium_4g:train: 7.302 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.561 (p 2.1e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.979 (p 0.0043)
* secondary, significantly worse: switches vs hlsjs: +6.907 (p 8.6e-41)
* secondary, significantly worse: switches vs festive: +5.633 (p 1.1e-42)
* secondary, significantly worse: switches vs robustmpc: +2.924 (p 1.3e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.048 (p 0.00011)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.116 (p 6.9e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.233 (p 7.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.303 (p 1.9e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.120 (p 9.5e-22)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.057 (p 3.2e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.370 (p 2.3e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.543 (p 1.8e-38)
* secondary, significantly worse: oscillations vs festive: +3.419 (p 3.7e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.529 (p 8.8e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.420 (p 8.7e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.151 (p 0.39)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.017 (p 0.48)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.011 (p 0.94)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.207 (p 0.87)
* secondary, worse mean (n.s.): switches vs bola: +0.066 (p 0.51)
* secondary, worse mean (n.s.): oscillations vs bola: +0.069 (p 0.38)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.256 (p 0.15)
* secondary, worse mean (n.s.): bitrate Mb/s vs dashjs_throughput: -0.084 (p 0.13)

### v3pool / o2_t2_sf15: failed checks

* mean easy vs hlsjs: tie (+1.455, p 0.052)
* mean easy vs pensieve_ctrl13: tie (+0.302, p 0.12)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:train: -1.507 vs best competitor -1.244
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 7.257 vs best competitor 8.808
* secondary, significantly worse: switches vs dashjs_throughput: +3.616 (p 1e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.035 (p 0.0036)
* secondary, significantly worse: switches vs hlsjs: +6.962 (p 7.4e-41)
* secondary, significantly worse: switches vs festive: +5.689 (p 9.6e-43)
* secondary, significantly worse: switches vs robustmpc: +2.979 (p 1.5e-21)
* secondary, significantly worse: switches vs pensieve_v12: +1.104 (p 5.8e-05)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.119 (p 6.8e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.236 (p 7.1e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.306 (p 4.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.123 (p 1.1e-21)
* secondary, significantly worse: smoothness penalty vs pensieve_v12: +0.060 (p 2.6e-14)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.367 (p 2.1e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.540 (p 3.7e-38)
* secondary, significantly worse: oscillations vs festive: +3.415 (p 3.8e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.526 (p 3e-29)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.083 (p 0.049)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.419 (p 2.2e-15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.112 (p 0.35)
* secondary, worse mean (n.s.): sessions with a stall vs pensieve_v12: +0.014 (p 0.58)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.169 (p 0.5)
* secondary, worse mean (n.s.): switches vs bola: +0.121 (p 0.46)
* secondary, worse mean (n.s.): oscillations vs bola: +0.066 (p 0.37)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.253 (p 0.15)
