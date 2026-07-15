# G — Maximum-Detail Completeness Audit

**Target:** `scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx`
**Question:** Does the paper describe the whole project in enough detail to be **understood, trusted, and reproduced by a reader who has only the paper**?
**Method:** Full text extracted via `python3 + zipfile + regex` from `word/document.xml` (397 paragraphs, ~154 k chars) → `_work/audit_full_20260715/_extracted_clean.txt`. All 10 embedded figures verified as real rendered PNGs (627 kB–1.0 MB architecture diagrams; 60–96 kB charts). Cross-references (Fig./Table/Eq./Alg./citation) counted programmatically.

**Bottom line:** The manuscript is **near-complete and publishable on description grounds**. Nine of ten completeness dimensions are PRESENT-SUFFICIENT; a competent engineer could re-derive the method from the text. Two genuine MAJOR gaps remain (both about *trusting/reproducing* rather than *understanding*): (1) **no concrete artifact/repository pointer** despite a repeated "a third party can rerun" claim, and (2) **training-set volume/coverage is never quantified**. A small cluster of MINOR gaps follows.

---

## 1. PROBLEM STATEMENT & OBJECTIVES — PRESENT-SUFFICIENT

Clear, specific, measurable. Introduction frames ABR as "sequential decision-making under uncertainty" and names the precise blind spot of production controllers: *"all of them forecast reactively, from quantities that have already occurred… A reactive controller cannot read these signals and commits a heavy segment into the cliff."* The aim and four numbered objectives are concrete and testable (line 43): design the five-head model; couple it to a causal safety layer; build a reproducible ten-scenario testbed with one fixed QoE metric; evaluate against three baselines over eight held-out seeds with paired tests. Contributions (i)–(iv) at line 24 map one-to-one onto the objectives. Measurable success criteria are explicit (highest mean QoE, rebuffering reduction, per-decision latency).

## 2. SYSTEM / METHOD — PRESENT-SUFFICIENT (reimplementable)

All architecture elements the brief asks for are specified in the text, not just named:

- **5 heads** — actor, critic, action-value, throughput/RTT predictor, per-rung stall-risk (lines 49, 98). Each head's purpose and loss is given.
- **44 features / 9 groups** — enumerated **with counts that sum to 44**: throughput+capacity (9), buffer+playback (8), latency (4), cross-layer congestion (5), stall history (4), switching/player events (4), derived risk (3), QoE feedback (3), client resource+timing (4) = 44 (line 99). Representative scale constants given (18000 kb/s throughput, 1200 ms RTT, 15 s buffer, etc.).
- **LSTM + attention** — "two-layer LSTM (input 44, hidden 128) … with an additive-attention read-out over the ten timesteps," tensor shape `[1, 10, 44]`, dropout 0.18 (lines 49, 98); attention pooling formalised in Eq. (5).
- **8-rung ladder** — "0.2, 0.4, 0.8, 1.5, 3, 6, 10 and 16 Mb/s, mapping to 144p up to 2160p" (line 108) — exactly 8 rungs.
- **Decision rule (0.80/0.20 blend)** — Eq. (9) `â = argmax_a (0.80 π(a) + 0.20 Q(a))`, weights defined in prose (line 72).
- **Causal safety layer — all gates named and formalised**: stall-risk veto Eq. (10); volatility over-commit cap Eq. (11); measured-capacity capture climb Eq. (12); risk-gated danger clamp (Algorithm 1 line 12). Algorithm 1 lists the complete 13-line per-second procedure with equation cross-refs, and Fig. 2 renders the flow. The invariant is stated: every gate "can only ever lower the chosen rung" except the capacity-proven capture.

A competent engineer could reimplement the runtime from Algorithm 1 + Eqs. (4)–(12). Minor symbol looseness (below) does not block this.

## 3. TRAINING — PRESENT-SUFFICIENT on hyperparameters; **THIN on data volume** (see Gap M2)

Complete on the learning machinery: composite loss Eq. (13) with **every coefficient printed** — critic 0.28, predictor 0.26, action-value 4.60, stall-risk 2.50, actor = supervised imitation (2.55) + clipped PPO (0.12); PPO clip ε = 0.16 Eq. (14); stall-risk BCE positive-class weight 3.0; annealed entropy β; Huber loss for critic/predictor/action-value. Optimiser fully given: **AdamW, lr 8×10⁻⁵, weight decay 2×10⁻⁵, mini-batch 1024, ≤70 epochs, early-stopping patience 35 on validation QoE, best checkpoint retained** (line 106). GAE discount 0.99, trace 0.97, per-batch standardisation (line 105). Dataset origin is described qualitatively: an **expert oracle** that "holds the highest sustainable rung and pre-buffers ahead of foreseeable drops," supplying counterfactual action scores; stall-risk targets are "the realised expected-rebuffering fraction in [0, 1]." Train/valid disjointness asserted. **What is missing: the size of the training corpus** — number of training scenarios/traces, count of segment transitions or session-hours, and the train/valid split sizes are never stated.

## 4. TESTBED & PROTOCOL — PRESENT-SUFFICIENT

