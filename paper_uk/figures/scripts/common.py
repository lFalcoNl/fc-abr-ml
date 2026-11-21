"""Shared style and data access for the article figures (matplotlib, DejaVu Sans, greyscale-safe)."""

from __future__ import annotations

import csv
import gzip
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

FIG = Path(__file__).resolve().parents[1]
DATA = FIG / "data"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.titlesize": 9.5,
        "axes.labelsize": 9,
        "legend.fontsize": 8,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "svg.fonttype": "none",
        "hatch.linewidth": 0.6,
    }
)

COMPS = ["dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]
LABEL = {
    "ml": "FC-ABR",
    "r19n": "FC-ABR",
    "r15": "попередня версія",
    "dashjs_throughput": "ThroughputRule",
    "dashjs_bola": "BOLA",
    "robustmpc": "RobustMPC",
    "fugu": "Fugu",
}
# greyscale-safe: distinct grey levels + hatching / line styles
GREY = {
    "ml": "0.05",
    "r19n": "0.05",
    "r15": "0.45",
    "dashjs_throughput": "0.80",
    "dashjs_bola": "0.62",
    "robustmpc": "0.40",
    "fugu": "0.92",
}
HATCH = {"dashjs_throughput": "///", "dashjs_bola": "\\\\\\", "robustmpc": "xxx", "fugu": "...", "ml": "", "r19n": ""}
LSTYLE = {
    "ml": "-",
    "r19n": "-",
    "r15": (0, (1, 1)),
    "dashjs_throughput": (0, (6, 2)),
    "dashjs_bola": (0, (3, 1, 1, 1)),
    "robustmpc": (0, (1, 1.5)),
    "fugu": (0, (5, 1, 1, 1, 1, 1)),
}
LCOLOR = {
    "ml": "0.0",
    "r19n": "0.0",
    "r15": "0.35",
    "dashjs_throughput": "0.55",
    "dashjs_bola": "0.35",
    "robustmpc": "0.45",
    "fugu": "0.25",
}
MARK = {"ml": "o", "r19n": "o", "r15": "s", "dashjs_throughput": "v", "dashjs_bola": "^", "robustmpc": "D", "fugu": "x"}

METRIC_UA = {
    "yin_qoe_bitrate": "QoE (Yin, бітова швидкість)",
    "rebuffer_ratio": "Частка зупинок (rebuffer ratio)",
    "vmaf_mean": "VMAF, середнє",
    "vmaf_p5": "VMAF, межа найгірших 5 %",
    "p1203_o46": "ITU-T P.1203 (O.46)",
    "stall_count": "Кількість зупинок",
    "stall_duration_s": "Сумарна тривалість зупинок",
    "startup_time_s": "Час запуску",
    "delivered_bitrate_kbps": "Доставлена бітова швидкість",
    "switch_count": "Кількість перемикань",
    "switch_magnitude_rungs": "Величина перемикань (рівні якості)",
    "switch_magnitude_kbps": "Величина перемикань (кбіт/с)",
    "yin_qoe_vmaf": "QoE (Yin, VMAF)",
    "worst_stall_s": "Найдовша зупинка",
    "worst_segment_vmaf": "Найгірший сегмент, VMAF",
    "worst_segment_bitrate_kbps": "Найгірший сегмент, бітова швидкість",
    "worst_switch_step_rungs": "Найбільший крок перемикання",
    "redownload_bytes": "Повторно завантажені байти",
    "total_bytes": "Обсяг даних",
    "ssim_db_mean": "SSIM (дБ), середнє",
    "ssim_db_abs_change": "Зміна SSIM (дБ)",
    "puffer_objective": "Цільова функція Puffer",
    "ssim_db_switch_part": "Зміна SSIM від перемикань",
}


def load(name: str) -> dict:
    return json.loads((DATA / name).read_text())


def browser_gate() -> dict:
    return load("gate_ml.json")["gate"]


def sim_gate() -> dict:
    return load("gate_r19n.json")


def secondary(g: dict) -> dict:
    return g["analysis"]["secondary"]["metrics"]


def pct(metrics: dict, m: str, c: str) -> tuple[float, float, float]:
    """FC-ABR advantage over comparator c as % of the comparator mean (+ = FC-ABR better), with the
    95% clustered-bootstrap CI of the advantage scaled by the same comparator mean."""
    a = metrics[m]["ml_advantage"][c]
    base = abs(metrics[m]["arms"][c]["mean"])
    return 100 * a["mean"] / base, 100 * a["ci95"][0] / base, 100 * a["ci95"][1] / base


def sim_rows() -> list[dict]:
    with gzip.open(DATA / "sim_per_window.csv.gz", "rt") as f:
        return list(csv.DictReader(f))


def save(fig, stem: str) -> None:
    for ext in ("png", "svg"):
        fig.savefig(FIG / f"{stem}.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("wrote", stem)
