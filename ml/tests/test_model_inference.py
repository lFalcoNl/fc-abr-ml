"""
Trained-model inference test (held-out validation set)
======================================================
Verifies the DEPLOYED ONNX model actually learned QoE-aware, risk-aware
decisions — not just that the labels were correct.  Uses the real engineered
44-feature windows from abr_dataset.npz on the held-out validation split
(valid_idx = (profile,seed) groups the model never trained on), so:
  • features are exactly what the model consumes at runtime (no re-implementation),
  • the split is leakage-free (group-held-out by dataset_builder).

Metrics:
  policy_accuracy        argmax(probs) == optimal label (argmax action_scores)
  stall_risk_accuracy    (stall_risk_pred > 0.5) == true stall_risk label
  stall_recall           of rungs that WOULD stall, how many the model flags
                         (recall on the positive class — the safety-critical one)
  safety_violation_rate  model's stall-risk-gated pick lands on a rung whose
                         TRUE label is "would stall" while a safe rung existed
  mean_pred_quality      mean perceptual quality of the model's gated pick
  mean_opt_quality       mean perceptual quality of the optimal label

Run:  .venv-ml/bin/python3 ml/tests/test_model_inference.py
Exit 0 = all gates pass.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ML_DIR = os.path.dirname(HERE)
sys.path.insert(0, ML_DIR)
os.chdir(ML_DIR)

import numpy as np

try:
    import onnxruntime as ort
except ImportError:
    print("onnxruntime not installed; skipping model inference test")
    sys.exit(0)

# 8-rung 144p->4K ladder. QUALITY mirrors qoe.js bitrateQualityScore over the
# MIN=200 / MAX=16000 range (logQuality*0.55 + linearQuality**0.85*0.45).
BITRATES = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]
QUALITY = {
    200: 0.087, 400: 0.148, 800: 0.229, 1500: 0.322,
    3000: 0.450, 6000: 0.622, 10000: 0.792, 16000: 1.0,
}

MODEL_CANDIDATES = [
    "../frontend/public/models/v1/advanced_lstm.onnx",
    "advanced_lstm.onnx",
]
DATASET = "abr_dataset.npz"

# buffer-adaptive stall-risk threshold — MUST mirror advancedPolicy.js selection.
# We approximate the runtime buffer with the (de-normalized) buffer feature.
IDX_BUFFER = 1
BUFFER_SCALE = 8.0  # feature_schema buffer_s scale


def stall_threshold(buffer_s):
    if buffer_s < 1.5:
        return 0.04
    if buffer_s < 3.0:
        return 0.10
    if buffer_s < 5.0:
        return 0.18
    return 0.28


def gated_pick(probs_row, stall_row, buffer_s):
    """Replicate advancedPolicy.js: highest rung with stall_risk < threshold;
    fall back to argmax(probs) when stall head unavailable."""
    if stall_row is None:
        return int(np.argmax(probs_row))
    th = stall_threshold(buffer_s)
    pick = 0
    for i in range(len(BITRATES) - 1, -1, -1):
        if stall_row[i] < th:
            pick = i
            break
    return pick


def main():
    model_path = next((m for m in MODEL_CANDIDATES if os.path.exists(m)), None)
    if model_path is None:
        print("No ONNX model found; run training first.")
        sys.exit(0)
    if not os.path.exists(DATASET):
        print("No abr_dataset.npz; run dataset_builder first.")
        sys.exit(0)

    d = np.load(DATASET, allow_pickle=True)
    states = d["states"]
    valid_idx = d["valid_idx"]
    action_scores = d["action_scores"]
    has_stall = "stall_risk_labels" in d.files
    stall_labels = d["stall_risk_labels"] if has_stall else None

    vs = states[valid_idx].astype(np.float32)
    v_scores = action_scores[valid_idx]
    v_stall = stall_labels[valid_idx] if has_stall else None
    n = len(vs)
    print(f"Model: {model_path}")
    print(f"Held-out validation samples: {n}")

    sess = ort.InferenceSession(model_path, providers=["CPUExecutionProvider"])
    out_names = [o.name for o in sess.get_outputs()]

    # batch inference
    probs_all, stall_all = [], []
    B = 2048
    for i in range(0, n, B):
        chunk = vs[i:i + B]
        outs = sess.run(None, {"input": chunk})
        res = dict(zip(out_names, outs))
        probs_all.append(res["actor_probs"])
        if "stall_risk" in res:
            stall_all.append(res["stall_risk"])
    probs = np.concatenate(probs_all, axis=0)
    stall = np.concatenate(stall_all, axis=0) if stall_all else None

    # optimal label = argmax(action_scores)
    opt = v_scores.argmax(axis=1)

    # ── policy accuracy ──────────────────────────────────────────────────────
    pol_pred = probs.argmax(axis=1)
    policy_acc = float((pol_pred == opt).mean())

    # ── stall-risk head quality ──────────────────────────────────────────────
    if stall is not None and v_stall is not None:
        pred_bin = (stall > 0.5).astype(np.float32)
        stall_acc = float((pred_bin == v_stall).mean())
        pos = v_stall == 1.0
        stall_recall = float((pred_bin[pos] == 1.0).mean()) if pos.any() else 1.0
        neg = v_stall == 0.0
        stall_fpr = float((pred_bin[neg] == 1.0).mean()) if neg.any() else 0.0
    else:
        stall_acc = stall_recall = stall_fpr = float("nan")

    # ── safety + quality of the gated decision (the real runtime decision) ────
    buffers = vs[:, -1, IDX_BUFFER] * BUFFER_SCALE  # last tick of window, de-normalized
    picks = np.array([
        gated_pick(probs[i], stall[i] if stall is not None else None, buffers[i])
        for i in range(n)
    ])
    # safety violation: picked a rung whose TRUE label says it would stall,
    # while a strictly safer (lower, non-stalling) rung existed.
    violations = 0
    if v_stall is not None:
        for i in range(n):
            p = picks[i]
            if v_stall[i, p] == 1.0:
                safer_exists = any(v_stall[i, j] == 0.0 for j in range(p))
                if safer_exists:
                    violations += 1
    safety_violation_rate = violations / max(n, 1)

    mean_pred_q = float(np.mean([QUALITY[BITRATES[p]] for p in picks]))
    mean_opt_q = float(np.mean([QUALITY[BITRATES[o]] for o in opt]))

    # ── report ───────────────────────────────────────────────────────────────
    print("\n--- Trained-model held-out metrics ---")
    print(f"  policy_accuracy        {policy_acc:.3f}   (argmax == optimal label)")
    print(f"  stall_risk_accuracy    {stall_acc:.3f}")
    print(f"  stall_recall (catch)   {stall_recall:.3f}   (of would-stall rungs flagged)")
    print(f"  stall_false_pos_rate   {stall_fpr:.3f}   (safe rungs wrongly flagged)")
    print(f"  safety_violation_rate  {safety_violation_rate:.4f}   (picked unsafe when safe existed)")
    print(f"  mean_pred_quality      {mean_pred_q:.3f}   vs optimal {mean_opt_q:.3f} "
          f"({mean_pred_q/max(mean_opt_q,1e-9)*100:.0f}% of optimal)")

    # ── gates (engineering thresholds; documented reasoning) ─────────────────
    # These verify the model is usable, not that the benchmark passes (only the
    # browser run proves that).  Thresholds chosen to catch a broken model.
    gates = []
    gates.append(("policy_accuracy >= 0.55", policy_acc >= 0.55))
    if not np.isnan(stall_recall):
        gates.append(("stall_recall >= 0.70 (catches most stalls)", stall_recall >= 0.70))
        gates.append(("stall_false_pos_rate <= 0.35 (not over-conservative)", stall_fpr <= 0.35))
    gates.append(("safety_violation_rate <= 0.05", safety_violation_rate <= 0.05))
    gates.append(("mean_pred_quality >= 0.80*optimal (not hoarding)",
                  mean_pred_q >= 0.80 * mean_opt_q))

    print("\n--- Gates ---")
    failed = 0
    for name, ok in gates:
        print(f"  {'✅' if ok else '❌'} {name}")
        failed += (0 if ok else 1)
    print(f"\nRESULT: {len(gates)-failed}/{len(gates)} gates passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
