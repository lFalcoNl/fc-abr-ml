<!--
  FC-ABR v4 manuscript: the clean Scopus submission build (2026-08-08).
  Single-generation (v2.2 deployed system), novelty-led (achievability ceiling
  + calibrated certificate), journal-scale. Every number is unchanged from the
  frozen evidence in abr_v2/evidence/phase3_v21 and
  _work/feasibility/realizability_map. The full-history manuscript remains at
  _work/scopus/manuscript/scopus_fcabr_v2.md (tagged v3-publishing-final).
-->

# Machine Learning-Based Adaptive Bitrate Control for QoE-Aware Delivery of Streaming Services in Cloud Environments

**Makohon P. I.**

[[PENDING: affiliation, ORCID, e-mail]]

**Keywords:** adaptive bitrate streaming; quality of experience; conformal prediction; stall-freedom guarantee; imitation learning; HTTP adaptive streaming; cloud video delivery; Pensieve; service-level objective; oracle regret

---

## Abstract

Learned adaptive-bitrate controllers trade rebuffering for quality and are judged by mean quality of experience. We ask whether a learned controller can instead carry a formal, online stall-freedom guarantee, and what it costs. FC-ABR (feasibility-certified adaptive bitrate control) computes, at every segment, a certified-safe set of bitrate-ladder rungs by a buffer-reachability recursion over a conformalized lower confidence bound on throughput, and selects quality only inside that set; a proven lemma reduces stall-freedom to the bound's coverage. In a reproducible simulator the rebuilt controller is significantly best against six baselines, including a fairly trained Pensieve and a Comyco-style imitation learner, with the field's lowest rebuffering; against a clairvoyant true-future planner it captures 60 to 98 percent of every baseline's physically winnable gap, with 2.5 to 3.0 times less regret than the strongest baselines, and its conformal bound holds its coverage target on held-out data. Ported into a real Chromium and HLS.js player, the certificate holds and the controller is the most stall-free of six, while transport conservatism prices the guarantee in bitrate. All artifacts are reproducible.

---

## 1. Introduction

Adaptive-bitrate (ABR) control decides, one segment at a time, which quality rung of an encoded bitrate ladder a video player fetches, trading picture quality against the risk of a rebuffering stall. It is the client-side control loop of essentially all HTTP video delivery. In a cloud-served pipeline it is the one decision delegated to the client edge: a cloud origin and its content-delivery network produce, store, and fan out the encoded ladder and manifest, while only the player observes the instantaneous last-mile channel and must choose the rung. Improving that client-edge decision improves the QoE of a cloud-delivered service without touching the cloud back end, which is the concrete and bounded sense in which this work contributes to deploying information services in cloud environments (Section 2.5 states the boundary explicitly).

Learned ABR controllers are usually justified by scenario tables in which the learned policy beats classical heuristics on a mean-QoE metric. That framing hides a structural tension that this paper puts at the center. A single-policy controller with a fixed aggressiveness cannot be both aggressive on benign links (where grabbing the top rung is correct) and stall-free on bandwidth cliffs (where any over-commitment drains the buffer to zero). A trained Pensieve resolves the tension in one direction: it is aggressive everywhere and accepts the stalls that follow. The question we pursue is whether the tension can instead be dissolved by construction, with a controller that is aggressive exactly when it can prove that aggression is safe.

FC-ABR (feasibility-certified adaptive bitrate control) is that controller. At each segment it computes, from a lower confidence bound (LCB) on channel throughput and the current buffer level, the set of ladder rungs whose worst-case buffer trajectory is provably nonnegative over a horizon; it then selects quality only inside that certified set. Aggression on benign links follows because the certified set includes the top rung when the channel can carry it; stall-freedom on cliffs follows by construction because the certificate refuses any rung it cannot prove safe. The guarantee is conditional (it holds while the realized throughput stays at or above the LCB), which turns the entire problem into calibrating a fade-aware throughput lower bound, and that is where a learned, cross-layer, conformalized predictor earns its place.

A second framing choice runs through the paper: we judge every controller, ours included, against the scenario's achievability ceiling rather than only against each other. A leaderboard delta conflates two quantities, how much improvement a scenario physically offers and how much of that offer a controller collects; regret against a clairvoyant true-future planner on identical episodes separates the two. This reading does two jobs a leaderboard cannot (Section 6): it shows the deployed controller collects most of what was physically collectible (60 to 98 percent of every baseline's oracle gap, with 2.5 to 3.0 times less regret than the strongest learned and classical baselines), and it proves the few residual per-scenario losses are oracle-thin, cells where even clairvoyance moves at most +0.10 to +0.77, so no causal policy can harvest much there.

**Contributions.** We make five, and we state each at its true, bounded strength.

1. **The FC-ABR mechanism (Section 3).** An online, per-segment buffer-reachability stall-freedom certificate over a throughput LCB, with a lemma reducing the guarantee to LCB coverage; a trained multi-quantile throughput head conformalized online by the standard split-conformal form, over causal cross-layer telemetry that anticipates bandwidth cliffs a throughput-only bound cannot; an imitation-trained selector confined to the certified set; and a horizon-wide stall-probability budget exposed as an operator SLO dial (Theorem 1). This is a new composition with named predecessors, not a new learning algorithm.

2. **A complete-roster, pre-registered held-out result (Sections 4 and 5).** On a frozen 80-session protocol the deployed controller is statistically significantly best against all six baselines after multiple-comparison correction (every adjusted p at most 0.0004), including both learned paradigms: a fairly in-substrate-trained Pensieve (+0.685, beaten in 9 of 10 scenarios and at every rebuffering weight from 4.3 to 30) and a Comyco-style imitation baseline (+6.801) whose unconstrained clairvoyant-imitation is the exact counterpart of FC-ABR's own training signal, so that gap directly measures the certificate's contribution. The controller is first at BOTH reported metric weights, holds the lowest rebuffering in the field, significantly beats the certificate-only ablation (+1.442), and the direction replicates at all five training seeds.

3. **An achievability-ceiling reading of the result (Section 6).** Every controller is scored by its regret against a clairvoyant true-future planner on identical episodes, and the deployed controller is credited only with the share of each baseline's physically winnable gap it captures: 60 to 98 percent, with regret 0.453 against Pensieve's 1.138 and RobustMPC's 1.361, and the residual per-scenario losses are bounded as oracle-thin.

4. **A calibration audit of the mechanism (Section 6.3).** The certificate's deployed probabilistic engine passes a direct held-out calibration audit (measured coverage 0.836 at the 0.80 target), while an auxiliary learned stall-risk head fails its reliability audit (Brier 0.131 against a 0.044 climatology) and is excluded from the deployed rule by validation itself; the failed reliability curve is reported as a negative finding, not omitted.

5. **A realizability instrument for the sim-to-real gap (Section 7).** Exact clairvoyant dynamic-programming optima with certified numerical brackets are replayed tick-by-tick in an unmodified Chromium and HLS.js player across the full 40-pair grid: certified sim optima are transport-realizable exactly on the stable links (Delta at or below 0) and collapse progressively as disruption deepens (24 of 38 measured pairs above Delta = 2, two pairs failing before playback even starts). Together with the first-generation browser deployment of the certificate, in which the controller is the most stall-free of six but pays a measured bitrate cost, this quantifies what a stall-freedom guarantee costs under real transport instead of hiding it.

We state up front what we do not claim. There is no new learning algorithm. The complete-roster significance claim is scoped to the deterministic simulator substrate; the browser evidence in this paper is the first-generation certificate deployment and the realizability instrument, and porting the rebuilt v2.2 learned certificate into the browser under the same discipline is declared future work. The strongest defensible claims are the formal guarantee, the complete-roster result with its achievability reading, and the quantified sim-to-real characterization.

---

## 2. Related Work and Honest Positioning

### 2.1 Model-based, buffer-based, and rate-based control

Yin et al. [1] formulated ABR as model-predictive control (MPC) over a linear QoE objective that sums bitrate utility, a rebuffering penalty, and a smoothness penalty, and proposed setting the rebuffering weight to mu = R_max (the maximum ladder bitrate); RobustMPC hedges the throughput forecast with a confidence discount. This is the QoE family and the primary weight we adopt. BOLA [3] derives a buffer-level Lyapunov controller that is provably near-optimal for a utility objective and reported being within 84% to 95% of the offline optimum, a reminder that the offline optimum is the field's standard ceiling line. BBA [4] is the canonical buffer-based rule, and rate-based EWMA control is the simplest baseline. FESTIVE [20] and Oboe [5] (which auto-tunes controller parameters per network state) are adjacent tuning-centric approaches, and Bentaleb et al. [19] survey the space.

RobustMPC is the closest classical relative of FC-ABR: both hedge against throughput uncertainty. The differences are structural. RobustMPC selects a single rung by optimizing QoE under a point throughput discount; FC-ABR computes a certified set of safe rungs at a stated confidence level delta by a buffer-reachability argument and then optimizes quality only inside that set. RobustMPC has no stall guarantee and no certified safe set to optimize quality within; FC-ABR has both.

### 2.2 Learned ABR and the predecessors of our ingredients

Pensieve [2] trained a reinforcement-learning policy in a segment-level simulator and reported gains over MPC and BOLA, establishing learned ABR as a policy class; we compare against a faithful from-scratch re-implementation trained fairly in our substrate (Section 4.3). Comyco [7] imitates an offline instant-solver (an N-step lookahead over a virtual player), so a DP-style optimum already drives a shipped learned policy; our second learned baseline instantiates exactly this paradigm, and our own training signal is its certificate-constrained counterpart. Puffer / Fugu (Yan et al. [6]) showed with a year-scale real-world deployment that in-situ learned control beats simulator-trained policies and that simulator results often fail to transfer to the wild; Section 7 is a controlled, single-testbed instance of that lesson. MERINA [11] (meta-reinforcement learning) and Genet [12] (automatic curriculum) are state-of-the-art efforts to improve exactly the cross-network generalization that remains hard for learned ABR. CS2P [13] contributes data-driven throughput prediction.

We claim no new mechanism and we name the predecessor of each FC-ABR ingredient explicitly, following an adversarial prior-art audit of this project.

