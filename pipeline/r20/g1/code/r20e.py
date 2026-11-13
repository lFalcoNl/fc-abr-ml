"""R20e: second simulator development round (2026-11-13). Off-by-default levers ON TOP of the R20 merged module ``r20.py`` (unchanged; every r20 lever
keeps its meaning). An overlay with only r20 keys builds exactly what ``r20.build_controller`` builds for the same keys.

Overlay (``configs/r20e/*.json``, looked up by ``name``): every key of r20 (name, base, under, set, bufw, lowcap, util_alpha, rescue, note) plus

    "idle":  {"b": 9.0, "alpha": 1.0, "min_k": 3, "b_off": 5.0, "cap_s": 1.0}
    "ramp1": {"f": 1.5, "r_max": 5}

* ``idle`` (use of an idle, nearly full buffer for the top rungs): at decisions with playback running, k >= min_k and buffer_s >= b, the batch search's
  utility table is VMAF + alpha x (mean rung bitrate, Mbit/s) for this decision (the same table as r20's ``util_alpha``, but only in this state);
  at every other decision the table is the unchanged VMAF table. Optional ``b_off`` (< b; added 2026-11-12 after setting e_i1): hysteresis, once on
  the lever stays on while buffer_s >= b_off (playback running, k >= min_k) and switches off below it; it switches on again only at buffer_s >= b.
  Without ``b_off`` the rule is the stateless one above (bit-identical to the first version of this module). Optional ``cap_s`` (added 2026-11-13
  after setting e_i1h): when the lever is on, the bonus is given only to rungs whose mean bitrate <= cap_s x the forecaster's capacity level
  (``forecaster.session_features``: median of the last 8 transfer goodputs, floored; the r20 lowcap ``level8`` read); without it, unchanged. The player waits at 12 s of buffer below the top rung (30 s at the top rung), so
  at b = 9 s the lever acts only when the buffer is close to the point where the link would go idle.
* ``ramp1`` (start ramp at k = 1): at decision k = 1 (segment 1), if the transfer-phase rate of segment 0, size_kbit / (time_s - rtt_ms / 1000),
  exceeds f x (top rung mean bitrate), the decision uses the R19n fast-ramp settings (the start-ramp weights and the first-step switch-cost multiplier
  of the ``under`` overlay, r19n: weights [0.2, 0.3, 0.5], multiplier 0). R19n itself first evaluates its flag at k = 2. The rate excludes the time to
  first byte, so a cold connection in the browser (handshake inside the first byte time) does not lower it; this is an assumption to check in the
  browser smoke, not a measured property. Segment 0 and start-up are untouched. Optional ``r_max`` (added 2026-11-13 after setting e_r1): when the
  fast-ramp settings are used at k = 1, the search's utility of segment 1 at rungs above r_max is lowered by 1e6 for this decision only, so the k = 1
  choice is at most r_max (later decisions may still replace segment 1 with a higher rung); without it, unchanged.
"""

from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path
from typing import Any

import numpy as np

from fcabr.variants import r20 as R20M

VARIANTS = Path(__file__).resolve().parent / "configs" / "r20e"
NEW = {"idle", "ramp1"}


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
    idle, r1 = d.get("idle") or {}, d.get("ramp1") or {}
    if idle and (set(idle) - {"b", "alpha", "min_k", "b_off", "cap_s"} or not {"b", "alpha"} <= set(idle)):
        raise ValueError(f"{path}: idle takes b, alpha[, min_k]")
    if r1 and (set(r1) - {"f", "r_max"} or "f" not in r1):
        raise ValueError(f"{path}: ramp1 takes f[, r_max]")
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


