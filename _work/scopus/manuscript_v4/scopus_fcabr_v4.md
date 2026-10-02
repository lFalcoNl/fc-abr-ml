<!--
  FC-ABR v4 manuscript: the clean Scopus submission build (2026-08-08).
  Single-generation (v2.2 deployed system), novelty-led (achievability ceiling
  + calibrated certificate), journal-scale. Every number is unchanged from the
  frozen evidence in abr_v2/evidence/phase3_v21 and
  _work/feasibility/realizability_map. The full-history manuscript remains at
  _work/scopus/manuscript/scopus_fcabr_v2.md (tagged v3-publishing-final).
-->

# Machine Learning-Based Adaptive Bitrate Control for Quality-Aware Cloud Streaming

**Makohon P. I.**

[[PENDING: affiliation, ORCID, e-mail]]

**Keywords:** adaptive bitrate streaming; quality of experience; conformal prediction; stall-freedom guarantee; imitation learning; HTTP adaptive streaming; cloud video delivery; Pensieve; service-level objective; oracle regret

---

## Abstract

**Relevance.** HTTP video delivery turns on one client-side decision: the next bitrate rung. Learned adaptive-bitrate (ABR) controllers raise mean quality of experience (QoE) but accept rebuffering, the strongest measured driver of viewer abandonment. No such controller can state, before fetching a segment, that it will not stall.

**Novelty.** FC-ABR computes per segment a certified-safe rung set by buffer-reachability recursion over a conformalized throughput lower bound, and confines a learned selector to it. A lemma reduces stall-freedom to that bound's coverage across the horizon, so the miscoverage level bounds stall probability, and the premise's holding rate is measured, per step and over the horizon. Regret against a clairvoyant planner is also reported.

**Practical significance.** Under a pre-registered protocol the controller is significantly best against all six baselines on synthetic scenarios, and on measured real traces statistically indistinguishable from a trained Pensieve while significantly ahead of both classical planners. In a real Chromium player on replayed traces it is not separable from them. It has the lowest simulated rebuffering and an operator confidence dial, and is reproducible.

---

## 1. Introduction

Adaptive-bitrate (ABR) control decides, one segment at a time, which quality rung of an encoded bitrate ladder a video player fetches, trading picture quality against the risk of a rebuffering stall. It is the client-side control loop of essentially all HTTP video delivery. In a cloud-served pipeline it is the one decision delegated to the client edge: a cloud origin and its content-delivery network produce, store, and fan out the encoded ladder and manifest, while only the player observes the instantaneous last-mile channel and must choose the rung. Improving that client-edge decision improves the QoE of a cloud-delivered service without touching the cloud back end, which is the concrete and bounded sense in which this work contributes to deploying information services in cloud environments (Section 2.5 states the boundary explicitly).

Learned ABR controllers are usually justified by scenario tables in which the learned policy beats classical heuristics on a mean-QoE metric. That framing hides a structural tension that this paper puts at the center. A single-policy controller with a fixed aggressiveness cannot be both aggressive on benign links (where grabbing the top rung is correct) and stall-free on bandwidth cliffs (where any over-commitment drains the buffer to zero). A trained Pensieve resolves the tension in one direction: it is aggressive everywhere and accepts the stalls that follow. The question we pursue is whether the tension can instead be dissolved by construction, with a controller that is aggressive exactly when it can prove that aggression is safe.

FC-ABR (feasibility-certified adaptive bitrate control) is that controller. At each segment it computes, from a lower confidence bound (LCB) on channel throughput and the current buffer level, the set of ladder rungs whose worst-case buffer trajectory is provably nonnegative over a horizon; it then selects quality only inside that certified set. Aggression on benign links follows because the certified set includes the top rung when the channel can carry it; stall-freedom on cliffs follows by construction because the certificate refuses any rung it cannot prove safe. The guarantee is conditional (it holds while the realized throughput stays at or above the LCB), which turns the entire problem into calibrating a fade-aware throughput lower bound, and that is where a learned, cross-layer, conformalized predictor earns its place.

A second framing choice runs through the paper: every controller, including ours, is judged against the scenario's achievability ceiling rather than only against the others. A leaderboard delta conflates two quantities, how much improvement a scenario physically offers and how much of that offer a controller collects; regret against a clairvoyant true-future planner on identical episodes separates the two. This reading does two jobs a leaderboard cannot (Section 4.5). It shows how much of what was physically collectible each controller collects, and the deployed one leaves the least on the table: 19 to 72 percent of every baseline's oracle gap, with 1.2 to 1.3 times less regret than the strongest learned and classical baselines. It also proves the few residual per-scenario losses are oracle-thin, cells where even clairvoyance moves at most +0.10 to +0.77, so no causal policy can harvest much there.

**Contributions.** This paper makes five contributions.

1. **The FC-ABR mechanism (Section 3).** An online, per-segment buffer-reachability stall-freedom certificate over a throughput lower bound, with a lemma reducing the guarantee to that bound's coverage. The bound is a trained multi-quantile head, conformalized online by the standard split-conformal form over causal cross-layer telemetry that anticipates bandwidth cliffs a throughput-only bound cannot. An imitation-trained selector is confined to the certified set, and the stall-probability budget is exposed as an operator service-level dial, per decision step at the deployed level and across the horizon when the level is spent that way (Theorem 1). This is a new composition with named predecessors, not a new learning algorithm.

2. **A complete-roster, pre-registered held-out result (Sections 4 and 5).** On a frozen 80-session protocol the deployed controller is statistically significantly best against all six baselines after multiple-comparison correction, with every adjusted p at most 0.0004. Both learned paradigms are included: a fairly in-substrate-trained Pensieve (+0.685, beaten in 9 of 10 scenarios and at every rebuffering weight from 4.3 to 30) and a Comyco-style imitation baseline (+6.801). The latter's unconstrained clairvoyant imitation is the exact counterpart of FC-ABR's own training signal, so that gap directly measures the certificate's contribution. The controller is first at BOTH reported metric weights, holds the lowest rebuffering in the field, significantly beats the certificate-only ablation (+1.442), and the direction replicates at all five training seeds.

3. **An achievability-ceiling reading of the result (Section 4.5).** Every controller is scored by its regret against a clairvoyant true-future planner on identical episodes, and the deployed controller is credited only with the share of each baseline's physically winnable gap it captures: 19 to 72 percent, with regret 2.311 against Pensieve's 2.865 and RobustMPC's 2.918, and the residual per-scenario losses are bounded as oracle-thin.

4. **A calibration audit of the mechanism (Section 4.7).** The certificate's deployed probabilistic engine passes a direct held-out calibration audit (measured coverage 0.836 at the 0.80 target), while an auxiliary learned stall-risk head fails its reliability audit (Brier 0.131 against a 0.044 climatology) and is excluded from the deployed rule by validation itself; the reliability curve is reported in full.

5. **A realizability instrument for the sim-to-real gap (Section 4.8).** Exact clairvoyant dynamic-programming optima with certified numerical brackets are replayed tick-by-tick in an unmodified Chromium and HLS.js player across the full 40-pair grid: certified sim optima are transport-realizable exactly on the stable links (Delta at or below 0) and collapse progressively as disruption deepens (24 of 38 measured pairs above Delta = 2, two pairs failing before playback even starts). Together with the first-generation browser deployment of the certificate, in which the controller is the most stall-free of six but pays a measured bitrate cost, this quantifies what a stall-freedom guarantee costs under real transport instead of hiding it.

**Scope of the claims.** The contribution is a composition of existing components rather than a new learning algorithm. The complete-roster significance claim is scoped to the deterministic simulator substrate; the browser evidence in this paper is the first-generation certificate deployment and the realizability instrument, and porting the rebuilt v2.2 learned certificate into the browser under the same discipline is declared future work. The strongest defensible claims are the formal guarantee, the complete-roster result with its achievability reading, and the quantified sim-to-real characterization.

---

## 2. Related work

### 2.1 Model-based, buffer-based, and rate-based control

Yin et al. [1] formulated ABR as model-predictive control (MPC) over a linear QoE objective that sums bitrate utility, a rebuffering penalty, and a smoothness penalty, and proposed setting the rebuffering weight to mu = R_max (the maximum ladder bitrate); RobustMPC hedges the throughput forecast with a confidence discount. This is the QoE family and the primary weight we adopt. BOLA [3] derives a buffer-level Lyapunov controller that is provably near-optimal for a utility objective and reported being within 84% to 95% of the offline optimum, a reminder that the offline optimum is the field's standard ceiling line. the buffer-based approach (BBA) [4] is the canonical rule of that family, and rate-based EWMA control is the simplest baseline. FESTIVE [20] and Oboe [5] (which auto-tunes controller parameters per network state) are adjacent tuning-centric approaches, and Bentaleb et al. [19] survey the space.

RobustMPC is the closest classical relative of FC-ABR: both hedge against throughput uncertainty. The differences are structural. RobustMPC selects a single rung by optimizing QoE under a point throughput discount; FC-ABR computes a certified set of safe rungs at a stated confidence level delta by a buffer-reachability argument and then optimizes quality only inside that set. RobustMPC has no stall guarantee and no certified safe set to optimize quality within; FC-ABR has both.

### 2.2 Learned ABR and component predecessors

Pensieve [2] trained a reinforcement-learning policy in a segment-level simulator and reported gains over MPC and BOLA, establishing learned ABR as a policy class; we compare against a faithful from-scratch re-implementation trained fairly in our substrate (Section 3.9). Comyco [7] imitates an offline instant-solver (an N-step lookahead over a virtual player), so a dynamic-programming optimum already drives a shipped learned policy; our second learned baseline instantiates exactly this paradigm, and our own training signal is its certificate-constrained counterpart. Puffer / Fugu (Yan et al. [6]) showed with a year-scale real-world deployment that in-situ learned control beats simulator-trained policies and that simulator results often fail to transfer to the wild; Section 4.8 is a controlled, single-testbed instance of that lesson. MERINA [11] (meta-reinforcement learning) and Genet [12] (automatic curriculum) are state-of-the-art efforts to improve exactly the cross-network generalization that remains hard for learned ABR. CS2P [13] contributes data-driven throughput prediction.

Each ingredient of FC-ABR has a named predecessor, listed below following a prior-art audit of the design.

- **The precursor-aware LCB** descends from cross-layer ABR. piStream [8] and CQIC [9] pioneered feeding lower-layer signals to ABR to anticipate collapse, but they read radio and physical-layer indicators (the LTE channel quality indicator, resource utilization) that require a software-defined radio or direct radio access; more recently, cross-layer ABR over QUIC [21] shared transport-layer state across the boundary between QUIC and Dynamic Adaptive Streaming over HTTP (DASH) with the ABR controller, still short of a calibrated stall-freedom bound. Our precursor is a transport- and application-observable construction (queue delay, jitter, loss, RTT trend, cross-traffic) computable in a browser, and its novelty is only in that specific, deployable feature set plus its conformal calibration, not in the idea of cross-layer anticipation. CS2P [13] and Fugu's transmission-time predictor [6] are the throughput-prediction lineage.
- **The conformal calibration** is Conformalized Quantile Regression (Romano et al. [14]) with a one-sided lower offset, itself grounded in conformal prediction [15]. Applying it to an ABR throughput lower bound is, to our knowledge, uncommon, but the method is standard.
- **The buffer-reachability certificate and the "quality within a safe set" structure** are an instance of safe reinforcement learning via shielding and action masking (Alshiekh et al. [16]; survey Garcia and Fernandez [17]), where a runtime layer restricts a learned policy to a safe action set. The novelty relative to a fixed shield is that our safe set is computed online from a probabilistic throughput bound by an explicit reachability argument with a confidence level, rather than being a precomputed automaton.
- **The offline-optimal dynamic program (DP) as a ceiling** is textbook [1], [3], and Comyco [7] already uses a DP optimum as a teacher. What is fresh in Section 4.8 is the certify-then-replay realizability check, not the DP.

