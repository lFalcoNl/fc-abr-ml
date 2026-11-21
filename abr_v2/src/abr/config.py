"""Typed configuration for the ABR v2 system.

One dataclass per concern, composed into :class:`Config`. This is the single source of truth for every
parameter (seeds, ladder, features, model, training, policy, eval, paths); there are no environment knobs
or hardcoded constants elsewhere. Configs are frozen (immutable per run), validated on construction, and
loadable from YAML so a run's exact configuration can be snapshotted as one artifact.
"""

from __future__ import annotations

import dataclasses
import os
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any

# Ladder is a physical constant of the testbed, stated once.
_LADDER_KBPS: tuple[int, ...] = (200, 400, 800, 1500, 3000, 6000, 10000, 16000)


@dataclass(frozen=True)
class Seeds:
    """Disjoint seed pools. Disjointness is enforced, not assumed.

    train: used for teacher generation, dataset, training, and conformal calibration.
    val: used only for model selection (still disjoint from eval).
    eval: the held-out evaluation pool; never touched during training or selection.
    """

    train: tuple[int, ...] = (7, 42, 123, 999)
    val: tuple[int, ...] = (5, 19, 31, 53)
    eval: tuple[int, ...] = (8, 29, 47, 61, 13, 37, 71, 91)

    def __post_init__(self) -> None:
        pools = {"train": set(self.train), "val": set(self.val), "eval": set(self.eval)}
        for a, b in (("train", "val"), ("train", "eval"), ("val", "eval")):
            overlap = pools[a] & pools[b]
            if overlap:
                raise ValueError(f"seed pools {a} and {b} overlap on {sorted(overlap)}; must be disjoint")

    @property
    def all_forbidden_for_training(self) -> frozenset[int]:
        """Every seed a training input must never contain (val + eval)."""
        return frozenset(self.val) | frozenset(self.eval)


@dataclass(frozen=True)
class LadderConfig:
    """Bitrate ladder and segment/buffer physics of the testbed."""

    bitrates_kbps: tuple[int, ...] = _LADDER_KBPS
    segment_duration_s: float = 4.004
    buffer_cap_s: float = 15.0
    startup_buffer_s: float = 6.0
    # Real per-segment sizes in kbit, rung-major, from the encode manifest. Empty keeps the
    # nominal bitrate * duration model. The real encodes are 7.6 to 20.4 percent HEAVIER than
    # nominal on every rung, so the nominal model under-estimates download time and the
    # certificate built on it is optimistic, not conservative as its docstring claimed.
    real_sizes: tuple[tuple[float, ...], ...] = ()

    @staticmethod
    def with_real_sizes(repo_root: str) -> LadderConfig:
        """The ladder carrying the committed encode manifest."""
        from abr.data.chunk_sizes import load_sizes
        return replace(LadderConfig(), real_sizes=load_sizes(repo_root))

    @property
    def n_rungs(self) -> int:
        """Number of ladder rungs."""
        return len(self.bitrates_kbps)

    @property
    def r_max_mbps(self) -> float:
        """Maximum ladder bitrate in Mb/s, the primary linear-QoE rebuffer weight (Yin)."""
        return self.bitrates_kbps[-1] / 1000.0

    def mbps(self, rung: int) -> float:
        """Bitrate of a rung in Mb/s."""
        return self.bitrates_kbps[rung] / 1000.0


@dataclass(frozen=True)
class FeatureConfig:
    """Causal feature window. The feature list itself is declared in features/schema.py."""

    window: int = 10
    clip_sigma: float = 3.0  # normalized features clipped to +/- this