class R20eMixin:
    _e_idle: dict[str, Any]
    _e_r1: dict[str, Any]
    idle_on: bool
    ramp1_on: bool

    def reset(self) -> None:
        super().reset()  # type: ignore[misc]
        self.idle_on, self.ramp1_on = False, False

    def _e_vmaf_capped(self, obs: Any) -> Any:
        """idle.cap_s: bonus only for rungs whose mean bitrate <= cap_s x capacity level (forecaster.session_features level, as r20 lowcap level8)."""
        from fcabr.forecaster import session_features
        from fcabr.state import History

        hh = self.history  # type: ignore[attr-defined]
        h = History()
        for sz, tm, rt, gp in zip(hh.sizes_kbit, hh.times_s, hh.rtts_ms, hh.goodputs_kbps):
            h.add(type(obs.last)(sz, tm, rt, gp))
        h.add(obs.last)
        level = float(session_features(h)[1])
        mask = tuple(bool(x) for x in (self._e_mbps * 1000.0 <= float(self._e_idle["cap_s"]) * level))
        t = self._e_cap_cache.get(mask)
        if t is None:
            t = self._e_cap_cache[mask] = self._e_vmaf_base + (float(self._e_idle["alpha"]) * self._e_mbps * np.asarray(mask, float))[None, :]
        return t

    def decide(self, obs: Any) -> int:
        idle = self._e_idle
        if idle:
            thr = float(idle["b"])
            if "b_off" in idle and self.idle_on:
                thr = float(idle["b_off"])
            on = self.idle_on = bool(obs.playing) and int(obs.k) >= int(idle.get("min_k", 3)) and float(obs.buffer_s) >= thr
            if on and "cap_s" in idle:
                self.batch.vmaf = self._e_vmaf_capped(obs)  # type: ignore[attr-defined]
            else:
                self.batch.vmaf = self._e_vmaf_hi if on else self._e_vmaf_base  # type: ignore[attr-defined]
        r1 = self._e_r1
        if r1 and int(obs.k) == 1 and obs.last is not None:
            d = obs.last
            m = self.media  # type: ignore[attr-defined]
            top = sum(m.sizes_kbit[-1]) / (len(m.sizes_kbit[-1]) * m.segment_s)
            rate = d.size_kbit / max(1e-3, d.time_s - d.rtt_ms / 1000.0)
            self.ramp1_on = rate > float(r1["f"]) * top
            if self.ramp1_on:
                cp = self._cp  # type: ignore[attr-defined]
                base_risk, cfg = self._cp_risk_base, self.cfg  # type: ignore[attr-defined]
                self._cp_risk_base = self._cp_risk_fast  # type: ignore[attr-defined]  # StartCapMixin sets risk.cfg = _cp_risk_base at k = 1
                self.cfg = replace(cfg, planner=replace(cfg.planner, switch_cost_per_db=cfg.planner.switch_cost_per_db * cp.multiplier))
                vm = self.batch.vmaf  # type: ignore[attr-defined]
                if "r_max" in r1:
                    t = vm.copy()
                    t[1, int(r1["r_max"]) + 1:] -= 1.0e6  # segment 1 above r_max is never the best plan of this search
                    self.batch.vmaf = t  # type: ignore[attr-defined]
                try:
                    return super().decide(obs)  # type: ignore[misc]
                finally:
                    self.batch.vmaf = vm  # type: ignore[attr-defined]
                    self._cp_risk_base, self.cfg = base_risk, cfg
                    self.risk.cfg = base_risk  # type: ignore[attr-defined]
        return super().decide(obs)  # type: ignore[misc]


def build_controller(seed: int, variant: Path | str):  # noqa: ANN201
    d = json.loads(Path(variant).read_text())
    v = load_variant(variant)
    idle, r1 = dict(d.get("idle") or {}), dict(d.get("ramp1") or {})
    c = _build_r20(seed, v)
    if not (idle or r1):
        return c
    if idle and c.batch is None:
        raise ValueError("idle needs planner.engine = batch")
    if r1 and not hasattr(c, "_cp"):
        raise ValueError("ramp1 needs an `under` with the start-ramp overlay (r19n)")
    c.__class__ = type("R20e" + type(c).__name__, (R20eMixin, type(c)), {})
    c._e_idle, c._e_r1, c.idle_on, c.ramp1_on = idle, r1, False, False
    if idle:
        m = c.media
        mbps = np.array([sum(row) / (len(row) * m.segment_s) / 1000.0 for row in m.sizes_kbit])
        c._e_vmaf_base = c.batch.vmaf
        c._e_vmaf_hi = c.batch.vmaf + (float(idle["alpha"]) * mbps)[None, :]
        c._e_mbps, c._e_cap_cache = mbps, {}
    c.reset()
    return c
