#!/usr/bin/env python3
"""fig_flowchart_v2 — detailed per-segment decision block-scheme of the deployed
ML ABR controller (answers supervisor comment 14: "детальна блок-схема алгоритму,
виконана у Visio" — a detailed, Visio-grade algorithm flowchart).

Faithful to the paper-era runtime code
  paper_artifacts/isolated_image_snapshot/abr/advancedPolicy.js  (decide(),
  modelTarget(), capacityCappedRung(), applyCooldown())
and to Algorithm 1 / Eqs. 4-6, 9-12 of the Scopus twin. Runtime only — no
training machinery. Numeric thresholds appear only where Algorithm 1 states
them (collapse rate 0.2, buffer 10 s, stall-risk 0.15, 1080p rung, 2x held
capacity, 1/2 session buffer ceiling, 2 consecutive ticks); every other
condition is qualitative, as in the paper text.

Output: _work/v2/figs/fig_flowchart_v2.{png,pdf}  (300 dpi, serif, grayscale
+ one accent colour).  Run: .venv-ml/bin/python3 fig_flowchart_v2.py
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
EDGE = "#3f3f3f"     # box borders / neutral arrows
GREY = "#6d6d6d"     # secondary text / rails
FILL = "#ffffff"     # process fill
TERM = "#e2e2e2"     # terminal fill
BAND_A = "#f7f7f7"   # phase band
BAND_B = "#ececec"   # phase band (alternate)
ACC = "#1f4e79"      # single accent (deep blue): feedback loop + gate actions
ACC_T = "#dbe5f0"    # tint of the accent for action boxes
MODEL_T = "#eef2f7"  # lighter tint for the model block

W, H = 30.3, 26.6            # data units (extra bottom band reserved for the legend)
fig, ax = plt.subplots(figsize=(13.9, 12.2))
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.axis("off")

FS = 7.5            # base font size
GAP = 0.40          # vertical gap between spine nodes
BOX_W = 6.4         # process box width
DIA_W = 7.4         # diamond width
RAIL = 4.25         # bypass-rail x offset from column centre
Y_TOP = H - 2.05


# ------------------------------------------------------------- drawing ----
def _box(cx, cy, w, h, text, fc=FILL, ec=EDGE, fs=FS, bold=False, lw=1.2,
         round_=0.10, tc=INK):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                boxstyle=f"round,pad=0.03,rounding_size={round_}",
                                linewidth=lw, edgecolor=ec, facecolor=fc, zorder=3))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, color=tc,
            fontweight="bold" if bold else "normal", zorder=4, linespacing=1.35)


def _term(cx, cy, w, h, text):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h,
                                boxstyle="round,pad=0.03,rounding_size=0.40",
                                linewidth=1.4, edgecolor=INK, facecolor=TERM, zorder=3))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=FS + 0.6, color=INK,
            fontweight="bold", zorder=4, linespacing=1.3)


def _diamond(cx, cy, w, h, text, fs=FS - 0.3):
    ax.add_patch(Polygon([(cx, cy + h / 2), (cx + w / 2, cy),
                          (cx, cy - h / 2), (cx - w / 2, cy)], closed=True,
                         linewidth=1.3, edgecolor=INK, facecolor="#fdfdfd", zorder=3))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, color=INK,
            zorder=4, linespacing=1.32)


def _arrow(p1, p2, color=EDGE, lw=1.4, style="-|>", ls="solid", ms=12, z=2):
    ax.add_patch(FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=ms,
                                 linewidth=lw, color=color, linestyle=ls,
                                 shrinkA=0.5, shrinkB=0.5, zorder=z))


def _line(pts, color=EDGE, lw=1.4, ls="solid", z=2, arrow_end=True, ms=12):
    for a, b in zip(pts[:-2], pts[1:-1]):
        _arrow(a, b, color=color, lw=lw, style="-", ls=ls, z=z)
    _arrow(pts[-2], pts[-1], color=color, lw=lw,
           style="-|>" if arrow_end else "-", ls=ls, ms=ms, z=z)


def _connector(cx, cy, label):
    ax.add_patch(Circle((cx, cy), 0.36, facecolor="white", edgecolor=ACC,
                        linewidth=1.6, zorder=4))
    ax.text(cx, cy, label, ha="center", va="center", fontsize=FS + 0.6,
            color=ACC, fontweight="bold", zorder=5)


# ------------------------------------------------------- column layout ----
class Col:
    """Stack nodes top-down at x=cx; keeps spine geometry for arrows/bands."""

    def __init__(self, cx, y_top):
        self.cx = cx
        self.y = y_top
        self.nodes = []          # (kind, cy, h)

    def _advance(self, h):
        cy = self.y - h / 2
        self.y -= h + GAP
        return cy

    def _join(self, cy, h, label=None, label_color=None):
        if self.nodes:
            _, pcy, ph = self.nodes[-1]
            _arrow((self.cx, pcy - ph / 2), (self.cx, cy + h / 2))
            if label:
                ax.text(self.cx + 0.20, (pcy - ph / 2 + cy + h / 2) / 2, label,
                        ha="left", va="center", fontsize=FS - 0.4,
                        color=label_color or GREY, fontweight="bold")

    def conn(self, label):
        cy = self._advance(0.72)
        self._join(cy, 0.72)
        _connector(self.cx, cy, label)
        self.nodes.append(("conn", cy, 0.72))
        return cy

    def term(self, text, h=1.0, w=5.6):
        cy = self._advance(h)
        self._join(cy, h)
        _term(self.cx, cy, w, h, text)
        self.nodes.append(("term", cy, h))
        return cy

    def proc(self, text, h, w=BOX_W, fs=FS, fc=FILL, ec=EDGE, bold=False):
        cy = self._advance(h)
        self._join(cy, h)
        _box(self.cx, cy, w, h, text, fc=fc, ec=ec, fs=fs, bold=bold)
        self.nodes.append(("proc", cy, h))
        return cy

    def gate(self, dia_text, act_text, dia_h, act_h, no_label="no",
             yes_join=None, act_fs=FS - 0.2, dia_fs=FS - 0.3, dia_w=DIA_W):
        """Diamond + accent action box below (yes); right bypass rail (no)."""
        d_cy = self._advance(dia_h)
        self._join(d_cy, dia_h, label=yes_join)
        _diamond(self.cx, d_cy, dia_w, dia_h, dia_text, fs=dia_fs)
        self.nodes.append(("dia", d_cy, dia_h))
        a_cy = self._advance(act_h)
        _arrow((self.cx, d_cy - dia_h / 2), (self.cx, a_cy + act_h / 2))
        ax.text(self.cx + 0.20, (d_cy - dia_h / 2 + a_cy + act_h / 2) / 2, "yes",
                ha="left", va="center", fontsize=FS - 0.4, color=ACC,
                fontweight="bold")
        _box(self.cx, a_cy, BOX_W - 0.4, act_h, act_text, fc=ACC_T, ec=ACC,
             fs=act_fs)
        self.nodes.append(("act", a_cy, act_h))
        # no: right vertex -> rail -> merge below the action box
        rail_x = self.cx + RAIL
        merge_y = a_cy - act_h / 2 - GAP / 2
        _line([(self.cx + dia_w / 2, d_cy), (rail_x, d_cy),
               (rail_x, merge_y), (self.cx + 0.02, merge_y)],
              color=GREY, lw=1.1, arrow_end=False)
        ax.text(self.cx + dia_w / 2 + 0.14, d_cy + 0.26, no_label, ha="left",
                va="center", fontsize=FS - 0.4, color=GREY, fontweight="bold")
        return d_cy, a_cy


def band(col, first, last, label, fc):
    top = col.nodes[first][1] + col.nodes[first][2] / 2 + 0.22
    bot = col.nodes[last][1] - col.nodes[last][2] / 2 - 0.22
    x0 = col.cx - DIA_W / 2 - 0.72
    x1 = col.cx + RAIL + 0.34
    ax.add_patch(FancyBboxPatch((x0, bot), x1 - x0, top - bot,
                                boxstyle="round,pad=0.02,rounding_size=0.14",
                                linewidth=0.7, edgecolor="#cfcfcf",
                                facecolor=fc, zorder=1))
    ax.text(x0 + 0.26, (top + bot) / 2, label, rotation=90, ha="center",
            va="center", fontsize=FS - 0.7, color="#555555",
            fontweight="bold", zorder=2)


# ================================================================ COLUMN 1 =
c1 = Col(5.3, Y_TOP)

c1.term("Decision tick $t$\n(once per second, at the segment boundary)", h=1.1)
c1.proc("Read causal telemetry: throughput, buffer, RTT,\nqueue delay, jitter,"
        " packet loss, cross-traffic, stall state", h=1.15)
c1.proc("Update the 44-feature vector; append to the 10-step\nwindow;"
        " normalise $\\tilde{x} = \\mathrm{clip}(x/s,\\ -c,\\ +c)$   (Eq. 4)", h=1.15)
c1.proc("LSTM inference (Eq. 5): 2-layer LSTM (hidden 128)\n+ additive attention"
        " over the window $\\rightarrow$ five heads:\nactor $\\pi(a)$ · critic $V$ ·"
        " action-value $Q(a)$ ·\nthroughput/RTT predictor · stall-risk $P_{stall}(a)$",
        h=1.95, fc=MODEL_T, ec=ACC)
c1.proc("Congestion precursor $P_t$ (Eq. 6): baseline-relative\nrise of queue /"
        " RTT / loss / cross-traffic —\nleads a throughput cliff by several seconds",
        h=1.5)

# --- model-valid fork: "no" = causal fallback, rejoins at connector A ------
d1_cy = c1._advance(1.35)
c1._join(d1_cy, 1.35)
_diamond(c1.cx, d1_cy, 5.6, 1.35, "Model output\npresent and valid?", fs=FS - 0.2)
c1.nodes.append(("dia", d1_cy, 1.35))

c1.proc("Candidate $\\hat{a}$ = argmax over the 8 rungs of the\nactor-dominant"
        " blend of $\\pi(a)$ and $Q(a)$   (Eq. 9);\nhold the current rung unless the"
        " winning score\nclears the switch-hysteresis margin", h=1.9,
        fs=FS - 0.1)
# 'yes' label on the join above the candidate box
ax.text(c1.cx + 0.20, d1_cy - 1.35 / 2 - GAP / 2, "yes", ha="left", va="center",
        fontsize=FS - 0.4, color=ACC, fontweight="bold")

c1.gate("Stall-risk veto  (Eq. 10):\n$P_{stall}(\\hat{a}) \\geq \\tau(b,\\ P_t)$ ?\n"
        "(bar: precursor $\\uparrow$ tightens, buffer $\\uparrow$ relaxes)",
        "Early downgrade:  $a^{*} \\leftarrow$ highest rung $r \\leq \\hat{a}$\n"
        "with $P_{stall}(r) < \\tau$ — step down before the cliff\n(only rungs the"
        " throughput cannot afford are vetoed)",
        dia_h=2.0, act_h=1.5, no_label="no:  $a^{*}\\leftarrow\\hat{a}$")
c1.proc("Start-up guard: first decisions on a thin buffer\nare capped at a"
        " moderate rung (480p)", h=1.1)

a_out = c1.conn("A")

# fallback rail (no-branch of the model-valid diamond) down to connector A
rail_x = c1.cx + RAIL
_line([(c1.cx + 5.6 / 2, d1_cy), (rail_x, d1_cy), (rail_x, a_out),
       (c1.cx + 0.38, a_out)], color=GREY, lw=1.1)
ax.text(c1.cx + 5.6 / 2 + 0.14, d1_cy + 0.26, "no", ha="left", va="center",
        fontsize=FS - 0.4, color=GREY, fontweight="bold")
ax.text(rail_x + 0.24, (d1_cy + a_out) / 2 - 0.3,
        "causal fallback (model warm-up / error): rung matched to the\n"
        "risk-discounted measured throughput; floor on a thin buffer",
        rotation=90, ha="center", va="center", fontsize=FS - 0.9, color=GREY,
        fontstyle="italic")

band(c1, 0, 2, "PHASE 1 · SENSE", BAND_A)
band(c1, 3, 5, "PHASE 2 · INFER", BAND_B)
band(c1, 6, 9, "PHASE 3 · CANDIDATE", BAND_A)

# ================================================================ COLUMN 2 =
c2 = Col(14.7, Y_TOP)
c2.conn("A")

c2.gate("Capture  (Eq. 12):\nmodel asks $\\leq$ held rung,  measured capacity"
        " $\\geq 2\\times$ held,\nbuffer $\\geq \\frac{1}{2}$ session ceiling,"
        " congestion flat —\nfor $\\geq$ 2 consecutive ticks?",
        "Climb one rung above the held target\n(recover quality the link provably"
        " sustains)", dia_h=2.3, act_h=1.05)
c2.proc("Deep-buffer hold / proven-window bridge: on a deep\nbuffer keep the held"
        " rung while the drain law leaves\n$\\geq$ 3 fetchable segments — absorb"
        " short capacity windows", h=1.6)
c2.gate("Buffer floor (panic):\nbuffer below the panic threshold —\nimminent"
        " rebuffer / early stall recovery?",
        "$a^{*} \\leftarrow$ floor rung (144p);  arm the window-entry\nhold"
        " (pre-buffer, then release at the measured need)",
        dia_h=1.9, act_h=1.15)
c2.proc("Capacity clamp:  $a^{*} \\leftarrow \\min(a^{*},\\ capCap)$;   $capCap$ ="
        "\nhighest rung whose 4 s segment downloads within a\nbuffer-proportional"
        " budget at the congestion-discounted\nthroughput  (raw fast-down on a collapse)",
        h=1.9)
c2.proc("Precursor-aware reserve tiers: high rungs require\nbuffer reserve growing"
        " with $P_t$;  evict to the floor if a\nheavy fragment is in flight into"
        " saturated congestion", h=1.6)
c2.gate("Up-move?\n($a^{*}$ above the previously admitted rung)",
        "Up-move discipline: at most one rung per decision,\nadmitted only with a"
        " two-tick sustained-capacity\nproof on a healthy buffer — otherwise hold",
        dia_h=1.45, act_h=1.5, dia_w=6.6)

b_out = c2.conn("B")

band(c2, 1, 3, "PHASE 4 · CAPTURE & HOLD", BAND_B)
band(c2, 4, 7, "PHASE 5 · SAFETY GATES (may only lower)", BAND_A)
band(c2, 8, 9, "PHASE 6 · PACING", BAND_B)

# ================================================================ COLUMN 3 =
c3 = Col(24.1, Y_TOP)
c3.conn("B")

c3.gate("Oscillation guard:\nvoluntary down-move while capacity still\ncovers the"
        " held rung, buffer deep, no precursor?",
        "Damp: limit the voluntary drop to one rung\n(safety downgrades always pass"
        " immediately)", dia_h=1.9, act_h=1.05)
c3.proc("Upgrade cooldown: up-switches are rate-limited unless\na clean decisive"
        " climb is proven; downgrades are\nnever delayed", h=1.5)
c3.gate("Danger clamp  (Alg. 1, line 12):\nthin buffer with deteriorating"
        " throughput, elevated\ncongestion, or capacity below the middle rung?",
        "$a^{*} \\leftarrow \\min(a^{*}$, lower-middle rung$)$ —\nno heavy fragment"
        " into a forming drop", dia_h=1.95, act_h=1.05)
c3.gate("Volatility over-commit cap  (Eq. 11):\nswinging link (collapse rate $>$"
        " 0.2),  buffer $<$ 10 s,\n$a^{*}$ above the 1080p rung  and the model's"
        " own\n$P_{stall}(a^{*}) > 0.15$?",
        "$a^{*} \\leftarrow$ sustainable middle rung (1080p, 6 Mb/s)\n— break the"
        " over-commit $\\rightarrow$ drain $\\rightarrow$ panic cycle",
        dia_h=2.3, act_h=1.1)
c3.proc("Bound to the ladder and the measured capacity envelope:\n$a^{*}"
        " \\leftarrow \\mathrm{clamp}(a^{*},\\ \\mathrm{floor},\\ capCap)$", h=1.15)
c3.term("Fetch the next segment at rung $a^{*}$", h=1.0, w=5.4)

band(c3, 1, 3, "PHASE 7 · ANTI-OSCILLATION", BAND_A)
band(c3, 4, 7, "PHASE 8 · RISK CAPS (final word)", BAND_B)
band(c3, 8, 9, "PHASE 9 · ACT", BAND_A)

# ====================================================== FEEDBACK CONTOUR ==
fetch_cy, fetch_h = c3.nodes[-1][1], c3.nodes[-1][2]
t1_cy = c1.nodes[0][1]
fb_y = fetch_cy - fetch_h / 2 - 0.6
top_y = H - 0.6
_line([(c3.cx, fetch_cy - fetch_h / 2), (c3.cx, fb_y), (W - 0.6, fb_y),
       (W - 0.6, top_y), (0.6, top_y), (0.6, t1_cy), (c1.cx - 5.6 / 2, t1_cy)],
      color=ACC, lw=2.8, ms=20)
ax.text((W - 0.6 + 0.6) / 2, top_y + 0.28,
        "FEEDBACK: playback drains the buffer; the fetched segment's measured"
        " download updates buffer, throughput and telemetry $\\rightarrow$ next"
        " decision tick  (closed per-second control loop)",
        ha="center", va="center", fontsize=FS + 0.4, color=ACC, fontweight="bold")
ax.text(W - 0.6 + 0.26, (fb_y + top_y) / 2, "feedback", rotation=90, ha="center",
        va="center", fontsize=FS - 0.6, color=ACC, fontstyle="italic")

# ------------------------------------------------------------- legend -----
# Reserved bottom band, kept clear of every column and of the feedback rails.
lx0, ly0 = 1.6, 0.75
lw_, lh_ = 19.2, 2.85
ly_top = ly0 + lh_
ax.add_patch(FancyBboxPatch((lx0, ly0), lw_, lh_,
                            boxstyle="round,pad=0.03,rounding_size=0.12",
                            linewidth=0.9, edgecolor="#bbbbbb",
                            facecolor="white", zorder=5))
ax.text(lx0 + 0.45, ly_top - 0.45, "Legend", fontsize=FS + 1.0, fontweight="bold",
        color=INK, zorder=6)
colL = lx0 + 0.55
colR = lx0 + 10.1
r1 = ly_top - 1.30
r2 = r1 - 0.95
# left column
_arrow((colL, r1), (colL + 1.05, r1), z=6)
ax.text(colL + 1.30, r1, "action sequence (control flow)", fontsize=FS,
        va="center", color=INK, zorder=6)
_arrow((colL, r2), (colL + 1.05, r2), color=ACC, lw=2.7, ms=17, z=6)
ax.text(colL + 1.30, r2, "feedback contour (telemetry $\\rightarrow$ next tick)",
        fontsize=FS, va="center", color=INK, zorder=6)
# right column — icons drawn directly at high zorder (above the legend panel)
dcx, dw, dh = colR + 0.45, 0.95, 0.58
ax.add_patch(Polygon([(dcx, r1 + dh / 2), (dcx + dw / 2, r1),
                      (dcx, r1 - dh / 2), (dcx - dw / 2, r1)], closed=True,
                     linewidth=1.3, edgecolor=INK, facecolor="#fdfdfd", zorder=6))
ax.text(colR + 1.10, r1, "decision gate of the deployed policy", fontsize=FS,
        va="center", color=INK, zorder=6)
ax.add_patch(FancyBboxPatch((colR + 0.45 - 0.525, r2 - 0.22), 1.05, 0.44,
                            boxstyle="round,pad=0.02,rounding_size=0.08",
                            linewidth=1.2, edgecolor=ACC, facecolor=ACC_T, zorder=6))
ax.text(colR + 1.10, r2, "gate action on “yes” (lowers the rung, except the\n"
        "capacity-proven capture climb)", fontsize=FS, va="center", color=INK,
        zorder=6, linespacing=1.25)

fig.savefig(f"{OUT}/fig_flowchart_v2.png", dpi=300, bbox_inches="tight",
            facecolor="white")
fig.savefig(f"{OUT}/fig_flowchart_v2.pdf", bbox_inches="tight", facecolor="white")
plt.close(fig)
print(f"wrote {OUT}/fig_flowchart_v2.png and .pdf")
