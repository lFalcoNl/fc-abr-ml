"""R14 fix candidate "SSIM-bounded planner" (fix_ssim_bounded.md): model code.

RC-ABR 13 (``abr.policy.rcabr13``, in the repository since R13) adds ``ssim_w`` x SSIM_dB and ``ssim_var_w`` x
|dSSIM_dB| to every planned segment of r11c's planner. It is an UNBOUNDED term: R13-ssimobj showed linear QoE falling
below MPC's from weight 10 on, so it was dropped. This module adds the missing bound.

``RCABR14S`` = RC-ABR 13 + a per-decision regret bound ``delta`` (planner value units: Mb/s-segments, the unit of
the linear objective the planner maximises):

    lin[r]  = r11c's linear plan value of fetching rung r now          (``RCABR9._plan``, unchanged)
    comb[r] = the same plan with the SSIM terms                        (``RCABR13._plan``)
    keep    = { r allowed by r11c's filters : lin[r] >= max_allowed lin - delta }
    choice  = argmax_{r in keep} comb[r]

delta = 0 reproduces r11c's choice exactly (up to exact ties); delta = infinity is RC-ABR 13; in between the SSIM
term can only re-rank the rungs the linear objective itself rates within ``delta`` of its best. The bound is on the
planner's own model, so what it buys in realised linear QoE is a frontier measured on development data
(exp_ssim_bounded.py), never assumed. Everything else (forecast, chance filter, stall classifier, stall price, the
no-drain cap on low rungs, the learned abandonment rule) is r11c's: the object is an r11c policy whose class is
switched in place (the pattern of ``rcabr13.upgrade``), so the abandonment rule's reference to it stays valid.

REAL: the class, ``upgrade``, ``build`` (used by every arm of the experiment). STUB: nothing in this file; what is
not done is a browser binding (``realplayer14`` would resolve ``ssimb:...`` names through ``from_name``, see the .md).
No locked file is edited; this file imports the repository, it is not imported by it.
"""
from __future__ import annotations

import sys
import os
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray

