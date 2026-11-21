# v2 development run v2_d5 (VALIDATION windows only)

Sessions: 73 (easy 7, medium 21, hard 45), 10 scenarios. Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean session QoE (bold = best)

| controller | easy | medium | hard | pooled |
|---|---|---|---|---|
| dashjs_throughput | 13.451 | 8.507 | -0.500 | 3.428 |
| bola | 11.987 | 7.574 | 0.140 | 3.415 |
| dashjs_dynamic | 12.155 | 6.931 | -0.936 | 2.583 |
| bba0 | 13.292 | 4.283 | -13.127 | -5.585 |
| hlsjs | 12.179 | 6.609 | -3.833 | 0.706 |
| festive | 0.186 | 0.237 | -1.425 | -0.792 |
| robustmpc | 12.916 | 7.884 | 0.017 | 3.517 |
| g05 | 14.409 | 9.969 | **1.098** | **4.926** |
| r00 | 14.409 | 9.969 | 1.098 | 4.926 |
| only3g_g05 | 13.469 | 7.876 | 0.123 | 3.633 |
| only3g_r00 | 13.591 | 7.876 | 0.123 | 3.645 |
| only3g_r05 | 13.212 | 6.983 | -0.268 | 3.110 |
| only45g_g05 | 14.155 | 9.726 | 0.982 | 4.761 |
| only45g_r00 | 14.155 | 9.726 | 0.982 | 4.761 |
| only45g_r05 | 14.138 | 9.563 | 0.752 | 4.570 |
| x2_g05 | 14.652 | **10.295** | 0.305 | 4.555 |
| x2_r00 | **14.757** | 9.268 | -1.991 | 2.854 |

## Mean QoE per scenario

| controller | belgium_4g:car (easy, n=3) | belgium_4g:bus (easy, n=4) | belgium_4g:tram (medium, n=3) | ireland_5g:static (medium, n=12) | norway_3g:bus (medium, n=6) | norway_3g:train (hard, n=7) | ireland_5g:driving (hard, n=17) | norway_3g:ferry (hard, n=12) | norway_3g:metro (hard, n=8) | norway_3g:car (hard, n=1) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 12.943 | 13.832 | 12.814 | 12.901 | -2.435 | -3.612 | 5.427 | -3.270 | -6.020 | -2.094 |
| bola | 11.150 | 12.615 | 11.397 | 10.720 | -0.628 | -2.018 | 4.469 | -1.641 | -4.532 | 0.433 |
| dashjs_dynamic | 11.249 | 12.835 | 11.301 | 10.526 | -2.444 | -3.264 | 4.132 | -3.270 | -6.021 | -2.094 |
| bba0 | 12.500 | 13.886 | 12.495 | 12.470 | -16.197 | -29.640 | 5.589 | -20.572 | -27.418 | -12.044 |
| hlsjs | 11.244 | 12.881 | 11.269 | 11.004 | -4.511 | -3.127 | -1.847 | -5.438 | -6.669 | -0.589 |
| festive | 0.137 | 0.224 | 0.072 | 0.663 | -0.531 | -2.908 | 0.972 | -1.627 | -5.146 | 0.423 |
| robustmpc | 12.778 | 13.020 | 12.019 | 11.232 | -0.878 | -2.106 | 4.550 | -1.726 | -5.200 | 0.476 |
| g05 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 |
| r00 | 14.412 | 14.406 | 14.067 | 13.874 | 0.110 | -1.286 | 6.478 | -1.268 | -4.586 | 0.171 |
| only3g_g05 | 13.384 | 13.533 | 13.067 | 10.475 | 0.084 | -1.198 | 3.859 | -1.269 | -4.569 | 0.092 |
| only3g_r00 | 13.384 | 13.747 | 13.067 | 10.475 | 0.084 | -1.198 | 3.859 | -1.269 | -4.569 | 0.092 |
| only3g_r05 | 12.976 | 13.390 | 12.563 | 9.028 | 0.101 | -1.210 | 2.850 | -1.293 | -4.577 | 0.092 |
| only45g_g05 | 14.262 | 14.075 | 13.766 | 13.644 | -0.130 | -1.074 | 6.044 | -1.379 | -4.317 | 0.049 |
| only45g_r00 | 14.262 | 14.075 | 13.766 | 13.644 | -0.130 | -1.073 | 6.044 | -1.380 | -4.317 | 0.049 |
| only45g_r05 | 14.221 | 14.075 | 13.695 | 13.378 | -0.135 | -1.071 | 5.427 | -1.378 | -4.312 | 0.082 |
| x2_g05 | 14.655 | 14.649 | 14.679 | 14.346 | 0.000 | -2.412 | 5.016 | -1.715 | -4.322 | 0.506 |
| x2_r00 | 14.900 | 14.649 | 14.679 | 14.451 | -3.804 | -3.747 | 1.209 | -3.234 | -5.589 | -0.407 |

