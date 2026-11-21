<!-- ============================================================================
NEW EXTENSION PAPER — DRAFT v1 (2026-07-08)
Companion/extension to: scopus/final_versions/Makohon_ABR_Scopus-style_FINAL_20260617.docx
Every number in this draft is traceable to on-disk evidence; the evidence path is
given in an HTML comment at the paragraph or table where the number appears, and
consolidated in Appendix A. NO number here is invented.
Status: full draft prose; [Institution]/[ORCID]/reference formatting to be finalized.
============================================================================ -->

# Certifying the Headroom of Learned ABR Controllers: Clairvoyant Feasibility Bounds, Browser-Reality Validation, and the Limits of Scenario Generalization

**Author:** Pavlo Makohon [Institution, ORCID to be filled]

**Companion paper:** "ML-Based Adaptive Bitrate Control for QoE-Aware 4K Streaming" (Makohon, 2026; under submission — referred to below as [P1]). This manuscript extends [P1] with a feasibility-certification methodology, a second-generation controller evaluated at larger scale, and two studies — one positive, one deliberately negative — that characterize when and why learned ABR control wins.

---

## Abstract

Learned adaptive-bitrate (ABR) controllers are routinely evaluated against heuristic baselines, but two questions are rarely answered rigorously: *how much headroom actually exists* above the baselines on a given scenario, and *whether the remaining losses of a learned controller are physics or a training-coverage gap*. We present a feasibility-certification methodology that answers the first question with an exact clairvoyant dynamic-programming (DP) bound over the evaluation dynamics — with certified numerical brackets — and then *cross-validates the bound in the deployed system* by replaying the optimal schedule inside a real browser/HLS.js testbed. The method produced a two-sided result: it refuted an apparent performance ceiling on one scenario (the certified optimum is +24.9% above the target bar, and the replayed schedule reaches the bar in-browser, 8.68 ≥ 7.73), while on a second scenario it exposed the sim-optimum as unrealizable under real transport (a certified 4.68 collapsing to −0.38 with 37–53 s of rebuffering when replayed). We also present a regime-aware 5-head LSTM controller whose aggregate QoE is significantly higher than EWMA, BOLA, and RobustMPC baselines over 70 held-out sessions (paired Wilcoxon, BH-FDR p ≤ 0.0003 vs. each; −19.8 s rebuffering vs. BOLA), an empirical *win-rule* describing where the learned controller robustly wins (medium-severity, survivable, anticipatable-precursor disruptions) and where it loses (severe abrupt fades), and a negative result with practical weight: scenario-coverage retraining achieves near-perfect training-seed fit yet fails to transfer across trace realizations, with anti-memorization treatments producing the first genuine single-scenario transfer but no net gain — a conservation-of-wins pattern that establishes a generalization ceiling for per-scenario fitting under closed-loop dynamics.
<!-- EVIDENCE: +24.9% & bars — _work/feasibility/exact_dp_report.json (verdicts); 8.68/−0.38 & stall ranges — recomputed from raw browser JSONs in _attic/experiments/archive_backup_0707_0118/20260706_213545_*/R1_dp_replay_*.json via committed scripts/score_linear_qoe.py linear_qoe (μ=16); n=70 stats — _work/paper_stats.txt (COMBINED block); win-rule & negative result — _work/paper_results_summary.md; conservation-of-wins — _work/eval_step2b_acc scored by _work/scripts/goal_check_synthetic.py -->

**Keywords:** adaptive bitrate streaming, QoE, feasibility bounds, dynamic programming, LSTM, generalization, browser testbed, HLS

---

## 1. Introduction

Adaptive-bitrate (ABR) control decides, segment by segment, which quality rung of a bitrate ladder a video player should fetch. Learned ABR controllers — from Pensieve onward — are typically justified by scenario tables in which the learned policy beats classical heuristics. Our companion paper [P1] followed this template with unusually strict provenance: a five-head LSTM controller with cross-layer congestion-precursor input, evaluated closed-loop in a real HLS.js browser player inside an isolated, no-host-mount Docker environment, on held-out seeds, with a committed deterministic scorer. It reported 10/10 scenario wins at the cited linear QoE metric with rebuffering weight μ = R_max (mean QoE 4.24 vs. 2.26/2.99/3.05 for the three classical baselines), a −97.6% rebuffering reduction (2.0 s vs. 81.8 s classical mean), −92.3% stall events, and paired-Wilcoxon significance at BH-FDR p ≤ 3.3×10⁻⁷ against every baseline — while explicitly disclosing that at the μ = 4.3 sensitivity weight the per-scenario win count drops to 6/10 (aggregate advantage still significant, p ≤ 0.021).
<!-- EVIDENCE: all [P1] numbers — scopus/README.md (canonical claims); reconfirmed by _work/publication_audit_2026-07-02.md (two independent recomputations) and _work/paper_isolated_stats.txt (n=40 stats tables) -->

That paper left three questions open, and this paper answers them.

**Q1 — Are the thin margins ceilings or artifacts?** Two [P1] scenarios had the thinnest margins: `fake_recovery_mobile` (+0.5%, printed as +0% and analyzed in [P1] §8.1 as the hardest adversarial case) and `home_evening_mild_congestion` (+5.2%). A 21-policy heuristic teacher sweep — including a future-knowledge lookahead heuristic — suggested both were near their ceilings. But a heuristic sweep is only a *lower* bound on what an ideal controller could do. Is the ceiling physics, or an artifact of the sweep?
<!-- EVIDENCE: +0.5%/+5.2% standing and sweep-ceiling reading — memory record ~/.claude/projects/-Users-makohon-Desktop-PHD-AdaptiveMLStreaming/memory/definitive-goal-and-autonomy.md (GOAL v2 + FEASIBILITY paragraphs); +0.54% fake_recovery tie also in _work/publication_audit_2026-07-02.md; sweep_heuristic_max 7.73/2.94 — _work/feasibility/exact_dp_report.json -->

**Q2 — Does the advantage survive scale?** [P1]'s headline rests on 10 scenarios × 4 seeds in one frozen environment. Does a successor controller hold a statistically significant aggregate advantage over a broader evaluation — more scenario archetypes, more seeds, real recording-disjoint traces — and can we characterize *when* it wins rather than claiming it wins everywhere?

**Q3 — Are the remaining losses a training-coverage problem?** The controller loses on severe, abrupt bandwidth fades. If those scenarios were simply absent from training, adding them should fix the losses. If instead the model *memorizes* per-realization patterns without extracting the transferable rule, coverage retraining will fail in a characteristic way. Which is it?

We make four contributions:

