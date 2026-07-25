# Publication plan: showing the FC-ABR advantage academically, two papers, two languages

Date 2026-07-23. Goal: present the genuine, honest advantage so it reads as a win and passes a
demanding supervisor and a Scopus reviewer. Built on the frozen evidence already produced (no new
claims, no rigging). Style: no em dash, no en dash.

## 0. The core reframe (the winning thesis)

Do NOT lead with "our ML has higher QoE than SOTA." That claim is metric-dependent (the mu-robustness
sweep shows FC-ABR overtakes Pensieve only at a heavy stall weight and never overtakes the stall-safe
heuristics BOLA / advanced_full). A reviewer breaks it in five minutes.

Lead instead with the claim that is categorically true and novel:

> FC-ABR is the first learned ABR controller that carries a FORMAL, ONLINE, PER-SESSION stall-freedom
> certificate with an operator-tunable confidence level, and we characterize exactly what that
> guarantee costs in the simulator (nothing: it Pareto-beats a trained Pensieve) and in the real
> browser (a bounded, disclosed quality trade).

This is a systems / methods contribution (a guarantee and a mechanism), not a leaderboard entry. Top
networking venues (NSDI, SIGCOMM, MMSys) value safety/certification work for the guarantee and the
principled design, not for a QoE number. The advantage is shown by introducing the RIGHT evaluation
axes, not by tuning the metric.

## 1. How to show the advantage academically (the multi-axis scorecard)

Replace the single-QoE leaderboard with a multi-axis scorecard where FC-ABR is the only point that
holds the whole safety-efficiency frontier. Each axis is standard and cited.

| Axis | Definition (cited) | FC-ABR result | Framing |
|---|---|---|---|
| Formal guarantee | certificate-violation rate under SLO budget delta | 0.000 on every browser cliff | CATEGORICAL: only FC-ABR has one at all |
| Stall safety | total rebuffer s, rebuffer ratio (Dobrian, Krishnan-Sitaraman) | 0.64 s, 18x fewer than Pensieve; ties advanced_full | wins vs all learned/robust baselines |
| Quality-safety Pareto | QoE vs stall-risk frontier, SLO service tiers (P1 corollary) | certified premium/standard/free tiers | operator picks the point; no baseline offers this |
| Cloud efficiency | QoE per delivered GB (egress) | -45% bytes vs Pensieve at equal SLO, +64% QoE/GB | direct cloud operating-cost win |
| Anticipation vs SOTA-learned | per-scenario vs Pensieve on precursor-visible fades | wins BOTH QoE and stalls on handover, roaming, DSL-retrain | mechanism advantage, real conditions |
| Metric robustness | linear QoE swept over stall weight mu | beats Pensieve for mu >= 30 (browser), mu >= 11 (sim) | honest: bounds where each ranking holds |
| Feasibility gap | distance to exact-DP clairvoyant optimum | certified brackets, 40-pair realizability map | rigor: bounds how much is left on the table |

The honest disclosures that MUST travel with it (this is what passes a supervisor): FC-ABR does not win
mean QoE in the browser (ranks 4th of 6); the hard-guarantee H5 config trades mean QoE for the
guarantee; advanced_full matches its stalls at higher bitrate, so versus that baseline the
differentiator is the guarantee, not QoE. Stating these is the credibility that makes the wins believed.

## 2. Two-paper portfolio (distinct contributions, NO salami-slicing)

Publication ethics and any supervisor forbid publishing the same content twice (including the same
paper translated into another language). The two papers therefore have GENUINELY DIFFERENT theses and
different result emphasis. This is the single most important constraint for "pass any supervisor."

- **Paper A (Scopus, English), the flagship: the MECHANISM and the GUARANTEE.**
  Thesis: a certified-safe learned ABR mechanism (buffer-reachability certificate + precursor conformal
  LCB), its formal stall-probability theorem, the simulator Pareto win over a trained Pensieve
  (P7-hardened), and the quantified sim-to-real cost. Core = Sections 3 (mechanism), 5 (sim), 6-7
  (browser + sim-to-real). This is `_work/scopus/manuscript/scopus_fcabr_v2.md`, already integrated and
  reviewed.

- **Paper B (Category-B, Ukrainian), the DEPLOYMENT cut: SLO-tunable service tiers and inference
  placement for cloud video delivery.**
  Thesis: how a certified ABR controller is DEPLOYED in a cloud/edge service, the operator-tunable
  stall-risk SLO dial and the certified service-tier catalog (premium/standard/free), the
  placement-validity rule (client vs edge vs cloud-origin, the ~300 ms tolerance), and the egress
  economics (-45% bytes at equal SLO). Core = P5 (tiers), P6 (placement), P2 (egress). This maps
  DIRECTLY onto the dissertation topic «Моделі та методи розгортання інформаційних сервісів у хмарних
  середовищах» and is a systems/deployment paper, not a mechanism/theory paper.

Why they are not duplicates: Paper A's contribution is the certified mechanism and its guarantee proof;
Paper B's contribution is the deployment methodology (SLO tiers + placement + cost). Different research
questions, different headline results, minimal shared text (only the one-paragraph mechanism recap and
the testbed description, both cited to Paper A). A supervisor and a plagiarism checker will see two
distinct contributions.

Existing Herald v2 (category B, the earlier 8-seed ABR-ML paper) stays as a THIRD, already-complete
publication on the earlier controller generation. It is disjoint from A and B (different model,
different claim), so the portfolio is Herald v2 + Paper A + Paper B = three legitimate publications.

## 3. Paper A: Scopus, English (flagship)

- Status: 15,890 words, all Phase 0/1 results integrated, adversarial review passed
  (SUBMITTABLE-AFTER-MINOR), both MAJOR issues fixed, re-anchored to the robust delta=0.2.
