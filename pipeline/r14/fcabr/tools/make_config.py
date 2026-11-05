"""Write fcabr/configs/*.json: the srch_abm candidate (W3, claude/r14-w3) and its successors, as hashed configurations.

Values are the frozen sw15 base (sim14/frozen/sw15_variant.json, seeds ml_s0..ml_s4) plus the srch_abm levers
(cand15/variants15_abm.json): srch lam 40, H 6, beam 1, P05/P20/P50 weighted 0.5/0.3/0.2, terminal value 2/s (cap 20 s),
rq calibration (mode cond = "regime"), srch_abm (the rollout model uses the controller's own abandonment rule).
srch_abm_rqall = srch_abm with one calibration map for every decision (W3 lever rq_mode all, V3): no regime label.
srch_abm_rqbins1 = srch_abm with the map of the forecaster's level tercile (W3 rq_mode bins, rq_bins_x 1; accepted V3).
srch_abm_rqbins1_never_j2 = rqbins1 + no abandonment (W3 ab_rule never: world, rollout model and browser) + continuation
jumps of up to 2 rungs (W3 srch_jump 2); accepted E1+E2.
srch_abm_rqbins1_never_j2_k76 = never_j2 planning to the end of the 76-segment video (W3 R15_PLAN_K=76).
"""

from __future__ import annotations

import dataclasses
import hashlib
import math
from pathlib import Path

from fcabr.config import AbandonConfig, Config, ForecastConfig, PlannerConfig, PlayerConfig, dump_config

PKG = Path(__file__).resolve().parents[1] / "fcabr"


def sha(rel: str) -> str:
    return hashlib.sha256((PKG / rel).read_bytes()).hexdigest()


def main() -> None:
    files = ["data/media.json", "data/calibration.json"] + [
        f"models/{k}_s{s}.npz" for k in ("forecaster", "trigger") for s in range(5)
    ]
    cfg = Config(
        name="srch_abm",
        player=PlayerConfig(
            n_segments=50,
            first_rung=2,
            startup_buffer_s=2.0,
            buffer_target_s=12.0,
            top_buffer_target_s=30.0,
            safe_factor=1.5,
            abandon_lock_s=10.0,
            quality_change_s=0.36,
            abandon_lock_frac=0.9,
        ),
        forecast=ForecastConfig(
            model="forecaster_s{seed}.npz",
            calibration="calibration.json",
            calibration_mode="regime",
            regime_slow_mean4_kbps=1500.0,
            regime_slow_median_kbps=6000.0,
        ),
        abandon=AbandonConfig(
            rule="learned",
            model="trigger_s{seed}.npz",
            thresholds=(0.24, 0.2, 0.19, 0.22, 0.19),
            threshold_scale=1.5,
            margin_s=0.0,
            queue_fill=0.5,
            guard_s=math.inf,
            min_k_s=1.0,
            steady_min_k_s=1.0,
            persist=1,
            refetch_rung=0,
            queue_s=0.5,
            queue_min_kbit=64_000 * 8 / 1000,
            queue_max_kbit=4_000_000 * 8 / 1000,
            cost_fill=0.5,
        ),
        planner=PlannerConfig(
            stall_price=40.0,
            horizon=6,
            beam=1,
            jump=1,
            quantiles=(0.05, 0.2, 0.5),
            weights=(0.5, 0.3, 0.2),
            terminal_value_per_s=2.0,
            terminal_cap_s=20.0,
            scenario_s=128,
            min_scenario_kbps=1.0,
        ),
        files_sha256={f: sha(f) for f in files},
    )
    rqall = dataclasses.replace(
        cfg, name="srch_abm_rqall", forecast=dataclasses.replace(cfg.forecast, calibration_mode="all")
    )
    rqbins = dataclasses.replace(
        cfg,
        name="srch_abm_rqbins1",
        forecast=dataclasses.replace(cfg.forecast, calibration="calibration_bins.json", calibration_mode="level_bins"),
        files_sha256={
            ("data/calibration_bins.json" if f == "data/calibration.json" else f): h
            for f, h in cfg.files_sha256.items()
        },
    )
    rqbins = dataclasses.replace(rqbins, files_sha256={f: sha(f) for f in rqbins.files_sha256})
    never_j2 = dataclasses.replace(
        rqbins,
        name="srch_abm_rqbins1_never_j2",
        abandon=dataclasses.replace(rqbins.abandon, rule="never"),
        planner=dataclasses.replace(rqbins.planner, jump=2),
    )
    never_j2_k76 = dataclasses.replace(
        never_j2, name="srch_abm_rqbins1_never_j2_k76", player=dataclasses.replace(never_j2.player, n_segments=76)
    )
    for c in (cfg, rqall, rqbins, never_j2, never_j2_k76):
        dump_config(c, PKG / "configs" / f"{c.name}.json")
        print(c.name, c.sha256)


if __name__ == "__main__":
    main()
