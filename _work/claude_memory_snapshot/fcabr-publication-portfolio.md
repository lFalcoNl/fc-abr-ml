---
name: fcabr-publication-portfolio
description: "Jul23 publication plan + two-paper portfolio for FC-ABR. The WINNING academic framing = guarantee-first + multi-axis scorecard, NOT a QoE-leaderboard claim. Paper A (Scopus/EN, mechanism) + Paper B (cat-B/UA, deployment cut) are DISTINCT to avoid self-plagiarism. Both drafted + reviewed + rendered to .docx."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
  modified: 2026-07-24T14:31:22.170Z
---

**Governing doc: `_work/PUBLICATION_PLAN.md`.** User asked how to show the FC-ABR advantage academically and build a Scopus + a category-B paper in two languages that pass a demanding supervisor.

**THE WINNING FRAMING (the reframe that makes it a win).** Do NOT lead with "our ML beats SOTA QoE": it is metric-dependent (see [[qoe-metric-dependence]] browser metric-robustness) and loses to the safe heuristics (BOLA, advanced_full) at every stall weight. Lead instead with the CATEGORICAL claim: FC-ABR is the first learned ABR with a FORMAL online per-session stall-freedom certificate + operator-tunable confidence level, and we characterize its cost (sim: Pareto-beats Pensieve; browser: bounded disclosed quality trade). Show the advantage via a MULTI-AXIS SCORECARD (guarantee, stall-safety, SLO tiers, egress, anticipation-vs-Pensieve, metric-robustness, feasibility gap) where FC-ABR is the only point holding the whole safety+efficiency frontier while carrying a guarantee. State the mean-QoE loss (4th of 6 browser) plainly. This is a systems/methods contribution, not a leaderboard entry.

**TWO DISTINCT PAPERS (self-plagiarism boundary is what a supervisor flags).**
- **Paper A (Scopus, English): the MECHANISM + GUARANTEE.** `_work/scopus/manuscript/scopus_fcabr_v2.md` (~16.9k words). Reframed guarantee-first; added Section 6.5 metric-robustness (Table 6, full mu-sweep) + Section 6.6 multi-axis scorecard (Table 7); tables renumbered 1..9; adversarial re-review PASS (all 24 sweep cells exact, honesty guardrails ok, 0 dashes). .docx: `_work/scopus/deliverables/PaperA_FC-ABR_EN.docx`.
- **Paper B (category-B, Ukrainian): the DEPLOYMENT cut.** `_work/scopus/paperB/paperB_deployment_ua.md` (~4.75k words). Thesis = cloud/edge DEPLOYMENT methodology: SLO service-tier catalog (P5) + inference placement-validity rule (P6, ~300ms tolerance) + egress economics (P2, -45% bytes at equal SLO). Mechanism recapped in ONE cited paragraph (cited to Paper A). Distinct thesis + disjoint headline results + minimal shared text = not salami. Ties directly to dissertation topic «розгортання інформаційних сервісів у хмарних середовищах». .docx: `_work/scopus/deliverables/PaperB_Deployment_UA.docx`.
- Existing **Herald v2** (cat-B, earlier 8-seed ABR work) stays as a third, disjoint publication. Portfolio = 3 legit papers.

**Do NOT translate one paper into the other language** = duplicate publication, integrity violation. Two-language coverage = two DISTINCT papers (A English, B Ukrainian).

**.docx production note.** pandoc + LibreOffice + node-docx are NOT installed on this box; python-docx 1.2.0 IS. Rendered both via a markdown->docx python-docx converter (`scratchpad/md2docx.py` pattern). Default styling (TNR 12), NOT the exact venue template; no PDF render check possible (structure verified by read-back). USER must apply the venue template + fill placeholders (author name, institution, ORCID, DOI).

**Style rule enforced throughout: zero em/en dash** ([[no-em-dash-style]]). Relates to [[fcabr-certificate-wins-at-primary-mu]], [[pensieve-mean-qoe-ceiling]], [[safety-layer-carries-the-result]].
