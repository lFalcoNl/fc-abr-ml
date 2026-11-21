<!-- ============================================================================
SCOPUS MANUSCRIPT DRAFT v1 (2026-07-21)
Target: Scopus Q3/Q4 networking / multimedia journal (e.g., IEEE Access,
Multimedia Tools and Applications, Journal of Network and Computer Applications).
Synthesised from three evidence bodies, all traceable to on-disk artifacts:
  - _work/new_paper_draft.md  (exact-DP feasibility + browser-replay; the lead)
  - _work/scopus/pensieve/REPORT.md + pensieve_model_card.json  (trained baseline)
  - _work/scopus/ablation/ablation_findings.md  (safety-envelope ablation)
Style rule (project): NO em dashes anywhere; comma / colon / parentheses instead.
NO number below is invented. Every campaign-dependent number is marked [[PENDING]].
============================================================================ -->

# A Feasibility-Certified, Reproducibly-Evaluated Learned ABR Controller for Client-Edge Cloud Video Delivery: Clairvoyant Bounds, Browser-Reality Validation, a Trained-Pensieve Comparison, and a Safety-Envelope Ablation

**Author:** Pavlo Makohon `[Institution, department, ORCID to be filled by author]`

**Companion paper (referred to below as [P1]):** P. Makohon, "Machine Learning-Based Adaptive Bitrate Control for QoE-Aware 4K Ultra-High-Definition Streaming in Cloud Environments" (2026, under submission). This manuscript extends [P1] with (i) a feasibility-certification methodology, (ii) a first-class trained learned-ABR baseline, and (iii) an architecture ablation that quantifies which part of the system carries the headline result.

---

## What remains before submission (draft-tracking note, remove before formatting)

This is a v1 skeleton. Two classes of items are outstanding.

**A. Campaign numbers (in flight, not invented here).** A five-controller held-out campaign (EWMA, RobustMPC, BOLA+telemetry, trained Pensieve, and the proposed controller) is running in the pinned image `adaptivemlstreaming-pensieve-runner` (`f6a24aa702ce...`, built FROM the frozen publication image `01fa487ab9ba`). Every location in this draft that needs a number from that campaign is marked `[[PENDING: ...]]` or, for the headline table, `[[CAMPAIGN RESULTS PENDING: 5-controller n=80 table + advanced-vs-Pensieve Wilcoxon]]`. The specific pending quantities are:
- the five-controller per-scenario QoE table at mu = R_max and mu = 4.3 (n = 80 sessions, 10 scenarios x 8 seeds);
- the paired advanced_full vs. pensieve_trained Wilcoxon (both mu), with BH-FDR across scenarios and bootstrap CIs, plus per-scenario win/tie/loss;
- the campaign-wide advanced_full reproduction-vs-frozen drift (the mean-over-cells sanity check on the shared trace);
- the campaign-wide 0-trip confirmation of Pensieve's inference deadline.

**B. Author-only administrative items (cannot be completed programmatically).**
- git remote and a public code/data repository (currently none exists);
- artifact DOI: mint a Zenodo/OSF record from the deposit package in `_work/scopus/artifact/`, then paste the DOI into the Data Availability statement of both this manuscript and [P1];
- ORCID, institution, department, and author affiliation;
- venue-specific reference formatting (the list below is order-of-citation and complete in content, but not yet styled to a target template).

---

## Abstract

Learned adaptive-bitrate (ABR) controllers are routinely reported to beat heuristic baselines, yet two questions are rarely answered rigorously: how much headroom actually exists above the baselines on a given scenario, and how much of a deployed learned controller's benefit is contributed by the learned policy itself rather than by the hand-specified safety machinery wrapped around it. We address both in a single, strictly-provenanced, reproducible browser-in-the-loop testbed for 4K streaming. First, we present a feasibility-certification methodology: an exact clairvoyant dynamic-programming (DP) bound over the evaluation dynamics, delivered with a certified two-sided numerical bracket (executable lower bound less than or equal to the true optimum less than or equal to a grid upper bound; all brackets at most 0.007 QoE units), and then cross-validated for realizability by replaying the certified-optimal schedule inside the real HLS.js player. The two-sided outcome is the point: the method refuted an apparent heuristic-sweep ceiling on one scenario (certified optimum +24.9% above the target bar, and the replayed schedule reaches the bar in-browser, 8.68 greater than or equal to 7.73) while exposing a second scenario's simulator optimum as unrealizable under real transport (a certified 4.68 collapsing to -0.38 with 37 to 53 s of rebuffering when replayed). Second, we compare the proposed controller against a genuinely trained learned baseline: a faithful re-implementation of the Pensieve policy class (Mao et al., 2017), trained from scratch on this project's own training-seed traces (not the released weights), which clears a pre-declared convergence gate against self-tuned classical baselines in its own segment-level simulator (+30.0% over the strongest tuned classic). The head-to-head between the proposed controller and this trained agent runs in the shared browser testbed and is reported honestly `[[CAMPAIGN RESULTS PENDING]]`. Third, an architecture ablation (10 scenarios x 8 seeds = 80 paired sessions) isolates the hand-specified causal safety envelope: removing it while keeping the same trained model multiplies total rebuffering by roughly 65 times (36.0 s to 2328.9 s) and raises the share of stalling sessions from 17/80 to 69/80, but produces no significant net QoE gain at the primary weighting (mean +0.49 Mb/s, p = 0.298) because it costs 6.12 Mb/s of quality on easy links. We therefore describe the system precisely, as a learned quality selector operating under a hand-specified safety envelope that carries the rebuffering result, and we position it, honestly and concretely, as the client-edge decision component of a cloud video-delivery pipeline together with a cloud-deployable reproducible evaluation artifact. The novelty is a tasteful recombination plus unusually honest evaluation discipline, not a new algorithmic mechanism; we say so, and name the prior art (Fugu, piStream, CQIC, Pensieve, Comyco, CausalSim, safe-RL shielding) throughout.

**Keywords:** adaptive bitrate streaming; quality of experience; cloud video delivery; feasibility bounds; dynamic programming; LSTM; reproducibility; browser testbed; HLS; learned baselines

---

## 1. Introduction

Adaptive-bitrate (ABR) control decides, segment by segment, which rung of a bitrate ladder a video player should fetch, trading picture quality against the risk of a rebuffering stall. It is the client-side control loop of essentially all modern HTTP video delivery, and in a cloud-served pipeline it is the one component that runs at the client edge rather than in the cloud: the origin and the content-delivery network (CDN), typically cloud-hosted, produce and store the encoded ladder and the manifest, while the ABR controller in the player adapts the delivered quality to last-mile conditions the cloud cannot directly observe. Improving that client-edge decision therefore directly improves the quality of experience (QoE) of a cloud-delivered information service without changing the cloud back end, which is the concrete sense in which this work contributes to the deployment of information services in cloud environments (Section 3.4 makes the boundary explicit and states what we do not claim).

