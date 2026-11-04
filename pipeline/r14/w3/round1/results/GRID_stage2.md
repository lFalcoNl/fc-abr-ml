# Step B grid, stage 2 (dev-train, seeds [0, 1, 2, 3, 4])


## g0: score (min standardized primary diff) -1.409; cells with CI wholly on the comparator's side: ['all/dashjs_throughput/yin_qoe', 'all/dashjs_throughput/vmaf_mean', 'all/dashjs_bola/yin_qoe', 'all/dashjs_bola/vmaf_mean', 'hard/dashjs_throughput/vmaf_mean', 'hard/dashjs_bola/vmaf_mean']

| stratum | comparator | metric | ML-minus-comp mean [95% CI] |
|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | -42.51 [-72.91, -7.028] |
| all (n 150) | dashjs_throughput | vmaf_mean | -1.687 [-1.904, -1.521] |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 0 [0, 0] |
| all (n 150) | dashjs_bola | yin_qoe | -57.45 [-82.35, -28.54] |
| all (n 150) | dashjs_bola | vmaf_mean | -1.686 [-1.907, -1.498] |
| all (n 150) | dashjs_bola | rebuffer_ratio | 0 [0, 0] |
| hard (n 150) | dashjs_throughput | yin_qoe | 416.9 [350.9, 485.8] |
| hard (n 150) | dashjs_throughput | vmaf_mean | -2.949 [-3.793, -2.138] |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.0005782 [-0.001245, -4.519e-05] |
| hard (n 150) | dashjs_bola | yin_qoe | 250.8 [200.8, 301.5] |
| hard (n 150) | dashjs_bola | vmaf_mean | -3.522 [-4.396, -2.67] |
| hard (n 150) | dashjs_bola | rebuffer_ratio | -0.0002307 [-0.0005524, -3.19e-05] |

## g8: score (min standardized primary diff) -0.082; cells with CI wholly on the comparator's side: none

| stratum | comparator | metric | ML-minus-comp mean [95% CI] |
|---|---|---|---|
| all (n 150) | dashjs_throughput | yin_qoe | 50.35 [22.34, 82.64] |
| all (n 150) | dashjs_throughput | vmaf_mean | -0.0165 [-0.2015, 0.1285] |
| all (n 150) | dashjs_throughput | rebuffer_ratio | 2.089e-05 [0, 6.266e-05] |
| all (n 150) | dashjs_bola | yin_qoe | 35.41 [12.34, 61.74] |
| all (n 150) | dashjs_bola | vmaf_mean | -0.01595 [-0.2062, 0.143] |
| all (n 150) | dashjs_bola | rebuffer_ratio | 2.089e-05 [0, 6.266e-05] |
| hard (n 150) | dashjs_throughput | yin_qoe | 471.1 [407.3, 537.6] |
| hard (n 150) | dashjs_throughput | vmaf_mean | 0.2283 [-0.415, 0.8285] |
| hard (n 150) | dashjs_throughput | rebuffer_ratio | -0.0004571 [-0.001133, 0.0001079] |
| hard (n 150) | dashjs_bola | yin_qoe | 304.9 [255.2, 357] |
| hard (n 150) | dashjs_bola | vmaf_mean | -0.345 [-1.139, 0.3323] |
| hard (n 150) | dashjs_bola | rebuffer_ratio | -0.0001097 [-0.0003405, 7.22e-05] |

Selected (rule: max score among settings with no bad cell; if none, max score overall): g8; feasible: ['g8']
