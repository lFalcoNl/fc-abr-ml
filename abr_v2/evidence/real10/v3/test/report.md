# v3 TEST on the fresh Irish 4G set (scored once)

Sessions: 590 (easy 26, medium 323, hard 241), 10 scenarios. Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean session QoE (bold = best)

| controller | easy | medium | hard | pooled |
|---|---|---|---|---|
| dashjs_throughput | 9.817 | 3.389 | -0.501 | 2.083 |
| bola | 9.007 | 4.356 | 0.858 | 3.132 |
| dashjs_dynamic | 8.292 | 2.798 | -0.641 | 1.635 |
| bba0 | 10.628 | 1.691 | -6.521 | -1.269 |
| hlsjs | 8.520 | 0.461 | -2.762 | -0.500 |
| festive | 0.278 | -0.394 | -1.811 | -0.943 |
| robustmpc | 9.513 | 4.504 | 0.671 | 3.159 |
| rcabr_v3 | 11.709 | 5.532 | 1.119 | 4.001 |
| rcabr_v3_g1 | 11.716 | 5.572 | 1.259 | 4.081 |
| rcabr_v3_g2 | 11.735 | 5.666 | 1.207 | 4.112 |
| rcabr_v3_g3 | 11.745 | 5.630 | 1.268 | 4.118 |
| rcabr_v3_g4 | 11.719 | 5.575 | **1.392** | **4.137** |
| rcabr_v2 | 11.638 | 5.666 | 0.812 | 3.947 |
| v1_locked | 11.300 | 5.544 | 1.081 | 3.975 |
| v3_single | **11.783** | 5.582 | 1.105 | 4.026 |
| v3_open_loop | 11.204 | 5.530 | 1.009 | 3.933 |
| v3_v2_planner | 11.620 | **5.718** | 0.836 | 3.984 |
| x2_v3 | 11.313 | 4.091 | -0.805 | 2.409 |
| x2_v3_no_recal | 9.284 | -0.362 | -6.042 | -2.257 |

## Mean QoE per scenario

| controller | ireland_4g:static_B (easy, n=8) | ireland_4g:pedestrian_B (easy, n=18) | ireland_4g:bus_B (medium, n=12) | ireland_4g:car_B (medium, n=75) | ireland_4g:car_A (medium, n=236) | ireland_4g:bus_A (hard, n=17) | ireland_4g:static_A (hard, n=50) | ireland_4g:train_B (hard, n=18) | ireland_4g:pedestrian_A (hard, n=114) | ireland_4g:train_A (hard, n=42) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 14.307 | 7.821 | 5.870 | 7.943 | 1.816 | 0.762 | 0.612 | -1.314 | 1.643 | -7.810 |
| bola | 13.407 | 7.052 | 5.475 | 7.254 | 3.378 | 2.701 | 1.853 | 0.091 | 2.551 | -5.340 |
| dashjs_dynamic | 12.922 | 6.234 | 4.535 | 6.571 | 1.511 | 0.909 | 0.546 | -0.866 | 1.242 | -7.697 |
| bba0 | 13.843 | 9.200 | 5.264 | 7.433 | -0.315 | -1.719 | -4.324 | -5.840 | -4.461 | -16.964 |
| hlsjs | 12.755 | 6.638 | -0.501 | 4.444 | -0.756 | 0.590 | -0.081 | -2.472 | -1.076 | -12.009 |
| festive | 0.148 | 0.335 | 0.686 | 0.079 | -0.599 | 0.593 | 0.661 | -1.177 | -1.073 | -8.002 |
| robustmpc | 13.745 | 7.632 | 6.030 | 7.594 | 3.445 | 1.888 | 1.573 | 0.596 | 2.646 | -6.221 |
| rcabr_v3 | 14.822 | 10.326 | 7.641 | 9.564 | 4.143 | 2.682 | 2.024 | -0.699 | 3.508 | -6.298 |
| rcabr_v3_g1 | 14.848 | 10.325 | 7.648 | 9.578 | 4.194 | 2.852 | 2.077 | -0.639 | 3.669 | -6.086 |
| rcabr_v3_g2 | 14.848 | 10.352 | 7.603 | 9.617 | 4.312 | 2.997 | 2.075 | -0.650 | 3.604 | -6.260 |
| rcabr_v3_g3 | 14.848 | 10.366 | 7.642 | 9.595 | 4.268 | 2.922 | 2.089 | -0.680 | 3.756 | -6.299 |
| rcabr_v3_g4 | 14.848 | 10.328 | 7.580 | 9.540 | 4.213 | 2.829 | 2.057 | 0.559 | 3.767 | -6.072 |
| rcabr_v2 | 14.910 | 10.183 | 7.217 | 9.539 | 4.356 | 2.501 | 1.587 | -0.567 | 2.907 | -5.887 |
| v1_locked | 14.887 | 9.706 | 7.063 | 9.368 | 4.252 | 2.744 | 1.681 | -0.075 | 2.907 | -4.767 |
| v3_single | 14.822 | 10.432 | 7.639 | 9.569 | 4.210 | 2.761 | 2.006 | -0.668 | 3.494 | -6.365 |
| v3_open_loop | 14.648 | 9.673 | 7.044 | 9.280 | 4.261 | 2.454 | 1.498 | 0.872 | 2.959 | -5.395 |
| v3_v2_planner | 14.907 | 10.159 | 7.194 | 9.509 | 4.438 | 2.483 | 1.598 | -0.457 | 2.920 | -5.840 |
| x2_v3 | 14.965 | 9.689 | 6.185 | 9.029 | 2.415 | 0.945 | 0.676 | -2.931 | 1.171 | -7.729 |
| x2_v3_no_recal | 14.965 | 6.759 | 3.652 | 6.729 | -2.820 | -3.891 | -3.934 | -9.434 | -3.541 | -14.759 |

