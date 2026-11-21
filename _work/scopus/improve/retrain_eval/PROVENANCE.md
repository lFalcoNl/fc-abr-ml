# Scopus Ф8 — retrained-model eval image: provenance

Date: 2026-07-21. Scope: Scopus track, phase Ф8. Build an eval image that can run
the Ф8-retrained **54-feature / abr_lstm_v8** model (`47c4876a0cc4d217`) in the
SAME frozen good testbed the campaign used, so the retrain can eventually be scored
head-to-head against the frozen `advanced_full` / `pensieve_trained` / classics.
Nothing here is committed. The Herald article, `paper_artifacts/`,
`backend/heldout_isolated*`, and the frozen campaign results in
`_work/scopus/campaign/results/` were NOT touched.

## 0. TL;DR — approach chosen

**Approach C (build FROM the frozen publication image, overlay only the v8 ML
stack).** Approach A (rebuild from the current tree) was NOT needed: the frozen
player can drive the v8 controller, so the good testbed is preserved.

The task's literal Approach-C recipe ("overlay the guard `advancedPolicy.js` from
`improve/stack/`") could not be followed verbatim, because in this codebase the
54-feature vector is assembled **inside** `advancedPolicy.js` itself (idx 44-53,
`recordPublicationWindowState`), not in a separate `ml.js`/`mlRuntime.js` feature
builder. The `improve/stack/` guard policy is the **v7 / 44-feature** controller,
so overlaying it would have reverted the feature vector to 44 and broken the
54-feat model. Reconciled as follows (mechanically verified, §3):
- the **v8** `advancedPolicy.js` (current tree) is overlaid as the feature builder
  + `advanced_full` controller;
- the `abundantSteadyTop` guard is **ported** into that v8 controller (a faithful
  transplant — every variable it reads exists in v8 with identical semantics),
  not overlaid from the v7 stack.

> NOTE (found during the smoke): in v8, `advanced_full` uses a separate model-foresight
> path that early-returns before the guard, so `advanced_improved` ends up as
> "legacy FIX-gate stack + retrained model + guard", NOT "advanced_full + guard".
> See §3 "v8 architecture finding" and `smoke_findings.md`. This does not affect the
> image build or the model-load verification; it affects how the two arms are compared.

## 1. Images

| Artifact | Value |
|---|---|
| Base image | `adaptivemlstreaming-isolated-runner:latest`, id `01fa487ab9ba` (frozen publication image; same base as the Ф4 ablation, the Ф2/Ф3 campaign and the earlier Ф8 policy-improvement image) |
| Retrain-eval image | `adaptivemlstreaming-retrain-eval-runner:latest`, id `d22174021de2`, built 2026-07-21 `FROM` the frozen image (10 additive `COPY` layers) |
| Retrained model | `47c4876a0cc4d217`, schema `abr_lstm_v8`, 54 features, window 10, objective `qoe_0_100_v9_survival`, git_commit `e62be6c2`, trained 2026-07-21T18:57Z; policy_rank_acc 0.9431, StallAUC 0.9973, DropAUC 0.9998 |
| Scorer | committed `scripts/score_linear_qoe.py :: linear_qoe`, mu_primary = R_max = 16.0, mu_sens = 4.3 (unchanged) |

## 2. Testbed validity — is this the frozen good testbed?

**Yes.** Before building, the frozen image's testbed files were diffed against the
current tree (files extracted from image `01fa487ab9ba`):

| File | frozen vs current | role | kept frozen? |
|---|---|---|---|
| `backend/experiments/qoe.js` | **IDENTICAL** | QoE scorer | yes (inherited) |
| `frontend/public/js/player/abrController.js` | **IDENTICAL** | control loop that calls `decide()` | yes (inherited) |
| trace generator | (inherited, `SKIP_TRACE_GEN=0`) | deterministic per (profile,seed) | yes |
| classical baselines (bola/mpc/throughput) | (inherited) | fair roster | yes |
| `frontend/public/js/player/player.js` | differs (current tree has the 2026-06-25 "symmetric startup fairness fix") | startup bootstrap | **frozen version overlaid** (advanced-only startup + `advanced_improved` allowlist) so startup matches the campaign's `advanced_full` |
| `frontend/public/abr/mlRuntime.js` | differs (featureSize 44→54) | ONNX runtime | v8 overlaid (purely additive: +10 expected feature names) |

Because `abrController.js` (the `decide()` contract) and `qoe.js` are byte-identical
frozen-vs-current, the v8 controller is drop-in for the frozen loop and the metric
is unchanged. The 10 new v8 features (idx 44-53: `deceptive_reconnect_active`,
`loss_at_high_tp`, `obstruction_freq`, `recent_min_throughput_kbps`,
`throughput_cv_long`, `throughput_trend_long_kbps`, `rtt_trend_long_ms`,
`buffer_drain_rate_s`, `time_to_empty_s`, `throughput_burst_ratio`) are all derived
**inside** `advancedPolicy.js` from the trailing throughput/rtt/buffer/loss history
the frozen player already emits — **no new player telemetry field is required**. So
the frozen player drives the v8 controller with no testbed drift. This is the frozen
good testbed, NOT the drifted current tree (Approach A was not needed).

## 3. What differs from the frozen image (the 10 overlaid files)

`Dockerfile.retrain_eval` = `FROM 01fa487ab9ba` + 10 `COPY` layers:

