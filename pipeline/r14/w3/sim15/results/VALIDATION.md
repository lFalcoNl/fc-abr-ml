# sim15 (sim14 + dash.js 4.7.4 fastSwitch replacement): rule check and validation against W1 browser rows

Burned development data only (W1 fcbc69f7: pre-check 240 rp13 + pilot 120 rp9 + 120 rp13 windows, 5 arms; 466 windows had browser logs and sim rows).
Rule and sources: `../SOURCE.md`.  Code: `../sim15.py`.  Tests: `../test_sim15.out` (sim15 with replacement off == sim14, 50/50 rows, 5 arms x 10 rp9
windows) and `../test_sim15_dj14.out` (same for the dashjs14 port, 20/20).

## 1. Does the rule match the browser logs? (`EMPIRICAL.json`, `../emp_check15.py`, 2,359 arm-sessions, 170,016 request decisions)
Per request: the rule (up-switch AND the executed request covering playback+3 s has a lower rung AND buffer >= 3 s => the next request is segment
floor((p+3)/2), else the segment after the previous request; decision instant = previous completion or the moment the buffer falls under its target):
| class | agree | disagree |
|---|---|---|
| rule predicts replacement | 8,037 | 214 (97.4% agree) |
| up-switch, rule says no replacement | 4,497 | 74 (98.4%) |
| no up-switch (continuation / ordinary next segment) | 157,146 | 48 (99.97%) |
* First replaced index = floor((p+3)/2) in 7,967 of 8,202 observed replacement starts; lowest buffer at an observed start 3.003 s (never below 3 s).
* Replacement continues to the buffer end and on into new media (7,648 episodes end when a new segment is requested, 139 are cut by the session end);
  length 1/2/3/4/5/6+ requests: 3246/1560/1033/662/961/186. No stop-at-buffer-end logic: it is the sequential pointer (SOURCE.md R3).
* In-flight abort: none. Server `hung_up` = 55 of 173,220 requests, all abandonments or session-end truncation: the quality check runs between
  requests (SOURCE.md R5), so nothing is wasted by the abort itself.
* ABANDON_LOAD: 0 of 262 abandonments was followed by an up-switch within 10 s.
* Where it disagrees: 336 decisions, 194 of them in 21 sessions (pilot windows whose playing/waiting events give a wrong playback position), plus 22
  replacements without an up-switch (dash.js `forceReplace`/other path, not modelled).
* Svc arms (robustmpc, fugu, ml): arms.js caches one decision per NEW segment and ignores re-downloads (`arms.js:50,55-76`), so the replacement runs at the
  cached rung and they never see re-download throughput; native dash.js arms are consulted before every request.

## 2. Validation tables
Cells: browser [95% bootstrap CI over windows, 2000 resamples] and sim values; `*` = sim value inside the browser CI. Columns: sim14 (= sim15 with
replacement off), sim15 (replacement on), sim15 + 10 ms/request (D1 optional overhead), sim15 + 0.36 s dead time per quality change (`qc_delay_s`, measured in
the browser logs, not in dash.js source, default OFF), and the same for the native dash.js arms on the 4.7.4-source port `sim14/dashjs14.py` (as round8/gate14
run it) instead of the v5 EWMA port `ladder14/dashjs.py` that sim14 uses by default. Puffer arms and ML are unaffected by the port. ML = frozen sw15,
seed = position % 5, reported, not fitted. "re-downloads" = completed requests of an already completed segment index.


Windows with browser logs and sim rows: 466 (precheck rp13 + pilot rp9/rp13). ML = frozen sw15, seed = position % 5, reported not fitted.

## slow windows (n=127)

