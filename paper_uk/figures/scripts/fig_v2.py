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
    for xi, v, h in zip(x, vals, hi):
        ax.annotate( (f"{v:.0f}" if v >= 100 else f"{v:.1f}" if v >= 10 else f"{v:.2f}" if v >= 0.1 else f"{v:.3f}").replace(".", ","), (xi, v + h), xytext=(0, 2), textcoords="offset points", ha="center", va="bottom", fontsize=8.5)
    ax.set_xticks(x)
    ax.set_xticklabels([SHORT[a] for a in ARMS], rotation=35, ha="right")
    ax.set_title(ylabel, fontsize=10)
    ax.set_ylim(ax.get_ylim()[0], max(v + h for v, h in zip(vals, hi)) * 1.12)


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
    mets = [("yin_qoe_bitrate", "QoE (Інь), ум. од. (більше = краще)"), ("vmaf_mean", "VMAF, бали (більше = краще)"), ("stall_count", "Зупинок на сеанс (менше = краще)"), ("switch_count", "Перемикань на сеанс (менше = краще)")]
    fig, axs = plt.subplots(2, 2, figsize=(6.6, 5.4))
    for ax, (m, lab) in zip(axs.ravel(), mets):
        A = BM[m]["arms"]
        v = [A[a]["mean"] for a in ARMS]
        bars(ax, v, [A[a]["mean"] - A[a]["ci95"][0] for a in ARMS], [A[a]["ci95"][1] - A[a]["mean"] for a in ARMS], lab)
        if m == "yin_qoe_bitrate":
            ax.set_ylim(3000, 4200)
        if m == "vmaf_mean":
            ax.set_ylim(86, 94.5)
    fig.tight_layout(h_pad=1.6, w_pad=1.6)
    save(fig, "fig03_arm_means")


def fig4_natural_mix() -> None:
    """All five algorithms at the natural network mix (4 % slow): per-arm means from data/natural_mix_arms.json."""
    nm = load("natural_mix_arms.json")["metrics"]
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.3))
    for ax, (m, lab, ylim) in zip(axs, (("yin_qoe_bitrate", "QoE (Інь), ум. од. (більше = краще)", 5000), ("stall_count", "Зупинок на сеанс (менше = краще)", 0))):
        v = [nm[m][a]["natural_mean"] for a in ARMS]
        bars(ax, v, [nm[m][a]["natural_mean"] - nm[m][a]["natural_ci95"][0] for a in ARMS], [nm[m][a]["natural_ci95"][1] - nm[m][a]["natural_mean"] for a in ARMS], lab)
        ax.set_ylim(ylim, 5650 if ylim else ax.get_ylim()[1])
    fig.tight_layout(w_pad=2.0)
    save(fig, "fig04_natural_mix")


def fig10_strata() -> None:
    """All five algorithms in slow and in normal networks (registered strata, 3000 windows each)."""
    nm = load("natural_mix_arms.json")["metrics"]
    fig, axs = plt.subplots(2, 2, figsize=(6.6, 5.6))
    for r, (st, name) in enumerate((("slow", "Повільні мережі"), ("normal", "Нормальні мережі"))):
        for c, (m, lab) in enumerate((("yin_qoe_bitrate", "QoE (Інь), ум. од. (більше = краще)"), ("stall_count", "Зупинок на сеанс (менше = краще)"))):
            ax = axs[r, c]
            v = [nm[m][a][st + "_mean"] for a in ARMS]
            bars(ax, v, [nm[m][a][st + "_mean"] - nm[m][a][st + "_ci95"][0] for a in ARMS], [nm[m][a][st + "_ci95"][1] - nm[m][a][st + "_mean"] for a in ARMS], lab if r == 0 else "")
            if c == 0:
                ax.set_ylabel(name, fontsize=11, fontweight="bold")
            if m == "yin_qoe_bitrate":
                lo = min(v) * 0.93
                ax.set_ylim(lo, lo + (max(v) - lo) * 1.25)
    fig.tight_layout(h_pad=1.6, w_pad=1.6)
    save(fig, "fig05_strata")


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
    """Six main metrics: the value of each algorithm and by how many percent R19n is better or worse."""
    rows = [("yin_qoe_bitrate", "QoE (Інь), ум. од.", 0, 1), ("p1203_o46", "Оцінка ITU-T P.1203, бали", 2, 1), ("vmaf_mean", "VMAF, середнє, бали", 1, 1),
            ("vmaf_p5", "VMAF у найгірші моменти, бали", 1, 1), ("stall_count", "Зупинок на сеанс", 2, 1), ("worst_stall_s", "Найдовша зупинка, с", 2, 1),
            ("switch_count", "Перемикань на сеанс", 1, 1), ("redownload_bytes", "Повторно завантажено, МБ", 2, 1e-6), ("total_bytes", "Обсяг даних, МБ", 1, 1e-6)]
    fmt = lambda x, d: f"{x:.{d}f}".replace(".", ",")
    fig, ax = plt.subplots(figsize=(8.6, 6.2))
    for i, (m, name, d, k) in enumerate(rows):
        A = BM[m]["arms"]
        ax.add_patch(plt.Rectangle((0, i), 1, 1, facecolor="white", edgecolor="0.1", lw=0.6))
        ax.text(0.5, i + 0.5, fmt(A["ml"]["mean"] * k, d), ha="center", va="center", fontsize=12, fontweight="bold")
        for j, c in enumerate(COMPS, 1):
            a = BM[m]["ml_advantage"][c]
            p = abs(100 * a["mean"] / A[c]["mean"])
            lo, hi = a["ci95"]
            if m == "startup_time_s" and c in ("robustmpc", "fugu"):
                fc, hat, tc, word = "white", "", "0", None
            elif lo > 0:
                fc, hat, tc, word = "0.30", "", "white", f"краще на {fmt(p, 1)} %"
            elif hi < 0:
                fc, hat, tc, word = "white", "////", "0", f"гірше на {fmt(p, 1)} %"
            else:
                fc, hat, tc, word = "0.88", "", "0", "різниця незначуща"
            ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=fc, edgecolor="0.1", hatch=hat, lw=0.6))
            if word is None:
                ax.text(j + 0.5, i + 0.5, "не порівнюється", ha="center", va="center", fontsize=8.5, color="0.3")
                continue
            box = dict(facecolor="white", edgecolor="none", pad=1.5) if hat else None
            ax.text(j + 0.5, i + 0.34, fmt(A[c]["mean"] * k, d), ha="center", va="center", fontsize=11, color=tc, bbox=box)
            ax.text(j + 0.5, i + 0.70, word, ha="center", va="center", fontsize=9, color=tc, bbox=box)
    ax.set_xlim(0, 5)
    ax.set_ylim(len(rows), 0)
    ax.set_xticks(np.arange(5) + 0.5)
    ax.set_xticklabels(["R19n"] + [LABEL[c] for c in COMPS], fontsize=10.5)
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(len(rows)) + 0.5)
    ax.set_yticklabels([r[1] for r in rows], fontsize=10.5)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(length=0)
    fig.tight_layout()
    save(fig, "fig07_heatmap")


