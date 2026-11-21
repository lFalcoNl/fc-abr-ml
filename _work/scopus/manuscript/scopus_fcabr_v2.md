<!-- ============================================================================
CONSOLIDATED SCOPUS MANUSCRIPT - FC-ABR - v2 (2026-07-23)
Supersedes _work/scopus/manuscript/scopus_draft_v1.md (which predates FC-ABR).
Centered on the feasibility-certified controller (FC-ABR) and its sim-to-real
characterization. Every number is sourced from on-disk evidence; the evidence file
is named in an HTML comment near the claim. No number is invented or inflated.
Project style: no em dash and no en dash (comma / colon / parentheses / "to" for ranges).
Honesty rule (whole project): FC-ABR does NOT win the browser mean-QoE race; it is
stall-optimal but its mean QoE is below Pensieve and below advanced_full. Stated as such.
============================================================================ -->

# Machine Learning-Based Adaptive Bitrate Control for QoE-Aware Delivery of Streaming Services in Cloud Environments

**Makohon P. I.**

[[PENDING: affiliation, ORCID, e-mail]]

**Keywords:** adaptive bitrate streaming; quality of experience; conformal prediction; stall-freedom guarantee; imitation learning; HTTP adaptive streaming; cloud video delivery; Pensieve; service-level objective; oracle regret

---

## Abstract

*Working extended abstract. The 175-word submission abstract is on the title pages of both v3 twins and in the IJC checklist.*

Learned adaptive-bitrate (ABR) controllers, from Pensieve onward, buy quality by tolerating occasional rebuffering, and they are usually judged by a mean quality-of-experience (QoE) number that rewards that trade. We ask a different question: can a learned ABR controller carry a formal, online stall-freedom guarantee, and if so, what does the guarantee cost? We answer it with FC-ABR (feasibility-certified adaptive bitrate control), a controller that at every segment computes a certified-safe set of ladder rungs by a buffer-reachability recursion over a lower confidence bound (LCB) on channel throughput, and plays the highest-quality rung inside that set. We prove a lemma reducing stall-freedom to LCB coverage (a certified rung cannot stall as long as the realized throughput stays at or above its LCB), and we make the LCB a precursor-aware conformalized quantile regressor over causal cross-layer telemetry (queue delay, RTT, loss, cross-traffic, jitter), which anticipates bandwidth cliffs that a throughput-only bound cannot. The result is a three-part, deliberately honest contribution. First, in a segment-level simulator, at the project's primary rebuffering weight mu = R_max, FC-ABR beats a from-scratch trained Pensieve jointly on the two axes that matter here, mean QoE and rebuffering: higher mean QoE (4.567 vs 4.301, measured at mu = 16) at roughly one third of the rebuffering (0.74 s vs 2.26 s). This is a joint (mean QoE, rebuffering) improvement, not an all-axes domination (FC-ABR delivers slightly less raw bitrate, 6.12 vs 6.54 Mb/s), and the cross-layer precursor is worth +0.5 to +0.6 QoE over a throughput-only LCB at identical safety. An audit-driven from-scratch rebuild then strengthens the simulator result to complete-roster statistical significance: with the LCB upgraded to a trained multi-quantile head conformalized online and an imitation-trained selector inside the certified set (five training seeds, deployment selected on validation only), the rebuilt controller is significantly best against all six baselines at mu = R_max after multiple-comparison correction (every adjusted p at most 0.0004), including both learned paradigms: a fairly in-substrate-trained Pensieve (+0.685, beaten in 9 of 10 scenarios and at every rebuffering weight from 4.3 to 30) and a Comyco-style imitation baseline (+6.801) whose unconstrained clairvoyant-imitation is the exact counterpart of FC-ABR's own training signal, so that gap directly measures the certificate's contribution. The rebuilt controller is first at BOTH reported weights (4.726 at mu = 16 and 5.016 at mu = 4.3), holds the lowest rebuffering in the field, is paired-positive against every baseline at every weight in the mu sweep, and significantly beats the certificate-only ablation, with the direction replicating at all five training seeds. We then read the same result against achievability rather than only against the roster: on identical episodes a clairvoyant true-future planner scores 5.179, so the rebuilt controller's regret is 0.453, which is 2.5 times below the trained Pensieve's regret (1.138) and 3.0 times below RobustMPC's (1.361); the controller captures 60 to 98 percent of every baseline's physically winnable gap, and the residual per-scenario cells are oracle-thin (even clairvoyance gains at most +0.10 to +0.77 there). The certificate's deployed probabilistic engine passes a held-out calibration audit (measured coverage 0.836 at the 0.80 target), while an auxiliary learned stall-risk head fails its reliability audit (Brier 0.131 against a 0.044 climatology) and is excluded from the deployed rule by validation itself; we report that reliability curve as a negative finding. Second, ported faithfully into a real Chromium / HLS.js browser testbed and evaluated on reserved held-out seeds {13, 37, 71, 91}, FC-ABR is the single most stall-free controller of six (mean 0.64 s of rebuffering, material stalls in 1 of 10 scenarios, versus Pensieve's 11.52 s and 9 of 10, an 18-fold reduction), yet its mean QoE at mu = R_max (3.88) sits below both the aggressive stall-trading Pensieve (5.12) and the heuristic LSTM controller advanced_full (4.17): FC-ABR does not win the mean-QoE race, and we say so. Third, we analyze the gap: real transport-timing variance forces the browser certificate to be far more conservative than the simulator one (delivered bitrate falls from 94% to 53% of Pensieve's), so the same guarantee that nets a QoE win in the modeled channel becomes a quality-safety trade a mean-QoE metric does not reward, a controlled instance of the simulator-bias thesis of Puffer and CausalSim. We support these results with a reproducible no-host-mount testbed, a competent trained-Pensieve baseline (a pre-declared convergence gate, +30.0% over the strongest self-tuned classic), exact clairvoyant dynamic-programming feasibility bounds cross-validated by in-browser replay, and a safety-layer ablation showing that hand-specified gates carry 98.5% of a comparable controller's rebuffering result. To pre-empt the metric-shopping objection, we sweep the rebuffering weight over its whole range and show the advantage over the trained Pensieve is robust (it holds for every weight from about mu = 11 upward in simulation and mu = 30 upward in the browser), and on a multi-axis scorecard (formal guarantee, stall safety, operator-tunable SLO tiers, cloud egress) FC-ABR is the only one of the six controllers that is stall-optimal, SLO-tunable, and egress-efficient at once while carrying a stated guarantee. The value of FC-ABR is the formal guarantee, the simulator QoE-and-rebuffering result, and the quantified sim-to-real characterization, not a headline QoE win.

<!-- EVIDENCE: browser held-out means (3.88/5.12/4.17, stalls 0.64/11.52/0.65, 1-of-10 vs 9-of-10, bitrate 3.38/6.43) - _work/fcabr/browser/calib2/score_heldout.json (computed over 10 traces, mu_primary=16); sim frontier + crossover - _work/fcabr/poc2_results.json + _work/fcabr/poc2_precursor_findings.md; ablation 98.5% - _work/scopus/ablation/ablation_findings.md; Pensieve gate +30.0% - _work/scopus/pensieve/REPORT.md; DP bounds - _work/new_paper_draft.md -->

---

## 1. Introduction

Adaptive-bitrate (ABR) control decides, one segment at a time, which quality rung of an encoded bitrate ladder a video player fetches, trading picture quality against the risk of a rebuffering stall. It is the client-side control loop of essentially all HTTP video delivery. In a cloud-served pipeline it is the one decision delegated to the client edge: a cloud origin and its content-delivery network produce, store, and fan out the encoded ladder and manifest, while only the player observes the instantaneous last-mile channel and must choose the rung. Improving that client-edge decision improves the QoE of a cloud-delivered service without touching the cloud back end, which is the concrete and bounded sense in which this work contributes to deploying information services in cloud environments (Section 2.5 states the boundary explicitly).

Learned ABR controllers are usually justified by scenario tables in which the learned policy beats classical heuristics on a mean-QoE metric. That framing hides a structural tension that this paper puts at the center. A single-policy controller with a fixed aggressiveness cannot be both aggressive on benign links (where grabbing the top rung is correct) and stall-free on bandwidth cliffs (where any over-commitment drains the buffer to zero). This project established that mutual exclusion empirically across many attempts (a safety-layer ablation over 80 sessions, repeated surgical controller edits, and three retrains, all reaching the same ceiling). A trained Pensieve resolves the tension in one direction: it is aggressive everywhere and accepts the stalls that follow. The question we pursue is whether the tension can instead be dissolved by construction, with a controller that is aggressive exactly when it can prove that aggression is safe.

<!-- EVIDENCE: single-policy mutual-exclusion ceiling - _work/FC_ABR_PLAN.md sec.1; ablation n=80 - _work/scopus/ablation/ablation_findings.md; retrain ceiling - _work/new_paper_draft.md sec.7 -->

FC-ABR is that controller. At each segment it computes, from a lower confidence bound (LCB) on channel throughput and the current buffer level, the set of ladder rungs whose worst-case buffer trajectory is provably nonnegative over a horizon; it then plays the highest-quality rung in that certified set. Aggression on benign links follows because the certified set includes the top rung when the channel can carry it; stall-freedom on cliffs follows by construction because the certificate refuses any rung it cannot prove safe. The guarantee is conditional (it holds while the realized throughput stays at or above the LCB), which turns the entire problem into calibrating a fade-aware throughput lower bound, and that is where a learned, cross-layer, conformalized predictor earns its place.

We were disciplined about not overselling this. The mechanism is genuinely new as a structure (an online buffer-reachability certificate over a calibrated LCB, wrapping a greedy quality selection), but the honest scientific finding is two-sided and metric-dependent. In the simulator, at the project's primary rebuffering weight, the certificate wins outright. In a real browser, it does not: the certificate holds and makes FC-ABR the most stall-free controller we measured, but the conservatism that real transport timing demands costs enough bitrate that the mean-QoE metric ranks the stall-trading Pensieve above it. Both halves are results, and reporting only the first would be exactly the kind of simulator-flattered claim the field (Puffer, CausalSim) has learned to distrust.

A second framing choice runs through the paper: we judge every controller, ours included, against the scenario's achievability ceiling rather than only against each other. A leaderboard delta conflates two quantities, how much improvement a scenario physically offers and how much of that offer a controller collects; regret against a clairvoyant true-future planner on identical episodes separates the two. This reading does two jobs a leaderboard cannot (Section 5.7): it shows the rebuilt controller collects most of what was physically collectible (60 to 98 percent of every baseline's oracle gap, with 2.5 to 3.0 times less regret than the strongest learned and classical baselines), and it proves the few residual per-scenario losses are oracle-thin, cells where even clairvoyance moves at most +0.10 to +0.77, so no causal policy can harvest much there.

**Contributions.** We make seven, and we state each at its true, bounded strength.

1. **The FC-ABR mechanism (Section 3).** An online, per-segment buffer-reachability stall-freedom certificate over a throughput LCB, with a lemma that reduces the stall-freedom guarantee to LCB coverage; a precursor-aware conformalized quantile-regression LCB over causal cross-layer telemetry that anticipates cliffs a throughput-only bound cannot; and greedy highest-quality selection within the certified set. We are precise about what is learned: in the first-generation configuration (the one deployed to the browser), the single learned, calibrated object is the conformal LCB (it defines the safe set), and selection inside the set is a plain greedy highest-rung rule, not a learned selector (Section 3.4); the rebuilt v2 system of contribution 6 then adds a trained selector confined to the same certificate. This is a new composition, not a new learning algorithm, and Section 2 names every predecessor.

2. **A simulator QoE-and-rebuffering result over a trained Pensieve (Section 5).** At the primary weight mu = R_max, FC-ABR achieves both higher mean QoE than a from-scratch trained Pensieve and roughly one third of the rebuffering, in byte-identical episodes, on held-out seeds (a joint improvement on the (mean QoE, rebuffering) plane, not an all-axes domination: raw bitrate is slightly lower, 6.12 vs 6.54 Mb/s). The cross-layer precursor is the material ingredient: it lifts QoE by +0.5 to +0.6 at identical certificate safety over a throughput-only LCB.

3. **An honest sim-to-real characterization in a real browser (Sections 6 and 7).** On reserved held-out seeds, FC-ABR is the most stall-free of six controllers (18-fold less rebuffering than Pensieve) but its mean QoE is below Pensieve and below the heuristic advanced_full. We quantify why: real transport-timing variance forces a conservative certificate whose delivered bitrate is 53% of Pensieve's (versus 94% in simulation), so the guarantee becomes a quality-safety trade the mean metric does not reward.

4. **A reproducible testbed and a competent trained learned baseline (Section 4).** A self-contained, no-host-mount browser-in-the-loop testbed, and a from-scratch Pensieve (Mao et al. policy class, not the released weights) that clears a pre-declared convergence gate at +30.0% over the strongest self-tuned classic, so the learned comparison is not a strawman.

5. **Exact feasibility bounds and a safety-layer ablation (Sections 4.4 and 8).** An exact clairvoyant dynamic-programming (DP) upper bound with a certified numerical bracket, cross-validated for realizability by replaying the optimal schedule in the real player (certify-then-replay), which independently quantifies how much of a scenario's ceiling client-edge control can reach; and an ablation showing that a comparable controller's rebuffering result is 98.5% carried by hand-specified gates, which motivates replacing them with the FC-ABR certificate and justifies mu = R_max as the primary weight.

6. **An audit-driven rebuilt system whose learned components are statistically significantly best against a complete roster (Sections 5.4 to 5.6).** A from-scratch, typed, tested re-implementation with a phase-aware certificate, a trained lower-quantile LCB conformalized online by the standard split-conformal form, and an imitation-trained selector inside the certified set. On a frozen 80-session held-out protocol the deployed v2.2 model (five training seeds, multi-quantile bound, deployment selected on validation) is significantly best against all six baselines at mu = R_max (every adjusted p at most 0.0004) and first at the sensitivity weight too, including BOTH learned paradigms: a fairly trained in-substrate Pensieve (+0.685, beaten in 9 of 10 scenarios and at every mu from 4.3 to 30) and a Comyco-style imitation baseline (+6.801, adjusted p < 1e-4) whose unconstrained clairvoyant-imitation makes it the exact counterpart of FC-ABR's own training signal, so that gap directly measures the certificate's contribution. It also inverts the ablation of Section 8: the learned layer now significantly beats the same certificate with greedy selection (+1.442, adjusted p < 1e-4), while safety remains structural.

7. **An achievability-ceiling reading of the result, and a calibration audit of the mechanism (Section 5.7).** Every controller, ours included, is scored by its regret against a clairvoyant true-future planner on identical episodes, and the deployed controller is credited only with the share of each baseline's physically winnable gap it captures: 60 to 98 percent, with 2.5 to 3.0 times less regret than the strongest learned and classical baselines, and the residual per-scenario losses are bounded as oracle-thin. The certificate's deployed probabilistic engine passes a direct held-out calibration audit (measured coverage 0.836 at the 0.80 target), while the auxiliary learned stall-risk head fails its reliability audit and was excluded from the deployed rule by validation itself; the failed curve is reported as a negative finding, not omitted.

**A structural property, stated as a contribution, not a caveat: non-overfittability of the deployed first-generation controller.** The FC-ABR configuration evaluated in the browser (Sections 6 and 7) carries no trained policy parameters beyond the frozen LCB. The certificate is a deterministic reachability computation, and in-set selection is greedy, so there is no policy network, no learned selector, and no tunable action head that could be fitted (even implicitly, through repeated suite exposure) to the evaluation seeds. The only learned object, the conformal LCB, is frozen on training seeds {7, 42, 123} before any held-out evaluation and is never refit. By construction, therefore, this configuration cannot overfit the eval seeds, a property no policy-gradient controller (Pensieve) and no months-tuned heuristic stack (advanced_full, Section 8) can claim. The rebuilt v2 system (Section 5.4) deliberately trades part of this property for performance: it adds an imitation-trained in-set selector, whose safety remains structural (no selector output can leave the certified set) and whose every fitted quantity, including the training seed itself, is selected on validation seeds only, with the held-out evaluation run under a frozen pre-declared protocol. This dovetails with the cloud-services framing: the controller is a certifiable, SLO-configurable client-edge component whose guarantee is a property of its structure, not of a fitted parameter vector.

We state up front what we do not claim. FC-ABR is not the best controller by mean QoE in the browser; it is the most stall-free. There is no new learning algorithm. The strongest defensible claims are the formal guarantee, the simulator QoE-and-rebuffering result, and the quantified sim-to-real gap, not "beats state of the art."

---

## 2. Related Work and Honest Positioning

### 2.1 Model-based, buffer-based, and rate-based control

Yin et al. [1] formulated ABR as model-predictive control (MPC) over a linear QoE objective that sums bitrate utility, a rebuffering penalty, and a smoothness penalty, and proposed setting the rebuffering weight to mu = R_max (the maximum ladder bitrate); RobustMPC hedges the throughput forecast with a confidence discount. This is the QoE family and the primary weight we adopt. BOLA [3] derives a buffer-level Lyapunov controller that is provably near-optimal for a utility objective and reported being within 84% to 95% of the offline optimum, a reminder that the offline optimum is the field's standard ceiling line. BBA [4] is the canonical buffer-based rule, and rate-based EWMA control is the simplest baseline. Our classical roster (EWMA, BOLA with cross-layer telemetry, RobustMPC) follows a fixed-roster, identical-player, identical-trace fairness protocol. Bentaleb et al. [19] survey the space.

RobustMPC is the closest classical relative of FC-ABR: both hedge against throughput uncertainty. The differences are structural. RobustMPC selects a single rung by optimizing QoE under a point throughput discount; FC-ABR computes a certified set of safe rungs at a stated confidence level delta by a buffer-reachability argument and then optimizes quality only inside that set. RobustMPC has no stall guarantee and no certified safe set to optimize quality within; FC-ABR has both (the guarantee, and greedy quality maximization confined to the certified set). FESTIVE [20] and Oboe [5] (which auto-tunes controller parameters per network state) are adjacent tuning-centric approaches.

### 2.2 Learned ABR and its predecessors of our ingredients

