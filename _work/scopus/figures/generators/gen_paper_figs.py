#!/usr/bin/env python3
"""All five programmatic paper figures, regenerated from frozen evidence.

Supervisor rules enforced here: no AI-generated figures (everything is drawn
by this committed script from committed evidence), labels legible at 100%,
line series distinguished by dash pattern AND marker (never color alone),
bars distinguished by hatch. Output: PNG at 600 dpi (deep-zoom safe in Word)
plus EPS vector masters for journal production.

Run: .venv-ml/bin/python3 _work/scopus/figures/generators/gen_paper_figs.py
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(OUT)))
EV = os.path.join(ROOT, "abr_v2/evidence/phase3_v21")
DPI = 600

BOX = dict(boxstyle="round,pad=0.26", linewidth=1.2)
F = 10.5


def save(fig, name):
    fig.savefig(os.path.join(OUT, f"{name}.png"), dpi=DPI, bbox_inches="tight")
    fig.savefig(os.path.join(OUT, f"{name}.eps"), bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


# ------------------------------------------------------------------ helpers
def box(ax, x, y, w, h, text, fc="#eef2f7", ec="#2b3a55", fs=F, bold=False):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                facecolor=fc, edgecolor=ec, **BOX))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal")


def diamond(ax, x, y, w, h, text, fs=F):
    ax.add_patch(Polygon([(x, y + h / 2), (x + w / 2, y), (x, y - h / 2),
                          (x - w / 2, y)], closed=True, facecolor="#fff7e0",
                         edgecolor="#8a6d1a", linewidth=1.5))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, fontweight="bold")


def arrow(ax, p0, p1, label=None, fs=F - 1, style="-", dx=0.14, dy=0.0,
          color="#2b3a55", ha=None):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=14,
                                 linewidth=1.3, color=color, linestyle=style,
                                 shrinkA=1, shrinkB=1))
    if label:
        mx, my = (p0[0] + p1[0]) / 2 + dx, (p0[1] + p1[1]) / 2 + dy
        ax.text(mx, my, label, fontsize=fs, fontweight="bold", color="#5a4500",
                ha=ha or ("left" if dx >= 0 else "right"), va="center",
                bbox=dict(facecolor="white", edgecolor="none", pad=1))


def line(ax, pts, color="#2b3a55", style="-", lw=1.3):
    for a, b in zip(pts[:-1], pts[1:]):
        ax.plot([a[0], b[0]], [a[1], b[1]], color=color, linestyle=style,
                linewidth=lw, solid_capstyle="round")


# ---------------------------------------------------------------- flowchart
# Vertical placement is COMPUTED, not hand-tuned: FancyBboxPatch inflates every box by
# BOXPAD beyond its nominal height, which hand-set coordinates kept ignoring and which
# produced touching boxes. Each row declares its height; the engine stacks rows top-down
# with a guaranteed clearance and asserts the result before drawing.
BOXPAD = 0.26
CLEAR = 0.55          # minimum white space between the drawn extents of adjacent rows


def _half(kind, h):
    return h / 2 + BOXPAD if kind in ("box", "split") else h / 2


def _layout(rows, top):
    """rows: list of (kind, height, ...). Returns the centre y of each row."""
    ys, cursor = [], top
    for kind, h, *_ in rows:
        c = cursor - _half(kind, h)
        ys.append(c)
        cursor = c - _half(kind, h) - CLEAR
    for i in range(1, len(rows)):
        lo_prev = ys[i - 1] - _half(rows[i - 1][0], rows[i - 1][1])
        hi_cur = ys[i] + _half(rows[i][0], rows[i][1])
        assert lo_prev - hi_cur >= CLEAR - 1e-9, f"row {i} clearance {lo_prev - hi_cur:.3f}"
    return ys


def fig_flowchart():
    CX, LX, RX = 5.2, 2.55, 7.95          # centre, left branch, right branch
    SIDE = 10.35                           # the two escape boxes on the right
    G = "#dde8dd"
    rows = [
        ("box", 1.00, "Segment boundary\ntelemetry window x (10 x 32), buffer b0, phase flag playing", 8.6, G, True),
        ("box", 1.15, "LSTM forward pass\nactor logits (8 rungs) | stall-risk head (computed,\nunused by any deployed rule) | quantile q_raw at tau = delta", 9.2, None, False),
        ("dia", 1.70, "online residual window\nhas >= n_min samples?", 5.8, None, False),
        ("split", 1.40, ("bw_lcb = q_raw - Q\nQ = (1 - delta) quantile\nof raw residuals\n(split-conformal)",
                         "bw_lcb = classical\nharmonic-mean bound\n(manifest prior at t = 0)"), 4.5, None, False),
        ("box", 1.05, "for each rung r: roll the worst-case buffer over horizon H\ndl(r, n) = size_bits(r, n) / bw_lcb + rtt_ub", 9.4, None, False),
        ("dia", 1.50, "playing phase?", 4.6, None, False),
        ("split", 1.40, ("certify r iff\ndl(r, n) <= b_n for all n\n(drain dynamics, Sec. 3.1)",
                         "startup fill: drain-free,\nno stall possible\n(buffer only rises)"), 4.5, None, False),
        ("box", 0.80, "certified-safe set S", 5.4, None, True),
        ("dia", 1.35, "S empty?", 3.8, None, False),
        ("box", 0.85, "r* = argmax over S of actor logits\n(selection confined to the certified set)", 6.9, None, False),
        ("dia", 1.45, "playing and\nr* > r_prev + max_up?", 5.3, None, False),
        ("box", 1.05, "fetch rung r*; after the download, append\n(q_raw - realized throughput) to the online residual window", 9.8, G, True),
    ]
    ys = _layout(rows, top=24.2)
    height = 24.2 - (ys[-1] - _half(rows[-1][0], rows[-1][1])) + 1.0

    fig, ax = plt.subplots(figsize=(8.6, 0.52 * height))
    ax.set_xlim(-1.6, 13.4)
    ax.set_ylim(ys[-1] - 1.4, 25.0)
    ax.axis("off")

    for (kind, h, text, w, fc, bold), y in zip(rows, ys):
        if kind == "box":
            box(ax, CX, y, w, h, text, fc=fc or "#eef2f7", bold=bold)
        elif kind == "dia":
            diamond(ax, CX, y, w, h, text)
        else:
            box(ax, LX, y, w, h, text[0], fs=F - 0.5)
            box(ax, RX, y, w, h, text[1], fs=F - 0.5)

    def bot(i):
        return ys[i] - _half(rows[i][0], rows[i][1])

    def top_(i):
        return ys[i] + _half(rows[i][0], rows[i][1])

    # straight-through arrows
    for a, b in [(0, 1), (1, 2), (4, 5), (7, 8)]:
        arrow(ax, (CX, bot(a)), (CX, top_(b)))
    # diamond -> two branches, and branches -> merge row
    for dia, spl, nxt, lab_l, lab_r in [(2, 3, 4, "yes", "no"), (5, 6, 7, "yes", "no (startup)")]:
        arrow(ax, (CX - 1.45, ys[dia] - 0.42), (LX + 0.9, top_(spl)), lab_l, dx=-0.35)
        arrow(ax, (CX + 1.45, ys[dia] - 0.42), (RX - 0.9, top_(spl)), lab_r, dx=0.35)
        arrow(ax, (LX + 0.7, bot(spl)), (CX - 0.9, top_(nxt)))
        arrow(ax, (RX - 0.7, bot(spl)), (CX + 0.9, top_(nxt)))
    # S empty? -> escape box, and the no-branch onward
    box(ax, SIDE, ys[8], 3.6, 1.25, "fetch rung 0\n(certificate\nwithdraws its promise)",
        fs=F - 0.5, fc="#f7e3e3", ec="#7a2b2b")
    arrow(ax, (CX + 1.95, ys[8]), (SIDE - 2.06, ys[8]), "yes", dy=0.30, ha="center")
    arrow(ax, (CX, bot(8)), (CX, top_(9)), "no", dx=0.16)
    # smoothness cap escape
    box(ax, SIDE, ys[10], 3.6, 1.05, "r* = r_prev + max_up\n(smoothness cap)", fs=F - 0.5)
    arrow(ax, (CX + 2.70, ys[10]), (SIDE - 2.06, ys[10]), "yes", dy=0.30, ha="center")
    arrow(ax, (CX, bot(9)), (CX, top_(10)))
    arrow(ax, (CX, bot(10)), (CX, top_(11)), "no", dx=0.16)
    # both escapes rejoin the final row, routed clear of the column
    line(ax, [(SIDE + 1.86, ys[8]), (12.9, ys[8]), (12.9, ys[11])])
    arrow(ax, (12.9, ys[11]), (CX + 4.95, ys[11]))
    line(ax, [(SIDE, ys[10] - 0.79), (SIDE, ys[11] + 0.9)])
    arrow(ax, (SIDE, ys[11] + 0.9), (CX + 4.0, ys[11] + 0.52))
    # return path in its own gutter
    line(ax, [(-1.0, ys[11]), (-1.0, ys[0])], color="#777777", style=(0, (4, 3)), lw=1.0)
    line(ax, [(CX - 4.9, ys[11]), (-1.0, ys[11])], color="#777777", style=(0, (4, 3)), lw=1.0)
    arrow(ax, (-1.0, ys[0]), (CX - 4.3, ys[0]), style=(0, (4, 3)), color="#777777")
    ax.text(-1.32, (ys[0] + ys[11]) / 2, "loop to the next segment boundary",
            fontsize=F - 1.5, rotation=90, va="center", color="#555555")
    fig.tight_layout()
    save(fig, "fig_flowchart_v22")


# ------------------------------------------------------------- architecture
def fig_architecture():
    fig, ax = plt.subplots(figsize=(8.0, 11.0))
    ax.set_xlim(0, 13.0)
    ax.set_ylim(0, 19.0)
    ax.axis("off")

    def lane(y0, y1, title):
        ax.add_patch(FancyBboxPatch((0.95, y0), 11.85, y1 - y0,
                     boxstyle="round,pad=0.10", facecolor="#f8f8f8",
                     edgecolor="#bbbbbb", linewidth=1.0))
        ax.text(0.55, (y0 + y1) / 2, title, fontsize=F, fontweight="bold",
                color="#333333", rotation=90, ha="center", va="center")

    lane(13.4, 18.5, "TRAINING")
    lane(7.9, 12.9, "SELECTION + FREEZE")
    lane(0.3, 7.6, "RUNTIME (frozen)")
    ax.text(1.35, 18.18, "train seeds {7, 42, 123, 999} + derived jitter seeds only",
            fontsize=F - 1, color="#555555", ha="left")
    ax.text(1.35, 12.58, "validation seeds {5, 19, 31, 53} only",
            fontsize=F - 1, color="#555555", ha="left")
    ax.text(1.35, 7.28, "one frozen evaluation, held-out seeds {8, 29, 47, 61}",
            fontsize=F - 1, color="#555555", ha="left")

    box(ax, 3.65, 16.90, 5.3, 1.55, "640 domain-randomized\ntraces (16 jittered\nrealizations per\nscenario and seed)", fs=F - 0.5)
    box(ax, 9.65, 16.90, 5.3, 1.55, "true-future lookahead\nteacher (receding\nhorizon, scorer-\naligned labels)", fs=F - 0.5)
    box(ax, 3.65, 14.55, 5.3, 1.10, "111,360 labeled\ndecisions", fs=F - 0.5)
    box(ax, 9.65, 14.55, 5.3, 1.35, "2-layer LSTM, hidden 256,\nattention; heads: actor (8),\nstall-risk (8), predictor (9:\nq10 / q20 / q30); x 5 seeds", fs=F - 1)
    arrow(ax, (6.35, 16.90), (6.95, 16.90))
    # orthogonal routing: long diagonals crossed the lane borders and other boxes
    line(ax, [(9.65, 16.12), (9.65, 15.75), (3.65, 15.75)])
    arrow(ax, (3.65, 15.75), (3.65, 15.13))
    arrow(ax, (6.35, 14.55), (6.95, 14.55))

    box(ax, 6.5, 11.20, 10.6, 1.65, "per-seed validation selection of EVERY decision hyperparameter:\nepoch, veto (self-selected OFF), up-cap, delta;\ndeployed seed chosen on widened validation (123 over the ensemble)", fs=F - 0.5)
    box(ax, 3.65, 8.95, 5.3, 1.10, "frozen checkpoint (every\ndecision in the manifest)", fs=F - 0.5)
    box(ax, 9.65, 8.95, 5.3, 1.10, "ONNX export gated on\nnumerical parity (~1e-6)", fs=F - 0.5)
    line(ax, [(9.65, 13.88), (9.65, 13.15), (6.5, 13.15)])
    arrow(ax, (6.5, 13.15), (6.5, 12.05))
    # in the empty gap BETWEEN the lanes (13.4 = training floor, 12.9 = selection ceiling) and left of
    # the connector run at x >= 6.5, so it collides with neither a lane border nor the arrow
    ax.text(1.35, 13.02, "five trained seed checkpoints", fontsize=F - 1, fontweight="bold",
            color="#5a4500", ha="left", va="bottom")
    line(ax, [(6.5, 10.35), (6.5, 9.85), (3.65, 9.85)])
    arrow(ax, (3.65, 9.85), (3.65, 9.52))
    arrow(ax, (6.35, 8.95), (6.95, 8.95))

    box(ax, 3.65, 5.95, 5.3, 1.25, "telemetry window\n(10 steps x 32\ncross-layer features)", fs=F - 0.5)
    box(ax, 9.65, 5.95, 5.3, 1.25, "quantile head q_raw\nat tau = delta", fs=F - 0.5)
    box(ax, 3.65, 3.85, 5.3, 1.25, "online split-conformal\ncorrection\nbw_lcb = q_raw - Q", fs=F - 0.5)
    box(ax, 9.65, 3.85, 5.3, 1.25, "buffer-reachability\ncertificate\n(phase-aware)", fs=F - 0.5)
    box(ax, 6.5, 1.45, 6.6, 1.05, "in-set selector: argmax over the certified\nset; smoothness up-cap; fetch rung", fs=F - 0.5)
    arrow(ax, (6.35, 5.95), (6.95, 5.95))
    line(ax, [(9.65, 5.32), (9.65, 5.00), (3.65, 5.00)])   # orthogonal, was a lane-crossing diagonal
    arrow(ax, (3.65, 5.00), (3.65, 4.48))
    arrow(ax, (6.35, 3.85), (6.95, 3.85))
    line(ax, [(9.65, 3.22), (9.65, 2.60), (6.5, 2.60)])
    arrow(ax, (6.5, 2.60), (6.5, 1.98))
    line(ax, [(9.65, 8.14), (9.65, 7.75), (11.95, 7.75), (11.95, 7.00)])
    arrow(ax, (11.95, 7.00), (11.30, 6.62), "served model", dx=-0.25, dy=0.45)
    fig.tight_layout()
    save(fig, "fig_architecture_v22")


# ----------------------------------------------------------------- mu sweep
def fig_mu_sweep():
    r = json.load(open(os.path.join(ROOT, "abr_v2/artifacts/v22_s123/robustness_mu.json")))
    series = {
        "pensieve": ("vs Pensieve (trained)", "#1f77b4", (0, (6, 3)), "o"),
        "robustmpc": ("vs RobustMPC", "#d62728", (0, (3, 2, 1, 2)), "s"),
        "ewma": ("vs EWMA", "#2ca02c", (0, (1, 2)), "^"),
        "fcabr_safe": ("vs certificate-only", "#9467bd", (0, (5, 2, 1, 2, 1, 2)), "D"),
    }
    fig, ax = plt.subplots(figsize=(11.8, 6.6))
    for base, (lab, col, dash, mark) in series.items():
        pts = sorted(((c["mu"], c["mean_diff"]) for c in r["cells"]
                      if c["baseline"] == base))
        ax.plot([p[0] for p in pts], [p[1] for p in pts], label=lab,
                color=col, linestyle=dash, marker=mark, markersize=11,
                linewidth=3.2)
    ax.axhline(0, color="black", linewidth=1.2)
    ax.set_xticks(r["mu_grid"])
    ax.set_xlabel("rebuffering weight mu", fontsize=20)
    ax.set_ylabel("QoE difference vs baseline", fontsize=20)
    ax.tick_params(labelsize=18)
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(fontsize=18, framealpha=1.0)
    fig.tight_layout()
    save(fig, "fig_mu_sweep")


# ------------------------------------------------------------------- roster
def fig_roster():
    rep = json.load(open(os.path.join(EV, "report_final_v22.json")))
    ses = json.load(open(os.path.join(EV, "sessions_v22.json")))
    qoe = {s["name"]: s["qoe_mu16"] for s in rep["summaries"]}
    rebuf = {a: sum(sum(x["rebuffer_s"]) for x in ses[a]) for a in ses}
    assert abs(rebuf["fcabr_full"] - 117.0) < 0.5, rebuf["fcabr_full"]
    order = ["fcabr_full", "pensieve", "robustmpc", "fcabr_safe", "ewma",
             "comyco", "bola"]
    labels = ["FC-ABR v2.2\n(deployed)", "Pensieve\n(trained)", "RobustMPC",
              "certificate-\nonly", "EWMA", "Comyco-\nstyle IL", "BOLA"]
    hatches = ["//", "..", "xx", "\\\\", "++", "oo", "--"]
    colors = ["#2b6cb0", "#a0a0a0", "#c0c0c0", "#b0c4d8", "#d8d8d8",
              "#c8b8b8", "#e8e8e8"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(13.6, 6.6))
    x = range(len(order))
    a1.bar(x, [qoe[a] for a in order], color=colors, edgecolor="black",
           hatch=hatches, linewidth=1.2)
    a1.axhline(0, color="black", linewidth=1.2)
    a1.set_xticks(list(x))
    a1.set_xticklabels(labels, fontsize=12.5, rotation=28, ha="right")
    a1.set_ylim(-15.2, 6.2)
    a1.set_ylabel("QoE at mu = 16 (n = 80)", fontsize=17)
    a1.tick_params(axis="y", labelsize=15)
    for i, a in enumerate(order):
        v = qoe[a]
        a1.text(i, v + (0.35 if v >= 0 else -1.25), f"{v:.2f}",
                ha="center", fontsize=13, fontweight="bold")
    a2.bar(x, [rebuf[a] for a in order], color=colors, edgecolor="black",
           hatch=hatches, linewidth=1.2)
    a2.set_yscale("log")
    a2.set_ylim(80, 9000)
    a2.set_xticks(list(x))
    a2.set_xticklabels(labels, fontsize=12.5, rotation=28, ha="right")
    a2.set_ylabel("total rebuffering, s (log scale)", fontsize=17)
    a2.tick_params(axis="y", labelsize=15)
    for i, a in enumerate(order):
        a2.text(i, rebuf[a] * 1.15, f"{rebuf[a]:.0f}", ha="center",
                fontsize=13, fontweight="bold")
    fig.tight_layout()
    save(fig, "fig_roster")


# -------------------------------------------------------------- calibration
def fig_calibration():
    c = json.load(open(os.path.join(EV, "calibration_v22.json")))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.6, 6.0))
    a1.plot([0, 1], [0, 1], linestyle=(0, (1, 2)), color="black",
            linewidth=2.2, label="perfect calibration")
    bins = [b for b in c["reliability"] if b["n"] > 0]
    a1.plot([b["mean_pred"] for b in bins], [b["obs_freq"] for b in bins],
            linestyle=(0, (6, 3)), marker="o", markersize=11, linewidth=3.0,
            color="#d62728", label="stall-risk head (unused)")
    a1.set_xlabel("predicted stall probability", fontsize=19)
    a1.set_ylabel("observed stall frequency", fontsize=19)
    a1.set_xlim(0, 1)
    a1.set_ylim(0, 1)
    a1.tick_params(labelsize=16)
    a1.grid(True, linestyle=":", alpha=0.5)
    # the diagonal runs through the upper-left corner and the head curve hugs the bottom, so the only
    # empty region is the lower-right triangle between them: anchor the legend there, not on the diagonal
    a1.legend(fontsize=13, framealpha=1.0, loc="lower right", bbox_to_anchor=(0.995, 0.10))
    tgt, msr = c["lcb_coverage_target"], c["lcb_raw_head_coverage"]
    a2.bar([0, 1], [tgt, msr], color=["white", "#dce7f2"],
           edgecolor="black", hatch=["", "//"], linewidth=1.4)
    a2.set_xticks([0, 1], ["target\n(1 - delta)", "measured\nhead coverage"],
                  fontsize=16)
    a2.set_ylim(0, 1.0)
    a2.set_ylabel("P(measured throughput >= learned bound)", fontsize=17)
    a2.tick_params(axis="y", labelsize=16)
    for i, v in enumerate([tgt, msr]):
        a2.text(i, v + 0.02, f"{v:.3f}", ha="center", fontsize=16,
                fontweight="bold")
    fig.tight_layout()
    save(fig, "fig_calibration")


if __name__ == "__main__":
    fig_flowchart()
    fig_architecture()
    fig_mu_sweep()
    fig_roster()
    fig_calibration()
    print("all figures regenerated at", DPI, "dpi + EPS masters")


# ------------------------------------------------- per-scenario + oracle headroom
LADDER_KBPS = [200, 400, 800, 1500, 3000, 6000, 10000, 16000]


def _session_qoe(rec, mu=16.0):
    """Re-score one frozen session with the committed linear QoE (mu = 16)."""
    q = [LADDER_KBPS[r] / 1000.0 for r in rec["rungs"]]
    n = len(q)
    reb = sum(rec["rebuffer_s"])
    smooth = sum(abs(q[i] - q[i - 1]) for i in range(1, n)) / n
    return sum(q) / n - mu * reb / n - smooth


def _per_scenario():
    import statistics
    ses = json.load(open(os.path.join(EV, "sessions_v22.json")))
    orc = json.load(open(os.path.join(EV, "oracle_sessions_v22.json")))
    scen = sorted({r["scenario"] for r in ses["fcabr_full"]})
    per = {a: {s: statistics.mean(_session_qoe(r) for r in ses[a] if r["scenario"] == s)
               for s in scen} for a in ses}
    per["oracle"] = {s: statistics.mean(_session_qoe(r) for r in orc if r["scenario"] == s)
                     for s in scen}
    # self-check against the frozen aggregate before anything is plotted
    agg = statistics.mean(per["fcabr_full"][s] for s in scen)
    assert abs(agg - 4.726) < 5e-4, f"per-scenario recomputation drifted: {agg}"
    return scen, per


def fig_per_scenario():
    """Per-scenario margin over the two strongest baselines, against the oracle's own headroom."""
    scen, per = _per_scenario()
    order = sorted(scen, key=lambda s: per["fcabr_full"][s] - per["robustmpc"][s])
    y = range(len(order))
    d_mpc = [per["fcabr_full"][s] - per["robustmpc"][s] for s in order]
    d_pen = [per["fcabr_full"][s] - per["pensieve"][s] for s in order]
    o_mpc = [per["oracle"][s] - per["robustmpc"][s] for s in order]

    fig, ax = plt.subplots(figsize=(12.4, 7.4))
    h = 0.36
    ax.barh([i + h / 2 for i in y], d_mpc, height=h, color="#2b6cb0", edgecolor="black",
            hatch="//", linewidth=1.1, label="FC-ABR minus RobustMPC")
    ax.barh([i - h / 2 for i in y], d_pen, height=h, color="#a0a0a0", edgecolor="black",
            hatch="..", linewidth=1.1, label="FC-ABR minus Pensieve")
    ax.plot(o_mpc, [i + h / 2 for i in y], linestyle="none", marker="D", markersize=10,
            markerfacecolor="white", markeredgecolor="black", markeredgewidth=1.6,
            label="oracle minus RobustMPC (headroom)")
    ax.axvline(0, color="black", linewidth=1.3)
    ax.set_yticks(list(y))
    ax.set_yticklabels(order, fontsize=14)
    ax.set_xlabel("QoE difference at mu = 16 (per scenario, 8 held-out seeds)", fontsize=17)
    ax.tick_params(axis="x", labelsize=15)
    ax.grid(True, axis="x", linestyle=":", alpha=0.5)
    # bars span the full width on several rows, so the legend goes OUTSIDE the axes
    ax.legend(fontsize=13, framealpha=1.0, loc="upper center",
              bbox_to_anchor=(0.5, -0.11), ncol=3)
    fig.tight_layout()
    save(fig, "fig_per_scenario")


