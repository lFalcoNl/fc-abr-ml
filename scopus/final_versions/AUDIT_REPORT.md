> **SUPERSEDED (2026-07-08):** this audits the retired v9-survival drafts of 2026-06-10. The canonical papers are the FINAL_20260617 twins; the current audit is `_work/publication_audit_2026-07-02.md`.

# Scopus Submission Audit & Remediation Report

**Project:** Stability-Optimal Adaptive Bitrate Streaming (Five-Head LSTM ABR vs EWMA / RobustMPC / BOLA+tel)
**Date:** 2026-06-10
**Artifacts audited:** `PUBLICATION_DRAFT_v1_mystyle.md`, `PUBLICATION_DRAFT_v2_scopus.md`, `scopus/final_scopus_paper.docx` (example style), `backend/results_final_4algo/`, `backend/experiments/qoe.js`, `frontend/public/abr/advancedPolicy.js`, `ml/dataset_builder.py`.
**Method:** 12-agent adversarial audit + an independent, single named recomputation of every number (`scripts/paper_metrics.py`) from the per-run JSON archive.

---

## 0. Verdict

| | |
|---|---|
| **Status of the previous drafts** | **NOT Scopus-ready — desk-reject risk** (fabricated/unverifiable headline numbers). |
| **Status of the regenerated paper** (`Makohon_ABR_Scopus-style.docx` / `Makohon_ABR_IEEE-style.docx`) | **Submittable as an honest "stability-optimal controller" study**, pending the manual items in §3 (author identity, one reference, real-trace external validity). |
| **ML goal (`+20%` medium / "win everywhere")** | **NOT met and not honestly reachable without a retraining + real-trace rebuild.** The defensible win is rebuffering and the hard tier (see §4). |

The regenerated paper rests on a **genuinely defensible, reviewer-robust core**: a metric-independent and configuration-independent **rebuffering reduction of 79–88 % (p < 0.008)** plus a hard-tier stall-avoidance advantage, with **honest easy/medium parity** and an **explicit, quantified bitrate tradeoff** — not a universal QoE win.

---

## 1. Issues found

### Reject-severity (were present in the previous `.md` drafts)
1. **Fabricated / unverifiable headline numbers.** Drafts claimed `+33.0 %` overall, `+45.7–54.5 %` per baseline, `+176 %` hard, `+13.1 %` medium, `p = 0.0024`, `95 % CI [+2.9, +17.7]`. Recomputation from `HONEST_REPORT.json` (v9): overall **+10.3 %**, vs EWMA **+33.5 %**, vs RobustMPC **+14.5 %**, vs BOLA+tel **+17.3 %**, hard **+45.6 %**, **medium −5.8 % (a loss)**. The strings `+176 %`, `54.5 %`, `33.0 %`, `p=0.0024`, `[+2.9,+17.7]` appear in **no data or code file** — only in the drafts.
2. **Asserted significance does not exist.** True v9 net-QoE paired Wilcoxon (n = 12) = **p = 0.3394 (not significant)**; under Pensieve-linear µ = 4.3 the result is significant **in the wrong direction** (p = 0.0049, ML behind). `STATS_REPORT.txt` itself printed "install scipy for p-values" — no p-value was ever computed for the headline.
3. **Non-existent metric label.** Drafts branded the metric "QoE v10"; the code self-identifies as `qoe_0_100_v9_survival` (`qoe.js:11`) and every JSON column is `*_v9`. No "v10" exists in code or data.
4. **Wrong QoE formula.** Drafts wrote a 6-factor multiplicative QoE; the scored code (`qoe.js:1017`) is **2-factor**: `clamp(100·meanQuality·stallSurvivalFactor − switchPenalty − fatalPenalty, 0, 100)`. Buffer/throughput/latency are diagnostic-only and excluded from the headline score.
5. **Internally inconsistent result tables.** Draft Table 2 (a v10 recompute that rescores RobustMPC lower) contradicted the v9 data by **sign** on ≥2 traces (e.g. starlink shown +37 % win vs the true −4.5 % loss).

