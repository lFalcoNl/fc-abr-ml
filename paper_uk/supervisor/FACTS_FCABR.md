# FACTS_FCABR: sourced facts for supervisor items 7-12, 18-21 (FC-ABR, closed confirmatory experiment)

Facts only. Nothing here is a new claim for the article unless a source is given. "не знайдено" = searched, not found.
Internal labels appear only in source paths; the article must not use them.

## 0. Source abbreviations and integrity check

| Abbr. | Path |
|---|---|
| FC | `/home/user/r20_work/cand20/tree/pipeline/r14/fcabr/fcabr/` (controller package) |
| CFG | FC `configs/srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch.json` (base config of the tested arm) |
| RAMP | FC `variants/startup_capacity_k2.py` + FC `variants/configs/startcapk2/r19n.json` |
| W3 | `/home/user/r20_work/cand20/tree/pipeline/r14/w3/` |
| R150 | W3 `progF/lc/models/r150/` (forecaster checkpoints, training logs, calibration map, coverage) |
| CAP6 | `/home/user/r20_work/cand20/tree/abr_v2/src/abr/training/capacity6.py` (training function) |
| F8 | `/home/user/r20_work/cand20/tree/pipeline/forecast8.py` (seed and bank subsample wrapper) |
| PREREG | `git show lf/claude/r19-kit:pipeline/r19/R19_PREREG.md` (in /home/user/fc-abr) |
| KIT | `git show lf/claude/r19-kit:<path>` in /home/user/fc-abr |
| DEC | `/home/user/main-wt/DECISIONS.md` |
| AUD | `/home/user/main-wt/pipeline/r19/AUDIT_R19_RESULT.md` |
| REL | `/home/user/main-wt/pipeline/r15/AUDIT_RELEASES_R9_R14.md` |
| ADV | `/home/user/main-wt/pipeline/r15/AUDIT_R15_MOST_ADVANCED.md` |
| DEEP | `/home/user/main-wt/pipeline/r14/AUDIT_ML_DEEP.md` |
| DATA | `/home/user/paper-wt/paper_uk/figures/data/*.json` |
| NT | `/home/user/paper-wt/paper_uk/NUMBERS_TRACE.md` |

Integrity (checked in this pass): all 16 code files and 14 data/model files of FC match the frozen manifest
FC `frozen/srch_abm_..._batch.json` (tree_sha256 b92fedba, the base of the tested arm); `startup_capacity_k2.py`
sha256 457a3d70… and `r19n.json` sha256 f1eed437… match PREREG L21 and KIT `pipeline/r19/freeze/r19n/PACKAGE.json`.
So the FC line numbers below are the code of the tested controller.

## 1. Item 9: forecaster inputs (28) and outputs

Source for every row: FC `forecaster.py` L45-86 (`transfer_goodputs`, `_session_stats`, `session_features`), constants L34-39.
Order = order in the input vector.

| # | Group | Feature | Definition / normalization (code) |
|---|---|---|---|
| 1-8 | Throughput history | log relative transfer goodput of the last 8 downloads | `log(max(g_i, 1) / level)`; g_i = size / max(dl_time - RTT, 0.5 dl_time, 1 ms) (L45-50, L77); front-padded with 0 if fewer than 8 downloads (L79-80) |
| 9-16 | Segment sizes | log size of the same 8 downloads | `log(max(size_kbit, 1) / 1000)` (L78), padded with 0 |
| 17 | Summary | log capacity level | `log(level / 1000)`; level = median of the last 8 goodputs, floor 50 kbit/s, 1000 kbit/s before any download (L76, L84) |
| 18 | Summary | spread | std of the last 5 log relative goodputs (0 if fewer than 2 downloads) (L81) |
| 19 | Summary | current RTT | `rtt_now / 100` ms (50 ms default before data) (L82, L84) |
| 20 | Summary | minimum RTT | `rtt_min / 100` ms (50 ms default) (L83-84) |
| 21 | Summary | history fill | `min(n, 8) / 8` (L84) |
| 22 | Session statistics | q10 | 10th percentile of `log(max(g,1)/level)` over ALL session downloads (L57, L60-62) |
| 23 | Session statistics | q50 | median of the same (L60-63) |
| 24 | Session statistics | q90 | 90th percentile of the same (L60-64) |
| 25 | Session statistics | std | std of the same (L65) |
| 26 | Session statistics | dip share | share of downloads with g < 0.5 level (L58, L66) |
| 27 | Session statistics | time since last dip | `min(downloads since last dip / 16, 1)` (L59, L67) |
| 28 | Session statistics | session length | `min(n / 64, 1)` (L68) |