g05: above the best competitor in 8/10 scenarios (not in: norway_3g:metro, norway_3g:car)
r00: above the best competitor in 8/10 scenarios (not in: norway_3g:metro, norway_3g:car)
only3g_g05: above the best competitor in 5/10 scenarios (not in: belgium_4g:bus, ireland_5g:static, ireland_5g:driving, norway_3g:metro, norway_3g:car)
only3g_r00: above the best competitor in 5/10 scenarios (not in: belgium_4g:bus, ireland_5g:static, ireland_5g:driving, norway_3g:metro, norway_3g:car)
only3g_r05: above the best competitor in 4/10 scenarios (not in: belgium_4g:bus, belgium_4g:tram, ireland_5g:static, ireland_5g:driving, norway_3g:metro, norway_3g:car)
only45g_g05: above the best competitor in 9/10 scenarios (not in: norway_3g:car)
only45g_r00: above the best competitor in 9/10 scenarios (not in: norway_3g:car)
only45g_r05: above the best competitor in 8/10 scenarios (not in: ireland_5g:driving, norway_3g:car)
x2_g05: above the best competitor in 7/10 scenarios (not in: norway_3g:train, ireland_5g:driving, norway_3g:ferry)
x2_r00: above the best competitor in 4/10 scenarios (not in: norway_3g:bus, norway_3g:train, ireland_5g:driving, norway_3g:ferry, norway_3g:metro, norway_3g:car)

## g05 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.498 | [+1.176, +1.831] | 62/73 | 6.1e-12 | 4e-10 | BETTER |
| pooled | bola | +1.511 | [+1.097, +1.925] | 49/73 | 5.8e-09 | 4.3e-07 | BETTER |
| pooled | dashjs_dynamic | +2.343 | [+1.943, +2.733] | 65/73 | 2e-16 | 2.7e-11 | BETTER |
| pooled | bba0 | +10.511 | [+7.639, +13.647] | 67/73 | 9.5e-09 | 2.7e-11 | BETTER |
| pooled | hlsjs | +4.220 | [+2.509, +6.594] | 61/73 | 0.00032 | 3.8e-09 | BETTER |
| pooled | festive | +5.718 | [+4.341, +7.128] | 52/73 | 1.2e-10 | 4.8e-09 | BETTER |
| pooled | robustmpc | +1.409 | [+0.985, +1.827] | 56/73 | 4.3e-08 | 2.6e-08 | BETTER |
| easy | dashjs_throughput | +0.958 | [+0.202, +1.765] | 5/7 | 0.07 | 0.11 | tie |
| easy | bola | +2.422 | [+1.255, +3.687] | 7/7 | 0.014 | 0.017 | BETTER |
| easy | dashjs_dynamic | +2.253 | [+1.008, +3.600] | 7/7 | 0.024 | 0.017 | BETTER |
| easy | bba0 | +1.116 | [+0.313, +2.019] | 6/7 | 0.06 | 0.032 | tie |
| easy | hlsjs | +2.229 | [+0.685, +4.005] | 7/7 | 0.07 | 0.017 | tie |
| easy | festive | +14.222 | [+13.760, +14.601] | 7/7 | 7e-09 | 0.017 | BETTER |
| easy | robustmpc | +1.492 | [+1.017, +1.941] | 7/7 | 0.0017 | 0.017 | BETTER |
| medium | dashjs_throughput | +1.462 | [+0.938, +1.992] | 18/21 | 6.8e-05 | 0.00014 | BETTER |
| medium | bola | +2.395 | [+1.725, +3.067] | 18/21 | 3.6e-06 | 2.3e-05 | BETTER |
| medium | dashjs_dynamic | +3.038 | [+2.504, +3.579] | 21/21 | 7e-09 | 2.1e-06 | BETTER |
| medium | bba0 | +5.686 | [+2.928, +8.709] | 21/21 | 0.0019 | 2.1e-06 | BETTER |
| medium | hlsjs | +3.360 | [+1.733, +5.237] | 17/21 | 0.002 | 0.00036 | BETTER |
| medium | festive | +9.732 | [+7.161, +12.107] | 19/21 | 8.9e-07 | 8.9e-06 | BETTER |
| medium | robustmpc | +2.085 | [+1.468, +2.739] | 20/21 | 1.1e-05 | 5.7e-06 | BETTER |
| hard | dashjs_throughput | +1.598 | [+1.152, +2.063] | 39/45 | 5.7e-08 | 1.4e-08 | BETTER |
| hard | bola | +0.957 | [+0.473, +1.471] | 24/45 | 0.00088 | 0.017 | BETTER |
| hard | dashjs_dynamic | +2.033 | [+1.505, +2.579] | 37/45 | 9.5e-09 | 1e-08 | BETTER |
| hard | bba0 | +14.225 | [+10.102, +18.646] | 40/45 | 2.4e-07 | 2e-09 | BETTER |
| hard | hlsjs | +4.931 | [+2.342, +8.773] | 37/45 | 0.0065 | 6.4e-07 | BETTER |
| hard | festive | +2.522 | [+1.497, +3.642] | 26/45 | 9.1e-05 | 0.00027 | BETTER |
| hard | robustmpc | +1.080 | [+0.479, +1.677] | 29/45 | 0.0016 | 0.00083 | BETTER |

