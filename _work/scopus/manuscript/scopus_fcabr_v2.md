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

# Feasibility-Certified Learned Adaptive Bitrate Control: A Stall-Freedom Certificate That Pareto-Dominates a Trained Pensieve in Simulation, and the Sim-to-Real Quality-Safety Trade It Pays in a Real Browser

**Author:** Pavlo Makohon [Institution, ORCID to be filled]

**Keywords:** adaptive bitrate streaming; quality of experience; stall-freedom certificate; buffer reachability; conformal prediction; cross-layer congestion precursor; reinforcement learning; sim-to-real gap; reproducible browser testbed; HLS; cloud video delivery

---

## Abstract

Learned adaptive-bitrate (ABR) controllers, from Pensieve onward, buy quality by tolerating occasional rebuffering, and they are usually judged by a mean quality-of-experience (QoE) number that rewards that trade. We ask a different question: can a learned ABR controller carry a formal, online stall-freedom guarantee, and if so, what does the guarantee cost? We answer it with FC-ABR, a controller that at every segment computes a certified-safe set of ladder rungs by a buffer-reachability recursion over a lower confidence bound (LCB) on channel throughput, and plays the highest-quality rung inside that set. We prove a lemma reducing stall-freedom to LCB coverage (a certified rung cannot stall as long as the realized throughput stays at or above its LCB), and we make the LCB a precursor-aware conformalized quantile regressor over causal cross-layer telemetry (queue delay, RTT, loss, cross-traffic, jitter), which anticipates bandwidth cliffs that a throughput-only bound cannot. The result is a three-part, deliberately honest contribution. First, in a segment-level simulator, at the project's primary rebuffering weight mu = R_max, FC-ABR Pareto-dominates a from-scratch trained Pensieve: higher mean QoE (about 4.54 vs about 4.30, interpolated at mu = 16) at roughly one third of the rebuffering (0.74 s vs 2.26 s), and the cross-layer precursor is worth +0.5 to +0.6 QoE over a throughput-only LCB at identical safety. Second, ported faithfully into a real Chromium / HLS.js browser testbed and evaluated on reserved held-out seeds {13, 37, 71, 91}, FC-ABR is the single most stall-free controller of six (mean 0.64 s of rebuffering, material stalls in 1 of 10 scenarios, versus Pensieve's 11.52 s and 9 of 10, an 18-fold reduction), yet its mean QoE at mu = R_max (3.88) sits below both the aggressive stall-trading Pensieve (5.12) and the heuristic LSTM controller advanced_full (4.17): FC-ABR does not win the mean-QoE race, and we say so. Third, we analyze the gap: real transport-timing variance forces the browser certificate to be far more conservative than the simulator one (delivered bitrate falls from 94% to 53% of Pensieve's), so the same guarantee that nets a QoE win in the modeled channel becomes a quality-safety trade a mean-QoE metric does not reward, a controlled instance of the simulator-bias thesis of Puffer and CausalSim. We support these results with a reproducible no-host-mount testbed, a competent trained-Pensieve baseline (a pre-declared convergence gate, +30.0% over the strongest self-tuned classic), exact clairvoyant dynamic-programming feasibility bounds cross-validated by in-browser replay, and a safety-layer ablation showing that hand-specified gates carry 98.5% of a comparable controller's rebuffering result. The value of FC-ABR is the formal guarantee, the simulator Pareto result, and the quantified sim-to-real characterization, not a headline QoE win.

<!-- EVIDENCE: browser held-out means (3.88/5.12/4.17, stalls 0.64/11.52/0.65, 1-of-10 vs 9-of-10, bitrate 3.38/6.43) - _work/fcabr/browser/calib2/score_heldout.json (computed over 10 traces, mu_primary=16); sim frontier + crossover - _work/fcabr/poc2_results.json + _work/fcabr/poc2_precursor_findings.md; ablation 98.5% - _work/scopus/ablation/ablation_findings.md; Pensieve gate +30.0% - _work/scopus/pensieve/REPORT.md; DP bounds - _work/new_paper_draft.md -->

---

## 1. Introduction

Adaptive-bitrate (ABR) control decides, one segment at a time, which quality rung of an encoded bitrate ladder a video player fetches, trading picture quality against the risk of a rebuffering stall. It is the client-side control loop of essentially all HTTP video delivery. In a cloud-served pipeline it is the one decision delegated to the client edge: a cloud origin and its content-delivery network produce, store, and fan out the encoded ladder and manifest, while only the player observes the instantaneous last-mile channel and must choose the rung. Improving that client-edge decision improves the QoE of a cloud-delivered service without touching the cloud back end, which is the concrete and bounded sense in which this work contributes to deploying information services in cloud environments (Section 2.4 states the boundary explicitly).

Learned ABR controllers are usually justified by scenario tables in which the learned policy beats classical heuristics on a mean-QoE metric. That framing hides a structural tension that this paper puts at the center. A single-policy controller with a fixed aggressiveness cannot be both aggressive on benign links (where grabbing the top rung is correct) and stall-free on bandwidth cliffs (where any over-commitment drains the buffer to zero). This project established that mutual exclusion empirically across many attempts (a safety-layer ablation over 80 sessions, repeated surgical controller edits, and three retrains, all reaching the same ceiling). A trained Pensieve resolves the tension in one direction: it is aggressive everywhere and accepts the stalls that follow. The question we pursue is whether the tension can instead be dissolved by construction, with a controller that is aggressive exactly when it can prove that aggression is safe.

<!-- EVIDENCE: single-policy mutual-exclusion ceiling - _work/FC_ABR_PLAN.md sec.1; ablation n=80 - _work/scopus/ablation/ablation_findings.md; retrain ceiling - _work/new_paper_draft.md sec.7 -->

FC-ABR is that controller. At each segment it computes, from a lower confidence bound (LCB) on channel throughput and the current buffer level, the set of ladder rungs whose worst-case buffer trajectory is provably nonnegative over a horizon; it then plays the highest-quality rung in that certified set. Aggression on benign links follows because the certified set includes the top rung when the channel can carry it; stall-freedom on cliffs follows by construction because the certificate refuses any rung it cannot prove safe. The guarantee is conditional (it holds while the realized throughput stays at or above the LCB), which turns the entire problem into calibrating a fade-aware throughput lower bound, and that is where a learned, cross-layer, conformalized predictor earns its place.

We were disciplined about not overselling this. The mechanism is genuinely new as a structure (an online buffer-reachability certificate over a calibrated LCB, wrapping a learned quality selector), but the honest scientific finding is two-sided and metric-dependent. In the simulator, at the project's primary rebuffering weight, the certificate wins outright. In a real browser, it does not: the certificate holds and makes FC-ABR the most stall-free controller we measured, but the conservatism that real transport timing demands costs enough bitrate that the mean-QoE metric ranks the stall-trading Pensieve above it. Both halves are results, and reporting only the first would be exactly the kind of simulator-flattered claim the field (Puffer, CausalSim) has learned to distrust.

**Contributions.** We make five, and we state each at its true, bounded strength.

1. **The FC-ABR mechanism (Section 3).** An online, per-segment buffer-reachability stall-freedom certificate over a throughput LCB, with a lemma that reduces the stall-freedom guarantee to LCB coverage; a precursor-aware conformalized quantile-regression LCB over causal cross-layer telemetry that anticipates cliffs a throughput-only bound cannot; and a learned quality-maximizing selector constrained to the certified set. This is a new composition, not a new learning algorithm, and Section 2 names every predecessor.

2. **A simulator Pareto result over a trained Pensieve (Section 5).** At the primary weight mu = R_max, FC-ABR achieves higher mean QoE than a from-scratch trained Pensieve at roughly one third of the rebuffering, in byte-identical episodes, on held-out seeds. The cross-layer precursor is the material ingredient: it lifts QoE by +0.5 to +0.6 at identical certificate safety over a throughput-only LCB.

3. **An honest sim-to-real characterization in a real browser (Sections 6 and 7).** On reserved held-out seeds, FC-ABR is the most stall-free of six controllers (18-fold less rebuffering than Pensieve) but its mean QoE is below Pensieve and below the heuristic advanced_full. We quantify why: real transport-timing variance forces a conservative certificate whose delivered bitrate is 53% of Pensieve's (versus 94% in simulation), so the guarantee becomes a quality-safety trade the mean metric does not reward.

4. **A reproducible testbed and a competent trained learned baseline (Section 4).** A self-contained, no-host-mount browser-in-the-loop testbed, and a from-scratch Pensieve (Mao et al. policy class, not the released weights) that clears a pre-declared convergence gate at +30.0% over the strongest self-tuned classic, so the learned comparison is not a strawman.

5. **Exact feasibility bounds and a safety-layer ablation (Sections 4.4 and 8).** An exact clairvoyant dynamic-programming (DP) upper bound with a certified numerical bracket, cross-validated for realizability by replaying the optimal schedule in the real player (certify-then-replay), which independently quantifies how much of a scenario's ceiling client-edge control can reach; and an ablation showing that a comparable controller's rebuffering result is 98.5% carried by hand-specified gates, which motivates replacing them with the FC-ABR certificate and justifies mu = R_max as the primary weight.

We state up front what we do not claim. FC-ABR is not the best controller by mean QoE in the browser; it is the most stall-free. There is no new learning algorithm. The strongest defensible claims are the formal guarantee, the simulator Pareto result, and the quantified sim-to-real gap, not "beats state of the art."

---

## 2. Related Work and Honest Positioning

### 2.1 Model-based, buffer-based, and rate-based control

Yin et al. [1] formulated ABR as model-predictive control (MPC) over a linear QoE objective that sums bitrate utility, a rebuffering penalty, and a smoothness penalty, and proposed setting the rebuffering weight to mu = R_max (the maximum ladder bitrate); RobustMPC hedges the throughput forecast with a confidence discount. This is the QoE family and the primary weight we adopt. BOLA [3] derives a buffer-level Lyapunov controller that is provably near-optimal for a utility objective and reported being within 84% to 95% of the offline optimum, a reminder that the offline optimum is the field's standard ceiling line. BBA [4] is the canonical buffer-based rule, and rate-based EWMA control is the simplest baseline. Our classical roster (EWMA, BOLA with cross-layer telemetry, RobustMPC) follows a fixed-roster, identical-player, identical-trace fairness protocol. Bentaleb et al. [19] survey the space.

RobustMPC is the closest classical relative of FC-ABR: both hedge against throughput uncertainty. The differences are structural. RobustMPC selects a single rung by optimizing QoE under a point throughput discount; FC-ABR computes a certified set of safe rungs at a stated confidence level delta by a buffer-reachability argument and then optimizes quality only inside that set. RobustMPC has no stall guarantee and no learned quality optimizer within a safe region; FC-ABR has both. FESTIVE [20] and Oboe [5] (which auto-tunes controller parameters per network state) are adjacent tuning-centric approaches.

### 2.2 Learned ABR and its predecessors of our ingredients

Pensieve [2] trained a reinforcement-learning policy in a segment-level simulator and reported gains over MPC and BOLA, establishing learned ABR as a policy class; we compare against a faithful from-scratch re-implementation of it (Section 4.2). Comyco [7] imitates an offline instant-solver (an N-step lookahead over a virtual player), so a DP-style optimum already drives a shipped learned policy, which is directly relevant to our DP feasibility bound (Section 4.4). Puffer / Fugu (Yan et al. [6]) showed with a year-scale real-world deployment that in-situ learned control beats simulator-trained policies and that simulator results often fail to transfer to the wild; our sim-to-real finding (Section 7) is a controlled, single-testbed instance of that lesson. MERINA [11] (meta-reinforcement learning) and Genet [12] (automatic curriculum) are state-of-the-art efforts to improve exactly the cross-network generalization that remains hard for learned ABR. CS2P [13] contributes data-driven throughput prediction.

We claim no new mechanism and we name the predecessor of each FC-ABR ingredient explicitly, following an adversarial prior-art audit of this project.

<!-- EVIDENCE: prior-art mapping - _work/audit_full_20260715/E_novelty_priorart.md -->

- **The precursor-aware LCB** descends from cross-layer ABR. piStream [8] and CQIC [9] pioneered feeding lower-layer signals to ABR to anticipate collapse, but they read radio / physical-layer indicators (LTE CQI, resource utilization) that require SDR or radio access. Our precursor is a transport / application-observable construction (queue delay, jitter, loss, RTT trend, cross-traffic) computable in a browser, and its novelty is only in that specific, deployable feature set plus its conformal calibration, not in the idea of cross-layer anticipation. CS2P [13] and Fugu's transmission-time predictor [6] are the throughput-prediction lineage.
- **The conformal calibration** is Conformalized Quantile Regression (Romano et al. [14]) with a one-sided lower offset, itself grounded in conformal prediction [15]. Applying it to an ABR throughput lower bound is, to our knowledge, uncommon, but the method is standard.
- **The buffer-reachability certificate and the "quality within a safe set" structure** are an instance of safe reinforcement learning via shielding / action masking (Alshiekh et al. [16]; survey García and Fernández [17]), where a runtime layer restricts a learned policy to a safe action set. The novelty relative to a fixed shield is that our safe set is computed online from a probabilistic throughput bound by an explicit reachability argument with a confidence level, rather than being a precomputed automaton. Relative to a prior hand-specified safety layer in this project (Section 8), the certificate replaces bespoke gates with a principled online computation.
- **The offline-optimal DP as a ceiling** is textbook [1], [3], and Comyco [7] already uses a DP-style optimum as a teacher. What is fresh in Section 4.4 is the certify-then-replay realizability check, not the DP.

### 2.3 Simulator bias and the sim-to-real gap

CausalSim [10] (NSDI 2023) formalizes the failure our Section 7 measures: trace-driven simulators are biased, and replaying an intervention in simulation over-states its real performance. Our sim-to-real finding is a concrete, quantified instance, obtained by porting the same controller into a real player rather than by a causal-estimation framework. Puffer [6] is the empirical precedent for the same lesson at deployment scale.

### 2.4 The defensible delta, stated plainly

Ranked from most to least novel: (i) the FC-ABR mechanism as a composition (an online buffer-reachability certificate over a calibrated cross-layer LCB, constraining a learned quality selector), which is the paper's core and is a new structure even though each part has a predecessor; (ii) the sim-to-real characterization of what a hard stall-freedom guarantee costs a learned ABR controller under real transport, quantified against a trained Pensieve; (iii) the certify-then-replay feasibility check; (iv) the reproducible testbed and trained baseline (rigor, not novelty; Puffer set the real-world bar). We do not claim a new learning algorithm, and we do not claim a mean-QoE win. The cloud framing is bounded: FC-ABR is the client-edge rung-selection component of a cloud video pipeline, and the evaluation artifact is a cloud-deployable container; we do not model or optimize origin placement, CDN-node selection, autoscaling, or transcoding cost, and we do not overstate the tie.

---

## 3. The FC-ABR Mechanism

FC-ABR has three parts: a buffer-reachability stall-freedom certificate (Section 3.1) with a supporting lemma (Section 3.2), a precursor-aware conformalized LCB that feeds the certificate a fade-anticipating throughput lower bound (Section 3.3), and a learned quality-maximizing selector constrained to the certified set (Section 3.4).

<!-- EVIDENCE: full mechanism - _work/fcabr/browser/PROVENANCE.md sec.1; certificate + lemma - _work/fcabr/certificate.py, precursor_certificate.py; LCB - _work/fcabr/precursor_lcb.py; plan/novelty - _work/FC_ABR_PLAN.md sec.2-3 -->

### 3.1 The buffer-reachability certificate

Let the ladder have rungs r in {0, ..., 7} with real per-segment sizes size_bits(r, n) (the actual variable-bitrate HLS byte sizes, not a nominal constant-bitrate approximation), segment duration seg = 4.004 s, and buffer cap b_max = 15 s. Given the current buffer level b0, a lower confidence bound bw_lcb on channel goodput, and a conservative upper bound rtt_ub on round-trip latency, define the worst-case download time of rung r for the n-th future segment as

    dl(r, n) = size_bits(r, n) / bw_lcb + rtt_ub

and roll the worst-case buffer trajectory forward over a horizon H:

    b_{n+1} = min( b_max, max(0, b_n - dl(r, n)) + seg ),   b_0 = b0.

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

<!-- EVIDENCE: predictor architecture, CQR, features - _work/fcabr/poc2_precursor_findings.md sec.2; _work/fcabr/browser/PROVENANCE.md sec.1-2 -->

The cross-layer tier is causal because bufferbloat announces a fade: as a queue fills, RTT and queue delay inflate before throughput collapses. On an evening-congestion trace the queue delay ramps 42 to 180 ms, RTT 74 to 274 ms, cross-traffic share 0.17 to 0.69, and jitter 29 to 104 ms over roughly 11 s before the raw bandwidth cliffs (9573 to 4155 kb/s). Every cliff scenario in the suite carries this bufferbloat signature (measured lead at the drops: RTT +23 to +57 ms, queue +5 to +34 ms), while the two easy scenarios have zero drops and flat precursors. The precursor LCB reads the saturated queue and drops the bound ahead of the fade; the throughput-only LCB does not. Section 5.2 quantifies the resulting QoE gain.

<!-- EVIDENCE: bufferbloat precursor 42->180ms etc. - _work/fcabr/poc2_precursor_findings.md sec.1 -->

### 3.4 Learned quality within the certified set

Within the certified set the objective is simply the highest-quality rung, subject to the up-cap max_up. This is the "learned quality selector under a safe envelope" structure: the learned component (the conformal LCB) determines the safe set, and quality maximization inside it is a bounded action. The design deliberately moves the learning from an unconstrained argmax plus a stack of hand gates (the prior generation, Section 8) to a cleaner target: calibrate a fade-aware throughput lower bound, then act greedily for quality within the certificate. The reachability certificate turns the LCB's confidence level delta into an interpretable operating knob rather than an opaque policy parameter.

The operating point used as the browser default was frozen on simulator training seeds before any browser evaluation: horizon H = 1, delta in {0.2, 0.3}, max_up = 7 (the aggressive frontier end), which the simulator selected as the best quality-safety trade (Section 5). A hard-guarantee end (H = 5, delta = 0.2, max_up = 3) drives mid-play violations to zero at lower bitrate and is reported alongside.

<!-- EVIDENCE: frozen operating point + hard-guarantee end - _work/fcabr/poc2_results.json (headline_cfg, guarantee_cfg); _work/fcabr/browser/PROVENANCE.md sec.1 -->

---

## 4. Reproducible Testbed, Trained-Pensieve Baseline, and Feasibility Bounds

### 4.1 Browser-in-the-loop testbed, traces, and metrics

All browser evaluations run in a real player pipeline: a Chromium browser driving an HLS.js player against an 8-rung 4K ladder (200, 400, 800, 1500, 3000, 6000, 10000, 16000 kbps), 4-second segments, a 15 s buffer target, 120 s sessions with one telemetry tick per second, and network conditions replayed from trace files (bandwidth, RTT, queue delay, jitter, loss, cross-traffic per tick). Two properties matter. First, the environment is closed-loop: a rung choice changes download times, which change buffer state and the timing of every subsequent decision, so small policy changes produce diverging trajectories. Second, it is not frozen in time; the live testbed drifts over weeks, which is why every number in this paper is pinned to an archived image rather than a working tree.

<!-- EVIDENCE: testbed constants - _work/scopus/manuscript/scopus_draft_v1.md sec.4.1; _work/new_paper_draft.md sec.3.1; drift - _work/new_paper_draft.md sec.8.1 -->

**Trace suites.** The held-out suite is 10 scenarios spanning two easy stable links (office_wifi, stable_wifi), four medium disruptions (home_evening mild congestion, fake_recovery mobile, lte_5g handover, wifi_roam congested AP), and four hard cliffs (dsl_crosstalk, stadium congestion collapse, starlink obstruction, train_tunnel fades). Scenarios where no controller can avoid stalling are excluded by a trace-quality gate rather than farmed for wins.

**Metrics.** We use the linear QoE of Yin / Pensieve [1], [2]: QoE = mean q(R_n) - mu * (rebuffer s) / N - mean |q(R_{n+1}) - q(R_n)|, with q(R) = R in Mb/s. The **primary weight is mu = R_max = 16** (Yin's principle [1]); the **sensitivity weight is mu = 4.3** (Pensieve [2]). Section 8 gives an independent, evidence-based reason to treat mu = R_max as primary: at mu = 4.3, on this 16 Mb/s ladder, the metric ranks a policy that rebuffers for a mean of 29 s per 120 s session first, so it under-penalizes catastrophic stalls. The scorer is committed and deterministic (scripts/score_linear_qoe.py). Percentage claims are always reported with their denominators, because on the hard tier a best-classic denominator below 1 Mb/s inflates ratios.

<!-- EVIDENCE: metric formula, dual mu, mu=16 primary justification - _work/scopus/ablation/ablation_findings.md sec.7; _work/scopus/manuscript/scopus_draft_v1.md sec.4.3 -->

**Isolation.** The browser images are built FROM a frozen publication image (adaptivemlstreaming-isolated-runner, id 01fa487ab9ba) with no host source mounted, so the trace generator, QoE module, classical baselines, node_modules, and headless browser are byte-identical across controllers. The FC-ABR overlay adds only the controller stack (fcabrPolicy.js, inlined frozen weights, an ml.js dispatch case, and an index.html option) and inherits everything else unchanged, so advanced_full, Pensieve, and the four classics run exactly as in the frozen campaign.

<!-- EVIDENCE: FROM-frozen-image overlay, byte-identical inheritance - _work/fcabr/browser/PROVENANCE.md sec.5 -->

**Numerical fidelity of the port.** The JavaScript FC-ABR core was cross-checked against the frozen Python simulator over 600 randomized states times H in {1, 2, 5} including cold start: the CQR delta = 0.20 offset matched to 0.0, the LCB goodput bound to a maximum relative error of 8.2e-6 (float32 versus float64), the RTT upper bound to 0.0, with 0 of 4800 certified-set element mismatches and 0 of 1800 top-rung mismatches. The browser controller is byte-faithful to the validated simulator controller.

<!-- EVIDENCE: XCHECK PASS - _work/fcabr/browser/PROVENANCE.md sec.4 -->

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

---

## 5. Simulator Results: FC-ABR Pareto-Dominates a Trained Pensieve at mu = R_max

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

**Table 2. QoE versus the rebuffering weight mu (identical held-out episodes).**

| mu | FC-ABR H1 | FC-ABR H5 | Pensieve |
|---:|---:|---:|---:|
| 4.3 (sensitivity) | 4.849 | 4.176 | **5.182** |
| 8.0 | 4.752 | 4.099 | 4.903 |
| 10.0 | 4.699 | 4.057 | 4.753 |
| 12.0 | **4.646** | 4.016 | 4.602 |
| 20.0 | **4.435** | 3.849 | 3.999 |

<!-- EVIDENCE: metric-sensitivity table + crossover mu~11 - _work/fcabr/poc2_precursor_findings.md sec.4 -->

FC-ABR's QoE is near-invariant to mu (it has almost no rebuffering to penalize); Pensieve's collapses (it carries 2.26 s of real rebuffering). The aggressive FC-ABR configuration **overtakes Pensieve at mu approximately 11**. The project's primary weight is mu = R_max = 16, which lies between the mu = 12 and mu = 20 rows: at both bracketing points FC-ABR H1 leads (4.646 vs 4.602 at mu = 12; 4.435 vs 3.999 at mu = 20), so at mu = 16 FC-ABR H1 leads Pensieve by interpolation (approximately 4.54 vs approximately 4.30). Because FC-ABR's rebuffering (0.74 to 0.79 s) is below Pensieve's (2.26 s) at every mu (rebuffering is a physical quantity, weight-independent), **at mu = R_max FC-ABR Pareto-dominates the trained Pensieve: higher mean QoE and roughly one third the rebuffering, in byte-identical held-out episodes.** This is the simulator result. Its scope is exactly stated: it holds at mu >= approximately 11 and not at mu = 4.3, and the QoE value at mu = 16 is interpolated between two measured points rather than measured directly (see Section 9).

Per-scenario, the aggressive FC-ABR configuration wins 3 of 10 profiles at mu = 4.3 (it wins where Pensieve over-commits into a large stall, for example train_tunnel where Pensieve rebuffers 3.66 s and FC-ABR 0.85 s, and home_evening 1.20 s versus 0.49 s; it loses where Pensieve carries about twice the bitrate for a 1 to 2 s stall the mu = 4.3 metric barely penalizes). The easy tier is essentially matched (office 14.70 / stable 14.95 Mb/s, near Pensieve's 14.83 / 15.27, about 0 stall).

<!-- EVIDENCE: per-profile headline - _work/fcabr/poc2_results.json (headline.per_profile); poc2 findings sec.3 -->

### 5.2 The cross-layer precursor is the material ingredient

At an identical certificate and identical (near-zero) violation rate, swapping the throughput-only LCB for the precursor LCB lifts held-out QoE by **+0.620** (4.849 versus 4.229) at the aggressive operating point and **+0.541** (4.110 versus 3.569) at the hard-guarantee point, while also raising delivered bitrate (6.12 versus 5.93 Mb/s aggressive) and halving mid-play rebuffering (6.68 versus 8.62 s aggressive). The precursor drops the bound ahead of fades (zero mid-play stalls at H >= 2; at most 1.7% violations on the cliffs at the most aggressive setting) and recovers faster. This is the paper's central scientific measurement of the mechanism: the cross-layer information, not the certificate structure alone, is what moves the frontier.

<!-- EVIDENCE: precursor vs throughput ablation +0.620/+0.541 - _work/fcabr/poc2_results.json (headline.precursor/thr, guarantee.precursor/thr); poc2 findings sec.3 -->

The certificate is sound. At the hard-guarantee point (H = 5) mid-play certificate violations are 0.000 on every cliff scenario; at the aggressive point they are at most 1.7% (below the stated delta), with per-cliff conformal coverage in the 0.79 to 0.95 band. Overfitting is controlled: the predictor's fit-seed and calibration-seed coverage agree to about 0.003, so the calibration generalizes off the training seeds.

<!-- EVIDENCE: per-cliff coverage/violations, fit vs calib 0.003 - _work/fcabr/poc2_precursor_findings.md sec.2-3; _work/fcabr/poc2_results.json (cliff_coverage_headline) -->

---

## 6. Browser Results: Stall-Optimal, Not Mean-QoE-Dominant

We now port FC-ABR into the real browser testbed (Section 4.1) and evaluate all six controllers on the reserved held-out seeds {13, 37, 71, 91}, n = 4 per scenario, at the primary weight mu = R_max = 16. This is the decisive test, and it does not reproduce the simulator's Pareto win.

### 6.1 The honest held-out numbers

**Table 3. Six-controller browser held-out result (reserved seeds {13, 37, 71, 91}, 10 scenarios, mu = R_max = 16). Mean over 40 sessions per controller.**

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

### 6.2 The buffer-aware calibration that made the browser certificate viable

A naive port of the simulator certificate is not viable in the browser: a single global deflation (a fixed throughput multiplier kappa and a fixed buffer floor B_floor) either stalls on the cliffs or halves the bitrate on the abundant links, because the floor that banks a cliff runway also re-triggers on the natural draw-down of an abundant link's buffer cycle. The regimes do not separate by buffer depth (both span shallow to deep buffers); they separate by the certified bandwidth (the LCB reads 14 to 17 Mb/s on abundant links and collapses to 0.7 to 1.6 Mb/s on cliffs).

<!-- EVIDENCE: global-cal problem, regimes separate by LCB not buffer - _work/fcabr/browser/calib2/calib2_findings.md sec.1 -->

FC-ABR therefore uses a **buffer-and-precursor-aware deflation** that interpolates between two certificates already proven in the browser: a safety strength f in [0, 1] gates both levers, kappa_eff = 1 - (1 - kappaMin) * f and bFloor_eff = bFloorMax * f, with f = max(fLink, fBuf). The link term fLink rises as the certified sustainable rung falls (buffer-independent by design, so a firing precursor banks cushion before the drain, curing the horizon-1 myopia), and the narrow buffer term fBuf re-arms the floor only near an empty buffer as a jitter net against a precursor miss. The choice of max, not product, is forced by the deep-buffer-plus-firing-precursor corner (a cliff approach), where a deep buffer must not veto the precursor. Parameters were fit on training seeds only: kappaMin = 0.85 (restores browser LCB coverage from 0.717 to 0.922), bFloorMax = 5.0 s, with the link band (rLo = 4, rHi = 6) keeping abundant links sim-faithful and the cliffs at full safety. This is the concrete mechanism by which the browser certificate is more conservative than the simulator one, and Section 7 shows it is the source of the quality cost.

<!-- EVIDENCE: buffer-aware deflation f=max(fLink,fBuf), kappaMin 0.85, bFloorMax 5.0, coverage 0.717->0.922 - _work/fcabr/browser/calib2/calib2_findings.md sec.2-3 -->

### 6.3 Residual certificate violations on held-out data

The browser certificate is high-probability, not hard: on the held-out seeds it held (zero material mid-play stall) on 7 of 10 scenarios and left three residual violations, all on the hard tier: dsl_crosstalk about 0.8 s, starlink about 0.8 s, and stadium about 4.0 s of rebuffering. These are the scenarios where real transport timing pushed the realized throughput below its LCB (the lemma's precondition failed), and stadium in particular is a genuine congestion collapse. We report the certificate as an empirically high-probability guarantee in the browser, consistent with the plan's own honest risk that browser variability could break a hard guarantee, and consistent with the field's experience (Puffer) that simulator-tight guarantees loosen under real transport.

<!-- EVIDENCE: 3 residual violations dsl 0.8s / stadium 4.0s / starlink 0.8s; office recovered 12.92 - _work/fcabr/browser/calib2/campaign_findings.md -->

---

## 7. The Sim-to-Real Gap: What the Guarantee Costs Under Real Transport

The two preceding sections give the same controller opposite verdicts at the same primary weight: in the simulator FC-ABR Pareto-dominates Pensieve at mu = R_max, and in the browser it is stall-optimal but its mean QoE falls below Pensieve. The flip is the sim-to-real gap, and it has a single, quantified cause: the delivered bitrate the certificate can safely admit.

**Table 4. The same certificate, two environments, mu = R_max. FC-ABR versus Pensieve.**

| Quantity | Simulator (seed 999, n=40) | Browser (reserved seeds, n=40) |
|---|---|---|
| FC-ABR mean QoE | approximately 4.54 (interpolated) | 3.88 |
| Pensieve mean QoE | approximately 4.30 (interpolated) | 5.12 |
| QoE verdict | FC-ABR Pareto-wins | Pensieve wins the mean |
| FC-ABR rebuffering | 0.74 to 0.79 s | 0.64 s (mean), 6.39 s total |
| Pensieve rebuffering | 2.26 s | 11.52 s (mean), 115.21 s total |
| FC-ABR bitrate as % of Pensieve | 94% (6.12 / 6.54 Mb/s) | 53% (3.38 / 6.43 Mb/s) |

<!-- EVIDENCE: sim bitrate 6.125/6.5365 (94%) - _work/fcabr/poc2_results.json; browser 3.38/6.43 (53%) - score_heldout.json; sim QoE interpolation - Table 2 -->

In the modeled channel the certificate costs almost no bitrate: FC-ABR delivers 94% of Pensieve's bitrate (6.12 versus 6.54 Mb/s), so its near-total stall elimination nets a QoE win once rebuffering is priced at mu = R_max. In the browser the certificate must give up far more: FC-ABR delivers only 53% of Pensieve's bitrate (3.38 versus 6.43 Mb/s), because to keep the guarantee under real transport-timing variance the buffer-aware calibration (Section 6.2) deflates the throughput bound (kappa down to 0.85) and banks a buffer floor, which caps the rung it may play on exactly the abundant and medium links that carry the highest absolute QoE. The stall elimination is preserved (18-fold less rebuffering), but at mu = R_max the bitrate deficit on the high-QoE scenarios outweighs the stall saving on the low-QoE ones, and the mean falls below the aggressive Pensieve.

Three transport realities force the extra conservatism, none of which the frictionless simulator models. First, the browser shaping and fragment-completion path adds a loss-dependent delivery delay that the certificate's RTT upper bound does not explicitly model, so the LCB margin must absorb it. Second, HLS fragment delivery lacks the simulator's generous fetch-ahead, so a schedule that just clears the buffer in simulation can miss in the browser (the same effect that collapsed the clairvoyant fake_recovery replay from 4.68 to -0.38 in Section 4.4). Third, closed-loop timing jitter means the realized download time occasionally exceeds even a conservative bound (the three residual violations of Section 6.3). The certificate responds correctly, by deflating, and the deflation is the quality cost.

This is a controlled instance of the simulator-bias thesis. Puffer [6] found that simulator-trained policies fail to transfer to the wild; CausalSim [10] formalized that a trace-driven simulator over-states the real performance of a replayed intervention. FC-ABR is the intervention here, and the measurement is clean because it is the identical, byte-faithful controller (Section 4.1) evaluated in both environments: the guarantee transfers (FC-ABR stays the most stall-free controller), but the quality it can safely deliver does not, and a mean-QoE metric that does not weight the safety highly (Section 8 shows mu = R_max is already a stall-sensitive choice, and even it does not tip the mean) does not reward the trade. The honest reading is not that the certificate failed; it is that a hard stall-freedom stance costs real bitrate under real transport, and whether that is worth it is a metric and product judgment, not an engineering one.

---

## 8. Ablation: A Hand-Specified Safety Layer Carries the Rebuffering Result

FC-ABR's certificate replaces the hand-specified safety gates of the prior controller generation (advanced_full, an LSTM whose model rung is passed through a stack of capacity caps, a volatility over-commit cap, a capture climb, and clamps). An ablation of that prior generation, on its own frozen model over 80 paired sessions (10 scenarios times 8 seeds, both arms in the same container against a byte-identical trace), motivates FC-ABR and independently justifies mu = R_max.

<!-- EVIDENCE: ablation protocol, provenance, 80 paired cells - _work/scopus/ablation/ablation_findings.md sec.2-3 -->

Removing the hand-specified layer while keeping the same trained model and its learned stall-risk head multiplies total rebuffering from 35.99 s to 2328.94 s (a factor of about 65, a **-98.5%** attribution to the layer) and raises the share of stalling sessions from 17 of 80 to 69 of 80. The failure mode is over-commitment, not oscillation: the un-gated model performs fewer level switches (7.86 versus 9.50) and holds 2.2 times the bitrate (8.06 versus 3.70 Mb/s), which is correct on easy links and drains the buffer on medium and hard links. So the learned model, including its own trained stall-risk veto, does not by itself keep playback continuous; the hand-specified gates do.

<!-- EVIDENCE: 35.99->2328.94s (-98.5%), 17/80->69/80, over-commitment not oscillation - _work/scopus/ablation/ablation_findings.md sec.1,5,6 -->

Two findings from this ablation shape the present paper. First, **the safety machinery carries the rebuffering result** (98.5% of it), which is exactly why FC-ABR replaces bespoke gates with a principled online certificate: if hand gates are load-bearing, a formal guarantee is the honest way to supply continuity. Second, the layer produces **no significant net QoE gain** at mu = R_max (mean +0.49 Mb/s, p = 0.298, and p = 0.695 cluster-robust), because the continuity it buys on medium and hard links is nearly cancelled by 6.12 Mb/s of quality it forfeits on easy links; this is the same quality-safety trade FC-ABR pays, seen in an earlier controller. Third, and decisively for our metric choice, at mu = 4.3 the un-gated model wins 10 of 10 scenarios (p = 1.4e-14) despite rebuffering for a mean of 29 s per 120 s session: mu = 4.3 on a 16 Mb/s ladder under-penalizes catastrophic rebuffering to the point of ranking a policy no user would tolerate first, which is the independent, evidence-based reason we treat **mu = R_max as the primary weight** throughout.

<!-- EVIDENCE: +0.49 p=0.298, easy-tier -6.12 Mb/s, mu=4.3 ranks 29s-stall policy first p=1.4e-14 -> mu=R_max primary - _work/scopus/ablation/ablation_findings.md sec.5,7 -->

---

## 9. Threats to Validity and Honest Limitations

**Interpolated simulator QoE at mu = R_max.** The simulator Pareto claim (Section 5.1) rests on a QoE value at mu = 16 that is interpolated between measured points at mu = 12 and mu = 20, not measured directly at mu = 16. The interpolation is bracketed (FC-ABR H1 leads Pensieve at both endpoints) and the rebuffering advantage is measured and weight-independent, so the Pareto conclusion is robust to the interpolation; but the precise QoE margin (approximately 4.54 versus approximately 4.30) is an estimate, and the claim is explicitly scoped to mu >= approximately 11 (Pensieve wins at mu = 4.3). A direct mu = 16 simulator rescore would remove this caveat and is the single cleanest follow-up.

<!-- EVIDENCE: crossover mu~11, mu=12/mu=20 bracket - _work/fcabr/poc2_precursor_findings.md sec.4 -->

**Small browser held-out sample.** The decisive browser result is n = 4 seeds per scenario (40 sessions per controller) on reserved seeds. The ranking (Pensieve > BOLA / advanced_full > FC-ABR > RobustMPC > EWMA by mean QoE, FC-ABR most stall-free) is large in effect and consistent with the mechanism, but we do not report per-scenario significance tests at n = 4, and single-seed scenario flips are possible on the hard tier. The stall-optimality claim (18-fold less rebuffering than Pensieve, 1 of 10 versus 9 of 10) is not marginal and does not depend on the small sample.

<!-- EVIDENCE: n=4/trace - _work/fcabr/browser/calib2/score_heldout.json -->

**The browser guarantee is high-probability, not hard.** Three residual certificate violations remain on the held-out cliffs (dsl about 0.8 s, starlink about 0.8 s, stadium about 4.0 s; Section 6.3). Under real transport the lemma's precondition (realized throughput at or above the LCB) is not guaranteed, so the browser certificate is an empirically high-probability guarantee. We frame it as such rather than as a hard guarantee.

**Simulator fidelity and metric dependence.** The simulator does not model the browser's loss-dependent delivery delay or its fragment-delivery timing (Section 7), which is why no simulator number is quoted as browser-achievable; the sim-to-real gap is measured, not assumed. All results are metric-dependent by construction: FC-ABR wins the mean at mu >= approximately 11 in simulation and never in the browser at the tested weights, and we report both mu = R_max and mu = 4.3 and disclose every place the verdict changes with mu.

**Scope.** One player stack (HLS.js / Chromium), one ladder, 120 s sessions, emulated network replay, a single-machine testbed. FC-ABR has no trained policy parameters beyond the frozen LCB, so it cannot overfit the eval seeds, but the LCB was fit on this project's synthetic profiles and the precursor channel is the project's telemetry model; the cross-layer anticipation depends on a bufferbloat signature that real bandwidth-only recordings may not carry, so we make no claim of transfer to arbitrary real networks. The trained Pensieve is competent in its own environment, not a claim about Mao et al.'s deployed system (Section 4.2). We did not compare against Comyco, MERINA, or Genet; a stronger learned roster is future work.

**Novelty scope.** There is no new learning algorithm. The mechanism is a new composition of a buffer-reachability certificate, a conformal cross-layer LCB, and safe-set-constrained quality selection, each with a named predecessor (Section 2). We do not claim to beat state of the art on mean QoE, and the browser result is the reason we do not.

---

## 10. Conclusion

We asked whether a learned ABR controller can carry a formal, online stall-freedom guarantee, and what the guarantee costs. FC-ABR answers the first question yes: an online buffer-reachability certificate over a precursor-aware conformalized throughput lower bound, with a lemma that reduces stall-freedom to LCB coverage, admits the highest-quality rung it can prove safe and refuses the rest. In a segment-level simulator, at the project's primary rebuffering weight mu = R_max, this certificate Pareto-dominates a from-scratch trained Pensieve, delivering higher mean QoE at roughly one third of the rebuffering, and the cross-layer precursor is the ingredient that makes it work (+0.5 to +0.6 QoE over a throughput-only bound at identical safety).

The answer to the second question is the paper's honest core. Ported byte-faithfully into a real browser and evaluated on reserved held-out seeds, FC-ABR is the most stall-free of six controllers, cutting total rebuffering 18-fold below the trained Pensieve, yet its mean QoE at mu = R_max (3.88) falls below both Pensieve (5.12) and the heuristic advanced_full (4.17). FC-ABR does not win the mean-QoE race, and the reason is measured, not hidden: real transport-timing variance forces the certificate to be conservative (delivered bitrate drops from 94% to 53% of Pensieve's), so the same guarantee that nets a QoE win in the modeled channel becomes a quality-safety trade that a mean-QoE metric does not reward. This is a controlled instance of the sim-to-real lesson of Puffer and CausalSim, obtained with the identical controller in both environments.

The contribution is therefore the formal guarantee, the simulator Pareto result, and the quantified sim-to-real characterization, supported by a reproducible testbed, a competent trained baseline, exact feasibility bounds with a browser-replay realizability check, and an ablation showing hand gates carry a comparable controller's rebuffering result. For learned ABR, a hard stall-freedom certificate is achievable and Pareto-optimal in the modeled channel, but under real transport it buys safety at a bitrate cost that the field's default metric prices as a loss. Naming that cost precisely, rather than reporting only the environment in which the guarantee wins, is the point. The clearest next steps are a direct mu = R_max simulator rescore to remove the one interpolation, a larger browser held-out sample with per-scenario statistics, a bounded-rebuffer (soft) certificate tuned directly to the deployed metric, and a stronger learned roster (Comyco, MERINA, Genet).

---

## Data Availability

The evaluation artifacts (the frozen no-host-mount browser image and its FROM-image overlays for FC-ABR, the trained-Pensieve baseline and its model card, the FC-ABR controller stack and inlined frozen LCB weights, the simulator proof-of-concept code with self-tests, the exact-DP feasibility reports, the safety-layer ablation image and results, the committed deterministic scorer, and per-file sha256 manifests) are pinned on disk with hashes and are prepared for deposit. No public repository or DOI exists yet; the complete artifact bundle will be deposited in a public archive on acceptance, and is available from the author on request in the interim. [[PENDING: public artifact URL / DOI to be assigned on deposit]] [[PENDING: author affiliation and ORCID]]

---

## References

[1] X. Yin, A. Jindal, V. Sekar, and B. Sinopoli, "A Control-Theoretic Approach for Dynamic Adaptive Video Streaming over HTTP," in Proc. ACM SIGCOMM, 2015.

[2] H. Mao, R. Netravali, and M. Alizadeh, "Neural Adaptive Video Streaming with Pensieve," in Proc. ACM SIGCOMM, 2017.

[3] K. Spiteri, R. Urgaonkar, and R. K. Sitaraman, "BOLA: Near-Optimal Bitrate Adaptation for Online Videos," in Proc. IEEE INFOCOM, 2016.

[4] T.-Y. Huang, R. Johari, N. McKeown, M. Trunnell, and M. Watson, "A Buffer-Based Approach to Rate Adaptation: Evidence from a Large Video Streaming Service," in Proc. ACM SIGCOMM, 2014.

[5] Z. Akhtar, Y. S. Nam, R. Govindan, S. Rao, J. Chen, E. Katz-Bassett, B. Ribeiro, J. Zhan, and H. Zhang, "Oboe: Auto-tuning Video ABR Algorithms to Network Conditions," in Proc. ACM SIGCOMM, 2018.

[6] F. Y. Yan, H. Ayers, C. Zhu, S. Fouladi, J. Hong, K. Zhang, P. Levis, and K. Winstein, "Learning in situ: a randomized experiment in video streaming (Fugu/Puffer)," in Proc. USENIX NSDI, 2020.

[7] T. Huang, C. Zhou, R.-X. Zhang, C. Wu, X. Yao, and L. Sun, "Comyco: Quality-Aware Adaptive Video Streaming via Imitation Learning," in Proc. ACM Multimedia, 2019.

[8] X. Xie and X. Zhang, "piStream: Physical Layer Informed Adaptive Video Streaming over LTE," in Proc. ACM MobiCom, 2015.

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

[21] R. Nica et al., "abrcc: Cross-Layer Adaptive Bitrate Streaming over QUIC and DASH.js," 2020. [Online]. Available: github.com/danalex97/abrcc
