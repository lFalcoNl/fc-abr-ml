"""Result figures 2-8 of the revised article: simple greyscale charts, one message each, 300 dpi.
Every number is read from the committed R19 result files in ../data."""

from __future__ import annotations

import json

import numpy as np

from common import COMPS, DATA, GREY, HATCH, LABEL, METRIC_UA, browser_gate, load, plt, save, secondary

plt.rcParams.update({"font.size": 10, "axes.labelsize": 10, "xtick.labelsize": 9.5, "ytick.labelsize": 9.5, "legend.fontsize": 9.5})
ARMS = ["ml"] + COMPS
SHORT = {"ml": "R19n", "dashjs_throughput": "ThroughputRule", "dashjs_bola": "BOLA", "robustmpc": "RobustMPC", "fugu": "Fugu"}
BG = browser_gate()
BA = BG["analysis"]
BM = secondary(BG)
VER = load("r19_verdict.json")
ML = VER["arms"]["ml"]
SML = load("CONF19_SIM.json")["arms"]["r19n"]
PRIM_UA = {"yin_qoe_bitrate": "QoE", "rebuffer_ratio": "частка зупинок", "vmaf_mean": "VMAF"}


def bars(ax, vals, lo, hi, ylabel):
    x = np.arange(len(ARMS))
    for i, a in enumerate(ARMS):
        ax.bar(x[i], vals[i], color=GREY[a], edgecolor="0.1", hatch=HATCH[a], lw=0.7, width=0.7)
    ax.errorbar(x, vals, yerr=[lo, hi], fmt="none", ecolor="0", lw=1.0, capsize=3)
    ax.set_xticks(x)
    ax.set_xticklabels([SHORT[a] for a in ARMS], rotation=35, ha="right")
    ax.set_ylabel(ylabel)


def fig2_primary_z() -> None:
    keys = list(ML["primary_z"].keys())
    y = np.arange(len(keys))[::-1]
    fig, ax = plt.subplots(figsize=(6.6, 4.2))
    ax.barh(y + 0.2, [ML["primary_z"][k] for k in keys], height=0.38, color="0.25", edgecolor="0.1", lw=0.6, label="браузер (поріг 2,81)")
    ax.barh(y - 0.2, [SML["z"][k] for k in keys], height=0.38, color="0.88", hatch="///", edgecolor="0.1", lw=0.6, label="симулятор (поріг 4)")
    ax.axvline(VER["verdict"]["zbar"], color="0", ls="--", lw=1.0)
    ax.axvline(SML["bar"]["primaries"]["zbar"], color="0", ls=":", lw=1.2)
    ax.set_yticks(y)
    ax.set_yticklabels([f"{LABEL[k.split(':')[0]]}: {PRIM_UA[k.split(':')[1]]}" for k in keys])
    ax.set_xlabel("z-статистика переваги R19n")
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2)
    fig.tight_layout()
    save(fig, "fig02_primary_z")


def fig3_arm_means() -> None:
    mets = [("yin_qoe_bitrate", "QoE (Інь), ум. од."), ("vmaf_mean", "VMAF, середнє, бали"), ("stall_count", "Зупинок на сеанс"), ("switch_count", "Перемикань на сеанс")]
    fig, axs = plt.subplots(2, 2, figsize=(6.6, 5.4))
    for ax, (m, lab) in zip(axs.ravel(), mets):
        A = BM[m]["arms"]
        v = [A[a]["mean"] for a in ARMS]
        bars(ax, v, [A[a]["mean"] - A[a]["ci95"][0] for a in ARMS], [A[a]["ci95"][1] - A[a]["mean"] for a in ARMS], lab)
        if m == "yin_qoe_bitrate":
            ax.set_ylim(3000, 4100)
        if m == "vmaf_mean":
            ax.set_ylim(86, 94)
    fig.tight_layout(h_pad=1.6, w_pad=1.6)
    save(fig, "fig03_arm_means")