Significantly better than every competitor: pooled: YES, easy: no, medium: YES, hard: YES

## Session QoE distribution (pooled): the worst sessions matter

| controller | mean | median | p10 | CVaR10 (mean of worst 10%) |
|---|---|---|---|---|
| dashjs_throughput | 3.428 | 0.349 | -4.630 | -10.807 |
| bola | 3.415 | 1.431 | -2.753 | -8.874 |
| dashjs_dynamic | 2.583 | 0.357 | -4.351 | -10.546 |
| bba0 | -5.585 | -0.386 | -30.018 | -44.327 |
| hlsjs | 0.706 | 0.082 | -7.349 | -24.043 |
| festive | -0.792 | 0.132 | -2.765 | -9.455 |
| robustmpc | 3.517 | 1.107 | -2.605 | -8.470 |
| g05 | 4.926 | 0.980 | -1.746 | -7.537 |
| r00 | 4.926 | 0.980 | -1.746 | -7.537 |
| only3g_g05 | 3.633 | 0.775 | -1.656 | -7.678 |
| only3g_r00 | 3.645 | 0.775 | -1.656 | -7.678 |
| only3g_r05 | 3.110 | 0.761 | -1.657 | -7.758 |
| only45g_g05 | 4.761 | 1.176 | -1.637 | -7.249 |
| only45g_r00 | 4.761 | 1.176 | -1.637 | -7.249 |
| only45g_r05 | 4.570 | 1.176 | -1.637 | -7.180 |
| x2_g05 | 4.555 | 0.716 | -2.906 | -9.681 |
| x2_r00 | 2.854 | -0.335 | -10.049 | -14.740 |

g05 CVaR10 minus each competitor's: dashjs_throughput +3.270, bola +1.337, dashjs_dynamic +3.009, bba0 +36.790, hlsjs +16.506, festive +1.918, robustmpc +0.933

