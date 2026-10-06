"""Numbers and figures of the RC-ABR v2 paper, computed only from the committed v2 evidence.

Reads evidence/real10/v2/{pool.json, lock.json, test/rows.json, dev/v2_d*/rows.json} and writes
evidence/real10/v2/paper/{numbers.json, fig1..fig5.png}. Nothing here runs a controller or touches the
test again; every value the paper prints comes from numbers.json.

    PYTHONPATH=src python scripts_real10_v2_paper.py
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

from scripts_real10_paper import boot_ci  # noqa: E402

ROOT = Path(__file__).resolve().parent
V2 = ROOT / "evidence" / "real10" / "v2"
OUT = V2 / "paper"
COMP = ["dashjs_throughput", "bola", "dashjs_dynamic", "bba0", "hlsjs", "festive", "robustmpc"]
ML = "rcabr_v2"
SEEDS = [ML, "v2_seed0", "v2_seed1", "v2_seed2", "v2_seed4"]
LABEL = {"dashjs_throughput": "dash.js Throughput", "bola": "BOLA", "dashjs_dynamic": "dash.js DYNAMIC",
         "bba0": "BBA-0", "hlsjs": "hls.js", "festive": "FESTIVE", "robustmpc": "RobustMPC", ML: "RC-ABR v2"}
SC_UA = {"belgium_4g:bicycle": "Бельгія 4G,\nвелосипед", "belgium_4g:foot": "Бельгія 4G,\nпішохід",
         "belgium_4g:train": "Бельгія 4G,\nпотяг", "norway_3g:tram": "Норвегія 3G,\nтрамвай"}
DEV_USED = {"v2_d1": ["v2", "v2_uniform", "v1_locked"], "v2_d3": ["r00", "r05", "x2_r00", "x2_r05"],
            "v2_d4": ["g05", "r00", "x2_g05", "x2_r00", "x15_g05", "x15_r00", "x05_g05"],
            "v2_d5": None, "v2_d6": ["g05_s0", "g05_s1", "g05_s2", "g05_s3", "g05_s4", "ens5_g05"],
            "v2_d7": ["g05_s0", "big", "onp", "onpbig"],
            "v2_d8": ["onpbig_ref", "onpbig1", "onpbig2", "onpbig3", "onpbig4", "huge", "x2_onpbig",
                      "x2_onpbig_r00"]}


def _fired(rows: list[dict[str, Any]], name: str) -> int:
    return int(sum(r["m"][name].get("recal_triggered", 0.0) for r in rows))


def _part(res: dict[str, Any], key: str) -> dict[str, Any]:
    rows = res[f"{key}_rows"]
    num = res["numbers"][key]
    tests = res["tests"][key]
    names = list(rows[0]["m"])
    out: dict[str, Any] = {
        "n": num["n"], "levels": num["levels"], "qoe": num["qoe"], "scenario_qoe": num["scenario_qoe"],
        "wins": {k: len(v) for k, v in num["wins"].items()}, "tests": num["tests"], "tails": num["tails"],
        "metrics": num["metrics"], "strongest": num["strongest"], "gate": tests["gate"], "pairs": tests["pairs"],
        "fired": {n: _fired(rows, n) for n in names if "recal_triggered" in rows[0]["m"][n]},
        "pit": {n: float(np.mean([r["m"][n]["recal_pit_mean"] for r in rows]))
                for n in names if "recal_pit_mean" in rows[0]["m"][n]},
        "scenario_n": {g: sum(1 for r in rows if r["group"] == g) for g in dict.fromkeys(r["group"] for r in rows)},
    }
    out["best_comp_per_scenario"] = {g: max(COMP, key=lambda c, g=g: out["scenario_qoe"][c][g])
                                     for g in out["scenario_n"]}
    return out


def compute() -> dict[str, Any]:
    res = json.loads((V2 / "test" / "rows.json").read_text())
    N: dict[str, Any] = {"lock": res["lock"], "pool": json.loads((V2 / "pool.json").read_text())["pool"],
                         "external": _part(res, "external"), "v1test": _part(res, "v1test"),
                         "streams": res["streams"]}
    dev: dict[str, Any] = {}
    for d, names in DEV_USED.items():
        p = V2 / "dev" / d / "rows.json"
        if not p.exists():
            continue
        r = json.loads(p.read_text())
        q = r["numbers"]["qoe"]
        rows = r["rows"]
        sel = names or [k for k in q if k not in COMP]
        dev[d] = {"n": r["numbers"]["n"], "best_comp_pooled": max(q[c]["pooled"] for c in COMP),
                  "qoe": {k: q[k] for k in sel if k in q},
                  "fired": {k: _fired(rows, k) for k in sel if k in rows[0]["m"]
                            and "recal_triggered" in rows[0]["m"][k]},
                  "gate": r["log"].get("gate", {})}
    N["dev"] = dev
    return N


def _style() -> None:
    plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 9, "axes.spines.top": False,
                         "axes.spines.right": False, "figure.dpi": 200})


def fig_architecture(path: Path) -> None:
    fig, ax = plt.subplots(figsize=(6.8, 3.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.4)
    ax.axis("off")
    boxes = [
        (0.1, 3.8, 2.1, 1.2, "Спостереження:\nпропускна здатність,\nбуфер, щабель"),
        (2.7, 3.8, 2.4, 1.2, "Навчений прогноз\n15 квантилів × 10 горизонтів\n(+ дані власної політики)"),
        (5.6, 3.8, 2.4, 1.2, "MPC з імовірнісним\nобмеженням на рівні\nризику z комірки"),
        (8.5, 3.8, 1.4, 1.2, "Щабель\nбітрейту"),
        (2.7, 1.9, 2.4, 1.2, "Онлайнова\nрекалібрація квантилів\n(вмикає тест калібрування)"),
        (0.1, 0.2, 3.6, 1.3, "Тест калібрування: ставки на PIT,\nмартингал E; спрацьовує, коли\nmax E ≥ 2/δ (нерівність Віля)"),
        (5.6, 0.2, 2.4, 1.3, "Рівні ризику z за\n5 комірками стану;\nz ← z + η(α − зупинка)"),
    ]
    for x, y, w, h, t in boxes:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", fc="#eef3f8", ec="#2b4c6f", lw=1))
        ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=7.3)

    def arrow(a: tuple[float, float], b: tuple[float, float]) -> None:
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=10, lw=1, color="#2b4c6f"))
    arrow((2.2, 4.4), (2.7, 4.4))
    arrow((5.1, 4.4), (5.6, 4.4))
    arrow((8.0, 4.4), (8.5, 4.4))
    arrow((3.9, 3.1), (3.9, 3.8))
    arrow((1.9, 1.5), (3.2, 1.9))
    arrow((9.2, 3.8), (8.0, 1.0))
    arrow((6.8, 1.5), (6.8, 3.8))
    arrow((9.0, 3.8), (3.7, 0.9))
    ax.text(8.25, 2.3, "фактична\nзупинка", fontsize=7, ha="center", color="#2b4c6f")
    ax.text(6.0, 2.95, "фактична пропускна\nздатність сегмента", fontsize=7, ha="center", color="#2b4c6f")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def fig_diffs(N: dict[str, Any], path: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(6.8, 2.8), sharey=True)
    titles = {"external": f"Зовнішні сценарії (n = {N['external']['n']})",
              "v1test": f"Тестові вікна v1 (n = {N['v1test']['n']})"}
    for ax, key in zip(axes, ("external", "v1test"), strict=True):
        t = {x["comp"]: x for x in N[key]["tests"] if x["scope"] == "pooled"}
        comps = [c for c in COMP if c != "bba0"]
        d = [t[c]["diff"] for c in comps]
        lo = [t[c]["diff"] - t[c]["ci"][0] for c in comps]
        hi = [t[c]["ci"][1] - t[c]["diff"] for c in comps]
        ax.barh(range(len(comps)), d, xerr=[lo, hi], color="#c0392b", error_kw={"lw": 0.8})
        ax.set_yticks(range(len(comps)))
        ax.set_yticklabels([LABEL[c] for c in comps])
        ax.axvline(0, color="k", lw=0.6)
        ax.set_title(titles[key], fontsize=9)
        ax.set_xlabel("RC-ABR v2 мінус конкурент, QoE")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def fig_scenarios(N: dict[str, Any], path: Path) -> None:
    E = N["external"]
    sc = list(E["scenario_n"])
    fig, ax = plt.subplots(figsize=(6.4, 2.9))
    x = np.arange(len(sc))
    best = [E["scenario_qoe"][E["best_comp_per_scenario"][k]][k] for k in sc]
    ml = [E["scenario_qoe"][ML][k] for k in sc]
    ax.bar(x - 0.2, best, 0.4, color="#9aa9b8", label="найкращий конкурент у сценарії")
    ax.bar(x + 0.2, ml, 0.4, color="#c0392b", label="RC-ABR v2")
    for i, k in enumerate(sc):
        ax.text(i - 0.2, max(best[i], 0) + 0.3, LABEL[E["best_comp_per_scenario"][k]].replace("dash.js ", ""),
                fontsize=6.5, ha="center", va="bottom", rotation=90)
    ax.set_xticks(x)
    ax.set_xticklabels([SC_UA[k] + f"\n(n = {E['scenario_n'][k]})" for k in sc], fontsize=7)
    ax.axhline(0, color="k", lw=0.5)
    ax.set_ylabel("середня QoE, mu = 16")
    ax.set_ylim(min(min(best), min(ml)) - 1, max(max(best), max(ml)) + 4)
    ax.legend(fontsize=7, frameon=False, loc="upper right")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def fig_stress(N: dict[str, Any], path: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.7), sharey=False)
    var = [("v2_no_recal", "x1"), ("x15_v2_no_recal", "x1,5"), ("x2_v2_no_recal", "x2")]
    gated = {"v2_no_recal": ML, "x15_v2_no_recal": "x15_v2", "x2_v2_no_recal": "x2_v2"}
    titles = {"external": "Зовнішні сценарії", "v1test": "Тестові вікна v1"}
    for ax, key in zip(axes, ("external", "v1test"), strict=True):
        q = N[key]["qoe"]
        x = np.arange(len(var))
        ax.bar(x - 0.2, [q[a]["pooled"] for a, _ in var], 0.4, color="#9aa9b8", label="без рекалібрації")
        ax.bar(x + 0.2, [q[gated[a]]["pooled"] for a, _ in var], 0.4, color="#c0392b",
               label="з рекалібрацією за тестом")
        best = max(q[c]["pooled"] for c in COMP)
        ax.axhline(best, color="k", ls=":", lw=0.8)
        ax.text(2.45, best, "найкращий\nконкурент", fontsize=6.5, va="bottom", ha="right")
        ax.set_xticks(x)
        ax.set_xticklabels([f"прогноз {lab}" for _, lab in var], fontsize=7.5)
        ax.set_title(titles[key], fontsize=9)
        ax.set_ylabel("середня QoE, mu = 16")
    axes[0].legend(fontsize=6.5, frameon=False, loc="lower left")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def fig_cdf(N: dict[str, Any], path: Path) -> None:
    rows = json.loads((V2 / "test" / "rows.json").read_text())["external_rows"]
    fig, ax = plt.subplots(figsize=(5.4, 3.0))
    for n, c, ls in [(ML, "#c0392b", "-"), ("bola", "#2b4c6f", "--"), ("robustmpc", "#7f8c8d", "-."),
                     ("dashjs_throughput", "#e3a857", ":")]:
        v = np.sort([r["m"][n]["qoe"] for r in rows])
        ax.plot(v, np.arange(1, len(v) + 1) / len(v), color=c, ls=ls, lw=1.2, label=LABEL[n])
    ax.set_xlim(-8, 15)
    ax.set_xlabel("QoE сесії, mu = 16")
    ax.set_ylabel("частка сесій")
    ax.legend(fontsize=7, frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    N = compute()
    rows = json.loads((V2 / "test" / "rows.json").read_text())["external_rows"]
    N["external"]["ci_pooled"] = {n: list(boot_ci(np.asarray([r["m"][n]["qoe"] for r in rows])))
                                  for n in COMP + SEEDS}
    (OUT / "numbers.json").write_text(json.dumps(N, indent=1, ensure_ascii=False))
    _style()
    fig_architecture(OUT / "fig1_architecture.png")
    fig_diffs(N, OUT / "fig2_diffs.png")
    fig_scenarios(N, OUT / "fig3_scenarios.png")
    fig_stress(N, OUT / "fig4_stress.png")
    fig_cdf(N, OUT / "fig5_cdf.png")
    print("external pooled", {n: round(N["external"]["qoe"][n]["pooled"], 3) for n in COMP + [ML]})
    print("dev runs", list(N["dev"]))


if __name__ == "__main__":
    main()