- **10 scenarios + how they differ** — Table 1 gives each scenario a tier, the network condition modelled, and a *distinguishing challenge*, organised on the paper's central axis (anticipatable-from-precursor vs throughput-only). This is the strongest completeness element: the scenarios are explicitly "not interchangeable load levels."
- **Seeds / train-held-out disjointness** — explicit and pre-registered: headline frozen on seeds 8, 29, 47, 61 "disjoint from every seed used to generate training data," pre-registered extension seeds 13, 37, 71, 91 added post hoc, pooled to 8 seeds × 10 scenarios = 80 paired sessions (line 154).
- **Player / transport / real-time lock** — "a harness drives a real HLS.js [15] player through a controlled, deterministic per-second network trace under a wall-clock real-time lock" (line 108); "the player, transport stack and browser are real rather than simulated" (line 155).
- **Fair baseline roster + why fair** — EWMA, RobustMPC, BOLA+tel; each family's mechanism given in "Analysis of recent research" with its governing equation (1)–(3); fairness argued explicitly — BOLA is given the telemetry augmentation "giving it a fair share of the information available to the learned policy," identical traces, identical scoring, runtime "has no access to future or oracle signals."
- **QoE metric + source** — linear QoE of Yin et al. [5], also Mao et al. [6], aligned to ITU-T P.1203 [12]; Eqs. (7)–(8); μ = R_max primary weight justified, μ = 4.3 sensitivity check declared. Cited and reproducible.

## 5. EVALUATION — PRESENT-SUFFICIENT

Per-scenario (Table 2: QoE for all four controllers, ML stall-s, ML-vs-best %) and suite-aggregate (Table 3: nine metrics including QoE, rebuffering, stall events, buffer<2s, delivered bitrate, switches, QoE/Mb·s⁻¹, latency, CPU). Statistics are full: **two-sided Wilcoxon signed-rank, Benjamini-Hochberg FDR correction, bootstrap 95% CIs, n = 80, win-counts (80/80, 70/80), effect sizes as mean paired differences in Mb/s** (line 315). Robustness against the non-independence critique is pre-empted with a conservative scenario-level test (n = 10, p ≤ 0.0039). Sensitivity analysis at μ = 4.3 reported with honest downgrade of the claim to "parity-or-better against the strongest classics." Enough to judge every headline claim.

## 6. LIMITATIONS & VALIDITY — PRESENT-SUFFICIENT

A dedicated "Scope and limitations" section enumerates (i)–(v): trace corpus breadth, metric-dependence (9/10 → 7/10), the deliberate mean-bitrate concession, non-zero residual rebuffering (3.75 s), and the within-scenario non-independence of the 80 sessions. Measurement-validity threats are named specifically (line 155): "TCP … the browser's task and network scheduling, segment sizes, request timing, caching, the player's buffering and eviction logic, and the local computational load." The negative result (**Evening Congestion**) is reported in unusual depth — the four-seed +5.2% win vs eight-seed −4.0% miss, per-seed range −1.62 to +1.60, p = 0.38, framed as "a finding about evidence, not only about the controller." This is a model of honest reporting.

## 7. REPRODUCIBILITY — PRESENT-THIN → **MAJOR gap (M1)**

The *procedure* is described well (line 156): container built from the committed source tree, holding "the deployed controller, the serialised model, the three baselines, the scoring code, the seeded trace generator"; binds only an output directory; no host mount; model used as-serialised with no retraining; single committed scoring script. This is exactly the isolated-run + pinned-artifact story — **but it lives entirely in prose with no pointer to the artifact.** There is no repository URL, no Zenodo/artifact DOI, and no data/code-availability statement. The paper twice promises "a third party can rerun" (abstract, conclusion) and calls the controller `advanced_full` "in the released evaluation artifact" (line 46), yet a reader holding only the paper has no way to obtain the container, model, generator, or scoring script. The reproducibility *claim* is in-paper; the reproducibility *means* is not.

## 8. FIGURES / TABLES — PRESENT-SUFFICIENT

All 10 figures have full captions and each is referenced in body text (verified: every `Fig. N` appears once in-text + once as caption); all 4 tables referenced (Table 1×2, 2×3, 3×2, 4×2); all 14 equations carry a numbered label and an in-text reference; Algorithm 1 referenced 5×. Figures carry weight and are non-redundant: Fig. 1 architecture, Fig. 2 decision flow (both large diagrams), Fig. 3/4 per-scenario QoE + delta, Fig. 5/6 aggregate + rebuffering, Fig. 7 quality-stability frontier, Fig. 8 gap on four metrics, Fig. 9/10 criterion scores + efficiency/latency. Captions are self-explaining (they restate the take-away and the seed count). All images confirmed real, high-resolution renders — none are placeholders.

## 9. INTERNAL COMPLETENESS — PRESENT-SUFFICIENT (minor issues only)

