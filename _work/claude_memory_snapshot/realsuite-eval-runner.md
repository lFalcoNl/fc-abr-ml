# Real held-out suite eval runner + model-only ablation (Jun25)

## Trace resolution (the load-bearing fact)
`backend/experiments/researchRunner.js::loadTrace(profile, seed)` resolves a trace as:
    ${TRACES_ROOT}/<profile>/<profile>_seed<seed>.json
(TRACES_ROOT env, default `backend/experiments/traces/generated`). It writes results to
`CONFIG.FINAL_RESULTS_DIR` = container `/app/backend/final_results`. The headless eval path is
Dockerfile CMD = `scripts/docker_test_entrypoint.sh` (NOT docker_research_entrypoint.sh); it honors
SKIP_TRACE_GEN=1 (skip synthetic generator) and passes ALGORITHMS/NETWORK_PROFILES/TRACE_SEEDS/
MAX_ROUNDS straight to researchRunner.

## Trace schema: heldout_suite == generated (per-tick identical)
Both are schema_version 3, top keys `{type,seed,duration,metadata,data}`, and each `data[]` tick =
`{t,bw,bandwidth,latency,rtt,jitter,packet_loss,queue_delay,cross_traffic,phase,serverCpuLoad,
serverRamLoad,cpu_load,ram_load}`. Heldout = 180 ticks, generated = 120. So the 9 REAL traces in
`backend/experiments/traces/heldout_suite/` (flat files, no seed suffix) are drop-in: just stage them
into the `<profile>/<profile>_seed<seed>.json` layout.

## QoE: v9 survival is NATIVE in summary; linear is post-hoc
- `summary.qoe_0_100_v9_survival` (== mean_qoe == session_qoe) written by qoe.js summarizeQoE,
  `qoe_objective_version = qoe_0_100_v9_survival`.
- LINEAR QoE (Yin/Pensieve) is NOT inline — it is computed from each result's `results[]`
  (per-tick target_bitrate) + `summary.stall_seconds` by `scripts/score_linear_qoe.py`
  (mu_primary=R_max=16, mu_sens=4.3). Existing heldout results "carry" linear the same way: derived,
  not stored. So any new runner just needs to emit the same result-JSON shape.

## scripts/run_realsuite_eval.sh (NEW)
Stages the 9 real traces into `backend/experiments/traces/realsuite_staged/<profile>/...` (one
profile == one real trace basename, seed=RS_SEED default 1), then drives docker-compose.yml's
adaptive-ml-runner with SKIP_TRACE_GEN=1, TRAIN_AFTER=0, GENERATE_TEACHERS=0,
TRACES_ROOT=/app/backend/experiments/traces/realsuite_staged. A generated compose OVERRIDE file
redirects ONLY the final_results mount to `backend/realsuite_results` (same trick as
docker-compose.isolated.yml ISO_OUT), so final_results is untouched. After the run it auto-runs
score_linear_qoe.py -> `backend/realsuite_results/linear_qoe.json`. ROOT derived from script location.
Env: RS_ALGOS (default fair 7: ewma_throughput,bola,robust_mpc,pensieve,bola_enhanced,robust_mpc_tel,
advanced_full), RS_ROUNDS (1), RS_TRACES (default all 9), RS_SEED (1), SKIP_BUILD (1).
- Smoke OK Jun25: `RS_TRACES=heldout_4glte_easy1_easy RS_ALGOS=advanced_full RS_ROUNDS=1
  EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=90 SKIP_BUILD=1 bash scripts/run_realsuite_eval.sh`
  -> R1_advanced_full_heldout_4glte_easy1_easy_seed1.json (99 samples), v9 survival 37.35,
  linear 1.62 Mb/s @ both mu, 0 stalls, trace_metadata.real_world=True. Prebuilt image
  `adaptivemlstreaming-adaptive-ml-runner:latest` (5.65GB) reused via SKIP_BUILD=1; frontend/public +
  experiment JS are mounted so current code runs without rebuild.

## advanced_model_only ablation (NEW, clean env-flag bypass — DONE, not "needs surgery")
decide() in frontend/public/abr/advancedPolicy.js computes `decision = modelTarget(...)` at ~line 1255
(modelTarget = argmax of 0.80*actorProb+0.20*actionValue + the model's OWN trained stall-risk veto +
switch hysteresis + startup guard), then ~lines 1273-2374 are the ~30 hand-tuned FIX gates mutating it,
ending `this._lastFinalTgt = decision; return decision`. Added: right after modelTarget (before FIX
block), if `this.variantName === "advanced_model_only"` update lastDecision/_lastFinalTgt and RETURN —
bypassing the whole FIX stack. Same baked ONNX as advanced_full (so it isolates the post-model
heuristics only). Wired in ml.js (case + both advancedRuntime predicate lists) and index.html (option).
Caveat: docker_test_entrypoint.sh contract-validation `case` glob does NOT list advanced_model_only,
so running it ALONE skips the model-contract pre-check (harmless; same ONNX as advanced_full).
Select via RS_ALGOS=advanced_model_only or add to the roster.