- **The precursor-aware LCB** descends from cross-layer ABR. piStream [8] and CQIC [9] pioneered feeding lower-layer signals to ABR to anticipate collapse, but they read radio and physical-layer indicators (LTE CQI, resource utilization) that require SDR or radio access; more recently, cross-layer ABR over QUIC [21] shared transport-layer state across the QUIC and DASH boundary with the ABR controller, still short of a calibrated stall-freedom bound. Our precursor is a transport- and application-observable construction (queue delay, jitter, loss, RTT trend, cross-traffic) computable in a browser, and its novelty is only in that specific, deployable feature set plus its conformal calibration, not in the idea of cross-layer anticipation. CS2P [13] and Fugu's transmission-time predictor [6] are the throughput-prediction lineage.
- **The conformal calibration** is Conformalized Quantile Regression (Romano et al. [14]) with a one-sided lower offset, itself grounded in conformal prediction [15]. Applying it to an ABR throughput lower bound is, to our knowledge, uncommon, but the method is standard.
- **The buffer-reachability certificate and the "quality within a safe set" structure** are an instance of safe reinforcement learning via shielding and action masking (Alshiekh et al. [16]; survey Garcia and Fernandez [17]), where a runtime layer restricts a learned policy to a safe action set. The novelty relative to a fixed shield is that our safe set is computed online from a probabilistic throughput bound by an explicit reachability argument with a confidence level, rather than being a precomputed automaton.
- **The offline-optimal DP as a ceiling** is textbook [1], [3], and Comyco [7] already uses a DP-style optimum as a teacher. What is fresh in Section 7 is the certify-then-replay realizability check, not the DP.

### 2.3 Simulator bias and the sim-to-real gap

CausalSim [10] formalizes the failure our Section 7 measures: trace-driven simulators are biased, and replaying an intervention in simulation over-states its real performance. Our realizability instrument is a concrete, quantified instance, obtained by replaying certified-optimal schedules in a real player rather than by a causal-estimation framework. Puffer [6] is the empirical precedent for the same lesson at deployment scale, and "Into the Wild" [29] shows that lab and single-region testing both fail to predict real deployment and calls for root-cause attribution; Section 7 supplies a mechanistic one for the certificate case.

### 2.4 Conformal methods, runtime safety, and the closest foils

Conformalized quantile regression [14] gives distribution-free finite-sample coverage under exchangeability; Gibbs and Candes [28] relax exchangeability to online adaptive coverage under distribution shift, the natural extension if FC-ABR's fixed-offset head is later made online (we deliberately keep the deployed head fixed-offset split-conformal so the per-session guarantee stays finite-sample, Section 3.5). Simeone and colleagues [31] brought conformal calibration to wireless AI with the same formal-coverage motivation; ours is the ABR-throughput instantiation. In video specifically, the closest contemporary is "Risk as a Resource" [30], which ships an online conformal risk budget for 360-degree viewport prediction: a risk dial, but for the viewport task, not for a stall-freedom certificate on the bitrate decision.

Constraining a learned policy to a certified-safe action set is the shielding and action-masking pattern [16], [17]; its control-theoretic instances are control barrier functions [26] and the Simplex runtime-assurance architecture [27], in which a verified backup guards an unverified high-performance controller. Lindemann, Cleaveland, Shim, and Pappas [25] plan with conformal prediction regions valid at a user-chosen probability; FC-ABR is the ABR-domain member of this family, with the reachability certificate as the backup, the conformal delta as the confidence, and the safe set computed online rather than precompiled. In networking, the online-safety-assurance work of Rotman et al. [24] wraps a learned video-streaming policy with a runtime uncertainty check that falls back to a heuristic when the policy is out of distribution: the same protective instinct, but a fallback trigger, not a coverage-guaranteed reachability certificate, and with no tunable stall-probability budget. The most direct foil is SafeSABR [22], which also targets safe ABR with a runtime safety auditor over a learned CVaR-PPO policy and a throughput-lower-bound estimate; it validates the problem but reports no distribution-free coverage guarantee, no formal reachability certificate, and no real-client evaluation, and its auditor is welded to its own policy. BayesMPC [23] is the uncertainty-aware relative on the model-based side, with a learned posterior but no distribution-free coverage and no stall-freedom certificate. The generalization line (MERINA [11], Genet [12]) answers distribution shift by training harder; FC-ABR answers the same shift complementarily by refusing to over-commit whenever the calibrated bound cannot prove safety, so the guarantee holds on networks never trained on (subject to exchangeability). LLM-for-networking approaches such as NetLLM [32] are orthogonal, a capability axis rather than a safety guarantee.

### 2.5 The defensible delta, stated plainly

Ranked from most to least novel: (i) the FC-ABR mechanism as a composition (an online buffer-reachability certificate over a calibrated cross-layer LCB, constraining a certificate-confined learned selector), which is the paper's core and is a new structure even though each part has a predecessor; (ii) the achievability-ceiling and calibration reading of a complete-roster result; (iii) the certify-then-replay realizability instrument and the measured cost of the guarantee under real transport; (iv) the reproducible testbed and fairly trained learned baselines (rigor, not novelty). We do not claim a new learning algorithm. The cloud framing is bounded: FC-ABR is the client-edge rung-selection component of a cloud video pipeline, and the evaluation artifact is a cloud-deployable container; we do not model or optimize origin placement, CDN-node selection, autoscaling, or transcoding cost, and we do not overstate the tie.

---

## 3. The FC-ABR Mechanism

FC-ABR has four parts: a buffer-reachability stall-freedom certificate (Section 3.1) with a supporting lemma (Section 3.2), a trained multi-quantile throughput lower bound conformalized online (Section 3.3), an imitation-trained selector confined to the certified set (Section 3.4), and a horizon-wide stall-probability budget with an operator dial (Section 3.5). Section 3.6 states the deployed decision procedure end to end.

### 3.1 The buffer-reachability certificate

Let the ladder have rungs r in {0, ..., 7} with real per-segment sizes size_bits(r, n) (the actual variable-bitrate HLS byte sizes, not a nominal constant-bitrate approximation), segment duration seg = 4.004 s, and buffer cap b_max = 15 s. Given the current buffer level b0, a lower confidence bound bw_lcb on channel goodput, and a conservative upper bound rtt_ub on round-trip latency, define the worst-case download time of rung r for the n-th future segment as

    dl(r, n) = size_bits(r, n) / bw_lcb + rtt_ub

<!-- OMML:eq_dl REPLACES_PREV -->

and roll the worst-case buffer trajectory forward over a horizon H:

    b_{n+1} = min( b_max, max(0, b_n - dl(r, n)) + seg ),   b_0 = b0.

<!-- OMML:eq_recursion REPLACES_PREV -->

A rung r is **certified-safe** if and only if dl(r, n) <= b_n for every n in {0, ..., H-1}, that is, if under the pessimistic throughput bound the worst-case download never exceeds the buffer available when it starts. Selection is confined to this set, subject to a smoothness up-cap max_up on the number of rungs the controller may climb in one step; down-shifts are never capped, so a shrinking certificate is obeyed immediately. The certificate is phase-aware: during the startup fill the player has not begun playback, so no rebuffering can accrue by definition (startup latency is time to first frame, which the committed scorer does not penalize); the bound models fill segments as drain-free and switches to the drain dynamics above exactly at the startup threshold. A corollary removes the smoothness up-cap during the fill: for a monotone climb the scorer's total switch penalty telescopes to the difference between the final and initial rates regardless of step count, quality is strictly higher the earlier the top rung is reached, and the phase-aware certificate guarantees the fill is stall-free, so capping the startup climb is provably pure loss under the metric.

The horizon H and the confidence level delta (through the LCB) are the two knobs that trade guarantee depth for bitrate: larger H requires safety further into the future and lowers the certified rung; smaller delta demands a tighter (lower) bound and does the same. They are pure risk dials, not retrained parameters.

### 3.2 Lemma: a certified rung cannot stall while true throughput stays at or above its LCB

**Lemma.** Fix a segment and a rung r certified-safe under (b0, bw_lcb, rtt_ub) over horizon H. Suppose that over the next H segments the realized channel goodput g_n satisfies g_n >= bw_lcb and the realized latency is at most rtt_ub. Then the realized buffer trajectory stays nonnegative for all n in {0, ..., H}, that is, the player does not stall on those segments.

**Proof sketch.** The realized download time dl_real(r, n) = size_bits(r, n) / g_n + rtt_real <= size_bits(r, n) / bw_lcb + rtt_ub = dl(r, n), because g_n >= bw_lcb and rtt_real <= rtt_ub. The buffer recursion b_{n+1} = min(b_max, max(0, b_n - dl) + seg) is monotone nondecreasing in (minus dl); hence a smaller realized download time yields a realized buffer at least as large as the certified worst-case buffer at every step. The certificate guarantees the worst-case buffer never requires a download exceeding the available buffer (dl(r, n) <= b_n for all n), so the realized buffer never drains to a stall. QED.

The lemma is the point of the construction: it reduces the stall-freedom guarantee to a single condition, that the realized throughput does not fall below its LCB over the horizon (LCB coverage). Everything else (the reachability recursion, the real chunk sizes, the RTT upper bound) is exact bookkeeping. The guarantee is therefore only as good as the LCB is a genuine lower bound, which is why a naive trailing-quantile LCB is insufficient and a calibrated, fade-aware LCB is essential.

### 3.3 The learned multi-quantile LCB, conformalized online

A proof-of-concept established the failure mode of a throughput-only LCB directly: a trailing empirical quantile of recent throughput lags a sharp fade, because the window stays high for several segments after the channel collapses (for example, on an evening-congestion trace the raw bandwidth falls 13 to 2.5 Mb/s in one sample while an 8-sample 0.1-quantile still reads about 8 Mb/s), so the certificate admits a rung the link can no longer carry and stalls; and forcing coverage up by globally shrinking the bound crushes the delivered bitrate. A trailing quantile is simultaneously too loose on drops and too tight on recoveries. The certificate adds structure, not information; the information has to come from a better predictor.

The deployed bound is therefore a **trained, precursor-aware, multi-quantile throughput head, conformalized online**. The network (Section 4.5 states the full architecture and training recipe) observes a causal window of 10 decision steps of 32 cross-layer features, all measured on already-downloaded segments so that no future information leaks: a throughput tier (level, velocity, acceleration, short-window slope, deviation from a slow baseline) and a cross-layer tier (RTT, queue delay, packet loss, cross-traffic share, and jitter, each as a level, a first difference, and a slope). The predictor head emits three lower quantiles of the horizon-minimum goodput, trained jointly with the standard pinball loss at tau in {0.1, 0.2, 0.3} (multi-task quantile regression calibrates each level better than a lone head), and the policy consumes the quantile matching the deployed delta.

<!-- OMML:eq_pinball -->

