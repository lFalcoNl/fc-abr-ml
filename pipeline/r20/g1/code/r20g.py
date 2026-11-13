"""R20g: design fix G1 after browser pilot 2 (DECISIONS.md 2026-11-13 08:09). One off-by-default lever ON TOP of the R20 merged module ``r20.py``
(unchanged; every r20 lever keeps its meaning). An overlay with only r20 keys builds exactly what ``r20.build_controller`` builds for the same keys.

Overlay (``configs/r20g/*.json``, looked up by ``name``): every key of r20 (name, base, under, set, bufw, lowcap, util_alpha, rescue, note) plus

    "g1": {"f": 0.9}                 (optional "apply": false = dry run: everything is computed and counted, the decision is not changed)

* ``g1`` (needs ``bufw``): at decisions where the bufw rule is in force (``BufRisk.a_last`` is not None: playback running, k >= min_k, R19n start
  ramp not in force), the candidate set of the single batch search is filtered. A first rung r is allowed only if
  ``r <= max(r19, c*)``, where
    - ``c*`` = the highest rung whose next-segment size (segment k at that rung, kbit) / goodput <= f x segment duration (-1 if none),
    - goodput = R19n's capacity read (``startup_capacity_k2._capacity``, ``r20.R20Mixin._capacity``): mean of the q50 scenario path (the last
      CONFIGURED quantile path) over its first ``HORIZON_S`` = 6 s, from the same forecast this decision uses (no new estimator),
    - ``r19`` = R19n's scenario-set choice in this decision state: ``planner.choose`` on the same value matrices restricted to the configured
      scenarios (P05/P20/P50) combined with R19n's configured weights, with the same fastSwitch-off values and switch cost. No second search is run:
      the batch values of one path do not depend on the other paths, so these are the rows R19n's own search would produce.
  Disallowed rungs get the value -1e300 in both combined vectors (fastSwitch on and off) before ``planner.choose``; the decision is the best
  allowed plan of the unchanged search. If no rung above ``r19`` passes the test the lever adds nothing above R19n's choice; G1 never removes a rung
  at or below ``r19`` (lowering decisions of the bufw weights are untouched). f = 0.9 is the harness's dash.js abr.bandwidthSafetyFactor.
  Per-session counters (``g1_stats``) and a per-decision record (``g1_log``) are kept for diagnostics only.
"""

from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path
from typing import Any

import numpy as np

from fcabr.risk import weighted_mean
from fcabr.variants import r20 as R20M

VARIANTS = Path(__file__).resolve().parent / "configs" / "r20g"
NEW = {"g1"}
HORIZON_S = 6  # = startup_capacity_k2.HORIZON_S (R19n's capacity read)
BLOCKED = -1.0e300


def _r20_from_dict(d: dict[str, Any], path: Any) -> R20M.R20:
    """Same parsing and checks as r20.load_variant, from a dict."""
    if set(d) - R20M.KEYS:
        raise ValueError(f"{path}: unknown keys {sorted(set(d) - R20M.KEYS)}")
    b, lc, rs = d.get("bufw") or {}, d.get("lowcap") or {}, d.get("rescue") or {}
    if b and set(b) - {"b0", "b1", "w_lo", "w_hi", "min_k", "extra_q"}:
        raise ValueError(f"{path}: unknown bufw keys")
    if lc and (set(lc) != {"gate", "kbps", "form", "price"} or lc["gate"] not in R20M.GATES or lc["form"] not in R20M.FORMS):
        raise ValueError(f"{path}: lowcap needs gate in {R20M.GATES}, kbps, form in {R20M.FORMS}, price")
    if rs and set(rs) != {"t20"}:
        raise ValueError(f"{path}: rescue takes only t20")
    ua = d.get("util_alpha")
    return R20M.R20(str(d["name"]), str(d["base"]), str(d["under"]), tuple(sorted((d.get("set") or {}).items())), tuple(sorted(b.items())),
                    tuple(sorted(lc.items())), None if ua is None else float(ua), tuple(sorted(rs.items())))


def load_variant(path: Path | str) -> R20M.R20:
    d = json.loads(Path(path).read_text())
    g1 = d.get("g1") or {}
    if g1 and (set(g1) - {"f", "apply"} or "f" not in g1):
        raise ValueError(f"{path}: g1 takes f[, apply]")
    if g1 and not d.get("bufw"):
        raise ValueError(f"{path}: g1 needs bufw")
    return _r20_from_dict({k: v for k, v in d.items() if k not in NEW}, path)


def _build_r20(seed: int, v: R20M.R20) -> Any:
    """r20.build_controller's body for an already parsed variant (same code, same order)."""
    from fcabr.variants.named import build_named

    c = build_named(seed, v.under)
    c.cfg = replace(c.cfg, name=v.name)
    if not (v.set or v.bufw or v.lowcap or v.util_alpha is not None or v.rescue):
        return c
    if v.set:
        R20M._apply_set(c, v.name, v.set)
    bufw, lc = dict(v.bufw), dict(v.lowcap)
    if (v.util_alpha is not None or lc) and c.batch is None:
        raise ValueError("util_alpha / lowcap need planner.engine = batch")
    if v.util_alpha is not None:
        m = c.media
        mbps = np.array([sum(row) / (len(row) * m.segment_s) / 1000.0 for row in m.sizes_kbit])
        c.batch.vmaf = c.batch.vmaf + (v.util_alpha * mbps)[None, :]
    if bufw:
        base_cfg = getattr(c, "_cp_risk_base", c.risk.cfg)
        n = len(base_cfg.quantiles) + len(bufw.get("extra_q", ()))
        if len(bufw["w_lo"]) != n or len(bufw["w_hi"]) != n:
            raise ValueError("bufw.w_lo / w_hi need one weight per scenario (configured quantiles, then extra_q)")
        c.risk = R20M.BufRisk(base_cfg, bufw)
    if lc and lc["form"] == "event":
        c.batch.__class__ = type("Event" + type(c.batch).__name__, (R20M.EventBatch, type(c.batch)), {})
    if v.rescue:
        c.abandon = R20M.make_rescue(c.abandon, dict(v.rescue), c)
    c.__class__ = type("R20" + type(c).__name__, (R20M.R20Mixin, type(c)), {})
    c._r20_bufw, c._r20_lc, c.lowcap_on = bool(bufw), lc, False
    if lc and lc["form"] == "per_s":
        c._r20_obj, c._r20_obj_hi = c.batch.obj, replace(c.batch.obj, stall_price=float(lc["price"]))
    c.reset()
    return c