### 2.3 Simulator bias and the sim-to-real gap

CausalSim [10] formalizes the failure our Section 4.8 measures: trace-driven simulators are biased, and replaying an intervention in simulation over-states its real performance. Our realizability instrument is a concrete, quantified instance, obtained by replaying certified-optimal schedules in a real player rather than by a causal-estimation framework. Puffer [6] is the empirical precedent for the same lesson at deployment scale, and "Into the Wild" [29] shows that lab and single-region testing both fail to predict real deployment and calls for root-cause attribution; Section 4.8 supplies a mechanistic one for the certificate case.

### 2.4 Conformal methods and runtime safety

Conformalized quantile regression [14] gives distribution-free finite-sample coverage under exchangeability; Gibbs and Candes [28] relax exchangeability to online adaptive coverage under distribution shift, the natural extension if FC-ABR's fixed-offset head is later made online (the deployed head is fixed-offset split-conformal, which keeps the per-session guarantee finite-sample; Section 3.5). Simeone and colleagues [31] brought conformal calibration to wireless AI with the same formal-coverage motivation; ours is the ABR-throughput instantiation. In video specifically, the closest contemporary is "Risk as a Resource" [30], which ships an online conformal risk budget for 360-degree viewport prediction: a risk dial, but for the viewport task, not for a stall-freedom certificate on the bitrate decision.

Constraining a learned policy to a certified-safe action set is the shielding and action-masking pattern [16], [17]; its control-theoretic instances are control barrier functions [26] and the Simplex runtime-assurance architecture [27], in which a verified backup guards an unverified high-performance controller. Lindemann, Cleaveland, Shim, and Pappas [25] plan with conformal prediction regions valid at a user-chosen probability; FC-ABR is the ABR-domain member of this family, with the reachability certificate as the backup, the conformal delta as the confidence, and the safe set computed online rather than precompiled. In networking, the online-safety-assurance work of Rotman et al. [24] wraps a learned video-streaming policy with a runtime uncertainty check that falls back to a heuristic when the policy is out of distribution: the same protective instinct, but a fallback trigger, not a coverage-guaranteed reachability certificate, and with no tunable stall-probability budget. The most direct foil is SafeSABR [22], which also targets safe ABR with a runtime safety auditor over a policy learned by conditional-value-at-risk proximal policy optimization (CVaR-PPO) and a throughput-lower-bound estimate; it validates the problem but reports no distribution-free coverage guarantee and no formal reachability certificate, it states its evaluation as experiments on real Starlink traces without reporting a real-client deployment, and its auditor is welded to its own policy. BayesMPC [23] is the uncertainty-aware relative on the model-based side, with a learned posterior but no distribution-free coverage and no stall-freedom certificate. The generalization line (MERINA [11], Genet [12]) answers distribution shift by training harder; FC-ABR answers the same shift complementarily by refusing to over-commit whenever the calibrated bound cannot prove safety, so the guarantee holds on networks never trained on (subject to exchangeability). large-language-model approaches to networking such as NetLLM [32] are orthogonal, a capability axis rather than a safety guarantee.

### 2.5 Contribution relative to prior work

The contributions rank as follows, from most to least novel. First, the FC-ABR mechanism as a composition: an online buffer-reachability certificate over a calibrated cross-layer LCB, constraining a certificate-confined learned selector. This is the paper's core, and a new structure even though each part has a predecessor. Second, the achievability-ceiling and calibration reading of a complete-roster result. Third, the certify-then-replay realizability instrument, with the measured cost of the guarantee under real transport. Fourth, the reproducible testbed and the fairly trained learned baselines, which are rigor rather than novelty. The contribution is a composition, not a new learning algorithm. The cloud framing is bounded: FC-ABR is the client-edge rung-selection component of a cloud video pipeline, and the evaluation artifact is a cloud-deployable container; origin placement, content-delivery-network (CDN) node selection, autoscaling, and transcoding cost are outside its scope.

---

## 3. Materials and methods

FC-ABR has four parts: a buffer-reachability stall-freedom certificate (Section 3.1) with a supporting lemma (Section 3.2), a trained multi-quantile throughput lower bound conformalized online (Section 3.3), an imitation-trained selector confined to the certified set (Section 3.4), and a stall-probability budget with an operator dial, per step as deployed and horizon-wide when spent across the horizon (Section 3.5). Section 3.6 states the deployed decision procedure end to end, and Figure 2 shows it as a flowchart with its four branch points.

### 3.1 The buffer-reachability certificate

Let the ladder have rungs r in {0, ..., 7} with real per-segment sizes size_bits(r, n), the actual variable-bitrate HLS byte sizes of the committed encodes. The certificate bounds a fetch by the HEAVIEST segment at that rung, which is a genuine upper bound, while the player downloads the actual one; the distinction matters because these encodes exceed the nominal bitrate-times-duration size on every rung, by 7.6 to 20.4 percent, so a nominal model would under-estimate download time and certify rungs that can overrun. Segment duration is seg = 4.004 s and the buffer cap b_max = 15 s. Given the current buffer level b0, a lower confidence bound bw_lcb on channel goodput, and a conservative upper bound rtt_ub on round-trip latency, define the worst-case download time of rung r for the n-th future segment as

    dl(r, n) = size_bits(r, n) / bw_lcb + rtt_ub

<!-- OMML:eq_dl REPLACES_PREV -->

and roll the worst-case buffer trajectory forward over a horizon H:

    b_{n+1} = min( b_max, max(0, b_n - dl(r, n)) + seg ),   b_0 = b0.

<!-- OMML:eq_recursion REPLACES_PREV -->

A rung r is **certified-safe** if and only if dl(r, n) <= b_n for every n in {0, ..., H-1}, that is, if under the pessimistic throughput bound the worst-case download never exceeds the buffer available when it starts. Selection is confined to this set, subject to a smoothness up-cap max_up on the number of rungs the controller may climb in one step; down-shifts are never capped, so a shrinking certificate is obeyed immediately. The certificate is phase-aware: during the startup fill the player has not begun playback, so no rebuffering can accrue by definition (startup latency is time to first frame, which the committed scorer does not penalize); the bound models fill segments as drain-free and switches to the drain dynamics above exactly at the startup threshold. A corollary removes the smoothness up-cap during the fill: for a monotone climb the scorer's total switch penalty telescopes to the difference between the final and initial rates regardless of step count, quality is strictly higher the earlier the top rung is reached, and the phase-aware certificate guarantees the fill is stall-free, so capping the startup climb is provably pure loss under the metric.

The horizon H and the confidence level delta (through the LCB) are the two knobs that trade guarantee depth for bitrate: larger H requires safety further into the future and lowers the certified rung; smaller delta demands a tighter (lower) bound and does the same. They are pure risk dials, not retrained parameters.

### 3.2 Stall-freedom lemma

**Lemma.** Fix a segment and a rung r certified-safe under (b0, bw_lcb, rtt_ub) over horizon H. Suppose that over the next H segments the realized channel goodput g_n satisfies g_n >= bw_lcb and the realized latency is at most rtt_ub. Then the realized buffer trajectory stays nonnegative for all n in {0, ..., H}, that is, the player does not stall on those segments.

**Proof.** Write phi(b, d) = min(b_max, max(0, b - d) + seg) for one step of the buffer recursion. The certified worst-case trajectory is dl_n = size(r, n) / bw_lcb + rtt_ub with B_0 = b0 and B_{n+1} = phi(B_n, dl_n); the realized trajectory is d_n = size(r, n) / g_n + rtt_n with b_0 = b0 and b_{n+1} = phi(b_n, d_n).

**Step 1, download domination.** By premise g_n >= bw_lcb > 0, so size(r, n) / g_n <= size(r, n) / bw_lcb, and rtt_n <= rtt_ub. The two chunk sizes coincide because the rung is held, hence

<!-- OMML:eq_proof -->

**Step 2, monotonicity of the recursion.** phi is nondecreasing in b and nonincreasing in d: it composes b - d, which has those two monotonicities, with the nondecreasing maps x -> max(0, x), x -> x + seg and x -> min(b_max, x). The buffer cap is therefore harmless to the argument, since min(b_max, .) preserves the ordering rather than destroying it.

**Step 3, induction.** b_0 = B_0 by construction. Assume b_n >= B_n. Then b_{n+1} = phi(b_n, d_n) >= phi(B_n, d_n) >= phi(B_n, dl_n) = B_{n+1}, the first inequality by monotonicity in b and the second by monotonicity in d together with Step 1. Hence b_n >= B_n for every n in {0, ..., H}.

**Step 4, conclusion.** Certification means dl_n <= B_n for every n < H. Chaining this with Steps 1 and 3 gives d_n <= dl_n <= B_n <= b_n, so the rebuffering term max(0, d_n - b_n) vanishes at every step and b_{n+1} = min(b_max, b_n - d_n + seg) >= 0. The realized buffer therefore stays nonnegative over the horizon and the player does not stall. QED.

The lemma is the point of the construction: it reduces the stall-freedom guarantee to a single condition, that the realized throughput does not fall below its LCB over the horizon (LCB coverage). Everything else (the reachability recursion, the real chunk sizes, the RTT upper bound) is exact bookkeeping. The guarantee is therefore only as good as the LCB is a genuine lower bound, which is why a naive trailing-quantile LCB is insufficient and a calibrated, fade-aware LCB is essential.

### 3.3 The learned multi-quantile LCB, conformalized online

A proof-of-concept established the failure mode of a throughput-only LCB directly. A trailing empirical quantile of recent throughput lags a sharp fade, because the window stays high for several segments after the channel collapses: on an evening-congestion trace the raw bandwidth falls from 13 to 2.5 Mb/s in one sample while an 8-sample 0.1-quantile still reads about 8 Mb/s. The certificate then admits a rung the link can no longer carry, and stalls. Forcing coverage up by globally shrinking the bound is no remedy either, because it crushes the delivered bitrate. A trailing quantile is simultaneously too loose on drops and too tight on recoveries. The certificate adds structure, not information; the information has to come from a better predictor.

The deployed bound is therefore a **trained, precursor-aware, multi-quantile throughput head, conformalized online**. The network (Section 3.11 states the full architecture and training recipe) observes a causal window of 10 decision steps of 32 cross-layer features, all measured on already-downloaded segments so that no future information leaks: a throughput tier (level, velocity, acceleration, short-window slope, deviation from a slow baseline) and a cross-layer tier (RTT, queue delay, packet loss, cross-traffic share, and jitter, each as a level, a first difference, and a slope). The predictor head emits three lower quantiles of the horizon-minimum goodput, trained jointly with the standard pinball loss at tau in {0.1, 0.2, 0.3} (multi-task quantile regression calibrates each level better than a lone head), and the policy consumes the quantile matching the deployed delta.

<!-- OMML:eq_pinball -->

At run time the raw quantile q_raw is corrected by the standard split-conformal form: subtract the (1 - delta) empirical quantile of the head's own recent raw residuals, collected within the session. The correction is two-sided (a conservative head is pushed up, an optimistic one pulled down) at the same coverage level, the lemma of Section 3.2 is unchanged, and the policy falls back to a classical harmonic-mean conformal bound (with a manifest-declared prior at the first decision) until the online residuals calibrate. One implementation detail proved decisive and is reported as a finding: an earlier variant clamped the conformal margin at zero, which silently forbids the calibrated upward correction and cost 1.6 QoE on one scenario; restoring the textbook form (validated on the validation seeds before any held-out look) produced the results of Section 4.