## Every benchmark metric, pooled (mean per session; last columns: g05 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | g05 | r00 | only3g_g05 | only3g_r00 | only3g_r05 | only45g_g05 | only45g_r00 | only45g_r05 | x2_g05 | x2_r00 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 3.428 | 3.415 | 2.583 | -5.585 | 0.706 | -0.792 | 3.517 | 4.926 | 4.926 | 3.633 | 3.645 | 3.110 | 4.761 | 4.761 | 4.570 | 4.555 | 2.854 | +1.409 | 7e-08 | better |
| QoE mu 4.3 | 5.651 | 4.641 | 4.720 | 2.433 | 3.934 | 0.467 | 4.799 | 5.996 | 5.996 | 4.647 | 4.659 | 4.106 | 5.860 | 5.860 | 5.620 | 6.376 | 6.292 | +1.197 | 5.6e-07 | better |
| QoE mu 50 | -3.029 | -0.147 | -3.629 | -28.887 | -8.673 | -4.452 | -0.208 | 1.816 | 1.816 | 0.685 | 0.697 | 0.218 | 1.568 | 1.568 | 1.517 | -0.738 | -7.137 | +2.024 | 7e-08 | better |
| log QoE | 2.051 | 1.992 | 1.967 | -0.241 | 1.514 | 0.697 | 1.931 | 2.011 | 2.011 | 1.807 | 1.808 | 1.705 | 1.931 | 1.931 | 1.904 | 2.122 | 1.903 | +0.080 | 0.14 | tie |
| HD QoE | 8.349 | 7.792 | 7.834 | 2.187 | 6.302 | 1.638 | 7.613 | 8.513 | 8.513 | 7.377 | 7.381 | 6.892 | 8.327 | 8.327 | 8.162 | 8.976 | 8.526 | +0.899 | 7.8e-06 | better |
| P.1203 O46 MOS | 2.950 | 2.824 | 2.910 | 2.698 | 2.716 | 1.971 | 2.785 | 2.915 | 2.915 | 2.740 | 2.740 | 2.681 | 2.849 | 2.849 | 2.844 | 2.914 | 2.774 | +0.131 | 9.5e-05 | better |
| bitrate Mb/s | 6.787 | 6.048 | 6.406 | 7.037 | 5.250 | 0.988 | 5.571 | 6.818 | 6.818 | 5.890 | 5.898 | 5.424 | 6.628 | 6.628 | 6.405 | 7.518 | 8.051 | +1.246 | 0.00027 | better |
| bandwidth utilization | 0.479 | 0.447 | 0.468 | 0.777 | 0.379 | 0.269 | 0.398 | 0.385 | 0.385 | 0.356 | 0.357 | 0.335 | 0.342 | 0.342 | 0.330 | 0.540 | 0.663 | -0.013 | 0.47 | tie |
| HD share (>= 3 Mb/s) | 50.3% | 47.0% | 50.0% | 68.3% | 44.3% | 8.4% | 44.5% | 47.6% | 47.6% | 44.7% | 44.7% | 43.0% | 46.5% | 46.5% | 45.8% | 53.6% | 58.1% | +0.031 | 0.15 | tie |
| rebuffer s | 4.548 | 3.478 | 4.194 | 31.926 | 10.982 | 3.619 | 3.056 | 2.818 | 2.818 | 2.581 | 2.581 | 2.502 | 2.943 | 2.943 | 2.741 | 5.895 | 12.666 | -0.237 | 0.057 | tie |
| stall events | 0.986 | 0.836 | 1.014 | 6.575 | 1.849 | 0.932 | 0.849 | 0.616 | 0.616 | 0.603 | 0.603 | 0.562 | 0.712 | 0.712 | 0.630 | 1.493 | 4.370 | -0.233 | 0.075 | tie |
| sessions with a stall | 32.9% | 35.6% | 32.9% | 60.3% | 32.9% | 28.8% | 32.9% | 26.0% | 26.0% | 21.9% | 21.9% | 19.2% | 30.1% | 30.1% | 27.4% | 47.9% | 65.8% | -0.068 | 0.25 | tie |
| rebuffer ratio | 0.020 | 0.015 | 0.019 | 0.114 | 0.039 | 0.016 | 0.014 | 0.013 | 0.013 | 0.011 | 0.011 | 0.011 | 0.013 | 0.013 | 0.012 | 0.027 | 0.055 | -0.001 | 0.058 | tie |
| startup s | 4.758 | 1.656 | 4.758 | 1.656 | 2.535 | 1.656 | 2.313 | 1.664 | 1.664 | 1.667 | 1.667 | 1.667 | 1.658 | 1.658 | 1.658 | 1.733 | 1.733 | -0.650 | 3.7e-08 | better |
| switches | 6.137 | 11.425 | 10.082 | 24.671 | 2.658 | 3.726 | 6.671 | 8.466 | 8.466 | 12.699 | 12.671 | 13.479 | 6.164 | 6.192 | 6.507 | 8.548 | 9.260 | +1.795 | 0.0012 | worse |
| smoothness penalty | 0.320 | 0.956 | 0.901 | 1.657 | 0.130 | 0.058 | 0.301 | 0.428 | 0.428 | 0.869 | 0.866 | 0.952 | 0.364 | 0.364 | 0.398 | 0.472 | 0.496 | +0.127 | 0.056 | tie |
| QoE part: utility (Mb/s) | 6.787 | 6.048 | 6.406 | 7.037 | 5.250 | 0.988 | 5.571 | 6.818 | 6.818 | 5.890 | 5.898 | 5.424 | 6.628 | 6.628 | 6.405 | 7.518 | 8.051 | +1.246 | 0.00027 | better |
| QoE part: stall penalty | 3.039 | 1.676 | 2.923 | 10.966 | 4.414 | 1.722 | 1.753 | 1.463 | 1.463 | 1.387 | 1.387 | 1.361 | 1.502 | 1.502 | 1.436 | 2.491 | 4.702 | -0.290 | 4.6e-05 | better |
| QoE part: smoothness penalty | 0.320 | 0.956 | 0.901 | 1.657 | 0.130 | 0.058 | 0.301 | 0.428 | 0.428 | 0.869 | 0.866 | 0.952 | 0.364 | 0.364 | 0.398 | 0.472 | 0.496 | +0.127 | 0.056 | tie |
| P.1203 O35 audiovisual quality | 3.269 | 3.060 | 3.216 | 2.915 | 3.089 | 2.107 | 3.013 | 3.169 | 3.169 | 2.910 | 2.910 | 2.847 | 3.109 | 3.109 | 3.083 | 3.327 | 3.455 | +0.156 | 0.041 | better |
| P.1203 O23 stalling quality | 4.206 | 4.275 | 4.203 | 3.212 | 4.061 | 4.260 | 4.274 | 4.350 | 4.350 | 4.371 | 4.371 | 4.390 | 4.310 | 4.310 | 4.340 | 4.084 | 3.472 | +0.076 | 0.0019 | better |
| stalls per minute | 0.302 | 0.256 | 0.310 | 2.011 | 0.566 | 0.285 | 0.260 | 0.189 | 0.189 | 0.184 | 0.184 | 0.172 | 0.218 | 0.218 | 0.193 | 0.457 | 1.336 | -0.071 | 0.098 | tie |
| longest stall s | 5.860 | 3.028 | 5.615 | 9.404 | 4.720 | 2.745 | 3.003 | 2.716 | 2.716 | 2.507 | 2.507 | 2.507 | 2.694 | 2.694 | 2.668 | 4.031 | 5.516 | -0.287 | 6.1e-06 | better |
| p10 segment bitrate Mb/s | 3.629 | 2.216 | 3.263 | 3.660 | 4.415 | 0.315 | 2.362 | 4.270 | 4.270 | 2.316 | 2.316 | 2.100 | 3.492 | 3.492 | 3.319 | 5.911 | 6.715 | +1.908 | 0.0006 | better |
| lowest-rung share | 6.5% | 9.5% | 5.7% | 24.3% | 11.1% | 31.9% | 13.3% | 17.2% | 17.2% | 18.1% | 18.1% | 19.1% | 21.1% | 21.1% | 21.4% | 11.3% | 9.3% | +0.039 | 0.002 | worse |
| mean switch size (rungs) | 1.053 | 1.486 | 1.235 | 2.707 | 1.727 | 0.795 | 1.363 | 1.646 | 1.646 | 1.427 | 1.428 | 1.430 | 1.468 | 1.468 | 1.438 | 1.990 | 2.200 | +0.283 | 0.11 | tie |
| oscillations | 1.507 | 5.123 | 4.644 | 19.945 | 0.123 | 0.288 | 1.014 | 2.452 | 2.452 | 4.589 | 4.589 | 5.205 | 1.178 | 1.178 | 1.384 | 2.781 | 3.233 | +1.438 | 7.8e-06 | worse |
| data downloaded MB | 166.442 | 148.317 | 157.111 | 172.579 | 128.749 | 24.234 | 136.627 | 167.196 | 167.196 | 144.441 | 144.647 | 133.019 | 162.541 | 162.541 | 157.069 | 184.363 | 197.447 | +30.570 | 0.00027 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.528 | 11.729 | 11.660 | 9.075 | 12.015 | 12.708 | 11.957 | 12.063 | 12.063 | 12.327 | 12.325 | 12.472 | 12.200 | 12.200 | 12.305 | 10.856 | 9.616 | +0.106 | 0.39 | tie |
| decision time ms | 0.019 | 0.023 | 0.026 | 0.018 | 0.022 | 0.023 | 2.194 | 20.049 | 19.929 | 20.018 | 19.920 | 19.977 | 20.105 | 19.972 | 20.125 | 20.202 | 20.219 | +17.855 | 3.5e-12 | worse |