@dataclass(frozen=True)
class ModelConfig:
    """LSTM policy network sizing. Heads: actor, stall_risk, predictor (auxiliary)."""

    hidden: int = 256
    lstm_layers: int = 2
    lstm_dropout: float = 0.18
    trunk_mid: int = 384
    trunk_dropout: float = 0.12
    # 7 regression (tp / buf / rtt / pressure / q10 / q20 / q30) + 2 sigmoid (drop / recovery).
    # Dims 4..6 are jointly pinball-trained lower quantiles of next-segment throughput at
    # tau = 0.1 / 0.2 / 0.3 (multi-task quantile regression calibrates better than a single-tau head);
    # the policy consumes the quantile matching the deployed delta, conformalized online, as the
    # certificate's precursor-aware LCB.
    predictor_dims: int = 9
    # The taus dims 4..6 are pinball-trained at. This lives in the config, and therefore
    # in the checkpoint, because the policy picks the dim whose tau is nearest the level
    # it deploys: a grid hardcoded in two modules can drift, and then the certificate
    # consumes a quantile trained at a tau it does not think it is. The default is the
    # grid v1..v6 were trained on, so an existing checkpoint reads back correctly.
    #
    # A horizon budget deploys delta / horizon, which is 0.04 at delta 0.20 and H 5, far
    # below this grid's reach; the head then starts from tau = 0.10 and the conformal
    # margin carries the rest as the 48th of 50 order statistics, conservative and noisy
    # at once. A run that intends to deploy a horizon budget should train a grid that
    # reaches it.
    quantile_taus: tuple[float, ...] = (0.10, 0.20, 0.30)


@dataclass(frozen=True)
class PolicyConfig:
    """Lean policy + certified safety layer. No per-trace thresholds."""

    delta: float = 0.20            # LCB miscoverage / stall-risk budget
    horizon: int = 5               # certificate lookahead in segments
    max_up: int = 3                # smoothness up-cap per decision
    # Online conformal residual window. The bound adapts to a regime change only as
    # fast as this window turns over, and a session is about 59 segments, so a
    # 50-sample window barely adapts within one. On a Norway metro recording where
    # 47 percent of samples fall below the lowest rung, both the learned and the
    # classical bound over-predicted for 28 consecutive segments. Selected on the
    # VALIDATION suite like every other decision knob, never on held-out data.
    resid_window: int = 50
    tau_s: float = 0.0             # soft rebuffer budget (0 = hard stall-freedom)
    stall_veto_threshold: float = 0.22  # per-rung stall-risk that forces a step-down
    # Whether ``delta`` is a HORIZON stall budget or a per-step miscoverage level.
    # The lemma's premise spans all ``horizon`` segments, so a bound calibrated at
    # ``delta`` per step delivers a horizon guarantee far weaker than ``delta``
    # (measured: per-step coverage 0.78/0.81 at a 0.80 target, which leaves the
    # H-step premise failing most of the time). With this on, the bounds calibrate
    # at ``delta / horizon`` so the horizon failure probability is at most
    # ``delta``. Off reproduces every result up to and including v6 bit for bit.
    horizon_budget: bool = False
    # Where the classical bound comes from, and how it combines with the learned one.
    #   "sim":   read the simulator's bound from the state; the learned bound REPLACES it once
    #            calibrated. Reproduces every result up to and including v6.
    #   "own":   the policy keeps its own classical conformal bound from its own throughput
    #            history. Identical to "sim" in the simulator, and the only form the browser
    #            can run: the player carries no classical bound, so under "sim" the browser
    #            fell back to 0.8 x the last throughput for the whole session.
    #   "union": "own", plus the two bounds combined as max(classical, learned) with each
    #            conformalized at half the level. By the union bound the max still covers at
    #            1 - level per step, and it takes the tighter of the two at every decision:
    #            the classical harmonic mean on stable links, the learned head through fades.
    bound_mode: str = "sim"
    # Let the model take the FIRST decision too, from the all-zero cold-start window, and
    # collect training samples there. Without it the first segment was always the fallback,
    # the top certified rung, and during the startup fill the certificate allows any rung
    # (nothing is playing yet, so nothing can stall): that one decision is the 64 Mbit
    # startup blast behind the 7.5 s start, and no teacher could correct it because no
    # training sample was ever taken there. False reproduces every model through v7.
    cold_start_model: bool = False

    @property
    def step_delta(self) -> float:
        """Miscoverage the conformal bounds are actually calibrated at.

        The single place the horizon correction is applied, so the classical bound,
        the learned bound, the offline teacher and the browser contract cannot drift
        apart on what level the certificate is running at.
        """
        from abr.policy.conformal import horizon_step_delta

        return horizon_step_delta(self.delta, self.horizon) if self.horizon_budget else self.delta

    @property
    def bound_delta(self) -> float:
        """Level EACH bound is conformalized at: half the step level when two are unioned."""
        return self.step_delta / 2.0 if self.bound_mode == "union" else self.step_delta