def fig4_natural_mix() -> None:
    nm = BA["natural_mix"]["metrics"]
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.2))
    x = np.arange(len(COMPS))
    for ax, (m, lab) in zip(axs, (("yin_qoe_bitrate", "Перевага R19n за QoE, ум. од."), ("stall_count", "Менше зупинок на сеанс, шт."))):
        for j, (src, col, hat, name) in enumerate(((BM[m]["ml_advantage"], "0.25", "", "вибірка: 50 % повільних мереж"), (nm[m], "0.88", "///", "природна суміш: 4 % повільних"))):
            mean = np.array([src[c]["mean"] for c in COMPS])
            ax.bar(x + (j - 0.5) * 0.38, mean, width=0.38, color=col, hatch=hat, edgecolor="0.1", lw=0.6, label=name)
            ax.errorbar(x + (j - 0.5) * 0.38, mean, yerr=[mean - [src[c]["ci95"][0] for c in COMPS], [src[c]["ci95"][1] for c in COMPS] - mean], fmt="none", ecolor="0", lw=0.9, capsize=2.5)
        ax.set_xticks(x)
        ax.set_xticklabels([SHORT[c] for c in COMPS], rotation=35, ha="right")
        ax.set_ylabel(lab)
    h, l = axs[0].get_legend_handles_labels()
    fig.tight_layout(rect=(0, 0, 1, 0.88), w_pad=2.5)
    fig.legend(h, l, frameon=False, loc="upper center", ncol=2)
    save(fig, "fig04_natural_mix")


def fig5_months() -> None:
    pm = ML["per_month"]
    months = sorted(next(iter(pm.values())).keys())
    fig, ax = plt.subplots(figsize=(6.6, 3.4))
    xm = np.arange(len(months))
    sty = {"dashjs_throughput": ("--", "v"), "dashjs_bola": ("-.", "^"), "robustmpc": (":", "D"), "fugu": ("-", "o")}
    for c in COMPS:
        d = pm[f"{c}:yin_qoe_bitrate"]
        v = np.array([d[mo]["mean_advantage"] for mo in months])
        e = np.array([1.96 * d[mo]["se_cluster"] for mo in months])
        ax.errorbar(xm, v, yerr=e, ls=sty[c][0], marker=sty[c][1], ms=5, lw=1.2, color="0.1", mfc=GREY[c], capsize=2, label="проти " + LABEL[c])
    ax.axhline(0, color="0", lw=0.8)
    ax.set_ylim(0, 800)
    ax.set_xticks(xm)
    ax.set_xticklabels([f"{mo[5:]}.{mo[:4]}" for mo in months], rotation=45, ha="right")
    ax.set_ylabel("Перевага R19n за QoE, ум. од.")
    ax.legend(frameon=False, ncol=2, loc="upper right")
    fig.tight_layout()
    save(fig, "fig05_months")


def fig6_tails() -> None:
    t = BA["secondary"]["tails"]
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.2))
    for ax, (k, lab) in zip(axs, (("startup_time_s_p99", "Час запуску, 99-й перцентиль, с"), ("stall_duration_s_p99", "Тривалість зупинок, 99-й перц., с"))):
        A = t[k]["arms"]
        v = [A[a]["value"] for a in ARMS]
        bars(ax, v, [A[a]["value"] - A[a]["ci95"][0] for a in ARMS], [A[a]["ci95"][1] - A[a]["value"] for a in ARMS], lab)
    fig.tight_layout(w_pad=2.0)
    save(fig, "fig06_tails")


def fig7_heatmap() -> None:
    mets = ["yin_qoe_bitrate", "p1203_o46", "vmaf_mean", "vmaf_p5", "rebuffer_ratio", "stall_count", "stall_duration_s", "switch_count", "startup_time_s", "delivered_bitrate_kbps", "total_bytes"]
    fig, ax = plt.subplots(figsize=(6.2, 4.6))
    for i, m in enumerate(mets):
        for j, c in enumerate(COMPS):
            a = BM[m]["ml_advantage"][c]
            p = 100 * a["mean"] / (abs(BM[m]["arms"][c]["mean"]) or 1.0)
            lo, hi = a["ci95"]
            artefact = m == "startup_time_s" and c in ("robustmpc", "fugu")
            if artefact:
                fc, hat, tc, txt = "white", "", "0", "артефакт"
            elif lo > 0:
                fc, hat, tc, txt = "0.35", "", "white", f"{p:+.1f} %".replace(".", ",")
            elif hi < 0:
                fc, hat, tc, txt = "white", "////", "0", f"{p:+.1f} %".replace(".", ",").replace("-", "−")
            else:
                fc, hat, tc, txt = "0.88", "", "0", f"{p:+.1f} %".replace(".", ",").replace("-", "−")
            ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=fc, edgecolor="0.1", hatch=hat, lw=0.5))
            ax.text(j + 0.5, i + 0.5, txt, ha="center", va="center", fontsize=9, color=tc, bbox=dict(facecolor="white", edgecolor="none", pad=1.0) if hat else None)
    ax.set_xlim(0, 4)
    ax.set_ylim(len(mets), 0)
    ax.set_xticks(np.arange(4) + 0.5)
    ax.set_xticklabels([LABEL[c] for c in COMPS])
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(len(mets)) + 0.5)
    ax.set_yticklabels([METRIC_UA[m].replace(" (rebuffer ratio)", "").replace("QoE (Yin, бітрейт)", "QoE (Інь)") for m in mets])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    fig.tight_layout()
    save(fig, "fig07_heatmap")


