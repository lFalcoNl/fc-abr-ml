# Oracle B re-run under the fixed rules (LEDGER 50ef336b), SEL subset subB (150 slow + 150 normal, seed 15100). Development data only.

Code: run_b_fixed.py (stage 1), cand15/rescore_main.py (stage 2, unchanged), score_fixed.py (stage 3), boot_fixed.py, check_arrivals.py; rows runs/oBf_*.jsonl (300 rows per cell, cand15 v2 layout with copies/arrivals/playhead,
metrics main@53b0c107, on-screen time-weighted rule from W1's vendored onscreen_af6f45bc via sim15/score_main.py); numbers ORACLE_FIXED.json (+ BOOT_FIXED.json). oracle15's existing files are untouched.

## Verdict (gate applied literally): FEASIBLE, but only by a thin margin and only with the stronger search
* Gate: slow VMAF >= Fugu raw + 0.5 = 89.52; slow rebuffer <= BOLA calibrated - 0.002 = 0.0109; normal VMAF >= best comparator normal VMAF = 97.25 (Fugu); pooled Yin > every comparator (max 3674, dashjs_throughput calibrated).
* PRIMARY (segment 0 = rung 2, as every arm under the start rule): H6 beam 4 passes at lambda 40, 80 and 160 (slow VMAF 89.83 / 89.63 / 89.52). Best point H6b4 lambda 40: slow VMAF 89.83 (+0.31 over the target), slow rebuffer 0.0075
  (+0.0035 margin), normal VMAF 97.34 (+0.08), pooled Yin 4225 (+551). Thinnest passing point: H6b4 lambda 160, slow VMAF +0.002 over the target.
* H6 GREEDY (beam 1, the spec's first setting) FAILS the slow-VMAF condition at every lambda under the start-2 rule: 89.26 / 88.96 / 88.71 at lambda 40 / 80 / 160, short by 0.27 / 0.56 / 0.81 (closest: lambda 40, -0.27). Everything else passes.
* Free segment 0 (the oracle also picks rung 0 to 7 for segment 0, as the original oracle B did; not the rule): H6b4 lambda 40 passes by +0.49 (90.02), lambda 80 by +0.10; H6b4 lambda 160 and all greedy cells fail (greedy lambda 40 closest, -0.07).
* The only binding condition is slow VMAF. Rebuffer, normal VMAF and Yin pass in every cell (Yin by 437 to 643). Normal VMAF clears Fugu's by only +0.06 to +0.08 under start 2 (free segment 0 gives +0.5 to +0.7).
* Statistical caveat (150 slow windows, paired window bootstrap vs Fugu, 2000 resamples seed 15; the gate itself is per-cell means with no CI): VMAF advantage over Fugu in the slow stratum, required +0.5:
  H6b4 start-2 lambda 40: +0.81 [95% CI +0.27, +1.22], P(adv >= 0.5) 0.88; lambda 80: +0.61 [+0.07, +1.00], 0.68; lambda 160: +0.50 [-0.03, +0.89], 0.53; greedy lambda 40: +0.23 [-0.32, +0.64], 0.13.
  So "feasible" is a point-estimate statement that rests on beam 4, and the CI at the best cell does not clear the +0.5 bar (lower end +0.27).
* Context: the best ML anchor (srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2) on the same 300 windows: slow VMAF 86.16 (3.7 below the oracle best 89.83, 3.4 below the target), pooled Yin 3797 (oracle 4225).
  The oracle's headroom over Fugu is +0.8 VMAF at best, against the causal ML's present deficit of -2.9 to Fugu on this subset.

## Frontier table (on-screen time-weighted scoring, main@53b0c107, start rung 2 for comparators; d = distance to the gate condition, + = pass, X = violated; pooled = 0.5 slow + 0.5 normal)

### Oracle B, fixed rules, segment 0 = rung 2 (rule-consistent; PRIMARY)

| lambda | search | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin | d(slow VMAF) | d(slow rebuf) | d(normal VMAF) | d(Yin) | vs MPC slow VMAF | vs MPC pooled VMAF | vs Fugu Yin raw / cal | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 160 | H6b1 | 88.71 | 0.0051 | 97.32 | 0.00000 | 4111 | -0.81 X | +0.0058 | +0.06 | +437 | +3.17 | +1.69 | +851 / +832 | 1 fail |
| 40 | H6b1 | 89.26 | 0.0082 | 97.33 | 0.00005 | 4126 | -0.27 X | +0.0027 | +0.08 | +452 | +3.72 | +1.97 | +866 / +847 | 1 fail |
| 80 | H6b1 | 88.96 | 0.0056 | 97.33 | 0.00000 | 4125 | -0.56 X | +0.0053 | +0.07 | +452 | +3.42 | +1.82 | +865 / +847 | 1 fail |
| 160 | H6b4 | 89.52 | 0.0048 | 97.33 | 0.00000 | 4218 | +0.00 | +0.0061 | +0.08 | +544 | +3.99 | +2.11 | +957 / +939 | FEASIBLE |
| 40 | H6b4 | 89.83 | 0.0075 | 97.34 | 0.00002 | 4225 | +0.31 | +0.0035 | +0.08 | +551 | +4.29 | +2.26 | +965 / +947 | FEASIBLE |
| 80 | H6b4 | 89.63 | 0.0053 | 97.33 | 0.00001 | 4220 | +0.10 | +0.0056 | +0.08 | +547 | +4.09 | +2.16 | +960 / +942 | FEASIBLE |

### Oracle B, fixed rules, segment 0 chosen by the oracle (as the original oracle B)

| lambda | search | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | pooled Yin | d(slow VMAF) | d(slow rebuf) | d(normal VMAF) | d(Yin) | vs MPC slow VMAF | vs MPC pooled VMAF | vs Fugu Yin raw / cal | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 160 | H6b1 | 88.66 | 0.0049 | 97.73 | 0.00000 | 4186 | -0.87 X | +0.0060 | +0.48 | +513 | +3.12 | +1.87 | +926 / +908 | 1 fail |
| 40 | H6b1 | 89.45 | 0.0077 | 97.91 | 0.00003 | 4226 | -0.07 X | +0.0032 | +0.65 | +552 | +3.91 | +2.36 | +966 / +947 | 1 fail |
| 80 | H6b1 | 88.89 | 0.0055 | 97.84 | 0.00000 | 4199 | -0.63 X | +0.0054 | +0.59 | +525 | +3.35 | +2.04 | +938 / +920 | 1 fail |
| 160 | H6b4 | 89.36 | 0.0047 | 97.74 | 0.00000 | 4275 | -0.17 X | +0.0062 | +0.48 | +601 | +3.82 | +2.22 | +1015 / +997 | 1 fail |
| 40 | H6b4 | 90.02 | 0.0074 | 97.92 | 0.00002 | 4317 | +0.49 | +0.0035 | +0.66 | +643 | +4.48 | +2.64 | +1057 / +1039 | FEASIBLE |
| 80 | H6b4 | 89.62 | 0.0052 | 97.85 | 0.00001 | 4300 | +0.10 | +0.0057 | +0.59 | +626 | +4.08 | +2.41 | +1040 / +1022 | FEASIBLE |

### Comparators on the same 300 windows (start rung 2, on-screen time-weighted, main@53b0c107)

| arm | slow VMAF | slow rebuffer | normal VMAF | normal rebuffer | slow Yin | normal Yin | pooled Yin | pooled VMAF |
|---|---|---|---|---|---|---|---|---|
| dashjs_throughput (raw) | 84.05 | 0.0135 | 96.82 | 0.00011 | 1787 | 5570 | 3679 | 90.43 |
| dashjs_throughput (browser-cal) | 84.05 | 0.0149 | 96.82 | 0.00011 | 1777 | 5570 | 3674 | 90.43 |
| dashjs_bola (raw) | 75.02 | 0.0072 | 96.12 | 0.00004 | 774 | 5285 | 3030 | 85.57 |
| dashjs_bola (browser-cal) | 75.02 | 0.0129 | 96.12 | 0.00004 | 729 | 5285 | 3007 | 85.57 |
| released_robustmpc (raw) | 85.54 | 0.0479 | 97.11 | 0.00118 | 1627 | 5411 | 3519 | 91.32 |
| released_robustmpc (browser-cal) | 85.54 | 0.0419 | 97.11 | 0.00118 | 1667 | 5411 | 3539 | 91.32 |
| released_fugu (raw) | 89.02 | 0.0902 | 97.25 | 0.00202 | 987 | 5534 | 3260 | 93.14 |
| released_fugu (browser-cal) | 89.02 | 0.0877 | 97.25 | 0.00202 | 1023 | 5534 | 3279 | 93.14 |
| ML anchor srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2 | 86.16 | 0.0094 | 97.10 | 0.00009 | 2006 | 5588 | 3797 | 91.63 |

Targets: slow VMAF >= 89.52 (Fugu raw + 0.5); slow rebuffer <= 0.0109 (BOLA calibrated - 0.002); normal VMAF >= 97.25 (released_fugu); pooled Yin > 3674 (dashjs_throughput, calibrated). RobustMPC slow / pooled VMAF 85.54 / 91.32; Fugu pooled Yin raw / cal 3260 / 3279.

### Sensitivity: strict in-time scoring (comparators and oracle), slow VMAF / pooled Yin

| cell | slow VMAF on-screen | slow VMAF strict | pooled Yin on-screen | pooled Yin strict |
|---|---|---|---|---|
| oBf_H6b1_f2_lam160 | 88.71 | 88.59 | 4111 | 4101 |
| oBf_H6b1_f2_lam40 | 89.26 | 89.18 | 4126 | 4116 |
| oBf_H6b1_f2_lam80 | 88.96 | 88.85 | 4125 | 4114 |
| oBf_H6b1_free_lam160 | 88.66 | 88.55 | 4186 | 4176 |
| oBf_H6b1_free_lam40 | 89.45 | 89.38 | 4226 | 4216 |
| oBf_H6b1_free_lam80 | 88.89 | 88.78 | 4199 | 4189 |
| oBf_H6b4_f2_lam160 | 89.52 | 89.46 | 4218 | 4214 |
| oBf_H6b4_f2_lam40 | 89.83 | 89.80 | 4225 | 4222 |
| oBf_H6b4_f2_lam80 | 89.63 | 89.58 | 4220 | 4217 |
| oBf_H6b4_free_lam160 | 89.36 | 89.32 | 4275 | 4273 |
| oBf_H6b4_free_lam40 | 90.02 | 89.99 | 4317 | 4314 |
| oBf_H6b4_free_lam80 | 89.62 | 89.59 | 4300 | 4296 |
| Fugu raw | 89.02 | 88.62 | 3260 | 3198 |

## Calibration (BOLA and others)
Slow-stratum browser/sim ratios of mean rebuffer (sim15/results/VALIDATION.json, config sim15 + qc 0.36 s; normal = 1): dashjs_throughput 1.100, dashjs_bola 1.804, released_robustmpc 0.875, released_fugu 0.972.
Re-measuring under the start rule: BOLA (and dash.js throughput) already started at rung 2 in the validation sim and the on-screen rule does not touch stall/rebuffer metrics, so the BOLA ratio that sets the rebuffer target is unaffected: no re-measure needed for the gate.
The RobustMPC/Fugu ratios were measured with those arms starting at rung 0; under start 2 their simulated slow rebuffer shifts slightly (SEL, raw: Fugu 0.0857 to 0.0859, RobustMPC 0.0479 to 0.0492), so those two ratios would move a little if re-measured (not done: needs the 466 validation windows, outside this brief's data).
They enter only the calibrated Yin of Fugu/RobustMPC; the Yin test is bound by dashjs_throughput (3674) and the oracle clears every comparator by 437 or more, so no verdict depends on them.

## Checks
* Segment-0 rung of the ML: cand15/runs/sel_v2 srch_l40_H6_b1_..._tv2 (and the other ML cell checked) start at rung 2 in 1200/1200 windows (st.first_rung); Fugu and RobustMPC rows 1200/1200 at rung 2. The oracle in the f2 mode starts at rung 2 in 300/300 windows of every cell (asserted); the free mode picks 0..7 (counts in the json).
* Every oracle session (3600) was replayed through the genuine sim15 loop with the scripted choices (Opts SCREEN_OPTS_V2, log on); the replay equalled sim_b's session field by field (rungs, per-segment stalls, startup, buffers, download times, wrapped, capped, abandons) in 3600/3600 (asserted in run_b_fixed.py). The logged copies/arrivals/playhead are therefore sim15's own.
* check_arrivals.py: sim_b stepped iteration by iteration against sim15's raw log on 12 sessions (3 slow + 3 normal windows x free/f2, H6b1 lambda 40; 796 copies incl. replacements): copy lists (rung, arrival time to 1e-9) identical 12/12; media position implied by sim_b at every arrival equals sim15's playhead (max diff 1.4e-14).
* rescore_main.py asserts the log rebuilt from stored copies/playhead reproduces the simulator's stall duration, startup, stall count, rebuffer ratio and worst stall for all 3600 rows (no assertion fired).
* Window ids, names and strata of subB equal the cand15 sel_v2 comparator rows (asserted for 300 windows x 4 comparators + the ML anchor; all rows tagged main@53b0c107).
* Search unchanged (search_b.Searcher; H6 greedy beam 1 and beam 4; lambda 40/80/160). Lambda 5/10/20 and H10b4 of the old oracle B were not re-run.

## Caveats
* The search objective keeps the old VMAF accounting: J sums VMAF[final rung], where a replacement counts only if it completes before the playhead reaches the segment (strict in-time, sim15's `final`); the scoring now credits each copy for the share of display time it covers. So the optional "credit only copies that land in time" variant IS the existing objective; a variant crediting mid-segment arrivals was not run.
  The scoring change helps the oracle little: slow VMAF on-screen minus strict is +0.03 to +0.12 for the oracle cells vs +0.40 for Fugu (sensitivity table), so the rule favours the comparators more than the oracle.
* The objective does not price bandwidth spent on replacement re-downloads (about 20 to 23 replacement requests per session), prices startup like a stall, and the search is a greedy-rollout lower bound of the clairvoyant optimum (finite horizon, no terminal value). Beam 4 vs 1 added +0.3 to +0.8 slow VMAF, so the bound is not converged and a stronger search would raise it.
* Abandonment is the player rule A1 with physics v5, not the ML's learned rule; the oracle sees the true trace. Simulator numbers on 150+150 windows, not browser results; comparators are the sim15 rows (start 2, 4.7.4 port for dash.js arms) with browser-calibrated stalls.
* The slow-VMAF target moved from 88.11 (old) to 89.52 because Fugu's subset slow VMAF rose from 87.61 to 89.02 (start rung 2 + on-screen), while the oracle's greedy lambda-40 point stayed near 89.4 (89.38 old, 89.26 start-2 / 89.45 free-start now).
