# Session Handoff Prompt — AdaptiveMLStreaming ABR ML Project

You are the lead ML engineer, ABR researcher, QoE-metric designer, and code owner for
an HLS adaptive-bitrate (ABR) research project. Work autonomously and honestly.
Project root: `/Users/makohon/Desktop/PHD/AdaptiveMLStreaming`

## GOAL
An ML ABR policy must beat classic ABR by choosing the **highest sustainable bitrate that
avoids stalls**. Targets (verified by the benchmark, not assumed):
- Easy traces: stay close to classics (don't lose badly).
- Medium traces: ≥ +30% QoE vs best classic.
- Hard traces: ≥ +50% QoE vs best classic.

## HARD CONSTRAINTS (never violate)
- Work ONLY inside the project root.
- DO NOT fake QoE, hand-edit result JSONs, or weaken baselines to make ML win.
- DO NOT use future/oracle info at runtime (oracle allowed ONLY for training labels).
- Don't hardcode trace names/seeds in runtime logic.
- HLS fatal errors must stay 0; hls_abr_overrides must stay 0.
- You may run only smoke/unit/short tests yourself. Long tests (training, browser
  benchmark) must be given to the user as exact commands. Don't run commands > ~2 min.

## CURRENT STATE (as of handoff)
- **Training is RUNNING in background** (nohup, was PID 37288, log `/tmp/train2.log`).
  Healthy: ~epoch 26/120, ValidLoss ~0.50, PolicyRank ~0.96, ETA ~2.5h on CPU (no GPU/MPS).
  It auto-deploys the best checkpoint to `frontend/public/models/v1/` when done.
- A tracked background verifier (`verify_after_training.sh`) is waiting for training to
  finish, then runs `ml/tests/test_model_inference.py` and prints a verdict.
- Dataset already rebuilt: `ml/abr_dataset.npz` (90,720 samples, leakage-free — trained
  ONLY on `backend/teacher_results`, which use different trace realizations than the eval).

## WHAT WAS DONE (this + prior sessions)
Architecture = learned MPC: LSTM with 5 heads (actor, critic, future-throughput,
action-value, **stall-risk**). Decision = pick highest bitrate whose predicted
P(stall) < buffer-adaptive threshold; fall back to argmax/classic at low buffer.

Key changes:
1. `ml/retrospective_labeler.py` (NEW) — derives OPTIMAL training labels from ground-truth
   `traceBw` via a **buffer-trajectory simulation** (highest rung the buffer can sustain).
   Lifted top-bitrate label share from 1.4% (old heuristic oracle) to ~46-58%.
2. `ml/dataset_builder.py` — uses retrospective labels (USE_RETROSPECTIVE_LABELS=1,
   RETROSPECTIVE_BLEND=0.80) + emits `stall_risk_labels`. (Scope bug fixed.)
3. `ml/train_models.py` — added stall-risk head + **class-balanced BCE**
   (STALL_RISK_POS_WEIGHT=3.0, fixes measured stall-recall 0.61) + ONNX export of stall_risk.
4. `frontend/public/abr/advancedPolicy.js` — stall-risk-gated selection + capacity blend.
5. `frontend/public/abr/mlRuntime.js` — maps ONNX `stall_risk` output to `output.stallRisk`.
6. `frontend/public/js/player/abrController.js` — buffer-flush guards + 3.5s abort cooldown
   (fixed the old 22-71s catastrophic stalls).
7. `backend/experiments/qoe.js` + `ml/shared/qoe.py` — v9 multiplicative-survival QoE
   `100*meanQuality*exp(-8*rebufferRatio)*exp(-0.04*stalls) - switch - fatal`.
   Python and JS per-step QoE verified byte-identical.
8. **Strong baselines wired in**: `mpc` (RobustMPC, Yin'15) + `bola` (BOLA, Spiteri'16,
   enhanced) added to `frontend/public/abr/ml.js`, `frontend/public/index.html` dropdown,
   `scripts/analyze_final_results.js`, `scripts/check_classic_only_gates.js`,
   `backend/experiments/researchRunner.js`. Both verified functional + pure-causal (fair).
9. Tests: `ml/tests/test_scenarios.py` (32 deterministic scenario+specific-second tests,
   all pass), `ml/tests/test_model_inference.py` (held-out ONNX verification).
10. Scripts: `run_pipeline.sh`, `scripts/run_all_tests.sh`, `verify_after_training.sh`.

## CHOSEN BENCHMARK: `ewma_throughput, bola, advanced_full`
Rate-based + buffer-based(BOLA) + ML. Standard ABR taxonomy. BOLA is strong/enhanced,
not a strawman. MPC kept wired for an optional robustness run. DO NOT drop BOLA to make
ML win easier — that's cherry-picking. Whether ML beats BOLA is the empirical question.

## VERIFIED vs UNVERIFIED
- VERIFIED (real, offline): scenario tests 32/32; QoE sanity; Python↔JS QoE identical;
  baselines functional; OLD deployed model on held-out set = policy_acc 0.68, stall_acc
  0.86, recall 0.61 (FAIL), quality 71% of optimal (FAIL — hoarding). New model targets both.
- UNVERIFIED: the actual +30%/+50% targets. ONLY the browser benchmark proves them.
  Offline QoE projections are UNRELIABLE here (closed-loop buffer dynamics dominate) — do
  NOT project benchmark numbers offline; do NOT fabricate result files.

## YOUR NEXT STEPS (in order)
1. Check training: `grep "^Epoch" /tmp/train2.log | tail -1`. If done, confirm deploy:
   `node scripts/validate_frontend_model_contract.js`
2. Verify the new model: `./verify_after_training.sh /tmp/train2.log` (or
   `.venv-ml/bin/python3 ml/tests/test_model_inference.py`). PASS gates especially:
   stall_recall ≥ 0.70 and mean_pred_quality ≥ 0.80*optimal. If FAIL → bump
   STALL_RISK_POS_WEIGHT (e.g. 4-5) and/or RETROSPECTIVE_BLEND (e.g. 0.90), retrain.
3. Run all fast tests: `./scripts/run_all_tests.sh`
4. Give the USER the long benchmark command (RUN LOCALLY — LONG TEST, ~3-4h, needs Docker):
   ```
   DOCKER_API_VERSION=1.50 SKIP_BUILD=1 ARCHIVE_FINAL_RESULTS=1 \
   ALGORITHMS=ewma_throughput,bola,advanced_full \
   NETWORK_PROFILES=stable_wifi_easy,office_wifi_easy,home_evening_mild_congestion,fake_recovery_mobile,lte_5g_handover,train_tunnel_fades,stadium_congestion_collapse,docsis_bufferbloat_upload,competing_video_call,starlink_jitter_dropouts \
   TRACE_SEEDS=7,42,123,999 MAX_ROUNDS=1 EXPERIMENT_DURATION_SEC=120 RUN_DURATION_SEC=0 \
   HEARTBEAT_SECONDS=30 GENERATE_TEACHERS=0 \
   ./scripts/run_research_from_zero.sh 2>&1 | tee /tmp/full.log
   ```
5. After it finishes, generate final results + tables (saves into final_results):
   `node scripts/analyze_final_results.js --recompute-qoe backend/final_results | tee backend/final_results/SUMMARY_REPORT.txt`
6. Report per-difficulty pass/fail HONESTLY. Only claim a target passed if the benchmark
   shows it.

## ENV NOTES
- ML venv: `.venv-ml/bin/python3`. onnxruntime 1.18.1 available. No GPU/MPS (CPU only).
- Docker often down: `open -a Docker`, poll `docker info`. Prebuilt image
  `adaptivemlstreaming-adaptive-ml-runner:latest`; compose mounts `./frontend/public` and
  `./backend/experiments/qoe.js` so SKIP_BUILD=1 tests current frontend code live.
  (NOTE: `backend/experiments/researchRunner.js` is NOT mounted — its edits need a rebuild,
  but they're non-critical to playback/saving.)
- Non-Docker validators: `node scripts/validate_qoe_sanity.js`,
  `node scripts/validate_frontend_model_contract.js`.

## KNOWN RISKS / OPEN QUESTIONS
1. Targets may be hard vs strong baselines (esp. MPC). Beating EWMA is easy; beating
   BOLA/MPC is the real bar. Report honestly; don't over-claim.
2. Safety layer could over-suppress → ML mid-bitrate, misses +30%. Fix by loosening the
   stall-risk threshold on held-out traces (in advancedPolicy.js) — NOT by changing the metric.
3. Heuristic-vs-ML: advancedPolicy.js has a large gate system. RUN THE ABLATION
   (advanced_basic/telemetry/action_value vs advanced_full) to prove the LSTM contributes.
4. % targets are fragile on hard traces when both algos near 0 — also report absolute QoE
   and stall-seconds.

Start by reading this file and checking training status. Continue the work toward verified,
honest, reproducible results.
