#!/usr/bin/env python3
"""Fig. 4: research timeline R13-R19 from the dated entries of DECISIONS.md (times converted to UTC;
entries written in UTC+2 are shifted by -2 h). Outcomes: PASS (black), FAIL (white, hatched), KILLED (x)."""

from __future__ import annotations

from datetime import datetime, timedelta

import matplotlib.dates as mdates
import matplotlib.pyplot as plt

from common import save


def t(s: str, utc2: bool = False) -> datetime:
    d = datetime.strptime("2026-" + s, "%Y-%m-%d %H:%M")
    return d - timedelta(hours=2) if utc2 else d


# (row label, start, end, outcome, note) -- DECISIONS.md headers
ROUNDS = [
    ("RP13", t("11-03 05:25"), t("11-03 20:10"), "DEV", "дані RP13 → розроблення"),
    ("R14", t("11-03 05:25"), t("11-05 16:54"), "FAIL", "не кваліфікувався до CONF"),
    ("R15", t("11-05 15:36"), t("11-06 08:41"), "FAIL", "CONF ✓, браузер ✗"),
    ("R16", t("11-06 09:00"), t("11-06 18:33"), "FAIL", "скринінг: жоден кандидат"),
    ("R17", t("11-06 19:00"), t("11-06 20:32"), "FAIL", "зупинено на кроці 0"),
    ("R18", t("11-06 20:50"), t("11-07 18:50"), "FAIL", "10/10 первинних; 80-клітинковий шлюз ✗"),
    ("R19 dev", t("11-08 03:05", True), t("11-08 13:30", True), "DEV", "R19a…R19n"),
    ("R19", t("11-08 13:50", True), t("11-09 17:35", True), "PASS", "браузер ✓, симулятор ✓"),
]
MILESTONES = [
    ("R15", t("11-06 03:19"), "PASS", "CONF"),
    ("R16", t("11-06 15:50"), "KILLED", "C1b"),
    ("R16", t("11-06 18:25"), "KILLED", "C4"),
    ("R18", t("11-06 22:20"), "KILLED", "A"),
    ("R18", t("11-07 04:20"), "FAIL", "F1"),
    ("R19", t("11-08 18:00", True), "MARK", "заморож."),
    ("R19", t("11-09 00:00", True), "MARK", "жереб"),
    ("R19", t("11-09 17:35", True), "PASS", "розпечат."),
]
# R19 development iterations (DECISIONS 2026-11-08, UTC+2 headers); 'sel' = selected candidate
DEV = [
    ("a", "03:05", "F"), ("b", "03:25", "F"), ("c", "03:45", "F"), ("e", "03:45", "F"), ("d", "04:45", "F"),
    ("f", "04:45", "F"), ("g", "08:00", "F"), ("h", "08:35", "F"), ("i", "08:35", "F"), ("k", "09:05", "K"),
    ("m", "10:20", "F"), ("l", "10:20", "F"), ("n", "13:00", "S"),
]


def main() -> None:
    fig, ax = plt.subplots(figsize=(7.4, 3.7))
    rows = [r[0] for r in ROUNDS]
    y = {r: len(rows) - 1 - i for i, r in enumerate(rows)}
    for label, a, b, out, note in ROUNDS:
        fc, hatch = {"PASS": ("0.1", None), "FAIL": ("white", "////"), "DEV": ("0.8", None)}[out]
        ax.barh(y[label], (b - a).total_seconds() / 86400, left=mdates.date2num(a), height=0.5, color=fc,
                edgecolor="0.1", hatch=hatch, lw=0.8)
        ax.text(mdates.date2num(b) + 0.03, y[label] + 0.28, note, fontsize=6.6, va="bottom")
    for j, (label, when, out, txt) in enumerate(MILESTONES):
        x = mdates.date2num(when)
        dy = 0.42 + (0.22 if j in (2, 6) else 0.0)
        if out == "KILLED":
            ax.plot(x, y[label], marker="X", ms=8, color="0.0", mec="white", mew=0.6)
        elif out == "PASS":
            ax.plot(x, y[label], marker="*", ms=10, color="white", mec="0.0", mew=0.9)
        elif out == "FAIL":
            ax.plot(x, y[label], marker="o", ms=6, color="white", mec="0.0")
        else:
            ax.plot(x, y[label], marker="|", ms=12, color="white", mew=1.5)
        ax.text(x, y[label] - dy, txt, fontsize=6, ha="center", va="top")
    for i, (name, hhmm, out) in enumerate(DEV):
        x = mdates.date2num(t("11-08 " + hhmm, True))
        yy = y["R19 dev"] + (0.17 if i % 2 else -0.17)
        m = {"F": "o", "K": "X", "S": "*"}[out]
        ax.plot(x, yy, marker=m, ms=7 if out == "S" else 4.5, color="0.0" if out != "F" else "white", mec="0.0",
                mew=0.7)
    ax.set_yticks([y[r] for r in rows], rows)
    ax.xaxis.set_major_locator(mdates.DayLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))
    ax.set_xlim(mdates.date2num(t("11-03 00:00")), mdates.date2num(t("11-10 06:00")))
    ax.set_ylim(-0.8, len(rows) - 0.3)
    ax.set_xlabel("Дата (листопад 2026 р., UTC)")
    ax.grid(axis="x", color="0.85", lw=0.5)
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch

    handles = [
        Patch(fc="0.1", ec="0.1", label="PASS (раунд)"),
        Patch(fc="white", ec="0.1", hatch="////", label="FAIL (раунд)"),
        Patch(fc="0.8", ec="0.1", label="розроблення"),
        Line2D([], [], marker="X", ls="", color="0.0", label="KILLED (кандидат)"),
        Line2D([], [], marker="o", ls="", mfc="white", mec="0.0", label="ітерація dev / FAIL"),
        Line2D([], [], marker="*", ls="", mfc="0.0", mec="0.0", ms=8, label="обрано / PASS"),
    ]
    ax.legend(handles=handles, loc="lower left", ncol=3, fontsize=6.5, frameon=False, bbox_to_anchor=(0, -0.32))
    save(fig, "fig04_timeline")


if __name__ == "__main__":
    main()
