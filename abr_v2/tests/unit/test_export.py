"""Export tests: ONNX numerical parity gate + serve-contract completeness."""

from __future__ import annotations

import json

from abr.config import FeatureConfig, LadderConfig, ModelConfig
from abr.export.contract import feature_contract_dict, write_feature_contract
from abr.export.onnx_export import assert_parity, export_onnx, parity_max_diff
from abr.features.schema import FEATURE_NAMES, FEATURE_SCALES, N_FEATURES
from abr.model.network import ABRNetwork

_LAD = LadderConfig()


def test_onnx_export_matches_eager_within_tolerance(tmp_path) -> None:
    net = ABRNetwork(ModelConfig(hidden=64, lstm_layers=1, trunk_mid=96), N_FEATURES, _LAD.n_rungs)
    window = FeatureConfig().window
    path = export_onnx(net, tmp_path / "abr.onnx", window)
    assert path.exists()
    diffs = assert_parity(net, path, window, tol=1e-4)  # raises on skew
    assert all(v <= 1e-4 for v in diffs.values())


def test_parity_reports_all_three_heads(tmp_path) -> None:
    net = ABRNetwork(ModelConfig(hidden=48, lstm_layers=1, trunk_mid=64), N_FEATURES, _LAD.n_rungs)
    window = FeatureConfig().window
    export_onnx(net, tmp_path / "m.onnx", window)
    diffs = parity_max_diff(net, tmp_path / "m.onnx", window, n_samples=8)
    assert set(diffs) == {"actor_logits", "stall_risk", "predictor"}


def test_dynamic_batch_axis_allows_any_batch(tmp_path) -> None:
    import numpy as np
    import onnxruntime as ort

    net = ABRNetwork(ModelConfig(hidden=48, lstm_layers=1, trunk_mid=64), N_FEATURES, _LAD.n_rungs)
    window = FeatureConfig().window
    export_onnx(net, tmp_path / "d.onnx", window)
    sess = ort.InferenceSession(str(tmp_path / "d.onnx"), providers=["CPUExecutionProvider"])
    for batch in (1, 5, 32):
        x = np.zeros((batch, window, N_FEATURES), dtype=np.float32)
        out = sess.run(["actor_logits"], {"features": x})
        assert out[0].shape == (batch, _LAD.n_rungs)


# --------------------------- serve contract --------------------------- #

def test_contract_pins_feature_names_scales_and_count() -> None:
    c = feature_contract_dict()
    assert c["features"]["names"] == list(FEATURE_NAMES)
    assert c["features"]["scales"] == list(FEATURE_SCALES)
    assert c["features"]["n_features"] == N_FEATURES
    assert len(c["features"]["names"]) == len(c["features"]["scales"]) == N_FEATURES


def test_contract_carries_ladder_model_and_safety() -> None:
    c = feature_contract_dict()
    assert c["ladder"]["bitrates_kbps"] == list(_LAD.bitrates_kbps)
    assert c["model"]["outputs"] == ["actor_logits", "stall_risk", "predictor"]
    assert "delta" in c["safety"] and "horizon" in c["safety"]
    assert "certified-safe" in c["decision_rule"]


def test_write_contract_is_valid_json(tmp_path) -> None:
    p = write_feature_contract(tmp_path / "contract.json")
    loaded = json.loads(p.read_text())
    assert loaded["schema_version"] == 2
    assert loaded["features"]["normalization"].startswith("clip(")


def test_contract_carries_every_validation_selected_knob() -> None:
    """A knob chosen on validation must reach the player, or selection is theatre.

    delta, max_up and the stall veto were in the contract; the residual window was
    not, and the browser used a hardcoded 50. That is the serve-contract skew this
    contract exists to prevent: a value the validation sweep picks per checkpoint
    that the deployed player never sees.
    """
    from dataclasses import replace

    from abr.config import Config
    from abr.export.contract import feature_contract_dict

    cfg = Config()
    pol = replace(cfg.policy, resid_window=11, max_up=2, delta=0.3,
                  stall_veto_threshold=0.42)
    c = feature_contract_dict(ladder=cfg.ladder, policy=pol, feature=cfg.features,
                              model=cfg.model)
    safety = c["safety"]
    for key, want in (("resid_window", 11), ("max_up", 2), ("delta", 0.3),
                      ("stall_veto_threshold", 0.42)):
        assert safety[key] == want, f"{key} did not reach the contract"
