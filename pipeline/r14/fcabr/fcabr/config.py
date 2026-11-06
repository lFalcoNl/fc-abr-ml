"""All parameters of the controller, in one frozen configuration with a content hash.

A configuration is a JSON file (``fcabr/configs/*.json``) parsed into :class:`Config`. ``Config.sha256`` is the
sha256 of its canonical JSON; :func:`load_config` refuses a file whose recorded ``sha256`` differs, and checks the
sha256 of every data and model file the configuration names.
"""

from __future__ import annotations

import hashlib
import json
import math
from dataclasses import asdict, dataclass, field, fields
from pathlib import Path
from typing import Any, ClassVar

import numpy as np

PACKAGE = Path(__file__).resolve().parent
CONFIGS = PACKAGE / "configs"
DEFAULT_CONFIG = CONFIGS / "srch_abm_rqbins1_never_j2_k76_f100.json"  # the R14 pick: f100 forecaster, K76 (R15 base)


@dataclass(frozen=True)
class PlayerConfig:
    """dash.js 4.7.4 behaviour that the controller models (``rollout``) and mirrors (``controller``)."""

    n_segments: int  # segments of the video: the planner's rollouts end there (the session itself may be shorter)
    first_rung: int  # rung of segment 0 (the controller's start rung)
    startup_buffer_s: float  # playback starts once this much media is buffered
    buffer_target_s: float  # dash.js stableBufferTime
    top_buffer_target_s: float  # dash.js bufferTimeAtTopQuality (applies while the last rung is the top rung)
    safe_factor: float  # fastSwitch replaces only with >= safe_factor x segment of buffer (safeBufferLevel)
    abandon_lock_s: float  # AbandonRequestsRule ABANDON_LOAD: increases refused this long after an abandonment
    quality_change_s: float  # measured dead time between two requests when the rung changes
    abandon_lock_frac: float  # where between two decisions the controller places a detected abandonment (mirror)


@dataclass(frozen=True)
class ForecastConfig:
    """Quantile capacity forecaster and its calibration map."""

    model: str  # weight file, relative to fcabr/models, with ``{seed}``
    calibration: str  # calibration map file, relative to fcabr/data
    calibration_mode: str  # "level_bins" (map of the level bin), "all" (one map) or "regime" (online label)
    regime_slow_mean4_kbps: float  # regime label: slow if the lowest 4-download mean goodput is below this ...
    regime_slow_median_kbps: float  # ... or the median goodput is below this


@dataclass(frozen=True)
class AbandonConfig:
    """Learned abandonment rule (trigger network + guards) and the cost model of an abandonment."""

    rule: str  # "learned" (the rule below) or "never" (no abandonment: every request completes)
    model: str  # trigger weight file, relative to fcabr/models, with ``{seed}``
    thresholds: tuple[float, ...]  # trigger threshold per seed (before ``threshold_scale``)
    threshold_scale: float
    margin_s: float  # steady-rate test margin
    queue_fill: float  # share of the bottleneck queue assumed stale when abandoning (the rule's own estimate)
    guard_s: float  # buffer guard (s); inf = no guard
    min_k_s: float  # earliest second at which the trigger may fire
    steady_min_k_s: float  # earliest second at which the steady-rate test may fire
    persist: int  # consecutive positive checks needed
    refetch_rung: int  # rung re-requested after an abandonment
    queue_s: float  # bottleneck queue (s of the median goodput) of the rule's queue estimate
    queue_min_kbit: float
    queue_max_kbit: float
    cost_fill: float  # share of the link's queue that the abandoned request leaves to drain (the model's cost)


@dataclass(frozen=True)
class RiskConfig:
    """Scenarios from the calibrated forecast and the aggregation of their values (``fcabr.risk``)."""

    model: str  # a key of fcabr.risk.RISK_MODELS ("quantile_paths", "trajectory_paths")
    quantiles: tuple[float, ...]  # quantile_paths: scenario quantile paths, lowest first
    weights: tuple[float, ...]  # quantile_paths: scenario weights, same order
    scenario_s: int  # length of a scenario path (s)
    min_scenario_kbps: float  # floor of a scenario path's per-second capacity
    n_paths: int  # trajectory_paths: paths drawn per decision (0 = unused)
    pool: str  # trajectory_paths: rank-trajectory pool, relative to fcabr/data ("" = unused)
    pool_horizons_s: tuple[float, ...]  # trajectory_paths: horizons of the pool's rank vectors


