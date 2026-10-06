# v2 TEST, primary: external scenarios never used by v1 or v2 (scored once)

Sessions: 126 (medium 126), 4 scenarios. Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean session QoE (bold = best)

| controller | medium | pooled |
|---|---|---|
| dashjs_throughput | -0.276 | -0.276 |
| bola | 0.529 | 0.529 |
| dashjs_dynamic | -0.508 | -0.508 |
| bba0 | -26.620 | -26.620 |
| hlsjs | -1.217 | -1.217 |
| festive | -1.055 | -1.055 |
| robustmpc | 0.414 | 0.414 |
| rcabr_v2 | 0.893 | 0.893 |
| v2_seed0 | 0.882 | 0.882 |
| v2_seed1 | 0.911 | 0.911 |
| v2_seed2 | 0.913 | 0.913 |
| v2_seed4 | 0.890 | 0.890 |
| v1_locked | 0.890 | 0.890 |
| v2_v1_forecaster | 0.890 | 0.890 |
| v2_no_recal | 0.893 | 0.893 |
| v2_recal_always | 0.848 | 0.848 |
| v2_cells_off | 0.893 | 0.893 |
| x2_v2 | 0.610 | 0.610 |
| x2_v2_no_recal | 0.246 | 0.246 |
| x15_v2 | **0.938** | **0.938** |
| x15_v2_no_recal | 0.917 | 0.917 |

## Mean QoE per scenario

| controller | belgium_4g:bicycle (medium, n=4) | belgium_4g:foot (medium, n=9) | belgium_4g:train (medium, n=6) | norway_3g:tram (medium, n=107) |
|---|---|---|---|---|
| dashjs_throughput | 10.464 | 11.909 | 7.293 | -2.127 |
| bola | 10.224 | 11.171 | 5.642 | -1.015 |
| dashjs_dynamic | 9.649 | 10.883 | 4.493 | -2.127 |
| bba0 | 11.309 | 12.498 | 7.680 | -33.252 |
| hlsjs | 8.370 | 9.971 | 5.555 | -2.896 |
| festive | 0.319 | 0.220 | 0.097 | -1.278 |
| robustmpc | 10.140 | 11.391 | 5.906 | -1.181 |
| rcabr_v2 | 11.664 | 12.770 | 8.985 | -0.962 |
| v2_seed0 | 11.630 | 12.671 | 8.843 | -0.957 |
| v2_seed1 | 11.538 | 13.103 | 8.826 | -0.956 |
| v2_seed2 | 11.611 | 12.928 | 9.025 | -0.953 |
| v2_seed4 | 11.676 | 12.732 | 8.834 | -0.954 |
| v1_locked | 11.608 | 12.985 | 8.455 | -0.952 |
| v2_v1_forecaster | 11.608 | 12.985 | 8.455 | -0.952 |
| v2_no_recal | 11.664 | 12.770 | 8.985 | -0.962 |
| v2_recal_always | 11.329 | 12.949 | 8.073 | -0.967 |
| v2_cells_off | 11.664 | 12.770 | 8.985 | -0.962 |
| x2_v2 | 11.408 | 12.961 | 9.887 | -1.352 |
| x2_v2_no_recal | 11.359 | 11.788 | 9.885 | -1.681 |
| x15_v2 | 11.236 | 13.042 | 9.349 | -0.937 |
| x15_v2_no_recal | 11.679 | 12.377 | 9.606 | -0.936 |

rcabr_v2: above the best competitor in 4/4 scenarios
v2_seed0: above the best competitor in 4/4 scenarios
v2_seed1: above the best competitor in 4/4 scenarios
v2_seed2: above the best competitor in 4/4 scenarios
v2_seed4: above the best competitor in 4/4 scenarios
v1_locked: above the best competitor in 4/4 scenarios
v2_v1_forecaster: above the best competitor in 4/4 scenarios
v2_no_recal: above the best competitor in 4/4 scenarios
v2_recal_always: above the best competitor in 4/4 scenarios
v2_cells_off: above the best competitor in 4/4 scenarios
x2_v2: above the best competitor in 3/4 scenarios (not in: norway_3g:tram)
x2_v2_no_recal: above the best competitor in 2/4 scenarios (not in: belgium_4g:foot, norway_3g:tram)
x15_v2: above the best competitor in 3/4 scenarios (not in: belgium_4g:bicycle)
x15_v2_no_recal: above the best competitor in 3/4 scenarios (not in: belgium_4g:foot)

## rcabr_v2 minus each competitor (paired; t-test with BH over 14 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.169 | [+0.977, +1.380] | 110/126 | 1.8e-20 | 3.1e-19 | BETTER |
| pooled | bola | +0.364 | [+0.183, +0.562] | 45/126 | 0.00029 | 0.68 | BETTER |
| pooled | dashjs_dynamic | +1.401 | [+1.165, +1.649] | 110/126 | 3e-20 | 3.1e-19 | BETTER |
| pooled | bba0 | +27.513 | [+24.996, +29.999] | 123/126 | 7.5e-43 | 3.6e-21 | BETTER |
| pooled | hlsjs | +2.110 | [+1.471, +2.855] | 103/126 | 3.4e-08 | 1e-15 | BETTER |
| pooled | festive | +1.948 | [+1.237, +2.730] | 53/126 | 1.8e-06 | 0.057 | BETTER |
| pooled | robustmpc | +0.479 | [+0.305, +0.667] | 66/126 | 1.5e-06 | 2.1e-05 | BETTER |
| medium | dashjs_throughput | +1.169 | [+0.977, +1.380] | 110/126 | 1.8e-20 | 3.1e-19 | BETTER |
| medium | bola | +0.364 | [+0.183, +0.562] | 45/126 | 0.00029 | 0.68 | BETTER |
| medium | dashjs_dynamic | +1.401 | [+1.165, +1.649] | 110/126 | 3e-20 | 3.1e-19 | BETTER |
| medium | bba0 | +27.513 | [+24.996, +29.999] | 123/126 | 7.5e-43 | 3.6e-21 | BETTER |
| medium | hlsjs | +2.110 | [+1.471, +2.855] | 103/126 | 3.4e-08 | 1e-15 | BETTER |
| medium | festive | +1.948 | [+1.237, +2.730] | 53/126 | 1.8e-06 | 0.057 | BETTER |
| medium | robustmpc | +0.479 | [+0.305, +0.667] | 66/126 | 1.5e-06 | 2.1e-05 | BETTER |

Significantly better than every competitor: pooled: YES, medium: YES

## Session QoE distribution (pooled): the worst sessions matter