@dataclass(frozen=True)
class TrainConfig:
    """Training loop hyperparameters (all named, none magic)."""

    seed: int = 42
    epochs: int = 100
    batch_size: int = 512
    lr: float = 5e-4
    lr_warmup_frac: float = 0.05   # linear warmup fraction, then cosine decay to ~0
    weight_decay: float = 1e-4
    grad_clip: float = 0.8
    actor_coef: float = 1.0
    stall_risk_coef: float = 0.9
    stall_pos_weight: float = 4.0  # upweight the rare fade-precursor positive class in the stall-head BCE
    predictor_coef: float = 0.26
    label_smoothing: float = 0.04
    # Cost-sensitive imitation weight on the teacher's anticipatory step-downs. Kept low (near 1.0): the
    # class-weighted stall-risk veto carries the fade anticipation, so the actor should ride high on the
    # calm majority (matching the certificate-greedy bitrate) rather than being conservative everywhere.
    # Computed from train labels only; eval is untouched.
    anticipation_weight: float = 1.0
    val_fraction: float = 0.10
    select_metric: str = "policy_rank_acc"  # plus a survival criterion, see training/select.py
    min_rank_acc_gate: float = 0.85


@dataclass(frozen=True)
class EvalConfig:
    """Evaluation protocol. Substrate of record is the browser."""

    mu_primary: float = 16.0  # linear-QoE rebuffer weight = R_max
    mu_sens: float = 4.3
    bootstrap_resamples: int = 10000
    fdr_alpha: float = 0.05


@dataclass(frozen=True)
class Paths:
    """Filesystem layout, resolved relative to the repo root (no hardcoded absolutes)."""

    root: Path = field(default_factory=lambda: Path(__file__).resolve().parents[3])

    @property
    def abr_v2(self) -> Path:
        """The rebuild package root."""
        return self.root / "abr_v2"

    @property
    def artifacts(self) -> Path:
        """Run artifacts (models, datasets, reports); git-ignored."""
        return self.abr_v2 / "artifacts"

    @property
    def traces(self) -> Path:
        """Generated network traces directory."""
        return self.root / "backend" / "experiments" / "traces" / "generated"

    @property
    def scorer(self) -> Path:
        """The committed linear-QoE scorer (single source of truth)."""
        return self.root / "scripts" / "score_linear_qoe.py"


def _repo_root() -> str:
    """Repository root, from this module's location, so the manifest resolves anywhere."""
    return str(Path(__file__).resolve().parents[3])


