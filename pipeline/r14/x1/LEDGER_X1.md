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