class G1Batch:
    """Batch search that keeps the paths and the value matrices of the current decision (no change to any value)."""

    g1_vals: dict[bool, Any]
    g1_paths: Any

    def values(self, paths_kbps: Any, rtt_ms: float, s: Any, fast_switch: bool = True) -> Any:
        v = super().values(paths_kbps, rtt_ms, s, fast_switch)  # type: ignore[misc]
        self.g1_vals[bool(fast_switch)] = v
        self.g1_paths = paths_kbps
        return v


class G1Risk(R20M.BufRisk):
    """BufRisk whose combine() applies the G1 filter while the bufw rule is in force."""

    g1_ctl: Any
    g1_mask: Any

    def combine(self, values: Any) -> Any:
        w = self.weights()
        out = weighted_mean(values, w)
        if self.a_last is None:
            return out
        if self.g1_mask is None:
            self.g1_mask = self.g1_ctl._g1_decision(w)
        mask = self.g1_mask
        if mask is False:  # dry run
            return out
        return np.where(mask, out, BLOCKED)


class R20gMixin:
    _g1: dict[str, Any]
    g1_stats: dict[str, int]
    g1_log: list[tuple[Any, ...]]

    def reset(self) -> None:
        super().reset()  # type: ignore[misc]
        self.g1_stats = {"decisions": 0, "in_force": 0, "in_force_a_pos": 0, "bind": 0, "bind_a_pos": 0}
        self.g1_log = []
        self._g1_obs = None

    def _g1_decision(self, w: Any) -> Any:
        """Mask of allowed first rungs for this decision (False = dry run), from the value matrices already computed by the search."""
        from fcabr.planner import choose

        b, r = self.batch, self.risk  # type: ignore[attr-defined]
        k, last = self._g1_obs
        j_on, j_off = b.g1_vals.get(True), b.g1_vals.get(False)
        n = r.n_base
        wb = r.base_weights
        cost = None
        if self.switch_table is not None:  # type: ignore[attr-defined]
            cost = self.cfg.planner.switch_cost_per_db * self.switch_table.switch_db(last, k)  # type: ignore[attr-defined]
        r19, _, _ = choose(weighted_mean(j_on[:n], wb), None if j_off is None else weighted_mean(j_off[:n], wb), cost)
        r_unc, _, _ = choose(weighted_mean(j_on, w), None if j_off is None else weighted_mean(j_off, w), cost)
        m = self.media  # type: ignore[attr-defined]
        g = float(np.mean(np.asarray(b.g1_paths[n - 1])[:HORIZON_S]))
        seg = np.asarray(m.size_row(k), float)
        ok = seg / g <= float(self._g1["f"]) * m.segment_s
        c_star = int(np.flatnonzero(ok).max()) if ok.any() else -1
        cap = max(int(r19), c_star)
        mask = np.arange(m.n_rungs) <= cap
        st = self.g1_stats
        st["in_force"] += 1
        bind = bool(r_unc > cap)
        st["bind"] += bind
        if r.a_last > 0.0:
            st["in_force_a_pos"] += 1
            st["bind_a_pos"] += bind
        self.g1_log.append((k, float(r.buffer_s), float(r.a_last), int(r19), c_star, int(r_unc), g))
        return mask if self._g1.get("apply", True) else False

    def decide(self, obs: Any) -> int:
        self._g1_obs = (int(obs.k), int(obs.last_rung))
        self.batch.g1_vals = {}  # type: ignore[attr-defined]
        self.batch.g1_paths = None  # type: ignore[attr-defined]
        self.risk.g1_mask = None  # type: ignore[attr-defined]
        self.g1_stats["decisions"] += 1
        rung = super().decide(obs)  # type: ignore[misc]
        if self.g1_log and self.g1_log[-1][0] == int(obs.k) and len(self.g1_log[-1]) == 7:
            self.g1_log[-1] = self.g1_log[-1] + (int(rung),)
        return rung


def build_controller(seed: int, variant: Path | str):  # noqa: ANN201
    d = json.loads(Path(variant).read_text())
    v = load_variant(variant)
    g1 = dict(d.get("g1") or {})
    c = _build_r20(seed, v)
    if not g1:
        return c
    if c.batch is None or not isinstance(c.risk, R20M.BufRisk):
        raise ValueError("g1 needs planner.engine = batch and bufw")
    c.batch.__class__ = type("G1" + type(c.batch).__name__, (G1Batch, type(c.batch)), {})
    c.batch.g1_vals, c.batch.g1_paths = {}, None
    c.risk.__class__ = G1Risk
    c.risk.g1_ctl, c.risk.g1_mask = c, None
    c.__class__ = type("R20g" + type(c).__name__, (R20gMixin, type(c)), {})
    c._g1 = g1
    c.reset()
    return c
