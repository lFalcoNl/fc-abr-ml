"""R15 paper figures (descriptive; committed rows only).  Each figure is written as PNG plus its source data as CSV in figures/.
  python3 -I make_figures.py
  fig1_regime_advantage   SEL 1200: N3c-B3 advantage over each comparator by network regime (mean capacity bin x outage runs, from the first 100 s of
                          the true trace; X2 DIAG bins).  Regimes are computed on SEL only: CONF traces are not reopened (no new look).
  fig2_frontier           pooled stall/quality frontier: rebuffer ratio vs VMAF per arm, SEL (releases R9..R15 + 4 comparators) and CONF (R15 + 4 comparators)
  fig3_instance_stability SEL 1200: N3c-B3 advantage over each comparator per ML instance 0..4 (imod rows + held-out-instance rows), 95% CI
Advantage orientation: + = ML better (rebuffer and switch part: comparator − ML).  Pooled 0.5 slow + 0.5 normal; recording-clustered bootstrap B 2000 seed 14."""
from __future__ import annotations

import csv
import glob
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
W3 = HERE.parents[1] / "r14" / "w3"
RUNS = W3 / "cand15" / "runs"
OUT = HERE / "figures"
P = "srch_l40_H6_b1_P05_P20_P50_wmean_rq_tv2_abm_rqbins1_abrnever_j2"
R15 = f"{P}_fs_swk9.7_rdk0.000529_swr_tbk0.000126"
SELNPZ = Path("/home/user/data/sel_windows.npz")
MET = [("Yin QoE", "yin_qoe_bitrate", 1.0), ("VMAF", "vmaf_mean", 1.0), ("rebuffer ratio", "rebuffer_ratio", -1.0), ("switch part (dB)", "ssim_db_switch_part", -1.0)]
COMPS = {"ThroughputRule": "sel_v2k76imod/dashjs_throughput", "BOLA": "sel_v2k76imod/dashjs_bola", "RobustMPC": "sel_v2k76imod/released_robustmpc",
         "Fugu": "sel_v2_x1ck76/released_fugu"}
COLORS = {"ThroughputRule": "#4C72B0", "BOLA": "#55A868", "RobustMPC": "#C44E52", "Fugu": "#8172B2"}
R1 = 360.5


def rows(pattern: str, seed_rule=None) -> dict:
    out = {}
    for f in glob.glob(str(RUNS / pattern)):
        if not f.endswith(".jsonl"):                     # skip run manifests (*.jsonl.manifest.json)
            continue
        for line in open(f):
            if line.strip():
                r = json.loads(line)
                if seed_rule is not None and not seed_rule(r):
                    continue
                out[r["i"]] = r
    return out


def boot(d: np.ndarray, st: np.ndarray, rec: np.ndarray) -> tuple[float, float, float]:
    rng = np.random.default_rng(14)
    tot, est = np.zeros(2000), 0.0
    for s in (True, False):
        m = st == s
        if not m.any():
            continue
        u, inv = np.unique(rec[m], return_inverse=True)
        sums, cnt = np.bincount(inv, weights=d[m]), np.bincount(inv).astype(float)
        idx = rng.integers(0, len(u), (2000, len(u)))
        w = 0.5 if (st == (not s)).any() else 1.0
        tot += w * sums[idx].sum(1) / cnt[idx].sum(1)
        est += w * d[m].mean()
    return float(est), float(np.percentile(tot, 2.5)), float(np.percentile(tot, 97.5))


