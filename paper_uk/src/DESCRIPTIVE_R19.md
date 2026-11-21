# R19 descriptive statistics (computed from committed data)

Nothing was unsealed, no verdict was re-run, and no browser or simulator session was played. All numbers are in `descriptive_r19.json` with a method string per item. Scripts are in `scripts/`.

## Data used

- Browser: 6000 windows, 5139 recordings, selected with the kit's own registered rule from the 120 branches (original 4606, reassigned 1275, re-played 119 windows). All 120 branch tips equal `provenance.json`. Every used log matches its `row_sha256` (6000 checked).
- Finished sessions per arm: R19n (ML) 5997, ThroughputRule 6000, BOLA 6000, RobustMPC 5998, Fugu 5970. The rest are timeouts (class ARM).
- Simulator: the 6000 R19n rows on `lf/r19-sim` (`conf_r19_none_j0/r19n.s*of4.jsonl`).

## 1. k=2 ramp trigger firing rate

The trigger state is not logged. Browser decisions record only k, rung, check, buffer, latency and fast_switch. Simulator rows carry no trigger field. The decision service call log (RD14_CHECKLOG) is not on any R19 branch.

So the rate was replayed, as the prereg (L116) words it. Browser: the k=1 and k=2 calls were rebuilt from the logged downloads and fed to the frozen controller (tree hash equals the frozen identity; seed = window id % 5, as logged). Simulator: the two downloads were rebuilt from the row's arrival times, the media sizes and the trace RTT. In both cases the controller's own flag was read after k=2.

The threshold uses the real mean bitrate of the top rung, 5902.2 kbps, not the nominal 6000. So the goodput condition is > 8853 kbps and the capacity condition is > 17707 kbps with goodput >= 6000 kbps.

| | Browser | Simulator |
|---|---|---|
| Fired, all windows | 45.7% (2740/5997; 95% CI 44.2-47.2, Wilson 44.4-47.0) | 48.8% (2928/6000; 95% CI 47.3-50.2, Wilson 47.5-50.1) |
| Fired, slow | 6.9% (208/2997; 95% CI 6.0-7.9, Wilson 6.1-7.9) | 9.8% (295/3000; 95% CI 8.7-11.0, Wilson 8.8-11.0) |
| Fired, normal | 84.4% (2532/3000; 95% CI 83.1-85.7, Wilson 83.1-85.7) | 87.8% (2633/3000; 95% CI 86.6-88.9, Wilson 86.5-88.9) |
| Goodput condition true, all | 34.6% (2074/5997; 95% CI 33.3-36.0, Wilson 33.4-35.8) | 43.9% (2636/6000; 95% CI 42.5-45.4, Wilson 42.7-45.2) |
| Capacity condition true, all | 45.7% (2738/5997; 95% CI 44.2-47.1, Wilson 44.4-46.9) | 47.9% (2876/6000; 95% CI 46.5-49.4, Wilson 46.7-49.2) |
| Fired by the capacity condition only, all | 11.1% (666/5997; 95% CI 10.3-11.9, Wilson 10.3-11.9) | 4.9% (292/6000; 95% CI 4.3-5.4, Wilson 4.4-5.4) |
| Fired and segment 1 still on the start rung (lever acts at k=2), all | 45.0% (2696/5997; 95% CI 43.5-46.4, Wilson 43.7-46.2) | 47.9% (2872/6000; 95% CI 46.4-49.3, Wilson 46.6-49.1) |

- Browser denominators: 5997 ML sessions with a log. The 3 ML timeouts (windows 3616, 3077, 2570) have no log. Counting them as not fired gives 45.7% of 6000.
- Same windows, both sides (5997): fired in both 2595, browser only 145, simulator only 332, neither 2925.
- Prereg expectation: about 46% simulator-wide. Observed: simulator 48.8%, browser 45.7%.
- When the trigger fired in the browser, the lever was active for 0.98 decisions on average (it switches off once the player leaves the start rung).
- Replay check, browser: the replayed rung equals the logged rung in 5995/5997 sessions at k=1 and 5995/5997 at k=2 (worst k of 1..9: 5992/5997). Simulator: 6000/6000 and 6000/6000.
- Limits of the browser replay: one input (the start of the first request attempt) is not logged, and torch here is 2.15.0+cpu, not 2.14.1+cu130. Shifting the download time by 2, 5, 20 and 50 ms changes the flag in 2, 2, 8 and 8 sessions. The goodput condition alone uses logged values only and is exact.

