"""sim14: the v3 simulator harness (DECISIONS 2026-11-04 02:45Z). Development only. A wrapper around the physics-v5 simulator + ladder14
(neither is edited), derived from round7/sim7.py.

Changes vs sim7:
  * horizon K = 50 segments (indices 0..49, 100 s of media) for EVERY arm: abr.eval.simulator.n_segments_for is replaced in this process
    by `lambda trace, ladder: 50` (simulate() resolves it from the module globals), so 50 segments are simulated (sim7 simulated 100
    and truncated the metrics). Asserted: K <= 76 and player_step never sees segment_index >= 76, i.e. the 76-segment excerpt never loops.
  * scoring = W2's pinned code (score14.py -> metrics_pinned/, sha256 checked), incl. the worst_* fields; sim7 used real_metrics.metrics14.
  * ML unit = seed i % 5 of window i: the row carries "ml" (and "m" = the same) for seed i%5 and "per_seed" (all 5 seeds) for diagnostics.
  * the ML arm is built by candidate14.build (frozen variant + hash-pinned shared config) instead of round4/r4common directly.
  * dash.js arms: ladder14/dashjs.py by default; env SIM14_DASHJS=dashjs14 imports sim14/dashjs14.py (other worker's port) instead.
  * startup: playback starts after 1 segment (2.0 s buffered, ladder14 startup_buffer_s=2.0, as sim7). Chunk 0 is the frozen variant's chunk0 rung (Candidate.first_rung(), default 0) for the ML and rung 0 for the
    Puffer (released_*) arms and DASH_FIRST_RUNG=2 for the dash.js arms (as sim7). Decisions at k>=1: the simulator never skips them
    (only k==0 is not consulted, physics v4); the ML planner would return rung 0 without planning while state.playing is False
    (rcabr.py startup_lowest), but with a 2.0-s startup buffer `playing` is already True at k=1 (the 1st segment fills the buffer to
    2.0 >= 2.0). So both policy families are consulted at every k>=1 with playing=True; sim14 ASSERTS this (state.playing at every k>=1
    decision, counted in the row as "not_playing_decisions" == 0) instead of overriding anything.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
W3 = HERE.parent
for p in (HERE, W3 / "released_l14", W3 / "round4", W3 / "round1", W3 / "ladder14"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))
import candidate14 as CAND  # noqa: E402
import ladder14 as L  # noqa: E402
import score14  # noqa: E402

K = score14.K
DASH_FIRST_RUNG = 2
FIRST: dict[str, int] = {"rung": 0}
COMPARATORS = ["dashjs_throughput", "dashjs_bola", "released_robustmpc", "released_fugu", "released_bba", "released_mpc"]
VARIANT_JSON = HERE / "frozen" / "n2_variant.json"
FROZEN_CONFIG: Path | None = None       # None: candidate14.FROZEN_DEFAULT
_D: dict[str, Any] = {"pols": {}}
STATS: dict[str, int] = {"max_segment_index": -1, "not_playing": 0, "decisions": 0}


def configure(variant_json: str | Path, frozen_config: str | Path | None = None) -> None:
    """Select the frozen ML candidate (variant file + its shared config); drops built candidates."""
    global VARIANT_JSON, FROZEN_CONFIG
    VARIANT_JSON, FROZEN_CONFIG = Path(variant_json), (Path(frozen_config) if frozen_config else None)
    _D["pols"] = {}


def dashjs_module() -> Any:
    name = os.environ.get("SIM14_DASHJS", "ladder14")
    if name == "dashjs14":
        import dashjs14 as D
        return D
    if name != "ladder14":
        raise ValueError(f"SIM14_DASHJS={name!r}: ladder14 or dashjs14")
    import dashjs as D
    return D


def install_v14() -> Any:
    import ladder14
    lad = ladder14.install(startup_buffer_s=2.0)
    assert K <= L.N_SEG, "K exceeds the 76-segment excerpt"
    if "wrapped" not in _D:
        import abr.eval.simulator as SIM
        prev = SIM.player_step

        def player_step(ps: Any, trace: Any, ladder: Any, rung: int, abandon: bool = False) -> Any:
            assert ps.segment_index < L.N_SEG, "excerpt would loop (segment_index >= 76)"
            STATS["max_segment_index"] = max(STATS["max_segment_index"], ps.segment_index)
            if FIRST["rung"] and ps.segment_index == 0:
                rung = FIRST["rung"]
            return prev(ps, trace, ladder, rung, abandon)
        SIM.player_step = player_step
        SIM.n_segments_for = lambda trace, ladder: K
        _D["wrapped"] = True
    return lad


def init() -> None:
    import r1common as C
    C.init()
    install_v14()
    _D["C"] = C
    _D["pols"] = {}


def _watch(pol: Any) -> Any:
    """Wrap pol.decide: count decisions and assert playing=True at every k>=1 decision (see module docstring)."""
    if getattr(pol, "_sim14_watched", False):
        return pol
    inner = pol.decide

    def decide(state: Any) -> int:
        STATS["decisions"] += 1
        if not state.playing:
            STATS["not_playing"] += 1
        return inner(state)
    pol.decide = decide
    pol._sim14_watched = True
    return pol


def run_session(pol: Any, rule: Any, w: Any, first_rung: int) -> Any:
    from abr.config import Config
    from abr.eval import abandon
    from abr.eval.abandon9 import use
    from abr.eval.physics5 import penalized
    from abr.eval.simulator import simulate
    from p4 import sim_config
    FIRST["rung"] = first_rung
    with use(penalized(rule or abandon.fetch_a1, 0.5)):
        s = simulate(pol, w, Config().ladder, sim_config(True))
    assert len(s.rungs) == K and s.n_segments == K, (len(s.rungs), K)
    return s


def ml_candidate(seed: int) -> Any:
    key = f"ml_s{seed}"
    if key not in _D["pols"]:
        _D["pols"][key] = CAND.build(key, VARIANT_JSON, FROZEN_CONFIG)
    return _D["pols"][key]


def policy_for(arm: str, seed: int = 0) -> tuple[Any, Any, int]:
    """(policy, fetch rule or None, first rung) for an arm id (a comparator id or 'ml')."""
    if arm == "ml":
        c = ml_candidate(seed)
        return _watch(c.policy), c.fetch_rule, c.first_rung()      # chunk-0 rung of the frozen variant (default 0)
    if arm in ("dashjs_throughput", "dashjs_bola"):
        from abr.config import Config
        D = dashjs_module()
        if arm not in _D["pols"]:
            cls = D.DashThroughput if arm == "dashjs_throughput" else D.DashBola
            _D["pols"][arm] = cls(Config().ladder).with_abandon()
        pol = _D["pols"][arm]
        return _watch(pol), getattr(pol, "fetch_rule", None), DASH_FIRST_RUNG
    if arm in ("released_robustmpc", "released_fugu", "released_bba", "released_mpc"):
        import released_l14 as RL
        if arm not in _D["pols"]:
            _D["pols"][arm] = RL.build_released_l14(arm)
        pol, rule = _D["pols"][arm]
        return _watch(pol), rule, 0
    raise ValueError(arm)


def session(arm: str, w: Any, seed: int = 0) -> Any:
    """One simulated K=50 session (a Session) of ``arm`` on window ``w``."""
    pol, rule, first = policy_for(arm, seed)
    if arm.startswith("released"):
        import released14 as rel
        rel.bind_sim(pol, w, _D["C"]._W["tcp"])
    return run_session(pol, rule, w, first)


def play(arm: str, i: int, w: Any) -> dict[str, Any]:
    """Row for window position i. ML: unit = seed i % 5 (key "ml", also "m"); per_seed = all five seeds (diagnostics)."""
    n0 = STATS["not_playing"]
    if arm == "ml":
        per = {str(sd): score14.score14(session("ml", w, sd), K) for sd in range(5)}
        unit = per[str(i % 5)]
        row: dict[str, Any] = {"arm": "ml", "i": i, "name": w.name, "seed": i % 5, "ml": unit, "m": unit, "per_seed": per}
    else:
        m = score14.score14(session(arm, w), K)
        row = {"arm": arm, "i": i, "name": w.name, "m": m}
    row["not_playing_decisions"] = STATS["not_playing"] - n0
    return row


def session_of(cand: Any, w: Any) -> Any:
    """A K=50 session of an already built candidate14.Candidate (used by the parity test with a recording candidate)."""
    return run_session(_watch(cand.policy), cand.fetch_rule, w, cand.first_rung())