- Count check: `N_FEATURES = 2*8 + 5 + 7 = 28` (FC `forecaster.py` L36; W3 `progF/f1/fcommon.py` L30). Seven statistics are zeros before the first download (L55-56).
- Network-side input normalization: every input is standardized `(x - mu) / sd` with mu, sd of the training split, sd + 1e-3 (CAP6 L63; applied in FC `forecaster.py` L103; arrays `mu`, `sd` of shape (28,) stored in `models/forecaster_r150_s*.npz`).
- Floors and minimum values: goodput `max(g,1)` kbit/s; level floor 50 kbit/s (`LEVEL_FLOOR_KBPS`, L38); transfer time floor `max(dl - RTT, 0.5 dl, 1 ms)` (`TRANSFER_FLOOR = 0.5`, L37, L49); scenario capacity floor 1 kbit/s (CFG `risk.min_scenario_kbps` 1.0, L78); calibration levels clamped to [1e-4, 1 - 1e-4] (L39).
- Outputs: table T[i, j] = TAUS[i]-quantile of `log(mean capacity over next GRID[j] s / level)` (FC `forecaster.py` L3-6). TAUS = {0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.98, 0.99} (L34); GRID = {1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48} s (npz `grid_s`; W3 `progF/f1/fcommon.py` L20). 15 x 12 = 180 outputs. Final rates `exp(table) x level` kbit/s, table sorted along the quantile axis after calibration (L192-193).
- Architecture: Linear(28,256)-ReLU-Linear(256,256)-ReLU-Linear(256,180) (FC `forecaster.py` L89-109; npz shapes w0 256x28, w1 256x256, w2 180x256, checked in this pass; CAP6 L27-42).

## 2. Items 10 and 18: training, hyperparameters, seeds, calibration, design reasons

### 2.1 Training hyperparameters (table for item 18)

| Item | Value | Source |
|---|---|---|
| Loss | mean pinball loss over 15 quantiles x 12 horizons, equal weights | CAP6 L45-49; REL L53 ("weights every tau and horizon equally") |
| Target | `y_j = log(mean relative capacity over [0, g_j))`, per-second future capacity floored at 1e-3 before the cumulative mean | CAP6 L20-24; W3 `progF/f1/fcommon.py` L98-106 (same target, mean capacity floored at 1 kbit/s, relative to level) |
| Target transform | log of capacity relative to the session level (median of last 8 goodputs) | FC `forecaster.py` L3-6 |
| Optimizer | Adam, lr 1e-3 | CAP6 L64 |
| LR schedule | cosine annealing, T_max = number of epochs | CAP6 L65 |
| Batch size | 1024 | CAP6 L70 |
| Epochs | 16 (16 validation values in each checkpoint history) | R150 `rc8_lc_s*.pt` meta `history` (read in this pass); CAP6 default `epochs=16` L52 |
| Selection / stopping | weights of the epoch with the lowest held-out pinball (no early stop; best of 16) | CAP6 L86-89 |
| Validation split | 10 % of trace windows (groups) held out, by group, so one capacity future is never on both sides | CAP6 L4-5, L58-60 (`val_frac=0.1`) |
| Input normalization | z-score with training-split mu, sd (+1e-3) | CAP6 L63 |
| Hidden width / depth | 256, two hidden ReLU layers | CAP6 L30, L36-37; checkpoint `hidden` = 256, `d_in` = 28 |
| Training rows per seed | 4,000,000 sampled from 28,185,792 bank rows (14 %); n_train 3,599,257-3,600,536, n_val 399,464-400,743 | R150 `train_r150_s0..4.json` (`n_bank`, `n_bank_total`); checkpoint meta; W3 subsample rule F8 L113-114; "14% of rows are kept" `/home/user/main-wt/pipeline/r15/PIPELINE_SPEED.md` L27 |
| Bank composition | 152 chunks: 144 round-1 chunks + 8 second-round (DAgger) chunks | checkpoint meta `banks` (r150_r1_* x144, r150_r2_* x8); recipe "5 seeds, one DAgger round" F8 L2-3 |
| Seeds | 5 independent nets, torch/numpy seed 1000 + k, k = 0..4 | checkpoint meta `seed` 1000-1004; F8 L111-115 |
| Best held-out pinball | 0.04598-0.04658 (s0 0.04637, s1 0.04658, s2 0.04598, s3 0.04644, s4 0.04627) | R150 `train_r150_s*.json` `val_pinball` |
| Ensemble | none. Window i uses forecaster seed i mod 5 ("imod"); the five-seed ensemble was dropped | PREREG L82 ("seed = i % 5"); KIT `pipeline/r14/w4/analysis14.py` L13-14; REL L73; DEC L376 |
| Software | torch 2.15.0+cu132, 4 threads (training); browser decision service ran torch 2.14.1 | `train_r150_s*.json`; NT L70 (DESC §7) |
| Leak check | 116,200 training positions; 144 + 8 chunks checked, 0 violations, 0 protected hits | R150 `r150_leakcheck.json`, `r150_leakcheck_r2.json` |
| Training script itself (`lc_train.py`, `lc_shard.py`) | не знайдено in any local ref (only referenced in PIPELINE_SPEED.md L11, L26). Hyperparameters above come from CAP6 + checkpoint metadata; the meta keys (`val_pinball`, `history`, `n_train`, `n_val`, `taus`, `grid`) are exactly those written by CAP6 `train`/`save` | - |