| arm | metric | browser [CI] | sim14 | sim15 | sim15 +10ms | sim15 +qc 0.36 s | 4.7.4 port: sim14 | sim15 | sim15 +qc 0.36 s |
|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | re-downloads / session | 16.62 [15.35, 17.85] | 0.00 | 8.97 | 8.70 | 8.40 | 0.00 | 13.75 | 13.57 |
| dashjs_throughput | re-downloaded byte share | 0.2662 [0.2357, 0.3005] | 0.0000 | 0.1628 | 0.1584 | 0.1530 | 0.0000 | 0.2361* | 0.2453* |
| dashjs_throughput | share of windows with a stall | 0.5354 [0.4488, 0.6220] | 0.2520 | 0.4252 | 0.3780 | 0.7008 | 0.1575 | 0.2520 | 0.5827* |
| dashjs_throughput | rebuffer ratio (mean) | 0.0126 [0.0069, 0.0204] | 0.0055 | 0.0095* | 0.0084* | 0.0147* | 0.0060 | 0.0075* | 0.0115* |
| dashjs_throughput | stalls / session (mean) | 1.55 [0.98, 2.45] | 0.70 | 1.09* | 1.01* | 2.31* | 0.58 | 0.81 | 1.46* |
| dashjs_bola | re-downloads / session | 20.13 [18.34, 21.81] | 0.00 | 38.09 | 35.61 | 39.47 | 0.00 | 23.09 | 24.67 |
| dashjs_bola | re-downloaded byte share | 0.2770 [0.2438, 0.3101] | 0.0000 | 0.3396 | 0.3315 | 0.3231 | 0.0000 | 0.3323 | 0.3450 |
| dashjs_bola | share of windows with a stall | 0.5512 [0.4646, 0.6378] | 0.2835 | 0.3307 | 0.3150 | 0.6142* | 0.1575 | 0.1732 | 0.4252 |
| dashjs_bola | rebuffer ratio (mean) | 0.0114 [0.0060, 0.0188] | 0.0057 | 0.0058 | 0.0066* | 0.0087* | 0.0048 | 0.0050 | 0.0063* |
| dashjs_bola | stalls / session (mean) | 1.31 [0.77, 2.22] | 0.69 | 0.75 | 0.74 | 1.28* | 0.58 | 0.60 | 0.87* |
| released_robustmpc | re-downloads / session | 25.39 [23.87, 26.83] | 0.00 | 23.75 | 23.90* | 21.91 |  |  |  |
| released_robustmpc | re-downloaded byte share | 0.3356 [0.3121, 0.3584] | 0.0000 | 0.3499* | 0.3532* | 0.3291* |  |  |  |
| released_robustmpc | share of windows with a stall | 0.8189 [0.7480, 0.8819] | 0.0709 | 0.8425* | 0.8583* | 0.8740* |  |  |  |
| released_robustmpc | rebuffer ratio (mean) | 0.0411 [0.0328, 0.0509] | 0.0056 | 0.0420* | 0.0440* | 0.0469* |  |  |  |
| released_robustmpc | stalls / session (mean) | 3.28 [2.63, 4.20] | 0.48 | 3.13* | 3.16* | 3.65* |  |  |  |
| released_fugu | re-downloads / session | 11.86 [11.07, 12.66] | 0.00 | 11.29* | 11.24* | 9.71 |  |  |  |
| released_fugu | re-downloaded byte share | 0.1829 [0.1612, 0.2071] | 0.0000 | 0.1828* | 0.1830* | 0.1640* |  |  |  |
| released_fugu | share of windows with a stall | 0.8730 [0.8175, 0.9286] | 0.6984 | 0.8730* | 0.8730* | 0.8730* |  |  |  |
| released_fugu | rebuffer ratio (mean) | 0.0649 [0.0558, 0.0750] | 0.0135 | 0.0547 | 0.0579* | 0.0667* |  |  |  |
| released_fugu | stalls / session (mean) | 6.62 [5.83, 7.46] | 1.48 | 5.59 | 5.46 | 7.09* |  |  |  |
| ml | re-downloads / session | 16.31 [14.87, 17.73] | 0.00 | 13.98 | 14.30 | 13.23 |  |  |  |
| ml | re-downloaded byte share | 0.2493 [0.2162, 0.2845] | 0.0000 | 0.2441* | 0.2516* | 0.2432* |  |  |  |
| ml | share of windows with a stall | 0.8031 [0.7323, 0.8661] | 0.0709 | 0.7559* | 0.7480* | 0.7795* |  |  |  |
| ml | rebuffer ratio (mean) | 0.0282 [0.0217, 0.0359] | 0.0047 | 0.0242* | 0.0215 | 0.0247* |  |  |  |
| ml | stalls / session (mean) | 2.45 [1.85, 3.30] | 0.46 | 1.94* | 1.66 | 2.13* |  |  |  |

## normal windows (n=339)