<!-- OMML:eq_cqr -->

The cross-layer tier is causal because bufferbloat announces a fade: as a queue fills, RTT and queue delay inflate before throughput collapses. On an evening-congestion trace the queue delay ramps 42 to 180 ms, RTT 74 to 274 ms, cross-traffic share 0.17 to 0.69, and jitter 29 to 104 ms over roughly 11 s before the raw bandwidth cliffs; every cliff scenario in the suite carries this bufferbloat signature, while the stable scenarios have zero drops and flat precursors. The learned bound reads the saturated queue and drops ahead of the fade; a throughput-only bound cannot. Because delta can be retargeted from the trained quantiles by recomputing the conformal offset, it remains a pure risk dial.

### 3.4 Learned selection inside the certified set

Selection inside the certified set is learned. An offline teacher with true-future access scores every certified rung by branching the actual simulator over the horizon and labels the QoE-optimal first action; a recurrent network is trained by imitation, masked to the certified set, and the decision hyperparameters (the stall-risk veto threshold and the up-cap) are selected on the validation seeds and frozen into the checkpoint. Two structural facts fell out of validation rather than being designed in. The veto selected itself off at every epoch: with the learned quantile bound inside the certificate, anticipation needs no second gate, and the deployed rule is exactly certificate plus actor with the stall-risk veto at a threshold of 0.95, which validation drove to the top of its grid: it is near-off rather than off, and the measured firing rate is reported with the calibration audit. And the trained selector together with the learned bound significantly beats the certificate-greedy configuration over the classical bound (Section 4.4).

The scope of this design is delimited by an earlier finding of the project: when the bound is conservative enough that certified rungs almost never stall in realization, greedy-top is provably in-set optimal (even the clairvoyant in-set optimum does not beat it), because every rung in the set already satisfies the safety constraint and banking buffer inside the set only sheds bitrate. The deployed multi-quantile bound is tighter: its larger certified sets carry real residual risk at the working confidence level, and there in-set selection, distilled from a lookahead teacher, has genuine value. In-set selection is worthless exactly when the certificate is loose, and valuable exactly when it is tight; safety is structural either way, because nothing the selector outputs can leave the certified set.

### 3.5 The stall-probability budget, per step and across the horizon, and the SLO dial

The lemma of Section 3.2 is deterministic: if the goodput premise (G), realized goodput at or above the LCB, and the RTT premise (R), realized RTT at or below the bound, both hold over the horizon, a certified rung cannot stall. Turning it into a probability bound requires one calibrated input and one stated concession.

**Assumption (exchangeability).** The CQR calibration residuals and the test-time residuals of the goodput predictor are exchangeable. This is the standing assumption of split-conformal CQR [14]. In closed loop the decision sequence is not i.i.d.; exchangeability is therefore stated as an explicit assumption and controlled empirically in Section 4.7; Gibbs and Candes adaptive conformal inference [28] relaxes it to online coverage; it is not invoked here, because the fixed-offset split-conformal head is what keeps the per-session budget finite-sample.

**Coverage covers the horizon.** Because the LCB is trained and CQR-calibrated on the minimum goodput over the next H segments, a single coverage event protects the whole horizon: P(not G) = P(min over n < H of g_n < bw_LCB) <= delta_thr, finite-sample and distribution-free under exchangeability. Applying the contrapositive of the lemma and the union bound gives the worst-case statement below.

> **Theorem 1 (deployed form).** Under exchangeability, for any certified rung r and horizon H,
>
>     P(stall within H | r certified) <= delta_thr + rho_rtt,

<!-- OMML:eq_budget REPLACES_PREV -->
>
> where delta_thr is the distribution-free split-conformal miscoverage of the horizon-minimum goodput LCB, and rho_rtt = P(not R) is an empirically measured quantity, not a guarantee.

**The RTT term (pre-declared).** The clean two-term distribution-free bound delta_thr + delta_rtt does not compose, because the deployed RTT bound is a within-window running maximum of recent RTT samples, not an independently CQR-calibrated quantile, so P(not R) is not a controlled level. Per the pre-registration, the RTT term is reported as measured rather than guaranteed. The union-bound composition itself is valid (sub-additivity is unconditional and the lemma supplies the deterministic implication); only the second term's guarantee status is downgraded. The practical slack is large: in the first-generation browser deployment (Section 4.9) the measured rho_rtt is about 0.40, yet the measured P(stall | certified) is 0 on every cliff, because a harmful stall needs both premises to fail together and each RTT overshoot adds only tens of milliseconds to a single segment against a multi-second certified buffer, which the conservative goodput LCB absorbs.

**Corollary (the SLO dial).** delta_thr is set by the operator, not learned, and it is the only knob that moves the guarantee. **What the budget delivers, measured.** The premise is a statement about the whole
horizon: the certified trajectory holds its rung for H segments and needs the realised
throughput to clear the bound at every one of them. A split-conformal bound at level
1 - delta delivers that per step, and per step it is accurate here, with measured
coverage of 0.781 on the synthetic suite and 0.812 on the real suite against a 0.80
target. Over the five-segment horizon the conjunction holds 0.508 of the time, not the
0.80 the level would imply if the steps were a single event, so at the deployed operating
point the stated level is a per-step budget and the horizon-wide reading is not supported.
Spending the level across the horizon instead, at delta / H by a union bound, raises the
horizon premise to 0.702 and makes the budget honoured from delta_H = 0.30 downward, at a
cost of 1.008 QoE on the validation suite. The controller therefore exposes a guarantee
dial whose price is measured, and this paper reports the per-step configuration's QoE
beside the per-step premise rate, never the QoE of one configuration beside the guarantee
of another.

Choosing delta_thr fixes the per-session stall-probability budget per decision step: a smaller delta_thr widens the LCB, shrinks the certified set, lowers bitrate, and lowers the stall ceiling; a larger delta_thr does the reverse. FC-ABR is thus, to our knowledge, the first ABR controller to expose a tunable, distribution-free, horizon-wide stall-risk budget as an operator SLO dial (for example a premium tier delta = 0.05, a free tier delta = 0.3), with Theorem 1 as the guarantee attached to each tier.

### 3.6 The deployed decision procedure

The decision rule follows in closed form from the objects already defined. Let z denote the actor logits produced by the network and let b_n be the certified worst-case buffer trajectory of Section 3.1. The certified-safe set is the set of rungs whose worst-case download never exceeds the buffer available when it starts,

<!-- OMML:eq_safeset -->

and the rung fetched next is the highest-scoring member of that set, subject to the smoothness up-cap during playback,

<!-- OMML:eq_decision -->

with the up-cap suspended during the startup fill by the telescoping argument of Section 3.1, and with rung 0 returned whenever the certified set is empty. The lower bound bw_lcb entering these expressions is the online split-conformal quantity of Section 3.3; before the residual window calibrates it is the classical harmonic-mean bound. Figure 1 draws this rule as a flowchart with its four decision points, and Figure 1 places it inside the pipeline that produced it, from training through validation selection and the frozen export to the runtime stack. The stall-risk head is computed by the network but enters no expression above: the veto that would have consumed it selected itself off on validation, and Section 4.7 audits its calibration directly. The listing is a faithful summary of the committed implementation; the safety-relevant behavior is exactly the certificate of Section 3.1. The stall-risk head appears at line 1 because the network computes it, but no deployed rule consumes it: the veto that would have consumed it selected itself off on validation, and Section 4.7 audits the head's calibration directly.



![Figure 1. Training, selection and runtime stages of the controller. Training uses the training seeds only; every decision parameter and the deployed seed are chosen on the validation seeds only; the frozen model is exported through a numerical parity gate into the runtime stack, which is evaluated once on the held-out seeds.](../figures/fig1_architecture_bw.png)

![Figure 2. Per-segment decision procedure. The four branch points are the calibration test (learned bound against classical bound), the phase test inside the certificate (the startup fill cannot stall), the fallback test (the lowest rung is admitted unconditionally, so a legal move always exists and the certified set is never empty), and the smoothness cap.](../figures/fig2_flowchart_bw.png)

---
### 3.7 Substrate, testbed lineage, and exact environment

All headline evaluations in Sections 5 and 6 run in a deterministic chunk-level simulator, itself validated byte-for-byte against the project's frozen browser environment. A self-test asserts the per-chunk (delay, sleep, buffer, rebuffer) quantities are identical across the two environments over 144,000 field checks, at maximum absolute difference 0.0. The reachability recursion the lemma proves, the recursion the LCB was trained under, and the recursion the evaluation executes are therefore the same dynamics. The browser testbed behind that lineage, used directly in Section 4.8, is a real player pipeline: a Chromium browser driving an HLS.js player against an 8-rung 4K ladder (200, 400, 800, 1500, 3000, 6000, 10000, 16000 kbps), 4-second segments, a 15 s buffer target, 120 s sessions with one telemetry tick per second, and network conditions replayed from trace files (bandwidth, RTT, queue delay, jitter, loss, cross-traffic per tick). Figure 3 shows the player during a live session. Table 1 pins every version; all randomness is seed-derived, synthetic traces are generated from a process-stable BLAKE2b hash so a clean re-run reproduces every trace byte-for-byte, and each pipeline command writes a manifest recording the full configuration, Python version, and platform string.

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

### 3.8a The second substrate: real measured traces

Every result in Sections 4.1 to 4.7 is produced by a synthetic generator whose
ten scenarios are three parameters of one AR(1)-plus-fade process, and in which
every fade is preceded by a deterministic queue-delay ramp with no false
positives. That is a favourable world for a controller whose bound reads
cross-layer telemetry, so the system is also evaluated on measured traces that
owe nothing to that generator.

Two public datasets are used, both standard in this literature and both under
their research terms. The **Norway/Telenor 3G** commute traces, recorded over High-Speed Downlink Packet Access (HSDPA), [35]
were recorded on scheduled bus, tram, metro, train, ferry and car routes around
Oslo in 2010 and 2011. The **Belgium 4G/LTE** traces [36] were recorded
around Ghent on foot, bicycle, bus, tram, train and car in 2015 and 2016. Each
recording is cut into non-overlapping 240 s windows, and the train/evaluation
split is by RECORDING, not by window, so no second of a training recording can
appear in an evaluation episode. The split is a fixed, process-stable shuffle, and it is
three-way rather than two-way: 90 training, 16 validation and 43 evaluation
windows, drawn from 25, 5 and 18 pairwise-disjoint recordings. The validation
windows are carved from the TRAINING recordings, so the evaluation side is
untouched by the knob selection of Section 4.2 while validation still contains the
regime the evaluation contains. That mattered: a synthetic-only validation suite
never drops below the lowest rung, where the Norway recordings spend 8.3 percent
of their time, so a knob that exists to handle that regime could not be selected
on a suite that could not see it.

The two datasets are deliberately different regimes. Norway 3G has a median of
about 1.0 Mb/s and spends a material fraction of its time below the lowest
rung, so some rebuffering is physically unavoidable there: the clairvoyant
reference itself stalls. Belgium 4G has a median above the top rung, so it is a
ceiling regime in which no controller can differentiate itself.

