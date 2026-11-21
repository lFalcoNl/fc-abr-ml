# FC-ABR v2.1 Publication Plan (autonomous execution)

Goal: a smarter ML ABR that wins against the other algorithms, proven by multiple independent tests across
different situations, and written up as (A) a real Scopus-eligible English paper and (B) a distinct
Ukrainian category-B paper. Everything grounded in the audits, the supervisor's 21 comments, and the
citation-integrity standard (zero unverifiable references). Integrity rules unchanged: eval seeds frozen,
no benchmark changes, honest scope disclosed.

## Phase W1: complete the evidence base (in progress)

1. [RUNNING] Trained Pensieve baseline, fair protocol (same substrate, same augmented train traces,
   P7 parity budget 5000 updates @ 3e-4, best-of-3 seeds selected on val). Closes audit B-BENCH-1.
2. Frozen complete-roster held-out eval the moment Pensieve lands: FC-ABR vs EWMA, BOLA, RobustMPC,
   certificate-only ablation, trained Pensieve. n = 80 paired sessions, Wilcoxon + BH-FDR + bootstrap CI.
3. Persist raw per-session data (rungs + rebuffers) alongside the report so every later analysis is a
   pure re-scoring, reproducible without re-simulation.

## Phase W2: the multi-test approval battery (the "approved by multiple tests" requirement)

Independent verification axes, each producing a committed evidence artifact:
1. Code correctness: 87 unit tests + CI (ruff, mypy --strict, pytest) - already green.
2. Held-out generalization: 8 unseen seeds x 10 scenarios, paired stats - done, refreshed with Pensieve.
3. Situational breadth: per-scenario table across all 10 network situations (fiber to cellular tunnel),
   with the oracle ceiling column bounding each claim - done, refreshed with Pensieve.
4. Metric robustness: QoE mu-sweep (mu in {4.3, 8, 11, 16, 20, 30}) re-scored from the SAME sessions,
   locating the crossover where FC-ABR overtakes each baseline - new `abr robustness` command.
5. Certificate-parameter sensitivity: delta in {0.1, 0.2, 0.3} held-out evals (the 0.2 anchor must not be
   a cherry; the earlier v1 finding says 0.2 is the robust choice - verify it holds in v2.1).
6. Training-seed robustness: three seeds all beat the certificate-only ablation; selection on val only -
   done (42/123/7), documented.
7. Reproducibility: one-command pipeline, per-run manifests, process-stable traces (golden-value test),
   ONNX parity gate ~1e-6 - done.
Output: `abr_v2/ROBUSTNESS.md` consolidating all seven axes with pointers to raw artifacts.

## Phase W3: Paper A (Scopus, English) - mechanism paper, updated to the v2.1 evidence

Base: `_work/scopus/manuscript/scopus_fcabr_v2.md` (guarantee-first framing + multi-axis scorecard,
citations already verified). Update, not restart:
1. Methods: the v2.1 system as built - phase-aware startup certificate (with the telescoping-optimality
   argument), learned lower-quantile throughput head conformalized online inside the certificate, the
   true-future receding-horizon teacher, masked imitation with end-task val selection. The audit findings
   become the design-motivation narrative (single decision surface, no gate stack, enforced seed
   disjointness, parity-gated export).
2. Results: the complete-roster scorecard (incl trained Pensieve), significance table, per-scenario table
   with oracle ceilings, rebuffering axis, mu-sweep, delta sensitivity, ablation.
3. Honest-scope section: mu = 4.3 information ceiling (oracle-tie proof), wifi_home residual, precursor-
   by-construction caveat, sim substrate.
4. Supervisor-comment compliance pass: all 21 items (full ML methodology, defined terms, formula
   variables, buffer handling, scientific-accuracy caveats, positive framing, split sentences).
5. Citation integrity pass: new references only for what v2.1 adds (split-conformal prediction, quantile
   regression) - verify each against real sources; [VERIFY] tag anything uncertain; zero invented DOIs.
6. Adversarial self-review (reviewer-2 pass) + render to .docx.

## Phase W4: Paper B (category B, Ukrainian) - deployment paper, DISTINCT cut

Base: `_work/scopus/paperB/paperB_deployment_ua.md`. Distinctness rule stands (no self-plagiarism):
Paper B is the deployment/service-placement cut, not the mechanism cut.
1. Update the deployment story to v2.1: the certificate as an SLO instrument (tau rebuffer budgets per
   service tier), the serve contract + parity-gated ONNX as the deployment artifact, edge placement and
   egress framing, the rebuffering dominance as the SLO-compliance result.
2. Numbers refreshed from the same frozen evidence; tables distinct from Paper A (SLO/tier framing).
3. Same compliance + citation passes; render to .docx.

## Phase W5: final integrity gate

1. Re-run the honesty checklist: no eval-seed leakage (verified from artifacts), disclosed iteration
   count, all claims trace to committed evidence files.
2. Update DESIGN_REVIEW / PHASE3_RESULTS pointers; commit everything on rebuild/v2.
3. Items only the user can do: git remote push (credentials), journal submission, ORCID, fees.

## Order of autonomous execution

W1.2-W1.3 (on Pensieve completion) -> W2.4 mu-sweep -> W2.5 delta sensitivity -> ROBUSTNESS.md ->
W3 Paper A -> W4 Paper B -> W5 gate. Estimated: evidence complete today; both manuscripts updated and
rendered within the next working session.
