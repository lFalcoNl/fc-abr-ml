"""The canonical evaluation suite: ten named network scenarios, built deterministically per seed.

Each scenario fixes the channel regime (mean capacity, volatility, deep-fade probability); the seed varies
the realization. The eval pool is ten scenarios crossed with the eight held-out seeds, giving the 80
sessions per controller that the Phase-3 spec calls for. Scenarios span the regimes the audit named as the
honest boundary of the method: abundant-stable (where every controller ties near the ceiling), volatile
(where the smoothing and the LCB matter), and deep-fade (where the anticipatory precursor features and the
certificate matter, and where a genuine information ceiling exists for telemetry-blind controllers).
"""

from __future__ import annotations

from dataclasses import dataclass

from abr.data.traces import Trace, synth_trace


@dataclass(frozen=True)
class Scenario:
    """A named channel regime; the seed supplies the concrete realization."""

    name: str
    mean_kbps: float
    volatility: float
    fade_prob: float
    doc: str


SCENARIOS: tuple[Scenario, ...] = (
    Scenario("fiber", 40000.0, 0.05, 0.00, "abundant and stable; ceiling regime, everyone ties high"),
    Scenario("cable", 18000.0, 0.12, 0.01, "good broadband with mild variation"),
    Scenario("lte_good", 12000.0, 0.20, 0.02, "healthy LTE, moderate volatility"),
    Scenario("lte_congested", 5000.0, 0.35, 0.05, "congested cell, high volatility"),
    Scenario("wifi_home", 9000.0, 0.18, 0.02, "home wifi, occasional interference dips"),
    Scenario("wifi_roaming", 6000.0, 0.45, 0.06, "roaming between APs, very volatile"),
    Scenario("starlink", 8000.0, 0.30, 0.08, "LEO satellite, periodic handover fades"),
    Scenario("cellular_tunnel", 4000.0, 0.30, 0.12, "commute with deep tunnel fades (anticipatable)"),
    Scenario("fourg_commute", 7000.0, 0.28, 0.05, "moving 4G, cell-edge dips"),
    Scenario("throttled", 2500.0, 0.10, 0.01, "hard-throttled link, low but stable"),
)

SCENARIO_NAMES: tuple[str, ...] = tuple(s.name for s in SCENARIOS)


def build_trace(scenario: Scenario, seed: int, duration_s: int = 240) -> Trace:
    """Realize one scenario at one seed as a deterministic trace."""
    return synth_trace(
        name=scenario.name,
        seed=seed,
        duration_s=duration_s,
        mean_kbps=scenario.mean_kbps,
        volatility=scenario.volatility,
        fade_prob=scenario.fade_prob,
    )


def build_suite(seeds: tuple[int, ...], duration_s: int = 240) -> list[Trace]:
    """The full scenario x seed suite as a flat, deterministic list of traces."""
    return [build_trace(sc, seed, duration_s) for sc in SCENARIOS for seed in seeds]


def build_training_suite(
    seeds: tuple[int, ...],
    variants: int = 1,
    duration_s: int = 240,
    forbidden_seeds: frozenset[int] = frozenset(),
) -> list[Trace]:
    """TRAINING-ONLY augmented suite: ``variants`` jittered realizations per (scenario, seed).

    Domain randomization on the training distribution alone: variant 0 is the canonical scenario; variants
    1..K-1 deterministically jitter mean capacity (x0.8..1.2), volatility (x0.85..1.15) and fade
    probability (x0.8..1.3), each realized under a derived trace seed ``seed * 1000 + k``. The EVAL suite
    is untouched (always :func:`build_suite` on the canonical scenarios), and derived seeds are asserted
    to never collide with the forbidden (val + eval) pools, so the train/eval boundary is preserved.
    """
    import random as _random

    from abr.data.traces import _stable_name_hash, synth_trace

    traces: list[Trace] = []
    for sc in SCENARIOS:
        for seed in seeds:
            for k in range(max(1, variants)):
                derived = seed if k == 0 else seed * 1000 + k
                if derived in forbidden_seeds:
                    raise ValueError(f"derived training seed {derived} collides with a forbidden pool")
                if k == 0:
                    traces.append(build_trace(sc, seed, duration_s))
                    continue
                rng = _random.Random(_stable_name_hash(f"{sc.name}|{seed}|{k}"))
                traces.append(synth_trace(
                    name=f"{sc.name}~v{k}",
                    seed=derived,
                    duration_s=duration_s,
                    mean_kbps=sc.mean_kbps * rng.uniform(0.8, 1.2),
                    volatility=sc.volatility * rng.uniform(0.85, 1.15),
                    fade_prob=min(0.25, sc.fade_prob * rng.uniform(0.8, 1.3)),
                ))
    return traces