Learned ABR controllers, from Pensieve [2] onward, are usually justified by scenario tables in which the learned policy beats classical heuristics [1], [3], [4]. Our companion paper [P1] followed that template with unusually strict provenance: a five-head LSTM controller with a cross-layer congestion-precursor input, evaluated closed-loop in a real HLS.js browser player inside an isolated, no-host-mount Docker environment, on held-out seeds, with a committed deterministic scorer. On the frozen four-seed protocol [P1] reported 10 of 10 scenario wins at the cited linear QoE with rebuffering weight mu = R_max (mean QoE 4.24 vs. 2.26 / 2.99 / 3.05 for EWMA / RobustMPC / BOLA+telemetry), a 97.6% rebuffering reduction (2.0 s vs. 81.8 s classical mean), 92.3% fewer stall events, and paired-Wilcoxon significance at BH-FDR p at most 3.3e-7 against every baseline, while disclosing that at the mu = 4.3 sensitivity weight the per-scenario win count drops to 6 of 10 (aggregate advantage still significant, p at most 0.021). A pre-registered eight-seed extension confirmed the pattern at 9 of 10 wins (4.16 vs. 2.35 / 3.01 / 3.05; 95.3% rebuffering reduction; BH-FDR p at most 4.3e-11), with the evening-congestion near-parity reversing to about -4% and reported openly.

That work, and the field template it followed, leave three questions that this paper answers.

**Q1: Are thin margins ceilings or artifacts?** Two [P1] scenarios had the thinnest margins. A 21-policy heuristic teacher sweep, including a future-knowledge lookahead heuristic, suggested both were near a ceiling. But a heuristic sweep is only a lower bound on what an ideal controller could do. Is the ceiling physics, or an artifact of the sweep?

**Q2: Does the advantage survive a learned competitor, at scale?** [P1] benchmarks only three classical heuristics. A learned-ABR paper that compares only to classical control invites the obvious objection that Pensieve settled the classical comparison in 2017. Does the proposed controller hold up against a genuinely trained learned baseline in the same testbed, and can we characterize when it wins rather than claiming it wins everywhere?

**Q3: What carries the result, the model or the safety layer?** The deployed controller is a learned model wrapped in a hand-specified runtime safety envelope. Reviewers reasonably ask how load-bearing that hand-specified layer is. If we remove it and keep the same model, does the headline rebuffering result survive, and if so, to whose credit?

We make four contributions.

1. **A feasibility-certification methodology for ABR evaluation (Section 5).** An exact clairvoyant DP over the evaluation dynamics, with a proven numerical bracket (all brackets at most 0.007 QoE units at grid step h = 0.005), cross-validated by replaying the optimal schedule in the real browser testbed. The two-sided outcome is the value: the method refuted a false ceiling (a certified +24.9% of reachable headroom, confirmed in-browser at 8.68 greater than or equal to 7.73) and falsified a bound's realizability (a certified +63.2% in-sim headroom collapsing to -0.38 in-browser with 37 to 53 s of stalls). Apparent ceilings can be heuristic artifacts; apparent headroom can be simulator fiction; the method detects both.

2. **A first-class trained learned-ABR baseline (Section 6).** A faithful, from-scratch re-implementation of the Pensieve policy class, trained only on training-seed traces, that clears a pre-declared convergence gate against self-tuned BOLA and RobustMPC in its own simulator (+30.0% over the strongest tuned classic, 35 of 40 held-out-offset episodes, Wilcoxon p = 6.6e-7), establishing it as a competent, non-strawman learned competitor rather than an under-trained one. The direct head-to-head against the proposed controller is a same-testbed campaign, reported exactly as the data lands `[[CAMPAIGN RESULTS PENDING]]`.

3. **An architecture ablation that locates the result (Section 7).** Removing the hand-specified safety envelope from the published controller, on the same model, traces, and testbed, multiplies rebuffering by roughly 65 times and pushes 69 of 80 sessions into stalling, yet yields no significant net QoE gain at the primary weighting (p = 0.298) because it forfeits 6.12 Mb/s of quality on easy links. The honest reading, which we adopt, is that the controller is a learned quality selector under a hand-specified safety envelope, and that the envelope, not the learned policy alone, supplies the continuity that produces the rebuffering headline.

4. **An empirical win-rule and a negative generalization result (Sections 6.4 and 8).** A regime-aware successor controller holds a statistically significant aggregate QoE advantage over all three classical baselines across 70 held-out sessions, and its wins concentrate exactly where its design predicts (survivable disruptions with learnable precursors) while it loses on abrupt severe fades. Three scenario-coverage retrains, run under a pre-declared acceptance gate, all failed it: near-perfect training-seed fit with zero held-out-seed transfer twice, and a conservation-of-wins trade once. We shipped the lower-fitting model.

We state up front what this paper does not claim. There is no new algorithmic mechanism: every ingredient has a clear predecessor (Section 2). The learned model on its own does not beat the classics on hard links (Section 7). The strongest defensible claims are the certified-then-replayed feasibility result, the same-testbed comparison against a competent learned baseline, the honest ablation, and the characterized win-rule, not "wins everywhere."

## 2. Related Work and Positioning

**Model-based and buffer-based control.** Yin et al. [1] formulated ABR as model-predictive control over a QoE objective combining bitrate utility, rebuffering, and smoothness, the linear QoE family used throughout this paper, and proposed setting the rebuffering weight mu = R_max; RobustMPC hedges the throughput forecast with a confidence discount. BOLA [3] derives a buffer-level Lyapunov controller provably near-optimal for a utility objective and reported being within 84 to 95% of the offline optimum, a useful reminder that the offline optimum is the field's standard ceiling line. BBA [4] is the canonical buffer-based rule. Our classical roster (EWMA throughput control, BOLA with cross-layer telemetry, RobustMPC) follows [P1]'s fairness protocol: fixed roster, identical player, identical traces and seeds.

**Learned ABR.** Pensieve [2] trained an RL policy in simulation and reported gains over MPC and BOLA, establishing learned ABR as a policy class; we compare against a faithful re-implementation of it (Section 6). Oboe [5] auto-tunes controller parameters per network state. Comyco [7] imitates an offline "instant solver" (an N-step lookahead over a virtual player), that is, a DP-style optimum already drives a shipped learned policy, which is directly relevant to both our DP-informed teacher labels and our feasibility bound. Puffer / Fugu (Yan et al. [6]) showed, with a year-scale real-world deployment, that in-situ learned control beats simulator-trained policies and that simulator results often fail to transfer to the wild. MERINA [11] (meta-RL) and Genet [12] (automatic curriculum) are state-of-the-art efforts to improve exactly the cross-network generalization our Section 8 studies as a negative result. CS2P [13] provides the data-driven throughput prediction that contextualizes our predictor head.