At run time the raw quantile q_raw is corrected by the standard split-conformal form: subtract the (1 - delta) empirical quantile of the head's own recent raw residuals, collected within the session. The correction is two-sided (a conservative head is pushed up, an optimistic one pulled down) at the same coverage level, the lemma of Section 3.2 is unchanged, and the policy falls back to a classical harmonic-mean conformal bound (with a manifest-declared prior at the first decision) until the online residuals calibrate. One implementation detail proved decisive and is reported as a finding: an earlier variant clamped the conformal margin at zero, which silently forbids the calibrated upward correction and cost 1.6 QoE on one scenario; restoring the textbook form (validated on the validation seeds before any held-out look) produced the results of Section 5.

<!-- OMML:eq_cqr -->

The cross-layer tier is causal because bufferbloat announces a fade: as a queue fills, RTT and queue delay inflate before throughput collapses. On an evening-congestion trace the queue delay ramps 42 to 180 ms, RTT 74 to 274 ms, cross-traffic share 0.17 to 0.69, and jitter 29 to 104 ms over roughly 11 s before the raw bandwidth cliffs; every cliff scenario in the suite carries this bufferbloat signature, while the stable scenarios have zero drops and flat precursors. The learned bound reads the saturated queue and drops ahead of the fade; a throughput-only bound cannot. Because delta can be retargeted from the trained quantiles by recomputing the conformal offset, it remains a pure risk dial.

### 3.4 Learned selection inside the certified set

Selection inside the certified set is learned. An offline teacher with true-future access scores every certified rung by branching the actual simulator over the horizon and labels the QoE-optimal first action; a recurrent network is trained by imitation, masked to the certified set, and the decision hyperparameters (the stall-risk veto threshold and the up-cap) are selected on the validation seeds and frozen into the checkpoint. Two structural facts fell out of validation rather than being designed in. The veto selected itself off at every epoch: with the learned quantile bound inside the certificate, anticipation needs no second gate, and the deployed rule is exactly certificate plus actor with zero hand gates. And the trained selector together with the learned bound significantly beats the certificate-greedy configuration over the classical bound (Section 5.4).

The scope of this design is delimited by an earlier finding of the project: when the bound is conservative enough that certified rungs almost never stall in realization, greedy-top is provably in-set optimal (even the clairvoyant in-set optimum does not beat it), because every rung in the set already satisfies the safety constraint and banking buffer inside the set only sheds bitrate. The deployed multi-quantile bound is deliberately tighter: its larger certified sets carry real residual risk at the working confidence level, and there in-set selection, distilled from a lookahead teacher, has genuine value. In-set selection is worthless exactly when the certificate is loose, and valuable exactly when it is tight; safety is structural either way, because nothing the selector outputs can leave the certified set.

### 3.5 Theorem 1: a horizon-wide stall-probability budget, and the SLO dial

The lemma of Section 3.2 is deterministic: if the goodput premise (G), realized goodput at or above the LCB, and the RTT premise (R), realized RTT at or below the bound, both hold over the horizon, a certified rung cannot stall. Turning this into a probability bound needs one calibrated input and one honest concession.

**Assumption (exchangeability).** The CQR calibration residuals and the test-time residuals of the goodput predictor are exchangeable. This is the standing assumption of split-conformal CQR [14]. In closed loop the decision sequence is not i.i.d., so we state exchangeability as an explicit assumption and control it empirically (Section 6.3) rather than claiming it holds; Gibbs and Candes adaptive conformal inference [28] is the route to relax it to online coverage, which we do not invoke because the deployed head is fixed-offset split-conformal, and that is what keeps the per-session budget finite-sample.

**Coverage covers the horizon.** Because the LCB is trained and CQR-calibrated on the minimum goodput over the next H segments, a single coverage event protects the whole horizon: P(not G) = P(min over n < H of g_n < bw_LCB) <= delta_thr, finite-sample and distribution-free under exchangeability. Applying the contrapositive of the lemma and the union bound gives the worst-case statement below.

> **Theorem 1 (deployed form).** Under exchangeability, for any certified rung r and horizon H,
>
>     P(stall within H | r certified) <= delta_thr + rho_rtt,

<!-- OMML:eq_budget REPLACES_PREV -->
>
> where delta_thr is the distribution-free split-conformal miscoverage of the horizon-minimum goodput LCB, and rho_rtt = P(not R) is an empirically measured quantity, not a guarantee.

**The honest RTT downgrade (pre-declared).** The clean two-term distribution-free bound delta_thr + delta_rtt does not compose, because the deployed RTT bound is a within-window running maximum of recent RTT samples, not an independently CQR-calibrated quantile, so P(not R) is not a controlled level. Per the pre-registration we publish the RTT half as measured, not guaranteed. The union-bound composition itself is valid (sub-additivity is unconditional and the lemma supplies the deterministic implication); only the second term's guarantee status is downgraded. The practical slack is large: in the first-generation browser deployment (Section 7.2) the measured rho_rtt is about 0.40, yet the measured P(stall | certified) is 0 on every cliff, because a harmful stall needs both premises to fail together and each RTT overshoot adds only tens of milliseconds to a single segment against a multi-second certified buffer, which the conservative goodput LCB absorbs.

**Corollary (the SLO dial).** delta_thr is set by the operator, not learned, and it is the only knob that moves the guarantee. Choosing delta_thr fixes the per-session, horizon-wide stall-probability budget: a smaller delta_thr widens the LCB, shrinks the certified set, lowers bitrate, and lowers the stall ceiling; a larger delta_thr does the reverse. FC-ABR is thus, to our knowledge, the first ABR controller to expose a tunable, distribution-free, horizon-wide stall-risk budget as an operator SLO dial (for example a premium tier delta = 0.05, a free tier delta = 0.3), with Theorem 1 as the guarantee attached to each tier.

### 3.6 The deployed decision procedure

Algorithm 1 states the complete per-segment rule the deployed controller executes. Figure 1 shows the surrounding system (training pipeline, validation selection, frozen export, runtime stack), and Figure 2 draws Algorithm 1 as a flowchart with its four decision points. The listing is a faithful summary of the committed implementation; the safety-relevant behavior is exactly the certificate of Section 3.1. The stall-risk head appears at line 1 because the network computes it, but no deployed rule consumes it: the veto that would have consumed it selected itself off on validation, and Section 6.3 audits the head's calibration directly.

```
Algorithm 1: FC-ABR v2.2 per-segment decision
Input:  buffer level b0, telemetry window x (10 steps x 32 features),
        per-rung segment sizes size_bits(r, n), horizon H, confidence delta,
        up-cap max_up, phase flag playing, previous rung r_prev
Output: rung to fetch next

 1: (logits, risk, pred) <- LSTM(x)         # actor, stall-risk, predictor heads
 2: q_raw <- pred quantile output at tau = delta
 3: if the online residual window has at least n_min samples then
 4:     Q <- empirical (1 - delta) quantile of the raw residuals
 5:     bw_lcb <- q_raw - Q                 # learned bound, split-conformal corrected
 6: else
 7:     bw_lcb <- classical harmonic-mean conformal bound
 8:               (manifest-declared prior at the first decision)
 9: S <- empty set                          # the certified-safe set
10: for each rung r in the ladder do
11:     b <- b0; ok <- true
12:     for n = 0 .. H - 1 do
13:         dl <- size_bits(r, n) / bw_lcb + rtt_ub
14:         if playing then
15:             if dl > b then ok <- false; break
16:             b <- min(b_max, max(0, b - dl) + seg)
17:         else
18:             b <- min(b_max, b + seg)    # startup fill: drain-free, no stall
19:                                         # possible; switches to the playing
20:                                         # branch at the fill threshold
21:     if ok then S <- S + {r}
22: if S is empty then return rung 0        # certificate withdraws its promise
23: r* <- argmax over S of the actor logits # selection confined to the set
24: if playing and r* > r_prev + max_up then r* <- r_prev + max_up
25:                                         # smoothness cap; exempt during the
26:                                         # startup fill (telescoping argument)
27: return r*
28: after the download completes: append (q_raw - realized throughput) to the
29:     online residual window              # feeds line 4 at the next decision
```

![Figure 1. The v2.2 system around Algorithm 1: domain-randomized traces feed a true-future lookahead teacher; the labeled decisions train a two-layer LSTM with actor, stall-risk, and multi-quantile predictor heads; every decision hyperparameter and the deployed seed are selected on validation only; the frozen model exports through a parity-gated ONNX step into the runtime stack of conformal correction, buffer-reachability certificate, and in-set selection. Drawn programmatically with matplotlib from the committed configuration; vector original in the repository.](../figures/fig_architecture_v22.png)

![Figure 2. Algorithm 1 as a flowchart. The four decision points are the calibration-window test (learned versus classical bound), the phase test inside the certificate (startup fill is drain-free), the empty-certified-set test (the certificate withdraws to rung 0), and the smoothness up-cap test (exempt during startup). Drawn programmatically with matplotlib; vector original in the repository.](../figures/fig_flowchart_v22.png)

---
## 4. Experimental Design

### 4.1 Substrate, testbed lineage, and exact environment

All headline evaluations in Sections 5 and 6 run in a deterministic chunk-level simulator that is itself validated byte-for-byte against the project's frozen browser environment: a self-test asserts the per-chunk (delay, sleep, buffer, rebuffer) quantities are identical across the two environments over 144,000 field checks at maximum absolute difference 0.0, so the reachability recursion the lemma proves, the recursion the LCB was trained under, and the recursion the evaluation executes are the same dynamics. The browser testbed behind that lineage, used directly in Section 7, is a real player pipeline: a Chromium browser driving an HLS.js player against an 8-rung 4K ladder (200, 400, 800, 1500, 3000, 6000, 10000, 16000 kbps), 4-second segments, a 15 s buffer target, 120 s sessions with one telemetry tick per second, and network conditions replayed from trace files (bandwidth, RTT, queue delay, jitter, loss, cross-traffic per tick). Figure 3 shows the player during a live session. Table 1 pins every version; all randomness is seed-derived, synthetic traces are generated from a process-stable BLAKE2b hash so a clean re-run reproduces every trace byte-for-byte, and each pipeline command writes a manifest recording the full configuration, Python version, and platform string.

<!-- EVIDENCE: simulator-browser parity 144,000 field checks max|delta|=0.0 - _work/fcabr/precursor_env.py::selftest, _work/fcabr/poc2_precursor_findings.md; testbed constants - _work/scopus/manuscript/scopus_fcabr_v2.md sec 4.1; determinism - abr_v2 blake2b golden test -->

