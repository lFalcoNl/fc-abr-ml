# v2 development run v2_d9 (VALIDATION windows only)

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
| onpbig3 | 14.485 | 10.105 | **1.188** | **5.028** |
| onpbig1 | 14.488 | **10.120** | 1.168 | 5.020 |
| onpbig2 | **14.560** | 10.096 | 1.063 | 4.956 |
| onpbig4 | 14.485 | 10.112 | 1.098 | 4.975 |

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
| onpbig3 | 14.471 | 14.496 | 14.113 | 14.070 | 0.172 | -1.046 | 6.652 | -1.292 | -4.602 | 0.010 |
| onpbig1 | 14.492 | 14.485 | 14.103 | 14.082 | 0.205 | -1.041 | 6.586 | -1.284 | -4.599 | 0.069 |
| onpbig2 | 14.592 | 14.535 | 14.130 | 14.044 | 0.181 | -1.423 | 6.476 | -1.297 | -4.605 | 0.098 |
| onpbig4 | 14.551 | 14.436 | 14.073 | 14.055 | 0.245 | -1.433 | 6.556 | -1.276 | -4.599 | 0.100 |

onpbig3: above the best competitor in 8/10 scenarios (not in: norway_3g:metro, norway_3g:car)
onpbig1: above the best competitor in 8/10 scenarios (not in: norway_3g:metro, norway_3g:car)
onpbig2: above the best competitor in 8/10 scenarios (not in: norway_3g:metro, norway_3g:car)
onpbig4: above the best competitor in 8/10 scenarios (not in: norway_3g:metro, norway_3g:car)

## onpbig3 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.600 | [+1.276, +1.937] | 61/73 | 5.3e-13 | 7.3e-11 | BETTER |
| pooled | bola | +1.613 | [+1.181, +2.053] | 50/73 | 3.9e-09 | 1.6e-07 | BETTER |
| pooled | dashjs_dynamic | +2.445 | [+2.032, +2.855] | 66/73 | 2e-16 | 1.6e-11 | BETTER |
| pooled | bba0 | +10.613 | [+7.752, +13.750] | 68/73 | 9.1e-09 | 1.6e-11 | BETTER |
| pooled | hlsjs | +4.322 | [+2.616, +6.693] | 61/73 | 0.00024 | 7.7e-10 | BETTER |
| pooled | festive | +5.820 | [+4.431, +7.242] | 53/73 | 9.8e-11 | 1.9e-09 | BETTER |
| pooled | robustmpc | +1.511 | [+1.069, +1.940] | 57/73 | 1.5e-08 | 4.4e-09 | BETTER |
| easy | dashjs_throughput | +1.035 | [+0.295, +1.816] | 5/7 | 0.055 | 0.11 | tie |
| easy | bola | +2.498 | [+1.333, +3.733] | 7/7 | 0.011 | 0.016 | BETTER |
| easy | dashjs_dynamic | +2.330 | [+1.094, +3.666] | 7/7 | 0.02 | 0.016 | BETTER |
| easy | bba0 | +1.193 | [+0.433, +2.028] | 7/7 | 0.04 | 0.016 | BETTER |
| easy | hlsjs | +2.306 | [+0.745, +4.134] | 7/7 | 0.061 | 0.016 | tie |
| easy | festive | +14.299 | [+13.891, +14.650] | 7/7 | 4.4e-09 | 0.016 | BETTER |
| easy | robustmpc | +1.569 | [+1.083, +2.019] | 7/7 | 0.0014 | 0.016 | BETTER |
| medium | dashjs_throughput | +1.598 | [+1.069, +2.142] | 18/21 | 3e-05 | 6.8e-05 | BETTER |
| medium | bola | +2.531 | [+1.804, +3.266] | 18/21 | 5.6e-06 | 2.3e-05 | BETTER |
| medium | dashjs_dynamic | +3.174 | [+2.594, +3.769] | 21/21 | 1.1e-08 | 2.1e-06 | BETTER |
| medium | bba0 | +5.822 | [+3.090, +8.846] | 21/21 | 0.0014 | 2.1e-06 | BETTER |
| medium | hlsjs | +3.496 | [+1.864, +5.360] | 17/21 | 0.0014 | 0.00015 | BETTER |
| medium | festive | +9.868 | [+7.264, +12.249] | 19/21 | 7.8e-07 | 8.9e-06 | BETTER |
| medium | robustmpc | +2.221 | [+1.543, +2.935] | 20/21 | 1.6e-05 | 5.7e-06 | BETTER |
| hard | dashjs_throughput | +1.688 | [+1.250, +2.152] | 38/45 | 1.5e-08 | 9.9e-10 | BETTER |
| hard | bola | +1.047 | [+0.539, +1.594] | 25/45 | 0.00059 | 0.0088 | BETTER |
| hard | dashjs_dynamic | +2.123 | [+1.576, +2.682] | 38/45 | 9.2e-09 | 1.7e-09 | BETTER |
| hard | bba0 | +14.315 | [+10.198, +18.737] | 40/45 | 2.1e-07 | 5.9e-10 | BETTER |
| hard | hlsjs | +5.021 | [+2.432, +8.852] | 37/45 | 0.0057 | 1.9e-07 | BETTER |
| hard | festive | +2.612 | [+1.547, +3.783] | 27/45 | 9.5e-05 | 9e-05 | BETTER |
| hard | robustmpc | +1.170 | [+0.554, +1.766] | 30/45 | 0.0008 | 9e-05 | BETTER |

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
| onpbig3 | 5.028 | 0.899 | -1.654 | -7.462 |
| onpbig1 | 5.020 | 0.925 | -1.719 | -7.556 |
| onpbig2 | 4.956 | 0.886 | -1.748 | -7.889 |
| onpbig4 | 4.975 | 1.007 | -1.724 | -7.938 |