@dataclass(frozen=True)
class ObjectiveConfig:
    """The value of a rollout (``fcabr.objective``)."""

    model: str  # a key of fcabr.objective.OBJECTIVES ("vmaf_stall")
    stall_price: float  # VMAF points per second of stall or startup delay
    terminal_value_per_s: float  # VMAF points per second of buffer left at the end of a rollout
    terminal_cap_s: float  # buffer above this earns no terminal value
    # R15 N3c-B / N3c-B2: prices (VMAF points per kbit) of the replacement re-download kbit and of all downloaded kbit
    # along a rollout
    redownload_price_per_kbit: float = 0.0
    total_kbit_price: float = 0.0

    OPTIONAL: ClassVar[dict[str, Any]] = {"redownload_price_per_kbit": 0.0, "total_kbit_price": 0.0}


@dataclass(frozen=True)
class PlannerConfig:
    """Receding-horizon search over the scenarios (``fcabr.planner``)."""

    horizon: int  # continuation segments after the first one
    beam: int
    jump: int  # continuation choices per step: hold and every change of at most ``jump`` rungs
    engine: str  # "scalar" (fcabr.planner.Search) or "batch" (fcabr.batch_search: vectorised over paths and rungs)
    # R15 N3: also search every first rung with dash.js fastSwitch off for that request (during playback); per rung the
    # better of the two (ties: on). The decision carries the chosen setting (Controller.last_fast_switch).
    fast_switch_action: bool = False
    # R15 N3c: switch cost, VMAF points per dB of |ssim_db[r][k] - ssim_db[last][k - 1]| (``switch_table``), r != last
    switch_cost_per_db: float = 0.0
    switch_table: str = ""  # data file with the per-rung, per-segment SSIM (dB) table; "" = none
    # R15 N8: the switch cost is also charged on every continuation switch of every rollout (a deferred switch is
    # not free); the first step's cost stays on the combined values
    switch_cost_in_rollout: bool = False

    # levers that may be absent from a configuration (= off)
    OPTIONAL: ClassVar[dict[str, Any]] = {
        "fast_switch_action": False,
        "switch_cost_per_db": 0.0,
        "switch_table": "",
        "switch_cost_in_rollout": False,
    }


@dataclass(frozen=True)
class Config:
    """The complete controller configuration."""

    name: str
    player: PlayerConfig
    forecast: ForecastConfig
    abandon: AbandonConfig
    risk: RiskConfig
    objective: ObjectiveConfig
    planner: PlannerConfig
    files_sha256: dict[str, str] = field(default_factory=dict)  # data/model files, relative to the package

    @property
    def sha256(self) -> str:
        return hashlib.sha256(canonical(self.to_dict()).encode()).hexdigest()

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["abandon"]["guard_s"] = None if math.isinf(self.abandon.guard_s) else self.abandon.guard_s
        for sec, cls in (("planner", PlannerConfig), ("objective", ObjectiveConfig)):
            for k, off in cls.OPTIONAL.items():  # off levers are left out: earlier configurations keep their hash
                if d[sec][k] == off:
                    del d[sec][k]
        return d

    def model_path(self, kind: str, seed: int) -> Path:
        tmpl = self.forecast.model if kind == "forecaster" else self.abandon.model
        return PACKAGE / "models" / tmpl.format(seed=seed)


