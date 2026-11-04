# Oracle feasibility bound (R14 W3 owner brief gate 1, LEDGER 0ae41b14), SEL only

Code: oracle_a.py / run_a.py (A), sim_b.py / search_b.py / run_b.py (B), test_sim_b.py, test_oracle_b.py, score_oracle.py; rows in runs/ (append-only jsonl, cand15 row format);
numbers in ORACLE.json.  sim15 physics throughout (replacement ON, abandon block ON, qc 0.36, dash.js 4.7.4 port for dashjs_* arms).  Comparators raw and browser-calibrated
(score_screen ratios).  Pooled = 0.5 slow + 0.5 normal.  Gate columns are distances to each condition (+ = satisfied, X = violated).

## Verdict (gate applied literally)
* **Oracle A (forecast oracle, all 1200 SEL windows): INFEASIBLE.**  No cell passes.  Best slow VMAF 86.76 (sw48, bitrate utility) vs the target 89.29 (Fugu 88.79 + 0.5): short by 2.53.
  Slow rebuffer 0.0054 (<= 0.0093 ok), normal VMAF 96.97 (>= 96.74 ok), pooled Yin 3478 (> 3177 ok).  Only the VMAF-on-slow condition fails, in every cell (shortfall 2.5 to 2.8).
  A's frontier is essentially the current best SEL cells'(slow VMAF 86.1 to 86.8) with lower stall: perfect capacity knowledge inside this planner/DP/stall model does NOT close the VMAF gap.
* **Oracle B (search oracle on the 150+150 seed-15100 subset): FEASIBLE** at lambda 40, 80, 160 for all three search settings (H6 greedy as specified, H6 beam 4, H10 beam 4);
  lambda 5, 10, 20 fail the rebuffer condition (rebuffer 0.065/0.030/0.015 for H6 greedy; lam 20 misses by 0.004, 0.002, 0.001 for H6b1, H6b4, H10b4).
  Closest/best cell oB_H6b1_lam40: slow VMAF 89.38 (target 88.11, +1.27), slow rebuffer 0.0077 (<= 0.0109, +0.0031 margin... see distances in the table), normal VMAF 97.91 (>= 96.79, +1.11),
  pooled Yin 3657 (> 3130, +527).  H6b4/H10b4 lam40: slow VMAF 89.99/90.00 (+1.88/+1.89), rebuffer 0.0074/0.0069.  Subset comparators: Fugu slow VMAF 87.61, BOLA slow rebuffer 0.0072 raw / 0.0129 calibrated.
* Reference SEL cells on the same windows fail only the slow-VMAF condition (by 2.6 to 3.2 on the subset; by 2.5 to 3.2 on all windows; c0.5_..._vu1_nr04_ct also misses rebuffer by 0.001 on the subset).
* Gap attribution hint (not asked for as a verdict, from the numbers): A - best SEL cell is small (slow VMAF +0.0 to +0.6, stall lower), B - A is large (about +2.6 slow VMAF on the subset at similar or lower stall;
  A on the same subset is in the last table).  So the headroom is in what the decision rule does with a perfect view (planner objective/DP and use of the fastSwitch re-download), not in the capacity forecast alone.

## Timing
Oracle A: 0.7 s per window-cell (3 procs, 10 cells x 1200 windows, about 48 min wall).  Oracle B: immutable-state port of the sim15 loop; H=6 greedy about 0.1 to 0.4 s per
window-lambda session, so no reduction of H or beam was needed (spec H=6 greedy run in minutes; H6 beam 4 and H10 beam 4 added as stronger-search sensitivity, about 1 h on 1 core).

## Checks
* test_sim_b.py: 36/36 scripted random-rung sessions (SEL windows, with replacements 858 and abandonments 67) bit-identical to sim15._simulate15 on rungs, per-segment stalls, startup, buffers, download times, wrapped time, capped downloads, abandons.
* test_oracle_b.py: cloned state (deep copy) advanced with the actual choice reproduces the real next step bit for bit (1200/1200 decisions); the oracle's chosen rung sequences replayed through the genuine sim15 loop with a scripted policy reproduce the oracle session exactly (24/24).

