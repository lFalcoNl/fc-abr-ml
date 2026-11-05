# Audit round 1: W3 result (SEL 1200 windows x 5 ML seeds, V4 on-screen rule, fixed-port BOLA, recording-clustered bootstrap)

Base after accepted fixes: srch_abm + rq_mode bins x1 (V3).  Pick: **srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2** (ML abandonment off + srch continuation jumps up to +-2 rungs).
Selection: max min z over the 6 Fugu/BOLA tests (owner 02:00Z) with the E1 kill rule (raw BOLA rebuffer not worse than the base by > 0.0005).

## 5-seed table (MS_ms1.md)
| cell | 12 pass raw/sym | 6 z raw (BOLA Yin,reb,VMAF; Fugu Yin,reb,VMAF) | 6 z sym | min6 raw/sym | VMAF vs Fugu | reb vs BOLA raw/sym | d VMAF pooled | d VMAF slow | d reb pooled | d reb slow | d Yin pooled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BASE  | 10/11 | 14.91, 1.03, 21.77, 3.91, 22.30, -13.41 | 15.22, 3.08, 21.77, 3.85, 22.71, -13.41 | -13.41/-13.41 | -1.146 [-1.320,-0.985] | +0.0004/+0.0013 |  |  |  |  |  |
| BASE_abrnever_j2 | 10/10 | 17.35, 0.07, 23.44, 4.82, 22.65, -7.39 | 17.51, 1.90, 23.44, 4.80, 22.68, -7.39 | -7.39/-7.39 | -0.434 [-0.557,-0.327] | +0.0000/+0.0009 | +0.712 [+0.598,+0.834] | +1.345 [+1.130,+1.577] | +0.0003 [-0.0001,+0.0007] | +0.0007 [-0.0001,+0.0015] | +83.2 [+67.8,+99.9] |
| BASE_abrnever_l80 | 10/11 | 17.56, 0.43, 22.95, 4.64, 22.82, -9.45 | 17.80, 2.25, 22.95, 4.61, 22.51, -9.45 | -9.45/-9.45 | -0.599 [-0.732,-0.484] | +0.0002/+0.0011 | +0.547 [+0.429,+0.670] | +0.993 [+0.779,+1.217] | +0.0002 [-0.0002,+0.0006] | +0.0004 [-0.0005,+0.0013] | +68.3 [+55.8,+82.0] |
| BASE_abrnever_j2_l80 | 10/11 | 17.55, 1.07, 23.02, 4.73, 22.55, -9.24 | 17.70, 2.88, 23.02, 4.70, 22.79, -9.24 | -9.24/-9.24 | -0.600 [-0.734,-0.479] | +0.0004/+0.0013 | +0.546 [+0.430,+0.665] | +1.020 [+0.799,+1.245] | -0.0000 [-0.0005,+0.0004] | -0.0000 [-0.0009,+0.0008] | +75.3 [+60.1,+91.4] |

## Pick on all 12 tests (z, raw | sym): 10/12 | 10/12
Thr Yin 15.51 | 15.34, Thr reb 3.72 | 3.24, Thr VMAF 17.62; BOLA Yin 17.35 | 17.51, **BOLA reb 0.07 | 1.90 (fail)**, BOLA VMAF 23.44; RobustMPC Yin 32.87, reb 20.72, VMAF 17.60;
Fugu Yin 4.82 | 4.80, Fugu reb 22.65, **Fugu VMAF -7.39 (fail)**.  VMAF vs Fugu -0.434 [-0.557, -0.327] (base -1.146).

## Audit items (round 1)
| item | result | status |
|---|---|---|
| V1 BOLA port | slow VMAF sim-browser -7.31 -> +0.32 [-0.40,+1.04]; teacher-forced rung agreement 92.7% slow; closed-loop 51.6% slow (control 61.4%) | fixed (Opts bola_fix), used for every table |
| V2 symmetric calibration | ratios Thr 1.10, BOLA(fixed) 1.33, RMPC 0.875, Fugu 0.972, ML 1.142 (sw15's; srch has no browser rows) | applied (sym columns) |
| V3 W4b-copied rq flag | bins x1 vs cond VMAF -0.015 [-0.10,+0.07] (x0.7/x1.3 n.s.); 'all' -0.21 | accepted: rq_mode bins x1 |
| V4 on-screen rule | W1 d0d4b21e primary (>= 0.33 s lead) adopted; tw/strict/lastdl sensitivities | applied |
| V5 browser decider | W1 | open (W1) |
| E1 abandonment | never +0.75 VMAF (+1.41 slow), reb +0.0009 (fails kill alone); planner-owned = never; floor2 +0.62 | accepted with j2: never + j2 |
| E2 burst-aware | fade scenario: rebuffer -0.0018 but VMAF -0.37 (dominated by lam); svc_redecide: W1 confirmed dash.js keeps replacing at the lower rung (not built) | fade killed; j2 kept (part of the pick) |
| E3 scenario/risk | lam 80/160 with never: +0.57/+0.42 VMAF, rebuffer better; never+j2+l80 +0.55, rebuffer 0.0000 | not picked (lower min6); tree/alpha/P10..P90 not run this round |
| E4 forecaster | F1 TCN/GRU: offline slow pinball -44%, inside srch VMAF -0.62/-0.52 (killed); fc_net V1/V2 not run | killed this round |
| E5 recovery/terminal value | not run this round | open |
