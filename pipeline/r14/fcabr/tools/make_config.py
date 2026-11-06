"""Write fcabr/configs/*.json: the srch_abm candidate (W3, claude/r14-w3) and its successors, as hashed configurations.

Values are the frozen sw15 base (sim14/frozen/sw15_variant.json, seeds ml_s0..ml_s4) plus the srch_abm levers
(cand15/variants15_abm.json): srch lam 40, H 6, beam 1, P05/P20/P50 weighted 0.5/0.3/0.2, terminal value 2/s (cap 20 s),
rq calibration (mode cond = "regime"), srch_abm (the rollout model uses the controller's own abandonment rule).
srch_abm_rqall = srch_abm with one calibration map for every decision (W3 lever rq_mode all, V3): no regime label.
srch_abm_rqbins1 = srch_abm with the map of the forecaster's level tercile (W3 rq_mode bins, rq_bins_x 1; accepted V3).
srch_abm_rqbins1_never_j2 = rqbins1 + no abandonment (W3 ab_rule never: world, rollout model and browser) + continuation
jumps of up to 2 rungs (W3 srch_jump 2); accepted E1+E2.
srch_abm_rqbins1_never_j2_k76 = never_j2 planning to the end of the 76-segment video (W3 R15_PLAN_K=76).
srch_abm_rqbins1_never_j2_k76_f100 = k76 with the clean forecaster f100 and its own level-bin map (once exported).
srch_abm_rqbins1_never_j2_k76_f100_traj16 = the f100 pick with R15 N1' (16 empirical rank-trajectory paths, equal
weights; W3 srch_traj 16), searched by the vectorised engine.
srch_abm_rqbins1_never_j2_k76_f100_fs = the f100 pick with R15 N3 (fastSwitch on/off per decision; W3 srch_fs 1).
srch_abm_rqbins1_never_j2_k76_f100_fs_swk{5.15,5.59,11.18} = N3 + N3c (switch cost kappa VMAF points per dB of |dSSIM|,
table data/ssim_table.json; W3 srch_swk; 5.15 = the first kappa, 5.59 / 11.18 = W3's redo after the fs_replay fix).
srch_abm_rqbins1_never_j2_k76_r150 = the k76 pick with the R15-0 forecaster r150 and its own map; _fs_rdk0.000529 adds
N3 and the N3c-B re-download price (W3 srch_rdk), _fs_swk5.59_rdk0.000529 is N3c-B v1, and
_fs_swk{4.85,9.7}_rdk0.000529_swr are the N8 cells (X2 srch_swr: the switch cost on every continuation switch too);
_fs_swk9.7_rdk0.000529_swr_tbk0.000126 = N3c-B3, the R15 candidate (N8 kappa 9.7 + total-kbit price, W3 srch_tbk);
..._batch = the same configuration searched by the vectorised engine.

    PYTHONPATH=. python3 tools/make_config.py [NAME ...]        (all configurations, or only the named ones)
"""

from __future__ import annotations

import dataclasses
import hashlib
import math
import sys
from pathlib import Path

from fcabr.config import (
    AbandonConfig,
    Config,
    ForecastConfig,
    ObjectiveConfig,
    PlannerConfig,
    PlayerConfig,
    RiskConfig,
    dump_config,
)

PKG = Path(__file__).resolve().parents[1] / "fcabr"


def sha(rel: str) -> str:
    return hashlib.sha256((PKG / rel).read_bytes()).hexdigest()


def pin(cfg: Config) -> Config:
    """``cfg`` with ``files_sha256`` = the media table, the calibration map and every seed's weight files."""
    n = len(cfg.abandon.thresholds)
    files = ["data/media.json", f"data/{cfg.forecast.calibration}"]
    files += [f"models/{t.format(seed=s)}" for t in (cfg.forecast.model, cfg.abandon.model) for s in range(n)]
    return dataclasses.replace(cfg, files_sha256={f: sha(f) for f in files})


def forecaster(cfg: Config, name: str, tag: str, calibration: str) -> Config:
    """``cfg`` with the forecaster ``tag`` and its own calibration map."""
    fc = dataclasses.replace(cfg.forecast, model=f"forecaster_{tag}_s{{seed}}.npz", calibration=calibration)
    return pin(dataclasses.replace(cfg, name=name, forecast=fc))


def switch_cost(cfg: Config, kappa: float) -> Config:
    """``cfg`` with the N3c switch cost ``kappa`` (VMAF points per dB of |dSSIM|, data/ssim_table.json)."""
    pl = dataclasses.replace(cfg.planner, switch_cost_per_db=kappa, switch_table="ssim_table.json")
    files = {**cfg.files_sha256, "data/ssim_table.json": sha("data/ssim_table.json")}
    return dataclasses.replace(cfg, name=f"{cfg.name}_swk{kappa:g}", planner=pl, files_sha256=files)