### 2.2 Training data (forecaster)

| Item | Value | Source |
|---|---|---|
| Base pool (train6) | Puffer 2022-01-01..14, 28,000 windows of 240 s (~1900 h) | DEC L293 |
| Clean pool rule | train6 minus every SEL, CONF and protected-list recording: 23,977 positions / 9,098 recordings | DEC L309-310 |
| Extension (train15x) | 2021-07-01..2021-12-31 and 2022-01-15..31 | DEC L363 (2026-11-05 15:36Z entry); `/home/user/main-wt/pipeline/r14/R14_RESULT.md` L34 |
| Months as stated in the article | July 2021 - January 2022 | NT L74, L165; AUD L64 (L1: months rest on the written record only; no day list in any ref) |
| Window rule | same trace rule, windowing and hash order as puffer6; cross-fit by recording | DEC L363 |
| Number of windows / sessions of the extension | не знайдено (only the total 116,200 positions of the position list, R150 `r150_leakcheck.json`) | - |
| How rows are made | situations collected along simulated sessions of behaviour policies on the training windows, then one DAgger round with the round-1 seed-0 forecaster | F8 L1-13 |

### 2.3 Calibration (method and data)

| Item | Value | Source |
|---|---|---|
| Method | per horizon column j: PIT p = Q_j^{-1}(z) of the realised log relative mean capacity; level map h_j(tau) = tau-quantile of the calibration PITs; recalibrated table T'[i,j] = Q_j(h_j(tau_i)); Q_j linear in u between rows, linear in probit(u) beyond 0.01/0.99 | W3 `recal15/rq.py` L1-12; FC `forecaster.py` L8-16, L112-128, L155-160 |
| Map selection | 3 maps by tercile of the forecaster's own level: thresholds 6316.4 and 46071.3 kbit/s ("level_bins") | FC `data/calibration_r150_bins.json` (`bins`, `bin_rule`); CFG L41-42; FC `forecaster.py` L149-153 |
| Calibration data | list `recal15/lists/cal_train6.json`; 95,158 decisions (31,719 / 31,719 / 31,720 per bin) | R150 `rq_map.json` (`cal_list`, `n_decisions`) |
| Out-of-fold | calibrated out of fold by recording (2 folds, fold thresholds 6132/46931 and 6570/45414) | REL L67; DEC L376; R150 `rq_cov.json` `fold_thresholds` |
| Held-out coverage, slow windows (722 windows, 36,358 decisions), 2-s column, before -> after | P05 0.128 -> 0.054; P20 0.318 -> 0.210; P50 0.537 -> 0.512; P95 0.922 -> 0.954 | R150 `rq_cov.json` `heldout_none` vs `heldout_bins` |
| Same, normal windows (1,136 windows, 58,800 decisions), 2-s column | P05 0.124 -> 0.047; P20 0.319 -> 0.194; P50 0.558 -> 0.492; P95 0.910 -> 0.947 | same |
| Calibration error figure | 0.032 -> 0.016 for out-of-fold rq | ADV L29 |

### 2.4 Design reasons and ablations available in the repo (item 10)

| Choice | What the repo says | Source |
|---|---|---|
| Quantile output + pinball, no distribution assumption | planner needs pessimistic and median scenarios, not a point estimate (stated in article); pinball = quantile regression | CAP6 L1-6; article src L67 |
| MLP vs sequence nets | GRU/TCN forecasters: -44 % slow pinball offline but -0.52 and -0.62 VMAF in the closed loop; F1 forecasters dropped | REL L32, L77 |
| 2 x 256 hidden, 4M rows | inherited recipe (CAP6 default `hidden=256`); "Forecaster scaling was never tested ... bank_max at 4M rows and hidden size 256"; D128/D512 sweep "no comparison exists" | ADV L16, L28 |
| More data | R15 training set (3.6x positions): pinball 0.06101 vs 0.06106, slow 4 % worse ("confounded: row cap and width not scaled") | ADV L25 |
| 15 quantiles, 12 horizons 1-48 s | inherited grids: `TAUS = rcabr6.TAUS6`, `GRID = rcabr6.LONG_GRID_S` | W3 `progF/f1/fcommon.py` L19-20 |
| Reason for 15/12 specifically | не знайдено (no ablation of the grid found) | - |
| 5 seeds, no ensemble | ensemble dropped: it collapses the per-window seed estimator and kills the held-out-instance re-check | REL L73 |
| Calibration kept | "Only out-of-fold rq kept" (other recalibrations: error down but VMAF down) | ADV L29 |
| Weights 0.5/0.3/0.2 | fixed in the search (`WEIGHTS = (0.5, 0.3, 0.2)`, lowest quantile first); true masses would be ~0.125/0.225/0.65; P10_P30_P50 lost 1-1.7 slow VMAF; more pessimism helped | W3 `search15/srch15.py` L12, L47, L50; DEEP L15; REL L43 |
| Stall price 40, horizon 6 | "lam 40/80/160 ... all on one frontier"; lam 40 kept | ADV L32; DEC L324, L348 |
| kappa 9.7 | "κ9.7 kept: VMAF +0.43, switch part +0.049" | ADV L33; DEC L401 |
| Byte price 0.000126 | "B3 p*=0.000126 holds the gate"; costs VMAF -0.113 on SEL | ADV L36, L48 |
| Never abandon + jump 2 | +0.712 pooled VMAF | REL L22 |

