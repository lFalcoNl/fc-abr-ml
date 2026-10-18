"""The frozen RC-ABR 5 controller (candidate c2r) and its three comparators, ready to play a trace.

This is the public entry point for using the PREREG5 controller outside the gates. It adds no logic of its own:
every policy is built by the locked PREREG5 code (``ml5.ml_policy`` and ``ml5.comparator_policy``), so what you
run here is exactly what was scored.

    import sys; sys.path[:0] = ["pipeline", "abr_v2/src"]
    from rcabr5_model import load_controller, load_comparator, play
    ml = load_controller(seed=0)                 # one of the 5 training seeds, checkpoint sha256-verified
    ttp = load_comparator("ttp_mpc")             # TTP-MPC with the startup rule, frozen settings
    metrics = play(ml, trace)                    # trace: an abr.data.traces.Trace (e.g. puffer4.load("dev"))

The controller (``abr.policy.rcabr``) has two parts:
- a quantile MLP forecaster of future link capacity (15 quantiles over 1 to 32 s, trained on Puffer TRAIN);
- a chance-constrained MPC over 5 segments. Among the rung plans that do not stall on the 10% quantile curve, it
  plays the first rung of the plan with the highest expected linear QoE.
It fetches the lowest rung until playback starts.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PIPE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPE))
sys.path.insert(0, str(PIPE.parent / "abr_v2" / "src"))

from ml5 import COMPARATORS, FROZEN, N_SEEDS, comparator_policy, ml_policy, seed_spec, verify_candidate5  # noqa: E402

CANDIDATE = PIPE / "candidates5" / "c2r.json"


def load_candidate(path: Path = CANDIDATE) -> dict[str, Any]:
    """The candidate file, with every checkpoint's sha256 checked against it."""
    cand = json.loads(Path(path).read_text())
    verify_candidate5(cand)
    return cand


def load_controller(seed: int = 0, path: Path = CANDIDATE) -> Any:
    """RC-ABR 5 with the forecaster of training seed ``seed`` (0 to 4)."""
    if not 0 <= seed < N_SEEDS:
        raise ValueError(f"seed must be in 0..{N_SEEDS - 1}")
    return ml_policy(seed_spec(load_candidate(path), seed))


def load_comparator(name: str) -> Any:
    """A PREREG5 comparator at its frozen settings: "ttp_mpc", "mpc" (both with the startup rule) or "pensieve_puffer"."""
    if name not in COMPARATORS:
        raise ValueError(f"unknown comparator {name!r}; expected one of {COMPARATORS}")
    return comparator_policy(name, json.loads(FROZEN.read_text())["params"])


def play(policy: Any, trace: Any) -> dict[str, float]:
    """Simulate one session on ``trace`` under the confirmatory physics (v4, abandonment rule A1); return its metrics."""
    from abr.config import Config
    from abr.eval.simulator import simulate
    from p4 import metrics4, sim_config
    policy.reset()
    return metrics4(simulate(policy, trace, Config().ladder, sim_config(True)))