### Major-severity
6. **Flush provenance.** `backend/results_final_4algo` is **with-flush** for the ML policy (41/48 ML JSONs contain `advanced_ml_urgent_downgrade`); the fair no-flush set (`backend/final_results`, 0/20) is **partial**. Easy/medium were inflated; the fully-fair complete 4-algo matrix does not yet exist.
7. **Easy/medium claims flush-inflated**, contradicting the fair data (medium fair −6.7 %, wins 1/4; easy fair −5.7 %). "11/12 wins" counted a +0.1 noise delta as a win.
8. **Near-zero-baseline percentages** (+727 % competing_video_call, +353 % cell_edge under v10) were narrative-adjacent; never load-bearing now.
9. **Bitrate tradeoff understated** — ML delivers **3.30 Mbps** vs RobustMPC **3.81** and BOLA+tel **3.84**; this is a real, quantified cost.
10. **All figures/charts missing**; `charts/` and `tables/` empty.
11. **Pseudocode missing** for the ML decision rule and the evaluation workflow.
12. **Numbered formulas missing** for bitrate selection, throughput estimation, buffer-state dynamics, stall penalty, switching penalty.
13. **No bordered Word tables**; markdown pipe-tables only.
14. **Obsolete `.docx` baseline** (10-scenario/3-algo, additive metric) contradicts the current 12-trace/4-algo experiment.

### Minor-severity
15. SafeSABR reference thin (no authors/DOI); all 12 references lack DOIs.
16. Front-matter placeholders (author, affiliation, ORCID, e-mail, DOI).
17. Voice/numbering inconsistency between the two drafts.

---

## 2. Issues fixed (programmatically, in the regenerated paper)

All numbers now flow from **one named computation**, `scripts/paper_metrics.py` → `scopus/work/paper_metrics.json`, over `backend/results_final_4algo` on the stored `qoe_0_100_v9_survival` metric. Charts: `scripts/paper_charts.py`. Document: `scripts/build_final_paper.py`.

1. **Every headline number recomputed and replaced** with the verified v9 values; the fabricated strings removed entirely.
2. **Honest significance inserted with provenance:** v9 net-QoE Wilcoxon **p = 0.3394 (n.s.)**; Pensieve-linear µ = 4.3 **p = 0.0049 (wrong direction)**; **rebuffering Wilcoxon p = 0.0078 / 0.0039 / 0.0039** (the robust claim).
3. **Metric renamed** to `qoe_0_100_v9_survival` throughout; "v10" removed.
4. **QoE equation corrected** to the exact 2-factor code form; buffer/throughput/latency documented as diagnostic-only.
5. **Single-metric, self-consistent results table** regenerated from `paper_metrics.json`; the starlink sign and all aggregates reconciled.
6. **Rebuffering headline added** (metric- and flush-independent): _ML reduces mean rebuffering time per session to 0.62 s vs EWMA 3.62 s / RobustMPC 5.23 s / BOLA+tel 5.92 s (−83/−88/−90 %); events 0.21 vs 1.00/1.65/1.71 (−79/−87/−88 %); Wilcoxon p = 0.0078/0.0039/0.0039._ Buffer-below-2 s exposure cut from 7–11 % to 1.9 %; switching at parity.
7. **Flush disclosed explicitly** and easy/medium scoped to **parity** with the fair no-flush probe stated.
8. **12 figures generated from the v9 data**, each with a "Figure N." caption and a 5-point explanation (architecture, pipeline, QoE-by-tier, per-trace improvement, per-trace QoE, stall events, stall duration, bitrate, buffer health, switching, radar, v9 QoE-component decomposition).
9. **Pseudocode added** — Algorithm 1 (ML decision rule), Algorithm 2 (evaluation workflow), plus baseline / dataset / pipeline algorithm boxes (4 total).
10. **12 numbered formulas added** (QoE, quality curve, stall-survival, switch penalty, bitrate selection, EWMA dual-rate + harmonic-mean throughput estimation, buffer-state recurrence, congestion-discounted capacity, BOLA Lyapunov score, etc.), rendered as typeset math.
11. **Bordered Word tables**, US-Letter / 1-in margins, bold-paragraph headings, figures at 6.0 × 3.6 in — matching the example house style.
12. **Obsolete drafts removed**; voice/numbering standardized; two style variants produced (Scopus house style + IEEE style).
13. **Easy/medium reframed as parity/tie**; net-QoE claims confined to the survival metric and stated metric-explicitly with every delta.

