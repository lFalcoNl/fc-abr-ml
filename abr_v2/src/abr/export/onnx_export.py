"""ONNX export with a numerical parity gate: the served model must match the trained model.

The audit flagged train/serve skew as a first-order risk. Here the exported ONNX graph is verified against
the eager PyTorch model on random inputs before it is allowed to ship: :func:`assert_parity` fails loudly
if the actor logits or stall-risk outputs diverge beyond a tight tolerance. The browser runtime then loads
this exact graph, and the feature normalization contract (export/contract.py) pins the inputs, so the same
decision is produced offline and in the player.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import numpy.typing as npt
import torch

from abr.model.network import ABRNetwork

F32Array = npt.NDArray[np.float32]

_OUTPUT_NAMES = ["actor_logits", "stall_risk", "predictor"]
_DEFAULT_OPSET = 17


def export_onnx(model: ABRNetwork, path: str | Path, window: int, opset: int = _DEFAULT_OPSET) -> Path:
    """Export ``model`` to ONNX with a dynamic batch axis; return the written path."""
    model = model.eval()
    dummy = torch.zeros(1, window, model.n_features, dtype=torch.float32)
    out = Path(path)
    torch.onnx.export(
        model, (dummy,), str(out),
        input_names=["features"], output_names=_OUTPUT_NAMES,
        dynamic_axes={"features": {0: "batch"}, **{n: {0: "batch"} for n in _OUTPUT_NAMES}},
        opset_version=opset, do_constant_folding=True,
    )
    return out


def parity_max_diff(model: ABRNetwork, path: str | Path, window: int, n_samples: int = 16,
                    seed: int = 0) -> dict[str, float]:
    """Max abs difference between eager and ONNX-runtime outputs over random inputs, per output head."""
    import onnxruntime as ort

    model = model.eval()
    rng = np.random.default_rng(seed)
    x = rng.standard_normal((n_samples, window, model.n_features)).astype(np.float32)
    with torch.no_grad():
        eager = model(torch.from_numpy(x))
    sess = ort.InferenceSession(str(path), providers=["CPUExecutionProvider"])
    ort_out = sess.run(_OUTPUT_NAMES, {"features": x})
    eager_map = {"actor_logits": eager.actor_logits, "stall_risk": eager.stall_risk,
                 "predictor": eager.predictor}
    diffs: dict[str, float] = {}
    for name, arr in zip(_OUTPUT_NAMES, ort_out, strict=True):
        diffs[name] = float(np.max(np.abs(arr - eager_map[name].numpy())))
    return diffs


def assert_parity(model: ABRNetwork, path: str | Path, window: int, tol: float = 1e-4,
                  n_samples: int = 16) -> dict[str, float]:
    """Raise if any head's eager-vs-ONNX max diff exceeds ``tol``; return the per-head diffs on success."""
    diffs = parity_max_diff(model, path, window, n_samples=n_samples)
    bad = {k: v for k, v in diffs.items() if v > tol}
    if bad:
        raise AssertionError(f"ONNX parity failed (tol={tol}): {bad}")
    return diffs
