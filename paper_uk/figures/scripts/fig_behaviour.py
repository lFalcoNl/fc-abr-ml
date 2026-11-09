#!/usr/bin/env python3
"""Figs. 13-15: behaviour timelines of three browser sessions (R19 browser rows, slice 0), chosen by the
trace-only rule in extract_data.select_windows (no outcome of any arm is used for the choice).
Panels: (a) trace capacity, (b) downloaded rung per segment, (c) buffer level at each segment arrival with
stall intervals ('waiting' -> 'playing' after the first frame). Time 0 = the player's play request; the trace is
drawn from its first second (mahimahi starts the trace with the session, so the alignment is approximate)."""

from __future__ import annotations

import json

import matplotlib.pyplot as plt
import numpy as np

from common import DATA, LABEL, LCOLOR, LSTYLE, MARK, save

ARMS = ["ml", "fugu", "dashjs_bola", "robustmpc"]
LADDER = [145, 365, 730, 1100, 2000, 3000, 4500, 6000]
TITLE = {
    "slow": "повільна мережа (медіанна за пропускною здатністю серед повільних вікон)",
    "normal": "нормальна мережа (медіанна за пропускною здатністю серед нормальних вікон)",
    "drop": "різке падіння пропускної здатності (найбільше відношення 20 с до / 20 с після)",
}


def parse(events):
    t0 = next(e["t"] for e in events if e["type"] == "play_request")
    segs = [((e["t"] - t0) / 1000, e["rung"], e.get("buffer_s") or 0.0, e["index"]) for e in events
            if e["type"] == "segment_loaded"]
    first = next((e["t"] for e in events if e["type"] == "first_frame"), None)
    stalls, start = [], None
    for e in events:
        if first is None or e["t"] <= first:
            continue
        if e["type"] == "waiting" and start is None:
            start = e["t"]
        elif e["type"] == "playing" and start is not None:
            stalls.append(((start - t0) / 1000, (e["t"] - t0) / 1000))
            start = None
    end = next((e["t"] for e in events if e["type"] == "session_end"), events[-1]["t"])
    if start is not None:
        stalls.append(((start - t0) / 1000, (end - t0) / 1000))
    return segs, stalls, ((first - t0) / 1000 if first else None), (end - t0) / 1000


def stats(segs, stalls, startup):
    rungs = [r for _, r, _, idx in sorted(segs, key=lambda s: s[0])]
    sw = sum(1 for a, b in zip(rungs, rungs[1:]) if a != b)
    top = next((t for t, r, _, _ in segs if r == 7), None)
    return {"switches": sw, "stalls": len(stalls), "stall_s": round(sum(b - a for a, b in stalls), 2),
            "startup_s": round(startup, 3) if startup else None, "t_top_s": round(top, 1) if top else None,
            "mean_kbps": round(float(np.mean([LADDER[r] for r in rungs])), 0)}


def main():
    tl = json.loads((DATA / "timelines.json").read_text())
    summary = {}
    for n, key in zip((13, 14, 15), ("slow", "normal", "drop")):
        s = tl["sessions"][key]
        parsed = {a: parse(s["arms"][a]["events"]) for a in ARMS if a in s["arms"]}
        tmax = min(max(p[3] for p in parsed.values()), 240)
        fig, axes = plt.subplots(3, 1, figsize=(7.2, 5.6), sharex=True, gridspec_kw={"height_ratios": [1, 1.3, 1.2]})
        cap = np.array(s["cap_kbps"]) / 1000
        axes[0].fill_between(np.arange(len(cap)), cap, step="post", color="0.8", ec="0.3", lw=0.6)
        axes[0].set_yscale("log")
        axes[0].axhline(6.0, color="0.0", ls=":", lw=0.8)
        axes[0].text(1, 6.0, " верхній щабель 6 Мбіт/с", fontsize=6.5, va="bottom")
        axes[0].set_ylabel("Пропускна здатність,\nМбіт/с (лог.)")
        axes[0].set_title(f"а) траса вікна {s['i']}: {TITLE[key]}", fontsize=7.5, loc="left")
        summary[key] = {"i": s["i"], "stratum": s["stratum"], "cap_mean_120_kbps": round(float(cap[:120].mean() * 1000))}
        for a, (segs, stalls, startup, end) in parsed.items():
            ts = [x[0] for x in segs]
            axes[1].step(ts, [x[1] for x in segs], where="post", color=LCOLOR[a], ls=LSTYLE[a],
                         lw=1.6 if a == "ml" else 1.0, label=LABEL[a])
            axes[2].plot(ts, [x[2] for x in segs], color=LCOLOR[a], ls=LSTYLE[a], lw=1.6 if a == "ml" else 1.0,
                         marker=MARK[a], ms=2, markevery=8, label=LABEL[a])
            for a0, a1 in stalls:
                yb = -1.2 - 1.2 * ARMS.index(a)
                axes[2].plot([a0, max(a1, a0 + 0.6)], [yb, yb], color=LCOLOR[a], lw=3, solid_capstyle="butt")
            summary[key][a] = stats(segs, stalls, startup)
        axes[1].set_yticks(range(8), [f"{k}: {v}" for k, v in enumerate(LADDER)], fontsize=6)
        axes[1].set_ylabel("Щабель\n(кбіт/с)")
        axes[1].set_title("б) обраний щабель сегмента", fontsize=7.5, loc="left")
        axes[1].legend(ncol=4, frameon=False, fontsize=6.8, loc="lower right")
        axes[2].set_ylabel("Буфер, с")
        axes[2].set_ylim(-6.2, None)
        axes[2].axhline(0, color="0.6", lw=0.5)
        axes[2].set_title("в) рівень буфера; смуги нижче нуля — зупинки (R19n, Fugu, BOLA, RobustMPC згори донизу)",
                          fontsize=7.5, loc="left")
        axes[2].set_xlabel("Час від запиту відтворення, с")
        axes[2].set_xlim(0, tmax)
        fig.tight_layout()
        save(fig, f"fig{n}_timeline_{key}")
    (DATA / "timelines_summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False))
    print(json.dumps(summary, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