def write_csv(name: str, header: list, data: list) -> None:
    with open(OUT / f"{name}.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(data)


def sel_windows():
    wins = json.loads((W3 / "cand15" / "lists" / "sel.json").read_text())["windows"]
    return wins, np.array([w["stratum"] == "slow" for w in wins]), np.array([w["name"].split("#")[0] for w in wins])


def regimes(wins) -> dict:
    z = dict(np.load(SELNPZ))
    ix = {(str(a), int(b)): i for i, (a, b) in enumerate(zip(z["set"], z["pos"]))}
    out = {}
    for w in wins:
        c = np.asarray(z["cap"][ix[(w["set"], w["pos"])]][:100], float)
        m = c.mean() / 1000.0
        cb = "<2" if m < 2 else "2-6" if m < 6 else "6-20" if m < 20 else ">=20"
        below = c < R1
        runs = int(np.sum(below[1:] & ~below[:-1]) + below[0])
        out[w["i"]] = f"{cb} Mb/s, {'no outage' if runs == 0 else 'outage'}"
    return out


def fig1() -> None:
    wins, st, rec = sel_windows()
    I = [w["i"] for w in wins]
    reg = regimes(wins)
    ml = rows(f"m/sel_s2d_r150k76/{R15}.s*of4.jsonl")
    comps = {c: rows(f"{p}.s*") for c, p in COMPS.items()}
    order = [f"{cb} Mb/s, {o}" for cb in ("<2", "2-6", "6-20", ">=20") for o in ("no outage", "outage")]
    order = [g for g in order if any(reg[i] == g for i in I)]
    data = []
    fig, axs = plt.subplots(2, 2, figsize=(13, 8.5))
    for ax, (lab, f, sg) in zip(axs.ravel(), MET):
        x = np.arange(len(order))
        for k, (cn, C) in enumerate(comps.items()):
            means, los, his = [], [], []
            for g in order:
                m = np.array([reg[i] == g for i in I])
                d = np.array([sg * (ml[i]["m"][f] - C[i]["m"][f]) for i in I])[m]
                e, lo, hi = boot(d, st[m], rec[m])
                means.append(e); los.append(e - lo); his.append(hi - e)
                data.append([lab, cn, g, int(m.sum()), int((m & st).sum()), e, lo, hi])
            ax.bar(x + (k - 1.5) * 0.2, means, 0.2, yerr=[los, his], color=COLORS[cn], label=cn, capsize=2)
        ax.axhline(0, color="k", lw=0.8)
        ax.set_xticks(x)
        ax.set_xticklabels([f"{g.replace(', ', chr(10))}\n(n={sum(reg[i] == g for i in I)})" for g in order], fontsize=7)
        ax.set_title(f"{lab}: R15 advantage (+ = R15 better)")
    axs[0, 0].legend(fontsize=8)
    fig.suptitle("R15 (N3c-B3) vs comparators by network regime, SEL 1200 (95% CI, recording-clustered)")
    fig.tight_layout()
    fig.savefig(OUT / "fig1_regime_advantage.png", dpi=150)
    plt.close(fig)
    write_csv("fig1_regime_advantage", ["metric", "comparator", "regime", "n", "n_slow", "advantage", "ci_lo", "ci_hi"], data)


def pooled(R: dict, wins, f: str) -> float:
    st = np.array([w["stratum"] == "slow" for w in wins])
    v = np.array([R[w["i"]]["m"][f] for w in wins])
    return float(0.5 * v[st].mean() + 0.5 * v[~st].mean())


def fig2() -> None:
    wins, _, _ = sel_windows()
    sel_arms = [("R9", "sel_v2imod_relk76/rel_R9_r9i.s*of4.jsonl"), ("R10", "sel_v2imod_relk76/rel_R10_r10b.s*of4.jsonl"),
                ("R11/R13", "sel_v2imod_relk76/rel_R11R13_r11c.s*of4.jsonl"), ("R14", "sel_v2imod_relk76/rel_R14b_pick_f100.s*of4.jsonl"),
                ("R15", f"m/sel_s2d_r150k76/{R15}.s*of4.jsonl")] + [(c, f"{p}.s*") for c, p in COMPS.items()]
    cw = json.loads((W3 / "cand15" / "lists" / "conf.json").read_text())["windows"]
    conf_arms = [("R15", f"m/conf_r15_r150k76/{R15}.s*of4.jsonl"), ("ThroughputRule", "m/conf_r15_r150k76/dashjs_throughput.s*"),
                 ("BOLA", "m/conf_r15_r150k76/dashjs_bola.s*"), ("RobustMPC", "m/conf_r15_r150k76/released_robustmpc.s*"), ("Fugu", "m/conf_r15_r150k76/released_fugu.s*")]
    data = []
    fig, axs = plt.subplots(1, 2, figsize=(13, 5.5))
    for ax, (title, arms, W) in zip(axs, (("SEL 1200", sel_arms, wins), ("CONF 600", conf_arms, cw))):
        for lab, p in arms:
            R = rows(p)
            if len(R) != len(W):
                R = {i: r for i, r in R.items() if i in {w["i"] for w in W}}
            assert len(R) == len(W), (title, lab, len(R))
            x, y = pooled(R, W, "rebuffer_ratio"), pooled(R, W, "vmaf_mean")
            data.append([title, lab, x, y, pooled(R, W, "yin_qoe_bitrate"), pooled(R, W, "ssim_db_switch_part"), pooled(R, W, "total_bytes") / 1e6])
            col = COLORS.get(lab, "#DD8452" if lab == "R15" else "#999999")
            ax.scatter(x, y, s=70 if lab == "R15" else 40, color=col, edgecolor="k", zorder=3)
            ax.annotate(lab, (x, y), textcoords="offset points", xytext=(5, 4), fontsize=8)
        ax.set_xlabel("rebuffer ratio (pooled; left is better)")
        ax.set_ylabel("VMAF (pooled; up is better)")
        ax.set_title(f"stall / quality frontier, {title}")
        ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT / "fig2_frontier.png", dpi=150)
    plt.close(fig)
    write_csv("fig2_frontier", ["set", "arm", "rebuffer_ratio", "vmaf_mean", "yin_qoe_bitrate", "ssim_db_switch_part", "total_MB"], data)