![Figure 3. The browser-in-the-loop testbed during a live session: the HLS.js player (Chromium) streaming the 8-rung 4K ladder at the top rung, with the experiment-configuration panel (controller selection, ML-controlled quality) and the real-time telemetry the controllers consume (bitrate, buffer, throughput, RTT, stalls, switches, inference latency). Screen capture of the running system, unmodified.](../figures/fig_player_screenshot.png)

**Table 1. Exact software and hardware environment (all versions pinned for reproduction).**

| component | exact version |
|---|---|
| Host hardware | Apple Mac mini (2018), Intel Core i5-8500B, 6 physical cores (no SMT), 16 GB RAM, no discrete GPU (training is CPU-only) |
| Host operating system | macOS 15.7.7 (build 24G720) |
| Testbed image OS / engine | Debian GNU/Linux 12 (bookworm); Docker Engine 29.2.1 |
| Player browser | Chromium 148.0.7778.215 (headless, pinned inside the image) |
| Player library | HLS.js 1.6.15 |
| Browser automation | Puppeteer 24.40.0 |
| Orchestration runtime | Node.js 20.19.2 in-image (host Node.js 22.11.0) |
| Python | CPython 3.11.15 |
| ML and export stack | PyTorch 2.2.2 (CPU build); ONNX 1.16.2; ONNX Runtime 1.18.1 |
| Numerics | NumPy 1.26.4; SciPy 1.17.1 |
| Static quality gates | pytest 9.1.1; ruff 0.16.0; mypy 2.3.0 (strict mode) |

### 4.2 Scenarios, seeds, and pre-registration

The held-out evaluation grid is 10 network scenarios (fiber, lte_good, wifi_home, throttled, cable, wifi_roaming, fourg_commute, lte_congested, starlink, cellular_tunnel; the first four are stable links, the remaining six carry fades, volatility, or congestion) crossed with 8 never-touched evaluation seeds, 80 paired sessions per controller, every controller on byte-identical episodes in one simulator. Seed pools are disjoint by construction and enforced at configuration time: training {7, 42, 123, 999} plus derived jitter seeds, validation {5, 19, 31, 53}, evaluation {8, 29, 47, 61, 13, 37, 71, 91}; no evaluation seed enters data generation, training, or any selection step. The final training round was pre-registered: the protocol file (multi-quantile head, five training seeds, per-seed validation selection of every decision hyperparameter, deployment by widened-validation comparison) was committed before any training ran.

<!-- EVIDENCE: scenario names - abr_v2/evidence/phase3_v21/sessions_v22.json; seed discipline - abr_v2/src/abr/config.py (enforced disjointness); pre-registration - abr_v2/PREREGISTRATION_V22.md -->

### 4.3 The roster: three classics and two learned controllers, described before the comparison

The classical baselines are EWMA rate control, BOLA [3], and RobustMPC [1], each given the same trace suite and player constants. The two learned controllers represent the field's two learning paradigms, and we describe how each functions before any result table.

**Learned baseline 1: Pensieve (deep reinforcement learning), how it functions.** Pensieve (Mao et al. [2]) learns a bitrate policy by policy-gradient reinforcement learning. At each segment boundary the agent observes a state assembled from its own session history: the past eight measured segment throughputs, the past eight segment download times, the vector of next-chunk sizes for every ladder rung, the current buffer occupancy, the fraction of the session remaining, and the bitrate of the last chosen segment. Each input group is normalized and encoded exactly as in the reference architecture: the two history vectors and the chunk-size vector pass through separate one-dimensional convolutions (128 filters, kernel 4), the three scalars through a fully connected layer, and the concatenated features through a merge layer into two heads: an actor producing a softmax distribution over the eight rungs, and a critic estimating the state value. Training is advantage actor-critic (the synchronous form of A3C [18]): the agent rolls episodes in the environment, receives the per-chunk linear QoE as the reward at the primary mu = 16, and updates the actor by the policy gradient weighted by the advantage (gamma = 0.99), with an entropy bonus (the canonical weight 0.5, annealed to 0.05) maintaining exploration; the critic minimizes the squared return error. At evaluation the policy is deterministic: the argmax rung of the actor head, with no safety layer of any kind, exactly as published. Fairness protocol: the same augmented training traces as FC-ABR, a matched 5000-update budget at learning rate 3e-4, greedy-policy selection on the validation suite during training, and best-of-three training seeds selected on validation (an earlier run with an entropy weight of 0.02 collapsed to a validation QoE of 0.655 and was discarded as an inadmissible strawman). The resulting agent places second in the roster, above RobustMPC, so the RL comparison is against a genuinely strong opponent.

**Learned baseline 2: Comyco-style imitation learning, how it functions.** The second learned controller implements the imitation-learning paradigm of Comyco (Huang et al. [7]): instead of discovering a policy by trial-and-error reward, it clones the decisions of an instant-solver expert. The expert, which runs offline and is allowed to read the true near-future channel, evaluates every ladder rung at the current player state by rolling the actual simulator forward five segments (the chosen rung first, then a myopic QoE-best continuation over all rungs) and scoring the window's linear QoE at mu = 16; the rung with the best window score is the expert action. Training follows the on-policy imitation pattern with dataset aggregation (DAgger): the learner rolls sessions on training traces under an epsilon-greedy version of its own current policy (epsilon annealed from 0.15 to 0), every visited state is labeled with the expert action, the labeled states accumulate across six rounds (21,240 labeled decisions), and after each round the network trains by cross-entropy to the expert labels. The network is deliberately the SAME input encoding and architecture as the Pensieve baseline above, so the two learned baselines differ by learning paradigm alone, not by feature access. At evaluation it is likewise the deterministic argmax with no safety layer. Fairness protocol: the same training traces, best-of-three seeds on validation, and a convergence check that doubled the aggregation budget to twelve rounds and confirmed the validation plateau, so the reported number is the paradigm's converged level in this substrate, not an under-trained artifact. Structurally this baseline is the exact unconstrained counterpart of FC-ABR's own training signal: FC-ABR also imitates a true-future lookahead teacher, but confines every imitated decision to the certified-safe set; the Comyco-style baseline imitates the same kind of clairvoyant expert with no certificate. The comparison therefore isolates precisely what the certificate contributes to an imitation-learned controller.

The roster is completed by the certificate-only ablation: the same certificate with greedy in-set selection over the classical harmonic-mean bound, isolating what the two learned components add.

<!-- EVIDENCE: baseline descriptions + fairness protocols - abr_v2/ROBUSTNESS.md axis 6, abr_v2/artifacts/pensieve_train2.log, comyco_train.log, comyco_ext.log -->

### 4.4 Metric and statistical protocol