rcabr_v3: above the best competitor in 7/10 scenarios (not in: ireland_4g:bus_A, ireland_4g:train_B, ireland_4g:train_A)
rcabr_v3_g1: above the best competitor in 8/10 scenarios (not in: ireland_4g:train_B, ireland_4g:train_A)
rcabr_v3_g2: above the best competitor in 8/10 scenarios (not in: ireland_4g:train_B, ireland_4g:train_A)
rcabr_v3_g3: above the best competitor in 8/10 scenarios (not in: ireland_4g:train_B, ireland_4g:train_A)
rcabr_v3_g4: above the best competitor in 8/10 scenarios (not in: ireland_4g:train_B, ireland_4g:train_A)
rcabr_v2: above the best competitor in 6/10 scenarios (not in: ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:train_A)
v1_locked: above the best competitor in 8/10 scenarios (not in: ireland_4g:static_A, ireland_4g:train_B)
v3_single: above the best competitor in 8/10 scenarios (not in: ireland_4g:train_B, ireland_4g:train_A)
v3_open_loop: above the best competitor in 7/10 scenarios (not in: ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_A)
v3_v2_planner: above the best competitor in 6/10 scenarios (not in: ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:train_A)
x2_v3: above the best competitor in 4/10 scenarios (not in: ireland_4g:car_A, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:pedestrian_A, ireland_4g:train_A)
x2_v3_no_recal: above the best competitor in 1/10 scenarios (not in: ireland_4g:pedestrian_B, ireland_4g:bus_B, ireland_4g:car_B, ireland_4g:car_A, ireland_4g:bus_A, ireland_4g:static_A, ireland_4g:train_B, ireland_4g:pedestrian_A, ireland_4g:train_A)

## rcabr_v3 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.918 | [+1.703, +2.136] | 508/590 | 2.7e-52 | 1.5e-71 | BETTER |
| pooled | bola | +0.870 | [+0.599, +1.129] | 444/590 | 3.5e-10 | 7.1e-31 | BETTER |
| pooled | dashjs_dynamic | +2.366 | [+2.108, +2.620] | 526/590 | 2.7e-56 | 1.8e-74 | BETTER |
| pooled | bba0 | +5.271 | [+4.503, +6.100] | 503/590 | 1.1e-33 | 1.4e-70 | BETTER |
| pooled | hlsjs | +4.502 | [+3.840, +5.214] | 481/590 | 3.1e-32 | 1.4e-64 | BETTER |
| pooled | festive | +4.945 | [+4.452, +5.447] | 504/590 | 5.6e-64 | 4.5e-67 | BETTER |
| pooled | robustmpc | +0.842 | [+0.585, +1.072] | 466/590 | 4.6e-11 | 8.9e-39 | BETTER |
| easy | dashjs_throughput | +1.892 | [+1.381, +2.423] | 24/26 | 2.7e-07 | 1.7e-07 | BETTER |
| easy | bola | +2.702 | [+2.131, +3.303] | 26/26 | 5.3e-09 | 8.9e-06 | BETTER |
| easy | dashjs_dynamic | +3.417 | [+2.767, +4.046] | 25/26 | 3.5e-10 | 1.1e-07 | BETTER |
| easy | bba0 | +1.081 | [+0.656, +1.517] | 22/26 | 7e-05 | 0.00015 | BETTER |
| easy | hlsjs | +3.189 | [+2.013, +4.380] | 18/26 | 2.5e-05 | 0.00041 | BETTER |
| easy | festive | +11.431 | [+10.220, +12.597] | 26/26 | 9.2e-16 | 8.9e-06 | BETTER |
| easy | robustmpc | +2.197 | [+1.681, +2.737] | 25/26 | 3.2e-08 | 7.6e-08 | BETTER |
| medium | dashjs_throughput | +2.142 | [+1.847, +2.454] | 283/323 | 4.5e-35 | 2.5e-41 | BETTER |
| medium | bola | +1.176 | [+0.788, +1.520] | 250/323 | 2.8e-09 | 4.8e-20 | BETTER |
| medium | dashjs_dynamic | +2.734 | [+2.353, +3.098] | 290/323 | 1e-35 | 1.8e-42 | BETTER |
| medium | bba0 | +3.840 | [+3.086, +4.686] | 274/323 | 1.5e-18 | 1.7e-37 | BETTER |
| medium | hlsjs | +5.071 | [+4.163, +6.099] | 267/323 | 1.2e-21 | 1.3e-36 | BETTER |
| medium | festive | +5.925 | [+5.274, +6.557] | 282/323 | 3.5e-49 | 3.2e-41 | BETTER |
| medium | robustmpc | +1.027 | [+0.687, +1.321] | 259/323 | 1.8e-09 | 9.7e-21 | BETTER |
| hard | dashjs_throughput | +1.620 | [+1.253, +1.973] | 201/241 | 4.1e-16 | 2.3e-28 | BETTER |
| hard | bola | +0.261 | [-0.146, +0.627] | 168/241 | 0.19 | 4.6e-08 | tie |
| hard | dashjs_dynamic | +1.760 | [+1.377, +2.123] | 211/241 | 2.4e-17 | 2.6e-30 | BETTER |
| hard | bba0 | +7.640 | [+6.169, +9.230] | 207/241 | 5.3e-18 | 4.9e-32 | BETTER |
| hard | hlsjs | +3.881 | [+2.842, +5.065] | 196/241 | 1.2e-10 | 8.5e-28 | BETTER |
| hard | festive | +2.930 | [+2.193, +3.679] | 196/241 | 6.7e-13 | 2.4e-23 | BETTER |
| hard | robustmpc | +0.448 | [+0.014, +0.799] | 182/241 | 0.029 | 7.9e-16 | BETTER |

