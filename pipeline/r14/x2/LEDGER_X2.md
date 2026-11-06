# X2 LEDGER: imitation of the clairvoyant search (cost-sensitive DAgger), pre-registered 2026-11-05 before any collection run

Code (sha256[:12]): 497c97942984 harness.py; 34aff8568bed collect.py; e13e6f0414d6 student.py; 22b6c7531801 fit.py; c2cdec26fa8c gate.py; c31aa05c38c9 run_sel.py; 
Train list: w3/imit15/lists/train_windows.json sha256[:12] 449d9cfe3240 (2240 train6 windows, 1120 slow / 1120 normal, 1701 recordings, disjoint by recording from SEL/CONF/reserve_fresh).
Base: origin/claude/r14-w3 e7647c4b.  Harness check: the pick through harness.py reproduces stored sel_v2ms pick rows bit-identically (copies arrays), 40/40 sessions (20 SEL windows x label on/off).

## X2-C0 design (fixed)
- Teacher: the pick's own search (sim_b model, lam 40, H6, beam 1, j2, tv2, srch_abm never-abandon fetch rule, rung-2 start, sim15 SCREEN_OPTS_V2) evaluated on the TRUE future
  trace from the decider's rebuilt state on the true clock (= progF blend:1 / D1 w=1). Jt[r] for all 8 first rungs; label argmax (ties lower); cost c = max Jt - Jt.
- Folds: sha256(recording) % 2. Instance = pos % 5.
- DAgger: round 0 roll-in = the pick; rounds 1, 2 roll-in = student (variant a) of round r-1 trained on the OTHER fold. Every visited decision labelled. Data aggregated over rounds.
- Student: student.py features (114, causal: forecaster features6, rq table subset, state, replacement state, scenario rates, the pick's comb and per-scenario J, the pick's choice),
  MLP 128-128, loss w*CE(argmax Jt) + E_softmax[c]/s, w = 1 + c[r_pick]/s, s = median positive cost, strata 50/50; Adam 1e-3, wd 1e-4, 30 epochs, batch 512, seed 10r+f.
- Variants: (a) argmax student; (b1) top3 = pick's comb argmax restricted to the student's top-3; (b2) prior = argmax(comb + s * log_softmax z).
- Kill (per variant, gate.py after each round): cross-fit one-step clairvoyant regret c[r_variant] - c[r_pick] over all held-out decisions of rounds 0..r, pooled 0.5/0.5, recording-clustered
  bootstrap B=2000; kill if the upper 95% bound >= 0. A variant killed at round r is not taken to SEL. Rounds stop early if all three are killed at round 1 (report negative).
- SEL (survivors at round 2 only): run_sel.py, SEL 1200, instance i mod 5 (registered imod), decider = mean logits of r2_f0, r2_f1. Rows -> cand15/runs/sel_v2/x2_<mode>_r2.
  Scoring: W3's pipeline (rescore_main_keys, rescore_v4, score_screen --calibrated rawsym) at B=2000; report all 12 z raw + sym, VMAF vs Fugu and reb vs BOLA with clustered CIs,
  paired delta vs the pick (imod rows of sel_v2ms), stall split. Acceptance: beats the pick's lam 40/80/160 frontier (r2_frontier.py: reb-vs-BOLA z above the interpolated
  frontier at the cell's VMAF-vs-Fugu advantage, raw AND sym), decider causal, latency p99 < 50 ms per decision (search + student, measured on the SEL rows), and no worse VMAF vs Fugu
  than the pick by more than 0.05 unless the frontier criterion is met. Seed-mean (5 instances) only descriptive, only for an accepted cell.
- Frontier/paired control: pick lam 40/80/160 at K=50 (sel_v2ms imod), the K under which all three exist. The K=76 pick is reported alongside as a descriptive pair.
- Disclosure: the pick's forecaster and rq map were fit on train6, so its J features on train6 decisions are in-sample (audit R2: no measurable inflation); the student may over-trust them on SEL.
  Teacher values are hindsight-optimistic (clairvoyant continuation).