| controller | mean | median | p10 | CVaR10 (mean of worst 10%) |
|---|---|---|---|---|
| dashjs_throughput | -0.276 | -1.454 | -3.915 | -6.053 |
| bola | 0.529 | -0.304 | -2.586 | -4.604 |
| dashjs_dynamic | -0.508 | -1.454 | -3.972 | -6.156 |
| bba0 | -26.620 | -29.904 | -44.099 | -53.554 |
| hlsjs | -1.217 | -0.987 | -6.706 | -12.310 |
| festive | -1.055 | -0.476 | -3.051 | -5.156 |
| robustmpc | 0.414 | -0.696 | -2.142 | -4.519 |
| rcabr_v2 | 0.893 | -0.470 | -1.859 | -3.818 |
| v2_seed0 | 0.882 | -0.428 | -1.883 | -3.902 |
| v2_seed1 | 0.911 | -0.442 | -1.887 | -3.817 |
| v2_seed2 | 0.913 | -0.458 | -1.896 | -3.825 |
| v2_seed4 | 0.890 | -0.427 | -1.855 | -3.818 |
| v1_locked | 0.890 | -0.443 | -1.903 | -3.848 |
| v2_v1_forecaster | 0.890 | -0.443 | -1.903 | -3.848 |
| v2_no_recal | 0.893 | -0.470 | -1.859 | -3.818 |
| v2_recal_always | 0.848 | -0.468 | -1.911 | -3.847 |
| v2_cells_off | 0.893 | -0.470 | -1.859 | -3.818 |
| x2_v2 | 0.610 | -0.654 | -2.867 | -5.143 |
| x2_v2_no_recal | 0.246 | -0.859 | -3.894 | -5.744 |
| x15_v2 | 0.938 | -0.342 | -1.880 | -4.115 |
| x15_v2_no_recal | 0.917 | -0.315 | -2.043 | -4.285 |

rcabr_v2 CVaR10 minus each competitor's: dashjs_throughput +2.235, bola +0.786, dashjs_dynamic +2.338, bba0 +49.737, hlsjs +8.493, festive +1.338, robustmpc +0.701