**Where our ingredients come from (honest novelty).** We claim no new mechanism, and we name the predecessors of each ingredient.
- The *per-rung stall-risk head* refines Fugu's [6] probabilistic transmission-time predictor, which is itself a calibrated rebuffer-risk estimator; our variant is per-rung and co-trained with the policy, a design refinement, not a first.
- The *cross-layer congestion precursor* follows piStream [8] and CQIC [9], which pioneered feeding lower-layer signals to ABR to anticipate collapse. Those works read radio/PHY (CQI) signals that require SDR or radio access; our precursor is a transport/application-observable construction (queue delay, jitter, loss, RTT-trend, cross-traffic relative to a slow baseline) computable in-browser, which is more deployable but not conceptually first.
- The *safety envelope* (a runtime shield that can only lower the rung) is safe-RL shielding / action-masking [14], an established pattern; the specific gate composition is bespoke tuning, and Section 7 measures its exact contribution rather than selling it as novel.
- The *offline-optimal DP as a ceiling* is textbook [1], [3], and Comyco [7] already uses a DP-style optimum as an imitation teacher. What is fresh in Section 5 is not the DP but the certify-then-replay realizability check.

**Simulator bias.** CausalSim [10] (NSDI 2023 best paper) formalizes precisely the failure our replay demonstrates: trace-driven simulators are biased, and replaying an intervention in simulation over-states real performance. Our fake_recovery collapse (a certified 4.68 to -0.38 when replayed in-browser) is a concrete, quantified instance of the CausalSim thesis, obtained by a lightweight per-scenario check rather than a full causal-estimation framework.

**The defensible delta, stated plainly.** Ranked most to least novel: (i) the certify-then-replay realizability check (freshest, and narrow); (ii) the reproducible isolated browser-in-the-loop testbed with a pre-registered multi-seed, metric-dependence-disclosed protocol (rigor, not novelty; Puffer [6] set the real-world bar); (iii) the certified DP bracket (incremental numerical rigor); (iv) the five-head architecture (a recombination of Fugu and piStream/CQIC ideas); (v) the causal safety-and-capture layer (least novel). The scientific value of the controller sections is the honest, same-testbed comparison, including against a learned baseline, and the disclosed costs, not architectural novelty.

## 3. System Under Evaluation

### 3.1 The proposed controller

The proposed controller is a two-layer, 256-unit LSTM policy over a 10-tick window of 54 cross-layer features (throughput / buffer / RTT dynamics and derivatives, queue delay, jitter, loss, cross-traffic, harmonic / median / coefficient-of-variation throughput statistics, stall history, and headroom / fake-recovery-risk composites), with five output heads: an 8-way bitrate policy, a value head, a future-network predictor (throughput / RTT trajectories plus binary drop flags trained with a dedicated weighted-BCE path), a collapse classifier, and a per-rung stall-risk head. Training labels are decision-quality (counterfactual action-value) labels: every ladder action is scored against replayed teacher dynamics from a 21-policy teacher sweep (including lookahead / DP-informed teachers), so the model learns action values rather than imitating one teacher's choices. No scenario, trace, or seed identity is ever a feature. At inference the model's rung choice is passed through a hand-specified causal safety envelope (Section 7 defines it exactly) before it becomes the fetched rung. Deployed inference is in-browser ONNX; [P1] measured it at 4.2 ms per decision and about 25% CPU.

### 3.2 Two model generations, and which results attach to which (provenance)

This manuscript reports results from two model generations. We keep them explicitly separate; conflating them would be exactly the kind of error the project's evaluation discipline exists to prevent.

| Model | id | Role | Results attached |
|---|---|---|---|
| Published controller | `advanced_lstm.onnx`, model_version `968f1aa80453458e` | The [P1] system; the frozen publication model | [P1] headline (Section 1); the safety-envelope ablation (Section 7); the `advanced_full` arm of the five-controller campaign (Section 6) |
| Regime-aware successor | `advanced_lstm.onnx`, sha256 `5c1af347...` | A successor that replaces per-failure-mode gates with three regime-level mechanisms, one of them DP-informed and motivated by Section 5 | The aggregate n = 70 win-rule (Section 6.4); the generalization negative result (Section 8) |

The successor extends the published architecture and, on the strength of Section 5's certified-optimal schedule shape, adds a DP-informed top-rung duty-cycle mechanism. Its training-seed policy-rank accuracy is deliberately not the highest produced during the project (0.729); Section 8 explains why the higher-fitting models were rejected. The feasibility-certification methodology (Section 5) is testbed-level: it certifies the evaluation dynamics, independent of which model is under test.

### 3.3 The trained Pensieve baseline (learned competitor)

To answer Q2 we trained a genuine learned baseline rather than reusing a receding-horizon stand-in. The agent is a faithful re-implementation of the Pensieve policy class [2]: the published state representation (6 x 8: last chunk bitrate, buffer, past-8 throughputs, past-8 download times, next-chunk sizes per rung, chunks remaining), a separate actor and critic (1-D convolution over the 8-length history plus fully-connected layers), the published linear-QoE reward with mu = 4.3, and an actor-critic training procedure. It has 298,760 actor parameters and exports to ONNX (sha256 `9459886b9beb40c4b1382b313a0b6547111f8ecccaf864a51c5dfc2ef2b3d247`, opset 14, state[1,6,8] to actor_probs[1,8]; parity to the PyTorch checkpoint verified at max absolute difference 2.98e-7 over 100 random states with zero argmax mismatches). Its information tier matches Pensieve's published agent: buffer plus observed throughput history plus the ladder plus chunk sizes only, with no RTT / queue / jitter / loss telemetry, which keeps the comparison against our telemetry-fed controller honest.

We disclose, and require any citing text to disclose, that this is not Mao et al.'s released network. No Pensieve weights were used or consulted; only the published architecture, state, reward, and procedure. The honest deviations are:
- *Algorithmic:* synchronous A2C with 16 in-process environments rather than asynchronous A3C (the same advantage-actor-critic gradient estimator; asynchrony in A3C exists to decorrelate rollouts, which independent per-environment trace and offset sampling already provides); per-batch advantage normalization, which is not in the published algorithm, added because per-chunk reward spans two orders of magnitude between easy and hard traces; reward scaled by 1/10 for the learning signal only (a positive affine scaling that does not move the optimum; all reported numbers are unscaled); a linear entropy anneal rather than Pensieve's stepped schedule.
- *Environmental:* an 8-rung ladder to 16 Mb/s vs. Pensieve's 6 rungs to 4.3 Mb/s, which changes the meaning of mu = 4.3 (Pensieve's top quality term roughly equals mu, here it is 3.7 times mu, so the same mu penalizes rebuffering less, and absolute rewards are not comparable to values printed in the Pensieve paper); a 15 s buffer cap vs. 60 s; 30-chunk episodes matching our 120 s evaluation window vs. about 49; and 30 synthetic training traces from the project's 10 profiles vs. Pensieve's about 100 real FCC/Norway traces, so no generalization claim to real networks is made from this training corpus.
- *Evaluation:* the convergence gate certifies competence, not generalization, because the trace generator is phase-scripted and the gate's held-out seed is structurally a near-replicate of the training seeds; the delivered checkpoint is the best of three training seeds, so the headline gate figure is a best-of-three, not a single pre-registered run (all three seeds cleared the gate and all three are reported).

