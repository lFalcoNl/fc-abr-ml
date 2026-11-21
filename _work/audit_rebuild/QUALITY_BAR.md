# Quality bar: the rebuild must pass an architect + senior-dev review

This is the acceptance standard for the Phase-2 rebuild. Every item is a checkbox a reviewer signs off.
It governs AUDIT.md's rebuild plan and the DESIGN_REVIEW.md. Style: no em dash, no en dash.

## A. Architecture and separation of concerns
- [ ] Clean modular layout with one responsibility per module: `data/` (traces, loaders), `features/`
      (causal feature pipeline, single source of truth for feature order + normalization), `model/`
      (network definition only), `policy/` (decision logic that consumes model output + regime rules),
      `training/` (loop, losses, curriculum), `eval/` (metrics, harness, stats), `export/` (ONNX + parity).
- [ ] Documented module boundaries and interfaces (typed function signatures, dataclass configs at the
      seams). No cross-layer reach-through (policy does not import training; eval does not import policy
      internals; features are shared by training and runtime to prevent train/serve skew).
- [ ] No hand-tuned mega-file. The runtime policy is lean and readable; any safety rules are a small,
      named, individually-tested set, not a 3000-line gate stack.

## B. Clean code
- [ ] Full type hints on all public functions and dataclasses; `mypy`-clean (or documented ignores).
- [ ] Docstrings on every module, class, and public function (what, inputs, outputs, invariants).
- [ ] No dead code (remove the teacher-variant and dataset-variant cruft; keep exactly what is used).
- [ ] No magic numbers: every constant is a named field in a typed config (dataclass / YAML), with units.
- [ ] SOLID where it applies: single responsibility, dependency injection of configs, small pure functions.

## C. Tests and CI
- [ ] Unit tests: features (causality, normalization, no-leakage), model (shapes, forward, ONNX parity),
      policy (safe fallbacks, regime switching, monotonic responses), metrics (QoE formula parity JS vs
      Python, byte-identical), config validation.
- [ ] Integration tests: a tiny end-to-end run (few traces, 1 epoch) that exercises data -> train ->
      export -> score without error, deterministic under a fixed seed.
- [ ] A single test runner (`pytest`), fast subset for CI, meaningful coverage on core logic (target the
      decision/feature/metric code, not glue). CI-ready config committed.

## D. Reproducibility
- [ ] Pinned dependencies (one requirements/lock, one Python version). Seeded everything (numpy, torch,
      trace generation). One documented command per pipeline stage and one that runs the whole thing.
- [ ] A clean-checkout reproduce path that ACTUALLY works and is verified (or the exact gap is documented
      with the restoration step, e.g. the frozen image, made explicit and scripted).
- [ ] Datasets and models are regenerable from code + seed, or the stored blob has a provenance manifest
      (sha256) and a documented regeneration command.

## E. Robustness and operability
- [ ] Structured logging (levels, not prints), clear error handling with actionable messages, input
      validation at boundaries, graceful degradation in the runtime policy (safe rung on any model error).
- [ ] Config management: one config object, validated, overridable per run; no hidden globals.

## F. Documentation
- [ ] `README.md`: what it is, how to install, how to run each stage, how to reproduce the paper numbers.
- [ ] `ARCHITECTURE.md`: design rationale, module diagram, data/feature schema, interfaces, trade-offs.
- [ ] `DESIGN_REVIEW.md`: the sign-off document (see outline below).

## G. ML soundness (well-designed, not magic)
- [ ] Sound LSTM: justified context window, prediction + stall-risk heads with calibrated targets,
      causal-only features (proven no future leakage), regime-aware policy (win where anticipatable, safe
      conservative fallback elsewhere). ONNX export with asserted torch-vs-ONNX parity.
- [ ] Rigorous methodology: strict train/eval seed disjointness, no memorization (generalization checked
      on far held-out seeds, not a training near-replicate), multi-seed evaluation with proper stats.

## H. Integrity (non-negotiable, overrides everything)
- [ ] Real numbers, baselines untouched and canonical, causal runtime, no leakage, no metric-gaming, no
      near-zero-denominator inflation as a headline, honest scope disclosed.
- [ ] If the rebuilt model is not better than the current one on the honest metrics, that is stated and
      the genuinely-better artifact is kept. "Smart" means clean + rigorous, not inflated.

## DESIGN_REVIEW.md outline (the architect sign-off document)
1. Problem statement and honest scope (production-grade, better-than-classics on aggregate/anticipatable,
   competitive vs Pensieve; NOT wins-every-scenario, with the information-ceiling rationale).
2. Architecture: module diagram, responsibilities, interfaces, and the key boundaries (feature pipeline
   shared train+runtime; policy vs model split; safety layer as small tested rules).
3. Key decisions and alternatives considered (LSTM vs transformer vs decision-transformer; regime-aware
   policy vs single policy; hard-gate stack vs lean safety; v9 vs linear QoE for training vs reporting),
   each with the trade-off and why the choice.
4. Data and feature schema (exact causal features, window, normalization, provenance).
5. Model spec (heads, sizes, losses, calibration, params, ONNX contract).
6. Eval protocol (seeds, controllers incl. Pensieve, metrics with absolute values, stats).
7. Risks and limitations (sim-to-real gap, physics ceiling on abrupt fades, seed-999 near-replicate,
   what is proven vs thin).
8. Test and reproducibility plan.