Pensieve [2] trained a reinforcement-learning policy in a segment-level simulator and reported gains over MPC and BOLA, establishing learned ABR as a policy class; we compare against a faithful from-scratch re-implementation of it (Section 4.2). Comyco [7] imitates an offline instant-solver (an N-step lookahead over a virtual player), so a DP-style optimum already drives a shipped learned policy, which is directly relevant to our DP feasibility bound (Section 4.4). Puffer / Fugu (Yan et al. [6]) showed with a year-scale real-world deployment that in-situ learned control beats simulator-trained policies and that simulator results often fail to transfer to the wild; our sim-to-real finding (Section 7) is a controlled, single-testbed instance of that lesson. MERINA [11] (meta-reinforcement learning) and Genet [12] (automatic curriculum) are state-of-the-art efforts to improve exactly the cross-network generalization that remains hard for learned ABR. CS2P [13] contributes data-driven throughput prediction.

We claim no new mechanism and we name the predecessor of each FC-ABR ingredient explicitly, following an adversarial prior-art audit of this project.

<!-- EVIDENCE: prior-art mapping - _work/audit_full_20260715/E_novelty_priorart.md -->

- **The precursor-aware LCB** descends from cross-layer ABR. piStream [8] and CQIC [9] pioneered feeding lower-layer signals to ABR to anticipate collapse, but they read radio / physical-layer indicators (LTE CQI, resource utilization) that require SDR or radio access; more recently, cross-layer ABR over QUIC [21] shared transport-layer state across the QUIC / DASH boundary with the ABR controller, still short of a calibrated stall-freedom bound. Our precursor is a transport / application-observable construction (queue delay, jitter, loss, RTT trend, cross-traffic) computable in a browser, and its novelty is only in that specific, deployable feature set plus its conformal calibration, not in the idea of cross-layer anticipation. CS2P [13] and Fugu's transmission-time predictor [6] are the throughput-prediction lineage.
- **The conformal calibration** is Conformalized Quantile Regression (Romano et al. [14]) with a one-sided lower offset, itself grounded in conformal prediction [15]. Applying it to an ABR throughput lower bound is, to our knowledge, uncommon, but the method is standard.
- **The buffer-reachability certificate and the "quality within a safe set" structure** are an instance of safe reinforcement learning via shielding / action masking (Alshiekh et al. [16]; survey García and Fernández [17]), where a runtime layer restricts a learned policy to a safe action set. The novelty relative to a fixed shield is that our safe set is computed online from a probabilistic throughput bound by an explicit reachability argument with a confidence level, rather than being a precomputed automaton. Relative to a prior hand-specified safety layer in this project (Section 8), the certificate replaces bespoke gates with a principled online computation.
- **The offline-optimal DP as a ceiling** is textbook [1], [3], and Comyco [7] already uses a DP-style optimum as a teacher. What is fresh in Section 4.4 is the certify-then-replay realizability check, not the DP.

### 2.3 Simulator bias and the sim-to-real gap

CausalSim [10] (NSDI 2023) formalizes the failure our Section 7 measures: trace-driven simulators are biased, and replaying an intervention in simulation over-states its real performance. Our sim-to-real finding is a concrete, quantified instance, obtained by porting the same controller into a real player rather than by a causal-estimation framework. Puffer [6] is the empirical precedent for the same lesson at deployment scale.

### 2.4 Conformal methods in networking and runtime safety

FC-ABR sits at the intersection of three lines a reviewer will expect us to engage: conformal prediction for calibrated uncertainty, runtime safety architectures, and their nascent use in networking.

**Conformal prediction, from generic to networked.** Conformalized quantile regression [14] gives distribution-free finite-sample coverage under exchangeability; Gibbs and Candes [28] relax exchangeability to online adaptive coverage under distribution shift, the natural extension if FC-ABR's fixed-offset head is later made online (we deliberately keep the deployed head fixed-offset split-conformal so the per-session guarantee stays finite-sample, Section 3.5). Simeone and colleagues [31] brought conformal calibration to wireless AI (demodulation, channel prediction) with the same formal-coverage motivation; ours is the ABR-throughput instantiation. In video specifically, the closest contemporary is NOSSDAV 2026 "Risk as a Resource" [30], which ships an online conformal risk budget for 360-degree viewport prediction: a risk dial, but for the viewport task, not for a stall-freedom certificate on the bitrate decision. FC-ABR's dial (Section 3.5 corollary) prices stall risk on the rung decision itself.

**Runtime safety architectures.** Constraining a learned policy to a certified-safe action set is the shielding / action-masking pattern [16], [17]; its control-theoretic instances are control barrier functions solved as a quadratic program [26] and the Simplex runtime-assurance architecture [27], in which a verified backup guards an unverified high-performance controller. Conformal prediction has recently been fused with these for safe control: Lindemann, Cleaveland, Shim, and Pappas [25] plan with conformal prediction regions valid at a user-chosen probability. FC-ABR is the ABR-domain member of this family: the backup is the reachability certificate, the confidence is the conformal delta, and the safe set is computed online rather than precompiled.

**Safe learned ABR, and the closest foil.** In networking, the HotNets 2020 online-safety-assurance work [24] wraps a learned video-streaming policy (Pensieve) with a runtime uncertainty check that falls back to a heuristic when the policy is out of distribution: the same protective instinct, but a fallback trigger, not a coverage-guaranteed reachability certificate, and with no tunable stall-probability budget. The most direct foil is SafeSABR (2026) [22], which also targets safe ABR with a runtime safety auditor over a learned CVaR-PPO policy and a throughput-lower-bound estimate. SafeSABR validates the problem we attack (it too cuts severe-stall sessions at a small QoE cost), but it reports no distribution-free coverage guarantee, no formal reachability certificate, and no real-client (browser) evaluation, and its auditor is welded to its own policy. FC-ABR's delta over it is exactly those four: a stated finite-sample coverage level, an explicit buffer-reachability lemma, a policy-agnostic safe set, and a real-browser measured cost. BayesMPC [23] is the uncertainty-aware relative on the model-based side (a Bayesian-neural-network throughput distribution feeding MPC), but its uncertainty is a learned posterior without a distribution-free coverage guarantee and without a stall-freedom certificate.

**Why runtime certificates, not more training.** The generalization line (MERINA [11], Genet [12]) answers distribution shift by training harder: meta-learning across networks, or auto-generating a curriculum. This project's own retrain experiments reached a ceiling by that route (Section 8). FC-ABR answers the same shift differently and complementarily: it does not try to predict every network, it refuses to over-commit whenever the calibrated lower bound cannot prove safety, so the guarantee holds on networks never trained on (subject to exchangeability). LLM-for-networking approaches such as NetLLM [32] are orthogonal, a capability axis rather than a safety guarantee. The sim-to-real gap that motivates all of this was made a headline by Puffer [6] and, most recently, by "Into the Wild" [29], which shows that lab and single-region testing both fail to predict real deployment and calls for root-cause attribution; Section 7 supplies a mechanistic one for the certificate case.

### 2.5 The defensible delta, stated plainly

Ranked from most to least novel: (i) the FC-ABR mechanism as a composition (an online buffer-reachability certificate over a calibrated cross-layer LCB, constraining greedy quality selection), which is the paper's core and is a new structure even though each part has a predecessor; (ii) the sim-to-real characterization of what a hard stall-freedom guarantee costs a learned ABR controller under real transport, quantified against a trained Pensieve; (iii) the certify-then-replay feasibility check; (iv) the reproducible testbed and trained baseline (rigor, not novelty; Puffer set the real-world bar). We do not claim a new learning algorithm, and we do not claim a mean-QoE win. The cloud framing is bounded: FC-ABR is the client-edge rung-selection component of a cloud video pipeline, and the evaluation artifact is a cloud-deployable container; we do not model or optimize origin placement, CDN-node selection, autoscaling, or transcoding cost, and we do not overstate the tie.

---

## 3. The FC-ABR Mechanism

FC-ABR has three parts: a buffer-reachability stall-freedom certificate (Section 3.1) with a supporting lemma (Section 3.2), a precursor-aware conformalized LCB that feeds the certificate a fade-anticipating throughput lower bound (Section 3.3), and greedy quality-maximizing selection within the certified set (Section 3.4).

<!-- EVIDENCE: full mechanism - _work/fcabr/browser/PROVENANCE.md sec.1; certificate + lemma - _work/fcabr/certificate.py, precursor_certificate.py; LCB - _work/fcabr/precursor_lcb.py; plan/novelty - _work/FC_ABR_PLAN.md sec.2-3 -->

### 3.1 The buffer-reachability certificate

Let the ladder have rungs r in {0, ..., 7} with real per-segment sizes size_bits(r, n) (the actual variable-bitrate HLS byte sizes, not a nominal constant-bitrate approximation), segment duration seg = 4.004 s, and buffer cap b_max = 15 s. Given the current buffer level b0, a lower confidence bound bw_lcb on channel goodput, and a conservative upper bound rtt_ub on round-trip latency, define the worst-case download time of rung r for the n-th future segment as

    dl(r, n) = size_bits(r, n) / bw_lcb + rtt_ub

<!-- OMML:eq_dl REPLACES_PREV -->

and roll the worst-case buffer trajectory forward over a horizon H:

    b_{n+1} = min( b_max, max(0, b_n - dl(r, n)) + seg ),   b_0 = b0.

<!-- OMML:eq_recursion REPLACES_PREV -->

A rung r is **certified-safe** if and only if dl(r, n) <= b_n for every n in {0, ..., H-1}, that is, if under the pessimistic throughput bound the worst-case download never exceeds the buffer available when it starts. FC-ABR plays the highest certified-safe rung, subject to a smoothness up-cap max_up on the number of rungs it may climb in one step; down-shifts are never capped, so a shrinking certificate is obeyed immediately. At cold start, when bw_lcb is undefined, only rung 0 is certified, which matches a conservative startup.

The horizon H and the confidence level delta (through the LCB) are the two knobs that trade guarantee depth for bitrate: larger H requires safety further into the future and lowers the certified rung; smaller delta demands a tighter (lower) bound and does the same. They are pure risk dials, not retrained parameters.

### 3.2 Lemma: a certified rung cannot stall while true throughput stays at or above its LCB

**Lemma.** Fix a segment and a rung r certified-safe under (b0, bw_lcb, rtt_ub) over horizon H. Suppose that over the next H segments the realized channel goodput g_n satisfies g_n >= bw_lcb and the realized latency is at most rtt_ub. Then the realized buffer trajectory stays nonnegative for all n in {0, ..., H}, that is, the player does not stall on those segments.

**Proof sketch.** The realized download time dl_real(r, n) = size_bits(r, n) / g_n + rtt_real <= size_bits(r, n) / bw_lcb + rtt_ub = dl(r, n), because g_n >= bw_lcb and rtt_real <= rtt_ub. The buffer recursion b_{n+1} = min(b_max, max(0, b_n - dl) + seg) is monotone nondecreasing in (minus dl); hence a smaller realized download time yields a realized buffer at least as large as the certified worst-case buffer at every step. The certificate guarantees the worst-case buffer never requires a download exceeding the available buffer (dl(r, n) <= b_n for all n), so the realized buffer never drains to a stall. QED.

The lemma is the point of the construction: it reduces the stall-freedom guarantee to a single condition, that the realized throughput does not fall below its LCB over the horizon (LCB coverage). Everything else (the reachability recursion, the real chunk sizes, the RTT upper bound) is exact bookkeeping. The guarantee is therefore only as good as the LCB is a genuine lower bound, which is why a naive trailing-quantile LCB is insufficient and a calibrated, fade-aware LCB is essential.

<!-- EVIDENCE: lemma + unit test PASS - _work/fcabr/certificate.py (self-test), poc_findings.md sec.4 ("buffer-reachability certificate is correct"); RTT-explicit extension - _work/fcabr/precursor_certificate.py -->

### 3.3 The precursor-aware conformalized LCB

A proof-of-concept established the failure mode of a throughput-only LCB directly: a trailing empirical quantile of recent throughput lags a sharp fade, because the window stays high for several segments after the channel collapses (for example, on an evening-congestion trace the raw bandwidth falls 13 to 2.5 Mb/s in one sample while an 8-sample 0.1-quantile still reads about 8 Mb/s), so the certificate admits a rung the link can no longer carry and stalls; and forcing coverage up by globally shrinking the bound crushes the delivered bitrate to about 3 Mb/s. A trailing quantile is simultaneously too loose on drops and too tight on recoveries, and its coverage never exceeded about 0.80 against a 0.90 target. The certificate adds structure, not information; the information has to come from a better predictor.

<!-- EVIDENCE: LCB-lag mechanism + coverage ceiling 0.80 - _work/fcabr/poc_findings.md sec.3 -->

FC-ABR therefore feeds the certificate a **precursor-aware conformalized quantile-regression LCB**. The predictor is a small multilayer perceptron (26 inputs to 64 to 64 to 1, ReLU) over causal cross-layer features, all measured on already-downloaded segments so that no future information leaks:

- a throughput tier (9 features): last / mean / min / max / standard deviation, velocity, acceleration, a short-window slope, and deviation from a slow baseline; and
- a cross-layer tier (17 features): RTT, queue delay, packet loss, cross-traffic share, and jitter, each as a level, a first difference, and a slope.

The network is trained with the pinball (quantile) loss at level alpha = delta to predict the delta-lower quantile of the minimum effective goodput over the next H segments, exactly the quantity the certificate needs a lower bound on. It is then conformalized with a one-sided lower Conformalized Quantile Regression offset [14]: Q = quantile_{(1-delta)(n+1)/n} of (q_hat(x_i) - y_i) on a held-out calibration set, giving the distribution-free marginal coverage P(y >= q_hat(x) - Q) >= 1 - delta under exchangeability. The online bound is lcb(x) = q_hat(x) - Q, floored at zero. Because delta can be retargeted from a single trained head by recomputing Q, it is a pure risk dial.

<!-- OMML:eq_cqr -->

<!-- EVIDENCE: predictor architecture, CQR, features - _work/fcabr/poc2_precursor_findings.md sec.2; _work/fcabr/browser/PROVENANCE.md sec.1-2 -->

The cross-layer tier is causal because bufferbloat announces a fade: as a queue fills, RTT and queue delay inflate before throughput collapses. On an evening-congestion trace the queue delay ramps 42 to 180 ms, RTT 74 to 274 ms, cross-traffic share 0.17 to 0.69, and jitter 29 to 104 ms over roughly 11 s before the raw bandwidth cliffs (9573 to 4155 kb/s). Every cliff scenario in the suite carries this bufferbloat signature (measured lead at the drops: RTT +23 to +57 ms, queue +5 to +34 ms), while the two easy scenarios have zero drops and flat precursors. The precursor LCB reads the saturated queue and drops the bound ahead of the fade; the throughput-only LCB does not. Section 5.2 quantifies the resulting QoE gain.

<!-- EVIDENCE: bufferbloat precursor 42->180ms etc. - _work/fcabr/poc2_precursor_findings.md sec.1 -->

### 3.4 Greedy quality within the certified set (the learned object is the LCB)

Within the certified set the objective is simply the highest-quality rung, subject to the up-cap max_up. This is the "learned quality selector under a safe envelope" structure: the learned component (the conformal LCB) determines the safe set, and quality maximization inside it is a bounded action. The design deliberately moves the learning from an unconstrained argmax plus a stack of hand gates (the prior generation, Section 8) to a cleaner target: calibrate a fade-aware throughput lower bound, then act greedily for quality within the certificate. The reachability certificate turns the LCB's confidence level delta into an interpretable operating knob rather than an opaque policy parameter.

The operating point used as the browser default was frozen on simulator training seeds before any browser evaluation: horizon H = 1, delta in {0.2, 0.3}, max_up = 7 (the aggressive frontier end), which the simulator selected as the best quality-safety trade (Section 5). A hard-guarantee end (H = 5, delta = 0.2, max_up = 3) drives mid-play violations to zero at lower bitrate and is reported alongside.

**Greedy selection is optimal within this certificate's set, not merely simpler.** We tested whether a learned selector could beat the greedy rule inside the safe set, training a small constrained selector (hard-masked to the certified rungs, so safety is untouched) to imitate the clairvoyant dynamic-programming optimum projected onto the certified set. On held-out seeds it did not beat greedy-top. Decisively, the clairvoyant in-set optimum itself, given full future knowledge, does not beat greedy-top either (QoE at mu = 16 of 3.775 versus greedy 3.937 on the held-out seed, at identical rebuffering). The reason is structural: when the deployed LCB is conservative enough that certified rungs almost never stall in realization, every rung in the safe set already satisfies the safety constraint, so the top certified rung dominates on quality at zero safety cost, and banking buffer inside the set only sheds bitrate. Greedy-top is therefore the in-set QoE optimum for this configuration, and keeping selection non-learned costs nothing here. The scope of this argument matters, and Section 5.4 supplies its complement: the tighter the bound, the more selection inside the set is worth. A sharper LCB (the v2 trained quantile bound) certifies larger sets whose top rungs carry real residual risk at the working confidence level, and there an in-set selector, distilled from a lookahead teacher, earns a significant improvement. The two findings are consistent: in-set selection is worthless exactly when the certificate is loose, and valuable exactly when it is tight.

<!-- EVIDENCE: frozen operating point + hard-guarantee end - _work/fcabr/poc2_results.json (headline_cfg, guarantee_cfg); _work/fcabr/browser/PROVENANCE.md sec.1. Greedy-optimality: constrained-selector KILL + clairvoyant-in-set diagnostic (greedy 3.937 vs clairvoyant 3.775 QoE@16, identical rebuffer, held-out 999) - _work/fcabr/analysis/u2_findings.md, u2_gate.json, u2_target_policy_diag.json; preregistration _work/preregistration/p11_constrained_selector.md -->

### 3.5 Theorem 1: a horizon-wide stall-probability budget, and the SLO dial

The lemma of Section 3.2 is deterministic: if the goodput premise (G), realized goodput at or above the LCB, and the RTT premise (R), realized RTT at or below the bound, both hold over the horizon, a certified rung cannot stall. Turning this into a probability bound needs one calibrated input and one honest concession.

**Assumption (exchangeability).** The CQR calibration residuals and the test-time residuals of the goodput predictor are exchangeable. This is the standing assumption of split-conformal CQR [14]. In closed loop the decision sequence is not i.i.d., so we state exchangeability as an explicit assumption and control it empirically (below) rather than claiming it holds; Gibbs and Candes adaptive conformal inference [28] is the route to relax it to online coverage, which we do not invoke because the deployed head is fixed-offset split-conformal, and that is what keeps the per-session budget finite-sample.