@dataclass(frozen=True)
class Config:
    """The composed system configuration."""

    seeds: Seeds = field(default_factory=Seeds)
    # The ladder carries the committed encode manifest by default, so the certificate
    # bounds a segment by the heaviest real one and the simulator downloads the actual
    # one. The nominal bitrate * duration model is NOT an upper bound on these encodes:
    # real segments exceed it on every rung by 7.6 to 20.4 percent.
    ladder: LadderConfig = field(default_factory=lambda: LadderConfig.with_real_sizes(_repo_root()))
    features: FeatureConfig = field(default_factory=FeatureConfig)
    model: ModelConfig = field(default_factory=ModelConfig)
    policy: PolicyConfig = field(default_factory=PolicyConfig)
    train: TrainConfig = field(default_factory=TrainConfig)
    eval: EvalConfig = field(default_factory=EvalConfig)
    paths: Paths = field(default_factory=Paths)

    def to_dict(self) -> dict[str, Any]:
        """Serialize for provenance (paths become strings)."""

        def _conv(v: Any) -> Any:
            if isinstance(v, Path):
                return str(v)
            if dataclasses.is_dataclass(v) and not isinstance(v, type):
                return {f.name: _conv(getattr(v, f.name)) for f in dataclasses.fields(v)}
            if isinstance(v, tuple):
                return list(v)
            return v

        return {f.name: _conv(getattr(self, f.name)) for f in dataclasses.fields(self)}

    @classmethod
    def from_yaml(cls, path: str | Path) -> Config:
        """Load a config from YAML, overlaying only the provided fields on the defaults."""
        import yaml  # type: ignore[import-untyped]  # lazy: config is usable on stdlib alone; yaml only for this path

        raw = yaml.safe_load(Path(path).read_text()) or {}
        kwargs: dict[str, Any] = {}
        section_types = {
            "seeds": Seeds, "ladder": LadderConfig, "features": FeatureConfig,
            "model": ModelConfig, "policy": PolicyConfig, "train": TrainConfig, "eval": EvalConfig,
        }
        for name, typ in section_types.items():
            if name in raw and raw[name] is not None:
                section = {k: (tuple(v) if isinstance(v, list) else v) for k, v in raw[name].items()}
                kwargs[name] = typ(**section)
        return cls(**kwargs)


# Every decision knob validation selects per checkpoint, and how to read it back. ONE list,
# used by both the evaluation roster and the serve-contract export. They each used to carry
# their own subset of three (veto, max_up, delta), so a validation-selected resid_window was
# trained, recorded in the checkpoint and then silently ignored by both: harmless for v6,
# which selected the default, and wrong for any checkpoint that does not.
SELECTED_KNOBS: tuple[tuple[str, type], ...] = (
    ("stall_veto_threshold", float), ("max_up", int), ("delta", float),
    ("resid_window", int), ("bound_mode", str), ("horizon_budget", bool),
    ("cold_start_model", bool),
)


def policy_from_meta(base: PolicyConfig, meta: dict[str, Any]) -> PolicyConfig:
    """The deployed policy: base config overridden by every knob the checkpoint selected."""
    kw = {k: cast(meta[k]) for k, cast in SELECTED_KNOBS if meta.get(k) is not None}
    return replace(base, **kw)


# Whether the startup wait is priced like a stall, everywhere: the scorer, the imitation
# teacher, Pensieve's RL reward and the Comyco expert. It is the published form of the linear
# QoE, matching the Pensieve authors' released environment (empty initial buffer), and it is
# the default because a default is what every forgotten call site uses. Results through v6
# were computed startup-blind; set ABR_LEGACY_STARTUP_BLIND=1 to reproduce them exactly.
STARTUP_PRICED: bool = os.environ.get("ABR_LEGACY_STARTUP_BLIND") != "1"

# Real-time playback. A real player cannot download ahead of a full buffer: when the next
# segment would overflow the cap it WAITS while the buffer drains, as the Pensieve authors'
# released environment does. Every result through v11 (and the GPS scores of eb0711a/4be1739)
# was computed without that wait: wall-clock time advanced only by download time, so a
# low-bitrate controller "played" a 236 s video in as little as 25 to 64 s of trace and never
# reached the outages later in the recording. With the wait, a session spans at least its video
# length of real time, so the video is shortened to leave room for startup and stalls inside a
# 240 s window (VIDEO_MARGIN_S), and a session that still runs past the end of its trace
# continues from the trace's start (as Pensieve's environment loops its traces).
# ABR_LEGACY_NO_WAIT=1 reproduces every earlier result exactly.
REAL_TIME_PLAYBACK: bool = os.environ.get("ABR_LEGACY_NO_WAIT") != "1"
VIDEO_MARGIN_S: float = 40.0