## 3. Item 11: decision mechanism (one decision for segment k >= 1)

| Step | Fact | Source |
|---|---|---|
| Segment 0 | requested at rung index 2 (0-based) = 3rd of 8 rungs, nominal 730 kbit/s (in the article's 1..8 numbering: rung 3) | CFG L70 `first_rung: 2`; FC `controller.py` L94, L102-103; media ladder FC `data/media.json` |
| Record | buffer, playing flag, last rung, rungs of buffered segments, ABANDON_LOAD mirror | FC `controller.py` L110-130, L180-190 |
| Forecast | history += last download; forecast (features -> net -> calibration) | FC `controller.py` L131-132 |
| Scenarios | calibrated rows P05, P20, P50; cumulative curve c(g) = g x rate_q(g) on the 12 horizons (running max), linear between horizons, last rate beyond 48 s; per-second increments, floor 1 kbit/s, length 128 s | FC `risk.py` L41-50, L73-77; CFG L77-94 (`quantiles` [0.05,0.2,0.5], `scenario_s` 128) |
| RTT in the model | RTT of the last download, constant along the path | FC `controller.py` L134; FC `ttp.py` L3-6 |
| Download-time model | first byte after one RTT, then the size drains the per-second capacity path: `d = RTT + time to deliver s(r) on C(t)`; constant C gives `d = RTT + s/C`; cap 600 s | FC `ttp.py` L28-54 (L35 `t = t0 + rtt_s`), L57-77; same in the simulator `abr_v2/src/abr/eval/simulator.py` L101-125 |
| Planning horizon | first rung + greedy continuation of 6 segments (beam 1), each step hold or change by at most 2 rungs: 7 segments = 14 s of media; D <= 5 candidates per step | CFG L57-61 (`beam` 1, `horizon` 6, `jump` 2); FC `planner.py` L96-121 |
| Video end | session model has 76 segments (end of the encode); terminal term dropped when the rollout reaches the last segment. Played session: 50 segments = 100 s | CFG L71; FC `objective.py` L50-54; KIT `pipeline/realdash14/r19_run.sh` L35 (`PLAYS=100`); W3 `sim14/sim14.py` L5 (K = 50) |
| Objective J per scenario | J = sum VMAF shown for unplayed segments - 40 x (stall + startup s) - 9.7 x sum over continuation switches of abs(dSSIM dB) - 0.000529 x re-downloaded kbit - 0.000126 x all downloaded kbit + 2 x min(end buffer, 20 s) | FC `objective.py` L9-12, L38-57; FC `planner.py` L110-119; CFG L48-65 |
| Units | prices per kbit (not per byte); the article's single "beta W, байт" covers two prices in code (re-download and total) | CFG L50, L54; FC `objective.py` L41-48 |
| Combination | weighted mean over the 3 scenarios with (0.5, 0.3, 0.2) for (P05, P20, P50), normalised by the sum | FC `risk.py` L58-61, L79-80; CFG L89-93 |
| First-step switch cost | for every first rung r != last: combined value minus 9.7 x abs(ssim_db[r][k] - ssim_db[last][k-1]) | FC `controller.py` L136-137; FC `planner.py` L133-138, L151-165 |
| fastSwitch | during playback the search runs twice (dash.js fastSwitch on / off for the first request); per rung the better value (ties: on); the chosen setting is sent to dash.js with the rung | CFG L59 `fast_switch_action`; FC `planner.py` L14-15, L151-165; FC `controller.py` L141-145; KIT `realdash14/arms.js` L88-90 |
| Pick | first rung with the highest value; ties go to the lower rung | FC `planner.py` L39-45 |
| "Highest sustainable rung" | no separate rule: the argmax of J already trades VMAF against stall seconds on the scenario paths | FC `planner.py` L1-10 |
| Buffer build-up | stall price 40 per s and end-buffer value 2 per s up to 20 s | CFG L51-53 |
| Abandonment | rule "never": every request completes in model and player; in the browser the custom rule is asked each second and answers "continue" | CFG L14; README L100-104 (cand20 tree `pipeline/r14/fcabr/README.md`) |
| Decision latency (browser) | median 24 ms, 99th percentile 74 ms over 356,844 decisions | NT L59 |

### 3.1 Start ramp (authors' rule; R15 base + ramp)

| Item | Value | Source |
|---|---|---|
| Evaluated | once, at k = 2, on the segment-1 download | RAMP `startup_capacity_k2.py` L30, L74 |
| Top-rung mean bitrate | 5902.2 kbit/s (mean of the 76 segment sizes / 2 s) | L76; computed from FC `data/media.json` in this pass; NT L64 |
| Goodput condition | g1 > 1.5 x 5902.2 = 8853 kbit/s | L82; `fast_factor` 1.5 (r19n.json) |
| Capacity condition | C_hat > 3 x 5902.2 = 17707 kbit/s AND g1 >= 6000 kbit/s | L81-84; `cap_factor` 3.0; guard = CFG `regime_slow_median_kbps` 6000 (L45) |
| C_hat | mean over the first 6 s of the P50 scenario path of the forecaster fed with both downloads | L31, L64-70 |
| Active | while flagged, 2 <= k <= 8 and the last rung is still the start rung | L85; `k_max` 8 |
| Effect 1 | scenario weights (0.2, 0.3, 0.5) for (P05, P20, P50) | L86, L107; r19n.json `weights` |
| Effect 2 | first-step switch cost x 0 (`multiplier` 0.0); the in-rollout switch cost keeps 9.7 (BatchSearch is built with the base planner config at controller construction; code reading) | L87-94; FC `controller.py` L76-78, L136-137 |
| Abandoned segment | if segment 1 came at a lower rung, the download is taken as size / goodput | L78-79 |
| Firing rate | browser 45.7 % (normal 84.4 %, slow 6.9 %); simulator 48.8 % (87.8 %, 9.8 %) | NT L114 (DESC §1) |
| Why k = 2 | k = 1 trigger fired in 1/40 browser windows vs 12/40 at k = 2 (equal to the simulator's 12/40); simulator runs with `first_dl=False` (no TCP slow start / TTFB on segment 0) | PREREG L211; AUD L48 (N2: 1/15 normal, cause asserted, not tested) |

## 4. Item 19: player model, buffer limits, normalization

| Item | Value | Source |
|---|---|---|
| Segment | 2 s; 8 rungs nominal 145, 365, 730, 1100, 2000, 3000, 4500, 6000 kbit/s; mean 145.2 ... 5902.2 | FC `data/media.json`; KIT `realdash14/media14/media_spec.json` |
| Buffer target | 12 s; 30 s while the last rung is the top rung (dash.js 4.7.4 defaults stableBufferTime 12 s, bufferTimeAtTopQuality 30 s, same for all arms) | CFG L69, L75; FC `player_model.py` L6-7, L147-148; KIT `realdash14/arms.js` L11 |
| Buffer maximum in model | target + one segment (request waits until the next segment fits) | FC `player_model.py` L169-173, L209, L214 |
| Start buffer | playback starts when buffer >= 2 s (after the first segment) | CFG L74; FC `player_model.py` L207-211; W3 `sim14/sim14.py` L11 |
| Quality-change dead time | 0.36 s per rung change, measured in the browser | CFG L72; FC `player_model.py` L14-15, L187-191 |
| fastSwitch safe distance | 1.5 segments (3 s); replacement only with buffer >= 3 s | CFG L73; FC `player_model.py` L177-182 |
| ABANDON_LOAD lock | 10 s, from 0.9 of the inter-decision interval (inactive with never-abandon) | CFG L67-68; FC `controller.py` L180-190 |
| Stall in model | max(0, download time - buffer) + dead-time stall | FC `player_model.py` L212-214 |
| Throughput normalization for the forecaster | relative to session level, log scale (section 1) | FC `forecaster.py` L72-86 |
| Number of segments | model 76 (planning to end of encode); session 50 | section 3 |

## 5. Item 12: formula ingredients from code (symbols)

| Formula | Code fact | Source |
|---|---|---|
| Yin QoE | QoE = (sum q_k - lambda sum abs(q_{k+1} - q_k) - mu T_reb - mu_s T_start) / N; q = nominal ladder bitrate of the played rung, kbit/s; lambda 1, mu = mu_s = 3000 ("Balanced", Yin 2015 Sec. 7) | KIT `pipeline/r14/metrics/yin_qoe.py` L1-11, L13, L28-32; `score_session.py` (rates = nominal ladder rate) |
| Pinball | max(tau e, (tau - 1) e), e = y - y_hat, mean over taus and horizons | CAP6 L45-49 |
| Forecaster target | y_j = log(mean capacity over [t0, t0 + g_j] / level), mean floored at 1 kbit/s | W3 `progF/f1/fcommon.py` L98-106; CAP6 L20-24 |
| Planner J | section 3 (authors' own) | FC `objective.py`, `planner.py` |
| Scenario-weighted value | V(r) = sum_j w_j J_j(r) / sum_j w_j - first-step switch cost | FC `risk.py` L58-61; `planner.py` L151-165 |
| Download time | d = RTT + s / C for constant C (tick-wise drain otherwise) | FC `ttp.py` L28-77 |
| Paired difference | d_i = ML - comparator for higher-better metrics, comparator - ML for lower-better (positive = FC-ABR better) | KIT `pipeline/r14/w4/analysis14.py` L132-135 (LOWER_BETTER), L361-363 |
| Clustered bootstrap | recordings resampled with replacement (multinomial(k, 1/k) weights per resample), statistic = window mean of d, B = 10,000, numpy default_rng(seed 19050), same resamples for all tests | analysis14 L38-41, L366-401; DATA `r19_verdict.json` `verdict.B` 10000, `seed` 19050 |
| Superiority p | p = (1 + #{bootstrap means <= 0}) / (B + 1) | analysis14 L40, L476 |
| h (article name; code `z`) | h = mean advantage / SD of the bootstrap means (ddof 1) | analysis14 L66-67, L469-474 |
| Holm | step-down: adjusted p_(r) = max over ranks of min(1, (n - rank) p), reject if <= 0.05 | analysis14 L444-452 |
| NI condition | 5th percentile of bootstrap mean advantage > -margin (informational); binding: p = (1 + #{bootstrap mean + margin <= 0}) / (B + 1), Holm over 12 at 0.05 | KIT `pipeline/r19/r19_bar.py` L1-10, L40-60; PREREG L58-59 |
| Rebuffer ratio | stall_s / (stall_s + media_s) | KIT `pipeline/r14/metrics/cta2066.py` L74 |
| VMAF p5 | sorted(VMAF of played segments)[int(0.05 (n - 1))] | KIT `pipeline/r14/metrics/score_session.py` (vmaf_p5 line in `score`) |

## 6. Item 8: hypotheses and checks (names)

| Item | Value | Source |
|---|---|---|
| 10 primaries (one-sided superiority, Holm over 10) | P1-P3 vs ThroughputRule: Yin QoE, rebuffer ratio, mean VMAF; P4-P5 vs BOLA: Yin QoE, mean VMAF; P6-P8 vs RobustMPC: Yin QoE, rebuffer ratio, mean VMAF; P9-P10 vs Fugu: Yin QoE, rebuffer ratio | PREREG L37-46 |
| Descriptive cells | BOLA rebuffer ratio, Fugu mean VMAF | PREREG L42-46 |
| 12 NI checks | {ThroughputRule, BOLA, RobustMPC, Fugu} x {startup time <= 0.25 s worse, stall count <= 0.05 per session worse, VMAF p5 <= 1.0 worse}, pooled, Holm over 12 | PREREG L56-61; `r19_bar.py` L19 |
| Thresholds | h >= 2.81 browser, h >= 4 simulator, on every primary | PREREG L53-54; `r19_bar.py` L18 |
| Achieved | browser min h 8.24; simulator min h 11.42; all 12 NI met in both | DATA `r19_verdict.json` `arms.ml.min_z`; `CONF19_SIM.json` `arms.r19n.min_z`; NT L38-39 |
| Sensitivity (browser, article 7.3) | worst-arm imputation min h 8.24 (6000 windows); complete case 9.83 (5969); without replayed windows 8.27 (5881 = 6000 - 119); 5 other seeds 8.11-8.28; all PASS | DATA r19_verdict.json sensitivities.symmetric_worst_arm_imputation, sensitivities.complete_case (8.24, 9.83); AUD L17 (5881, 8.27, 8.11-8.28; not in figures/data) |

## 7. Item 7: data split table and test-data characterisation

### 7.1 Split

| Set | Period | Size | Purpose | Source |
|---|---|---|---|---|
| Forecaster training | 2021-07-01..2022-01-31 (train6 clean pool 2022-01-01..14 + extension 2021-07..12, 2022-01-15..31) | 116,200 positions; 28,185,792 situations; 4,000,000 rows per seed (90/10 split by window) | train the quantile net | section 2.2 |
| Calibration | from train6 list `cal_train6` | 95,158 decisions; held-out check 722 slow + 1,136 normal windows | fit level maps out of fold | section 2.3 |
| Development of the base controller | SEL 1,200 windows (selection set; R14/R15 levers) | 1,200 windows x 5 seeds | lever and operating-point selection | DEC L175, L310, L348; months of SEL не знайдено |
| Development of the start ramp (preliminary experiment) | 10 months 2022-05, 2022-08, 2022-10, 2022-12, 2023-04, 2023-06, 2024-02, 2024-03, 2024-09, 2024-11 | 4,000 windows (2,000 slow + 2,000 normal); 3,625 recordings; 40-window browser smoke | 13 variants, choice of k = 2, thresholds | `/home/user/main-wt/pipeline/r18/R18_PREREG.md` L88-89, L128; KIT `pipeline/r19/draw/DRAW19.json` `exclusion_sources` (3,625); PREREG L194-207 |
| Confirmatory test | first weeks (days 01-07) of 10 months: 2025-02, 2025-04, 2025-05, 2025-06, 2025-07, 2025-09, 2025-10, 2026-02, 2026-06, 2026-09 (seeded sample of 21 months 2025-01..2026-10 without 2025-12; 2025-08 excluded as dry-run month) | 6,000 windows = 3,000 slow + 3,000 normal = 10 x (300 + 300); 5,139 recordings (slow 2,313; normal 2,870); 30,000 browser sessions + 6,000 x 5 simulator sessions | single confirmatory look | DRAW19.json (`draw_months`, `months`, `excluded_months`, `disjointness`); PREREG L78-89; DATA `CONF19_SIM.json` `paired.*.n_recordings` |

Disjointness: by month (every training/dev month <= 2024-12, test 2025-26); only recording exclusion = the 3,625 recordings of the development draw, overlap 0 (DRAW19.json `disjointness`; PREREG L91; AUD L65).

### 7.2 Test data characterisation

| Item | Value | Source |
|---|---|---|
| Window | 240 s of per-second capacity and RTT; session pieces split at gaps > 10 s; consecutive 240-s cuts | KIT `pipeline/puffer.py` L29-30; `pipeline/puffer4.py` L38-81 |
| Capacity reconstruction | per chunk: throughput = 8 size / max(ack - send - RTT, 0.5 (ack - send)); per second = mean of overlapping chunk throughputs; seconds without a chunk take the last TCP delivery_rate; missing RTT filled with the session's first RTT | `puffer4.py` L5-11, L54-78 |
| Slow / normal rule | slow iff, over the first 100 s, min 8-s moving mean < 1500 kbit/s OR median < 6000 kbit/s | KIT `pipeline/r14/w4/draw14.py` L127-154 |
| Selection | per month first 300 slow + 300 normal eligible windows in hash order among the first 20,000 kept | PREREG L82; DRAW19.json `months` |
| Natural slow share | 4.015 % (8,030 of 200,000 classified windows) | DRAW19.json `natural_slow_share_counts` |
| Per month seen | 244,361-409,730 windows per first week; slow among kept 612-951 of 20,000 | DRAW19.json `months` |
| Normal stratum median capacity | 70.7 Mbit/s (vs 6 Mbit/s top rung) | AUD L44 (M3) |
| Capacity statistics (computed in this pass from `draw19_windows.npz`, sha256 9d1c1df2… = DRAW19 `npz_sha256`; rule reproduced on 6000/6000 windows; NOT yet in any committed doc) | per-window median capacity over 240 s, median [p10; p90]: slow 3.90 Mbit/s [0.78; 15.97]; normal 70.66 Mbit/s [20.53; 151.79]. Per-window min 8-s mean (first 100 s), median: slow 1.47 Mbit/s, normal 39.27 Mbit/s. Share of windows with 100-s median below 5902 kbit/s: slow 83.6 %, normal 0 %. Per-window median RTT, median [p10; p90]: slow 144 ms [57; 286]; normal 63 ms [22; 125] | KIT `pipeline/r19/draw/draw19_windows.npz` + `draw19.json` (computation script not kept; scratch deleted) |
| Mean capacity in the 120-s timeline examples | slow 4786, normal 63741 kbit/s (example sessions only) | DATA `timelines_summary.json` |

## 8. Items 20-21: validity of measurement and simulation

| Item | Fact | Source |
|---|---|---|
| Browser | Chrome for Testing 141.0.7390.37 + unmodified dash.js 4.7.4, real media (Tears of Steel H.264, 24 fps) | PREREG L108; KIT `realdash14/harness14.py` L2-9; `media_spec.json` |
| Network emulation | mahimahi: mm-delay = half the window's median RTT, constant; mm-link delivers the trace capacity as 1500-byte opportunities per second; uplink 200 Mbit/s; drop-tail downlink queue 0.5 s at median capacity (64 kB-4 MB); 20 s unshaped warm-up at 200 Mbit/s; window repeated 3 times | KIT `realplayer13/harness.py` L67-72, L104-107; `realplayer/harness.py` L6-15 |
| Not emulated | no random loss, no cross-traffic, local HTTP/1.1 server, no TLS/CDN; delay constant within a window | AUD L72 (EV5) |
| Capacity source | reconstructed from Puffer `video_sent` / `video_acked` chunk logs (section 7.2) | `puffer4.py` |
| Content | one video title (Tears of Steel excerpt 300-450 s, CC-BY 3.0) | FC `data/media.json` `source` |
| Viewers | no human viewers; QoE from metrics (Yin, VMAF, P.1203) | article src L264 |
| Simulator | per-second trace, one RTT per request then capacity drain (physics v5); 50 segments; startup after 1 segment; dash.js fastSwitch replacement and ABANDON_LOAD modelled; no TCP slow start / TTFB on segment 0 (`first_dl=False`); trace wraps | `abr_v2/src/abr/eval/physics5.py` L1-16; `simulator.py` L101-125; W3 `sim14/sim14.py` L1-16; W3 `sim15/sim15.py` L1-20; PREREG L211 |
| Browser vs simulator agreement | 89 of 92 metric x comparator pairs have the same sign; disagreements: startup vs RobustMPC, startup vs Fugu (simulator difference exactly 0), VMAF p5 vs Fugu (-0.43 sim, +0.90 browser) | NT L21-27 |
| Startup artefact | RobustMPC/Fugu first decision 160-220 ms because the adapter process starts at the first request; simulator difference 0.000 | AUD L42 (F1/EV1) |
| Fugu port caveats | once-per-segment bridge; no abandonment; 15-s internal buffer vs 12/30 s; TTP trained on 2022 in-situ data; fetch time instead of send-to-ack; 30 timeouts, all slow windows | AUD L59 (F4) |
| Player-setting asymmetry | FC-ABR sets fastSwitch per decision and has a 1-s custom abandon rule (always "continue"); comparators run dash.js defaults | PREREG L112 |
| Margins shrink sim -> real (history) | R9 +0.049 -> +0.013; R13 P.1203 +0.035 -> +0.003 | REL L33 |

## 9. Not found (summary)

- Training script files `lc_train.py` / `lc_shard.py` (hyperparameters reconstructed from CAP6 and checkpoint metadata).
- Exact window/session counts of the 2021-07..12 / 2022-01-15..31 extension (only 116,200 total positions).
- A day list proving the training months (AUD L64, L1).
- Any ablation that fixed 15 quantiles, 12 horizons, or 2 x 256 (repo states scaling was never tested).
- Months of the SEL development set.
- A design reason for the 128-s scenario length beyond "a rollout of H = 6 never gets there" (W3 `search15/srch15.py` L46).
- Committed capacity statistics of the test windows other than the normal median 70.7 Mbit/s (the table in 7.2 was computed in this pass).

## 10. Development history (article section 1.6)

| Fact in the article | Value | Source |
|---|---|---|
| Development period | July – November 2026 (first FC-ABR proof of concept 2026-07-22; R19 result 2026-11-09) | git ddf710ba (2026-07-22); DECISIONS.md L1374 |
| Pre-registered protocols used since | 9 October 2026 (PREREG.md frozen) | git d48f4f4b (2026-10-09); pipeline/LEDGER.jsonl line 1 |
| Earlier controller versions tested on closed data under a fixed protocol | 9 (c9_ens67, c2, c2r, h1, final8c, final9, r10b, r11c, R15) | pipeline/TEST_LOOKS.jsonl; DECISIONS.md L408 |
| Browser sessions before the final check | over 140 000 (lower bound ≈ 149 400: RP9 21 000, RP10 ≥ 28 000, RP13 34 300, R14 1 175, R15 ≈ 8 000, R16 5 670, R17 100, R18 screen 1 200, R18 20 000); about 83 300 of them with own comparator ports and synthetic media | TEST_LOOKS.jsonl; FINAL_REPORT_2026 §2, §4; DECISIONS.md L169, L429, L438, L571, L639, L756, L879 |
| Previous version (R15 re-test, R18) | 4000 windows, 20 000 browser sessions; all 10 primaries won; criterion failed on pooled start-up (+0.070 s vs ThroughputRule, +0.072 s vs BOLA) | DECISIONS.md L875–879, L954–976 |
| Start ramp variants | 13 run (R19a–R19n, R19j not run) on the 4000 R18 windows (development data) | DECISIONS.md L1120–1131, L1396 |
| Data of all earlier checks vs final check | all used data ≤ 2024-12; final check pool 2025-01 … 2026-10 | R19 prereg L91 |

### 11. Numbers added for the strengths framing (2026-11-17)

| Claim in the paper | Value | Source |
|---|---|---|
| FC-ABR keeps fastSwitch on | 96.9 % of 356 844 decisions (off in 11 185) | `src/DESCRIPTIVE_R19.md` §4 |
| Re-downloaded share of all data, slow networks, finished browser sessions | FC-ABR 0.8 % (0.32 of 37.9 MB); ThroughputRule 13.8 %; BOLA 15.1 %; RobustMPC 17.8 %; Fugu 11.1 % | per-session scores `desc_work/work/scores.jsonl.gz` (`redownload_bytes`, `total_bytes`, stratum from `work/windows.json`); replacement means there equal `DESCRIPTIVE_R19.md` §4 (1.03/15.88/20.44/22.42/12.27) |
| Puffer objective (SSIM), browser | FC-ABR 18.03 dB, RobustMPC 16.82, Fugu 16.47; advantage +1.21 dB [1.16; 1.26] and +1.55 dB [1.48; 1.63] (= 7.2 % and 9.4 %) | `figures/data/gate_ml.json` gate.analysis.secondary.metrics.puffer_objective |
| Puffer objective (SSIM), simulator | advantage +1.17 dB [1.11; 1.22] over RobustMPC, +2.28 dB [1.87; 2.77] over Fugu | `figures/data/gate_r19n.json` analysis.secondary.metrics.puffer_objective |