## Definitions and caveats
* A: cand15 F1 cell f1_c1_Fnone_sw0.75 (credit 1, no floor, qc 0.36, switch_weight 0.75), utility bitrate (vu 0) or VMAF (vu 1); stall_weight and stall_weight_after set to the swept value; forecaster output replaced by the true
  cumulative capacity curve from the decision time (every quantile row identical, rate over each horizon = delivered kbit / grid time under sim15's wrap-around trace physics, no RTT in the curve), TTP mixing off (ttp_mix 0).
  Still the planner's DP, stall classifier / chance filter / max_dl filter (fed by the true path or by history), F1 burst model and the ML's learned abandonment rule: a forecast-only bound, not a clairvoyant optimum.
* B: at every new-segment decision (including segment 0) each of the 8 rungs is tried, the exact state is advanced (replacement, quality-change dead time, abandonment), then H more segments are rolled out with each continuation among {hold, -1, +1}
  of the last delivered rung by cumulative objective (beam 1 = greedy, ties -> hold); J = sum over unplayed segments of VMAF[final rung] (replacements that land in time count) - lambda x (stall s + startup delay s); the first rung with max J is played (ties -> lower).
  No terminal value.  A greedy-rollout lower bound of the true clairvoyant optimum.  Abandonment = the player rule A1 with physics v5 (penalized, 0.5), not the ML's learned rule; svc semantics (one consultation per new segment, re-downloads never abandoned).
  Startup delay is charged like stall in J (Yin charges it equally).  The oracle exploits fastSwitch (e.g. fetching a low rung, then up-switching so buffered segments are re-downloaded at higher quality), which sim15 permits and which costs bandwidth the objective does not price.
* Selection of the B subset: numpy default_rng(15100), choice(sorted slow ids, 150) then choice(sorted normal ids, 150) from lists/sel.json (lists/subB.json).
* These are simulator numbers; the oracle's lead over Fugu/BOLA says what the sim15 model allows, not what the browser would give.  Gate comparisons are per-cell means without confidence intervals.

## Tables
### Oracle A (forecast oracle), all SEL windows (1200 windows: 600 slow + 600 normal)

| arm | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin (bitrate) | pooled Yin (VMAF) | gate: VMAF-slow / rebuf-slow / VMAF-normal / Yin (distance, + = pass) |
|---|---|---|---|---|---|---|---|
| dashjs_throughput (raw) | 84.52 | 0.0125 | 96.74 | 0.00026 | 3181.0 | 84.84 |  |
| dashjs_throughput (browser-cal) | 84.52 | 0.0137 | 96.74 | 0.00026 | 3176.7 | 84.70 |  |
| dashjs_bola (raw) | 74.71 | 0.0063 | 95.90 | 0.00012 | 2608.9 | 78.86 |  |
| dashjs_bola (browser-cal) | 74.71 | 0.0113 | 95.90 | 0.00012 | 2590.2 | 78.23 |  |
| released_robustmpc (raw) | 84.77 | 0.0479 | 95.79 | 0.00083 | 2973.7 | 80.45 |  |
| released_robustmpc (browser-cal) | 84.77 | 0.0419 | 95.79 | 0.00083 | 2994.1 | 81.13 |  |
| released_fugu (raw) | 88.79 | 0.0857 | 96.25 | 0.00136 | 3109.4 | 77.63 |  |
| released_fugu (browser-cal) | 88.79 | 0.0833 | 96.25 | 0.00136 | 3118.3 | 77.93 |  |
| ref f1_c1_Fnone_sw0.75 | 86.10 | 0.0059 | 97.08 | 0.00011 | 3264.6 | 87.28 | -3.189 X / +0.003 / +0.343 / +87.9 |
| ref f1_c1_Fnone_sw0.75_fs0.5 | 86.46 | 0.0100 | 97.07 | 0.00012 | 3348.5 | 86.78 | -2.831 X / -0.001 X / +0.327 / +171.8 |
| ref c0.4_gnone_q0 | 86.50 | 0.0092 | 97.02 | 0.00022 | 3344.5 | 86.85 | -2.789 X / +0.000 / +0.283 / +167.8 |
| ref c0.5_gnone_q0_vu1_nr04_ct | 86.83 | 0.0090 | 97.08 | 0.00004 | 3231.1 | 87.12 | -2.457 X / +0.000 / +0.343 / +54.4 |
| oA_sw24_vu0 | 86.72 | 0.0054 | 96.98 | 0.00001 | 3475.5 | 87.30 | -2.567 X / +0.004 / +0.238 / +298.9 |
| oA_sw48_vu0 **closest** | 86.76 | 0.0054 | 96.97 | 0.00001 | 3477.8 | 87.33 | -2.529 X / +0.004 / +0.235 / +301.2 |
| oA_sw96_vu0 | 86.74 | 0.0055 | 96.98 | 0.00001 | 3477.0 | 87.31 | -2.550 X / +0.004 / +0.235 / +300.3 |
| oA_sw192_vu0 | 86.74 | 0.0054 | 96.95 | 0.00002 | 3475.7 | 87.30 | -2.545 X / +0.004 / +0.213 / +299.1 |
| oA_sw384_vu0 | 86.70 | 0.0055 | 96.94 | 0.00002 | 3474.1 | 87.26 | -2.591 X / +0.004 / +0.203 / +297.4 |
| oA_sw24_vu1 | 86.50 | 0.0055 | 97.02 | 0.00002 | 3470.5 | 87.13 | -2.785 X / +0.004 / +0.283 / +293.8 |
| oA_sw48_vu1 | 86.51 | 0.0054 | 97.02 | 0.00002 | 3470.1 | 87.14 | -2.780 X / +0.004 / +0.283 / +293.4 |
| oA_sw96_vu1 | 86.51 | 0.0053 | 97.02 | 0.00002 | 3470.1 | 87.15 | -2.774 X / +0.004 / +0.283 / +293.4 |
| oA_sw192_vu1 | 86.49 | 0.0054 | 97.02 | 0.00002 | 3468.9 | 87.13 | -2.797 X / +0.004 / +0.283 / +292.2 |
| oA_sw384_vu1 | 86.52 | 0.0054 | 97.02 | 0.00002 | 3469.3 | 87.15 | -2.768 X / +0.004 / +0.283 / +292.6 |

Gate targets on these windows: slow VMAF >= 89.29 (Fugu + 0.5); slow rebuffer <= 0.0093 (BOLA browser-cal - 0.002); normal VMAF >= 96.74 (dashjs_throughput); pooled Yin > 3176.7 (dashjs_throughput, calibrated).

### Oracle B (H6b1), subset 150 slow + 150 normal (seed 15100) (300 windows: 150 slow + 150 normal)

| arm | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin (bitrate) | pooled Yin (VMAF) | gate: VMAF-slow / rebuf-slow / VMAF-normal / Yin (distance, + = pass) |
|---|---|---|---|---|---|---|---|
| dashjs_throughput (raw) | 83.39 | 0.0135 | 96.79 | 0.00011 | 3134.7 | 84.16 |  |
| dashjs_throughput (browser-cal) | 83.39 | 0.0149 | 96.79 | 0.00011 | 3129.9 | 83.99 |  |
| dashjs_bola (raw) | 74.45 | 0.0072 | 96.10 | 0.00004 | 2608.3 | 78.85 |  |
| dashjs_bola (browser-cal) | 74.45 | 0.0129 | 96.10 | 0.00004 | 2585.6 | 78.10 |  |
| released_robustmpc (raw) | 83.58 | 0.0471 | 95.75 | 0.00101 | 2924.6 | 79.86 |  |
| released_robustmpc (browser-cal) | 83.58 | 0.0412 | 95.75 | 0.00101 | 2944.5 | 80.53 |  |
| released_fugu (raw) | 87.61 | 0.0857 | 96.24 | 0.00192 | 3064.0 | 77.65 |  |
| released_fugu (browser-cal) | 87.61 | 0.0833 | 96.24 | 0.00192 | 3072.2 | 77.92 |  |
| ref f1_c1_Fnone_sw0.75 | 84.88 | 0.0086 | 96.92 | 0.00004 | 3181.9 | 86.10 | -3.228 X / +0.002 / +0.129 / +52.0 |
| ref f1_c1_Fnone_sw0.75_fs0.5 | 85.27 | 0.0102 | 96.94 | 0.00008 | 3277.8 | 85.98 | -2.846 X / +0.001 / +0.145 / +148.0 |
| ref c0.4_gnone_q0 | 85.16 | 0.0103 | 96.89 | 0.00030 | 3274.4 | 85.83 | -2.949 X / +0.001 / +0.092 / +144.6 |
| ref c0.5_gnone_q0_vu1_nr04_ct | 85.53 | 0.0119 | 96.98 | 0.00004 | 3155.1 | 85.90 | -2.581 X / -0.001 X / +0.187 / +25.2 |
| oB_H6b1_lam5 | 91.18 | 0.0650 | 97.99 | 0.00085 | 3611.9 | 82.39 | +3.069 / -0.054 X / +1.192 / +482.0 |
| oB_H6b1_lam10 | 90.59 | 0.0299 | 97.97 | 0.00013 | 3662.7 | 86.70 | +2.476 / -0.019 X / +1.176 / +532.8 |
| oB_H6b1_lam20 | 89.98 | 0.0149 | 97.95 | 0.00003 | 3656.4 | 88.39 | +1.867 / -0.004 X / +1.156 / +526.6 |
| oB_H6b1_lam40 **closest** | 89.38 | 0.0077 | 97.91 | 0.00003 | 3656.6 | 89.26 | +1.271 / +0.003 / +1.113 / +526.7 |
| oB_H6b1_lam80 | 88.78 | 0.0055 | 97.84 | 0.00000 | 3635.2 | 89.30 | +0.670 / +0.005 / +1.045 / +505.3 |
| oB_H6b1_lam160 | 88.55 | 0.0049 | 97.73 | 0.00000 | 3624.2 | 89.28 | +0.442 / +0.006 / +0.936 / +494.4 |

Gate targets on these windows: slow VMAF >= 88.11 (Fugu + 0.5); slow rebuffer <= 0.0109 (BOLA browser-cal - 0.002); normal VMAF >= 96.79 (dashjs_throughput); pooled Yin > 3129.9 (dashjs_throughput, calibrated).

### Oracle B (H6b4), subset 150 slow + 150 normal (seed 15100) (300 windows: 150 slow + 150 normal)

| arm | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin (bitrate) | pooled Yin (VMAF) | gate: VMAF-slow / rebuf-slow / VMAF-normal / Yin (distance, + = pass) |
|---|---|---|---|---|---|---|---|
| dashjs_throughput (raw) | 83.39 | 0.0135 | 96.79 | 0.00011 | 3134.7 | 84.16 |  |
| dashjs_throughput (browser-cal) | 83.39 | 0.0149 | 96.79 | 0.00011 | 3129.9 | 83.99 |  |
| dashjs_bola (raw) | 74.45 | 0.0072 | 96.10 | 0.00004 | 2608.3 | 78.85 |  |
| dashjs_bola (browser-cal) | 74.45 | 0.0129 | 96.10 | 0.00004 | 2585.6 | 78.10 |  |
| released_robustmpc (raw) | 83.58 | 0.0471 | 95.75 | 0.00101 | 2924.6 | 79.86 |  |
| released_robustmpc (browser-cal) | 83.58 | 0.0412 | 95.75 | 0.00101 | 2944.5 | 80.53 |  |
| released_fugu (raw) | 87.61 | 0.0857 | 96.24 | 0.00192 | 3064.0 | 77.65 |  |
| released_fugu (browser-cal) | 87.61 | 0.0833 | 96.24 | 0.00192 | 3072.2 | 77.92 |  |
| ref f1_c1_Fnone_sw0.75 | 84.88 | 0.0086 | 96.92 | 0.00004 | 3181.9 | 86.10 | -3.228 X / +0.002 / +0.129 / +52.0 |
| ref f1_c1_Fnone_sw0.75_fs0.5 | 85.27 | 0.0102 | 96.94 | 0.00008 | 3277.8 | 85.98 | -2.846 X / +0.001 / +0.145 / +148.0 |
| ref c0.4_gnone_q0 | 85.16 | 0.0103 | 96.89 | 0.00030 | 3274.4 | 85.83 | -2.949 X / +0.001 / +0.092 / +144.6 |
| ref c0.5_gnone_q0_vu1_nr04_ct | 85.53 | 0.0119 | 96.98 | 0.00004 | 3155.1 | 85.90 | -2.581 X / -0.001 X / +0.187 / +25.2 |
| oB_H6b4_lam5 | 91.53 | 0.0555 | 97.99 | 0.00076 | 3680.2 | 83.88 | +3.422 / -0.045 X / +1.193 / +550.4 |
| oB_H6b4_lam10 | 91.04 | 0.0271 | 97.97 | 0.00009 | 3732.1 | 87.37 | +2.929 / -0.016 X / +1.180 / +602.2 |
| oB_H6b4_lam20 | 90.53 | 0.0129 | 97.96 | 0.00002 | 3747.8 | 89.07 | +2.419 / -0.002 X / +1.162 / +618.0 |
| oB_H6b4_lam40 **closest** | 89.99 | 0.0074 | 97.92 | 0.00002 | 3743.9 | 89.77 | +1.881 / +0.004 / +1.121 / +614.1 |
| oB_H6b4_lam80 | 89.59 | 0.0052 | 97.85 | 0.00001 | 3730.9 | 89.97 | +1.476 / +0.006 / +1.052 / +601.0 |
| oB_H6b4_lam160 | 89.32 | 0.0047 | 97.74 | 0.00000 | 3709.3 | 89.89 | +1.203 / +0.006 / +0.942 / +579.5 |

Gate targets on these windows: slow VMAF >= 88.11 (Fugu + 0.5); slow rebuffer <= 0.0109 (BOLA browser-cal - 0.002); normal VMAF >= 96.79 (dashjs_throughput); pooled Yin > 3129.9 (dashjs_throughput, calibrated).

### Oracle B (H10b4), subset 150 slow + 150 normal (seed 15100) (300 windows: 150 slow + 150 normal)

| arm | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin (bitrate) | pooled Yin (VMAF) | gate: VMAF-slow / rebuf-slow / VMAF-normal / Yin (distance, + = pass) |
|---|---|---|---|---|---|---|---|
| dashjs_throughput (raw) | 83.39 | 0.0135 | 96.79 | 0.00011 | 3134.7 | 84.16 |  |
| dashjs_throughput (browser-cal) | 83.39 | 0.0149 | 96.79 | 0.00011 | 3129.9 | 83.99 |  |
| dashjs_bola (raw) | 74.45 | 0.0072 | 96.10 | 0.00004 | 2608.3 | 78.85 |  |
| dashjs_bola (browser-cal) | 74.45 | 0.0129 | 96.10 | 0.00004 | 2585.6 | 78.10 |  |
| released_robustmpc (raw) | 83.58 | 0.0471 | 95.75 | 0.00101 | 2924.6 | 79.86 |  |
| released_robustmpc (browser-cal) | 83.58 | 0.0412 | 95.75 | 0.00101 | 2944.5 | 80.53 |  |
| released_fugu (raw) | 87.61 | 0.0857 | 96.24 | 0.00192 | 3064.0 | 77.65 |  |
| released_fugu (browser-cal) | 87.61 | 0.0833 | 96.24 | 0.00192 | 3072.2 | 77.92 |  |
| ref f1_c1_Fnone_sw0.75 | 84.88 | 0.0086 | 96.92 | 0.00004 | 3181.9 | 86.10 | -3.228 X / +0.002 / +0.129 / +52.0 |
| ref f1_c1_Fnone_sw0.75_fs0.5 | 85.27 | 0.0102 | 96.94 | 0.00008 | 3277.8 | 85.98 | -2.846 X / +0.001 / +0.145 / +148.0 |
| ref c0.4_gnone_q0 | 85.16 | 0.0103 | 96.89 | 0.00030 | 3274.4 | 85.83 | -2.949 X / +0.001 / +0.092 / +144.6 |
| ref c0.5_gnone_q0_vu1_nr04_ct | 85.53 | 0.0119 | 96.98 | 0.00004 | 3155.1 | 85.90 | -2.581 X / -0.001 X / +0.187 / +25.2 |
| oB_H10b4_lam5 | 91.62 | 0.0571 | 97.99 | 0.00091 | 3682.4 | 83.60 | +3.503 / -0.046 X / +1.196 / +552.5 |
| oB_H10b4_lam10 | 90.99 | 0.0244 | 97.97 | 0.00010 | 3743.4 | 87.71 | +2.880 / -0.014 X / +1.180 / +613.5 |
| oB_H10b4_lam20 | 90.55 | 0.0119 | 97.96 | 0.00002 | 3754.3 | 89.23 | +2.434 / -0.001 X / +1.161 / +624.5 |
| oB_H10b4_lam40 **closest** | 90.00 | 0.0069 | 97.92 | 0.00002 | 3749.8 | 89.82 | +1.892 / +0.004 / +1.123 / +619.9 |
| oB_H10b4_lam80 | 89.61 | 0.0052 | 97.85 | 0.00002 | 3727.7 | 89.96 | +1.493 / +0.006 / +1.055 / +597.8 |
| oB_H10b4_lam160 | 89.30 | 0.0047 | 97.74 | 0.00000 | 3713.9 | 89.90 | +1.185 / +0.006 / +0.943 / +584.1 |

Gate targets on these windows: slow VMAF >= 88.11 (Fugu + 0.5); slow rebuffer <= 0.0109 (BOLA browser-cal - 0.002); normal VMAF >= 96.79 (dashjs_throughput); pooled Yin > 3129.9 (dashjs_throughput, calibrated).

### Oracle A on the B subset (for comparison) (300 windows: 150 slow + 150 normal)

| arm | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin (bitrate) | pooled Yin (VMAF) | gate: VMAF-slow / rebuf-slow / VMAF-normal / Yin (distance, + = pass) |
|---|---|---|---|---|---|---|---|
| dashjs_throughput (raw) | 83.39 | 0.0135 | 96.79 | 0.00011 | 3134.7 | 84.16 |  |
| dashjs_throughput (browser-cal) | 83.39 | 0.0149 | 96.79 | 0.00011 | 3129.9 | 83.99 |  |
| dashjs_bola (raw) | 74.45 | 0.0072 | 96.10 | 0.00004 | 2608.3 | 78.85 |  |
| dashjs_bola (browser-cal) | 74.45 | 0.0129 | 96.10 | 0.00004 | 2585.6 | 78.10 |  |
| released_robustmpc (raw) | 83.58 | 0.0471 | 95.75 | 0.00101 | 2924.6 | 79.86 |  |
| released_robustmpc (browser-cal) | 83.58 | 0.0412 | 95.75 | 0.00101 | 2944.5 | 80.53 |  |
| released_fugu (raw) | 87.61 | 0.0857 | 96.24 | 0.00192 | 3064.0 | 77.65 |  |
| released_fugu (browser-cal) | 87.61 | 0.0833 | 96.24 | 0.00192 | 3072.2 | 77.92 |  |
| ref f1_c1_Fnone_sw0.75 | 84.88 | 0.0086 | 96.92 | 0.00004 | 3181.9 | 86.10 | -3.228 X / +0.002 / +0.129 / +52.0 |
| ref f1_c1_Fnone_sw0.75_fs0.5 | 85.27 | 0.0102 | 96.94 | 0.00008 | 3277.8 | 85.98 | -2.846 X / +0.001 / +0.145 / +148.0 |
| ref c0.4_gnone_q0 | 85.16 | 0.0103 | 96.89 | 0.00030 | 3274.4 | 85.83 | -2.949 X / +0.001 / +0.092 / +144.6 |
| ref c0.5_gnone_q0_vu1_nr04_ct | 85.53 | 0.0119 | 96.98 | 0.00004 | 3155.1 | 85.90 | -2.581 X / -0.001 X / +0.187 / +25.2 |
| oA_sw192_vu0 | 85.74 | 0.0057 | 96.72 | 0.00003 | 3404.9 | 86.42 | -2.370 X / +0.005 / -0.077 X / +275.0 |
| oA_sw192_vu1 | 84.87 | 0.0078 | 96.77 | 0.00003 | 3381.4 | 85.66 | -3.245 X / +0.003 / -0.020 X / +251.5 |
| oA_sw24_vu0 **closest** | 85.80 | 0.0059 | 96.78 | 0.00004 | 3410.3 | 86.48 | -2.315 X / +0.005 / -0.010 X / +280.4 |
| oA_sw24_vu1 | 84.96 | 0.0078 | 96.77 | 0.00003 | 3386.7 | 85.73 | -3.148 X / +0.003 / -0.020 X / +256.8 |
| oA_sw384_vu0 | 85.73 | 0.0057 | 96.67 | 0.00003 | 3400.7 | 86.38 | -2.387 X / +0.005 / -0.126 X / +270.8 |
| oA_sw384_vu1 | 84.90 | 0.0078 | 96.77 | 0.00003 | 3382.1 | 85.67 | -3.211 X / +0.003 / -0.020 X / +252.2 |
| oA_sw48_vu0 | 85.70 | 0.0059 | 96.78 | 0.00004 | 3405.9 | 86.42 | -2.413 X / +0.005 / -0.009 X / +276.1 |
| oA_sw48_vu1 | 84.83 | 0.0080 | 96.77 | 0.00003 | 3380.7 | 85.62 | -3.283 X / +0.003 / -0.020 X / +250.8 |
| oA_sw96_vu0 | 85.68 | 0.0060 | 96.79 | 0.00004 | 3406.2 | 86.40 | -2.429 X / +0.005 / -0.009 X / +276.4 |
| oA_sw96_vu1 | 84.87 | 0.0078 | 96.77 | 0.00003 | 3381.3 | 85.66 | -3.241 X / +0.003 / -0.020 X / +251.5 |

Gate targets on these windows: slow VMAF >= 88.11 (Fugu + 0.5); slow rebuffer <= 0.0109 (BOLA browser-cal - 0.002); normal VMAF >= 96.79 (dashjs_throughput); pooled Yin > 3129.9 (dashjs_throughput, calibrated).
