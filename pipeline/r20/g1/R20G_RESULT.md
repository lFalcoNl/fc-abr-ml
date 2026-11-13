# R20g (R20b + design fix G1, f = 0.9): simulator check on both development halves

Written 2026-11-13 (UTC machine clock) after the runs of RUNS3.md rows 1-4. Basis: DECISIONS.md 2026-11-13 08:09 (G1), NORMAL_STALL_DIAG.md section 6,
plan section 4.2 (unchanged). Development data (half A fit, half B check; both already disclosed as development data). Nothing committed.

## Verdict

**R20g FAILS plan 4.2 on half B on one line: slow mean VMAF +0.088 [+0.064, +0.112] vs the required +0.15** (lower CI bound > 0 holds).
Every other 4.2 line passes on half B, the half-A same-sign condition holds, and all 16 comparator-sign guards pass. Under the rule written
before the runs (RUNS3.md rule 5) **R20b (overlay r20b_5) stays the candidate**. No other G1 value was run.

G1 does what it was designed to do (it removes the lever's buffer-neutral up-switches, and w3900 now follows R19n), but it takes away about half
of R20b's slow-network gain: slow Yin QoE +4.15 % vs R19n (R20b: +7.79 %), VMAF +0.088 (R20b: +0.216). In exchange stalls go down
compared with R20b (share with a stall -1.30 pt, stalls -0.027 per session, switches -0.21).

## 1. Implementation (module `variants/r20g.py`, off by default)

- A new family module on top of the unchanged `r20.py` (sha256 a1a453ae...), overlays in `variants/configs/r20g/`: `r20g.json` (r20b_5 keys +
  `"g1": {"f": 0.9}`), identity overlays `gi_off.json` (no g1) and `gi_dry.json` (g1 f 0.9, `"apply": false`: counters only).
  `named.py`: one import and one tuple entry. Tree hashes: r20g 7c18f251, gi_off 59b3bee1, gi_dry 9880dff6; R19n 4c6f982e, R15 b92fedba,
  r20b_5 2b414315 unchanged (checked after the change). r20g.py sha256 01648eaa41d479d4d6882808ee27b5a7b32b1bca83b84d0a36eaca69d3e55bb6.
- The filter works inside the single search. It runs only at decisions where the bufw rule is in force (`BufRisk.a_last` not None: playback running, k >= 3,
  start ramp not in force). There a first rung r is allowed only if `r <= max(r19, c*)`:
  - `c*` = the highest rung with size(segment k at that rung) / goodput <= 0.9 x 2 s (-1 if none);
  - goodput = R19n's capacity read: the mean of the q50 path (the last configured quantile path) over its first 6 s, taken from the same forecast the decision uses;
  - `r19` = R19n's scenario-set choice in this state: `planner.choose` on the same value matrices restricted to P05/P20/P50 with R19n's
    weights, the same fastSwitch-off values and the same switch cost. No second search runs. The batch values of one path do not depend on the other
    paths: the 3-path rows equal the 4-path rows at all 196 checked calls on w3900 (`tools3/replay_g1.py --check`).
  - Disallowed rungs get -1e300 in both combined vectors (fastSwitch on and off) before `choose`. G1 never removes a rung at or below `r19`,
    so if no rung above `r19` passes, the lever adds nothing above R19n's choice.
- Identity (RUNS3.md rows 1-2): `gi_off` and `gi_dry` vs round-1 r20b_5_A on the 200 ids of ids_identA200.txt: **0 of 200 rows differ for both**.
- Firing counters: `tools3/run_ml_g.py` (the same code path as tools/run_ml.py) writes each window's `g1_stats` to `runs3/r20g_*/g1stats/`. Rows are unaffected.

## 2. G1 firing rate ("binds" = R20b's unconstrained choice is above `max(r19, c*)`)

| half | stratum | decisions | lever in force | G1 binds | share of in-force | share of in-force with a > 0 | sessions with >= 1 bind |
|---|---|---|---|---|---|---|---|
| A | slow | 75,313 | 72,238 | 3,068 | 4.25 % | 4.74 % | 1,034 / 1,537 (67 %) |
| A | normal | 71,687 | 68,761 | 30 | 0.04 % | 0.04 % | 22 / 1,463 (1.5 %) |
| B | slow | 71,687 | 68,758 | 2,815 | **4.09 %** | 4.52 % | 943 / 1,463 (64 %) |
| B | normal | 75,313 | 72,239 | 26 | **0.04 %** | 0.04 % | 18 / 1,537 (1.2 %) |

A direct bind changes the rest of the trajectory, so the share of rows that differ from r20b_5 is much larger than the bind rate: 943 of 1,463
slow and 18 of 1,537 normal rows on half B.

## 3. Half B (check): r20g vs R19n (score_variant.py + tools/tails.py, B 10,000, seed 20050), with plan 4.2

| 4.2 line (half B) | r20g - R19n | threshold | result | R20b (round 1) |
|---|---|---|---|---|
| slow mean VMAF | **+0.088 [+0.064, +0.112]** | >= +0.15 and CI low > 0 | **FAIL** | +0.216 PASS |
| slow Yin QoE | +105.4 [+92.7, +118.1] = **+4.15 %** | >= +4 % and CI low > 0 | PASS (by 0.15 pt) | +7.79 % |
| slow P.1203 | +0.0158 [+0.0114, +0.0202] | CI low > -0.01 | PASS | +0.0182 |
| slow share with a stall | -0.48 pt [-1.28, +0.28] | <= +1.0 pt, CI high <= +2.0 | PASS | +0.82 pt |
| slow stalls / session | -0.038 [-0.067, -0.012] | <= +0.02, CI high <= +0.05 | PASS | -0.011 |
| slow stall time | -0.010 [-0.042, +0.022] s | CI high <= +0.10 s | PASS | +0.012 |
| slow share > 5 s stall | +0.21 pt [-0.14, +0.56] | <= +0.5 pt | PASS | +0.14 pt |
| slow p99 stall time | 10.657 vs 11.811 s (0.902) | <= 1.10 x R19n | PASS | 0.902 |
| slow start-up mean / p99 | +0.000 / +0.000 s | CI high <= +0.02 / <= +0.10 | PASS | same |
| slow switches | +0.33 [+0.23, +0.43] | <= +1.0 | PASS | +0.54 |
| slow VMAF p5 | -0.340 [-0.467, -0.216] | >= -0.5 | PASS | -0.332 |
| normal mean VMAF | +0.0091 [+0.0055, +0.0133] | CI low >= -0.02 | PASS | +0.0124 |
| normal P.1203 | +0.00059 [+0.00033, +0.00089] | CI low >= -0.005 | PASS | +0.00081 |
| normal share with a stall | +0.000 pt | <= +0.1 pt | PASS | +0.000 |
| normal stalls / session | +0.0000 | <= +0.002 | PASS | +0.0000 |
| normal start-up | +0.0000 | CI high <= +0.01 | PASS | same |
| normal switches | +0.003 [-0.014, +0.020] | <= +0.1 | PASS | -0.021 |
| normal Yin QoE | +9.9 [+5.9, +14.4] | CI low >= -5 | PASS | +14.2 |
| comparator signs (16 guards) | all kept | | PASS | PASS |
| half-A same sign (VMAF, QoE, P.1203) | +0.087, +4.24 %, +0.0177 | > 0, > 0, > -0.01 | PASS | PASS |

Base kill rule (R20a lines) on half B: none triggered (QoE +4.15 % >= 4 %). Slow levels, half B: R19n / R20b / r20g: Yin QoE 2536.6 / 2734.1 / 2642.0;
VMAF 89.43 / 89.65 / 89.52; VMAF p5 76.26 / 75.92 / 75.92; share with a stall 21.33 / 22.15 / 20.85 %; stalls 0.634 / 0.623 / 0.595; switches
6.68 / 7.22 / 7.01.

Sensitivities (descriptive): B-unseen (676 slow windows): QoE +4.08 %, VMAF +0.093, share -0.74 pt, stalls -0.041. vs R15: slow QoE +116.5
(+4.61 %), VMAF +0.110, share -0.27 pt, stalls -0.038, switches +0.27. Under 500 kbit/s (n = 67): stalls/session 6.54 vs R19n 6.88 (ThroughputRule
4.43, BOLA 4.33). Normal segments 1-4: 5678 kbit/s, the same as R19n.

## 4. Half A (fit): r20g vs R19n (same-sign check and 4.2 shown for information)

Slow: QoE +103.2 (+4.24 %), VMAF +0.087 [+0.062, +0.111], VMAF p5 -0.192, share with a stall -1.50 pt [-2.37, -0.65], stalls -0.082, switches +0.41,
stall time +0.007 [-0.100, +0.117]. Normal: Yin QoE +11.0, stalls +0. On half A the registered 4.2 form fails 3 lines: VMAF (as on B), stall-time CI high
+0.117 > 0.10, and p99 stall time 19.27 vs 15.18 s (R20b itself has 18.47 on half A and fails that line too). The half-A same-sign condition holds.

## 5. r20g vs R20b (r20b_5 round-1 rows, paired per window, same estimator)

| | half A slow | half B slow | half B normal |
|---|---|---|---|
| Yin QoE | -97.6 [-109.0, -86.7] (-3.70 %) | **-92.1 [-102.2, -82.2] (-3.37 %)** | -4.3 [-6.7, -2.2] |
| mean VMAF | -0.132 [-0.150, -0.113] | **-0.128 [-0.146, -0.108]** | -0.004 |
| VMAF p5 | +0.034 [-0.041, +0.105] | -0.008 [-0.067, +0.050] | -0.00 |
| share with a stall | -1.24 pt [-1.91, -0.59] | **-1.30 pt [-2.02, -0.62]** | 0 |
| stalls / session | -0.031 [-0.045, -0.019] | **-0.027 [-0.044, -0.013]** | 0 |
| stall time | +0.018 [-0.037, +0.105] | -0.022 [-0.049, +0.005] | 0 |
| share > 5 s stall | +0.00 pt | +0.07 pt | 0 |
| p99 stall time | 19.27 vs 18.47 s | 10.66 vs 10.66 s | 0 vs 0 |
| switches | -0.15 [-0.24, -0.05] | **-0.21 [-0.31, -0.12]** | +0.02 [+0.01, +0.04] |
| P.1203 | -0.002 [-0.006, +0.002] | -0.002 [-0.006, +0.002] | -0.0002 |
| bytes | -3.7 % | -3.5 % | -0.06 % |

## 6. Normal stalls

Normal stalls are unchanged by G1 in the simulator: half B has 2 stalled normal sessions (3 stalls) for r20g, the same as R20b and R19n.
Half A has 2 stalled sessions (2 stalls), the same as R20b. Normal share with a stall and stalls per session vs R19n are +0.000 on both halves.
18 (B) / 22 (A) normal rows differ from R20b. As NORMAL_STALL_DIAG.md said, the simulator does not reproduce the browser's collapse-induced
normal stall, so this does not test the browser risk directly.

## 7. w3900 (pilot-2 stall window; half A id 3900) in the simulator

The replay uses `tools3/replay_g1.py`, the same decider and simulator as the scored rows. Rungs at k = 12..18:

| k | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|
| R19n | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| r20b_5 | **7** | 7 | 7 | **7** | **7** | **7** | 4 |
| r20g | **5** | 5 | 5 | **5** | **5** | **5** | 5 |

- At k = 12 (buffer 11.0 s, a = 1.0) G1 binds: R20b's choice was 7, `r19` = 5, c* = 6 (goodput 6638 kbit/s, rung 7's segment needs more than 1.8 s),
  so 7 is blocked. The best allowed plan is 5.
