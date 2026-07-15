#!/usr/bin/env python3
"""fig_architecture_v2 — closed-loop, role-grouped architecture of the deployed
ML ABR controller (answers supervisor comment 15: "погана структура рисунка:
нема чіткого відображення зворотного контуру керування, розмежування ролей
компонентів. бракує деталізації та більш чіткої послідовності дій" — the figure
must show a clear feedback-control contour, separate the components by role, and
give a detailed, clearly-ordered sequence of actions).

Design answers each part of the criticism explicitly:
  * ROLE SEPARATION  — five labelled lanes: Player/browser | Telemetry & feature
    builder | LSTM value model (5 heads) | Policy / safety-and-capture layer |
    Cloud/CDN origin.  Every block sits in exactly one lane.
  * ACTION SEQUENCE  — a numbered per-segment control cycle 1..6 threads the lanes
    left-to-right; each hop is a circled step.
  * FEEDBACK CONTOUR — an explicit BOLD accent arrow closes the loop: the fetched
    segment's measured download updates buffer & throughput, which re-enter the
    feature builder on the next 1 s tick.
  * DETAIL           — the trunk, all five heads, the 44/10 tensor, the eight-rung
    4K ladder, and every governing equation (Eqs. 4-6, 9-12; Alg. 1 line 12) are
    named, faithfully to paper_artifacts/isolated_image_snapshot/abr/
    advancedPolicy.js and to Section 5.1-5.2 / Fig. 1 of the Scopus twin.

Runtime only. Output: _work/v2/figs/fig_architecture_v2.{png,pdf}  (300 dpi,
serif, grayscale + one accent colour).  Run: .venv-ml/bin/python3 fig_architecture_v2.py
"""
import os
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Polygon, Circle

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------- style ----
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "STIX Two Text", "STIXGeneral", "DejaVu Serif"],
    "mathtext.fontset": "stix",
})
INK = "#111111"      # text
EDGE = "#3f3f3f"     # box borders
GREY = "#6d6d6d"     # secondary / data-flow arrows
FILL = "#ffffff"     # process fill
ACC = "#1f4e79"      # single accent (deep blue): feedback loop + safety role
ACC_T = "#dbe5f0"    # accent tint (safety-layer / output boxes)
MODEL_T = "#eef2f7"  # model trunk / heads tint
LANE_A = "#f6f6f6"   # lane background
LANE_B = "#eef0f2"   # lane background (alternate)
HEAD_BG = "#e4e4e4"  # lane header band

W, H = 33.4, 20.6
fig, ax = plt.subplots(figsize=(15.6, 9.6))
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")

FS = 8.0


# ------------------------------------------------------------- drawing ----
def box(cx, cy, w, h, text, fc=FILL, ec=EDGE, fs=FS, bold=False, lw=1.2,
        round_=0.10, tc=INK, z=3):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                boxstyle=f"round,pad=0.03,rounding_size={round_}",
                                linewidth=lw, edgecolor=ec, facecolor=fc, zorder=z))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, color=tc,
            fontweight="bold" if bold else "normal", zorder=z + 1, linespacing=1.3)


def arrow(p1, p2, color=EDGE, lw=1.6, style="-|>", ls="solid", ms=13, z=4):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=ms,
                                 linewidth=lw, color=color, linestyle=ls,
                                 shrinkA=1.0, shrinkB=1.0, zorder=z,
                                 connectionstyle="arc3"))


def elbow(pts, color=EDGE, lw=1.6, ls="solid", ms=13, z=4, arrow=True):
    for a, b in zip(pts[:-2], pts[1:-1]):
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-", linewidth=lw,
                                     color=color, linestyle=ls, zorder=z,
                                     shrinkA=0, shrinkB=0))
    ax.add_patch(FancyArrowPatch(pts[-2], pts[-1],
                                 arrowstyle="-|>" if arrow else "-",
                                 mutation_scale=ms, linewidth=lw, color=color,
                                 linestyle=ls, zorder=z, shrinkA=0, shrinkB=1.0))


def step(cx, cy, n, color=ACC):
    ax.add_patch(Circle((cx, cy), 0.42, facecolor="white", edgecolor=color,
                        linewidth=1.7, zorder=8))
    ax.text(cx, cy, str(n), ha="center", va="center", fontsize=FS + 0.5,
            color=color, fontweight="bold", zorder=9)