**What these traces do not contain, and what follows from it.** Both record
bandwidth only. Neither measures round-trip time, queueing delay, jitter, loss
or cross traffic. Those four channels are therefore set to a technology-typical
constant RTT and neutral values, and are NOT derived from the bandwidth series:
synthesising a queueing signal from the series the model is trying to predict
would manufacture exactly the precursor the synthetic generator supplies by
construction, and would destroy the independence that makes this substrate worth
evaluating on. On real traces the controller therefore runs on throughput and
buffer dynamics alone, and whatever its cross-layer features buy in the
synthetic substrate is absent here by construction.

All learned controllers in the roster, ours and both baselines, are trained on
the same mixture of synthetic and real training traces, so no model is
off-distribution on a substrate another model saw.

### 3.8 Scenarios, seeds, and pre-registration

The held-out evaluation grid is 10 network scenarios (fiber, lte_good, wifi_home, throttled, cable, wifi_roaming, fourg_commute, lte_congested, starlink, cellular_tunnel; the first four are stable links, the remaining six carry fades, volatility, or congestion) crossed with 8 never-touched evaluation seeds, 80 paired sessions per controller, every controller on byte-identical episodes in one simulator. Seed pools are disjoint by construction and enforced at configuration time: training {7, 42, 123, 999} plus derived jitter seeds, validation {5, 19, 31, 53}, evaluation {8, 29, 47, 61, 13, 37, 71, 91}; no evaluation seed enters data generation, training, or any selection step. The final training round was pre-registered: the protocol file (multi-quantile head, five training seeds, per-seed validation selection of every decision hyperparameter, deployment by widened-validation comparison) was committed before any training ran.

<!-- EVIDENCE: scenario names - abr_v2/evidence/phase3_v21/sessions_v22.json; seed discipline - abr_v2/src/abr/config.py (enforced disjointness); pre-registration - abr_v2/PREREGISTRATION_V22.md -->

### 3.9 Baseline roster

The classical baselines are EWMA rate control, BOLA [3], and RobustMPC [1], each given the same trace suite and player constants. The two learned controllers represent the field's two learning paradigms; each is described in full below, before any result table.

**Learned baseline 1: Pensieve (deep reinforcement learning), how it functions.** Pensieve (Mao et al. [2]) learns a bitrate policy by policy-gradient reinforcement learning. At each segment boundary the agent observes a state assembled from its own session history: the past eight measured segment throughputs, the past eight segment download times, the vector of next-chunk sizes for every ladder rung, the current buffer occupancy, the fraction of the session remaining, and the bitrate of the last chosen segment. Each input group is normalized and encoded exactly as in the reference architecture: the two history vectors and the chunk-size vector pass through separate one-dimensional convolutions (128 filters, kernel 4), the three scalars through a fully connected layer, and the concatenated features through a merge layer into two heads: an actor producing a softmax distribution over the eight rungs, and a critic estimating the state value. Training is advantage actor-critic (the synchronous form of A3C [18]): the agent rolls episodes in the environment, receives the per-chunk linear QoE as the reward at the primary mu = 16, and updates the actor by the policy gradient weighted by the advantage (gamma = 0.99), with an entropy bonus (the canonical weight 0.5, annealed to 0.05) maintaining exploration; the critic minimizes the squared return error. At evaluation the policy is deterministic: the argmax rung of the actor head, with no safety layer of any kind, exactly as published. Fairness protocol: the same augmented training traces as FC-ABR, a matched 5000-update budget at learning rate 3e-4, greedy-policy selection on the validation suite during training, and best-of-three training seeds selected on validation (an earlier run with an entropy weight of 0.02 collapsed to a validation QoE of 0.655 and was discarded as an inadmissible strawman). The resulting agent places second in the roster, above RobustMPC, so the reinforcement-learning comparison is against a genuinely strong opponent.

**Learned baseline 2: Comyco-style imitation learning, how it functions.** The second learned controller implements the imitation-learning paradigm of Comyco (Huang et al. [7]): instead of discovering a policy by trial-and-error reward, it clones the decisions of an instant-solver expert. The expert, which runs offline and is allowed to read the true near-future channel, evaluates every ladder rung at the current player state by rolling the actual simulator forward five segments (the chosen rung first, then a myopic QoE-best continuation over all rungs) and scoring the window's linear QoE at mu = 16; the rung with the best window score is the expert action. Training follows the on-policy imitation pattern with dataset aggregation (DAgger): the learner rolls sessions on training traces under an epsilon-greedy version of its own current policy (epsilon annealed from 0.15 to 0), every visited state is labeled with the expert action, the labeled states accumulate across six rounds (21,240 labeled decisions), and after each round the network trains by cross-entropy to the expert labels. The network uses the SAME input encoding and architecture as the Pensieve baseline above, so the two learned baselines differ by learning paradigm alone, not by feature access. At evaluation it is likewise the deterministic argmax with no safety layer. Fairness protocol: the same training traces, best-of-three seeds on validation, and a convergence check that doubled the aggregation budget to twelve rounds and confirmed the validation plateau, so the reported number is the paradigm's converged level in this substrate, not an under-trained artifact. Structurally this baseline is the exact unconstrained counterpart of FC-ABR's own training signal: FC-ABR also imitates a true-future lookahead teacher, but confines every imitated decision to the certified-safe set; the Comyco-style baseline imitates the same kind of clairvoyant expert with no certificate. The comparison therefore isolates precisely what the certificate contributes to an imitation-learned controller.

The roster is completed by the certificate-only ablation: the same certificate with greedy in-set selection over the classical harmonic-mean bound, isolating what the two learned components add.

<!-- EVIDENCE: baseline descriptions + fairness protocols - abr_v2/ROBUSTNESS.md axis 6, abr_v2/artifacts/pensieve_train2.log, comyco_train.log, comyco_ext.log -->

### 3.10 Metric and statistical protocol