## 2. Achieved power (prereg L163 and section 8)

Both registered items are already in the committed `r19_verdict.json` (`arms.ml.p2_achieved_power`, `arms.ml.ni_stall_vs_bola_power`). The audit finding C1 says only the NI key exists; that is not correct. The paper still does not report them. My recomputation gives the same values.

- P2, rebuffer ratio vs ThroughputRule, browser, N=6000: bootstrap SE 2.401e-04 (my own bootstrap 2.411e-04). Power = Phi(effect/SE - 2.81): 1.0000 at 0.00184 and 0.846 at 0.00092 (own SE: 0.843).
- NI cell stall_count vs BOLA, browser, N=6000: SE 0.0286 = (advantage 0.1127 - lower bound 0.0656)/1.6449 (own bootstrap 0.0277). Power = Phi((a+0.05)/SE - 1.645): 0.942 at +0.042, 0.788 at +0.02, 0.541 at +0, 0.275 at -0.02. Planned values were 0.90, 0.71, 0.47, 0.24.
- Simulator: `CONF19_SIM.json` holds the same NI power with the simulator SE (R19n: 0.993, 0.931, 0.723, 0.381). The prereg names no simulator effects, so this is an extra.

## 3. Tail table, browser (finished sessions, no imputation)

**Startup time, s**

| Arm | n | mean | p50 | p90 | p99 | max |
|---|---|---|---|---|---|---|
| R19n (ML) | 5997 | 1.266 | 0.868 | 2.435 | 6.639 | 82.061 |
| ThroughputRule | 6000 | 1.199 | 0.833 | 2.402 | 5.545 | 20.154 |
| BOLA | 6000 | 1.201 | 0.833 | 2.401 | 5.619 | 20.499 |
| RobustMPC | 5998 | 1.408 | 1.008 | 2.579 | 6.756 | 82.167 |
| Fugu | 5970 | 1.400 | 1.053 | 2.606 | 5.449 | 35.177 |

**Total stall seconds per session**

| Arm | n | mean | p50 | p90 | p99 | max |
|---|---|---|---|---|---|---|
| R19n (ML) | 5997 | 0.547 | 0.000 | 0.416 | 10.220 | 170.833 |
| ThroughputRule | 6000 | 0.747 | 0.000 | 1.844 | 10.136 | 160.360 |
| BOLA | 6000 | 0.579 | 0.000 | 1.265 | 7.541 | 171.371 |
| RobustMPC | 5998 | 2.537 | 0.000 | 7.415 | 19.745 | 173.269 |
| Fugu | 5970 | 4.247 | 0.000 | 12.010 | 30.770 | 139.283 |

**Stall count per session**

| Arm | n | mean | p50 | p90 | p99 | max |
|---|---|---|---|---|---|---|
| R19n (ML) | 5997 | 0.51 | 0.00 | 1.00 | 10.00 | 50.00 |
| ThroughputRule | 6000 | 0.80 | 0.00 | 3.00 | 7.00 | 50.00 |
| BOLA | 6000 | 0.63 | 0.00 | 2.00 | 4.00 | 50.00 |
| RobustMPC | 5998 | 1.76 | 0.00 | 5.00 | 9.00 | 50.00 |
| Fugu | 5970 | 3.41 | 0.00 | 9.00 | 20.00 | 50.00 |

- Share of finished sessions with at least one stall: R19n (ML) 13.7%, ThroughputRule 29.3%, BOLA 29.3%, RobustMPC 44.2%, Fugu 46.3%.
- Cross-check: with the registered imputation (n=6000 per arm) my means equal `gate_ml.json` to all printed digits, and my p90/p99/max equal its `secondary.tails` values when the quantile is taken as the inverse CDF (the default linear quantile differs in the 3rd-4th digit). The JSON has both tables and the per-stratum table.
- Tail losses of R19n in `gate_ml.json`: startup p99 6.72 s vs 5.54 s (ThroughputRule) and 5.62 s (BOLA); stall-duration p99 10.84 s vs 7.54 s (BOLA). R19n stall count p99 is 10 vs 4 (BOLA) and 7 (ThroughputRule).

## 4. fastSwitch replacement downloads, all finished sessions