| arm | metric | browser [CI] | sim14 | sim15 | sim15 +10ms | sim15 +qc 0.36 s | 4.7.4 port: sim14 | sim15 | sim15 +qc 0.36 s |
|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | re-downloads / session | 1.23 [1.01, 1.48] | 0.00 | 0.22 | 0.23 | 0.33 | 0.00 | 0.42 | 0.60 |
| dashjs_throughput | re-downloaded byte share | 0.0163 [0.0134, 0.0195] | 0.0000 | 0.0042 | 0.0044 | 0.0066 | 0.0000 | 0.0076 | 0.0115 |
| dashjs_throughput | share of windows with a stall | 0.0531 [0.0295, 0.0796] | 0.0000 | 0.0000 | 0.0000 | 0.0088 | 0.0000 | 0.0000 | 0.0029 |
| dashjs_throughput | rebuffer ratio (mean) | 0.0002 [0.0000, 0.0005] | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| dashjs_throughput | stalls / session (mean) | 0.15 [0.05, 0.27] | 0.00 | 0.00 | 0.00 | 0.01 | 0.00 | 0.00 | 0.00 |
| dashjs_bola | re-downloads / session | 1.45 [1.17, 1.73] | 0.00 | 1.04 | 1.02 | 2.73 | 0.00 | 1.23* | 1.83 |
| dashjs_bola | re-downloaded byte share | 0.0180 [0.0149, 0.0211] | 0.0000 | 0.0112 | 0.0104 | 0.0265 | 0.0000 | 0.0165* | 0.0229 |
| dashjs_bola | share of windows with a stall | 0.0265 [0.0118, 0.0442] | 0.0000 | 0.0000 | 0.0000 | 0.0029 | 0.0000 | 0.0000 | 0.0000 |
| dashjs_bola | rebuffer ratio (mean) | 0.0000 [0.0000, 0.0000] | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| dashjs_bola | stalls / session (mean) | 0.03 [0.01, 0.05] | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| released_robustmpc | re-downloads / session | 10.90 [10.17, 11.63] | 0.00 | 5.00 | 5.24 | 4.75 |  |  |  |
| released_robustmpc | re-downloaded byte share | 0.1089 [0.1019, 0.1159] | 0.0000 | 0.0796 | 0.0836 | 0.0753 |  |  |  |
| released_robustmpc | share of windows with a stall | 0.0354 [0.0177, 0.0560] | 0.0000 | 0.0088 | 0.0059 | 0.0088 |  |  |  |
| released_robustmpc | rebuffer ratio (mean) | 0.0001 [0.0000, 0.0003] | 0.0000 | 0.0001* | 0.0001* | 0.0002* |  |  |  |
| released_robustmpc | stalls / session (mean) | 0.07 [0.03, 0.13] | 0.00 | 0.02 | 0.02 | 0.03* |  |  |  |
| released_fugu | re-downloads / session | 1.17 [1.05, 1.30] | 0.00 | 0.06 | 0.06 | 0.05 |  |  |  |
| released_fugu | re-downloaded byte share | 0.0148 [0.0134, 0.0164] | 0.0000 | 0.0011 | 0.0011 | 0.0010 |  |  |  |
| released_fugu | share of windows with a stall | 0.0678 [0.0442, 0.0973] | 0.0059 | 0.0118 | 0.0088 | 0.0177 |  |  |  |
| released_fugu | rebuffer ratio (mean) | 0.0006 [0.0002, 0.0013] | 0.0000 | 0.0001 | 0.0001 | 0.0001 |  |  |  |
| released_fugu | stalls / session (mean) | 0.22 [0.10, 0.37] | 0.01 | 0.02 | 0.02 | 0.04 |  |  |  |
| ml | re-downloads / session | 6.17 [5.58, 6.83] | 0.00 | 0.34 | 0.39 | 0.37 |  |  |  |
| ml | re-downloaded byte share | 0.0553 [0.0505, 0.0610] | 0.0000 | 0.0061 | 0.0069 | 0.0068 |  |  |  |
| ml | share of windows with a stall | 0.0265 [0.0118, 0.0442] | 0.0000 | 0.0029 | 0.0000 | 0.0118* |  |  |  |
| ml | rebuffer ratio (mean) | 0.0003 [0.0000, 0.0006] | 0.0000 | 0.0000 | 0.0000 | 0.0001* |  |  |  |
| ml | stalls / session (mean) | 0.13 [0.02, 0.27] | 0.00 | 0.00 | 0.00 | 0.02* |  |  |  |

## slow_precheck windows (n=117)