def fig_oracle_regret():
    """Oracle regret per controller, with the share of each gap the deployed policy captures."""
    o = json.load(open(os.path.join(EV, "oracle_regret_v22.json")))
    rows = [("FC-ABR v2.2\n(deployed)", o["per_algo"]["fcabr_full"]["regret"], None),
            ("Pensieve\n(trained)", o["per_algo"]["pensieve"]["regret"],
             o["per_algo"]["pensieve"]["captured_by_ours"]),
            ("RobustMPC", o["per_algo"]["robustmpc"]["regret"],
             o["per_algo"]["robustmpc"]["captured_by_ours"]),
            ("certificate-\nonly", o["per_algo"]["fcabr_safe"]["regret"],
             o["per_algo"]["fcabr_safe"]["captured_by_ours"]),
            ("EWMA", o["per_algo"]["ewma"]["regret"], o["per_algo"]["ewma"]["captured_by_ours"])]
    fig, ax = plt.subplots(figsize=(12.0, 6.4))
    x = range(len(rows))
    cols = ["#2b6cb0", "#a0a0a0", "#c0c0c0", "#b0c4d8", "#d8d8d8"]
    hats = ["//", "..", "xx", "\\\\", "++"]
    ax.bar(x, [r[1] for r in rows], color=cols, edgecolor="black", hatch=hats, linewidth=1.2)
    for i, (_, reg, cap) in enumerate(rows):
        ax.text(i, reg + 0.07, f"{reg:.3f}", ha="center", fontsize=14, fontweight="bold")
        if cap is not None:
            ax.text(i, reg / 2.0, f"we capture\n{cap * 100:.1f}%", ha="center", va="center",
                    fontsize=13, fontweight="bold",
                    bbox=dict(facecolor="white", edgecolor="black", boxstyle="round,pad=0.25"))
    ax.set_xticks(list(x))
    ax.set_xticklabels([r[0] for r in rows], fontsize=13)
    ax.set_ylabel("regret vs the clairvoyant planner\n(QoE at mu = 16)", fontsize=16)
    ax.tick_params(axis="y", labelsize=14)
    ax.set_ylim(0, max(r[1] for r in rows) * 1.22)
    ax.grid(True, axis="y", linestyle=":", alpha=0.5)
    fig.tight_layout()
    save(fig, "fig_oracle_regret")