Significantly better than every competitor: pooled: YES, easy: YES, medium: YES, hard: no

## Session QoE distribution (pooled): the worst sessions matter

| controller | mean | median | p10 | CVaR10 (mean of worst 10%) |
|---|---|---|---|---|
| dashjs_throughput | 2.083 | 1.832 | -4.577 | -17.311 |
| bola | 3.132 | 3.192 | -0.958 | -11.918 |
| dashjs_dynamic | 1.635 | 1.871 | -3.948 | -16.143 |
| bba0 | -1.269 | 2.993 | -18.876 | -39.842 |
| hlsjs | -0.500 | 0.700 | -12.655 | -27.402 |
| festive | -0.943 | 0.158 | -2.539 | -13.550 |
| robustmpc | 3.159 | 2.622 | -1.676 | -11.423 |
| rcabr_v3 | 4.001 | 3.563 | -1.845 | -14.299 |
| rcabr_v3_g1 | 4.081 | 3.693 | -1.213 | -13.945 |
| rcabr_v3_g2 | 4.112 | 3.606 | -1.587 | -13.449 |
| rcabr_v3_g3 | 4.118 | 3.612 | -1.439 | -13.530 |
| rcabr_v3_g4 | 4.137 | 3.696 | -1.463 | -13.194 |
| rcabr_v2 | 3.947 | 3.343 | -1.130 | -13.957 |
| v1_locked | 3.975 | 3.362 | -0.814 | -13.455 |
| v3_single | 4.026 | 3.549 | -1.776 | -14.143 |
| v3_open_loop | 3.933 | 3.069 | -0.889 | -12.659 |
| v3_v2_planner | 3.984 | 3.295 | -1.031 | -13.686 |
| x2_v3 | 2.409 | 2.188 | -5.795 | -19.912 |
| x2_v3_no_recal | -2.257 | -3.371 | -14.222 | -28.031 |

rcabr_v3 CVaR10 minus each competitor's: dashjs_throughput +3.013, bola -2.380, dashjs_dynamic +1.845, bba0 +25.543, hlsjs +13.103, festive -0.749, robustmpc -2.876