| Arm | n | replacements per session (mean) | stall seconds overlapping a replacement (mean) | share of all stall seconds | slow: replacements | normal: replacements |
|---|---|---|---|---|---|---|
| R19n (ML) | 5997 | 1.12 | 0.023 | 4.3% | 1.03 | 1.21 |
| ThroughputRule | 6000 | 8.76 | 0.098 | 13.1% | 15.88 | 1.64 |
| BOLA | 6000 | 11.22 | 0.071 | 12.3% | 20.44 | 2.00 |
| RobustMPC | 5998 | 13.75 | 0.467 | 18.4% | 22.42 | 5.08 |
| Fugu | 5970 | 6.64 | 0.363 | 8.5% | 12.27 | 1.06 |

- The audit (F2, 588 windows) reported 1.03 / 9.41 / 12.09 / 14.44 / 6.97 replacements and 0.013 / 0.130 / 0.109 / 0.529 / 0.479 s. The full-data figures have the same order and size.
- R19n set fastSwitch on in 96.9% of its 356844 decisions and off in 11185. The overlap is a time overlap, not a proven cause.

## 5. ML decision latency, browser

- 356844 decisions in 5997 sessions: p50 24.0 ms, p90 41.3 ms, p99 73.7 ms, max 1608 ms, mean 26.9 ms. 359 decisions took more than 100 ms and 9 more than 1 s.
- By stratum: slow p50 27.7 / p99 80.1 ms, normal p50 20.8 / p99 56.4 ms.
- The audit quotes 24 ms / 74 ms / 1.6 s over 354,090 decisions. The quantiles agree; my count is 356844 (k >= 2 only: 350847). I could not reproduce the audit's count.
- For reference, all decisions: RobustMPC p50 5.5 ms, p99 165 ms; Fugu p50 8.4 ms, p99 198 ms.

## 6. First decision (k=1) latency and first frame minus segment 0

| Arm | k=1 latency p50, ms | first_frame - segment 0 loaded p50, ms | range of the 60 per-slice medians, ms | n |
|---|---|---|---|---|
| R19n (ML) | 26.4 | 32.1 | 27.5-39.9 | 5997 |
| ThroughputRule | no service call | 10.2 | 8.5-13.7 | 6000 |
| BOLA | no service call | 10.3 | 8.7-12.8 | 6000 |
| RobustMPC | 170.1 | 176.1 | 154.8-232.6 | 5998 |
| Fugu | 204.8 | 210.9 | 181.6-270.5 | 5970 |

- Correlation of the k=1 latency with the gap: R19n (ML) 0.999, RobustMPC 0.997, Fugu 1.000. The gap exceeds the latency by about 4.7 ms (median).
- This agrees with audit F1 (Thr 9-11, ML 30-33, RobustMPC 162-179, Fugu 192-219 ms): the pooled medians fall inside those ranges. The per-slice medians spread wider than the audit ranges.

## 7. Environment facts that are recorded

- Row `env` block, one value for all 6000 rows: {"chrome_sha256": "71a7c79ad74d531aae2c642228c14b2c0e80721f58e10df28a2b622e07ca21cc", "chrome_version": "Google Chrome for Testing 141.0.7390.37", "torch_build_sha": "9d29e9e1a046894a", "torch_git": "5c4886908584029761b579af026dcfb627c84070", "torch_version": "2.14.1+cu130"}.
- Log meta, all 29,965 session logs: dash.js 4.7.4, TCP congestion control bbr, sessions ended by play time. Rows also hold lane (0-3), arm order, per-arm cpu_busy and dropped frames.
- cpu_busy mean per arm: R19n (ML) 0.267, ThroughputRule 0.261, BOLA 0.260, RobustMPC 0.261, Fugu 0.264. Maximum over all sessions 0.428.
- Simulator manifests: {"OMP_NUM_THREADS": null, "TORCH_THREADS": null, "machine": "x86_64", "numpy_version": "2.5.3", "python": "3.13.18", "torch_threads": 1, "torch_version": "2.14.1+cu130"}.
- NOT recorded anywhere in rows, logs or branch files: CPU model, core count, RAM, OS or kernel, Python version of the browser workers. The paper cannot state them from the data.

## Could not be computed

- A directly logged trigger rate: the state was never logged. The rates above are replays.
- The exact browser trigger for the 3 ML sessions that timed out (no log).
- Hardware and OS of the workers (not recorded).
- The audit's decision count of 354,090 and its 588-window subset (the subset is not identified in the audit).