def canonical(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def _build[T](cls: type[T], d: dict[str, Any]) -> T:
    names = {f.name for f in fields(cls)}  # type: ignore[arg-type]
    optional = set(getattr(cls, "OPTIONAL", {}))
    if not names - optional <= set(d) <= names:
        raise ValueError(f"{cls.__name__}: expected keys {sorted(names)}, got {sorted(d)}")
    kw = {k: tuple(v) if isinstance(v, list) else v for k, v in d.items()}
    return cls(**kw)


def from_dict(d: dict[str, Any]) -> Config:
    ab = dict(d["abandon"])
    ab["guard_s"] = math.inf if ab["guard_s"] is None else float(ab["guard_s"])
    cfg = Config(
        name=d["name"],
        player=_build(PlayerConfig, d["player"]),
        forecast=_build(ForecastConfig, d["forecast"]),
        abandon=_build(AbandonConfig, ab),
        risk=_build(RiskConfig, d["risk"]),
        objective=_build(ObjectiveConfig, d["objective"]),
        planner=_build(PlannerConfig, d["planner"]),
        files_sha256=dict(d.get("files_sha256", {})),
    )
    validate(cfg)
    return cfg


def validate(cfg: Config) -> None:
    p, pl, rk = cfg.player, cfg.planner, cfg.risk
    if cfg.forecast.calibration_mode not in ("level_bins", "all", "regime"):
        raise ValueError(f"calibration_mode {cfg.forecast.calibration_mode!r}")
    if len(rk.quantiles) != len(rk.weights) or not rk.quantiles:
        raise ValueError("risk.quantiles and risk.weights must have the same nonzero length")
    if pl.engine not in ("scalar", "batch"):
        raise ValueError(f"planner.engine {pl.engine!r}")
    if pl.engine == "batch" and (pl.beam != 1 or cfg.abandon.rule != "never" or cfg.objective.model != "vmaf_stall"):
        raise ValueError("planner.engine batch supports beam 1, abandon.rule never and objective vmaf_stall")
    if pl.fast_switch_action and pl.engine != "scalar":
        raise ValueError("planner.fast_switch_action needs planner.engine scalar")
    if (pl.switch_cost_per_db != 0.0) != bool(pl.switch_table) or pl.switch_cost_per_db < 0:
        raise ValueError("planner.switch_cost_per_db > 0 goes with a switch_table (and 0 with none)")
    if pl.switch_cost_in_rollout and not pl.switch_cost_per_db:
        raise ValueError("planner.switch_cost_in_rollout needs switch_cost_per_db > 0")
    ob = cfg.objective
    if (pl.switch_cost_in_rollout or ob.redownload_price_per_kbit or ob.total_kbit_price) and pl.engine != "scalar":
        raise ValueError("switch_cost_in_rollout and the kbit prices need planner.engine scalar")
    if ob.redownload_price_per_kbit < 0 or ob.total_kbit_price < 0:
        raise ValueError("objective kbit prices >= 0")
    if pl.horizon < 0 or pl.beam < 1 or pl.jump < 1 or cfg.objective.stall_price <= 0:
        raise ValueError("planner horizon >= 0, beam >= 1, jump >= 1; objective stall_price > 0")
    if cfg.abandon.rule not in ("learned", "never"):
        raise ValueError(f"abandon.rule {cfg.abandon.rule!r}")
    if p.first_rung < 0 or p.n_segments < 1:
        raise ValueError("player.first_rung >= 0, n_segments >= 1")


def load_config(path: Path | str = DEFAULT_CONFIG) -> Config:
    """Read a configuration, check its recorded hash and the hash of every file it pins."""
    d = json.loads(Path(path).read_text())
    want = d.pop("sha256", None)
    cfg = from_dict(d)
    if want is not None and want != cfg.sha256:
        raise ValueError(f"{path}: recorded sha256 {want} != content sha256 {cfg.sha256}")
    for rel, h in cfg.files_sha256.items():
        got = hashlib.sha256((PACKAGE / rel).read_bytes()).hexdigest()
        if got != h:
            raise ValueError(f"{rel}: sha256 {got} != pinned {h}")
    forecaster_tag(cfg)
    return cfg


def forecaster_tag(cfg: Config) -> str:
    """The tag shared by every seed's forecaster and the calibration map; refuses a mismatched pairing."""
    raw = json.loads((PACKAGE / "data" / cfg.forecast.calibration).read_text()).get("forecaster_tag")
    cal = None if raw is None else str(raw)
    tags: set[str | None] = set()
    for seed in range(len(cfg.abandon.thresholds)):
        with np.load(cfg.model_path("forecaster", seed)) as z:
            tags.add(str(z["tag"]) if "tag" in z else None)
    if cal is None or tags != {cal}:
        raise ValueError(f"{cfg.name}: forecaster weights {sorted(map(str, tags))} vs calibration map for {cal!r}")
    return cal


def dump_config(cfg: Config, path: Path | str) -> None:
    """Write ``cfg`` with its content hash."""
    d = cfg.to_dict()
    d["sha256"] = cfg.sha256
    Path(path).write_text(json.dumps(d, indent=1, sort_keys=True) + "\n")
