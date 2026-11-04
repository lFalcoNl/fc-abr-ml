# ladder14 pilot summary (dev, rp9 positions 0-199, physics v5, real-media ladder)


## full session (~100 segments), n = 200 windows

| metric | ml_5seed | dashjs_throughput | dashjs_bola | robustmpc_vq |
|---|---|---|---|---|
| yin_qoe (primary) | 4623 | 4671 | 4686 | 4067 |
| rebuffer_ratio (primary) | 0 | 0 | 0 | 0 |
| vmaf_mean (primary) | 94.55 | 96.25 | 96.25 | 94.89 |
| stall_count | 0 | 0 | 0 | 0 |
| stall_s | 0 | 0 | 0 | 0 |
| startup_s | 0.3092 | 1.041 | 1.038 | 0.5472 |
| bitrate_kbps | 5597 | 5676 | 5689 | 5120 |
| switches | 2.547 | 2.35 | 1.97 | 33.81 |
| p1203 | 4.34 | 4.438 | 4.441 | 4.259 |
| abandons | 0.017 | 0.215 | 0.205 | 0 |

Paired ML(5-seed mean) minus comparator, mean [95% window-bootstrap CI]:

| metric | dashjs_throughput | dashjs_bola | robustmpc_vq |
|---|---|---|---|
| yin_qoe | -48.36 [-75.57, -16.97] | -63.41 [-82.77, -39.71] | 556 [499.1, 611.1] |
| rebuffer_ratio | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] |
| vmaf_mean | -1.701 [-1.895, -1.545] | -1.699 [-1.907, -1.54] | -0.34 [-0.7156, 0.01627] |
| stall_count | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] |
| stall_s | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] |
| startup_s | -0.7314 [-0.8473, -0.6253] | -0.7285 [-0.8423, -0.6252] | -0.238 [-0.269, -0.2084] |
| bitrate_kbps | -79.21 [-106, -47.46] | -92.27 [-111.9, -68.23] | 476.3 [417.3, 536.6] |
| switches | 0.197 [-0.219, 0.612] | 0.577 [0.174, 1.009] | -31.26 [-31.99, -30.47] |
| p1203 | -0.09756 [-0.1067, -0.08648] | -0.1001 [-0.1091, -0.0888] | 0.08102 [0.05226, 0.1136] |
| abandons | -0.198 [-0.355, -0.07398] | -0.188 [-0.339, -0.07098] | 0.017 [0.002, 0.041] |

## first 50 segments (~100 s), n = 200 windows

| metric | ml_5seed | dashjs_throughput | dashjs_bola | robustmpc_vq |
|---|---|---|---|---|
| yin_qoe (primary) | 4574 | 4717 | 4731 | 4064 |
| rebuffer_ratio (primary) | 0 | 0 | 0 | 0 |
| vmaf_mean (primary) | 92.27 | 95.6 | 95.56 | 93.91 |
| stall_count | 0 | 0 | 0 | 0 |
| stall_s | 0 | 0 | 0 | 0 |
| startup_s | 0.3092 | 1.041 | 1.038 | 0.5472 |
| bitrate_kbps | 5428 | 5640 | 5650 | 4996 |
| switches | 2.113 | 1.755 | 1.59 | 18.54 |
| p1203 | 4.167 | 4.362 | 4.363 | 4.169 |
| abandons | nan | nan | nan | nan |

Paired ML(5-seed mean) minus comparator, mean [95% window-bootstrap CI]:

| metric | dashjs_throughput | dashjs_bola | robustmpc_vq |
|---|---|---|---|
| yin_qoe | -143 [-172.6, -110.1] | -157.1 [-181.2, -128.4] | 509.9 [447.4, 571.2] |
| rebuffer_ratio | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] |
| vmaf_mean | -3.329 [-3.487, -3.186] | -3.29 [-3.481, -3.105] | -1.637 [-1.987, -1.268] |
| stall_count | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] |
| stall_s | 0 [0, 0] | 0 [0, 0] | 0 [0, 0] |
| startup_s | -0.7314 [-0.8473, -0.6253] | -0.7285 [-0.8423, -0.6252] | -0.238 [-0.269, -0.2084] |
| bitrate_kbps | -211.6 [-236.6, -181.9] | -222 [-245.5, -195.5] | 432.5 [372.4, 497.2] |
| switches | 0.358 [0.132, 0.594] | 0.523 [0.251, 0.793] | -16.42 [-16.89, -15.95] |
| p1203 | -0.195 [-0.206, -0.1818] | -0.1965 [-0.208, -0.1825] | -0.00211 [-0.03663, 0.03792] |
| abandons | n/a | n/a | n/a |
