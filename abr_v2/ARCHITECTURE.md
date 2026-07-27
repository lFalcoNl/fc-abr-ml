# ABR v2 architecture

A ground-up rebuild of the learned adaptive-bitrate (ABR) controller to a professional, testable,
reproducible standard. This document is the design an architect team reviews. Style: no em dash, no en
dash. Companion: `DESIGN_REVIEW.md` (decisions + sign-off), `../_work/audit_rebuild/AUDIT.md` (why),
`../_work/audit_rebuild/QUALITY_BAR.md` (acceptance checklist).

## 1. Problem and honest scope

ABR chooses, once per video segment, which bitrate-ladder rung to fetch, trading picture quality against
rebuffering. Target: a controller that, on honest metrics, is (a) rigorously better than the three
classical baselines (EWMA, BOLA, RobustMPC) in aggregate QoE and rebuffering and on anticipatable-precursor
disruptions, and (b) competitive-or-better versus a trained Pensieve. NOT winning every scenario: on
abrupt, unforeseeable fades there is a proven information ceiling (no causal controller can anticipate a
fade with no precursor), and the project has repeatedly confirmed it. We do not chase or fake it. If the
rebuilt model is not better than v1 on the honest metric, we keep whichever is and say so.

## 2. Design principles

1. **One source of truth per fact.** The causal feature pipeline is defined once (Python) and the browser
   runtime is generated or parity-checked against it. No hand-kept duplicate feature builders.
2. **Model decides, a small certified safety layer constrains.** The learned policy produces the quality
   choice; a small, named, individually-tested safety layer (buffer-reachability style) bounds it. No
   3000-line gate stack, no trace-specific tuning.
3. **Typed contracts at every seam.** Dataclass configs and typed function signatures between modules;
   modules depend on interfaces, not internals.
4. **Everything reproducible and tested.** Seeded, pinned, one-command pipeline; unit + integration tests;
   torch-to-ONNX parity asserted; CI-ready.
5. **Integrity first.** Causal-only features, strict train/eval seed disjointness enforced in code,
   canonical baselines, the cited linear QoE as the reported metric, honest scope disclosed.

## 3. Module layout (src-layout package `abr`)

```
abr_v2/
  pyproject.toml            packaging, deps (pinned), tool config (mypy, ruff, pytest)
  Makefile                  one command per stage + `make all` + `make repro`
  README.md                 install, run each stage, reproduce
  ARCHITECTURE.md           this file
  DESIGN_REVIEW.md          decisions, alternatives, sign-off
  src/abr/
    config.py               typed dataclasses: Seeds, LadderConfig, FeatureConfig, ModelConfig,
                            TrainConfig, PolicyConfig, EvalConfig, Paths; load/validate from YAML
    data/
      ladder.py             the bitrate ladder + segment model (single definition)
      traces.py             typed trace loading; seeded deterministic generation is COMMITTED here
      provenance.py         sha256 manifests, dataset lineage
    features/
      schema.py             declarative causal feature schema (name -> extractor + normalization + unit)
      pipeline.py           the ONE feature pipeline: raw telemetry stream -> normalized window tensor
      codegen_js.py         emit the browser feature builder from schema.py (kills triplication)
    model/
      network.py            the LSTM: context window + attention pool + trunk + heads
                            (actor, stall_risk, predictor). Definition only, no training/policy.
      heads.py              typed head modules; calibrated targets
    policy/
      base.py               Policy protocol: decide(state) -> rung; reset()
      classics.py           thin, canonical EWMA / BOLA / RobustMPC wrappers (for in-repo eval parity)
      safety.py             the small certified safety layer (buffer-reachability bound), each rule tested
      neural.py             NeuralPolicy: model output constrained by safety; regime-aware fallback
    training/
      dataset.py            build the training tensor set from teacher trajectories; seed-disjoint gate
      teacher.py            ONE offline optimal teacher (DP), provenance-recorded
      loop.py               training loop, losses, curriculum, calibration, checkpointing
      select.py             model selection on a validation split AND a survival criterion
    eval/
      metrics.py            the committed linear QoE (mu=R_max, mu=4.3) + survival lens; absolute values
      harness.py            run a roster over (scenario, seed) episodes on one substrate, identical episodes
      stats.py              paired Wilcoxon + BH-FDR (full family) + bootstrap CI + rank-biserial
      report.py             tables (absolute then relative), guarded percentages
    export/
      onnx.py               ONNX export + ASSERTED torch-vs-onnxruntime numeric parity gate
  tests/
    unit/                   features (causality, no-leakage, normalization), model (shapes, forward),
                            policy (safety invariants, regime), metrics (QoE parity), config (validation)
    integration/           tiny end-to-end (few traces, 1 epoch): data -> train -> export -> score
```

