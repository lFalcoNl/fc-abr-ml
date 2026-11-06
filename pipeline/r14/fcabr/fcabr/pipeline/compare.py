"""The compare stage: a descriptive table of arms against a reference arm and the comparators.

    python3 -m fcabr.pipeline compare --runs RUNS_DIR [--spec SPEC.json] [--out OUT.md]

For every arm: the mean of each metric in the slow and normal strata and pooled (0.5 slow + 0.5 normal). Then, paired
per window, the delta of each arm against the reference arm, and the advantage of each release over each advanced
comparator (positive = ML better; for rebuffering and |dSSIM| it is comparator - ML). Both come with a
recording-clustered bootstrap (multinomial recording weights, B and seed in the spec): 95% percentile CI and
z = estimate / bootstrap SD.

The default spec is the R9->R14 release baseline (the experimental stack's ``cand15/rel_table.py``,
``REL_BASELINE_R15.md``), and the output text is the same.
"""

from __future__ import annotations

import glob
import json
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray

Metric = Callable[[Mapping[str, Any]], float]
type F64 = NDArray[np.float64]

METRICS: dict[str, Metric] = {
    "VMAF": lambda m: float(m["vmaf_mean"]),
    "reb": lambda m: float(m["rebuffer_ratio"]),
    "Yin": lambda m: float(m["yin_qoe_bitrate"]),
    "|dSSIM|dB": lambda m: float(m["ssim_db_abs_change"]),
    "sw/min": lambda m: float(m["switch_count"]) / (float(m["n_segments"]) * 2.0 / 60.0),
}
ADVANTAGE_SIGN = {"Yin": 1.0, "reb": -1.0, "VMAF": 1.0, "|dSSIM|dB": -1.0}  # +1: higher is better


@dataclass(frozen=True)
class Spec:
    title: str
    arms: Sequence[tuple[str, str]]  # (label, rows glob relative to the runs directory)
    comparators: Sequence[tuple[str, str]]
    reference: str  # label of the reference arm
    advantage_over: Sequence[str]  # comparator labels for the advantage tables
    metrics: Sequence[str] = ("VMAF", "reb", "Yin", "|dSSIM|dB", "sw/min")
    advantage_metrics: Sequence[str] = ("Yin", "reb", "VMAF", "|dSSIM|dB")
    n: int = 1200
    b: int = 2000
    seed: int = 14
    notes: Sequence[str] = field(default_factory=tuple)

    @staticmethod
    def load(path: Path) -> Spec:
        d = json.loads(path.read_text())
        d["arms"] = [tuple(x) for x in d["arms"]]
        d["comparators"] = [tuple(x) for x in d["comparators"]]
        return Spec(**d)


_REL = "sel_v2imod_relk76/{}.s*of4.jsonl"
RELEASE_BASELINE = Spec(
    title="# R9->R14 release baseline (sim15, SEL 1200 imod, K76, V4; Fugu mode c)",
    arms=[
        ("R9 r9i", _REL.format("rel_R9_r9i")),
        ("R10 r10b", _REL.format("rel_R10_r10b")),
        ("R11/R13 r11c", _REL.format("rel_R11R13_r11c")),
        ("R14a sw15", _REL.format("rel_R14a_sw15")),
        ("R14b pick f100", _REL.format("rel_R14b_pick_f100")),
        ("R9 r9i rung0 (sens.)", _REL.format("rel_R9_r9i_rung0")),
        ("R10 r10b rung0 (sens.)", _REL.format("rel_R10_r10b_rung0")),
        ("R11/R13 r11c rung0 (sens.)", _REL.format("rel_R11R13_r11c_rung0")),
    ],
    comparators=[
        ("Thr", "sel_v2k76imod/dashjs_throughput.s*"),
        ("BOLA", "sel_v2k76imod/dashjs_bola.s*"),
        ("RobustMPC", "sel_v2k76imod/released_robustmpc.s*"),
        ("Fugu (mode c)", "sel_v2_x1ck76/released_fugu.s*"),
    ],
    reference="R14b pick f100",
    advantage_over=["RobustMPC", "Fugu (mode c)"],
)


