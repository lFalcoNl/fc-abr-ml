"""The hard-scenario suite (HARD_SCENARIO_RULE.md).

"Hard" is the label the regime study (evidence/v12/regime_study_report.md) already gives five of the ten
synthetic environment types: the volatile / fading ones, where the clairvoyant ceiling leaves 1 to 3
QoE of room and every controller scores near zero. The other five (fiber, cable, lte_good, wifi_home,
throttled) are stable or moderate and are not part of this study.

Seed pools (disjoint from train 7/42/123/999 and their derived variants, val 5/19/31/53, eval 8..91):
* DEV_SEEDS 300..339: development; the regime study scored them once, V13_PHASE_DECLARATION.md made
  them open development data. Everything here may be tuned and selected on them.
* CONFIRM_SEEDS 400..439: reserved by V13_PHASE_DECLARATION.md; scored ONCE, after the rule and the
  frozen configuration are committed.
"""

from __future__ import annotations

from abr.data.scenarios import SCENARIOS, build_trace
from abr.data.traces import Trace

HARD_TYPES: tuple[str, ...] = ("fourg_commute", "starlink", "wifi_roaming", "lte_congested", "cellular_tunnel")
DEV_SEEDS: tuple[int, ...] = tuple(range(300, 340))
CONFIRM_SEEDS: tuple[int, ...] = tuple(range(400, 440))


def hard_suite(seeds: tuple[int, ...], duration_s: int = 240) -> list[tuple[str, Trace]]:
    """(type, trace) for every hard type x seed, type-major."""
    by_name = {s.name: s for s in SCENARIOS}
    return [(name, build_trace(by_name[name], seed, duration_s)) for name in HARD_TYPES for seed in seeds]
