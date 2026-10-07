# v4 development run v4_d5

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
| s1_ff2_low3 | 11.953 | 4.727 | 1.198 | 3.686 |
| E | **12.546** | **4.905** | 1.122 | **3.785** |
| cz1_tr1 | 11.947 | 4.731 | 1.172 | 3.678 |
| s1 | 11.937 | 4.725 | 1.155 | 3.668 |
| s1_ff2 | 11.953 | 4.730 | 1.179 | 3.681 |
| s1_ff15 | 11.991 | 4.739 | 1.182 | 3.688 |
| s1_ff2_low6 | 11.953 | 4.718 | 1.196 | 3.680 |
| s1_ff2_low3_ev48 | 11.918 | 4.717 | 1.188 | 3.675 |
| s3_ff2_low3 | 11.953 | 4.732 | 1.216 | 3.696 |
| s0_ff2_low3 | 11.937 | 4.775 | **1.261** | 3.737 |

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
| s1_ff2_low3 | 14.284 | 14.092 | 11.404 | 11.834 | 0.704 | -1.220 | 6.029 | -1.961 | -5.756 | 0.508 | 11.346 | 12.654 | 6.666 | -0.905 | 14.578 | 9.416 | 6.933 | 8.920 | 4.156 | 2.950 | 1.999 | -0.151 | 3.322 | -4.872 |
| E | 14.594 | 14.439 | 12.044 | 12.320 | 0.591 | -1.478 | 6.853 | -1.868 | -5.850 | 0.668 | 11.668 | 12.850 | 8.762 | -0.921 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| cz1_tr1 | 14.284 | 13.994 | 11.431 | 11.842 | 0.705 | -1.406 | 6.069 | -1.990 | -5.907 | 0.508 | 10.995 | 12.654 | 6.666 | -0.865 | 14.578 | 9.430 | 6.905 | 8.942 | 4.143 | 2.827 | 2.007 | -0.221 | 3.330 | -4.914 |
| s1 | 14.284 | 13.994 | 11.431 | 11.733 | 0.705 | -1.408 | 5.969 | -1.991 | -5.907 | 0.508 | 11.223 | 12.654 | 6.666 | -0.865 | 14.578 | 9.409 | 6.933 | 8.901 | 4.157 | 2.811 | 2.007 | -0.150 | 3.300 | -4.904 |
| s1_ff2 | 14.284 | 14.092 | 11.404 | 11.800 | 0.705 | -1.408 | 6.029 | -1.991 | -5.907 | 0.508 | 11.346 | 12.654 | 6.666 | -0.865 | 14.578 | 9.416 | 6.933 | 8.920 | 4.150 | 2.952 | 2.007 | -0.150 | 3.323 | -4.880 |
| s1_ff15 | 14.284 | 14.190 | 11.431 | 11.835 | 0.705 | -1.408 | 6.082 | -1.991 | -5.907 | 0.508 | 11.402 | 12.654 | 6.815 | -0.865 | 14.639 | 9.440 | 6.970 | 8.988 | 4.133 | 2.840 | 2.007 | -0.150 | 3.325 | -4.866 |
| s1_ff2_low6 | 14.284 | 14.092 | 11.404 | 11.834 | 0.704 | -1.219 | 6.029 | -1.961 | -5.756 | 0.508 | 11.346 | 12.654 | 6.666 | -0.911 | 14.578 | 9.416 | 6.933 | 8.920 | 4.139 | 2.947 | 2.000 | -0.151 | 3.323 | -4.884 |
| s1_ff2_low3_ev48 | 14.216 | 14.092 | 11.322 | 11.734 | 0.680 | -1.224 | 5.828 | -1.893 | -5.783 | 0.489 | 11.485 | 12.602 | 6.574 | -0.904 | 14.578 | 9.365 | 6.901 | 8.835 | 4.184 | 2.834 | 1.980 | 0.403 | 3.283 | -4.851 |
| s3_ff2_low3 | 14.284 | 14.092 | 11.404 | 11.936 | 0.704 | -1.223 | 6.112 | -1.960 | -5.756 | 0.508 | 11.178 | 12.654 | 6.666 | -0.905 | 14.578 | 9.416 | 6.959 | 8.951 | 4.139 | 2.981 | 1.999 | -0.235 | 3.353 | -4.858 |
| s0_ff2_low3 | 14.284 | 14.092 | 11.404 | 11.750 | 0.704 | -1.168 | 5.950 | -1.963 | -5.758 | 0.508 | 11.535 | 12.648 | 6.653 | -0.905 | 14.578 | 9.382 | 6.901 | 8.884 | 4.284 | 2.940 | 1.999 | 0.397 | 3.437 | -4.859 |

s1_ff2_low3: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
E: above the best competitor in 21/24 scenarios (not in: ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
cz1_tr1: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
s1: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
s1_ff2: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
s1_ff15: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
s1_ff2_low6: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
s1_ff2_low3_ev48: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
s3_ff2_low3: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
s0_ff2_low3: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)

## s1_ff2_low3 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.650 | [+1.499, +1.808] | 742/879 | 3e-78 | 1.8e-110 | BETTER |
| pooled | bola | +0.826 | [+0.668, +0.961] | 609/879 | 1.1e-26 | 7.4e-64 | BETTER |
| pooled | dashjs_dynamic | +2.130 | [+1.958, +2.299] | 817/879 | 6.6e-101 | 1.3e-132 | BETTER |
| pooled | bba0 | +9.182 | [+8.279, +10.115] | 719/879 | 1.1e-70 | 1.1e-99 | BETTER |
| pooled | hlsjs | +3.868 | [+3.339, +4.428] | 718/879 | 2.2e-39 | 1.5e-93 | BETTER |
| pooled | festive | +4.675 | [+4.298, +5.042] | 729/879 | 6.6e-101 | 4.3e-110 | BETTER |
| pooled | robustmpc | +0.802 | [+0.646, +0.935] | 716/879 | 2e-25 | 9.3e-93 | BETTER |
| easy | dashjs_throughput | +1.029 | [+0.740, +1.313] | 30/37 | 3.3e-08 | 1.1e-07 | BETTER |
| easy | bola | +1.933 | [+1.552, +2.329] | 37/37 | 1.6e-11 | 1.2e-07 | BETTER |
| easy | dashjs_dynamic | +2.414 | [+1.967, +2.855] | 36/37 | 1.5e-12 | 5.6e-11 | BETTER |
| easy | bba0 | +0.451 | [+0.140, +0.763] | 28/37 | 0.0086 | 0.0094 | BETTER |
| easy | hlsjs | +2.139 | [+1.281, +3.057] | 26/37 | 4.9e-05 | 0.00011 | BETTER |
| easy | festive | +11.715 | [+10.670, +12.699] | 37/37 | 2.5e-22 | 1.2e-07 | BETTER |
| easy | robustmpc | +1.434 | [+1.137, +1.732] | 36/37 | 4e-11 | 1.2e-10 | BETTER |
| medium | dashjs_throughput | +1.638 | [+1.454, +1.844] | 424/507 | 3.8e-48 | 2.5e-62 | BETTER |
| medium | bola | +0.920 | [+0.692, +1.100] | 359/507 | 2.9e-17 | 3.7e-43 | BETTER |
| medium | dashjs_dynamic | +2.237 | [+1.993, +2.467] | 475/507 | 1.4e-58 | 7.5e-79 | BETTER |
| medium | bba0 | +9.511 | [+8.313, +10.768] | 409/507 | 1.2e-42 | 1.5e-57 | BETTER |
| medium | hlsjs | +3.906 | [+3.248, +4.597] | 402/507 | 2.7e-26 | 3.1e-51 | BETTER |
| medium | festive | +5.297 | [+4.787, +5.795] | 418/507 | 3.8e-70 | 3.8e-66 | BETTER |
| medium | robustmpc | +0.797 | [+0.577, +0.968] | 406/507 | 1.3e-14 | 2.1e-52 | BETTER |
| hard | dashjs_throughput | +1.736 | [+1.466, +2.017] | 288/335 | 5.5e-29 | 1.6e-45 | BETTER |
| hard | bola | +0.560 | [+0.342, +0.766] | 213/335 | 5e-07 | 9.3e-16 | BETTER |
| hard | dashjs_dynamic | +1.935 | [+1.675, +2.193] | 306/335 | 4e-37 | 4.2e-50 | BETTER |
| hard | bba0 | +9.648 | [+8.192, +11.162] | 282/335 | 7.2e-30 | 5.7e-43 | BETTER |
| hard | hlsjs | +4.001 | [+3.074, +5.098] | 290/335 | 5.7e-14 | 7.7e-42 | BETTER |
| hard | festive | +2.956 | [+2.436, +3.483] | 274/335 | 8.8e-24 | 1.9e-38 | BETTER |
| hard | robustmpc | +0.741 | [+0.490, +0.955] | 274/335 | 3.4e-09 | 3.9e-36 | BETTER |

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
| s1_ff2_low3 | 3.686 | 2.455 | -1.512 | -10.900 |
| E | 3.785 | 2.486 | -1.967 | -12.151 |
| cz1_tr1 | 3.678 | 2.455 | -1.489 | -10.993 |
| s1 | 3.668 | 2.527 | -1.540 | -11.028 |
| s1_ff2 | 3.681 | 2.455 | -1.540 | -11.025 |
| s1_ff15 | 3.688 | 2.444 | -1.540 | -11.013 |
| s1_ff2_low6 | 3.680 | 2.455 | -1.512 | -10.963 |
| s1_ff2_low3_ev48 | 3.675 | 2.550 | -1.414 | -10.713 |
| s3_ff2_low3 | 3.696 | 2.444 | -1.493 | -10.866 |
| s0_ff2_low3 | 3.737 | 2.487 | -1.493 | -10.276 |