onpbig3 CVaR10 minus each competitor's: dashjs_throughput +3.345, bola +1.411, dashjs_dynamic +3.083, bba0 +36.864, hlsjs +16.581, festive +1.993, robustmpc +1.008

## Every benchmark metric, pooled (mean per session; last columns: onpbig3 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | onpbig3 | onpbig1 | onpbig2 | onpbig4 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 3.428 | 3.415 | 2.583 | -5.585 | 0.706 | -0.792 | 3.517 | 5.028 | 5.020 | 4.956 | 4.975 | +1.511 | 1.7e-08 | better |
| QoE mu 4.3 | 5.651 | 4.641 | 4.720 | 2.433 | 3.934 | 0.467 | 4.799 | 6.107 | 6.122 | 6.094 | 6.121 | +1.308 | 6.5e-07 | better |
| QoE mu 50 | -3.029 | -0.147 | -3.629 | -28.887 | -8.673 | -4.452 | -0.208 | 1.892 | 1.819 | 1.646 | 1.643 | +2.101 | 2.1e-08 | better |
| log QoE | 2.051 | 1.992 | 1.967 | -0.241 | 1.514 | 0.697 | 1.931 | 2.012 | 2.024 | 2.004 | 2.024 | +0.080 | 0.13 | tie |
| HD QoE | 8.349 | 7.792 | 7.834 | 2.187 | 6.302 | 1.638 | 7.613 | 8.576 | 8.606 | 8.492 | 8.589 | +0.962 | 7.1e-06 | better |
| P.1203 O46 MOS | 2.950 | 2.824 | 2.910 | 2.698 | 2.716 | 1.971 | 2.785 | 2.928 | 2.927 | 2.911 | 2.924 | +0.143 | 1.7e-05 | better |
| bitrate Mb/s | 6.787 | 6.048 | 6.406 | 7.037 | 5.250 | 0.988 | 5.571 | 6.931 | 6.963 | 6.938 | 6.963 | +1.359 | 0.00023 | better |
| bandwidth utilization | 0.479 | 0.447 | 0.468 | 0.777 | 0.379 | 0.269 | 0.398 | 0.384 | 0.392 | 0.388 | 0.394 | -0.014 | 0.39 | tie |
| HD share (>= 3 Mb/s) | 50.3% | 47.0% | 50.0% | 68.3% | 44.3% | 8.4% | 44.5% | 48.0% | 48.1% | 47.5% | 48.3% | +0.036 | 0.14 | tie |
| rebuffer s | 4.548 | 3.478 | 4.194 | 31.926 | 10.982 | 3.619 | 3.056 | 2.847 | 2.938 | 3.094 | 3.125 | -0.209 | 0.078 | tie |
| stall events | 0.986 | 0.836 | 1.014 | 6.575 | 1.849 | 0.932 | 0.849 | 0.603 | 0.671 | 0.753 | 0.712 | -0.247 | 0.084 | tie |
| sessions with a stall | 32.9% | 35.6% | 32.9% | 60.3% | 32.9% | 28.8% | 32.9% | 24.7% | 27.4% | 27.4% | 27.4% | -0.082 | 0.2 | tie |
| rebuffer ratio | 0.020 | 0.015 | 0.019 | 0.114 | 0.039 | 0.016 | 0.014 | 0.013 | 0.013 | 0.014 | 0.014 | -0.001 | 0.079 | tie |
| startup s | 4.758 | 1.656 | 4.758 | 1.656 | 2.535 | 1.656 | 2.313 | 1.672 | 1.676 | 1.676 | 1.677 | -0.641 | 1.7e-08 | better |
| switches | 6.137 | 11.425 | 10.082 | 24.671 | 2.658 | 3.726 | 6.671 | 8.658 | 8.740 | 8.918 | 8.562 | +1.986 | 0.0014 | worse |
| smoothness penalty | 0.320 | 0.956 | 0.901 | 1.657 | 0.130 | 0.058 | 0.301 | 0.427 | 0.436 | 0.425 | 0.420 | +0.126 | 0.017 | worse |
| QoE part: utility (Mb/s) | 6.787 | 6.048 | 6.406 | 7.037 | 5.250 | 0.988 | 5.571 | 6.931 | 6.963 | 6.938 | 6.963 | +1.359 | 0.00023 | better |
| QoE part: stall penalty | 3.039 | 1.676 | 2.923 | 10.966 | 4.414 | 1.722 | 1.753 | 1.476 | 1.507 | 1.557 | 1.568 | -0.278 | 6.2e-05 | better |
| QoE part: smoothness penalty | 0.320 | 0.956 | 0.901 | 1.657 | 0.130 | 0.058 | 0.301 | 0.427 | 0.436 | 0.425 | 0.420 | +0.126 | 0.017 | worse |
| P.1203 O35 audiovisual quality | 3.269 | 3.060 | 3.216 | 2.915 | 3.089 | 2.107 | 3.013 | 3.192 | 3.200 | 3.184 | 3.199 | +0.179 | 0.014 | better |
| P.1203 O23 stalling quality | 4.206 | 4.275 | 4.203 | 3.212 | 4.061 | 4.260 | 4.274 | 4.357 | 4.337 | 4.320 | 4.325 | +0.083 | 0.0014 | better |
| stalls per minute | 0.302 | 0.256 | 0.310 | 2.011 | 0.566 | 0.285 | 0.260 | 0.184 | 0.205 | 0.230 | 0.218 | -0.075 | 0.1 | tie |
| longest stall s | 5.860 | 3.028 | 5.615 | 9.404 | 4.720 | 2.745 | 3.003 | 2.801 | 2.839 | 2.816 | 2.889 | -0.202 | 5.2e-05 | better |
| p10 segment bitrate Mb/s | 3.629 | 2.216 | 3.263 | 3.660 | 4.415 | 0.315 | 2.362 | 4.625 | 4.760 | 4.721 | 4.664 | +2.263 | 0.00014 | better |
| lowest-rung share | 6.5% | 9.5% | 5.7% | 24.3% | 11.1% | 31.9% | 13.3% | 17.3% | 16.2% | 16.3% | 16.4% | +0.040 | 0.012 | worse |
| mean switch size (rungs) | 1.053 | 1.486 | 1.235 | 2.707 | 1.727 | 0.795 | 1.363 | 1.710 | 1.761 | 1.720 | 1.700 | +0.347 | 0.0055 | worse |
| oscillations | 1.507 | 5.123 | 4.644 | 19.945 | 0.123 | 0.288 | 1.014 | 2.959 | 3.027 | 3.027 | 2.726 | +1.945 | 6.9e-07 | worse |
| data downloaded MB | 166.442 | 148.317 | 157.111 | 172.579 | 128.749 | 24.234 | 136.627 | 169.967 | 170.752 | 170.151 | 170.760 | +33.340 | 0.00022 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.528 | 11.729 | 11.660 | 9.075 | 12.015 | 12.708 | 11.957 | 12.028 | 11.963 | 12.005 | 11.971 | +0.071 | 0.42 | tie |
| decision time ms | 0.019 | 0.024 | 0.027 | 0.019 | 0.022 | 0.024 | 2.210 | 20.257 | 20.253 | 20.249 | 20.242 | +18.047 | 3.5e-12 | worse |

