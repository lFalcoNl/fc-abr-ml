"""Collect the numbers behind the README charts into chart_data.json.

Usage: extract_data.py DATA_DIR PILOT3_JSON
DATA_DIR is paper_uk/figures/data on branch claude/paper-uk-r19; PILOT3_JSON is pipeline/r20/pilot3/pilot3.json.
Only committed summary files are read.
"""

import hashlib
import json
import sys
from pathlib import Path

BASELINES = ("dashjs_throughput", "dashjs_bola", "robustmpc", "fugu")
ARMS = ("ml", *BASELINES)
QOE = "yin_qoe_bitrate"
SHARES = ("any_stall", "stall_over_2s", "stall_over_10s")


def interval(value: float, ci: list[float], scale: float = 1.0) -> dict[str, float]:
    return {"value": value * scale, "low": ci[0] * scale, "high": ci[1] * scale}


def percent_of(value: float, ci: list[float], base: float) -> dict[str, float]:
    return interval(value, ci, 100 / base)


def gain_by_network(gate: dict, mix: dict) -> dict:
    """QoE advantage as a percentage of each baseline's mean: whole sample, both strata, natural mix."""
    advantage = gate["secondary"]["metrics"][QOE]["ml_advantage"]
    natural = gate["natural_mix"]["metrics"][QOE]
    arms = gate["secondary"]["metrics"][QOE]["arms"]
    means = mix["metrics"][QOE]
    out: dict[str, dict] = {"all": {}, "slow": {}, "normal": {}, "natural": {}}
    for b in BASELINES:
        out["all"][b] = percent_of(advantage[b]["mean"], advantage[b]["ci95"], arms[b]["mean"])
        out["natural"][b] = percent_of(natural[b]["mean"], natural[b]["ci95"], means[b]["natural_mean"])
        for stratum in ("slow", "normal"):
            test = gate["strata_primary"][stratum]["tests"][f"{b}:{QOE}"]
            out[stratum][b] = percent_of(test["advantage"], test["ci95"], means[b][f"{stratum}_mean"])
    return out


def vmaf_gain(gate: dict) -> dict:
    metrics = gate["secondary"]["metrics"]
    return {
        m: {b: interval(metrics[m]["ml_advantage"][b]["mean"], metrics[m]["ml_advantage"][b]["ci95"]) for b in BASELINES}
        for m in ("vmaf_mean", "vmaf_p5")
    }


def session_means(gate: dict) -> dict:
    metrics = gate["secondary"]["metrics"]
    return {m: {a: interval(metrics[m]["arms"][a]["mean"], metrics[m]["arms"][a]["ci95"]) for a in ARMS}
            for m in ("stall_count", "switch_count", "p1203_o46")}


def pilot(table: dict) -> dict:
    """R20b minus R19n in browser pilot 3: QoE in % of R19n, share of sessions with a stall in points."""
    out = {}
    for stratum in ("slow", "normal"):
        qoe, stall = (table[stratum]["metrics"][m] for m in ("yin_qoe", "any_stall"))
        out[stratum] = {"qoe_percent": percent_of(qoe["diff"], [qoe["lo"], qoe["hi"]], qoe["ml"]),
                        "stall_points": interval(stall["diff"], [stall["lo"], stall["hi"]], 100)}
    return out


def main(data_dir: Path, pilot_path: Path) -> None:
    names = ("gate_ml.json", "gate_r19n.json", "natural_mix_arms.json", "qoe_decomposition.json", "session_shares.json")
    raw = {n: json.loads((data_dir / n).read_text()) for n in names}
    gate, terms = raw["gate_ml.json"]["gate"]["analysis"], raw["qoe_decomposition.json"]
    shares = raw["session_shares.json"]["shares"]
    result = {
        "sources_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                           for p in [*(data_dir / n for n in names), pilot_path]},
        "qoe_gain_percent": gain_by_network(gate, raw["natural_mix_arms.json"]),
        "vmaf_gain_points": vmaf_gain(gate),
        "session_means": session_means(gate),
        "session_share_percent": {s: {a: interval(shares[s][a]["share"], shares[s][a]["ci95"], 100) for a in ARMS}
                                  for s in SHARES},
        "qoe_terms": {"terms": terms["terms"], "advantage": terms["strata"]["pooled"]["advantage"]},
        "primary_z": {"browser": raw["gate_ml.json"]["gate"]["primary_z"], "simulator": raw["gate_r19n.json"]["primary_z"]},
        "r20_pilot3": pilot(json.loads(pilot_path.read_text())["pilot"]["table"]),
    }
    (Path(__file__).parent / "chart_data.json").write_text(json.dumps(result, indent=1) + "\n")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