### 3.4 Positioning within cloud video delivery (concrete, and bounded)

We make the cloud framing concrete rather than asserted, and we bound it. A 4K video service delivered over HTTP is a canonical cloud-hosted information service: the encoding ladder and segment store live at a cloud origin, a (usually cloud-operated) CDN fans segments out to edges, and the manifest advertises the ladder. The one decision this pipeline delegates to the client edge is rung selection, because only the client observes the instantaneous last-mile channel. The proposed controller is exactly that client-edge component; it consumes the ladder the cloud publishes and the segments the CDN serves, and returns per-segment rung decisions. Two further ties are concrete, not rhetorical: (i) the evaluation artifact itself is cloud-native, a self-contained Docker image with no host mounts (Section 4.4), so the reproducibility claim is delivered as a container any cloud runner can execute; and (ii) the feasibility bound (Section 5) tells a cloud operator how much of a scenario's QoE ceiling is reachable by client-edge control alone, before spending on origin/CDN changes.

We state the boundary plainly. We do not model or optimize cloud-side placement, autoscaling, CDN-node selection, transcoding cost, or multi-tenant resource sharing. The contribution to cloud-service deployment is the client-edge control component and a cloud-deployable reproducible evaluation harness, not a cloud-infrastructure optimization. Overstating this would be the "cloud appears only in the title" failure a committee rightly probes.

## 4. Reproducible Testbed, Traces, and Metrics

### 4.1 Browser-in-the-loop testbed

All controller evaluations, and the replay validation, run in the real player pipeline inherited from [P1]: a Chromium browser driving an HLS.js player against an 8-rung 4K ladder (200, 400, 800, 1500, 3000, 6000, 10000, 16000 kbps), 4-second segments, a 15 s buffer target, 120 s sessions with one telemetry tick per second, and network conditions replayed from trace files (bandwidth, RTT, queue delay, jitter, loss, cross-traffic per tick). Two properties matter. First, the environment is closed-loop: a rung choice changes download times, which change buffer state and the timing of every subsequent decision, so small policy changes produce diverging trajectories. Second, the environment is not frozen in time: Section 9 quantifies how much the live testbed drifted over two weeks, which is why every number in this paper is pinned to an archived artifact rather than "the current tree."

### 4.2 Trace suites

- **Real held-out suite (10 traces; primary for generalization claims).** Recording-disjoint real bandwidth traces (three easy 4G/LTE, five hard 3G-fade, two medium), held out from all policy tuning. The recordings are bandwidth-only (no cross-layer telemetry channels exist in them), which Section 6.4 uses to argue that the unpredictability of their fades is genuine.
- **Synthetic archetype suite (16 scenarios x up to 4 seeds).** Recovery traps (fake-recovery mobile/LEO/mmWave), congestion ramps (metro, stadium, home-evening), abrupt-fade families (starlink obstruction, LTE-to-5G handover, cell-edge, bufferbloat cliff, train tunnel), oscillation (Wi-Fi sawtooth, Wi-Fi roam, DSL crosstalk), and two easy stable-link controls. Two candidate archetypes (docsis, fcc) were rejected by a trace-quality gate as containing unavoidable outages: scenarios where no controller can avoid stalling are excluded rather than farmed for wins.

Training never touches evaluation seeds. The dataset builder carries a build-time assertion that fails if any held-out seed (`8, 29, 47, 61`, plus the reserved `13, 37, 71, 91`) appears in training episodes; the trained Pensieve agent likewise refuses to load those seeds and a final scan confirmed zero evaluation-seed files in its corpus.

### 4.3 Metrics: multi-metric honesty as a design feature

We report under cited metrics and disclose metric dependence rather than selecting a favorable lens.
- **Linear QoE (Yin/Pensieve) [1], [2].** QoE = mean q(R_n) - mu * (rebuffer s)/N - mean |q(R_{n+1}) - q(R_n)|, q(R) = R in Mb/s. Primary weight mu = R_max = 16 (Yin's principle [1]); sensitivity weight mu = 4.3 (Pensieve [2]). The scorer is committed (`scripts/score_linear_qoe.py`) and deterministic.
- **Log QoE (diminishing returns).** mean log(R/R_min) - 4.3 * (rebuffer s)/N - mean |delta log R|, R_min = 200 kbps, used for the aggregate statistics of Section 6.4 because it is less denominator-sensitive than linear percentages.
- **Strict triple-win criterion (per scenario).** QoE greater than or equal to best classic, and stall seconds less than or equal to best classic, and mean bitrate at least 70% of best classic (an anti-farming guard: a controller may not buy QoE by pinning the floor rung).

[P1]'s audit found that every linear-QoE percentage above +100% sat on a best-classic denominator below 1 Mb/s (real absolute gains of +0.8 to +1.2 Mb/s, but unreliable as percentages) and added an in-paper disclosure. This paper inherits that lesson: percentage claims come with denominators, and the headline statistics are paired differences, not ratios.

### 4.4 Isolation and provenance (the reproducibility artifact)

The paper numbers come from an isolated Docker image (`adaptivemlstreaming-isolated-runner:latest`, id `01fa487ab9ba`, built 2026-06-23) that bakes in every result-determining input (the deployed policy, the trained model, the classical baselines, the QoE module, and the seeded trace generator) and mounts no host source, so the baked image is authoritative. The ablation image (Section 7) and the five-controller campaign image (Section 6) are both built FROM that frozen image, so that the model, trace generator, QoE module, classical baselines, `node_modules`, and headless browser are byte-identical to the paper testbed; each build differs from the frozen image only in the files its patch touches (4 files for the ablation, 5 for the campaign), verified by full per-file sha256 manifests. The QoE module (`backend/experiments/qoe.js`, sha256 `5ec47bb5...`) and the published model (`968f1aa8...`) are byte-identical across all three images. The complete artifact inventory and a deposit-ready description are in the accompanying deposit package (Section 11 and the Data Availability statement).

## 5. Feasibility Certification: Exact Clairvoyant Bounds and Browser-Reality Validation

This section is the paper's core methodological contribution. The question: when a learned controller's margin on a scenario is thin, is that a physical ceiling, or headroom the controller fails to use? A defensible answer needs an upper bound that is provably an upper bound over the evaluation dynamics, and that is validated for realizability in the deployed system, because each half catches a different error.

### 5.1 Why a heuristic sweep is not a ceiling

The teacher-generation stage sweeps 21 heuristic policies per (scenario, seed), including a future-knowledge `oracle_lookahead` heuristic, over an idealized simulator that replicates the player's effective-bandwidth, latency, stall, and buffer-advance rules. The sweep maxima for the two thin-margin scenarios were 7.73 (home_evening) and 2.94 (fake_recovery), essentially at the +25% target bars (7.73 and 2.87, defined as 1.25 times the best classical baseline's frozen [P1] score). Read naively that says "the bar is the ceiling." But every sweep policy is a heuristic, so the sweep maximum is a lower bound on the true optimum. Treating it as a ceiling is a category error, one we made, and the exact bound below corrected.