**Coverage covers the horizon.** Because the LCB is trained and CQR-calibrated on the minimum goodput over the next H segments, a single coverage event protects the whole horizon: P(not G) = P(min over n < H of g_n < bw_LCB) <= delta_thr, finite-sample and distribution-free under exchangeability. Applying the contrapositive of the lemma and the union bound gives the worst-case statement P(stall within H | r certified) <= delta_thr + P(not R).

> **Theorem 1 (deployed form).** Under exchangeability, for any certified rung r and horizon H,
>
>     P(stall within H | r certified) <= delta_thr + rho_rtt,

<!-- OMML:eq_budget REPLACES_PREV -->
>
> where delta_thr is the distribution-free split-conformal miscoverage of the horizon-minimum goodput LCB, and rho_rtt = P(not R) is an empirically measured quantity, not a guarantee.

**The honest RTT downgrade (pre-declared).** The clean two-term distribution-free bound delta_thr + delta_rtt does not compose, because the deployed RTT bound is a within-window running maximum of recent RTT samples, not an independently CQR-calibrated quantile, so P(not R) is not a controlled level. Per the pre-registration we publish the RTT half as measured, not guaranteed. The union-bound composition itself is valid (sub-additivity is unconditional and the lemma supplies the deterministic implication); only the second term's guarantee status is downgraded. The practical slack is large: the measured rho_rtt is about 0.40 in the browser (the running-max bound is exceeded one step ahead about 40% of the time), yet the measured P(stall | certified) is 0 on every cliff, because a harmful stall needs both premises to fail together and each RTT overshoot adds only tens of milliseconds to a single segment against a multi-second certified buffer, which the conservative goodput LCB absorbs.

**Corollary (the SLO dial).** delta_thr is set by the operator, not learned, and it is the only knob that moves the guarantee. Choosing delta_thr fixes the per-session, horizon-wide stall-probability budget: a smaller delta_thr widens the LCB, shrinks the certified set, lowers bitrate, and lowers the stall ceiling; a larger delta_thr does the reverse. FC-ABR is thus, to our knowledge, the first ABR controller to expose a tunable, distribution-free, horizon-wide stall-risk budget as an operator SLO dial (for example a premium tier delta = 0.05, a free tier delta = 0.3), with Theorem 1 as the guarantee attached to each tier.

**A soft rebuffer-budget generalization.** Stall-freedom (buffer never reaches zero) is the tau = 0 special case of a soft certificate that admits a rung iff its certified worst-case accumulated stall over the horizon is at most a budget tau. This generalizes the operator SLO from a stall probability to a (delta, tau) pair, confidence 1 - delta on a rebuffer-time budget tau, of which hard stall-freedom is tau = 0. On the held-out simulator seed the soft budget reclaims the LCB's built-in conservatism at no realized stall cost: at the hard-guarantee horizon H = 5 it lifts QoE at mu = 16 from 3.87 (tau = 0) to 3.96 (tau = 2 s) while the realized rebuffering stays fixed at 0.62 s, because the certified worst case rarely materializes. The gain is modest in the well-calibrated simulator; its larger headroom is the browser, where the LCB is deliberately over-deflated (Section 6.2). We report the (delta, tau) dial as a strictly richer, deployable generalization that subsumes the stall-freedom certificate.

<!-- EVIDENCE: soft (delta,tau) certificate, tau=0 == hard cert (verified exact), H=5 QoE@16 3.866->3.962 at flat rebuffer 0.624s on held-out 999 - _work/fcabr/soft_certificate.py, eval_soft.py, analysis/soft_certificate_findings.md, soft_certificate_sweep.json; preregistration _work/preregistration/p10_soft_certificate.md -->

**Gate and empirical exchangeability check.** The theorem was gated before it entered this paper (pre-registration p1_theorem_mu16.md): it is admitted only if the measured certificate-violation rate is at or below delta = 0.30 on every cliff, on sim held-out seed 999 and browser reserved seeds {13, 37, 71, 91}, from frozen logs. It passes. On the sim cliffs the mid-play certificate-violation rate is at most 0.0172 (per-cliff LCB coverage 0.795 to 0.946). In the browser, counting a violation only when a stall follows a decision whose chosen rung was certified (a non-empty safe set), the strict certificate-violation rate is 0.000 on every cliff: no rung the certificate certified was ever followed by a stall within the horizon. This is also the empirical exchangeability control: the CQR throughput-premise miscoverage stays within delta_thr = 0.30 (browser coverage about 0.80 to 0.92; sim at most 1.7% mid-play violation, and 0.000 at the hard-guarantee H = 5), so the closed-loop, non-i.i.d. sequence does not, in these measurements, break the split-conformal coverage the assumption buys. The four mid-play stalls that do occur on the browser cliffs all happen after the safe set has already emptied, the certificate correctly withdrawing its promise several segments earlier, not on a certified rung; Section 6.3 gives the forensic detail.

<!-- EVIDENCE: Theorem 1 + corollary + gate PASS + strict-0.000 browser + rho_rtt 0.40 - _work/fcabr/analysis/p1_theorem.md; _work/preregistration/p1_theorem_mu16.md; _work/fcabr/analysis/results/gate_premise.json; _work/fcabr/poc2_results.json (sim per-cliff violations) -->

---

## 4. Reproducible Testbed, Trained-Pensieve Baseline, and Feasibility Bounds

### 4.1 Browser-in-the-loop testbed, traces, and metrics

All browser evaluations run in a real player pipeline: a Chromium browser driving an HLS.js player against an 8-rung 4K ladder (200, 400, 800, 1500, 3000, 6000, 10000, 16000 kbps), 4-second segments, a 15 s buffer target, 120 s sessions with one telemetry tick per second, and network conditions replayed from trace files (bandwidth, RTT, queue delay, jitter, loss, cross-traffic per tick). Two properties matter. First, the environment is closed-loop: a rung choice changes download times, which change buffer state and the timing of every subsequent decision, so small policy changes produce diverging trajectories. Second, it is not frozen in time; the live testbed drifts over weeks, which is why every number in this paper is pinned to an archived image rather than a working tree.