- From then on r20g follows R19n's path exactly (k = 12..26 identical to R19n). At k = 13 and 15 rung 7 passes the test, but the search keeps 5.
- With rung 7, R20b's simulated buffer fell to 2.4 s at k = 20. r20g's lowest buffer in k = 12..26 is 5.3 s.
- Scored row (half A): stalls 0 for both (as before). VMAF 94.02 vs R20b 93.64 (R19n 93.67), switches 8 vs 11, Yin QoE 3371 vs 3477.

So in the simulator G1 removes exactly the lever behaviour that stalled in the browser on w3900, as intended.

## 8. Decision latency (`tools3/latency.py`: wall time of decide() over the first 2,000 decisions on ids_port_fc100.txt, one process, one thread)

| config | p50 ms | p95 ms | p99 ms | max ms |
|---|---|---|---|---|
| r19n (first pass) | 14.3 | 33.1 | 42.9 | 65.4 |
| r20b_5 | 14.4 | 28.9 | 34.6 | 43.5 |
| **r20g** | 13.6 | 25.7 | **30.2** | 37.2 |
| r19n (drift check, last) | 11.5 | 25.5 | 37.1 | 64.9 |

The two R19n passes differ by about 6 ms at p99, so the machine is noisy. G1 adds only two 3- or 4-row weighted means and two `choose` calls
on 8 values, so it costs nothing measurable. Decisions are not identical across configs, so the 2,000 states differ slightly. This is simulator
timing, not the browser S5 measurement.

## 9. Files

- Code: `tree/pipeline/r14/fcabr/fcabr/variants/r20g.py`, `.../configs/r20g/{r20g,gi_off,gi_dry}.json`, `.../variants/named.py` (+2 lines).
- Tools: `go3.sh`, `run_variant3.sh`, `tools3/run_ml_g.py`, `tools3/sc3.sh`, `tools3/replay_g1.py`, `tools3/latency.py`. Ledger: `RUNS3.md`.
- Runs: `runs3/ident_gi_off`, `runs3/ident_gi_dry`, `runs3/r20g_A`, `runs3/r20g_B` (rows, score.json/txt, tails*.json/txt, score_vs_r20b.*,
  crit.txt, summ.json/txt, g1stats/), `runs3/latency.json`.