### 5.2 Exact DP formulation and certified bracket

We compute the exact optimum of the cited linear QoE (mu = 16) over all 8^120 rung sequences for a 120-tick session, under the same simulator dynamics that produced the sweep (replicated 1:1: goodput = bandwidth attenuated by queue / jitter / loss / cross-traffic / RTT factors; download time = 4R/goodput + effective RTT; stall = max(0, download - buffer); a fetch-ahead buffer-advance rule with a 15 s cap; initial buffer 6 s). The objective is scored through the committed scorer's own `linear_qoe()` code path, and the implementation was verified to reproduce the sweep's 7.73 / 2.94 values before being trusted.

The DP state is (tick, buffer level, last rung); buffer is the only continuous variable and is discretized on a grid of step h. Two rounding modes bracket the true continuous optimum. DOWN (floor to grid) yields an executable lower bound: because the buffer-advance and negative-stall terms are monotone nondecreasing in buffer, a schedule extracted under pessimistic buffer and then re-simulated through the exact continuous dynamics achieves at least the DP-down value; we denote its exact continuous score `exec`. UP (ceil to grid) yields a certified upper bound: under optimistic buffer, any continuous-optimal sequence scores at least its true value, so DP_up is at least the continuous optimum. Hence exec less than or equal to OPT less than or equal to DP_up, and the reported bracket (DP_up - exec) is the proof tolerance. Halving the grid (h = 0.01 to 0.005) demonstrates convergence.

### 5.3 Bound results: the "ceiling" was a sweep artifact

**Table 1. Exact clairvoyant feasibility bounds (linear QoE, mu = 16; mean over seeds 8, 29, 47, 61; grid h = 0.005).**

| Scenario | Bar (best-classic x1.25) | 21-policy sweep max | Exact DP: exec / OPT / upper | Max bracket (4 seeds) | Verdict vs. bar |
|---|---|---|---|---|---|
| home_evening_mild_congestion | 7.73 | 7.73 | 9.651 / OPT / 9.655 | 0.0066 | FEASIBLE, +24.9% above bar |
| fake_recovery_mobile | 2.87 | 2.94 | 4.681 / OPT / 4.683 | 0.0042 | FEASIBLE (in-sim), +63.2% above bar |

All eight (scenario, seed) brackets are at most 0.007 QoE units at h = 0.005 (at most 0.019 at h = 0.01): the optimum is pinned to better than 0.1% of its value, so these are certificates, not estimates. The clairvoyant optimum sits +24.9% above the home_evening bar and +63.2% above the fake_recovery bar: the sweep "ceiling" was a property of the heuristics, not of the scenario physics. Inspecting the optimal schedules explains the gap: the optimum rides the top rung (16000) through clean phases and executes brief, precisely-timed dips to 800 to 1500 kbps around congestion windows, refilling with single cheap segments, a top-rung duty-cycle pattern no sweep heuristic and neither the classics nor the [P1] controller execute. In-sim it does this with essentially zero rebuffering (at most 0.05 s per session) at mean utilization 10.0 Mb/s (home_evening) and 5.1 Mb/s (fake_recovery).

### 5.4 Browser-replay protocol

A sim-certified optimum still lives in the simulator. To test realizability we built a diagnostic replay policy (`dp_replay`): the exact DP rung schedules are exported per (scenario, seed), baked into the player as a static schedule, and replayed tick-by-tick inside the unmodified browser/HLS.js testbed. The integrity rules are explicit in the artifact: the replay policy is clairvoyant by design, must never appear in any comparison roster, paper table, or training data, and exists solely to measure what a clairvoyant plan is worth once real fragment delivery, real buffer dynamics, and real switch latency are in the loop. We replayed both scenarios across all four evaluation seeds and scored the sessions with the same committed scorer.

### 5.5 Two-sided validation result

**Table 2. Browser replay of the certified-optimal schedules (linear QoE, mu = 16; committed scorer on raw archived sessions).**

| Scenario / seed | Sim optimum (exec) | Browser replay QoE | Browser stall s | Bar | Outcome |
|---|---|---|---|---|---|
| home_evening s8 | 9.651 | 8.140 | 13.00 | 7.73 | above bar |
| home_evening s29 | 9.649 | 9.289 | 4.00 | 7.73 | above bar |
| home_evening s47 | 9.648 | 8.072 | 13.07 | 7.73 | above bar |
| home_evening s61 | 9.655 | 9.230 | 4.07 | 7.73 | above bar |
| **home_evening mean** | **9.651** | **8.68** | 4.0 to 13.1 | **7.73** | **bar REACHABLE in-browser** |
| fake_recovery s8 | 4.676 | -1.920 | 53.15 | 2.87 | collapse |
| fake_recovery s29 | 4.687 | 0.114 | 37.99 | 2.87 | collapse |
| fake_recovery s47 | 4.674 | 0.205 | 37.21 | 2.87 | collapse |
| fake_recovery s61 | 4.686 | 0.094 | 38.13 | 2.87 | collapse |
| **fake_recovery mean** | **4.681** | **-0.38** | 37.2 to 53.2 | **2.87** | **sim-optimum UNREALIZABLE** |

The two rows tell opposite, equally valuable stories. For **home_evening the headroom is real**: the replayed optimal schedule scores a four-seed mean of 8.68, above the bar, holding a 10.8 Mb/s average bitrate even with 4 to 13 s of real-transport rebuffering the frictionless simulator did not predict; [P1]'s thin margin here is not a physics ceiling, and the mechanism to claim it (top-rung duty-cycling) is known, which directly inspired the successor's DP-informed runtime mechanism. For **fake_recovery the sim-optimum is fiction under real transport**: the same machinery collapses from a certified 4.68 to -0.38 with 37 to 53 s of rebuffering, because the optimal schedule threads single-segment refills with a timing precision the simulator's generous fetch-ahead rule permits and real HLS fragment delivery does not; the +63% in-sim headroom does not license a "+63% achievable" claim, and by extension any ABR paper quoting sim-DP optima as achievable targets without replay validation risks the same error. This is a concrete, quantified instance of the simulator-bias thesis CausalSim [10] formalizes, obtained by a lightweight per-scenario check.

The methodology in one sentence: compute the exact bound with a certificate, then replay its schedule in the deployed system; the bound alone refutes false ceilings, the replay alone refutes false headroom, and only together do they classify a thin margin as artifact (home_evening) or physics-under-real-transport (fake_recovery). The DP is cheap (a 120-tick by roughly 1500-buffer-level by 8-rung table, run on a 6-core laptop CPU), and the bracket proof needs nothing beyond monotonicity of the buffer dynamics, a property most ABR simulators share, so we suggest certify-then-replay as a standard pre-publication check for per-scenario ABR claims.

