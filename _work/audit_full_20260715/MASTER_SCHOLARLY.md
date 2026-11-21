# Scholarly-Contribution Audit — Novelty, Significance, Completeness — 2026-07-15

Three independent adversarial reviewers (novelty/prior-art with live literature search;
significance/usefulness/venue-fit; completeness-of-description). Section reports:
`E_novelty_priorart.md`, `F_significance_usefulness.md`, `G_completeness.md`.

## Overall verdict

**The project is legitimate to publish, the work is described in detail and is useful —
but the novelty is INCREMENTAL, not fundamental.** Honest venue read:

| Venue | Verdict |
|---|---|
| **Herald KhNU (Category-Б)** | **Publishable, with margin** — after the honesty fixes below (now applied). |
| **Scopus Q3/Q4** | **Borderline** — needs a learned-ABR baseline + a few citations. |
| **Scopus Q1/Q2** | **Reject-on-novelty** — needs a genuinely new mechanism or the companion's replay method developed standalone vs CausalSim. |

The three axes the user asked about:
- **Described in detail?** YES — 9/10 completeness dimensions sufficient; method is reimplementable from the text (Algorithm 1 + Eqs 4–12, every coefficient, 44 features in 9 groups, all gates formalised).
- **Novelty well described?** Described clearly, but it was OVERSTATED in two sentences (now corrected). The real novelty is a tasteful recombination + honest evaluation discipline, not a new algorithm.
- **Overall useful?** YES — client-deployable in-browser controller, ~95% robust rebuffering reduction, and a reusable reproducible testbed + pre-registered honest protocol (rigor above the ABR-field median).

## The honest novelty picture (E)

No new algorithmic mechanism; every ingredient pre-existed. The defensible delta, ranked:
1. Companion's certify-then-replay realizability check — freshest, but narrow.
2. Reproducible testbed + honest multi-seed/metric-dependence discipline — rigor, not novelty (Puffer set the bar).
3. Certified DP feasibility bracket — incremental rigor.
4. 5-head architecture (stall-risk + precursor) — recombination of Fugu + piStream ideas.
5. Causal safety layer — least novel (safe-RL shielding).

**Two overclaims that were factually wrong against prior art — FIXED 2026-07-15:**
- "none carries a calibrated per-rung stall estimate" — contradicted by Fugu [7] (cited!): its
  probabilistic transmission-time predictor is a rebuffer-risk model. → sentence rewritten to
  acknowledge Fugu's probabilistic prediction; contribution reframed as the *combination +
  causal per-rung deployment*, not a first.
- "none consumes a cross-layer congestion precursor" — pre-empted by piStream/CQIC. → absolute
  claim removed; prose now acknowledges cross-/physical-layer precursor work exists.
- "calibrated ... (AUC 0.9989)" — AUC is discrimination, not calibration. → the two AUC-as-evidence
  spots reworded to "discrimination AUC"; "only the learned policy" scoped to "among the evaluated
  controllers". (The design-level "calibrated" claims, justified by BCE-on-realised-rebuffering
  training, were kept.)

**Still recommended (not yet done — see decision below):** add citations piStream, CQIC (CRITICAL
for the precursor claim), Comyco, CausalSim, MERINA, Genet, CS2P, one safe-RL ref. Requires
renumbering the order-of-citation reference list.

## Significance & usefulness (F)

Genuinely significant and non-trivial (~4–5 substantive contributions). Biggest gaps:
- **MAJOR — no learned baseline.** The thesis is "a learned policy wins," but it benchmarks only
  3 classical heuristics. Confirmed: the frozen evidence contains only advanced_full + EWMA + MPC +
  BOLA+tel — **no Pensieve results exist** (the runner lists a pensieve policy but it was never run
  into the evidence). Adding one is real new evaluation work, not a text edit.
- **MAJOR (thesis) — the "cloud" link is asserted, not substantiated** ("cloud" appears 11×, all in
  title/intro/conclusion, 0× in method/results). A committee will probe the fit to the registered
  cloud-services-deployment topic.
- **MAJOR — reproducibility promised but not deliverable from the paper** (no artifact URL/DOI; ties
  to the still-open no-git-remote item).
- Limitations handling is a NET STRENGTH; honest 9/10 is net-positive for credibility.

## Completeness (G)

9/10 dimensions PRESENT-SUFFICIENT. Two MAJOR gaps (both fixable, both about trust not understanding):
1. **No code/data-availability statement** — needed once a public repo exists.
2. **Training-corpus volume unquantified** — no trace/session-hour/train-valid-split counts.
Minor: "BOLA" vs "BOLA+tel" in abstract; dual rebuffering denominators.

## Decision the user must make (drives remaining scope)

- **Path A — publish to Herald KhNU now (recommended for the dissertation requirement).**
  Remaining before submit: the 8 recommended citations + renumber; add a data-availability
  statement + training-corpus counts; the small completeness nits; then the user-only admin
  (ORCID, proofread, fee, git remote). ~a few hours of edits. Category-Б does not require a
  learned baseline.
- **Path B — invest for a Scopus attempt.** Everything in A PLUS run the Pensieve (and ideally
  Comyco/MERINA) baseline through the frozen isolated image across all 80 cells into a fresh
  OUT_DIR, rescore, and fold into the headline; strengthen the cloud framing. This is real
  compute + writing, and is the difference between "beats heuristics" (table stakes) and "beats
  learned SOTA."

The companion paper (exact-DP + browser-replay) is the stronger Scopus bet once it cites
Comyco/CausalSim/MERINA/Genet.