def load_rows(runs: Path, pattern: str) -> dict[int, dict[str, Any]]:
    rows: dict[int, dict[str, Any]] = {}
    for f in glob.glob(str(runs / pattern)):
        for line in Path(f).read_text().splitlines():
            r = json.loads(line)
            rows[r["i"]] = r
    return rows


class Pooled:
    """Pooled means (0.5 slow + 0.5 normal) under recording-clustered bootstrap weights."""

    def __init__(self, ref: Mapping[int, Mapping[str, Any]], ids: list[int], b: int, seed: int) -> None:
        self.slow = np.array([ref[i]["stratum"] == "slow" for i in ids])
        recs = [ref[i]["name"].split("#")[0] for i in ids]
        uniq = sorted(set(recs))
        pos = {r: j for j, r in enumerate(uniq)}
        idx = np.array([pos[r] for r in recs])
        rng = np.random.default_rng(seed)
        self.weights = np.stack(
            [
                np.bincount(rng.integers(0, len(uniq), len(uniq)), minlength=len(uniq))[idx].astype(float)
                for _ in range(b)
            ]
        )

    def __call__(self, x: F64, w: F64 | None = None) -> Any:
        s = self.slow
        w = np.ones(len(x)) if w is None else w
        return 0.5 * (w[..., s] @ x[s]) / w[..., s].sum(-1) + 0.5 * (w[..., ~s] @ x[~s]) / w[..., ~s].sum(-1)


def _fmt(small: bool, signed: bool) -> str:
    return ("{:+.4f}" if signed else "{:.4f}") if small else ("{:+.2f}" if signed else "{:.2f}")