- Remaining (small):
  1. Fold in the metric-robustness sweep (Section 1 axis 6) as a disclosed sensitivity subsection.
  2. Add the precursor-visibility subclass result vs Pensieve (per-scenario handover/roaming/DSL win).
  3. Reframe the abstract and conclusion around the Section-0 thesis (guarantee-first), keeping every
     honest disclosure.
  4. Optional: ITU-T P.1203 lens (needs authorized `pip install itu-p1203`; ask user).
  5. User-only: ORCID, institution, DOI, one web pass on 2-3 positioning citations.
- Target: a Scopus-indexed Q3/Q4 networking or multimedia-systems journal. (Pick from a shortlist at
  submission time; the manuscript is venue-neutral IEEE-style now.)

## 4. Paper B: Category-B, Ukrainian (deployment cut)

- New manuscript, Ukrainian, ~10 to 14 pages, Herald KhNU (or equivalent category-B) format.
- Contribution (Вперше / Удосконалено / Дістало розвиток):
  - Вперше: an operator-tunable, distribution-free stall-risk SLO dial for learned ABR, and a certified
    service-tier catalog derived from it.
  - Удосконалено: cloud egress cost of adaptive delivery (QoE per GB) under an equal-SLO comparison.
  - Дістало розвиток: an inference-placement-validity rule for edge/cloud deployment of the controller.
- Structure: intro + cloud-deployment problem, the certified controller recap (1 paragraph, cited to
  Paper A), the SLO dial and Theorem corollary, the service-tier experiment (P5), the placement study
  (P6), the egress economics (P2), honest limitations, Ukrainian + English abstract, ДСТУ references.
- Fits the dissertation chapter on cloud deployment directly; can double as that chapter's basis.

## 5. Language and self-plagiarism strategy

- Paper A: English only (Scopus). Paper B: Ukrainian (with the mandatory English abstract).
- Do NOT publish the same paper in both languages: duplicate publication across languages is a research
  integrity violation and is exactly what a careful supervisor flags. The two-language coverage is
  achieved by two DISTINCT papers (A English, B Ukrainian), not by translating one.
- Shared assets (testbed description, mechanism one-paragraph recap) are re-used with citation to Paper
  A and kept minimal; all headline results are disjoint.
- The dissertation itself (Ukrainian) cites both papers and integrates them; that is standard and
  allowed (a thesis may reuse the author's own published work with citation).

## 6. Evidence and analysis still to produce (ranked, mostly done)

1. DONE: metric-robustness sweep (`metric_robustness.py/.json/_findings.md`).
2. SMALL: precursor-visibility subclass result vs Pensieve (per-scenario, existing data, pre-register
   the objective precursor criterion, report all scenarios).
3. SMALL: the multi-axis scorecard table/figure (Section 1) assembled from existing frozen numbers.
4. OPTIONAL: ITU-T P.1203 lens (authorized pip install) as one more disclosed axis.
5. OPTIONAL (bigger, only if the subclass result motivates it): real LEO/5G measurement traces to
   reinforce the anticipation axis with independently measured data. Pre-registered, held-out, full
   reporting.
No new tuning of the FC-ABR calibration (proven ceiling; more tuning is overfitting).

## 7. Execution phases (what I do vs user-only)

- Phase 1 (I do, IDE, ~this and next session): fold metric-robustness + subclass result + scorecard
  into Paper A; reframe abstract/conclusion to the guarantee-first thesis; adversarial re-review.
- Phase 2 (I do): draft Paper B in Ukrainian from the P5/P6/P2 results, formal style, ДСТУ refs,
  bilingual abstract; self-audit for distinctness vs Paper A.
- Phase 3 (I do): produce the .docx deliverables (Paper A English, Paper B Ukrainian) via the docx
  skill; final consistency and dash check.
- User-only (I cannot): ORCID / institution / degree in headers; native-Ukrainian proofread of Paper B;
  venue selection and submission fees; final web re-confirmation of a few citations; git remote + push;
  ITU-P.1203 pip authorization if we do that lens.

## 8. "Pass any supervisor" acceptance checklist

- Novelty stated as Вперше/Удосконалено/Дістало розвиток, each defended against the nearest prior art.
- Every headline number reconciles to a frozen artifact (NUMBERS_LEDGER) and a re-runnable script.
- Held-out seed discipline stated; no tuning on evaluation seeds; pre-registrations cited.
- Honest limitations section present and specific (browser mean-QoE loss, H5 trade, advanced_full parity
  on stalls, metric dependence). Reviewers trust papers that state their own limits.
- Reproducibility: isolated Docker image, committed scorer, data-availability statement.
- No duplicate publication; two distinct contributions; shared text minimal and cited.
- Zero em/en dash; formal style; bilingual abstract for the Ukrainian paper.

## 9. Risks and mitigations

- Risk: reviewer reads "advantage" as a QoE-leaderboard claim and rejects. Mitigation: the guarantee-
  first thesis and the multi-axis scorecard make the categorical advantage the headline; QoE is one
  disclosed axis among several.
- Risk: self-plagiarism between A and B. Mitigation: distinct theses, disjoint headline results,
  minimal cited shared text, explicit differentiation paragraph in each.
- Risk: supervisor asks "does it beat SOTA?" Mitigation: "It beats the SOTA LEARNED baseline (Pensieve)
  on the guarantee axis always, on QoE in simulation and at realistic stall weights, and it is the only
  controller with a formal guarantee; it does not beat the hand-tuned heuristic on mean QoE, which we
  state, and versus that baseline the contribution is the guarantee." Honest and complete.