## Stall budget, one client's validation stream: onpbig3

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0125 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 5.028 |
| all scenarios, one client | after_stall | 81 | 0.2593 | 0.030 | 0.3210 | 0 | 0.3510 | yes |  |
| all scenarios, one client | low_buffer | 30 | 0.1333 | 0.030 | 0.8667 | 0 | 0.8967 | yes |  |
| all scenarios, one client | volatile | 872 | 0.0080 | 0.030 | 0.0298 | 0 | 0.0598 | yes |  |
| all scenarios, one client | low_level | 339 | 0.0029 | 0.030 | 0.0767 | 0 | 0.1067 | yes |  |
| all scenarios, one client | calm | 2036 | 0.0044 | 0.030 | 0.0128 | 0 | 0.0428 | yes |  |

## Stall budget, one client's validation stream: onpbig1

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0137 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 5.020 |
| all scenarios, one client | after_stall | 89 | 0.2584 | 0.030 | 0.2921 | 0 | 0.3221 | yes |  |
| all scenarios, one client | low_buffer | 39 | 0.1538 | 0.030 | 0.6667 | 0 | 0.6967 | yes |  |
| all scenarios, one client | volatile | 863 | 0.0093 | 0.030 | 0.0301 | 0 | 0.0601 | yes |  |
| all scenarios, one client | low_level | 326 | 0.0061 | 0.030 | 0.0798 | 0 | 0.1098 | yes |  |
| all scenarios, one client | calm | 2041 | 0.0034 | 0.030 | 0.0127 | 0 | 0.0427 | yes |  |