## Stall budget, one client's validation stream: g05

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0128 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.926 |
| all scenarios, one client | after_stall | 82 | 0.2683 | 0.030 | 0.3171 | 0 | 0.3471 | yes |  |
| all scenarios, one client | low_buffer | 20 | 0.1500 | 0.030 | 1.3000 | 0 | 1.3300 | yes |  |
| all scenarios, one client | volatile | 875 | 0.0091 | 0.030 | 0.0297 | 0 | 0.0597 | yes |  |
| all scenarios, one client | low_level | 341 | 0.0059 | 0.030 | 0.0762 | 0 | 0.1062 | yes |  |
| all scenarios, one client | calm | 2040 | 0.0039 | 0.030 | 0.0127 | 0 | 0.0427 | yes |  |

## Stall budget, one client's validation stream: x2_g05

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0259 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.789 |
| all scenarios, one client | after_stall | 192 | 0.1771 | 0.030 | 0.1354 | 3 | 0.1810 | yes |  |
| all scenarios, one client | low_buffer | 90 | 0.1556 | 0.030 | 0.2889 | 0 | 0.3189 | yes |  |
| all scenarios, one client | volatile | 783 | 0.0140 | 0.030 | 0.0332 | 0 | 0.0632 | yes |  |
| all scenarios, one client | low_level | 325 | 0.0123 | 0.030 | 0.0800 | 0 | 0.1100 | yes |  |
| all scenarios, one client | calm | 1968 | 0.0122 | 0.030 | 0.0132 | 0 | 0.0432 | yes |  |

