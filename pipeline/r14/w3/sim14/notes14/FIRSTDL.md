# First-download model (firstdl14) and the parity recheck

Coordinator remedy after the BOLA free-running miss (87.3%): add a first-download model to the simulator, calibrate on W1 browser logs of
windows NOT in the first parity set, recheck free-running on NEW windows with the tolerance unchanged.

## Window rules (fixed before looking at outcomes)
Eligible = RP13 windows of pilot branches with >= 8 RP13 rows, all slots, not in the first parity set (positions of branches 8-12). No rp9 row read.
Calibration = 12 windows chosen when branches 2, 4, 13 were the complete ones (first 12 by position of their 26): 100, 200, 650, 800, 900, 1350, 1500,
1600, 2050, 2200, 2300, 2750 (5 slots each: dashjs x2, robustmpc, fugu, ml). New parity set = ALL other eligible windows once branches 0, 5, 7 had also
completed: exactly 40 (positions in notes: 0,250,350,700,950,1050,1400,1650,1750,2100,2350,2450,2800,2900,3000,3050,3150,3450,3500,3600,3700,3750,
3850,4150,4200,4300,4400,4450,4550,4850,4900,5000,5100,5150,5250,5550,5600,5700,5800,5850). Branches 1, 3, 6 had not delivered.
Log sha256 (jsonl / logs.gz): K=0 3303f609.. / 1dbb8a5e..; K=2 f457a36e.. / f944b62b..; K=4 4553761e.. / f5877fb3..; K=5 09cbfbce.. / 95bfadbe..;
K=7 d625b8e8.. / 05b49b62.. (gzip trailer missing, all 8 windows parse); K=13 afd3494e.. / 09946438...

## Fit (fit_firstdl14.py, 12 calibration windows x 5 slots)
* ttfb = 0.0210 + 0.769 x rtt over 4560 requests, MAE 14.2 ms (the plain rtt the simulator charged was already close).
* Non-first downloads: observed/ideal transfer time median 1.01-1.02 (keep-alive connection, no slow-start-after-idle): no change.
* First segment: slow start, IW = 10 x 1460 B doubling per rtt. Time after first byte, MAE 31.8 ms (IW 10) vs 145.1 ms without a ramp
  (IW 4: 72, IW 16: 49, IW 20: 90).  First download incl. ttfb: model median 0.194 s vs browser 0.214 s, MAE 43.4 ms.
* Startup (play_request -> first_frame): browser median 0.574 s; simulator had 0.20 s (first fetch only). Added STARTUP_OVERHEAD_S = 0.393 s (median of
  startup minus first download) -> model median 0.587 s, MAE 190.5 ms.

## Result on the 40 new windows (results/parity2_firstdl.json; control without the model on the same windows: parity2_control_nofirstdl.json)
| | first rung | decision agreement | Yin in CI | rebuffer in CI | mean VMAF in CI | startup sim / browser [CI] |
| throughput + model | 100% | 92.2% | yes | yes | NO (95.93 vs [96.12, 97.44]) | 0.77 / 0.63 [0.50, 0.75] |
| bola + model | 100% | 87.7% FAIL | yes | yes | NO (95.44 vs [95.59, 97.47]) | 0.77 / 0.64 [0.51, 0.76] |
| throughput, no model | 100% | 93.0% | yes | no (sim has 0.0012 s stall) | yes | 0.16 / 0.63 |
| bola, no model | 100% | 90.3% | yes | no | yes | 0.16 / 0.64 |
Conclusion: the model fits its calibration data but does NOT fix the BOLA miss: on new windows it lowers agreement (93.0 -> 92.2, 90.3 -> 87.7), pushes
mean VMAF below the browser CI and over-predicts startup (tail of high-rtt windows). The first-set miss (87.3% without model) was not reproduced without the
model on the new set (90.3%), so the 87.3% was partly window-set variation. Not tuned further on the new windows.