def fig3() -> None:
    wins, st, rec = sel_windows()
    I = [w["i"] for w in wins]
    imod = rows(f"m/sel_s2d_r150k76/{R15}.s*of4.jsonl")
    ho = {}
    for f in glob.glob(str(RUNS / f"m/sel_s2d_ho_r150k76/{R15}.ho.s*of4.jsonl")):
        for line in open(f):
            if line.strip():
                r = json.loads(line)
                ho[(r["i"], r["seed"])] = r
    comps = {c: rows(f"{p}.s*") for c, p in COMPS.items()}
    data = []
    fig, axs = plt.subplots(1, 4, figsize=(16, 4.2))
    for ax, (lab, f, sg) in zip(axs, MET):
        for k, (cn, C) in enumerate(comps.items()):
            es, los, his = [], [], []
            for s in range(5):
                R = {i: (imod[i] if i % 5 == s else ho[(i, s)]) for i in I}
                d = np.array([sg * (R[i]["m"][f] - C[i]["m"][f]) for i in I])
                e, lo, hi = boot(d, st, rec)
                es.append(e); los.append(e - lo); his.append(hi - e)
                data.append([lab, cn, s, e, lo, hi])
            ax.errorbar(np.arange(5) + (k - 1.5) * 0.12, es, yerr=[los, his], fmt="o", color=COLORS[cn], label=cn, capsize=2, ms=4)
        ax.axhline(0, color="k", lw=0.8)
        ax.set_xticks(range(5))
        ax.set_xlabel("ML instance (forecaster seed)")
        ax.set_title(f"{lab}")
    axs[0].legend(fontsize=7)
    fig.suptitle("R15 advantage per ML instance, SEL 1200 (each instance on all 1200 windows; 95% CI)")
    fig.tight_layout()
    fig.savefig(OUT / "fig3_instance_stability.png", dpi=150)
    plt.close(fig)
    write_csv("fig3_instance_stability", ["metric", "comparator", "instance", "advantage", "ci_lo", "ci_hi"], data)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    fig1()
    fig2()
    fig3()
    print("figures written:", sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    main()