## Stall budget, one client's validation stream: onpbig2

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0155 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.955 |
| all scenarios, one client | after_stall | 95 | 0.2842 | 0.030 | 0.2737 | 0 | 0.3037 | yes |  |
| all scenarios, one client | low_buffer | 27 | 0.1481 | 0.030 | 0.9630 | 0 | 0.9930 | yes |  |
| all scenarios, one client | volatile | 863 | 0.0104 | 0.030 | 0.0301 | 0 | 0.0601 | yes |  |
| all scenarios, one client | low_level | 323 | 0.0093 | 0.030 | 0.0805 | 0 | 0.1105 | yes |  |
| all scenarios, one client | calm | 2050 | 0.0044 | 0.030 | 0.0127 | 0 | 0.0427 | yes |  |

## Stall budget, one client's validation stream: onpbig4

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| all scenarios, one client | global | 3358 | 0.0149 | 0.030 | 0.0155 | 0 | 0.0455 | yes | 4.985 |
| all scenarios, one client | after_stall | 93 | 0.2688 | 0.030 | 0.2796 | 0 | 0.3096 | yes |  |
| all scenarios, one client | low_buffer | 30 | 0.1667 | 0.030 | 0.8667 | 0 | 0.8967 | yes |  |
| all scenarios, one client | volatile | 859 | 0.0093 | 0.030 | 0.0303 | 0 | 0.0603 | yes |  |
| all scenarios, one client | low_level | 330 | 0.0030 | 0.030 | 0.0788 | 0 | 0.1088 | yes |  |
| all scenarios, one client | calm | 2046 | 0.0054 | 0.030 | 0.0127 | 0 | 0.0427 | yes |  |