## Stall budget, one client's validation stream: x2_r00

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0319 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.380 |
| all scenarios, one client | after_stall | 233 | 0.1674 | 0.030 | 0.1116 | 7 | 0.1716 | yes |  |
| all scenarios, one client | low_buffer | 101 | 0.1683 | 0.030 | 0.2574 | 0 | 0.2874 | yes |  |
| all scenarios, one client | volatile | 770 | 0.0104 | 0.030 | 0.0338 | 0 | 0.0638 | yes |  |
| all scenarios, one client | low_level | 327 | 0.0245 | 0.030 | 0.0795 | 0 | 0.1095 | yes |  |
| all scenarios, one client | calm | 1927 | 0.0182 | 0.030 | 0.0135 | 0 | 0.0435 | yes |  |

## Stall budget, one client's validation stream: only3g_g05

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0125 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 3.633 |
| all scenarios, one client | after_stall | 76 | 0.3158 | 0.030 | 0.3421 | 0 | 0.3721 | yes |  |
| all scenarios, one client | low_buffer | 18 | 0.1667 | 0.030 | 1.4444 | 0 | 1.4744 | yes |  |
| all scenarios, one client | volatile | 893 | 0.0045 | 0.030 | 0.0291 | 0 | 0.0591 | yes |  |
| all scenarios, one client | low_level | 340 | 0.0059 | 0.030 | 0.0765 | 0 | 0.1065 | yes |  |
| all scenarios, one client | calm | 2031 | 0.0044 | 0.030 | 0.0128 | 0 | 0.0428 | yes |  |