| arm | metric | browser [CI] | sim14 | sim15 | sim15 +10ms | sim15 +qc 0.36 s | 4.7.4 port: sim14 | sim15 | sim15 +qc 0.36 s |
|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | re-downloads / session | 16.50 [15.18, 17.74] | 0.00 | 9.00 | 8.87 | 8.57 | 0.00 | 13.85 | 13.68 |
| dashjs_throughput | re-downloaded byte share | 0.2633 [0.2310, 0.2961] | 0.0000 | 0.1621 | 0.1602 | 0.1557 | 0.0000 | 0.2383* | 0.2475* |
| dashjs_throughput | share of windows with a stall | 0.5470 [0.4530, 0.6410] | 0.2650 | 0.4188 | 0.3761 | 0.6923 | 0.1624 | 0.2650 | 0.5812* |
| dashjs_throughput | rebuffer ratio (mean) | 0.0131 [0.0072, 0.0211] | 0.0060 | 0.0102* | 0.0090* | 0.0155* | 0.0065 | 0.0081* | 0.0123* |
| dashjs_throughput | stalls / session (mean) | 1.62 [1.00, 2.56] | 0.75 | 1.14* | 1.06* | 2.36* | 0.62 | 0.87 | 1.53* |
| dashjs_bola | re-downloads / session | 20.11 [18.18, 22.18] | 0.00 | 37.91 | 35.62 | 40.27 | 0.00 | 23.54 | 24.96 |
| dashjs_bola | re-downloaded byte share | 0.2726 [0.2378, 0.3113] | 0.0000 | 0.3446 | 0.3348 | 0.3350 | 0.0000 | 0.3402 | 0.3462 |
| dashjs_bola | share of windows with a stall | 0.5641 [0.4701, 0.6496] | 0.2906 | 0.3162 | 0.3077 | 0.5983* | 0.1624 | 0.1795 | 0.4359 |
| dashjs_bola | rebuffer ratio (mean) | 0.0122 [0.0065, 0.0207] | 0.0061 | 0.0063 | 0.0070* | 0.0089* | 0.0053 | 0.0054 | 0.0068* |
| dashjs_bola | stalls / session (mean) | 1.38 [0.79, 2.39] | 0.74 | 0.77 | 0.77 | 1.26* | 0.62 | 0.64 | 0.92* |
| released_robustmpc | re-downloads / session | 25.45 [23.83, 27.00] | 0.00 | 23.70 | 23.90* | 21.77 |  |  |  |
| released_robustmpc | re-downloaded byte share | 0.3341 [0.3098, 0.3578] | 0.0000 | 0.3471* | 0.3503* | 0.3254* |  |  |  |
| released_robustmpc | share of windows with a stall | 0.8291 [0.7607, 0.8974] | 0.0769 | 0.8376* | 0.8462* | 0.8632* |  |  |  |
| released_robustmpc | rebuffer ratio (mean) | 0.0418 [0.0329, 0.0516] | 0.0060 | 0.0420* | 0.0440* | 0.0474* |  |  |  |
| released_robustmpc | stalls / session (mean) | 3.29 [2.62, 4.22] | 0.52 | 3.14* | 3.16* | 3.60* |  |  |  |
| released_fugu | re-downloads / session | 11.59 [10.72, 12.45] | 0.00 | 11.18* | 11.11* | 9.61 |  |  |  |
| released_fugu | re-downloaded byte share | 0.1777 [0.1550, 0.2033] | 0.0000 | 0.1807* | 0.1801* | 0.1614* |  |  |  |
| released_fugu | share of windows with a stall | 0.8621 [0.7931, 0.9224] | 0.7069 | 0.8707* | 0.8707* | 0.8707* |  |  |  |
| released_fugu | rebuffer ratio (mean) | 0.0646 [0.0552, 0.0745] | 0.0141 | 0.0556* | 0.0575* | 0.0663* |  |  |  |
| released_fugu | stalls / session (mean) | 6.37 [5.57, 7.27] | 1.53 | 5.63* | 5.35 | 6.91* |  |  |  |
| ml | re-downloads / session | 15.09 [13.71, 16.42] | 0.00 | 13.99* | 14.36* | 13.28 |  |  |  |
| ml | re-downloaded byte share | 0.2378 [0.2026, 0.2749] | 0.0000 | 0.2442* | 0.2516* | 0.2436* |  |  |  |
| ml | share of windows with a stall | 0.8376 [0.7692, 0.8974] | 0.0769 | 0.7521 | 0.7350 | 0.7692* |  |  |  |
| ml | rebuffer ratio (mean) | 0.0296 [0.0228, 0.0381] | 0.0051 | 0.0243* | 0.0214 | 0.0248* |  |  |  |
| ml | stalls / session (mean) | 2.62 [2.01, 3.54] | 0.50 | 1.99 | 1.68 | 2.19* |  |  |  |

## slow_pilot windows (n=10)