## Every benchmark metric, pooled (mean per session; last columns: rcabr_v2 vs the strongest competitor bola, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | rcabr_v2 | v2_seed0 | v2_seed1 | v2_seed2 | v2_seed4 | v1_locked | v2_v1_forecaster | v2_no_recal | v2_recal_always | v2_cells_off | x2_v2 | x2_v2_no_recal | x15_v2 | x15_v2_no_recal | diff vs bola | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | -0.276 | 0.529 | -0.508 | -26.620 | -1.217 | -1.055 | 0.414 | 0.893 | 0.882 | 0.911 | 0.913 | 0.890 | 0.890 | 0.890 | 0.893 | 0.848 | 0.893 | 0.610 | 0.246 | 0.938 | 0.917 | +0.364 | 0.72 | tie |
| QoE mu 4.3 | 1.624 | 1.559 | 1.366 | -6.268 | 1.171 | 0.046 | 1.543 | 1.846 | 1.842 | 1.845 | 1.856 | 1.852 | 1.814 | 1.814 | 1.846 | 1.784 | 1.846 | 1.955 | 2.021 | 1.971 | 2.084 | +0.287 | 0.086 | tie |
| QoE mu 50 | -5.798 | -2.465 | -5.957 | -85.762 | -8.155 | -4.254 | -2.867 | -1.876 | -1.906 | -1.804 | -1.828 | -1.903 | -1.793 | -1.793 | -1.876 | -1.871 | -1.876 | -3.297 | -4.912 | -2.067 | -2.475 | +0.589 | 0.4 | tie |
| log QoE | 0.824 | 0.900 | 0.796 | -4.854 | 0.565 | 0.379 | 0.824 | 0.618 | 0.650 | 0.642 | 0.642 | 0.631 | 0.637 | 0.638 | 0.618 | 0.604 | 0.618 | 0.827 | 0.913 | 0.799 | 0.877 | -0.282 | 4.3e-13 | worse |
| HD QoE | 2.598 | 2.769 | 2.406 | -12.859 | 1.970 | 0.555 | 2.725 | 2.900 | 2.893 | 2.907 | 2.908 | 2.900 | 2.881 | 2.881 | 2.900 | 2.867 | 2.900 | 2.943 | 2.893 | 3.042 | 3.108 | +0.131 | 0.47 | tie |
| P.1203 O46 MOS | 2.131 | 2.108 | 2.124 | 1.704 | 2.058 | 1.810 | 2.109 | 2.165 | 2.162 | 2.161 | 2.164 | 2.164 | 2.159 | 2.159 | 2.165 | 2.162 | 2.165 | 2.121 | 2.054 | 2.156 | 2.136 | +0.057 | 1.2e-07 | better |
| bitrate Mb/s | 2.441 | 2.206 | 2.323 | 2.876 | 2.103 | 0.474 | 2.085 | 2.359 | 2.359 | 2.361 | 2.368 | 2.371 | 2.315 | 2.315 | 2.359 | 2.303 | 2.359 | 2.644 | 2.862 | 2.532 | 2.679 | +0.153 | 3.9e-05 | better |
| bandwidth utilization | 0.617 | 0.591 | 0.612 | 1.241 | 0.516 | 0.466 | 0.565 | 0.419 | 0.434 | 0.432 | 0.430 | 0.425 | 0.419 | 0.419 | 0.419 | 0.411 | 0.419 | 0.636 | 0.785 | 0.554 | 0.615 | -0.172 | 7e-18 | worse |
| HD share (>= 3 Mb/s) | 15.0% | 13.8% | 14.8% | 33.9% | 14.0% | 0.7% | 13.6% | 14.4% | 14.4% | 14.3% | 14.4% | 14.4% | 14.2% | 14.2% | 14.4% | 14.3% | 14.4% | 15.1% | 15.5% | 14.6% | 14.9% | +0.006 | 0.015 | better |
| rebuffer s | 2.264 | 1.679 | 2.158 | 82.598 | 6.552 | 1.975 | 1.494 | 1.348 | 1.378 | 1.269 | 1.305 | 1.383 | 1.231 | 1.231 | 1.348 | 1.277 | 1.348 | 2.938 | 4.740 | 1.671 | 2.230 | -0.331 | 0.0013 | better |
| stall events | 1.016 | 0.770 | 0.952 | 15.500 | 2.135 | 0.921 | 0.627 | 0.397 | 0.405 | 0.413 | 0.397 | 0.389 | 0.381 | 0.381 | 0.397 | 0.381 | 0.397 | 1.286 | 2.238 | 0.556 | 0.746 | -0.373 | 0.00012 | better |
| sessions with a stall | 35.7% | 31.0% | 34.1% | 88.1% | 42.1% | 31.0% | 31.7% | 15.1% | 15.9% | 16.7% | 15.1% | 15.1% | 15.1% | 15.1% | 15.1% | 15.1% | 15.1% | 54.0% | 67.5% | 25.4% | 30.2% | -0.159 | 2.7e-05 | better |
| rebuffer ratio | 0.011 | 0.008 | 0.010 | 0.276 | 0.029 | 0.009 | 0.007 | 0.006 | 0.006 | 0.006 | 0.006 | 0.006 | 0.006 | 0.006 | 0.006 | 0.006 | 0.006 | 0.014 | 0.022 | 0.008 | 0.010 | -0.002 | 0.0012 | better |
| startup s | 5.694 | 2.635 | 5.694 | 2.635 | 3.447 | 2.635 | 3.235 | 2.642 | 2.640 | 2.643 | 2.645 | 2.643 | 2.636 | 2.636 | 2.642 | 2.642 | 2.642 | 2.693 | 2.693 | 2.659 | 2.659 | +0.007 | 0.0078 | worse |
| switches | 5.341 | 7.111 | 6.341 | 37.357 | 1.690 | 3.397 | 6.024 | 6.690 | 6.516 | 6.968 | 6.833 | 6.270 | 6.000 | 6.000 | 6.698 | 6.460 | 6.690 | 9.571 | 11.151 | 8.675 | 8.810 | -0.421 | 0.51 | tie |
| smoothness penalty | 0.119 | 0.268 | 0.268 | 1.665 | 0.054 | 0.024 | 0.127 | 0.163 | 0.164 | 0.173 | 0.166 | 0.166 | 0.162 | 0.162 | 0.163 | 0.175 | 0.163 | 0.195 | 0.189 | 0.180 | 0.165 | -0.106 | 5.4e-09 | better |
| QoE part: utility (Mb/s) | 2.441 | 2.206 | 2.323 | 2.876 | 2.103 | 0.474 | 2.085 | 2.359 | 2.359 | 2.361 | 2.368 | 2.371 | 2.315 | 2.315 | 2.359 | 2.303 | 2.359 | 2.644 | 2.862 | 2.532 | 2.679 | +0.153 | 3.9e-05 | better |
| QoE part: stall penalty | 2.599 | 1.409 | 2.564 | 27.831 | 3.265 | 1.505 | 1.544 | 1.303 | 1.312 | 1.278 | 1.290 | 1.314 | 1.263 | 1.263 | 1.303 | 1.280 | 1.303 | 1.839 | 2.427 | 1.414 | 1.596 | -0.106 | 0.0013 | better |
| QoE part: smoothness penalty | 0.119 | 0.268 | 0.268 | 1.665 | 0.054 | 0.024 | 0.127 | 0.163 | 0.164 | 0.173 | 0.166 | 0.166 | 0.162 | 0.162 | 0.163 | 0.175 | 0.163 | 0.195 | 0.189 | 0.180 | 0.165 | -0.106 | 5.4e-09 | better |
| P.1203 O35 audiovisual quality | 2.333 | 2.257 | 2.305 | 2.239 | 2.317 | 1.936 | 2.253 | 2.310 | 2.306 | 2.307 | 2.309 | 2.309 | 2.298 | 2.298 | 2.310 | 2.303 | 2.310 | 2.336 | 2.365 | 2.320 | 2.338 | +0.054 | 0.0032 | better |
| P.1203 O23 stalling quality | 4.184 | 4.295 | 4.206 | 1.875 | 3.965 | 4.255 | 4.328 | 4.419 | 4.415 | 4.412 | 4.420 | 4.421 | 4.424 | 4.424 | 4.419 | 4.424 | 4.419 | 4.129 | 3.857 | 4.361 | 4.299 | +0.125 | 0.00016 | better |
| stalls per minute | 0.311 | 0.235 | 0.291 | 4.740 | 0.653 | 0.282 | 0.192 | 0.121 | 0.124 | 0.126 | 0.121 | 0.119 | 0.117 | 0.117 | 0.121 | 0.117 | 0.121 | 0.393 | 0.684 | 0.170 | 0.228 | -0.114 | 0.00012 | better |
| longest stall s | 6.177 | 3.134 | 6.190 | 16.826 | 4.833 | 3.090 | 3.607 | 3.218 | 3.229 | 3.199 | 3.210 | 3.263 | 3.145 | 3.145 | 3.218 | 3.196 | 3.218 | 3.793 | 4.332 | 3.345 | 3.640 | +0.084 | 0.96 | tie |
| p10 segment bitrate Mb/s | 1.287 | 0.796 | 1.160 | 1.171 | 1.738 | 0.286 | 0.918 | 1.502 | 1.413 | 1.526 | 1.467 | 1.515 | 1.483 | 1.483 | 1.502 | 1.444 | 1.502 | 1.682 | 2.387 | 1.629 | 1.970 | +0.706 | 0.66 | tie |
| lowest-rung share | 16.9% | 20.2% | 16.5% | 46.2% | 27.1% | 31.2% | 27.6% | 44.7% | 41.4% | 42.7% | 42.4% | 44.4% | 43.6% | 43.6% | 44.7% | 46.9% | 44.7% | 25.9% | 17.5% | 31.6% | 25.2% | +0.246 | 3.2e-19 | worse |
| mean switch size (rungs) | 1.030 | 1.206 | 1.086 | 3.185 | 1.233 | 0.921 | 1.213 | 1.191 | 1.207 | 1.206 | 1.206 | 1.216 | 1.147 | 1.147 | 1.191 | 1.165 | 1.191 | 1.431 | 1.516 | 1.351 | 1.399 | -0.015 | 0.04 | better |
| oscillations | 1.111 | 2.127 | 1.952 | 34.611 | 0.071 | 0.230 | 1.302 | 2.476 | 2.079 | 2.437 | 2.270 | 2.127 | 1.825 | 1.825 | 2.476 | 2.270 | 2.476 | 3.786 | 4.595 | 3.349 | 3.429 | +0.349 | 0.04 | worse |
| data downloaded MB | 59.862 | 54.103 | 56.976 | 70.542 | 51.566 | 11.626 | 51.140 | 57.845 | 57.853 | 57.914 | 58.078 | 58.148 | 56.778 | 56.779 | 57.847 | 56.483 | 57.845 | 64.843 | 70.201 | 62.087 | 65.696 | +3.742 | 3.9e-05 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 10.984 | 11.092 | 11.049 | 6.526 | 11.230 | 11.633 | 11.182 | 12.091 | 12.031 | 12.041 | 12.049 | 12.075 | 12.106 | 12.106 | 12.090 | 12.138 | 12.091 | 10.690 | 9.332 | 11.382 | 11.046 | +0.999 | 4.5e-16 | better |
| decision time ms | 0.012 | 0.014 | 0.016 | 0.011 | 0.013 | 0.013 | 1.081 | 13.823 | 13.837 | 13.836 | 13.810 | 13.822 | 13.699 | 13.840 | 13.777 | 13.820 | 13.844 | 13.904 | 13.945 | 13.845 | 13.798 | +13.809 | 6.3e-21 | worse |

## Each variant alone against the 7 competitors (paired t-test, BH over its own tests)

| variant | pooled QoE | CVaR10 | scenarios above the best competitor | better than all 7: pooled | better than all 7: medium |
|---|---|---|---|---|---|
| rcabr_v2 | 0.893 | -3.818 | 4/4 | YES | YES |
| v2_seed0 | 0.882 | -3.902 | 4/4 | YES | YES |
| v2_seed1 | 0.911 | -3.817 | 4/4 | YES | YES |
| v2_seed2 | 0.913 | -3.825 | 4/4 | YES | YES |
| v2_seed4 | 0.890 | -3.818 | 4/4 | YES | YES |