## Stall budget, one client's validation stream: only3g_r00

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0125 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 3.645 |
| all scenarios, one client | after_stall | 76 | 0.3158 | 0.030 | 0.3421 | 0 | 0.3721 | yes |  |
| all scenarios, one client | low_buffer | 18 | 0.1667 | 0.030 | 1.4444 | 0 | 1.4744 | yes |  |
| all scenarios, one client | volatile | 893 | 0.0045 | 0.030 | 0.0291 | 0 | 0.0591 | yes |  |
| all scenarios, one client | low_level | 340 | 0.0059 | 0.030 | 0.0765 | 0 | 0.1065 | yes |  |
| all scenarios, one client | calm | 2031 | 0.0044 | 0.030 | 0.0128 | 0 | 0.0428 | yes |  |

## Allocation and certification

```
{
 "g05": {
  "crc": {
   "lams": [
    -14.0,
    -10.0,
    -8.0,
    -6.0,
    -4.0,
    -2.0,
    0.0
   ],
   "mean_qoe": [
    2.89956919647424,
    4.672389220081343,
    4.852106545984694,
    4.909086801878818,
    4.926066757067056,
    4.926066757067056,
    4.926066757067056
   ],
   "risk": [
    0.01072066706372841,
    0.012209648600357356,
    0.012507444907683145,
    0.012805241215008933,
    0.012805241215008933,
    0.012805241215008933,
    0.012805241215008933
   ],
   "bound": [
    0.024089306698002348,
    0.02555816686251469,
    0.02585193889541716,
    0.02614571092831962,
    0.02614571092831962,
    0.02614571092831962,
    0.02614571092831962
   ],
   "chosen": 0.0,
   "feasible": true
  },
  "z0_cells": [
   14.0,
   14.0,
   14.0,
   14.0,
   14.0
  ]
 },
 "only3g_g05": {
  "crc": {
   "lams": [
    -14.0,
    -10.0,
    -8.0,
    -6.0,
    -4.0,
    -2.0,
    0.0
   ],
   "mean_qoe": [
    1.8339216596109849,
    3.4723788547311236,
    3.602943053738625,
    3.639157003894713,
    3.6331019906115434,
    3.6158983843190278,
    3.6331019906115434
   ],
   "risk": [
    0.011614055985705777,
    0.012507444907683143,
    0.012507444907683143,
    0.012507444907683143,
    0.012507444907683143,
    0.012507444907683143,
    0.012507444907683143
   ],
   "bound": [
    0.02497062279670975,
    0.02585193889541716,
    0.02585193889541716,
    0.02585193889541716,
    0.02585193889541716,
    0.02585193889541716,
    0.02585193889541716
   ],
   "chosen": 0.0,
   "feasible": true
  },
  "z0_cells": [
   14.0,
   14.0,
   14.0,
   14.0,
   14.0
  ]
 },
 "only45g_g05": {
  "crc": {
   "lams": [
    -14.0,
    -10.0,
    -8.0,
    -6.0,
    -4.0,
    -2.0,
    0.0
   ],
   "mean_qoe": [
    3.261168305985706,
    4.659514060854149,
    4.756670443684902,
    4.760962880038899,
    4.760962880038899,
    4.760962880038899,
    4.760962880038899
   ],
   "risk": [
    0.01072066706372841,
    0.013103037522334724,
    0.014592019058963667,
    0.014889815366289458,
    0.014889815366289458,
    0.014889815366289458,
    0.014889815366289458
   ],
   "bound": [
    0.024089306698002348,
    0.026439482961222092,
    0.02790834312573443,
    0.0282021151586369,
    0.0282021151586369,
    0.0282021151586369,
    0.0282021151586369
   ],
   "chosen": 0.0,
   "feasible": true
  },
  "z0_cells": [
   14.0,
   14.0,
   14.0,
   14.0,
   14.0
  ]
 }
}
```
