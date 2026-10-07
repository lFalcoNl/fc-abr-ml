# v4 development run v4_d6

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
| lo_ff1 | 12.048 | 4.808 | 1.190 | 3.734 |
| s1_ff15 | 11.991 | 4.739 | 1.182 | 3.688 |
| lo_ff15 | 11.991 | 4.737 | 1.182 | 3.688 |
| lo_ff1_s0 | 12.038 | **4.859** | **1.270** | **3.794** |
| lo_ff1_s3 | 12.048 | 4.823 | 1.203 | 3.747 |
| lo_ff1_calm2 | **12.084** | 4.821 | 1.227 | 3.757 |
| lo_ff1_ev48 | 12.023 | 4.768 | 1.168 | 3.701 |
| lo_ff1_low3 | 12.048 | 4.806 | 1.208 | 3.740 |
| ff1 | 12.048 | 4.809 | 1.190 | 3.735 |
| lo3_ff1 | 12.048 | 4.808 | 1.190 | 3.734 |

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
| lo_ff1 | 14.325 | 14.190 | 11.681 | 12.099 | 0.705 | -1.408 | 6.257 | -1.990 | -5.907 | 0.508 | 11.201 | 12.727 | 7.421 | -0.865 | 14.761 | 9.488 | 7.168 | 9.084 | 4.173 | 2.848 | 2.007 | -0.279 | 3.369 | -5.022 |
| s1_ff15 | 14.284 | 14.190 | 11.431 | 11.835 | 0.705 | -1.408 | 6.082 | -1.991 | -5.907 | 0.508 | 11.402 | 12.654 | 6.815 | -0.865 | 14.639 | 9.440 | 6.970 | 8.988 | 4.133 | 2.840 | 2.007 | -0.150 | 3.325 | -4.866 |
| lo_ff15 | 14.284 | 14.190 | 11.431 | 11.835 | 0.705 | -1.408 | 6.082 | -1.990 | -5.907 | 0.508 | 11.402 | 12.654 | 6.815 | -0.865 | 14.639 | 9.440 | 6.970 | 8.988 | 4.129 | 2.840 | 2.007 | -0.150 | 3.326 | -4.866 |
| lo_ff1_s0 | 14.325 | 14.190 | 11.590 | 12.102 | 0.705 | -1.387 | 6.214 | -1.992 | -5.909 | 0.508 | 11.393 | 12.720 | 7.411 | -0.867 | 14.761 | 9.467 | 7.131 | 9.051 | 4.297 | 2.846 | 2.007 | 0.294 | 3.498 | -4.946 |
| lo_ff1_s3 | 14.325 | 14.190 | 11.675 | 12.209 | 0.705 | -1.406 | 6.292 | -1.989 | -5.907 | 0.508 | 11.239 | 12.727 | 7.421 | -0.865 | 14.761 | 9.488 | 7.207 | 9.121 | 4.172 | 2.870 | 2.007 | -0.289 | 3.412 | -5.076 |
| lo_ff1_calm2 | 14.325 | 14.190 | 11.763 | 12.103 | 0.341 | -1.402 | 6.354 | -1.967 | -5.907 | 0.538 | 11.201 | 12.773 | 7.472 | -0.881 | 14.761 | 9.561 | 7.145 | 9.158 | 4.198 | 2.898 | 2.052 | -0.231 | 3.482 | -5.227 |
| lo_ff1_ev48 | 14.257 | 14.190 | 11.547 | 11.782 | 0.682 | -1.376 | 5.995 | -2.011 | -5.894 | 0.489 | 11.504 | 12.652 | 7.166 | -0.852 | 14.761 | 9.459 | 7.000 | 8.950 | 4.197 | 2.791 | 1.988 | 0.348 | 3.313 | -5.043 |
| lo_ff1_low3 | 14.325 | 14.190 | 11.681 | 12.133 | 0.704 | -1.220 | 6.257 | -1.961 | -5.756 | 0.508 | 11.201 | 12.727 | 7.421 | -0.904 | 14.761 | 9.488 | 7.168 | 9.084 | 4.183 | 2.845 | 1.999 | -0.280 | 3.367 | -5.014 |
| ff1 | 14.325 | 14.190 | 11.681 | 12.099 | 0.705 | -1.408 | 6.257 | -1.991 | -5.907 | 0.508 | 11.201 | 12.727 | 7.421 | -0.865 | 14.761 | 9.488 | 7.168 | 9.084 | 4.177 | 2.848 | 2.007 | -0.279 | 3.368 | -5.022 |
| lo3_ff1 | 14.325 | 14.190 | 11.681 | 12.099 | 0.705 | -1.408 | 6.257 | -1.990 | -5.907 | 0.508 | 11.201 | 12.727 | 7.421 | -0.865 | 14.761 | 9.488 | 7.168 | 9.084 | 4.173 | 2.848 | 2.007 | -0.279 | 3.369 | -5.022 |

lo_ff1: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
s1_ff15: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
lo_ff15: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
lo_ff1_s0: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
lo_ff1_s3: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
lo_ff1_calm2: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
lo_ff1_ev48: above the best competitor in 21/24 scenarios (not in: norway_3g:car, belgium_4g:train, ireland_4g:train_B)
lo_ff1_low3: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
ff1: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)
lo3_ff1: above the best competitor in 20/24 scenarios (not in: norway_3g:car, belgium_4g:bicycle, belgium_4g:train, ireland_4g:train_B)

## lo_ff1 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.697 | [+1.553, +1.848] | 759/879 | 3e-88 | 1e-119 | BETTER |
| pooled | bola | +0.873 | [+0.711, +1.015] | 633/879 | 1.5e-27 | 9.6e-65 | BETTER |
| pooled | dashjs_dynamic | +2.177 | [+2.008, +2.344] | 820/879 | 1.3e-105 | 3.2e-132 | BETTER |
| pooled | bba0 | +9.229 | [+8.331, +10.160] | 731/879 | 9.5e-72 | 4.4e-104 | BETTER |
| pooled | hlsjs | +3.915 | [+3.389, +4.472] | 733/879 | 1.4e-40 | 1.5e-99 | BETTER |
| pooled | festive | +4.723 | [+4.340, +5.096] | 764/879 | 4.5e-100 | 8.5e-115 | BETTER |
| pooled | robustmpc | +0.850 | [+0.692, +0.986] | 742/879 | 2.6e-27 | 4.7e-93 | BETTER |
| easy | dashjs_throughput | +1.123 | [+0.839, +1.407] | 32/37 | 4.5e-09 | 7.6e-09 | BETTER |
| easy | bola | +2.028 | [+1.629, +2.448] | 37/37 | 1.9e-11 | 1.2e-07 | BETTER |
| easy | dashjs_dynamic | +2.509 | [+2.042, +2.976] | 36/37 | 2e-12 | 5.6e-11 | BETTER |
| easy | bba0 | +0.545 | [+0.213, +0.887] | 29/37 | 0.0035 | 0.0031 | BETTER |
| easy | hlsjs | +2.233 | [+1.401, +3.139] | 27/37 | 2.1e-05 | 3e-05 | BETTER |
| easy | festive | +11.810 | [+10.752, +12.808] | 37/37 | 3.1e-22 | 1.2e-07 | BETTER |
| easy | robustmpc | +1.529 | [+1.220, +1.838] | 36/37 | 1.9e-11 | 1.2e-10 | BETTER |
| medium | dashjs_throughput | +1.718 | [+1.546, +1.908] | 437/507 | 3.5e-57 | 5e-70 | BETTER |
| medium | bola | +1.000 | [+0.767, +1.189] | 377/507 | 9.3e-19 | 7.1e-44 | BETTER |
| medium | dashjs_dynamic | +2.317 | [+2.074, +2.539] | 476/507 | 5.2e-63 | 1e-78 | BETTER |
| medium | bba0 | +9.591 | [+8.398, +10.846] | 418/507 | 1.7e-43 | 9.1e-61 | BETTER |
| medium | hlsjs | +3.986 | [+3.330, +4.671] | 416/507 | 1.5e-27 | 2e-56 | BETTER |
| medium | festive | +5.377 | [+4.857, +5.882] | 449/507 | 8.6e-70 | 5e-70 | BETTER |
| medium | robustmpc | +0.878 | [+0.657, +1.054] | 428/507 | 1.3e-16 | 4.1e-54 | BETTER |
| hard | dashjs_throughput | +1.729 | [+1.465, +2.002] | 290/335 | 4.2e-30 | 9.6e-47 | BETTER |
| hard | bola | +0.553 | [+0.324, +0.767] | 219/335 | 1.8e-06 | 1.3e-15 | BETTER |
| hard | dashjs_dynamic | +1.928 | [+1.670, +2.183] | 308/335 | 3.1e-37 | 9e-50 | BETTER |
| hard | bba0 | +9.641 | [+8.191, +11.140] | 284/335 | 4.2e-30 | 1.3e-43 | BETTER |
| hard | hlsjs | +3.994 | [+3.066, +5.084] | 290/335 | 5.8e-14 | 1.4e-41 | BETTER |
| hard | festive | +2.949 | [+2.422, +3.475] | 278/335 | 2.3e-23 | 1.3e-39 | BETTER |
| hard | robustmpc | +0.733 | [+0.480, +0.948] | 278/335 | 6.2e-09 | 5.8e-35 | BETTER |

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
| lo_ff1 | 3.734 | 2.424 | -1.586 | -11.042 |
| s1_ff15 | 3.688 | 2.444 | -1.540 | -11.013 |
| lo_ff15 | 3.688 | 2.444 | -1.540 | -11.013 |
| lo_ff1_s0 | 3.794 | 2.447 | -1.586 | -10.349 |
| lo_ff1_s3 | 3.747 | 2.424 | -1.544 | -10.976 |
| lo_ff1_calm2 | 3.757 | 2.527 | -1.619 | -11.170 |
| lo_ff1_ev48 | 3.701 | 2.447 | -1.480 | -10.905 |
| lo_ff1_low3 | 3.740 | 2.424 | -1.534 | -10.918 |
| ff1 | 3.735 | 2.424 | -1.586 | -11.043 |
| lo3_ff1 | 3.734 | 2.424 | -1.586 | -11.042 |

