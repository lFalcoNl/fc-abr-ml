# X3 LEDGER: fast forecaster screen + forecaster TRAINING-variant sweep (pre-registration)

Session X3 (research worker, coordinator session_01N7LgNujEPt2h6HbLCt3xfW). Branch claude/r14-x3 from claude/r14-w3 a800fd28. Development only, SEL + train6 only.
Never opened: 2024-05 dev week, holdout, stage B, CONF/confirm traces, reserve_fresh; RP13 not re-analysed (SEL rows that contain rp13 windows are
used only as SEL, as in every W3 screen). Protected-list files are read for recording NAMES only (exclusion), as W3's lc_lists.py does.

## 0. Pool and reference (DECISIONS 13:25Z)
- Training data = W3's clean pool f100 (progF/lc/lists/subsets.json, sha 911581066435db43: 23977 train6 positions / 9098 recordings, no SEL/CONF/protected
  recording). Banks rebuilt here with forecast8._bank_part exactly as progF/lc/lc_train.py (g8c behaviours r1; DAgger ml6 with the r1 seed-0 net;
  x3bank.py reproduces lc_train's row order). Check: our rc8_f100r1_s0 vs W3's (sha / val pinball) once W3 pushes it; any mismatch is reported.
- All variants train on the same two banks (the DAgger bank is NOT regenerated per variant; disclosed). Recipe otherwise = g8c (hidden 256, 16 epochs,
  Adam 1e-3 cosine, batch 1024, best of epochs on a 10%-of-windows validation split, bank_max 4e6, seed 1000+k). Trainer: x3/train_fc.py (B0 = recipe).
- Reference = the pick (srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2, K=50 as W3 lc / round 2) with B0 (= f100 rebuilt) + B0's own
  rq bins map. Every variant's rq bins map is re-fitted with recal15 collect.py + fit_bins.py --x 1 on progF/lc/lists/cal_100.json (W3 f100 procedure).

## 1. Screen A (offline forecast quality)
- Held-out E = progF/lc/lists/eval_E.json (sha ec93b6e26484c26d; 339 TRAIN-select windows, 42 slow, recordings in no training position). Decisions from
  recal15/collect.py (anchor c0.4_gnone_q0 with the variant forecaster). Metrics by progF/lc/lc_eval.py unchanged: pinball (15 taus; horizons 2,3,4,6,8,12,
  16 s), coverage P05/P20/P50, raw and after the variant's rq map, pooled and slow (stratum = reporting only). Plus low-tail pinball (taus <= 0.2).
  Recording-clustered bootstrap (B=2000) for variant - B0 differences (same decisions are not paired across variants: per-window sums are compared).
- Screen A is descriptive: it does not promote or kill on its own.

## 2. Screen B (decision screen)
- D = x3/lists/D300.json (sha 24617d978138678f): 200 slow + 100 normal SEL windows, random.Random(31400) per stratum (x3/make_lists.py).
- Estimator: instance = window i mod 2 (screen nets seeds 0, 1). Paired difference variant - reference per window; pooled = 0.5 slow mean + 0.5 normal
  mean; recording-clustered bootstrap B=2000 within strata, 95% CI. Metrics: VMAF (V4 on-screen primary, vmaf_mean), rebuffer ratio, Yin.
- Scalar S = dVMAF_pooled - kappa * dReb_pooled, kappa = (VMAF(pick l40) - VMAF(pick l80)) / (reb(pick l40) - reb(pick l80)) on full SEL 1200, imod,
  K50, g8c rows (W3 runs/sel_v2ms), computed and frozen at validation (section 3), before any variant row exists.
- Validation BEFORE use (existing g8c K50 rows only, no new sims): for every 5-seed cell of runs/sel_v2ms (variants vs the pick l40), the screen
  statistic (D, instance i mod 2) vs the full statistic (SEL 1200, imod). Also a subsampling-only check on single-seed cells (sw15 = c0_gnone_q0,
  D1 ladder 9 cells; both sides on the rows' own seeds, pick at the same seed). Report Spearman of S, dVMAF, dReb and sign agreement on cells whose full
  |d|/SE >= 2. PASS: Spearman(S) >= 0.7 (5-seed group) and sign agreement >= 80%. FAIL: D600 (superset, 400/200) once; FAIL again: screen B advisory,
  promotion then needs S > 0 on D600 AND the Screen-A slow pinball (cal) better than B0.

## 3. Variants (each 2 seeds for the screen; all on the f100 banks unless stated)
| id | change |
|---|---|
| B0 | control: the recipe (= f100) |
| A1 | slow oversampling: rows whose own level (causal input) is in the bottom 10% of training levels weighted x3 |
| A2 | slow loss weighting: weight = density(log level)^-0.5, clipped [0.5, 4], normalised (covariate-only; never realised capacity) |
| Bq1 | pinball weight x2 on taus <= 0.1 |
| Bq2 | pinball weight x4 on taus <= 0.2 |
| C4 / C2 | history 4 / 2 segments (older per-segment inputs zeroed in training and serving; length feature capped) |
| D128 / D512 | hidden 128 / 512 |
| E1 | extra causal inputs from the logged per-segment history: std/min/max/slope of the last-8 log goodput ratios, std of the last-8 log download times |
| F1 | per-horizon training: 12 independent MLPs (hidden 64 each), vs the joint multi-horizon net |
| G14 | deployed-ladder banks: W3's V1 forecaster banks (ladder14 media, retrain14) filtered to clean-pool recordings, same recipe |
- Not run (registered): longer history (>8) and per-second throughput within a segment: neither is in the banks (x keeps the last 8 segments; the
  simulator logs no intra-segment throughput); they need a rebank plus a serving change in sim15 and the browser decider. Proposed only if C4/C2 show
  that history length matters (|S| CI excludes 0).
- Serving: variant nets are loaded through x3/x3run.py, which patches abr.training.capacity6.load/as_forecaster for W3's R15_FC_DIR hook (no W3 file is
  edited); the transform (history mask / extra inputs) is applied identically in training and serving. Off = B0 through the same path.

## 4. Promotion / kill
- Kill: S < 0 vs B0 on D. Promote: the top 1-2 variants by S with S > 0 (a variant whose S CI excludes 0 ranks first). Combinations are left to W3.
- Full evaluation of a promoted variant: seeds 2-4 trained, rq map re-fitted with all 5 seeds, SEL 1200 x imod (registered estimator), K50, V4,
  fixed BOLA, raw + sym; all 12 z, VMAF vs Fugu and reb vs BOLA with clustered CIs; paired vs the f100 pick (W3 lc f100 rows; else our B0 at 5 seeds).
- ACCEPT iff it beats the lam frontier at matched VMAF (cand15/r2_frontier.py rule, raw AND sym): frontier = the f100 pick point plus the g8c lam
  80/160 offsets (pick l80/l160 minus pick l40, g8c imod K50), since no f100 lam cells exist. Otherwise reported as not accepted, with numbers.

## Amendment A1 (before any variant row exists; 2026-11-05 ~13:30Z)
- kappa from pick l80 is degenerate under the registered imod estimator (l80 - l40: dVMAF -0.164, dReb +0.00003, i.e. no rebuffer gain), giving
  kappa = 5803. kappa is taken instead from the far end of the frontier, pick l160 - l40 (full SEL imod): dVMAF -0.259, dReb -0.00042 ->
  kappa = 617 VMAF per unit rebuffer ratio (S = dVMAF - 617 dReb). An aliased cell (srch_l40_..._j2_l80 = srch_l80_..._j2, identical rows) counts once.

## Screen validation result (results/VALIDATION.md, validation.json; g8c K50 rows of W3, no new sims)
- D300, 5-seed group (13 cells vs the pick; screen instance i mod 2 vs full imod): Spearman S 0.93, dVMAF 0.99, dReb 0.86; sign agreement on cells
  with full |d| >= 2 SE: S 7/7, VMAF 12/12, Reb 4/4. Single-seed group (sw15, 9 D1-ladder cells): Spearman S 1.00, VMAF 1.00, Reb 0.99, signs 30/30.
  PASS -> D300 is used. D600 (not needed): 5-seed Spearman S 0.97.
- Resolution: D300 S 95% CI half-width ~0.3-0.6 (full SEL ~0.35-0.5); forecaster-information cells (D1 ladder) rank exactly.

## Amendment A2 (reporting only; coordinator 13:34Z; before any variant row)
- Per variant also reported: slow-window "equivalent w" on held-out E = 1 - MAE_variant / MAE_g8c, MAE = mean |z - P50_cal| over slow-window decisions,
  horizons 2-16 s (log space, after each forecaster's own rq map; g8c = the pick's nets with rq_map_bins_x1, instance pos mod 5). D1 target: w ~ 0.5.
  Also 1 - pinball ratio. Not a promotion/kill rule. No TCP_INFO input (X1's).

## Amendment A3 (coordinator 13:53Z; before any variant row)
- Promotion: at most ONE variant (the top by S among S > 0) goes to full SEL. Screen table due 19:00Z, full SEL target 21:00Z.

## Amendment A4 (coordinator 14:06Z deadline: screen table 17:30Z; before any variant row)
- Variants run, in this order: B0, A1, Bq2, E1, C4, F1, G14. Dropped for time (not run): A2, Bq1, C2, D128, D512 (the stronger arm of each family is kept).
- rq bins map re-fit on x3/lists/cal_half.json (every other window by i of cal_100: 971 windows, 371 slow) for every variant incl. B0 (time).
- Whatever is finished at 17:30Z is reported; unfinished variants are listed as not run.

## STOPPED 2026-11-05 15:49Z (coordinator/owner: focus on finishing R14): screen validated (PASS); f100 banks rebuilt; trained B0 s0-1, E1 s0-1, A1 s1, Bq2 s1, B0 s3 partial; only E1 screened (no B0 reference rows, so no variant comparison exists); no promotion, no claim. Sweep not completed.

# N6 (R15 Stage-1 candidate, coordinator 19:42Z): slow-network weighting on R15-0 — pre-registration (before any N6 run)
- Variants: A1, A2 exactly as registered in section 3 (covariate-only row weights on the decision's own level x[16]; never realised capacity).
- Data/recipe = W3's R15-0 (LEDGER 20:05Z): pool r150 (progF/lc/lists/subsets_r15.json, 116200 positions, train6 + train15x via
  claude/r15-data load15x.py), g8c recipe, W3's own r1+r2 bank shards (branches r14-w3-r15b-*), and for seed s exactly R15-0's training rows
  (lc_shard.train's bank_max subsample, rng 1000+s over the same chunk order). Only difference from R15-0 seed s: the row weights. Seeds 0, 1.
- Reference = R15-0 seeds 0, 1 (W3's nets). rq bins map re-fit out of fold for reference and variants alike: recal15 collect + fit_bins x1 on
  progF/lc/lists/cal_r150.json (W3's OOF fold), instance = window seed mod 2.
- Pre-filter (held-out eval_E, lc_eval, after each own OOF map, mean over seeds via instance pos mod 5 -> net seed mod 2): slow pinball must be
  >= 2% lower than the reference's. Fail -> variant dropped, no screen.
- Stage 1 screen: x3 D300 (validated, SEL subset 200/100), instance i mod 2, the pick with R15_PLAN_K=76, V4 + switch split; paired
  variant - reference (pick + R15-0) per window, pooled 0.5/0.5, recording-clustered bootstrap B=2000 95% CI. Binding metrics and kill rule =
  W3's R15 Stage 1 (LEDGER 20:45Z): Yin (+), rebuffer_ratio (-), ssim_db_switch_part (-), vmaf_mean (+); DIES if any binding metric
  regresses with CI excluding 0, or if none improves with CI excluding 0. Survivor -> model + map to W6 (and W3) with the table.
- Disk: the stopped sweep's f100 banks are deleted to make room (models and logs kept); disclosed.

## N6 result (2026-11-06 02:23Z): both variants KILLED at the pre-filter (no screen, as registered)
| net (seeds 0,1) | E slow pinball (own OOF map) | vs R15-0 | E pooled pinball | slow cov P05/P20/P50 | val pinball s0 / s1 (unweighted, same split) |
|---|---|---|---|---|---|
| R15-0 (W3) | 0.06800 | - | 0.06090 | 0.065/0.229/0.547 | 0.04637 / 0.04658 |
| N6A1 (bottom-10% level x3) | 0.07087 | +4.2% | 0.06128 | 0.070/0.236/0.548 | 0.04649 / 0.04674 |
| N6A2 (density^-0.5) | 0.07210 | +6.0% | 0.06150 | 0.068/0.232/0.549 | 0.04654 / 0.04676 |
- Rule: >= 2% LOWER slow pinball needed; both are worse. Trainer check: same 4M rows / validation split as R15-0 (n_bank 4e6 of 28.19M); the
  unweighted validation pinball is 0.2-0.4% worse, the expected cost of re-weighting, so the held-out slow loss is not a trainer artefact.
- Reading: up-weighting low-level decisions over-fits the training slow states and generalises worse to held-out slow windows (42 windows,
  low power). The N6+N3c follow-up is not run (it was conditional on N6 surviving). No model to W6.