def fig8_timeline() -> None:
    """Playback timelines: one row per algorithm (rung shown over time, stalls as black bands), two network windows."""
    tl = json.loads((DATA / "timelines.json").read_text())["sessions"]
    cols = [("slow", "Повільна мережа"), ("drop", "Різке падіння швидкості")]
    arms = [a for a in ARMS if all(a in tl[k]["arms"] for k, _ in cols)]
    ladder = [145, 365, 730, 1100, 2000, 3000, 4500, 6000]
    fig, axs = plt.subplots(len(arms) + 1, 2, figsize=(6.8, 1.15 * (len(arms) + 1) + 0.6), sharex="col")
    for j, (key, title) in enumerate(cols):
        s = tl[key]
        cap = np.array(s["cap_kbps"][:110]) / 1000
        ax = axs[0, j]
        ax.fill_between(np.arange(len(cap)), cap, step="post", color="0.75", ec="0.3", lw=0.6)
        ax.axhline(6, color="0", ls=":", lw=0.9)
        ax.set_yscale("log")
        ax.set_title(f"{title} (вікно {s['i']})", fontsize=10)
        if j == 0:
            ax.set_ylabel("Канал,\nМбіт/с", fontsize=9)
        for i, a in enumerate(arms, 1):
            ev = s["arms"][a]["events"]
            t0 = next(e["t"] for e in ev if e["type"] == "play_request")
            segs = sorted(((e["t"] - t0) / 1000, ladder[e["rung"]] / 1000) for e in ev if e["type"] == "segment_loaded")
            first = next((e["t"] for e in ev if e["type"] == "first_frame"), None)
            stalls, st = [], None
            for e in ev:
                if first is None or e["t"] <= first:
                    continue
                if e["type"] == "waiting" and st is None:
                    st = e["t"]
                elif e["type"] == "playing" and st is not None:
                    stalls.append(((st - t0) / 1000, (e["t"] - t0) / 1000))
                    st = None
            ax = axs[i, j]
            ts = [x[0] for x in segs] + [105]
            rs = [x[1] for x in segs] + [segs[-1][1]]
            ax.fill_between(ts, rs, step="post", color="0.55" if a != "ml" else "0.2", lw=0)
            for a0, a1 in stalls:
                ax.axvspan(a0, max(a1, a0 + 0.8), color="0", ymin=0, ymax=1)
            nsw = sum(1 for p, q in zip(rs[:-1], rs[1:-1]) if p != q)
            ax.text(0.99, 0.9, f"перемикань: {nsw}; зупинок: {len(stalls)}", transform=ax.transAxes, ha="right", va="top", fontsize=8, bbox=dict(facecolor="white", edgecolor="none", pad=1.5))
            ax.set_ylim(0, 6.6)
            ax.set_yticks([0, 3, 6])
            ax.set_xlim(0, 105)
            if j == 0:
                ax.set_ylabel(LABEL[a].replace("ThroughputRule", "Throughput\nRule").replace("RobustMPC", "Robust\nMPC") + "\nМбіт/с", fontsize=9)
        axs[-1, j].set_xlabel("Час від початку сеансу, с")
    fig.tight_layout(h_pad=0.5, w_pad=1.2)
    save(fig, "fig08_timeline")


if __name__ == "__main__":
    fig2_primary_z()
    fig3_arm_means()
    fig4_natural_mix()
    fig5_months()
    fig6_tails()
    fig7_heatmap()
    fig8_timeline()
