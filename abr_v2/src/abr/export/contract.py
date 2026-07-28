"""The serve contract: one JSON artifact that fully specifies the model's input and shape.

Train/serve skew in v1 came largely from hand-kept duplicate feature normalization constants. Here the
contract is emitted from the single feature schema (features/schema.py) and the configs, so any runtime
(the browser player, a server) consumes the exact feature order, scales, clip bound, window, ladder, and
architecture the model was trained against. Shipping the ONNX graph plus this contract removes the class of
skew bugs the audit called out.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from abr.config import FeatureConfig, LadderConfig, ModelConfig, PolicyConfig
from abr.features.schema import FEATURE_NAMES, FEATURE_SCALES, N_FEATURES


def feature_contract_dict(
    feature: FeatureConfig | None = None,
    ladder: LadderConfig | None = None,
    model: ModelConfig | None = None,
    policy: PolicyConfig | None = None,
) -> dict[str, Any]:
    """Assemble the full serve contract as a plain dict (JSON-serializable)."""
    feature = feature or FeatureConfig()
    ladder = ladder or LadderConfig()
    model = model or ModelConfig()
    policy = policy or PolicyConfig()
    return {
        "schema_version": 2,
        "features": {
            "names": list(FEATURE_NAMES),
            "scales": list(FEATURE_SCALES),
            "n_features": N_FEATURES,
            "window": feature.window,
            "clip_sigma": feature.clip_sigma,
            "normalization": "clip(raw / scale, -clip_sigma, +clip_sigma)",
        },
        "ladder": {
            "bitrates_kbps": list(ladder.bitrates_kbps),
            "segment_duration_s": ladder.segment_duration_s,
            "buffer_cap_s": ladder.buffer_cap_s,
            "startup_buffer_s": ladder.startup_buffer_s,
        },
        "model": {
            "hidden": model.hidden,
            "lstm_layers": model.lstm_layers,
            "predictor_dims": model.predictor_dims,
            "inputs": ["features"],
            "outputs": ["actor_logits", "stall_risk", "predictor"],
        },
        "safety": {
            "delta": policy.delta,
            "horizon": policy.horizon,
            "tau_s": policy.tau_s,
            "max_up": policy.max_up,
            "stall_veto_threshold": policy.stall_veto_threshold,
        },
        "decision_rule": (
            "compute certified-safe set from (buffer, LCB, rtt); mask actor logits to that set; argmax; "
            "step down while stall_risk[rung] > stall_veto_threshold; cap upward jump to max_up; fall back "
            "to the top certified-safe rung on any error."
        ),
    }


def write_feature_contract(path: str | Path, **cfgs: Any) -> Path:
    """Write the serve contract JSON; return the path."""
    out = Path(path)
    out.write_text(json.dumps(feature_contract_dict(**cfgs), indent=2))
    return out
