# OPUS MAX PLAN: Definitive Execution Plan for the FC-ABR Research Program

Written 2026-07-23 by the research-architect pass over four audits (novelty portfolio, 2024-2026 literature sweep, asset sweep, PhD-value audit) and a 17-candidate multi-judge ranking. This document is SELF-CONTAINED: assume no memory of the conversation that produced it. Read Section 0 fully before doing anything.

STYLE RULE (project-wide, from user memory): never use the em dash character in any document or reply; use comma, colon, or parentheses instead.

---

## 0. CONTEXT CAPSULE (read first, non-negotiable)

### 0.1 Project

PhD ABR/ML research at `/Users/makohon/Desktop/PHD/AdaptiveMLStreaming`. Registered dissertation topic: «Моделі та методи розгортання інформаційних сервісів в хмарних середовищах» (telecom ОНП, supervisor Yu. Pyrih, 4-chapter plan). The ABR work is the publication material feeding the thesis. Registered tasks: (1) deployment architectures + adaptive resource distribution, (2) LSTM load-prediction for preventive scaling, (3) containerized sim comparing NN vs heuristics (DONE via this project), (4) automated deployment with dynamic worker scaling.

### 0.2 Honest current state (verified, committed)

- T1 DONE: Herald KhNU category-B article submit-ready at `scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx` (8-seed evidence, 9/10 wins vs 3 classics at mu=R_max, -95.3% rebuffering). UNTOUCHABLE. Blocked only on user-side admin.
- Trained Pensieve baseline: faithful A2C (Mao'17 arch), gate-passed (+30% over self-tuned classics in sim). Assets in `_work/scopus/pensieve/` (sim.py, train.py, gate_final.py, actor.pt, pensieve_actor.onnx; 24.3 min/seed to retrain natively).
- Safety-layer ablation (n=80, `_work/scopus/ablation/ablation_findings.md`): hand gates carry 98.5% of the rebuffering result; mu=4.3 under-penalises stalls (ranks a 29-second staller first), which justifies mu=R_max as primary metric.
- FC-ABR (the novel mechanism): learned policy confined to an online buffer-reachability stall-freedom certificate fed by a precursor-aware conformal (one-sided CQR) throughput LCB.
  - SIMULATOR (held-out): beats trained Pensieve at mu=R_max (about 4.54-4.57 vs 4.30 QoE, 0.7s vs 2.3s stalls; the mu=16 point is currently INTERPOLATED, see P1).
  - BROWSER (reserved held-out seeds 13/37/71/91, `_work/fcabr/browser/calib2/score_heldout.json`): does NOT win mean QoE (FC-ABR 3.88 vs Pensieve 5.12 vs advanced_full 4.17 vs BOLA 4.21) BUT is stall-optimal: 0.64s vs 11.52s mean stalls (18x), material stalls in 1/10 scenarios vs 9/10. Root cause: real-browser transport-timing variance forces certificate conservatism. This is the quantified sim-to-real gap, a finding, not a failure.
- Exact-DP clairvoyant feasibility bounds (certified two-sided brackets, <= 0.007 QoE at h=0.005) + certify-then-replay browser realizability validation exist for 2 scenarios (`_work/feasibility/exact_dp.py`, `frontend/public/abr/dpReplay.js`, `frontend/public/abr/dp_schedules.json`), drafted in `_work/new_paper_draft.md`.
- T2 consolidated manuscript: `_work/scopus/manuscript/scopus_fcabr_v2.md`. WARNING: another agent may still be writing it. Before editing, verify no concurrent writer (check file mtime stability over a few minutes, check for running sessions); until confirmed, treat it as read-only and stage edits in `_work/scopus/manuscript/edits_pending.md`.

### 0.3 Hard honesty rules (apply to every item below)

1. No fabrication, no metric shopping, no weakening baselines, no post-hoc selection of scenarios/metrics/traces.
2. Seed discipline: train/fit/calibrate ONLY on {7, 42, 123, 999}. Gate/evaluate ONLY on held-out {8, 29, 47, 61} (sim + earlier browser campaigns) and reserved browser {13, 37, 71, 91}. Held-out seeds are never trained or calibrated on, ever.
3. Every experiment gets a PRE-REGISTERED gate: write the accept/reject criteria into a dated file under `_work/preregistration/` BEFORE the first run, commit it, then run. Publish full tables regardless of outcome. Negative results are reportable results in this project.
4. Frozen evidence dirs are read-only: `backend/heldout_isolated/`, `backend/heldout_isolated_ext/`, `_work/fcabr/browser/calib2/campaign_results/`, `_work/scopus/ablation/results/`, `_work/eval_step2b_acc/`, `backend/heldout_results_SAFE/`, all `final_results*` dirs, and the Herald article. Analyses read from them and write into `_work/`.
5. All numbers in any manuscript must reconcile to one source of truth. Maintain `_work/NUMBERS_LEDGER.md`: every headline number, its source file, its scoring command. Drift between documents is a credibility attack surface (audit-confirmed: 4.54 vs 4.57 sim QoE, 3-violations vs 1-of-10 material stalls under different thresholds).
6. Verify every citation by web search before adding it (the audit prior-art names below are from model knowledge and MUST be verified: exact titles, venues, arXiv IDs).

### 0.4 Hardware and runtime limits

- Intel Mac mini: i5-8500B, 6 cores, NO hyperthreading, 16 GB RAM, NO GPU/MPS.
- Training is NATIVE ONLY (never in Docker), Docker is for browser eval only. NEVER train while a Docker browser eval is running (both saturate the 6 cores).
- Browser eval throughput: about 2 min/session, so an 80-session arm is about 3h wall-clock, sequential only (never run concurrent browser sessions).
- Docker daemon often down: `open -a Docker`, then poll `docker info` (about 10s).
- Key images: frozen publication image `01fa487ab9ba`; paired image `adaptivemlstreaming-fcabr-paired-runner` (`eeeaad8f8730`) holds fcabr + pensieve_trained + advanced_full in ONE byte-identical stack; ablation model-only image `965b3be79bc0`.
- Committed scorer: `scripts/score_linear_qoe.py` (linear QoE, mu configurable). Stats pipeline: `_work/scripts/stats_report.py` (Wilcoxon + BH-FDR + 10k bootstrap, produced `_work/paper_stats.txt`).

### 0.5 PROVEN CEILINGS (never re-attack; judges rejected every candidate that touches these)

1. Single-policy aggressive-vs-stall-free mutual exclusion (stadium fix study, Jun 17).
2. Beating Pensieve mean-QoE in-browser with a hard certificate (calib2 held-out verdict).
3. Stadium / fake_recovery runtime gambles.
4. Further browser certificate calibration tuning (kappaMin, bFloorMax, rLo, rHi are FROZEN; held-out confirmed ceiling). Characterization of existing knobs is allowed; searching for better knob VALUES is not.
5. Mean-QoE generalization lane (MERINA+/Genet/Fortuna own it) and LLM-for-networking lane (no GPU): do not pitch there.

---

## 1. NOVELTY AUDIT VERDICT AND ZERO-EXPERIMENT FRAMING FIXES (WP0)

### 1.1 The portfolio today (post-FC-ABR verdict)

The Jul-16 hostile audit (`_work/audit_full_20260715/E_novelty_priorart.md`) predates FC-ABR; its "no new algorithmic mechanism" line is STALE and must not be quoted as current state. The portfolio now holds three defensible fresh items:

1. GENUINELY FIRST (conditional on citation repair): distribution-free conformalized (CQR) cross-layer throughput LCB driving an online buffer-reachability stall-freedom certificate that confines quality selection in ABR, with a coverage-reduction lemma. Nearest uncited prior art a reviewer WILL find: BayesMPC-style Bayesian-uncertainty MPC ABR (about INFOCOM 2021), conformal prediction for safe control (Lindemann/Pappas line), discrete-time control barrier functions / safety filters (Ames line), Simplex runtime assurance (Sha), Gibbs-Candes adaptive conformal inference, HotNets 2020 "Online Safety Assurance for Deep RL" (Pensieve + fallback), and, URGENT, SafeSABR (arXiv 2605.23560, May 2026: CVaR-PPO + runtime safety auditor, simulation-only, NO coverage guarantee, NO formal certificate). None combines conformal calibration + reachability certificate + ABR + real-client validation: the composition survives, but only if cited head-to-head.
2. GENUINELY FIRST as a finding: the quantified sim-to-real cost of a formal guarantee (guarantee transfers, quality does not: FC-ABR bitrate 94% of Pensieve in sim vs 53% in browser; QoE verdict flips at identical mu=R_max). "Into the Wild" (ETH 2025) made the deployment gap a headline and explicitly calls for root-cause attribution; we have it, mechanistically.
3. STILL FRESH but currently demoted: certify-then-replay (exact-DP certified schedule replayed in the real player). The pre-FC-ABR audit ranked it the single freshest idea; it is buried as Section 4.4/contribution 5 of the manuscript. The FC-ABR flip is a second independent instance of the same simulator-generosity measurement; unify them as one "certify, replay, characterize" methodology (P3).

Incremental, correctly framed already: 5-head LSTM, safety layer, testbed rigor, trained Pensieve baseline, win-rule, conservation-of-wins.

### 1.2 WP0: zero-experiment fixes to `scopus_fcabr_v2.md` (0.5-1 day, do FIRST, no runs)

Stage in `_work/scopus/manuscript/edits_pending.md` if the concurrent-writer check fails; apply directly otherwise.

1. FIX SELF-CONTRADICTION: Contribution 1 says "learned quality-maximizing selector"; Section 3.4 admits in-set selection is greedy. Rewrite contribution 1: the LEARNED object is the conformal LCB; in-set selection is greedy (or see P-bench ml-3 which could make the claim true later).
2. HARDEN PARETO WORDING: state "higher mean QoE at the primary weight AND one third the rebuffering", never independent-axes Pareto domination (QoE already embeds the stall term; raw bitrate 6.12 < 6.54, so axis-wise domination is false).
3. HONEST GATE ACCOUNTING: "about 30 ad-hoc gates replaced by 2 risk knobs (delta, H) + 4 semantically named calibration constants (kappaMin=0.85, bFloorMax=5.0s, rLo=4, rHi=6, fit on training seeds only)". Quantify gate count and lines of code from the repo (advancedPolicy.js) for the comparison table.
4. MOUNT THE advanced_full DEFENSE (biggest unanswered hostile attack: the old hand-gated controller matches FC-ABR stalls at higher QoE, 4.17 vs 3.88). Assemble the existing evidence into one explicit argument + table: about 30 tuned gates / 1077 lines evolved over months of suite exposure vs 2 semantic knobs + 4 named constants + 1 lemma frozen on training seeds; a stated guarantee vs none; no eval-seed-fittable policy parameters vs weeks of implicit suite fitting; auditable by construction.
5. CITATION REPAIR (verify each by search first): SafeSABR as motivating foil (they validate the problem, lack coverage guarantee/certificate/real client); BayesMPC; Lindemann/Pappas conformal safe control; CBF/safety filters; Simplex; Gibbs-Candes; HotNets'20 OSA; Into the Wild (ETH 2025); CausalSim (NSDI'23); NOSSDAV'26 adaptive-conformal 360 streaming; Simeone conformal calibration in wireless; MERINA+/Genet one-paragraph engagement (recast the negative retraining result as why runtime certificates, not retraining, answer distribution shift); NetLLM one-line mention. Add a half-page "conformal methods in networking" related-work subsection.
6. GROUND STALL-PRIMACY EXTERNALLY: cite ITU-T P.1203 standardized QoE weighting and Krishnan-Sitaraman stall-abandonment alongside the internal mu=4.3 ablation. This pre-empts "you picked the weight your controller wins at", the most dangerous residual metric objection.
7. ELEVATE STRUCTURAL NON-OVERFITTABILITY from a Threats one-liner to a named contribution property: no trained policy parameters beyond the frozen LCB, therefore the controller cannot overfit eval seeds; dovetails with cloud-services framing (SLO-configurable, certifiable client-edge component).
8. IMPLEMENTATION-FIDELITY PARAGRAPH (free, never cited anywhere): the JS==Python certificate cross-check vectors (`_work/fcabr/browser/xcheck_gen.py`, `xcheck_run.mjs`, `xcheck_cases.json`), the 144,000-check byte-identical precursor-env fidelity selftest (`_work/fcabr/precursor_env.py`), the 450-file image manifest diff (ablation harness). Pre-empts "the browser port may not implement the proven lemma".
9. NUMBER RECONCILIATION SWEEP: one sim QoE figure (resolve 4.54 vs 4.57 via P1's direct rescore); ONE defined material-stall threshold (Section 6.3's 3 violations vs Table 3's 1-of-10 at >=1s); delete the stale "paper uses mu = 4.3" line in `_work/fcabr/poc2_precursor_findings.md`; update the stale memory claim that advanced_model_only is wired (it is not; the ablation image 965b3be79bc0 supersedes it). Record everything in `_work/NUMBERS_LEDGER.md`.
10. EXCHANGEABILITY HONESTY: state exchangeability as the explicit assumption of CQR in closed loop, attach the measured empirical check (per-cliff violation rate <= 1.7% <= delta, 0.000 at H=5, `_work/fcabr/poc2_results.json`).

---

## 2. THE PRIORITIZED PORTFOLIO (8 funded items + 1 conditional strategic track)

Ordering = judge score, then value-per-hour. Costs assume the 6-core Mac. Every item names its pre-registration file to be written before running.

---

### P1. Stall-SLO theorem + price-of-guarantee crossover pair (theory-1, score 29, LOW cost)

WHAT (4 sub-items, all from frozen data, zero new runs):
(a) Theorem 1: because the LCB is trained and CQR-calibrated on the min-goodput-over-next-H label, one coverage event protects the whole horizon; combined with the RTT-explicit buffer-reachability lemma (already in `_work/fcabr/precursor_certificate.py`), union-bound the two premises to get P(stall within H | rung certified) <= delta_thr + delta_rtt under exchangeability. State exchangeability as the assumption; attach the measured empirical check (poc2 violations <= 1.7%, calib2 browser sidecar logs).
(b) Corollary (one paragraph): delta is an operator-tunable per-session stall-risk budget, an SLO dial. This is the paper's strongest sentence, currently a throwaway.
(c) Browser mu* crossover: from the frozen calib2 campaign sessions (`_work/fcabr/browser/calib2/campaign_results/`, 164 files) compute the stall-weight mu at which FC-ABR overtakes trained Pensieve in the real browser (back-of-envelope about 30; sim mu* about 11 is published). Headline the pair (mu*_sim, mu*_browser) as the metric-space price of the guarantee plus the operator rule: deploy the certificate iff a stall-second is priced above mu*.
(d) Kill the interpolation caveat: direct mu=16 rescore of the stored poc2 episodes (via `_work/fcabr/metric_sensitivity.py` / the committed scorer) instead of interpolating between mu=12 and mu=20; also rescore the throughput-only-LCB arm at mu=16 (matched-information decomposition: certificate alone vs certificate+telemetry vs Pensieve); reconcile 4.54 vs 4.57 to one number.

WHY NOVEL / PRIOR-ART RISK: first ABR controller with a stated, tunable, distribution-free, horizon-wide stall-probability budget (SafeSABR has no coverage guarantee; NOSSDAV'26 risk dial is viewport prediction, not stall control; Lindemann-line is generic). Judges: composition unclaimed, near-zero inflation surface. Risk: exchangeability attack; mitigated by stating it as assumption + empirical check + Gibbs-Candes citation, else a reviewer calls it applied textbook CP.

EXECUTION: pre-register `_work/preregistration/p1_theorem_mu16.md`. Proof writing against `precursor_certificate.py`; scoring scripts into `_work/fcabr/analysis/` reading poc2 episode files and calib2 campaign JSONs via `scripts/score_linear_qoe.py`.

COST: 0.5-1 day, no Docker, no training.

GATE (pre-declared): theorem enters the manuscript only if the measured joint-premise violation rate is <= delta on EVERY cliff on sim held-out seed 999 AND browser reserved seeds {13,37,71,91}, read from frozen logs only. If any cliff exceeds delta: downgrade to a conditional statement with the violation disclosed (do not drop it silently).

KILL: if the union-bound composition does not go through cleanly (e.g., the two premises are not independent events in the required direction), publish the lemma-level statement only and say why; do not force a theorem.

---

### P2. Zero-compute distributional, tail, and cloud-egress rescoring of the frozen campaigns (systems-1, score 26, LOW cost)

WHAT: post-hoc analyses over the ~600 frozen per-tick session JSONs (never done: only means are reported anywhere).
(a) Tail tables: P10 QoE, worst-session QoE, stall-second distributions, switching stats for every controller on `_work/fcabr/browser/calib2/campaign_results/` and `backend/heldout_isolated/` (+`_ext`). FC-ABR is stall-optimal, so it plausibly wins the risk-averse lens honestly; publish whatever it shows.
(b) Cloud-egress economics: per-session delivered GB (delivered_bitrate fields exist per tick), segment request counts, QoE-per-egress-GB for all controllers. FC-ABR's ~15% bitrate concession becomes a measured egress-cost saving at equal-or-better stall SLO: a genuine cloud-economics result (egress is billed per GB), directly repairing the audited "cloud is asserted, not substantiated" finding.
(c) The mu*_browser computation is shared with P1(c): compute once.

WHY NOVEL / PRIOR-ART RISK: judges: the mu* pair is genuinely unreported anywhere but is a rescoring, not a mechanism; QoE-per-egress-GB for a coverage-guaranteed controller is a new cloud-delivery lens no safe-ABR paper reports. BANQUET-style bytes-vs-quality work is adjacent: position as SLO-conditioned economics, not generic byte saving. Safest item on the board.

EXECUTION: pre-register `_work/preregistration/p2_distributional_egress.md` (declare BEFORE scoring: all controllers, all sessions, no exclusions). Validate the delivered-GB / segment-count field semantics per controller schema before trusting the numbers (bottleneck flagged by judges). Scripts into `_work/fcabr/analysis/`; outputs into `_work/fcabr/analysis/results/`.

COST: 2-4 hours, zero new experiments.

GATE: not pass/fail (characterization); the honesty gate is full-table publication of every controller whatever the numbers say, no metric selection after seeing results.

KILL: if the delivered-bitrate fields turn out to be inconsistent across controller schemas, report that as a data-limitation note and restrict to the subset with verified semantics.

---

### P3. Certify-then-replay as a formal realizability methodology: full-suite DP bounds + browser replay (theory-4, score 29, AMBITIOUS ~2-3 days; optional extension = theory-3 regret decomposition)

WHAT: elevate the audits' "freshest single idea" from a 2-scenario curiosity to the methodological spine. Define the realizability gap Delta(s) = V_sim(s) - V_browser(s) for schedules certified sim-optimal by exact-DP (bracket = proof tolerance). Extend certified bounds from 2 scenarios to all 10 held-out scenarios x seeds {8,29,47,61} (`_work/feasibility/exact_dp.py`, minutes per pair, ~3-4h unattended CPU). Replay optima in-browser via `frontend/public/abr/dpReplay.js` + `dp_schedules.json` (~3h for 80 sessions). Present ONE instrument with two independent measurements of simulator generosity: (i) open-loop DP-replay collapse (currently 4.68 to -0.38 on 2 scenarios, extend to all), (ii) the closed-loop FC-ABR premium flip (94% to 53% bitrate). Position against CausalSim as complementary (they de-bias traces, we bound and attribute) and against Into the Wild (they measure the gap, we attribute it).
OPTIONAL EXTENSION (theory-3, +1 day): prove the regret decomposition QoE_DP - QoE_FC = prediction slack + certificate conservatism + in-set selection loss (each term computable from per-decision sidecar logs), and publish a per-scenario "fraction of certified headroom captured" table for FC-ABR, Pensieve, and the 3 classics. Gate is an arithmetic audit: terms must sum to the measured gap within bracket tolerance on every scenario.

WHY NOVEL / PRIOR-ART RISK: no prior art found (two independent sweeps) for replaying certified DP-optimal ABR schedules in a real client; the 2026 certified-sim-to-real control literature (stochastic simulation-gap functions, arXiv 2603.20672 and 2506.17675, verify) has no networking instantiation. Risk: overselling a diagnostic as a methodology; mitigated by the pre-committed full Delta map including non-collapses.

EXECUTION: pre-register `_work/preregistration/p3_realizability_map.md`. (1) Run exact_dp.py over the full scenario x {8,29,47,61} grid (unattended CPU; schedule it when no browser eval runs). (2) Emit schedules into `frontend/public/abr/dp_schedules.json` following the existing 2-scenario pattern. (3) Browser replays via the existing harness in the frozen-image compose (per-session replay integrity contract: schedule followed decision-for-decision, manifest-diff verified; discarded sessions counted and reported). (4) Analysis + Delta map into `_work/feasibility/realizability_map/`.

COST: ~4h CPU + ~3h browser + analysis/writing = 2-3 days wall-clock (+1 day for the decomposition extension).

GATE: integrity contract must pass per session or the session is discarded AND the discard is reported; full per-scenario Delta map published INCLUDING any scenario where replay does not collapse (a non-collapse is itself a finding about which dynamics the sim gets right).

KILL: if bracket width cannot reach <= 0.01 QoE on some (scenario, seed) after grid refinement, report the achieved bracket and flag the pair; if dpReplay integrity fails systematically (>20% discards), stop the browser arm and publish the open-loop CPU results with the failure analysis.

---

### P4. Policy-agnostic conformal safety filter around trained Pensieve (theory-5 + ml-4 merged, score 24, MEDIUM cost)

WHAT: one work item, two deliverables.
(a) One-page filter theorem: for ANY base policy pi, projecting its chosen rung into the certified set yields P(stall over H | certified) <= delta independent of pi (the lemma's premises never reference how the rung was chosen; pi only selects WITHIN the set).
(b) Instantiate: wire trained Pensieve's argmax through the certified-set code in the existing paired image (`_work/fcabr/browser/stack_paired/` holds `fcabrPolicy.js` + `pensieveTrainedPolicy.js` in one stack; wiring = dispatch + projection in ml.js), run ONE 80-session browser arm on reserved seeds {13,37,71,91}, log every override, report the measured guarantee cost for a SOTA policy: stall reduction, QoE and bitrate forfeited, violation rate vs delta, override forensics.

FRAMING (mandatory): characterization of the filter's cost + generality demonstration. Explicitly NOT a mean-QoE-dominance attempt (proven ceiling 0.5.2). This upgrades FC-ABR from "a controller" to "a certification layer" and is the strongest anti-SafeSABR table (their auditor is welded to its own policy, sim-only).

WHY NOVEL / PRIOR-ART RISK: HotNets'20 OSA and ReGuard'26 (verify) wrap Pensieve with runtime protection, so the ARCHITECTURE is not first; the delta is distribution-free coverage + a real-client measured cost curve. Judges: omit one ancestor citation (HotNets'20, Simplex, CBF) and the reviewer writes the related-work section for you; cite all.

EXECUTION: pre-register `_work/preregistration/p4_filter_pensieve.md`. Build a new image FROM `eeeaad8f8730` with the dispatch patch (ablation-harness pattern: additive switch + manifest diff proving exactly which files differ, pattern in `_work/scopus/ablation/`). Campaign runner pattern: `_work/fcabr/browser/run_paired_campaign.sh`. Score with the committed scorer; stats via `_work/scripts/stats_report.py`.

COST: ~1 day wiring + ~3h browser.

GATE (pre-declared, honest about softness): filtered-Pensieve certificate violation rate <= delta AND total stall time strictly below unfiltered Pensieve. Judges note the stall clause is near-certain given 11.52s vs 0.64s priors, so the REAL deliverable is the unconditional publication of the QoE/bitrate cost curve + override forensics, whatever they show. If the filter fails its own violation bound in the real loop, publish that as the browser limit of the theorem alongside P1's conservatism data.

KILL: if wiring cannot be made additive (manifest diff shows unintended file changes), stop and fix the harness first; never ship a comparison from a stack whose provenance is not mechanically proven.

---

### P5. delta/H as an operator SLO dial: certified service tiers with a measured (stall-risk, QoE, egress) frontier (systems-5, score 25, MEDIUM cost)

WHAT: pre-registered frontier characterization of the certificate's risk knobs as a cloud-service SLO dial. Sim sweep of delta x H via `_work/fcabr/knobsweep.py` (minutes; delta retargets from the single trained head without retrain). Then exactly 3 PRE-DECLARED delta points in-browser on reserved seeds {13,37,71,91} (new FROM-image config switch, ablation pattern). For each point report: empirical violation rate vs delta (coverage validity), QoE at mu=R_max, stall seconds, delivered GB (ties into P2). Present as a service-tier catalog (for example premium delta=0.05, standard delta=0.1, free delta=0.3) with P1's corollary as the SLO guarantee statement.

WHY NOVEL / PRIOR-ART RISK: first ABR controller exposing a distribution-free per-session stall-risk budget as an operator dial. NOSSDAV'26 Risk-as-a-Resource already ships an online conformal risk-budget dial for the VIEWPORT task and SafeSABR owns risk-aware ABR, so the surviving delta is the stall-SLO tier catalog with a reachability certificate. MAIN RISK (judges): proximity to the calibration-tuning ceiling; the line between frontier characterization and delta-shopping is thin.

EXECUTION: pre-register `_work/preregistration/p5_slo_frontier.md` with the EXACT grid and the 3 browser delta values BEFORE any run; commit it. Sim on training-seed setup, held-out read once. Browser points via a config-switch image FROM `eeeaad8f8730` with manifest diff.

COST: ~1 day sim + ~0.5 day browser (~4h).

GATE: coverage validity (empirical violation rate <= delta) at EVERY tested delta; ALL (QoE, stall, egress) outcomes published regardless of which tier looks good; any coverage failure reported as a limit of the exchangeability assumption, never silently dropped. NO headline-tier selection after seeing results: the catalog is the deliverable, not a winner.

KILL: if the pre-registered grid produces a non-monotone or degenerate frontier (all deltas collapse to the same behavior in-browser), publish that as "the browser transport variance floors the dial" (it corroborates P1's conservatism finding) and do not add grid points.

---

### P6. Decision-loop placement: certificate validity vs decision staleness (systems-2, score 25, MEDIUM cost)

WHAT: measure where the certificate must physically live. In the chunk simulator (`_work/scopus/pensieve/sim.py` + `_work/fcabr/precursor_env.py`), inject decision staleness L: LCB + certificate evaluated on state L ms old, action applied late (L=0 client; 10-50 ms edge PoP; 100-300 ms cloud origin), over a PRE-DECLARED grid; measure certificate-violation rate, stall seconds, QoE. Confirm 2-3 latency points in-browser via an additive staleness shim (FROM-image + manifest diff). Output: a measured deployment rule ("LCB staleness beyond X ms invalidates the stall-freedom certificate, therefore inference must be client/edge-placed").

WHY NOVEL / PRIOR-ART RISK: placement studies exist for ML-serving latency/accuracy (REACT, INFOCOM'23 edge-ABR, verify), never for safety-certificate VALIDITY vs staleness. Wording must stay "first placement-validity characterization", not "first placement study". This is the single most title-relevant experiment for the dissertation (registered task 1 made experimental).

EXECUTION: pre-register `_work/preregistration/p6_placement_staleness.md` (grid locked first). CHECK FIRST (judge-flagged feasibility bottleneck): sim tick granularity; if ticks exceed 10-50 ms, the edge-range points are unrepresentable without env surgery, in which case restrict the sim claim to the representable range and let the browser shim carry the fine-grained points. Sim gate on held-out {8,29,47,61}; browser confirmation only on {13,37,71,91}.

COST: ~1-2 days (sim sweep + 2-3 browser points).

GATE: pass = a monotone violation-rate curve with an identifiable staleness threshold X. A FLAT curve is PRE-COMMITTED as an equally reportable negative (it would say cloud-side placement is viable, still an architecture result).

KILL: if the browser shim cannot be made faithfully additive in the event-driven decision loop (i.e., staleness injection changes more than timing), downgrade to sim-only with the limitation stated.

---

### P7. Stall-averse Pensieve: retrain A2C at mu=R_max (ml-5, score 23, LOW cost, insurance)

WHAT: retrain the faithful Pensieve with stall penalty mu=R_max=16 in the reward (`_work/scopus/pensieve/train.py`, seeds {7,42,123}, 24.3 min/seed native, ~1.5h), gate with the EXISTING pre-declared protocol `gate_final.py` against self-tuned classics at mu=16, then compare stalls/QoE vs mu=4.3 Pensieve and FC-ABR in sim (held-out seed 999; optional browser port via the existing ONNX export path `export_onnx.py` only if the sim result warrants it). Kills the "your baseline was trained for the wrong metric" objection BEFORE a reviewer raises it.

WHY NOVEL: none claimed; this is a control experiment, sold as such. Outcome A (still stalls on cliffs): sharpens the certificate claim (learning cannot buy the guarantee even when paid to). Outcome B (stall-free but forfeits quality): reproduces the mutual-exclusion finding inside the SOTA policy class. Both reportable. HONEST HAZARD (pre-commit): a stall-free mu=16 Pensieve would narrow FC-ABR's selling point and MUST then be published.

EXECUTION: pre-register `_work/preregistration/p7_mu16_pensieve.md`. Native training ONLY when no browser eval is running.

COST: ~0.5 day.

GATE: the mu=16 Pensieve must pass the same gate_final.py protocol vs tuned classics at mu=16 to enter ANY comparison table (no weakened baseline). If it fails the gate (heavy stall penalty can destabilize A2C): that outcome is itself pre-framed as reportable ("A2C could not be stabilized at mu=16 under the faithful architecture") and the variant enters no table.

KILL: two training attempts (different LR schedules within the faithful recipe) maximum; do not descend into reward-shaping engineering, that would become baseline construction, not a control.

---

### P8. Real recording-disjoint trace suite: FC-ABR throughput-only tier + full roster (systems-6, score 23, MEDIUM cost, external validity)

WHAT: first-ever FC-ABR evaluation on real recorded bandwidth traces. Run the fair roster (FC-ABR with the already-trained throughput-only LCB `_work/fcabr/models/lcb_thr.pt`, since bandwidth-only recordings impose the no-telemetry condition; trained Pensieve; advanced_full; 3 classics) on the 9-10 recording-disjoint real traces via `scripts/run_realsuite_eval.sh` (smoke-tested staging runner). Closes the project's own audited "engineered traces / single testbed" vulnerability, the named Q1/Q2 blocker. Honest stress test of the precursor story: either the certificate degrades gracefully on throughput alone, or the precursor advantage is quantified as necessary; both are new bounded claims.

WHY NOVEL / PRIOR-ART RISK: essentially zero novelty claim (standard external-validity methodology since Pensieve'17), high defensive value. Judges: pre-accepted lose-without-telemetry outcome keeps it honest.

EXECUTION: pre-register `_work/preregistration/p8_realsuite.md`. INTEGRATION BOTTLENECK (judge-flagged): run_realsuite_eval.sh drives the adaptive-ml-runner compose while FC-ABR/Pensieve live in the paired image; unify the roster (either extend the realsuite runner to the paired image, or export thr-only weights into `fcabrWeights.js` via `_work/fcabr/browser/extract_weights.py` and stage into the runner stack) with manifest-diff provenance. Session seeds from the held-out set only. Primary metrics pre-declared: linear QoE at mu=R_max (committed scorer) + stall seconds + violation count, all 6 controllers, no post-hoc selection. Optional: convert public FCC/Norway-HSDPA traces into the v3 per-tick schema (USER APPROVAL required for downloads).

COST: ~0.5 day setup + ~1 day browser.

GATE: full-roster table published whatever it shows; traces recording-disjoint from everything trained/calibrated on (built by `scripts/build_heldout_suite.py` from untuned recordings).

KILL: if roster unification cannot preserve byte-identical provenance for the frozen controllers, run FC-ABR-thr + Pensieve in the paired image and the classics in the runner image, and report the two-image split explicitly rather than faking one stack.

---

### P9-STRATEGIC (CONDITIONAL). One certified deployment method, two case studies: transfer to preventive autoscaling (systems-4 = ml-6, score 19, AMBITIOUS ~1.5-2 weeks)

STATUS: highest thesis value on the board (fulfills registered tasks 2 and 4, makes the dissertation title literally true, dissolves the orphan-chapter risk) AND the highest risk (judges: 6/10; BACC, arXiv 2606.20575 Jun'26, already combines online conformal calibration with autoscaling, so the "unoccupied lane" premise is DEAD). Fund only in Phase 4, only after Phases 0-2 are delivered, and only through this gate sequence:

STEP 0 (mandatory, ~0.5 day, before ANY code): dedicated prior-art search (BACC, Autopilot, FIRM, proactive-scaling lines, 2025-26 conformal-ops). PRE-COMMITTED DOWNGRADE: the claim is «удосконалено» (the queue/SLO-reachability certified-safe-set composition + the two-domain unification), NOT «вперше», unless the search comes back empty (it will not).
WHAT: LSTM/quantile forecaster with one-sided conformal UPPER bound on load; SLO-reachability certificate (trace-driven queueing recursion: can the current replica set absorb the certified-worst load over horizon H without breaching the latency/queue SLO) confining scale-down/admission actions to a certified-safe set. CPU-only queueing simulator on public traces (Azure Functions 2019/2021, Google cluster; USER APPROVAL needed for GB-scale downloads) vs reactive HPA-style, plain-LSTM predictive, and clairvoyant-oracle autoscalers. Deliverable: delta -> (empirical SLO-violation rate, VM-hours cost) frontier; ABR = case study 1, autoscaling = case study 2 of ONE certification method.
GATE (pre-register `_work/preregistration/p9_autoscaling.md`): trace split fixed up front (fit+calib on one partition of services/days; held-out = disjoint services AND strictly later days, untouched during development). Pass = empirical SLO-violation rate <= delta on held-out at every tested delta AND a VM-hour saving vs the reactive baseline at matched violation rate; the full frontier published even if the saving is negative. The reactive baseline's threshold must be self-tuned by a declared procedure (mirroring the project's self-tuned-classics discipline), not researcher-picked.
KILL: if step-0 finds conformal + reachability-certificate autoscaling already published, drop to a thesis-chapter-only generalization section (no standalone paper) and reallocate the time to bench items.

---

### BENCH (fund only if time remains after Phase 3; pick at most one of the conformal pair)

- theory-6 (score 24): two-trace indistinguishability lower bound for throughput-only ABR with the measured precursor channel as the separating witness. ~1 day, no runs. Gate: witness pair exhibited from training-seed traces with numerically indistinguishable prefixes; derived (s,q) bound consistent with every frozen throughput-only controller result, else corrected or withdrawn WITH the discrepancy reported. Frame as proposition + measured witness, not a grand theorem (online-algorithms folklore risk).
- ml-3 (score 24): certified imitation, a learned in-set selector distilled from DP-teacher labels (`backend/teacher_results_train16`, 8064 runs, idle; `_work/feasibility/exact_dp.py` trajectories). ~2 days sim. Gate: learned selector QoE@16 >= greedy-in-set with ZERO additional certificate violations on sim seed 999, ties broken toward greedy; browser only on >= +0.1 QoE sim pass. Null result = parsimony finding (greedy suffices), which ALSO repairs the manuscript's contribution-1 wording from the other side.
- theory-2 / ml-1 (score 22, EXECUTE AT MOST ONE): regime-binned (Mondrian) CQR for per-regime conditional coverage. <1 day sim. MUST lock ONE binning in the pre-registration before any run (bin-choice freedom is the honesty hazard; two candidate binnings in a proposal = selection freedom). Scope the claim to per-bin coverage (full conditional coverage is provably impossible). Note judges found arXiv 2606.25371 (verify) already does Mondrian coverage in a closed-loop runtime-assurance certificate on control testbeds: only the ABR instantiation remains, claim accordingly.

---

## 3. EXECUTION PHASES AND DEPENDENCIES

CPU DISCIPLINE (absolute): never train natively while a Docker browser eval runs; never run concurrent browser sessions; exact-DP full-grid CPU runs are also not concurrent with training. Writing/proof work is always safe in parallel with anything.

### Phase 0 (days 1-2, zero-compute): WP0 + P1 + P2
- WP0 framing fixes (respect the concurrent-writer check on scopus_fcabr_v2.md; stage in edits_pending.md if needed).
- P1 theorem + corollary + mu=16 rescore + mu*_browser (shared with P2) + number reconciliation into `_work/NUMBERS_LEDGER.md`.
- P2 distributional/tail/egress tables.
- Deliverable checkpoint: manuscript free of the audited self-contradictions, with Theorem 1, the (mu*_sim, mu*_browser) pair, tail tables, and egress economics. This alone upgrades T2 materially with zero runs.

### Phase 1 (days 3-5, CPU + native, no browser): P3-CPU + P7 + P5-sim + P6-sim
- P3: exact-DP full grid (~4h unattended CPU) while writing the P3 lemma/protocol text (do not train during the grid).
- P7: mu=16 Pensieve retrain + gate (~1.5h native + analysis), scheduled after the DP grid finishes.
- P5: knobsweep delta x H sim sweep (minutes) + pre-registration of the 3 browser deltas.
- P6: staleness sim sweep after the tick-granularity check.

### Phase 2 (days 6-10, the browser block, strictly sequential): P4 -> P5 -> P3-replay -> P6 -> P8
Order by paper value per browser-hour: P4 filter arm (~3h), P5 three delta points (~4h), P3 replay campaign (~3h), P6 confirmation points (~2-3h), P8 real-suite (~1 day). Each arm: pre-registration committed first, manifest diff archived, raw JSONs frozen into a new dated dir under `_work/`, scored with the committed scorer, stats via stats_report.py.

### Phase 3 (days 11-13): analysis consolidation + manuscript integration
- Fold every Phase 1-2 result into T2 and the DP companion; re-run the numbers ledger reconciliation; bench items only if all above landed.

### Phase 4 (conditional, weeks 3-4): P9-STRATEGIC autoscaling track, gated on its step-0 search and on Phases 0-2 being delivered.

Dependencies graph (text form): WP0 independent. P1 -> P5 (corollary is P5's guarantee statement). P2 -> P5 (egress column). P3-CPU -> P3-replay. P7 independent (feeds discussion of P1/P4). P4 independent after WP0. P6-sim -> P6-browser. P8 independent, schedule last (longest browser block). P9 depends on everything above being done.

---

## 4. PAPER MAPPING

### T2, the FC-ABR Scopus manuscript (`_work/scopus/manuscript/scopus_fcabr_v2.md`)
- WP0: all framing repairs, citation wall (SafeSABR foil), advanced_full defense, implementation-fidelity paragraph, non-overfittability contribution.
- P1: Theorem 1 + SLO corollary (new strongest contribution) + direct mu=16 numbers replacing interpolation + matched-information decomposition.
- P2: tail/distributional tables + QoE-per-egress-GB (cloud economics subsection) + (mu*_sim, mu*_browser) price-of-guarantee headline.
- P4: policy-agnostic filter theorem + measured cost curve (generality section, anti-SafeSABR table).
- P5: SLO service-tier catalog + coverage-validity table.
- P7: baseline-hardening paragraph (kills the wrong-metric-baseline objection).
- P8: external-validity section (real recorded traces), bounds the precursor claim honestly.
- Venue read: with WP0 + P1 + P2 alone, legitimate Q3/Q4 submission with a real bounded first; P4/P5/P8 push toward the upper end; Q1/Q2 remains out of reach without multi-testbed evidence (stated in Threats, do not overclaim).

### DP-bounds companion (`_work/new_paper_draft.md`)
- P3 is its spine: full-suite certified bounds + realizability Delta map + (optional) regret decomposition + unification of open-loop replay collapse and the FC-ABR closed-loop flip into one "certify, replay, characterize" methodology, positioned against CausalSim and Into the Wild.
- P6 placement curve can live here or in T2 depending on length.

### Thesis chapters (registered topic mapping)
- Ch I (deployment-architecture analysis): P6 placement rule (task 1 made experimental); the literature survey itself remains a user/writing task (35 sources declared in the annual report, not yet written).
- Ch II (models and methods): FC-ABR certificate + LCB (the «вперше» candidate), P1 theorem, P5 SLO dial, P4 policy-agnostic filter; bench theory-6/ml-3 if funded.
- Ch III (modeling and research): isolated testbed, P3 realizability methodology, P8 external validity, the three negative results (safety-layer credit, Pensieve ceiling, conservation-of-wins).
- Ch IV (practical implementation): in-browser ONNX deployment numbers, P2 egress economics, reproducibility artifact (Zenodo, user item), акт впровадження (user item).
- P9-STRATEGIC (if funded): fulfills registered tasks 2 and 4, becomes the unifying "one certified deployment method, two information services" thesis narrative and a possible third paper.
- CSIT-2026 (Lviv, Oct 2026, Scopus-indexed): a compact version of P1+P2 (theorem + price-of-guarantee) is the natural thesis-conference cut. Requires ACTUAL submission (user item; annual report already declared it).

---

## 5. RISKS AND HONESTY GUARDRAILS

1. PRE-REGISTRATION IS THE LAW: no run before its gate file is committed under `_work/preregistration/`. Gates never soften after data is seen; downgrades follow the pre-declared path only.
2. FULL-TABLE PUBLication: every arm reports every controller, every scenario, every seed. Discarded sessions (P3 integrity contract) are counted in the paper.
3. CEILING VIGILANCE: P5 is the item closest to the calibration-tuning ceiling; the fixed pre-declared grid is load-bearing; any post-hoc grid extension or headline-tier cherry-pick reopens the ceiling narrative against the whole paper. P4's framing must never drift into "we beat Pensieve".
4. CITATION VERIFICATION: every prior-art item named in this plan is model-knowledge until verified by search (titles, venues, arXiv IDs: SafeSABR 2605.23560, BACC 2606.20575, Into the Wild ETH'25, sim-gap functions 2603.20672 / 2506.17675, Mondrian-RA 2606.25371, ReGuard'26, REACT/edge-ABR, NOSSDAV'26 360-streaming, BayesMPC). Do not paste unverified IDs into a manuscript.
5. CONCURRENT-WRITER HAZARD: scopus_fcabr_v2.md may be under edit by another session; stage edits when in doubt; never lose another agent's work with a blind Write.
6. FROZEN DIRS: read-only, enforced by habit and by never pointing an output path at them. New evidence goes to new dated dirs under `_work/`.
7. EXCHANGEABILITY: always an assumption with an attached empirical check, never a claim. If any new arm shows violation > delta, that is a result to publish, not to fix by tuning.
8. NUMBERS LEDGER: `_work/NUMBERS_LEDGER.md` is updated in the same commit as any manuscript number change. One material-stall threshold project-wide.
9. STATISTICS: any comparative claim goes through `_work/scripts/stats_report.py` (Wilcoxon + BH-FDR + bootstrap); n=4/scenario browser arms support scenario-level claims only when pooled; state n everywhere.
10. SINGLE-MACHINE EXISTENTIAL RISK: until the user sets up a git remote and the Zenodo deposit, every claim in this plan is one disk failure from unverifiable. Flag it at every session start (it is a user item; see Section 6).

---

## 6. USER-ONLY ITEMS (unchanged; the executing agent must not do these, only remind)

1. Git remote + off-machine backup of the repo and frozen evidence (HIGHEST-impact risk mitigation; currently none exists).
2. Zenodo artifact deposit (`_work/scopus/artifact/` is prepared, not deposited): backs the reproducibility claims with a DOI.
3. T1 Herald KhNU submission admin: ORCID, proofread, fee (about 1925 грн).
4. CSIT-2026: actual submission of the conference thesis (declared in the annual report as submitted; it is not).
5. Акт впровадження for практичне значення.
6. Approvals for external downloads: FCC/Norway-HSDPA traces (P8 optional), Azure Functions / Google cluster traces (P9).
7. Any journal-fee payments, account creation, and camera-ready uploads.

---

## APPENDIX A: REJECTED CANDIDATES (do not re-derive; reasons recorded)

- ml-2, online adaptive conformal inference (ACI) in the browser certificate (score 18, risk 5): REJECTED. Judges: the ACI-in-runtime-assurance wave makes the "apply ACI" dismissal likely; the QoE>3.88 browser gate on the already-consumed reserved seeds sits uncomfortably close to the proven certificate-calibration ceiling; ACI's guarantee is asymptotic long-run coverage and muddies Theorem 1's finite-sample per-session SLO; hidden technical hole (err_t observable only H seconds late, needs a delayed-feedback variant). Any QoE gain here would be read as certificate re-tuning.
- systems-3, injectable transport-timing noise model predicting real-client verdicts (score 23, risk 4): REJECTED in current form. Judges: the four reproduction targets are already-known numbers, so the held-out spirit is compromised (iterating the noise-model family until the known flip reproduces is an unfalsifiable-looking pass); tolerance bands were proposer-chosen and loose. MAY be revived only with a pre-registered model CLASS and tolerance bands locked before fitting, and only after Phases 0-2.
- systems-4/ml-6 as originally scoped («вперше» certified autoscaling): DOWNGRADED to P9-STRATEGIC with mandatory step-0 search and pre-committed «удосконалено» claim, because BACC (Jun'26) already occupies online-conformal autoscaling. Never run both duplicates; they are one idea.
- theory-2 vs ml-1 (Mondrian CQR duplicates): at most ONE may be funded (bench), with one pre-locked binning; running both, or offering two binnings, is selection freedom.
- Anything targeting the proven ceilings: stadium/fake_recovery runtime climbs, deep-buffer climbs, browser certificate knob re-tuning (kappaMin/bFloorMax/rLo/rHi), browser mean-QoE dominance over Pensieve, mean-QoE generalization pitches (MERINA+/Genet lane), LLM-for-networking (no GPU, occupied lane). All are DEFINITIVE prior results; re-attacking them burns time and credibility.
- advanced_model_only wiring (frontend/public/abr/ml.js dispatch): superseded by the ablation model-only image `965b3be79bc0`; do not resurrect (project memory saying it was wired is wrong).

## APPENDIX B: QUICK REFERENCE

Seeds: train/fit/calib {7,42,123,999}; held-out sim/legacy-browser {8,29,47,61}; reserved browser {13,37,71,91}.
Scorer: `scripts/score_linear_qoe.py`. Stats: `_work/scripts/stats_report.py`.
Frozen raw sessions: `_work/fcabr/browser/calib2/campaign_results/` (164), `backend/heldout_isolated/` (161) + `_ext` (161), `_work/scopus/ablation/results/` (80), `_work/eval_step2b_acc/` (112).
FC-ABR core: `_work/fcabr/{precursor_certificate.py, precursor_lcb.py, train_precursor_lcb.py, precursor_env.py, knobsweep.py, metric_sensitivity.py, poc2_results.json, poc2_precursor_findings.md}`; models `_work/fcabr/models/{lcb_precursor.pt, lcb_thr.pt}`.
Browser stacks: `_work/fcabr/browser/{stack, stack_paired, Dockerfile.paired, docker-compose.paired.yml, run_paired_campaign.sh, extract_weights.py, xcheck_gen.py, xcheck_run.mjs}`; JS policy `.../stack/frontend/public/abr/{fcabrPolicy.js, fcabrWeights.js}`.
DP: `_work/feasibility/exact_dp.py`, `_work/feasibility/dp_trajectories/`, `frontend/public/abr/dpReplay.js`, `frontend/public/abr/dp_schedules.json`.
Pensieve: `_work/scopus/pensieve/{sim.py, train.py, gate_final.py, baselines_sim.py, export_onnx.py, actor.pt, pensieve_actor.onnx, REPORT.md}`.
Teacher corpus (idle): `backend/teacher_results_train16` (8064 runs).
Real-suite runner: `scripts/run_realsuite_eval.sh`, `scripts/build_heldout_suite.py`.
Images: frozen `01fa487ab9ba`; paired `eeeaad8f8730` (fcabr + pensieve_trained + advanced_full); ablation model-only `965b3be79bc0`.
Audits: `_work/audit_full_20260715/{E_novelty_priorart.md, F_significance_usefulness.md, MASTER_SCHOLARLY.md, K_final_chernetka_audit.md}`.
Manuscripts: `_work/scopus/manuscript/scopus_fcabr_v2.md` (T2, check concurrent writer), `_work/new_paper_draft.md` (DP companion).