# -------------------------------------------------------- lane geometry ----
LANE_W = 6.05
GAP = 0.30
X0 = 0.55
centers = [X0 + LANE_W / 2 + i * (LANE_W + GAP) for i in range(5)]
LANE_TOP = 17.65        # top of lane body (below header)
LANE_BOT = 2.55         # bottom of lane body
HEAD_Y = 18.35          # header band centre

lanes = [
    ("PLAYER  /  BROWSER", LANE_A),
    ("TELEMETRY  &  FEATURE BUILDER", LANE_B),
    ("LSTM VALUE MODEL   (ONNX, in-browser)", LANE_A),
    ("POLICY :  SAFETY-&-CAPTURE LAYER", LANE_B),
    ("CLOUD  /  CDN ORIGIN", LANE_A),
]
for cx, (title, fc) in zip(centers, lanes):
    ax.add_patch(FancyBboxPatch((cx - LANE_W / 2, LANE_BOT), LANE_W,
                                LANE_TOP - LANE_BOT,
                                boxstyle="round,pad=0.02,rounding_size=0.10",
                                linewidth=0.8, edgecolor="#c9c9c9", facecolor=fc,
                                zorder=1))
    ax.add_patch(FancyBboxPatch((cx - LANE_W / 2, HEAD_Y - 0.52), LANE_W, 1.04,
                                boxstyle="round,pad=0.02,rounding_size=0.10",
                                linewidth=1.0, edgecolor="#9c9c9c",
                                facecolor=HEAD_BG, zorder=2))
    ax.text(cx, HEAD_Y, title, ha="center", va="center", fontsize=FS + 0.3,
            color=INK, fontweight="bold", zorder=3)

BW = LANE_W - 0.55       # standard box width inside a lane

# ================================================================ LANE 1 ==
c1 = centers[0]
box(c1, 16.35, BW, 1.15, "HLS.js media player\n(HTTP adaptive streaming client)",
    bold=True)
box(c1, 13.55, BW, 1.45, "Playback buffer\ndrains at 1× during playback\n"
    "empty buffer $=$ rebuffering stall")
box(c1, 10.75, BW, 1.30, "Decode & render the fetched\n4K segment; emit player\n"
    "events (ready-state, HLS warnings)")
box(c1, 8.05, BW, 1.20, "Measured per-segment download\n$\\rightarrow$ observed"
    " throughput & RTT")

# ================================================================ LANE 2 ==
c2 = centers[1]
box(c2, 16.30, BW, 1.55, "Per-second cross-layer telemetry:\nthroughput · buffer"
    " · RTT · queue delay ·\njitter · loss · cross-traffic · stalls ·\nswitch /"
    " player events", fs=FS - 0.3)
box(c2, 13.30, BW, 1.95, "44 causal features  ×  10-step window\n$\\rightarrow$"
    " $[1,\\,10,\\,44]$ causal tensor\n"
    "9 tp/capacity · 8 buffer/playback · 4 RTT\n5 congestion · 4 stall · 4 events\n"
    "3 derived-risk · 3 QoE · 4 client/timing", fs=FS - 0.6)
box(c2, 10.45, BW, 1.20, "Per-feature normalise & clamp\n"
    "$\\tilde{x} = \\mathrm{clip}(x/s,\\ -c,\\ +c)$   (Eq. 4)")
box(c2, 7.60, BW, 1.55, "Congestion precursor  $P_t$   (Eq. 6)\nbaseline-relative"
    " rise of queue /\nRTT / loss / cross-traffic —\nleads a throughput cliff",
    fc="#f2ecec", ec="#8f5a52", tc="#5f3a34", fs=FS - 0.3)

# ================================================================ LANE 3 ==
c3 = centers[2]
box(c3, 16.05, BW, 1.85, "Shared trunk\n2-layer LSTM  (hidden 128,\ndropout 0.18)"
    "\n$+$ additive attention over\nthe 10 steps   (Eq. 5)", fc=MODEL_T, ec=ACC,
    bold=True, fs=FS - 0.2)
