"""Simulator v2 (round 7), a wrapper around ladder14; ladder14/ is not edited.

W1 (dash.js 4.7.4 unmodified, initialBufferLevel NaN): playback starts after ONE segment (2.0 s buffered), not 6 s. Chunk 0 is rung 0 for the
service arms (ML, released *) and rung 2 for the native dash.js arms. Everything else (12 s / 30 s buffer targets, stall handling) as ladder14.

  install_v2(): ladder14.install(startup_buffer_s=2.0) (the Config() ladder then has startup_buffer_s 2.0 -> `playing` after segment 1)
                + player_step wrapped so that, while FIRST["rung"] is set, segment 0 is fetched at that rung (the simulator itself forces
                rung 0 at k == 0 for physics v4 without consulting the policy; this overrides it for the dash.js arms only).
  play(arm, w): one window of one arm -> {"m", "m50"}.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
for p in (W3 / "round4", W3 / "round5", W3 / "released_l14", W3 / "round1"):
    sys.path.insert(0, str(p))
import r4common as R4  # noqa: E402

C = R4.C
FIRST: dict[str, int] = {"rung": 0}
DASH_FIRST_RUNG = 2
_D: dict[str, Any] = {}


def install_v2() -> Any:
    import ladder14 as L
    lad = L.install(startup_buffer_s=2.0)
    if "wrapped" not in _D:
        import abr.eval.simulator as SIM
        prev = SIM.player_step

        def player_step(ps: Any, trace: Any, ladder: Any, rung: int, abandon: bool = False) -> Any:
            if FIRST["rung"] and ps.segment_index == 0:
                rung = FIRST["rung"]
            return prev(ps, trace, ladder, rung, abandon)
        SIM.player_step = player_step
        _D["wrapped"] = True
    return lad


def init() -> None:
    C.init()
    install_v2()
    import pilot
    pilot._S.update(r9=C._W["r9"], tcp=C._W["tcp"], pols={})
    _D["pilot"] = pilot
    _D["pols"] = {}


def ml_policy(v: dict[str, Any], seed: int) -> Any:
    spec = v["specs"][f"ml_s{seed}"]
    var = v.get("variant")
    return C.build_ml(spec, var) if not var else R4.build_ml(spec, var)


def play(arm: dict[str, Any], seed: int, w: Any) -> dict[str, Any]:
    """arm: an entry of plan.json arms."""
    from abr.config import Config
    from abr.eval import abandon
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    from p4 import sim_config
    from real_metrics import metrics14
    kind, key = arm["kind"], f"{arm['id']}_s{seed}"
    FIRST["rung"] = DASH_FIRST_RUNG if kind == "dash" else 0
    if kind == "dash":
        return _D["pilot"].play_window(arm["id"], w)
    if kind == "released":
        import released_l14 as RL
        if key not in _D["pols"]:
            _D["pols"][key] = RL.build_released_l14(arm["id"])
        pol, rule = _D["pols"][key]
        return {"m": RL.play_window(pol, rule, w, C._W["tcp"])["m"]}
    if key not in _D["pols"]:
        _D["pols"][key] = ml_policy(arm, seed)
    pol = _D["pols"][key]
    with use(penalized(getattr(pol, "fetch_rule", None) or abandon.fetch_a1, 0.5)):
        s = simulate(pol, w, Config().ladder, sim_config(True))
    return {"m": metrics14(s), "m50": metrics14(s, 50)}


def session(arm: dict[str, Any], seed: int, w: Any) -> Any:
    """Same as play() but returns the Session (for the check)."""
    import abr.eval.simulator as SIM
    box: dict[str, Any] = {}
    orig = SIM.simulate

    def spy(*a: Any, **k: Any) -> Any:
        box["s"] = orig(*a, **k)
        return box["s"]
    SIM.simulate = spy
    try:
        play(arm, seed, w)
    finally:
        SIM.simulate = orig
    return box["s"]