lo_ff1 CVaR10 minus each competitor's: dashjs_throughput +3.962, bola -0.084, dashjs_dynamic +3.264, bba0 +37.025, hlsjs +13.347, festive +1.202, robustmpc -0.663

## Every benchmark metric, pooled (mean per session; last columns: lo_ff1 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | lo_ff1 | s1_ff15 | lo_ff15 | lo_ff1_s0 | lo_ff1_s3 | lo_ff1_calm2 | lo_ff1_ev48 | lo_ff1_low3 | ff1 | lo3_ff1 | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 2.036 | 2.860 | 1.557 | -5.496 | -0.182 | -0.989 | 2.884 | 3.734 | 3.688 | 3.688 | 3.794 | 3.747 | 3.757 | 3.701 | 3.740 | 3.735 | 3.734 | +0.850 | 3.9e-93 | better |
| QoE mu 4.3 | 4.882 | 4.143 | 4.134 | 2.291 | 3.574 | 0.319 | 4.289 | 5.103 | 5.033 | 5.033 | 5.099 | 5.122 | 5.151 | 5.038 | 5.095 | 5.103 | 5.103 | +0.814 | 9.7e-105 | better |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -0.245 | -0.219 | -0.222 | -0.001 | -0.248 | -0.294 | -0.184 | -0.197 | -0.242 | -0.245 | +0.954 | 2e-67 | better |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 2.057 | 2.055 | 2.056 | 2.058 | 2.062 | 2.067 | 2.033 | 2.026 | 2.057 | 2.057 | +0.108 | 1.4e-49 | better |
| HD QoE | 8.385 | 7.942 | 7.885 | 3.306 | 6.410 | 1.436 | 7.763 | 8.563 | 8.543 | 8.543 | 8.547 | 8.597 | 8.625 | 8.502 | 8.555 | 8.563 | 8.563 | +0.800 | 4.2e-92 | better |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.900 | 2.907 | 2.907 | 2.892 | 2.901 | 2.906 | 2.897 | 2.901 | 2.900 | 2.900 | +0.126 | 4.9e-66 | better |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.167 | 6.109 | 6.109 | 6.146 | 6.181 | 6.210 | 6.107 | 6.146 | 6.167 | 6.167 | +1.000 | 4.5e-121 | better |
| bandwidth utilization | 0.580 | 0.521 | 0.558 | 0.860 | 0.460 | 0.242 | 0.477 | 0.561 | 0.558 | 0.558 | 0.558 | 0.563 | 0.567 | 0.552 | 0.538 | 0.561 | 0.561 | +0.084 | 4.7e-108 | better |
| HD share (>= 3 Mb/s) | 58.9% | 53.7% | 57.8% | 72.4% | 49.9% | 8.1% | 50.2% | 55.5% | 55.4% | 55.4% | 55.2% | 55.7% | 55.8% | 55.2% | 55.5% | 55.5% | 55.5% | +0.053 | 1.5e-49 | better |
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 4.065 | 3.961 | 3.965 | 3.799 | 4.087 | 4.169 | 3.930 | 4.004 | 4.061 | 4.065 | +0.528 | 0.017 | worse |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.615 | 0.581 | 0.584 | 0.604 | 0.645 | 0.646 | 0.577 | 0.592 | 0.613 | 0.615 | +0.016 | 0.46 | tie |
| sessions with a stall | 41.2% | 28.0% | 32.0% | 65.6% | 38.5% | 22.5% | 28.8% | 29.7% | 27.0% | 27.1% | 29.7% | 29.7% | 31.5% | 28.0% | 28.9% | 29.6% | 29.7% | +0.009 | 0.55 | tie |
| rebuffer ratio | 0.025 | 0.013 | 0.020 | 0.107 | 0.047 | 0.014 | 0.013 | 0.015 | 0.014 | 0.014 | 0.014 | 0.015 | 0.015 | 0.014 | 0.014 | 0.015 | 0.015 | +0.002 | 0.017 | worse |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | -0.678 | 6.9e-108 | better |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 10.148 | 10.414 | 10.400 | 10.311 | 9.977 | 9.818 | 10.587 | 8.968 | 10.162 | 10.148 | +2.974 | 4.4e-70 | worse |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.561 | 0.582 | 0.582 | 0.567 | 0.554 | 0.546 | 0.577 | 0.554 | 0.561 | 0.561 | +0.199 | 2.1e-89 | worse |
| QoE part: utility (Mb/s) | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.167 | 6.109 | 6.109 | 6.146 | 6.181 | 6.210 | 6.107 | 6.146 | 6.167 | 6.167 | +1.000 | 4.5e-121 | better |
| QoE part: stall penalty | 3.891 | 1.755 | 3.525 | 10.649 | 5.135 | 1.788 | 1.921 | 1.872 | 1.839 | 1.840 | 1.786 | 1.880 | 1.906 | 1.828 | 1.853 | 1.871 | 1.872 | -0.049 | 1.7e-31 | better |
| QoE part: smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.561 | 0.582 | 0.582 | 0.567 | 0.554 | 0.546 | 0.577 | 0.554 | 0.561 | 0.561 | +0.199 | 2.1e-89 | worse |
| P.1203 O35 audiovisual quality | 3.303 | 3.067 | 3.214 | 3.089 | 3.187 | 2.092 | 3.003 | 3.159 | 3.157 | 3.157 | 3.146 | 3.164 | 3.172 | 3.149 | 3.159 | 3.159 | 3.159 | +0.157 | 9.8e-68 | better |
| P.1203 O23 stalling quality | 4.108 | 4.341 | 4.210 | 3.306 | 3.942 | 4.335 | 4.351 | 4.346 | 4.362 | 4.361 | 4.350 | 4.338 | 4.333 | 4.359 | 4.353 | 4.347 | 4.346 | -0.005 | 1.5e-13 | worse |
| stalls per minute | 0.396 | 0.204 | 0.306 | 1.752 | 0.738 | 0.226 | 0.183 | 0.188 | 0.178 | 0.178 | 0.185 | 0.197 | 0.198 | 0.176 | 0.181 | 0.188 | 0.188 | +0.005 | 0.37 | tie |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 3.578 | 3.498 | 3.499 | 3.462 | 3.478 | 3.646 | 3.528 | 3.565 | 3.577 | 3.578 | -0.153 | 3.4e-35 | better |
| p10 segment bitrate Mb/s | 3.391 | 2.179 | 3.032 | 2.867 | 4.586 | 0.280 | 2.303 | 3.057 | 2.992 | 2.992 | 3.022 | 3.063 | 3.094 | 2.961 | 3.053 | 3.057 | 3.057 | +0.754 | 1.1e-18 | better |
| lowest-rung share | 5.5% | 9.4% | 5.2% | 21.0% | 10.1% | 40.7% | 11.8% | 13.1% | 13.1% | 13.1% | 13.2% | 13.1% | 13.0% | 13.9% | 17.8% | 13.1% | 13.1% | +0.012 | 5.5e-19 | worse |
| mean switch size (rungs) | 0.998 | 1.505 | 1.229 | 2.685 | 2.023 | 0.762 | 1.392 | 1.693 | 1.639 | 1.640 | 1.696 | 1.700 | 1.710 | 1.660 | 1.701 | 1.692 | 1.693 | +0.301 | 2.7e-64 | worse |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.577 | 3.692 | 3.676 | 3.705 | 3.472 | 3.329 | 3.857 | 2.893 | 3.593 | 3.577 | +2.415 | 1.1e-91 | worse |
| data downloaded MB | 154.528 | 134.743 | 145.532 | 165.817 | 124.876 | 20.824 | 126.726 | 151.253 | 149.822 | 149.831 | 150.729 | 151.578 | 152.297 | 149.763 | 150.727 | 151.244 | 151.253 | +24.527 | 5.1e-121 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.218 | 11.600 | 11.456 | 9.004 | 11.678 | 12.910 | 11.769 | 11.439 | 11.478 | 11.477 | 11.461 | 11.418 | 11.378 | 11.514 | 11.564 | 11.441 | 11.439 | -0.330 | 8.8e-63 | worse |
| decision time ms | 0.033 | 0.032 | 0.034 | 0.024 | 0.031 | 0.032 | 2.447 | 32.591 | 32.105 | 32.314 | 32.227 | 32.627 | 32.518 | 32.441 | 32.286 | 32.134 | 32.148 | +30.143 | 5.6e-144 | worse |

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
| s1_ff15 | 4.655 / 0.247 / 3.15 | 0.856 / 0.198 / 1.34 | 5.041 / 0.233 / 4.84 | 3.967 / 0.293 / 4.49 |
| lo_ff15 | 4.655 / 0.247 / 3.15 | 0.856 / 0.198 / 1.34 | 5.041 / 0.233 / 4.84 | 3.966 / 0.295 / 4.49 |
| lo_ff1 | 4.788 / 0.274 / 3.16 | 0.884 / 0.198 / 1.37 | 5.146 / 0.244 / 4.87 | 3.996 / 0.329 / 4.63 |
| lo_ff1_s0 | 4.777 / 0.274 / 3.12 | 0.887 / 0.198 / 1.33 | 5.136 / 0.244 / 4.86 | 4.088 / 0.329 / 4.25 |
| lo_ff1_s3 | 4.800 / 0.274 / 3.16 | 0.885 / 0.198 / 1.37 | 5.200 / 0.244 / 4.73 | 4.006 / 0.329 / 4.69 |
| lo_ff1_calm2 | 4.771 / 0.301 / 3.34 | 0.876 / 0.214 / 1.41 | 5.170 / 0.244 / 4.89 | 4.032 / 0.349 / 4.75 |
| lo_ff1_ev48 | 4.672 / 0.247 / 3.12 | 0.887 / 0.175 / 1.21 | 4.974 / 0.211 / 4.97 | 3.988 / 0.317 / 4.45 |
| lo_ff1_low3 | 4.809 / 0.274 / 3.04 | 0.850 / 0.175 / 1.29 | 5.214 / 0.233 / 4.63 | 4.000 / 0.324 / 4.61 |
| ff1 | 4.787 / 0.274 / 3.16 | 0.883 / 0.198 / 1.37 | 5.146 / 0.244 / 4.87 | 3.998 / 0.327 / 4.63 |
| lo3_ff1 | 4.788 / 0.274 / 3.16 | 0.884 / 0.198 / 1.37 | 5.146 / 0.244 / 4.87 | 3.996 / 0.329 / 4.63 |