## Amendment A1 (2026-11-05 13:35Z, coordinator rule; round 0 running, no gate or result seen yet)
- Clean pool: all 2240 training windows are in W3's clean pool (progF/lc/lists/subsets.json f100.positions, a800fd28): 2240/2240 checked. No change to the data.
- Forecaster: rounds 0–2 as registered run on the pick's current forecaster (g8c, which overlapped SEL/CONF recordings) and serve only as the method's development/gate check.
  The SEL cell is collected and trained again, unchanged otherwise, with the pick on the clean f100 forecaster + its rq map (W3's R15_FC_DIR / R15_RQ_MAP) once W3 publishes them.
  Rounds 0–2 are repeated on the same windows and folds, and the kill gate is applied again to the f100 data. SEL pairs with W3's runs/sel_v2imod_lcf100 pick rows.
  The lam 80/160 frontier with f100: use W3's rows if they exist; otherwise I run them with the same imod rule and register them here first.
- If f100 is not published, nothing goes to SEL from the g8c students (g8c features are in-sample on SEL recordings).

## Result R0 (2026-11-05 ~13:45Z): all three variants KILLED at round 0. Stop, nothing goes to SEL (pre-registered rule)
Data: round 0 (roll-in = the pick, g8c forecaster), 2240 train6 windows, 109,760 labelled decisions. Cross-fit one-step clairvoyant regret, pooled 50/50, recording-clustered 95% CI (results/gate_r0.json):
- pick regret 2.217 J/decision (slow 4.11, normal 0.32); the pick agrees with the teacher on 63.7% of slow and 96.0% of normal decisions.
- (a) student alone: +2.039 [+1.698, +2.392] -> kill. Slow 8.16 vs 4.11. It switches up relative to the pick in 22.7% of slow decisions and down in 3.1%: it copies the oracle's up-switches, which only pay off with knowledge of the future.
- (b1) top3: -0.002 [-0.036, +0.036] -> kill (upper bound >= 0). Agrees with the pick on 98.0% of decisions: no information beyond the pick.
- (b2) prior: +0.073 [-0.003, +0.156] -> kill.
Reading: the predictable part of the oracle's choice is already in the pick's search. What remains is future information that the causal inputs (forecast, history, state) do not carry. This matches audit R2 V2: normal windows are already at the clairvoyant level, and the slow gap is forecast information.
Under the rule that a variant killed at round r is not taken to SEL, rounds 1–2, the f100 re-collection (A1) and SEL are not run. No new cell is opened without a new LEDGER entry.

## HZ: outage hazard lever (audit R2 section 4 step 6; coordinator 13:38Z). Gate 1 pre-registered 2026-11-05 before any hazard data was collected (smoke run on 1/40 shard only, discarded)
Code (sha256[:12]): bcd3cdf10da5 harness.py; 92951c49f36b hz_collect.py; 7b7c8dc42bbf hz_gate1.py; c2cdec26fa8c gate.py; 34aff8568bed collect.py; 
harness.py change: stores the true clock rec["t"] for offline labels only (never read by a decider). The pick through the harness is still bit-identical to the stored rows (40/40).
- Data: the X2 train6 list (2240 clean-pool windows, 0 recordings in any protected list), the pick's decisions (roll-in = the pick, g8c forecaster + rq bins1 as in the current rows), instance pos % 5.
- Label: y = 1 iff the true capacity of any 1-s tick floor(t)+2 .. floor(t)+7 is below the rung-1 nominal rate 360.5 kb/s (t = the decision's true clock).
- Hazard h: MLP 64-64 on observation features only (features6, buffer, last rung, log(360.5/level)); 2 folds by recording (the X2 folds), out-of-fold logits.
- Gate 1: B0 = logistic regression on the pick's scenario paths P05/P20/P50 (log min and log mean over ticks 2..7, relative to 360.5). This baseline is stricter than P05 alone, which is reported too.
  B1 = B0 + h. Both are cross-fit. Primary statistic: delta log-loss LL(B0) − LL(B1), pooled 0.5/0.5, recording-clustered bootstrap B = 2000.
  PASS iff the lower 95% bound > 0. Reported but not gating: the onset subset (no tick < 360.5 in the last 2 s), the P05-only baseline, AUCs.
- Fail -> stop and go idle.
- Pass -> gate 2 (registered here before it runs): hazard-weighted low scenario or an up-switch buffer guard at hazard > h, screened on X3's validated D300 screen.
  Then SEL 1200 imod on f100, only if the cell beats the lam frontier.
- Disclosure: the g8c forecaster was trained on train6 including these positions, so B0 is in-sample (optimistic). This makes the gate conservative for h.

### HZ gate 1 result (results/hz_gate1.json): PASS as registered, small effect
n = 109,760 decisions. Base rate of y: 6.6% slow, 3.2% normal.
- Primary (B0 = P05/P20/P50): delta log-loss +0.00412 [+0.00144, +0.00700]. Relative gain 2.3%.
  AUC B0 0.698 -> B1 0.720; slow 0.734 -> 0.735 (no gain on slow windows); hazard alone 0.716 (not the audit's 0.86).
- Onset subset: +0.00413 [+0.00232, +0.00587]; slow AUC 0.678 -> 0.696.
- P05-only baseline: +0.00684 [+0.00349, +0.01020]; slow AUC 0.672 -> 0.730.

### HZ gate 2, pre-registered before any screen row (smoke rows on 10 windows deleted; control 'pick' through hz_screen = W3's stored rows 10/10 after rescore)
Code/model (sha256[:12]): bcc668e9b6b9 harness.py; d4c212d337c9 hz_lever.py; 9794161f8701 hz_screen.py; a3686d10975b hz_score.py; 34946049cf4c models/hz.npz; 24617d978138 lists/D300.json; 
- Model: models/hz.npz (hz_lever.py fit, train6 hz data only). p = B1 probability (scenario-path features + mean of the two fold MLP logits). Mean p 0.049; p > 0.2 on 1.9% of decisions (3.8% slow).
- Cells, pick on g8c (K=50):
  - x2hz_mix: comb' = (1-p) comb + p J_out. J_out = the pick's search on the P05 path with ticks 2..7 = min(P05, 180 kb/s).
  - x2hz_guard: no up-switch while p > 0.2.
- Screen: X3's validated D300 (200 slow + 100 normal SEL windows), instance i mod 2. Paired vs W3's stored pick rows at instance i mod 2 (sel_v2ms, V4-rescored).
  Pooled 50/50, recording-clustered bootstrap. S = dVMAF − 617·dReb (X3 kappa).
- Kill: S < 0. If both are killed, stop.
- Continue: the surviving cell with the higher S goes to SEL 1200 imod on f100, after refitting the hazard with f100 features on the same train6 data. Paired vs runs/sel_v2imod_lcf100.
  Accept only if it beats the frontier (r2_frontier rule, raw AND sym) and latency p99 < 50 ms. Mix adds one search scenario; smoke p99 was up to 42 ms (Python sim).

### HZ gate 2 result (results/hz_gate2.json; D300, instance i mod 2, paired vs the pick, S = dVMAF − 617·dReb)
- x2hz_mix: S −0.083 [−0.575, +0.431]. dVMAF −0.737 [−0.861, −0.623] (slow −1.344); dReb −0.00106 [−0.00193, −0.00023]; dYin −210; 5.4 deviations per session. KILLED (S < 0): it moves along the lam frontier.
- x2hz_guard: S +0.064 [−0.228, +0.353]. dVMAF −0.169 [−0.315, −0.059] (slow −0.264); dReb −0.00038 [−0.00088, +0.00007] (slow −0.00071); dYin −8; 0.32 deviations per session. Survives (S > 0, CI includes 0).
  For comparison, the pick at lam160 vs lam40 (full SEL imod) gives −0.259 VMAF / −0.00042 reb.
- Latency: medians of per-session p99 are 21 ms (mix) and 16 ms (guard). The per-session p99 maxima are 59 and 66 ms, measured with 4 parallel processes.
  The guard adds only an MLP over the pick, so the pooled per-decision p99 must be measured on the SEL rows before any acceptance.
- Next (as registered): guard -> SEL 1200 imod on f100 after refitting the hazard on f100 features. Waiting for W3 to publish the f100 forecaster/rq map and runs/sel_v2imod_lcf100 (not on origin/claude/r14-w3 a850ae41).

### HZ closed (coordinator 13:54Z): not promoted
The guard's S CI includes 0 and the cell sits on the frontier. No SEL run, no f100 refit.

## RQ: MISTAKES.md fixes 2 + 3 (coordinator 14:03Z). Pre-registered 2026-11-05 ~14:40Z, before any screen row
Code/maps (sha256[:12]): 0d1e7cfb0c41 x2/harness.py; 040b7c5169f6 x2/rqfix/rq_collect.py; af43325c8c2e x2/rqfix/rq_fit.py; 8694456ae75e x2/rqfix/rq_screen.py; bcc4364b150b x2/hz_score.py; 1549def25efa w3/recal15/rq_x2.py; f96189fca13a w3/recal15/rq_map_x2op_g8c.json; 1d0b32502f1d w3/recal15/rq_map_x2ope_g8c.json; 739f4b438c3a w3/cand15/candidate15.py; 8ed8d50abc5c w3/cand15/run15.py; 
- Levers, off = bit-identical (the pick through the harness: 40/40 identical after the edits):
  - rq_map: a bins map file, relative to w3/; needs rq_mode bins at x 1;
  - rq_early: k threshold for the early maps e<i>.
  Implementation: w3/recal15/rq_x2.py (new file; rq.py untouched); candidate15.py (lever, k handed to the wrapper, frozen-config pin); run15.key_of.
- Maps fitted ON-POLICY:
  - Data: the pick's own decisions (g8c) on the clean-pool calibration list progF/lc/lists/cal_100.json (1942 train6 windows, 95,158 decisions). t0 = the decision time (srch's scenario origin).
  - Method: recal15/rq.py PIT and level map unchanged.
  - op (fix 3): terciles of lvl, one map per bin.
  - ope (fix 2+3): the same bins; b-maps fitted on k >= 5 and e-maps on k <= 4; served with rq_early 4.
- Offline check (results/rqfit_g8c.json; 2-fold by recording; mean |coverage − tau| over P05/P20/P50 x 2 s/8 s x stratum x phase):
  raw 0.0897, current map 0.0323, op 0.0331 (held-out), ope 0.0157 (held-out).
  - ope fixes startup: slow k<=4 P50@8s 0.615 -> 0.548; normal k<=4 P05@2s 0.117 -> 0.090.
  - ope fixes normal: k>=5 P50@2s 0.453 -> 0.491.
- Screen: X3's D300, instance i mod 2, paired vs W3's stored pick rows; S = dVMAF − 617·dReb (as HZ gate 2).
  - Cells: x2rq_op (rq_map op) and x2rq_ope (rq_map ope + rq_early 4).
  - Kill: S < 0.
- Continue: the best surviving cell (S > 0) goes to SEL 1200 imod on f100. First rq_collect with the f100 pick, refit, re-check held-out calibration. Then sharded SEL.
  Paired vs W3's f100 pick rows; accept only if it beats the frontier (r2_frontier, raw AND sym; f100 frontier = W3's f100 lam80/160 rows, variants15_f100.json) and the latency p99 < 50 ms.
- Merge note to W3 per accepted fix. Hard stop 22:00Z.

### RQ screen result (results/rq_screen_g8c.json; D300, instance i mod 2, paired vs the pick): BOTH KILLED (S < 0)
- x2rq_op: S −0.148 [−0.455, +0.188]. dVMAF +0.056 [+0.006, +0.110] (slow +0.096); dReb +0.00033 [−0.00021, +0.00083] (slow +0.00048).
- x2rq_ope: S −0.294 [−0.714, +0.049]. dVMAF +0.002 [−0.059, +0.064]; dReb +0.00048 [−0.00006, +0.00115] (slow +0.00107).
- Reading: better held-out calibration (0.0323 -> 0.0157) does not help the decisions. It moves the pick along or below the frontier and adds slow stall.
  This is consistent with MISTAKES.md section 5: the binding error is forecast information, not calibration. No f100 refit, no SEL.

## HYS: MISTAKES.md fix 4 (switch hysteresis). Pre-registered before any row (coordinator: only if 2+3 were screened by 18:00Z; they were)
- Cell x2hys_mu<m>: rung = argmax_r (comb[r] − m · 1[r != last]). comb is the pick's combined search value; the first step only; ties lower. Implemented as a harness decider
  (rqfix/hys_screen.py); a candidate15 lever only if accepted. m = 10 and 30 J (J units = VMAF points summed over segments).
- Screen D300, as for RQ; kill S < 0. A survivor must also beat the frontier on SEL (f100) before any merge note. Merge-note deadline 19:15Z.

### HYS screen result (results/hys_screen_g8c.json; D300, paired vs the pick): BOTH KILLED (S < 0)
- mu10: S −0.090 [−0.592, +0.420]. dVMAF −0.444 [−0.569, −0.333] (slow −0.646); dReb −0.00057 [−0.00138, +0.00020]; 6.9 deviations per session.
- mu30: S −1.944 [−2.549, −1.337]. dVMAF −2.167; dReb −0.00036; 17.5 deviations per session.
- Reading: hysteresis mostly suppresses up-switches and slides down the frontier.
Summary of the X2 fix round: fixes 2, 3 and 4 are all killed on the D300 screen, so there is no merge note for W3. Fix 1 (chain feasibility, rw/rw-soft) stays with W3 and is the only fix that beats the frontier.

## GATE: quality-switch smoothness cells (coordinator 14:56Z; deadline 18:45Z). Pre-registered before any cell row
Code (sha256[:12]): c5172b24f841 x2/gate/cell_sel.py; aa321ed801bf x2/gate/assemble.py; 0d1e7cfb0c41 x2/harness.py; 81e084348fd6 w3/gate14/score_gate14.py; 
- Tooling check: assemble.py + W3's score_gate14 (4b87b317, analysis14 origin/main 56f269c1) on the pick@K76 imod rows reproduce W3's plumb_k76 preview exactly:
  10/10 Holm, min z 3.60, secondary_ok False (5 cells; ssim_db_abs_change vs Fugu −0.05614 [−0.0638, −0.04775], vs RobustMPC −0.01365).
- Arms: dashjs_throughput sel_v2, dashjs_bola sel_v2bf, released_robustmpc sel_v2k76, released_fugu sel_v2_x1ck76 (mode c), as in W3's preview. ML = the cell (SEL 1200, instance i mod 5, K=76, g8c).
- Cells (gate/cell_sel.py):
  - hys5, hys10: rung = argmax(comb − mu·1[r != last]).
  - sc1, sc3: planner switch cost w·|ΔSSIM_dB| inside every rollout, with w = x·6.859 VMAF/dB (x=1 = Fugu's relative weight). Off (sc0) = the pick, 12/12 identical.
- Report per cell: gate_holds; the ssim_db_abs_change cells vs Fugu/RobustMPC (advantage, CI); min z over the 10 primaries; the other secondary violations.
  score_gate14 --standin B=1000, as in W3's preview.
- Merge note to W3 only for a cell with gate_holds = True (then rerun on f100 by W3).

### GATE result (SEL 1200 imod, K76, g8c, mode-c Fugu; score_gate14 stand-in B=1000; analysis14 90f7ccbe = origin/main 48258a57, every cell and the pick control re-scored with it)
| cell | gate_holds | primary Holm | min z | ssim_db_abs_change vs Fugu | vs RobustMPC | other Fugu/RMPC losses (W3 informational list) |
|---|---|---|---|---|---|---|
| pick (control) | False | 10/10 | 3.60 | −0.056 [−0.064, −0.048] | −0.014 [−0.021, −0.006] | bitrate −195, vmaf_p5 −0.70, ssim_db_mean −0.138 (Fugu) |
| hys5 | False | 10/10 | 3.50 | −0.041 [−0.049, −0.032] | +0.001 [−0.006, +0.010] | bitrate −234, vmaf_p5 −0.72, ssim_db_mean −0.172 (Fugu) |
| hys10 | False | 10/10 | 2.26 | −0.031 [−0.039, −0.022] | +0.011 [+0.003, +0.019] | bitrate −420 (Fugu), −60 (RMPC); vmaf_p5 −1.28; ssim_db_mean −0.316 |
| sc1 | False | 6/10 | −1.79 | +0.033 [+0.025, +0.043] | +0.076 | Yin vs Throughput/BOLA/Fugu fail; redownload bytes, switch_count; vmaf_p5 −1.37; ssim_db_mean −0.324 |
| sc3 | False | 5/10 | −20.29 | +0.076 | +0.119 | 24 losses (bitrate, bytes, stalls vs dash.js, ssim_db_mean) |
Reading: smoothing trades directly against Fugu's other secondary leads (delivered bitrate, vmaf_p5, ssim_db_mean). Those already fail for the pick and get worse with every smoothing cell.
A switch cost large enough to reach Fugu's smoothness breaks the Yin primaries. No cell has gate_holds, so there is no merge note.
hys5 is the only cell that keeps the primaries (min z 3.50) and closes the RobustMPC smoothness cell, but it does not hold the gate.

## N5: on-policy iterative forecaster training ("learn from own mistakes in a loop"; coordinator 19:41Z). Pre-registered 2026-11-05 ~20:05Z, before any N5 data
- Base ML M0: the R14 pick (srch_abm + rq bins1 + never-abandon + j2, lam 40) at K=76 with the f100 forecaster (5 instances) and its rq map, as W3 serves it (R15_FC_DIR / R15_RQ_MAP).
  If R15-0 is published before round 1 starts, the loop runs on R15-0 instead, with the same design.
- Data:
  - Play set: W3's R15 training positions (progF/lc/lists/subsets_r15.json r150: f100 clean pool + train15x, minus the rq calibration-fold recordings).
  - Held-out fold H: r150 recordings with sha256(recording) % 5 == 0. Never used for N5 training or weights; used only for the held-out regret pre-filter.
  - Loop recordings: the other 80%.
  - Round r plays 4000 loop windows (one per recording, random.Random(15500 + r), fresh draw each round), ML instance = position % 5.
  - Held-out regret set: 1000 H windows (one per recording, seed 15599), fixed for all rounds.
  - No SEL/CONF/protected data (r150 excludes them by construction; asserted against the protected list).
- Round r (r = 1, 2, 3), starting from M_{r−1}:
  1. Play M_{r−1} on the round's play windows. At every decision record the forecaster input (features6 with context, exactly what the net sees), the 64-s future capacity / lvl (the g8c bank convention, from the decision time), and the one-step clairvoyant values Jt (X2 harness: the ML's own search on the true future). Regret c = max Jt − Jt[chosen].
  2. Regret model g: a covariate-only MLP (64-64, MSE on c/s), input = features6 + buffer + last rung + k. Fitted on the states of rounds 1..r, 2-fold cross-fit by recording.
     Training weight of a state: w = clip(g(z) / mean g, 0.25, 4), renormalised to mean 1. A function of covariates only, so the pinball loss stays proper (audit R2 C5). Realised regret is never a weight.
  3. Forecaster: each instance k is warm-started from M_{r−1}'s seed-k net. Fine-tuned on the union of the rounds' banks with weighted pinball (capacity6 net, TAUS6, g8c grid).
     Adam 3e-4, cosine, 4 epochs, batch 1024, seed 1550 + 10r + k. Best epoch by weighted pinball on 10% of the loop recordings (grouped by recording).
  4. rq: the bins map refit out of fold, with W3's procedure unchanged: recal15 collect.py (anchor c0.4_gnone_q0) + fit_bins.py --x 1, on cal_r150.json (the calibration-fold recordings; out of fold for every N5 training state).
- Pre-filters per round (both reported):
  - (a) eval_E: slow and pooled pinball and P05/P20/P50 coverage, via W3's lc_eval.py, M_r vs M_{r−1}.
  - (b) Held-out regret: M_r and M_{r−1} each play the 1000 H windows (labelled). Mean one-step clairvoyant regret per decision, pooled 0.5 slow + 0.5 normal (W4b stratum, reporting only).
    Paired by window, recording-clustered bootstrap B = 2000. A round IMPROVES iff the upper 95% bound of Δregret (M_r − M_{r−1}) < 0.
- Stop: at the first round that does not improve; the survivor is the last improving M_r. If round 1 does not improve, N5 stops with no survivor.
- Survivor: D300 Stage 1 via W3's screen tooling. Kill rule = W3's Stage 1 rule (LEDGER 18:45Z): paired deltas vs the R15-0 base (and vs the R14 pick) on the binding metrics; dies if any regresses with CI excluding 0, or none improves. Then the R15 pipeline.
  W6 gets the final model + rq map (tagged).
- Compute: this machine (4 cores), about 1–1.5 h per round.
- Amendment A-N5-1 (before any N5 run, after the list counts only): under natural sampling the held-out set had only 85 slow windows of 1000.
  The held-out regret set is now 500 slow + 500 normal H windows (W4b stratum; one per recording; seeds 15599/15598). The play sets stay natural (round 1: 280 slow of 4000).
  Lists: x2/n5/lists/. r150 has 70,174 recordings: H 14,200, loop 55,974. The extended file windows6_train6x.npz has sha256 3fe95dac... (load15x extend).

### N5 round 1 result (M1 vs M0 = R14 pick + f100, K76): DOES NOT IMPROVE. The loop stops with no survivor (pre-registered stop rule)
- Data: 4000 loop windows, 196,000 labelled decisions, mean regret 0.47 J/decision.
- Regret model (covariate-only, OOF): Spearman(g, c) 0.33; the top decile of g holds 90.5% of the regret. Weights: slow mean 4.23, normal 0.76.
- Fine-tune: weighted validation pinball improves in every instance (s0 0.0661 -> 0.0609 ... s4 0.0676 -> 0.0620).
- Pre-filter (a), eval_E calibrated pinball:
  - slow 0.0681 -> 0.0681; normal 0.0601 -> 0.0569;
  - slow P05/P20/P50 0.061/0.223/0.533 -> 0.071/0.237/0.563.
- Pre-filter (b), held-out regret (500 slow + 500 normal H windows): Δ (M1 − M0) pooled −0.030 [−0.162, +0.094]; slow −0.051 (4.017 -> 3.965), normal −0.008. The upper bound ≥ 0, so M1 does NOT improve.
- Reading: on-policy, regret-weighted data improves the forecaster's own loss but not the decisions on held-out recordings (slow −1.3%, CI includes 0).
  This agrees with MISTAKES.md: the binding error is information that the observation features do not carry, not a fitting or weighting problem.
- Files: x2/n5/results/r1/ (models, rq map, eval_E, held-out). Nothing goes to D300; nothing goes to W6.

## DIAG R15 (coordinator 00:19Z): descriptive diagnostic package, NO selection. Pre-registered 2026-11-06 ~00:30Z
Subject: N3c κ5.59 at R15-0 (W3 1d49def2; rows runs/m/d300_r15c_r150k76; cand15/lists/d300.json = 200 slow + 100 normal SEL windows; instance i mod 5; K76).
Comparators: RobustMPC runs/sel_v2k76imod; Fugu mode c runs/sel_v2_x1ck76 (V4 + switch/rung-mix split).
- D1, where we still lose:
  - Per-window ML advantage vs RobustMPC and vs Fugu on Yin (bitrate), VMAF, rebuffer ratio and the ssim_db switch part. Oriented so + = ML better.
  - Regimes are fixed bins from the window's true capacity over its first 100 s:
    - mean capacity: < 2 / 2–6 / 6–20 / ≥ 20 Mb/s;
    - variability: CV of the per-second capacity < 0.5 / ≥ 0.5;
    - outages: number of maximal runs of seconds below 360.5 kb/s, 0 / ≥ 1.
  - Contribution of regime g = pooled weight (0.5/n_slow or 0.5/n_normal per window) × the sum of its windows' advantages. The loss share is a regime's negative contribution over the sum of all negative regime contributions.
  - Reported: the top 3 losing regimes per metric × comparator, each with the 3 worst windows.
- D2, headroom with the new action:
  - Clairvoyant N3c = the same cell (N3c levers, R15-0, K76, rung-2 start, never-abandon fetch rule, same J incl. κ) with every scenario replaced by the true future (progF blend:1 world, as the D1 ladder w = 1).
  - Also the clairvoyant pick (no N3/κ), to separate the action's own headroom.
  - Paired vs N3c on d300: Yin, VMAF, rebuffer, switch part, by regime and pooled (recording-clustered CI).
- D3, startup:
  - Regret is computed with the harness on N3c's own decisions, extended to the N3 action: the oracle value of rung r is max over fastSwitch on/off of the search on the truth, minus κ·switch_dB(r). Regret = oracle max − the oracle value of the chosen (rung, fs).
  - Reported: the share of total regret in the first 4 decisions (k ≤ 4, slow/normal), and the clairvoyant's first-4 rungs, fs choices and new-segment arrival times vs N3c's.
- Checks: N3c through the harness must reproduce W3's rows (copies) on every d300 window. All outputs are descriptive and select nothing.

## N7: first-step-only switch cost (coordinator approved lever b at 00:31Z; X2 revised the design at 00:45Z on the root cause; awaiting the coordinator's OK on the revision). Pre-registered before any screen row
- Root cause, from the diag data:
  - Every arm keeps segment 0 at rung 2 (fair start). The ≥20 Mb/s −0.68 VMAF is N3c's ramp: seg1 at rung 2, seg2–3 at rungs 2–3 (later replaced to 5), against Fugu/RMPC 2→7 at seg1.
  - N3c charges κ·switch_dB only on the first step (Srch._choose), never inside the rollouts, so a deferred switch is free in the model.
    Example: SEL 614 k1, rung 7 pays κ·8.13 dB = 45 J; V = [731, 754, 773, 757, 749, 746, 740, 732], so it holds rung 2.
  - The clairvoyant N3c reproduces the staircase and the clairvoyant pick (no κ) does not, so this is planner logic (L), not forecast information.
- Cells (levers in search15/srch15.py and candidate15.py; off = bit-identical: N3c through the harness = W3's rows, 6/6):
  - N7a srch_swr: the same κ 5.59 charged on every continuation switch inside every rollout (|ssim_db[r][i] − ssim_db[last][i−1]|, r != last; the same table and index rule as switch_db). The first step's κ is unchanged.
  - N7b srch_swk0 4: N3c with κ waived for the decisions k <= 4.
  Both are causal and use no new signal.
- Screen: cand15/lists/d300.json, imod, K76, R15-0 r150 + OOF rq map, W3's run_screen2 (manifests, inline V4 + split). Paired vs N3c κ5.59 @R15-0 (runs/m/d300_r15c_r150k76).
  Stage-1 rule: dies if any binding metric (Yin, rebuffer, switch part, VMAF) regresses with the CI excluding 0, or none improves. total_bytes and redownload_bytes reported.
- A survivor's flag goes to W6.

### N7 result (D300, imod, K76, R15-0; paired vs N3c κ5.59; W3 s1_score.py; w3/cand15/results/S1_R150_D300_N7*.md): BOTH DIE (switch-part regression, CI excludes 0)
- N7a swr: Yin +6 [−17, +29]; rebuffer +0.0002 (n.s.); switch part −0.010 [−0.017, −0.003]; VMAF +0.196 [+0.151, +0.242].
  Bytes −2.1 MB, redownload −2.3 MB per session. The deferred-replacement effect is real: redownload vs Fugu goes from +1.09 to −1.18 MB.
- N7b swk0 4: Yin +90 [+74, +108]; rebuffer −0.0003 (n.s.); switch part −0.040 [−0.048, −0.032]; VMAF +0.356 [+0.311, +0.403]; bytes −2.1 MB, redownload −3.4 MB.
- vs the 4 comparators (MB, ML − comparator):
  - total bytes: N3c +3.8/+4.7/+2.5/−0.2; N7a +1.7/+2.6/+0.4/−2.3; N7b +1.7/+2.6/+0.4/−2.3 (Thr/BOLA/RMPC/Fugu);
  - redownload: N7a and N7b below every comparator.
  - Rebuffer vs Thr stays positive: N3c +0.0021, N7a +0.0023, N7b +0.0018 (all CIs exclude 0).
- Reading: both removals of the procrastination bias buy VMAF (and Yin for N7b) and cut bytes, but they spend switch part, which κ was buying. Under the registered rule both die. No flag goes to W6.

## N7a′ (coordinator 00:41Z approved): consistent κ (srch_swr) with κ re-derived by the UNCHANGED N3c formula. Pre-registered before any N7a′ row
- κ1 = W3's cand15/n3c_kappa.py formula, unchanged: the pooled per-session VMAF-sum gain of N3 (srch_fs, κ 0) vs the pick, over the pooled per-session switch-part-sum increase (dB). κ2 = 2·κ1.
  Computed on R15-0 rows, the forecaster of this screen:
  - N3 rows: run now on d300 imod K76 r150 (run_screen2, out d300_n7p_r150k76, variants15_n7p_n3.json);
  - pick rows: W3's runs/m/d300_r15c_r150k76.
  κ values are fixed by that computation before any N7a′ cell row exists.
- Disclosure: the formula is planner-agnostic (it prices N3's extra switching, not the charging scheme). If κ1 ≈ 5.59, the κ1 cell is close to the killed N7a and only κ2 is a materially new point.
- Cells: N3c levers + srch_swr 1 at κ1 and at κ2. Screen D300 vs N3c κ5.59 @R15-0, W3's Stage-1 rule (s1_score.py).
  Reported: bytes and redownload vs all 4 comparators, rebuffer vs Thr CI (n7_comp.py). A survivor's flag goes to W6.
- κ fixed (before any N7a′ cell row): the unchanged formula on the R15-0 N3 rows vs the pick gives VMAF-sum gain 38.492 / switch-dB-sum increase 7.895, so κ1 = 4.88 and κ2 = 9.76.
  Cells: cand15/variants15_n7p.json (…_fs_swk4.88_swr, …_fs_swk9.76_swr); rows runs/m/d300_n7p_r150k76.

### N7a′ result (D300, paired vs N3c κ5.59 @R15-0; results/S1_R150_D300_N7P*.md): BOTH DIE
- κ1 4.88 + swr: Yin +15 [−8, +37]; rebuffer n.s.; switch part −0.016 [−0.023, −0.009] (regression); VMAF +0.237 [+0.189, +0.288].
  Bytes −2.6 MB, redownload −2.9 MB. vs Thr/BOLA/RMPC/Fugu: bytes +1.24/+2.13/−0.04/−2.74 MB; redownload below all four. Rebuffer vs Thr +0.0022 [+0.0013, +0.0033].
- κ2 9.76 + swr: Yin −70 [−97, −44] (regression); rebuffer n.s.; switch part +0.016 [+0.010, +0.022]; VMAF −0.025 (n.s.). Bytes −0.95 MB, redownload ≈ 0.
- Reading: under consistent charging, κ trades VMAF/Yin directly against the switch part. Measured points vs N3c:
  - κ 4.88: VMAF +0.24, switch part −0.016;
  - κ 5.59 (N7a): VMAF +0.20, switch part −0.010;
  - κ 9.76: VMAF −0.02, switch part +0.016, Yin −70.
  The switch-part-neutral point (≈ κ 7, interpolated) would leave about +0.1 VMAF and a Yin loss near −30, which is again on the frontier.
  Only the byte saving (about 2–3 MB per session, redownload below every comparator) is a clear gain without a regression. No flag goes to W6.

## N8 (coordinator 01:21Z): N3c-B v1 (κ5.59 + rdk 0.000529) with N7a's consistent-κ charging. Pre-registered 2026-11-06 ~01:35Z, before any N8 row
- Merge: W3's rdk/tbk byte prices are now also charged inside srch15 RungValues._values_swr (the consistent-κ path), the same as in values(). Bit-identity re-checked on 8 d300 windows:
  N3c-B v1 rows (runs/m/d300_r15c_r150k76) 8/8 and N7a′ κ4.88 rows 8/8.
- κ by the unchanged n3c_kappa formula on the combined planner (x2/n8_kappa.py: the same computation, keys as arguments):
  A = the combined planner at κ 0 = N3 + rdk 0.000529 (cand15/variants15_n8_k0.json), run now on d300 imod K76 R15-0 -> runs/m/d300_n8_r150k76; the pick rows are W3's d300_r15c_r150k76.
  κ1 = A's pooled VMAF-sum gain / its switch-dB-sum increase vs the pick; κ2 = 2·κ1. Both are fixed before any N8 cell row.
- Cells: N3 + rdk 0.000529 + srch_swk κ + srch_swr 1, for κ ∈ {κ1, κ2}.
- Stage 1: d300, imod, K76, R15-0, W3's s1_score.py paired vs the PICK (standard rule). Deltas vs N3c-B v1 are descriptive.
  Reported: total and redownload bytes vs all 4 comparators and the Thr-rebuffer CI (x2/n7_comp.py). Goal (descriptive): total bytes ≤ BOLA's with no Stage-1 regression.
- A survivor's flag goes to W6.
- κ fixed (before any N8 cell row): A (N3 + rdk v1, κ 0) vs the pick on R15-0 d300 gives VMAF-sum gain 38.782 / switch-dB-sum increase 7.991, so κ1 = 4.85 and κ2 = 9.7.
  Cells: cand15/variants15_n8.json; rows runs/m/d300_n8_r150k76.

### N8 result (D300, imod, K76, R15-0; w3/cand15/results/S1_R150_D300_N8*.md): BOTH SURVIVE vs the pick
- Paired vs the pick (Stage-1 rule):
  - N3c-B v1 (reference, same rows): Yin +196, rebuffer +0.0010 n.s., switch part +0.024, VMAF +0.46; total +2.55 MB, redownload ≈ 0.
  - N8 κ4.85: Yin +214 [+171, +261]; rebuffer +0.0006 [−0.0005, +0.0019]; switch part +0.0003 [−0.011, +0.011]; VMAF +0.707 [+0.585, +0.847]. SURVIVES. Total +2.39 MB, redownload −0.68 MB.
  - N8 κ9.7: Yin +157 [+117, +201]; rebuffer +0.0014 [+0.0003, +0.0027]; switch part +0.049 [+0.036, +0.062]; VMAF +0.432 [+0.310, +0.572]. SURVIVES. Total +1.52 MB, redownload −0.41 MB.
- vs N3c-B v1 (descriptive):
  - κ4.85: VMAF +0.24, switch part −0.024 (sig.), bytes −0.16 MB.
  - κ9.7: switch part +0.025, bytes −1.03 MB, Yin −38 (sig.), VMAF −0.03 n.s.
- Bytes vs Thr/BOLA/RMPC/Fugu (MB):
  - κ4.85: +0.88 / +1.77 / −0.40 / −3.10;
  - κ9.7: +0.01 [−0.74, +1.05] / +0.90 [+0.14, +1.91] / −1.27 / −3.97;
  - N3c-B v1: +1.04 / +1.93 / −0.24 / −2.94.
  - Redownload below all 4 comparators for both cells.
  - Rebuffer vs Thr: κ4.85 +0.0017 [+0.0008, +0.0027]; κ9.7 +0.0025 [+0.0017, +0.0035].
- Goal (total bytes ≤ BOLA's): NOT met. κ9.7 is closest (+0.90 MB vs BOLA, CI excludes 0; tied with Thr).
- Descriptive tie-break (W3's rule, min over binding metrics of estimate / CI half-width): κ4.85 0.03 (switch part ≈ 0); κ9.7 1.17. κ9.7 ranks first. The coordinator/W3 decide any next stage.
- Hand-off (01:49Z):
  - W3 merged N8 into claude/r14-w3 (2802c042); off = identical on W3's side, 40/40.
  - W6 ported it to fcabr (claude/r14-w6 39e05f1d: planner.switch_cost_in_rollout, objective redownload/total-kbit prices). With the flags off, every config hash is unchanged.
    fast_sel reproduces d300_n8_r150k76 at 300/300 for the pick, _fs_rdk, swk5.59_rdk, swk4.85_rdk_swr and swk9.7_rdk_swr.
  - Latency, one idle core, scalar engine: N8 κ9.7 p99 40.8 ms (median 23.8 ms), within the 50 ms budget; r150 pick p99 16.1 ms.
