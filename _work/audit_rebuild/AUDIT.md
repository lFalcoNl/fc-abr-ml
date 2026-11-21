# AUDIT: LSTM ABR system (Phase 1, go/no-go checkpoint)

Date 2026-07-27. Five parallel read-only audits (code quality, correctness/integrity, reproducibility,
model/ONNX, benchmark rigor). Static reading only, no runs. Severity BLOCKER / MAJOR / MINOR. Every
finding is mapped to the acceptance standard in `QUALITY_BAR.md`. Style: no em dash, no en dash.

## 0. Verdict: GO for the rebuild, with one central tension stated up front

- **Integrity of the science is SOUND.** No result-invalidating BLOCKER. Runtime is causal (no oracle /
  future / seed / trace-name reads at inference), train/eval seeds are strictly disjoint and enforced by
  an unconditional `sys.exit(1)` guard, baselines are canonical or deliberately strengthened (not nerfed),
  the paper metric is the cited linear QoE, and the frozen-artifact provenance is documented with sha256.
  The rebuild can trust the data, seeds, metric, and baselines.
- **Engineering is NOT professional.** The runtime "LSTM policy" is a 3032-line hand-tuned gate stack; the
  training code is two multi-thousand-line monoliths; there are effectively no policy tests and no CI; the
  pipeline is not reproducible from a clean checkout. A rebuild to the architect bar is warranted.
- **THE CENTRAL TENSION (must drive the design):** the project's own ablation shows the hand-gates carry
  **98.5%** of the rebuffering result, and the model's raw output is under 1% of the runtime decision. A
  clean, lean LSTM policy that removes the gates may therefore SCORE WORSE than the current hacky stack,
  because the gates (and some fit-to-traces tuning) are doing the work. The rebuild's honest value is
  production quality + genuine generalization + a rigorous Pensieve-inclusive benchmark, and it must be
  prepared to report that a clean version is competitive rather than dominant. Integrity rule applies:
  keep whichever is genuinely better on the honest metric, and say which.

## 1. The central finding: the LSTM is a hood ornament

`frontend/public/abr/advancedPolicy.js` (3032 lines, ~470 gate tokens, 30+ numbered `FIX-*`):
- `decide()` is a single **1783-line method** (lines 998 to 2781). The model's raw preference is
  `modelTarget()`, ~11 lines, used only in an `0.80*actor + 0.20*action_value` blend, then overridable by
  ~40 downstream hand-gates. **Over 95% of the runtime decision logic is hand-written heuristics.**
- Corroborated three ways: the code-quality audit's line count, the integrity audit's causal read, and
  the manuscript's own ablation (`scopus_fcabr_v2.md:50`: hand gates carry 98.5% of the rebuffering result).
- Some gate thresholds are justified in-comment by named traces (belgium, starlink, handover, competing,
  fake_recovery) and a `_seedRung` startup-tier mechanism. This generalizes across held-out SEEDS (not
  eval realizations), so it is disclosed generalization risk, not runtime leakage, but it is exactly the
  fit-to-evaluation-suite hazard a clean rebuild must remove to keep a defensible causal claim.

Implication for the rebuild: the honest path is a lean LSTM quality selector plus a SMALL, principled,
individually-tested safety layer (the FC-ABR certificate is the natural candidate: it replaces ~30 gates
with one lemma and one delta), not a bigger gate stack and not a bare model that the ablation says is weak.

## 2. Consolidated severity list

### BLOCKER (must fix before the rebuild can claim professional or reproducible)
- B-ENG-1: 1783-line `decide()` gate stack; policy is heuristics not model. (QUALITY_BAR A, G)
- B-REPRO-1: the seeded trace generator (`backend/experiments/traces/generate_traces.py`,
  `validate_traces.py`) is git-ignored and untracked; a clean clone cannot run the pipeline or reproduce
  the paper numbers. (QUALITY_BAR D)