## Weak-spot check on all (n=879)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| s1_ff15 | 3.688 | 11.991 | 4.739 | 1.182 | 21/24 | 8 | 17 | 5 |
| lo_ff15 | 3.688 | 11.991 | 4.737 | 1.182 | 21/24 | 8 | 17 | 5 |
| lo_ff1 | 3.734 | 12.048 | 4.808 | 1.190 | 20/24 | 8 | 18 | 6 |
| lo_ff1_s0 | 3.794 | 12.038 | 4.859 | 1.270 | 21/24 | 7 | 18 | 7 |
| lo_ff1_s3 | 3.747 | 12.048 | 4.823 | 1.203 | 20/24 | 8 | 19 | 5 |
| lo_ff1_calm2 | 3.757 | 12.084 | 4.821 | 1.227 | 20/24 | 7 | 21 | 3 |
| lo_ff1_ev48 | 3.701 | 12.023 | 4.768 | 1.168 | 21/24 | 8 | 19 | 3 |
| lo_ff1_low3 | 3.740 | 12.048 | 4.806 | 1.208 | 20/24 | 9 | 17 | 6 |
| ff1 | 3.735 | 12.048 | 4.809 | 1.190 | 20/24 | 8 | 18 | 6 |
| lo3_ff1 | 3.734 | 12.048 | 4.808 | 1.190 | 20/24 | 8 | 18 | 6 |

### Secondary metrics on all, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | s1_ff15 | lo_ff15 | lo_ff1 | lo_ff1_s0 | lo_ff1_s3 | lo_ff1_calm2 | lo_ff1_ev48 | lo_ff1_low3 | ff1 | lo3_ff1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 6.343 | 3.703 | 5.220 | 30.943 | 13.031 | 3.807 | 3.536 | 3.961 | 3.965 | 4.065 | 3.799 | 4.087 | 4.169 | 3.930 | 4.004 | 4.061 | 4.065 |
| stall events | 1.294 | 0.666 | 1.000 | 5.730 | 2.413 | 0.739 | 0.600 | 0.581 | 0.584 | 0.615 | 0.604 | 0.645 | 0.646 | 0.577 | 0.592 | 0.613 | 0.615 |
| sessions with a stall | 0.412 | 0.280 | 0.320 | 0.656 | 0.385 | 0.225 | 0.288 | 0.270 | 0.271 | 0.297 | 0.297 | 0.297 | 0.315 | 0.280 | 0.289 | 0.296 | 0.297 |
| longest stall s | 7.318 | 3.105 | 6.898 | 9.477 | 5.986 | 2.936 | 3.730 | 3.498 | 3.499 | 3.578 | 3.462 | 3.478 | 3.646 | 3.528 | 3.565 | 3.577 | 3.578 |
| startup s | 5.575 | 1.670 | 5.575 | 1.670 | 2.697 | 1.670 | 2.348 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 | 1.670 |
| switches | 6.866 | 11.449 | 10.289 | 23.110 | 2.250 | 3.425 | 7.174 | 10.414 | 10.400 | 10.148 | 10.311 | 9.977 | 9.818 | 10.587 | 8.968 | 10.162 | 10.148 |
| smoothness penalty | 0.373 | 0.879 | 0.853 | 1.608 | 0.138 | 0.050 | 0.362 | 0.582 | 0.582 | 0.561 | 0.567 | 0.554 | 0.546 | 0.577 | 0.554 | 0.561 | 0.561 |
| oscillations | 1.561 | 4.869 | 4.681 | 17.217 | 0.111 | 0.200 | 1.162 | 3.692 | 3.676 | 3.577 | 3.705 | 3.472 | 3.329 | 3.857 | 2.893 | 3.593 | 3.577 |
| bitrate Mb/s | 6.301 | 5.494 | 5.934 | 6.761 | 5.092 | 0.849 | 5.167 | 6.109 | 6.109 | 6.167 | 6.146 | 6.181 | 6.210 | 6.107 | 6.146 | 6.167 | 6.167 |
| P.1203 O46 MOS | 2.911 | 2.835 | 2.896 | 2.724 | 2.677 | 1.956 | 2.774 | 2.907 | 2.907 | 2.900 | 2.892 | 2.901 | 2.906 | 2.897 | 2.901 | 2.900 | 2.900 |
| QoE mu 50 | -6.233 | -0.868 | -5.933 | -28.124 | -11.094 | -4.789 | -1.199 | -0.219 | -0.222 | -0.245 | -0.001 | -0.248 | -0.294 | -0.184 | -0.197 | -0.242 | -0.245 |
| log QoE | 1.980 | 2.000 | 1.922 | 0.028 | 1.476 | 0.575 | 1.949 | 2.055 | 2.056 | 2.057 | 2.058 | 2.062 | 2.067 | 2.033 | 2.026 | 2.057 | 2.057 |
| QoE, switch weight 2 | 1.663 | 1.981 | 0.704 | -7.103 | -0.320 | -1.039 | 2.521 | 3.106 | 3.106 | 3.172 | 3.227 | 3.193 | 3.211 | 3.125 | 3.186 | 3.173 | 3.172 |
| QoE, switch weight 4 | 0.916 | 0.223 | -1.002 | -10.319 | -0.596 | -1.138 | 1.797 | 1.943 | 1.942 | 2.050 | 2.094 | 2.086 | 2.118 | 1.971 | 2.079 | 2.051 | 2.050 |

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

### all / lo_ff15: failed checks

* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.815 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.046 (p 0.002)
* secondary, significantly worse: longest stall s vs bola: +0.393 (p 0.0014)
* secondary, significantly worse: longest stall s vs festive: +0.562 (p 0.005)
* secondary, significantly worse: switches vs dashjs_throughput: +3.535 (p 9.3e-109)
* secondary, significantly worse: switches vs hlsjs: +8.150 (p 3.8e-135)
* secondary, significantly worse: switches vs festive: +6.975 (p 1.8e-139)
* secondary, significantly worse: switches vs robustmpc: +3.226 (p 3.4e-80)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.209 (p 4.6e-107)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.444 (p 5e-135)
* secondary, significantly worse: smoothness penalty vs festive: +0.532 (p 7.9e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.220 (p 1.7e-102)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.115 (p 2.2e-78)
* secondary, significantly worse: oscillations vs hlsjs: +3.564 (p 4.6e-126)
* secondary, significantly worse: oscillations vs festive: +3.476 (p 6.8e-126)
* secondary, significantly worse: oscillations vs robustmpc: +2.514 (p 1.7e-96)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.192 (p 2.2e-25)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.652 (p 1.1e-52)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.262 (p 0.7)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.158 (p 0.76)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.429 (p 0.27)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.111 (p 0.21)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.004 (p 0.31)

### all / lo_ff1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* scenario belgium_4g:train: 7.421 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.279 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.528 (p 0.018)
* secondary, significantly worse: sessions with a stall vs festive: +0.072 (p 3.9e-06)
* secondary, significantly worse: longest stall s vs bola: +0.472 (p 2.6e-05)
* secondary, significantly worse: longest stall s vs festive: +0.641 (p 0.00036)
* secondary, significantly worse: switches vs dashjs_throughput: +3.282 (p 1.9e-99)
* secondary, significantly worse: switches vs hlsjs: +7.898 (p 5.6e-133)
* secondary, significantly worse: switches vs festive: +6.722 (p 5.9e-139)
* secondary, significantly worse: switches vs robustmpc: +2.974 (p 4.1e-70)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.188 (p 5e-99)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.423 (p 2.1e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.512 (p 7.8e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.199 (p 2.2e-89)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.016 (p 4.3e-72)
* secondary, significantly worse: oscillations vs hlsjs: +3.465 (p 2.3e-122)
* secondary, significantly worse: oscillations vs festive: +3.377 (p 2.7e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.415 (p 1e-91)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.134 (p 4.7e-17)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.594 (p 2.5e-43)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.361 (p 0.12)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.258 (p 0.56)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.016 (p 0.47)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.2)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.009 (p 0.56)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.011 (p 0.071)

### all / lo_ff1_s0: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 7.411 vs best competitor 7.680
* scenario ireland_4g:train_B: 0.294 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.072 (p 4e-06)
* secondary, significantly worse: longest stall s vs bola: +0.357 (p 0.00015)
* secondary, significantly worse: longest stall s vs festive: +0.526 (p 0.00097)
* secondary, significantly worse: switches vs dashjs_throughput: +3.445 (p 3.5e-102)
* secondary, significantly worse: switches vs hlsjs: +8.060 (p 5.6e-133)
* secondary, significantly worse: switches vs festive: +6.885 (p 8.7e-139)
* secondary, significantly worse: switches vs robustmpc: +3.137 (p 4e-73)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.193 (p 1.5e-100)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.429 (p 1.6e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.517 (p 7.8e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.205 (p 7.7e-91)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.144 (p 7.5e-75)
* secondary, significantly worse: oscillations vs hlsjs: +3.594 (p 2.4e-122)
* secondary, significantly worse: oscillations vs festive: +3.505 (p 2.1e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.544 (p 1.8e-93)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.155 (p 2.4e-20)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.615 (p 5.6e-45)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.018 (p 0.013)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.095 (p 0.32)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.262 (p 0.081)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.005 (p 0.86)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.2)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.009 (p 0.56)
* secondary, worse mean (n.s.): switches vs dashjs_dynamic: +0.022 (p 0.32)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.004 (p 0.82)

### all / lo_ff1_s3: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.239 vs best competitor 11.309
* scenario belgium_4g:train: 7.421 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.289 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.384 (p 0.04)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.551 (p 0.011)
* secondary, significantly worse: sessions with a stall vs festive: +0.072 (p 3.9e-06)
* secondary, significantly worse: longest stall s vs bola: +0.372 (p 5.3e-05)
* secondary, significantly worse: longest stall s vs festive: +0.541 (p 0.0013)
* secondary, significantly worse: switches vs dashjs_throughput: +3.111 (p 1.6e-94)
* secondary, significantly worse: switches vs hlsjs: +7.727 (p 5.9e-133)
* secondary, significantly worse: switches vs festive: +6.552 (p 7.2e-139)
* secondary, significantly worse: switches vs robustmpc: +2.803 (p 5.9e-66)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.180 (p 2e-95)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.416 (p 2.1e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.504 (p 7.8e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.192 (p 2.2e-87)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.911 (p 2.5e-67)
* secondary, significantly worse: oscillations vs hlsjs: +3.361 (p 4.7e-122)
* secondary, significantly worse: oscillations vs festive: +3.272 (p 5.4e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.311 (p 3.4e-89)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.120 (p 2.5e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.581 (p 3e-42)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.280 (p 0.5)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.046 (p 0.061)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.2)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.009 (p 0.56)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.010 (p 0.086)

### all / lo_ff1_calm2: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.008
* scenario norway_3g:car: 0.538 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* scenario belgium_4g:train: 7.472 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.231 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.465 (p 0.013)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.633 (p 0.00046)
* secondary, significantly worse: stall events vs robustmpc: +0.047 (p 0.043)
* secondary, significantly worse: sessions with a stall vs bola: +0.035 (p 0.0088)
* secondary, significantly worse: sessions with a stall vs festive: +0.090 (p 1.3e-08)
* secondary, significantly worse: longest stall s vs bola: +0.541 (p 3.6e-07)
* secondary, significantly worse: longest stall s vs festive: +0.709 (p 8.8e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +2.952 (p 4.4e-89)
* secondary, significantly worse: switches vs hlsjs: +7.568 (p 5.7e-132)
* secondary, significantly worse: switches vs festive: +6.392 (p 5.2e-138)
* secondary, significantly worse: switches vs robustmpc: +2.644 (p 5.9e-60)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.173 (p 3.7e-89)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.408 (p 4.1e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.497 (p 1.9e-141)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.184 (p 6e-82)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.768 (p 2.1e-62)
* secondary, significantly worse: oscillations vs hlsjs: +3.217 (p 3.2e-119)
* secondary, significantly worse: oscillations vs festive: +3.129 (p 3.9e-120)
* secondary, significantly worse: oscillations vs robustmpc: +2.167 (p 8e-82)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.091 (p 1.2e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.551 (p 1.9e-39)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.362 (p 0.18)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.027 (p 0.066)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.005 (p 0.38)

### all / lo_ff1_ev48: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.123
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 7.166 vs best competitor 7.680
* scenario ireland_4g:train_B: 0.348 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.055 (p 0.00029)
* secondary, significantly worse: longest stall s vs bola: +0.423 (p 0.003)
* secondary, significantly worse: longest stall s vs festive: +0.592 (p 0.003)
* secondary, significantly worse: switches vs dashjs_throughput: +3.721 (p 1.6e-107)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.298 (p 0.024)
* secondary, significantly worse: switches vs hlsjs: +8.337 (p 5.8e-134)
* secondary, significantly worse: switches vs festive: +7.162 (p 7.1e-140)
* secondary, significantly worse: switches vs robustmpc: +3.413 (p 1.2e-83)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.204 (p 6.9e-102)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.439 (p 5.8e-134)
* secondary, significantly worse: smoothness penalty vs festive: +0.527 (p 3.5e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.215 (p 1e-98)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.296 (p 3.7e-80)
* secondary, significantly worse: oscillations vs hlsjs: +3.745 (p 1.4e-124)
* secondary, significantly worse: oscillations vs festive: +3.656 (p 6.2e-125)
* secondary, significantly worse: oscillations vs robustmpc: +2.695 (p 1.2e-98)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.194 (p 1.8e-26)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.655 (p 5.4e-50)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.013 (p 0.035)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.226 (p 0.79)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.123 (p 1)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.393 (p 0.48)

### all / lo_ff1_low3: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* scenario norway_3g:tram per-session vs bola: won 31/107, median -0.078
* scenario norway_3g:tram per-session vs festive: won 43/107, median -0.033
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* scenario belgium_4g:train: 7.421 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.280 vs best competitor 0.596
* secondary, significantly worse: sessions with a stall vs festive: +0.064 (p 5.4e-05)
* secondary, significantly worse: longest stall s vs bola: +0.460 (p 0.00011)
* secondary, significantly worse: longest stall s vs festive: +0.629 (p 0.00068)
* secondary, significantly worse: switches vs dashjs_throughput: +2.102 (p 5.2e-54)
* secondary, significantly worse: switches vs hlsjs: +6.718 (p 9.9e-128)
* secondary, significantly worse: switches vs festive: +5.543 (p 3.5e-123)
* secondary, significantly worse: switches vs robustmpc: +1.794 (p 1.2e-30)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.180 (p 9.8e-87)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.415 (p 3.4e-130)
* secondary, significantly worse: smoothness penalty vs festive: +0.504 (p 1.2e-138)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.191 (p 2.3e-77)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.332 (p 8.8e-45)
* secondary, significantly worse: oscillations vs hlsjs: +2.782 (p 2.7e-112)
* secondary, significantly worse: oscillations vs festive: +2.693 (p 3.1e-109)
* secondary, significantly worse: oscillations vs robustmpc: +1.732 (p 1.3e-63)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.155 (p 1.4e-24)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.615 (p 4.3e-45)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.300 (p 0.45)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.197 (p 0.97)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.468 (p 0.16)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.009 (p 0.53)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.001 (p 0.97)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.1)

### all / ff1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* scenario belgium_4g:train: 7.421 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.279 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.525 (p 0.021)
* secondary, significantly worse: sessions with a stall vs festive: +0.071 (p 5.2e-06)
* secondary, significantly worse: longest stall s vs bola: +0.472 (p 2.8e-05)
* secondary, significantly worse: longest stall s vs festive: +0.641 (p 0.00037)
* secondary, significantly worse: switches vs dashjs_throughput: +3.296 (p 9.7e-100)
* secondary, significantly worse: switches vs hlsjs: +7.911 (p 5.6e-133)
* secondary, significantly worse: switches vs festive: +6.736 (p 3.9e-139)
* secondary, significantly worse: switches vs robustmpc: +2.987 (p 2.1e-70)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.188 (p 5.1e-99)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.423 (p 2.1e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.512 (p 7.8e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.199 (p 2.1e-89)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.032 (p 1.8e-72)
* secondary, significantly worse: oscillations vs hlsjs: +3.481 (p 2.3e-122)
* secondary, significantly worse: oscillations vs festive: +3.392 (p 2.7e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.431 (p 3.3e-92)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.134 (p 3.1e-17)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.594 (p 2.4e-43)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.358 (p 0.14)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.254 (p 0.6)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.014 (p 0.53)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.016 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.008 (p 0.61)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.011 (p 0.073)

### all / lo3_ff1: failed checks

* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* scenario belgium_4g:train: 7.421 vs best competitor 7.680
* scenario ireland_4g:train_B: -0.279 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs robustmpc: +0.528 (p 0.018)
* secondary, significantly worse: sessions with a stall vs festive: +0.072 (p 3.9e-06)
* secondary, significantly worse: longest stall s vs bola: +0.472 (p 2.6e-05)
* secondary, significantly worse: longest stall s vs festive: +0.641 (p 0.00036)
* secondary, significantly worse: switches vs dashjs_throughput: +3.282 (p 1.9e-99)
* secondary, significantly worse: switches vs hlsjs: +7.898 (p 5.6e-133)
* secondary, significantly worse: switches vs festive: +6.722 (p 5.9e-139)
* secondary, significantly worse: switches vs robustmpc: +2.974 (p 4.1e-70)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.188 (p 5e-99)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.423 (p 2.1e-132)
* secondary, significantly worse: smoothness penalty vs festive: +0.512 (p 7.8e-142)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.199 (p 2.2e-89)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.016 (p 4.3e-72)
* secondary, significantly worse: oscillations vs hlsjs: +3.465 (p 2.3e-122)
* secondary, significantly worse: oscillations vs festive: +3.377 (p 2.7e-122)
* secondary, significantly worse: oscillations vs robustmpc: +2.415 (p 1e-91)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.134 (p 4.7e-17)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.594 (p 2.5e-43)
* secondary, worse mean (n.s.): rebuffer s vs bola: +0.361 (p 0.12)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.258 (p 0.56)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.016 (p 0.47)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.017 (p 0.2)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.009 (p 0.56)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.011 (p 0.071)

## Weak-spot check on irish4g (n=590)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| s1_ff15 | 3.967 | 11.040 | 5.366 | 1.330 | 9/10 | 4 | 19 | 5 |
| lo_ff15 | 3.966 | 11.040 | 5.363 | 1.331 | 9/10 | 4 | 19 | 5 |
| lo_ff1 | 3.996 | 11.110 | 5.425 | 1.315 | 9/10 | 2 | 25 | 3 |
| lo_ff1_s0 | 4.088 | 11.096 | 5.506 | 1.432 | 9/10 | 2 | 25 | 1 |
| lo_ff1_s3 | 4.006 | 11.110 | 5.434 | 1.327 | 9/10 | 2 | 25 | 3 |
| lo_ff1_calm2 | 4.032 | 11.161 | 5.459 | 1.349 | 9/10 | 1 | 26 | 3 |
| lo_ff1_ev48 | 3.988 | 11.091 | 5.405 | 1.324 | 9/10 | 4 | 23 | 2 |
| lo_ff1_low3 | 4.000 | 11.110 | 5.432 | 1.314 | 9/10 | 2 | 25 | 1 |
| ff1 | 3.998 | 11.110 | 5.428 | 1.314 | 9/10 | 2 | 25 | 3 |
| lo3_ff1 | 3.996 | 11.110 | 5.425 | 1.315 | 9/10 | 2 | 25 | 3 |

### Secondary metrics on irish4g, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | s1_ff15 | lo_ff15 | lo_ff1 | lo_ff1_s0 | lo_ff1_s3 | lo_ff1_calm2 | lo_ff1_ev48 | lo_ff1_low3 | ff1 | lo3_ff1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 7.316 | 3.892 | 5.804 | 19.972 | 15.096 | 3.990 | 3.813 | 4.487 | 4.493 | 4.631 | 4.246 | 4.686 | 4.749 | 4.452 | 4.608 | 4.625 | 4.631 |
| stall events | 1.424 | 0.624 | 1.036 | 3.622 | 2.698 | 0.673 | 0.566 | 0.592 | 0.595 | 0.639 | 0.624 | 0.678 | 0.678 | 0.602 | 0.624 | 0.636 | 0.639 |
| sessions with a stall | 0.451 | 0.269 | 0.325 | 0.634 | 0.392 | 0.195 | 0.283 | 0.293 | 0.295 | 0.329 | 0.329 | 0.329 | 0.349 | 0.317 | 0.324 | 0.327 | 0.329 |
| longest stall s | 7.756 | 2.930 | 7.190 | 7.859 | 6.251 | 2.774 | 3.680 | 3.592 | 3.592 | 3.703 | 3.541 | 3.606 | 3.779 | 3.621 | 3.699 | 3.703 | 3.703 |
| startup s | 5.848 | 1.519 | 5.848 | 1.519 | 2.639 | 1.519 | 2.195 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 | 1.519 |
| switches | 7.515 | 12.632 | 11.351 | 20.076 | 2.278 | 3.405 | 7.663 | 11.003 | 10.993 | 10.764 | 10.973 | 10.549 | 10.359 | 11.025 | 10.405 | 10.775 | 10.764 |
| smoothness penalty | 0.446 | 0.996 | 0.968 | 1.601 | 0.152 | 0.055 | 0.431 | 0.686 | 0.686 | 0.669 | 0.677 | 0.659 | 0.651 | 0.679 | 0.667 | 0.669 | 0.669 |
| oscillations | 1.703 | 5.505 | 5.317 | 13.202 | 0.119 | 0.190 | 1.186 | 3.780 | 3.768 | 3.669 | 3.831 | 3.541 | 3.375 | 3.803 | 3.437 | 3.681 | 3.669 |
| bitrate Mb/s | 6.828 | 5.894 | 6.408 | 7.349 | 5.443 | 0.910 | 5.552 | 6.614 | 6.615 | 6.674 | 6.648 | 6.692 | 6.729 | 6.617 | 6.668 | 6.673 | 6.674 |
| P.1203 O46 MOS | 3.051 | 2.976 | 3.040 | 2.920 | 2.768 | 1.989 | 2.892 | 3.042 | 3.042 | 3.031 | 3.022 | 3.032 | 3.037 | 3.026 | 3.032 | 3.031 | 3.031 |
| QoE mu 50 | -7.051 | -0.623 | -6.450 | -16.181 | -12.807 | -4.765 | -1.009 | -0.200 | -0.205 | -0.271 | 0.088 | -0.299 | -0.317 | -0.155 | -0.252 | -0.266 | -0.271 |
| log QoE | 2.184 | 2.213 | 2.125 | 1.065 | 1.599 | 0.602 | 2.162 | 2.281 | 2.281 | 2.280 | 2.284 | 2.285 | 2.292 | 2.263 | 2.271 | 2.280 | 2.280 |
| QoE, switch weight 2 | 1.638 | 2.136 | 0.667 | -2.870 | -0.653 | -0.998 | 2.729 | 3.282 | 3.280 | 3.327 | 3.411 | 3.347 | 3.381 | 3.309 | 3.333 | 3.329 | 3.327 |
| QoE, switch weight 4 | 0.747 | 0.145 | -1.268 | -6.072 | -0.957 | -1.108 | 1.867 | 1.911 | 1.909 | 1.989 | 2.058 | 2.028 | 2.078 | 1.951 | 1.999 | 1.990 | 1.989 |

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

### irish4g / lo_ff15: failed checks

* mean easy vs bba0: tie (+0.411, p 0.061)
* per-session easy vs bba0: won 19/26, median +0.301, p 0.066
* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario ireland_4g:train_B: -0.150 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.600 (p 0.0045)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.680 (p 0.0043)
* secondary, significantly worse: sessions with a stall vs festive: +0.100 (p 4.7e-08)
* secondary, significantly worse: longest stall s vs bola: +0.663 (p 1.8e-05)
* secondary, significantly worse: longest stall s vs festive: +0.818 (p 7.8e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.478 (p 3.1e-73)
* secondary, significantly worse: switches vs hlsjs: +8.715 (p 3.7e-92)
* secondary, significantly worse: switches vs festive: +7.588 (p 1.3e-94)
* secondary, significantly worse: switches vs robustmpc: +3.331 (p 4.3e-56)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.240 (p 2.6e-74)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.533 (p 1.5e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.631 (p 5.6e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.255 (p 1.8e-74)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.064 (p 1.6e-51)
* secondary, significantly worse: oscillations vs hlsjs: +3.649 (p 1.8e-86)
* secondary, significantly worse: oscillations vs festive: +3.578 (p 2.3e-86)
* secondary, significantly worse: oscillations vs robustmpc: +2.581 (p 1.3e-67)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.213 (p 3.5e-18)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.734 (p 2e-35)
* secondary, worse mean (n.s.): rebuffer s vs festive: +0.503 (p 0.066)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.029 (p 0.35)
* secondary, worse mean (n.s.): sessions with a stall vs bola: +0.025 (p 0.087)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.012 (p 0.5)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.009 (p 0.065)

### irish4g / lo_ff1: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario ireland_4g:train_B: -0.279 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.739 (p 6.3e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.641 (p 0.0036)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.818 (p 2.6e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.073 (p 0.013)
* secondary, significantly worse: sessions with a stall vs bola: +0.059 (p 0.00033)
* secondary, significantly worse: sessions with a stall vs festive: +0.134 (p 9.8e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.046 (p 0.01)
* secondary, significantly worse: longest stall s vs bola: +0.774 (p 1.5e-07)
* secondary, significantly worse: longest stall s vs festive: +0.930 (p 2.2e-06)
* secondary, significantly worse: longest stall s vs robustmpc: +0.023 (p 1.2e-19)
* secondary, significantly worse: switches vs dashjs_throughput: +3.249 (p 1.1e-67)
* secondary, significantly worse: switches vs hlsjs: +8.486 (p 2.4e-91)
* secondary, significantly worse: switches vs festive: +7.359 (p 9.8e-95)
* secondary, significantly worse: switches vs robustmpc: +3.102 (p 1e-49)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.224 (p 3.5e-70)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.517 (p 6.3e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.614 (p 5.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.239 (p 2.4e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.966 (p 2.4e-47)
* secondary, significantly worse: oscillations vs hlsjs: +3.551 (p 2.2e-84)
* secondary, significantly worse: oscillations vs festive: +3.480 (p 2.2e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.483 (p 8.6e-65)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.154 (p 4.4e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.675 (p 2.3e-29)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.020 (p 0.0052)
* secondary, worse mean (n.s.): stall events vs bola: +0.015 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.87)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.009 (p 0.092)

### irish4g / lo_ff1_s0: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario ireland_4g:train_B: 0.294 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.354 (p 0.00046)
* secondary, significantly worse: rebuffer s vs festive: +0.257 (p 0.013)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.434 (p 0.00029)
* secondary, significantly worse: stall events vs robustmpc: +0.058 (p 0.049)
* secondary, significantly worse: sessions with a stall vs bola: +0.059 (p 0.00033)
* secondary, significantly worse: sessions with a stall vs festive: +0.134 (p 1e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.046 (p 0.01)
* secondary, significantly worse: longest stall s vs bola: +0.611 (p 1.1e-06)
* secondary, significantly worse: longest stall s vs festive: +0.767 (p 7.1e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.458 (p 1.6e-70)
* secondary, significantly worse: switches vs hlsjs: +8.695 (p 2.4e-91)
* secondary, significantly worse: switches vs festive: +7.568 (p 9.8e-95)
* secondary, significantly worse: switches vs robustmpc: +3.310 (p 1.5e-52)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.231 (p 2.1e-71)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.525 (p 6e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.622 (p 5.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.246 (p 2.3e-69)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.127 (p 7.6e-50)
* secondary, significantly worse: oscillations vs hlsjs: +3.712 (p 1.5e-84)
* secondary, significantly worse: oscillations vs festive: +3.641 (p 1.2e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.644 (p 2.3e-66)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.180 (p 1.5e-14)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.701 (p 1.3e-30)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.029 (p 0.00058)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.018 (p 0.038)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.87)

### irish4g / lo_ff1_s3: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario ireland_4g:train_B: -0.289 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.794 (p 6.5e-06)
* secondary, significantly worse: rebuffer s vs festive: +0.697 (p 0.0022)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.874 (p 5.8e-06)
* secondary, significantly worse: stall events vs bola: +0.054 (p 0.013)
* secondary, significantly worse: stall events vs robustmpc: +0.112 (p 0.00029)
* secondary, significantly worse: sessions with a stall vs bola: +0.059 (p 0.00032)
* secondary, significantly worse: sessions with a stall vs festive: +0.134 (p 9.9e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.046 (p 0.0099)
* secondary, significantly worse: longest stall s vs bola: +0.677 (p 4.4e-07)
* secondary, significantly worse: longest stall s vs festive: +0.832 (p 5.8e-06)
* secondary, significantly worse: switches vs dashjs_throughput: +3.034 (p 2.8e-63)
* secondary, significantly worse: switches vs hlsjs: +8.271 (p 2.8e-91)
* secondary, significantly worse: switches vs festive: +7.144 (p 1e-94)
* secondary, significantly worse: switches vs robustmpc: +2.886 (p 2.8e-46)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.214 (p 1.5e-67)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.507 (p 7.5e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.605 (p 5.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.229 (p 3.9e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.837 (p 2.3e-43)
* secondary, significantly worse: oscillations vs hlsjs: +3.422 (p 2.9e-84)
* secondary, significantly worse: oscillations vs festive: +3.351 (p 2.9e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.354 (p 8.3e-63)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.135 (p 1.3e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.657 (p 1.8e-28)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.019 (p 0.0063)
* secondary, worse mean (n.s.): stall events vs festive: +0.005 (p 0.06)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.87)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.008 (p 0.099)

### irish4g / lo_ff1_calm2: failed checks

* scenario ireland_4g:train_B: -0.231 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.856 (p 2.7e-06)
* secondary, significantly worse: rebuffer s vs festive: +0.759 (p 0.00039)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.936 (p 7.1e-07)
* secondary, significantly worse: stall events vs bola: +0.054 (p 0.021)
* secondary, significantly worse: stall events vs festive: +0.005 (p 0.029)
* secondary, significantly worse: stall events vs robustmpc: +0.112 (p 0.00017)
* secondary, significantly worse: sessions with a stall vs bola: +0.080 (p 4.3e-06)
* secondary, significantly worse: sessions with a stall vs festive: +0.154 (p 3.7e-14)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.066 (p 0.00024)
* secondary, significantly worse: longest stall s vs bola: +0.849 (p 4.6e-09)
* secondary, significantly worse: longest stall s vs festive: +1.005 (p 4.8e-08)
* secondary, significantly worse: longest stall s vs robustmpc: +0.098 (p 7.7e-17)
* secondary, significantly worse: switches vs dashjs_throughput: +2.844 (p 8.6e-59)
* secondary, significantly worse: switches vs hlsjs: +8.081 (p 1.3e-90)
* secondary, significantly worse: switches vs festive: +6.954 (p 5.1e-94)
* secondary, significantly worse: switches vs robustmpc: +2.697 (p 4.8e-41)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.206 (p 1.2e-62)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.499 (p 1.2e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.596 (p 8.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.220 (p 1.2e-62)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.671 (p 1e-39)
* secondary, significantly worse: oscillations vs hlsjs: +3.256 (p 1.4e-81)
* secondary, significantly worse: oscillations vs festive: +3.185 (p 9.7e-83)
* secondary, significantly worse: oscillations vs robustmpc: +2.188 (p 3.2e-56)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.098 (p 6.4e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.620 (p 4.2e-26)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.024 (p 0.18)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_throughput: -0.014 (p 0.058)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.003 (p 0.48)

### irish4g / lo_ff1_ev48: failed checks

* mean easy vs bba0: tie (+0.462, p 0.051)
* per-session easy vs bba0: won 18/26, median +0.311, p 0.071
* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.118
* scenario ireland_4g:train_B: 0.348 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.560 (p 0.0031)
* secondary, significantly worse: rebuffer s vs festive: +0.463 (p 0.016)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.640 (p 0.0033)
* secondary, significantly worse: sessions with a stall vs bola: +0.047 (p 0.004)
* secondary, significantly worse: sessions with a stall vs festive: +0.122 (p 1.4e-10)
* secondary, significantly worse: longest stall s vs bola: +0.691 (p 2.5e-05)
* secondary, significantly worse: longest stall s vs festive: +0.847 (p 1.9e-05)
* secondary, significantly worse: switches vs dashjs_throughput: +3.510 (p 1.5e-71)
* secondary, significantly worse: switches vs hlsjs: +8.747 (p 9.6e-92)
* secondary, significantly worse: switches vs festive: +7.620 (p 8.7e-95)
* secondary, significantly worse: switches vs robustmpc: +3.363 (p 4.6e-55)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.234 (p 9.6e-72)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.527 (p 3.5e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.624 (p 5.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.248 (p 6.1e-72)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.100 (p 4.1e-51)
* secondary, significantly worse: oscillations vs hlsjs: +3.685 (p 4e-85)
* secondary, significantly worse: oscillations vs festive: +3.614 (p 1.2e-85)
* secondary, significantly worse: oscillations vs robustmpc: +2.617 (p 1.7e-66)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.210 (p 1.7e-17)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.731 (p 3.6e-33)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.025 (p 0.0017)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_dynamic: -0.014 (p 0.026)
* secondary, worse mean (n.s.): stall events vs robustmpc: +0.036 (p 0.23)
* secondary, worse mean (n.s.): sessions with a stall vs robustmpc: +0.034 (p 0.052)

### irish4g / lo_ff1_low3: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 7/17, median -0.031
* scenario ireland_4g:train_B: -0.280 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.716 (p 0.00013)
* secondary, significantly worse: rebuffer s vs festive: +0.619 (p 0.0062)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.796 (p 8.9e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.058 (p 0.048)
* secondary, significantly worse: sessions with a stall vs bola: +0.054 (p 0.0012)
* secondary, significantly worse: sessions with a stall vs festive: +0.129 (p 9.3e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.041 (p 0.023)
* secondary, significantly worse: longest stall s vs bola: +0.770 (p 2.3e-07)
* secondary, significantly worse: longest stall s vs festive: +0.925 (p 2.7e-06)
* secondary, significantly worse: longest stall s vs robustmpc: +0.019 (p 4.3e-20)
* secondary, significantly worse: switches vs dashjs_throughput: +2.890 (p 3.2e-60)
* secondary, significantly worse: switches vs hlsjs: +8.127 (p 4.2e-91)
* secondary, significantly worse: switches vs festive: +7.000 (p 9.7e-94)
* secondary, significantly worse: switches vs robustmpc: +2.742 (p 1.8e-44)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.221 (p 1e-68)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.515 (p 1.3e-91)
* secondary, significantly worse: smoothness penalty vs festive: +0.612 (p 1.7e-95)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.236 (p 2.5e-67)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.734 (p 2.2e-42)
* secondary, significantly worse: oscillations vs hlsjs: +3.319 (p 1.4e-83)
* secondary, significantly worse: oscillations vs festive: +3.247 (p 1.1e-82)
* secondary, significantly worse: oscillations vs robustmpc: +2.251 (p 9.8e-61)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.160 (p 2e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.681 (p 1.1e-29)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.019 (p 0.0063)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.008 (p 0.11)

### irish4g / ff1: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario ireland_4g:train_B: -0.279 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.733 (p 8.1e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.636 (p 0.0042)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.813 (p 3.6e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.069 (p 0.018)
* secondary, significantly worse: sessions with a stall vs bola: +0.058 (p 0.00045)
* secondary, significantly worse: sessions with a stall vs festive: +0.132 (p 1.5e-11)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.044 (p 0.013)
* secondary, significantly worse: longest stall s vs bola: +0.774 (p 1.7e-07)
* secondary, significantly worse: longest stall s vs festive: +0.929 (p 2.4e-06)
* secondary, significantly worse: longest stall s vs robustmpc: +0.023 (p 1.2e-19)
* secondary, significantly worse: switches vs dashjs_throughput: +3.259 (p 7.5e-68)
* secondary, significantly worse: switches vs hlsjs: +8.497 (p 2.4e-91)
* secondary, significantly worse: switches vs festive: +7.369 (p 9.5e-95)
* secondary, significantly worse: switches vs robustmpc: +3.112 (p 7.8e-50)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.224 (p 3.9e-70)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.517 (p 6.3e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.614 (p 5.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.239 (p 2.4e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.978 (p 1.3e-47)
* secondary, significantly worse: oscillations vs hlsjs: +3.563 (p 2.2e-84)
* secondary, significantly worse: oscillations vs festive: +3.492 (p 2.2e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.495 (p 5.9e-65)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.154 (p 3.4e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.675 (p 2.2e-29)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.020 (p 0.0055)
* secondary, worse mean (n.s.): stall events vs bola: +0.012 (p 0.27)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.002 (p 0.95)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.009 (p 0.096)

### irish4g / lo3_ff1: failed checks

* scenario ireland_4g:bus_A per-session vs bola: won 8/17, median -0.000
* scenario ireland_4g:train_B: -0.279 vs best competitor 0.596
* secondary, significantly worse: rebuffer s vs bola: +0.739 (p 6.3e-05)
* secondary, significantly worse: rebuffer s vs festive: +0.641 (p 0.0036)
* secondary, significantly worse: rebuffer s vs robustmpc: +0.818 (p 2.6e-05)
* secondary, significantly worse: stall events vs robustmpc: +0.073 (p 0.013)
* secondary, significantly worse: sessions with a stall vs bola: +0.059 (p 0.00033)
* secondary, significantly worse: sessions with a stall vs festive: +0.134 (p 9.8e-12)
* secondary, significantly worse: sessions with a stall vs robustmpc: +0.046 (p 0.01)
* secondary, significantly worse: longest stall s vs bola: +0.774 (p 1.5e-07)
* secondary, significantly worse: longest stall s vs festive: +0.930 (p 2.2e-06)
* secondary, significantly worse: longest stall s vs robustmpc: +0.023 (p 1.2e-19)
* secondary, significantly worse: switches vs dashjs_throughput: +3.249 (p 1.1e-67)
* secondary, significantly worse: switches vs hlsjs: +8.486 (p 2.4e-91)
* secondary, significantly worse: switches vs festive: +7.359 (p 9.8e-95)
* secondary, significantly worse: switches vs robustmpc: +3.102 (p 1e-49)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.224 (p 3.5e-70)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.517 (p 6.3e-92)
* secondary, significantly worse: smoothness penalty vs festive: +0.614 (p 5.5e-96)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.239 (p 2.4e-68)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.966 (p 2.4e-47)
* secondary, significantly worse: oscillations vs hlsjs: +3.551 (p 2.2e-84)
* secondary, significantly worse: oscillations vs festive: +3.480 (p 2.2e-84)
* secondary, significantly worse: oscillations vs robustmpc: +2.483 (p 8.6e-65)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.154 (p 4.4e-12)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.675 (p 2.3e-29)
* secondary, significantly worse: P.1203 O46 MOS vs dashjs_throughput: -0.020 (p 0.0052)
* secondary, worse mean (n.s.): stall events vs bola: +0.015 (p 0.22)
* secondary, worse mean (n.s.): sessions with a stall vs dashjs_dynamic: +0.003 (p 0.87)
* secondary, worse mean (n.s.): P.1203 O46 MOS vs dashjs_dynamic: -0.009 (p 0.092)

## Weak-spot check on v3pool (n=289)

| variant | pooled QoE | easy | medium | hard | scenarios won | QoE fails | secondary worse | worse mean n.s. |
|---|---|---|---|---|---|---|---|---|
| s1_ff15 | 3.119 | 14.241 | 3.638 | 0.801 | 12/14 | 7 | 15 | 3 |
| lo_ff15 | 3.119 | 14.241 | 3.638 | 0.801 | 12/14 | 7 | 15 | 3 |
| lo_ff1 | 3.197 | 14.264 | 3.724 | 0.870 | 11/14 | 7 | 15 | 2 |
| lo_ff1_s0 | 3.193 | 14.264 | 3.724 | 0.857 | 12/14 | 6 | 15 | 2 |
| lo_ff1_s3 | 3.218 | 14.264 | 3.749 | 0.885 | 11/14 | 7 | 15 | 0 |
| lo_ff1_calm2 | 3.197 | 14.264 | 3.701 | 0.916 | 11/14 | 7 | 15 | 2 |
| lo_ff1_ev48 | 3.116 | 14.226 | 3.650 | 0.770 | 12/14 | 7 | 17 | 4 |
| lo_ff1_low3 | 3.209 | 14.264 | 3.709 | 0.937 | 11/14 | 8 | 15 | 1 |
| ff1 | 3.197 | 14.264 | 3.724 | 0.870 | 11/14 | 7 | 15 | 2 |
| lo3_ff1 | 3.197 | 14.264 | 3.724 | 0.870 | 11/14 | 7 | 15 | 2 |

### Secondary metrics on v3pool, pooled means

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | s1_ff15 | lo_ff15 | lo_ff1 | lo_ff1_s0 | lo_ff1_s3 | lo_ff1_calm2 | lo_ff1_ev48 | lo_ff1_low3 | ff1 | lo3_ff1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rebuffer s | 4.355 | 3.318 | 4.026 | 53.340 | 8.815 | 3.435 | 2.972 | 2.888 | 2.888 | 2.909 | 2.885 | 2.865 | 2.985 | 2.862 | 2.769 | 2.909 | 2.909 |
| stall events | 1.028 | 0.751 | 0.927 | 10.035 | 1.830 | 0.875 | 0.668 | 0.561 | 0.561 | 0.567 | 0.564 | 0.578 | 0.581 | 0.526 | 0.526 | 0.567 | 0.567 |
| sessions with a stall | 0.332 | 0.301 | 0.308 | 0.702 | 0.370 | 0.287 | 0.298 | 0.221 | 0.221 | 0.232 | 0.232 | 0.232 | 0.246 | 0.204 | 0.218 | 0.232 | 0.232 |
| longest stall s | 6.424 | 3.464 | 6.302 | 12.780 | 5.445 | 3.268 | 3.832 | 3.307 | 3.307 | 3.321 | 3.303 | 3.215 | 3.375 | 3.339 | 3.293 | 3.321 | 3.321 |
| startup s | 5.016 | 1.977 | 5.016 | 1.977 | 2.813 | 1.977 | 2.661 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 | 1.977 |
| switches | 5.540 | 9.035 | 8.121 | 29.304 | 2.194 | 3.467 | 6.176 | 9.211 | 9.190 | 8.889 | 8.958 | 8.810 | 8.713 | 9.692 | 6.035 | 8.910 | 8.889 |
| smoothness penalty | 0.226 | 0.642 | 0.618 | 1.622 | 0.109 | 0.039 | 0.222 | 0.370 | 0.370 | 0.341 | 0.342 | 0.338 | 0.333 | 0.368 | 0.322 | 0.341 | 0.341 |
| oscillations | 1.270 | 3.571 | 3.384 | 25.415 | 0.097 | 0.221 | 1.111 | 3.512 | 3.488 | 3.388 | 3.450 | 3.332 | 3.235 | 3.965 | 1.782 | 3.412 | 3.388 |
| bitrate Mb/s | 5.226 | 4.677 | 4.967 | 5.562 | 4.375 | 0.724 | 4.383 | 5.078 | 5.078 | 5.133 | 5.122 | 5.137 | 5.150 | 5.064 | 5.081 | 5.133 | 5.133 |
| P.1203 O46 MOS | 2.623 | 2.548 | 2.603 | 2.323 | 2.491 | 1.888 | 2.532 | 2.631 | 2.631 | 2.632 | 2.627 | 2.634 | 2.637 | 2.634 | 2.635 | 2.632 | 2.632 |
| QoE mu 50 | -4.562 | -1.368 | -4.878 | -52.507 | -7.599 | -4.838 | -1.588 | -0.257 | -0.257 | -0.193 | -0.181 | -0.142 | -0.247 | -0.243 | -0.085 | -0.194 | -0.193 |
| log QoE | 1.564 | 1.565 | 1.508 | -2.089 | 1.226 | 0.521 | 1.514 | 1.595 | 1.596 | 1.603 | 1.597 | 1.607 | 1.607 | 1.562 | 1.526 | 1.602 | 1.603 |
| QoE, switch weight 2 | 1.714 | 1.665 | 0.778 | -15.746 | 0.360 | -1.121 | 2.098 | 2.748 | 2.749 | 2.857 | 2.851 | 2.880 | 2.864 | 2.747 | 2.887 | 2.856 | 2.857 |
| QoE, switch weight 4 | 1.262 | 0.382 | -0.459 | -18.990 | 0.142 | -1.199 | 1.654 | 2.007 | 2.008 | 2.176 | 2.167 | 2.204 | 2.199 | 2.011 | 2.242 | 2.175 | 2.176 |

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

### v3pool / lo_ff15: failed checks

* mean easy vs hlsjs: tie (+1.366, p 0.05)
* scenario ireland_5g:static per-session vs dashjs_throughput: won 19/41, median -0.100
* scenario ireland_5g:static per-session vs hlsjs: won 19/41, median -0.123
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 6.815 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.651 (p 8.9e-37)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.069 (p 0.00063)
* secondary, significantly worse: switches vs hlsjs: +6.997 (p 3.4e-43)
* secondary, significantly worse: switches vs festive: +5.723 (p 8.5e-45)
* secondary, significantly worse: switches vs robustmpc: +3.014 (p 1.8e-25)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.144 (p 2.1e-38)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.261 (p 7.9e-44)
* secondary, significantly worse: smoothness penalty vs festive: +0.331 (p 4.2e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.148 (p 9.2e-30)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.218 (p 1.9e-28)
* secondary, significantly worse: oscillations vs hlsjs: +3.391 (p 6.6e-41)
* secondary, significantly worse: oscillations vs festive: +3.266 (p 8e-41)
* secondary, significantly worse: oscillations vs robustmpc: +2.377 (p 2.5e-30)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.148 (p 1.5e-10)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.484 (p 2.5e-22)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.039 (p 0.32)
* secondary, worse mean (n.s.): switches vs bola: +0.156 (p 0.38)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.104 (p 0.29)

### v3pool / lo_ff1: failed checks

* mean easy vs hlsjs: tie (+1.388, p 0.051)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* scenario belgium_4g:train: 7.421 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.349 (p 3.7e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.768 (p 0.0096)
* secondary, significantly worse: switches vs hlsjs: +6.696 (p 7.1e-42)
* secondary, significantly worse: switches vs festive: +5.422 (p 3.4e-44)
* secondary, significantly worse: switches vs robustmpc: +2.713 (p 9.2e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.115 (p 2.8e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.231 (p 3e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.302 (p 4.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.118 (p 1.5e-23)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.118 (p 2.7e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.291 (p 3.9e-39)
* secondary, significantly worse: oscillations vs festive: +3.166 (p 4.6e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.277 (p 2.2e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.093 (p 7.3e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.429 (p 3.6e-19)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.053 (p 0.34)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.003 (p 0.4)

### v3pool / lo_ff1_s0: failed checks

* mean easy vs hlsjs: tie (+1.388, p 0.051)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:train: 7.411 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.419 (p 4.2e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.837 (p 0.0062)
* secondary, significantly worse: switches vs hlsjs: +6.765 (p 8.8e-42)
* secondary, significantly worse: switches vs festive: +5.491 (p 6.2e-44)
* secondary, significantly worse: switches vs robustmpc: +2.782 (p 6.7e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.116 (p 2.9e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.233 (p 3e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.303 (p 4.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.119 (p 1.6e-23)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.180 (p 1.3e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.353 (p 5.7e-39)
* secondary, significantly worse: oscillations vs festive: +3.228 (p 6.5e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.339 (p 1.6e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.104 (p 2e-09)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.440 (p 2.1e-19)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.035 (p 0.28)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.066 (p 0.31)

### v3pool / lo_ff1_s3: failed checks

* mean easy vs hlsjs: tie (+1.388, p 0.051)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.239 vs best competitor 11.309
* scenario belgium_4g:train: 7.421 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.270 (p 1.5e-32)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.689 (p 0.017)
* secondary, significantly worse: switches vs hlsjs: +6.616 (p 7.3e-42)
* secondary, significantly worse: switches vs festive: +5.343 (p 3.6e-44)
* secondary, significantly worse: switches vs robustmpc: +2.633 (p 5.9e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.112 (p 2e-33)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.229 (p 3e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.299 (p 4.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.116 (p 1e-22)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.062 (p 1.5e-25)
* secondary, significantly worse: oscillations vs hlsjs: +3.235 (p 5.7e-39)
* secondary, significantly worse: oscillations vs festive: +3.111 (p 6.8e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.221 (p 7.7e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.089 (p 7.5e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.425 (p 8e-19)

### v3pool / lo_ff1_calm2: failed checks

* mean easy vs hlsjs: tie (+1.388, p 0.051)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 53/107, median -0.008
* scenario norway_3g:car: 0.538 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* scenario belgium_4g:train: 7.472 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.173 (p 1.3e-31)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.592 (p 0.026)
* secondary, significantly worse: switches vs hlsjs: +6.519 (p 1.1e-41)
* secondary, significantly worse: switches vs festive: +5.246 (p 3.1e-44)
* secondary, significantly worse: switches vs robustmpc: +2.536 (p 3.1e-20)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.107 (p 2.2e-32)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.224 (p 2.9e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.294 (p 6.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.110 (p 2.3e-21)
* secondary, significantly worse: oscillations vs dashjs_throughput: +1.965 (p 4.2e-24)
* secondary, significantly worse: oscillations vs hlsjs: +3.138 (p 8.3e-39)
* secondary, significantly worse: oscillations vs festive: +3.014 (p 1.3e-38)
* secondary, significantly worse: oscillations vs robustmpc: +2.125 (p 6.3e-27)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.076 (p 1.2e-06)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.412 (p 1e-18)
* secondary, worse mean (n.s.): rebuffer s vs robustmpc: +0.013 (p 0.24)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.107 (p 0.72)

### v3pool / lo_ff1_ev48: failed checks

* mean easy vs hlsjs: tie (+1.351, p 0.054)
* scenario ireland_5g:static per-session vs hlsjs: won 17/41, median -0.123
* scenario norway_3g:train per-session vs bola: won 8/19, median -0.018
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.080
* scenario norway_3g:tram per-session vs bola: won 38/107, median -0.045
* scenario norway_3g:car: 0.489 vs best competitor 0.588
* scenario belgium_4g:train: 7.166 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +4.152 (p 3.4e-37)
* secondary, significantly worse: switches vs bola: +0.657 (p 0.041)
* secondary, significantly worse: switches vs dashjs_dynamic: +1.571 (p 1.1e-05)
* secondary, significantly worse: switches vs hlsjs: +7.498 (p 1.1e-42)
* secondary, significantly worse: switches vs festive: +6.225 (p 2e-45)
* secondary, significantly worse: switches vs robustmpc: +3.516 (p 7.7e-30)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.142 (p 7.3e-35)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.259 (p 3.6e-43)
* secondary, significantly worse: smoothness penalty vs festive: +0.329 (p 1.7e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.146 (p 1.7e-29)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.696 (p 2.1e-30)
* secondary, significantly worse: oscillations vs dashjs_dynamic: +0.581 (p 0.02)
* secondary, significantly worse: oscillations vs hlsjs: +3.869 (p 1.3e-40)
* secondary, significantly worse: oscillations vs festive: +3.744 (p 1.4e-40)
* secondary, significantly worse: oscillations vs robustmpc: +2.855 (p 3.1e-33)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.162 (p 1.3e-13)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.498 (p 5.5e-22)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.071 (p 0.18)
* secondary, worse mean (n.s.): oscillations vs bola: +0.394 (p 0.067)
* secondary, worse mean (n.s.): log QoE vs dashjs_throughput: -0.002 (p 0.23)
* secondary, worse mean (n.s.): log QoE vs bola: -0.003 (p 0.58)

### v3pool / lo_ff1_low3: failed checks

* mean easy vs hlsjs: tie (+1.388, p 0.051)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 3/14, median -0.084
* scenario norway_3g:tram per-session vs bola: won 31/107, median -0.078
* scenario norway_3g:tram per-session vs festive: won 43/107, median -0.033
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* scenario belgium_4g:train: 7.421 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +0.495 (p 0.012)
* secondary, significantly worse: switches vs hlsjs: +3.841 (p 1.7e-33)
* secondary, significantly worse: switches vs festive: +2.567 (p 2.8e-21)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.096 (p 6.5e-18)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.213 (p 7.3e-40)
* secondary, significantly worse: smoothness penalty vs festive: +0.283 (p 3.3e-40)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.100 (p 2.3e-08)
* secondary, significantly worse: oscillations vs dashjs_throughput: +0.512 (p 5.6e-05)
* secondary, significantly worse: oscillations vs hlsjs: +1.685 (p 7.7e-30)
* secondary, significantly worse: oscillations vs festive: +1.561 (p 2.7e-26)
* secondary, significantly worse: oscillations vs robustmpc: +0.671 (p 2.6e-06)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.145 (p 6.2e-16)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.481 (p 1.4e-20)
* secondary, significantly worse: log QoE vs dashjs_throughput: -0.038 (p 0.0032)
* secondary, significantly worse: log QoE vs bola: -0.040 (p 0.038)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.025 (p 0.24)

### v3pool / ff1: failed checks

* mean easy vs hlsjs: tie (+1.388, p 0.051)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* scenario belgium_4g:train: 7.421 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.370 (p 2.6e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.789 (p 0.0084)
* secondary, significantly worse: switches vs hlsjs: +6.716 (p 7e-42)
* secondary, significantly worse: switches vs festive: +5.443 (p 2.8e-44)
* secondary, significantly worse: switches vs robustmpc: +2.734 (p 6.2e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.115 (p 2.7e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.232 (p 3e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.302 (p 4.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.118 (p 1.4e-23)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.142 (p 2.2e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.315 (p 3.9e-39)
* secondary, significantly worse: oscillations vs festive: +3.190 (p 4.5e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.301 (p 1.1e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.093 (p 6.2e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.429 (p 3.6e-19)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.053 (p 0.34)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.028 (p 0.36)

### v3pool / lo3_ff1: failed checks

* mean easy vs hlsjs: tie (+1.388, p 0.051)
* scenario ireland_5g:static per-session vs hlsjs: won 20/41, median -0.051
* scenario norway_3g:metro per-session vs bola: won 4/14, median -0.059
* scenario norway_3g:tram per-session vs bola: won 51/107, median -0.010
* scenario norway_3g:car: 0.508 vs best competitor 0.588
* scenario belgium_4g:bicycle: 11.201 vs best competitor 11.309
* scenario belgium_4g:train: 7.421 vs best competitor 7.680
* secondary, significantly worse: switches vs dashjs_throughput: +3.349 (p 3.7e-33)
* secondary, significantly worse: switches vs dashjs_dynamic: +0.768 (p 0.0096)
* secondary, significantly worse: switches vs hlsjs: +6.696 (p 7.1e-42)
* secondary, significantly worse: switches vs festive: +5.422 (p 3.4e-44)
* secondary, significantly worse: switches vs robustmpc: +2.713 (p 9.2e-22)
* secondary, significantly worse: smoothness penalty vs dashjs_throughput: +0.115 (p 2.8e-34)
* secondary, significantly worse: smoothness penalty vs hlsjs: +0.231 (p 3e-42)
* secondary, significantly worse: smoothness penalty vs festive: +0.302 (p 4.1e-46)
* secondary, significantly worse: smoothness penalty vs robustmpc: +0.118 (p 1.5e-23)
* secondary, significantly worse: oscillations vs dashjs_throughput: +2.118 (p 2.7e-26)
* secondary, significantly worse: oscillations vs hlsjs: +3.291 (p 3.9e-39)
* secondary, significantly worse: oscillations vs festive: +3.166 (p 4.6e-39)
* secondary, significantly worse: oscillations vs robustmpc: +2.277 (p 2.2e-28)
* secondary, significantly worse: bitrate Mb/s vs dashjs_throughput: -0.093 (p 7.3e-08)
* secondary, significantly worse: bitrate Mb/s vs bba0: -0.429 (p 3.6e-19)
* secondary, worse mean (n.s.): longest stall s vs festive: +0.053 (p 0.34)
* secondary, worse mean (n.s.): oscillations vs dashjs_dynamic: +0.003 (p 0.4)