def kbit_price(cfg: Config, rdk: float) -> Config:
    """``cfg`` with the N3c-B re-download price ``rdk`` (VMAF points per re-downloaded kbit)."""
    ob = dataclasses.replace(cfg.objective, redownload_price_per_kbit=rdk)
    return dataclasses.replace(cfg, name=f"{cfg.name}_rdk{rdk:g}", objective=ob)


def main() -> None:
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
            model="forecaster_g8c_s{seed}.npz",
            calibration="calibration_g8c_cond.json",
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
        risk=RiskConfig(
            model="quantile_paths",
            quantiles=(0.05, 0.2, 0.5),
            weights=(0.5, 0.3, 0.2),
            scenario_s=128,
            min_scenario_kbps=1.0,
            n_paths=0,
            pool="",
            pool_horizons_s=(),
        ),
        objective=ObjectiveConfig(model="vmaf_stall", stall_price=40.0, terminal_value_per_s=2.0, terminal_cap_s=20.0),
        planner=PlannerConfig(horizon=6, beam=1, jump=1, engine="scalar"),
    )
    cfg = pin(cfg)
    rqall = pin(
        dataclasses.replace(
            cfg, name="srch_abm_rqall", forecast=dataclasses.replace(cfg.forecast, calibration_mode="all")
        )
    )
    rqbins = forecaster(cfg, "srch_abm_rqbins1", "g8c", "calibration_g8c_bins.json")
    rqbins = dataclasses.replace(rqbins, forecast=dataclasses.replace(rqbins.forecast, calibration_mode="level_bins"))
    never_j2 = dataclasses.replace(
        rqbins,
        name="srch_abm_rqbins1_never_j2",
        abandon=dataclasses.replace(rqbins.abandon, rule="never"),
        planner=dataclasses.replace(rqbins.planner, jump=2),
    )
    never_j2_k76 = dataclasses.replace(
        never_j2, name="srch_abm_rqbins1_never_j2_k76", player=dataclasses.replace(never_j2.player, n_segments=76)
    )
    out = [cfg, rqall, rqbins, never_j2, never_j2_k76]
    if (PKG / "data" / "calibration_f100_bins.json").exists():  # the clean forecaster with its own map (AUDIT_ML_R3 D3)
        pick = forecaster(never_j2_k76, "srch_abm_rqbins1_never_j2_k76_f100", "f100", "calibration_f100_bins.json")
        traj = dataclasses.replace(
            pick,
            name="srch_abm_rqbins1_never_j2_k76_f100_traj16",
            risk=dataclasses.replace(
                pick.risk,
                model="trajectory_paths",
                n_paths=16,
                pool="traj_pool_n1p.npz",
                pool_horizons_s=(2.0, 3.0, 4.0, 6.0, 8.0, 12.0, 16.0),
            ),
            planner=dataclasses.replace(pick.planner, engine="batch"),
        )
        traj = dataclasses.replace(
            traj, files_sha256={**traj.files_sha256, "data/traj_pool_n1p.npz": sha("data/traj_pool_n1p.npz")}
        )
        n3 = dataclasses.replace(
            pick,
            name="srch_abm_rqbins1_never_j2_k76_f100_fs",
            planner=dataclasses.replace(pick.planner, fast_switch_action=True),
        )
        n3c = [switch_cost(n3, kappa) for kappa in (5.15, 5.59, 11.18)]
        out += [pick, traj, n3, *n3c]
    if (PKG / "data" / "calibration_r150_bins.json").exists():  # R15-0: the r150 forecaster with its own map
        r150 = forecaster(never_j2_k76, "srch_abm_rqbins1_never_j2_k76_r150", "r150", "calibration_r150_bins.json")
        r150_fs = dataclasses.replace(
            r150, name=f"{r150.name}_fs", planner=dataclasses.replace(r150.planner, fast_switch_action=True)
        )
        out += [r150, kbit_price(r150_fs, 0.000529), kbit_price(switch_cost(r150_fs, 5.59), 0.000529)]
        for kappa in (4.85, 9.7):  # N8: consistent switch cost (X2)
            c = kbit_price(switch_cost(r150_fs, kappa), 0.000529)
            out.append(
                dataclasses.replace(
                    c, name=f"{c.name}_swr", planner=dataclasses.replace(c.planner, switch_cost_in_rollout=True)
                )
            )
        b3 = out[-1]  # N3c-B3 (the R15 candidate): N8 kappa 9.7 + the total-kbit price (W3 srch_tbk)
        b3 = dataclasses.replace(
            b3, name=f"{b3.name}_tbk0.000126", objective=dataclasses.replace(b3.objective, total_kbit_price=0.000126)
        )
        # the same decisions from the vectorised engine (bit-identical; lower latency)
        out += [
            b3,
            dataclasses.replace(b3, name=f"{b3.name}_batch", planner=dataclasses.replace(b3.planner, engine="batch")),
        ]
    only = set(sys.argv[1:])
    for c in out:
        if only and c.name not in only:
            continue
        dump_config(c, PKG / "configs" / f"{c.name}.json")
        print(c.name, c.sha256)


if __name__ == "__main__":
    main()