- B-REPRO-2: no git remote, single disk; repo + 7.5 GB tarball + dataset + models on one Mac. (D, H)
- B-BENCH-1: no trained Pensieve in the primary (substrate-A) evidence; the committed stats compare ML
  vs 3 classics only, and the substrate-A "Pensieve" is a weights-free stand-in. "Competitive vs Pensieve"
  is unestablished on the honest metric; the only Pensieve-inclusive eval (browser FC-ABR) shows the ML
  controllers lose mean QoE. (G, H)
- B-BENCH-2: three disjoint eval substrates (June isolated / July sim / July browser) with three rosters
  and telemetry-tier mixing; no two headline numbers share identical episodes + roster except in browser C.

### MAJOR
- M-ENG-1: `dataset_builder.py` 4756 lines (three ~1000-line functions); `train_models.py` 2452 lines,
  ~40 global constants + 81 `os.environ.get` knobs, no config object, effectively no type hints. (A, B)
- M-ENG-2: feature contract triplicated (JS runtime, Python training, backend) maintained by parity
  validators instead of one shared source; permanent train/serve-skew risk. (A, G)
- M-ENG-3: 4 near-duplicate teacher variants all imported, chosen by env var, no provenance of which
  trained the model; 6 dead backup policy files tracked in git (incl a 23,930-line legacy). (B)
- M-ENG-4: ~16 orchestration scripts hardcode `/Users/makohon/...`; the whole orchestration runs on one
  machine/user. (D)
- M-TEST-1: zero unit tests for the 3032-line policy; only 2 Python tests; no CI; testing is 14 hand-run
  scripts; the one model test does not mirror the deployed decision rule. (C)
- M-INT-1: latent contamination vector: `backend/final_results` (holds eval seeds 8/29/47/61) is a default
  training input, protected only by the hardcoded `HELDOUT_GUARD`; fail-open if a future eval seed is
  omitted from the guard. (H)
- M-INT-2: `v6` scripts (`rerun_advanced_v6.sh`, `analyze_v6.sh`) evaluate the shipped model on its own
  training seeds {7,42,123,999} while labeling them "disjoint"; a live contamination trap. Verify no
  reported number came from them, then delete/relabel. (H)
- M-QOE-1: `frontend/public/js/core/qoe.js` is a stale pre-v8 objective (707/7435 ladder, old log+linear
  blend, hard ceilings) driving the live dashboard, `mean_interval_qoe`, and 3 of 54 model features.
  Insulated from the headline (which recomputes from bitrate) but a stale objective in the live path. (H)
- M-MODEL-1: no torch to ONNX numeric parity assertion at export; parity is only feature-level and only
  validated between two hand-kept builders. (C, G)
- M-MODEL-2: `advanced_full` early-returns and BYPASSES the safety-gate stack; git records this exact
  config as "BROKEN (oscillation + cliffs)" in the browser; the winning variant needed retrain + gate.
  The deployed-variant question is unresolved. (G)
- M-BENCH-3: single-seed load-bearing results (real-suite seed 1, sim-Pensieve seed 999 = a training-family
  seed, generic runner seed 42); decisive browser eval only 4 seeds/scenario. (G, H)
- M-BENCH-4: rebuffering win is real only vs BOLA; vs EWMA/RobustMPC stalls tie or are slightly worse.

### MINOR (fix in the rebuild, not blocking)
- model selection + release gate optimize `policy_rank_acc` (offline teacher-argmax agreement), a proxy
  the project's own history says does not predict browser survival; add a survival/stall criterion.
- near-zero-% guard threshold 0.05 Mb/s is below the ~1 Mb/s inflation zone; raise it or always print
  denominators.
- stale docs: policy header blend 0.35/0.65 (code 0.80/0.20), 44-vs-54 feature comments, `abr_lstm_v7`
  beside v8, BOLA 24 s-vs-12 s comment, `paper_artifacts/README.md` current-model pointer, README model
  hash; `current_frontend_model_reference/` is actually the 44-feature paper bench (misnamed).