We use the linear QoE of Yin / Pensieve [1], [2]: QoE = mean q(R_n) - mu * (rebuffer s) / N - mean |q(R_{n+1}) - q(R_n)|, with q(R) = R in Mb/s. The **primary weight is mu = R_max = 16** (Yin's principle [1]); the **sensitivity weight is mu = 4.3** (Pensieve [2]). Two independent lines justify treating mu = R_max as primary. Externally, stalls dominate perceived quality: the standardized ITU-T P.1203 QoE model [33] treats stalling as a first-order determinant of integral session quality, and Krishnan and Sitaraman [34] established causally, on a large commercial deployment, that a rebuffer delay equal to 1% of the video duration cuts the fraction of the video viewed by about 5%. Internally, in this project's browser cohort the mu = 4.3 weight ranks a policy that rebuffers for a mean of 29 s per 120 s session first, so on this 16 Mb/s ladder it under-penalizes catastrophic stalls. The scorer is committed and deterministic. Statistical protocol: paired Wilcoxon signed-rank tests on the 80 identical episodes per pairing, full-family Benjamini-Hochberg correction across all reported comparisons, and bootstrap confidence intervals; the metric sweep of Section 5.2 is a sensitivity analysis with unadjusted per-cell p-values.

<!-- OMML:eq_qoe -->

<!-- EVIDENCE: metric + primary-weight justification - scripts/score_linear_qoe.py, ITU-T P.1203, Krishnan-Sitaraman IMC 2012; 29 s/session mu=4.3 ranking observation - _work/scopus/ablation/ablation_findings.md sec.7 -->

### 4.5 Training and validation-selection discipline

The network is a two-layer LSTM (hidden size 256, inter-layer dropout 0.18) over the causal window of Section 3.3, pooled by additive attention, followed by a shared trunk and three heads: actor logits over the 8 ladder rungs, a per-rung stall-risk head, and a predictor head whose quantile outputs are the multi-quantile bound (1.16 million parameters). The training objective is a weighted sum of a safe-set-masked cross-entropy to the teacher's rung (label smoothing 0.04, coefficient 1.0), a per-rung stall binary cross-entropy with the rare positive class up-weighted by 4 (coefficient 0.9), and the predictor loss (mean-squared error on the regression outputs, the joint pinball loss of Section 3.3 on the quantile outputs, binary cross-entropy on the drop and recovery flags; joint coefficient 0.26). Optimization is Adam (learning rate 5e-4, weight decay 1e-4, gradient-norm clip 0.8) with a cosine schedule and a 5% linear warmup, batch size 512, 40 epochs. The training distribution is 640 domain-randomized traces (16 jittered realizations per scenario and training seed, derived jitter seeds checked against the validation and evaluation pools at construction), yielding 111,360 labeled decisions from the true-future lookahead teacher.

Model selection is on the end task, not the imitation proxy: every third epoch the candidate is rolled through the simulator on the validation seeds, and the (epoch, veto threshold) pair with the best validation QoE is kept, followed by a one-time validation sweep of the smoothness up-cap and the deployed delta. FIVE training seeds {42, 123, 7, 271, 828} were trained under identical per-seed selection. The deployment rule, fixed on validation only, compared seven candidates on a widened validation suite (validation seeds, four jittered realizations per scenario, 160 sessions): the five single-seed models and the uniform five-seed ensemble. Validation selected the seed-123 model (widened-val 4.509, above the ensemble's 4.485), and three further candidate mechanisms were tested on validation and REJECTED by it: a higher deployed delta (validation kept 0.2, the guarantee-stronger end of the winning region), the uniform ensemble as deployed system, and a Mondrian volatility-binned conformal calibration (widened-val 4.373 versus 4.509 pooled). We report these rejections because they document the selection discipline: every deployment choice was adjudicated by validation, never by the held-out suite. **Verification of the implementation.** Because every claim in this paper is produced by code, the code carries its own verification stack, and we state it explicitly rather than asserting correctness. (i) A unit suite of 89 tests runs in continuous integration alongside `ruff` and `mypy` in strict mode; it covers the safety certificate and its invariants (13 policy tests), the simulator dynamics (11), the training loop and validation selection (10), the metrics and the committed scorer (7), the configuration and enforced seed-pool disjointness (7), the feature schema (6), the export path (6), the evaluation harness (6), the statistical procedures (6), the network and persistence (5), the trained-Pensieve baseline (4), the clairvoyant oracle (3), the pipeline entry points (3), and the browser feature codegen (2). (ii) Numerical gates guard every boundary where a representation changes: ONNX export is admitted only if the served graph matches the trained network to about 1e-6 (measured 3.7e-6, 1.2e-6, and 5.4e-7 on the three heads of the deployed model); the deployed serve contract is emitted from the checkpoint itself, so the runtime cannot silently receive different safety parameters than the ones validation selected; and the browser feature builder is generated from the same feature schema the trainer uses and is differential-tested against it under a JavaScript runtime (maximum absolute difference below 1e-9 on random and degenerate telemetry windows). (iii) Determinism is a tested property, not an assumption: synthetic traces are generated from a process-stable BLAKE2b hash and pinned by a golden-value regression test, added after a salted-hash defect was caught by a deterministic baseline scoring differently across runs.

<!-- EVIDENCE: architecture + objective + optimizer - abr_v2/src/abr/training/, manifest_train_v22_s123.json; 111,360 decisions / 640 traces - abr_v2/artifacts/v22/build.log; deployment decision + rejections - deployment_decision.json, ensemble_selection.json; gates - abr_v2 CI, export/onnx_export.py -->

---

## 5. Results: Significantly Best Against the Complete Roster

### 5.1 The headline held-out result

**Table 2. Complete-roster held-out result (10 scenarios x 8 eval seeds, n = 80 sessions per controller; the deployed model).**

| controller | QoE at mu = 16 | QoE at mu = 4.3 | bitrate Mb/s | rebuffer s | stall sessions |
|---|---:|---:|---:|---:|---:|
| FC-ABR v2.2 (full) | **4.726** | **5.016** | 5.50 | **117.0** | 37 |
| Pensieve (trained, fair) | 4.041 | 4.475 | 4.97 | 175.1 | 27 |
| RobustMPC | 3.818 | 4.965 | 5.68 | 462.8 | 47 |
| certificate-only (ablation) | 3.284 | 4.917 | 6.27 | 658.9 | 55 |
| EWMA | 1.999 | 4.692 | 6.04 | 1086.1 | 50 |
| Comyco-style IL | -2.075 | 4.482 | 7.95 | 2645.3 | 68 |
| BOLA | -12.617 | -1.825 | 7.62 | 4353.6 | 64 |

**Table 3. Paired comparisons at the primary weight mu = 16 (Wilcoxon, BH-FDR over the family).**

| baseline | mean difference | 95% CI | adjusted p | paired wins | rank-biserial effect size | significant |
|---|---:|---|---:|---:|---:|:---:|
| Pensieve (trained) | +0.685 | [+0.400, +0.988] | < 1e-4 | 55/80 | 0.551 | yes |
| Comyco-style IL | +6.801 | [+5.063, +8.630] | < 1e-4 | 60/80 | 0.913 | yes |
| RobustMPC | +0.908 | [+0.500, +1.340] | 0.0004 | 50/80 | 0.478 | yes |
| EWMA | +2.727 | [+1.747, +3.907] | < 1e-4 | 56/80 | 0.771 | yes |
| BOLA | +17.343 | [+14.54, +20.18] | < 1e-4 | 78/80 | 0.995 | yes |
| certificate-only | +1.442 | [+0.932, +2.027] | < 1e-4 | 50/80 | 0.698 | yes |

At the primary weight the deployed controller is statistically significantly best against the entire seven-controller roster (every adjusted p at most 0.0004), and it is FIRST at the sensitivity weight as well (5.016 at mu = 4.3, above RobustMPC's 4.965). Rebuffering is the lowest in the field at every pairing (75% below RobustMPC; 89% below EWMA; 96% below the imitation baseline; 97% below BOLA). Per scenario against the six baselines the deployed model wins 10/10 versus BOLA, 9/10 versus the trained Pensieve, 8/10 versus the Comyco-style imitator, 8/10 versus the certificate-only ablation, 7/10 versus EWMA (plus two exact-ceiling ties), and 6/10 versus RobustMPC (plus the unwinnable fiber tie, where the clairvoyant oracle itself only ties; the three remaining cells sit within -0.09 to -0.29 of RobustMPC on stable links and are bounded as oracle-thin in Section 6.2).

**The two learned baselines bracket the design space, and the imitation baseline isolates the certificate.** The RL agent, having experienced stalls during training, learns caution and lands second (4.041); the unconstrained imitator of a clairvoyant expert learns the expert's aggression without the expert's foresight, delivers the HIGHEST raw bitrate in the whole roster (7.95 Mb/s), and pays 2645 s of rebuffering for it, collapsing to -2.075 at the stall-heavy primary weight. Because FC-ABR is trained by the SAME paradigm (imitation of a true-future lookahead expert) with one difference (every imitated decision is confined to the certified-safe set), the +6.801 paired gap between them is a direct, controlled measurement of what the certificate contributes to an imitation-learned controller. The wins versus RobustMPC are every fade and volatility regime (up to +2.9 on the cable-fade scenario, where the learned bound in fact exceeds the teacher's own trajectory), and the fiber tie is exact to three decimals (controller, RobustMPC, and the clairvoyant oracle all score 16.000, the ceiling).

<!-- EVIDENCE: Tables 2-3 + per-scenario matrix + bracket analysis - abr_v2/evidence/phase3_v21/report_final_v22.{txt,json}, sessions_v22.json -->

![Figure 4. The complete-roster held-out result (n = 80 paired sessions per controller): QoE at mu = 16 (left) and total rebuffering on a logarithmic axis (right). Bars are distinguished by hatch pattern. Plotted deterministically from the frozen evidence files report_final_v22.json and sessions_v22.json.](../figures/fig_roster.png)

**Table 4. Per-scenario mean QoE at mu = 16 (8 held-out seeds per cell). The final column is the clairvoyant planner's own margin over RobustMPC, which bounds what any causal policy could have gained in that scenario.**

| scenario | FC-ABR | Pensieve | RobustMPC | oracle | ours minus RobustMPC | oracle headroom |
|---|---:|---:|---:|---:|---:|---:|
| cable | 14.24 | 14.01 | 11.55 | 14.37 | +2.69 | +2.82 |
| cellular_tunnel | 0.41 | 0.26 | -2.25 | 0.85 | +2.66 | +3.10 |
| wifi_roaming | 1.76 | 0.93 | -0.71 | 1.99 | +2.47 | +2.69 |
| lte_congested | 1.45 | 1.34 | 0.69 | 1.88 | +0.76 | +1.18 |
| fourg_commute | 1.70 | 1.65 | 1.18 | 2.44 | +0.51 | +1.25 |
| starlink | 1.27 | 0.78 | 0.81 | 2.25 | +0.46 | +1.44 |
| fiber | 16.00 | 14.78 | 16.00 | 16.00 | +0.00 | +0.00 |
| lte_good | 5.23 | 2.99 | 5.32 | 6.09 | -0.09 | +0.77 |
| throttled | 1.23 | 0.89 | 1.33 | 1.43 | -0.10 | +0.10 |
| wifi_home | 3.98 | 2.78 | 4.26 | 4.50 | -0.29 | +0.24 |

Read the last two columns together. Where the channel fades or oscillates (cable, cellular tunnel, wifi roaming) the controller collects most of a large physically available margin. Where it loses (lte_good -0.09, throttled -0.11, wifi_home -0.29) the clairvoyant planner's own margin is +0.77, +0.10 and +0.24, so those cells contain almost nothing to win: they are bounded by the scenario, not by the controller. On fiber the controller, RobustMPC and the oracle all score the exact 16.000 ceiling.

![Figure 5. Per-scenario margin at mu = 16 over the two strongest baselines (hatched bars), against the clairvoyant planner's own margin over RobustMPC (open diamonds), sorted by our margin. The three cells where the controller trails RobustMPC are exactly the cells where the oracle diamond also sits near zero, which is the visual form of the oracle-thin argument. Plotted deterministically from the frozen session records.](../figures/fig_per_scenario.png)


### 5.2 Metric robustness: the win survives the whole weight range

Sweeping the rebuffering weight over mu in {4.3, 8, 11, 16, 20, 30} on the same frozen sessions, the deployed controller's paired mean advantage is POSITIVE against every baseline at every weight tested (36 of 36 cells), significant in 30 of 36; against the trained Pensieve it is significant at every single weight, and the RobustMPC cell at mu = 4.3 (an oracle-confirmed information ceiling in earlier generations: the clairvoyant oracle itself only ties RobustMPC there, p = 0.97) is a small positive statistical tie (+0.051, p = 0.34). Sweeping the certificate's confidence level on the prior generation, QoE at mu = 16 rises monotonically over delta in {0.1, 0.2, 0.3} (4.153, 4.466, 4.574) with wins significant from delta = 0.2 upward; the deployed delta was re-selected on validation and validation again kept 0.2, the guarantee-stronger end of the winning region, the opposite of a cherry-picked setting.

**Table 5. Metric robustness: paired mean difference (FC-ABR minus baseline) across the rebuffering-weight grid, re-scored from identical sessions. Per-cell p-values are unadjusted (the sweep is a sensitivity analysis; the corrected headline tests are Table 3).**

| mu | vs Pensieve (trained) | vs Comyco-style IL | vs RobustMPC |
|---:|---:|---:|---:|
| 4.3 | +0.541 (p = 0.000) | +0.534 (p = 0.189) | +0.051 (p = 0.340) |
| 8.0 | +0.587 (p = 0.000) | +2.516 (p = 0.000) | +0.322 (p = 0.243) |
| 11.0 | +0.624 (p = 0.000) | +4.123 (p = 0.000) | +0.541 (p = 0.021) |
| 16.0 | +0.685 (p = 0.000) | +6.801 (p = 0.000) | +0.908 (p = 0.000) |
| 20.0 | +0.734 (p = 0.000) | +8.944 (p = 0.000) | +1.201 (p = 0.000) |
| 30.0 | +0.858 (p = 0.002) | +14.301 (p = 0.000) | +1.933 (p = 0.000) |

The advantage is positive against every baseline in every cell of the grid (the EWMA, BOLA, and certificate-only columns, omitted for width, are positive throughout and significant from mu = 8 upward). Against the imitation baseline the gap widens rapidly with mu as the unconstrained imitator's stall debt is priced in.

<!-- EVIDENCE: mu-sweep - abr_v2/evidence/phase3_v21/robustness_mu.{txt,json}; delta sensitivity - robustness_delta.json; oracle mu=4.3 tie p=0.97 - abr_v2 eval/oracle.py -->

![Figure 6. Metric robustness: the paired mean QoE difference of FC-ABR over each of the four closest baselines as the rebuffering weight mu varies, re-scored from identical sessions (Table 5). The BOLA and Comyco-style series, which reach +14 to +17 at mu = 30, are omitted from the plot for scale and carried in Table 5. Each plotted series has a distinct dashed, dotted, or dash-dot line style and marker so the legend is readable without color. Plotted deterministically from the frozen evidence file robustness_mu.json.](../figures/fig_mu_sweep.png)

### 5.3 Seed robustness

All five training seeds were held-out-evaluated under identical episodes (a disclosed annex; the deployed model is the widened-validation winner). The direction replicates at every seed on every aggregate comparison (QoE at mu = 16 of 4.726, 4.492, 4.455, 4.430, 4.423, each above every baseline's mean), the five-seed MEAN trajectory is itself significant against all six baselines (RobustMPC p = 0.030, Pensieve p = 0.005, all others p < 1e-3), and the ablation inversion of Section 5.4 holds at every seed. The uniform five-seed ensemble was also evaluated once as an annex (4.553, significant against all six); validation preferred the single seed-123 model and that preference is what deployed. The paper's central claims are therefore not artifacts of a training seed.

<!-- EVIDENCE: five-seed replication - abr_v2/artifacts/v22_s*/report.json, five_seed_matrix_summary.json; ensemble annex - ensemble_heldout.json -->

### 5.4 The ablation inversion: the learned layer earns its place

In the project's first-generation heuristic controller, a pre-rebuild ablation showed that hand-specified safety gates carried 98.5% of that controller's rebuffering result, the finding that motivated both the certificate and the from-scratch rebuild evaluated here. In the rebuilt system the relationship is inverted: the trained selector plus the multi-quantile bound significantly outperforms the same certificate with greedy selection and the classical bound (+1.442 at mu = 16, adjusted p < 1e-4, cutting its rebuffering from 659 s to 117 s). The learned layer, given a sound certificate to live inside and a properly scaled training signal, earns its place, and it does so while the safety guarantee remains structural: nothing the selector outputs can leave the certified set.

<!-- EVIDENCE: 98.5% gate ablation (first generation) - _work/scopus/ablation/ablation_findings.md; inversion +1.442 - report_final_v22.json -->

---
## 6. The Achievability Ceiling

The roster tables answer the question "who wins". This section answers the stronger question the paper is framed around: how much of what was physically winnable did the deployed controller actually collect.

### 6.1 Oracle regret and captured gap

We compute, on the same frozen 80 held-out episodes, a clairvoyant reference: the true-future receding-horizon planner that serves as the training teacher, evaluated as a policy with full access to the future channel (the same dynamics and the same scorer as every roster controller, with the information constraint removed). Its aggregate QoE at mu = 16 is 5.179. For any controller pi define the oracle regret Reg(pi) = QoE_oracle - QoE_pi, and for each baseline b define the captured share C(b) = (QoE_ours - QoE_b) / (QoE_oracle - QoE_b), the fraction of the baseline's physically winnable gap that the deployed controller collects. Both quantities are re-scorings of the frozen session records; no new evaluation was run to produce them.

<!-- OMML:eq_regret -->

**Table 6. Oracle regret and captured gap at mu = 16 (identical frozen episodes, n = 80 per controller; clairvoyant reference 5.179).**

| controller | QoE at mu = 16 | oracle regret | share of its gap we capture |
|---|---:|---:|---:|
| clairvoyant true-future planner (reference) | 5.179 | 0 | n/a |
| FC-ABR v2.2 (deployed) | 4.726 | **0.453** | n/a |
| Pensieve (trained, fair) | 4.041 | 1.138 | 60.2% |
| RobustMPC | 3.818 | 1.361 | 66.7% |
| certificate-only (ablation) | 3.284 | 1.895 | 76.1% |
| EWMA | 1.999 | 3.180 | 85.8% |
| Comyco-style IL | -2.075 | 7.254 | 93.8% |
| BOLA | -12.617 | 17.796 | 97.5% |

The deployed controller's regret, 0.453, is 2.5 times smaller than the best learned baseline's (Pensieve, 1.138) and 3.0 times smaller than the best classical's (RobustMPC, 1.361). The captured-share column is the achievability-first restatement of Table 3: of the gap between RobustMPC and the ceiling the controller collects two thirds, of the Pensieve gap three fifths, and of every weaker baseline's gap 76 to 98 percent.

![Figure 7. Oracle regret per controller (hatched bars) with the share of each baseline's physically winnable gap the deployed controller collects (boxed). Regret is the distance to a clairvoyant true-future planner on identical episodes, so a shorter bar means less of the achievable value was left on the table. Plotted deterministically from the frozen evidence file oracle_regret_v22.json.](../figures/fig_oracle_regret.png)

### 6.2 The residual losses are oracle-thin

The same instrument bounds the residual losses. The three stable-link cells where the controller sits 0.09 to 0.29 below RobustMPC are cells where the clairvoyant reference itself gains at most +0.10 to +0.77 over RobustMPC, and on fiber the reference only ties (16.000, the metric ceiling): those cells are oracle-thin, and chasing them would mean fitting the suite, not improving the controller.

Two scope statements keep this instrument honest. First, the reference is the receding-horizon clairvoyant planner, not an exact supremum; it is the natural upper reference here because it shares every modeling assumption with the roster it bounds (Section 7 supplies the exact-DP instrument on the browser-substrate traces). Second, part of the reference's advantage is clairvoyant handling of unpredictable volatility that no causal policy can reach, so 5.179 overstates the causally reachable ceiling; both the regrets and the captured shares are therefore conservative statements in our disfavor.

<!-- EVIDENCE: oracle 5.179 + regret/captured shares + oracle-thin cells - abr_v2/evidence/phase3_v21/oracle_regret_v22.json, oracle_sessions_v22.json -->

### 6.3 The calibration audit: the deployed engine calibrates, the auxiliary head does not

The certificate's guarantee runs entirely through one probabilistic object, the conformalized lower bound of Algorithm 1 lines 2 to 8. On the frozen held-out sessions its measured coverage is 0.836 against the 1 - delta = 0.80 target: the bound holds its promised level, erring 3.6 points on the conservative side, which is the direction the guarantee prefers. This is also the empirical control of the exchangeability assumption of Section 3.5: the closed-loop, non-i.i.d. decision sequence does not, in these measurements, break the split-conformal coverage the assumption buys.

The network also trains an auxiliary per-rung stall-risk head, and we audit it with a reliability diagram and proper scores rather than assuming it works (Figure 8, left; n = 4,640 held-out decisions): it fails. Its Brier score is 0.131 against a 0.044 climatology (always predicting the base rate would score three times better; skill -1.97), its expected calibration error is 0.156, and it over-predicts in every bin above 0.1 (decisions assigned a mean risk of 0.93 stall 9.1 percent of the time). The deployed system is insulated from this failure not by luck but by the selection discipline of Section 4.5: the only rule that would have consumed the head (the veto) switched itself off on validation at every epoch, so the shipped controller relies exclusively on the bound that calibrates. We report the failed reliability curve as a finding, not a footnote: a learned risk head is exactly the kind of component a mean-QoE leaderboard never audits, and here the audit shows the guarantee could not have rested on it.

![Figure 8. The calibration audit on frozen held-out sessions. Left: reliability diagram of the auxiliary stall-risk head (dashed line with markers) against perfect calibration (dotted diagonal); the head over-predicts in every bin above 0.1, carries negative skill, and no deployed rule consumes it. Right: the deployed conformal lower bound holds its coverage target (measured 0.836 against the 0.80 target; hatched bar). Plotted deterministically from the frozen evidence file calibration_v22.json.](../figures/fig_calibration.png)

<!-- EVIDENCE: calibration audit - abr_v2/evidence/phase3_v21/calibration_v22.json; veto self-off - manifest_train_v22_s123.json -->

---

## 7. Sim-to-Real Realizability: What Real Transport Takes Back

The results above live in a validated simulator. This section measures, rather than assumes, what real transport does to simulator optimality, with two instruments: a certify-then-replay realizability map over the full held-out grid, and the first-generation browser deployment of the certificate itself.

### 7.1 The completed realizability map: certified optima replayed in the real player

For every (scenario, seed) pair of the browser-substrate held-out grid we compute the exact optimum of the linear QoE (mu = 16) over all rung sequences by dynamic programming on (tick, buffer, last rung), with two-sided numerical brackets: rounding the buffer grid in both directions yields an executable lower bound V_sim (re-simulated through the exact continuous dynamics) and a certified upper bound, so V_sim <= OPT <= DP_upper, with brackets certified to sub-0.01 QoE on the thinnest-margin pairs. Each certified-optimal schedule is then exported and replayed tick-by-tick in the unmodified Chromium and HLS.js player by a clairvoyant diagnostic policy (never part of any comparison roster), and the realizability gap is Delta = V_sim minus V_browser, scored by the committed scorer on identical 120-tick sessions.

The map is now measured for the FULL grid: 38 of the 40 pairs replayed to completion. It has a clean difficulty gradient (Table 7). The easy tier is transport-realizable: office_wifi (Delta between -0.17 and -0.15, the replay marginally exceeding the floor-grid executable bound) and stable_wifi (Delta exactly 0.00 at the 16.000 ceiling). The medium tier is partly realizable: home_evening's mean Delta is 1.73 with a per-seed spread of 0.37 to 3.89, which brackets an earlier two-scenario pilot's 0.97 reading within run-to-run transport variance. The hard tier collapses: mean Delta rises monotonically from train_tunnel 2.88 to dsl_crosstalk 7.67, with mean replay rebuffering rising 0 to 60 s along the same ordering; 24 of the 38 measured pairs exceed Delta = 2. The two remaining pairs (lte_5g_handover, seeds 8 and 61) fail before measurement begins: under the schedule's early 10 Mb/s rungs the player cannot pass the harness's 45 s startup-fill gate on those seeds' opening handover troughs, the strongest form of transport-unrealizability, and they are reported as such rather than dropped.

**Table 7. The completed realizability map (per-scenario means over held-out seeds {8, 29, 47, 61}; Delta = V_sim - V_browser at mu = 16).**

| scenario | pairs | mean V_sim | mean Delta | mean replay rebuffering s |
|---|---:|---:|---:|---:|
| office_wifi (stable) | 4 | 15.84 | -0.16 | 0.0 |
| stable_wifi (stable) | 4 | 16.00 | 0.00 | 0.0 |
| home_evening (congestion) | 4 | 9.65 | 1.73 | 14.5 |
| train_tunnel (fades) | 4 | 4.70 | 2.88 | 24.8 |
| stadium (congestion collapse) | 4 | 7.81 | 3.56 | 27.6 |
| lte_5g_handover | 2 of 4 | 4.10 | 4.78 | 38.7 |
| fake_recovery (mobile) | 4 | 4.68 | 5.50 | 45.0 |
| starlink (obstruction) | 4 | 3.91 | 6.40 | 49.8 |
| wifi_roam (congested AP) | 4 | 4.09 | 6.69 | 53.3 |
| dsl_crosstalk | 4 | 4.01 | 7.67 | 59.6 |

The instrument's conclusion is suite-wide: certified sim optima are browser-reachable exactly on the stable links and progressively unrealizable as disruption deepens. No simulator-trained aggressive policy can be expected to carry its sim wins to the browser's hard tier, which is a concrete, quantified instance of the simulator-bias thesis of CausalSim [10] and Puffer [6], and it independently motivates the conservative certificate whose measured cost the next subsection reports.

<!-- EVIDENCE: DP brackets + certify-then-replay protocol - _work/feasibility/realizability_map/{dp_full_grid.json,p3_methodology.md}; completed map 38/40 + startup-gate failures - delta_map_full40.json, build_delta_map.py, browser_replay_results/ (40-pair campaign, dp_replay diagnostic policy) -->

![Figure 9. The completed realizability map: per-scenario QoE lost when each certified-optimal schedule is replayed in the unmodified player (hatched bars, left axis), against the rebuffering that replay incurs (dotted line with markers, right axis). Scenarios are ordered by the gap. The stable links sit at or below zero; beyond the dashed collapse threshold the simulator optimum is not something real transport delivers. Plotted deterministically from the frozen evidence file delta_map_full40.json.](../figures/fig_realizability.png)

### 7.2 The browser precedent: the certificate deployed under real transport

The first-generation FC-ABR configuration (the same certificate and conformal-LCB mechanism, with greedy in-set selection and a frozen precursor-aware bound) was ported byte-faithfully into the browser testbed: the JavaScript core was cross-checked against the frozen simulator over 600 randomized states with 0 of 4800 certified-set element mismatches, so the deployed bytes implement the proven certificate. Evaluated on reserved held-out seeds {13, 37, 71, 91} against five baselines including a browser-trained Pensieve, the certified controller was the single most stall-free of the six (mean 0.64 s of rebuffering per session, material stalls in 1 of 10 scenarios, versus Pensieve's 11.52 s and 9 of 10, an 18-fold reduction), the strict certificate-violation rate was 0.000 on every cliff (every residual stall occurred after the certified set had already emptied, the certificate correctly withdrawing its promise, never on a certified rung), and yet its mean QoE at mu = 16 (3.88) sat below the aggressive stall-trading Pensieve (5.12): real transport-timing variance forces the browser certificate to be far more conservative than the simulator one (delivered bitrate falls from 94% to 53% of Pensieve's), so the same guarantee that nets a QoE win in the modeled channel becomes a quality-safety trade there. We report that cost as a measured property of the guarantee, not a defect to hide: it is exactly the price Section 7.1 predicts from the realizability gradient, and pricing it precisely, rather than reporting only the environment in which the guarantee wins, is part of this paper's contribution. Porting the rebuilt v2.2 learned certificate into the browser under the same discipline is the declared next step. Figure 10 shows the testbed's experiment and telemetry stage.

![Figure 10. The browser campaign's research stage as the operator sees it: the testbed's experiment-configuration panel (controller selection, ML-controlled quality) and the real-time telemetry consumed by the controllers (bitrate, buffer, throughput, RTT, stalls, switches, inference latency, server load), shown here with the first-generation heuristic controller selected. Screen capture of the running system, unmodified.](../figures/fig_dashboard_telemetry.png)

<!-- EVIDENCE: byte-fidelity xcheck 0/4800 - _work/fcabr/browser/PROVENANCE.md sec.4; browser held-out result (0.64s vs 11.52s, 1/10 vs 9/10, QoE 3.88 vs 5.12, bitrate 94%->53%, violation rate 0.000) - _work/fcabr/browser/calib2/score_heldout.json, _work/scopus/manuscript/scopus_fcabr_v2.md sec.6 (full first-generation analysis) -->

---

## 8. Threats to Validity and Honest Limitations

**Substrate scope.** The complete-roster significance claim (Section 5), the achievability reading (Section 6), and the calibration audit are scoped to the deterministic simulator substrate, whose per-chunk dynamics are byte-identical to the frozen browser environment's but whose transport timing is not the real network's; Section 7 measures rather than assumes what that difference does, and the browser deployment evidence in this paper is the first-generation configuration, not the rebuilt v2.2 system, whose browser port is future work.

**Synthetic precursors.** The suite's deep fades carry a cross-layer precursor by construction, so the measured anticipation magnitudes are an upper bound relative to networks with abrupt, precursor-free fades; the head-to-head remains fair because all controllers see identical traces.

**Oracle reference.** The clairvoyant reference of Section 6 includes volatility handling no causal policy can reach, so the captured-share figures understate, never overstate, the share of the causally reachable gap the controller collects; it is a receding-horizon planner, not an exact supremum, and the exact-DP instrument with certified brackets appears in Section 7.1 on the browser-substrate traces.

**Selection discipline and disclosed looks.** Development iterated on training and validation seeds only. In the pre-registered final round, the five training seeds were each held-out-evaluated once after all per-seed selection was frozen, and the uniform ensemble once (an annex; validation had already preferred the single seed-123 model). Three candidate mechanisms (a higher deployed delta, the ensemble as deployed system, a Mondrian volatility-binned calibration) were REJECTED by validation and never entered the deployment. In the immediately preceding generation, the then-final model was held-out-evaluated twice, before and after a one-line correction of the conformal margin to its standard two-sided form (validated on validation seeds between the two runs); both evaluations are disclosed. No held-out number was used for any selection.

**Baseline fairness limits.** The trained Pensieve is a faithful re-implementation trained fairly to convergence under the canonical recipe (an entropy-collapsed run was discarded as inadmissible), but it remains our training of the policy class, not Mao et al.'s released system, and its training corpus is this project's synthetic traces, so no claim of generalization to real networks follows from its gate. The roster does not include MERINA or Genet; the Comyco-style baseline is our instantiation of the imitation paradigm, convergence-checked at doubled budget.

**Realizability instrument limits.** Two of the 40 replay pairs never passed the harness's 45 s startup-fill gate and are reported as startup-unrealizable rather than measured; the same-shape opening on a third seed passed, so the failure is the interaction of the schedule's early 10 Mb/s demand with those two seeds' specific opening troughs, and we phrase it by the observable. The medium-tier Delta values carry run-to-run transport variance of order 1 QoE unit, as the home_evening seed spread shows.

**Guarantee status.** The stall-freedom guarantee is conditional on LCB coverage (measured 0.836 at the 0.80 target on held-out sessions) and on the RTT premise, whose bound is published as measured, not guaranteed (Section 3.5); under real transport the browser certificate is an empirically high-probability guarantee, with a measured strict-violation rate of 0.000 in the first-generation deployment.

---

## 9. Conclusion

We asked whether a learned ABR controller can carry a formal, online stall-freedom guarantee, and what the guarantee costs, and we answered both halves with measurements. The mechanism, a buffer-reachability certificate over a trained multi-quantile throughput bound conformalized online, with an imitation-trained selector confined to the certified set and a horizon-wide stall-probability budget exposed as an operator SLO dial, is significantly best against a complete six-baseline roster on a pre-registered held-out protocol, first at both reported metric weights, with the lowest rebuffering in the field, and the direction replicates at all five training seeds. Read against achievability rather than the roster, the controller captures 60 to 98 percent of every baseline's physically winnable gap, with 2.5 to 3.0 times less clairvoyant-oracle regret than the strongest learned and classical baselines, and its residual per-scenario losses are bounded as oracle-thin. The probabilistic engine the guarantee rests on passes a direct held-out calibration audit, while an auxiliary risk head fails its audit and is excluded from deployment by the validation discipline itself, a negative finding we report in full. Finally, the realizability instrument prices the sim-to-real gap instead of assuming it away: certified simulator optima replayed in a real player are reachable exactly on stable links and collapse progressively as disruption deepens, and the certificate's own first-generation browser deployment is the most stall-free controller measured there while paying a quantified bitrate cost for the guarantee. A stall-freedom certificate for learned ABR is achievable, wins the complete roster where its premises hold, collects most of what is physically collectible, and has a measurable price under real transport; stating that price precisely is part of the result.

---

## Data Availability

The evaluation artifacts (the self-contained typed evaluation package with 89 unit tests, continuous integration, and a one-command pipeline reproducing the complete-roster evaluation from scratch; per-run configuration manifests; the frozen evidence set including raw per-session data, the robustness sweeps, the oracle and calibration analyses, and the completed realizability map with raw replay results; the fairly trained Pensieve and Comyco-style baselines with training logs; the frozen no-host-mount browser image and the first-generation browser evidence; and per-file sha256 manifests) are pinned on disk with hashes and are prepared for deposit. No public repository or DOI exists yet; the complete artifact bundle will be deposited in a public archive on acceptance, and is available from the author on request in the interim. [[PENDING: public artifact URL / DOI to be assigned on deposit]]

---

## References

[1] X. Yin, A. Jindal, V. Sekar, and B. Sinopoli, "A Control-Theoretic Approach for Dynamic Adaptive Video Streaming over HTTP," in Proc. ACM SIGCOMM, 2015.

[2] H. Mao, R. Netravali, and M. Alizadeh, "Neural Adaptive Video Streaming with Pensieve," in Proc. ACM SIGCOMM, 2017.

[3] K. Spiteri, R. Urgaonkar, and R. K. Sitaraman, "BOLA: Near-Optimal Bitrate Adaptation for Online Videos," in Proc. IEEE INFOCOM, 2016.

[4] T.-Y. Huang, R. Johari, N. McKeown, M. Trunnell, and M. Watson, "A Buffer-Based Approach to Rate Adaptation: Evidence from a Large Video Streaming Service," in Proc. ACM SIGCOMM, 2014.

[5] Z. Akhtar, Y. S. Nam, R. Govindan, S. Rao, J. Chen, E. Katz-Bassett, B. Ribeiro, J. Zhan, and H. Zhang, "Oboe: Auto-tuning Video ABR Algorithms to Network Conditions," in Proc. ACM SIGCOMM, 2018.

[6] F. Y. Yan, H. Ayers, C. Zhu, S. Fouladi, J. Hong, K. Zhang, P. Levis, and K. Winstein, "Learning in situ: a randomized experiment in video streaming (Fugu/Puffer)," in Proc. USENIX NSDI, 2020.

[7] T. Huang, C. Zhou, R.-X. Zhang, C. Wu, X. Yao, and L. Sun, "Comyco: Quality-Aware Adaptive Video Streaming via Imitation Learning," in Proc. ACM Multimedia, 2019.

[8] X. Xie, X. Zhang, S. Kumar, and L. E. Li, "piStream: Physical Layer Informed Adaptive Video Streaming over LTE," in Proc. ACM MobiCom, 2015.

[9] F. Lu, H. Du, A. Jain, G. M. Voelker, A. C. Snoeren, and A. Terzis, "CQIC: Revisiting Cross-Layer Congestion Control for Cellular Networks," in Proc. ACM HotMobile, 2015.

[10] A. Alomar, P. Hamadanian, A. Nasr-Esfahany, A. Agarwal, M. Alizadeh, and D. Shah, "CausalSim: A Causal Framework for Unbiased Trace-Driven Simulation," in Proc. USENIX NSDI, 2023.

[11] N. Kan, Y. Jiang, C. Li, W. Dai, J. Zou, and H. Xiong, "Improving Generalization for Neural Adaptive Video Streaming via Meta Reinforcement Learning (MERINA)," in Proc. ACM Multimedia, 2022.

[12] Z. Xia, Y. Zhou, F. Y. Yan, and J. Jiang, "Genet: Automatic Curriculum Generation for Learning Adaptation in Networking," in Proc. ACM SIGCOMM, 2022.

[13] Y. Sun, X. Yin, J. Jiang, V. Sekar, F. Lin, N. Wang, T. Liu, and B. Sinopoli, "CS2P: Improving Video Bitrate Selection and Adaptation with Data-Driven Throughput Prediction," in Proc. ACM SIGCOMM, 2016.

[14] Y. Romano, E. Patterson, and E. J. Candès, "Conformalized Quantile Regression," in Advances in Neural Information Processing Systems (NeurIPS), 2019.

[15] V. Vovk, A. Gammerman, and G. Shafer, Algorithmic Learning in a Random World. Springer, 2005.

[16] M. Alshiekh, R. Bloem, R. Ehlers, B. Könighofer, S. Niekum, and U. Topcu, "Safe Reinforcement Learning via Shielding," in Proc. AAAI Conference on Artificial Intelligence, 2018.

[17] J. García and F. Fernández, "A Comprehensive Survey on Safe Reinforcement Learning," Journal of Machine Learning Research, vol. 16, 2015.

[18] V. Mnih, A. P. Badia, M. Mirza, A. Graves, T. Lillicrap, T. Harley, D. Silver, and K. Kavukcuoglu, "Asynchronous Methods for Deep Reinforcement Learning (A3C)," in Proc. International Conference on Machine Learning (ICML), 2016.

[19] A. Bentaleb, B. Taani, A. C. Begen, C. Timmerer, and R. Zimmermann, "A Survey on Bitrate Adaptation Schemes for Streaming Media over HTTP," IEEE Communications Surveys and Tutorials, vol. 21, no. 1, 2019.

[20] J. Jiang, V. Sekar, and H. Zhang, "Improving Fairness, Efficiency, and Stability in HTTP-based Adaptive Video Streaming with FESTIVE," in Proc. ACM CoNEXT, 2012.

[21] J. Herbots, A. Verstraete, M. Wijnants, P. Quax, and W. Lamotte, "Cross That Boundary: Investigating the Feasibility of Cross-Layer Information Sharing for Enhancing ABR Decision Logic over QUIC," in Proc. 33rd ACM Workshop on Network and Operating System Support for Digital Audio and Video (NOSSDAV), 2023, pp. 50-57. DOI: 10.1145/3592473.3592563.

[22] H. Xie, J. Zhu, Z. Shao, C. Fan, Z. Zhang, G. Yang, and P. Luo, "SafeSABR: Risk-Calibrated Adaptive Bitrate Streaming over Starlink Networks," arXiv:2605.23560, 2026.

[23] N. Kan et al., "Uncertainty-Aware Robust Adaptive Video Streaming with Bayesian Neural Network and Model Predictive Control," in Proc. ACM NOSSDAV, 2021.

[24] N. H. Rotman, M. Schapira, and A. Tamar, "Online Safety Assurance for Learning-Augmented Systems," in Proc. ACM Workshop on Hot Topics in Networks (HotNets), 2020.

[25] L. Lindemann, M. Cleaveland, G. Shim, and G. J. Pappas, "Safe Planning in Dynamic Environments Using Conformal Prediction," IEEE Robotics and Automation Letters, 2023.

[26] A. D. Ames, X. Xu, J. W. Grizzle, and P. Tabuada, "Control Barrier Function Based Quadratic Programs for Safety Critical Systems," IEEE Transactions on Automatic Control, vol. 62, no. 8, pp. 3861-3876, 2017.

[27] L. Sha, "Using Simplicity to Control Complexity," IEEE Software, vol. 18, no. 4, pp. 20-28, 2001.

[28] I. Gibbs and E. J. Candès, "Adaptive Conformal Inference Under Distribution Shift," in Advances in Neural Information Processing Systems (NeurIPS), 2021.

[29] B. Hoffman, A. Dietmüller, A. Mishra, and L. Vanbever, "Into the Wild: Real-World Testing for ML-Based ABR," in Proc. 4th Workshop on Practical Adoption Challenges of ML for Systems (PACMI '25, co-located with ACM SOSP), 2025. DOI: 10.1145/3766882.3767186.

[30] A. Nik Khah and R. Prakash, "Risk as a Resource: Personalized 360° Streaming via Adaptive Conformal Prediction," in Proc. ACM Workshop on Network and Operating System Support for Digital Audio and Video (NOSSDAV), 2026, pp. 134-140. DOI: 10.1145/3798065.3798085.

[31] K. M. Cohen, S. Park, O. Simeone, and S. Shamai (Shitz), "Calibrating AI Models for Wireless Communications via Conformal Prediction," arXiv:2212.07775, 2023.

[32] D. Wu et al., "NetLLM: Adapting Large Language Models for Networking," in Proc. ACM SIGCOMM, 2024.

[33] ITU-T Recommendation P.1203, "Parametric Bitstream-Based Quality Assessment of Progressive Download and Adaptive Audiovisual Streaming Services over Reliable Transport," International Telecommunication Union, 2017.

[34] S. S. Krishnan and R. K. Sitaraman, "Video Stream Quality Impacts Viewer Behavior: Inferring Causality Using Quasi-Experimental Designs," in Proc. ACM Internet Measurement Conference (IMC), 2012.

---

## Додаток: як враховано зауваження наукового керівника

*(Цей розділ призначений лише для перевірки; його вилучено з версії, що подається до журналу.)*

**1. Порівняння з двома інтелектуальними контролерами, з детальним описом їх функціонування ПЕРЕД
порівнянням.** Розділ 4.3 містить два навчені контролери, кожен з повним описом механізму до першої
таблиці результатів: **Pensieve** (глибоке навчання з підкріпленням: стан, згорткові кодувальники,
актор-критик, винагорода, протокол чесності) та **імітаційний контролер у парадигмі Comyco**
(миттєвий розв'язувач-експерт, агрегація набору даних DAgger, та сама архітектура входів, що й у
Pensieve). Обидва входять до підсумкового складу порівняння (Таблиці 2, 3, 4, 5).

**2. Деталізація параметрів для відтворення дослідження.** Таблиця 1 (розділ 4.1) фіксує точні версії:
операційна система macOS 15.7.7 (24G720), браузер Chromium 148.0.7778.215, плеєр HLS.js 1.6.15,
Puppeteer 24.40.0, Node.js 20.19.2, Docker Engine 29.2.1, Debian 12, CPython 3.11.15, PyTorch 2.2.2,
ONNX 1.16.2, ONNX Runtime 1.18.1, NumPy 1.26.4, SciPy 1.17.1, pytest 9.1.1, ruff 0.16.0, mypy 2.3.0,
а також апаратну конфігурацію. Додатково: детермінований генератор трас (BLAKE2b), маніфест кожного
запуску, дисципліна сідів (розділ 4.2) та 87 модульних тестів.

**3. Скріншот реального HLS.js-плеєра та скріншоти етапів дослідження.** Рисунок 3 - це реальний
знімок екрана працюючого плеєра HLS.js у Chromium під час сесії. Рисунок 10 - знімок екрана панелі
конфігурації експерименту та телеметрії в реальному часі, тобто етап дослідження так, як його бачить
оператор. Обидва - справжні захоплення екрана, без модифікацій.

**4. Читабельність написів при масштабі 100%, УСІ РИСУНКИ БЕЗ ШІ, пунктирні лінії в легенді.**
Жоден рисунок не згенеровано штучним інтелектом. Рисунки 1, 2, 4, 5, 6, 7, 8, 9 побудовано програмно
(matplotlib) із зафіксованих файлів доказів комітованим скриптом-генератором; Рисунки 3 і 10 - реальні
знімки екрана. Усі растрові рисунки перебудовано з роздільною здатністю 600 dpi (765-1267 ефективних
ppi при ширині вставки), тому написи лишаються чіткими навіть при значному збільшенні; додатково
підготовано векторні майстер-файли EPS. На Рисунку 6 кожна серія має **власний пунктирний, крапковий
або штрих-пунктирний стиль лінії та власний маркер**, тому легенда читається без кольору; стовпчики на Рисунках 4, 5, 7, 8 і 9 розрізняються штрихуванням.

**5. Мова та пріоритет.** Ця стаття - англійською для Scopus (International Journal of Computing,
computingonline.net), відповідно до Вашої поради зосередитись спочатку саме на ній. Україномовна
стаття для фахового видання підготовлена окремо (стаття B, розгортання у хмарно-крайових середовищах).

---