## 6. Results: Aggregate Advantage, the Learned Baseline, and the Win-Rule

### 6.1 Established four-controller evidence (frozen)

The frozen isolated run (published model `968f1aa8`, seeds 8/29/47/61) gives the [P1] four-controller result: 10 of 10 scenario wins at mu = R_max (4.24 vs. 2.26 / 2.99 / 3.05), 97.6% less rebuffering, 92.3% fewer stall events, paired-Wilcoxon BH-FDR p at most 3.3e-7 against each baseline; the pre-registered eight-seed extension gives 9 of 10 (4.16 vs. 2.35 / 3.01 / 3.05; 95.3% less rebuffering; BH-FDR p at most 4.3e-11), with the evening-congestion near-parity reversing to about -4% and reported openly. At mu = 4.3 the win count is 6 of 10 (four-seed) / 7 of 10 (eight-seed), with the aggregate advantage still significant; metric dependence is disclosed, not hidden.

### 6.2 The five-controller campaign (adds the trained learned baseline)

To answer Q2 in the shared testbed, the five-controller campaign re-runs EWMA, RobustMPC, BOLA+telemetry, the trained Pensieve agent (Section 3.3), and the proposed controller across the 10 held-out scenarios x 8 seeds in the single pinned image `f6a24aa702ce` (all five controllers of a cell replay the identical trace, verified by trace-hash). Two fairness risks were resolved and validated before the run: the harness's 150 ms inference deadline (which would silently floor a slow non-`advanced` policy to `bitrates[0]`) was widened to a generous 2000 ms for Pensieve, with measured decide latency of about 1.4 ms median and 285 ms worst-case over 120 ticks (0 of 120 over even the old budget), a change that is strictly pro-baseline; and Pensieve's segment-cadence reconstruction (it trained on per-chunk events but the browser ticks about 1 s) was validated live in a smoke cell, where it traversed six distinct rungs tracking a handover's swings, that is, it is neither stuck nor floor-locked.

Before the browser head-to-head, we establish that the learned baseline is competent rather than a strawman. In its own segment-level simulator the trained agent clears a pre-declared convergence gate against self-tuned classical baselines: on unseen start offsets (40 episodes) it scores 5.182 reward per segment vs. the strongest tuned baseline's 3.987, that is +30.0%, winning 35 of 40 episodes (Wilcoxon p = 6.6e-7) and 9 of 10 trace profiles, reproduced across three training seeds. Crucially, the baselines were tuned in the agent's disfavor (BOLA's buffer-high raised from the project default to its own best 15 s; RobustMPC's horizon set to its best H = 3), and the agent wins by the Mao et al. qualitative signature (not by higher mean bitrate, which BOLA has, but by less than half the stall time at competitive quality). Its single recorded loss (home_evening, 7.11 vs. 7.44 for best-tuned BOLA) is reported, not hidden. This convergence gate certifies competence in the agent's own environment, not generalization, and it is not the browser comparison.

**Table 3. Five-controller held-out campaign, browser testbed (linear QoE; n = 80 sessions, 10 scenarios x 8 seeds).**

`[[CAMPAIGN RESULTS PENDING: 5-controller n=80 table + advanced-vs-Pensieve Wilcoxon]]`

The table will report, for EWMA / RobustMPC / BOLA+tel / Pensieve / proposed: per-scenario QoE at mu = R_max and mu = 4.3, per-controller stalls / bitrate / switches, and per-controller overall means, plus `[[PENDING: campaign-wide advanced_full reproduction-vs-frozen drift]]` and `[[PENDING: campaign-wide 0-trip confirmation of the Pensieve inference deadline]]`.

**The headline honesty statement (advanced_full vs. Pensieve).** `[[CAMPAIGN RESULTS PENDING: paired Wilcoxon at both mu, BH-FDR across scenarios, bootstrap CIs, per-scenario win/tie/loss]]`. If the trained Pensieve beats the proposed controller in any scenario or in aggregate, this is stated plainly here rather than omitted. The ablation of Section 7 gives a strong prior on the expected pattern (a raw learned selector without a safety envelope over-commits and stalls on medium/hard links while winning raw bitrate on easy links, and at mu = 4.3 a stall-heavy policy can score deceptively well), and the single validation cell is consistent with it (on lte_5g_handover seed 8 the proposed controller beat Pensieve by +2.29 Mb/s at mu = R_max, Pensieve stalling 20.1 s where the proposed controller stalled 0 s), but one cell proves nothing and the campaign decides.

### 6.3 Strict per-scenario wins (successor controller)

Under the strict triple criterion the regime-aware successor wins real 6 of 10 (0-stall in 8 of 10) and synthetic 22 of 60 (37%, 0-stall in 48%). A strict 9 to 10 of 10 per-scenario sweep is not achievable with this controller; the aggregate effect below is the headline, and the pattern of wins and losses is the scientific content.

### 6.4 Aggregate advantage and the win-rule (successor controller, n = 70)

**Table 4. Paired log-QoE differences, successor minus classic, combined suites (n = 70 sessions).**

| Baseline | Mean delta logQoE | 95% CI | p (BH-FDR) | successor higher in |
|---|---|---|---|---|
| EWMA-throughput | +0.258 | [+0.135, +0.400] | 0.0003 | 49/70 |
| BOLA | +0.715 | [+0.555, +0.883] | < 0.0001 | 59/70 |
| RobustMPC+tel | +0.122 | [+0.059, +0.182] | 0.0003 | 50/70 |

Rebuffering (successor minus classic, n = 70): -19.76 s vs. BOLA (95% CI [-25.3, -14.9], p < 0.0001, a large reduction); statistically tied with EWMA (+0.22 s, p = 0.85); and an honest +1.37 s raw-stall cost vs. RobustMPC (95% CI [+0.72, +2.05], p = 0.0002), the conservative MPC stalling less in absolute seconds while losing on QoE. We disclose rather than bury this. On the real suite alone the advantage over BOLA and RobustMPC is individually significant (both BH-FDR p = 0.0029, 10 of 10; -49.8 s vs. BOLA), while the EWMA comparison alone is not (p = 0.1055, 8 of 10); the EWMA significance emerges at combined scale.

**The win-rule.** Predictive control robustly beats best-of-three classical control on medium-severity, survivable disruptions that announce themselves (recovery traps and congestion ramps: fake_recovery_mobile 4 of 4, metro 4 of 4), where the model's precursor features and stall-risk head let it bank buffer or step down before the event. It loses on severe abrupt fades (bufferbloat 0 of 4, starlink 0 of 4, LEO 0 of 4), where conservative rate-based control survives with zero stalls, and where its conservatism under-uses stable bandwidth on oscillating-but-benign links. Two pieces of evidence make the fade losses a prediction-information limit rather than a tuning gap: the real held-out recordings are bandwidth-only, so there is nothing to foresee; and a dedicated foresight-head retrain moved drop-prediction AUC not at all (it plateaued at about 0.87 while validation loss worsened 5.9 to 9.1, an overfit), so the severe fades are genuinely non-discriminable from the available telemetry a beat before they hit.

