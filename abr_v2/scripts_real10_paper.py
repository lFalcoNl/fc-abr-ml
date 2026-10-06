"""Numbers and figures of the real-scenario paper, computed only from the committed evidence.

Reads evidence/real10/{scenarios.json, test/rows.json, dev/d*/rows.json} and writes
evidence/real10/paper/{numbers.json, fig1..fig5.png}. Nothing here runs a controller or touches the test
split again; every value the paper prints comes from numbers.json (see NUMBERS_MAP.md and
scripts_real10_paper_check.py, which re-derives the key values from test/report.md independently).

    PYTHONPATH=src python scripts_real10_paper.py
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
from scipy import stats  # noqa: E402

ROOT = Path(__file__).resolve().parent
EV = ROOT / "evidence" / "real10"
OUT = EV / "paper"
COMP = ["dashjs_throughput", "bola", "dashjs_dynamic", "bba0", "hlsjs", "festive", "robustmpc"]
ML = "riskctl_ml"
ABL = ["riskctl_seed1", "riskctl_seed2", "riskctl_fixed_level", "riskctl_quantile_mpc", "riskctl_classical_forecast"]
LEVELS = ("easy", "medium", "hard")
LABEL = {"dashjs_throughput": "dash.js Throughput", "bola": "BOLA", "dashjs_dynamic": "dash.js DYNAMIC",
         "bba0": "BBA-0", "hlsjs": "hls.js", "festive": "FESTIVE", "robustmpc": "RobustMPC",
         ML: "RC-ABR (запропонований)", "riskctl_seed1": "RC-ABR, зерно 1", "riskctl_seed2": "RC-ABR, зерно 2",
         "riskctl_fixed_level": "без онлайнового контролю", "riskctl_quantile_mpc": "квантильний MPC",
         "riskctl_classical_forecast": "класичний прогноз"}
SC_UA = {"belgium_4g:car": "Бельгія 4G, авто", "belgium_4g:bus": "Бельгія 4G, автобус",
         "belgium_4g:tram": "Бельгія 4G, трамвай", "ireland_5g:static": "Ірландія 5G, нерухомо",
         "norway_3g:bus": "Норвегія 3G, автобус", "norway_3g:train": "Норвегія 3G, потяг",
         "ireland_5g:driving": "Ірландія 5G, авто", "norway_3g:ferry": "Норвегія 3G, пором",
         "norway_3g:metro": "Норвегія 3G, метро", "norway_3g:car": "Норвегія 3G, авто"}
REG_UA = {"global": "загалом", "low_level": "низька пропускна здатність", "volatile": "нестабільний канал",
          "after_stall": "після зупинки", "low_buffer": "низький буфер"}


def bh(p: np.ndarray) -> np.ndarray:
    """Benjamini-Hochberg, identical to scripts_hard_report.bh."""
    o = np.argsort(p)
    adj = np.empty(len(p))
    run = 1.0
    for i in range(len(p) - 1, -1, -1):
        run = min(run, p[o[i]] * len(p) / (i + 1))
        adj[o[i]] = run
    return adj


def boot_ci(d: np.ndarray, n: int = 10000, seed: int = 0) -> tuple[float, float]:
    """Same bootstrap as scripts_real10.bootstrap_ci."""
    rng = np.random.default_rng(seed)
    means = d[rng.integers(0, len(d), size=(n, len(d)))].mean(axis=1)
    return float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def compute() -> dict[str, Any]:
    scen = json.loads((EV / "scenarios.json").read_text())["scenarios"]
    test = json.loads((EV / "test" / "rows.json").read_text())
    rows = test["rows"]
    level = {s["key"]: s["level"] for s in scen}
    names = COMP + [ML] + ABL
    v = {n: np.asarray([r["m"][n]["qoe"] for r in rows]) for n in names}
    lv = np.asarray([level[r["group"]] for r in rows])
    grp = np.asarray([r["group"] for r in rows])
    N: dict[str, Any] = {"n_sessions": len(rows), "n_level": {lvl: int((lv == lvl).sum()) for lvl in LEVELS}}
    N["scenarios"] = [{"key": s["key"], "level": s["level"], "recordings": s["recordings"],
                       "outage": s["outage_share"], "cov": s["cov"], "median_kbps": s["median_kbps"],
                       "index": s["index"], "windows": s["windows_by_split"]} for s in scen]
    N["qoe"] = {n: {"pooled": float(v[n].mean()), **{lvl: float(v[n][lv == lvl].mean()) for lvl in LEVELS},
                    **{s["key"]: float(v[n][grp == s["key"]].mean()) for s in scen}} for n in names}
    # pre-registered tests: scopes pooled + levels, 7 competitors, BH over the 28 tests
    tests = []
    for scope in ("pooled",) + LEVELS:
        m = np.ones(len(rows), bool) if scope == "pooled" else lv == scope
        for c in COMP:
            d = v[ML][m] - v[c][m]
            tests.append({"scope": scope, "comp": c, "diff": float(d.mean()), "won": int((d > 0).sum()),
                          "n": int(m.sum()), "p_t": float(stats.ttest_1samp(d, 0.0).pvalue),
                          "p_w": float(stats.wilcoxon(d).pvalue) if np.any(d != 0) else 1.0,
                          "ci": boot_ci(d)})
    for t, a, b in zip(tests, bh(np.asarray([t["p_t"] for t in tests])), bh(np.asarray([t["p_w"] for t in tests])),
                       strict=True):
        t["p_t_adj"], t["p_w_adj"] = float(a), float(b)
    N["tests"] = tests
    best = {s["key"]: max(COMP, key=lambda c: N["qoe"][c][s["key"]]) for s in scen}
    N["best_comp_per_scenario"] = best
    N["wins"] = {n: [s["key"] for s in scen if N["qoe"][n][s["key"]] > N["qoe"][best[s["key"]]][s["key"]]]
                 for n in [ML] + ABL}
    N["best_comp_pooled"] = max(COMP, key=lambda c: N["qoe"][c]["pooled"])
    keys = ["rebuffer_s", "stall_events", "any_stall", "startup_s", "bitrate_mbps", "switches", "p1203_o46",
            "hd_share", "utilization", "qoe_mu4.3", "qoe_mu50"]
    N["metrics"] = {n: {k: float(np.mean([r["m"][n][k] for r in rows])) for k in keys} for n in names}
    N["streams"] = {name: res["all scenarios, one client"] for name, res in test["streams"].items()}
    N["stream_per_scenario_holds"] = {name: all(g["holds"] for k, res in [(k, r) for k, r in sc.items()]
                                                for g in res.values())
                                      for name, sc in test["streams"].items()}
    # development: validation wins and pooled QoE per run (as logged in DEVELOPMENT.md)
    dev = {}
    for run in ("d1", "d2", "d3", "d4"):
        d = json.loads((EV / "dev" / run / "rows.json").read_text())
        drows = d["rows"]
        dn = list(drows[0]["m"])
        dm = {n: {s["key"]: float(np.mean([r["m"][n]["qoe"] for r in drows if r["group"] == s["key"]])) for s in scen}
              for n in dn}
        bc = {s["key"]: max(COMP, key=lambda c: dm[c][s["key"]]) for s in scen}
        dev[run] = {n: {"wins": sum(dm[n][k] > dm[bc[k]][k] for k in bc),
                        "pooled": float(np.mean([r["m"][n]["qoe"] for r in drows]))} for n in dn if n not in COMP}
        dev[run]["_best_comp_pooled"] = max(float(np.mean([r["m"][c]["qoe"] for r in drows])) for c in COMP)
        dev[run]["_n_val"] = len(drows)
        if "streams" in d["log"]:
            dev[run]["_streams"] = {k: s["all scenarios, one client"] for k, s in d["log"]["streams"].items()}
    N["dev"] = dev
    N["lock"] = test["lock"]
    return N


def _style() -> None:
    plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 9, "axes.spines.top": False,
                         "axes.spines.right": False, "figure.dpi": 200})


def fig_architecture(path: Path) -> None:
    fig, ax = plt.subplots(figsize=(6.6, 3.3))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis("off")
    boxes = {
        "obs": (0.1, 3.4, 2.2, 1.2, "Спостереження\nпропускна здатність,\nбуфер, щабель"),
        "net": (2.8, 3.4, 2.3, 1.2, "Навчений прогноз\n15 квантилів ×\n10 горизонтів"),
        "mpc": (5.6, 3.4, 2.3, 1.2, "MPC з імовірнісним\nобмеженням\n(рівень ризику z)"),
        "rung": (8.3, 3.4, 1.6, 1.2, "Щабель\nбітрейту"),
        "loss": (5.6, 0.4, 2.3, 1.3, "Чи сталася\nзупинка на\nсегменті?"),
        "z": (2.0, 0.4, 3.1, 1.3, "Онлайнові рівні ризику\nz та z_g для режимів\nz ← z + η(α − зупинка)"),
    }
    for _, (x, y, w, h, t) in boxes.items():
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", fc="#eef3f8", ec="#2b4c6f", lw=1))
        ax.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=8)

    def arrow(a: tuple[float, float], b: tuple[float, float]) -> None:
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=10, lw=1, color="#2b4c6f"))
    arrow((2.3, 4.0), (2.8, 4.0))
    arrow((5.1, 4.0), (5.6, 4.0))
    arrow((7.9, 4.0), (8.3, 4.0))
    arrow((9.1, 3.4), (7.2, 1.7))
    arrow((5.6, 1.05), (5.1, 1.05))
    arrow((4.0, 1.7), (6.4, 3.4))
    ax.text(5.0, 2.55, "мінімум z серед активних режимів", fontsize=7.5, ha="center", color="#2b4c6f")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def fig_levels(N: dict[str, Any], path: Path) -> None:
    rows = json.loads((EV / "test" / "rows.json").read_text())["rows"]
    level = {s["key"]: s["level"] for s in N["scenarios"]}
    names = COMP + [ML]
    fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.8), sharey=False)
    ua = {"easy": "Легкі (n = {})", "medium": "Середні (n = {})", "hard": "Складні (n = {})"}
    for ax, lvl in zip(axes, LEVELS, strict=True):
        means, los, his = [], [], []
        for n in names:
            x = np.asarray([r["m"][n]["qoe"] for r in rows if level[r["group"]] == lvl])
            lo, hi = boot_ci(x)
            means.append(x.mean())
            los.append(x.mean() - lo)
            his.append(hi - x.mean())
        cols = ["#9aa9b8"] * len(COMP) + ["#c0392b"]
        ax.barh(range(len(names)), means, xerr=[los, his], color=cols, error_kw={"lw": 0.8})
        ax.set_yticks(range(len(names)))
        ax.set_yticklabels([LABEL[n].replace(" (запропонований)", "") for n in names] if lvl == "easy" else [])
        ax.set_title(ua[lvl].format(N["n_level"][lvl]), fontsize=9)
        ax.axvline(0, color="k", lw=0.5)
        ax.set_xlabel("QoE, mu = 16")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def fig_scenarios(N: dict[str, Any], path: Path) -> None:
    sc = [s["key"] for s in N["scenarios"]]
    fig, ax = plt.subplots(figsize=(6.6, 3.0))
    x = np.arange(len(sc))
    best = [N["qoe"][N["best_comp_per_scenario"][k]][k] for k in sc]
    ml = [N["qoe"][ML][k] for k in sc]
    ax.bar(x - 0.2, best, 0.4, color="#9aa9b8", label="найкращий конкурент у сценарії")
    ax.bar(x + 0.2, ml, 0.4, color="#c0392b", label="RC-ABR")
    for i, k in enumerate(sc):
        ax.text(i - 0.2, min(best[i], 0) - 0.6, LABEL[N["best_comp_per_scenario"][k]].replace("dash.js ", ""),
                rotation=90, fontsize=6, ha="center", va="top")
    ax.set_xticks(x)
    ax.set_xticklabels([SC_UA[k] + f"\n(n = {N['scenarios'][i]['windows']['test']})" for i, k in enumerate(sc)],
                       rotation=45, ha="right", fontsize=6.5)
    ax.axhline(0, color="k", lw=0.5)
    ax.set_ylabel("середня QoE, mu = 16")
    ax.legend(fontsize=7, frameon=False, loc="upper right")
    ax.set_ylim(min(min(best), min(ml)) - 4.5, max(max(best), max(ml)) + 2)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def fig_stress(N: dict[str, Any], path: Path) -> None:
    regs = ["global", "after_stall", "low_buffer", "low_level", "volatile"]
    var = [("stress_x2_fixed_level", "фіксований рівень", "#7f8c8d"),
           ("stress_x2_global_level_only", "лише глобальний рівень", "#e3a857"),
           ("stress_x2_regime_budgets", "з бюджетами режимів (RC-ABR)", "#c0392b")]
    fig, ax = plt.subplots(figsize=(6.6, 2.9))
    x = np.arange(len(regs))
    for i, (k, lab, c) in enumerate(var):
        ax.bar(x + (i - 1) * 0.27, [100 * N["streams"][k][g]["stall_share"] for g in regs], 0.27, color=c, label=lab)
    reg_bounds = [100 * N["streams"]["stress_x2_regime_budgets"][g]["bound"] for g in regs]
    ax.scatter(x + 0.27, reg_bounds, marker="_", s=200, color="k", zorder=3, label="межа RC-ABR (теорема)")
    ax.axhline(3, color="k", ls=":", lw=0.8)
    ax.text(-0.55, 3.6, "α = 3%", fontsize=7, ha="left")
    ax.set_xticks(x)
    ax.set_xticklabels([REG_UA[g].replace(" ", "\n", 1) for g in regs], fontsize=7.5)
    ax.set_ylabel("частка сегментів із зупинкою, %")
    ax.legend(fontsize=7, frameon=False)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def fig_tradeoff(N: dict[str, Any], path: Path) -> None:
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    for n in COMP + [ML]:
        m = N["metrics"][n]
        if n == "bba0":
            continue
        c = "#c0392b" if n == ML else "#2b4c6f"
        ax.scatter(m["rebuffer_s"], m["bitrate_mbps"], color=c, s=28 if n == ML else 18, zorder=3)
        ax.annotate(LABEL[n].replace(" (запропонований)", ""), (m["rebuffer_s"], m["bitrate_mbps"]),
                    textcoords="offset points", xytext=(4, 3), fontsize=7)
    ax.set_xlabel("повторна буферизація за сесію, с")
    ax.set_ylabel("середній бітрейт, Мбіт/с")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    N = compute()
    (OUT / "numbers.json").write_text(json.dumps(N, indent=1, ensure_ascii=False))
    _style()
    fig_architecture(OUT / "fig1_architecture.png")
    fig_levels(N, OUT / "fig2_levels.png")
    fig_scenarios(N, OUT / "fig3_scenarios.png")
    fig_stress(N, OUT / "fig4_stress.png")
    fig_tradeoff(N, OUT / "fig5_tradeoff.png")
    print("pooled QoE", {n: round(N["qoe"][n]["pooled"], 3) for n in COMP + [ML]})
    print("wins", {k: len(v) for k, v in N["wins"].items()})


if __name__ == "__main__":
    main()