s1_ff2_low3 CVaR10 minus each competitor's: dashjs_throughput +4.104, bola +0.059, dashjs_dynamic +3.406, bba0 +37.167, hlsjs +13.489, festive +1.344, robustmpc -0.521

## Every benchmark metric, pooled (mean per session; last columns: s1_ff2_low3 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | s1_ff2_low3 | E | cz1_tr1 | s1 | s1_ff2 | s1_ff15 | s1_ff2_low6 | s1_ff2_low3_ev48 | s3_ff2_low3 | s0_ff2_low3 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 3.686 | 3.785 | 3.678 | 3.668 | 3.681 | 3.688 | 3.680 | 3.675 | 3.696 | 3.737 | +0.802 | 8.8e-93 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 5.008 | 5.497 | 5.027 | 5.001 | 5.017 | 5.033 | 5.007 | 4.968 | 5.027 | 4.999 | +0.719 | 7.1e-94 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -0.156 | -1.189 | -0.242 | -0.208 | -0.201 | -0.219 | -0.175 | -0.082 | -0.173 | 0.071 | +1.044 | 8.9e-77 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 2.025 | 2.073 | 2.058 | 2.055 | 2.056 | 2.055 | 2.026 | 2.007 | 2.029 | 2.026 | +0.076 | 1.2e-26 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 8.530 | 8.862 | 8.571 | 8.534 | 8.539 | 8.543 | 8.527 | 8.488 | 8.563 | 8.518 | +0.766 | 1.2e-86 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.909 | 2.916 | 2.908 | 2.908 | 2.907 | 2.907 | 2.908 | 2.905 | 2.910 | 2.904 | +0.135 | 1.1e-74 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.073 | 6.741 | 6.106 | 6.083 | 6.094 | 6.109 | 6.074 | 6.031 | 6.090 | 6.048 | +0.906 | 2.5e-101 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.534 | 0.641 | 0.559 | 0.557 | 0.557 | 0.558 | 0.535 | 0.527 | 0.536 | 0.531 | +0.057 | 7.3e-53 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 55.4% | 58.6% | 55.6% | 55.4% | 55.4% | 55.4% | 55.4% | 55.1% | 55.6% | 55.1% | +0.052 | 4e-48 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 3.867 | 5.499 | 3.979 | 3.916 | 3.924 | 3.961 | 3.887 | 3.745 | 3.906 | 3.614 | +0.331 | 0.72 | tie |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.555 | 0.999 | 0.618 | 0.575 | 0.577 | 0.581 | 0.562 | 0.530 | 0.584 | 0.535 | -0.044 | 0.074 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 26.2% | 46.8% | 26.6% | 26.6% | 26.8% | 27.0% | 26.3% | 25.1% | 26.2% | 26.2% | -0.026 | 0.069 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.014 | 0.021 | 0.014 | 0.014 | 0.014 | 0.014 | 0.014 | 0.013 | 0.014 | 0.013 | +0.001 | 0.72 | tie |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 2.1e-107 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 9.263 | 10.453 | 10.308 | 10.496 | 10.454 | 10.414 | 9.264 | 9.528 | 9.106 | 9.421 | +2.089 | 4.8e-40 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.579 | 0.615 | 0.583 | 0.591 | 0.587 | 0.582 | 0.579 | 0.588 | 0.573 | 0.585 | +0.217 | 7.3e-91 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.073 | 6.741 | 6.106 | 6.083 | 6.094 | 6.109 | 6.074 | 6.031 | 6.090 | 6.048 | +0.906 | 2.5e-101 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 1.808 | 2.341 | 1.845 | 1.824 | 1.827 | 1.839 | 1.814 | 1.768 | 1.821 | 1.725 | -0.113 | 2.1e-44 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.579 | 0.615 | 0.583 | 0.591 | 0.587 | 0.582 | 0.579 | 0.588 | 0.573 | 0.585 | +0.217 | 7.3e-91 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 3.156 | 3.251 | 3.163 | 3.157 | 3.157 | 3.157 | 3.156 | 3.148 | 3.162 | 3.146 | +0.154 | 1.3e-68 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.371 | 4.197 | 4.353 | 4.365 | 4.364 | 4.362 | 4.369 | 4.380 | 4.363 | 4.378 | +0.020 | 3.6e-27 | better |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.170 | 0.305 | 0.189 | 0.176 | 0.176 | 0.178 | 0.172 | 0.162 | 0.178 | 0.164 | -0.014 | 0.1 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 3.456 | 4.324 | 3.376 | 3.459 | 3.467 | 3.498 | 3.472 | 3.398 | 3.369 | 3.358 | -0.275 | 2e-45 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 2.978 | 3.533 | 2.939 | 2.936 | 2.983 | 2.992 | 2.979 | 2.890 | 2.982 | 2.956 | +0.675 | 2.4e-16 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 17.8% | 13.0% | 13.1% | 13.1% | 13.1% | 13.1% | 17.6% | 18.4% | 17.9% | 18.0% | +0.060 | 7.4e-51 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.641 | 1.849 | 1.630 | 1.622 | 1.632 | 1.639 | 1.641 | 1.623 | 1.648 | 1.641 | +0.250 | 1.8e-49 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.023 | 3.785 | 3.621 | 3.737 | 3.719 | 3.692 | 3.019 | 3.158 | 2.918 | 3.134 | +1.861 | 3.9e-69 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 148.949 | 165.317 | 149.738 | 149.184 | 149.463 | 149.822 | 148.966 | 147.911 | 149.346 | 148.326 | +22.223 | 2.5e-101 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 11.608 | 10.756 | 11.463 | 11.491 | 11.485 | 11.478 | 11.603 | 11.657 | 11.589 | 11.632 | -0.161 | 2.4e-21 | worse |
| decision time ms | 0.031 | 0.031 | 0.035 | 0.024 | 0.029 | 0.033 | 2.537 | 32.259 | 32.778 | 32.435 | 32.073 | 32.445 | 32.179 | 31.944 | 32.118 | 31.871 | 32.054 | +29.722 | 5.6e-144 | worse |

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
| E | 5.072 / 0.370 / 3.54 | 0.924 / 0.278 / 1.68 | 5.331 / 0.344 / 5.45 | 4.001 / 0.539 / 6.56 |
| cz1_tr1 | 4.625 / 0.247 / 3.15 | 0.835 / 0.198 / 1.38 | 5.053 / 0.211 / 4.68 | 3.958 / 0.292 / 4.53 |
| s1 | 4.589 / 0.247 / 3.15 | 0.843 / 0.198 / 1.34 | 4.991 / 0.211 / 4.80 | 3.955 / 0.292 / 4.43 |
| s1_ff2 | 4.621 / 0.247 / 3.15 | 0.847 / 0.198 / 1.34 | 5.024 / 0.233 / 4.84 | 3.965 / 0.292 / 4.43 |
| s1_ff15 | 4.655 / 0.247 / 3.15 | 0.856 / 0.198 / 1.34 | 5.041 / 0.233 / 4.84 | 3.967 / 0.293 / 4.49 |
| s1_ff2_low3 | 4.643 / 0.247 / 3.03 | 0.813 / 0.175 / 1.26 | 5.091 / 0.222 / 4.59 | 3.967 / 0.288 / 4.42 |
| s1_ff2_low6 | 4.644 / 0.247 / 3.03 | 0.808 / 0.183 / 1.29 | 5.091 / 0.222 / 4.59 | 3.959 / 0.288 / 4.44 |
| s1_ff2_low3_ev48 | 4.584 / 0.233 / 2.93 | 0.810 / 0.167 / 1.19 | 5.008 / 0.189 / 4.54 | 3.971 / 0.281 / 4.27 |
| s3_ff2_low3 | 4.671 / 0.247 / 3.04 | 0.808 / 0.175 / 1.29 | 5.149 / 0.222 / 4.47 | 3.970 / 0.288 / 4.49 |
| s0_ff2_low3 | 4.630 / 0.247 / 2.98 | 0.818 / 0.175 / 1.23 | 5.041 / 0.222 / 4.72 | 4.052 / 0.288 / 4.03 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.785 | 12.546 | 4.905 | 1.122 | 21/24 | 3 | 30 | 1 |
| cz1_tr1 | 3.678 | 11.947 | 4.731 | 1.172 | 20/24 | 10 | 17 | 6 |
| s1 | 3.668 | 11.937 | 4.725 | 1.155 | 20/24 | 10 | 17 | 5 |
| s1_ff2 | 3.681 | 11.953 | 4.730 | 1.179 | 21/24 | 8 | 17 | 5 |
| s1_ff15 | 3.688 | 11.991 | 4.739 | 1.182 | 21/24 | 8 | 17 | 5 |
| s1_ff2_low3 | 3.686 | 11.953 | 4.727 | 1.198 | 21/24 | 9 | 17 | 4 |
| s1_ff2_low6 | 3.680 | 11.953 | 4.718 | 1.196 | 21/24 | 9 | 17 | 4 |
| s1_ff2_low3_ev48 | 3.675 | 11.918 | 4.717 | 1.188 | 21/24 | 13 | 14 | 6 |
| s3_ff2_low3 | 3.696 | 11.953 | 4.732 | 1.216 | 20/24 | 10 | 16 | 5 |
| s0_ff2_low3 | 3.737 | 11.937 | 4.775 | 1.261 | 21/24 | 9 | 16 | 3 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | cz1_tr1 | s1 | s1_ff2 | s1_ff15 | s1_ff2_low3 | s1_ff2_low6 | s1_ff2_low3_ev48 | s3_ff2_low3 | s0_ff2_low3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 5.499 | 3.979 | 3.916 | 3.924 | 3.961 | 3.867 | 3.887 | 3.745 | 3.906 | 3.614 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.999 | 0.618 | 0.575 | 0.577 | 0.581 | 0.555 | 0.562 | 0.530 | 0.584 | 0.535 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.468 | 0.266 | 0.266 | 0.268 | 0.270 | 0.262 | 0.263 | 0.251 | 0.262 | 0.262 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 4.324 | 3.376 | 3.459 | 3.467 | 3.498 | 3.456 | 3.472 | 3.398 | 3.369 | 3.358 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 10.453 | 10.308 | 10.496 | 10.454 | 10.414 | 9.263 | 9.264 | 9.528 | 9.106 | 9.421 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.615 | 0.583 | 0.591 | 0.587 | 0.582 | 0.579 | 0.579 | 0.588 | 0.573 | 0.585 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.785 | 3.621 | 3.737 | 3.719 | 3.692 | 3.023 | 3.019 | 3.158 | 2.918 | 3.134 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.741 | 6.106 | 6.083 | 6.094 | 6.109 | 6.073 | 6.074 | 6.031 | 6.090 | 6.048 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.916 | 2.908 | 2.908 | 2.907 | 2.907 | 2.909 | 2.908 | 2.905 | 2.910 | 2.904 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -1.189 | -0.242 | -0.208 | -0.201 | -0.219 | -0.156 | -0.175 | -0.082 | -0.173 | 0.071 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 2.073 | 2.058 | 2.055 | 2.056 | 2.055 | 2.025 | 2.026 | 2.007 | 2.029 | 2.026 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 3.170 | 3.095 | 3.076 | 3.094 | 3.106 | 3.107 | 3.101 | 3.087 | 3.123 | 3.152 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 1.940 | 1.929 | 1.893 | 1.920 | 1.943 | 1.948 | 1.942 | 1.911 | 1.977 | 1.981 |