- FDR family covers only 3 QoE tests (excludes stalls, does not span real/synthetic/combined x 2-mu); no
  effect sizes; browser eval has no per-scenario test; CDN fetch for onnxruntime-web conflicts with the
  isolated mandate; ONNX export `dynamic_axes` omits `stall_risk` (cosmetic).

## 3. What is genuinely good and must be KEPT
- Causal runtime, no leakage; code-enforced seed disjointness (`HELDOUT_GUARD` + `sys.exit(1)`).
- Canonical/strengthened baselines with consistent telemetry tiers; a real trained A2C Pensieve exists
  (`_work/scopus/pensieve/pensieveTrainedPolicy.js`) for the honest benchmark.
- `ml/shared/qoe.py` byte-identical to `backend/experiments/qoe.js`; committed linear-QoE scorer.
- `mlRuntime.js` cleanly isolates ONNX (resolves heads by name, drift-proof); `feature_schema.json` single
  declared schema; pinned `requirements.txt` + node `package-lock`.
- Model: a sound 5-head LSTM (actor/action-value/critic/predictor/stall-risk), 1.23M params, 54 features x
  window 10, attention-pooled, opset-14 ONNX, frontend == ml byte-identical.
- Pre-registration discipline, the `INVALID_underparity` quarantine + parity re-run, NUMBERS_LEDGER
  reconciliation, frozen sha256 provenance, and the manuscript's two-sided honesty.

## 4. Rebuild plan (to the architect bar; maps to QUALITY_BAR)

### 4.1 Target architecture (clean separation of concerns)
```
abr_ml/                         (new package, typed, tested)
  config/        typed dataclass + YAML; seeds, hyperparameters, paths (kills the 81 env knobs + hardcoded roots)
  data/          trace loading, seeded generation (COMMITTED), provenance manifests
  features/      ONE causal feature pipeline (single source of truth), used by BOTH training and a codegen'd JS runtime
  model/         the LSTM definition only (5 heads), no training/policy code
  policy/        lean decision: model output + a SMALL named safety layer (panic-floor, capacity clamp, startup guard) OR the FC-ABR certificate; regime-aware fallback; every rule individually tested
  training/      loop, losses, curriculum, calibration; config-driven; structured logging
  eval/          the rigorous harness + committed scorer + stats (Wilcoxon + BH-FDR full-family + bootstrap CI + effect sizes)
  export/        ONNX + ASSERTED torch-vs-ONNX numeric parity gate
  tests/         unit (features causality/no-leakage, model shapes, policy safety invariants, QoE parity) + integration (tiny end-to-end)
```
Interfaces are typed dataclasses at the seams. Policy never imports training; eval never imports policy
internals; the feature pipeline is the single shared contract (codegen the JS runtime from it to kill the
triplication and the parity validators).

### 4.2 Prioritized work order
1. Repro foundation (BLOCKER first): commit the trace generator; create a git remote and push; move the
   tarball + dataset off-machine with checksums; de-hardcode the ROOT paths; one Makefile/CLI over the DAG;
   wire the orphaned train entrypoint into compose. (B-REPRO-1/2, M-ENG-4)
2. Clean the codebase: split the two monoliths into the module layout; typed config; delete the teacher
   and dataset cruft and the 6 dead policy files; pick and pin one teacher with recorded provenance.
   (M-ENG-1/3)
3. Single feature contract: one implementation, codegen the JS runtime, add a numeric Python-vs-JS parity
   test. (M-ENG-2, M-MODEL-1)
4. Lean policy: replace the 1783-line gate stack with a small, named, individually-tested safety layer (or
   the FC-ABR certificate), remove the trace/seed-specific tuning, add graceful degradation. Confront the
   98.5%-gates finding honestly: measure the model + lean-safety on held-out and report vs the old stack.
   (B-ENG-1, M-MODEL-2)
5. Tests + CI: policy unit tests, safety property tests (never stall a non-empty buffer, monotone caps),
   feature-parity test, model shape + ONNX-parity test, a tiny integration run; pytest + GitHub Actions.
   (M-TEST-1)