def fig_realizability():
    """The completed 40-pair map: simulator optimum vs what the real player delivers."""
    import statistics
    m = json.load(open(os.path.join(ROOT, "_work/feasibility/realizability_map/delta_map_full40.json")))
    by = {}
    for r in m["pairs"].values():
        if "delta" in r:
            by.setdefault(r["scenario"], []).append(r)
    order = sorted(by, key=lambda s: statistics.mean(x["delta"] for x in by[s]))
    d = [statistics.mean(x["delta"] for x in by[s]) for s in order]
    stall = [statistics.mean(x["stall_s"] for x in by[s]) for s in order]
    x = range(len(order))
    fig, ax = plt.subplots(figsize=(12.6, 6.8))
    ax.bar(x, d, color="#b0c4d8", edgecolor="black", hatch="//", linewidth=1.2,
           label="realizability gap  Delta = V_sim - V_browser")
    ax.axhline(0, color="black", linewidth=1.2)
    ax.axhline(2.0, color="#7a2b2b", linestyle=(0, (6, 3)), linewidth=2.0,
               label="Delta = 2 (collapse threshold)")
    ax.set_xticks(list(x))
    ax.set_xticklabels([s.replace("_", "\n") for s in order], fontsize=11.5)
    ax.set_ylabel("QoE lost to real transport", fontsize=16)
    ax.tick_params(axis="y", labelsize=14)
    ax.grid(True, axis="y", linestyle=":", alpha=0.5)
    ax2 = ax.twinx()
    ax2.plot(list(x), stall, linestyle=(0, (1, 2)), marker="^", markersize=11, linewidth=2.6,
             color="#2ca02c", label="mean replay rebuffering")
    ax2.set_ylabel("mean replay rebuffering (s)", fontsize=16, color="#2ca02c")
    ax2.tick_params(axis="y", labelsize=14, colors="#2ca02c")
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, fontsize=13, framealpha=1.0, loc="upper left")
    fig.tight_layout()
    save(fig, "fig_realizability")