- **Citations complete**: all 15 references are both cited [1]–[15] and listed; **[15] HLS.js is present** (line 397) — no dangling reference. (Bracket tokens `[0]`/`[5]` in the scan are array indices in Algorithm 1, not citations.)
- **Symbols**: every equation symbol is defined in the following prose (τ_r, τ_t, collapse_t, Δ terms, R_n, q(R_n), μ, κ_t, Â_t, ε, capCap, b_max, r_mid, etc.).
- **Minor looseness (cosmetic)**: the same quantity is named slightly differently across Eq. and Algorithm 1 — `cRate` (Eq. 11) vs `collapseRate` (Alg. line 8); `r_mid`/`L[5]` for the over-commit cap target; `lowMid` for the danger-clamp target. All three are explained in prose; a reader can reconcile them, but exact-name consistency would remove friction.

## 10. NARRATIVE FLOW — PRESENT-SUFFICIENT

The mandated 5-section Herald-KhNU structure (Introduction → Analysis of recent research → Formulation of objectives → Presentation of main material → Conclusions) tells a complete arc: problem (rebuffering dominates QoE; reactive blind spot) → prior art (three baseline families + learned controllers, each with its gap) → objectives → method (controller, QoE objective, decision rule, training, protocol) → results (per-scenario, aggregate, stats, sensitivity, multi-criterion) → mechanism analysis + hardest cases → scope/limits → conclusions + three future directions. No unexplained jumps; the "why ML is the right solution class" argument (line 41) explicitly bridges problem to method. Bilingual head-matter (UA + EN abstracts + keywords) present.

---

## GAP LEDGER (by severity)

| # | Sev | Element | Gap |
|---|-----|---------|-----|
| **M1** | **MAJOR** | 7 Reproducibility | No concrete artifact pointer — no repo URL, no code/data-availability statement, no DOI — despite repeated "a third party can rerun" and "released evaluation artifact." A paper-only reader cannot obtain container/model/generator/scorer. |
| **M2** | **MAJOR** | 3 Training | Training-set volume/coverage never quantified: number of training scenarios/traces, count of transitions or session-hours, and train/valid split sizes are all absent. Reader cannot gauge training scale or the empirical basis for the "generalises across Wi-Fi/cellular/DSL/satellite" claim. |
| m1 | MINOR (borderline MAJOR) | 2/9 Validity | Stall-risk head is called "calibrated" throughout, but the only evidence given is **area-under-ROC 0.9989** — a *discrimination* metric, not calibration. No reliability diagram, Brier score, or ECE. A methods-attentive reviewer will note AUC ≠ calibration. |
| m2 | MINOR | 4 Testbed | Trace-generation methodology is thin: traces are "regenerated … from the seeded generator" and modelled per Table 1, but how each of the ten is synthesised (parameters; synthetic vs derived from real captures) is not described in-paper. Reproducible only via the (unlinked) container. Line 378(i) discloses they are not live captures. |
| m3 | MINOR | 4/9 Consistency | Abstract (UA + EN) names the buffer baseline plain **"BOLA"**; the body and all tables evaluate **"BOLA+tel"** (telemetry-augmented). The abstract does not flag the augmentation, so an abstract-only reader mis-identifies the baseline. |
| m4 | MINOR | 5/8 Clarity | Two reference points for the same headline metrics: rebuffering −95.3% / stall events −89.9% are **vs the classical mean** (abstract, Table 3, conclusion), whereas Fig. 8 reports −80% / −68% / −57% **vs the strongest single classic**. Both are correct and Fig. 8 is captioned as such, but the dual denominators can confuse. |
| m5 | MINOR | 9 Symbols | Cosmetic name drift between equations and Algorithm 1 (`cRate`/`collapseRate`; `r_mid`/`L[5]`; `lowMid`). All explained; exact-match naming would remove friction. |

*Not gaps (expected journal-fill placeholders):* `[Institution]`, `[Науковий ступінь/посада]`, ORCID `[XXXX-…]`, DOI `[to be assigned]`, Received/Accepted/Published dates — head-matter fields the editor/author completes; out of scope for a description audit.

---

## FINAL VERDICT

**Is the project described completely enough for publication? — YES, with two closable MAJOR gaps.** On *understanding*, the paper is exemplary: the method is reimplementable from the text (Algorithm 1 + Eqs. 4–12, all coefficients printed, 44 features itemised, 5 heads and 4 safety gates named), the protocol is fully specified, and the statistics, sensitivity analysis, and the negative result are reported with rare honesty. On *trusting and reproducing from the paper alone*, two things are promised but not delivered: an accessible artifact and the training-data scale.

**Top 3 description gaps to close:**
1. **(M1) Add a data/code-availability statement with an actual pointer** — repository URL and/or archival DOI (Zenodo/Figshare) for the container image, serialised model, seeded trace generator, and scoring script. Without it the central "a third party can rerun" claim is unverifiable by a paper-only reader, and reviewers routinely require this.
2. **(M2) Quantify the training corpus** — one or two sentences: number of training scenarios/traces and seeds, total segment transitions (or session-hours), and the train/validation split sizes. This substantiates the generalisation claim and lets a reader judge overfitting risk.
3. **(m1) Substantiate "calibrated" or soften it** — report a genuine calibration metric (reliability curve / Brier / ECE) for the stall-risk head, or relabel the AUC 0.9989 evidence as *discrimination* and state calibration separately. This is the one place a claim outruns its stated support.
