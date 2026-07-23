# Pre-registration P1: Stall-SLO theorem + price-of-guarantee crossover + mu=16 rescore

Date written: 2026-07-23 (before any result number, mu*, or gate verdict is computed).
Author: automated execution pass over OPUS_MAX_PLAN section 2, item P1.
Scope: zero new experiments. Every number traces to a frozen file listed below.
Honesty rules: OPUS_MAX_PLAN sections 0.3 and 5 apply verbatim. Full tables published
regardless of outcome. Gates never soften after data is seen.

## Frozen inputs (read-only; no output path points at any of these)

- `_work/fcabr/precursor_certificate.py` (buffer-reachability lemma + RTT-explicit download model)
- `_work/fcabr/certificate.py` (the PoC F0 lemma the above extends)
- `_work/fcabr/poc2_results.json` (sim seed 999, n=40/policy, per-cliff coverage + violation)
- `_work/fcabr/metric_sensitivity_mu16.txt` (frozen mu-sweep, seed 999)
- `_work/fcabr/select_results.json` (training-seed grid; source of the 4.57 candidate)
- `_work/fcabr/models/lcb_precursor.*`, `_work/fcabr/models/lcb_thr.*` (frozen LCB heads)
- `_work/scopus/pensieve/actor.pt`, `gate_final.json` (frozen Pensieve + harness anchor)
- `_work/fcabr/browser/calib2/campaign_results/` (browser reserved seeds {13,37,71,91}
  sessions + `.fcabr_dec.json` certificate decision sidecars)
- `_work/fcabr/browser/calib2/score_heldout.json`, `calib2_findings.md`, `campaign_findings.md`

## Seed discipline

Train/fit/calibrate seeds {7,42,123,999} are NOT used to evaluate. Reported evidence
comes only from: sim held-out seed 999 (a train seed the LCB was NOT fit on; the LCB was
fit on {7,42,123} and CQR-calibrated on {123}), and browser reserved seeds {13,37,71,91}
(never fit or calibrated on). This matches how poc2 and the calib2 campaign were frozen.

## (a) Theorem 1 to attempt

Statement to attempt (union bound over the two lemma premises):

> Under exchangeability of the calibration and test residuals, for any horizon H and any
> rung r that the online certificate certifies at a decision, the probability that
> playback stalls within the next H segments given r is certified is at most
> delta_thr + delta_rtt, where delta_thr is the one-sided CQR miscoverage target of the
> min-goodput-over-next-H throughput LCB and delta_rtt is the miscoverage of the RTT upper
> bound.

Proof route: (1) the buffer-reachability lemma in precursor_certificate.py is DETERMINISTIC
given the two premises (realized channel goodput g_n >= bw_LCB and realized rtt_n <= rtt_UB
for all n in the horizon); if both hold, the certified worst-case buffer trajectory
lower-bounds the true buffer, so no stall. (2) Therefore {stall within H, r certified} is a
subset of {premise fails somewhere in the horizon} = {goodput premise fails} UNION {RTT
premise fails}. (3) Union bound: P(stall within H | r certified) <= P(goodput premise fails)
+ P(RTT premise fails). (4) The CQR construction on the min-over-horizon label makes ONE
coverage event cover the whole horizon, so P(goodput premise fails over H) <= delta_thr by
marginal CQR validity under exchangeability; P(RTT premise fails) <= delta_rtt by the
one-sided RTT quantile.

Exchangeability is stated as the explicit assumption (closed-loop CQR is not iid; the
attached empirical checks are the honesty control, not a proof of exchangeability).

## KILL criterion (pre-declared, from the plan)

If the union bound does NOT compose cleanly, publish the lemma-level statement only and say
why. Specifically, the two premises must be jointly sufficient for no-stall in the direction
needed (both-hold => no-stall), which precursor_certificate.py's lemma already gives as a
deterministic implication; the union bound only needs sub-additivity of probability, which
holds unconditionally. The remaining hazard is that the two miscoverage events are not
separately controlled at delta_thr and delta_rtt (e.g., rtt_UB is not independently
calibrated). If rtt_UB is a within-window running max rather than a calibrated quantile,
delta_rtt is not a controlled coverage level; in that case the theorem is downgraded to:
P(stall within H | certified) <= delta_thr + P(rtt premise fails), with the RTT term stated
as an empirically-measured, not guaranteed, quantity. This downgrade is disclosed, not hidden.

## (b) Corollary to write

delta = an operator-tunable per-session stall-risk budget (an SLO dial): choosing delta sets
the horizon-wide stall-probability ceiling; larger delta = more aggressive bitrate, higher
stall ceiling. One paragraph.

## (c) mu* crossover (shared with P2c; computed once here)

Definition: mu* = the rebuffer weight at which FC-ABR's mean linear QoE equals the trained
Pensieve's, using the committed linear-QoE formula (q(R)=target_bitrate/1000 Mb/s;
QoE = mean_n q - mu*(stall_seconds/n) - mean_n|dq|).