if __name__ == "__main__":
    fig_per_scenario()
    fig_oracle_regret()
    fig_realizability()


# ------------------------------------------------- Algorithm 1 as a typeset float
# A 29-line ASCII listing is not how a journal presents an algorithm. This renders the
# same rule as an algorithm float: ruled header, aligned line numbers, indentation by
# nesting depth, keywords in upper case (the CLRS convention), comments in italic grey.
# Each line is ONE text object: no manual glyph-advance arithmetic, so nothing can collide.
ALG = [
    (0, "", "INPUT:  buffer b0, telemetry window x (10 x 32), per-rung sizes size(r, n),", ""),
    (0, "", "             horizon H, confidence delta, up-cap max_up, phase flag playing,", ""),
    (0, "", "             previous rung r_prev", ""),
    (0, "", "OUTPUT: the ladder rung to fetch next", ""),
    (0, "1", "(logits, risk, pred) <- LSTM(x)", "actor, stall-risk, predictor heads"),
    (0, "2", "q_raw <- predictor quantile at tau = delta", ""),
    (0, "3", "IF the residual window holds at least n_min samples THEN", ""),
    (1, "4", "Q <- empirical (1 - delta) quantile of the raw residuals", ""),
    (1, "5", "bw_lcb <- q_raw - Q", "learned bound, split-conformal"),
    (0, "6", "ELSE", ""),
    (1, "7", "bw_lcb <- classical harmonic-mean bound", "manifest prior at t = 0"),
    (0, "8", "S <- { }", "the certified-safe set"),
    (0, "9", "FOR EACH rung r in the ladder DO", ""),
    (1, "10", "b <- b0;   ok <- true", ""),
    (1, "11", "FOR n = 0 .. H - 1 DO", ""),
    (2, "12", "dl <- size(r, n) / bw_lcb + rtt_ub", ""),
    (2, "13", "IF playing THEN", ""),
    (3, "14", "IF dl > b THEN ok <- false;  BREAK", "safety not provable"),
    (3, "15", "b <- min(b_max, max(0, b - dl) + seg)", "drain dynamics"),
    (2, "16", "ELSE", ""),
    (3, "17", "b <- min(b_max, b + seg)", "startup fill: no drain, no stall"),
    (1, "18", "IF ok THEN S <- S + { r }", ""),
    (0, "19", "IF S = { } THEN RETURN rung 0", "certificate withdraws its promise"),
    (0, "20", "r* <- ARGMAX over S of logits", "selection confined to the set"),
    (0, "21", "IF playing AND r* > r_prev + max_up THEN", ""),
    (1, "22", "r* <- r_prev + max_up", "smoothness cap, exempt at startup"),
    (0, "23", "RETURN r*", ""),
    (0, "24", "AFTER the download: append (q_raw - realized throughput)", ""),
    (1, "25", "to the residual window", "feeds line 4 at the next decision"),
]