Dependency rule: `policy` and `eval` may import `model`, `features`, `config`; `training` imports all core;
nothing imports `training` except the CLI. The feature pipeline is the shared contract for training and
runtime.

## 4. Key interfaces (typed)

- `State` (dataclass): the causal observation at a decision (buffer_s, last_rung, throughput history,
  cross-layer precursors), plus the normalized feature window tensor.
- `Policy` (Protocol): `reset()`, `decide(state: State) -> int` (rung index). Classics, neural, and the
  safety-wrapped neural all implement it, so the harness treats every controller identically.
- `SafetyLayer`: `certify(state) -> set[int]` (rungs whose worst-case buffer trajectory stays above a
  budget under a throughput lower bound); the neural policy chooses within it. Small, pure, tested.
- `Metric`: `score(session) -> QoEBreakdown` with absolute quality, rebuffer seconds, smoothness, at a
  given mu. One implementation, used everywhere.

## 5. Model spec (initial; revisited in DESIGN_REVIEW)

Modern LSTM, causal: input window W x F normalized features; LSTM (hidden H, 2 layers, dropout); temporal
attention pool; shared trunk; three heads: actor (softmax over rungs), stall_risk (per-rung P(stall),
sigmoid, calibrated), predictor (near-future throughput / drop, auxiliary). Actor is the decision; stall
risk feeds the safety layer and an interpretable veto; predictor is an auxiliary representation-shaping
signal. Fewer heads than v1's five (critic and action-value are dropped unless training shows they help,
per the audit's "action-value head trained at 4.6 but distrusted to 0.20" finding). ONNX export with
asserted parity. Parameter budget kept small (about 1M) for a few-ms browser decision.

## 6. Policy design

`NeuralPolicy` = argmax of the actor, constrained to the safety-certified rung set, with a regime-aware
rule: on abundant links take the top certified rung; when the stall-risk head or a precursor fires, the
safety set contracts and the policy steps down. A single conservative fallback (safe rung) on any model or
inference error. No per-trace thresholds. The safety layer is the buffer-reachability certificate distilled
to a handful of tested rules, which is what the audit and the FC-ABR line both point to as the principled
replacement for the 30 hand gates.

## 7. Evaluation protocol (the honest bar)

One browser-in-the-loop substrate. Train/calibrate on {7,42,123,999} only. Evaluate on the full held-out
pool {8,29,47,61,13,37,71,91} = 8 seeds x 10 scenarios = 80 sessions/controller, all controllers on
byte-identical episodes, telemetry tiers labeled, roster = EWMA, BOLA, RobustMPC (blind and +tel as
distinct rows), trained Pensieve (best-of-3, past its convergence gate), the rebuilt neural policy, and
FC-ABR. Metrics: linear QoE at mu=16 (primary) and 4.3 (sensitivity), absolute QoE / bitrate / rebuffer s
/ stall count / smoothness; v9-survival as a separated secondary lens. Stats: paired Wilcoxon + full-family
BH-FDR + bootstrap CI + rank-biserial effect size vs each controller; scenario clustering respected.
Pre-registered; all cells reported regardless of outcome.

## 8. Reproducibility

Pinned deps and one Python version (pyproject + lock). Seeds in one config. A Makefile stage per pipeline
step (`traces -> teacher -> dataset -> train -> export -> eval -> score`) and `make all`; a `make repro`
that reproduces the reported numbers from a clean checkout. The seeded trace generator is committed.
Datasets and models are regenerable from code + seed or carry a sha256 provenance manifest.

## 9. Risks and limitations (stated, not hidden)

- The v1 ablation shows hand-gates carried 98.5% of the result; a clean lean policy may be competitive
  rather than dominant. We measure and report honestly.
- Sim-to-real: browser transport-timing variance loosens any anticipation; the browser is the substrate
  of record precisely because that gap is real.
- Physics ceiling on abrupt, precursor-free fades: no causal controller wins those; scope disclosed.