6. Integrity hardening: stop feeding the eval-output dir into training (default-deny non-train seeds);
   delete/relabel the v6 scripts; unify the live-path QoE; add a survival criterion to model selection;
   tighten the near-zero-% guard. (M-INT-1/2, M-QOE-1)
7. Retrain cleanly (disjoint seeds, no memorization, generalization check on far held-out), export with
   parity, deploy.
8. Phase-3 rigorous eval (Section 4.3).

### 4.3 Phase-3 evaluation spec (adopted from the benchmark audit)
- ONE substrate: the browser-in-the-loop testbed. Sim is a labeled secondary lens only, never mixed into a
  browser comparison.
- Seeds: train/calibrate {7,42,123,999} only; EVAL on the full held-out pool {8,29,47,61,13,37,71,91} =
  8 seeds x 10 scenarios = 80 sessions/controller. For per-scenario significance raise to >=12 seeds or
  restrict per-scenario claims to pooled aggregate and say so.
- Roster on identical episodes, telemetry tiers labeled: EWMA, canonical BOLA, RobustMPC (blind and +tel
  as distinct rows), TRAINED Pensieve (real A2C, best-of-3, past its convergence gate), the rebuilt LSTM,
  and FC-ABR. Never pit a +tel baseline against a blind one silently.
- Metrics: linear QoE at mu = 16 (primary) and mu = 4.3 (sensitivity) via the one committed scorer;
  report ABSOLUTE QoE, bitrate, total and mean rebuffer seconds, stall count, smoothness per (controller,
  scenario); v9-survival only as a separated secondary lens; ban headline percentages on denominators
  below ~1 Mb/s (print absolute deltas + CIs).
- Stats: paired Wilcoxon + 10k-bootstrap CI + rank-biserial effect size vs EACH controller; BH-FDR across
  the FULL family (every controller x {QoE mu16, QoE mu4.3, stall}); respect scenario clustering.
- Pre-register roster/seeds/metric/win-rule and commit to reporting all cells regardless of outcome
  (reuse `_work/ext_seed_protocol.md`).
- Acceptance test for Phase 3: a single results folder where all controllers incl. trained Pensieve appear
  at all 8 held-out seeds x 10 scenarios, scored by the one committed scorer at both mu, with one
  FDR-corrected paired-stats table of absolute values. None of this exists today.

## 5. DESIGN_REVIEW.md outline (to be written in Phase 2, architect sign-off)
1. Problem + honest scope (production-grade; better than 3 classics on aggregate/anticipatable; competitive
   vs trained Pensieve; NOT wins-every-scenario, with the information-ceiling rationale and the 98.5%-gates
   finding stated).
2. Architecture: module diagram, responsibilities, typed interfaces, the shared-feature-contract boundary,
   policy-vs-model split, safety layer as small tested rules (or the certificate).
3. Key decisions + alternatives: LSTM vs transformer vs decision-transformer; lean safety layer vs FC-ABR
   certificate vs distilled gates; single policy vs regime-aware; v9 vs linear QoE for train vs report.
4. Data + feature schema (exact causal features, window, normalization, provenance).
5. Model spec (heads, sizes, losses, calibration, params, ONNX contract + parity gate).
6. Eval protocol (Section 4.3).
7. Risks + limitations (sim-to-real gap; physics ceiling on abrupt fades; the gates-carry-the-result
   reality; what is proven vs thin; the possibility the clean rebuild is competitive not dominant).
8. Test + reproducibility plan.

## 6. Honest scope reminder (governs Phase 2 and 3)
Target: a clean, typed, tested, reproducible system that is rigorously better than the three classics on
aggregate and on anticipatable-precursor conditions, and competitive-or-better vs a trained Pensieve, with
scope disclosed. NOT wins-every-scenario (proven information ceiling). If the rebuilt model is not better
than the current one on the honest metric, that is stated and the genuinely-better artifact is kept.