### all / E: failed checks

* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +1.795 (p 4.9e-29)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.279 (p 7.2e-05)
* secondary, significantly worse: rebuffer s vs festive: +1.691 (p 4.8e-19)
* secondary, significantly worse: rebuffer s vs robustmpc: +1.962 (p 1.2e-31)
* secondary, significantly worse: stall events vs bola: +0.333 (p 1e-23)
* secondary, significantly worse: stall events vs festive: +0.259 (p 1.1e-13)
* secondary, significantly worse: stall events vs robustmpc: +0.399 (p 2.3e-30)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.056 (p 0.00016)
* secondary, significantly worse: sessions with a stall vs bola: +0.188 (p 2.9e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.148 (p 1.2e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.083 (p 2.3e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.242 (p 9.5e-37)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.180 (p 7e-24)
* secondary, significantly worse: longest stall s vs bola: +1.219 (p 6.7e-27)
* secondary, significantly worse: longest stall s vs festive: +1.387 (p 3.7e-20)
* secondary, significantly worse: longest stall s vs robustmpc: +0.593 (p 0.00062)
* secondary, significantly worse: switches vs dashjs_throughput: +3.587 (p 8.3e-90)
* secondary, significantly worse: switches vs hlsjs: +8.203 (p 1e-129)
* secondary, significantly worse: switches vs festive: +7.027 (p 2.1e-137)
* secondary, significantly worse: switches vs robustmpc: +3.279 (p 8.4e-67)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.242 (p 9.7e-101)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.477 (p 2.8e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.565 (p 2.9e-143)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.253 (p 5.4e-92)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.224 (p 6.9e-76)
* secondary, significantly worse: oscillations vs hlsjs: +3.673 (p 1.6e-120)
* secondary, significantly worse: oscillations vs festive: +3.585 (p 2.1e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.623 (p 2.1e-95)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.020 (p 0.0078)
* secondary, significantly worse: QoE mu 50 vs bola: -0.321 (p 8.2e-12)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.164 (p 0.11)

### all / cz1_tr1: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 10.995 vs best competitor 11.309
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.221 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.041 (p 0.005)
* secondary, significantly worse: longest stall s vs bola: +0.271 (p 0.012)
* secondary, significantly worse: longest stall s vs festive: +0.440 (p 0.032)
* secondary, significantly worse: switches vs dashjs_throughput: +3.443 (p 6.4e-105)
* secondary, significantly worse: switches vs hlsjs: +8.058 (p 1e-136)
* secondary, significantly worse: switches vs festive: +6.883 (p 7.8e-140)
* secondary, significantly worse: switches vs robustmpc: +3.134 (p 1.4e-79)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.210 (p 7.3e-103)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.445 (p 1e-136)
* secondary, significantly worse: smoothness penalty vs festive: +0.533 (p 7.9e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.221 (p 6.7e-104)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.060 (p 6.3e-75)
* secondary, significantly worse: oscillations vs hlsjs: +3.510 (p 6.1e-127)
* secondary, significantly worse: oscillations vs festive: +3.421 (p 1e-126)
* secondary, significantly worse: oscillations vs robustmpc: +2.460 (p 1.3e-95)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.195 (p 5.8e-24)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.656 (p 6.9e-55)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.276 (p 0.56)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.172 (p 0.68)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.443 (p 0.34)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.018 (p 0.45)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.019 (p 0.42)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.4)

### all / s1: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.223 vs best competitor 11.309
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.041 (p 0.0049)
* secondary, significantly worse: longest stall s vs bola: +0.354 (p 0.013)
* secondary, significantly worse: longest stall s vs festive: +0.523 (p 0.013)
* secondary, significantly worse: switches vs dashjs_throughput: +3.630 (p 3.4e-110)
* secondary, significantly worse: switches vs hlsjs: +8.246 (p 1e-136)
* secondary, significantly worse: switches vs festive: +7.071 (p 6.6e-140)
* secondary, significantly worse: switches vs robustmpc: +3.322 (p 3e-84)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.218 (p 7.2e-108)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.453 (p 1e-136)
* secondary, significantly worse: smoothness penalty vs festive: +0.542 (p 7.9e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.229 (p 2.3e-106)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.176 (p 9.8e-81)
* secondary, significantly worse: oscillations vs hlsjs: +3.626 (p 2.3e-127)
* secondary, significantly worse: oscillations vs festive: +3.537 (p 3.6e-127)
* secondary, significantly worse: oscillations vs robustmpc: +2.576 (p 1.8e-98)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.218 (p 3.3e-28)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.678 (p 5.9e-57)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.212 (p 0.81)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.109 (p 0.52)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.379 (p 0.73)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.207 (p 0.073)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.39)

### all / s1_ff2: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.043 (p 0.0031)
* secondary, significantly worse: longest stall s vs bola: +0.362 (p 0.0095)
* secondary, significantly worse: longest stall s vs festive: +0.531 (p 0.014)
* secondary, significantly worse: switches vs dashjs_throughput: +3.588 (p 4.7e-110)
* secondary, significantly worse: switches vs hlsjs: +8.204 (p 1.2e-135)
* secondary, significantly worse: switches vs festive: +7.028 (p 1.1e-139)
* secondary, significantly worse: switches vs robustmpc: +3.280 (p 8.9e-82)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.214 (p 2.2e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.449 (p 1.2e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.537 (p 7.9e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.225 (p 1.5e-103)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.158 (p 3.4e-80)
* secondary, significantly worse: oscillations vs hlsjs: +3.608 (p 1.5e-126)
* secondary, significantly worse: oscillations vs festive: +3.519 (p 2.3e-126)
* secondary, significantly worse: oscillations vs robustmpc: +2.557 (p 1.2e-97)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.207 (p 1e-27)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.667 (p 5.5e-55)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.221 (p 0.88)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.117 (p 0.54)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.388 (p 0.65)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.165 (p 0.11)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.36)

### all / s1_ff15: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.815 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.044 (p 0.0025)
* secondary, significantly worse: longest stall s vs bola: +0.393 (p 0.0015)
* secondary, significantly worse: longest stall s vs festive: +0.562 (p 0.0052)
* secondary, significantly worse: switches vs dashjs_throughput: +3.548 (p 4.6e-109)
* secondary, significantly worse: switches vs hlsjs: +8.164 (p 3.8e-135)
* secondary, significantly worse: switches vs festive: +6.989 (p 1.2e-139)
* secondary, significantly worse: switches vs robustmpc: +3.240 (p 1.8e-80)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.209 (p 4.6e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.444 (p 5e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.532 (p 7.9e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.220 (p 1.5e-102)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.131 (p 9.6e-79)
* secondary, significantly worse: oscillations vs hlsjs: +3.580 (p 4.6e-126)
* secondary, significantly worse: oscillations vs festive: +3.491 (p 6.8e-126)
* secondary, significantly worse: oscillations vs robustmpc: +2.530 (p 5.4e-97)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.192 (p 1.4e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.652 (p 1e-52)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.258 (p 0.74)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.154 (p 0.73)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.425 (p 0.3)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.125 (p 0.19)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.31)

### all / s1_ff2_low3: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* scenario norway_3g:tram per-session vs bola: won 31/107, median -0.086
* scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.151 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.036 (p 0.015)
* secondary, significantly worse: longest stall s vs bola: +0.350 (p 0.024)
* secondary, significantly worse: longest stall s vs festive: +0.519 (p 0.022)
* secondary, significantly worse: switches vs dashjs_throughput: +2.397 (p 1.3e-64)
* secondary, significantly worse: switches vs hlsjs: +7.013 (p 6.9e-131)
* secondary, significantly worse: switches vs festive: +5.837 (p 9e-125)
* secondary, significantly worse: switches vs robustmpc: +2.089 (p 5.5e-40)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.206 (p 4.2e-95)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.441 (p 2e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.530 (p 1.1e-138)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.217 (p 6.5e-91)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.462 (p 1.9e-52)
* secondary, significantly worse: oscillations vs hlsjs: +2.911 (p 9e-117)
* secondary, significantly worse: oscillations vs festive: +2.823 (p 1.6e-113)
* secondary, significantly worse: oscillations vs robustmpc: +1.861 (p 3.8e-69)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.227 (p 3.2e-36)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.688 (p 4.4e-57)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.164 (p 0.38)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.060 (p 0.28)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.331 (p 0.69)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.46)

### all / s1_ff2_low6: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* scenario norway_3g:tram per-session vs bola: won 31/107, median -0.078
* scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.151 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.038 (p 0.012)
* secondary, significantly worse: longest stall s vs bola: +0.366 (p 0.015)
* secondary, significantly worse: longest stall s vs festive: +0.535 (p 0.014)
* secondary, significantly worse: switches vs dashjs_throughput: +2.398 (p 9.8e-65)
* secondary, significantly worse: switches vs hlsjs: +7.014 (p 6.1e-131)
* secondary, significantly worse: switches vs festive: +5.838 (p 6.3e-125)
* secondary, significantly worse: switches vs robustmpc: +2.090 (p 5.1e-40)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.206 (p 4e-95)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.441 (p 2e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.530 (p 1.2e-138)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.217 (p 5.9e-91)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.458 (p 2.8e-52)
* secondary, significantly worse: oscillations vs hlsjs: +2.908 (p 6.5e-117)
* secondary, significantly worse: oscillations vs festive: +2.819 (p 9.5e-114)
* secondary, significantly worse: oscillations vs robustmpc: +1.858 (p 7.3e-69)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.227 (p 5.3e-36)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.687 (p 5.4e-57)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.183 (p 0.39)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.080 (p 0.31)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.350 (p 0.88)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.41)

### all / s1_ff2_low3_ev48: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.173
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.143
* scenario norway_3g:metro per-session vs festive: won 7/14, median -0.008
* scenario norway_3g:tram per-session vs bola: won 30/107, median -0.098
* scenario norway_3g:tram per-session vs festive: won 39/107, median -0.045
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.002
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.574 vs best competitor 7.680
* scenario ireland_4g:train_B: 0.403 vs best competitor 0.596
* secondary, significantly worse: switches vs dashjs_throughput: +2.662 (p 5.9e-72)
* secondary, significantly worse: switches vs hlsjs: +7.278 (p 1e-131)
* secondary, significantly worse: switches vs festive: +6.102 (p 1.5e-127)
* secondary, significantly worse: switches vs robustmpc: +2.354 (p 3.2e-49)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.215 (p 2.2e-98)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.450 (p 6.1e-134)
* secondary, significantly worse: smoothness penalty vs festive: +0.538 (p 5.9e-139)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.226 (p 3.9e-96)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.597 (p 3.2e-58)
* secondary, significantly worse: oscillations vs hlsjs: +3.047 (p 1.3e-119)
* secondary, significantly worse: oscillations vs festive: +2.958 (p 1.2e-116)
* secondary, significantly worse: oscillations vs robustmpc: +1.997 (p 9.7e-75)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.270 (p 5.6e-43)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.730 (p 1.5e-61)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.041 (p 0.076)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.208 (p 0.14)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.026 (p 0.076)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.293 (p 0.15)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.462 (p 0.057)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.21)

### all / s3_ff2_low3: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* scenario norway_3g:tram per-session vs bola: won 31/107, median -0.086
* scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.178 vs best competitor 11.309
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.235 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.036 (p 0.015)
* secondary, significantly worse: longest stall s vs bola: +0.264 (p 0.02)
* secondary, significantly worse: switches vs dashjs_throughput: +2.240 (p 7e-60)
* secondary, significantly worse: switches vs hlsjs: +6.856 (p 7.2e-131)
* secondary, significantly worse: switches vs festive: +5.680 (p 1.6e-124)
* secondary, significantly worse: switches vs robustmpc: +1.932 (p 1.2e-36)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.200 (p 1.1e-90)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.435 (p 2e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.523 (p 1.1e-138)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.211 (p 1.8e-88)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.357 (p 2.5e-47)
* secondary, significantly worse: oscillations vs hlsjs: +2.807 (p 1.2e-116)
* secondary, significantly worse: oscillations vs festive: +2.718 (p 2.6e-113)
* secondary, significantly worse: oscillations vs robustmpc: +1.757 (p 8e-66)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.211 (p 1.6e-32)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.672 (p 1.3e-55)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.203 (p 0.83)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.099 (p 0.33)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.370 (p 0.96)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.433 (p 0.063)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.001 (p 0.57)

### all / s0_ff2_low3: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* scenario norway_3g:tram per-session vs bola: won 31/107, median -0.086
* scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.653 vs best competitor 7.680
* scenario ireland_4g:train_B: 0.397 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.036 (p 0.015)
* secondary, significantly worse: longest stall s vs festive: +0.421 (p 0.048)
* secondary, significantly worse: switches vs dashjs_throughput: +2.555 (p 9.7e-68)
* secondary, significantly worse: switches vs hlsjs: +7.171 (p 5.6e-131)
* secondary, significantly worse: switches vs festive: +5.995 (p 6.7e-125)
* secondary, significantly worse: switches vs robustmpc: +2.247 (p 3.3e-43)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.212 (p 1.8e-96)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.447 (p 1.6e-133)
* secondary, significantly worse: smoothness penalty vs festive: +0.536 (p 1.1e-138)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.223 (p 6.4e-92)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.573 (p 1.6e-55)
* secondary, significantly worse: oscillations vs hlsjs: +3.023 (p 2.4e-117)
* secondary, significantly worse: oscillations vs festive: +2.934 (p 1.6e-114)
* secondary, significantly worse: oscillations vs robustmpc: +1.973 (p 1.1e-71)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.253 (p 2.6e-40)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.713 (p 3e-59)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.078 (p 0.3)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.252 (p 0.083)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.007 (p 0.2)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 31 | 2 |
| cz1_tr1 | 3.958 | 11.014 | 5.360 | 1.318 | 9/10 | 4 | 20 | 5 |
| s1 | 3.955 | 11.000 | 5.362 | 1.310 | 9/10 | 4 | 19 | 5 |
| s1_ff2 | 3.965 | 11.004 | 5.361 | 1.335 | 9/10 | 4 | 19 | 5 |
| s1_ff15 | 3.967 | 11.040 | 5.366 | 1.330 | 9/10 | 4 | 19 | 5 |
| s1_ff2_low3 | 3.967 | 11.004 | 5.365 | 1.334 | 9/10 | 4 | 18 | 6 |
| s1_ff2_low6 | 3.959 | 11.004 | 5.353 | 1.332 | 9/10 | 4 | 19 | 5 |
| s1_ff2_low3_ev48 | 3.971 | 10.969 | 5.365 | 1.348 | 9/10 | 5 | 18 | 5 |
| s3_ff2_low3 | 3.970 | 11.004 | 5.361 | 1.347 | 9/10 | 4 | 19 | 5 |
| s0_ff2_low3 | 4.052 | 10.981 | 5.449 | 1.431 | 9/10 | 4 | 18 | 6 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | cz1_tr1 | s1 | s1_ff2 | s1_ff15 | s1_ff2_low3 | s1_ff2_low6 | s1_ff2_low3_ev48 | s3_ff2_low3 | s0_ff2_low3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 6.564 | 4.531 | 4.426 | 4.433 | 4.487 | 4.416 | 4.440 | 4.269 | 4.486 | 4.033 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.120 | 0.644 | 0.586 | 0.586 | 0.592 | 0.575 | 0.581 | 0.547 | 0.612 | 0.551 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.539 | 0.292 | 0.292 | 0.292 | 0.293 | 0.288 | 0.288 | 0.281 | 0.288 | 0.288 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 4.745 | 3.461 | 3.539 | 3.546 | 3.592 | 3.542 | 3.566 | 3.486 | 3.458 | 3.391 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 11.041 | 10.842 | 11.064 | 11.025 | 11.003 | 10.656 | 10.656 | 10.873 | 10.478 | 10.866 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.741 | 0.683 | 0.693 | 0.689 | 0.686 | 0.687 | 0.687 | 0.693 | 0.679 | 0.695 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.839 | 3.666 | 3.815 | 3.797 | 3.780 | 3.556 | 3.554 | 3.647 | 3.420 | 3.695 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 7.382 | 6.616 | 6.589 | 6.598 | 6.614 | 6.592 | 6.592 | 6.554 | 6.610 | 6.559 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 3.042 | 3.043 | 3.043 | 3.043 | 3.042 | 3.044 | 3.044 | 3.038 | 3.045 | 3.038 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -1.607 | -0.240 | -0.170 | -0.165 | -0.200 | -0.152 | -0.175 | -0.045 | -0.197 | 0.200 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 2.282 | 2.285 | 2.281 | 2.282 | 2.281 | 2.274 | 2.273 | 2.260 | 2.277 | 2.278 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 3.260 | 3.276 | 3.262 | 3.276 | 3.282 | 3.280 | 3.273 | 3.278 | 3.291 | 3.357 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 1.777 | 1.910 | 1.876 | 1.898 | 1.911 | 1.906 | 1.899 | 1.892 | 1.933 | 1.968 |

### irish4g / E: failed checks

* mean hard vs bola: tie (+0.261, p 0.19)
* scenario ireland_4g:bus_A: 2.682 vs best competitor 2.701
* scenario ireland_4g:train_B: -0.699 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.298 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.671 (p 7.1e-34)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.759 (p 1.6e-08)
* secondary, significantly worse: rebuffer s vs festive: +2.574 (p 4.3e-26)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.751 (p 4.5e-36)
* secondary, significantly worse: stall events vs bola: +0.497 (p 3.3e-30)
* secondary, significantly worse: stall events vs dashjs_dynamic: +0.085 (p 0.012)
* secondary, significantly worse: stall events vs festive: +0.447 (p 9.2e-21)
* secondary, significantly worse: stall events vs robustmpc: +0.554 (p 2.5e-33)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.088 (p 2.1e-06)
* secondary, significantly worse: sessions with a stall vs bola: +0.269 (p 2.8e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.214 (p 2.1e-22)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.147 (p 3.7e-12)
* secondary, significantly worse: sessions with a stall vs festive: +0.344 (p 4.2e-42)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.256 (p 2.2e-28)
* secondary, significantly worse: longest stall s vs bola: +1.816 (p 1.2e-29)
* secondary, significantly worse: longest stall s vs festive: +1.971 (p 8.2e-25)
* secondary, significantly worse: switches vs dashjs_throughput: +3.525 (p 6.4e-61)
* secondary, significantly worse: switches vs hlsjs: +8.763 (p 1e-89)
* secondary, significantly worse: switches vs festive: +7.636 (p 5.5e-95)
* secondary, significantly worse: switches vs robustmpc: +3.378 (p 7.1e-47)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.296 (p 3.3e-72)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.589 (p 1.1e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.687 (p 1.9e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.311 (p 1.5e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.136 (p 9.4e-50)
* secondary, significantly worse: oscillations vs hlsjs: +3.720 (p 3.5e-83)
* secondary, significantly worse: oscillations vs festive: +3.649 (p 2.9e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.653 (p 2.3e-66)
* secondary, significantly worse: QoE mu 50 vs bola: -0.984 (p 0.008)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.598 (p 3.8e-07)
* secondary, significantly worse: QoE, switch weight 4 vs robustmpc: -0.090 (p 0.019)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +1.065 (p 0.58)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.84)

### irish4g / cz1_tr1: failed checks

* mean easy vs bba0: tie (+0.385, p 0.065)
* per-session easy vs bba0: won 19/26, median +0.330, p 0.073
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario ireland_4g:train_B: -0.221 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.639 (p 0.002)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.719 (p 0.0046)
* secondary, significantly worse: stall events vs robustmpc: +0.078 (p 0.012)
* secondary, significantly worse: sessions with a stall vs festive: +0.097 (p 1e-07)
* secondary, significantly worse: longest stall s vs bola: +0.532 (p 0.00032)
* secondary, significantly worse: longest stall s vs festive: +0.687 (p 0.00057)
* secondary, significantly worse: switches vs dashjs_throughput: +3.327 (p 2.2e-69)
* secondary, significantly worse: switches vs hlsjs: +8.564 (p 4.5e-93)
* secondary, significantly worse: switches vs festive: +7.437 (p 8.6e-95)
* secondary, significantly worse: switches vs robustmpc: +3.180 (p 2.9e-54)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.237 (p 1.2e-71)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.530 (p 3.1e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.628 (p 5.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.252 (p 3.8e-75)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.963 (p 9.9e-48)
* secondary, significantly worse: oscillations vs hlsjs: +3.547 (p 1.1e-86)
* secondary, significantly worse: oscillations vs festive: +3.476 (p 1.5e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.480 (p 9.8e-66)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.211 (p 7.5e-17)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.732 (p 4.8e-36)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.542 (p 0.067)
* secondary, worse mean (n.s.): stall events vs bola: +0.020 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.14)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.008 (p 0.63)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.11)

### irish4g / s1: failed checks

* mean easy vs bba0: tie (+0.371, p 0.076)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.086
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.534 (p 0.03)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.614 (p 0.048)
* secondary, significantly worse: sessions with a stall vs festive: +0.097 (p 1e-07)
* secondary, significantly worse: longest stall s vs bola: +0.609 (p 0.00029)
* secondary, significantly worse: longest stall s vs festive: +0.765 (p 0.00028)
* secondary, significantly worse: switches vs dashjs_throughput: +3.549 (p 3.5e-74)
* secondary, significantly worse: switches vs hlsjs: +8.786 (p 4.5e-93)
* secondary, significantly worse: switches vs festive: +7.659 (p 7.9e-95)
* secondary, significantly worse: switches vs robustmpc: +3.402 (p 3.9e-58)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.247 (p 4.9e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.541 (p 3e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.638 (p 5.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.262 (p 7.5e-77)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.112 (p 5.4e-53)
* secondary, significantly worse: oscillations vs hlsjs: +3.697 (p 4e-87)
* secondary, significantly worse: oscillations vs festive: +3.625 (p 5.3e-87)
* secondary, significantly worse: oscillations vs robustmpc: +2.629 (p 2.8e-68)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.238 (p 2.2e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.759 (p 1.2e-37)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.437 (p 0.13)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.020 (p 0.54)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.14)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.008 (p 0.64)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.11)

### irish4g / s1_ff2: failed checks

* mean easy vs bba0: tie (+0.376, p 0.072)
* per-session easy vs bba0: won 19/26, median +0.301, p 0.073
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.541 (p 0.029)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.621 (p 0.04)
* secondary, significantly worse: sessions with a stall vs festive: +0.097 (p 1e-07)
* secondary, significantly worse: longest stall s vs bola: +0.616 (p 0.00029)
* secondary, significantly worse: longest stall s vs festive: +0.772 (p 0.00029)
* secondary, significantly worse: switches vs dashjs_throughput: +3.510 (p 7.9e-74)
* secondary, significantly worse: switches vs hlsjs: +8.747 (p 2e-92)
* secondary, significantly worse: switches vs festive: +7.620 (p 1.2e-94)
* secondary, significantly worse: switches vs robustmpc: +3.363 (p 1.6e-56)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.244 (p 1.2e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.537 (p 9.5e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.634 (p 5.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.258 (p 5.6e-75)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.093 (p 1.8e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.678 (p 1.2e-86)
* secondary, significantly worse: oscillations vs festive: +3.607 (p 1.6e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.610 (p 7e-68)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.230 (p 4.6e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.751 (p 5.7e-37)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.444 (p 0.12)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.020 (p 0.53)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.022 (p 0.14)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.008 (p 0.64)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.096)

### irish4g / s1_ff15: failed checks

* mean easy vs bba0: tie (+0.411, p 0.061)
* per-session easy vs bba0: won 19/26, median +0.301, p 0.066
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.595 (p 0.0055)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.675 (p 0.0055)
* secondary, significantly worse: sessions with a stall vs festive: +0.098 (p 6.9e-08)
* secondary, significantly worse: longest stall s vs bola: +0.662 (p 1.9e-05)
* secondary, significantly worse: longest stall s vs festive: +0.818 (p 8.3e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.488 (p 2.2e-73)
* secondary, significantly worse: switches vs hlsjs: +8.725 (p 3.6e-92)
* secondary, significantly worse: switches vs festive: +7.598 (p 1.3e-94)
* secondary, significantly worse: switches vs robustmpc: +3.341 (p 3.3e-56)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.240 (p 2.9e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.533 (p 1.5e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.631 (p 5.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.255 (p 1.8e-74)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.076 (p 8.8e-52)
* secondary, significantly worse: oscillations vs hlsjs: +3.661 (p 1.8e-86)
* secondary, significantly worse: oscillations vs festive: +3.590 (p 2.4e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.593 (p 9e-68)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.213 (p 2.6e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.735 (p 1.9e-35)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.497 (p 0.074)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.025 (p 0.42)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.024 (p 0.11)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.010 (p 0.57)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.068)

### irish4g / s1_ff2_low3: failed checks

* mean easy vs bba0: tie (+0.376, p 0.072)
* per-session easy vs bba0: won 19/26, median +0.301, p 0.073
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* scenario ireland_4g:train_B: -0.151 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.524 (p 0.039)
* secondary, significantly worse: sessions with a stall vs festive: +0.093 (p 4.6e-07)
* secondary, significantly worse: longest stall s vs bola: +0.612 (p 0.00038)
* secondary, significantly worse: longest stall s vs festive: +0.768 (p 0.00032)
* secondary, significantly worse: switches vs dashjs_throughput: +3.141 (p 1.9e-66)
* secondary, significantly worse: switches vs hlsjs: +8.378 (p 2.9e-92)
* secondary, significantly worse: switches vs festive: +7.251 (p 8.2e-94)
* secondary, significantly worse: switches vs robustmpc: +2.993 (p 3.7e-51)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.241 (p 2.7e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.535 (p 1.5e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.632 (p 1.7e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.256 (p 5.3e-74)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.853 (p 3.1e-47)
* secondary, significantly worse: oscillations vs hlsjs: +3.437 (p 7.5e-86)
* secondary, significantly worse: oscillations vs festive: +3.366 (p 9.1e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.369 (p 8.9e-64)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.236 (p 1.7e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.757 (p 2.6e-37)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.427 (p 0.15)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.604 (p 0.065)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.008 (p 0.82)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.019 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.005 (p 0.8)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.007 (p 0.1)

### irish4g / s1_ff2_low6: failed checks

* mean easy vs bba0: tie (+0.376, p 0.072)
* per-session easy vs bba0: won 19/26, median +0.301, p 0.073
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* scenario ireland_4g:train_B: -0.151 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.548 (p 0.038)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.627 (p 0.042)
* secondary, significantly worse: sessions with a stall vs festive: +0.093 (p 4.6e-07)
* secondary, significantly worse: longest stall s vs bola: +0.636 (p 0.00018)
* secondary, significantly worse: longest stall s vs festive: +0.792 (p 0.00015)
* secondary, significantly worse: switches vs dashjs_throughput: +3.141 (p 1.5e-66)
* secondary, significantly worse: switches vs hlsjs: +8.378 (p 2.9e-92)
* secondary, significantly worse: switches vs festive: +7.251 (p 8.2e-94)
* secondary, significantly worse: switches vs robustmpc: +2.993 (p 5.2e-51)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.241 (p 2.7e-73)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.535 (p 1.5e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.632 (p 1.7e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.256 (p 5.7e-74)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.851 (p 3.7e-47)
* secondary, significantly worse: oscillations vs hlsjs: +3.436 (p 7.5e-86)
* secondary, significantly worse: oscillations vs festive: +3.364 (p 9.1e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.368 (p 1.5e-63)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.235 (p 1.8e-21)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.757 (p 2.7e-37)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.450 (p 0.14)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.015 (p 0.63)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.019 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.005 (p 0.79)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.008 (p 0.092)

### irish4g / s1_ff2_low3_ev48: failed checks

* mean easy vs bba0: tie (+0.341, p 0.11)
* per-session easy vs bba0: won 17/26, median +0.265, p 0.16
* scenario ireland_4g:pedestrian_B per-session vs bba0: won 9/18, median -0.002
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario ireland_4g:train_B: 0.403 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.086 (p 1.6e-06)
* secondary, significantly worse: longest stall s vs bola: +0.557 (p 0.0034)
* secondary, significantly worse: longest stall s vs festive: +0.712 (p 0.0012)
* secondary, significantly worse: switches vs dashjs_throughput: +3.358 (p 8.7e-69)
* secondary, significantly worse: switches vs hlsjs: +8.595 (p 1e-92)
* secondary, significantly worse: switches vs festive: +7.468 (p 7.7e-94)
* secondary, significantly worse: switches vs robustmpc: +3.210 (p 1.2e-55)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.247 (p 9.6e-75)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.541 (p 5.4e-93)
* secondary, significantly worse: smoothness penalty vs festive: +0.638 (p 1.7e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.262 (p 3.8e-76)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.944 (p 3.5e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.529 (p 8.8e-87)
* secondary, significantly worse: oscillations vs festive: +3.458 (p 6.7e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.461 (p 2.3e-65)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.273 (p 7.9e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.795 (p 1.2e-39)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.013 (p 0.036)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.377 (p 0.2)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.279 (p 0.27)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.456 (p 0.36)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.012 (p 0.45)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.002 (p 0.33)

### irish4g / s3_ff2_low3: failed checks

* mean easy vs bba0: tie (+0.376, p 0.072)
* per-session easy vs bba0: won 19/26, median +0.301, p 0.073
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* scenario ireland_4g:train_B: -0.235 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.594 (p 0.006)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.674 (p 0.019)
* secondary, significantly worse: sessions with a stall vs festive: +0.093 (p 4.5e-07)
* secondary, significantly worse: longest stall s vs bola: +0.528 (p 0.00035)
* secondary, significantly worse: longest stall s vs festive: +0.684 (p 0.0011)
* secondary, significantly worse: switches vs dashjs_throughput: +2.963 (p 2.2e-62)
* secondary, significantly worse: switches vs hlsjs: +8.200 (p 3.3e-92)
* secondary, significantly worse: switches vs festive: +7.073 (p 9.3e-94)
* secondary, significantly worse: switches vs robustmpc: +2.815 (p 1.4e-48)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.234 (p 2.6e-70)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.527 (p 1.5e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.624 (p 1.7e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.248 (p 1.2e-72)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.717 (p 1e-42)
* secondary, significantly worse: oscillations vs hlsjs: +3.302 (p 1e-85)
* secondary, significantly worse: oscillations vs festive: +3.231 (p 1.3e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.234 (p 1.5e-61)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.217 (p 1.1e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.739 (p 2.8e-36)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.497 (p 0.11)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.046 (p 0.12)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.019 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.005 (p 0.8)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.006 (p 0.14)

### irish4g / s0_ff2_low3: failed checks

* mean easy vs bba0: tie (+0.352, p 0.094)
* per-session easy vs bba0: won 18/26, median +0.301, p 0.14
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario ireland_4g:train_B: 0.397 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.093 (p 4.6e-07)
* secondary, significantly worse: longest stall s vs bola: +0.461 (p 0.0021)
* secondary, significantly worse: longest stall s vs festive: +0.617 (p 0.00082)
* secondary, significantly worse: switches vs dashjs_throughput: +3.351 (p 9e-69)
* secondary, significantly worse: switches vs hlsjs: +8.588 (p 2.9e-92)
* secondary, significantly worse: switches vs festive: +7.461 (p 1.5e-93)
* secondary, significantly worse: switches vs robustmpc: +3.203 (p 5.1e-54)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.249 (p 4.9e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.542 (p 1.5e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.640 (p 1.7e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.264 (p 1e-74)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.992 (p 2.2e-49)
* secondary, significantly worse: oscillations vs hlsjs: +3.576 (p 5.5e-86)
* secondary, significantly worse: oscillations vs festive: +3.505 (p 4.3e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.508 (p 1.7e-65)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.268 (p 7.3e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.790 (p 4.5e-39)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.013 (p 0.034)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.140 (p 0.15)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.043 (p 0.28)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.220 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.019 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.005 (p 0.78)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.002 (p 0.65)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| E | 3.344 | 14.523 | 3.806 | 1.132 | 14/14 | 0 | 14 | 12 |
| cz1_tr1 | 3.106 | 14.152 | 3.626 | 0.796 | 11/14 | 13 | 15 | 2 |
| s1 | 3.081 | 14.152 | 3.606 | 0.757 | 11/14 | 13 | 15 | 4 |
| s1_ff2 | 3.101 | 14.197 | 3.623 | 0.780 | 12/14 | 10 | 15 | 3 |
| s1_ff15 | 3.119 | 14.241 | 3.638 | 0.801 | 12/14 | 7 | 15 | 3 |
| s1_ff2_low3 | 3.113 | 14.197 | 3.608 | 0.847 | 12/14 | 11 | 15 | 2 |
| s1_ff2_low6 | 3.111 | 14.197 | 3.604 | 0.848 | 12/14 | 11 | 15 | 2 |
| s1_ff2_low3_ev48 | 3.071 | 14.160 | 3.579 | 0.778 | 12/14 | 15 | 17 | 2 |
| s3_ff2_low3 | 3.136 | 14.197 | 3.627 | 0.880 | 11/14 | 12 | 15 | 1 |
| s0_ff2_low3 | 3.096 | 14.197 | 3.592 | 0.826 | 12/14 | 11 | 15 | 3 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | E | cz1_tr1 | s1 | s1_ff2 | s1_ff15 | s1_ff2_low3 | s1_ff2_low6 | s1_ff2_low3_ev48 | s3_ff2_low3 | s0_ff2_low3 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 3.324 | 2.852 | 2.874 | 2.885 | 2.888 | 2.746 | 2.757 | 2.674 | 2.722 | 2.759 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.751 | 0.564 | 0.550 | 0.557 | 0.561 | 0.516 | 0.522 | 0.495 | 0.526 | 0.502 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.322 | 0.215 | 0.215 | 0.221 | 0.221 | 0.208 | 0.211 | 0.190 | 0.208 | 0.208 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.464 | 3.202 | 3.297 | 3.307 | 3.307 | 3.280 | 3.280 | 3.218 | 3.188 | 3.290 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.253 | 9.218 | 9.336 | 9.287 | 9.211 | 6.419 | 6.422 | 6.782 | 6.304 | 6.471 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.357 | 0.380 | 0.384 | 0.378 | 0.370 | 0.360 | 0.360 | 0.374 | 0.357 | 0.362 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.675 | 3.529 | 3.578 | 3.561 | 3.512 | 1.934 | 1.927 | 2.159 | 1.893 | 1.990 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.432 | 5.063 | 5.049 | 5.067 | 5.078 | 5.015 | 5.017 | 4.963 | 5.027 | 5.005 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.657 | 2.632 | 2.632 | 2.630 | 2.631 | 2.633 | 2.632 | 2.633 | 2.634 | 2.630 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.334 | -0.245 | -0.285 | -0.273 | -0.257 | -0.164 | -0.175 | -0.157 | -0.125 | -0.190 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.647 | 1.597 | 1.592 | 1.593 | 1.595 | 1.517 | 1.521 | 1.492 | 1.521 | 1.512 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.987 | 2.726 | 2.697 | 2.723 | 2.748 | 2.753 | 2.751 | 2.697 | 2.779 | 2.734 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.273 | 1.966 | 1.929 | 1.966 | 2.007 | 2.033 | 2.031 | 1.949 | 2.066 | 2.009 |

### v3pool / E: failed checks

* none
* secondary, significantly worse: switches vs dashjs_throughput: +3.713 (p 3.4e-30)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.131 (p 0.0022)
* secondary, significantly worse: switches vs hlsjs: +7.059 (p 4.5e-40)
* secondary, significantly worse: switches vs festive: +5.785 (p 1.5e-42)
* secondary, significantly worse: switches vs robustmpc: +3.076 (p 1.8e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.131 (p 5.7e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.248 (p 4.3e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.318 (p 6e-47)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.135 (p 1.8e-24)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.405 (p 2.1e-27)
* secondary, significantly worse: oscillations vs hlsjs: +3.578 (p 1.5e-38)
* secondary, significantly worse: oscillations vs festive: +3.453 (p 2.6e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.564 (p 2.1e-30)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.130 (p 0.0001)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.006 (p 0.99)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.351 (p 0.49)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.083 (p 0.093)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.021 (p 0.43)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.014 (p 0.62)
* secondary, worse mean (n.s.): sessions with a stall vs festive: +0.035 (p 0.24)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.024 (p 0.42)
* secondary, worse mean (n.s.): longest stall s vs bola: +0.000 (p 0.57)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.196 (p 1)
* secondary, worse mean (n.s.): switches vs bola: +0.218 (p 0.31)
* secondary, worse mean (n.s.): oscillations vs bola: +0.104 (p 0.33)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.291 (p 0.15)

### v3pool / cz1_tr1: failed checks

* per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* mean easy vs bba0: tie (+0.583, p 0.063)
* per-session easy vs bba0: won 9/11, median +0.265, p 0.084
* mean easy vs hlsjs: tie (+1.277, p 0.072)
* per-session easy vs hlsjs: won 7/11, median +0.444, p 0.11
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 10.995 vs best competitor 11.309
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.678 (p 7.9e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.097 (p 0.00052)
* secondary, significantly worse: switches vs hlsjs: +7.024 (p 1.2e-43)
* secondary, significantly worse: switches vs festive: +5.751 (p 4.9e-45)
* secondary, significantly worse: switches vs robustmpc: +3.042 (p 1.3e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.154 (p 6.9e-37)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.271 (p 1.8e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.341 (p 4.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.158 (p 1.3e-30)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.260 (p 7.9e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.433 (p 2e-41)
* secondary, significantly worse: oscillations vs festive: +3.308 (p 2.4e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.419 (p 3.3e-31)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.163 (p 2.1e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.499 (p 1.5e-24)
* secondary, worse mean (n.s.): switches vs bola: +0.183 (p 0.36)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.145 (p 0.23)

### v3pool / s1: failed checks

* per-session easy vs dashjs_throughput: won 6/11, median +0.813, p 0.12
* mean easy vs bba0: tie (+0.583, p 0.063)
* per-session easy vs bba0: won 9/11, median +0.265, p 0.084
* mean easy vs hlsjs: tie (+1.277, p 0.072)
* per-session easy vs hlsjs: won 7/11, median +0.444, p 0.11
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario ireland_5g:driving per-session vs bba0: won 17/37, median -0.151
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.223 vs best competitor 11.309
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.796 (p 2.1e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.215 (p 0.00015)
* secondary, significantly worse: switches vs hlsjs: +7.142 (p 1.2e-43)
* secondary, significantly worse: switches vs festive: +5.869 (p 4.5e-45)
* secondary, significantly worse: switches vs robustmpc: +3.159 (p 2e-27)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.158 (p 1.5e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.275 (p 1.8e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.345 (p 4.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.162 (p 8.1e-31)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.308 (p 2.9e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.481 (p 2.2e-41)
* secondary, significantly worse: oscillations vs festive: +3.356 (p 2.4e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.467 (p 1.4e-31)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.177 (p 6.2e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.513 (p 3.2e-25)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.029 (p 0.31)
* secondary, worse mean (n.s.): switches vs bola: +0.301 (p 0.21)
* secondary, worse mean (n.s.): oscillations vs bola: +0.007 (p 0.44)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.194 (p 0.19)

### v3pool / s1_ff2: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.083
* per-session easy vs bba0: won 9/11, median +0.265, p 0.081
* mean easy vs hlsjs: tie (+1.321, p 0.061)
* per-session easy vs hlsjs: won 8/11, median +0.444, p 0.058
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.747 (p 1.4e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.166 (p 0.00022)
* secondary, significantly worse: switches vs hlsjs: +7.093 (p 2.6e-43)
* secondary, significantly worse: switches vs festive: +5.820 (p 5.3e-45)
* secondary, significantly worse: switches vs robustmpc: +3.111 (p 1.3e-26)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.152 (p 1.5e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.269 (p 5.4e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.339 (p 4.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.156 (p 3.8e-30)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.291 (p 3e-29)
* secondary, significantly worse: oscillations vs hlsjs: +3.464 (p 3.6e-41)
* secondary, significantly worse: oscillations vs festive: +3.339 (p 4.2e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.450 (p 3.4e-31)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.159 (p 9.2e-11)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.495 (p 7.8e-23)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.039 (p 0.31)
* secondary, worse mean (n.s.): switches vs bola: +0.253 (p 0.25)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.176 (p 0.21)

### v3pool / s1_ff15: failed checks

* mean easy vs hlsjs: tie (+1.366, p 0.05)
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.815 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.671 (p 6.2e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.090 (p 0.00054)
* secondary, significantly worse: switches vs hlsjs: +7.017 (p 3.3e-43)
* secondary, significantly worse: switches vs festive: +5.744 (p 5.8e-45)
* secondary, significantly worse: switches vs robustmpc: +3.035 (p 1.2e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.145 (p 2e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.261 (p 7.9e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.331 (p 4.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.148 (p 8.5e-30)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.242 (p 1.6e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.415 (p 6.7e-41)
* secondary, significantly worse: oscillations vs festive: +3.291 (p 7.9e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.401 (p 1.2e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.148 (p 1.3e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.484 (p 2.5e-22)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.039 (p 0.32)
* secondary, worse mean (n.s.): switches vs bola: +0.176 (p 0.36)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.128 (p 0.26)

### v3pool / s1_ff2_low3: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.083
* per-session easy vs bba0: won 9/11, median +0.265, p 0.081
* mean easy vs hlsjs: tie (+1.321, p 0.061)
* per-session easy vs hlsjs: won 8/11, median +0.444, p 0.058
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* scenario norway_3g:tram per-session vs bola: won 31/107, median -0.086
* scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +0.879 (p 3.7e-05)
* secondary, significantly worse: switches vs hlsjs: +4.225 (p 2.2e-36)
* secondary, significantly worse: switches vs festive: +2.952 (p 1.4e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 1.2e-21)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.251 (p 8e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.321 (p 3e-40)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.137 (p 1.3e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.664 (p 2.5e-07)
* secondary, significantly worse: oscillations vs hlsjs: +1.837 (p 4.6e-32)
* secondary, significantly worse: oscillations vs festive: +1.713 (p 1.8e-28)
* secondary, significantly worse: oscillations vs robustmpc: +0.824 (p 3.8e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.211 (p 3.4e-19)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.547 (p 1.1e-24)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.047 (p 0.00067)
* secondary, significantly worse: log QoE vs bola: -0.048 (p 0.014)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.012 (p 0.23)
* secondary, worse mean (n.s.): switches vs robustmpc: +0.242 (p 0.61)

### v3pool / s1_ff2_low6: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.083
* per-session easy vs bba0: won 9/11, median +0.265, p 0.081
* mean easy vs hlsjs: tie (+1.321, p 0.061)
* per-session easy vs hlsjs: won 8/11, median +0.444, p 0.058
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* scenario norway_3g:tram per-session vs bola: won 31/107, median -0.078
* scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +0.882 (p 3.5e-05)
* secondary, significantly worse: switches vs hlsjs: +4.228 (p 1.6e-36)
* secondary, significantly worse: switches vs festive: +2.955 (p 9e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.134 (p 1.1e-21)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.251 (p 8e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.321 (p 2.1e-40)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.138 (p 9.9e-13)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.657 (p 3.2e-07)
* secondary, significantly worse: oscillations vs hlsjs: +1.830 (p 3.1e-32)
* secondary, significantly worse: oscillations vs festive: +1.706 (p 1e-28)
* secondary, significantly worse: oscillations vs robustmpc: +0.817 (p 4.4e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.209 (p 4.3e-19)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.545 (p 1.3e-24)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.043 (p 0.0015)
* secondary, significantly worse: log QoE vs bola: -0.044 (p 0.023)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.012 (p 0.23)
* secondary, worse mean (n.s.): switches vs robustmpc: +0.246 (p 0.59)

### v3pool / s1_ff2_low3_ev48: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.083
* mean easy vs bba0: tie (+0.590, p 0.052)
* per-session easy vs bba0: won 9/11, median +0.245, p 0.081
* mean easy vs hlsjs: tie (+1.284, p 0.064)
* per-session easy vs hlsjs: won 8/11, median +0.444, p 0.073
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.170
* scenario ireland_5g:static per-session vs hlsjs: won 18/41, median -0.123
* scenario norway_3g:train per-session vs bola: won 9/19, median -0.018
* scenario ireland_5g:driving per-session vs bba0: won 16/37, median -0.173
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.143
* scenario norway_3g:metro per-session vs festive: won 7/14, median -0.008
* scenario norway_3g:tram per-session vs bola: won 30/107, median -0.098
* scenario norway_3g:tram per-session vs festive: won 39/107, median -0.045
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 6.574 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +1.242 (p 5.8e-08)
* secondary, significantly worse: switches vs hlsjs: +4.588 (p 1.5e-37)
* secondary, significantly worse: switches vs festive: +3.315 (p 1.9e-27)
* secondary, significantly worse: switches vs robustmpc: +0.606 (p 0.025)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.148 (p 2.4e-23)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.265 (p 1.4e-41)
* secondary, significantly worse: smoothness penalty vs festive: +0.335 (p 5e-41)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.152 (p 1.1e-15)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.889 (p 1.7e-10)
* secondary, significantly worse: oscillations vs hlsjs: +2.062 (p 5.5e-34)
* secondary, significantly worse: oscillations vs festive: +1.938 (p 6.3e-31)
* secondary, significantly worse: oscillations vs robustmpc: +1.048 (p 2.8e-11)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.263 (p 6.4e-22)
* secondary, significantly worse: bitrate Mb/s vs dashjs_dynamic: -0.003 (p 5.4e-07)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.598 (p 2.3e-27)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.072 (p 2e-06)
* secondary, significantly worse: log QoE vs bola: -0.073 (p 0.00024)
* secondary, worse mean (n.s.): log QoE vs dashjs_dynamic: -0.016 (p 0.28)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.022 (p 0.13)

### v3pool / s3_ff2_low3: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.083
* per-session easy vs bba0: won 9/11, median +0.265, p 0.081
* mean easy vs hlsjs: tie (+1.321, p 0.061)
* per-session easy vs hlsjs: won 8/11, median +0.444, p 0.058
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* scenario norway_3g:tram per-session vs bola: won 31/107, median -0.086
* scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.178 vs best competitor 11.309
* scenario belgium_4g:train: 6.666 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +0.765 (p 0.00015)
* secondary, significantly worse: switches vs hlsjs: +4.111 (p 2.2e-36)
* secondary, significantly worse: switches vs festive: +2.837 (p 2.7e-23)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.131 (p 2.6e-20)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.247 (p 6.8e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.317 (p 3e-40)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.134 (p 5.8e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.623 (p 8.2e-07)
* secondary, significantly worse: oscillations vs hlsjs: +1.796 (p 4.4e-32)
* secondary, significantly worse: oscillations vs festive: +1.671 (p 2.1e-28)
* secondary, significantly worse: oscillations vs robustmpc: +0.782 (p 1.2e-07)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.199 (p 2.5e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.535 (p 3.1e-24)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.043 (p 0.001)
* secondary, significantly worse: log QoE vs bola: -0.044 (p 0.018)
* secondary, worse mean (n.s.): switches vs robustmpc: +0.128 (p 0.89)

### v3pool / s0_ff2_low3: failed checks

* per-session easy vs dashjs_throughput: won 7/11, median +0.813, p 0.083
* per-session easy vs bba0: won 9/11, median +0.265, p 0.081
* mean easy vs hlsjs: tie (+1.321, p 0.061)
* per-session easy vs hlsjs: won 8/11, median +0.444, p 0.058
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* scenario norway_3g:tram per-session vs bola: won 31/107, median -0.086
* scenario norway_3g:tram per-session vs festive: won 42/107, median -0.033
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.653 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +0.931 (p 2.3e-05)
* secondary, significantly worse: switches vs hlsjs: +4.277 (p 2.1e-36)
* secondary, significantly worse: switches vs festive: +3.003 (p 9.7e-24)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.136 (p 1e-21)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.253 (p 9.6e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.323 (p 3e-40)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.140 (p 1.1e-12)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.720 (p 4.9e-08)
* secondary, significantly worse: oscillations vs hlsjs: +1.893 (p 1.4e-32)
* secondary, significantly worse: oscillations vs festive: +1.768 (p 4.5e-29)
* secondary, significantly worse: oscillations vs robustmpc: +0.879 (p 1.3e-08)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.221 (p 7.3e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.557 (p 5.7e-25)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.052 (p 0.00037)
* secondary, significantly worse: log QoE vs bola: -0.053 (p 0.0064)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.022 (p 0.17)
* secondary, worse mean (n.s.): switches vs robustmpc: +0.294 (p 0.51)
* secondary, worse mean (n.s.): log QoE vs robustmpc: -0.002 (p 0.78)
