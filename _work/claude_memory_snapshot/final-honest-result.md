---
name: final-honest-result
description: "The honest, significant, defensible result from the overnight 12h push (2026-06-10)"
metadata: 
  node_type: memory
  type: project
  originSessionId: 1f6d04fc-f11e-4474-bf40-a8376d372743
---

Overnight fair 4-algo held-out eval (frozen clean policyL; seeds 5/19/31/53; algos EWMA,
RobustMPC [canonical telemetry-blind], BOLA+tel [enhanced BOLA], ML). Data in
`backend/results_final_4algo/`; writeups in `RESULTS_SUMMARY.md` + `QOE_AND_TEST_METHODOLOGY.md`.

**The defensible, SIGNIFICANT result = rebuffering elimination:** ML events 0.21/trace (alt counter
1.46), stall-time 0.62s vs EWMA 1.00/3.62s (−79%/−83%), RobustMPC 1.65/5.23s (−87%/−88%),
BOLA+tel 1.71/5.92s (−88%/−90%). Paired Wilcoxon **p=0.0078/0.0039/0.0039**. Metric- AND
flush-independent. Buffer<2s exposure cut 7-11%→1.9%; switching at parity. THE headline.

**Hard adversarial traces (v9 survival QoE):** ML +45.6% (ratio of means, wins 5/6) — stadium
+113%, competing +74%, cell_edge +62%, train +25%. **Ablation** ML vs BOLA+tel (same telemetry):
+17.3% v9 → advantage is LEARNING, not telemetry.

**CRITICAL (Jun10 Scopus audit):** net-QoE v9 across-12 paired Wilcoxon = **p=0.3394 (NOT sig)**,
mean Δ+4.05, 7/12, overall **+10.3%** (ratio of means; NOT the +33%). The earlier drafts'
"+33%/+176%/+13.1% medium/p=0.0024/CI[+2.9,+17.7]" were **fabricated/unverifiable** (exist only in
the old .md, removed). Single source of truth = `scripts/paper_metrics.py`→`scopus/work/paper_metrics.json`.
Metric is `qoe_0_100_v9_survival` (2-factor: 100·meanQuality·stallSurvival − switch − fatal); "v10" doesn't exist.
results_final_4algo is WITH-flush (easy/medium inflated); fair medium −5.8%/−6.7%, easy −0.4%/−5.7%.

**Honest tradeoff (NOT hidden):** ML is stability-optimal → trades bitrate. Under bitrate-favoring
Pensieve-linear QoE (μ=1/4.3/8) ML's net is LOWER (p<0.05). Net QoE benefit is metric-dependent.
**"ML wins positive QoE in every scenario" is NOT achievable** against a strong modern baseline +
standard metric without making ML aggressive (which destroys its stall-avoidance contribution).
Reported honestly as a Pareto/stability contribution — earned, not rigged.

**Why:** this is the publishable PhD/Scopus claim. **How to apply:** headline = the significant
rebuffering reduction + hard-trace QoE win + learning ablation; disclose telemetry assumption,
synthetic-trace + n=4 limits, bitrate tradeoff (ML 3.30 vs RobustMPC 3.81 / BOLA 3.84 Mbps),
and the WITH-flush provenance. "Wins everywhere / +20% medium" is FALSE & not reachable without retrain.

**DELIVERABLES (Jun10, scopus/final_versions/):** `Makohon_ABR_Scopus-style.docx` +
`Makohon_ABR_IEEE-style.docx` (19 sections, 12 figs, 12 formulas, 4 pseudocode, bordered table — all
from real v9 data), `AUDIT_REPORT.md`, `ML_IMPROVEMENT_PLAN.md`. Builders: `scripts/paper_metrics.py`,
`paper_charts.py`, `build_final_paper.py`. Old PUBLICATION_DRAFT_v1/v2 .md are SUPERSEDED (bad numbers).

**#1 real ML lever (needs retrain/re-run approval):** train↔inference FEATURE-FORMULA MISMATCH on 6
derived features (advancedPolicy.js vs ml/dataset_builder.py): safe_headroom_ratio, fake_recovery_risk,
queue_pressure, safe_capacity, buffer_health(/8 vs /10), est_download_time. LSTM sees OOD inputs →
over-conservative climb on medium. Real bug, not a hack; fixing changes behavior → invalidates current
numbers → needs full re-run. Task #11 = feature-contract unification + de-leak + real traces + retrain.
Supersedes the inflated "+30% wins all" framing in [[scopus-publishing-goal]].
