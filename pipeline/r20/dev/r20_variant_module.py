"""R20 candidate family (merged module for R20a-d; plan: pipeline/r20/R20_CANDIDATE_PLAN.md section 2). Off by default: an overlay with no lever builds
``build_named(seed, under)`` itself, only renamed (no attribute touched, decisions bit-identical to ``under``).

Overlay (``configs/r20c/*.json``, looked up by ``name``); every lever is absent by default:
    {"name", "base", "under": "r19n",
     "set":        {"objective.stall_price": 80.0, ...},
     "bufw":       {"b0": 6, "b1": 11, "w_lo": [...], "w_hi": [...], "min_k": 3, "extra_q": [0.8]},
     "lowcap":     {"gate": "hm3" | "level8", "kbps": 1000, "form": "per_s" | "event", "price": 120},
     "util_alpha": 1.0,
     "rescue":     {"t20": {"T": 19, "k_min": 13, "persist": 2, "fit": 0.5, "rem_x": 1.5}}}

* ``set`` (ablations only): the parameter overlay of ``r20_params`` (same keys, same rebuild code), applied first.
* ``bufw`` (from ``r20_fcuse.FcRisk``; buffer-dependent scenario weights): during playback, for decisions k >= min_k, the scenario weights are
  ``w_lo + a (w_hi - w_lo)``, ``a = clip((buffer_s - b0) / (b1 - b0), 0, 1)``. Not applied while the R19n start ramp has its own weights in force.
  ``extra_q``: further scenario quantiles appended AFTER the configured ones (w_lo / w_hi then have one weight per scenario, extras last); outside the
  bufw rule (start ramp, start-up, k < min_k) the extras have weight 0, and the R19n capacity read keeps using the last CONFIGURED quantile path (q50).
* ``lowcap`` (low-capacity stall lever): at decisions where the gate is on, the planner's stall cost is raised for this decision.
  gate ``hm3``   : harmonic mean of the last 3 completed-download goodputs (the one just observed included, zeros dropped) < ``kbps``
                   (``r20_plan.StallLowMixin``, n = 3);
  gate ``level8``: the forecaster's capacity level (``forecaster.session_features``: median of the last 8 transfer goodputs, floored) < ``kbps``
                   (``r20_robust`` ``evt.max_level_kbps``);
  form ``per_s`` : the search uses stall price ``price`` (VMAF points per stall second) instead of the configured one (``r20_plan`` ``stall_low``);
  form ``event`` : every request of a rollout that ends with a stall longer than 0.05 s is charged ``price`` VMAF points on top of the configured price
                   per stall second (``r20_robust.EventBatch``; no escalation). In the search a quality change at a near-empty buffer costs 0.36 s of
                   dead time, which is a stall there, so the event price applies to it as well.
* ``util_alpha`` (from ``r20_plan``; VMAF points per Mbit/s): the batch search's utility table becomes VMAF + util_alpha x (mean rung bitrate, Mbit/s).
* ``rescue.t20`` (from ``r20_robust.make_rescue``, copied unchanged): doomed-request rescue for the 20 s dash.js request timeout. It stays off until the
  simulator has the timeout model (plan section 6); no shipped overlay uses it and it was NOT exercised by the R20 dev runs.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

import numpy as np

from fcabr.batch_search import BatchSearch
from fcabr.risk import QuantilePaths, scenario_kbps, scenario_rows, weighted_mean

VARIANTS = Path(__file__).resolve().parent / "configs" / "r20c"
KEYS = {"name", "base", "under", "set", "bufw", "lowcap", "util_alpha", "rescue", "note"}
GATES, FORMS = ("hm3", "level8"), ("per_s", "event")
EV_MIN_S = 0.05


@dataclass(frozen=True)
class R20:
    name: str
    base: str
    under: str
    set: tuple[tuple[str, Any], ...]
    bufw: tuple[tuple[str, Any], ...]
    lowcap: tuple[tuple[str, Any], ...]
    util_alpha: float | None
    rescue: tuple[tuple[str, Any], ...]


def load_variant(path: Path | str) -> R20:
    d = json.loads(Path(path).read_text())
    if set(d) - KEYS:
        raise ValueError(f"{path}: unknown keys {sorted(set(d) - KEYS)}")
    b, lc, rs = d.get("bufw") or {}, d.get("lowcap") or {}, d.get("rescue") or {}
    if b and set(b) - {"b0", "b1", "w_lo", "w_hi", "min_k", "extra_q"}:
        raise ValueError(f"{path}: unknown bufw keys")
    if lc and (set(lc) != {"gate", "kbps", "form", "price"} or lc["gate"] not in GATES or lc["form"] not in FORMS):
        raise ValueError(f"{path}: lowcap needs gate in {GATES}, kbps, form in {FORMS}, price")
    if rs and set(rs) != {"t20"}:
        raise ValueError(f"{path}: rescue takes only t20")
    ua = d.get("util_alpha")
    return R20(str(d["name"]), str(d["base"]), str(d["under"]), tuple(sorted((d.get("set") or {}).items())), tuple(sorted(b.items())),
               tuple(sorted(lc.items())), None if ua is None else float(ua), tuple(sorted(rs.items())))


class BufRisk(QuantilePaths):
    """QuantilePaths with buffer-dependent weights and optional extra scenario quantiles (r20_fcuse.FcRisk without its sess / evt levers)."""

    def __init__(self, cfg: Any, bufw: dict[str, Any]) -> None:
        super().__init__(cfg)
        self.base_weights = tuple(cfg.weights)
        self.bufw = bufw
        self.buffer_s, self.playing, self.k = 0.0, False, 0
        self.extra_q = tuple(float(q) for q in bufw.get("extra_q", ()))
        self._xrows = scenario_rows(self.extra_q)
        self.n_base = len(cfg.quantiles)
        self.a_last: float | None = None  # diagnostics: blend factor of the latest weights() call (None = rule not in force)

    def scenarios(self, forecast: Any) -> list[Any]:
        c = self.cfg
        return super().scenarios(forecast) + [scenario_kbps(forecast.grid_s, forecast.rates[i], c.scenario_s, c.min_scenario_kbps) for i in self._xrows]

    def weights(self) -> tuple[float, ...]:
        w = tuple(self.cfg.weights)
        b = self.bufw
        if not b or w != self.base_weights or not self.playing or self.k < int(b.get("min_k", 3)):
            self.a_last = None
            return w + (0.0,) * len(self.extra_q)
        a = min(1.0, max(0.0, (self.buffer_s - b["b0"]) / (b["b1"] - b["b0"])))
        self.a_last = a
        lo, hi = np.asarray(b["w_lo"], float), np.asarray(b["w_hi"], float)
        return tuple(lo + a * (hi - lo))

    def combine(self, values: Any) -> Any:
        return weighted_mean(values, self.weights())


class EventBatch(BatchSearch):
    """BatchSearch whose stall seconds carry an extra ``ev_s`` seconds per stall event (ev_s = event price / stall price). From r20_robust."""

    ev_s: float = 0.0
    ev_min: float = EV_MIN_S

    def _advance(self, b: Any, choice: Any, kbps: Any, rtt_s: float, fast_switch: bool = True) -> Any:
        b2, stall, startup, redo, total = super()._advance(b, choice, kbps, rtt_s, fast_switch)
        if self.ev_s:
            stall = stall + self.ev_s * (stall > self.ev_min)
        return b2, stall, startup, redo, total


def make_rescue(base: Any, prm: dict[str, Any], ctl: Any) -> Any:
    from fcabr.abandon import FIRST_CHECK_S, AbandonRule, Fetch, _Progress
    from fcabr.ttp import deliver

    min_k, stall_s, max_got, gain_s = float(prm.get("min_k", 2)), float(prm.get("stall_s", 4.0)), float(prm.get("max_got", 0.5)), float(prm.get("gain_s", 2.0))
    lrm, lrm_margin, fit, min_rung = prm.get("lrm"), float(prm.get("lrm_margin_s", 1.0)), float(prm.get("fit", 0.0)), int(prm.get("min_rung", 1))

    t20 = prm.get("t20")
    lrm_on = "stall_s" in prm or t20 is None

    class RescueRule(AbandonRule):
        _refetch = 0

        def _t20(self, p: Any, got: float, k: float, rtt_s: float) -> bool:
            sizes, rung, rates = p.sizes, p.rung, p.rates
            size = sizes[rung]
            restart = rates[-1] < -1.0
            if restart:
                p.t20_from = len(rates)  # rates before the restart belong to the lost attempt
            if k < float(t20["k_min"]) and not restart:
                return False
            own = rates[getattr(p, "t20_from", 0):]
            r = max(rates[-1], sum(own[-3:]) / max(1, len(own[-3:])), 1e-3) if not restart else max(got, 50.0)
            doomed = restart or got + r * (float(t20["T"]) - k) < size
            p.t20_run = getattr(p, "t20_run", 0) + 1 if doomed else 0
            if not restart and p.t20_run < int(t20.get("persist", 2)):
                return False
            left = max(0.0, p.buffer_s - k)
            j = 0
            for c in range(rung - 1, 0, -1):
                if 2.0 * rtt_s + sizes[c] / r <= float(t20.get("fit", 0.5)) * max(left, p.seg_s):
                    j = c
                    break
            if size - got <= float(t20.get("rem_x", 1.5)) * sizes[j] + 2.0 * rtt_s * r:
                return False
            self._refetch = j
            return True

        @property
        def refetch_rung(self) -> int:
            return self._refetch

        @property
        def refetch(self) -> int:
            return self._refetch

        def _holds(self, p: Any, got: float, k: float, rtt_s: float) -> bool:
            if t20 is not None:
                rtt_ses = min(rtt_s, p.ctx.rtt_ms / 1000.0) if p.ctx.rtt_ms > 0 else rtt_s  # a restarted request reports a huge time to first byte
                if self._t20(p, got, k, rtt_ses):
                    return True
            if not lrm_on:
                return False
            sizes, rung, rates = p.sizes, p.rung, p.rates
            size = sizes[rung]
            if k < min_k or rung < min_rung or rung == 0 or got > max_got * size:
                return False
            last = rates[-1] / max(1e-3, min(1.0, k - rtt_s))
            r = max(last, got / max(1e-3, k - rtt_s), 1e-3)
            left = max(0.0, p.buffer_s - k)
            t_fin = (size - got) / r
            if t_fin - left <= stall_s:
                return False
            t0 = 2.0 * rtt_s + sizes[0] / r
            if lrm is not None and left > float(lrm) * t0 + lrm_margin:
                return False
            j = 0
            if fit > 0.0:
                for c in range(rung - 1, 0, -1):
                    if 2.0 * rtt_s + sizes[c] / r <= fit * left:
                        j = c
                        break
            if 2.0 * rtt_s + sizes[j] / r > t_fin - gain_s:
                return False
            self._refetch = j
            return True

        def fetch(self, path: Any, t0: float, rung: int, sizes: Any, rtt_s: float, seg_s: float, buffer_s: float, playing: bool, ctx: Any = None) -> Any:
            end, _, capped = deliver(path, t0, sizes[rung], rtt_s)
            if rung == 0 or rung < min_rung or not playing:
                return Fetch(rung, end - t0, end - t0, False, 0.0, capped)
            p = _Progress(rung, list(sizes), seg_s, buffer_s, ctx if ctx is not None else self.context())
            k = FIRST_CHECK_S
            while t0 + k < end:
                _, got, _ = deliver(path, t0, sizes[rung], rtt_s, stop_at=t0 + k)
                if self._step_check(p, got, k, rtt_s):
                    t1 = t0 + k
                    end2, _, capped2 = deliver(path, t1, sizes[self._refetch], rtt_s)
                    ctl.n_rescues = getattr(ctl, "n_rescues", 0) + 1
                    return Fetch(self._refetch, end2 - t0, end2 - t1, True, k, capped2)
                k += 1.0
            return Fetch(rung, end - t0, end - t0, False, 0.0, capped)

        def start(self, rung: int, sizes: Any, seg_s: float, buffer_s: float, playing: bool) -> None:
            self._step = _Progress(rung, list(sizes), seg_s, buffer_s, self.context()) if (rung >= max(1, min_rung) and playing) else None

    r = RescueRule.__new__(RescueRule)
    r.__dict__.update(base.__dict__)
    r.cfg = replace(base.cfg, persist=1)
    r._step = None
    return r


class R20Mixin:
    _r20_bufw: bool
    _r20_lc: dict[str, Any]
    _r20_obj: Any
    _r20_obj_hi: Any
    lowcap_on: bool

    def _capacity(self, d: Any) -> float:  # R19n's read (startup_capacity_k2.StartCapMixin._capacity) on the last CONFIGURED quantile path
        if not self._r20_bufw:
            return super()._capacity(d)  # type: ignore[misc]
        from fcabr.state import Download, History
        from fcabr.variants.startup_capacity_k2 import HORIZON_S

        h = History()
        for sz, tm, rt, gp in zip(self.history.sizes_kbit, self.history.times_s, self.history.rtts_ms, self.history.goodputs_kbps):  # type: ignore[attr-defined]
            h.add(Download(sz, tm, rt, gp))
        h.add(d)
        paths = self.risk.scenarios(self.forecaster.forecast(h))  # type: ignore[attr-defined]
        return float(np.mean(paths[self.risk.n_base - 1][:HORIZON_S]))  # type: ignore[attr-defined]

    def _lowcap_gate(self, obs: Any) -> bool:
        lc = self._r20_lc
        hh = self.history  # type: ignore[attr-defined]
        if lc["gate"] == "hm3":  # r20_plan.StallLowMixin with n = 3
            g = [x for x in (*hh.goodputs_kbps[-2:], obs.last.goodput_kbps) if x > 0.0]
            hm = len(g) / sum(1.0 / x for x in g) if g else float("inf")
            return hm < float(lc["kbps"])
        from fcabr.forecaster import session_features  # r20_robust evt.max_level_kbps
        from fcabr.state import History

        h = History()
        for sz, tm, rt, gp in zip(hh.sizes_kbit, hh.times_s, hh.rtts_ms, hh.goodputs_kbps):
            h.add(type(obs.last)(sz, tm, rt, gp))
        h.add(obs.last)
        return not session_features(h)[1] >= float(lc["kbps"])

    def decide(self, obs: Any) -> int:
        if self._r20_bufw:
            r = self.risk  # type: ignore[attr-defined]
            r.buffer_s, r.playing, r.k = float(obs.buffer_s), bool(obs.playing), int(obs.k)
        lc = self._r20_lc
        if lc:
            on = self.lowcap_on = self._lowcap_gate(obs)
            b = self.batch  # type: ignore[attr-defined]
            if lc["form"] == "per_s":
                b.obj = self._r20_obj_hi if on else self._r20_obj
            else:
                b.ev_s = (float(lc["price"]) if on else 0.0) / b.obj.stall_price
                b.ev_min = EV_MIN_S
        return super().decide(obs)  # type: ignore[misc]


def _apply_set(c: Any, name: str, st: tuple[tuple[str, Any], ...]) -> None:
    """r20_params.build_controller's rebuild, same code (the overlay keys were validated by the same rule)."""
    from fcabr.config import PACKAGE, validate
    from fcabr.objective import build_objective
    from fcabr.planner import SwitchTable
    from fcabr.risk import build_risk
    from fcabr.variants.r20_params import SECTIONS, _replace

    by: dict[str, dict[str, Any]] = {}
    for k, val in st:
        sec = k.split(".")[0]
        if sec not in (*SECTIONS, "ramp") or k.count(".") != 1:
            raise ValueError(f"{name}: set key {k!r}: expected <objective|planner|risk|player|ramp>.<field>")
        by.setdefault(sec, {})[k.split(".")[1]] = val
    cfg = c.cfg
    risk_base = getattr(c, "_cp_risk_base", c.risk.cfg)
    new = {s: _replace(getattr(cfg, s) if s != "risk" else risk_base, by[s]) for s in SECTIONS if s in by}
    cfg = replace(cfg, name=name, **new)
    validate(cfg)
    if "ramp" in by:
        if not hasattr(c, "_cp"):
            raise ValueError(f"{name}: ramp.* keys need an `under` with the start-ramp overlay (e.g. r19n)")
        c._cp = _replace(c._cp, by["ramp"])
    c.cfg = cfg
    if "risk" in by or ("ramp" in by and "weights" in by["ramp"]):
        c.risk = build_risk(cfg.risk)
        if hasattr(c, "_cp"):
            if len(c._cp.weights) != len(cfg.risk.weights):
                raise ValueError("ramp.weights must match risk.quantiles")
            c._cp_risk_base = c.risk.cfg
            c._cp_risk_fast = replace(c.risk.cfg, weights=c._cp.weights)
    if "objective" in by:
        c.objective = build_objective(cfg.objective)
    if {"objective", "planner", "player"} & set(by):
        pl = cfg.planner
        c.switch_table = SwitchTable(PACKAGE / "data" / pl.switch_table) if pl.switch_cost_per_db else None
        c.batch = BatchSearch(c.media, cfg.player, pl, cfg.objective, c.switch_table) if pl.engine == "batch" else None