heads = [
    ("Actor  $\\pi(a)$  —  policy over the 8 rungs", MODEL_T, ACC, INK),
    ("Critic  $V$  —  scalar state value", MODEL_T, ACC, INK),
    ("Action-value  $Q(a)$  —  per-rung return", MODEL_T, ACC, INK),
    ("Predictor  —  8 s-ahead tp / buffer / RTT", MODEL_T, ACC, INK),
    ("Stall-risk  $P_{stall}(a)$  —  per-rung\nrebuffer probability (calibrated)",
     "#f2ecec", "#8f5a52", "#5f3a34"),
]
hy0, hh, hgap = 13.15, 1.00, 0.34
HW = BW - 0.55                       # heads narrower -> left channel for the bus
hcx = c3 + 0.28                      # shift right, leaving a shared-trunk bus lane
head_ys = []
for i, (txt, fc, ec, tc) in enumerate(heads):
    hy = hy0 - i * (hh + hgap)
    hbox = 1.30 if i == 4 else hh
    box(hcx, hy, HW, hbox, txt, fc=fc, ec=ec, tc=tc, fs=FS - 0.6,
        bold=(i == 4))
    head_ys.append(hy)

# ================================================================ LANE 4 ==
c4 = centers[3]
box(c4, 16.30, BW, 1.35, "Learned target  $\\hat{a}$ = argmax of the\n"
    "actor-dominant blend of $\\pi(a),\\,Q(a)$\n(Eq. 9)  ·  switch hysteresis",
    fs=FS - 0.2)
box(c4, 13.75, BW, 1.30, "Stall-risk veto   (Eq. 10)\nhighest rung with "
    "$P_{stall} < \\tau(b,\\,P_t)$\n— early downgrade before the cliff", fs=FS - 0.2)
box(c4, 11.30, BW, 1.30, "Capacity clamp  +  reserve tiers\nbuffer-proportional,"
    " congestion-\ndiscounted measured envelope", fs=FS - 0.2)
box(c4, 8.85, BW, 1.30, "Over-commit cap (Eq. 11) · capture\nclimb (Eq. 12) ·"
    " danger clamp\n(Alg. 1, line 12)", fs=FS - 0.2)
box(c4, 6.45, BW, 1.25, "Selected rung  $a^{*}$\nwithin the measured-capacity\n"
    "envelope (never above what the\nlink is estimated to deliver)", fc=ACC_T,
    ec=ACC, bold=True, fs=FS - 0.2)

# ================================================================ LANE 5 ==
c5 = centers[4]
box(c5, 16.30, BW, 1.20, "Cloud / CDN segment origin\n(encode · store · serve)",
    bold=True)
box(c5, 13.35, BW, 2.05, "8-rung 4K UHD encoding ladder\n"
    "0.2 / 0.4 / 0.8 / 1.5 / 3 / 6 / 10 / 16 Mb/s\n"
    "144p · 240p · 360p · 480p · 720p ·\n1080p · 1440p · 2160p UHD\n"
    "(top rung = full 4K UHD)", fs=FS - 0.5)
box(c5, 10.35, BW, 1.35, "Fetch the 4K segment at rung $a^{*}$\nover the"
    " deterministic, wall-clock-\nlocked delivery channel")

# ================================================ intra-lane sequence ====
def seq(cx, y1, y2, color=GREY, lw=1.35):
    arrow((cx, y1), (cx, y2), color=color, lw=lw, ms=10)


# lane 1 (player): player -> buffer -> render -> measured download
seq(c1, 15.78, 14.28); seq(c1, 12.83, 11.40); seq(c1, 10.10, 8.65)
# lane 2 (feature builder): telemetry -> tensor -> normalise; -> precursor
seq(c2, 15.53, 14.28); seq(c2, 12.33, 11.05); seq(c2, 9.85, 8.38)
# lane 3 (model): shared trunk feeds the five heads via a left-side bus
x_bus = hcx - HW / 2 - 0.26
arrow((c3, 15.13), (x_bus, head_ys[0]), color=GREY, lw=1.2, ms=9)
ax.add_patch(FancyArrowPatch((x_bus, head_ys[0]), (x_bus, head_ys[-1]),
                             arrowstyle="-", linewidth=1.2, color=GREY, zorder=4,
                             shrinkA=0, shrinkB=0))
for hy in head_ys:
    arrow((x_bus, hy), (hcx - HW / 2, hy), color=GREY, lw=1.05, ms=8)
# lane 4 (policy): ordered safety-and-capture pipeline (top -> bottom)
seq(c4, 15.63, 14.40, color=EDGE); seq(c4, 13.10, 11.95, color=EDGE)
seq(c4, 10.65, 9.50, color=EDGE); seq(c4, 8.20, 7.08, color=EDGE)
# lane 5 (cdn): origin -> ladder -> fetch
seq(c5, 15.70, 14.38); seq(c5, 12.33, 11.03)