def fig_algorithm():
    """Algorithm 1 drawn as a journal-style algorithm float."""
    n = len(ALG)
    fig, ax = plt.subplots(figsize=(9.6, 0.315 * n + 1.1))
    ax.set_xlim(0, 10.0)
    ax.set_ylim(0, n + 2.6)
    ax.axis("off")
    top = n + 2.0

    ax.plot([0.10, 9.90], [top + 0.42, top + 0.42], color="black", linewidth=2.4)
    ax.text(0.28, top - 0.10, "Algorithm 1", fontsize=13, fontweight="bold",
            family="serif", va="center")
    ax.text(2.15, top - 0.10, "FC-ABR v2.2 per-segment decision", fontsize=13,
            family="serif", va="center")
    ax.plot([0.10, 9.90], [top - 0.58, top - 0.58], color="black", linewidth=1.2)

    y = top - 1.25
    for indent, num, code, comment in ALG:
        if num:
            ax.text(0.60, y, num, fontsize=10, family="serif", ha="right",
                    va="center", color="#555555")
        ax.text(0.80 + 0.46 * indent, y, code, fontsize=10.5, family="serif",
                va="center")
        if comment:
            ax.text(9.84, y, f"// {comment}", fontsize=9.2, family="serif",
                    style="italic", color="#6a6a6a", ha="right", va="center")
        y -= 1.0
    ax.plot([0.10, 9.90], [y + 0.58, y + 0.58], color="black", linewidth=2.4)
    fig.tight_layout()
    save(fig, "fig_algorithm")