| # | File | source | change |
|---|---|---|---|
| 1 | `ml/shared/feature_schema.json` | current tree (v8) | training-side SOURCE schema v7→v8 so the baked provenance validator matches; read ONLY by the validator/trainer, never by player/traces/qoe → no testbed impact |
| 2 | `frontend/public/models/v1/advanced_lstm.onnx` | current tree | the 54-feat retrained model `47c4876a` (was 44-feat `968f1aa8`) |
| 3 | `…/models/v1/model_metadata.json` | current tree | v8 metadata (feature_order/state_dim=54, onnx_sha256=47c4876a) |
| 4 | `…/models/v1/feature_schema.json` | current tree | browser v8 schema (54 features) |
| 5 | `…/models/v1/normalization.json` | current tree | v8 normalization (54 feature_names) |
| 6 | `frontend/public/abr/mlRuntime.js` | current tree | featureSize 44→54, abr_lstm_v7→v8, +10 expected feature names (additive) |
| 7 | `frontend/public/abr/advancedPolicy.js` | current tree **+ grafted guard** | v8 controller (builds 54-feat vector; native `advanced_full`/`advanced_model_only`) PLUS the ported `abundantSteadyTop` guard for `advanced_improved` |
| 8 | `frontend/public/abr/ml.js` | `improve/stack/` | frozen `ml.js` (byte-identical frozen==current) + `advanced_improved` dispatch → `new AdvancedPolicy("/models/v1/advanced_lstm.onnx","advanced_improved")` + advancedRuntime inclusion (same 420 ms deadline as advanced_full) |
| 9 | `frontend/public/js/player/player.js` | `improve/stack/` | frozen player + `advanced_improved` startup allowlist (held CONSTANT with advanced_full) |
| 10 | `frontend/public/index.html` | `improve/stack/` | frozen index + `<option value="advanced_improved">` |

### Guard port (file #7) — transplant + a v8 ARCHITECTURE finding (read this)
The `abundantSteadyTop` predicate (variant-gated `this.variantName === "advanced_improved"`)
and its three gate releases were transplanted from the v7 `improve/stack` controller
into the v8 controller's FIX-gate stack. Every referenced variable exists in v8 with
identical semantics before the insertion point in `decide()`: `ladder`(1004), `top`(1006),
`buffer`(1009), `output`(1201, `.stallRisk`), `precursorRisk`(1245), `this.smoothTp`,
`this._tpSamples`(init 284, pushed 1709), `capacityCap`(1705),
`reqTop = 5.0 + 4.0*precursorRisk`(2106), `genuineCongestion`(2156). The three released
gates are the v8 analogues of the v7 sites: (1) top-rung sustained-capacity gate
`decision===top && smoothTp<top*1.10 → top2` (v8 ~2209); (2) two-tick up-move sustainedCap
proof (v8 ~2479, the thin-buffer floor stays ACTIVE); (3) cleanDecisiveClimb bypass (~2612).
Six conjunctive conditions gate the release (capacityCap≥top; smoothTp headroom ≥
max(tpCoV,3%); buffer ≥ reqTop+2; genuineCongestion===false; tpCoV<0.10; learned top-rung
stall_risk<0.05, default 1.0=suppress). The graft parses cleanly (`node --check`).

**IMPORTANT v8 architecture finding (discovered during the smoke, not before):** the v8
controller is NOT a single decision path like v7 was. `advanced_full` (and
`advanced_predictive`) route through a NEW **model-foresight anticipatory path**
(line 1337) that has its OWN early `return decision` at **line 1674**, BYPASSING the
entire legacy FIX-gate stack (1690-2600) where the guard is grafted. Consequences:
- `advanced_full` NEVER executes the guard — it is genuinely unaffected (byte-identical),
  but because it returns before the guard, not because `abundantSteadyTop` is false.
- `advanced_improved` does NOT match the `variantName === "advanced_full"` test, so it
  falls through to the **legacy FIX-gate stack** + the guard. So `advanced_improved` is
  **"legacy-controller + retrained model + guard", NOT "advanced_full + guard".** The two
  smoke arms therefore differ in BOTH the base decision path AND the guard — a confound
  that must be stated when reporting (see `smoke_findings.md`). In v7 all variants shared
  one path, so the v7 guard genuinely was "advanced_full + release"; that identity does
  not hold in v8. Empirically (smoke) the legacy-stack+guard arm is the one that realises
  the retrain's easy-tier climb cleanly, while the model-foresight `advanced_full`
  oscillates on the easy tier with the (more aggressive) retrained model.

## 4. Contract check inside the image
`node scripts/validate_frontend_model_contract.js frontend/public/models/v1`, run
inside `d22174021de2`:
```
OK: frontend model contract matches abr_lstm_v8, window=10, features=54
```
(All 7 source-vs-browser checks pass: schema_version, qoe_objective_version, feature
order, normalization feature_names, metadata feature_order, metadata qoe objective,
and state_dim==54.) The eval entrypoint runs this validator at stage 7/8, so it
would otherwise abort the run — file #1 (source schema overlay) is what makes it pass.

## 5. Reproducing
```bash
# build
cd _work/scopus/improve/retrain_eval && DOCKER_BUILDKIT=0 docker build \
    -f Dockerfile.retrain_eval -t adaptivemlstreaming-retrain-eval-runner:latest .
# smoke (seed 8, both ML arms, 4 traces) — SERIAL, isolated output
bash _work/scopus/improve/retrain_eval/run_smoke.sh
```

## 6. Not yet done (campaign follow-ups, out of smoke scope)
- Pensieve (`pensieveTrainedPolicy.js` + `pensieve_actor.onnx`) is NOT in the frozen
  isolated-runner base and is NOT needed for the 2-ML-arm smoke; it must be overlaid
  (from the `pensieve-runner` image / current tree) before a full paired campaign
  that includes the trained-Pensieve column. The four classics ARE inherited.
- The held-out accept/reject gate (`retrain/gate_heldout.sh`) has not been run.