def build_controller(seed: int, variant: Path | str):  # noqa: ANN201
    from fcabr.variants.named import build_named

    v = load_variant(variant)
    c = build_named(seed, v.under)
    c.cfg = replace(c.cfg, name=v.name)
    if not (v.set or v.bufw or v.lowcap or v.util_alpha is not None or v.rescue):
        return c  # off: `under` itself, only renamed
    if v.set:
        _apply_set(c, v.name, v.set)
    bufw, lc = dict(v.bufw), dict(v.lowcap)
    if (v.util_alpha is not None or lc) and c.batch is None:
        raise ValueError("util_alpha / lowcap need planner.engine = batch")
    if v.util_alpha is not None:  # r20_plan
        m = c.media
        mbps = np.array([sum(row) / (len(row) * m.segment_s) / 1000.0 for row in m.sizes_kbit])
        c.batch.vmaf = c.batch.vmaf + (v.util_alpha * mbps)[None, :]
    if bufw:
        base_cfg = getattr(c, "_cp_risk_base", c.risk.cfg)
        n = len(base_cfg.quantiles) + len(bufw.get("extra_q", ()))
        if len(bufw["w_lo"]) != n or len(bufw["w_hi"]) != n:
            raise ValueError("bufw.w_lo / w_hi need one weight per scenario (configured quantiles, then extra_q)")
        c.risk = BufRisk(base_cfg, bufw)
    if lc and lc["form"] == "event":
        c.batch.__class__ = type("Event" + type(c.batch).__name__, (EventBatch, type(c.batch)), {})
    if v.rescue:
        c.abandon = make_rescue(c.abandon, dict(v.rescue), c)
    c.__class__ = type("R20" + type(c).__name__, (R20Mixin, type(c)), {})
    c._r20_bufw, c._r20_lc, c.lowcap_on = bool(bufw), lc, False
    if lc and lc["form"] == "per_s":
        c._r20_obj, c._r20_obj_hi = c.batch.obj, replace(c.batch.obj, stall_price=float(lc["price"]))
    c.reset()
    return c