## 7. Ablation: The Hand-Specified Safety Envelope

This ablation answers Q3 and the reviewer objection that the hand-tuned safety gates are load-bearing. It is run on the published model `968f1aa8` in an image built FROM the frozen publication image (4 files differ, all gated on the new variant name; re-running `advanced_full` reproduces the frozen numbers to within +0.024 Mb/s mean over 80 cells on provably identical traces).

### 7.1 The two arms

- `advanced_full`: the published controller, that is, the model decision plus the full hand-specified causal safety-and-capture layer (a per-rung capacity cap, a volatility over-commit cap, a capacity-gated capture climb, a danger clamp, and a final clamp to the capacity envelope).
- `advanced_model_only`: the same baked model, same features, and the same learned stall-risk veto (a trained head, so it stays), with the model's chosen rung taken as final and the hand-specified gate stack bypassed.

Three confounds were closed before the run so this is a one-factor test: the ablation branch replicates the per-tick state persistence verbatim (otherwise the model would silently receive different inputs), the player-level startup bootstrap was gated identically for both arms, and both arms were confirmed to run the model on 120 of 120 ticks (neither silently fell back to the causal path). The campaign is 10 scenarios x 8 seeds x 2 arms = 160 sessions, 80 paired cells, with the trace hash identical in 80 of 80 cells across both arms and identical to the frozen publication trace in 80 of 80. Sign convention: delta = full minus model_only, so positive means the safety layer helps.

### 7.2 Result: the envelope carries the rebuffering headline, and costs quality on easy links

**Table 5. Ablation aggregates (n = 80 paired sessions), published model `968f1aa8`.**

| Quantity | advanced_full | advanced_model_only | Change |
|---|---|---|---|
| Total rebuffering | 35.99 s | 2328.94 s | -98.5% (about 65 times) |
| Total stall events | 17 | 393 | -95.7% |
| Sessions with at least one stall | 17 / 80 | 69 / 80 | |
| Mean delivered bitrate | 3.70 Mb/s | 8.06 Mb/s | model_only 2.2 times more aggressive |
| Mean level switches per session | 9.50 | 7.86 | model_only switches fewer |
| Scenario wins (mu = R_max) | 6 / 10 | 4 / 10 | |
| Scenario wins (mu = 4.3) | 0 / 10 | 10 / 10 | |

**Table 6. Ablation paired Wilcoxon, session level (n = 80).**

| Metric | mean delta (full minus only) | 95% bootstrap CI | p |
|---|---|---|---|
| QoE @ mu = R_max | +0.492 | [-0.432, +1.378] | 0.298 (n.s.) |
| QoE @ mu = 4.3 | -2.303 | [-2.802, -1.836] | 1.43e-14 |
| Rebuffering seconds | -28.662 | [-33.294, -24.015] | 5.21e-13 |
| Stall events | -4.700 | [-5.325, -4.062] | 4.44e-13 |

The cost and the benefit load on different difficulty tiers, which is why the pooled QoE mean is near zero: on the easy tier the envelope costs -6.12 Mb/s (BH-adjusted q < 0.01), because the model alone correctly rides the top rung where capacity supports it; on medium and hard links the envelope adds +2.30 and +1.99 Mb/s respectively by preventing the model's over-commitment from draining the buffer. A cluster-robust check over per-scenario means (n = 10) confirms both halves: rebuffering survives clustering (p = 0.00195), and the QoE-at-R_max non-result also survives (p = 0.695), that is, it is a genuine null, not a pooling artifact.

The failure mode of the un-gated model is over-commitment, not oscillation: it performs fewer switches (7.86 vs. 9.50) and sustains 2.2 times the bitrate, that is, it picks a high rung and holds it, which is right on easy links and drains the buffer for 26 to 57 s on medium/hard links. On five scenarios the un-gated model scores negative QoE at mu = R_max (its rebuffering cost exceeds all quality delivered): wifi_roam, dsl_crosstalk, starlink, fake_recovery, lte_5g_handover, precisely the throughput-trap and fade archetypes the anticipation claim is built on.

### 7.3 Honest interpretation, and a metric finding that supports mu = R_max

Two readings must both be stated. The safety layer supplies continuity, and essentially all of it: 98.5% of the observed rebuffering reduction is attributable to the layer, and without it 69 of 80 sessions stall, so the paper's single most robust, metric-independent claim (the rebuffering result) is primarily a property of the hand-specified gates, not of the learned policy on its own. This confirms the reviewer's concern rather than refuting it, and the manuscript therefore describes the controller as a learned quality selector under a hand-specified safety envelope and says plainly that the envelope carries the rebuffering result. The counterweight, which we do not soften either: the layer is not free and not uniformly good, costing 6.12 Mb/s on easy links (q < 0.01) and losing outright on two of ten scenarios, and netted over the suite it produces no significant QoE gain at the primary weighting (p = 0.298); a reviewer is entitled to read the ablation as the layer trading quality for safety rather than dominating, and that reading is correct.

Finally, a metric observation that cuts in the paper's favor. At mu = 4.3 the un-gated model wins 10 of 10 scenarios and 78 of 80 sessions with p = 1.4e-14, despite rebuffering for a mean of 29 s per 120 s session. That is not a defense of the model-only arm; it is evidence that mu = 4.3 combined with a 16 Mb/s ladder under-penalizes rebuffering to the point where the metric prefers a controller no user would tolerate. This strengthens the choice of mu = R_max as the primary weight, and we state it explicitly rather than leaving a reviewer to notice that the sensitivity metric ranks a 29-second-stall policy first.

## 8. The Generalization Study: a Negative Result Under a Pre-Declared Gate

Five losing synthetic archetypes had been evaluated but never trained on; a plausible coverage hypothesis says the successor loses because it never saw those precursors. We tested it under a pre-declared acceptance gate: keep a retrain only if it converts loser scenarios into robust wins on the held-out evaluation seeds (generalization, not memorization). All 16 scenarios were regenerated on training seeds strictly disjoint from the evaluation seeds and enforced by a build-time assertion; the offline-optimal teacher was verified to step down before each cliff, so the labels contain the correct anticipatory behavior.