def table(spec: Spec, runs: Path) -> str:
    data = {lab: load_rows(runs, p) for lab, p in [*spec.arms, *spec.comparators]}
    ref = data[spec.reference]
    ids = sorted(ref)
    if len(ids) != spec.n:
        raise ValueError(f"reference arm has {len(ids)} windows, expected {spec.n}")
    pooled = Pooled(ref, ids, spec.b, spec.seed)
    slow = pooled.slow
    met = [(n, METRICS[n]) for n in spec.metrics]
    labels = [a for a, _ in spec.arms] + [c for c, _ in spec.comparators]
    lines = [
        spec.title,
        "",
        "Levels: slow / normal / pooled (0.5 slow + 0.5 normal). |dSSIM|dB = ssim_db_abs_change; "
        "sw/min = switches per media minute.",
        "",
        "| arm | n | " + " | ".join(f"{n} slow / normal / pooled" for n, _ in met) + " |",
        "|---|---|" + "---|" * len(met),
    ]
    for lab in labels:
        d = data[lab]
        if len(d) != spec.n:
            lines.append(f"| {lab} | {len(d)} | (incomplete) |")
            continue
        cells = []
        for _, f in met:
            x = np.array([f(d[i]["m"]) for i in ids])
            fmt = _fmt(abs(x.mean()) < 1, False)
            cells.append(" / ".join(fmt.format(v) for v in (x[slow].mean(), x[~slow].mean(), pooled(x))))
        lines.append(f"| {lab} | {len(d)} | " + " | ".join(cells) + " |")
    lines += [
        "",
        f"Paired deltas vs {spec.reference} (arm - pick), pooled, recording-clustered bootstrap 95% CI; "
        "slow-only delta in brackets.",
        "",
        "| arm | " + " | ".join(n for n, _ in met) + " |",
        "|---|" + "---|" * len(met),
    ]
    for lab in [a for a, _ in spec.arms if a != spec.reference] + [c for c, _ in spec.comparators]:
        d = data[lab]
        if len(d) != spec.n:
            continue
        cells = []
        for _, f in met:
            x = np.array([f(d[i]["m"]) - f(ref[i]["m"]) for i in ids])
            est, bs = pooled(x), pooled(x, pooled.weights)
            lo, hi = np.percentile(bs, [2.5, 97.5])
            fmt = _fmt(max(abs(lo), abs(hi)) < 1, True)
            cells.append(f"{fmt.format(est)} [{fmt.format(lo)}, {fmt.format(hi)}] ({fmt.format(x[slow].mean())})")
        lines.append(f"| {lab} | " + " | ".join(cells) + " |")
    adv = [(n, METRICS[n], ADVANTAGE_SIGN[n]) for n in spec.advantage_metrics]
    for cl in spec.advantage_over:
        c = data[cl]
        lines += [
            "",
            f"Advantage vs {cl} (positive = ML better; reb and |dSSIM| as comparator - ML), pooled, clustered 95% CI, "
            "z = est / bootstrap SD; slow-only in brackets.",
            "",
            "| release | " + " | ".join(n for n, _, _ in adv) + " |",
            "|---|" + "---|" * len(adv),
        ]
        for lab, _ in spec.arms:
            d = data[lab]
            if len(d) != spec.n:
                continue
            cells = []
            for _, f, sg in adv:
                x = np.array([sg * (f(d[i]["m"]) - f(c[i]["m"])) for i in ids])
                est, bs = pooled(x), pooled(x, pooled.weights)
                lo, hi = np.percentile(bs, [2.5, 97.5])
                z = est / bs.std() if bs.std() > 0 else float("nan")
                fmt = _fmt(max(abs(lo), abs(hi)) < 1, True)
                cells.append(
                    f"{fmt.format(est)} [{fmt.format(lo)}, {fmt.format(hi)}] z {z:.1f} ({fmt.format(x[slow].mean())})"
                )
            lines.append(f"| {lab} | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


@dataclass(frozen=True)
class CellSpec:
    """Cells (ML variants) against comparators on one lower-is-better metric: ML level and advantage (comp - ML)."""

    title: str
    cells: Sequence[tuple[str, str]]  # (label, rows glob)
    comparators: Sequence[tuple[str, str]]
    reference: str  # comparator label whose rows define the windows, strata and recordings
    metric: str  # key of the scored metrics m
    metric_label: str
    b: int = 2000
    seed: int = 14


_E1 = "sel_v2imod_f100k76/srch_{}_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_{}.s*of32.jsonl"
E1_SWITCHPART = CellSpec(
    title="# E1 cells under the new smoothness cell (|dSSIM| switch part), descriptive (f100, SEL 1200 imod K76)",
    cells=[
        (f"{lam}_{suf}", _E1.format(lam, suf))
        for lam, suf in (
            ("l40", "j2"),
            ("l80", "j2"),
            ("l160", "j2"),
            ("l40", "rwa0.5"),
            ("l40", "rwa0.25"),
            ("l40", "rwb6"),
            ("l40", "rw"),
            ("l40", "j2_hys5"),
        )
    ],
    comparators=[
        ("Fugu (mode c)", "sel_v2_x1ck76/released_fugu.s*"),
        ("RobustMPC", "sel_v2k76imod/released_robustmpc.s*"),
    ],
    reference="RobustMPC",
    metric="ssim_db_switch_part",
    metric_label="switch part",
)


def cell_table(spec: CellSpec, runs: Path) -> str:
    comps = {lab: load_rows(runs, p) for lab, p in spec.comparators}
    ref = comps[spec.reference]
    ids = sorted(ref)
    pooled = Pooled(ref, ids, spec.b, spec.seed)
    ones = np.ones(len(ids))
    head = " | ".join(f"adv vs {c.split(' (')[0]}: est [95% CI] z" for c, _ in spec.comparators)
    lines = [
        spec.title,
        "",
        f"| cell | ML {spec.metric_label} (pooled) | {head} |",
        "|---|---|" + "---|" * len(spec.comparators),
    ]
    for label, pattern in spec.cells:
        ml = load_rows(runs, pattern)
        x_ml = np.array([float(ml[i]["m"][spec.metric]) for i in ids])
        cells = []
        for c, _ in spec.comparators:
            d = np.array([float(comps[c][i]["m"][spec.metric]) for i in ids]) - x_ml
            est, bs = pooled(d, ones), pooled(d, pooled.weights)
            lo, hi = np.percentile(bs, [2.5, 97.5])
            cells.append(f"{est:+.4f} [{lo:+.4f}, {hi:+.4f}] z {est / bs.std():.1f}")
        lines.append(f"| {label} | {pooled(x_ml, ones):.4f} | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"