# ================================================== control-cycle arrows ==
# 1  player telemetry  ->  feature builder
arrow((c1 + BW / 2, 16.35), (c2 - BW / 2, 16.30), color=GREY)
step((c1 + centers[1]) / 2, 17.05, 1)
# 2  normalised tensor  ->  LSTM trunk
arrow((c2 + BW / 2, 10.45), (c3 - BW / 2, 16.05), color=GREY)
step((c2 + centers[2]) / 2, 13.75, 2)
# 3  five heads  ->  policy
arrow((c3 + BW / 2, 10.9), (c4 - BW / 2, 15.0), color=EDGE, lw=1.7)
step((c3 + centers[3]) / 2, 13.75, 3)
ax.text((c3 + c4) / 2 + 0.05, 12.15, "5 head\noutputs", ha="center", va="center",
        fontsize=FS - 1.1, color=EDGE, fontstyle="italic")
# 4  selected rung a*  ->  CDN fetch
arrow((c4 + BW / 2, 6.45), (c5 - BW / 2, 10.35), color=EDGE, lw=1.7)
step((c4 + centers[4]) / 2, 8.4, 4)
ax.text((c4 + c5) / 2, 7.55, "request\nrung $a^{*}$", ha="center", va="center",
        fontsize=FS - 1.1, color=EDGE, fontstyle="italic")

# 5  CDN fetch  ->  player buffer  (segment delivery; wraps over the top-right)
TOPY = 19.35
RMARGIN = c5 + LANE_W / 2 + 0.65
elbow([(c5 + BW / 2, 10.35), (RMARGIN, 10.35), (RMARGIN, TOPY),
       (c1, TOPY), (c1, 16.93)], color=EDGE, lw=1.7)
step((c1 + RMARGIN) / 2, TOPY, 5)
ax.text((c1 + RMARGIN) / 2, TOPY + 0.34, "deliver the 4K segment at rung $a^{*}$  "
        "(fills the playback buffer)", ha="center", va="bottom", fontsize=FS - 0.3,
        color=INK, fontweight="bold")

# 6  FEEDBACK contour (bold accent): player state -> telemetry input (closes to 1)
FBY = 1.35
fb_up_x = c2 - BW / 2 - 0.18
elbow([(c1, 7.45), (c1, FBY), (fb_up_x, FBY), (fb_up_x, 16.30),
       (c2 - BW / 2, 16.30)], color=ACC, lw=3.0, ms=20)
step((c1 + fb_up_x) / 2, FBY, 6, color=ACC)
ax.text(centers[2] + 1.0, 2.02, "FEEDBACK — the fetched segment's measured download"
        " updates buffer & throughput $\\rightarrow$ the next 1 s decision tick"
        "  (closed per-segment control loop)", ha="center", va="center",
        fontsize=FS - 0.2, color=ACC, fontweight="bold")

# ------------------------------------------------------------- legend -----
lx0, ly0, lw_, lh_ = X0, 0.10, 21.6, 0.98
ax.add_patch(FancyBboxPatch((lx0, ly0), lw_, lh_,
                            boxstyle="round,pad=0.02,rounding_size=0.10",
                            linewidth=0.8, edgecolor="#bbbbbb", facecolor="white",
                            zorder=6))
ly = ly0 + lh_ / 2
ax.text(lx0 + 0.35, ly, "Legend:", fontsize=FS, fontweight="bold", va="center",
        color=INK, zorder=7)
x = lx0 + 2.45
arrow((x, ly), (x + 1.0, ly), color=GREY, z=7)
ax.text(x + 1.2, ly, "data flow (telemetry & features)", fontsize=FS - 0.4,
        va="center", color=INK, zorder=7)
x += 7.15
arrow((x, ly), (x + 1.0, ly), color=EDGE, lw=1.7, z=7)
ax.text(x + 1.2, ly, "control flow (heads · decision · request)", fontsize=FS - 0.4,
        va="center", color=INK, zorder=7)
x += 7.6
arrow((x, ly), (x + 1.0, ly), color=ACC, lw=3.0, ms=18, z=7)
ax.text(x + 1.2, ly, "feedback contour", fontsize=FS - 0.4, va="center",
        color=INK, zorder=7)

fig.savefig(f"{OUT}/fig_architecture_v2.png", dpi=300, bbox_inches="tight",
            facecolor="white")
fig.savefig(f"{OUT}/fig_architecture_v2.pdf", bbox_inches="tight", facecolor="white")
plt.close(fig)
print(f"wrote {OUT}/fig_architecture_v2.png and .pdf")
