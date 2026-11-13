# R20 second simulator development round: result (simulator only)

Written 2026-11-13 (machine clock, UTC). Rules and run ledger: `RUNS2.md` (rules written before the first run of a new setting; every run logged before
its score was read). Base criterion: plan section 4.2 (`/home/user/main-wt/pipeline/r20/R20_CANDIDATE_PLAN.md`), extended by RUNS2.md section 1.
Machine-readable: `dev2_result.json`. Full tables: this file (copied from `runs2/tables2.md`, written by `tools2/report2.py`).

## 1. Outcome

**R20b remains** (overlay `r20b_5`, round 1).

- 12 of 12 settings were used on half A (two of them aborted after about a minute with no rows: e_i2, e_i05h).
- Exactly one setting was eligible under the freeze rule (all 4.2 lines on half A + E1 + E2): **e_ihc_l4** = R20b weights + idle-buffer bitrate
  bonus with hysteresis and a capacity cap (`idle {b 11, b_off 8, alpha 1, cap_s 1.0}`) + low-capacity event price (`lowcap {level8, 400 kbit/s, event, 15}`).
  It was eligible only at the limit (half-A switches +0.995 vs +1.0; p99 stall time equal to R20b's half-A value). Freeze #2: none.
- **Half B (one run, scored once): e_ihc_l4 FAILS one line of 4.2: slow switches per session +1.03 [+0.89, +1.17] (limit +1.0).** Every other line of 4.2,
  the half-A signs and the new line pass: slow Yin QoE +9.94 % (R20b +7.79 %), VMAF +0.203 [+0.167, +0.238], stalls per session -0.062 [-0.119, -0.012],
  share with a stall +0.62 pt [-0.41, +1.63] (R20b +0.82), VMAF p5 -0.457 (limit -0.5), p99 stall 11.09 s vs R19n 11.81 s; normal stratum unharmed
  (Yin QoE +0.27 %, no stall change, switches -0.02).
- Against R20b on half B (paired): slow Yin QoE +54.6 [+44.9, +64.4] (+2.2 % of R19n's mean), stalls -0.051 [-0.094, -0.016], share -0.21 pt [-0.67, +0.21],
  VMAF -0.013 [-0.031, +0.005], VMAF p5 -0.12 [-0.20, -0.05], switches +0.49 [+0.40, +0.58]. So e_ihc_l4 is stronger than R20b on QoE and stalls but pays in
  switches, which crosses the registered +1.0 line; under the rules it cannot replace R20b.
- Owner targets (half B, descriptive): under 500 kbit/s (n = 67) stalls per session R19n 6.88, R20b 6.58, **e_ihc_l4 5.37**, ThroughputRule 4.43, BOLA 4.33
  (gap to the dash.js rules about halved, VMAF there 59.0 vs R19n 59.5 and ThroughputRule 44.8); 6.6-20 Mbit/s volatile slow windows (n = 101): bitrate
  R19n 4400, R20b 4791, e_ihc_l4 4781, Fugu 4953 kbit/s (no further progress over R20b: the capacity cap removes the bonus there); normal segments 1-4: no
  change from R19n (5678 kbit/s vs ThroughputRule 5845); the ramp lever did not produce a usable setting (section 3).

## 2. What was built

- New off-by-default module `tree/pipeline/r14/fcabr/fcabr/variants/r20e.py` (final sha256 624d0e84...; built on the unchanged `r20.py` a1a453ae...;
  `named.py` 1831e20e... with 2 lines for r20e), overlays `variants/configs/r20e/*.json`. R19n tree 4c6f982e, R15 tree b92fedba and r20b_5 2b414315
  are unchanged (checked at the end). Nothing in the git repos was modified; nothing committed.
- Levers: `idle` {b, alpha, min_k, optional b_off (hysteresis), optional cap_s (bonus only on rungs <= cap_s x capacity level)}; `ramp1` {f, optional r_max};
  r20's `lowcap` reused. Each optional key leaves the code path unchanged when absent; this was checked after each module change by re-running an
  existing setting on the 200 identity ids (rows 7, 11, 14 of the ledger: 0 of 200 rows differ each time).
- Tools: `tools2/summ.py` (4.2 lines, E1/E2/new line, owner-target diagnostics), `tools2/scoreB.sh`, `tools2/report2.py`, `tools2/probe.py` (decision logs).
- A capacity-collapse rescue was not built (RUNS2.md rule 9).

## 3. Every half-A setting (even ids; vs R19n; half-A form of the p99 line per the RUNS2.md amendment)

| setting | levers | 4.2 lines failed (half A, amended p99 form) | slow QoE | share (pt) | stalls | VMAF | VMAF p5 | switches | normal share (pt) | E1 | E2 | eligible |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e_i1 | `{"idle":{"b":9.0,"alpha":1.0}}` | 1: switches per session | +10.72% | +0.13 | -0.044 | +0.277 | -0.279 | +2.02 | +0.068 | False | True | False |
| e_l5 | `{"lowcap":{"gate":"level8","kbps":500,"form":"event","price":15}}` | 2: p99 stall time <= R20b's half-A p99 18.469 s (amended half-A form); VMAF p5 | +8.36% | -0.98 | -0.198 | +0.153 | -0.508 | +0.63 | +0.000 | True | True | False |
| e_r1 | `{"ramp1":{"f":1.5}}` | 2: share with a stall; stalls per session | +8.54% | +0.20 | -0.043 | +0.248 | -0.077 | +0.54 | +0.889 | False | True | False |
| e_i1h | `{"idle":{"b":9.0,"alpha":1.0,"b_off":5.0}}` | 4: share with a stall; stall time; share over 5 s of stall; switches per session | +12.06% | +0.85 | -0.032 | +0.277 | -0.322 | +1.74 | +0.068 | False | True | False |
| e_ic1 | `{"idle":{"b":9.0,"alpha":1.0,"cap_s":1.0}}` | 1: switches per session | +10.28% | +0.13 | -0.046 | +0.235 | -0.289 | +1.32 | +0.000 | False | True | False |
| e_ic1l4 | `{"idle":{"b":9.0,"alpha":1.0,"cap_s":1.0},"lowcap":{"gate":"level8","kbps":400,"form":"event","price":15}}` | 1: switches per session | +10.40% | -0.39 | -0.180 | +0.184 | -0.415 | +1.37 | +0.000 | True | True | False |
| e_ih118 | `{"idle":{"b":11.0,"alpha":1.0,"b_off":8.0}}` | 1: switches per session | +11.97% | +0.20 | -0.048 | +0.285 | -0.290 | +1.23 | +0.000 | False | True | False |
| e_ihc_l4 | `{"idle":{"b":11.0,"alpha":1.0,"b_off":8.0,"cap_s":1.0},"lowcap":{"gate":"level8","kbps":400,"form":"event","price":15}}` | 0:  | +10.94% | -0.52 | -0.185 | +0.194 | -0.366 | +1.00 | +0.000 | True | True | True |
| e_ih05_l4 | `{"idle":{"b":11.0,"alpha":0.5,"b_off":8.0},"lowcap":{"gate":"level8","kbps":400,"form":"event","price":15}}` | 1: switches per session | +11.02% | -0.39 | -0.182 | +0.226 | -0.375 | +1.03 | +0.000 | True | True | False |
| e_ihc_l4_r5 | `{"idle":{"b":11.0,"alpha":1.0,"b_off":8.0,"cap_s":1.0},"lowcap":{"gate":"level8","kbps":400,"form":"event","price":15},"ramp1":{"f":1.5,"r_max":5}}` | 8: switches per session; mean VMAF; P.1203; share with a stall; switches; Yin QoE; normal; normal | +10.63% | -0.78 | -0.189 | +0.195 | -0.286 | +1.16 | +0.137 | True | True | False |
| e_i2 | `{"idle":{"b":9.0,"alpha":2.0}}` | aborted after about 1 min, no rows | | | | | | | | | | no |
| e_i05h | `{"idle":{"b":9.0,"alpha":0.5,"b_off":5.0}}` | aborted after about 1 min, no rows (hysteresis 9/5 shown harmful by e_i1h) | | | | | | | | | | no |

R20b (r20b_5) on half A for reference: slow QoE +8.25 %, share -0.26 pt, switches +0.55, VMAF p5 -0.23.

What the half-A runs showed (diagnostics on half A only):
- The idle bonus (e_i1) gives the largest QoE gains (+10.7 %) but adds switches: a stateless gate at 9 s oscillates one rung up and down on links between
  two rungs (probe of 12 windows), +3 switches per session in 3-6.6 Mbit/s windows.
- Hysteresis 9/5 (e_i1h) keeps the top rung too long (share +0.85 pt). Hysteresis 11/8 (e_ih118) keeps QoE (+12.0 %) and removes the extra switches
  outside 3-6.6 Mbit/s; the capacity cap (cap_s 1.0) removes about half of the rest but costs the QoE gain in 6.6-20 Mbit/s volatile windows.
- lowcap at 400 kbit/s is a clean add-on: share -0.52 pt, stalls -0.13, VMAF p5 -0.13, no switches; at 500 kbit/s (e_l5) VMAF p5 and the p99 line failed.
- ramp1 (rung 7 at k = 1 on a fast segment 0, e_r1) wins normal segments 1-4 (5759 vs 5628 kbit/s) but adds 13 stalled normal sessions (+0.89 pt, limit
  +0.1); the stalls are not separable by segment 0's rate. Capping the k = 1 rung at 5 (e_ihc_l4_r5) removes R19n's later replacement of segment 1 and
  lowers normal segments 1-4 to 4247 kbit/s (normal QoE -1.56 %): dropped.

## 4. Freeze (rule 5, applied as written after setting 12)

Eligible: e_ihc_l4 only. Freeze #1 = e_ihc_l4; freeze #2 = none (no other eligible setting; e_ih05_l4 missed by switches +1.025, e_ic1l4 by +1.37).

## 5. Half B (odd ids): e_ihc_l4, pass/fail table and tables per stratum

Estimator: paired candidate - reference per window, recording-clustered bootstrap, B = 10,000, seed 20050 (p99 rows 2,000 draws). Pass/fail lines use
score_variant.py's intervals; table intervals come from tools/tails.py (same estimator, different random stream). R15 = committed rows
`srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`; R20b = round-1 half-B rows; B-unseen = odd ids not in
`design_forecast/out/ids_B_fc.txt` or `design_planner/ids_devB.txt` (descriptive only).

#### e_ihc_l4: pass/fail of each line on half B (plan 4.2 vs R19n, half-A signs, new line)

| group | line | value | result |
|---|---|---|---|
| slow better | mean VMAF: diff >= +0.15 and CI low > 0 | +0.203 [+0.167, +0.238] | pass |
| slow better | Yin QoE: diff >= +4% of R19n slow mean and CI low > 0 | +252.0 [+231.0, +272.9] = +9.94% | pass |
| slow better | P.1203: CI low > -0.01 | +0.0172 [+0.0115, +0.0229] | pass |
| slow no harm | share with a stall: diff <= +1.0 pt and CI high <= +2.0 pt | +0.62 pt [-0.41, +1.63] | pass |
| slow no harm | stalls per session: diff <= +0.02 and CI high <= +0.05 | -0.062 [-0.120, -0.012] | pass |
| slow no harm | stall time: CI high <= +0.10 s | +0.013 [-0.029, +0.055] | pass |
| slow no harm | share over 5 s of stall: diff <= +0.5 pt | +0.14 pt [-0.34, +0.62] (R19n 2.87%) | pass |
| slow no harm | p99 stall time <= 1.10 x R19n's | 11.094 s vs R19n 11.811 s (ratio 0.939) | pass |
| slow no harm | start-up: CI high <= +0.02 s | +0.0000 [+0.0000, +0.0000] | pass |
| slow no harm | p99 start-up <= R19n's + 0.10 s | 8.473 s vs R19n 8.473 s (+0.000) | pass |
| slow no harm | switches per session: diff <= +1.0 | +1.03 [+0.89, +1.17] | **FAIL** |
| slow no harm | VMAF p5: diff >= -0.5 | -0.457 [-0.597, -0.318] | pass |
| normal no harm | mean VMAF: CI low >= -0.02 | +0.0134 [+0.0085, +0.0190] | pass |
| normal no harm | P.1203: CI low >= -0.005 | +0.00088 [+0.00053, +0.00126] | pass |
| normal no harm | share with a stall: diff <= +0.1 pt | +0.000 pt [+0.000, +0.000] | pass |
| normal no harm | stalls per session: diff <= +0.002 | +0.0000 [+0.0000, +0.0000] | pass |
| normal no harm | start-up: CI high <= +0.01 s | +0.0000 [+0.0000, +0.0000] | pass |
| normal no harm | switches: diff <= +0.1 | -0.016 [-0.032, +0.001] | pass |
| normal no harm | Yin QoE: CI low >= -5 | +15.7 [+10.1, +22.0] = +0.27% | pass |
| comparator signs | slow: keep R19n's advantage over ThroughputRule on any_stall | cand 0.2194, R19n 0.2133, ThroughputRule 0.5769 | pass |
| comparator signs | slow: keep R19n's advantage over ThroughputRule on stall_count | cand 0.5714, R19n 0.6336, ThroughputRule 1.3575 | pass |
| comparator signs | slow: keep R19n's advantage over ThroughputRule on vmaf_mean | cand 89.6375, R19n 89.4346, ThroughputRule 84.2415 | pass |
| comparator signs | slow: keep R19n's advantage over ThroughputRule on switches | cand 7.7170, R19n 6.6849, ThroughputRule 9.5441 | pass |
| comparator signs | slow: keep R19n's advantage over BOLA on any_stall | cand 0.2194, R19n 0.2133, BOLA 0.5482 | pass |
| comparator signs | slow: keep R19n's advantage over BOLA on stall_count | cand 0.5714, R19n 0.6336, BOLA 1.0212 | pass |
| comparator signs | slow: keep R19n's advantage over BOLA on vmaf_mean | cand 89.6375, R19n 89.4346, BOLA 81.7117 | pass |
| comparator signs | slow: keep R19n's advantage over BOLA on switches | cand 7.7170, R19n 6.6849, BOLA 11.8626 | pass |
| comparator signs | normal: keep R19n's advantage over ThroughputRule on any_stall | cand 0.0013, R19n 0.0013, ThroughputRule 0.0247 | pass |
| comparator signs | normal: keep R19n's advantage over ThroughputRule on stall_count | cand 0.0020, R19n 0.0020, ThroughputRule 0.0306 | pass |
| comparator signs | normal: keep R19n's advantage over ThroughputRule on vmaf_mean | cand 97.2558, R19n 97.2425, ThroughputRule 97.1113 | pass |
| comparator signs | normal: keep R19n's advantage over ThroughputRule on switches | cand 1.2264, R19n 1.2420, ThroughputRule 1.4463 | pass |
| comparator signs | normal: keep R19n's advantage over BOLA on any_stall | cand 0.0013, R19n 0.0013, BOLA 0.0208 | pass |
| comparator signs | normal: keep R19n's advantage over BOLA on stall_count | cand 0.0020, R19n 0.0020, BOLA 0.0254 | pass |
| comparator signs | normal: keep R19n's advantage over BOLA on vmaf_mean | cand 97.2558, R19n 97.2425, BOLA 96.9521 | pass |
| comparator signs | normal: keep R19n's advantage over BOLA on switches | cand 1.2264, R19n 1.2420, BOLA 1.6357 | pass |
| half A sign | slow mean VMAF point estimate > 0 on half A | +0.194 | pass |
| half A sign | slow Yin QoE point estimate > 0 on half A | +266.2 (+10.94%) | pass |
| half A sign | slow P.1203 point estimate not worse on half A (> -0.01; strict reading >= 0 shown in value) | +0.0226 (strict >= 0: yes) | pass |
| new line | slow Yin QoE >= +7.79 % or (>= +7.29 % and share <= +0.32 pt) | +9.94 %, share +0.62 pt | pass |

**e_ihc_l4 overall on half B: FAIL.** Base kill rule lines (plan R20a, reported): slow QoE gain under +4%: +9.94% (no kill); slow VMAF difference CI not above 0: +0.203 [+0.167, +0.238] (no kill); stalls per slow session up by more than 0.03: -0.062 (no kill); share over 5 s of stall higher by more than 0.5 pt: +0.14 pt (no kill); any normal do-no-harm margin of 4.2 broken: none broken (no kill)

#### e_ihc_l4, half B, stratum slow (n = 1463): candidate - reference, paired, 95% CI

| metric | cand level | R19n level | - R19n | - R15 | - R20b | - R19n on B-unseen (n=676) | - ThroughputRule | - BOLA | - RobustMPC | - Fugu |
|---|---|---|---|---|---|---|---|---|---|---|
| share with a stall (pt) | 21.94 | 21.33 | +0.62 [-0.35, +1.63] | +0.82 [-0.20, +1.86] | -0.21 [-0.67, +0.21] | +0.30 [-1.20, +1.81] | -35.75 [-38.84, -32.58] | -32.88 [-36.05, -29.78] | -62.47 [-65.17, -59.74] | -67.33 [-69.83, -64.77] |
| stalls / session | 0.571 | 0.634 | -0.062 [-0.119, -0.012] | -0.062 [-0.119, -0.011] | -0.051 [-0.094, -0.016] | -0.071 [-0.171, +0.007] | -0.786 [-0.872, -0.702] | -0.450 [-0.518, -0.382] | -2.535 [-2.661, -2.409] | -6.033 [-6.231, -5.837] |
| stall time (s) | 0.758 | 0.745 | +0.013 [-0.030, +0.056] | +0.001 [-0.053, +0.050] | +0.001 [-0.026, +0.028] | +0.024 [-0.035, +0.087] | -0.491 [-0.624, -0.351] | -0.157 [-0.262, -0.027] | -3.887 [-4.159, -3.624] | -11.761 [-15.722, -8.622] |
| share over 5 s stall (pt) | 3.01 | 2.87 | +0.14 [-0.34, +0.62] | +0.21 [-0.34, +0.76] | +0.00 [-0.40, +0.35] | +0.15 [-0.45, +0.88] | -1.98 [-3.09, -0.89] | -0.14 [-0.96, +0.69] | -29.60 [-32.10, -27.10] | -58.78 [-61.34, -56.15] |
| mean VMAF | 89.638 | 89.435 | +0.203 [+0.167, +0.238] | +0.225 [+0.188, +0.260] | -0.013 [-0.031, +0.005] | +0.216 [+0.164, +0.268] | +5.396 [+5.115, +5.675] | +7.926 [+7.616, +8.241] | +4.381 [+4.165, +4.596] | +0.876 [+0.727, +1.019] |
| VMAF p5 | 75.80 | 76.26 | -0.46 [-0.60, -0.32] | -0.38 [-0.53, -0.23] | -0.12 [-0.20, -0.05] | -0.37 [-0.57, -0.17] | +10.83 [+10.04, +11.62] | +27.78 [+26.84, +28.74] | +9.83 [+9.12, +10.57] | -1.03 [-1.45, -0.62] |
| Yin QoE | 2788.6 | 2536.6 | +252.0 [+231.6, +272.8] | +263.2 [+242.5, +284.1] | +54.6 [+44.9, +64.4] | +257.0 [+226.0, +289.0] | +843.5 [+803.5, +883.6] | +957.6 [+914.3, +1001.7] | +1151.7 [+1118.9, +1184.7] | +1185.1 [+996.0, +1421.0] |
| P.1203 (O.46) | 3.7134 | 3.6962 | +0.0172 [+0.0114, +0.0230] | +0.0182 [+0.0123, +0.0240] | -0.0010 [-0.0041, +0.0020] | +0.0180 [+0.0092, +0.0268] | +0.5806 [+0.5547, +0.6066] | +0.6807 [+0.6508, +0.7116] | +0.8677 [+0.8422, +0.8934] | +1.0159 [+0.9838, +1.0482] |
| bitrate (kbit/s) | 3063 | 2777 | +286 [+264, +309] | +297 [+275, +320] | +66 [+56, +76] | +295 [+263, +328] | +749 [+716, +782] | +851 [+814, +888] | +714 [+687, +740] | +178 [+157, +199] |
| switches / session | 7.72 | 6.68 | +1.03 [+0.90, +1.17] | +0.98 [+0.84, +1.12] | +0.49 [+0.40, +0.58] | +1.11 [+0.90, +1.32] | -1.83 [-2.12, -1.53] | -4.15 [-4.53, -3.76] | -10.17 [-10.54, -9.82] | -12.09 [-12.43, -11.75] |
| start-up (s) | 1.067 | 1.067 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.051 [+0.021, +0.083] | +0.051 [+0.021, +0.082] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| bytes (MB) | 38.51 | 34.91 | +3.59 [+3.32, +3.87] | +3.70 [+3.42, +3.98] | +0.82 [+0.70, +0.95] | +3.70 [+3.30, +4.12] | +2.42 [+2.14, +2.71] | +3.90 [+3.57, +4.22] | +0.55 [+0.26, +0.85] | -3.73 [-3.98, -3.49] |

p99 stall time: cand 11.09 s, R19n 11.81 s; p99 start-up: cand 8.473 s, R19n 8.473 s. R15 p99 stall 12.16 s, R20b 10.66 s.

#### e_ihc_l4, half B, stratum normal (n = 1537): candidate - reference, paired, 95% CI

| metric | cand level | R19n level | - R19n | - R15 | - R20b | - R19n on B-unseen (n=1170) | - ThroughputRule | - BOLA | - RobustMPC | - Fugu |
|---|---|---|---|---|---|---|---|---|---|---|
| share with a stall (pt) | 0.13 | 0.13 | +0.00 [+0.00, +0.00] | +0.07 [+0.00, +0.20] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | -2.34 [-3.13, -1.63] | -1.95 [-2.66, -1.30] | -2.15 [-2.94, -1.43] | -2.54 [-3.40, -1.75] |
| stalls / session | 0.002 | 0.002 | +0.000 [+0.000, +0.000] | +0.001 [+0.000, +0.004] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | -0.029 [-0.039, -0.019] | -0.023 [-0.034, -0.014] | -0.057 [-0.091, -0.032] | -0.089 [-0.132, -0.052] |
| stall time (s) | 0.001 | 0.001 | +0.000 [+0.000, +0.000] | +0.001 [+0.000, +0.002] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | -0.010 [-0.016, -0.006] | -0.005 [-0.009, -0.003] | -0.039 [-0.061, -0.020] | -0.051 [-0.079, -0.028] |
| share over 5 s stall (pt) | 0.00 | 0.00 | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | +0.00 [+0.00, +0.00] | -0.20 [-0.45, +0.00] | -0.46 [-0.84, -0.13] |
| mean VMAF | 97.256 | 97.242 | +0.013 [+0.008, +0.019] | +0.112 [+0.101, +0.122] | +0.001 [-0.000, +0.002] | +0.013 [+0.008, +0.020] | +0.145 [+0.073, +0.227] | +0.304 [+0.213, +0.403] | +0.153 [+0.115, +0.198] | -0.019 [-0.031, -0.007] |
| VMAF p5 | 95.02 | 95.03 | -0.01 [-0.04, +0.01] | +0.28 [+0.23, +0.32] | +0.00 [+0.00, +0.00] | -0.02 [-0.06, +0.01] | +0.69 [+0.36, +1.06] | +1.93 [+1.47, +2.43] | +0.55 [+0.34, +0.77] | -0.39 [-0.47, -0.31] |
| Yin QoE | 5732.3 | 5716.6 | +15.7 [+10.3, +21.8] | +62.3 [+55.9, +69.3] | +1.5 [+0.1, +2.9] | +15.7 [+9.4, +23.1] | +48.1 [+30.9, +67.1] | +67.6 [+46.8, +90.9] | +257.6 [+242.0, +274.3] | +154.0 [+146.5, +161.5] |
| P.1203 (O.46) | 4.4943 | 4.4934 | +0.0009 [+0.0005, +0.0013] | +0.0097 [+0.0086, +0.0108] | +0.0001 [-0.0000, +0.0002] | +0.0008 [+0.0004, +0.0012] | +0.0234 [+0.0165, +0.0310] | +0.0340 [+0.0252, +0.0435] | +0.0467 [+0.0377, +0.0561] | +0.0229 [+0.0155, +0.0312] |
| bitrate (kbit/s) | 5820 | 5804 | +15 [+10, +21] | +60 [+54, +67] | +2 [+0, +3] | +15 [+9, +22] | +33 [+18, +51] | +49 [+30, +70] | +93 [+82, +105] | +13 [+7, +18] |
| switches / session | 1.23 | 1.24 | -0.02 [-0.03, +0.00] | -0.35 [-0.39, -0.32] | +0.01 [-0.00, +0.01] | -0.02 [-0.04, +0.01] | -0.22 [-0.30, -0.15] | -0.41 [-0.54, -0.29] | -4.69 [-4.81, -4.58] | -3.95 [-4.02, -3.89] |
| start-up (s) | 0.128 | 0.128 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | -0.000 [-0.000, -0.000] | -0.000 [-0.000, -0.000] | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] |
| bytes (MB) | 73.01 | 72.82 | +0.19 [+0.12, +0.27] | +0.45 [+0.38, +0.54] | +0.02 [+0.00, +0.04] | +0.19 [+0.11, +0.28] | +0.05 [-0.12, +0.26] | +0.26 [+0.08, +0.47] | +0.05 [-0.10, +0.19] | +0.30 [+0.22, +0.38] |

p99 stall time: cand 0.00 s, R19n 0.00 s; p99 start-up: cand 1.003 s, R19n 1.003 s. R15 p99 stall 0.00 s, R20b 0.00 s.

### Verdict per candidate and stratum (half B, vs R19n)

| candidate | slow: better lines | slow: no-harm lines | normal: no-harm lines | comparator signs | half-A signs | new line | overall |
|---|---|---|---|---|---|---|---|
| e_ihc_l4 (frozen #1) | pass (VMAF +0.203, QoE +9.94 %, P.1203 +0.017) | **FAIL** (switches +1.03; all others pass) | pass | pass | pass | pass (+9.94 %) | **FAIL** |
| R20b (r20b_5, round 1, reference) | pass (QoE +7.79 %) | pass (switches +0.54) | pass | pass | pass | n/a (defines it) | passed in round 1, stays |

### R15 and R20b against R19n on half B (context)

- R15 - R19n, slow: Yin QoE -0.44 %, share with a stall -0.21 pt, p99 stall 12.16 s vs 11.81 s; normal: R15 is below R19n (mean VMAF -0.10, Yin QoE -46).
  e_ihc_l4 - R15 (slow): Yin QoE +263 [+243, +284], VMAF +0.225, stalls -0.062, share +0.82 pt [-0.20, +1.86], switches +0.98, VMAF p5 -0.38.
- R20b - R19n, slow: Yin QoE +7.79 %, share +0.82 pt, stalls -0.011, VMAF +0.22, VMAF p5 -0.33, switches +0.54.

### Owner-target diagnostics, half B (means per session)

| group | R19n | R15 | R20b | e_ihc_l4 | ThroughputRule | BOLA | RobustMPC | Fugu |
|---|---|---|---|---|---|---|---|---|
| slow, mean capacity < 500 kbit/s (n=67): stalls / session | 6.88 | 6.88 | 6.58 | 5.37 | 4.43 | 4.33 | 7.96 | 14.57 |
| same: share with a stall | 0.940 | 0.940 | 0.910 | 0.866 | 0.507 | 0.493 | 0.985 | 1.000 |
| same: mean VMAF | 59.5 | 59.5 | 59.5 | 59.0 | 44.8 | 48.8 | 50.1 | 58.3 |
| slow, 6.6-20 Mbit/s, cv above median (n=101): bitrate kbit/s | 4400 | 4354 | 4791 | 4781 | 4184 | 3891 | 3707 | 4953 |
| same: share with a stall | 0.208 | 0.208 | 0.208 | 0.218 | 0.505 | 0.485 | 0.564 | 0.752 |
| normal, segments 1-4 mean bitrate kbit/s | 5678 | 5179 | 5678 | 5678 | 5845 | 5737 | 5786 | 5957 |

## 6. Every run (RUNS2.md ledger)

| rows | config | ids | role |
|---|---|---|---|
| 1-2 | ei_same5, ei_idle0 | 200 identity ids | identity (0 of 200 differ from r20b_5) |
| 3 | e_i1 | half A | setting 1 |
| 4 | e_i2 | half A | setting 2, aborted (no rows) |
| 5 | e_l5 | half A | setting 3 |
| 6 | e_r1 | half A | setting 4 |
| 7 | e_i1 | 200 identity ids | identity after b_off module change (0 differ) |
| 8 | e_i1h | half A | setting 5 (killed by the container restart at about 00:30 UTC with partial chunks only; rerun as the same setting, FRESH) |
| 9 | e_i05h | half A | setting 6, aborted (no rows) |
| 10-11 | e_i1 | 200 identity ids | identity after cap_s module change (row 10 refused by the run manifest, rerun FRESH as row 11: 0 differ) |
| 12 | e_ic1 | half A | setting 7 |
| 13 | e_ic1l4 | half A | setting 8 |
| 14 | e_r1 | 200 identity ids | identity after r_max module change (0 differ) |
| 15 | e_ih118 | half A | setting 9 |
| 16 | e_ihc_l4 | half A | setting 10 |
| 17 | e_ih05_l4 | half A | setting 11 |
| 18 | e_ihc_l4_r5 | half A | setting 12 |
| 19 | e_ihc_l4 | half B | frozen #1, one run |
| - | R15 (committed rows) | half B | scored with score_variant.py / tails.py (`runs2/r15_B/`) |

Not settings: one decision-log probe of the existing overlay e_ic1 on 12 half-A slow windows (tools2/probe.py; no metric read).

## 7. Deviations and things to know

- Container restart at about 00:30 UTC: row 8 was rerun as the same setting (partial chunk rows discarded); all background jobs were relaunched with nohup.
- Two settings aborted (e_i2, e_i05h) count toward the 12 as the rules say.
- Module changes during the round (b_off, cap_s, r_max) were each logged before the next run and checked by an identity rerun; row 13 started under the
  r_max version (same code for its keys).
- The half-A p99 stall line was read against R20b's half-A value (amendment written before any new score was read); on half B the registered form was used.
- Shared machine: the other agent's Pensieve training ran on 2 cores throughout; this round used 2 processes. Round-2 chunk work files (94 MB) were deleted
  after merging; merged rows are in `runs2/`.
- Half B was already seen in round 1 for r20a/r20b_5/r20c_e (RUNS2.md section 0), so it is a check with known shrinkage risk, not untouched data.
- What could make an idle-buffer candidate pass: a lever that removes the remaining oscillation in 3-6.6 Mbit/s windows (for example a minimum dwell at the
  higher rung, or the bonus only after the player has actually waited) would likely bring switches under +1.0 with QoE near +10 %; this needs a new round
  with its own setting budget, not a change to this one.