- mu*_sim: from the frozen metric_sensitivity mu-sweep (seed 999, headline config
  delta=0.3/H=1/max_up=7). Report the exact linear-interpolated crossover between the two
  bracketing grid mu values, plus the coarse grid-reported threshold.
- mu*_browser: from `campaign_results/` reserved seeds {13,37,71,91}, ALL 10 profiles, FC-ABR
  vs pensieve_trained. Aggregate exactly as score_heldout does (per-profile mean of per-session
  QoE, then unweighted mean over the 10 profiles), giving QoE_algo(mu) = C_algo - mu*D_algo
  (linear in mu); solve for the crossover. NO profile is excluded. Verification gate before
  trusting mu*_browser: the reconstruction MUST reproduce the frozen score_heldout aggregate
  FC-ABR 3.878 and Pensieve 5.120 at mu=16 to within 0.01.

Output: `_work/fcabr/analysis/results/mu_star.json` with (mu*_sim_exact, mu*_sim_grid,
mu*_browser, the C/D coefficients, the verification residuals).

## (d) mu=16 rescore + matched-information decomposition

Reproduce the frozen sim anchors deterministically (native python, frozen models/traces;
this is a re-score/re-sim of frozen assets, not Docker/training/browser), then add the
throughput-only arm at mu=16:

- Verification anchors that MUST reproduce exactly (else abort and report mismatch):
  precursor H1 QoE@4.3 = 4.849195 (poc2 headline precursor agg); thr H1 QoE@4.3 = 4.229073
  (poc2 headline thr agg); Pensieve QoE@4.3 = 5.182200 (poc2 references); precursor H1 QoE@16
  = 4.541 and Pensieve QoE@16 = 4.301 (metric_sensitivity_mu16.txt).
- New number: throughput-only-LCB (certificate-alone, no cross-layer telemetry) QoE@16, same
  headline config (delta=0.3/H=1/max_up=7). Decomposition columns at mu=16:
  certificate-alone (thr) vs certificate+telemetry (precursor) vs Pensieve.
- Reconcile 4.54 vs 4.57 to ONE number with its source. Pre-declared hypothesis to test
  (not assumed true): 4.541 is the QoE at mu=R_max=16 (the scorer's primary weight,
  R_max=LADDER[-1]/1000=16); 4.567 is the QoE at mu=15 (a neighbouring sweep row) and/or
  4.571 is a training-seed-grid (n=120, mu=4.3) value from select_results.json, i.e. a
  different quantity. The reconciled single sim headline number is whichever traces to
  mu=R_max on seed 999; report the source line for both candidates.

Output: `_work/fcabr/analysis/results/mu16_decomp.json`.

## GATE (pre-declared; the plan's exact wording)

The theorem enters the manuscript only if the measured joint-premise / certificate-violation
rate is <= delta on EVERY cliff on sim held-out seed 999 AND browser reserved {13,37,71,91},
read from frozen logs only.

Operationalization (declared before computing the browser verdict):
- delta reference = the certificate's nominal risk budget = the headline delta = 0.30 (the
  browser certificate deflates the raw delta=0.30 LCB further with the frozen constants
  kappaMin=0.85 etc, so 0.30 is the conservative ceiling to test against).
- Sim cliffs: read the frozen per-cliff violation_rate directly from
  poc2_results.json.cliff_coverage_headline.precursor (the fraction of mid-play chunks that
  rebuffered). Cliffs = {lte_5g_handover, starlink_obstruction_cluster, dsl_crosstalk_retrain,
  train_tunnel_fades, wifi_roam_congested_ap}.
- Browser cliffs: the theorem conditions on "rung certified". The theorem-faithful estimator
  is the per-decision rate P(a mid-play stall follows a decision whose chosen rung was
  certified, i.e. safe_set_size>=1 and chosen<=certified_top). Computed from the frozen
  `.fcabr_dec.json` sidecars (safe_set_size, certified_top, chosen, buffer_before) aligned to
  the frozen session stall stream, with startup buffer-fill excluded. ALSO report the coarser
  liberal rate (any mid-play stall over mid-play decisions, matching the sim cert_diag
  definition) and the per-session steady-stall cell count, so nothing is hidden by the choice
  of estimator.
- PASS iff the theorem-faithful per-cliff violation rate is <= delta on every cliff, both sim
  and browser. If any cliff exceeds delta, DOWNGRADE to a conditional statement disclosing the
  violation (do not drop silently), per the plan.

## Deliverables

- this pre-registration (committed before computing)
- `_work/fcabr/analysis/p1_theorem.md` (theorem, proof sketch, corollary, gate verdict)
- `_work/fcabr/analysis/mu_star.py`, `mu16_decomp.py`, `gate_premise.py`
- `_work/fcabr/analysis/results/mu_star.json`, `mu16_decomp.json`, `gate_premise.json`