Two configurations (curriculum plus boosted foresight, and a balanced no-curriculum control) both reached near-perfect training-seed fit (policy-rank accuracy 0.97, drop-prediction AUC 1.00, up from the shipped model's 0.729 / about 0.87), and neither transferred: zero of five loser scenarios converted on held-out seeds, and two previously-robust wins regressed. A third attempt applied three anti-memorization treatments at once (3x seed diversity to 24 training seeds; recurrent dropout raised 0.18 to 0.30; input-noise augmentation sigma = 0.02) and produced the first genuine far-seed transfer of the study (train_tunnel converted to 4 of 4) but simultaneously lost two robust wins (fake_recovery and metro to 2 of 4), a conservation-of-wins trade with a net robust-win count unchanged. Under the pre-declared gate, all three retrains were rejected, and the deployment reverted to the lower-fitting shipped model (policy-rank 0.729), which is an inversion any per-scenario-fitting evaluation regime would have hidden.

We are careful not to overclaim. The honest statement is that naive scenario-coverage retraining under our gate did not transfer, not that a universal generalization ceiling exists: MERINA [11] and Genet [12] exist precisely to move that ceiling with meta-RL and curriculum, and we tested neither, nor domain randomization beyond noise. The contribution is a controlled, seed-disjoint, acceptance-gated negative artifact plus a methodological consequence: scenario-coverage retraining claims in learned-ABR papers should be treated as unproven unless evaluated on held-out realizations of the training scenarios under a pre-declared gate; our gate is one sentence long and would have correctly rejected all three of our own retrains.

## 9. Threats to Validity and Honest Limitations

**Testbed drift; why every number cites a frozen artifact.** Re-running the [P1] goal criterion on the live development tree scored the pinned publication configuration at 5 of 10 rather than its frozen 8-of-10-equivalent standing (a baseline's stable-Wi-Fi QoE rose, an office-Wi-Fi cell became a tie), because traces, player, and HLS stack drifted in two weeks of active research. The conclusion is not that [P1] is wrong (its claims are pinned to a committed image and remain reproducible from it) but that browser-in-the-loop ABR results are only as durable as their environment pinning; we treat "re-runnable from a frozen artifact" as part of a result's definition, and this drift observation is itself a finding, not housekeeping.

**Cross-simulator bias.** The DP bound lives in the teacher simulator; Section 5.5 measured its realizability gap directly (home_evening about -1.0 QoE sim to browser; fake_recovery about -5.1), and the gap is scenario-dependent and can be enormous, so no sim-derived number in this paper is quoted as browser-achievable without a replay measurement.

**Seed-realization dependence.** Several synthetic scenarios flip wins between seeds of the same generator, and the real hard-tier traces show run-to-run variance; defensible per-scenario claims therefore come only from multi-seed robust sets or multi-round stability, and the primary aggregate claims are paired differences insensitive to any single realization.

**Metric dependence.** We use log QoE for aggregates, dual mu for linear QoE, absolute paired differences, and an anti-farming floor; metric dependence is disclosed wherever it changes a verdict, most sharply in the ablation's mu = 4.3 finding (Section 7.3).

**Learned-baseline scope.** The trained Pensieve is a faithful re-implementation, not the released weights, trained on synthetic training-seed traces (as was the proposed controller), so the comparison is a competence comparison on the held-out generator, not a claim of generalization to real networks (Section 3.3). The convergence-gate figure is a best-of-three-seeds checkpoint.

**Scope.** One player stack (HLS.js/Chromium), one ladder, 120 s sessions, emulated network replay (real recordings for the held-out suite; generated archetypes for the synthetic suite), single-machine testbed. The feasibility-certification method is player- and simulator-agnostic, but its verdicts are testbed-specific by design, which is the point of the replay step.

## 10. Conclusion

We extended a strictly-provenanced learned-ABR study with the epistemic layer that most such studies omit: bounds and their falsification, a competent learned competitor, and an ablation that says out loud what carries the result. An exact clairvoyant DP over the evaluation dynamics, certified to sub-0.007 brackets, refuted a heuristic-sweep ceiling (+24.9% certified headroom), and replaying the certified-optimal schedule in the real browser proved that headroom reachable in the deployed system (8.68 above 7.73) while exposing a second scenario's sim-optimum as unrealizable under real transport (4.68 to -0.38, 37 to 53 s of stalls); we recommend this certify-then-replay loop as a standard integrity check for per-scenario ABR claims. Against a genuinely trained learned baseline (a faithful Pensieve re-implementation that clears a pre-declared convergence gate at +30.0% over the strongest tuned classic in its own simulator), the proposed controller is compared head-to-head in the same testbed and reported exactly as the data lands. And an ablation on the same model, traces, and testbed shows that removing the hand-specified safety envelope multiplies rebuffering by roughly 65 times while yielding no significant net QoE gain at the primary weighting, which is why we describe the system precisely: a learned quality selector under a hand-specified safety envelope that carries the rebuffering result and costs 6.12 Mb/s of quality on easy links. The controller's wins concentrate where its design predicts, and three coverage retrains under a pre-declared gate all failed it, so we shipped the lower-fitting model. Positioned within cloud video delivery, the contribution is a client-edge control component plus a cloud-deployable, byte-pinned, reproducible evaluation harness, and the honest novelty is a tasteful recombination of existing ideas (Fugu's probabilistic risk head, piStream/CQIC cross-layer precursors, safe-RL shielding) under an unusually honest evaluation discipline, not a new algorithmic mechanism.

## Data Availability

All result-determining artifacts (the paper model `968f1aa8`, the trained Pensieve actor `9459886b...`, the run-era policy, the committed scorer, the isolated Docker image, the frozen evidence directories, and the analysis scripts) are packaged for deposit; see the accompanying artifact inventory. A public repository and a minted DOI are `[[PENDING: author to create git remote + Zenodo/OSF record; paste DOI here and in [P1]]]`.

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

[10] A. Alomar, P. Hamadanian, A. Nasr-Esfahany, A. Agarwal, M. Alizadeh, and D. Shah, "CausalSim: A Causal Framework for Unbiased Trace-Driven Simulation," in Proc. USENIX NSDI, 2023 (Best Paper).

[11] N. Kan, Y. Jiang, C. Li, W. Dai, J. Zou, and H. Xiong, "Improving Generalization for Neural Adaptive Video Streaming via Meta Reinforcement Learning (MERINA)," in Proc. ACM Multimedia, 2022.

[12] Z. Xia, Y. Zhou, F. Y. Yan, and J. Jiang, "Genet: Automatic Curriculum Generation for Learning Adaptation in Networking," in Proc. ACM SIGCOMM, 2022.

[13] Y. Sun, X. Yin, J. Jiang, V. Sekar, F. Lin, N. Wang, T. Liu, and B. Sinopoli, "CS2P: Improving Video Bitrate Selection and Adaptation with Data-Driven Throughput Prediction," in Proc. ACM SIGCOMM, 2016.

[14] M. Alshiekh, R. Bloem, R. Ehlers, B. Konighofer, S. Niekum, and U. Topcu, "Safe Reinforcement Learning via Shielding," in Proc. AAAI, 2018.

[P1] P. Makohon, "Machine Learning-Based Adaptive Bitrate Control for QoE-Aware 4K Ultra-High-Definition Streaming in Cloud Environments," 2026 (companion paper, under submission).

<!-- END OF DRAFT v1 -->
