#!/usr/bin/env python3
import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ML_DIR = ROOT / "ml"
FRONTEND_MODEL_DIR = ROOT / "frontend" / "public" / "models" / "v1"


def load_json(path):
    with open(path, "r") as f:
        return json.load(f)


def fail(message):
    print(f"ERROR: {message}")
    sys.exit(1)


def require(path):
    if not path.exists():
        fail(f"Missing required file: {path}")
    return path


def qoe_version_from_js(path):
    text = path.read_text()
    match = re.search(r"QOE_OBJECTIVE_VERSION\s*=\s*[\"']([^\"']+)", text)
    return match.group(1) if match else None

def numeric_list_close(left, right, tolerance=1e-6):
    if len(left) != len(right):
        return False
    for a, b in zip(left, right):
        try:
            if abs(float(a) - float(b)) > tolerance:
                return False
        except Exception:
            return False
    return True


def main():
    try:
        import numpy as np
    except Exception as exc:
        fail(
            "numpy import failed. Run this inside the ml-tools "
            f"container or install ML dependencies locally: {exc}"
        )

    shared_schema_path = require(ML_DIR / "shared" / "feature_schema.json")
    browser_schema_path = require(FRONTEND_MODEL_DIR / "feature_schema.json")
    normalization_path = require(ML_DIR / "normalization.json")
    browser_normalization_path = require(FRONTEND_MODEL_DIR / "normalization.json")
    metadata_path = require(FRONTEND_MODEL_DIR / "model_metadata.json")
    onnx_path = require(FRONTEND_MODEL_DIR / "advanced_lstm.onnx")

    shared_schema = load_json(shared_schema_path)
    browser_schema = load_json(browser_schema_path)
    normalization = load_json(normalization_path)
    browser_normalization = load_json(browser_normalization_path)
    metadata = load_json(metadata_path)

    if shared_schema != browser_schema:
        fail("Browser feature_schema.json differs from ml/shared/feature_schema.json")

    feature_names = [item["name"] for item in shared_schema["features"]]
    feature_scales = [item["scale"] for item in shared_schema["features"]]
    forbidden_feature_tokens = (
        "scenario",
        "profile",
        "trace",
        "seed",
        "experiment",
        "run_id",
        "wallclock",
        "timestamp"
    )
    memorization_features = [
        name
        for name in feature_names
        if any(token in name.lower() for token in forbidden_feature_tokens)
    ]
    if memorization_features:
        fail(
            "Feature schema contains non-causal memorization features: "
            f"{memorization_features}"
        )

    if normalization.get("feature_names") != feature_names:
        fail("normalization.json feature_names does not match feature_schema order")

    if browser_normalization.get("feature_names") != feature_names:
        fail("browser normalization feature_names does not match feature_schema order")

    if not numeric_list_close(
        list(normalization.get("feature_scale", [])),
        feature_scales
    ):
        fail("normalization.json feature_scale does not match feature_schema scales")

    if not numeric_list_close(
        list(browser_normalization.get("feature_scale", [])),
        feature_scales
    ):
        fail("browser normalization feature_scale does not match feature_schema scales")

    if metadata.get("feature_order") != feature_names:
        fail("model_metadata feature_order does not match feature_schema order")

    if metadata.get("qoe_objective_version") != shared_schema.get("qoe_objective_version"):
        fail("model_metadata QoE objective differs from feature_schema")

    backend_qoe = qoe_version_from_js(ROOT / "backend" / "experiments" / "qoe.js")
    if backend_qoe and backend_qoe != shared_schema.get("qoe_objective_version"):
        fail("backend QoE objective differs from feature_schema")

    dataset_path = ML_DIR / "abr_dataset.npz"
    if dataset_path.exists():
        data = np.load(dataset_path)
        expected_shape = (
            int(shared_schema["window"]),
            len(feature_names)
        )
        if data["states"].shape[1:] != expected_shape:
            fail(f"Dataset states shape {data['states'].shape[1:]} != {expected_shape}")
        if "action_scores" not in data.files:
            fail("Dataset is missing counterfactual action_scores")
        if data["action_scores"].shape[-1] != len(shared_schema["bitrates"]):
            fail("action_scores width does not match bitrate ladder")

    manifest_path = ML_DIR / "dataset_manifest.json"
    if manifest_path.exists():
        manifest = load_json(manifest_path)
        if manifest.get("split_policy") != "grouped_by_trace_profile_and_seed":
            fail("dataset split is not grouped by trace/profile/seed")
        label_definition = manifest.get("label_definition", "").lower()
        if "imitation" not in label_definition or "argmax(action_scores)" not in label_definition:
            fail("dataset manifest does not document counterfactual action-value labels")

    try:
        import onnxruntime as ort
    except Exception as exc:
        fail(f"onnxruntime import failed: {exc}")

    session = ort.InferenceSession(
        str(onnx_path),
        providers=["CPUExecutionProvider"]
    )

    inputs = session.get_inputs()
    if len(inputs) != 1:
        fail(f"Expected one ONNX input, got {len(inputs)}")

    input_shape = inputs[0].shape
    expected_window = int(shared_schema["window"])
    expected_features = len(feature_names)

    if len(input_shape) != 3:
        fail(f"Expected 3D ONNX input, got {input_shape}")

    if input_shape[1] not in (expected_window, "window"):
        fail(f"ONNX window dim {input_shape[1]} != {expected_window}")

    if input_shape[2] != expected_features:
        fail(f"ONNX feature dim {input_shape[2]} != {expected_features}")

    outputs = [item.name for item in session.get_outputs()]
    required_outputs = {
        "actor_probs",
        "value",
        "future_prediction",
        "action_values"
    }
    missing = sorted(required_outputs.difference(outputs))
    if missing:
        fail(f"ONNX outputs missing: {missing}; got {outputs}")

    dummy = np.zeros(
        (1, expected_window, expected_features),
        dtype=np.float32
    )
    result = session.run(None, {inputs[0].name: dummy})
    if result[0].shape != (1, len(shared_schema["bitrates"])):
        fail(f"actor_probs output shape is {result[0].shape}")
    if result[3].shape != (1, len(shared_schema["bitrates"])):
        fail(f"action_values output shape is {result[3].shape}")

    print("OK: ML pipeline contracts are consistent")
    print(f"schema={shared_schema['schema_version']} qoe={shared_schema['qoe_objective_version']}")
    print(f"input_shape={input_shape} outputs={outputs}")


if __name__ == "__main__":
    main()