| arm | metric | browser [CI] | sim14 | sim15 | sim15 +10ms | sim15 +qc 0.36 s | 4.7.4 port: sim14 | sim15 | sim15 +qc 0.36 s |
|---|---|---|---|---|---|---|---|---|---|
| dashjs_throughput | re-downloads / session | 18.10 [15.40, 20.50] | 0.00 | 8.60 | 6.70 | 6.40 | 0.00 | 12.60 | 12.20 |
| dashjs_throughput | re-downloaded byte share | 0.3081 [0.2360, 0.3781] | 0.0000 | 0.1733 | 0.1347 | 0.1172 | 0.0000 | 0.2060 | 0.2161 |
| dashjs_throughput | share of windows with a stall | 0.4000 [0.1000, 0.7000] | 0.1000* | 0.5000* | 0.4000* | 0.8000 | 0.1000* | 0.1000* | 0.6000* |
| dashjs_throughput | rebuffer ratio (mean) | 0.0068 [0.0001, 0.0139] | 0.0000 | 0.0015* | 0.0015* | 0.0049* | 0.0000 | 0.0000 | 0.0014* |
| dashjs_throughput | stalls / session (mean) | 0.70 [0.10, 1.40] | 0.10* | 0.60* | 0.40* | 1.70 | 0.10* | 0.10* | 0.70* |
| dashjs_bola | re-downloads / session | 20.40 [16.40, 23.30] | 0.00 | 40.20 | 35.50 | 30.10 | 0.00 | 17.90* | 21.30* |
| dashjs_bola | re-downloaded byte share | 0.3480 [0.2826, 0.4133] | 0.0000 | 0.2686 | 0.2855* | 0.1721 | 0.0000 | 0.2336 | 0.3294* |
| dashjs_bola | share of windows with a stall | 0.4000 [0.1000, 0.7000] | 0.2000* | 0.5000* | 0.4000* | 0.8000 | 0.1000* | 0.1000* | 0.3000* |
| dashjs_bola | rebuffer ratio (mean) | 0.0020 [0.0002, 0.0045] | 0.0006* | 0.0008* | 0.0016* | 0.0057 | 0.0000 | 0.0000 | 0.0007* |
| dashjs_bola | stalls / session (mean) | 0.60 [0.10, 1.20] | 0.20* | 0.50* | 0.40* | 1.40 | 0.10* | 0.10* | 0.30* |
| released_robustmpc | re-downloads / session | 24.70 [22.50, 27.30] | 0.00 | 24.30* | 23.90* | 23.50* |  |  |  |
| released_robustmpc | re-downloaded byte share | 0.3621 [0.3234, 0.4180] | 0.0000 | 0.3897* | 0.3916* | 0.3806* |  |  |  |
| released_robustmpc | share of windows with a stall | 0.7000 [0.4000, 1.0000] | 0.0000 | 0.9000* | 1.0000* | 1.0000* |  |  |  |
| released_robustmpc | rebuffer ratio (mean) | 0.0323 [0.0161, 0.0510] | 0.0000 | 0.0419* | 0.0443* | 0.0416* |  |  |  |
| released_robustmpc | stalls / session (mean) | 3.10 [1.70, 4.50] | 0.00 | 3.00* | 3.10* | 4.30* |  |  |  |
| released_fugu | re-downloads / session | 15.00 [14.00, 16.00] | 0.00 | 12.60 | 12.70 | 10.90 |  |  |  |
| released_fugu | re-downloaded byte share | 0.2494 [0.2284, 0.2708] | 0.0000 | 0.2107 | 0.2206 | 0.1984 |  |  |  |
| released_fugu | share of windows with a stall | 1.0000 [1.0000, 1.0000] | 0.6000 | 0.9000 | 0.9000 | 0.9000 |  |  |  |
| released_fugu | rebuffer ratio (mean) | 0.0685 [0.0470, 0.0901] | 0.0068 | 0.0439 | 0.0627* | 0.0712* |  |  |  |
| released_fugu | stalls / session (mean) | 9.50 [6.50, 12.40] | 0.90 | 5.10 | 6.70* | 9.10* |  |  |  |
| ml | re-downloads / session | 30.70 [26.20, 33.90] | 0.00 | 13.80 | 13.60 | 12.60 |  |  |  |
| ml | re-downloaded byte share | 0.5303 [0.4812, 0.5906] | 0.0000 | 0.2425 | 0.2520 | 0.2391 |  |  |  |
| ml | share of windows with a stall | 0.4000 [0.1000, 0.7000] | 0.0000 | 0.8000 | 0.9000 | 0.9000 |  |  |  |
| ml | rebuffer ratio (mean) | 0.0116 [0.0010, 0.0264] | 0.0000 | 0.0233* | 0.0220* | 0.0226* |  |  |  |
| ml | stalls / session (mean) | 0.50 [0.10, 0.90] | 0.00 | 1.40 | 1.40 | 1.50 |  |  |  |
