---
name: training-speed-optimization
description: "Fastest CPU training config for the 5-head LSTM — torch.compile(aot_eager) gives 2.2x, measured."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8cf4f0a4-26ff-45ab-bf24-999445d72253
---

Most-optimized native CPU training config for `ml/train_models.py` (Intel i5-8500B, 6 cores, no GPU), measured 2026-06-13:

**Per-epoch time progression (185,976 train samples):**
- MINIBATCH=256 PPO=4 (old default): 1690 s/epoch
- MINIBATCH=1024 PPO=4: 522 s/epoch
- MINIBATCH=1024 PPO=2: 249 s/epoch
- **MINIBATCH=1024 PPO=2 + `torch.compile(model, backend="aot_eager")`: 112 s/epoch** ← current best

**Key insight:** the 249→112 s drop from aot_eager alone means ~55% of per-epoch time was Python/dispatch overhead (the 2-layer LSTM is called in a tight minibatch loop with many small ops). aot_eager traces the fwd+bwd graph and removes that overhead WITHOUT spawning subprocesses. This is a different axis from thread-parallelism — it does NOT change the ~2.2/6 core utilization (that's intrinsic to small-tensor LSTM matmuls), it removes dispatch cost. So both facts coexist.

**Do NOT use `backend="inductor"`** on this box: it spawns ~5 compile-worker subprocesses that contend for the 6 cores, and LSTM inductor compile is flaky (may fall back to eager, losing the gain). aot_eager is the safe sweet spot.

**CRITICAL torch.compile + ONNX gotcha:** a `torch.compile`-wrapped model CANNOT be ONNX-exported — `torch.onnx.export` uses `torch.jit.trace` internally, which raises `RuntimeError: Detected that you are using FX to torch.jit.trace a dynamo-optimized function`. Training finishes fine but the chain then dies at export ("FATAL: training failed"). FIX (now in train_models.py after best_model.pt load + model.eval()): `model = getattr(model, "_orig_mod", model)` to unwrap before export. The compiled wrapper SHARES parameter tensors with `_orig_mod`, so the loaded best weights are already in the eager module, and the deployed ONNX must come from the eager graph anyway. NOTE: compiled `state_dict()` keys are prefixed `_orig_mod.` — best_model.pt has that prefix.

**Re-export without retraining:** if export fails but best_model.pt + best_metrics.json are fresh (from this run), run train_models.py with **`EPOCHS=0`** — line ~1317 loads best_metrics from disk, `for epoch in range(0)` skips training, then it loads best_model.pt (compile on → prefix matches) → unwrap → ONNX export + deploy. Takes ~1-2 min vs ~56 min full retrain. Then validate: `node scripts/validate_frontend_model_contract.js` + `node scripts/test_feature_parity.mjs`, and launch the binding verdict via `/tmp/post_chain.sh`.

**bf16 autocast on CPU is useless here** — Coffee Lake is AVX2-only (no AVX512_BF16), so bf16 matmuls are emulated/slower. Skip.

Levers NOT worth the restart cost once a run is healthy: MINIBATCH 2048 (marginal, convergence risk), folding the pre-PPO old-logit forward pass into pass 1 (~15s, correctness-risky refactor), HIDDEN 128→96 (quality risk — user requires minimum loss). Quality (policy_rank_acc) trajectory is unaffected by aot_eager. Chain settings: EPOCHS=60 PATIENCE=15 → typically stops ~epoch 35-45 → ~65-85 min training. See [[advanced-ml-is-heuristic-heavy]].
