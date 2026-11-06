# R14 X1 LEDGER — forecast levers (A) ensemble, (B) Fugu input parity

Branch claude/r14-x1 (from claude/r14-w3 e7647c4b). Development only. Data: SEL 1200 (cand15/lists/sel.json) for evaluation; train6 calibration windows
(recal15/lists/cal_train6.json: train6 positions 0-7999/10000-29999, no SEL/CONF/reserve recording) for any fit. Never opened: 2024-05 dev week, holdout,
stage B, CONF/confirm, reserve_fresh, RP13 re-analysis.

## Common evaluation design (all eligible cells)
- Base = the pick `srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2`, planning horizon K=50 (R15_PLAN_K unset), sim15 --v2 rows, because the
  pick's lam 40/80/160 frontier rows exist at K=50 only (runs/sel_v2ms, W3). Comparators: W3's committed rows (Thr sel_v2, BOLA sel_v2bf, Fugu/RMPC sel_v2).
- Estimator: registered analysis14 imod (window i uses ML instance i mod 5) for the pick and the frontier rows; seed-mean descriptive only.
  With one ensemble forecaster every instance runs the same forecaster: the imod rule collapses to a single model. Checked before the SEL run:
  20 SEL windows x instances 0-4 must give identical metrics (forecaster = the only per-instance component the pick uses: srch + ab_rule never); if not
  identical, all 5 instances are run and imod is used.
- Report: all 12 z raw + sym (score_screen.py --calibrated rawsym), VMAF vs Fugu and rebuffer vs BOLA with recording-clustered 95% CIs, paired
  cell - pick deltas (VMAF, rebuffer ratio, Yin) with recording-clustered 95% CIs (B = 4000, seed 15).
- Acceptance (binding): frontier f = piecewise-linear dRebuffer(dVMAF) through the pick (0,0), lam80, lam160 (all minus the pick, imod), extended past
  the pick to higher VMAF with the pick-lam80 slope. A cell counts only if (i) dReb_cell - f(dVMAF_cell) has a 95% recording-clustered bootstrap
  upper bound < 0 (joint bootstrap of all rows by recording), and (ii) dVMAF_cell >= -0.05 vs the pick. Otherwise killed.

## Cells (A) ensemble — pre-registered 2026-11-05, before any run
- A_fc: forecast quality (descriptive): on the cal collection, 2-fold cross-fit by recording (fit.py folds), pinball (15 taus x 12 horizons) and
  P05/P20/P50 coverage, slow / normal windows, for instance s0..s4 (raw), the ensembles q/l (raw), and each after its own refitted bins map.
- A_q: pick + fc_ens=q (log of the mean capacity quantile across the 5 instances) + rq bins map refitted for it (recal15 procedure unchanged:
  collect on cal_train6 with the c0.4 anchor + fc_ens=q, fit_bins.py x=1 -> pipeline/r14/x1/rq_map_bins_ensq.json).
- A_l: same with fc_ens=l (mean of the log-capacity quantiles) -> rq_map_bins_ensl.json.
- A_q0 (diagnostic, not eligible): pick + fc_ens=q with the pick's own map (no refit): shows what the refit does.
- Kill: the acceptance rule above. No other tuning; no second look.

## Cells (B) Fugu input parity — pre-registered 2026-11-05, before any run
Inputs at decision time (code, not docs):
- Fugu (puffer_ttp.cc:138-195, model bbr-20220115-1): for each of the last 8 chunks: TCP_INFO at the chunk's send (delivery_rate, cwnd, in_flight,
  min_rtt, rtt), chunk size, transmission time; plus TCP_INFO now and the candidate chunk size.
- ML forecaster (rcabr6.features6, context=True): last 8 chunks' log transfer goodput (size / (download - RTT)) relative to the level, log sizes;
  log level, spread of the last 5, RTT of the last request, session min RTT, history length; 7 session-context stats of all goodputs. No TCP_INFO.
