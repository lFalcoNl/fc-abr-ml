"""R16 C3: startup feasibility cap (pre-registered in pipeline/r16/c3/LEDGER_C3.jsonl before any run).

During the first ``k_max`` decisions (k = 1..k_max) the forecaster has only 1..k_max real samples. The cap uses
only those measured samples: with ``rho_min`` = the smallest delivered rate ``size_kbit / time_s`` of the session's
completed downloads (request overhead included), the new segment's rung is limited to

    cap_k = max{ r : size_kbit(r, k) <= beta * rho_min * buffer_s }      (0 if no rung fits)

The batch search's value table (fastSwitch on and off) is masked above ``cap_k``, so the planner chooses the best
rung under the cap; the forecaster, the risk model, the search, the controller's fastSwitch record and every
decision k > k_max are unchanged.

A variant is a small JSON overlay ``{"name", "base", "beta", "k_max"}`` on a base configuration in ``fcabr/configs``.
``beta`` None (or ``k_max`` 0) is off: it builds the plain base controller, bit-identical by construction
(tests/test_startup_cap.py also checks that the wrapped path with a cap that never binds is identical).

    ctl = build_controller(seed, "fcabr/variants/configs/startup_cap/<name>.json")
    ctl = build_named(seed, name)     # the screen's --config: C3 variant names, else browser_risk (C2) names / plain names
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np

from fcabr.config import CONFIGS
from fcabr.controller import Controller

VARIANTS = Path(__file__).resolve().parent / "configs" / "startup_cap"  # own subdirectory: browser_risk globs configs/*.json
MASKED = -1e12  # value of a rung above the cap (far below any objective value)


@dataclass(frozen=True)
class StartupCap:
    name: str
    base: str  # configuration name in fcabr/configs
    beta: float | None = None  # safety factor on the measured rate; None = off
    k_max: int = 3  # decisions k = 1..k_max are capped

    @property
    def off(self) -> bool:
        return self.beta is None or self.k_max <= 0


def load_variant(path: Path | str) -> StartupCap:
    d = json.loads(Path(path).read_text())
    b = d.get("beta")
    v = StartupCap(str(d["name"]), str(d["base"]), None if b is None else float(b), int(d.get("k_max", 3)))
    if v.beta is not None and not v.beta > 0:
        raise ValueError(f"{path}: beta > 0 (or null = off) required")
    if v.k_max < 0:
        raise ValueError(f"{path}: k_max >= 0 required")
    return v


def startup_cap(sizes_kbit: list[float], beta: float, rho_min_kbps: float, buffer_s: float) -> int:
    """Highest rung whose segment fits ``beta * rho_min * buffer`` kbit (0 if none)."""
    budget = beta * rho_min_kbps * max(0.0, buffer_s)
    fit = [r for r, s in enumerate(sizes_kbit) if s <= budget]
    return max(fit) if fit else 0


class CappedBatch:
    """The batch search with first rungs above the startup cap masked (decisions ``s.ptr`` = k <= k_max only)."""

    def __init__(self, inner: Any, ctl: Controller, beta: float, k_max: int) -> None:
        self.inner, self.ctl, self.beta, self.k_max = inner, ctl, beta, k_max
        self.caps: dict[int, int] = {}  # k -> cap used (diagnostics; reset with the controller's log)

    def cap_for(self, k: int, buffer_s: float) -> int | None:
        if not 1 <= k <= self.k_max:
            return None
        h = self.ctl.history
        rates = [s / t for s, t in zip(h.sizes_kbit, h.times_s) if t > 0]
        if not rates:
            return None
        return startup_cap(self.ctl.media.size_row(k), self.beta, min(rates), buffer_s)

    def values(self, paths_kbps: Any, rtt_ms: float, s: Any, fast_switch: bool = True) -> Any:
        j = self.inner.values(paths_kbps, rtt_ms, s, fast_switch)
        cap = self.cap_for(int(s.ptr), float(s.buf))
        if cap is None or cap >= j.shape[1] - 1:
            return j
        self.caps[int(s.ptr)] = cap
        j = np.array(j, dtype=float, copy=True)
        j[:, cap + 1:] = MASKED
        return j

    def __getattr__(self, a: str) -> Any:
        return getattr(self.inner, a)


def apply(ctl: Controller, v: StartupCap, force_wrap: bool = False, beta_if_off: float = 1.0) -> Controller:
    """Install the cap on a built controller (no-op when off, unless ``force_wrap`` for tests)."""
    if v.off and not force_wrap:
        return ctl
    if ctl.batch is None:
        raise ValueError("startup_cap supports the batch planner")
    beta = v.beta if v.beta is not None else beta_if_off
    ctl.batch = CappedBatch(ctl.batch, ctl, beta, v.k_max if v.k_max > 0 else 3)  # type: ignore[assignment]
    return ctl


def build_controller(seed: int, variant: Path | str) -> Controller:
    v = load_variant(variant)
    ctl = Controller.build(seed, CONFIGS / f"{v.base}.json")
    return apply(ctl, v)


def variant_file(name: str) -> Path | None:
    """The overlay of C3 variant ``name`` (``fcabr/variants/configs/startup_cap/<name>.json``), or None."""
    p = VARIANTS / f"{name}.json"
    return p if p.is_file() else None


def build_named(seed: int, name: str) -> Controller:
    """Controller of a C3 variant name; any other name goes to browser_risk.build_named (C2 variants and plain
    configurations) when that module is present, else to Controller.build unchanged."""
    p = variant_file(name)
    if p is not None:
        return build_controller(seed, p)
    try:
        from fcabr.variants.browser_risk import build_named as other
    except ImportError:
        return Controller.build(seed, CONFIGS / f"{name}.json")
    return other(seed, name)


def tree_sha256(name: str) -> str:
    """Identity tree hash (same rule as browser_risk.tree_sha256): the base's frozen tree for a plain name; for a C3
    variant, sha256 over the base tree hash, the overlay file and this module."""
    import hashlib

    from fcabr.frozen import manifest

    p = variant_file(name)
    if p is None:
        return str(manifest(name)["tree_sha256"])
    v = load_variant(p)
    h = hashlib.sha256()
    for part in (str(manifest(v.base)["tree_sha256"]).encode(), p.read_bytes(), Path(__file__).read_bytes()):
        h.update(hashlib.sha256(part).digest())
    return h.hexdigest()
