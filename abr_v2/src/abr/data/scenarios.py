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