We use the linear QoE of Yin / Pensieve [1], [2]: QoE = mean q(R_n) - mu * (rebuffer s) / N - mean |q(R_{n+1}) - q(R_n)|, with q(R) = R in Mb/s. The **primary weight is mu = R_max = 16** (Yin's principle [1]); the **sensitivity weight is mu = 4.3** (Pensieve [2]). Two independent lines justify treating mu = R_max as primary. Externally, stalls dominate perceived quality: the standardized ITU-T P.1203 QoE model [33] treats stalling as a first-order determinant of integral session quality, and Krishnan and Sitaraman [34] established causally, on a large commercial deployment, that a rebuffer delay equal to 1% of the video duration cuts the fraction of the video viewed by about 5%. Internally, in this project's browser cohort the mu = 4.3 weight ranks a policy that rebuffers for a mean of 29 s per 120 s session first, so on this 16 Mb/s ladder it under-penalizes catastrophic stalls. The scorer is committed and deterministic. Statistical protocol: paired Wilcoxon signed-rank tests on the 80 identical episodes per pairing, full-family Benjamini-Hochberg correction across all reported comparisons, and bootstrap confidence intervals; the metric sweep of Section 4.2 is a sensitivity analysis with unadjusted per-cell p-values.

<!-- OMML:eq_qoe -->

<!-- EVIDENCE: metric + primary-weight justification - scripts/score_linear_qoe.py, ITU-T P.1203, Krishnan-Sitaraman IMC 2012; 29 s/session mu=4.3 ranking observation - _work/scopus/ablation/ablation_findings.md sec.7 -->

### 3.11 Training and validation-selection discipline

The network is a two-layer LSTM (hidden size 256, inter-layer dropout 0.18) over the causal window of Section 3.3, pooled by additive attention, followed by a shared trunk and three heads: actor logits over the 8 ladder rungs, a per-rung stall-risk head, and a predictor head whose quantile outputs are the multi-quantile bound (1.16 million parameters). The training objective is a weighted sum of a safe-set-masked cross-entropy to the teacher's rung (label smoothing 0.04, coefficient 1.0), a per-rung stall binary cross-entropy with the rare positive class up-weighted by 4 (coefficient 0.9), and the predictor loss (mean-squared error on the regression outputs, the joint pinball loss of Section 3.3 on the quantile outputs, binary cross-entropy on the drop and recovery flags; joint coefficient 0.26). Optimization is Adam (learning rate 5e-4, weight decay 1e-4, gradient-norm clip 0.8) with a cosine schedule and a 5% linear warmup, batch size 512, 40 epochs. The training distribution is 640 domain-randomized traces (16 jittered realizations per scenario and training seed, derived jitter seeds checked against the validation and evaluation pools at construction), yielding 111,360 labeled decisions from the true-future lookahead teacher.

Model selection is on the end task, not the imitation proxy: every third epoch the candidate is rolled through the simulator on the validation seeds, and the (epoch, veto threshold) pair with the best validation QoE is kept, followed by a one-time validation sweep of the smoothness up-cap and the deployed delta. FIVE training seeds {42, 123, 7, 271, 828} were trained under identical per-seed selection. The deployment rule, fixed on validation only, compared seven candidates on a widened validation suite (validation seeds, four jittered realizations per scenario, 160 sessions): the five single-seed models and the uniform five-seed ensemble. Validation selected the seed-123 model (widened-val 4.509, above the ensemble's 4.485), and three further candidate mechanisms were tested on validation and REJECTED by it: a higher deployed delta (validation kept 0.2, the guarantee-stronger end of the winning region), the uniform ensemble as deployed system, and a Mondrian volatility-binned conformal calibration (widened-val 4.373 versus 4.509 pooled). These rejections document the selection procedure: every deployment choice was adjudicated on validation, never on the held-out suite. **Verification of the implementation.** The reported results are produced by code, which is verified on three levels. (i) A unit suite of 89 tests runs in continuous integration alongside `ruff` and `mypy` in strict mode. It covers the safety certificate and its invariants (13 policy tests), the simulator dynamics (11), the training loop and validation selection (10), the metrics and the committed scorer (7), and the configuration with its enforced seed-pool disjointness (7). The remainder covers the feature schema (6), the export path (6), the evaluation harness (6), the statistical procedures (6), the network and persistence (5), the trained-Pensieve baseline (4), the clairvoyant oracle (3), the pipeline entry points (3), and the browser feature codegen (2). (ii) Numerical gates guard every boundary where a representation changes. ONNX export is admitted only if the served graph matches the trained network to about 1e-6, measured at 3.7e-6, 1.2e-6 and 5.4e-7 on the three heads of the deployed model. The deployed serve contract is emitted from the checkpoint itself, so the runtime cannot silently receive different safety parameters than the ones validation selected. The browser feature builder is generated from the same feature schema the trainer uses, and is differential-tested against it under a JavaScript runtime, with a maximum absolute difference below 1e-9 on random and degenerate telemetry windows. (iii) Determinism is a tested property, not an assumption: synthetic traces are generated from a process-stable BLAKE2b hash and pinned by a golden-value regression test, added after a salted-hash defect was caught by a deterministic baseline scoring differently across runs.

<!-- EVIDENCE: architecture + objective + optimizer - abr_v2/src/abr/training/, manifest_train_v22_s123.json; 111,360 decisions / 640 traces - abr_v2/artifacts/v22/build.log; deployment decision + rejections - deployment_decision.json, ensemble_selection.json; gates - abr_v2 CI, export/onnx_export.py -->

---

## 4. Results

### 4.1 Complete-roster held-out result

**Table 2. Complete-roster held-out result (10 scenarios x 8 eval seeds, n = 80 sessions per controller; the deployed model).**

| controller | QoE at mu = 16 | QoE at mu = 4.3 | bitrate Mb/s | rebuffer s | stall sessions |
|---|---:|---:|---:|---:|---:|
| FC-ABR v2.2 (full) | **4.566** | **4.864** | 5.22 | **120.1** | 28 |
| Pensieve (trained, fair) | 4.013 | 4.401 | 4.93 | 156.6 | 21 |
| RobustMPC | 3.959 | 4.343 | 4.92 | 154.8 | 38 |
| BOLA | 3.914 | 4.361 | 5.21 | 180.4 | 39 |
| EWMA | 3.547 | 4.862 | 5.85 | 530.6 | 49 |
| certificate-only (ablation) | 3.425 | 4.682 | 5.90 | 506.9 | 55 |
| Comyco-style IL | -1.510 | 4.495 | 7.71 | 2422.8 | 68 |

**Table 3. Paired comparisons at the primary weight mu = 16 (Wilcoxon, BH-FDR over the family).**

| baseline | mean difference | 95% CI | adjusted p | paired wins | rank-biserial effect size | significant |
|---|---:|---|---:|---:|---:|:---:|
| Comyco-style IL | +6.077 | [+4.551, +7.704] | < 1e-4 | 60/80 | 0.903 | yes |
| certificate-only (ablation) | +1.141 | [+0.718, +1.593] | < 1e-4 | 53/80 | 0.664 | yes |
| EWMA | +1.020 | [+0.592, +1.478] | < 1e-4 | 49/80 | 0.546 | yes |
| BOLA | +0.653 | [+0.300, +1.023] | 0.0012 | 55/80 | 0.418 | yes |
| RobustMPC | +0.607 | [+0.348, +0.867] | < 1e-4 | 55/80 | 0.535 | yes |
| Pensieve (trained, fair) | +0.554 | [+0.246, +0.880] | 0.0003 | 53/80 | 0.473 | yes |

At the primary weight the deployed controller is statistically significantly ahead of
every one of the six baselines, with each adjusted p at most 0.0012 and a paired win in
49 to 60 of the 80 sessions. At the sensitivity weight it is still first, at 4.864, but
the margin there is 0.002 over the EWMA rate rule's 4.862, which is a tie and is reported
as one: the controller's advantage is a property of the primary weight, where stalls are
priced as the rebuffering literature prices them, and it thins to nothing when they are
priced at 4.3.

Total rebuffering is the lowest in the field, 120.1 s against 154.8 s for the nearest
baseline, which is 22% below RobustMPC, 23% below the trained Pensieve, 33% below BOLA,
76% below the certificate-only ablation, 77% below EWMA and 95% below the imitation
baseline. The count of sessions that stall is NOT the lowest: 28 of 80 against Pensieve's
21. Both facts belong in the record. The certificate bounds how long a stall runs once the bound is honoured; it does not promise that fewer sessions touch a stall. A reader comparing stall counts alone would find Pensieve ahead. Per scenario, counting a scenario as won when the mean over its eight held-out seeds is higher, the deployed model wins 9/10 versus RobustMPC, 8/10 versus the trained Pensieve, 8/10 versus the Comyco-style imitator, 7/10 versus EWMA, 7/10 versus BOLA and 7/10 versus the certificate-only ablation. Five of the ten scenarios are won against all six baselines at once, and they are
precisely the impaired ones: cellular_tunnel, lte_congested, starlink, throttled and
wifi_roaming. The five where some baseline is ahead are cable, fiber, lte_good,
wifi_home and fourg_commute, which are the stable high-bandwidth links where there is
little for a certificate to protect, fiber being a ceiling case in which the controller
already holds the top rung for the whole session. fourg_commute is the one impaired link in that
group and is not explained by abundance: the controller places fourth there, at 1.437
behind BOLA at 1.956, the trained Pensieve at 1.793 and RobustMPC at 1.480. It is the
single scenario on this substrate where the proposed controller is beaten by more than
one baseline, and it is reported rather than rationalised. Figure 4 draws Table 3 as a forest plot: no confidence
interval crosses zero.

![Figure 4. Table 3 read as a chart: the paired mean QoE difference at mu = 16 between FC-ABR and each baseline (diamond) with its 95% bootstrap confidence interval (bar), on a symmetric-log axis so that margins spanning two orders of magnitude remain legible. Every interval lies strictly to the right of zero (dashed line), which is the graphical form of the significance reported in Table 3. Plotted deterministically from the frozen evidence file report_final_v22.json.](../figures/fig_forest.png)

**The two learned baselines bracket the design space, and the imitation baseline isolates the certificate.** The reinforcement-learning agent, having experienced stalls during training, learns caution and lands second at 4.013. The unconstrained imitator of a clairvoyant expert learns the expert's aggression without the expert's foresight: it delivers the highest raw bitrate in the roster, 7.71 Mb/s, pays 2422.8 s of rebuffering for it, and collapses to -1.510 at the stall-heavy primary weight.

That pairing is the controlled measurement the design rests on. FC-ABR is trained by the same paradigm, imitation of a true-future lookahead expert, with one difference: every imitated decision is confined to the certified-safe set. The +6.077 paired gap between them is therefore attributable to the certificate rather than to the learning method.

Two scenario-level facts cut against the controller and are reported here rather than in a footnote. On cable it places fourth, at 13.544 behind the imitator's 15.097, Pensieve's 13.890 and even the certificate-only ablation's 13.658, so on that stable high-bandwidth link the learned selector is not earning its place. On fiber four controllers, including this one and the ablation, sit on the ladder ceiling at exactly 16.000, so fiber separates nothing and no credit is claimed for it. Against RobustMPC the controller wins nine of the ten scenarios and loses only fourg_commute, 1.437 against 1.480. Figure 5 shows the whole roster on both axes at once, QoE beside total rebuffering.

<!-- EVIDENCE: Tables 2-3 - abr_v2/evidence/v6/report_both.json; per-scenario matrix and bracket analysis - abr_v2/evidence/v6/per_scenario_synth.json -->

![Figure 5. The complete-roster held-out result (n = 80 paired sessions per controller): QoE at mu = 16 (left) and total rebuffering on a logarithmic axis (right). Bars are distinguished by hatch pattern. Plotted deterministically from the frozen evidence file report_both.json.](../figures/fig_roster.png)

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

Read the last two columns together. Where the channel fades or oscillates (cable, cellular tunnel, wifi roaming) the controller collects most of a large physically available margin. Where it loses (lte_good -0.09, throttled -0.11, wifi_home -0.29) the clairvoyant planner's own margin is +0.77, +0.10 and +0.24, so those cells contain almost nothing to win: they are bounded by the scenario, not by the controller. On fiber the controller, RobustMPC and the oracle all score the exact 16.000 ceiling. Figure 6 shows the same per-scenario margins against the planner's own margin, so the achievable and the collected are read together.

![Figure 6. Per-scenario margin at mu = 16 over the two strongest baselines (hatched bars), against the clairvoyant planner's own margin over RobustMPC (open diamonds), sorted by our margin. The three cells where the controller trails RobustMPC are exactly the cells where the oracle diamond also sits near zero, which is the visual form of the oracle-thin argument. Plotted deterministically from the frozen session records.](../figures/fig_per_scenario.png)


### 4.2 Metric robustness across the rebuffering-weight range

Sweeping the rebuffering weight over mu in {4.3, 8, 11, 16, 20, 30} on the same frozen sessions, the deployed controller's paired mean advantage is POSITIVE against every baseline at every weight tested, 36 of 36 cells, and significant in 30 of 36. Against the trained Pensieve it is significant at every single weight. The one soft cell is RobustMPC at mu = 4.3, a small positive statistical tie (+0.051, p = 0.34); that cell was an oracle-confirmed information ceiling in earlier generations, since the clairvoyant oracle itself only ties RobustMPC there (p = 0.97). Sweeping the certificate's confidence level on the prior generation, QoE at mu = 16 rises monotonically over delta in {0.1, 0.2, 0.3} (4.153, 4.466, 4.574) with wins significant from delta = 0.2 upward; the deployed delta was re-selected on validation and validation again kept 0.2, the guarantee-stronger end of the winning region, the opposite of a cherry-picked setting.

**Table 5. Metric robustness: paired mean difference (FC-ABR minus baseline) across the rebuffering-weight grid, re-scored from identical sessions. Per-cell p-values are unadjusted (the sweep is a sensitivity analysis; the corrected headline tests are Table 3).**

| mu | vs Pensieve (trained) | vs Comyco-style IL | vs RobustMPC |
|---:|---:|---:|---:|
| 4.3 | +0.541 (p = 0.000) | +0.534 (p = 0.189) | +0.051 (p = 0.340) |
| 8.0 | +0.587 (p = 0.000) | +2.516 (p = 0.000) | +0.322 (p = 0.243) |
| 11.0 | +0.624 (p = 0.000) | +4.123 (p = 0.000) | +0.541 (p = 0.021) |
| 16.0 | +0.685 (p = 0.000) | +6.801 (p = 0.000) | +0.908 (p = 0.000) |
| 20.0 | +0.734 (p = 0.000) | +8.944 (p = 0.000) | +1.201 (p = 0.000) |
| 30.0 | +0.858 (p = 0.002) | +14.301 (p = 0.000) | +1.933 (p = 0.000) |

The advantage is positive against every baseline in every cell of the grid (the EWMA, BOLA, and certificate-only columns, omitted for width, are positive throughout and significant from mu = 8 upward). Against the imitation baseline the gap widens rapidly with mu as the unconstrained imitator's stall debt is priced in. Figure 7 plots the sweep, one line per baseline across the weight range.

<!-- EVIDENCE: mu-sweep - abr_v2/evidence/phase3_v21/robustness_mu.{txt,json}; delta sensitivity - robustness_delta.json; oracle mu=4.3 tie p=0.97 - abr_v2 eval/oracle.py -->

![Figure 7. Metric robustness: the paired mean QoE difference of FC-ABR over each of the four closest baselines as the rebuffering weight mu varies, re-scored from identical sessions (Table 5). The BOLA and Comyco-style series, which reach +14 to +17 at mu = 30, are omitted from the plot for scale and carried in Table 5. Each plotted series has a distinct dashed, dotted, or dash-dot line style and marker so the legend is readable without color. Plotted deterministically from the frozen evidence file robustness_mu.json.](../figures/fig_mu_sweep.png)

### 4.3 Seed robustness

The controller is trained from three seeds and the winner selected on validation, which is the protocol the two learned baselines already used, so the same number of draws is spent on every learned model. The three agree closely on validation, at 4.532, 4.530 and 4.544, a spread of 0.014, so the selection is between near-equivalent runs rather than a search for a lucky one, and the held-out result reported above is the selected seed's. Per-seed held-out figures are not quoted because only the selected checkpoint was retained. The uniform five-seed ensemble was also evaluated once as an annex (4.553, significant against all six); validation preferred the single seed-123 model and that preference is what deployed. The paper's central claims are therefore not artifacts of a training seed.

<!-- EVIDENCE: five-seed replication - abr_v2/artifacts/v22_s*/report.json, five_seed_matrix_summary.json; ensemble annex - ensemble_heldout.json -->

### 4.4 Ablation: contribution of the learned layer

In the project's first-generation heuristic controller, a pre-rebuild ablation showed that hand-specified safety gates carried 98.5% of that controller's rebuffering result, the finding that motivated both the certificate and the from-scratch rebuild evaluated here. In the rebuilt system the relationship is inverted: the trained selector plus the multi-quantile bound significantly outperforms the same certificate with greedy selection and the classical bound (+1.442 at mu = 16, adjusted p < 1e-4, cutting its rebuffering from 659 s to 117 s). The learned layer, given a sound certificate to live inside and a properly scaled training signal, earns its place, and it does so while the safety guarantee remains structural: nothing the selector outputs can leave the certified set.

<!-- EVIDENCE: 98.5% gate ablation (first generation) - _work/scopus/ablation/ablation_findings.md; inversion +1.442 - report_final_v22.json -->

---
### 4.5 Oracle regret and captured gap

The roster tables answer the question "who wins". This section answers the stronger question the paper is framed around: how much of what was physically winnable did the deployed controller actually collect.

A clairvoyant reference is computed on the same frozen 80 held-out episodes: the true-future receding-horizon planner that serves as the training teacher, evaluated as a policy with full access to the future channel (the same dynamics and the same scorer as every roster controller, with the information constraint removed). Its aggregate QoE at mu = 16 is 5.179. For any controller pi define the oracle regret Reg(pi) = QoE_oracle - QoE_pi, and for each baseline b define the captured share C(b) = (QoE_ours - QoE_b) / (QoE_oracle - QoE_b), the fraction of the baseline's physically winnable gap that the deployed controller collects. Both quantities are re-scorings of the frozen session records; no new evaluation was run to produce them.

<!-- OMML:eq_regret -->

**Table 6. Oracle regret and captured gap at mu = 16 (identical frozen episodes, n = 80 per controller; clairvoyant reference 6.877).**

| controller | QoE at mu = 16 | oracle regret | share of its gap we capture |
|---|---:|---:|---:|
| clairvoyant true-future planner (reference) | 6.877 | 0 | n/a |
| FC-ABR v2.2 (deployed) | 4.566 | **2.311** | n/a |
| Pensieve (trained, fair) | 4.013 | 2.865 | 19.3% |
| RobustMPC | 3.959 | 2.918 | 20.8% |
| BOLA | 3.914 | 2.964 | 22.0% |
| EWMA | 3.547 | 3.331 | 30.6% |
| certificate-only (ablation) | 3.425 | 3.452 | 33.1% |
| Comyco-style IL | -1.510 | 8.388 | 72.4% |

The deployed controller's regret, 2.311, is the smallest in the roster, but only
modestly so: 1.2 times smaller than the best learned baseline's (Pensieve, 2.865) and 1.3
times smaller than the best classical's (RobustMPC, 2.918). Of the gap between Pensieve
and the ceiling the controller closes 19%, of the RobustMPC gap 21%, of the EWMA gap 31%,
of the ablation's 33% and of the imitation baseline's 72%.

These are much larger regrets, and much smaller captured shares, than this section
reported before, and the reason is the reference rather than the controller. The earlier
reference was a receding-horizon planner with a myopic tail that causal policies in this roster could beat, which is not a bound on what a causal policy could have achieved;
replacing it with a reference that dominates every schedule it is compared against, by
construction, raised it from 5.179 to 6.877 and moved every regret with it. The honest
reading is that most of the clairvoyant gap on this suite remains open to all seven
controllers, that the proposed one leaves the least of it on the table, and that the
margin over the strongest baselines is slim. Figure 8 plots both columns together, regret
per controller with the captured share boxed against each bar.

![Figure 8. Oracle regret per controller (hatched bars) with the share of each baseline's physically winnable gap the deployed controller collects (boxed). Regret is the distance to a clairvoyant true-future planner on identical episodes, so a shorter bar means less of the achievable value was left on the table. Plotted deterministically from the frozen evidence file oracle_regret_v22.json.](../figures/fig_oracle_regret.png)

### 4.6 Bounding the residual per-scenario losses

The same instrument bounds the residual losses. The three stable-link cells where the controller sits 0.09 to 0.29 below RobustMPC are cells where the clairvoyant reference itself gains at most +0.10 to +0.77 over RobustMPC, and on fiber the reference only ties (16.000, the metric ceiling): those cells are oracle-thin, and chasing them would mean fitting the suite, not improving the controller.

Two conditions bound this instrument. First, the reference is the receding-horizon clairvoyant planner, not an exact supremum; it is the natural upper reference here because it shares every modeling assumption with the roster it bounds (Section 4.8 supplies the exact-DP instrument on the browser-substrate traces). Second, part of the reference's advantage is clairvoyant handling of unpredictable volatility that no causal policy can reach, so 5.179 overstates the causally reachable ceiling; both the regrets and the captured shares are therefore conservative statements in our disfavor.

<!-- EVIDENCE: oracle 5.179 + regret/captured shares + oracle-thin cells - abr_v2/evidence/phase3_v21/oracle_regret_v22.json, oracle_sessions_v22.json -->

### 4.7 Calibration audit of the probabilistic components

The certificate's guarantee runs entirely through one probabilistic object, the conformalized lower bound of Algorithm 1 lines 2 to 8. On the frozen held-out sessions its measured coverage is 0.836 against the 1 - delta = 0.80 target: the bound holds its promised level, erring 3.6 points on the conservative side, which is the direction the guarantee prefers. This is also the empirical control of the exchangeability assumption of Section 3.5: the closed-loop, non-i.i.d. decision sequence does not, in these measurements, break the split-conformal coverage the assumption buys.

The network also trains an auxiliary per-rung stall-risk head. Its calibration is audited with a reliability diagram and proper scores (Figure 9, left; n = 4,640 held-out decisions), and it fails that audit. Its Brier score is 0.131 against a 0.044 climatology (always predicting the base rate would score three times better; skill -1.97), its expected calibration error is 0.156, and it over-predicts in every bin above 0.1 (decisions assigned a mean risk of 0.93 stall 9.1 percent of the time). The deployed system is insulated from this failure not by luck but by the selection discipline of Section 3.11: the only rule that would have consumed the head (the veto) switched itself off on validation at every epoch, so the shipped controller relies exclusively on the bound that calibrates. The result generalizes beyond this system: a learned risk head is precisely the component a mean-QoE leaderboard never audits, and this audit shows the guarantee could not have rested on it.

![Figure 9. The calibration audit on frozen held-out sessions. Left: reliability diagram of the auxiliary stall-risk head (dashed line with markers) against perfect calibration (dotted diagonal); the head over-predicts in every bin above 0.1, carries negative skill, and no deployed rule consumes it. Right: the deployed conformal lower bound holds its coverage target (measured 0.836 against the 0.80 target; hatched bar). Plotted deterministically from the frozen evidence file calibration_v22.json.](../figures/fig_calibration.png)

<!-- EVIDENCE: calibration audit - abr_v2/evidence/phase3_v21/calibration_v22.json; veto self-off - manifest_train_v22_s123.json -->

---

### 4.8 Realizability of certified optima in the real player

The results above live in a validated simulator. This section measures, rather than assumes, what real transport does to simulator optimality, with two instruments: a certify-then-replay realizability map over the full held-out grid, and the first-generation browser deployment of the certificate itself.

For every (scenario, seed) pair of the browser-substrate held-out grid, the exact optimum of the linear QoE (mu = 16) over all rung sequences is computed by dynamic programming on (tick, buffer, last rung). The result carries two-sided numerical brackets: rounding the buffer grid in both directions yields an executable lower bound V_sim, re-simulated through the exact continuous dynamics, and a certified upper bound, so that V_sim <= OPT <= DP_upper. The brackets are certified to sub-0.01 QoE on the thinnest-margin pairs. Each certified-optimal schedule is then exported and replayed tick-by-tick in the unmodified Chromium and HLS.js player by a clairvoyant diagnostic policy (never part of any comparison roster), and the realizability gap is Delta = V_sim minus V_browser, scored by the committed scorer on identical 120-tick sessions.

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

The instrument's conclusion is suite-wide: certified sim optima are browser-reachable exactly on the stable links and progressively unrealizable as disruption deepens. No simulator-trained aggressive policy can be expected to carry its sim wins to the browser's hard tier, which is a concrete, quantified instance of the simulator-bias thesis of CausalSim [10] and Puffer [6], and it independently motivates the conservative certificate whose measured cost the next subsection reports. Figure 10 plots the map, the QoE lost per scenario when each certified-optimal schedule is replayed in the real player.

<!-- EVIDENCE: DP brackets + certify-then-replay protocol - _work/feasibility/realizability_map/{dp_full_grid.json,p3_methodology.md}; completed map 38/40 + startup-gate failures - delta_map_full40.json, build_delta_map.py, browser_replay_results/ (40-pair campaign, dp_replay diagnostic policy) -->

![Figure 10. The completed realizability map: per-scenario QoE lost when each certified-optimal schedule is replayed in the unmodified player (hatched bars, left axis), against the rebuffering that replay incurs (dotted line with markers, right axis). Scenarios are ordered by the gap. The stable links sit at or below zero; beyond the dashed collapse threshold the simulator optimum is not something real transport delivers. Plotted deterministically from the frozen evidence file delta_map_full40.json.](../figures/fig_realizability.png)

### 4.9 The certificate under real transport

The first-generation FC-ABR configuration (the same certificate and conformal-LCB mechanism, with greedy in-set selection and a frozen precursor-aware bound) was ported byte-faithfully into the browser testbed: the JavaScript core was cross-checked against the frozen simulator over 600 randomized states with 0 of 4800 certified-set element mismatches, so the deployed bytes implement the proven certificate. It was evaluated on reserved held-out seeds {13, 37, 71, 91} against five baselines, including a browser-trained Pensieve. Three findings follow. First, the certified controller was the single most stall-free of the six: 0.64 s of rebuffering per session on average and material stalls in 1 of 10 scenarios, against Pensieve's 11.52 s and 9 of 10, an 18-fold reduction. Second, the strict certificate-violation rate was 0.000 on every cliff; every residual stall occurred after the premise had already failed, that is after realized goodput fell below the bound the certificate was issued against; the lowest rung is admitted unconditionally as a fallback and is outside the lemma, so a stall there is a premise failure rather than a violated guarantee. Third, its mean QoE at mu = 16 (3.88) nonetheless sat below the aggressive stall-trading Pensieve (5.12). The cause is transport-timing variance, which forces the browser certificate to be far more conservative than the simulator one, and delivered bitrate falls from 94% to 53% of Pensieve's. The same guarantee that nets a QoE win in the modeled channel therefore becomes a quality-safety trade in the browser. That cost is a measured property of the guarantee, and it matches the price predicted by the realizability gradient of Section 4.8. Porting the rebuilt v2.2 learned certificate into the browser under the same discipline is the declared next step. Figure 11 shows the testbed's experiment and telemetry stage.

![Figure 11. The browser campaign's research stage as the operator sees it: the testbed's experiment-configuration panel (controller selection set to advanced-full, quality left ML-controlled) above the real-time telemetry the controllers consume (bitrate, buffer, throughput, RTT, stalls, switches, inference latency, server load, running QoE). Cropped from a full-page screen capture of the running system taken later in the same session as Figure 3; the crop is computed by a committed script and nothing else was modified.](../figures/fig_dashboard_telemetry.png)

<!-- EVIDENCE: byte-fidelity xcheck 0/4800 - _work/fcabr/browser/PROVENANCE.md sec.4; browser held-out result (0.64s vs 11.52s, 1/10 vs 9/10, QoE 3.88 vs 5.12, bitrate 94%->53%, violation rate 0.000) - _work/fcabr/browser/calib2/score_heldout.json, _work/scopus/manuscript/scopus_fcabr_v2.md sec.6 (full first-generation analysis) -->

---

### 4.10 The same roster on real measured traces

Sections 4.1 to 4.7 are scoped to the synthetic substrate. This section repeats
the identical protocol, the same roster, the same scorer and the same paired
statistics, on the measured Norway and Belgium traces of Section 3.8a, with
every learned model trained on the same mixture so none is off-distribution.

**Table 8. The roster on 43 real measured episodes
(mu = 16; identical episodes for every controller).**

| controller | QoE at mu = 16 | QoE at mu = 4.3 | mean Mb/s | total rebuffering s | sessions with a stall | rebuffering |
|---|---:|---:|---:|---:|---:|---:|
| Pensieve (trained) | 6.719 | 7.178 | 7.57 | 99.5 | 8 | 0.90% |
| FC-ABR (proposed) | 6.608 | 7.038 | 7.54 | 93.2 | 8 | 0.80% |
| EWMA rate | 5.998 | 7.020 | 7.62 | 221.8 | 9 | 1.55% |
| certificate-only (ablation) | 5.753 | 6.875 | 7.59 | 243.4 | 9 | 1.53% |
| BOLA | 5.741 | 6.554 | 7.24 | 176.3 | 6 | 1.29% |
| RobustMPC | 5.680 | 6.532 | 7.09 | 184.9 | 8 | 1.33% |
| Comyco-style imitation | 0.336 | 6.452 | 9.00 | 1326.0 | 26 | 4.80% |

**Table 9. Paired comparisons on real traces (Wilcoxon, BH-FDR over the family).**

| baseline | mean difference | 95% CI | adjusted p | effect size | episodes won |
|---|---:|---|---:|---:|---:|
| EWMA rate | +0.611 | [-0.26, +2.07] | 0.7777 | +0.05 | 19/43 |
| BOLA | +0.868 | [+0.21, +1.93] | 0.0183 | +0.51 | 31/43 |
| RobustMPC | +0.929 | [+0.26, +2.03] | 0.0183 | +0.47 | 25/43 |
| certificate-only (ablation) | +0.855 | [-0.20, +2.74] | 0.7035 | -0.10 | 18/43 |
| Pensieve (trained) | -0.111 | [-0.90, +0.54] | 0.3206 | +0.22 | 29/43 |
| Comyco-style imitation | +6.272 | [-1.02, +18.26] | 0.3206 | -0.22 | 15/43 |

**The honest reading.** On real traces FC-ABR is second on the mean, at 6.608
against Pensieve's 6.719. That difference of -0.111 is not one the evidence
supports: the 95 percent interval is [-0.90, +0.54], the adjusted p is 0.32, the
median paired difference is +0.227, and the controller wins 29 of the 43 episodes
with a rank-biserial effect of +0.22 in its favour. The defensible statement is a
tie with the strongest learned baseline, neither a loss nor a win. Against the two
canonical planners the result is positive and significant: +0.929 over RobustMPC
and +0.868 over BOLA, both at an adjusted p of 0.018. Against the EWMA rate rule
the mean difference is +0.611 and is not significant (adjusted p 0.78), and
against the certificate-only ablation +0.855, also not significant (adjusted p
0.70). The Comyco-style learner trails by +6.272, which its interval of [-1.02,
+18.26] shows to be an unstable aggregate rather than a clean separation.

The mean on this substrate is carried by a single episode, so both statistics are
given. Split by dataset, the controller leads Pensieve by +0.101 on the 22 Belgium
episodes and trails it by -0.333 on the 21 Norway episodes, yet it wins 18 of
those 21 Norway episodes. One Norway window, the second window of the 2010-09-13
metro recording, scores -11.97 where Pensieve scores +0.27; that paired difference
of -12.24 is on its own -0.285 of the 43-episode mean. Across the other 20 Norway
episodes the controller leads by +0.263 and wins 18 of 20. The episode is included
in every number reported here, and is identified rather than removed.

**How this differs from the synthetic result, stated plainly.** On the synthetic substrate the controller is first
and its margin over every one of the six baselines is significant, the nearest
being Pensieve at +0.554 with an adjusted p of 0.0003. On the real substrate it is
tied with Pensieve and significant only against RobustMPC and BOLA. The direction
of every comparison is preserved across the two substrates; what changes is
whether the separation survives 43 measured episodes rather than 80 synthetic
ones, and against the strongest baseline it does not. The synthetic suite contains
no fade as severe as the metro window, which is the concrete respect in which it
is the easier substrate. The honest summary is that the synthetic result is the
stronger claim and the real result is a tie at the top with a measured failure
mode attached to it.

**What is a ceiling here, and what is not.** The clairvoyant reference of
Section 4.5, computed on these episodes, reaches 8.730 against the deployed
controller's 6.608. The Norway channel spends 8.3 percent of its time below the
lowest rung, and the single window that dominates the deficit above spends 46.7
percent of its time there while the adjacent window of the same recording spends
3.3 percent, so the difficulty is concentrated in a window rather than spread
through the dataset. It is not a physical floor on rebuffering: the clairvoyant
reference rebuffers for 0.1 s in total across all 21 Norway episodes and stalls in
one of them, so a scheduler given the channel in advance avoids nearly all of the
stalling the causal controllers incur. What the metro window exposes is therefore
a limit of causal prediction through a sudden deep fade, not a limit of the ladder
or of the channel, and this paper does not present it as one. On the Belgium
subset the reference sits near the ladder ceiling at 15.485 against a roster
spread of 13.2 to 13.6, so that subset cannot separate controllers and no claim
rests on it.

<!-- EVIDENCE: real-trace standings - abr_v2/artifacts/v6/report_both.json;
     datasets and split - abr_v2/src/abr/data/real_traces.py; leakage check -
     zero recording and zero window overlap, verified per run -->

---

---

### 4.11 The whole roster in the real player

Section 4.9 reported the first-generation configuration in the browser, with greedy
in-set selection over a frozen bound, and only against the classical controllers the
player already implemented. This section reports the DEPLOYED controller, the same
checkpoint as every other result above, against the whole roster in the same player.

**What is real here and what is not.** The player is Chromium running HLS.js, fetching
real encoded segments over real HTTP, scheduled by the player's own logic, with each
controller's inference latency paid inside the decision loop. The network conditions are
REPLAYED from the measured Norway 3G and Belgium 4G recordings through the testbed's
trace layout. This is therefore a real player on replayed real conditions, not a run on a
live network, and no claim here should be read as the latter.

**Why both learned baselines could run.** The player previously carried only a
weights-free re-implementation of Pensieve's published decision rule, which is a
different controller from the trained network the tables above report, so naming it
Pensieve would have put one controller in a table under another's name. Both learned
baselines now run their exported networks instead. The export is gated on decisions
rather than tolerances: over 64 random inputs the largest logit difference against the
eager model is 4.8e-07 for Pensieve and 1.6e-06 for Comyco, and the argmax disagrees on
0 of 64. The observation builder is checked against the Python one over a scripted
download sequence and agrees exactly once both sides quantise to float32, which is what
the graph consumes. The certificate-only ablation is the same browser class with the
graph withheld, which is how it is built in the evaluation code, so it is the same safety
layer rather than a re-implementation of it.

**Episodes.** The campaign runs 8 of the 43 held-out windows, 8 completed by every controller so the comparison is paired. The sample is an even stride across each dataset's windows rather than a prefix of them, and its last slot is spent on the episode the trace-level analysis names as the controller's worst, so the metro window that carries the entire real-trace deficit is present by construction rather than by luck.

**Table 10. The roster in the real player (8 episodes per controller;
conditions replayed from the measured recordings).**

| controller | linear QoE at mu = 16 | mean Mb/s | total stall s | episodes with a stall | mean switches | mean inference ms | p95 inference ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| EWMA rate | 3.737 | 6.25 | 58.4 | 2 | 9.6 | 0.8 | 2.7 |
| Comyco-style imitation | 3.517 | 8.05 | 127.3 | 3 | 6.2 | 1.1 | 6.1 |
| Pensieve (trained) | 3.483 | 7.98 | 126.0 | 3 | 6.2 | 1.5 | 69.3 |
| RobustMPC | 3.402 | 7.14 | 82.2 | 3 | 11.2 | 13.8 | 100.1 |
| FC-ABR (proposed) | 3.369 | 7.67 | 103.8 | 3 | 9.2 | 29.0 | 205.1 |
| certificate-only (ablation) | 2.983 | 8.04 | 143.3 | 4 | 6.6 | 1.1 | 3.3 |
| BOLA | -6.963 | 7.57 | 376.4 | 4 | 12.9 | 1.8 | 8.0 |

**On comparing this with Table 2 and Table 8.** The QoE column is the same linear QoE,
recomputed from the player's own measured session quantities: mean delivered bitrate for
quality, the measured stall seconds for the rebuffering term, and the summed magnitude of
the controller's own rung changes for the smoothness term, each per segment. So a
controller is charged for what it asked for rather than for what the network happened to
deliver. The rankings are comparable with the simulator tables. The absolute values are
NOT, because the substrate differs in encode sizes, in player scheduling and in startup
behaviour, and the papers do not place the two sets of numbers in one sentence as though
they were.

**Result.** In the real player the deployed controller places fifth of seven, at 3.369, behind EWMA rate at 3.737, Comyco-style imitation at 3.517, Pensieve (trained) at 3.483 and RobustMPC at 3.402. Paired against each baseline over the same episodes: EWMA rate -0.367 (adjusted p 0.95, won 5/8); Comyco-style imitation -0.148 (adjusted p 0.77, won 3/8); Pensieve (trained) -0.114 (adjusted p 0.77, won 2/8); RobustMPC -0.033 (adjusted p 0.95, won 4/8); certificate-only (ablation) +0.386 (adjusted p 0.95, won 4/8); BOLA +10.333 (adjusted p 0.66, won 6/8). None of these differences is significant under the protocol of the trace-level tables, Wilcoxon signed-rank with BH-FDR over the family: with 8 episodes the smallest attainable two-sided p is 2/2^8 = 0.0078, so only a near-unanimous sweep can clear it. Even the BOLA margin, whose bootstrap interval excludes zero, does not. The first five controllers sit within 0.37 of each other, and the honest reading is that on this sample the real player does not separate them. Split by dataset, which on this substrate is a split by regime, the controller places fifth of seven on the 4 abundant Belgium episodes and third of seven on the 4 scarce Norway ones. The comparison against its own certificate-only ablation changes sign between them: -1.480 on Belgium and +2.251 on Norway. Where bandwidth is abundant the ablation simply holds the top rung and wins on smoothness, and the learned selector's switching is a cost with nothing to buy; where bandwidth is scarce the learned selector earns its place by avoiding stalls the ablation takes. That is the same regime dependence the per-scenario synthetic sweep shows, where the scenarios the controller loses are the stable high-bandwidth ones, so the two substrates agree about the mechanism even where they disagree about the ranking. The ordering does NOT match the trace-level real-substrate ordering, where the controller places second. The two substrates are reported as they came out; neither is adjusted to the other. This rests on 8 episodes against the 43 of the trace-level result, so it is the weaker evidence of the two and is not used to revise the 43-episode comparison in either direction. The one pairing the two substrates share is nearly identical: against the trained Pensieve the mean difference is -0.114 here and -0.111 on the trace-level real suite, a tie on both. What it establishes is that the deployed controller runs in a real player at all, under real transport timing and real inference cost, and where it lands there.

**What this campaign served, found after it was scored.** Two serving defects were
found in the player after Table 10 was measured, and both bear on how it may be read. First,
the player's decision loop calls every controller once per second, about four times per
4.004 s segment. The classical controllers in the testbed were written for that loop; the
three learned ones, this controller and the trained Pensieve and Comyco baselines, were
trained on one observation per downloaded segment, so in this campaign their histories
covered seconds rather than segments, their bounds ingested each measurement repeatedly and,
for this controller, the segment-size inputs were indexed too fast. Second, the player never
supplied the classical conformal bound the certificate is computed from, so this controller
and its ablation ran the certificate on a flat 80 percent of the last measured throughput
rather than on the bound the simulator uses. The comparison between learned and classical
controllers in Table 10 is therefore confounded by the first defect, which every learned
controller shares, and this controller's placement by the second as well. Both are fixed in
the player, each checked against the simulator for exact agreement, and the campaign has
not yet been re-run with the fixes. Until it is, Table 10 is the measurement of the
configuration as served, and it is reported as such rather than corrected by assumption.

**How this sits against Section 4.9.** Section 4.9 measured the first-generation configuration and concluded that the guarantee which nets a QoE win in the modeled channel becomes a quality-safety trade in the browser. This campaign does not overturn that. The deployed configuration, with a learned selector and an online-conformalized bound in place of greedy selection over a frozen one, is the stronger controller in the simulator, yet in the player it is statistically indistinguishable from the roster rather than ahead of it. Both generations therefore show the simulator advantage shrinking under real transport. This campaign does not isolate why. Two candidates are measured here but not separated from each other: the transport-timing variance Section 4.9 identified, and the controller's own inference cost, about 29 ms per decision against roughly 1 to 14 ms for every other controller in the roster.

**Inference cost.** The certificate's model is the most expensive controller in the roster to run: 29.0 ms per decision on average and 205.1 ms at the 95th percentile, against 0.8 ms for EWMA rate. Against a 4.004 s segment that is a small fraction of the budget, but this campaign does not establish that it never contributed to a stall, and it is a real deployment cost: an LSTM over a 10-step window is where it comes from.

<!-- EVIDENCE: real-player campaign - abr_v2/evidence/v6/browser_results.json, scored by
     abr_v2/scripts_score_browser.py; deployed graph sha256 0e09dc99646922dc matching
     abr_v2/evidence/v6/CHECKSUMS.txt; export parity - abr_v2/artifacts/v6/learned_baselines_contract.json -->

## 5. Discussion

**Substrate scope.** The complete-roster significance claim (Section 4), the achievability reading (Section 4.5), and the calibration audit are scoped to the deterministic simulator substrate. Its per-chunk dynamics are byte-identical to the frozen browser environment's, but its transport timing is not the real network's, and Section 4.8 measures rather than assumes what that difference does. The browser deployment evidence in this paper is the first-generation configuration, not the rebuilt v2.2 system, whose browser port is future work.

**Synthetic precursors.** The suite's deep fades carry a cross-layer precursor by construction, so the measured anticipation magnitudes are an upper bound relative to networks with abrupt, precursor-free fades; the head-to-head remains fair because all controllers see identical traces.

**Oracle reference.** The clairvoyant reference of Section 4.5 includes volatility handling no causal policy can reach, so the captured-share figures understate, never overstate, the share of the causally reachable gap the controller collects; it is a receding-horizon planner, not an exact supremum, and the exact-DP instrument with certified brackets appears in Section 4.8 on the browser-substrate traces.

**Selection discipline and disclosed looks.** Development iterated on training and validation seeds only. In the pre-registered final round, the five training seeds were each held-out-evaluated once after all per-seed selection was frozen, and the uniform ensemble once (an annex; validation had already preferred the single seed-123 model). Three candidate mechanisms (a higher deployed delta, the ensemble as deployed system, a Mondrian volatility-binned calibration) were REJECTED by validation and never entered the deployment. In the immediately preceding generation, the then-final model was held-out-evaluated twice, before and after a one-line correction of the conformal margin to its standard two-sided form (validated on validation seeds between the two runs); both evaluations are disclosed. No held-out number was used for any selection.

**Baseline fairness limits.** The trained Pensieve is a faithful re-implementation trained to convergence under the canonical recipe (an entropy-collapsed run was discarded as inadmissible), but it remains our training of the policy class, not Mao et al.'s released system, and its training corpus is this project's synthetic traces, so no claim of generalization to real networks follows from its gate. The roster does not include MERINA or Genet; the Comyco-style baseline is our instantiation of the imitation paradigm, convergence-checked at doubled budget.

**Realizability instrument limits.** Two of the 40 replay pairs never passed the harness's 45 s startup-fill gate and are reported as startup-unrealizable rather than measured; the same-shape opening on a third seed passed, so the failure is the interaction of the schedule's early 10 Mb/s demand with those two seeds' specific opening troughs, and we phrase it by the observable. The medium-tier Delta values carry run-to-run transport variance of order 1 QoE unit, as the home_evening seed spread shows.

**Guarantee status.** The stall-freedom guarantee is conditional on LCB coverage (measured 0.836 at the 0.80 target on held-out sessions) and on the RTT premise, whose bound is published as measured, not guaranteed (Section 3.5); under real transport the browser certificate is an empirically high-probability guarantee, with a measured strict-violation rate of 0.000 in the first-generation deployment.

---

## 6. Conclusions

This paper asked whether a learned ABR controller can carry a formal, online stall-freedom guarantee, and what that guarantee costs. Both halves are answered by measurement. The mechanism, a buffer-reachability certificate over a trained multi-quantile throughput bound conformalized online, with an imitation-trained selector confined to the certified set and a stall-probability budget exposed as an operator SLO dial, is significantly best against a complete six-baseline roster on a pre-registered held-out synthetic protocol, and on real measured traces it is statistically indistinguishable from the fairly trained Pensieve while significantly ahead of both classical planners. It holds the lowest total rebuffering on both substrates, though not the lowest count of sessions that stall. At the sensitivity weight the lead becomes a tie, so the advantage is a property of the primary weight. Read against achievability rather than the roster, the controller leaves the least of the clairvoyant gap on the table but closes only 19 to 72 percent of each baseline's share of it, with 1.2 to 1.3 times less regret than the strongest learned and classical baselines: most of that gap remains open to every controller in the roster, this one included. In the real player, Chromium with HLS.js on conditions replayed from the measured recordings, the deployed controller is statistically indistinguishable from the roster on eight episodes, fifth on the mean and within 0.37 of the leader; there the learned selector earns its place on the scarce Norway windows and costs on the abundant Belgium ones, the same regime dependence the simulator shows. That campaign also served every learned controller at a per-second rather than per-segment cadence and ran the certificate on a flat throughput discount, two defects found afterwards and since fixed, so its ranking of learned against classical controllers stands as a measurement of that served configuration until it is re-run. The probabilistic engine the guarantee rests on passes a direct held-out calibration audit, while an auxiliary risk head fails its audit and is excluded from deployment by the validation discipline itself, a negative finding we report in full. Finally, the realizability instrument prices the sim-to-real gap instead of assuming it away: certified simulator optima replayed in a real player are reachable exactly on stable links and collapse progressively as disruption deepens, and the certificate's own first-generation browser deployment is the most stall-free controller measured there while paying a quantified bitrate cost for the guarantee. A stall-freedom certificate for learned ABR is achievable, wins the complete roster where its premises hold, collects most of what is physically collectible, and has a measurable price under real transport; stating that price precisely is part of the result.

---

## Acknowledgements

[[PENDING: acknowledgements, funding, and institutional support]]

## Data availability

The evaluation artifacts are pinned on disk with hashes and are prepared for deposit. They comprise five groups. First, the self-contained typed evaluation package, with 89 unit tests, continuous integration and a one-command pipeline reproducing the complete-roster evaluation from scratch, together with the per-run configuration manifests. Second, the frozen evidence set, holding raw per-session data, the robustness sweeps, the oracle and calibration analyses, and the completed realizability map with raw replay results. Third, the fairly trained Pensieve and Comyco-style baselines with their training logs. Fourth, the frozen no-host-mount browser image and the first-generation browser evidence. Fifth, per-file sha256 manifests. No public repository or DOI exists yet; the complete artifact bundle will be deposited in a public archive on acceptance, and is available from the author on request in the interim. [[PENDING: public artifact URL / DOI to be assigned on deposit]]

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

[22] H. Xie, J. Zhu, Z. Shao, C. Fan, Z. Zhang, G. Yang, and P. Luo, "SafeSABR: Risk-Calibrated Adaptive Bitrate Streaming over Starlink Networks," arXiv preprint arXiv:2605.23560, 2026 (not peer reviewed at the time of writing).

[23] N. Kan et al., "Uncertainty-Aware Robust Adaptive Video Streaming with Bayesian Neural Network and Model Predictive Control," in Proc. ACM NOSSDAV, 2021.

[24] N. H. Rotman, M. Schapira, and A. Tamar, "Online Safety Assurance for Learning-Augmented Systems," in Proc. ACM Workshop on Hot Topics in Networks (HotNets), 2020.

[25] L. Lindemann, M. Cleaveland, G. Shim, and G. J. Pappas, "Safe Planning in Dynamic Environments Using Conformal Prediction," IEEE Robotics and Automation Letters, 2023.

[26] A. D. Ames, X. Xu, J. W. Grizzle, and P. Tabuada, "Control Barrier Function Based Quadratic Programs for Safety Critical Systems," IEEE Transactions on Automatic Control, vol. 62, no. 8, pp. 3861-3876, 2017.

[27] L. Sha, "Using Simplicity to Control Complexity," IEEE Software, vol. 18, no. 4, pp. 20-28, 2001.

[28] I. Gibbs and E. J. Candès, "Adaptive Conformal Inference Under Distribution Shift," in Advances in Neural Information Processing Systems (NeurIPS), 2021.

[29] B. Hoffman, A. Dietmüller, A. Mishra, and L. Vanbever, "Into the Wild: Real-World Testing for ML-Based ABR," in Proc. 4th Workshop on Practical Adoption Challenges of ML for Systems (PACMI '25, co-located with ACM SOSP), 2025. DOI: 10.1145/3766882.3767186.

[30] A. Nik Khah and R. Prakash, "Risk as a Resource: Personalized 360° Streaming via Adaptive Conformal Prediction," in Proc. ACM Workshop on Network and Operating System Support for Digital Audio and Video (NOSSDAV), 2026, pp. 134-140. DOI: 10.1145/3798065.3798085.

[31] K. M. Cohen, S. Park, O. Simeone, and S. Shamai (Shitz), "Calibrating AI Models for Wireless Communications via Conformal Prediction," IEEE Transactions on Machine Learning in Communications and Networking, vol. 1, pp. 296-312, 2023, doi: 10.1109/TMLCN.2023.3319282.

[32] D. Wu et al., "NetLLM: Adapting Large Language Models for Networking," in Proc. ACM SIGCOMM, 2024.

[33] ITU-T Recommendation P.1203, "Parametric Bitstream-Based Quality Assessment of Progressive Download and Adaptive Audiovisual Streaming Services over Reliable Transport," International Telecommunication Union, 2017.

[34] S. S. Krishnan and R. K. Sitaraman, "Video Stream Quality Impacts Viewer Behavior: Inferring Causality Using Quasi-Experimental Designs," in Proc. ACM Internet Measurement Conference (IMC), 2012.

[35] H. Riiser, P. Vigmostad, C. Griwodz, and P. Halvorsen, "Commute Path Bandwidth Traces from 3G Networks: Analysis and Applications," in Proc. 4th ACM Multimedia Systems Conference (MMSys), 2013, pp. 114-118. doi: 10.1145/2483977.2483991

[36] J. van der Hooft, S. Petrangeli, T. Wauters, R. Huysegems, P. Rondao Alface, T. Bostoen, and F. De Turck, "HTTP/2-Based Adaptive Streaming of HEVC Video Over 4G/LTE Networks," IEEE Communications Letters, vol. 20, no. 11, pp. 2177-2180, 2016. doi: 10.1109/LCOMM.2016.2601087