MAIN = Path(os.environ.get("FCABR_REPO") or next(q for q in Path(__file__).resolve().parents if (q / "pipeline" / "lock_r13.py").is_file()))
for _p in (str(MAIN / "abr_v2" / "src"), str(MAIN / "pipeline")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from abr.policy.base import State  # noqa: E402
from abr.policy.rcabr9 import RCABR9  # noqa: E402
from abr.policy.rcabr13 import RCABR13  # noqa: E402
from abr.policy.rcabr13 import upgrade as upgrade13  # noqa: E402

INF = float("inf")


class RCABR14S(RCABR13):
    """RC-ABR 13's SSIM-augmented planner restricted to rungs whose linear value is within ``delta`` of the best."""

    def reset(self) -> None:
        super().reset()
        self._diag = {"decisions": 0, "ssim_changed": 0, "bound_binds": 0, "gap_sum": 0.0}

    def diag(self) -> dict[str, float]:
        """Counters of the session just played: decisions made after startup, decisions where the SSIM term changed
        the choice (relative to r11c's linear choice), decisions where the bound overruled the unbounded SSIM choice."""
        return dict(self._diag)

    def _plan(self, step_rates: NDArray[Any], state: State, sizes: NDArray[Any], rtts: list[float]) -> NDArray[Any]:
        comb = RCABR13._plan(self, step_rates, state, sizes, rtts)
        self._comb = comb
        if self._delta is None or (self._ssim_w == 0.0 and self._ssim_var_w == 0.0):
            self._lin = None
        else:
            self._lin = RCABR9._plan(self, step_rates, state, sizes, rtts)      # r11c's linear plan, unchanged
        return comb

    def scores(self, state: State) -> NDArray[Any] | None:
        v = super().scores(state)                      # comb - stall_price x p_stall, -inf where a filter forbids
        if v is None or self._lin is None:
            return v
        ok = np.isfinite(v)
        v_lin = np.where(ok, v - self._comb + self._lin, -np.inf)          # the same filters/prices on the linear plan
        keep = ok & (v_lin >= v_lin.max() - self._delta)
        r_lin, r_unb = int(np.argmax(v_lin)), int(np.argmax(v))
        out = np.where(keep, v, -np.inf)
        r_new = int(np.argmax(out))
        d = self._diag
        d["decisions"] += 1
        d["ssim_changed"] += int(r_new != r_lin)
        d["bound_binds"] += int(r_new != r_unb)
        d["gap_sum"] += float(v_lin.max() - v_lin[r_new])
        return out


def upgrade(pol: Any, ssim_db: list[list[float]], ssim_w: float, ssim_var_w: float, delta: float | None
            ) -> Any:
    """Turn a built r11c policy (an RC-ABR 10) into RC-ABR 14S in place. ``delta`` None / inf: unbounded."""
    upgrade13(pol, ssim_db, ssim_w, ssim_var_w)
    pol.__class__ = RCABR14S
    pol._delta = None if delta is None or delta == INF else float(delta)
    pol._lin = pol._comb = None
    pol._diag = {"decisions": 0, "ssim_changed": 0, "bound_binds": 0, "gap_sum": 0.0}
    pol._name = "rcabr14s"
    return pol


def build(spec: dict[str, Any]) -> Any:
    """A policy from an r11c ML seed spec plus ``spec["ssimb"] = {"w_s", "w_v", "delta"}`` (absent: plain r11c).

    r11c's own builder does everything else (planner nets, stall classifier, learned11 trigger)."""
    import metrics13
    import r11
    s = spec.get("ssimb")
    pol = r11.build({k: v for k, v in spec.items() if k != "ssimb"})
    if s and (s["w_s"] or s["w_v"]):
        upgrade(getattr(pol, "inner", pol), metrics13.table(), float(s["w_s"]), float(s["w_v"]),
                s.get("delta", None))
    return pol


def from_name(name: str) -> dict[str, Any]:
    """``ssimb:<w_s>:<w_v>:<delta|inf>:ml_s<k>`` -> an r11c seed spec carrying ``ssimb`` (the name a ``realplayer14``
    control.py would resolve next to ``<candidate>:ml_s<k>``; development only)."""
    _, ws, wv, de, seed = name.split(":")
    import cand13
    spec = dict(cand13.specs("r11c")[seed])
    spec["ssimb"] = {"w_s": float(ws), "w_v": float(wv), "delta": None if de == "inf" else float(de)}
    return spec


# ------------------------------------------------------------------------------------------------ windows
DATA = MAIN / "datasets" / "puffer"
# development splits only (name -> (window cache, position offset)); trainsel = TRAIN-select, train6 positions 8000+
CACHES = {"rp9": ("windows6_rp9.npz", 0), "trainsel": ("windows6_train6.npz", 8000), "dev6": ("windows6_dev6.npz", 0)}
N_WINDOWS = {"rp9": 3000, "trainsel": 1000, "dev6": 1500}


def have_split(split: str) -> bool:
    return split in CACHES and (DATA / CACHES[split][0]).exists()


def capacity(split: str) -> NDArray[Any]:
    """(windows,) mean trace capacity (kbit/s) of a split's first N_WINDOWS windows, one array read."""
    f, off = CACHES[split]
    z = np.load(DATA / f)
    return np.asarray(z["cap"][off:off + N_WINDOWS[split]], dtype=np.float64).mean(axis=1)


def fast_windows(split: str, positions: list[int]) -> list[Any]:
    """The split's windows as abr Trace objects, exactly ``puffer6.load`` (checked in the dry run) but with the
    arrays read once: ``puffer6.load`` re-reads the compressed cache for every element it indexes (minutes for 1000
    windows). Refuses every split that is not development data."""
    if split not in CACHES:
        raise SystemExit(f"development splits only ({sorted(CACHES)}), not {split!r}")
    from abr.data.traces import Trace, TraceSample
    f, off = CACHES[split]
    z = np.load(DATA / f)
    names, cap, rtt = z["names"], z["cap"], z["rtt"]
    return [Trace(name=str(names[off + i]), seed=0,
                  samples=tuple(TraceSample(bandwidth_kbps=float(b), rtt_ms=float(r), queue_delay_ms=0.0, jitter_ms=0.0,
                                            packet_loss=0.0, cross_traffic=0.0) for b, r in zip(cap[off + i], rtt[off + i])))
            for i in positions]