## Pre-registered paired comparisons (pooled; t-test with BH over this table)

| a | b | a minus b | 95% CI | sessions a > b | p_adj (t) | p (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| rcabr_v2 | v1_locked | +0.003 | [-0.071, +0.056] | 48/126 | 1 | 0.17 | tie |
| rcabr_v2 | v2_v1_forecaster | +0.003 | [-0.071, +0.056] | 48/126 | 1 | 0.16 | tie |
| rcabr_v2 | v2_no_recal | -0.000 | [-0.000, +0.000] | 0/126 | 0.37 | 0.18 | tie |
| rcabr_v2 | v2_recal_always | +0.045 | [-0.010, +0.096] | 54/126 | 0.35 | 3.1e-05 | tie |
| rcabr_v2 | v2_cells_off | +0.000 | [+0.000, +0.000] | 0/126 | 1 | 1 | tie |
| x2_v2 | x2_v2_no_recal | +0.365 | [+0.187, +0.580] | 52/126 | 0.0029 | 0.04 | BETTER |
| x15_v2 | x15_v2_no_recal | +0.021 | [-0.085, +0.176] | 17/126 | 1 | 1.9e-09 | tie |

## Recalibration gate: sessions where it fired, mean PIT of the raw forecast

| controller | sessions fired | mean PIT |
|---|---|---|
| rcabr_v2 | 13/126 | 0.428 |
| v2_seed0 | 10/126 | 0.433 |
| v2_seed1 | 8/126 | 0.436 |
| v2_seed2 | 14/126 | 0.428 |
| v2_seed4 | 16/126 | 0.430 |
| v2_v1_forecaster | 2/126 | 0.445 |
| v2_recal_always | 126/126 | 0.429 |
| v2_cells_off | 13/126 | 0.428 |
| x2_v2 | 126/126 | 0.053 |
| x15_v2 | 126/126 | 0.129 |

## v2 TEST, secondary: the v1 test windows (already seen in the v1 report)

Sessions: 90 (easy 4, medium 37, hard 49), 10 scenarios. Primary metric: faithful linear QoE, mu = 16, startup priced.

## Primary metric: mean session QoE (bold = best)

| controller | easy | medium | hard | pooled |
|---|---|---|---|---|
| dashjs_throughput | 13.700 | 8.854 | -0.758 | 3.836 |
| bola | 13.160 | 8.043 | 0.007 | 3.896 |
| dashjs_dynamic | 13.069 | 7.493 | -1.032 | 3.099 |
| bba0 | 14.055 | 7.911 | -13.647 | -3.553 |
| hlsjs | 14.093 | 7.628 | -2.067 | 2.637 |
| festive | 0.071 | -0.911 | -1.808 | -1.356 |
| robustmpc | 12.865 | 8.645 | -0.194 | 4.020 |
| rcabr_v2 | 14.676 | 9.837 | 1.050 | 5.268 |
| v2_seed0 | 14.615 | 9.821 | **1.064** | 5.267 |
| v2_seed1 | 14.676 | 9.826 | 1.008 | 5.241 |
| v2_seed2 | 14.669 | 9.823 | 1.043 | 5.258 |
| v2_seed4 | 14.676 | 9.859 | 1.035 | 5.269 |
| v1_locked | 14.653 | 10.059 | 0.986 | **5.323** |
| v2_v1_forecaster | 14.653 | 10.059 | 0.986 | 5.323 |
| v2_no_recal | 14.676 | 9.837 | 1.050 | 5.268 |
| v2_recal_always | 14.676 | 9.887 | 0.949 | 5.233 |
| v2_cells_off | 14.676 | 9.837 | 1.050 | 5.268 |
| x2_v2 | 14.696 | 9.572 | 0.487 | 4.854 |
| x2_v2_no_recal | 14.696 | 8.639 | -2.071 | 3.077 |
| x15_v2 | **14.739** | **10.119** | 0.764 | 5.231 |
| x15_v2_no_recal | 14.739 | 9.703 | 0.335 | 4.827 |

## Mean QoE per scenario

| controller | belgium_4g:car (easy, n=3) | belgium_4g:bus (easy, n=1) | belgium_4g:tram (medium, n=3) | ireland_5g:static (medium, n=29) | norway_3g:bus (medium, n=5) | norway_3g:train (hard, n=12) | ireland_5g:driving (hard, n=20) | norway_3g:ferry (hard, n=9) | norway_3g:metro (hard, n=6) | norway_3g:car (hard, n=2) |
|---|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | 13.829 | 13.315 | 8.741 | 10.468 | -0.442 | -2.645 | 4.885 | -5.100 | -9.161 | -1.115 |
| bola | 13.163 | 13.149 | 7.697 | 9.309 | 0.910 | -1.468 | 4.767 | -3.454 | -7.937 | 0.666 |
| dashjs_dynamic | 13.051 | 13.123 | 7.302 | 8.882 | -0.447 | -2.645 | 4.212 | -5.099 | -9.161 | -1.115 |
| bba0 | 13.979 | 14.282 | 9.219 | 10.072 | -5.404 | -22.903 | 4.879 | -23.292 | -43.759 | -9.634 |
| hlsjs | 14.158 | 13.899 | 3.240 | 9.340 | 0.336 | -4.628 | 3.336 | -6.368 | -9.147 | -0.122 |
| festive | 0.087 | 0.025 | 0.392 | -1.330 | 0.737 | -1.912 | 0.737 | -3.692 | -8.053 | 0.577 |
| robustmpc | 13.102 | 12.156 | 7.225 | 10.232 | 0.293 | -1.489 | 4.553 | -3.890 | -8.162 | 0.630 |
| rcabr_v2 | 14.679 | 14.670 | 9.674 | 11.459 | 0.531 | -1.043 | 6.691 | -2.523 | -7.937 | 0.231 |
| v2_seed0 | 14.638 | 14.547 | 9.735 | 11.438 | 0.496 | -1.022 | 6.686 | -2.477 | -7.919 | 0.247 |
| v2_seed1 | 14.679 | 14.670 | 10.002 | 11.412 | 0.523 | -1.033 | 6.507 | -2.503 | -7.724 | 0.261 |
| v2_seed2 | 14.709 | 14.547 | 9.940 | 11.420 | 0.495 | -1.048 | 6.603 | -2.508 | -7.712 | 0.239 |
| v2_seed4 | 14.679 | 14.670 | 9.897 | 11.448 | 0.616 | -1.020 | 6.538 | -2.451 | -7.715 | 0.272 |
| v1_locked | 14.647 | 14.670 | 9.469 | 11.755 | 0.576 | -1.008 | 6.473 | -2.459 | -7.921 | 0.293 |
| v2_v1_forecaster | 14.647 | 14.670 | 9.469 | 11.755 | 0.576 | -1.008 | 6.473 | -2.459 | -7.921 | 0.293 |
| v2_no_recal | 14.679 | 14.670 | 9.674 | 11.459 | 0.531 | -1.043 | 6.691 | -2.523 | -7.937 | 0.231 |
| v2_recal_always | 14.679 | 14.670 | 9.584 | 11.530 | 0.543 | -1.050 | 6.386 | -2.530 | -7.733 | 0.266 |
| v2_cells_off | 14.679 | 14.670 | 9.674 | 11.459 | 0.531 | -1.043 | 6.691 | -2.523 | -7.937 | 0.231 |
| x2_v2 | 14.704 | 14.670 | 9.656 | 11.038 | 1.021 | -1.202 | 5.629 | -3.025 | -8.060 | 0.650 |
| x2_v2_no_recal | 14.704 | 14.670 | 6.206 | 10.698 | -1.840 | -3.008 | 2.291 | -6.072 | -9.079 | -1.036 |
| x15_v2 | 14.761 | 14.670 | 9.736 | 11.738 | 0.963 | -1.186 | 6.183 | -2.847 | -7.915 | 0.565 |
| x15_v2_no_recal | 14.761 | 14.670 | 8.691 | 11.294 | 1.082 | -1.285 | 5.063 | -2.615 | -7.868 | 0.661 |

rcabr_v2: above the best competitor in 7/10 scenarios (not in: norway_3g:bus, norway_3g:metro, norway_3g:car)
v2_seed0: above the best competitor in 8/10 scenarios (not in: norway_3g:bus, norway_3g:car)
v2_seed1: above the best competitor in 8/10 scenarios (not in: norway_3g:bus, norway_3g:car)
v2_seed2: above the best competitor in 8/10 scenarios (not in: norway_3g:bus, norway_3g:car)
v2_seed4: above the best competitor in 8/10 scenarios (not in: norway_3g:bus, norway_3g:car)
v1_locked: above the best competitor in 8/10 scenarios (not in: norway_3g:bus, norway_3g:car)
v2_v1_forecaster: above the best competitor in 8/10 scenarios (not in: norway_3g:bus, norway_3g:car)
v2_no_recal: above the best competitor in 7/10 scenarios (not in: norway_3g:bus, norway_3g:metro, norway_3g:car)
v2_recal_always: above the best competitor in 8/10 scenarios (not in: norway_3g:bus, norway_3g:car)
v2_cells_off: above the best competitor in 7/10 scenarios (not in: norway_3g:bus, norway_3g:metro, norway_3g:car)
x2_v2: above the best competitor in 8/10 scenarios (not in: norway_3g:metro, norway_3g:car)
x2_v2_no_recal: above the best competitor in 3/10 scenarios (not in: belgium_4g:tram, norway_3g:bus, norway_3g:train, ireland_5g:driving, norway_3g:ferry, norway_3g:metro, norway_3g:car)
x15_v2: above the best competitor in 9/10 scenarios (not in: norway_3g:car)
x15_v2_no_recal: above the best competitor in 8/10 scenarios (not in: belgium_4g:tram, norway_3g:car)

## rcabr_v2 minus each competitor (paired; t-test with BH over 28 tests; Wilcoxon as a check; 95% bootstrap CI)

| scope | competitor | diff | 95% CI | sessions won | p_adj (t) | p_adj (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| pooled | dashjs_throughput | +1.432 | [+1.048, +1.857] | 72/90 | 3.8e-09 | 1.7e-11 | BETTER |
| pooled | bola | +1.372 | [+1.025, +1.721] | 57/90 | 1.5e-10 | 1.5e-08 | BETTER |
| pooled | dashjs_dynamic | +2.169 | [+1.750, +2.632] | 85/90 | 5.5e-14 | 2.3e-14 | BETTER |
| pooled | bba0 | +8.821 | [+6.120, +11.760] | 81/90 | 8.5e-08 | 6.2e-13 | BETTER |
| pooled | hlsjs | +2.631 | [+1.699, +3.673] | 68/90 | 2e-06 | 5.4e-09 | BETTER |
| pooled | festive | +6.624 | [+5.349, +7.867] | 66/90 | 7.5e-15 | 1.8e-10 | BETTER |
| pooled | robustmpc | +1.248 | [+0.881, +1.600] | 71/90 | 4.4e-09 | 1.7e-10 | BETTER |
| easy | dashjs_throughput | +0.976 | [+0.582, +1.355] | 4/4 | 0.029 | 0.13 | BETTER |
| easy | bola | +1.517 | [+1.246, +1.735] | 4/4 | 0.0024 | 0.13 | BETTER |
| easy | dashjs_dynamic | +1.608 | [+1.242, +2.126] | 4/4 | 0.012 | 0.13 | BETTER |
| easy | bba0 | +0.621 | [+0.388, +0.920] | 4/4 | 0.034 | 0.13 | BETTER |
| easy | hlsjs | +0.583 | [+0.304, +0.750] | 4/4 | 0.027 | 0.13 | BETTER |
| easy | festive | +14.605 | [+14.495, +14.675] | 4/4 | 2.6e-07 | 0.13 | BETTER |
| easy | robustmpc | +1.811 | [+1.112, +2.511] | 4/4 | 0.023 | 0.13 | BETTER |
| medium | dashjs_throughput | +0.984 | [+0.294, +1.837] | 22/37 | 0.023 | 0.03 | BETTER |
| medium | bola | +1.794 | [+1.318, +2.267] | 31/37 | 5e-08 | 5.5e-08 | BETTER |
| medium | dashjs_dynamic | +2.344 | [+1.561, +3.281] | 35/37 | 1.5e-05 | 5.1e-09 | BETTER |
| medium | bba0 | +1.926 | [+1.170, +2.813] | 34/37 | 0.0001 | 5.4e-09 | BETTER |
| medium | hlsjs | +2.209 | [+0.775, +3.909] | 20/37 | 0.012 | 0.14 | BETTER |
| medium | festive | +10.748 | [+8.964, +12.363] | 33/37 | 3.1e-13 | 4.5e-09 | BETTER |
| medium | robustmpc | +1.192 | [+0.506, +1.769] | 31/37 | 0.0012 | 4.1e-06 | BETTER |
| hard | dashjs_throughput | +1.808 | [+1.413, +2.271] | 46/49 | 5.4e-10 | 6.2e-13 | BETTER |
| hard | bola | +1.042 | [+0.556, +1.564] | 22/49 | 0.00036 | 0.031 | BETTER |
| hard | dashjs_dynamic | +2.082 | [+1.629, +2.598] | 46/49 | 3.7e-10 | 6.2e-13 | BETTER |
| hard | bba0 | +14.697 | [+10.362, +19.396] | 43/49 | 2.5e-07 | 5.6e-10 | BETTER |
| hard | hlsjs | +3.116 | [+1.891, +4.569] | 44/49 | 5.9e-05 | 1.7e-09 | BETTER |
| hard | festive | +2.858 | [+1.754, +4.052] | 29/49 | 3.3e-05 | 0.0013 | BETTER |
| hard | robustmpc | +1.244 | [+0.815, +1.705] | 36/49 | 4.2e-06 | 2.5e-06 | BETTER |

Significantly better than every competitor: pooled: YES, easy: YES, medium: YES, hard: YES

## Session QoE distribution (pooled): the worst sessions matter

| controller | mean | median | p10 | CVaR10 (mean of worst 10%) |
|---|---|---|---|---|
| dashjs_throughput | 3.836 | 1.991 | -5.945 | -14.939 |
| bola | 3.896 | 3.047 | -4.299 | -13.286 |
| dashjs_dynamic | 3.099 | 2.430 | -6.631 | -15.708 |
| bba0 | -3.553 | 4.194 | -33.206 | -50.222 |
| hlsjs | 2.637 | 0.684 | -9.159 | -17.965 |
| festive | -1.356 | 0.166 | -5.340 | -14.571 |
| robustmpc | 4.020 | 2.625 | -3.047 | -12.508 |
| rcabr_v2 | 5.268 | 5.372 | -2.200 | -11.230 |
| v2_seed0 | 5.267 | 5.002 | -2.267 | -11.281 |
| v2_seed1 | 5.241 | 5.584 | -4.113 | -11.148 |
| v2_seed2 | 5.258 | 5.566 | -4.045 | -11.108 |
| v2_seed4 | 5.269 | 5.194 | -3.818 | -11.145 |
| v1_locked | 5.323 | 4.751 | -1.694 | -10.253 |
| v2_v1_forecaster | 5.323 | 4.751 | -1.694 | -10.253 |
| v2_no_recal | 5.268 | 5.372 | -2.200 | -11.230 |
| v2_recal_always | 5.233 | 4.870 | -1.899 | -10.164 |
| v2_cells_off | 5.268 | 5.372 | -2.200 | -11.230 |
| x2_v2 | 4.854 | 2.318 | -3.753 | -13.285 |
| x2_v2_no_recal | 3.077 | 0.435 | -7.616 | -16.995 |
| x15_v2 | 5.231 | 3.965 | -1.963 | -11.542 |
| x15_v2_no_recal | 4.827 | 1.525 | -5.586 | -12.633 |

rcabr_v2 CVaR10 minus each competitor's: dashjs_throughput +3.709, bola +2.056, dashjs_dynamic +4.478, bba0 +38.993, hlsjs +6.736, festive +3.341, robustmpc +1.278

## Every benchmark metric, pooled (mean per session; last columns: rcabr_v2 vs the strongest competitor robustmpc, Wilcoxon, BH over metrics)

| metric | dashjs_throughput | bola | dashjs_dynamic | bba0 | hlsjs | festive | robustmpc | rcabr_v2 | v2_seed0 | v2_seed1 | v2_seed2 | v2_seed4 | v1_locked | v2_v1_forecaster | v2_no_recal | v2_recal_always | v2_cells_off | x2_v2 | x2_v2_no_recal | x15_v2 | x15_v2_no_recal | diff vs robustmpc | p_adj | |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| QoE mu 16 (primary) | 3.836 | 3.896 | 3.099 | -3.553 | 2.637 | -1.356 | 4.020 | 5.268 | 5.267 | 5.241 | 5.258 | 5.269 | 5.323 | 5.323 | 5.268 | 5.233 | 5.268 | 4.854 | 3.077 | 5.231 | 4.827 | +1.248 | 3.7e-10 | better |
| QoE mu 4.3 | 6.559 | 5.519 | 5.673 | 3.864 | 5.592 | 0.231 | 5.719 | 6.768 | 6.744 | 6.773 | 6.766 | 6.790 | 6.668 | 6.668 | 6.768 | 6.537 | 6.768 | 7.072 | 7.030 | 6.977 | 7.194 | +1.050 | 7.9e-07 | better |
| QoE mu 50 | -4.075 | -0.823 | -4.381 | -25.108 | -5.950 | -5.967 | -0.916 | 0.908 | 0.973 | 0.788 | 0.878 | 0.848 | 1.416 | 1.416 | 0.908 | 1.447 | 0.908 | -1.594 | -8.409 | 0.158 | -2.052 | +1.824 | 4.4e-10 | better |
| log QoE | 2.205 | 2.150 | 2.132 | 0.282 | 1.916 | 0.577 | 2.142 | 2.158 | 2.174 | 2.169 | 2.170 | 2.184 | 2.184 | 2.184 | 2.158 | 2.148 | 2.158 | 2.244 | 2.021 | 2.257 | 2.233 | +0.016 | 0.74 | tie |
| HD QoE | 9.182 | 8.593 | 8.678 | 4.221 | 8.026 | 1.134 | 8.674 | 9.367 | 9.348 | 9.369 | 9.374 | 9.408 | 9.286 | 9.286 | 9.367 | 9.242 | 9.367 | 9.695 | 9.339 | 9.609 | 9.647 | +0.693 | 0.00088 | better |
| P.1203 O46 MOS | 3.047 | 2.941 | 3.024 | 2.884 | 2.915 | 1.930 | 2.918 | 3.053 | 3.061 | 3.073 | 3.070 | 3.073 | 3.022 | 3.022 | 3.053 | 3.016 | 3.053 | 3.019 | 2.865 | 3.008 | 2.984 | +0.135 | 0.031 | better |
| bitrate Mb/s | 7.859 | 7.025 | 7.499 | 8.125 | 6.847 | 0.859 | 6.635 | 7.795 | 7.756 | 7.815 | 7.791 | 7.814 | 7.638 | 7.638 | 7.795 | 7.513 | 7.795 | 8.393 | 9.015 | 8.105 | 8.552 | +1.160 | 1.3e-05 | better |
| bandwidth utilization | 0.437 | 0.403 | 0.426 | 0.686 | 0.355 | 0.241 | 0.379 | 0.349 | 0.350 | 0.353 | 0.353 | 0.358 | 0.350 | 0.350 | 0.349 | 0.335 | 0.349 | 0.476 | 0.600 | 0.430 | 0.485 | -0.030 | 0.4 | tie |
| HD share (>= 3 Mb/s) | 55.8% | 51.9% | 55.4% | 73.6% | 51.6% | 5.9% | 51.4% | 53.5% | 53.2% | 53.6% | 53.6% | 53.9% | 52.4% | 52.4% | 53.5% | 52.7% | 53.5% | 59.4% | 66.3% | 56.1% | 58.9% | +0.022 | 0.083 | tie |
| rebuffer s | 7.126 | 5.483 | 6.505 | 29.747 | 10.225 | 5.328 | 4.975 | 4.946 | 4.854 | 5.078 | 4.972 | 5.030 | 4.303 | 4.303 | 4.946 | 4.121 | 4.946 | 7.824 | 15.086 | 5.921 | 8.523 | -0.028 | 0.41 | tie |
| stall events | 1.078 | 0.656 | 0.822 | 5.189 | 1.389 | 0.767 | 0.578 | 0.622 | 0.589 | 0.622 | 0.622 | 0.589 | 0.578 | 0.578 | 0.622 | 0.578 | 0.622 | 1.644 | 4.300 | 1.222 | 1.944 | +0.044 | 0.35 | tie |
| sessions with a stall | 30.0% | 24.4% | 24.4% | 53.3% | 33.3% | 25.6% | 24.4% | 27.8% | 23.3% | 23.3% | 24.4% | 25.6% | 21.1% | 21.1% | 27.8% | 20.0% | 27.8% | 48.9% | 67.8% | 35.6% | 43.3% | +0.033 | 0.52 | tie |
| rebuffer ratio | 0.029 | 0.023 | 0.026 | 0.102 | 0.041 | 0.022 | 0.021 | 0.020 | 0.020 | 0.021 | 0.021 | 0.021 | 0.018 | 0.018 | 0.020 | 0.017 | 0.020 | 0.033 | 0.064 | 0.026 | 0.037 | -0.000 | 0.41 | tie |
| startup s | 4.275 | 1.317 | 4.275 | 1.317 | 2.151 | 1.317 | 2.139 | 1.337 | 1.334 | 1.339 | 1.340 | 1.341 | 1.328 | 1.328 | 1.337 | 1.337 | 1.337 | 1.468 | 1.468 | 1.390 | 1.390 | -0.802 | 1.2e-11 | better |
| switches | 5.333 | 9.789 | 9.022 | 21.789 | 2.522 | 3.356 | 5.989 | 8.478 | 8.133 | 8.522 | 8.389 | 8.067 | 8.411 | 8.411 | 8.478 | 8.767 | 8.478 | 8.411 | 9.111 | 8.533 | 8.456 | +2.489 | 1.3e-05 | worse |
| smoothness penalty | 0.300 | 0.909 | 0.880 | 1.535 | 0.169 | 0.045 | 0.292 | 0.475 | 0.469 | 0.479 | 0.472 | 0.465 | 0.476 | 0.476 | 0.475 | 0.498 | 0.475 | 0.505 | 0.532 | 0.486 | 0.489 | +0.183 | 5.4e-06 | worse |
| QoE part: utility (Mb/s) | 7.859 | 7.025 | 7.499 | 8.125 | 6.847 | 0.859 | 6.635 | 7.795 | 7.756 | 7.815 | 7.791 | 7.814 | 7.638 | 7.638 | 7.795 | 7.513 | 7.795 | 8.393 | 9.015 | 8.105 | 8.552 | +1.160 | 1.3e-05 | better |
| QoE part: stall penalty | 3.723 | 2.220 | 3.520 | 10.143 | 4.041 | 2.170 | 2.323 | 2.052 | 2.021 | 2.095 | 2.061 | 2.080 | 1.839 | 1.839 | 2.052 | 1.782 | 2.052 | 3.034 | 5.406 | 2.387 | 3.237 | -0.271 | 5.5e-07 | better |
| QoE part: smoothness penalty | 0.300 | 0.909 | 0.880 | 1.535 | 0.169 | 0.045 | 0.292 | 0.475 | 0.469 | 0.479 | 0.472 | 0.465 | 0.476 | 0.476 | 0.475 | 0.498 | 0.475 | 0.505 | 0.532 | 0.486 | 0.489 | +0.183 | 5.4e-06 | worse |
| P.1203 O35 audiovisual quality | 3.435 | 3.190 | 3.330 | 3.128 | 3.314 | 2.070 | 3.176 | 3.356 | 3.351 | 3.373 | 3.365 | 3.373 | 3.283 | 3.283 | 3.356 | 3.272 | 3.356 | 3.494 | 3.612 | 3.405 | 3.533 | +0.180 | 0.073 | tie |
| P.1203 O23 stalling quality | 4.180 | 4.322 | 4.259 | 3.409 | 4.116 | 4.288 | 4.346 | 4.327 | 4.347 | 4.336 | 4.334 | 4.340 | 4.362 | 4.362 | 4.327 | 4.371 | 4.327 | 4.035 | 3.436 | 4.166 | 3.983 | -0.019 | 0.015 | worse |
| stalls per minute | 0.330 | 0.200 | 0.251 | 1.587 | 0.425 | 0.234 | 0.177 | 0.190 | 0.180 | 0.190 | 0.190 | 0.180 | 0.177 | 0.177 | 0.190 | 0.177 | 0.190 | 0.503 | 1.315 | 0.374 | 0.595 | +0.014 | 0.35 | tie |
| longest stall s | 7.227 | 4.278 | 7.016 | 9.855 | 6.890 | 3.942 | 4.820 | 4.086 | 3.959 | 4.184 | 4.102 | 4.230 | 3.321 | 3.321 | 4.086 | 3.153 | 4.086 | 4.882 | 7.690 | 3.618 | 5.326 | -0.735 | 7.4e-08 | better |
| p10 segment bitrate Mb/s | 4.269 | 2.674 | 3.804 | 4.650 | 5.828 | 0.304 | 2.911 | 5.838 | 5.726 | 5.878 | 5.928 | 5.898 | 5.437 | 5.437 | 5.838 | 5.139 | 5.838 | 6.408 | 7.496 | 6.014 | 7.138 | +2.927 | 2.2e-06 | better |
| lowest-rung share | 4.5% | 8.0% | 3.9% | 20.0% | 7.6% | 33.9% | 10.4% | 13.9% | 12.8% | 13.1% | 12.9% | 13.0% | 13.4% | 13.4% | 13.9% | 14.5% | 13.9% | 9.2% | 6.5% | 10.2% | 8.3% | +0.036 | 0.00025 | worse |
| mean switch size (rungs) | 1.055 | 1.622 | 1.276 | 2.645 | 2.060 | 0.789 | 1.280 | 2.002 | 1.925 | 2.003 | 1.931 | 2.016 | 1.943 | 1.943 | 2.002 | 1.868 | 2.002 | 2.219 | 2.456 | 2.153 | 2.289 | +0.722 | 3.4e-05 | worse |
| oscillations | 1.300 | 4.333 | 4.367 | 16.978 | 0.111 | 0.156 | 0.922 | 3.056 | 2.756 | 2.900 | 2.944 | 2.733 | 2.856 | 2.856 | 3.056 | 3.100 | 3.056 | 2.933 | 3.578 | 3.022 | 3.178 | +2.133 | 1.9e-08 | worse |
| data downloaded MB | 192.737 | 172.273 | 183.916 | 199.260 | 167.927 | 21.071 | 162.711 | 191.160 | 190.208 | 191.668 | 191.078 | 191.638 | 187.323 | 187.323 | 191.160 | 184.258 | 191.160 | 205.835 | 221.081 | 198.769 | 209.743 | +28.450 | 1.3e-05 | differs |
| decisions at buffer < 2 s | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | +0.000 | 1 | tie |
| mean buffer s | 11.799 | 12.038 | 11.980 | 9.689 | 12.189 | 12.979 | 12.169 | 12.233 | 12.247 | 12.204 | 12.224 | 12.209 | 12.294 | 12.294 | 12.233 | 12.369 | 12.233 | 11.205 | 10.018 | 11.680 | 11.212 | +0.064 | 0.74 | tie |
| decision time ms | 0.011 | 0.014 | 0.016 | 0.011 | 0.012 | 0.015 | 1.452 | 14.117 | 14.185 | 14.234 | 14.203 | 14.168 | 14.059 | 14.134 | 14.093 | 14.153 | 14.204 | 14.233 | 14.207 | 14.166 | 14.099 | +12.665 | 5.4e-15 | worse |

## Each variant alone against the 7 competitors (paired t-test, BH over its own tests)

| variant | pooled QoE | CVaR10 | scenarios above the best competitor | better than all 7: pooled | better than all 7: easy | better than all 7: medium | better than all 7: hard |
|---|---|---|---|---|---|---|---|
| rcabr_v2 | 5.268 | -11.230 | 7/10 | YES | YES | YES | YES |
| v2_seed0 | 5.267 | -11.281 | 8/10 | YES | YES | YES | YES |
| v2_seed1 | 5.241 | -11.148 | 8/10 | YES | YES | YES | YES |
| v2_seed2 | 5.258 | -11.108 | 8/10 | YES | no | YES | YES |
| v2_seed4 | 5.269 | -11.145 | 8/10 | YES | YES | YES | YES |

## Pre-registered paired comparisons (pooled; t-test with BH over this table)

| a | b | a minus b | 95% CI | sessions a > b | p_adj (t) | p (Wilcoxon) | verdict |
|---|---|---|---|---|---|---|---|
| rcabr_v2 | v1_locked | -0.055 | [-0.338, +0.119] | 36/90 | 1 | 0.28 | tie |
| rcabr_v2 | v2_v1_forecaster | -0.055 | [-0.338, +0.119] | 36/90 | 1 | 0.28 | tie |
| rcabr_v2 | v2_no_recal | +0.000 | [+0.000, +0.000] | 0/90 | 1 | 1 | tie |
| rcabr_v2 | v2_recal_always | +0.035 | [-0.249, +0.224] | 44/90 | 1 | 0.0022 | tie |
| rcabr_v2 | v2_cells_off | +0.000 | [+0.000, +0.000] | 0/90 | 1 | 1 | tie |
| x2_v2 | x2_v2_no_recal | +1.776 | [+1.213, +2.385] | 49/90 | 9.4e-07 | 3.1e-08 | BETTER |
| x15_v2 | x15_v2_no_recal | +0.405 | [+0.090, +0.767] | 21/90 | 0.079 | 0.24 | tie |

## Recalibration gate: sessions where it fired, mean PIT of the raw forecast

| controller | sessions fired | mean PIT |
|---|---|---|
| rcabr_v2 | 0/90 | 0.443 |
| v2_seed0 | 0/90 | 0.449 |
| v2_seed1 | 0/90 | 0.451 |
| v2_seed2 | 0/90 | 0.444 |
| v2_seed4 | 1/90 | 0.447 |
| v2_v1_forecaster | 0/90 | 0.450 |
| v2_recal_always | 90/90 | 0.443 |
| v2_cells_off | 0/90 | 0.443 |
| x2_v2 | 90/90 | 0.100 |
| x15_v2 | 89/90 | 0.174 |

## Stall budget per client stream and per cell: rcabr_v2

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| external, one client | global | 5796 | 0.0085 | 0.030 | 0.0090 | 0 | 0.0390 | yes | 0.881 |
| external, one client | after_stall | 92 | 0.2935 | 0.030 | 0.2826 | 0 | 0.3126 | yes |  |
| external, one client | low_buffer | 52 | 0.2308 | 0.030 | 0.5000 | 0 | 0.5300 | yes |  |
| external, one client | volatile | 425 | 0.0071 | 0.030 | 0.0612 | 0 | 0.0912 | yes |  |
| external, one client | low_level | 2900 | 0.0014 | 0.030 | 0.0090 | 0 | 0.0390 | yes |  |
| external, one client | calm | 2327 | 0.0013 | 0.030 | 0.0112 | 0 | 0.0412 | yes |  |
| v1 test, one client | global | 4140 | 0.0130 | 0.030 | 0.0126 | 0 | 0.0426 | yes | 5.246 |
| v1 test, one client | after_stall | 109 | 0.2477 | 0.030 | 0.2385 | 0 | 0.2685 | yes |  |
| v1 test, one client | low_buffer | 21 | 0.2381 | 0.030 | 1.2381 | 0 | 1.2681 | yes |  |
| v1 test, one client | volatile | 1188 | 0.0067 | 0.030 | 0.0219 | 0 | 0.0519 | yes |  |
| v1 test, one client | low_level | 365 | 0.0110 | 0.030 | 0.0712 | 0 | 0.1012 | yes |  |
| v1 test, one client | calm | 2457 | 0.0041 | 0.030 | 0.0106 | 0 | 0.0406 | yes |  |

## Stall budget per client stream and per cell: x2_v2

| stream | cell | segments | realised stall share | alpha | start slack | floor stalls | bound | holds | mean session QoE |
|---|---|---|---|---|---|---|---|---|---|
| external, one client | global | 5796 | 0.0216 | 0.030 | 0.0090 | 0 | 0.0390 | yes | 0.676 |
| external, one client | after_stall | 271 | 0.2103 | 0.030 | 0.0959 | 28 | 0.2293 | yes |  |
| external, one client | low_buffer | 142 | 0.1479 | 0.030 | 0.1831 | 0 | 0.2131 | yes |  |
| external, one client | volatile | 315 | 0.0349 | 0.030 | 0.0825 | 0 | 0.1125 | yes |  |
| external, one client | low_level | 2741 | 0.0062 | 0.030 | 0.0095 | 0 | 0.0395 | yes |  |
| external, one client | calm | 2327 | 0.0082 | 0.030 | 0.0112 | 0 | 0.0412 | yes |  |
| v1 test, one client | global | 4140 | 0.0251 | 0.030 | 0.0126 | 0 | 0.0426 | yes | 5.012 |
| v1 test, one client | after_stall | 232 | 0.1767 | 0.030 | 0.1121 | 9 | 0.1809 | yes |  |
| v1 test, one client | low_buffer | 95 | 0.1789 | 0.030 | 0.2737 | 0 | 0.3037 | yes |  |
| v1 test, one client | volatile | 1116 | 0.0116 | 0.030 | 0.0233 | 0 | 0.0533 | yes |  |
| v1 test, one client | low_level | 343 | 0.0146 | 0.030 | 0.0758 | 0 | 0.1058 | yes |  |
| v1 test, one client | calm | 2354 | 0.0119 | 0.030 | 0.0110 | 0 | 0.0410 | yes |  |