## Every benchmark metric, pooled (mean per session; last columns: rcabr_v3 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | rcabr_v3 | rcabr_v3_g1 | rcabr_v3_g2 | rcabr_v3_g3 | rcabr_v3_g4 | rcabr_v2 | v1_locked | v3_single | v3_open_loop | v3_v2_planner | x2_v3 | x2_v3_no_recal | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.083 | 3.132 | 1.635 | -1.269 | -0.500 | -0.943 | 3.159 | 4.001 | 4.081 | 4.112 | 4.118 | 4.137 | 3.947 | 3.975 | 4.026 | 3.933 | 3.984 | 2.409 | -2.257 | +0.842 | 4.9e-39 | better |
| QoE mu 4.3 | 5.227 | 4.424 | 4.418 | 3.862 | 3.734 | 0.372 | 4.594 | 5.931 | 5.943 | 5.943 | 5.936 | 5.935 | 5.616 | 5.493 | 5.939 | 5.410 | 5.618 | 5.955 | 5.339 | +1.338 | 2.7e-79 | better |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -1.607 | -1.329 | -1.208 | -1.166 | -1.088 | -0.906 | -0.436 | -1.532 | -0.359 | -0.765 | -7.894 | -24.333 | -0.598 | 3.4e-07 | worse |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 2.282 | 2.292 | 2.298 | 2.295 | 2.296 | 2.174 | 2.187 | 2.277 | 2.175 | 2.196 | 2.059 | 1.287 | +0.120 | 1.9e-36 | better |
| HD QoE | 9.504 | 8.965 | 8.941 | 6.757 | 7.126 | 1.646 | 8.719 | 9.924 | 9.971 | 9.988 | 9.958 | 9.963 | 9.239 | 9.268 | 9.925 | 9.126 | 9.270 | 9.530 | 7.547 | +1.205 | 1.2e-69 | better |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 3.042 | 3.048 | 3.053 | 3.049 | 3.051 | 2.970 | 2.987 | 3.039 | 2.956 | 2.978 | 2.816 | 2.417 | +0.150 | 4e-43 | better |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 7.382 | 7.349 | 7.328 | 7.322 | 7.311 | 6.919 | 6.683 | 7.384 | 6.575 | 6.907 | 8.139 | 9.132 | +1.830 | 9.1e-97 | better |
| bandwidth utilization | 0.606 | 0.533 | 0.578 | 0.815 | 0.474 | 0.191 | 0.482 | 0.678 | 0.671 | 0.669 | 0.667 | 0.666 | 0.577 | 0.557 | 0.676 | 0.542 | 0.578 | 0.787 | 0.932 | +0.196 | 7.6e-97 | better |
| HD share (>= 3 Mb/s) | 69.8% | 63.3% | 68.3% | 80.9% | 58.1% | 10.0% | 58.6% | 69.1% | 69.0% | 68.9% | 68.8% | 68.7% | 62.2% | 61.9% | 68.9% | 60.6% | 62.3% | 73.5% | 77.5% | +0.105 | 7.3e-59 | better |
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 6.564 | 6.278 | 6.148 | 6.096 | 6.012 | 5.434 | 4.826 | 6.492 | 4.667 | 5.285 | 13.330 | 30.296 | +2.751 | 3.2e-36 | worse |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.120 | 1.073 | 1.059 | 1.047 | 1.029 | 0.761 | 0.595 | 1.127 | 0.636 | 0.734 | 3.575 | 9.695 | +0.554 | 1.7e-33 | worse |
| sessions with a stall | 45.1% | 26.9% | 32.5% | 63.4% | 39.2% | 19.5% | 28.3% | 53.9% | 52.4% | 51.2% | 51.0% | 50.7% | 37.6% | 29.5% | 53.9% | 31.5% | 36.4% | 82.7% | 86.9% | +0.256 | 1.6e-28 | worse |
| rebuffer ratio | 0.027 | 0.013 | 0.021 | 0.070 | 0.053 | 0.013 | 0.013 | 0.024 | 0.023 | 0.023 | 0.022 | 0.022 | 0.018 | 0.015 | 0.024 | 0.015 | 0.018 | 0.054 | 0.121 | +0.012 | 1.5e-36 | worse |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.559 | 1.531 | 1.519 | 1.519 | 1.560 | 1.519 | 1.519 | -0.676 | 1.6e-78 | better |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 11.041 | 10.737 | 10.639 | 10.808 | 10.831 | 12.397 | 11.649 | 11.108 | 10.690 | 12.200 | 11.363 | 12.566 | +3.378 | 5.6e-47 | worse |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.741 | 0.722 | 0.712 | 0.717 | 0.715 | 0.690 | 0.633 | 0.742 | 0.622 | 0.688 | 0.881 | 1.001 | +0.311 | 1.1e-69 | worse |
| QoE part: utility (Mb/s) | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 7.382 | 7.349 | 7.328 | 7.322 | 7.311 | 6.919 | 6.683 | 7.384 | 6.575 | 6.907 | 8.139 | 9.132 | +1.830 | 9.1e-97 | better |
| QoE part: stall penalty | 4.299 | 1.767 | 3.805 | 7.017 | 5.791 | 1.799 | 1.962 | 2.639 | 2.546 | 2.504 | 2.487 | 2.459 | 2.283 | 2.076 | 2.616 | 2.020 | 2.235 | 4.849 | 10.389 | +0.678 | 2.3e-05 | worse |
| QoE part: smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.741 | 0.722 | 0.712 | 0.717 | 0.715 | 0.690 | 0.633 | 0.742 | 0.622 | 0.688 | 0.881 | 1.001 | +0.311 | 1.1e-69 | worse |
| P.1203 O35 audiovisual quality | 3.494 | 3.222 | 3.391 | 3.286 | 3.365 | 2.127 | 3.135 | 3.419 | 3.419 | 3.417 | 3.413 | 3.413 | 3.270 | 3.254 | 3.414 | 3.224 | 3.277 | 3.514 | 3.618 | +0.284 | 1.3e-84 | better |
| P.1203 O23 stalling quality | 4.069 | 4.362 | 4.204 | 3.607 | 3.896 | 4.368 | 4.366 | 4.151 | 4.165 | 4.173 | 4.177 | 4.181 | 4.289 | 4.355 | 4.149 | 4.341 | 4.299 | 3.485 | 2.489 | -0.215 | 7.7e-19 | worse |
| stalls per minute | 0.435 | 0.191 | 0.317 | 1.108 | 0.825 | 0.206 | 0.173 | 0.343 | 0.328 | 0.324 | 0.320 | 0.315 | 0.233 | 0.182 | 0.345 | 0.194 | 0.224 | 1.093 | 2.965 | +0.169 | 1.7e-33 | worse |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 4.745 | 4.603 | 4.497 | 4.462 | 4.455 | 4.059 | 3.725 | 4.795 | 3.659 | 3.964 | 7.036 | 10.198 | +1.065 | 0.57 | tie |
| p10 segment bitrate Mb/s | 3.677 | 2.394 | 3.285 | 2.859 | 5.027 | 0.271 | 2.499 | 3.466 | 3.462 | 3.478 | 3.456 | 3.422 | 3.413 | 3.214 | 3.463 | 3.058 | 3.448 | 4.129 | 5.156 | +0.966 | 2.6e-24 | better |
| lowest-rung share | 3.1% | 7.4% | 2.9% | 15.4% | 6.6% | 44.9% | 8.5% | 8.8% | 9.2% | 9.1% | 9.2% | 9.3% | 8.8% | 9.6% | 9.1% | 9.9% | 8.4% | 7.2% | 6.4% | +0.003 | 1.4e-15 | worse |
| mean switch size (rungs) | 0.976 | 1.554 | 1.251 | 2.582 | 2.223 | 0.720 | 1.451 | 1.805 | 1.928 | 1.929 | 1.925 | 1.909 | 1.558 | 1.549 | 1.799 | 1.607 | 1.560 | 2.305 | 2.572 | +0.354 | 1.3e-64 | worse |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.839 | 3.681 | 3.678 | 3.747 | 3.746 | 4.334 | 3.707 | 3.892 | 3.322 | 4.180 | 4.469 | 5.581 | +2.653 | 1.5e-66 | worse |
| data downloaded MB | 167.442 | 144.559 | 157.156 | 180.225 | 133.486 | 22.329 | 136.153 | 181.042 | 180.230 | 179.703 | 179.562 | 179.300 | 169.697 | 163.906 | 181.085 | 161.254 | 169.393 | 199.609 | 223.970 | +44.888 | 9.1e-97 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.142 | 11.625 | 11.437 | 9.419 | 11.654 | 13.197 | 11.811 | 10.576 | 10.644 | 10.671 | 10.661 | 10.691 | 11.411 | 11.611 | 10.595 | 11.657 | 11.408 | 9.269 | 7.734 | -1.234 | 7.6e-97 | worse |
| decision time ms | 0.012 | 0.014 | 0.016 | 0.011 | 0.013 | 0.016 | 1.962 | 16.029 | 16.050 | 16.075 | 16.076 | 16.014 | 14.532 | 14.398 | 15.368 | 15.606 | 15.173 | 15.986 | 15.849 | +14.067 | 7.6e-97 | worse |