**Exact software and hardware environment (for reproduction).** Table A pins every version. The browser
testbed is a frozen Docker image built from the `javascript-node:1-20-bookworm` base, with the player
browser, the player library, and the orchestration runtime baked into the image (Puppeteer launches the
image's own Chromium at a fixed executable path); training and the v2 simulator run natively on the host.
All randomness is seed-derived; synthetic traces are generated from a process-stable BLAKE2b hash (never
the interpreter's salted built-in hash), so a clean re-run reproduces every trace byte-for-byte, and each
pipeline command writes a manifest recording the full configuration, Python version, and platform string.

**Table A. Exact software and hardware environment (all versions pinned for reproduction).**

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

<!-- EVIDENCE: testbed constants - _work/scopus/manuscript/scopus_draft_v1.md sec.4.1; _work/new_paper_draft.md sec.3.1; drift - _work/new_paper_draft.md sec.8.1; versions - sw_vers 15.7.7/24G720, Dockerfile base + in-image `chromium --version` 148.0.7778.215 / node v20.19.2, backend/node_modules/{hls.js,puppeteer}/package.json 1.6.15/24.40.0, .venv-ml package versions, docker --version 29.2.1 -->

![Figure 1. The browser-in-the-loop testbed during a live session: the HLS.js player (Chromium) streaming the 8-rung 4K ladder at the top rung, with the experiment-configuration panel (controller selection, ML-controlled quality) and the real-time telemetry the controllers consume (bitrate, buffer, throughput, RTT, stalls, switches, inference latency). Screen capture of the running system, unmodified.](../figures/fig_player_screenshot.png)

**Trace suites.** The held-out suite is 10 scenarios spanning two easy stable links (office_wifi, stable_wifi), four medium disruptions (home_evening mild congestion, fake_recovery mobile, lte_5g handover, wifi_roam congested AP), and four hard cliffs (dsl_crosstalk, stadium congestion collapse, starlink obstruction, train_tunnel fades). Scenarios where no controller can avoid stalling are excluded by a trace-quality gate rather than farmed for wins.

**Metrics.** We use the linear QoE of Yin / Pensieve [1], [2]: QoE = mean q(R_n) - mu * (rebuffer s) / N - mean |q(R_{n+1}) - q(R_n)|, with q(R) = R in Mb/s. The **primary weight is mu = R_max = 16** (Yin's principle [1]); the **sensitivity weight is mu = 4.3** (Pensieve [2]). Section 8 gives an independent, evidence-based reason to treat mu = R_max as primary: at mu = 4.3, on this 16 Mb/s ladder, the metric ranks a policy that rebuffers for a mean of 29 s per 120 s session first, so it under-penalizes catastrophic stalls. This internal reason aligns with external evidence that stalls dominate perceived quality: the standardized ITU-T P.1203 QoE model [33] treats stalling as a first-order determinant of integral session quality, and Krishnan and Sitaraman [34] established causally, on a large commercial deployment, that a rebuffer delay equal to 1% of the video duration cuts the fraction of the video viewed by about 5%. A weight that under-prices stalls therefore mis-ranks controllers relative to measured viewer behavior. Choosing mu = R_max is not picking the weight our controller wins at (it does not win the browser mean at any tested weight, Section 6): it aligns the metric with a stall-primacy the streaming-QoE literature independently establishes. The scorer is committed and deterministic (scripts/score_linear_qoe.py). Percentage claims are always reported with their denominators, because on the hard tier a best-classic denominator below 1 Mb/s inflates ratios.

<!-- OMML:eq_qoe -->

<!-- EVIDENCE: metric formula, dual mu, mu=16 primary justification - _work/scopus/ablation/ablation_findings.md sec.7; _work/scopus/manuscript/scopus_draft_v1.md sec.4.3 -->

**Isolation.** The browser images are built FROM a frozen publication image (adaptivemlstreaming-isolated-runner, id 01fa487ab9ba) with no host source mounted, so the trace generator, QoE module, classical baselines, node_modules, and headless browser are byte-identical across controllers. The FC-ABR overlay adds only the controller stack (fcabrPolicy.js, inlined frozen weights, an ml.js dispatch case, and an index.html option) and inherits everything else unchanged, so advanced_full, Pensieve, and the four classics run exactly as in the frozen campaign.

<!-- EVIDENCE: FROM-frozen-image overlay, byte-identical inheritance - _work/fcabr/browser/PROVENANCE.md sec.5 -->

**Numerical fidelity of the port (proof to deployed bytes).** Three checks close the loop from the proven lemma to the bytes that run in the browser, pre-empting the objection that the browser port may not implement the proven certificate. First, the JavaScript FC-ABR core was cross-checked against the frozen Python simulator over 600 randomized states times H in {1, 2, 5} including cold start (xcheck_gen.py, xcheck_run.mjs, xcheck_cases.json): the CQR delta = 0.20 offset matched to 0.0, the LCB goodput bound to a maximum relative error of 8.2e-6 (float32 versus float64), the RTT upper bound to 0.0, with 0 of 4800 certified-set element mismatches and 0 of 1800 top-rung mismatches, so the browser controller is byte-faithful to the validated simulator controller. Second, the simulator the proof is stated against is itself validated byte-for-byte against the frozen chunk-level environment: precursor_env.selftest asserts the per-chunk (delay, sleep, buffer, rebuffer) quantities are identical across the two environments over 144,000 field checks at maximum absolute difference 0.0, so the reachability recursion the lemma proves, the recursion the LCB was trained under, and the recursion the browser executes are the same dynamics. Third, the browser overlay is a from-frozen-image build whose manifest shows exactly which files FC-ABR adds and that every baseline, trace, and scorer file is inherited unchanged (the same manifest-diff provenance discipline used at 450-file granularity for the ablation image, Section 8).

<!-- EVIDENCE: XCHECK PASS - _work/fcabr/browser/PROVENANCE.md sec.4; xcheck_gen.py/xcheck_run.mjs/xcheck_cases.json; precursor_env.selftest 144,000 field checks max|delta|=0.0 - _work/fcabr/poc2_precursor_findings.md sec (selftest), _work/fcabr/precursor_env.py::selftest; manifest diff - _work/fcabr/browser/PROVENANCE.md sec.5, _work/scopus/ablation/ -->

### 4.2 A competent trained-Pensieve baseline

To make the learned comparison honest we trained a genuine Pensieve rather than reusing a receding-horizon stand-in. The agent is a faithful re-implementation of the Pensieve policy class [2]: the published 6-by-8 state (last bitrate, buffer, past-8 throughputs, past-8 download times, next-chunk sizes per rung, chunks remaining), separate actor and critic networks (1-D convolution over the 8-length history plus fully connected layers), the linear-QoE reward, and an actor-critic procedure. It exports to ONNX with parity to the PyTorch checkpoint at a maximum absolute difference of 2.98e-7 over 100 random states and zero argmax mismatches. Its information tier matches Pensieve's published agent (buffer, observed throughput history, ladder, chunk sizes; no RTT / queue / jitter / loss telemetry), which keeps it honest against our telemetry-fed FC-ABR.

<!-- EVIDENCE: architecture, ONNX parity - _work/scopus/pensieve/REPORT.md ("Відповідність ONNX") -->

It clears a **pre-declared convergence gate** in its own segment-level simulator, evaluated on unseen start offsets (40 episodes): 5.182 reward per segment versus the strongest self-tuned classic's 3.987, that is **+30.0%**, winning 35 of 40 episodes (Wilcoxon p = 6.6e-7) and 9 of 10 profiles, reproduced across three training seeds (5.182 / 4.877 / 4.986). Crucially the baselines were tuned in the agent's disfavor (BOLA's buffer-high raised to its own best 15 s, giving 3.987; RobustMPC's horizon set to its best H = 3, giving 3.849), and the agent wins by the Mao et al. qualitative signature, not higher mean bitrate (BOLA's is higher) but less than half the stall time at competitive quality with half the switches. Its single recorded loss (home_evening, 7.11 versus 7.44 for best-tuned BOLA) is reported, not hidden.

<!-- EVIDENCE: gate +30.0%, 35/40, p=6.6e-7, self-tuned baselines, single loss - _work/scopus/pensieve/REPORT.md ("Гейт збіжності: ПРОЙДЕНО") -->

We disclose, and require any citing text to disclose, that this is not Mao et al.'s released network; no Pensieve weights were used or consulted, only the published architecture, state, reward, and procedure. The honest deviations are: synchronous A2C with 16 in-process environments rather than asynchronous A3C [18] (the same advantage-actor-critic gradient; asynchrony exists to decorrelate rollouts, which independent per-environment sampling already provides); per-batch advantage normalization (not in the published algorithm, added because per-segment reward spans two orders of magnitude between easy and hard traces); reward scaled by 1/10 for the learning signal only (a positive affine scaling that does not move the optimum; all reported numbers are unscaled); a linear entropy anneal rather than a stepped one; an 8-rung ladder to 16 Mb/s versus 6 rungs to 4.3 Mb/s (which changes the meaning of mu = 4.3, since the top quality term is 3.7 times mu here rather than about equal, so the same mu penalizes rebuffering less, and absolute rewards are not comparable to the Pensieve paper's printed numbers); a 15 s buffer cap versus 60 s; 30-segment episodes; and 30 synthetic training traces from 10 profiles versus about 100 real FCC / Norway traces, so we make no claim of generalization to real networks from this corpus. The gate certifies competence, not generalization, and the delivered checkpoint is the best of three seeds (all three cleared the gate and all three are reported).

<!-- EVIDENCE: honest deviations (A2C, batch-norm, 1/10 scaling, ladder, buffer, corpus) - _work/scopus/pensieve/REPORT.md ("Чесні відмінності від Mao та ін.") -->

### 4.3 Seed discipline

FC-ABR has no trained policy parameters beyond the frozen LCB, which was fit on simulator training seeds {7, 42} with the conformal offset calibrated on seed {123}; the browser buffer-aware calibration (Section 6.2) was fit on training seeds {7, 42, 123, 999} only. The decisive browser head-to-head runs on the **reserved held-out seeds {13, 37, 71, 91}**, which were never used to fit the LCB, the calibration, or the Pensieve agent, and are disjoint from the seeds {8, 29, 47, 61} used in earlier campaigns. The Pensieve agent trained on {7, 42, 123} with a loader guard that refuses to load any evaluation seed. The comparison is therefore held-out for every controller.

<!-- EVIDENCE: seed discipline - _work/fcabr/browser/calib2/calib2_findings.md sec."Reproducibility"; _work/fcabr/browser/PROVENANCE.md sec.2; _work/scopus/pensieve/REPORT.md ("Дисципліна сідів") -->

### 4.4 Exact feasibility bounds cross-validated by browser replay

A companion methodological result bounds how much QoE client-edge control can reach on a scenario, independent of any controller. We compute the exact optimum of the linear QoE (mu = 16) over all 8^120 rung sequences for a 120-tick session, under the same simulator dynamics as the teacher sweep, by dynamic programming on the state (tick, buffer, last rung). Discretizing the buffer on a grid of step h and rounding in two directions brackets the true continuous optimum: rounding down yields an executable lower bound exec (re-simulated through the exact continuous dynamics, valid because the buffer-advance and rebuffering terms are monotone in buffer), and rounding up yields a certified upper bound, so exec <= OPT <= DP_up.

For the two thinnest-margin scenarios of the prior controller generation the bounds are certified to sub-0.007 QoE units: home_evening 9.651 <= OPT <= 9.655 (bracket 0.0066), which is +24.9% above the +25% target bar of 7.73; and fake_recovery 4.681 <= OPT <= 4.683 (bracket 0.0042), +63.2% above its bar of 2.87. The heuristic-sweep "ceiling" (7.73, 2.94) was thus a property of the heuristics, not the physics: the optimum rides the top rung through clean phases and executes brief, precisely timed dips, a duty-cycle pattern no sweep heuristic executed.

<!-- EVIDENCE: DP bounds, brackets, +24.9%/+63.2% - _work/new_paper_draft.md sec.4.3 (Table 1) -->

We then test realizability by exporting each optimal schedule and replaying it tick-by-tick in the unmodified browser (a clairvoyant diagnostic policy, never in any comparison roster or training data). The two scenarios split: home_evening's replayed schedule scores a four-seed mean of 8.68, still above the 7.73 bar even with 4 to 13 s of real-transport rebuffering, so the headroom is real and browser-reachable; fake_recovery's collapses from a certified 4.68 to a mean of -0.38 with 37 to 53 s of rebuffering, because the schedule's single-segment refills need a timing precision the simulator's generous fetch-ahead permits and real HLS fragment delivery does not. The certify-then-replay check refutes a false ceiling on one scenario and false headroom on the other, and the fake_recovery collapse is a concrete instance of the CausalSim [10] simulator-bias thesis. This same simulator-generosity effect is what Section 7 shows constrains FC-ABR in the browser.

<!-- EVIDENCE: browser replay 8.68 / -0.38, 37-53s, CausalSim instance - _work/new_paper_draft.md sec.4.5 (Table 2) -->

We have since extended this exact-DP feasibility computation from those two thinnest-margin scenarios to the full held-out grid. The clairvoyant linear-QoE optimum (mu = R_max = 16) is computed for all 10 scenarios times the four held-out seeds {8, 29, 47, 61}, that is 40 (scenario, seed) pairs, each certified by the same two-sided bracket dp_lower <= V_sim <= OPT <= dp_upper, where V_sim is the executable floor-grid schedule re-simulated through the exact continuous dynamics and the reported bracket is dp_upper minus V_sim. Every pair is published, including those whose bracket exceeds the 0.01 QoE target: they are flagged, never dropped, and the residuals that persist under grid halving are reported as an objective-quantization floor rather than a buffer-grid artifact. The certified sim optima span the suite's full difficulty range, from the easy tier riding the 16.0 QoE ceiling (V_sim 15.83 to 16.00) through the medium disruptions (4.08 to 9.65) down to the hard congested and abrupt-fade cliffs (3.91 to 7.82). The closed-loop half of the same instrument, the realizability gap Delta = V_sim minus V_browser obtained by replaying each certified-optimal schedule tick-by-tick in the unmodified player (a clairvoyant diagnostic policy, never part of any comparison roster), is now measured for the FULL grid: 38 of the 40 pairs replayed to completion and scored by the committed scorer on identical 120-tick sessions. The completed map has a clean difficulty gradient. The easy tier is transport-realizable: office_wifi (Delta between -0.17 and -0.15, the replay marginally exceeding the floor-grid executable bound) and stable_wifi (Delta exactly 0.00 at the 16.000 ceiling). The medium tier is partly realizable: home_evening's mean Delta is 1.73 with a per-seed spread of 0.37 to 3.89, which brackets the earlier two-scenario pilot's 0.97 reading within run-to-run transport variance. The hard tier collapses: mean Delta rises from train_tunnel 2.88 through stadium 3.56, fake_recovery 5.50 (consistent with the pilot's 5.06), starlink 6.40, and wifi_roam 6.69 to dsl_crosstalk 7.67, with mean replay rebuffering rising monotonically from 0 to 60 s along the same ordering; 24 of the 38 measured pairs exceed Delta = 2. The two remaining pairs (lte_5g_handover, seeds 8 and 61) fail before measurement begins: under the schedule's early 10 Mb/s rungs the player cannot pass the harness's 45 s startup-fill gate on those seeds' opening handover troughs, the strongest form of transport-unrealizability, and they are reported as such rather than dropped. The instrument's conclusion is therefore suite-wide: certified sim optima are browser-reachable exactly on the stable links and progressively unrealizable as disruption deepens, so no simulator-trained aggressive policy can be expected to carry its sim wins to the browser's hard tier, which independently motivates the conservative certificate whose cost Section 7 prices.

<!-- EVIDENCE: full Delta map (38/40 measured, 2 startup-gate failures disclosed; per-scenario means office -0.16 / stable 0.00 / home_evening 1.73 / train_tunnel 2.88 / stadium 3.56 / fake_recovery 5.50 / starlink 6.40 / wifi_roam 6.69 / dsl 7.67; 24/38 pairs Delta > 2; browser stall 0 to 60 s monotone) - _work/feasibility/realizability_map/delta_map_full40.json, build_delta_map.py, browser_replay_results/ (40-pair campaign 2026-08-07, dp_replay wired in frontend/public/abr/ml.js, schedules frontend/public/abr/dp_schedules.json); scored by scripts/score_linear_qoe.py::linear_qoe at mu=16 -->

<!-- EVIDENCE: full 40-pair exact-DP grid (V_sim, two-sided brackets dp_lower<=V_sim<=OPT<=dp_upper, flagged pairs published not dropped, V_sim easy 15.83-16.00 / medium 4.08-9.65 / hard 3.91-7.82) - _work/feasibility/realizability_map/v_sim_map.md, _work/feasibility/realizability_map/dp_full_grid.json; certify-then-replay protocol + realizability gap Delta = V_sim - V_browser + objective-quantization floor - _work/feasibility/realizability_map/p3_methodology.md sec.1-3; home_evening Delta ~0.97 (9.65 replay 8.68), fake_recovery Delta ~5.06 (4.68 replay -0.38, 37 to 53 s), 2-of-40 replayed so far - _work/new_paper_draft.md sec.4.5, p3_methodology.md sec.3 -->

---

## 5. Simulator Results: FC-ABR Beats a Trained Pensieve on Both QoE and Rebuffering at mu = R_max

This section reports FC-ABR in a segment-level simulator, the same environment that gated the Pensieve agent (identical buffer dynamics, the 8-rung 0.2 to 16 Mb/s ladder, 4.004 s segments, 15 s cap, the 10 project profiles). FC-ABR, Pensieve, BOLA, and RobustMPC play byte-identical episodes; the harness reproduces Pensieve's recorded gate QoE to the digit (5.182200). The head-to-head is on seed 999 at the unseen offsets {17, 41, 73, 101}, n = 40 per policy; the LCB and its knobs were frozen on training seeds beforehand.

<!-- EVIDENCE: test integrity, byte-identical episodes, reproduced 5.182200 - _work/fcabr/poc2_precursor_findings.md sec.3; _work/fcabr/poc2_results.json (harness_sanity) -->

### 5.1 The frontier and the metric crossover

Table 1 gives the FC-ABR frontier over the two knobs (H, delta) at the reference scores Pensieve 5.182 QoE / 2.26 s rebuffer, BOLA 3.987 / 5.81, RobustMPC 3.653 / 4.76, all at mu = 4.3. Shorter H lifts bitrate toward Pensieve while rebuffering stays far below it.

**Table 1. FC-ABR simulator frontier (held-out seed 999, n = 40; precursor LCB, max_up = 7; QoE at mu = 4.3).**

| delta | H | QoE | rebuffer s | Mb/s | violation | wins/10 |
|---:|---:|---:|---:|---:|---:|---:|
| 0.10 | 1 | 4.800 | 0.71 | 6.07 | 0.003 | 3 |
| 0.10 | 2 | 4.472 | 0.62 | 5.58 | 0.000 | 1 |
| 0.20 | 1 | 4.854 | 0.74 | 6.10 | 0.006 | 3 |
| 0.30 | 1 | 4.849 | 0.79 | 6.12 | 0.008 | 3 |
| 0.30 | 5 | 4.163 | 0.62 | 5.07 | 0.000 | 0 |

<!-- EVIDENCE: frontier rows - _work/fcabr/poc2_results.json (frontier[]) -->

At the sensitivity weight mu = 4.3, Pensieve's mean QoE (5.182) is above the entire FC-ABR frontier (best 4.854): **on mu = 4.3, Pensieve wins, and we state it.** The reason is not a coverage failure but the metric: Pensieve buys its edge by eating rebuffering (10.71 s on the stadium scenario alone) that mu = 4.3 barely prices, and that FC-ABR's certificate refuses. Re-scoring the identical held-out episodes across mu (bitrate and smoothness terms unchanged) makes this precise.

**Table 2. QoE versus the rebuffering weight mu (identical held-out episodes; FC-ABR at the robust anchor delta = 0.2, H1 = max_up 7, H5 = max_up 3).**

| mu | FC-ABR H1 | FC-ABR H5 | Pensieve |
|---:|---:|---:|---:|
| 4.3 (sensitivity) | 4.856 | 4.110 | **5.182** |
| 8.0 | 4.764 | 4.033 | 4.903 |
| 10.0 | 4.715 | 3.991 | 4.753 |
| 12.0 | **4.666** | 3.950 | 4.602 |
| 16.0 (primary) | **4.567** | 3.866 | 4.301 |
| 20.0 | **4.468** | 3.783 | 3.999 |

<!-- EVIDENCE: metric-sensitivity table + crossover mu~11, delta=0.2 anchor (frozen-path CQR seed 123, held-out seed 999 n=40) - _work/fcabr/analysis/mu16_anchor_delta02.json (mu_sweep); crossover between mu=10 (Pensieve 4.753 ahead) and mu=12 (FC-ABR 4.666 ahead) -->

FC-ABR's QoE is near-invariant to mu (it has almost no rebuffering to penalize); Pensieve's collapses (it carries 2.26 s of real rebuffering). The FC-ABR configuration we anchor on (delta = 0.2, H1) **overtakes Pensieve at mu approximately 11**, between the measured mu = 10 row where Pensieve still leads (4.753 vs 4.715) and mu = 12 where FC-ABR leads (4.666 vs 4.602). At the project's primary weight mu = R_max = 16, measured directly on the same held-out episodes, FC-ABR H1 leads Pensieve 4.567 vs 4.301 (neighbouring rows 4.666 vs 4.602 at mu = 12 and 4.468 vs 3.999 at mu = 20). We anchor on delta = 0.2 deliberately: it is the operating point whose joint win is robust to the conformal-calibration procedure, holding under both the frozen-path calibration used here (QoE 4.567) and the independent per-delta recalibration of the Section 5.3 sweep (QoE 4.511), both above Pensieve's 4.301. The looser delta = 0.3 neighbour also wins under the frozen path (4.545) but its exact rebuffering is calibration-sensitive and degrades under the per-delta recalibration, so we report it only as the aggressive edge of the frontier, never as the headline. Because FC-ABR's rebuffering (0.74 s at the anchor) is below Pensieve's (2.26 s) independent of mu (rebuffering is a physical quantity, weight-independent), **at mu = R_max FC-ABR beats the trained Pensieve jointly on the two axes that matter: higher mean QoE and roughly one third the rebuffering, in byte-identical held-out episodes.** This is a joint improvement on the (mean QoE, rebuffering) plane, not an all-axes domination: FC-ABR delivers slightly less raw bitrate (6.12 versus 6.54 Mb/s), and it is because QoE at mu = R_max prices the stall saving above that bitrate gap that the joint improvement holds. This is the simulator result. Its scope is exactly stated: it holds at mu at or above approximately 11 and not at mu = 4.3, and the QoE values at mu = 16 are measured directly on the held-out episodes.

Per-scenario, the aggressive FC-ABR configuration wins 3 of 10 profiles at mu = 4.3 (it wins where Pensieve over-commits into a large stall, for example train_tunnel where Pensieve rebuffers 3.66 s and FC-ABR 0.85 s, and home_evening 1.20 s versus 0.49 s; it loses where Pensieve carries about twice the bitrate for a 1 to 2 s stall the mu = 4.3 metric barely penalizes). The easy tier is essentially matched (office 14.70 / stable 14.95 Mb/s, near Pensieve's 14.83 / 15.27, about 0 stall).

<!-- EVIDENCE: per-profile headline - _work/fcabr/poc2_results.json (headline.per_profile); poc2 findings sec.3 -->

**A Pensieve trained directly at mu = R_max does not close the gap.** A reviewer may object that the mu = R_max comparison is unfair because the Pensieve baseline was trained at the sensitivity weight mu = 4.3. We ran the control. We retrained Pensieve directly at mu = R_max = 16 with the identical recipe that produced the baseline (5000 updates, learning rates 3e-4 and 1e-3, entropy weight 0.5 annealed to 0.02, advantage normalization, gradient clip 10, best of three torch seeds), changing only the reward weight, and scored it on the same held-out episodes. All three seeds clear the mu = 16 convergence gate against the self-tuned classics, so this is a competent policy and not a straw man. Retraining at the target weight does not help: the mu = 16 Pensieve reaches QoE 4.07 at mu = 16, below both the mu = 4.3 Pensieve (4.30) and FC-ABR (4.57), while lowering its own rebuffering only from 2.26 to 1.92 s. Under the strict weight the end-to-end agent trades a little quality for a little stability and nets a lower linear QoE; it does not reach the certificate's operating point. The strongest Pensieve at mu = R_max is therefore the mu = 4.3 variant, and FC-ABR beats it. We disclose the boundary of this control in both directions: it is a simulator result, and only the softer H = 1 configuration wins the mean, whereas the hard-guarantee H = 5 configuration (3.93) sits below both Pensieve variants, buying its stronger guarantee with mean QoE.

**Table 2b. Training-weight control at mu = R_max = 16** (identical held-out episodes; Pensieve retrained at mu = 16 with the exact baseline recipe, best of three seeds).

| policy | QoE at mu = 16 | rebuffer s |
|---|---:|---:|
| FC-ABR H1 | 4.57 | 0.74 |
| FC-ABR H5 (hard guarantee) | 3.87 | 0.62 |
| Pensieve trained at mu = 4.3 | 4.30 | 2.26 |
| Pensieve trained at mu = 16 | 4.07 | 1.92 |

<!-- EVIDENCE: P7 training-weight control (parity-corrected best-of-3, scored at the delta=0.2 anchor) - _work/fcabr/analysis/p7_control_mu16.json (FC-ABR H1 4.567, H5 3.866, Pensieve mu4.3 4.301, mu16 4.074), p7_control_findings.md; pre-registered _work/preregistration/p7_mu16_pensieve.md (addendum 2026-07-23). The mu=16 Pensieve figure is delta-independent (it uses no LCB). -->

### 5.2 The cross-layer precursor is the material ingredient

At an identical certificate and identical (near-zero) violation rate, swapping the throughput-only LCB for the precursor LCB lifts held-out QoE by **+0.646** (4.856 versus 4.210) at the aggressive anchor (delta = 0.2, H1) and **+0.539** (4.110 versus 3.571) at the hard-guarantee point (delta = 0.2, H5), while also raising delivered bitrate and halving mid-play rebuffering. The precursor drops the bound ahead of fades (zero mid-play stalls at H >= 2; at most 1.7% violations on the cliffs at the most aggressive setting) and recovers faster. This is the paper's central scientific measurement of the mechanism: the cross-layer information, not the certificate structure alone, is what moves the frontier.

<!-- EVIDENCE: precursor vs throughput ablation at delta=0.2 +0.646 (4.856 vs 4.210)/+0.539 (4.110 vs 3.571) - _work/fcabr/analysis/mu16_anchor_delta02.json (ablation_mu4.3); qualitative bitrate/mid-play direction - poc2 findings sec.3 -->

The same decomposition on the primary weight makes the attribution exact. At mu = R_max = 16, on the identical held-out seed-999 episodes, a matched-information decomposition separates what the certificate buys from what the telemetry buys:

**Matched-information decomposition at mu = R_max = 16** (seed 999, the robust delta = 0.2 H1 anchor, frozen-path CQR calibration).

| arm | QoE at mu = 16 |
|---|---:|
| certificate alone (throughput-only LCB) | 3.899 |
| certificate + cross-layer telemetry (precursor LCB) | **4.567** |
| trained Pensieve | 4.301 |

The certificate structure alone (3.899) does **not** beat Pensieve (4.301); the certificate plus the cross-layer precursor (4.567) does, and the entire overtake is the +0.668 QoE the telemetry adds over a throughput-only bound. This is the honest information attribution at the primary weight: the guarantee is what the certificate buys, and the mu = R_max win is what the cross-layer precursor information buys, not the certificate structure by itself.

<!-- EVIDENCE: matched-information decomposition at mu=16 at the robust delta=0.2 anchor (3.899/4.567/4.301, telemetry gain +0.668) - _work/fcabr/analysis/mu16_anchor_delta02.json (mu16); the delta=0.3 companion (3.902/4.541/4.301, +0.639) is in mu16_decomp.json (all_anchors_match: true); _work/fcabr/analysis/p1_theorem.md sec.6 -->

The certificate is sound. At the hard-guarantee point (H = 5) mid-play certificate violations are 0.000 on every cliff scenario; at the aggressive point they are at most 1.7% (below the stated delta), with per-cliff conformal coverage in the 0.79 to 0.95 band. Overfitting is controlled: the predictor's fit-seed and calibration-seed coverage agree to about 0.003, so the calibration generalizes off the training seeds.

<!-- EVIDENCE: per-cliff coverage/violations, fit vs calib 0.003 - _work/fcabr/poc2_precursor_findings.md sec.2-3; _work/fcabr/poc2_results.json (cliff_coverage_headline) -->

### 5.3 The SLO dial: a certified service-tier catalog

Theorem 1's corollary (Section 3.5) makes delta a per-session, horizon-wide stall-risk budget that the operator sets rather than learns. Sweeping the two risk knobs in simulation on held-out seed 999 (delta from 0.01 to 0.30 across horizons H) turns that dial into a certified service-tier catalog: at every one of the 30 (delta, H) cells the measured certificate-violation rate stays at or below delta, so the pre-declared coverage-validity gate passes at all cells for both the precursor and the throughput-only LCB. Read at the shippable H = 5 guarantee horizon (max_up = 3, the configuration a browser port would ship), the dial yields three named tiers.

**Table 3. Certified service tiers at the H = 5 guarantee horizon (simulator, held-out seed 999, n = 40 per cell).**

| tier | delta (stall-risk budget) | QoE at mu = 16 | rebuffer s | egress vs Pensieve | measured violation rate |
|---|---|---:|---:|---:|---:|
| premium | 0.05 (at most 5% per session) | 3.777 | 0.62 | -26.3% | 0.000 |
| standard | 0.10 (at most 10% per session) | 3.819 | 0.62 | -25.8% | 0.000 |
| free | 0.30 (at most 30% per session) | 3.932 | 0.62 | -23.8% | 0.000 |

We state this catalog honestly, and it is not a QoE win. At the H = 5 guarantee horizon all three tiers sit below the trained Pensieve's QoE at mu = 16 (4.301), because the certificate declines the stall-for-bitrate trades Pensieve takes. The tiers therefore separate mainly on delivered bitrate and cloud egress (a measured 24 to 27% lower than Pensieve), not on realized stalls, which stay pinned near 0.62 s with the measured violation rate at 0.000, well inside every budget. This is the priced cost of the guarantee, consistent with Section 5.1: the shippable guaranteed tiers buy 24 to 27% lower cloud egress at near-zero stall risk, and the deliverable is the catalog itself, a single trained head exposing a distribution-free, operator-tunable stall-risk budget whose promised coverage is honored at every setting, not a headline QoE number. The aggressive short-horizon cells at H = 1 and H = 2 do exceed Pensieve's QoE at mu = 16, reproducing the sim crossover of Section 5.1, but the shippable guaranteed tiers are the H = 5 rows above. The three browser operating points (delta = 0.05, 0.10, 0.30 at H = 5) are pre-registered and frozen; measuring them in the real browser, to test whether the tiers stay coverage-valid and separated under real transport-timing variance, is future work.

<!-- EVIDENCE: certified service-tier catalog at H=5/max_up=3, seed 999 n=40 (premium/standard/free delta 0.05/0.10/0.30, QoE@16 3.777/3.819/3.932, rebuf 0.62 s, measured violation 0.000; all 30 (delta,H) cells pass coverage-validity gate for both heads; below Pensieve QoE@16 4.301) - _work/fcabr/analysis/p5_slo_frontier.md, _work/fcabr/analysis/results/p5_slo_frontier.json (browser_tier_sim_projection, gate); egress vs Pensieve -26.3%/-25.8%/-23.8% = delivered_gb_mean 0.07442/0.07487/0.07690 over Pensieve 0.100918 (JSON full precision; the .md rounds standard/free to -25.7/-23.7 from rounded GB); range "24 to 27%" - p5_slo_frontier.md -->

### 5.4 FC-ABR v2: an audit-driven rebuild with a learned quantile certificate and a learned in-set selector

The results above use the first-generation implementation. An independent five-dimension audit of the
project (engineering, ML methodology, reproducibility, benchmarking, integrity) then motivated a
from-scratch rebuild of the entire system as a typed, tested Python package (87 unit tests, strict static
typing, continuous integration, a one-command pipeline, per-run configuration manifests, and ONNX export
gated on numerical parity of about 1e-6 between the trained and the served model). Three findings of the
audit became design changes; each is a correction, not a relaxation, of the mechanism of Section 3.

First, the **certificate is made phase-aware**. During the startup fill the player has not begun playback,
so no rebuffering can accrue by definition (startup latency is time to first frame, which the committed
scorer does not penalize); the v2 bound models fill segments as drain-free and switches to the drain
dynamics of Section 3.1 exactly at the startup threshold. This is a strictly tighter, more accurate bound.
A corollary removes the smoothness up-cap during the fill: for a monotone climb the scorer's total switch
penalty telescopes to the difference between the final and initial rates regardless of step count, quality
is strictly higher the earlier the top rung is reached, and the phase-aware certificate guarantees the
fill is stall-free, so capping the startup climb is provably pure loss under the metric.

Second, the **LCB of Section 3.3 becomes a trained head conformalized online**. A lower-quantile
throughput output (pinball loss at tau = delta) is added to the network and corrected at run time by the
standard split-conformal form: subtract the (1 - delta) empirical quantile of the head's own recent raw
residuals, collected within the session. The correction is two-sided (a conservative head is pushed up, an
optimistic one pulled down) at the same coverage level, the lemma of Section 3.2 is unchanged, and the
policy falls back to the classical harmonic-mean conformal bound until the online residuals calibrate. One
implementation detail proved decisive and is reported as a finding: an earlier variant clamped the
conformal margin at zero, which silently forbids the calibrated upward correction and cost 1.6 QoE on one
scenario; restoring the textbook form (validated on the validation seeds before any held-out look)
produced the final result below.

Third, **selection inside the certified set is now learned**. An offline teacher with true-future access
scores every certified rung by branching the actual simulator over the horizon and labels the
QoE-optimal first action; a recurrent network is trained by imitation (masked to the certified set) on
55,680 labeled decisions from 320 domain-randomized training traces (derived jitter seeds are checked
against the validation and evaluation pools at construction), and the decision hyperparameters (the
stall-risk veto threshold and the up-cap) are selected on the validation seeds and frozen into the
checkpoint. Two structural facts fell out of validation rather than being designed in. The veto selected
itself off at every epoch: with the learned quantile bound inside the certificate, anticipation needs no
second gate, and the deployed rule is exactly certificate plus actor with zero hand gates. And the trained
selector together with the learned bound significantly beats the certificate-greedy configuration over the
classical bound (Section 5.6; the two learned components are evaluated jointly, as deployed, not in
isolation). This does not contradict the first-generation optimality argument of Section 3.4; it
delimits it. Greedy-top is in-set optimal when the bound is conservative enough that certified rungs
almost never stall in realization; the v2 quantile bound is deliberately tighter, its larger certified
sets carry real residual risk at the working confidence level, and there selection inside the set,
distilled from a lookahead teacher, has genuine value.

**Training methodology, stated fully.** The network is a two-layer LSTM (hidden size 256, inter-layer
dropout 0.18) over a causal window of 10 decision steps of 32 cross-layer features, pooled by additive
attention, followed by a shared trunk and three heads: actor logits over the 8 ladder rungs, a per-rung
stall-risk head, and a 7-dimensional predictor head whose fifth output is the lower-quantile throughput
(1.16 million parameters). The training objective is a weighted sum of a safe-set-masked cross-entropy to
the teacher's rung (label smoothing 0.04, coefficient 1.0), a per-rung stall binary cross-entropy with the
rare positive class up-weighted by 4 (coefficient 0.9), and the predictor loss (mean-squared error on the
regression outputs, pinball loss at tau = delta = 0.2 on the quantile output, binary cross-entropy on the
drop and recovery flags; joint coefficient 0.26). Optimization is Adam (learning rate 5e-4, weight decay
1e-4, gradient-norm clip 0.8) with a cosine schedule and a 5% linear warmup, batch size 512, 40 epochs
over the 55,680-decision corpus. Model selection is on the end task, not the imitation proxy: every third
epoch the candidate is rolled through the simulator on the validation seeds and the (epoch, veto
threshold) pair with the best validation QoE is kept, followed by a one-time validation sweep of the
smoothness up-cap; the training seed itself is chosen the same way (best of {42, 123, 7} by validation
QoE). Seed pools are disjoint by construction and enforced at configuration time: training {7, 42, 123,
999} plus derived jitter seeds, validation {5, 19, 31, 53}, evaluation {8, 29, 47, 61, 13, 37, 71, 91};
no evaluation seed enters data generation, training, or any selection step.

<!-- EVIDENCE: audit + rebuild - _work/audit_rebuild/AUDIT.md, abr_v2/DESIGN_REVIEW.md; phase-aware bound + telescoping cap exemption - abr_v2/src/abr/policy/safety.py, abr_v2/src/abr/policy/neural.py; conformal-clamp finding - abr_v2 commit a5e19b5, abr_v2/PHASE3_RESULTS.md (iteration disclosure); teacher + dataset scale - abr_v2/src/abr/training/, abr_v2/evidence/phase3_v21/manifest_build_data.json (55,680 samples, 320 traces); veto off + val selection + hyperparameters - abr_v2/evidence/phase3_v21/manifest_train_seed123.json (full config snapshot), abr_v2/src/abr/config.py -->

**The final training round (v2.2), pre-registered.** A last, pre-registered improvement round (protocol
file committed before any training) upgraded the quantile head to a jointly trained multi-quantile head
(three pinball outputs at tau = 0.1, 0.2, 0.3, each trained with the standard pinball loss; multi-task
quantile regression calibrates each level better than a lone head, and the policy consumes the quantile
matching the deployed delta), doubled the
training distribution again (16 jittered realizations per scenario and train seed, 111,360 labeled
decisions from 640 traces), and trained FIVE seeds {42, 123, 7, 271, 828} under identical per-seed
validation selection of every decision hyperparameter (epoch, veto, up-cap, delta).

<!-- OMML:eq_pinball -->

The deployment rule,
fixed on validation only, compared seven candidates on a widened validation suite (validation seeds, four
jittered realizations per scenario, 160 sessions): the five single-seed models and the uniform five-seed
ensemble. Validation selected the seed-123 model (widened-val 4.509, above the ensemble's 4.485), and
three further candidate mechanisms were tested on validation and REJECTED by it: a higher deployed delta
(validation kept 0.2), the uniform ensemble as deployed system, and a Mondrian volatility-binned
conformal calibration (widened-val 4.373 versus 4.509 pooled). We report these rejections because they
document the selection discipline: every deployment choice was adjudicated by validation, never by the
held-out suite.

<!-- EVIDENCE: pre-registration + amendment - abr_v2/PREREGISTRATION_V22.md; 111,360 decisions / 640 traces - abr_v2/artifacts/v22/build.log; five-seed campaign + per-seed selection metas - abr_v2/artifacts/v22_s*/manifest_train.json; deployment decision (widened val, 7 candidates) - abr_v2/evidence/phase3_v21/deployment_decision.json, ensemble_selection.json; ensemble held-out annex - abr_v2/evidence/phase3_v21/ensemble_heldout.json; Mondrian val rejection - session log, code reverted -->

**The deployed decision procedure, end to end.** Algorithm 1 states the complete per-segment rule the
deployed v2.2 controller executes. Figure 2 shows the surrounding system (training pipeline, validation
selection, frozen export, runtime stack), and Figure 3 draws Algorithm 1 as a flowchart with its four
decision points. The listing is a faithful summary of the committed implementation
(abr_v2/src/abr/policy/safety.py and neural.py); the safety-relevant behavior is exactly the certificate
of Section 3.1 with the phase-aware startup bound introduced above. The stall-risk head appears at line 1
because the network computes it, but no deployed rule consumes it: the veto that would have consumed it
selected itself off on validation, and Section 5.7 audits the head's calibration directly.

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

![Figure 2. The v2.2 system around Algorithm 1: domain-randomized traces feed a true-future lookahead teacher; the labeled decisions train a two-layer LSTM with actor, stall-risk, and multi-quantile predictor heads; every decision hyperparameter and the deployed seed are selected on validation only; the frozen model exports through a parity-gated ONNX step into the runtime stack of conformal correction, buffer-reachability certificate, and in-set selection. Drawn programmatically with matplotlib from the committed configuration; vector original in the repository.](../figures/fig_architecture_v22.png)

![Figure 3. Algorithm 1 as a flowchart. The four decision points are the calibration-window test (learned versus classical bound), the phase test inside the certificate (startup fill is drain-free), the empty-certified-set test (the certificate withdraws to rung 0), and the smoothness up-cap test (exempt during startup). Drawn programmatically with matplotlib; vector original in the repository.](../figures/fig_flowchart_v22.png)

### 5.5 Complete-roster held-out evaluation: significant over every baseline, including a fairly trained Pensieve

The v2 substrate is evaluated under a frozen protocol: 10 network scenarios (fiber, lte_good, wifi_home,
throttled, cable, wifi_roaming, fourg_commute, lte_congested, starlink, cellular_tunnel; the first four
are stable links, the remaining six carry fades, volatility, or congestion) crossed with 8 never-touched
evaluation seeds, 80 paired sessions per controller, every controller on byte-identical episodes in one
simulator, paired Wilcoxon tests with full-family Benjamini-Hochberg correction and bootstrap confidence
intervals. The roster is the three classics, the certificate-only
ablation (the v2 certificate with greedy selection and the classical LCB), and TWO learned controllers
representing the field's two learning paradigms, each described in full before the comparison.

**Learned baseline 1: Pensieve (deep reinforcement learning), how it functions.** Pensieve (Mao et al.
[2]) learns a bitrate policy by policy-gradient reinforcement learning. At each segment boundary the
agent observes a state assembled from its own session history: the past eight measured segment
throughputs, the past eight segment download times, the vector of next-chunk sizes for every ladder rung,
the current buffer occupancy, the fraction of the session remaining, and the bitrate of the last chosen
segment. Each input group is normalized and encoded exactly as in the reference architecture: the two
history vectors and the chunk-size vector pass through separate one-dimensional convolutions (128 filters,
kernel 4), the three scalars through a fully connected layer, and the concatenated features through a
merge layer into two heads: an actor producing a softmax distribution over the eight rungs, and a critic
estimating the state value. Training is advantage actor-critic: the agent rolls episodes in the
environment, receives the per-chunk linear QoE as the reward (quality minus mu times the rebuffer seconds
minus the switch magnitude, at the primary mu = 16), and updates the actor by the policy gradient weighted
by the advantage (the discounted return minus the critic's estimate, gamma = 0.99), with an entropy bonus
(the canonical weight 0.5, annealed to 0.05) maintaining exploration; the critic minimizes the squared
return error. At evaluation the policy is deterministic: the argmax rung of the actor head, with no
safety layer of any kind, exactly as published. Fairness protocol: the same augmented training traces as
FC-ABR, a matched 5000-update budget at learning rate 3e-4, greedy-policy selection on the validation
suite during training, and best-of-three training seeds selected on validation (an earlier run with an
entropy weight of 0.02 collapsed to a validation QoE of 0.655 and was discarded as an inadmissible
strawman). The resulting agent places second in the roster, above RobustMPC, so the RL comparison is
against a genuinely strong opponent.

**Learned baseline 2: Comyco-style imitation learning, how it functions.** The second learned controller
implements the imitation-learning paradigm of Comyco (Huang et al. [7]): instead of discovering a policy
by trial-and-error reward, it clones the decisions of an instant-solver expert. The expert, which runs
offline and is allowed to read the true near-future channel, evaluates every ladder rung at the current
player state by rolling the actual simulator forward five segments (the chosen rung first, then a myopic
QoE-best continuation over all rungs) and scoring the window's linear QoE at mu = 16; the rung with the
best window score is the expert action. Training follows the on-policy imitation pattern with dataset
aggregation (DAgger): the LEARNER rolls sessions on training traces under an epsilon-greedy version of its
own current policy (epsilon annealed from 0.15 to 0), every visited state is labeled with the expert
action, the labeled states accumulate across six rounds (21,240 labeled decisions), and after each round
the network trains by cross-entropy to the expert labels. The network is deliberately the SAME input
encoding and architecture as the Pensieve baseline above, so the two learned baselines differ by learning
paradigm alone, not by feature access. At evaluation it is likewise the deterministic argmax with no
safety layer. Fairness protocol: the same training traces, best-of-three seeds on validation, and a
convergence check that doubled the aggregation budget to twelve rounds and confirmed the validation
plateau (the extended run did not improve on the selected checkpoint), so the reported number is the
paradigm's converged level in this substrate, not an under-trained artifact. Structurally this baseline is
the exact unconstrained counterpart of FC-ABR's own training signal: FC-ABR v2 also imitates a
true-future lookahead teacher, but confines every imitated decision to the certified-safe set; the
Comyco-style baseline imitates the same kind of clairvoyant expert with no certificate. The comparison
therefore isolates precisely what the certificate contributes to an imitation-learned controller.

**Table 3a. Complete-roster held-out result (10 scenarios x 8 eval seeds, n = 80 sessions per controller; the deployed v2.2 model).**

| controller | QoE at mu = 16 | QoE at mu = 4.3 | bitrate Mb/s | rebuffer s | stall sessions |
|---|---:|---:|---:|---:|---:|
| FC-ABR v2.2 (full) | **4.726** | **5.016** | 5.50 | **117.0** | 37 |
| Pensieve (trained, fair) | 4.041 | 4.475 | 4.97 | 175.1 | 27 |
| RobustMPC | 3.818 | 4.965 | 5.68 | 462.8 | 47 |
| certificate-only (ablation) | 3.284 | 4.917 | 6.27 | 658.9 | 55 |
| EWMA | 1.999 | 4.692 | 6.04 | 1086.1 | 50 |
| Comyco-style IL | -2.075 | 4.482 | 7.95 | 2645.3 | 68 |
| BOLA | -12.617 | -1.825 | 7.62 | 4353.6 | 64 |

**Table 3b. Paired comparisons at the primary weight mu = 16 (Wilcoxon, BH-FDR over the family).**

| baseline | mean difference | 95% CI | adjusted p | paired wins | significant |
|---|---:|---|---:|---:|:---:|
| Pensieve (trained) | +0.685 | [+0.400, +0.988] | < 1e-4 | 55/80 | yes |
| Comyco-style IL | +6.801 | [+5.063, +8.630] | < 1e-4 | 60/80 | yes |
| RobustMPC | +0.908 | [+0.500, +1.340] | 0.0004 | 50/80 | yes |
| EWMA | +2.727 | [+1.747, +3.907] | < 1e-4 | 56/80 | yes |
| BOLA | +17.343 | [+14.54, +20.18] | < 1e-4 | 78/80 | yes |
| certificate-only | +1.442 | [+0.932, +2.027] | < 1e-4 | 50/80 | yes |

At the primary weight the deployed controller is statistically significantly best against the entire
seven-controller roster (every adjusted p at most 0.0004), and it is now FIRST at the sensitivity weight
as well (5.016 at mu = 4.3, above RobustMPC's 4.965): the metric-dependence caveat of the earlier
generations has dissolved. Rebuffering is the lowest in the field at every pairing (75% below RobustMPC;
89% below EWMA; 96% below the imitation baseline; 97% below BOLA). Per scenario against the six baselines
the deployed model WINS 10/10 versus BOLA, 9/10 versus the trained Pensieve, 8/10 versus the Comyco-style
imitator, 8/10 versus the certificate-only ablation, 7/10 versus EWMA (plus two exact-ceiling ties), and
6/10 versus RobustMPC (plus the unwinnable fiber tie, where the clairvoyant oracle itself only ties; the
three remaining cells sit within -0.09 to -0.29 of RobustMPC on stable links where the oracle's own
maximum winning margin is +0.10 to +0.77, so they are disclosed as oracle-thin, not as fixable gaps).

**The two learned baselines bracket the design space, and the imitation baseline isolates the
certificate.** The RL agent, having experienced stalls during training, learns caution and lands second
(4.041); the unconstrained imitator of a clairvoyant expert learns the expert's aggression without the
expert's foresight, delivers the HIGHEST raw bitrate in the whole roster (7.95 Mb/s), and pays 2645 s of
rebuffering for it, collapsing to -2.075 at the stall-heavy primary weight while remaining competitive at
the light weight (4.482 at mu = 4.3, consistent with the mildly stall-penalizing objective of the original
Comyco setting). Because FC-ABR is trained by the SAME paradigm (imitation of a true-future lookahead
expert) with one difference (every imitated decision is confined to the certified-safe set), the +6.801
paired gap between them is a direct, controlled measurement of what the certificate contributes to an
imitation-learned controller. The wins versus RobustMPC are every fade and volatility regime (up to +2.9
on the cable-fade scenario, where the learned bound in fact exceeds the teacher's own trajectory), the
fiber tie is exact to three decimals (controller, RobustMPC, and the clairvoyant oracle all score 16.000,
the ceiling), and the three remaining stable-link cells are oracle-thin as stated above.

<!-- EVIDENCE: v2.2 7-controller roster + significance + Comyco isolation (+6.801 p<1e-4, bitrate 7.95, rebuf 2645s) - abr_v2/evidence/phase3_v21/report_final_v22.{txt,json}, sessions_v22.json; per-scenario matrix - five_seed_matrix analysis + session log; fair-Pensieve protocol + collapsed-run discipline - abr_v2/ROBUSTNESS.md axis 6, abr_v2/artifacts/pensieve_train2.log; Comyco training + convergence check (best-of-3 val -1.709; 12-round extension did not improve) - abr_v2/artifacts/comyco_train.log, comyco_ext.log -->

![Figure 4. The complete-roster held-out result (n = 80 paired sessions per controller): QoE at mu = 16 (left) and total rebuffering on a logarithmic axis (right). Bars are distinguished by hatch pattern. Plotted deterministically from the frozen evidence files report_final_v22.json and sessions_v22.json.](../figures/fig_roster.png)

### 5.6 Robustness battery and the ablation inversion

Two sensitivity families guard the headline against metric- and parameter-shopping objections, and a third
result closes the loop with the ablation of Section 8. Sweeping the rebuffering weight over
mu in {4.3, 8, 11, 16, 20, 30} on the same frozen sessions, the deployed v2.2 controller's paired mean
advantage is POSITIVE against every baseline at every weight tested (36 of 36 cells), significant in 30 of
36; against the trained Pensieve it is significant at every single weight, and the formerly negative
RobustMPC cell at mu = 4.3 (an oracle-confirmed information ceiling in the earlier generations: the
clairvoyant oracle itself only ties RobustMPC there, p = 0.97) is now a small positive statistical tie
(+0.051, p = 0.34). Sweeping the certificate's confidence level on the v2.1 generation, QoE at mu = 16
rises monotonically over delta in {0.1, 0.2, 0.3} (4.153, 4.466, 4.574) with wins significant from
delta = 0.2 upward; for v2.2 the deployed delta was re-selected on validation and validation again kept
0.2, the guarantee-stronger end of the winning region.

**Table 3c. Metric robustness (deployed v2.2 model): paired mean difference (FC-ABR minus baseline) across the rebuffering-weight grid, re-scored from identical sessions. Per-cell p-values are unadjusted (the sweep is a sensitivity analysis; the corrected headline tests are Table 3b).**

| mu | vs Pensieve (trained) | vs Comyco-style IL | vs RobustMPC |
|---:|---:|---:|---:|
| 4.3 | +0.541 (p = 0.000) | +0.534 (p = 0.189) | +0.051 (p = 0.340) |
| 8.0 | +0.587 (p = 0.000) | +2.516 (p = 0.000) | +0.322 (p = 0.243) |
| 11.0 | +0.624 (p = 0.000) | +4.123 (p = 0.000) | +0.541 (p = 0.021) |
| 16.0 | +0.685 (p = 0.000) | +6.801 (p = 0.000) | +0.908 (p = 0.000) |
| 20.0 | +0.734 (p = 0.000) | +8.944 (p = 0.000) | +1.201 (p = 0.000) |
| 30.0 | +0.858 (p = 0.002) | +14.301 (p = 0.000) | +1.933 (p = 0.000) |

The advantage is positive against every baseline in every cell of the grid (the EWMA, BOLA, and
certificate-only columns, omitted for width, are positive throughout and significant from mu = 8 upward).
Against the imitation baseline the gap widens rapidly with mu as the unconstrained imitator's stall debt
is priced in.

The ablation result completes the scientific arc of this paper. Section 8 shows that in the
first-generation heuristic controller the hand-specified gates carried 98.5% of the rebuffering result,
the finding that motivated both the certificate and the rebuild. In the rebuilt system the relationship is
inverted: the trained selector-plus-quantile-bound significantly outperforms the same certificate with
greedy selection and the classical bound (+1.442 at mu = 16, adjusted p < 1e-4, cutting its rebuffering
from 659 s to 117 s). The learned layer, given a sound certificate to live inside and a properly scaled
training signal, earns its place, and it does so while the safety guarantee remains structural: nothing
the selector outputs can leave the certified set.

**Five-seed replication.** All five v2.2 training seeds were held-out-evaluated under identical episodes
(a disclosed annex; the deployed model is the widened-validation winner). The direction replicates at
every seed on every aggregate comparison (QoE at mu = 16 of 4.726, 4.492, 4.455, 4.430, 4.423, each above
every baseline's mean), the five-seed MEAN trajectory is itself significant against all six baselines
(RobustMPC p = 0.030, Pensieve p = 0.005, all others p < 1e-3), and the ablation inversion holds at every
seed. The uniform five-seed ensemble was also evaluated once as an annex (4.553, significant against all
six); validation preferred the single seed-123 model and that preference is what deployed. The paper's
central claims are therefore not artifacts of a training seed.

<!-- EVIDENCE: v2.2 mu-sweep - abr_v2/evidence/phase3_v21/robustness_mu.{txt,json} (regenerated over sessions_v22.json); delta sensitivity (v2.1) - robustness_delta.json; oracle mu=4.3 tie p=0.97 - abr_v2 eval/oracle.py run, abr_v2/PHASE3_RESULTS.md; ablation inversion +1.442 p<1e-4 - report_final_v22.json; five-seed replication (4.726/4.492/4.455/4.430/4.423; mean-trajectory sig vs all six) - abr_v2/artifacts/v22_s*/report.json, five_seed_matrix_summary.json; ensemble annex - ensemble_heldout.json; seven-axis battery - abr_v2/ROBUSTNESS.md -->

![Figure 5. Metric robustness of the v2 result: the paired mean QoE difference of FC-ABR v2 over each of the four closest baselines as the rebuffering weight mu varies, re-scored from identical sessions (Table 3c). The BOLA and Comyco-style series, which reach +14 to +17 at mu = 30, are omitted from the plot for scale and carried in Table 3c. Each plotted series has a distinct dashed, dotted, or dash-dot line style and marker so the legend is readable without color. Plotted deterministically from the frozen evidence file robustness_mu.json.](../figures/fig_mu_sweep.png)

---

### 5.7 The achievability ceiling: oracle regret, captured gap, and the calibration of the safety bound

The complete-roster tables answer the question "who wins". This section answers the stronger question the
paper is framed around: how much of what was physically winnable did the deployed controller actually
collect. We compute, on the same frozen 80 held-out episodes, a clairvoyant reference: the true-future
receding-horizon planner that serves as the training teacher, evaluated as a policy with full access to
the future channel (the same dynamics and the same scorer as every roster controller, with the
information constraint removed). Its aggregate QoE at mu = 16 is 5.179. For any controller pi define the
oracle regret Reg(pi) = QoE_oracle - QoE_pi, and for each baseline b define the captured share
C(b) = (QoE_ours - QoE_b) / (QoE_oracle - QoE_b), the fraction of the baseline's physically winnable gap
that the deployed controller collects. Both quantities are re-scorings of the frozen v2.2 session
records; no new evaluation was run to produce them.

<!-- OMML:eq_regret -->

**Table 3d. Oracle regret and captured gap at mu = 16 (identical frozen episodes, n = 80 per controller; clairvoyant reference 5.179).**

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

The deployed controller's regret, 0.453, is 2.5 times smaller than the best learned baseline's (Pensieve,
1.138) and 3.0 times smaller than the best classical's (RobustMPC, 1.361). The captured-share column is
the achievability-first restatement of Table 3b: of the gap between RobustMPC and the ceiling the
controller collects two thirds, of the Pensieve gap three fifths, and of every weaker baseline's gap 76
to 98 percent. The same instrument bounds the residual losses. The three stable-link cells where the
controller sits 0.09 to 0.29 below RobustMPC are cells where the clairvoyant reference itself gains at
most +0.10 to +0.77 over RobustMPC, and on fiber the reference only ties (16.000, the metric ceiling):
those cells are oracle-thin, and chasing them would mean fitting the suite, not improving the controller
(Section 5.5).

Two scope statements keep this instrument honest. First, the reference is the receding-horizon
clairvoyant planner, not the exact-DP supremum of Section 4.4 (which is certified with two-sided
numerical brackets, in the browser-substrate feasibility study); it is the natural upper reference here
because it shares every modeling assumption with the roster it bounds. Second, part of the reference's
advantage is clairvoyant handling of unpredictable volatility that no causal policy can reach, so 5.179
overstates the causally reachable ceiling; both the regrets and the captured shares are therefore
conservative statements in our disfavor (the truly reachable gap is smaller than the one we credit
ourselves against).

**The mechanism audit: the deployed probabilistic engine calibrates, the auxiliary head does not, and
validation had already routed around it.** The certificate's guarantee runs entirely through one
probabilistic object, the conformalized lower bound of Algorithm 1 lines 2 to 8. On the frozen held-out
sessions its measured coverage is 0.836 against the 1 - delta = 0.80 target: the bound holds its promised
level, erring 3.6 points on the conservative side, which is the direction the guarantee prefers. The
network also trains an auxiliary per-rung stall-risk head, and we audit it with a reliability diagram and
proper scores rather than assuming it works (Figure 6, left; n = 4,640 held-out decisions): it fails. Its
Brier score is 0.131 against a 0.044 climatology (always predicting the base rate would score three times
better; skill -1.97), its expected calibration error is 0.156, and it over-predicts in every bin above
0.1 (decisions assigned a mean risk of 0.93 stall 9.1 percent of the time). The deployed system is
insulated from this failure not by luck but by the selection discipline of Section 5.4: the only rule
that would have consumed the head (the veto) switched itself off on validation at every epoch, so the
shipped controller relies exclusively on the bound that calibrates. We report the failed reliability
curve as a finding, not a footnote: a learned risk head is exactly the kind of component a mean-QoE
leaderboard never audits, and here the audit shows the guarantee could not have rested on it.

![Figure 6. The calibration audit on frozen held-out sessions. Left: reliability diagram of the auxiliary stall-risk head (dashed line with markers) against perfect calibration (dotted diagonal); the head over-predicts in every bin above 0.1, carries negative skill, and no deployed rule consumes it. Right: the deployed conformal lower bound holds its coverage target (measured 0.836 against the 0.80 target; hatched bar). Plotted deterministically from the frozen evidence file calibration_v22.json.](../figures/fig_calibration.png)

<!-- EVIDENCE: oracle 5.179 + per-controller regret/captured shares - abr_v2/evidence/phase3_v21/oracle_regret_v22.json, oracle_sessions_v22.json (per-episode); calibration audit (n=4640, Brier 0.13107 vs climatology 0.04419, skill -1.966, ECE 0.1557, bin 0.9-1.0 mean_pred 0.9306 obs 0.0905; conformal coverage 0.8358 vs target 0.80) - abr_v2/evidence/phase3_v21/calibration_v22.json; veto self-off - abr_v2/evidence/phase3_v21/manifest_train_seed123.json; both analyses re-score frozen sessions, no new held-out execution -->

---

## 6. Browser Results: Stall-Optimal, Not Mean-QoE-Dominant

We now port FC-ABR into the real browser testbed (Section 4.1) and evaluate all six controllers on the reserved held-out seeds {13, 37, 71, 91}, n = 4 per scenario, at the primary weight mu = R_max = 16. This is the decisive test, and it does not reproduce the simulator's joint QoE-and-rebuffering win.

### 6.1 The honest held-out numbers

**Table 4. Six-controller browser held-out result (reserved seeds {13, 37, 71, 91}, 10 scenarios, mu = R_max = 16). Mean over 40 sessions per controller.**

| Controller | QoE (mu=16) | QoE (mu=4.3) | rebuffer s (mean) | stall events | bitrate Mb/s | scenarios with stall >= 1 s | total rebuffer s |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pensieve (trained SOTA) | **5.12** | 6.24 | 11.52 | 2.90 | 6.43 | 9 / 10 | 115.21 |
| BOLA + telemetry | 4.21 | 4.33 | 1.15 | 0.47 | 3.94 | 5 / 10 | 11.52 |
| advanced_full (LSTM + heuristic gates) | 4.17 | 4.23 | 0.65 | 0.12 | 3.86 | 2 / 10 | 6.49 |
| **FC-ABR (proposed, certified)** | **3.88** | 3.94 | **0.64** | 0.15 | 3.38 | **1 / 10** | **6.39** |
| RobustMPC + telemetry | 3.55 | 4.03 | 4.98 | 1.57 | 3.55 | 9 / 10 | 49.84 |
| EWMA throughput | 2.24 | 2.47 | 2.32 | 0.53 | 2.33 | 6 / 10 | 23.22 |

<!-- EVIDENCE: every cell computed from _work/fcabr/browser/calib2/score_heldout.json (10 traces, mu_primary=16, mu_sens=4.3, n=4/trace); verified by script over all six algos -->

Read this table exactly. **FC-ABR is the single most stall-free controller of the six.** Its mean rebuffering (0.64 s) is the lowest, its total rebuffering (6.39 s) is the lowest, and it is the only controller with material rebuffering (a stall of at least 1 second) in just 1 of 10 scenarios. Against the trained Pensieve it delivers an **18-fold reduction in total rebuffering** (6.39 s versus 115.21 s), with material stalls in 1 of 10 scenarios versus Pensieve's 9 of 10.

And **FC-ABR does not win the mean-QoE race.** At mu = R_max its mean QoE (3.88) is below Pensieve (5.12), below advanced_full (4.17), and below BOLA (4.21); it ranks fourth of six by mean QoE, ahead only of RobustMPC (3.55) and EWMA (2.24). This is the opposite of the simulator ranking at the same weight, and it is the paper's honest headline: in the browser, at the primary metric, the certified controller is stall-optimal but not quality-optimal.

Per scenario at mu = R_max, FC-ABR beats Pensieve in 3 of 10 (the throughput-trap and fade scenarios where Pensieve eats large stalls: dsl_crosstalk, lte_5g_handover, wifi_roam) and beats advanced_full in 2 of 10 (the two easy links, office_wifi 12.92 versus 10.00 and stable_wifi 15.27 versus 9.96, where the certificate now permits near-top rungs). It loses the mean because on the high-QoE easy and medium scenarios that dominate the average (office, stable, home_evening, stadium), Pensieve's aggressive bitrate keeps its per-scenario QoE far above FC-ABR's even after its stalls are penalized at mu = 16.

<!-- EVIDENCE: per-scenario FC-vs-Pensieve 3/10 and FC-vs-advanced 2/10, office 12.92/10.00 stable 15.27/9.96 - computed from score_heldout.json -->

![Figure 7. The browser campaign's research stage as the operator sees it: the testbed's experiment-configuration panel (controller selection, ML-controlled quality) and the real-time telemetry consumed by the controllers (bitrate, buffer, throughput, RTT, stalls, switches, inference latency, server load), shown here with the advanced_full controller selected. Screen capture of the running system, unmodified.](../figures/fig_dashboard_telemetry.png)

**The risk-averse (tail) lens.** A mean-QoE metric is the lens least favorable to a stall-optimal controller; a tail lens is more favorable but still honest. A zero-compute distributional rescore of the pooled browser cohort (P2, every session, no selection, n = 41 per controller including the earlier seed 8, so these are not the reserved-seed means of Table 4) shows that at mu = R_max Pensieve has the best mean QoE (5.39) but the worst 10th-percentile session (P10 = -0.10), with 85% of its sessions stalling more than 1 s: the stall-optimal controllers own the tail. FC-ABR is not the tail winner either, though: the hand-gated advanced_full has a better browser P10 (1.65 versus FC-ABR's 0.60), a better worst session (0.59 versus -0.70), and a lighter worst-case single stall (10.1 s versus FC-ABR's 16.2 s, the stadium-collapse ceiling). The tail lens vindicates stall-optimality over quality-maximization, and it vindicates advanced_full slightly over FC-ABR. We report it as it falls.

<!-- EVIDENCE: tail P10/worst (fcabr 0.60/-0.70, pensieve -0.10/-0.66, advanced 1.65/0.59), 85% Pensieve sessions stall>1s, worst-stall 16.2s vs 10.1s - _work/fcabr/analysis/p2_distributional_egress.md sec.2-3, results/p2_tail_egress.json -->

### 6.2 The buffer-aware calibration that made the browser certificate viable

A naive port of the simulator certificate is not viable in the browser: a single global deflation (a fixed throughput multiplier kappa and a fixed buffer floor B_floor) either stalls on the cliffs or halves the bitrate on the abundant links, because the floor that banks a cliff runway also re-triggers on the natural draw-down of an abundant link's buffer cycle. The regimes do not separate by buffer depth (both span shallow to deep buffers); they separate by the certified bandwidth (the LCB reads 14 to 17 Mb/s on abundant links and collapses to 0.7 to 1.6 Mb/s on cliffs).

<!-- EVIDENCE: global-cal problem, regimes separate by LCB not buffer - _work/fcabr/browser/calib2/calib2_findings.md sec.1 -->

FC-ABR therefore uses a **buffer-and-precursor-aware deflation** that interpolates between two certificates already proven in the browser: a safety strength f in [0, 1] gates both levers, kappa_eff = 1 - (1 - kappaMin) * f and bFloor_eff = bFloorMax * f, with f = max(fLink, fBuf). The link term fLink rises as the certified sustainable rung falls (buffer-independent by design, so a firing precursor banks cushion before the drain, curing the horizon-1 myopia), and the narrow buffer term fBuf re-arms the floor only near an empty buffer as a jitter net against a precursor miss. The choice of max, not product, is forced by the deep-buffer-plus-firing-precursor corner (a cliff approach), where a deep buffer must not veto the precursor. Parameters were fit on training seeds only: kappaMin = 0.85 (restores browser LCB coverage from 0.717 to 0.922), bFloorMax = 5.0 s, with the link band (rLo = 4, rHi = 6) keeping abundant links sim-faithful and the cliffs at full safety. This is the concrete mechanism by which the browser certificate is more conservative than the simulator one, and Section 7 shows it is the source of the quality cost.

<!-- EVIDENCE: buffer-aware deflation f=max(fLink,fBuf), kappaMin 0.85, bFloorMax 5.0, coverage 0.717->0.922 - _work/fcabr/browser/calib2/calib2_findings.md sec.2-3 -->

### 6.3 Residual mid-play stalls, and why they are not certificate violations

We fix one material-stall threshold for the whole paper: a scenario has a **material stall** when its mean rebuffering is at least 1 second (the threshold used in Table 4). By that definition FC-ABR has a material stall in 1 of 10 scenarios (stadium). The browser certificate is high-probability, not hard: on the held-out seeds it left residual mid-play rebuffering on four hard-tier scenarios, dsl_crosstalk about 0.75 s, starlink about 0.75 s, train_tunnel about 0.25 s (all three below the 1 s material threshold), and stadium about 4.0 s (the single material stall, a genuine congestion collapse). These are the scenarios where real transport timing pushed the realized throughput below its LCB, so the lemma's goodput premise failed. (Two easier-tier scenarios, fake_recovery and home_evening, carry even smaller sub-0.35 s residuals; they are not hard-tier cliffs and are subsumed in the aggregate.)

Crucially, and consistent with Theorem 1's gate (Section 3.5), none of these is a certificate violation: the strict per-cliff certificate-violation rate is 0.000, meaning no rung the certificate certified was followed by a stall within the horizon. The residual stalls occur after the certificate has already withdrawn its guarantee, that is, after the certified safe set has shrunk to empty several segments earlier (for stadium on seed 91, the safe set fell from 8 rungs to 1 to 0 over decisions 88 to 100 while the buffer was still 6 to 13 s, and the buffer only reached 0.12 s at decision 107, eight decisions after the certificate went empty). The certificate is therefore sound; the residual stalls are it honestly reporting infeasibility, not false-safe certifications. We report the browser certificate as an empirically high-probability guarantee, consistent with the field's experience (Puffer) that simulator-tight guarantees loosen under real transport.

<!-- EVIDENCE: strict cert-violation rate 0.000, residual stalls after empty safe set (stadium s91 forensics) - _work/fcabr/analysis/p1_theorem.md sec.5, _work/fcabr/analysis/results/gate_premise.json; residual rebuffering dsl 0.753s / starlink 0.750s / train_tunnel 0.251s / stadium 4.049s (score_heldout.json traces[], sessions_with_steady_stall on the theorem-cliffs starlink/dsl/train_tunnel plus stadium = four), office recovered 12.92 - _work/fcabr/browser/calib2/campaign_findings.md, _work/fcabr/browser/calib2/score_heldout.json -->

### 6.4 Why the certificate, given that advanced_full matches its stalls at higher QoE

The sharpest objection to FC-ABR is internal to Table 4: advanced_full, the prior-generation hand-gated LSTM controller, is nearly as stall-free (0.65 s versus 0.64 s mean rebuffering, 2 of 10 versus 1 of 10 material-stall scenarios) yet carries higher mean QoE (4.17 versus 3.88). If a heuristic already achieves the safety at higher quality, why the certificate? The answer is not a QoE number; it is what each controller is and what it can promise.

**Table 5. advanced_full (months-tuned heuristic) versus FC-ABR (certified) as objects.**

| property | advanced_full | FC-ABR |
|---|---|---|
| hand-specified gates | 22 FIX gate markers plus several non-FIX caps and clamps (capacity caps, volatility over-commit cap, capture climb, danger clamps), 2398 lines | 0 |
| tunable knobs | the gate stack, evolved over months of suite exposure | 2 risk knobs (delta, H) |
| calibration constants | many, embedded in the gates | 4 named (kappaMin = 0.85, bFloorMax = 5.0 s, rLo = 4, rHi = 6), fit on training seeds only |
| stall guarantee | none (empirical only) | Theorem 1: P(stall within H, given a certified rung) <= delta_thr + rho_rtt |
| eval-seed-fittable parameters | the whole gate stack (implicitly suite-fit) | none beyond the frozen LCB |
| auditability | read 2398 lines of interacting gates | read one lemma and one delta |

Three points follow. First, non-overfittability (Section 1): advanced_full's roughly 30 gates were tuned over months against this project's own scenario suite, so its browser numbers carry an unknown amount of implicit suite fitting, whereas FC-ABR has no eval-seed-fittable parameter beyond an LCB frozen on training seeds {7, 42, 123}, so its numbers cannot be inflated that way. The like-for-like comparison a reviewer should weight is not "4.17 > 3.88" but "a months-tuned stack narrowly outscores a from-first-principles certified controller that has a stated guarantee and no fitting freedom." Second, the guarantee: advanced_full offers no stall-probability statement, and the very ablation that motivates this paper (Section 8) shows that the same gate family, minus its hand layer, multiplies rebuffering about 65-fold, so its safety lives entirely in bespoke gates that no one can certify; FC-ABR's safety is a lemma with a measured coverage level. Third, auditability and portability: FC-ABR's safety is one reachability argument and one delta, and it is policy-agnostic (the lemma never references how the rung was chosen), a property the gate stack cannot claim. The honest reading of Table 4 is therefore that advanced_full is the stronger deployed heuristic today on mean QoE, and FC-ABR is the controller whose safety is stated, non-overfittable, and auditable. We do not claim FC-ABR beats advanced_full on QoE; we claim it earns its place by what it can prove, not by what it scores.

<!-- EVIDENCE: gate count/lines - paper_artifacts/isolated_image_snapshot/abr/advancedPolicy.js (2398 lines; 22 distinct FIX markers by grep, plus non-FIX caps/clamps -> roughly 30 gates total); 4 named constants + 2 knobs - Section 6.2, _work/fcabr/browser/calib2/calib2_findings.md; ablation 65-fold - _work/scopus/ablation/ablation_findings.md; Theorem 1 - Section 3.5 -->

### 6.5 Metric robustness: how the browser ranking depends on the stall weight

The mean-QoE ranking above uses the primary weight mu = R_max = 16. Because the objection "a fixed linear stall weight under-models real stall impact" is standard and fair, we characterize the ranking across the whole stall-weight range rather than defend a single mu. We recompute the committed linear QoE at mu in {4.3, 8, 12, 16, 20, 25, 30, 40} over the same reserved held-out sessions (n = 40 per controller). The weight mu is itself the stall-awareness knob: raising it is exactly "make the metric more stall-aware."

**Table 6. Linear QoE versus the rebuffering weight mu (browser held-out {13, 37, 71, 91}, n = 40 per controller).**

| controller | mu = 4.3 | mu = 16 | mu = 30 | mu = 40 |
|---|---:|---:|---:|---:|
| Pensieve (trained) | 6.24 | 5.12 | 3.78 | 2.82 |
| BOLA + telemetry | 4.33 | 4.21 | 4.08 | 3.98 |
| advanced_full | 4.23 | 4.17 | 4.09 | 4.04 |
| FC-ABR | 3.94 | 3.88 | 3.80 | 3.75 |
| RobustMPC + telemetry | 4.03 | 3.55 | 2.97 | 2.55 |
| EWMA throughput | 2.47 | 2.24 | 1.97 | 1.78 |

<!-- EVIDENCE: full mu-sweep, committed scorer reused verbatim so mu=4.3/16 reproduce Table 4 - _work/fcabr/analysis/metric_robustness.py + metric_robustness.json (n=40/controller); preregistration _work/preregistration/p9_metric_robustness.md -->

The characterization is two-sided, and we report both sides. Weighting stalls more heavily does lift FC-ABR over the **stall-prone** controllers: it overtakes the trained Pensieve at mu >= 30 (the same browser crossover mu* of about 30 that Section 7 derives), RobustMPC at mu >= 8, and EWMA at every weight. It does **not** lift FC-ABR over the **stall-safe** controllers: BOLA and advanced_full outscore FC-ABR at every weight up to 40, because they already stall almost as little as FC-ABR (parameter-free rebuffering ratio 0.0095 and 0.0056 versus FC-ABR's 0.0055, and stall-event rate 0.24 and 0.06 versus 0.08 per minute) while carrying higher bitrate, so a heavier stall penalty costs them almost nothing. FC-ABR's browser position is therefore not an artifact of an insufficiently stall-aware metric: against the safe heuristic the differentiator is the guarantee (Section 6.4), not the weight. What the sweep does establish is that the FC-ABR-over-Pensieve result, the comparison against the state-of-the-art learned baseline, is robust across the entire realistic stall-weight range from about mu = 30 upward in the browser and from about mu = 11 upward in the simulator, and that a hostile reviewer re-running the sweep will find exactly this and no cherry-picked weight.

<!-- EVIDENCE: crossovers (Pensieve mu>=30, RobustMPC mu>=8, EWMA all, BOLA/advanced never <=40) + parameter-free rebuffer ratio and stall frequency - _work/fcabr/analysis/metric_robustness_findings.md; mu*_browser~30 - Section 7, mu_star.json -->

### 6.6 The scorecard: FC-ABR on the axes a single QoE number hides

A single mean-QoE column ranks FC-ABR fourth and stops the story. The controller is better read as a point on several standard axes at once, where it is the only one of the six that is stall-optimal, SLO-tunable, and egress-efficient at once while carrying a stated guarantee.

**Table 7. Multi-axis scorecard (browser held-out unless noted; each axis is a standard, cited measure).**

| axis | measure | best controller | FC-ABR |
|---|---|---|---|
| formal guarantee | certificate-violation rate under an SLO budget delta | FC-ABR (only one with a certificate at all) | 0.000 on every cliff |
| stall safety | total rebuffering s; rebuffering ratio | advanced_full / FC-ABR (tied) | 6.39 s, ratio 0.0055, 18x below Pensieve |
| quality-safety Pareto | operator-tunable certified SLO tiers (Section 5.3) | FC-ABR (only one that exposes the dial) | premium/standard/free by delta |
| cloud egress | QoE per delivered GB at equal SLO (Section 7.1) | advanced_full / FC-ABR | -45% bytes vs Pensieve, 66.1 QoE/GB |
| anticipation vs SOTA-learned | per-scenario QoE-and-stall win vs Pensieve on deep-fade cliffs | FC-ABR | wins both on handover, roaming, DSL crosstalk |
| metric robustness (vs Pensieve) | smallest stall weight mu at which FC-ABR overtakes Pensieve | FC-ABR from mu >= 30 (browser), mu >= 11 (sim) | robust across the realistic range |
| feasibility gap | distance to the exact-DP clairvoyant optimum | (diagnostic) | 40-pair certified realizability map (Section 4.4) |
| mean QoE (browser) | linear QoE at mu = R_max | Pensieve (5.12) | 3.88 (4th of 6), stated plainly |

FC-ABR is the unique controller that is stall-optimal, SLO-tunable, egress-efficient, and formally certified at once; it is not the mean-QoE leader in the browser, and the last row states that without hedging. The contribution is that combination and the guarantee behind it, not a leaderboard rank.

<!-- EVIDENCE: guarantee 0.000 - Section 3.5/6.3; stall safety - Table 4; SLO tiers - Section 5.3; egress -45%/66.1 - Section 7.1; anticipation vs Pensieve - Section 6.1 (3/10 dsl/lte/wifi_roam); metric robustness - Section 6.5; DP map - Section 4.4; mean QoE - Table 4 -->

---

## 7. The Sim-to-Real Gap: What the Guarantee Costs Under Real Transport

The two preceding sections give the same controller opposite verdicts at the same primary weight: in the simulator FC-ABR beats Pensieve on both mean QoE and rebuffering at mu = R_max, and in the browser it is stall-optimal but its mean QoE falls below Pensieve. The flip is the sim-to-real gap, and it has a single, quantified cause: the delivered bitrate the certificate can safely admit.

**Table 8. The same certificate, two environments, mu = R_max. FC-ABR versus Pensieve.**

| Quantity | Simulator (seed 999, n=40) | Browser (reserved seeds, n=40) |
|---|---|---|
| FC-ABR mean QoE | 4.57 (measured) | 3.88 |
| Pensieve mean QoE | 4.30 (measured) | 5.12 |
| QoE verdict | FC-ABR wins (both QoE and rebuffer) | Pensieve wins the mean |
| FC-ABR rebuffering | 0.74 to 0.79 s | 0.64 s (mean), 6.39 s total |
| Pensieve rebuffering | 2.26 s | 11.52 s (mean), 115.21 s total |
| FC-ABR bitrate as % of Pensieve | 94% (6.12 / 6.54 Mb/s) | 53% (3.38 / 6.43 Mb/s) |

<!-- EVIDENCE: sim bitrate 6.125/6.5365 (94%) - _work/fcabr/poc2_results.json; browser 3.38/6.43 (53%) - score_heldout.json; sim QoE mu=16 measured - _work/fcabr/metric_sensitivity_mu16.txt -->

In the modeled channel the certificate costs almost no bitrate: FC-ABR delivers 94% of Pensieve's bitrate (6.12 versus 6.54 Mb/s), so its near-total stall elimination nets a QoE win once rebuffering is priced at mu = R_max. In the browser the certificate must give up far more: FC-ABR delivers only 53% of Pensieve's bitrate (3.38 versus 6.43 Mb/s), because to keep the guarantee under real transport-timing variance the buffer-aware calibration (Section 6.2) deflates the throughput bound (kappa down to 0.85) and banks a buffer floor, which caps the rung it may play on exactly the abundant and medium links that carry the highest absolute QoE. The stall elimination is preserved (18-fold less rebuffering), but at mu = R_max the bitrate deficit on the high-QoE scenarios outweighs the stall saving on the low-QoE ones, and the mean falls below the aggressive Pensieve.

Three transport realities force the extra conservatism, none of which the frictionless simulator models. First, the browser shaping and fragment-completion path adds a loss-dependent delivery delay that the certificate's RTT upper bound does not explicitly model, so the LCB margin must absorb it. Second, HLS fragment delivery lacks the simulator's generous fetch-ahead, so a schedule that just clears the buffer in simulation can miss in the browser (the same effect that collapsed the clairvoyant fake_recovery replay from 4.68 to -0.38 in Section 4.4). Third, closed-loop timing jitter means the realized download time occasionally exceeds even a conservative bound (the three residual mid-play stalls of Section 6.3, none of them on a certified rung). The certificate responds correctly, by deflating, and the deflation is the quality cost.

This is a controlled instance of the simulator-bias thesis. Puffer [6] found that simulator-trained policies fail to transfer to the wild; CausalSim [10] formalized that a trace-driven simulator over-states the real performance of a replayed intervention. FC-ABR is the intervention here, and the measurement is clean because it is the identical, byte-faithful controller (Section 4.1) evaluated in both environments: the guarantee transfers (FC-ABR stays the most stall-free controller), but the quality it can safely deliver does not, and a mean-QoE metric that does not weight the safety highly (Section 8 shows mu = R_max is already a stall-sensitive choice, and even it does not tip the mean) does not reward the trade. The honest reading is not that the certificate failed; it is that a hard stall-freedom stance costs real bitrate under real transport, and whether that is worth it is a metric and product judgment, not an engineering one.

**The price of the guarantee in metric space (the mu* pair).** A second, independent quantification of the same gap is the rebuffering weight mu* at which FC-ABR's mean QoE overtakes Pensieve's. In the simulator this crossover is at mu* about 11 (exact 11.1, seed 999); in the real browser it rises to mu* about 30 (29.7 on the reserved seeds, 30.2 pooled over the browser cohort). The operator rule is then explicit: deploy the certificate whenever a stall-second is priced above mu* for the target environment. Because mu*_browser about 30 exceeds R_max = 16, FC-ABR does not win the browser mean at the standard weight (the ceiling of Section 6), but it wins under any SLO that values a stall-second above roughly twice the top bitrate. The jump from about 11 to about 30 is the metric-space price of the guarantee, and it moves in step with the delivered-bitrate flip (94% to 53% of Pensieve's): two readings of one sim-to-real gap.

<!-- EVIDENCE: mu*_sim 11.1 / mu*_browser 29.7 (reserved) / 30.2 (pooled) - _work/fcabr/analysis/results/mu_star.json, _work/fcabr/analysis/p1_theorem.md sec.6, _work/fcabr/analysis/p2_distributional_egress.md sec.5 -->

### 7.1 Cloud-egress economics: the guarantee is cheaper in delivered bytes

The sim-to-real quality cost has a mirror image in cloud-delivery economics, where egress is billed per delivered gigabyte. A zero-compute rescoring of the frozen browser sessions (P2, using the delivered-bitrate integral, the one egress proxy whose field semantics are byte-consistent across all six controllers; the per-tick loader-byte field was rejected as unreliable under 1 Hz sampling and re-request double-counting) turns FC-ABR's bitrate concession into a measured saving.

**Table 9. Cloud-egress economics, pooled browser cohort {8, 13, 37, 71, 91}, n = 41 (delivered-bitrate integral; QoE per GB at mu = 16). This pooled cohort adds seed 8 to the reserved headline set of Table 4; it is used consistently for the distributional and egress lenses and is not the reserved-only headline cohort.**

| controller | delivered kbps | egress GB/hr | QoE per GB (mu=16) | stall s/session |
|---|---:|---:|---:|---:|
| pensieve_trained | 6632 | 2.99 | 40.4 | 11.24 |
| advanced_full | 3988 | 1.79 | 77.3 | 0.63 |
| fcabr | 3637 | 1.64 | 66.1 | 0.62 |

FC-ABR delivers 45% fewer bytes than Pensieve (1.64 versus 2.99 GB/hr) at 18x fewer stall seconds, and converts bytes to QoE 64% more efficiently (QoE per GB 66.1 versus 40.4). The 45% byte gap is far larger than the roughly 15% targeted-rung concession, because Pensieve over-delivers bytes into stalls: it keeps fetching high-rung segments while the buffer drains. Across all six controllers the efficiency ordering is monotone in stall-proneness: the byte-heavy stall-prone baselines (RobustMPC 33, BOLA 35 QoE per GB in the isolated cohort; Pensieve 40 in the browser cohort) are the least efficient, and the stall-optimal controllers (advanced_full 77 to 81, FC-ABR 66) the most. This is the cloud-economics substantiation the project's own audit demanded: FC-ABR's certified stall-freedom is not only a QoE-safety trade but a delivered-byte saving at an equal or better stall SLO, a direct operating-cost result for a cloud video service. Against advanced_full, FC-ABR uses about 9% more egress at slightly lower QoE per GB (66.1 versus 77.3): the hand-gated controller is the egress-efficiency leader, and FC-ABR's advantage over it remains the stated guarantee, not the byte economics.

<!-- EVIDENCE: egress table + monotone efficiency + 45%/64%/18x - _work/fcabr/analysis/p2_distributional_egress.md sec.4,6, results/p2_tail_egress.json; delivered-bitrate integral field-semantics validation + totalBytes rejection - p2 sec.1 -->

### 7.2 Where the certificate may run: decision-staleness tolerance and inference placement

A separate deployment question, and the one that maps most directly onto this project's cloud-deployment theme, is where the certificate's inference may run: the same logic could sit at the client, at an edge point-of-presence, or at a cloud origin. We characterize this in simulation as a placement-validity question, namely how much one-way decision staleness the stall-freedom certificate tolerates before it is violated. On held-out seed 999, injecting a decision staleness L into the primary multi-step certificate (the H = 5 guarantee, delta = 0.20, max_up = 3) and sweeping L, the mid-play certificate-violation rate is flat at zero across the entire 0 to 300 ms range (client-side, edge-PoP, and same or cross-region cloud-origin placement all preserve validity), the first mid-play violation appears only beyond about 500 ms of one-way staleness, and the certificate stays inside its own delta = 0.20 stall-risk budget until about 2000 ms. The deployment rule follows as a validity floor: FC-ABR inference may be placed at the client, at an edge PoP, or at a cloud origin within about 300 ms of the client without invalidating the stall-freedom guarantee, and only far or inter-continental placement beyond about 500 ms of one-way decision staleness erodes it.

The scope of this rule is deliberately narrow, because the chunk simulator represents only one of the two staleness channels. It measures the action-application-latency channel (a late-applied decision draining the buffer over the L-second wait), which is representable in continuous arithmetic at any L. The decision-state-staleness channel (the policy acting on an older chunk-epoch observation) is unrepresentable below the roughly 4 s chunk cadence of this simulator (the trace resolves at 1000 ms per tick and a decision is taken once per 4004 ms chunk), so a stale copy of the state anywhere in the primary grid is the same observation; that channel is deferred to a Phase-2 browser shim. Consequently the 0 to 300 ms zero-violation plateau is partly guaranteed by construction (a 300 ms buffer drain is far smaller than the H = 5 reachability slack), so the rule above is a validity floor and a simulator characterization of the action-latency channel, not a claim that state staleness is harmless. Browser confirmation of the full placement rule is future work.

<!-- EVIDENCE: staleness curve for the H=5 guarantee certificate (delta=0.20, max_up=3), sim held-out seed 999: zero-violation plateau 0 to 300 ms (client/edge-PoP/cloud-origin), first mid-play violation ~500 ms, within delta=0.20 budget until ~2000 ms; deployment/validity-floor rule - _work/fcabr/analysis/p6_placement_staleness.md sec.2a,3,4, _work/fcabr/analysis/p6_placement_staleness_results_extended.json; scope: action-application-latency channel only, decision-state-staleness unrepresentable below ~4 s chunk cadence (trace tick 1000 ms, chunk 4004 ms) deferred to Phase-2 browser shim, 0 to 300 ms plateau partly guaranteed by construction - p6_placement_staleness.md sec.1,4,5 -->

---

## 8. Ablation: A Hand-Specified Safety Layer Carries the Rebuffering Result

FC-ABR's certificate replaces the hand-specified safety gates of the prior controller generation (advanced_full, an LSTM whose model rung is passed through a stack of capacity caps, a volatility over-commit cap, a capture climb, and clamps: about 30 gate markers across 2398 lines, Table 5). An ablation of that prior generation, on its own frozen model over 80 paired sessions (10 scenarios times 8 seeds, both arms in the same container against a byte-identical trace), motivates FC-ABR and independently justifies mu = R_max.

<!-- EVIDENCE: ablation protocol, provenance, 80 paired cells - _work/scopus/ablation/ablation_findings.md sec.2-3 -->

Removing the hand-specified layer while keeping the same trained model and its learned stall-risk head multiplies total rebuffering from 35.99 s to 2328.94 s (a factor of about 65, a **-98.5%** attribution to the layer) and raises the share of stalling sessions from 17 of 80 to 69 of 80. The failure mode is over-commitment, not oscillation: the un-gated model performs fewer level switches (7.86 versus 9.50) and holds 2.2 times the bitrate (8.06 versus 3.70 Mb/s), which is correct on easy links and drains the buffer on medium and hard links. So the learned model, including its own trained stall-risk veto, does not by itself keep playback continuous; the hand-specified gates do.

<!-- EVIDENCE: 35.99->2328.94s (-98.5%), 17/80->69/80, over-commitment not oscillation - _work/scopus/ablation/ablation_findings.md sec.1,5,6 -->

Two findings from this ablation shape the present paper. First, **the safety machinery carries the rebuffering result** (98.5% of it), which is exactly why FC-ABR replaces bespoke gates with a principled online certificate: if hand gates are load-bearing, a formal guarantee is the honest way to supply continuity. Second, the layer produces **no significant net QoE gain** at mu = R_max (mean +0.49 Mb/s, p = 0.298, and p = 0.695 cluster-robust), because the continuity it buys on medium and hard links is nearly cancelled by 6.12 Mb/s of quality it forfeits on easy links; this is the same quality-safety trade FC-ABR pays, seen in an earlier controller. Third, and decisively for our metric choice, at mu = 4.3 the un-gated model wins 10 of 10 scenarios (p = 1.4e-14) despite rebuffering for a mean of 29 s per 120 s session: mu = 4.3 on a 16 Mb/s ladder under-penalizes catastrophic rebuffering to the point of ranking a policy no user would tolerate first, which is the independent, evidence-based reason we treat **mu = R_max as the primary weight** throughout.

<!-- EVIDENCE: +0.49 p=0.298, easy-tier -6.12 Mb/s, mu=4.3 ranks 29s-stall policy first p=1.4e-14 -> mu=R_max primary - _work/scopus/ablation/ablation_findings.md sec.5,7 -->

---

## 9. Threats to Validity and Honest Limitations

**Scope of the simulator QoE-and-rebuffering claim.** The simulator QoE at mu = R_max = 16 is measured directly on the held-out episodes (FC-ABR H1 4.567 vs Pensieve 4.301, at the robust delta = 0.2 anchor; evidence file mu16_anchor_delta02.json), and the rebuffering advantage (0.74 s vs 2.26 s) is weight-independent, so the joint (QoE, rebuffering) conclusion at the primary weight rests entirely on measured values (it is a two-metric improvement, not a bitrate-axis domination: FC-ABR's bitrate 6.12 Mb/s is below Pensieve's 6.54). The claim remains explicitly scoped: FC-ABR H1 overtakes Pensieve only for mu at or above approximately 11, Pensieve wins at the mu = 4.3 sensitivity weight, and the hard-guarantee configuration (H5) never overtakes Pensieve at any measured mu.

<!-- EVIDENCE: crossover mu~11, measured mu grid incl. 16.0 - _work/fcabr/metric_sensitivity_mu16.txt -->

**Small browser held-out sample.** The decisive browser result is n = 4 seeds per scenario (40 sessions per controller) on reserved seeds. The ranking (Pensieve > BOLA / advanced_full > FC-ABR > RobustMPC > EWMA by mean QoE, FC-ABR most stall-free) is large in effect and consistent with the mechanism, but we do not report per-scenario significance tests at n = 4, and single-seed scenario flips are possible on the hard tier. The stall-optimality claim (18-fold less rebuffering than Pensieve, 1 of 10 versus 9 of 10) is not marginal and does not depend on the small sample.

<!-- EVIDENCE: n=4/trace - _work/fcabr/browser/calib2/score_heldout.json -->

**The browser guarantee is high-probability, not hard.** Four residual mid-play stalls remain on the held-out hard-tier cliffs (dsl about 0.75 s, starlink about 0.75 s, train_tunnel about 0.25 s, stadium about 4.0 s; Section 6.3), but the strict certificate-violation rate is 0.000: every one of them occurred after the certified safe set had already emptied, not on a certified rung (Section 3.5 gate). Under real transport the lemma's goodput premise (realized throughput at or above the LCB) is not guaranteed, so the browser certificate is an empirically high-probability guarantee. We frame it as such rather than as a hard guarantee.

**Simulator fidelity and metric dependence.** The simulator does not model the browser's loss-dependent delivery delay or its fragment-delivery timing (Section 7), which is why no simulator number is quoted as browser-achievable; the sim-to-real gap is measured, not assumed. All results are metric-dependent by construction: FC-ABR wins the mean at mu >= approximately 11 in simulation and never in the browser at the tested weights, and we report both mu = R_max and mu = 4.3 and disclose every place the verdict changes with mu.

**Scope.** One player stack (HLS.js / Chromium), one ladder, 120 s sessions, emulated network replay, a single-machine testbed. FC-ABR has no trained policy parameters beyond the frozen LCB, so it cannot overfit the eval seeds, but the LCB was fit on this project's synthetic profiles and the precursor channel is the project's telemetry model; the cross-layer anticipation depends on a bufferbloat signature that real bandwidth-only recordings may not carry, so we make no claim of transfer to arbitrary real networks. The trained Pensieve is competent in its own environment, not a claim about Mao et al.'s deployed system (Section 4.2). The browser roster does not include Comyco, MERINA, or Genet; the v2 simulator roster does include a Comyco-style imitation baseline (Section 5.5), and MERINA, Genet, and a browser port of the imitation baseline remain future work.

**Novelty scope.** There is no new learning algorithm. The mechanism is a new composition of a buffer-reachability certificate, a conformal cross-layer LCB, and safe-set-constrained quality selection, each with a named predecessor (Section 2). We do not claim to beat state of the art on mean QoE in the browser, and the browser result is the reason we do not; the complete-roster significance claim (Section 5.5) is scoped to the v2 simulator substrate.

**Scope and disclosures of the v2 evaluation (Sections 5.4 to 5.6).** The v2 substrate is the deterministic chunk-level simulator, not the browser; the sim-to-real finding of Section 7 is neither reproduced nor contradicted by it and should be presumed to apply. Its synthetic deep fades carry a cross-layer precursor by construction, so the measured anticipation magnitudes are an upper bound relative to networks with abrupt, precursor-free fades (the head-to-head remains fair: all controllers see identical traces). Development iterated on training and validation seeds only; every held-out measurement is disclosed. In the v2.1 generation: the then-final model was held-out-evaluated twice (before and after a one-line correction of the conformal margin to its standard two-sided form, validated on validation seeds between the two runs); one earlier model had been evaluated before the seed-selection protocol was declared; and the two sibling seeds were evaluated once each as a replication annex. In the pre-registered v2.2 generation: the five training seeds were each held-out-evaluated once after all per-seed selection was frozen, and the uniform ensemble once (an annex; validation had already preferred the single seed-123 model). Three candidate mechanisms (a higher deployed delta, the ensemble as deployed system, Mondrian volatility-binned calibration) were REJECTED by validation and never entered the deployment. No held-out number was used for any selection. The achievability and calibration analyses of Section 5.7 are re-scorings of the already-frozen session records and training logs (no new held-out execution, and nothing was selected on them); their clairvoyant reference is a receding-horizon planner whose aggregate includes volatility handling no causal policy can reach, so the captured-share figures understate, never overstate, the share of the causally reachable gap the controller collects. The trained in-substrate Pensieve is a faithful re-implementation trained fairly to convergence under the canonical recipe (an entropy-collapsed run was discarded as inadmissible), but it remains our training of the policy class, not Mao et al.'s released system.

---

## 10. Conclusion

We asked whether a learned ABR controller can carry a formal, online stall-freedom guarantee, and what the guarantee costs. FC-ABR answers the first question yes: an online buffer-reachability certificate over a precursor-aware conformalized throughput lower bound, with a lemma that reduces stall-freedom to LCB coverage, admits the highest-quality rung it can prove safe and refuses the rest. In a segment-level simulator, at the project's primary rebuffering weight mu = R_max, this certificate beats a from-scratch trained Pensieve on both mean QoE and rebuffering (a joint improvement, at slightly lower raw bitrate), delivering higher mean QoE at roughly one third of the rebuffering, and the cross-layer precursor is the ingredient that makes it work (+0.5 to +0.6 QoE over a throughput-only bound at identical safety).

The answer to the second question is the paper's honest core. Ported byte-faithfully into a real browser and evaluated on reserved held-out seeds, FC-ABR is the most stall-free of six controllers, cutting total rebuffering 18-fold below the trained Pensieve, yet its mean QoE at mu = R_max (3.88) falls below both Pensieve (5.12) and the heuristic advanced_full (4.17). FC-ABR does not win the mean-QoE race, and the reason is measured, not hidden: real transport-timing variance forces the certificate to be conservative (delivered bitrate drops from 94% to 53% of Pensieve's), so the same guarantee that nets a QoE win in the modeled channel becomes a quality-safety trade that a mean-QoE metric does not reward. This is a controlled instance of the sim-to-real lesson of Puffer and CausalSim, obtained with the identical controller in both environments.

The contribution is therefore the formal guarantee, the simulator QoE-and-rebuffering result, and the quantified sim-to-real characterization, supported by a reproducible testbed, a competent trained baseline, exact feasibility bounds with a browser-replay realizability check, and an ablation showing hand gates carry a comparable controller's rebuffering result. The audit-driven rebuild closes the arc: with the LCB upgraded to a trained lower-quantile head conformalized online and an imitation-trained selector confined to the certified set, the v2 system is statistically significantly best against the complete roster at mu = R_max, including a fairly trained in-substrate Pensieve at every stall weight tested, and the ablation inverts: the learned layer, given a sound certificate to live inside, now significantly beats the certificate alone (Sections 5.4 to 5.6). Scored against achievability rather than against the roster, the rebuilt controller captures 60 to 98 percent of every baseline's physically winnable gap, with 2.5 to 3.0 times less oracle regret than the strongest learned and classical baselines, and its deployed conformal bound passes the held-out calibration audit that the auxiliary risk head fails (Section 5.7). Read on the multi-axis scorecard rather than a single QoE column (Section 6.6), FC-ABR is the one controller that is simultaneously stall-optimal, SLO-tunable, egress-efficient, and formally certified, and its advantage over the state-of-the-art learned baseline is robust across the whole realistic stall-weight range (Sections 5.6 and 6.5), not an artifact of one metric setting. What it is not is the mean-QoE leader in the browser, and we rank it fourth of six there without hedging. For learned ABR, a hard stall-freedom certificate is achievable and, in the modeled channel, wins jointly on QoE and rebuffering, but under real transport it buys safety at a bitrate cost that the field's default metric prices as a loss. Naming that cost precisely, rather than reporting only the environment in which the guarantee wins, is the point. The clearest next steps are porting the v2 learned certificate into the browser under the same discipline, a larger browser held-out sample with per-scenario statistics, and a stronger learned roster (MERINA, Genet, and a browser port of the Comyco-style baseline that the simulator roster already contains).

---

## Data Availability

The evaluation artifacts (the frozen no-host-mount browser image and its FROM-image overlays for FC-ABR, the trained-Pensieve baseline and its model card, the FC-ABR controller stack and inlined frozen LCB weights, the simulator proof-of-concept code with self-tests, the exact-DP feasibility reports, the safety-layer ablation image and results, the committed deterministic scorer, and per-file sha256 manifests) are pinned on disk with hashes and are prepared for deposit. The v2 system of Sections 5.4 to 5.6 is additionally a self-contained typed Python package (87 unit tests, continuous integration, a one-command pipeline reproducing the complete-roster evaluation from scratch, per-run configuration manifests, and the frozen evidence set including raw per-session data, the robustness sweeps, and the fair-Pensieve training log). No public repository or DOI exists yet; the complete artifact bundle will be deposited in a public archive on acceptance, and is available from the author on request in the interim. [[PENDING: public artifact URL / DOI to be assigned on deposit]]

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

[24] N. H. Rotman, M. Schapira, and A. Tamar, "Online Safety Assurance for Learning-Augmented Systems," in Proc. ACM Workshop on Hot Topics in Networks (HotNets), 2020. (Published HotNets title; the extended preprint arXiv:2010.03625 carries the title "Online Safety Assurance for Deep Reinforcement Learning.")

[25] L. Lindemann, M. Cleaveland, G. Shim, and G. J. Pappas, "Safe Planning in Dynamic Environments Using Conformal Prediction," IEEE Robotics and Automation Letters, 2023 (arXiv:2210.10254).

[26] A. D. Ames, X. Xu, J. W. Grizzle, and P. Tabuada, "Control Barrier Function Based Quadratic Programs for Safety Critical Systems," IEEE Transactions on Automatic Control, vol. 62, no. 8, pp. 3861-3876, 2017.

[27] L. Sha, "Using Simplicity to Control Complexity," IEEE Software, vol. 18, no. 4, pp. 20-28, 2001.

[28] I. Gibbs and E. J. Candès, "Adaptive Conformal Inference Under Distribution Shift," in Advances in Neural Information Processing Systems (NeurIPS), 2021 (arXiv:2106.00170).

[29] B. Hoffman, A. Dietmüller, A. Mishra, and L. Vanbever, "Into the Wild: Real-World Testing for ML-Based ABR," in Proc. 4th Workshop on Practical Adoption Challenges of ML for Systems (PACMI '25, co-located with ACM SOSP), 2025. DOI: 10.1145/3766882.3767186.

[30] A. Nik Khah and R. Prakash, "Risk as a Resource: Personalized 360° Streaming via Adaptive Conformal Prediction," in Proc. ACM Workshop on Network and Operating System Support for Digital Audio and Video (NOSSDAV), 2026, pp. 134-140. DOI: 10.1145/3798065.3798085.

[31] K. M. Cohen, S. Park, O. Simeone, and S. Shamai (Shitz), "Calibrating AI Models for Wireless Communications via Conformal Prediction," arXiv:2212.07775, 2023.

[32] D. Wu et al., "NetLLM: Adapting Large Language Models for Networking," in Proc. ACM SIGCOMM, 2024.

[33] ITU-T Recommendation P.1203, "Parametric Bitstream-Based Quality Assessment of Progressive Download and Adaptive Audiovisual Streaming Services over Reliable Transport," International Telecommunication Union, 2017.

[34] S. S. Krishnan and R. K. Sitaraman, "Video Stream Quality Impacts Viewer Behavior: Inferring Causality Using Quasi-Experimental Designs," in Proc. ACM Internet Measurement Conference (IMC), 2012.