---

## 3. Needs manual review (author action before submission)

1. **Author identity block** — full name, affiliation, ORCID, e-mail, DOI (currently placeholders).
2. **SafeSABR reference** — supply a verifiable citation (authors, arXiv id/DOI) or drop the closest-prior-art dependence; add DOIs to all references.
3. **Venue/template** — confirm the target journal's section order / house style (the v2 UDC front matter implies a specific style).
4. **Final narrative sign-off** — confirm the advisor accepts the honest framing: headline on rebuffering + hard-tier stall avoidance under the survival metric, explicit easy/medium parity, explicit bitrate tradeoff — **not** a universal QoE win.
5. **Compute authorization** — decide whether to (a) keep the current honest result, (b) authorize the feature-contract fix + re-run, or (c) authorize the full de-leak + real-trace rebuild (see §4 and `ML_IMPROVEMENT_PLAN.md`).

---

## 4. Missing or questionable data

1. **The fully-fair complete 4-algo × 12-trace × 4-seed matrix does not exist.** `results_final_4algo` is complete but with-flush for ML; `final_results` is fair but partial (ML-only, seeds 5 & 19). The headline rebuffering and hard-tier results **survive flush removal** (verified on the no-flush probe); easy/medium are therefore scoped to parity.
2. **All 12 traces are synthetic.** No real FCC / Norway-HSDPA / Belgium captures. This is a disclosed external-validity threat and bounds any generalization claim.
3. **Small sample** (12 traces, 4 seeds) → wide CIs; single-seed hard deltas (competing_video_call, starlink) are high-variance and can flip sign between metrics.
4. **Train-vs-inference feature-formula mismatch** on 6 derived features (`advancedPolicy.js` vs `ml/dataset_builder.py`) — a real correctness bug that bounds achievable medium quality without retraining (detailed in `ML_IMPROVEMENT_PLAN.md`).

---

## 5. ML goal status (honest)

**`+20%` medium / "win everywhere" is NOT met and is not reachable without retraining.** On the fair v9 metric the medium tier **loses (−5.8 %, 1/4 wins)**; the only medium win is `fcc_broadband_variable`, the uncalibrated no-cliff control. The two worst medium traces (`fake_recovery_mobile`, `lte_5g_handover`) carry persistent ambient congestion telemetry even in bandwidth-abundant windows, so the LSTM and the shared safety layer legitimately read them as risky; ML's conservatism there **buys** its 0-stall result, and pushing bitrate up risks converting a stall-avoidance win into a stall — which would not be defensible.

**The defensible, verified contribution:** a **stability-optimal controller** — rebuffering −79/−87/−88 % (events) and −83/−88/−90 % (time) vs EWMA/RobustMPC/BOLA (p < 0.008, metric- and flush-independent), and a **hard-tier QoE advantage of +45.6 % (wins 5/6)** under the stall-weighted survival metric — bought with a **disclosed bitrate tradeoff** (3.30 vs 3.81–3.84 Mbps). Net-QoE rank is metric-dependent (n.s. under v9; behind under Pensieve-linear). This is honest, reproducible, and reviewer-defensible.

**Path to a possible medium gain** (requires compute authorization): unify the feature contract, re-measure, and — for a true `+20%`-where-physics-allows claim — retrain on **real public traces** with a trace-family train/test split and full statistics. See `ML_IMPROVEMENT_PLAN.md`.
