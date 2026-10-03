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
            # Real per-segment sizes in kbit, indexed by rung then segment. Two of the
            # 34 model inputs are the next segment's size and how much heavier it is
            # than nominal, and under VBR neither is derivable from the bitrate: the
            # player has to be told the manifest the simulator trained against, or it
            # feeds the model zeros for both and the trained meaning is lost. Empty
            # when the manifest is absent, which is the nominal-CBR case where both
            # inputs carry no information anyway.
            "real_sizes_kbit": [list(row) for row in (ladder.real_sizes or ())],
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
            # validation-selected per checkpoint, like delta and the veto; the browser
            # read a hardcoded 50 before this, so a selected value never reached it
            "resid_window": policy.resid_window,
            # Whether delta is spent over the whole horizon, and the per-step level the
            # bound is therefore calibrated at. The player MUST conformalize at
            # step_delta, not at delta: calibrating the browser bound at the horizon
            # budget while the simulator used the corrected level would make the two
            # substrates run different certificates, which is the same class of defect
            # as the resid_window gap above.
            "horizon_budget": policy.horizon_budget,
            "step_delta": policy.step_delta,
            # Where the classical bound comes from. Under "own" the player must maintain the
            # same conformal bound the simulator does, from its own measured throughputs,
            # with these window sizes; under "sim" it has nothing to read and degrades to a
            # flat discount of the last measurement.
            "bound_mode": policy.bound_mode,
            # consult the model on the first decision, from the all-zero window
            "cold_start_model": policy.cold_start_model,
            "bound_delta": policy.bound_delta,
            "classical_lcb": {"tp_window": 10, "calib_window": 50,
                              "predictor": "harmonic mean of the last tp_window throughputs",
                              "margin": "split-conformal (1 - bound_delta) quantile of over-prediction residuals"},
        },
        "decision_rule": (
            "compute certified-safe set from (buffer, LCB, rtt); mask actor logits to that set; argmax; "
            "step down while stall_risk[rung] > stall_veto_threshold; cap upward jump to max_up; fall back "
            "to the top certified-safe rung on any error."
        ),
    }


def write_feature_contract(
    path: str | Path,
    checkpoint_meta: dict[str, Any] | None = None,
    **cfgs: Any,
) -> Path:
    """Write the serve contract JSON; return the path.

    ``checkpoint_meta`` (the trained model's meta block) OVERRIDES the config defaults for the
    safety parameters that validation selects per checkpoint (delta, max_up, stall veto). Without
    this the contract advertises config defaults while the deployed policy runs the val-selected
    values, which is precisely the train/serve skew the contract exists to prevent: the deployed
    v2.2 checkpoint carries veto 0.95 and max_up 4 where the config defaults are 0.22 and 3.
    """
    if checkpoint_meta:
        # Build the deployed policy FIRST and derive every field from it. Patching selected
        # values into the finished payload left derived fields such as step_delta computed
        # from the config default, so a checkpoint with a non-default delta would ship a
        # contract that disagreed with itself.
        from abr.config import SELECTED_KNOBS, policy_from_meta
        cfgs = dict(cfgs)
        cfgs["policy"] = policy_from_meta(cfgs.get("policy") or PolicyConfig(), checkpoint_meta)
    payload = feature_contract_dict(**cfgs)
    if checkpoint_meta:
        payload["safety"]["source"] = (
            "every validation-selected knob (" + ", ".join(k for k, _ in SELECTED_KNOBS)
            + ") taken from the checkpoint meta; remaining fields from the run config")
    out = Path(path)
    out.write_text(json.dumps(payload, indent=2))
    return out