## Each variant alone against the 7 competitors (paired t-test, BH over its own tests)

| variant | pooled QoE | CVaR10 | scenarios above the best competitor | better than all 7: pooled | better than all 7: easy | better than all 7: medium | better than all 7: hard |
|---|---|---|---|---|---|---|---|
| onpbig3 | 5.028 | -7.462 | 8/10 | YES | no | YES | YES |
| onpbig1 | 5.020 | -7.556 | 8/10 | YES | no | YES | YES |
| onpbig2 | 4.956 | -7.889 | 8/10 | YES | no | YES | YES |
| onpbig4 | 4.975 | -7.938 | 8/10 | YES | no | YES | YES |

## Allocation and certification

```
{
 "onpbig3": {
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
    3.6488990115781523,
    4.866511425979944,
    4.998385565880978,
    5.028057721236956,
    5.028057721236956,
    5.028057721236956,
    5.028057721236956
   ],
   "risk": [
    0.010422870756402622,
    0.011316259678379986,
    0.012507444907683143,
    0.012507444907683143,
    0.012507444907683143,
    0.012507444907683143,
    0.012507444907683143
   ],
   "bound": [
    0.02379553466509988,
    0.024676850763807285,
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
 "onpbig1": {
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
    3.619872174493967,
    4.889993559904616,
    5.031713288340342,
    5.020218956682411,
    5.020218956682411,
    5.020218956682411,
    5.020218956682411
   ],
   "risk": [
    0.01012507444907683,
    0.012507444907683145,
    0.013400833829660511,
    0.0136986301369863,
    0.0136986301369863,
    0.0136986301369863,
    0.0136986301369863
   ],
   "bound": [
    0.023501762632197415,
    0.02585193889541716,
    0.02673325499412456,
    0.02702702702702703,
    0.02702702702702703,
    0.02702702702702703,
    0.02702702702702703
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
 "onpbig2": {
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
    3.544659693756457,
    4.841428281135345,
    4.943518710490066,
    4.955539957344973,
    4.955539957344973,
    4.955539957344973,
    4.955539957344973
   ],
   "risk": [
    0.012209648600357356,
    0.013996426444312092,
    0.015485407980941035,
    0.015485407980941035,
    0.015485407980941035,
    0.015485407980941035,
    0.015485407980941035
   ],
   "bound": [
    0.02555816686251469,
    0.027320799059929495,
    0.02878965922444183,
    0.02878965922444183,
    0.02878965922444183,
    0.02878965922444183,
    0.02878965922444183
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
 "onpbig4": {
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
    3.543375656670418,
    4.880926218784327,
    4.976810093343976,
    4.974953604209301,
    4.974953604209301,
    4.974953604209301,
    4.974953604209301
   ],
   "risk": [
    0.010422870756402622,
    0.013103037522334724,
    0.014889815366289458,
    0.014889815366289458,
    0.014889815366289458,
    0.014889815366289458,
    0.014889815366289458
   ],
   "bound": [
    0.02379553466509988,
    0.026439482961222092,
    0.0282021151586369,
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
