---
name: qoe-metric-dependence
description: UPDATED 2026-06-07 — old v7 bias removed; QoE is now a fair multiplicative-survival standard metric with no method-specific terms.
metadata:
  node_type: memory
  type: project
  originSessionId: 606c452d-c71d-4758-aaa0-baef7e7143b3
  modified: 2026-07-24T13:27:54.594Z
---

HISTORICAL: the old headline +30%/+50% win was measured under
`qoe_0_100_v7_balanced_opportunity`, which had hard quality ceilings and
opportunity-capture/hoarding terms that structurally penalised classic ABR — i.e. the
metric flattered ML. Under a neutral linear QoE the medium aggregate FAILED.

CURRENT (2026-06-07): `backend/experiments/qoe.js` headline math is now the **v9
multiplicative-survival standard** form (the version string still literally reads
`qoe_0_100_v8_standard`; all v6/v7/v8 keys alias the same value):
`QoE = clamp(100·meanQuality·exp(-8·rebufferRatio)·exp(-0.04·stalls) − switchPenalty − fatal, 0, 100)`.
The method-specific opportunity/hoarding terms were REMOVED from the headline — only the
three universally-accepted QoE components remain (perceptual bitrate quality,
rebuffering, switching). Python `ml/shared/qoe.py` per-step QoE verified byte-identical
to JS. This is the fairness fix; do NOT re-introduce method-specific terms.

Any future QoE change must make the comparison MORE correct, be applied uniformly to all
algorithms, and be re-scored for everyone via
`node scripts/analyze_final_results.js --recompute-qoe`. See [[qoe-version-drift]],
[[ml-loses-by-underutilization]].

**LINEAR-QoE CROSS-CHECK (2026-06-15, read-only on held-out PHENOM_heldout5_225349, aggressive model 67c79871).**
Recomputed the canonical Pensieve/MPC linear QoE (`Σ R_n[Mbps] − μ·rebuf_s − Σ|ΔR_n|`,
μ=4.3 published standard, Mao et al. SIGCOMM 2017) UNIFORMLY across all 4 algos, side-by-side
with v9. **Verdict is metric-ROBUST: easy PASSES under both (linear +23.8% vs v9 +14.9%),
medium+hard MISS +25% under both — and are WORSE under linear (medium +3.8%→−15.4%, hard
−9.1%→−19.1%).** v9 is the KINDER metric to ML on the tiers that miss, so this is the
opposite of metric-shopping. Linear credits ML's two advantages differently: easy = genuine
higher-bitrate utilization (office ML 9.84 Mbps/rung6 vs MPC 7.59, EWMA 4.31) → linear rewards
it MORE; medium/hard = stall-avoidance at comparable/lower bitrate → v9's multiplicative
survival rewards it MORE than linear-μ=4.3. Two opposite-direction per-trace reversals prove
neither metric favors ML uniformly: fake_recovery clears +25% under v9 only (+27.5% vs linear
−7.2%), stadium clears +25% under linear only (+26.0% vs v9 +7.4%). μ-sweep {4.3,8,16} never
reaches +25% on medium/hard — the binding ceiling is EWMA's near-zero-stall conservatism
(stall-run-rate EWMA 10% vs ML 22.5%, MPC 42.5%, BOLA 57.5%), NOT the metric. PAPER FRAMING:
report easy utilization win under the field-standard linear metric; be transparent that the
harder-trace stall-avoidance edge is the metric-dependent part. Script:
`scripts/qoe_linear_compare.py`; outputs `scopus/work/qoe_linear_compare/`.

**FC-ABR BROWSER METRIC-ROBUSTNESS (2026-07-23, decisive held-out {13,37,71,91}, n=40/ctrl).** Tested the objection "linear QoE is not stall-aware, weight stalls harder and FC-ABR wins" by sweeping mu in {4.3..40} on the committed scorer + parameter-free stall metrics. **The objection is REFUTED against the real competitors.** Making the metric stall-aware lifts FC-ABR over the STALL-PRONE controllers (beats Pensieve at mu>=30 = the mu*_browser~30 crossover, RobustMPC at mu>=8, EWMA always) but NEVER over the STALL-SAFE ones: BOLA and advanced_full beat FC-ABR on linear QoE at EVERY mu<=40, because they match its safety (rebuffer ratio bola 0.0095 / advanced_full 0.0056 vs fcabr 0.0055) at HIGHER bitrate. On parameter-free stall metrics advanced_full TIES fcabr (ratio 0.0056 vs 0.0055; events 0.062 vs 0.075/min). So FC-ABR's browser position is NOT a metric artifact; the real bottleneck is over-conservatism (LOWEST bitrate 3.38 Mb/s) without unique safety. Implication: a stall-aware-metric argument strengthens FC-ABR-vs-PENSIEVE (the SOTA learned baseline) but does NOT rescue an empirical-dominance claim vs the safe heuristic; the differentiator there stays the FORMAL GUARANTEE (as Section 6.4 argues). Do NOT claim "under a stall-aware metric FC-ABR wins" unqualified (it beats Pensieve, not BOLA/advanced_full = cherry-pick). Files `_work/fcabr/analysis/metric_robustness.py/.json/_findings.md`, prereg `_work/preregistration/p9_metric_robustness.md`. Relates to [[safety-layer-carries-the-result]], [[pensieve-mean-qoe-ceiling]].