- Sim: Fugu reads SimTCP (fugu13.py:95-139): delivery_rate = the TRUE trace capacity at t_dec - 1 ms (t_dec = end of the previous download);
  rtt = trace RTT at send; min_rtt = min trace RTT over every trace second up to send (incl. seconds no download observed); cwnd = max(10, c x rate x
  min_rtt), in_flight = c' x cwnd (deterministic functions of the first three: no extra information). The ML gets per-download average goodput and the
  RTT of its own requests only. Extra information Fugu has in sim: the last-second capacity (more recent than a multi-second download's average) and
  RTT/min RTT sampled outside downloads.
- Browser (W1 realdash14/decider14.py:110-154, realplayer13/control.py:101-131, server.py /tcpinfo): Fugu's arm reads the segment server's kernel
  TCP_INFO through RealTCP(sid) -> GET http://127.0.0.1:8800/tcpinfo (host loopback, not the emulated link): per-chunk readings at request arrival +
  the live connection at decision. The ML decider runs in the same decider14 process with the same sid, so it could read the identical endpoint
  the identical way (no player or comparator change). => identical access is possible in both sim (SimTCP object) and browser (RealTCP).
- Caveat (stated now): train6 holds per-second capacity/RTT only, no real TCP_INFO, so the ML can only be trained on SimTCP-from-trace values; the sim's
  delivery_rate is an idealised reading of the true capacity, the browser's is a kernel estimate. Any sim gain is browser-unverified until W1 checks it.
- B0 gate (offline, cal collection, train6 only): two quantile MLPs (2 x 128, pinball over 15 taus x 12 horizons, target log(R/lvl), 3 seeds, 2-fold
  cross-fit by recording): X0 = features6 (28) vs X1 = features6 + [log(SimTCP rate / lvl), SimTCP rtt/100, SimTCP min_rtt/100].
  Pass iff X1 lowers held-out pinball on slow windows, horizons <= 8 s, by >= 3% (mean over seeds) with both folds lower. Fail -> branch B stops
  (the parity signal carries no material forecast information), reported with numbers.
- B1 (only if B0 passes): g8c recipe retrain (forecast8 g8c cycle; train6 only) with X1 inputs from SimTCP, plus a matched control retrain with X0 on
  the same banks; 5 instances each; rq bins refit for each; SEL as above. Lever = B1 cell, judged by the acceptance rule; B1 - control reported.

## Amendment 1 (2026-11-05 13:30Z, before any run; coordinator rule 13:16Z)
g8c (the pick's forecaster) was trained on train6 positions whose recordings overlap SEL/CONF. Any forecaster used as a candidate must come from W3's
clean pool (progF/lc/lists/subsets.json f100, 23977 positions; LEDGER a800fd28).
- A_q / A_l / A_q0 on the g8c instances become DIAGNOSTIC ONLY (not eligible), calibration list cal_train6 as registered.
- Candidate cells A_q_c / A_l_c: the ensemble of W3's 5 clean f100 instances (models/f100/rc8_lc_s{0..4}.pt, via R15_FC_DIR; ens15 loads them),
  rq bins map refitted on W3's clean calibration list progF/lc/lists/cal_100.json (W3's f100 procedure, unchanged) for the ensemble.
  Paired baseline = the pick with the clean f100 forecaster, imod (W3 rows runs/sel_v2imod_lcf100). Frontier: the g8c lam 40/80/160 deltas are the only
  frontier rows; the acceptance rule is applied with that frontier shape anchored at the f100 baseline (stated limitation; if W3 runs lam80/160 with f100,
  those replace it). Runs start only after W3 publishes the f100 models.
- B0 gate data = collect_x1 on cal_100.json (clean pool) instead of cal_train6; B1 (if it passes) trains on f100 positions only.

## Amendment 2 (2026-11-05 ~14:00Z): B-fix — realistic SimTCP for the simulated Fugu (coordinator priority, before B1)
Descriptive measurement already done (x1/tcp_browser.py, burned windows only: v1bola/windows.py list = pilot + parity40 + precheck, 512 windows,
35460 browser Fugu requests): kernel delivery_rate at request arrival vs trace capacity at the end of the previous download: log ratio median -0.031
(q10 -0.37, q90 +0.02), corr 0.92 (slow: median -0.026, corr 0.93); in_flight = 0 in 100% of readings. (The in_flight observation motivates R1's
in_flight rule: disclosed, it was seen before this registration.)
- Variants of the SIM's TCP emulation only (Fugu's released code + model bbr-20220115-1 unchanged; no Fugu parameter touched):
  ORIG = fugu13.SimTCP;  R1 = causal kernel-like emulation, fixed a priori, no fitted parameter:
    delivery_rate(k) = trace kbit delivered over the last min(RTT_{k-1}, transfer time) of chunk k-1's simulated transfer / that interval
                       (chunk 0: ORIG's rule); rtt = the RTT the previous download saw; min_rtt = min of the RTTs the session's downloads saw;
    cwnd = ORIG's formula on R1's rate/min_rtt; in_flight = 0.
- Test (burned windows above; Fugu replayed in sim15 with the browser run's start rung and the same window): per-segment rung agreement with the browser
  (first request of each index), exact-match share and mean |rung diff|, all / slow / normal, ORIG vs R1, paired by window, recording-clustered CI.
- Adoption: R1 replaces ORIG for the simulated Fugu iff its exact-match share is higher with the 95% CI of (R1 - ORIG) above 0, OR equal within CI
  and the delivery_rate/goodput distribution (KS vs browser) is closer. Otherwise ORIG stays, reported.
- If adopted: released_fugu re-run on SEL 1200 with R1 (Fugu rows only, K=50 and K=76), the pick (imod rows unchanged) re-scored: 12 z raw + sym,
  VMAF vs Fugu with clustered CI, reported next to the ORIG numbers.

## Amendment 3 (2026-11-05 13:35Z, before any B0 run; coordinator decisions 13:30Z)
- R1 is a fidelity fix only: adopted iff the Fugu sim-vs-browser rung agreement improves (rule of amendment 2); both reported.
- B0 gate, train/serve match: the ML's extra input is the TCP_INFO delivery_rate as the browser reports it. On the clean calibration windows
  (progF/lc/lists/cal_100.json, clean pool only) the field is generated as R1's rate (sim bytes over the last RTT of the previous transfer) times
  exp(e), e drawn i.i.d. from the empirical browser distribution of log(delivery_rate / end-of-download capacity) (x1/tcp_browser.py, 35460 burned
  requests; median -0.031, q10 -0.37, q90 +0.02), stratified by previous-transfer duration bin [0,0.5) / [0.5,2) / >=2 s, seed 15. RTT fields = R1's.
  The X1 inputs of the B0 gate are these (log(rate/lvl), rtt/100, min_rtt/100); X0, model, folds and pass rule unchanged.
- (13:36Z, descriptive addition) B0 also reports the "equivalent w" of W3's D1 ladder: blending truth with weight w in log space scales the log error by
  (1 - w), so w_eq = 1 - MAE_X1 / MAE_X0 of the P50 log-capacity forecast (slow windows, horizons <= 8 s, held out), next to 1 - pinball_X1 / pinball_X0.
  Reference (coordinator, from D1): w = 0.5 gives VMAF vs Fugu +0.22 and 12/12; w = 0.25 is not enough.

## B0 result and B1 start (2026-11-05 14:40Z)
- B0 PASS (out/b0_gate.json): slow pinball h<=8 s -4.03% (fold 0 -4.38%, fold 1 -3.68%), normal -2.02%, equivalent w 0.043.
- B1 started as registered, amended for the clean pool: W3's f100 recipe (lc_train.py, g8c cycle, f100 positions) with the tcpfeat.py inputs in bank,
  DAgger and serving -> x1/b1/models/f100tcp; control = W3's f100 (same recipe without the inputs) and its SEL imod rows; rq bins refit on cal_100
  for the new forecaster (W3's lc_runner steps); SEL 1200 imod K50, acceptance rule as registered (frontier anchored at the f100 baseline).
  Serving in sim: the same tcpfeat hook (R1 rate of the world trace x browser error sample). Disclosed approximation: the decision time used for the
  rate window is the world's state-building _sample_at time in both training and serving.

## Close-out (2026-11-05 ~14:50Z, coordinator decision)
- B1 killed before any result (bank stage only; no model, no SEL row). Reason: time (ETA past the 19:15Z deadline) and size (equivalent w 0.043 vs the
  >= 0.25..0.5 the D1 ladder needs to move the Fugu VMAF test).
- Recorded evidence: TCP_INFO delivery_rate (browser-realistic) adds ~4% slow-window forecast skill (B0, clean pool, cross-fitted by recording);
  not promoted.
- B-fix: R1 adopted by the registered tie-break with no material effect (Fugu agreement 0.8941 -> 0.8944; VMAF vs Fugu -0.448 -> -0.455).
- A (ensemble): stopped unrun when the owner narrowed scope (g8c diagnostic collections killed; clean ensemble never built). No result.

## Audit R3 C1 (coordinator task 14:35Z): sim Fugu TCP_INFO on sim15's real clock
Fix (x1/simtcp_clock.py, read-only taps; Fugu code/model and sim15 unchanged): the TCP source reads sim15's real decision instants, new-segment request
times and every completed transfer (replacements included), instead of rebuilding the clock from policy states (which omitted replacements, the 0.36-s
dead time and used a 12-s idle cap). Modes: c = ORIG semantics on the real clock, r1c = R1 semantics on the real clock. Taps verified read-only
(orig / r1 rows reproduce out/fugu_replay.s* bit-identically on 6 slow windows).
- Rung agreement sim vs browser (511 burned windows, 25039 segments; out/agree_*.json):
  all: orig 0.8941, r1 0.8944, c 0.8950 (c-orig +0.0010 [-0.0023, +0.0042]), r1c 0.8928;
  slow: orig 0.6582, r1 0.6594, c 0.6620 (c-orig +0.0038 [-0.0089, +0.0175]), r1c 0.6535 (r1c-r1 -0.0059 [-0.0178, +0.0058]).
- SEL 1200 K76, pick imod (rows sel_v2k76ms, rescored), Fugu rows per mode (sel_v2k76 = orig, sel_v2_x1r1k76 = r1, sel_v2_x1ck76 = c):
  Yin vs Fugu: orig +451 [306, 675] z 4.78; r1 +440 z 5.71; c +502 [298, 827] z 3.73.  Rebuffer vs Fugu: z 21.66 / 20.89 / 20.11.
  10/10 Holm rejections in all three; the z >= 4 bar fails for Yin vs Fugu under c (min z 3.73).

## N4 (R15 Stage 1 candidate, taken over from W3's queue; W3 LEDGER 18:45Z) — pre-registered 2026-11-05 19:55Z, before any run
Mechanism: intra-download progress inputs for the forecaster.
Fairness (code read, W1 realdash14/arms.js:60-131): the browser ML decider already receives per completed download start, first_byte, end, bytes
(/decide `last`: ttfb_s, final_s), and, for every request whose /decide answer sets `check`, the bytes loaded at every whole second since request start
(/progress got_kbit, sec, ttfb_s; posted by the ML arm's AbandonRule, which is installed for every ml arm). So N4 needs no player or comparator change: the
ML sets check=1 on each request (it already may), and the decider keeps the per-second byte checkpoints. Granularity: whole seconds since request
start, bytes = value at the last progress event before that second (arms.js:116-119). The sim reproduces that grid from the trace.
Features (8, appended to features6; computed identically in sim from the world trace and in the browser from /decide + /progress):
  for each of the last 2 new-segment downloads (S bytes, duration D = request -> last byte, TTFB T): j* = largest whole second with T < j* <= D - 0.25;
    if j* exists and the download was not abandoned: [log(tail/head) clipped to +-3, log(tail/lvl), 1] with head = bytes(j*)/(j* - T),
    tail = (S - bytes(j*))/(D - j*); else [0, 0, 0];
  TTFB of the 2nd and 3rd most recent downloads / 100 ms (the most recent one is already in features6).
  Sim: T = the request's RTT (as the sim's state.rtt_ms today; AUDIT_ML_R3 C5 notes the browser TTFB differs, unchanged here); bytes(j) = trace kbit
  delivered over [t_req + T, t_req + j].
Pre-filter (implementation of W3's registered rule "OOF slow pinball >= 2% vs the same forecaster without the inputs, coverage not worse"):
  data = collect on progF/lc/lists/cal_r150.json (W3's out-of-fold calibration windows: recordings excluded from R15-0 training; clean pool +
  train15x, extended train6 sha c34505cd), anchor c0.4 policy as every rq collection; two quantile MLPs (as B0: 2x128, 15 taus x 12 horizons,
  pinball, 12 epochs, 3 seeds, 2-fold cross-fit by recording) X0 = features6 vs X1 = features6 + N4.
  PASS iff slow pinball (h <= 8 s) is >= 2% lower with X1 (mean over seeds), lower in both folds, and slow |coverage - tau| at P05/P20/P50 (h <= 8 s,
  mean) is not worse by more than 0.005. Fail -> N4 killed before D300.
Survivor: R15-0 recipe retrain with the N4 inputs on own runners (r150 positions, same shards/seeds), rq out of fold on cal_r150, then the D300 screen
with the Stage 1 kill rule (W3 LEDGER 18:45Z) vs R15-0 base.
- N4 pre-filter result (20:15Z; out/n4_gate.json; cal_r150, 1942 windows x 49 decisions, 742 slow windows): PASS. Slow pinball h<=8 s -2.95%
  (fold 0 -3.38%, fold 1 -2.51%), normal -0.27%, slow coverage deviation change -0.0001; the progress split is defined on 42% of slow decisions.
- N4 GO (coordinator 19:56Z). Retrain = R15-0 sharded recipe (W3 lc_shard.py imported unchanged) with the 8 inputs: x1/n4/n4_shard.py, hooks
  x1/n4feat.py (bank: rule-A1 fetch recorder + 36-input features6; serving: 36-input nets get the inputs in front of the forecaster call, other nets
  untouched). Runners: x1/n4/n4_runner.sh; 16 r1 bank shards -> r1 s0 -> 16 r2 shards -> 5 final seeds; rq bins map on cal_r150 (as R15-0);
  held-out eval_E (lc_eval) vs R15-0 on the same E; then D300 under the Stage 1 kill rule vs R15-0.
- N4 execution fix (20:20Z): the first r1 bank shards were built without the real segment-size manifest (runner sparse checkout omitted
  _work/scopus/pensieve/; nominal sizes). Detected by comparing shard 8 with R15-0's shard 8 (same rows/groups, different size features). Fixed
  (manifest included + guard); local check: position 70590, all 5 behaviours, first 28 inputs and targets identical to R15-0's rows (max diff 0.0).
  All r1 shards are rebuilt; the wrong ones are overwritten on the same branches.
- N4 runners restarted as fresh sessions on branches r14-x1-n4b-* (old r14-x1-n4-* branches hold the invalid nominal-size banks; not used).
- r1 shard check (check_shards.py, 20:35Z): old-prefix branches r14-x1-n4-r1-k1..k15 were rebuilt by the old runners with the fixed script and pass (size inputs vary; chunk 0 identical to R15-0 on the 28 base inputs and targets, k11 has no R15-0 counterpart to compare); k0 comes from r14-x1-n4b-r1-k0. Trainer sources = these verified branches (N4_R1_SRCS).
- N4 r1 s0 trained (r14-x1-n4b-tr1-s0, 20:47Z): 27.89M bank rows from 144 chunks, bank_max 4M subsample, held-out pinball 0.0443, coverage at
  tau 0.1/0.5/0.9/0.99 = 0.101/0.501/0.899/0.989. Serving smoke test (3 SEL windows, pick levers): with the hooks installed the 28-input g8c pick
  reproduces W3's committed rows (final rungs identical); with the 36-input r1 net the N4 inputs are live (106 of 147 decisions with a progress split).
  8 r2 shards and 5 final trainers pre-warmed (wait for their inputs).
- N4 r2 fix (20:55Z): ml6 infers 'context' from the net width (28); for the 36-input N4 net context is kept on (features6 + context + N4). First 8 r2 runners crashed on it (nothing pushed); local DAgger part on positions 0,1: 36 inputs, context present.
- N4 final seeds (21:12-21:19Z, branches r14-x1-n4b-tfinal-s0..4; bank 28.19M rows / 152 chunks, 4M subsample each): held-out pinball
  s0 0.0443, s1 0.0445, s2 0.0438, s3 0.0444, s4 0.0442; coverage at tau 0.1/0.5/0.9/0.99 within 0.004 of nominal for every seed.
  Calibration + eval_E (23:15Z): R15-0's procedure (r15_cal_runner.sh: cal_r150 collect -> fit_bins x1 -> rq_map; eval_E collect -> lc_eval) with the
  N4 serving hooks, x1/n4/cal_eval_n4.sh.
- N4 calibration + eval_E (23:35Z; models/r150n4/rq_map.json, rq_cov.json, eval_E.json): OOF bins map on cal_r150 (thresholds 6323 / 46068 kbit/s);
  held-out coverage after the map, slow 2 s: P05 0.053, P20 0.211, P50 0.511. eval_E (339 windows, 16611 decisions; 42 slow windows): calibrated pinball
  pooled 0.0607, slow 0.0698. Descriptive only (R15-0's eval_E not published yet): vs W3's f100 on the same E windows, paired by recording,
  pinball reduction slow -2.5% [-10.1%, +4.3%], pooled +0.6% [-0.7%, +1.8%] (no detectable difference; E has 41 slow recordings).
- N4 D300 cell (23:45Z): pick + N4 forecaster (models/r150n4, OOF map), K76, imod, W3 run_screen2 (manifests + inline scoring) with the N4 hooks
  (x1/n4/run_screen2_n4.py); rows cand15/runs/m/d300_n4k76 (300/300). Registered comparison = vs R15-0's pick rows (pending W3).
  Descriptive only, vs the f100 pick (Stage-1 rows d300_v2imod_s1f100k76; differs in forecaster AND training data), s1_score: Yin +14 [-11, +39],
  rebuffer +0.0013 [+0.0004, +0.0023], switch part -0.0047 [-0.0154, +0.0054], VMAF +0.004 [-0.096, +0.095] (+ = better); stall -0.14 s/session.
- N4 RESULT (00:25Z, registered comparison): D300 K76 imod, N4 vs R15-0 pick (W3 rows runs/m/d300_r15c_r150k76, d6ee432b models), s1_score
  (+ = better): Yin -5.4 [-31.9, +21.8], rebuffer +0.0007 [-0.0003, +0.0018], switch part -0.0051 [-0.0151, +0.0045], VMAF -0.036 [-0.118, +0.043];
  stall -0.08 s/session, redownload +83 kB/session. Verdict: DIES (no binding metric improves with CI excluding 0). eval_E vs R15-0 (same E):
  calibrated pinball slow 0.0698 vs 0.0710 (-1.7%), pooled 0.0607 vs 0.0610. N4+N3c (coordinator step 2) not run: conditional on N4 surviving.
  Note: the offline pre-filter's -2.95% slow pinball (matched MLPs) shrank to -1.7% in the full recipe and did not reach the decision level.

## D2 diagnostic (taken over from X2, coordinator 00:30Z) — pre-registered 2026-11-06 00:35Z as DIAGNOSTIC (no acceptance rule, no lever decision)
Clairvoyant search (true capacity path) that includes N3's replace/no-replace action, on D300 (cand15/lists/d300.json), R15-0 forecaster stack
(progF/lc/models/r150, OOF rq map) for everything non-clairvoyant, plan K 76, imod instance; harness = X2's (pinned by commit when received).
Reported: Yin QoE and VMAF headroom = clairvoyant(N3 action) - N3c kappa 5.59 on R15-0 (W3 rows runs/m/d300_r15c_r150k76, *_fs_swk5.59), and
- pick, per window, pooled 50/50, by stratum (slow/normal) and by X2's regime clusters; recording-clustered 95% CI (B 2000, seed 14); also rebuffer
and switch part, descriptive. Sharded over runners with W6's fcabr.pipeline.boot (plan JSON, DONE markers), shard count from plan_shards.
- D2 CANCELLED (coordinator 00:32Z): X2 had already finished it (7a5b6ddf, DIAG_R15.md). Nothing run; no runners started.