## Each variant alone against the 7 competitors (paired t-test, BH over its own tests)

| variant | pooled QoE | CVaR10 | scenarios above the best competitor | better than all 7: pooled | better than all 7: easy | better than all 7: medium | better than all 7: hard |
|---|---|---|---|---|---|---|---|
| rcabr_v3 | 4.001 | -14.299 | 7/10 | YES | YES | YES | no |
| rcabr_v3_g1 | 4.081 | -13.945 | 8/10 | YES | YES | YES | YES |
| rcabr_v3_g2 | 4.112 | -13.449 | 8/10 | YES | YES | YES | no |
| rcabr_v3_g3 | 4.118 | -13.530 | 8/10 | YES | YES | YES | YES |
| rcabr_v3_g4 | 4.137 | -13.194 | 8/10 | YES | YES | YES | YES |

## Pre-registered paired comparisons (pooled; t-test with BH over this table)

| a | b | a minus b | 95% CI | sessions a > b | p_adj (t) | p (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| rcabr_v3 | rcabr_v2 | +0.055 | [-0.153, +0.339] | 344/590 | 0.89 | 7e-05 | tie |
| rcabr_v3 | v1_locked | +0.027 | [-0.214, +0.328] | 364/590 | 0.89 | 6.6e-06 | tie |
| rcabr_v3 | v3_single | -0.025 | [-0.103, +0.054] | 205/590 | 0.89 | 0.88 | tie |
| rcabr_v3 | v3_open_loop | +0.068 | [-0.153, +0.316] | 401/590 | 0.89 | 2.4e-11 | tie |
| rcabr_v3 | v3_v2_planner | +0.017 | [-0.196, +0.307] | 343/590 | 0.89 | 0.00025 | tie |
| x2_v3 | x2_v3_no_recal | +4.667 | [+4.228, +5.083] | 461/590 | 2.8e-73 | 1.6e-78 | BETTER |

## Weak-spot check per seed: mean AND per-session significance against each of the 7, pooled and every level; per-scenario median; scenario means

| controller | pooled QoE | easy | medium | hard | scenarios won | failed QoE checks | secondary significantly worse | secondary worse mean (n.s.) |
|---|---|---|---|---|---|---|---|---|
| rcabr_v3 | 4.001 | 11.709 | 5.532 | 1.119 | 7/10 | 4 | 31 | 2 |
| rcabr_v3_g1 | 4.081 | 11.716 | 5.572 | 1.259 | 8/10 | 2 | 30 | 2 |
| rcabr_v3_g2 | 4.112 | 11.735 | 5.666 | 1.207 | 8/10 | 3 | 29 | 3 |
| rcabr_v3_g3 | 4.118 | 11.745 | 5.630 | 1.268 | 8/10 | 2 | 29 | 4 |
| rcabr_v3_g4 | 4.137 | 11.719 | 5.575 | 1.392 | 8/10 | 2 | 29 | 3 |

## Secondary metrics, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | rcabr_v3 | rcabr_v3_g1 | rcabr_v3_g2 | rcabr_v3_g3 | rcabr_v3_g4 | rcabr_v2 | v1_locked | v3_single | v3_open_loop | v3_v2_planner | x2_v3 | x2_v3_no_recal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 6.564 | 6.278 | 6.148 | 6.096 | 6.012 | 5.434 | 4.826 | 6.492 | 4.667 | 5.285 | 13.330 | 30.296 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 1.120 | 1.073 | 1.059 | 1.047 | 1.029 | 0.761 | 0.595 | 1.127 | 0.636 | 0.734 | 3.575 | 9.695 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.539 | 0.524 | 0.512 | 0.510 | 0.507 | 0.376 | 0.295 | 0.539 | 0.315 | 0.364 | 0.827 | 0.869 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 4.745 | 4.603 | 4.497 | 4.462 | 4.455 | 4.059 | 3.725 | 4.795 | 3.659 | 3.964 | 7.036 | 10.198 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.559 | 1.531 | 1.519 | 1.519 | 1.560 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 11.041 | 10.737 | 10.639 | 10.808 | 10.831 | 12.397 | 11.649 | 11.108 | 10.690 | 12.200 | 11.363 | 12.566 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.741 | 0.722 | 0.712 | 0.717 | 0.715 | 0.690 | 0.633 | 0.742 | 0.622 | 0.688 | 0.881 | 1.001 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.839 | 3.681 | 3.678 | 3.747 | 3.746 | 4.334 | 3.707 | 3.892 | 3.322 | 4.180 | 4.469 | 5.581 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 7.382 | 7.349 | 7.328 | 7.322 | 7.311 | 6.919 | 6.683 | 7.384 | 6.575 | 6.907 | 8.139 | 9.132 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 3.042 | 3.048 | 3.053 | 3.049 | 3.051 | 2.970 | 2.987 | 3.039 | 2.956 | 2.978 | 2.816 | 2.417 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -1.607 | -1.329 | -1.208 | -1.166 | -1.088 | -0.906 | -0.436 | -1.532 | -0.359 | -0.765 | -7.894 | -24.333 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 2.282 | 2.292 | 2.298 | 2.295 | 2.296 | 2.174 | 2.187 | 2.277 | 2.175 | 2.196 | 2.059 | 1.287 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 3.260 | 3.360 | 3.401 | 3.400 | 3.422 | 3.257 | 3.342 | 3.285 | 3.311 | 3.296 | 1.528 | -3.259 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 1.777 | 1.917 | 1.977 | 1.965 | 1.992 | 1.878 | 2.077 | 1.801 | 2.067 | 1.919 | -0.234 | -5.261 |

### rcabr_v3: failed checks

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

### rcabr_v3_g1: failed checks

* scenario ireland_4g:train_B: -0.639 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.086 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.386 (p 2.9e-29)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.474 (p 4.4e-05)
* secondary, significantly worse: rebuffer s vs festive: +2.289 (p 2.6e-23)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.466 (p 1.1e-31)
* secondary, significantly worse: stall events vs bola: +0.449 (p 9.5e-27)
* secondary, significantly worse: stall events vs dashjs_dynamic: +0.037 (p 0.05)
* secondary, significantly worse: stall events vs festive: +0.400 (p 6.2e-18)
* secondary, significantly worse: stall events vs robustmpc: +0.507 (p 4e-32)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.073 (p 6.8e-05)
* secondary, significantly worse: sessions with a stall vs bola: +0.254 (p 2.1e-29)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.198 (p 4.2e-20)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.132 (p 5.3e-10)
* secondary, significantly worse: sessions with a stall vs festive: +0.329 (p 4.2e-39)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.241 (p 8.5e-27)
* secondary, significantly worse: longest stall s vs bola: +1.674 (p 9.4e-26)
* secondary, significantly worse: longest stall s vs festive: +1.829 (p 3.1e-24)
* secondary, significantly worse: switches vs dashjs_throughput: +3.222 (p 3.5e-55)
* secondary, significantly worse: switches vs hlsjs: +8.459 (p 2.1e-90)
* secondary, significantly worse: switches vs festive: +7.332 (p 3.4e-94)
* secondary, significantly worse: switches vs robustmpc: +3.075 (p 3.7e-40)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.276 (p 2e-68)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.569 (p 1.4e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.667 (p 3.1e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.291 (p 4e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.978 (p 4.5e-45)
* secondary, significantly worse: oscillations vs hlsjs: +3.563 (p 7.2e-82)
* secondary, significantly worse: oscillations vs festive: +3.492 (p 9.7e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.495 (p 3.3e-62)
* secondary, significantly worse: QoE mu 50 vs bola: -0.706 (p 0.0001)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.320 (p 6.7e-11)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +0.923 (p 0.54)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.003 (p 0.86)

### rcabr_v3_g2: failed checks

* mean hard vs bola: tie (+0.349, p 0.072)
* scenario ireland_4g:train_B: -0.650 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.260 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.256 (p 3.2e-29)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.344 (p 4.1e-05)
* secondary, significantly worse: rebuffer s vs festive: +2.158 (p 9.6e-22)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.336 (p 2.3e-31)
* secondary, significantly worse: stall events vs bola: +0.436 (p 5e-27)
* secondary, significantly worse: stall events vs festive: +0.386 (p 1.7e-17)
* secondary, significantly worse: stall events vs robustmpc: +0.493 (p 8e-31)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.061 (p 0.00083)
* secondary, significantly worse: sessions with a stall vs bola: +0.242 (p 6.6e-28)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.186 (p 1.1e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.120 (p 1.2e-08)
* secondary, significantly worse: sessions with a stall vs festive: +0.317 (p 6.1e-38)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.229 (p 4.6e-25)
* secondary, significantly worse: longest stall s vs bola: +1.567 (p 1.9e-26)
* secondary, significantly worse: longest stall s vs festive: +1.723 (p 4.1e-23)
* secondary, significantly worse: switches vs dashjs_throughput: +3.124 (p 2e-52)
* secondary, significantly worse: switches vs hlsjs: +8.361 (p 2.7e-90)
* secondary, significantly worse: switches vs festive: +7.234 (p 1.7e-94)
* secondary, significantly worse: switches vs robustmpc: +2.976 (p 2.6e-39)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.266 (p 1.8e-66)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.559 (p 1.5e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.657 (p 3.1e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.281 (p 3.2e-65)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.975 (p 9.1e-43)
* secondary, significantly worse: oscillations vs hlsjs: +3.559 (p 5.8e-82)
* secondary, significantly worse: oscillations vs festive: +3.488 (p 1.5e-81)
* secondary, significantly worse: oscillations vs robustmpc: +2.492 (p 8.7e-62)
* secondary, significantly worse: QoE mu 50 vs bola: -0.585 (p 0.00012)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.199 (p 4.8e-10)
* secondary, worse mean (n.s.): stall events vs dashjs_dynamic: +0.024 (p 0.13)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +0.816 (p 0.54)
* secondary, worse mean (n.s.): bitrate Mb/s vs bba0: -0.021 (p 0.093)

### rcabr_v3_g3: failed checks

* scenario ireland_4g:train_B: -0.680 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.299 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.204 (p 1.2e-27)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.292 (p 5.6e-05)
* secondary, significantly worse: rebuffer s vs festive: +2.107 (p 4.8e-21)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.284 (p 9.4e-30)
* secondary, significantly worse: stall events vs bola: +0.424 (p 2.8e-26)
* secondary, significantly worse: stall events vs festive: +0.375 (p 2.1e-17)
* secondary, significantly worse: stall events vs robustmpc: +0.481 (p 1.6e-30)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.059 (p 0.001)
* secondary, significantly worse: sessions with a stall vs bola: +0.241 (p 2.2e-27)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.185 (p 2.9e-18)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.119 (p 2.1e-08)
* secondary, significantly worse: sessions with a stall vs festive: +0.315 (p 2.2e-37)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.227 (p 7.6e-25)
* secondary, significantly worse: longest stall s vs bola: +1.533 (p 1.9e-24)
* secondary, significantly worse: longest stall s vs festive: +1.688 (p 1.5e-21)
* secondary, significantly worse: switches vs dashjs_throughput: +3.293 (p 8.7e-56)
* secondary, significantly worse: switches vs hlsjs: +8.531 (p 1.8e-90)
* secondary, significantly worse: switches vs festive: +7.403 (p 1.2e-94)
* secondary, significantly worse: switches vs robustmpc: +3.146 (p 6.2e-42)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.272 (p 9.2e-69)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.565 (p 9.3e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.663 (p 3.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.287 (p 4.4e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.044 (p 7.1e-45)
* secondary, significantly worse: oscillations vs hlsjs: +3.629 (p 1.1e-82)
* secondary, significantly worse: oscillations vs festive: +3.558 (p 2.7e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.561 (p 2.2e-64)
* secondary, significantly worse: QoE mu 50 vs bola: -0.543 (p 2.4e-05)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.157 (p 2.7e-12)
* secondary, worse mean (n.s.): stall events vs dashjs_dynamic: +0.012 (p 0.19)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +0.782 (p 0.3)
* secondary, worse mean (n.s.): bitrate Mb/s vs bba0: -0.027 (p 0.1)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.002 (p 0.81)

### rcabr_v3_g4: failed checks

* scenario ireland_4g:train_B: 0.559 vs best competitor 0.596
* scenario ireland_4g:train_A: -6.072 vs best competitor -5.340
* secondary, significantly worse: rebuffer s vs bola: +2.119 (p 1.1e-26)
* secondary, significantly worse: rebuffer s vs dashjs_dynamic: +0.207 (p 0.00035)
* secondary, significantly worse: rebuffer s vs festive: +2.022 (p 8.8e-22)
* secondary, significantly worse: rebuffer s vs robustmpc: +2.199 (p 1.5e-30)
* secondary, significantly worse: stall events vs bola: +0.405 (p 1.5e-24)
* secondary, significantly worse: stall events vs festive: +0.356 (p 2.7e-16)
* secondary, significantly worse: stall events vs robustmpc: +0.463 (p 5.5e-29)
* secondary, significantly worse: sessions with a stall vs dashjs_throughput: +0.056 (p 0.0025)
* secondary, significantly worse: sessions with a stall vs bola: +0.237 (p 4.4e-26)
* secondary, significantly worse: sessions with a stall vs dashjs_dynamic: +0.181 (p 3e-17)
* secondary, significantly worse: sessions with a stall vs hlsjs: +0.115 (p 5.1e-08)
* secondary, significantly worse: sessions with a stall vs festive: +0.312 (p 2.7e-36)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.224 (p 6.8e-24)
* secondary, significantly worse: longest stall s vs bola: +1.525 (p 2e-24)
* secondary, significantly worse: longest stall s vs festive: +1.681 (p 1.1e-22)
* secondary, significantly worse: switches vs dashjs_throughput: +3.315 (p 4.8e-56)
* secondary, significantly worse: switches vs hlsjs: +8.553 (p 2.4e-90)
* secondary, significantly worse: switches vs festive: +7.425 (p 6.6e-95)
* secondary, significantly worse: switches vs robustmpc: +3.168 (p 2e-42)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.269 (p 7.5e-69)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.563 (p 1.5e-90)
* secondary, significantly worse: smoothness penalty vs festive: +0.660 (p 3.7e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.284 (p 9.6e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.042 (p 2.6e-45)
* secondary, significantly worse: oscillations vs hlsjs: +3.627 (p 1e-81)
* secondary, significantly worse: oscillations vs festive: +3.556 (p 4.3e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.559 (p 9.2e-63)
* secondary, significantly worse: QoE mu 50 vs bola: -0.466 (p 2.6e-05)
* secondary, significantly worse: QoE mu 50 vs robustmpc: -0.079 (p 1e-11)
* secondary, worse mean (n.s.): longest stall s vs robustmpc: +0.774 (p 0.35)
* secondary, worse mean (n.s.): bitrate Mb/s vs bba0: -0.038 (p 0.062)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.001 (p 0.76)

## Stall budget per client stream and per cell: rcabr_v3

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| fresh, one client | global | 27140 | 0.0216 | 0.030 | 0.0019 | 0 | 0.0319 | yes | 4.009 |
| fresh, one client | after_stall | 1421 | 0.0985 | 0.030 | 0.0183 | 77 | 0.1025 | yes |  |
| fresh, one client | low_buffer | 599 | 0.0484 | 0.030 | 0.0434 | 0 | 0.0734 | yes |  |
| fresh, one client | volatile | 2938 | 0.0102 | 0.030 | 0.0088 | 0 | 0.0388 | yes |  |
| fresh, one client | low_level | 937 | 0.0235 | 0.030 | 0.0277 | 0 | 0.0577 | yes |  |
| fresh, one client | calm | 21245 | 0.0172 | 0.030 | 0.0012 | 0 | 0.0312 | yes |  |

## Stall budget per client stream and per cell: x2_v3

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| fresh, one client | global | 27140 | 0.0311 | 0.030 | 0.0019 | 16 | 0.0325 | yes | 3.382 |
| fresh, one client | after_stall | 2159 | 0.0783 | 0.030 | 0.0120 | 83 | 0.0805 | yes |  |
| fresh, one client | low_buffer | 1069 | 0.0440 | 0.030 | 0.0243 | 0 | 0.0543 | yes |  |
| fresh, one client | volatile | 2803 | 0.0243 | 0.030 | 0.0093 | 0 | 0.0393 | yes |  |
| fresh, one client | low_level | 819 | 0.0354 | 0.030 | 0.0317 | 0 | 0.0617 | yes |  |
| fresh, one client | calm | 20290 | 0.0262 | 0.030 | 0.0013 | 0 | 0.0313 | yes |  |