1. **A feasibility-certification methodology for ABR evaluation** (§4): an exact dynamic-programming clairvoyant bound over the evaluation dynamics, with a proven numerical bracket (executable lower bound ≤ true optimum ≤ grid upper bound; all brackets ≤ 0.007 QoE units at grid h = 0.005), *cross-validated by replaying the optimal schedule in the real browser testbed*. The two-sided outcome is the point: the method both refuted a false ceiling (home_evening: certified optimum 9.65 = +24.9% above the +25% target bar; browser replay of the schedule scores 8.68 ≥ 7.73, so the bar is physically reachable in the deployed system) and falsified a bound's realizability (fake_recovery: certified sim-optimum 4.68 = +63.2% above bar collapses to −0.38 in-browser with 37–53 s of stalls). Apparent ceilings can be heuristic artifacts; apparent headroom can be simulation fiction. The methodology detects both.
2. **A regime-aware learned controller** (§5, §6): a 256-unit, 5-head LSTM with a regime-gated runtime (capacity-climb on strong links; buffer-tiered rate-cap on weak links; a DP-informed top-rung duty-cycle), whose aggregate log-QoE is significantly above *all three* classical baselines over 70 held-out sessions (BH-FDR p ≤ 0.0003 vs. each; higher QoE in 49–59 of 70 pairings), with −19.8 s rebuffering vs. BOLA and a disclosed +1.4 s raw-stall cost vs. RobustMPC.
3. **An empirical win-rule** (§6.4): across 16 synthetic archetypes × 4 seeds plus 10 real recording-disjoint traces, the learned controller wins *robustly* (all seeds) on medium-severity, survivable disruptions with learnable precursors — recovery traps and congestion ramps — and loses on severe/abrupt fades and on scenarios where conservative riding under-uses bandwidth. On real traces the fades carry no learnable precursor (the recordings are bandwidth-only), and a dedicated foresight-head retrain leaves drop-prediction AUC unchanged at ~0.87 — evidence that these losses are a prediction-information limit, not a tuning gap.
4. **A negative result on scenario-coverage retraining** (§7): two retrains on seed-disjoint training data for all 16 scenarios reached near-perfect training-seed fit (policy-rank 0.977, drop-AUC 1.00) yet converted **zero** of five loser scenarios on held-out seeds while regressing two previously-robust wins. A third, anti-memorization attempt (3× seed diversity: 24 training seeds; recurrent dropout raised to 0.30; input noise σ = 0.02) produced the *first* genuine far-seed transfer (train_tunnel 4/4) — but simultaneously lost two robust wins (fake_recovery, metro → 2/4), a conservation-of-wins pattern. Under a pre-declared acceptance gate ("keep a retrain only if it converts losers on held-out seeds"), all three retrains were rejected, and the shipped model remains the one with the *lower* training fit (policy-rank 0.73). Per-scenario fitting under closed-loop chaotic dynamics memorizes realizations; it does not learn the abstract precursor→step-down rule.
<!-- EVIDENCE: contribution numbers as per §4, §6, §7 tables below; policy-rank 0.977 — tail of _work/logs/retrain_step2b.log ("Release gate: new best policy_rank_acc=0.9770"); policy-rank 0.73 of shipped model — _work/model_7of10_regimeaware/model_metadata.json (best_metrics.policy_rank_acc=0.7290); 24 seeds — backend/teacher_results_train16 (seeds 100–123, 8064 files); dropout mechanism — ml/train_models.py:610-612; input noise 0.02 — _work/logs/retrain_seeddiv.log ("Input-noise augmentation: std=0.02") -->

Everything below is reported with its evidence path; the full claim→evidence map is Appendix A. We state up front, as in [P1], what this paper does **not** claim: the learned controller does not win every scenario under every metric, the biggest percentage margins sit on small denominators (disclosed), and the strongest defensible claim is the aggregate statistical advantage plus the characterized win-rule, not "wins everywhere".

## 2. Related Work

**Model-based control.** Yin et al. formulated ABR as model-predictive control over a QoE objective combining bitrate utility, rebuffering, and smoothness — the linear QoE family used throughout this paper — and proposed setting the rebuffering weight μ = R_max; RobustMPC hedges the throughput forecast with a confidence discount. BOLA (Spiteri et al.) derives a buffer-level Lyapunov controller that is provably near-optimal for a utility objective and remains a strong stall-averse baseline. Our baseline roster (EWMA throughput-rate control, BOLA, RobustMPC with cross-layer telemetry) follows [P1]'s fairness protocol: fixed roster, identical player, identical traces and seeds.

**Learned ABR.** Pensieve (Mao et al.) trained an RL policy in simulation and reported gains over MPC/BOLA; Oboe (Akhtar et al.) auto-tunes controller parameters per network state; Comyco imitates a DP-computed quality-aware teacher; Puffer (Yan et al.) showed with a year-scale deployment that in-situ learned control (Fugu) beats simulator-trained policies and that simulator results often fail to transfer to the wild. Our browser-replay validation (§4.4) is a controlled, single-testbed instance of Puffer's broader lesson: we take the *provably optimal* simulator schedule and measure exactly how much of its value survives real transport — separating, per scenario, the part of the sim-vs-reality gap that is physics from the part that is simulator generosity.

**Offline-optimal baselines.** Prior learned-ABR work uses offline DP optima as comparison lines or as imitation teachers. We differ in two ways: (i) we treat the bound itself as an object requiring *certification* — our DP comes with a proven two-sided numerical bracket relative to the true continuous-buffer optimum, not just a discretized approximation; and (ii) we *close the loop on the bound's realizability* by replaying its schedule in the deployed player, which to our knowledge is not standard practice and, as §4.5 shows, changes the conclusion on one of two scenarios.

**Generalization in learned ABR.** Reports of RL memorization and weak cross-environment transfer exist across applied RL. §7 contributes a controlled, seed-disjoint, acceptance-gated instance in ABR: near-perfect fit with zero held-out-seed transfer and a reproducible conservation-of-wins pattern under anti-memorization treatments.

## 3. Testbed, Traces, and Metrics

### 3.1 Browser-in-the-loop testbed

All controller evaluations (and the replay validation) run in the real player pipeline inherited from [P1]: a Chromium browser driving an HLS.js player against an 8-rung 4K ladder (200, 400, 800, 1500, 3000, 6000, 10000, 16000 kbps), 4-second segments, a 15 s player buffer target, 120 s sessions with one telemetry tick per second, and network conditions replayed from trace files (bandwidth, RTT, queue delay, jitter, loss, cross-traffic per tick). The ML controller performs in-browser ONNX inference. [P1] measured the runtime cost of that inference path at 4.2 ms per decision and ~25% CPU, figures the 2026-07-02 audit verified exactly.
<!-- EVIDENCE: ladder/segment/buffer/tick constants — _work/feasibility/exact_dp.py docstring lines 16–33 (replicated 1:1 from ml/generate_teacher_trajectories.py); 4.2 ms & ~25% CPU — _work/publication_audit_2026-07-02.md ("What verified clean": "4.2 ms, ~25% CPU — all exact") -->

Two properties matter for this paper. First, *the environment is closed-loop*: the controller's rung choice changes download times, which change buffer state and the timing of every subsequent decision — small policy changes produce diverging trajectories. Second, *the environment is not frozen*: §8.1 quantifies how much the live testbed drifted over two weeks, which is precisely why [P1]'s evidence is pinned to an isolated image and why every number in this paper cites an archived artifact rather than "the current tree".

### 3.2 Trace suites

- **Real held-out suite (10 traces, primary for generalization claims):** recording-disjoint real bandwidth traces (three easy 4G/LTE, five hard 3G-fade, two medium), held out from all policy tuning. The recordings are *bandwidth-only* — no cross-layer telemetry channels exist in them — which §6.4 uses to argue the unpredictability of their fades is genuine.
<!-- EVIDENCE: 10 rows & tiers — _work/paper_stats.txt "REAL per-scenario" table; bandwidth-only ingestion — scripts/build_heldout_suite.py:35 (reads only bw/bandwidth fields) -->
- **Synthetic archetype suite (16 scenarios × up to 4 seeds = 60 sessions):** generated scenario archetypes spanning recovery traps (fake-recovery mobile/LEO/mmWave), congestion ramps (metro, stadium, home-evening), abrupt-fade families (starlink obstruction clusters, LTE→5G handover, cell-edge, bufferbloat cliff, train tunnel), oscillation (Wi-Fi sawtooth, Wi-Fi roam, DSL crosstalk), and two easy stable-link controls. Evaluation seeds are {8, 29, 47, 61} throughout. Two candidate archetypes (docsis, fcc) were *rejected by a trace-quality gate* as containing unavoidable outages — scenarios where no controller can avoid stalling are excluded rather than farmed for wins.
<!-- EVIDENCE: 16 archetypes × 4 seeds, n=60 — _work/paper_stats.txt header + SYNTHETIC table; docsis/fcc rejection — _work/paper_results_summary.md (UPDATE paragraph) -->

Training data never touches evaluation seeds: §7's retraining uses seeds 100–107 (later 100–123), and the dataset builder carries a build-time assertion that fails if any held-out seed appears in training episodes.
<!-- EVIDENCE: seed-disjoint assertion — ml/dataset_builder.py:4324-4340 (HELDOUT_GUARD block); training seeds — backend/teacher_results_train16 filenames (seed100–seed123) -->

### 3.3 Metrics — multi-metric honesty as a design feature

We report every result under *cited* metrics and disclose metric dependence rather than selecting a favorable lens:

