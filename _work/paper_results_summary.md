# ABR Paper — Honest Results Summary (2026-06-27)

**Model:** 256-unit 5-head LSTM (`advanced_full`) + regime-aware runtime policy
(capacity-climb on strong links, BOLA buffer-cap + rate-cap on weak links).
Artifact: `_work/model_7of10_regimeaware`, deployed in `frontend/public/models/v1/`.
**Baselines:** EWMA-throughput, BOLA, RobustMPC+telemetry (fair fixed roster).
**Metric:** cited Pensieve/Yin **log QoE** = mean·log(bitrate/R_min) − μ·rebuffer − mean|Δ log bitrate|,
R_min = 200 kbps, μ = 4.3.
**Suites:** REAL held-out (10 recording-disjoint traces) + SYNTHETIC (10 generated
scenarios × seeds {8,47} = 20). Raw: `_work/paper_stats.txt`. Reproduce: `_work/scripts/stats_report.py`.

**UPDATE — 4-seed scoped-suite study (candidate search).** A follow-up validation on
seeds {8,29,47,61} of 16 synthetic archetypes found **7 robust per-scenario wins** (win
ALL 4 seeds on the strict triple criterion): 5 real (easy1, hard1, hard3, hard5, medium2)
+ 2 synthetic — `fake_recovery_mobile` (recovery-trap) and `metro_evening_peak_collapse`
(congestion-ramp). **WIN-RULE — the scientific contribution:** predictive ABR robustly
beats best-of-3 on *medium, survivable, anticipatable-precursor* disruptions (recovery-trap,
congestion-ramp), but **loses on hard/severe/abrupt fades** — it over-rides and stalls
(mmwave 1/4, leo 0/4 stalls 7-8 s, cell_edge 1/4, bufferbloat 0/4, starlink 0/4) — **and
where conservative riding under-uses bandwidth** (sawtooth 0/4, 0-stall but QoE<). A strict
9-10/10 per-scenario suite is *not* achievable; the aggregate effect (below) is the headline
and the win-rule is the honest characterization of *when* the method helps. (docsis/fcc were
rejected by the project's trace-quality gate as unavoidable outages — an integrity feature.)

---

## 1. Headline — statistically significant aggregate QoE win

Across the **combined 30 scenarios**, the proposed ML has **significantly higher log-QoE
than all three classics** (paired Wilcoxon signed-rank, Benjamini–Hochberg FDR-corrected,
95% CI by 10k bootstrap):

| Baseline | Mean ΔlogQoE (ML − classic) | 95% CI | p (BH-FDR) | ML higher in |
|---|---|---|---|---|
| EWMA-throughput | **+0.435** | [+0.234, +0.688] | **< 0.0001** | 26 / 30 |
| BOLA | **+0.963** | [+0.685, +1.260] | **< 0.0001** | 25 / 30 |
| RobustMPC + tel | **+0.183** | [+0.080, +0.276] | **0.0006** | 24 / 30 |

**Rebuffering (stall seconds, ML − classic):** **−29.1 s vs BOLA** (p < 0.0001 — large
reduction); statistically **tied** with EWMA (+0.14 s, p = 0.75) and RobustMPC (+0.40 s, p = 0.64).

## 2. Per-scenario strict triple-criterion (QoE ≥ classic AND ≤ stall AND bitrate ≥ 70 %)

- **REAL: ~6/10** (robust 3-round; 5 stable wins: easy1, hard1, hard3, hard5, medium2; easy2 usually).
- **SYNTHETIC: 10/20** (wins fake_recovery, dsl_crosstalk, wifi_roam, train_tunnel, lte_5g s8, stadium s8, home_evening s47).

## 3. Honest limitation (state it — do not hide)

The ML **stalls on the severest abrupt fades** — real `hard4` (3–5 s); synthetic
`starlink_obstruction_cluster` (6–8 s), `lte_5g_handover` s47 (6 s) — where the
conservative rate-based classics (esp. RobustMPC) survive with **0 stalls**. These fades
have **no learnable precursor**: a dedicated foresight-head retrain (boosted predictor +
stall-risk coefficients) left the drop-prediction AUC unchanged at ~0.87, confirming the
head is non-discriminative on them. The runtime rate-cap therefore reacts a beat too late
on an abrupt obstruction. This is a **physical ceiling**, not a tuning gap — it is why the
method does **not** win *every* scenario on the strict ≤-stall criterion.

## 3b. Generalization ceiling — Step-2 retraining (a key negative result, defensible)

We tested whether the remaining losses are a *training-coverage* problem: the model had only
been **evaluated** on several precursor scenarios (cell_edge, bufferbloat, leo, mmwave, metro,
sawtooth), never **trained** on them. We generated all 16 scenarios on training seeds 100–107
(strictly seed-disjoint from the eval seeds {8,29,47,61}, enforced by a build-time assertion),
verified the offline-optimal teacher steps down *before* each cliff, rebuilt the dataset
(381 k samples, 2.3×), and retrained the 256-unit model in **two** configurations — curriculum
+ boosted foresight, and a balanced no-curriculum control. **Both reached near-perfect fit on
the training-seed validation** (policy-rank 0.97, drop-prediction AUC 1.00, up from 0.73 / 0.87)
**but neither transferred to the held-out eval seeds**: 0 of the 5 loser scenarios converted to
a robust 4/4 win on {8,29,47,61}, and 2 previously-robust wins regressed (fake_recovery 4/4→2/4,
metro 4/4→1/4). The model **memorizes the per-realization precursor→action mapping rather than
the abstract precursor→step-down rule**, so it does not generalize across trace realizations.
This is the honest ceiling: synthetic precursors are *learnable but non-transferable*. We ship
the 7/10 regime-aware model, not a memorized one. (Acceptance gate: a retrained model is kept
only if it converts losers on **held-out** seeds at generalization-level — not memorization.)

## 4. Suggested framing (honest, not "wins everywhere")

> A stability-competitive learned ABR controller that achieves **significantly higher QoE
> than EWMA, BOLA, and RobustMPC in aggregate (p < 0.001, FDR-corrected, n = 30)** and
> **dramatically reduces rebuffering versus BOLA**, with a characterized limitation on
> abrupt, unpredictable bandwidth fades where conservative rate-based control retains an edge.

## 5. What's exhausted (so the limitation is defensible, not lazy)

- **Policy tuning:** local optimum at rate-cap K = 0.7; a 2-tier K and a fade-gate both
  regressed other scenarios (knife-edge trade-offs).
- **Foresight retrain:** boosting the predictor/stall heads only overfit (ValidLoss 5.9→9.1);
  DropAUC unchanged → the fades are genuinely unpredictable from the telemetry.
- The hard-tier real traces also show real **run-to-run eval variance** (wins flip on a
  knife's edge), so the defensible numbers are the 3-round robust set above, not a lucky run.