if __name__ == "__main__":
    fig_algorithm()


def fig_forest():
    """Table 3 as a chart: paired mean difference with 95% CI per baseline."""
    rep = json.load(open(os.path.join(EV, "report_final_v22.json")))
    label = {"pensieve": "Pensieve (trained)", "robustmpc": "RobustMPC",
             "fcabr_safe": "certificate-only", "ewma": "EWMA",
             "comyco": "Comyco-style IL", "bola": "BOLA"}
    rows = sorted((c for c in rep["comparisons_mu16"] if c["baseline"] in label),
                  key=lambda c: c["mean_diff"])
    y = list(range(len(rows)))
    fig, ax = plt.subplots(figsize=(12.2, 6.2))
    for i, c in enumerate(rows):
        lo, hi, m = c["ci_low"], c["ci_high"], c["mean_diff"]
        ax.plot([lo, hi], [i, i], color="black", linewidth=2.2, solid_capstyle="butt")
        for xb in (lo, hi):                      # CI whisker caps
            ax.plot([xb, xb], [i - 0.13, i + 0.13], color="black", linewidth=2.2)
        ax.plot([m], [i], marker="D", markersize=13, markerfacecolor="#2b6cb0",
                markeredgecolor="black", markeredgewidth=1.4, linestyle="none")
        # forest-plot convention: the numeric column is right-aligned in its own gutter,
        # anchored in axes fraction so a wide interval can never spill past the frame
        ax.text(0.995, i, f"{m:+.3f}  [{lo:+.2f}, {hi:+.2f}]", fontsize=12,
                va="center", ha="right", transform=ax.get_yaxis_transform())
    ax.axvline(0, color="#7a2b2b", linestyle=(0, (6, 3)), linewidth=2.0)
    ax.set_yticks(y)
    ax.set_yticklabels([label[c["baseline"]] for c in rows], fontsize=14)
    ax.set_xscale("symlog", linthresh=1.0)
    ax.set_xlim(-0.2, 260)
    ax.set_xticks([0, 0.5, 1, 2, 5, 10, 20])
    ax.set_xticklabels(["0", "0.5", "1", "2", "5", "10", "20"], fontsize=13)
    ax.set_xlabel("paired mean QoE difference, FC-ABR minus baseline (symlog axis)\n"
                  "marker = mean, bar = 95% bootstrap confidence interval", fontsize=15)
    ax.grid(True, axis="x", linestyle=":", alpha=0.5)
    ax.set_ylim(-0.6, len(rows) - 0.15)
    fig.tight_layout()
    save(fig, "fig_forest")


if __name__ == "__main__":
    fig_forest()