def _session(ev, ladder):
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
    return segs, stalls


def fig8_timeline() -> None:
    """Playback timeline: in every row the grey area is the channel capacity and the black line is the video
    bitrate the algorithm downloaded, so one can see how each algorithm follows the same channel. Stalls = hatched bands."""
    tl = json.loads((DATA / "timelines.json").read_text())["sessions"]
    ladder = [145, 365, 730, 1100, 2000, 3000, 4500, 6000]
    for key, stem in (("slow", "fig08_timeline_slow"), ("drop", "fig09_timeline_drop")):
        s = tl[key]
        cap = np.minimum(np.array(s["cap_kbps"][:106]) / 1000, 7.0)
        fig, axs = plt.subplots(len(ARMS), 1, figsize=(6.8, 1.25 * len(ARMS) + 0.9), sharex=True)
        for ax, a in zip(axs, ARMS):
            segs, stalls = _session(s["arms"][a]["events"], ladder)
            ax.fill_between(np.arange(len(cap)), cap, step="post", color="0.85", lw=0, label="пропускна здатність каналу")
            ts = [x[0] for x in segs] + [105]
            rs = [x[1] for x in segs] + [segs[-1][1]]
            ax.step(ts, rs, where="post", color="0", lw=1.8, label="бітрейт відео")
            for n, (a0, a1) in enumerate(stalls):
                ax.axvspan(a0, max(a1, a0 + 1.0), facecolor="white", edgecolor="0", hatch="xxxx", lw=0.8, label="зупинка відтворення" if n == 0 else None)
            nsw = sum(1 for p, q in zip(rs[:-1], rs[1:-1]) if p != q)
            dur = sum(b - a for a, b in stalls)
            mean = float(np.mean([x[1] for x in segs]))
            info = f"середній бітрейт {mean:.1f} Мбіт/с · змін якості {nsw} · зупинок {len(stalls)}" + ((f" ({dur:.1f} с)" if dur >= 0.1 else " (менше 0,1 с)") if stalls else "")
            ax.set_title(f"{LABEL[a]}: " + info.replace(".", ","), fontsize=9.5, loc="left", pad=3, fontweight="bold" if a == "ml" else "normal")
            ax.set_ylim(0, 7.0)
            ax.set_yticks([0, 3, 6])
            ax.set_xlim(0, 105)
            ax.set_ylabel("Мбіт/с", fontsize=9)
        axs[-1].set_xlabel("Час від початку сеансу, с")
        hs, ls = [], []
        for ax in axs:
            for h, l in zip(*ax.get_legend_handles_labels()):
                if l not in ls:
                    hs.append(h); ls.append(l)
        fig.tight_layout(rect=(0, 0, 1, 0.94), h_pad=0.6)
        fig.legend(hs, ls, frameon=False, loc="upper center", ncol=3, fontsize=9)
        save(fig, stem)


if __name__ == "__main__":
    fig2_primary_z()
    fig3_arm_means()
    fig4_natural_mix()
    fig10_strata()
    fig6_tails()
    fig7_heatmap()
    fig8_timeline()