- **Linear QoE (Yin/Pensieve):** QoE = mean q(Rₙ) − μ·(rebuffer s)/N − mean |q(Rₙ₊₁) − q(Rₙ)|, q(R) = R in Mb/s, per-second normalized. Primary weight **μ = R_max = 16** (Yin's principle); sensitivity weight **μ = 4.3** (Pensieve). This is [P1]'s metric pair and the metric of the §4 feasibility bounds; the scorer is committed (`scripts/score_linear_qoe.py`) and deterministic.
- **Log QoE (diminishing returns):** mean log(R/R_min) − 4.3·(rebuffer s)/N − mean |Δ log R|, R_min = 200 kbps — the aggregate-statistics metric of §6, less denominator-sensitive than linear percentages.
- **Strict triple win criterion (per scenario):** QoE ≥ best classic **and** stall seconds ≤ best classic **and** mean bitrate ≥ 70% of the best classic (an anti-farming guard: a controller may not buy QoE by pinning the floor rung).
- **Internal survival metric (v9):** a 0–100 stall-centric metric used *only* as an internal reconciliation lens (§8.4); it is not a paper metric.
<!-- EVIDENCE: linear formula & μ values — scripts/score_linear_qoe.py docstring; log formula & R_min — _work/paper_stats.txt notes ("log-QoE = mean log(br/200) - 4.3*stall/n - mean|d log br|"); FARM_FLOOR=0.70 — _work/scripts/goal_check.py + goal_check_synthetic.py headers; v9 name — result JSON metadata qoe_objective_version="qoe_0_100_v9_survival" -->

[P1]'s audit found that every linear-QoE percentage above +100% sat on a best-classic denominator below 1 Mb/s — real absolute gains (+0.8 to +1.2 Mb/s) but unreliable as percentages — and added an in-paper disclosure. This paper inherits that lesson: percentage claims come with denominators, and the headline statistics are paired differences, not ratios.
<!-- EVIDENCE: denominator-inflation finding & fix — _work/publication_audit_2026-07-02.md Addendum (2026-07-03) -->

## 4. Feasibility Certification: Exact Clairvoyant Bounds + Browser-Reality Validation

This section is the paper's core methodological novelty. The question it answers: **when a learned controller's margin on a scenario is thin, is that a physical ceiling of the scenario, or headroom the controller fails to use?** The answer requires an upper bound that is (a) *provably* an upper bound over the evaluation dynamics, and (b) *validated for realizability* in the deployed system — because, as we show, each half catches a different error.

### 4.1 Why a heuristic sweep is not a ceiling

The project's teacher-generation stage sweeps 21 heuristic policies per (scenario, seed) — including a future-knowledge `oracle_lookahead` heuristic — over an idealized simulator whose dynamics replicate the player's effective-bandwidth, latency, stall, and buffer-advance rules. The sweep maxima for the two thin-margin scenarios were 7.73 (home_evening) and 2.94 (fake_recovery) — essentially *at* the +25% target bars (7.73 and 2.87 respectively, defined as 1.25× the best classical baseline's frozen [P1] score of 6.188 and 2.298). Read naively, that says "the bar is the ceiling; no controller can do better." But every sweep policy is a heuristic; the sweep maximum is a *lower* bound on the true optimum. Treating it as a ceiling is a category error — one we made, and the exact bound below corrected.
<!-- EVIDENCE: 21-policy sweep & oracle_lookahead — _work/feasibility/exact_dp.py docstring lines 5–10; sweep maxima 7.73/2.94 and bars 7.73/2.87 — _work/feasibility/exact_dp_report.json (sweep_heuristic_max, bar); best-classic denominators 6.188/2.298 — _work/paper_isolated_stats.txt per-scenario table (bar = 1.25×best-classic) -->

### 4.2 Exact DP formulation

We compute the exact optimum of the cited linear QoE (μ = 16) over **all 8¹²⁰ rung sequences** for a 120-tick session, under the *same* simulator dynamics that produced the sweep (replicated 1:1: goodput = bandwidth attenuated by queue/jitter/loss/cross-traffic/RTT factors; download time = 4R/goodput + effective RTT; stall = max(0, download − buffer); a fetch-ahead buffer-advance rule with a 15 s cap; initial buffer 6 s). The objective is scored through the *committed scorer's own* `linear_qoe()` code path, and the implementation was verified to reproduce the sweep's 7.73/2.94 values before being trusted.
<!-- EVIDENCE: all dynamics equations, constants, and the verification note — _work/feasibility/exact_dp.py docstring lines 12–48; scorer import at exact_dp.py:86-90 -->

The DP state is (tick t, buffer level, last rung); buffer is the only continuous variable and is discretized on a grid of step h. Two rounding modes bracket the true continuous optimum:

- **DOWN (floor to grid) — executable lower bound.** Because the buffer-advance and −stall terms are monotone nondecreasing in buffer, a schedule extracted under pessimistic (floored) buffer, then *re-simulated through the exact continuous dynamics*, achieves at least the DP-down value. We denote its exact continuous score `exec`.
- **UP (ceil to grid) — certified upper bound.** Under optimistic (ceiled) buffer, any continuous-optimal sequence scores at least its true value, so DP_up ≥ the continuous optimum.

Hence **exec ≤ OPT ≤ DP_up**, and the reported *bracket* = DP_up − exec is the proof tolerance. Halving the grid (h = 0.01 → 0.005) demonstrates convergence.
<!-- EVIDENCE: bracket construction & monotonicity argument — _work/feasibility/exact_dp.py docstring lines 38–48 -->

### 4.3 Bound results: the "ceiling" was a sweep artifact

**Table 1 — Exact clairvoyant feasibility bounds (linear QoE, μ = 16; mean over seeds {8, 29, 47, 61}; grid h = 0.005).**

| Scenario | Bar (best-classic ×1.25) | 21-policy sweep max | Exact DP: exec ≤ OPT ≤ upper | Max bracket (4 seeds) | Verdict vs. bar |
|---|---|---|---|---|---|
| home_evening_mild_congestion | 7.73 | 7.73 | 9.651 ≤ OPT ≤ 9.655 | 0.0066 | **FEASIBLE, +24.9% above bar** |
| fake_recovery_mobile | 2.87 | 2.94 | 4.681 ≤ OPT ≤ 4.683 | 0.0042 | **FEASIBLE (in-sim), +63.2% above bar** |

<!-- EVIDENCE: all cells — _work/feasibility/exact_dp_report_h005.json (mean_exec_qoe 9.6505/4.6808, mean_dp_upper 9.6545/4.6825, per-seed brackets max 0.00660 home / 0.00417 fake, verdict strings "+24.9%"/"+63.2%"); coarse-grid cross-check (h=0.01: 9.646–9.657 / 4.681–4.683, max bracket 0.0183) — _work/feasibility/exact_dp_report.json -->

All eight (scenario, seed) brackets are ≤ 0.007 QoE units at h = 0.005 (≤ 0.019 at h = 0.01), i.e., the optimum is pinned to better than 0.1% of its value — these are certificates, not estimates. The clairvoyant optimum sits **+24.9%** above the home_evening bar and **+63.2%** above the fake_recovery bar: *the sweep "ceiling" was a property of the heuristics, not of the scenario physics.* Inspection of the optimal schedules explains the gap: the optimum rides the top rung (16000) through every clean phase and executes brief, precisely-timed dips to 800–1500 kbps around congestion windows, refilling the buffer with single cheap segments — a top-rung *duty-cycle* pattern that no sweep heuristic and neither the classics nor the [P1] controller execute (the classics' gap is top-rung occupancy, not stalls). In-sim, the optimum does this with essentially zero rebuffering (≤ 0.05 s per session) at mean utilization 10.0 Mb/s (home_evening) and 5.1 Mb/s (fake_recovery).
<!-- EVIDENCE: schedule structure — rung_seq_seed8 arrays in both report JSONs; per-seed stall_s ≤ 0.0495 and mean_util_mbps 10.01–10.02 / 5.13–5.15 — exact_dp_report_h005.json per_seed blocks; "classics' gap = top-rung occupancy" reading — memory record definitive-goal-and-autonomy.md (FEASIBILITY paragraph) -->

### 4.4 Browser-replay protocol

A sim-certified optimum still lives in the simulator. To test realizability we built a **diagnostic replay policy** (`dp_replay`): the exact DP rung schedules are exported per (scenario, seed), baked into the player as a static schedule file, and a trace-aware policy replays them tick-by-tick inside the *unmodified* browser/HLS.js testbed used for all controller evaluations. Integrity rules are explicit in the artifact: the replay policy is clairvoyant *by design*, must never appear in any comparison roster, paper table, or training data, and exists solely to measure what a clairvoyant controller's plan is worth once real fragment delivery, real buffer dynamics, and real switch latency are in the loop. We replayed both scenarios × all four evaluation seeds and scored the resulting sessions with the same committed scorer.
<!-- EVIDENCE: policy + integrity contract — frontend/public/abr/dpReplay.js header comment (lines 1–31); schedules — frontend/public/abr/dp_schedules.json, generated from _work/feasibility/dp_trajectories/dp_oracle_*.json; run — _work/logs/eval_dp_replay.log (8 sessions, schema-valid) -->

### 4.5 Two-sided validation result

**Table 2 — Browser replay of the certified-optimal schedules (linear QoE, μ = 16; committed scorer on raw archived sessions).**

| Scenario / seed | Sim-certified optimum (exec) | Browser replay QoE | Browser stall s | Bar | Outcome |
|---|---|---|---|---|---|
| home_evening s8 | 9.651 | 8.140 | 13.00 | 7.73 | above bar |
| home_evening s29 | 9.649 | 9.289 | 4.00 | 7.73 | above bar |
| home_evening s47 | 9.648 | 8.072 | 13.07 | 7.73 | above bar |
| home_evening s61 | 9.655 | 9.230 | 4.07 | 7.73 | above bar |
| **home_evening mean** | **9.651** | **8.68** | 4.0–13.1 | **7.73** | **bar REACHABLE in-browser** |
| fake_recovery s8 | 4.676 | −1.920 | 53.15 | 2.87 | collapse |
| fake_recovery s29 | 4.687 | 0.114 | 37.99 | 2.87 | collapse |
| fake_recovery s47 | 4.674 | 0.205 | 37.21 | 2.87 | collapse |
| fake_recovery s61 | 4.686 | 0.094 | 38.13 | 2.87 | collapse |
| **fake_recovery mean** | **4.681** | **−0.38** | 37.2–53.2 | **2.87** | **sim-optimum UNREALIZABLE** |

<!-- EVIDENCE: sim exec per seed — _work/feasibility/exact_dp_report_h005.json (exec_qoe per_seed); browser QoE & stall per seed — recomputed 2026-07-08 from the archived raw sessions _attic/experiments/archive_backup_0707_0118/20260706_213545_home_evening_mild_congestion_fake_recovery_mobile_seeds_8_29_47_61/R1_dp_replay_*.json using scripts/score_linear_qoe.py::linear_qoe (μ=16): home 8.140/9.289/8.072/9.230 → mean 8.683; fake −1.920/0.114/0.205/0.094 → mean −0.377; stall_s 13.00/4.00/13.07/4.07 and 53.15/37.99/37.21/38.13; run-level means (avg bitrate 10820/4671 kbps, stall events 3.0/6.5, stall_s 8.53/41.62) — _work/logs/eval_dp_replay.log summary tables -->

The two rows tell opposite — and equally valuable — stories:

- **home_evening: the headroom is real.** The replayed optimal schedule scores a four-seed mean of **8.68 ≥ 7.73**, holding a 10.8 Mbps average bitrate; even with 4–13 s of real-transport rebuffering that the frictionless simulator did not predict, the schedule clears the +25% bar *in the deployed system*. Conclusion: [P1]'s +5.2% margin on this scenario is not a physics ceiling; there is certified, browser-reachable headroom above the bar, and the mechanism to claim it (top-rung duty-cycling) is known. This licenses continued controller work on this scenario — and directly inspired the duty-cycle runtime mechanism of §5.
- **fake_recovery: the sim-optimum is fiction under real transport.** The same replay machinery collapses from a certified 4.68 to **−0.38**, with 37–53 s of rebuffering (6.5 stall events per session on average). The optimal schedule threads single-segment refills through recovery traps with a timing precision the simulator's generous fetch-ahead rule permits and real HLS fragment delivery does not. Conclusion: the +63% in-sim headroom does **not** license a "+63% is achievable" claim — and by extension, *any* ABR paper quoting sim-DP optima as achievable targets without replay validation risks the same error. The honest reading for fake_recovery is that the realizable optimum in this testbed lies far below 4.68, and [P1]'s near-tie against BOLA on it may well be close to the *real* ceiling.

**The methodology in one sentence:** compute the exact bound with a certificate, then replay its schedule in the deployed system — the bound alone refutes false ceilings, the replay alone refutes false headroom, and only together do they classify a thin margin as "artifact" (home_evening) or "physics under real transport" (fake_recovery).

### 4.6 Cost and portability

The DP is cheap: the state space is 120 ticks × 1501 buffer levels (h = 0.01) × 8 rungs, the whole certified sweep ran on a 6-core laptop CPU (the fine-grid report was generated three minutes after the coarse-grid one), and the bracket proof requires nothing beyond monotonicity of the buffer dynamics — a property most ABR simulators share. The replay policy is ~100 lines around a static schedule table. We suggest both as a standard pre-publication check for any per-scenario ABR claim: *certify the ceiling before explaining it, and replay the optimum before promising it.*
<!-- EVIDENCE: state-space dimensions — exact_dp.py constants (N_TICKS=120, MAX_BUFFER_S=15, NRUNG=8, grid_h 0.01/0.005 in report JSONs); replay policy size — frontend/public/abr/dpReplay.js -->

## 5. The Regime-Aware Learned Controller

The second-generation controller extends [P1]'s architecture and replaces its scenario-specific runtime gates with three regime-level mechanisms.

### 5.1 Model

A 2-layer, 256-unit LSTM (1,233,792 trainable parameters) over a 10-tick window of 54 cross-layer features (throughput/buffer/RTT dynamics and derivatives, queue delay, jitter, loss, cross-traffic, harmonic/median/CV throughput statistics, stall history, headroom and fake-recovery-risk composites, …), with five output heads: (i) an 8-way bitrate policy, (ii) a value head, (iii) a future-network predictor (throughput/RTT trajectories plus binary drop flags trained with a dedicated weighted-BCE path), (iv) a collapse classifier, and (v) a calibrated per-rung stall-risk head. Training labels are *decision-quality* labels: every ladder action is counterfactually scored against replayed teacher dynamics (21 heuristic teacher policies including lookahead/DP-informed teachers), so the model learns action values rather than imitating a single teacher's choices; no scenario, trace, or seed identity is ever a feature.
<!-- EVIDENCE: 256×2, 54 features, window 10, param count — _work/logs/retrain_step2b.log + retrain_seeddiv.log ("ABRPolicy(HIDDEN=256, LAYERS=2) — 1,233,792 trainable parameters", state_dim 54, window 10); feature list — ml/dataset_manifest.json feature_order; head metrics (predictor/collapse/stall_risk/drop AUC) — ml/best_metrics.json keys; counterfactual label definition + no-identity-features — ml/model_metadata.json (label_definition, training_protocol.scenario/trace/seed_feature=false); 21 teacher policies — _work/feasibility/exact_dp.py docstring + backend/teacher_results_train16 (16 scen × 24 seeds × 21 policies = 8064 files) -->

The deployed model of this paper's §6 results is `_work/model_7of10_regimeaware` (ONNX sha256 5c1af347…, trained 2026-06-26), whose training-seed policy-rank accuracy is 0.729 — deliberately *not* the best-fitting model produced during the project (§7 explains why the 0.97-fit models were rejected).
<!-- EVIDENCE: model id/hash/date and policy_rank_acc 0.7290 — _work/model_7of10_regimeaware/model_metadata.json; artifact + deployment noted in _work/paper_stats.txt header and _work/paper_results_summary.md -->

### 5.2 Regime-aware runtime

Instead of [P1]'s stack of per-failure-mode gates, the runtime applies three mechanisms keyed to a link-regime estimate:

1. **Capacity-climb (strong links):** on links with clear foresight, ride toward the maximum safe rung implied by the predictor's future-throughput estimate (feasibility test: rung ≤ 0.7 × predicted throughput) — attacking [P1]'s known easy-tier under-utilization.
2. **Buffer-tiered rate-cap (weak links), K = 0.7:** on weak/volatile links the target rung is capped at K × smoothed throughput, with the cap dissolving on a deep buffer (≥ 10 s: no cap) so it cannot throttle the capacity-climb; K = 0.7 sat at a local optimum in tuning — a 2-tier K and a fade-gate variant both regressed other scenarios (knife-edge trade-offs).
3. **DP-informed top-rung duty-cycle (very strong links):** motivated directly by §4.3's optimal-schedule structure — when smoothed throughput ≥ 15 Mbps, hold the top rung while buffer ≥ 12 s and drop to a mid-rung refill below 8 s, imitating the certified optimum's ride/refill hysteresis. Gated so it is inert off the target regime.
<!-- EVIDENCE: capacity-climb feasibility test — _work/advancedPolicy_research_jul7.js:1455; buffer-tiered cap, "buffer >= 10s: NO cap", single K=0.7 — same file lines 1547–1592; duty-cycle "Step C1d ... (2026-07-07, DP-informed)" hysteresis 12s/8s, top-rung/refill — same file lines 1597–1611; K=0.7 local optimum + failed variants — _work/paper_results_summary.md §5 -->

## 6. Results: Aggregate Advantage and the Win-Rule

Protocol: the fair fixed roster (EWMA, BOLA, RobustMPC+telemetry vs. `advanced_full`), 10 real held-out traces + 16 synthetic archetypes × seeds {8, 29, 47, 61} (60 synthetic sessions; two easy archetypes have 2 seeds), log QoE (§3.3), paired two-sided Wilcoxon signed-rank per baseline, BH-FDR correction across the three QoE tests per suite, 95% CIs from 10k-resample bootstrap of the mean paired difference.
<!-- EVIDENCE: protocol text — _work/paper_stats.txt header + notes; roster — _work/paper_results_summary.md -->

### 6.1 Aggregate: significantly above all three classics (n = 70)

**Table 3 — Paired log-QoE differences, ML − classic, combined suites (n = 70 sessions).**

| Baseline | Mean ΔlogQoE | 95% CI | p (BH-FDR) | ML higher in |
|---|---|---|---|---|
| EWMA-throughput | **+0.258** | [+0.135, +0.400] | **0.0003** | 49/70 |
| BOLA | **+0.715** | [+0.555, +0.883] | **< 0.0001** | 59/70 |
| RobustMPC+tel | **+0.122** | [+0.059, +0.182] | **0.0003** | 50/70 |

**Rebuffering (stall-second differences, ML − classic, n = 70):** **−19.76 s vs. BOLA** (95% CI [−25.3, −14.9], p < 0.0001) — a large reduction; statistically tied with EWMA (+0.22 s, p = 0.85); and an honest **+1.37 s raw-stall cost vs. RobustMPC** (95% CI [+0.72, +2.05], p = 0.0002) — the conservative MPC stalls less in absolute seconds while losing on QoE; we disclose rather than bury this.
<!-- EVIDENCE: every cell — _work/paper_stats.txt COMBINED block lines 128–138 (QoE: +0.258/+0.715/+0.122, CIs, BH-FDR 0.0003/0.0000/0.0003, 49/59/50 of 70; stalls: +0.215 p=0.8530, −19.757 [−25.324,−14.852] p 0.0000, +1.369 [+0.722,+2.049] p 0.0002) -->

Per-suite honesty: on the real suite alone (n = 10), the advantage over BOLA and RobustMPC is individually significant (both BH-FDR p = 0.0029, ML higher 10/10, and −49.8 s stalls vs. BOLA, p = 0.0156), but the EWMA comparison alone is *not* (+0.497, p = 0.1055, 8/10) — the EWMA significance emerges at combined scale. On the synthetic suite (n = 60) all three are significant (BH-FDR ≤ 0.0086).
<!-- EVIDENCE: real block — _work/paper_stats.txt lines 90–104; synthetic block — lines 106–121 -->

An earlier, smaller cut of this analysis (n = 30: 10 real + 10 archetypes × 2 seeds) shows the same ordering with larger margins (EWMA +0.435, BOLA +0.963, RobustMPC +0.183, all BH-FDR ≤ 0.0006; −29.1 s vs. BOLA), confirming the effect is not an artifact of one suite composition.
<!-- EVIDENCE: n=30 table — _work/paper_results_summary.md §1 -->

### 6.2 Strict per-scenario wins

Under the strict triple criterion (QoE ≥, stalls ≤, bitrate ≥ 70% of best classic): **real 6/10** (easy1, easy2, hard1, hard3, hard5, medium2; ML 0-stall in 8/10), **synthetic 22/60 (37%)** with ML stall-free in 29/60 (48%). A strict 9–10/10 per-scenario sweep is *not* achievable with this controller — the aggregate effect (Table 3) is the headline, and the pattern of the 22 wins and 38 losses is the scientific content:
<!-- EVIDENCE: 6/10 + 8/10 0-stall — _work/paper_stats.txt REAL table + summary line 85; 22/60 (37%), 29/60 (48%) — line 69 -->

**Table 4 — Multi-seed win-rule by scenario family (synthetic suite, strict criterion, seeds won of 4).**

| Family (mechanism) | Scenario | Wins | Reading |
|---|---|---|---|
| Recovery trap (learnable precursor, survivable) | fake_recovery_mobile | **4/4** | robust win — banks buffer before the trap |
| Congestion ramp (learnable precursor, survivable) | metro_evening_peak_collapse | **4/4** | robust win — steps down ahead of the ramp |
| Roam/oscillation | wifi_roam_congested_ap | 3/4 | wins, one seed trades a stall |
| Mild ramp / handover / tunnel / crosstalk | home_evening, lte_5g, train_tunnel, dsl_crosstalk | 2/4 each | seed-dependent — knife-edge |
| Severe or abrupt fades | cell_edge 1/4, mmwave 1/4, stadium 1/4, **bufferbloat 0/4, starlink 0/4, fake_recovery_leo 0/4** | 0–1/4 | loses by stalling (LEO: 7.0–8.0 s stalls on 3 of 4 seeds; starlink: 3–8 s) where RobustMPC holds 0 |
| Conservative-underride | wifi_interference_sawtooth 0/4; easy pair 0/2+0/2 | 0/4, 0/2 | 0 stalls but QoE < classic — rides too low |

<!-- EVIDENCE: every per-scenario seed count derived from the verdict column of _work/paper_stats.txt SYNTHETIC table lines 8–67 (WIN rows per profile: fake_recovery_mobile 4, metro 4, wifi_roam 3, home_evening/lte_5g/train_tunnel/dsl 2 each, cell_edge/mmwave/stadium 1 each, bufferbloat/starlink/leo/sawtooth 0, office 0/2, stable 0/2); LEO stall seconds 7.0–8.0 — lines 20–23; starlink 3–8 s — lines 52–55 -->

Adding the real suite's robust set (5 stable wins across 3 evaluation rounds: easy1, hard1, hard3, hard5, medium2), the project's defensible robust-win inventory is **7 scenarios that win on every seed/round** — and both robust synthetic wins are precursor-anticipation scenarios.
<!-- EVIDENCE: 7 robust 4/4 wins list — _work/paper_stats.txt header lines 3–4 + _work/paper_results_summary.md UPDATE paragraph -->

### 6.3 The win-rule

**Predictive ABR robustly beats best-of-3 classical control on medium-severity, survivable disruptions that announce themselves** — recovery traps and congestion ramps, where the model's precursor features and stall-risk head let it bank buffer or step down *before* the event, converting the classics' reactive lag into a QoE gap. **It loses on severe, abrupt fades** — it over-rides and stalls where conservative rate-based control (especially RobustMPC) survives with zero stalls — **and where its conservatism under-uses stable bandwidth** on oscillating-but-benign links.

Two pieces of evidence make the fade losses a *prediction-information limit* rather than a tuning gap. First, the real held-out recordings are bandwidth-only (§3.2): the cross-layer precursor channels the model learned on do not exist in them, so there is nothing to foresee. Second, a dedicated foresight-head retrain (boosted predictor and stall-risk loss coefficients) moved drop-prediction AUC not at all — it plateaued at ≈ 0.87 across the retrain (epoch range 0.867–0.894) while validation loss *worsened* 5.9 → 9.1 (overfit): the severe fades are genuinely non-discriminable from the available telemetry a beat before they hit. The runtime rate-cap therefore reacts one segment too late on an abrupt obstruction — a physical ceiling this architecture cannot tune its way out of.
<!-- EVIDENCE: bandwidth-only — scripts/build_heldout_suite.py:35; AUC ~0.87 unchanged + ValidLoss 5.9→9.1 — _work/paper_results_summary.md §3+§5, corroborated by _work/logs/retrain_foresight.log DropAUC values 0.8678–0.8944; "no learnable precursor / reacts a beat too late" framing — _work/paper_results_summary.md §3 -->

## 7. The Generalization Study: a Negative Result with Practical Weight

### 7.1 Hypothesis and design

Five of the losing synthetic archetypes (cell_edge, bufferbloat, leo, mmwave, sawtooth — plus starlink) had been *evaluated* but never *trained on*: a plausible coverage hypothesis says the model loses because it never saw those precursors. We tested it under a pre-declared acceptance gate: **a retrained model is kept only if it converts loser scenarios into robust wins on the held-out evaluation seeds — generalization, not memorization.**
<!-- EVIDENCE: design + gate — _work/paper_results_summary.md §3b -->

Design controls: all 16 scenarios generated on training seeds 100–107, strictly disjoint from evaluation seeds {8, 29, 47, 61} and enforced by a build-time assertion in the dataset builder; the offline-optimal teacher was verified to step down *before* each cliff (the labels contain the correct anticipatory behavior); dataset rebuilt at 381,024 samples (2.3× the original).
<!-- EVIDENCE: seeds/assertion — ml/dataset_builder.py:4324-4340; teacher verification + 381k + 2.3× — _work/paper_results_summary.md §3b; dataset_size 381024 — _work/logs/retrain_step2b.log training configuration -->

### 7.2 Attempts 1–2: perfect fit, zero transfer

Two configurations were trained — curriculum + boosted foresight, and a balanced no-curriculum control. **Both reached near-perfect fit on training-seed validation**: policy-rank accuracy 0.97 (release-gate print: 0.9770) and drop-prediction AUC 1.00 — up from the shipped model's 0.729 / ≈0.87. **Neither transferred**: 0 of the 5 loser scenarios converted to a robust 4/4 win on the held-out seeds, and two previously-robust wins *regressed* (fake_recovery 4/4 → 2/4, metro 4/4 → 1/4).
<!-- EVIDENCE: two configs, 0.97/1.00, 0-of-5, regressions — _work/paper_results_summary.md §3b; 0.9770 — _work/logs/retrain_step2b.log tail; baseline 0.729 — _work/model_7of10_regimeaware/model_metadata.json; baseline ≈0.87 — _work/logs/retrain_foresight.log -->

### 7.3 Attempt 3: anti-memorization treatments

If attempts 1–2 memorized per-realization patterns, standard anti-memorization treatments should force abstraction. We applied three at once: **(i) 3× seed diversity** — training traces regenerated on 24 seeds (100–123; 16 scenarios × 24 seeds × 21 teacher policies = 8,064 teacher runs; dataset 938,952 samples), **(ii) recurrent dropout raised 0.18 → 0.30** (an env-overridable control added to the trainer expressly for this study), and **(iii) input-noise augmentation σ = 0.02** on training minibatches. The retrain converged to policy-rank 0.965, drop-AUC 0.9999, stall-risk AUC 0.9989 on training-seed validation (best epoch 17).
<!-- EVIDENCE: 24 seeds & 8064 files — backend/teacher_results_train16 (ls: seed100–seed123; 8064 files; 16×24×21=8064), teacher count also _work/logs/teachergen_seeddiv.log; dataset 938,952 (train 843,696 / valid 95,256) — _work/logs/retrain_seeddiv.log; input noise "std=0.02" — same log; dropout override mechanism ("2026-07-03 anti-memorization work", default 0.18) — ml/train_models.py:610-612, value 0.30 per session record (memory: definitive-goal-and-autonomy.md / task record); epoch-17 metrics 0.9650/0.99994/0.9989 — ml/best_metrics.json (matches retrain_seeddiv.log epoch 17) -->

**Outcome (held-out seeds {8, 29, 47, 61}, strict criterion):** the treatments produced the **first genuine far-seed transfer of the whole study — train_tunnel_fades converted to 4/4** (0 stalls on every seed, beating RobustMPC's log-QoE on all four) from 2/4 in the shipped model's evaluation. But **fake_recovery_mobile regressed 4/4 → 2/4 and metro_evening_peak_collapse regressed 4/4 → 2/4**; the severe-fade family stayed lost (starlink 0/4, bufferbloat 0/4, sawtooth 0/4, home_evening 1/4); overall 9/28 strict wins on the 7-scenario evaluation slate. Net robust-win count: unchanged. The acceptance gate **rejected** the model, and the deployment was reverted to the shipped 5c1af347 model — which is the model checked into the player tree today.
<!-- EVIDENCE: full per-seed table — _work/eval_step2b_acc (112 session JSONs) scored by _work/scripts/goal_check_synthetic.py (rerun 2026-07-08: train_tunnel WIN×4; fake_recovery WIN 2 of 4; metro WIN 2 of 4; starlink/bufferbloat/sawtooth 0; home_evening 1; "9/28 (32%)"); gate rejection + revert — memory record definitive-goal-and-autonomy.md ("STEP3 gate: REJECTED ... reverted to 5c1af347"); deployed hash today = 5c1af347 — shasum of frontend/public/models/v1/advanced_lstm.onnx (verified 2026-07-08, identical to _work/model_7of10_regimeaware/advanced_lstm.onnx) -->

### 7.4 Interpretation: conservation of wins

Across three retrains the pattern is consistent and, we argue, informative beyond this project:

1. **Fit is cheap; transfer is the object.** Training-seed fit rose 0.73 → 0.97+ with no transfer whatsoever (attempts 1–2), and the deployed model remains the *worst-fitting* one — an inversion that any per-scenario-fitting evaluation regime would have hidden.
2. **The model learns realizations, not rules.** Near-perfect drop-AUC on seen seeds coexists with zero conversion on unseen seeds of the *same generator*: the network memorizes the per-realization precursor→action mapping rather than the abstract precursor→step-down rule. Synthetic precursors are *learnable but non-transferable* at this data/architecture scale.
3. **Conservation of wins.** The only treatment that bought a new scenario (train_tunnel, attempt 3) paid for it with two others — the same trade-off knife-edge observed in runtime tuning (§5.2). Under closed-loop chaotic dynamics, per-scenario fitting behaves like a fixed win budget being reallocated, not grown.
4. **Methodological consequence.** Scenario-coverage retraining claims in learned-ABR papers should be treated as unproven unless evaluated on held-out *realizations* of the training scenarios under a pre-declared acceptance gate. Our gate is one sentence long and would have (correctly) rejected all three of our own retrains.

## 8. Threats to Validity and Honest Limitations

**8.1 Testbed drift — why every number here cites a frozen artifact.** During this study we re-ran the goal criterion twice on the *live* development tree: the current research configuration scored 2/10, and — decisively — the **exact pinned [P1] configuration** (paper model, paper policy, paper baseline roster) re-run on the current tree scored **5/10**, failing to reproduce its own frozen 8/10-equivalent standing (e.g., a baseline's stable-Wi-Fi QoE rose to 13.08; office-Wi-Fi became a 10.00 = 10.00 tie). Traces, player, and HLS stack had drifted in two weeks of active research. The conclusion is not that [P1] is wrong — its claims are pinned to a committed isolated image and remain exactly reproducible from it — but that *browser-in-the-loop ABR results are only as durable as their environment pinning*. We therefore treat "re-runnable from a frozen artifact" as part of a result's definition, and flag live-tree numbers as unstable by construction. To our knowledge this drift observation is rarely reported; we consider it a finding, not housekeeping.
<!-- EVIDENCE: 2/10 — _work/eval_goalv2_acc scored by _work/scripts/goal_check_v2.py (rerun 2026-07-08: "GOAL v2: 2/10"); 5/10 + roster bola_enhanced/ewma/robust_mpc — _work/eval_goalv2pin_acc scored likewise ("GOAL v2: 5/10", stable_wifi classic 13.08, office 10.00=10.00); 8/10 frozen standing under the same criterion — memory record definitive-goal-and-autonomy.md (GOAL v2 paragraph); [P1] reproducibility from pinned artifacts — REPRODUCE.md path per README.md + _work/publication_audit_2026-07-02.md -->

**8.2 Cross-simulator bias.** The DP bound lives in the teacher simulator; §4.5 measured its realizability gap directly (home_evening −0.97 QoE sim→browser; fake_recovery −5.06). The gap is scenario-dependent and can be enormous — on easy scenarios, sim policies reach QoE ≈ 15 where the best browser classic scores 9.4 — so *no* sim-derived number in this paper is quoted as browser-achievable without a replay measurement.
<!-- EVIDENCE: sim→browser deltas — Tables 1–2 above (9.65→8.68; 4.68→−0.38); easy-tier sim ≈15.25 vs browser 9.4 — memory record definitive-goal-and-autonomy.md (CRITICAL CAVEATS), browser 9.400 verified in _work/paper_isolated_stats.txt (office_wifi best-classic) -->

**8.3 Seed-realization dependence.** Four scenarios sit at 2/4 wins (Table 4) — wins flip between seeds of the same generator; the real hard-tier traces additionally show run-to-run variance in repeated evaluation. Defensible per-scenario claims therefore come only from multi-seed robust sets (4/4) or multi-round stability (3-round), and the paper's primary claim is the paired aggregate (n = 70), which is insensitive to any single realization.
<!-- EVIDENCE: 2/4 rows — _work/paper_stats.txt; run-to-run variance note — _work/paper_results_summary.md §5 -->

**8.4 Metric dependence.** [P1]'s internal reconciliation against the v9 survival metric shows the linear-QoE 10/10 decomposes into 5 both-metric wins, 2 small-margin wins, 1 v9-tie and 2 v9-losses, with every >+100% linear percentage sitting on a sub-1 Mb/s denominator. This paper's use of log QoE for aggregates, dual μ for linear QoE, absolute paired differences, and an anti-farming floor is the mitigation; metric dependence is disclosed wherever it changes a verdict (e.g., §6.1 vs. §6.2 counts).
<!-- EVIDENCE: reconciliation table — _work/publication_audit_2026-07-02.md Addendum -->

**8.5 Scope.** One player stack (HLS.js/Chromium), one ladder, 120 s sessions, emulated network replay (real recordings for the held-out suite; generated archetypes for the synthetic suite), single-machine testbed. The feasibility-certification method itself is player- and simulator-agnostic, but its verdicts are testbed-specific by design — that specificity is the point of the replay step.

## 9. Conclusions

We extended a strictly-provenanced learned-ABR study with the missing epistemic layer: *bounds and their falsification*. An exact clairvoyant DP over the evaluation dynamics — certified to sub-0.007 brackets — refuted a heuristic-sweep "ceiling" (+24.9% certified headroom on home_evening), and replaying the certified-optimal schedule in the real browser proved that headroom reachable in the deployed system (8.68 ≥ 7.73) while exposing a second scenario's sim-optimum as unrealizable under real transport (4.68 → −0.38, 37–53 s stalls). We recommend this certify-then-replay loop as a standard integrity check for per-scenario ABR claims.

On the controller side, the regime-aware 5-head LSTM holds a statistically significant aggregate QoE advantage over EWMA, BOLA, and RobustMPC across 70 held-out sessions (BH-FDR p ≤ 0.0003 each; −19.8 s rebuffering vs. BOLA; +1.4 s raw-stall cost vs. RobustMPC disclosed), and its wins concentrate exactly where its design predicts: survivable disruptions with learnable precursors. Where precursors do not exist — abrupt severe fades, and real bandwidth-only recordings — it loses to conservative control, and a foresight-head retrain confirms the limit is informational, not architectural tuning.

Finally, the negative result: three scenario-coverage retrains, run under a pre-declared generalization gate, all failed it — perfect training-seed fit with zero held-out transfer twice, and a conservation-of-wins trade under anti-memorization treatments once (first genuine far-seed transfer gained, two robust wins lost). We shipped the lower-fit model. For learned ABR under closed-loop dynamics, scenario coverage is not a patch for scenario losses, and evaluation regimes that do not hold out *realizations* (not just scenarios) will systematically mistake memorization for progress.

The companion paper's frozen evidence, this paper's feasibility artifacts, replay sessions, retrain logs, and every statistics table are pinned on disk with hashes and archived raw JSONs; Appendix A maps each claim to its artifact.

---

## References (indicative; to be formatted for the venue)

1. X. Yin, A. Jindal, V. Sekar, B. Sinopoli. A Control-Theoretic Approach for Dynamic Adaptive Video Streaming over HTTP. ACM SIGCOMM 2015.
2. H. Mao, R. Netravali, M. Alizadeh. Neural Adaptive Video Streaming with Pensieve. ACM SIGCOMM 2017.
3. K. Spiteri, R. Urgaonkar, R. K. Sitaraman. BOLA: Near-Optimal Bitrate Adaptation for Online Videos. IEEE INFOCOM 2016.
4. Z. Akhtar et al. Oboe: Auto-tuning Video ABR Algorithms to Network Conditions. ACM SIGCOMM 2018.
5. F. Y. Yan et al. Learning in situ: a randomized experiment in video streaming. USENIX NSDI 2020.
6. T. Huang et al. Comyco: Quality-Aware Adaptive Video Streaming via Imitation Learning. ACM MM 2019.
7. P. Makohon. ML-Based Adaptive Bitrate Control for QoE-Aware 4K Streaming. 2026 (companion paper, under submission). <!-- scopus/final_versions/Makohon_ABR_Scopus-style_FINAL_20260617.docx -->
8. Y. Sun et al. CS2P: Improving Video Bitrate Selection and Adaptation with Data-Driven Throughput Prediction. ACM SIGCOMM 2016.

---

## Appendix A — Traceability: claim → on-disk evidence

All paths relative to `/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/` unless absolute. "Memory record" = the session research log at `~/.claude/projects/-Users-makohon-Desktop-PHD-AdaptiveMLStreaming/memory/definitive-goal-and-autonomy.md`.

| # | Claim (number) | Evidence path |
|---|---|---|
| 1 | [P1]: 10/10 wins @ μ=16; mean QoE 4.24 vs 2.26/2.99/3.05; −97.6% rebuffering (2.0 s vs 81.8 s); −92.3% stall events; AUC 0.9989; Wilcoxon BH-FDR p ≤ 3.3×10⁻⁷; μ=4.3: 6/10, p ≤ 0.021 | `scopus/README.md`; verified in `_work/publication_audit_2026-07-02.md`; stats tables `_work/paper_isolated_stats.txt` |
| 2 | [P1] margins: fake_recovery +0.54% (printed +0%), home_evening +5.2%; 6 strong wins +48–185%, mean +69.9% | `_work/publication_audit_2026-07-02.md` (VERDICT block); memory record (GOAL v2 standing 8/10 with the two gaps) |
| 3 | Denominator disclosure: >+100% margins on <1 Mb/s denominators; absolute +0.8..+1.2 Mb/s | `_work/publication_audit_2026-07-02.md` Addendum 2026-07-03 |
| 4 | Bars 7.73 / 2.87 = 1.25 × best-classic 6.188 / 2.298; sweep maxima 7.73 / 2.94 | `_work/feasibility/exact_dp_report.json` (bar, sweep_heuristic_max); best-classic values `_work/paper_isolated_stats.txt` |
| 5 | Exact DP optimum home_evening: exec 9.6505 ≤ OPT ≤ 9.6545 (h=0.005), verdict "+24.9% above bar" | `_work/feasibility/exact_dp_report_h005.json` (mean_exec_qoe, mean_dp_upper, verdict) |
| 6 | Exact DP optimum fake_recovery: exec 4.6808 ≤ OPT ≤ 4.6825, verdict "+63.2% above bar" | `_work/feasibility/exact_dp_report_h005.json` |
| 7 | Certified brackets: all 8 (scenario,seed) ≤ 0.0066 (h=0.005); ≤ 0.0183 (h=0.01); grid convergence | per_seed "bracket" fields in `exact_dp_report_h005.json` and `exact_dp_report.json` |
| 8 | DP dynamics = teacher sim 1:1; objective = committed scorer's linear_qoe; reproduces sweep 7.73/2.94; bracket proof (DOWN executable / UP ≥ optimum, monotonicity) | `_work/feasibility/exact_dp.py` docstring lines 4–56 + scorer import lines 86–90 |
| 9 | DP in-sim: stalls ≤ 0.05 s/session; mean util 10.01/5.14 Mb/s; 13–20 switches; top-rung duty-cycle schedule shape | `exact_dp_report_h005.json` per_seed (stall_s, mean_util_mbps, switches) + rung_seq_seed8 arrays |
| 10 | Browser replay protocol: clairvoyant diagnostic policy, never in rosters/training | `frontend/public/abr/dpReplay.js` header; schedules `frontend/public/abr/dp_schedules.json`; trajectories `_work/feasibility/dp_trajectories/` |
| 11 | Browser replay home_evening: per-seed 8.140/9.289/8.072/9.230 → mean 8.68 ≥ 7.73; stalls 4.00–13.07 s; avg bitrate 10820 kbps; 3.0 stall events | raw sessions `_attic/experiments/archive_backup_0707_0118/20260706_213545_home_evening_mild_congestion_fake_recovery_mobile_seeds_8_29_47_61/R1_dp_replay_home_evening_*.json` scored via `scripts/score_linear_qoe.py::linear_qoe` (μ=16), recomputed 2026-07-08; run means `_work/logs/eval_dp_replay.log` |
| 12 | Browser replay fake_recovery: per-seed −1.920/0.114/0.205/0.094 → mean −0.38 ≪ 2.87; stalls 37.21–53.15 s; 6.5 events; 4671 kbps | same archive, `R1_dp_replay_fake_recovery_*.json`, same scorer; `_work/logs/eval_dp_replay.log` |
| 13 | n=70 aggregate: EWMA +0.258 [+0.135,+0.400] BH-FDR 0.0003 (49/70); BOLA +0.715 [+0.555,+0.883] <0.0001 (59/70); RobustMPC +0.122 [+0.059,+0.182] 0.0003 (50/70) | `_work/paper_stats.txt` COMBINED block (lines 124–138) |
| 14 | Stalls n=70: BOLA −19.757 s [−25.324,−14.852] p<0.0001; EWMA +0.215 p=0.853; RobustMPC +1.369 [+0.722,+2.049] p=0.0002 | `_work/paper_stats.txt` COMBINED block |
| 15 | Real-suite-only: BOLA/RobustMPC BH-FDR 0.0029 (10/10 each), BOLA stalls −49.8 s p=0.0156; EWMA +0.497 p=0.1055 (8/10, not significant alone) | `_work/paper_stats.txt` REAL block (lines 88–104) |
| 16 | Synthetic-only: all three significant, BH-FDR ≤ 0.0086; RobustMPC stalls +1.531 p=0.0003 | `_work/paper_stats.txt` SYNTHETIC block (lines 106–121) |
| 17 | n=30 earlier aggregate: +0.435/+0.963/+0.183, all p ≤ 0.0006; −29.1 s vs BOLA | `_work/paper_results_summary.md` §1 |
| 18 | Strict wins: real 6/10 (0-stall 8/10); synthetic 22/60 (37%), 0-stall 29/60 (48%) | `_work/paper_stats.txt` lines 69, 85 |
| 19 | Win-rule per-scenario seed counts (Table 4), incl. LEO stalls 7.0–8.0 s, starlink 3–8 s | `_work/paper_stats.txt` SYNTHETIC per-scenario verdicts (lines 8–67) |
| 20 | 7 robust multi-seed/multi-round wins: real easy1,hard1,hard3,hard5,medium2 + fake_recovery_mobile 4/4 + metro 4/4 | `_work/paper_stats.txt` header; `_work/paper_results_summary.md` UPDATE |
| 21 | docsis/fcc archetypes rejected by trace-quality gate | `_work/paper_results_summary.md` UPDATE paragraph |
| 22 | Real recordings bandwidth-only | `scripts/build_heldout_suite.py:35` |
| 23 | Foresight retrain: DropAUC ~0.87 unchanged (0.8678–0.8944); ValidLoss 5.9→9.1 overfit | `_work/logs/retrain_foresight.log`; `_work/paper_results_summary.md` §3, §5 |
| 24 | Model: 256×2 LSTM, 1,233,792 params, 54 features × 10 window, 5 heads, counterfactual action-value labels, no scenario/trace/seed features | `_work/logs/retrain_step2b.log` + `retrain_seeddiv.log` (param line, config); `ml/dataset_manifest.json` (features); `ml/model_metadata.json` (label_definition, training_protocol) |
| 25 | Shipped model 5c1af347 (2026-06-26), policy-rank 0.729; deployed today | `_work/model_7of10_regimeaware/model_metadata.json`; sha256 of `frontend/public/models/v1/advanced_lstm.onnx` = 5c1af347… (verified 2026-07-08) |
| 26 | Runtime mechanisms: capacity-climb (0.7×futTp feasibility), buffer-tiered rate-cap K=0.7 (no cap ≥10 s buffer), DP-informed duty-cycle C1d (smoothTp ≥ 15000; 12 s/8 s hysteresis) | `_work/advancedPolicy_research_jul7.js` lines 1455, 1547–1592, 1597–1611 |
| 27 | K=0.7 local optimum; 2-tier K and fade-gate regressed others | `_work/paper_results_summary.md` §5 |
| 28 | Retrain design: 16 scenarios, train seeds 100–107, seed-disjoint build assertion, teacher steps down pre-cliff, 381,024 samples (2.3×) | `_work/paper_results_summary.md` §3b; `ml/dataset_builder.py:4324-4340`; `_work/logs/retrain_step2b.log` (dataset_size 381024) |
| 29 | Attempts 1–2: policy-rank 0.97 (0.9770), drop-AUC 1.00; 0/5 losers converted; fake_recovery 4/4→2/4, metro 4/4→1/4 | `_work/paper_results_summary.md` §3b; `_work/logs/retrain_step2b.log` tail |
| 30 | Attempt 3 treatments: 24 seeds (100–123; 8,064 teacher runs = 16×24×21), dataset 938,952; input-noise std 0.02; dropout override 0.18→0.30 (mechanism in code; value per session record) | `backend/teacher_results_train16/` listing; `_work/logs/teachergen_seeddiv.log`; `_work/logs/retrain_seeddiv.log`; `ml/train_models.py:610-612`; memory record |
| 31 | Attempt 3 fit: policy-rank 0.9650, drop-AUC 0.99994, stall AUC 0.9989 (epoch 17) | `ml/best_metrics.json` (= retrain_seeddiv.log epoch 17) |
| 32 | Attempt 3 outcome: train_tunnel 4/4 (first far-seed transfer); fake_recovery 2/4; metro 2/4; 9/28 overall; gate REJECTED, deploy reverted to 5c1af347 | `_work/eval_step2b_acc/` (112 JSONs) scored by `_work/scripts/goal_check_synthetic.py` (rerun 2026-07-08); memory record (STEP3 gate); deployed hash check |
| 33 | Drift: live-tree research config 2/10; pinned [P1] config on live tree 5/10 (vs frozen 8/10 standing) | `_work/eval_goalv2_acc/` + `_work/eval_goalv2pin_acc/` scored by `_work/scripts/goal_check_v2.py` (reruns 2026-07-08: "2/10", "5/10"); memory record (JUL-7/JUL-8 scoreboards) |
| 34 | Cross-sim bias: easy-tier sim ≈15.25 vs browser best classic 9.400 | memory record (CRITICAL CAVEATS); 9.400 in `_work/paper_isolated_stats.txt` |
| 35 | v9 reconciliation of [P1] 10/10 (5 both-metric / 2 small / 1 tie / 2 loss) | `_work/publication_audit_2026-07-02.md` Addendum table |
| 36 | Testbed constants (ladder, 4 s segments, 15 s buffer, 6 s init, 120 ticks); [P1] runtime cost 4.2 ms, ~25% CPU | `_work/feasibility/exact_dp.py` constants/docstring; `_work/publication_audit_2026-07-02.md` ("verified clean") |
| 37 | Statistics protocol (paired Wilcoxon two-sided, BH-FDR over 3 tests/suite, 10k bootstrap CI) | `_work/paper_stats.txt` notes; `_work/scripts/stats_report.py` |

<!-- END OF DRAFT -->
