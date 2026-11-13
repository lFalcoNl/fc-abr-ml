#!/usr/bin/env python3
"""Camera-ready paper for LEA-2026 (12th International Youth Science Forum "Litteris et Artibus", Lviv Polytechnic,
conference CSE-2026, section "Computer Systems and Networks" / "Telecommunication Technology").

Built on the OFFICIAL template (_src/LEA-2026_template.doc, downloaded from https://peers.international/lea-2026):
the .doc is converted to .docx with LibreOffice into a temporary folder, its body is emptied (header with the page
number, footer, page setup with mirrored 15/25 mm margins and all styles are kept; the sample OLE equation and logo
are dropped) and the paper is written with the template's own styles: Main Title, Author, Affilation, Abstract,
Index Terms, Heading (numbered sections, Roman numerals typed in), "Heading 11" (= the template's "Heading 1" as
LibreOffice names it; unnumbered Conclusion / Acknowledgments / References, as in the template), Text, Table,
Table head, Figure, Equation, References. The written rules of the template override the template's style sizes
where they disagree (title 14 pt, authors 12 pt, affiliation 10 pt, figure captions 12 pt). The footer of the template
still names the 2024 forum; it is updated to the LEA-2026 dates.

Content: a condensed English version of the closed confirmatory experiment (journals/n7_computersystem: the English
text and its result tables; every number is taken from there). Figures are redrawn from paper_uk/figures/data at
their printed width (16 cm), every label >= 8 pt, greyscale, and are also saved as separate 300 dpi TIFF files
(figures/fig1.tif ...), as the forum requires. References: APA entries from paper_uk/src/refs.json, numbered in order
of first citation; Ukrainian journal titles transliterated as the forum asks.
Length: 6 full A4 pages in the LibreOffice render (the forum asks for at least 4 full pages and sets no maximum).

Usage: python3 build_lea.py   (needs LibreOffice, pandoc, python-docx, matplotlib, Pillow, pdfinfo)
Output: lea2026_fcabr.docx, lea2026_fcabr.pdf, figures/fig{1,2,3}.tif (+ .png used inside the .docx)
"""
from __future__ import annotations

import copy
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from docx import Document  # noqa: E402
from docx.enum.table import WD_TABLE_ALIGNMENT  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT  # noqa: E402
from docx.oxml import OxmlElement  # noqa: E402
from docx.oxml.ns import qn  # noqa: E402
from docx.shared import Cm, Pt, Twips  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from PIL import Image  # noqa: E402

HERE = Path(__file__).resolve().parent
PAPER = HERE.parents[1]
DATA = PAPER / "figures" / "data"
REFS = json.loads((PAPER / "src" / "refs.json").read_text(encoding="utf-8"))
TEMPLATE_DOC = HERE / "_src" / "LEA-2026_template.doc"
FIG = HERE / "figures"
OUT = HERE / "lea2026_fcabr.docx"
TEXT_W = 11906 - 851 - 1418 - 284          # twips: A4 minus template margins (15 / 25 mm) and 5 mm gutter
C, J, L, R = (WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.LEFT,
              WD_ALIGN_PARAGRAPH.RIGHT)

# ================================================================================================= figures
CM = 1 / 2.54
plt.rcParams.update({
    "font.family": "Liberation Sans", "font.size": 8.5, "axes.titlesize": 9, "axes.labelsize": 8.5,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8, "axes.spines.top": False,
    "axes.spines.right": False, "hatch.linewidth": 0.6, "axes.linewidth": 0.7,
    "xtick.major.width": 0.7, "ytick.major.width": 0.7,
})
ARMS = ["ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]
COMPS = ARMS[1:]
NAME = {"ml": "FC-ABR", "dashjs_throughput": "ThroughputRule", "dashjs_bola": "BOLA", "robustmpc": "RobustMPC",
        "fugu": "Fugu"}
FILL = {"ml": "0.15", "dashjs_throughput": "0.85", "dashjs_bola": "0.65", "robustmpc": "0.45", "fugu": "1.0"}
HATCH = {"ml": "", "dashjs_throughput": "////", "dashjs_bola": "\\\\\\\\", "robustmpc": "xxx", "fugu": "...."}


def load(n):
    return json.loads((DATA / n).read_text())


def num(x, d=1):
    return f"{x:.{d}f}".replace("-", "−")


def minus_axis(ax):
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:.10g}".replace("-", "−")))


def save(fig, n):
    """PNG for the .docx and a separate 300 dpi LZW TIFF for upload; greyscale, printed size = figure size."""
    png, tif = FIG / f"fig{n}.png", FIG / f"fig{n}.tif"
    fig.savefig(png, dpi=300)
    plt.close(fig)
    im = Image.open(png).convert("L")
    im.save(png, dpi=(300, 300), optimize=True)
    im.save(tif, dpi=(300, 300), compression="tiff_lzw")
    print(f"fig{n}: {im.size[0]}x{im.size[1]} px = {im.size[0] / 300 * 2.54:.1f} x {im.size[1] / 300 * 2.54:.1f} cm "
          f"at 300 dpi; tif {tif.stat().st_size // 1024} KB")


def fig_advantage(BM):
    """Fig. 1: advantage of FC-ABR, %, on the three primary metrics, with 95% intervals."""
    panels = [("yin_qoe_bitrate", "QoE higher by, %"), ("vmaf_mean", "Mean VMAF higher by, %"),
              ("rebuffer_ratio", "Stall time share lower by, %")]
    desc = {("dashjs_bola", "rebuffer_ratio"), ("fugu", "vmaf_mean")}
    fig, axs = plt.subplots(1, 3, figsize=(16 * CM, 4.2 * CM))
    for ax, (m, title) in zip(axs, panels):
        for k, c in enumerate(COMPS):
            a, base = BM[m]["ml_advantage"][c], abs(BM[m]["arms"][c]["mean"])
            v, lo, hi = (100 * x / base for x in (a["mean"], *a["ci95"]))
            d = (c, m) in desc
            ax.bar(k, v, width=0.66, color="0.92" if d else "0.35", hatch="////" if d else "", edgecolor="0", lw=0.7)
            ax.errorbar(k, v, yerr=[[v - lo], [hi - v]], fmt="none", ecolor="0", lw=0.9, capsize=2.5)
            ax.annotate(("+" if v > 0 else "") + num(v), (k, hi), xytext=(0, 2), textcoords="offset points",
                        ha="center", va="bottom", fontsize=8)
        ax.axhline(0, color="0", lw=0.7)
        ax.set_xticks(range(4))
        ax.set_xticklabels([NAME[c] for c in COMPS], rotation=30, ha="right")
        ax.set_title(title)
        ax.set_ylim(min(0, ax.get_ylim()[0]), ax.get_ylim()[1] * 1.3)
        minus_axis(ax)
    fig.legend([Patch(facecolor="0.35", edgecolor="0"), Patch(facecolor="0.92", edgecolor="0", hatch="////")],
               ["primary hypothesis", "descriptive comparison"], loc="lower center", ncol=2, frameon=False,
               bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(rect=(0, 0.1, 0.975, 1), w_pad=1.2, pad=0.3)
    save(fig, 1)


def fig_strata(NM):
    """Fig. 2: QoE and stalls per session in slow and in normal networks (3000 windows each)."""
    fig, axs = plt.subplots(1, 4, figsize=(16 * CM, 4.25 * CM))
    spec = [("slow", "yin_qoe_bitrate", "QoE, units", 0), ("slow", "stall_count", "Stalls per session", 2),
            ("normal", "yin_qoe_bitrate", "QoE, units", 0), ("normal", "stall_count", "Stalls per session", 3)]
    x = np.arange(len(ARMS))
    for ax, (st, m, lab, dg) in zip(axs, spec):
        v = [NM[m][a][st + "_mean"] for a in ARMS]
        lo = [NM[m][a][st + "_mean"] - NM[m][a][st + "_ci95"][0] for a in ARMS]
        hi = [NM[m][a][st + "_ci95"][1] - NM[m][a][st + "_mean"] for a in ARMS]
        qoe = m == "yin_qoe_bitrate"     # QoE axes do not start at zero: points, not bars
        for i, a in enumerate(ARMS):
            if qoe:
                ax.plot(x[i], v[i], marker="o", ms=4.5, mfc="0" if a == "ml" else "1", mec="0", mew=0.9,
                        zorder=3)
            else:
                ax.bar(x[i], v[i], color=FILL[a], hatch=HATCH[a], edgecolor="0", lw=0.7, width=0.72)
        ax.errorbar(x, v, yerr=[lo, hi], fmt="none", ecolor="0", lw=0.9, capsize=2)
        if qoe:
            ax.set_xlim(-0.6, len(ARMS) - 0.4)
        for xi, val, h in zip(x, v, hi):
            ax.annotate(num(val, dg), (xi, val + h), xytext=(0, 5.5 if qoe else 2.5), textcoords="offset points",
                        ha="left",
                        va="center", rotation_mode="anchor", fontsize=8, rotation=90)
        ax.set_xticks(x)
        ax.set_xticklabels([NAME[a] for a in ARMS], rotation=45, ha="right")
        ax.set_title(lab)
        top = max(a + b for a, b in zip(v, hi))
        if m == "yin_qoe_bitrate":
            base = 1000 if st == "slow" else 5000
            ax.set_ylim(base, base + (top - base) * 2.7)
        else:
            ax.set_ylim(0, top * 2.5)
        minus_axis(ax)
    fig.text(0.29, 0.98, "Slow networks", ha="center", va="top", fontweight="bold")
    fig.text(0.77, 0.98, "Normal networks", ha="center", va="top", fontweight="bold")
    fig.tight_layout(rect=(0, 0, 1, 0.92), w_pad=0.8, pad=0.2)
    save(fig, 2)


def fig_shares(SS):
    """Fig. 3: share of sessions with stalls and with a slow start-up."""
    groups = [("any_stall", "at least\none stall"), ("stall_over_2s", "stalls in total\nover 2 s"),
              ("stall_over_10s", "stalls in total\nover 10 s"), ("startup_over_2s", "start-up\nover 2 s"),
              ("startup_over_5s", "start-up\nover 5 s")]
    fig, ax = plt.subplots(figsize=(16 * CM, 4.3 * CM))
    w = 0.16
    for g, (k, _) in enumerate(groups):
        for j, a in enumerate(ARMS):
            v = 100 * SS[k][a]["share"]
            lo, hi = (100 * q for q in SS[k][a]["ci95"])
            xx = g + (j - 2) * w
            ax.bar(xx, v, width=w, color=FILL[a], hatch=HATCH[a], edgecolor="0", lw=0.6)
            ax.errorbar(xx, v, yerr=[[v - lo], [hi - v]], fmt="none", ecolor="0", lw=0.7, capsize=1.2)
            ax.annotate(num(v, 0 if v >= 10 else 1), (xx, hi), xytext=(0, 2.5), textcoords="offset points",
                        ha="left", va="center", rotation_mode="anchor", fontsize=8, rotation=90)
    ax.axvline(2.5, color="0.5", lw=0.7, ls=(0, (4, 3)))
    ax.set_xticks(range(len(groups)))
    ax.set_xticklabels([lab for _, lab in groups])
    ax.set_ylabel("Share of sessions, %")
    ax.set_ylim(0, 60)
    ax.text(1.0, 57, "stalls", ha="center", va="top")
    ax.text(3.5, 57, "start-up", ha="center", va="top")
    fig.legend([Patch(facecolor=FILL[a], hatch=HATCH[a], edgecolor="0") for a in ARMS], [NAME[a] for a in ARMS],
               loc="upper center", ncol=5, frameon=False, bbox_to_anchor=(0.5, 1.0), handlelength=2.2,
               handleheight=1.1)
    fig.subplots_adjust(left=0.08, right=0.99, bottom=0.22, top=0.83)
    save(fig, 3)


def make_figures():
    FIG.mkdir(exist_ok=True)
    fig_advantage(load("gate_ml.json")["gate"]["analysis"]["secondary"]["metrics"])
    fig_strata(load("natural_mix_arms.json")["metrics"])
    fig_shares(load("session_shares.json")["shares"])


# ================================================================================================= text
TITLE = ("Video Bitrate Control on Risk-Weighted Quantile Scenarios: a Pre-Specified Browser Evaluation of FC-ABR")
AUTHOR = "[AUTHOR DATA: First name Surname of the speaker]"
AFFIL = ("1. [AUTHOR DATA: Department], Lviv Polytechnic National University, UKRAINE, Lviv, "
         "[AUTHOR DATA: street address], E-mail: [AUTHOR DATA: e-mail]")
ABSTRACT = ("FC-ABR, a new dash.js bitrate controller, plans over risk-weighted quantile scenarios of a calibrated "
            "throughput forecast to raise the quality of experience (QoE) of DASH video. In a pre-specified browser "
            "test on 6000 unseen network windows, it outperformed four algorithms on all 10 primary hypotheses, "
            "raising QoE by 7.5–17.1%.")
KEYWORDS = ("adaptive video streaming, bitrate adaptation, DASH, dash.js, quantile forecast, model predictive "
            "control, quality of experience, non-inferiority testing")

# Blocks: ("h", text) numbered section (style Heading); ("h1", text) unnumbered closing section (template style
# "Heading 1"); ("p", text) body paragraph (style Text); ("eq", latex, n); ("fig", n, caption); ("tab", key).
# Inline markup: **bold**, *italic*, _{subscript}, ^{superscript}, [@key; @key] citations (numbered in order).
BODY = [
    ("h", "I. Introduction"),
    ("p", "Streaming video is one of the main types of traffic in access networks [@bentaleb2019] and is delivered "
          "mostly over DASH [@sodagar2011]: before each segment of a few seconds the player selects one of several "
          "encoded bitrates (“rungs”). A higher bitrate improves the picture but increases the risk of "
          "a playback stall, while frequent switches degrade the quality of experience (QoE) [@bentaleb2019]. "
          "Adaptive bitrate (ABR) algorithms are mostly tuned and evaluated in trace-driven simulators, where a "
          "gain may not carry over to a real system [@yan2020; @alomar2023]."),
    ("p", "This paper presents FC-ABR (Forecast-Calibrated ABR), a controller for the dash.js player [@dashjs] "
          "that performs receding-horizon control over risk-weighted quantile scenarios of a calibrated throughput "
          "forecast. To our knowledge, this is the first ABR evaluation with a decision criterion fixed before the data were "
          "obtained and tested both in a real browser and in a simulator."),
    ("h", "II. Related Work"),
    ("p", "The ThroughputRule of dash.js [@spiteri2018] selects the bitrate from a smoothed throughput estimate; "
          "BOLA [@spiteri2016] selects it from the buffer level by Lyapunov optimization; RobustMPC [@yin2015] adds "
          "a safety margin for the forecast error to model predictive control (MPC). Closest to this work, Fugu "
          "[@yan2020] plans over a learned distribution of the transmission time, and Kairos [@kairos2025] combines MPC with a quantile forecast. Ukrainian "
          "studies deal with QoE management in software-defined networks [@ua2] and video quality in wireless "
          "networks with multi-connectivity [@ua1], but not with ABR for DASH."),
    ("h", "III. FC-ABR Controller"),
    ("p", "The video is divided into 2 s segments at 8 rungs of 145–6000 kbit/s with known sizes and VMAF "
          "quality; after each segment the controller selects the next rung *r*_{*k*} and the fast-switch mode of "
          "the player. **Forecast.** A 28–256–256–180 multilayer perceptron maps 28 features of "
          "the last eight downloads, the round-trip time and the session to 15 quantiles of the logarithm "
          "of the mean throughput for 12 horizons from 1 to 48 s, calibrated [@kuleshov2018] so that the share of "
          "observations below the forecast of level *q* equals *q*."),
    ("p", "**Planner.** Three throughput scenarios *C*^{(*j*)} are built from the quantiles 0.05, 0.20 and 0.50. "
          "For each admissible rung and scenario, a model of the dash.js 4.7.4 player reproduces the download and "
          "the playback, and the plan is continued greedily for 6 segments. The value of the plan on scenario *j* "
          "is"),
    ("eq", r"J^{(j)}(r_k)=\sum_{i} v_i-\mu\,T^{(j)}_{\mathrm{stall}}-\kappa\sum_i|\Delta_i|"
           r"-\beta\,W+\gamma\,b_{\mathrm{end}},", 1),
    ("pn", "where *v*_{*i*} is the VMAF of played segment *i*; *T*^{(*j*)}_{stall} is the stall and start-up "
           "time, s (*μ* = 40 points per second); *Δ*_{*i*} is the SSIM change between adjacent "
           "segments (*κ* = 9.7 points per dB); *W* is the downloaded data volume and *b*_{end} the final "
           "buffer. The rung is selected as"),
    ("eq", r"r_k^{*}=\arg\max_{r_k}\sum_{j=1}^{3} w_j\,J^{(j)}(r_k),\qquad w=(0.5,\ 0.3,\ 0.2).", 2),
    ("pn", "The pessimistic scenario thus receives a weight of 0.5, more than its probability; this is risk "
           "weighting rather than a constraint on the stall probability or the expectation used by Fugu."),
    ("p", "**Ramp-up and integration.** At the second (“warm”) download a ramp-up rule sets the weights "
          "to (0.2, 0.3, 0.5) while the player stays at the starting rung, if the first download was faster than "
          "1.5 times the top-rung bitrate, or the forecast exceeds 3 times this bitrate and the first download "
          "reached 6000 kbit/s; the first download alone is underestimated in the browser. All parameters were "
          "chosen on the development data. FC-ABR is connected to dash.js as a custom ABR rule without changing "
          "the player code; a decision typically takes 24 ms."),
    ("h", "IV. Comparators"),
    ("p", "FC-ABR was compared with two classical and two intelligent algorithms (Table 1). The classical ones are "
          "the built-in dash.js 4.7.4 rules with default settings; they do not plan ahead. The intelligent ones, "
          "like FC-ABR, plan several segments ahead with a model of the player; they were taken from the released "
          "Puffer code [@yan2020] with default parameters (Fugu with its released model, not retrained)."),
    ("tab", "algos"),
    ("h", "V. Test Bench and Protocol"),
    ("p", "**Bench.** Chrome for Testing 141 (a Chromium build) with an unmodified dash.js 4.7.4 downloads "
          "segments from a local HTTP server through the mahimahi network emulator [@netravali2015], which replays "
          "the per-second throughput of a trace; each session starts in a new browser profile. A trace-driven "
          "simulator plays the same windows with the same algorithms. The test video is Tears of Steel (H.264, "
          "sessions of 100 s)."),
    ("p", "**Data.** Puffer traces [@yan2020] were cut into windows of 240 s, labelled “slow” or "
          "“normal”. The controller was developed on windows of 2022–2024; not a single row of the "
          "test pool (January 2025 to October 2026) was read before a single draw of 10 months with 300 slow and "
          "300 normal windows each: 6000 windows from 5139 recordings, each played by all five algorithms in the "
          "browser (30,000 sessions) and in the simulator. Slow networks are over-represented (50% against 4.0% "
          "in the natural mix), so the results were also recomputed for the natural mix."),
    ("p", "**Metrics.** The primary metrics are the share of stall time, mean VMAF and QoE by the linear model of "
          "Yin et al. [@yin2015],"),
    ("eq", r"\mathrm{QoE}=\frac{1}{N}\Big(\sum_{k=1}^{N}R_k-\lambda\sum_{k=1}^{N-1}|R_{k+1}-R_k|"
           r"-\mu_r T_{\mathrm{reb}}-\mu_s T_{\mathrm{start}}\Big),", 3),
    ("pn", "where *N* is the number of played segments, *R*_{*k*} the bitrate, kbit/s, *T*_{reb} and "
           "*T*_{start} the stall and start-up times, s, and *λ* = 1, *μ*_{*r*} = *μ*_{*s*} = 3000. "
           "Paired per-window differences are bootstrapped with clustering by "
           "recordings [@cameron2008] (*B* = 10,000); the strength of the evidence *h* shows how many times the "
           "mean advantage exceeds its standard error."),
    ("p", "**Protocol.** The protocol was fixed in the repository before the draw (freeze of 8 November 2026, "
          "238 files): 10 one-sided superiority hypotheses with the Holm correction [@holm1979] and 12 "
          "non-inferiority checks [@piaggio2012] (margins: 0.25 s of start-up, 0.05 stalls per session, 1.0 point "
          "of the 5th percentile of VMAF). The criterion is met if all 10 hypotheses are rejected with "
          "*h* ≥ 2.81 in the browser and *h* ≥ 4 in the simulator and all 12 checks are met. For start-up, "
          "and for the number of stalls against BOLA, only non-inferiority is tested. The criterion was evaluated "
          "once, and failed sessions were filled to the disadvantage of FC-ABR."),
    ("h", "VI. Results"),
    ("p", "The criterion was met in full (Table 2). In the browser the smallest *h*, 8.24 against a threshold of "
          "2.81, belongs to the share of stall time against ThroughputRule; for the others it is 35.5–75.3. "
          "In the simulator the smallest *h* is 11.42 against 4. All 12 non-inferiority checks were met in both "
          "environments, the sign of every primary advantage holds in both strata and in each of the 10 months, "
          "and an independent recomputation from the raw logs coincided with the fixed result. Sensitivity checks "
          "(symmetric filling, complete windows only, no replayed windows, five other bootstrap seeds) did not "
          "change the outcome: the smallest *h* is 8.11–9.83."),
    ("tab", "primary"),
    ("p", "QoE is higher by 7.5% than with ThroughputRule, 9.5% than with BOLA, 17.1% than with RobustMPC and "
          "12.3% than with Fugu (Fig. 1); mean VMAF is higher by 2.82, 4.03, 2.60 and 0.64 points (the last "
          "comparison is descriptive)."),
    ("p", "The largest gain is in slow networks (Fig. 2): on the 3000 slow windows FC-ABR reaches a QoE of "
          "2268 units against 1401–1728 and has 1.02 stalls per session against 1.22–6.85. After the first 20 s it holds 2.8 Mbit/s on average "
          "against 2.2–2.4 for BOLA, RobustMPC and ThroughputRule, while Fugu holds a close bitrate (2.9 Mbit/s) "
          "with more stalls (6.0 against 0.9 per 100 s). In normal "
          "networks all algorithms operate near the quality ceiling (QoE 5650 against 5636 for ThroughputRule and "
          "5618 for BOLA)."),
    ("fig", 1, "Fig. 1. Advantage of FC-ABR on the three primary metrics, % (browser, 6000 windows; whiskers are "
               "95% confidence intervals)"),
    ("fig", 2, "Fig. 2. The five algorithms in slow and in normal networks (browser, 3000 windows each)"),
    ("p", "At least one stall occurs in 13.7% of FC-ABR sessions against 29.3% for ThroughputRule and BOLA, 44.2% "
          "for RobustMPC and 46.3% for Fugu (Fig. 3); there are 36, 71 and 85% fewer stalls than with "
          "ThroughputRule, RobustMPC and Fugu. Very long stalls (more than 10 s in total per session) occur as "
          "rarely as with the dash.js rules (1.1% against 1.0 and 0.7%), and the share of sessions with a slow "
          "start-up is almost the same for all algorithms (over 2 s: 15–19%). FC-ABR makes 55–70% fewer switches and re-downloads "
          "already downloaded segments 1.12 times per session against 6.6–13.8. Against ThroughputRule and BOLA "
          "the QoE advantage comes from a higher bitrate (41 and 58%) and fewer switches (55 and 42%); against "
          "RobustMPC about one fifth is due to stalls; against Fugu, whose bitrate is slightly higher, it comes "
          "from switches and stalls in roughly equal parts. By Puffer's own objective (SSIM), FC-ABR is also "
          "better: by 7.2% against RobustMPC and by 9.4% against Fugu."),
    ("fig", 3, "Fig. 3. Share of sessions with stalls and with a slow start-up (browser; whiskers are 95% "
               "confidence intervals)"),
    ("h", "VII. Discussion and Limitations"),
    ("p", "The browser and the simulator agree on the sign of the effect in 89 of 92 “metric – "
          "algorithm” pairs but not on its size (switches against ThroughputRule fall by 27% in the simulator "
          "and by 55% in the browser), so a simulator can select variants by the direction of the effect but "
          "cannot estimate its size. The ramp-up rule fired in 45.7% of browser sessions and in 48.8% of simulator "
          "sessions, so the “warm” check behaves alike in both environments."),
    ("p", "**Limitations.** The evaluation used trace-driven emulation with one video title, constant delay, no "
          "random losses and no viewers. The comparators ran with default parameters and optimize SSIM rather than "
          "the metrics on which FC-ABR was tuned, and the non-inferiority margins were set after a preliminary "
          "experiment. The decision service answers synchronously, so deployment needs a decision server near the "
          "client or the model ported to the browser. Against BOLA, the number of stalls was tested for "
          "non-inferiority. Start-up is 0.07 s longer than with the dash.js rules (within the 0.25 s margin) and, "
          "in the worst 1% of sessions, 1.18 s longer than with ThroughputRule; the shorter start-up than with "
          "RobustMPC and Fugu in the browser (by 0.141 and 0.165 s) is due to the bench, because the first decision "
          "of these services starts a process, and in the simulator the difference is 0.000 s. The delivered "
          "bitrate is 0.5% lower than with Fugu, and the data volume is 0.8% larger than with BOLA. At the natural "
          "network mix the QoE advantage is 0.7–1.1% over the dash.js rules and 309 and 168 units over RobustMPC "
          "and Fugu."),
    ("h1", "Conclusion"),
    ("p", "FC-ABR confirmed its advantage over two classical and two intelligent algorithms on all 10 primary "
          "hypotheses of a criterion fixed before the data were drawn, in a real browser and in a simulator: QoE "
          "is higher by 7.5–17.1%, and stalls occur in 13.7% of sessions against 29.3–46.3%. The result was "
          "obtained in emulation with one video title; at the natural network mix the gain over the dash.js rules "
          "is 0.7–1.1% of QoE, and start-up is 0.07 s longer. Next steps: external registration of the protocol, more algorithms and video "
          "titles, and trials with viewers."),
    ("h1", "Acknowledgments"),
    ("p", "[AUTHOR DATA: acknowledgments, funding and the URL or DOI of the public data archive, or delete this "
          "section]."),
]

TABLES = {
    "algos": dict(
        num=1, title="Algorithms in the test: two classical, two intelligent and the proposed one",
        size=10, widths=[16, 26, 36, 22],
        rows=[["Algorithm", "Class", "Channel forecast; handling of uncertainty", "Objective"],
              ["ThroughputRule", "classical, throughput-based", "smoothed estimate; margin to the estimate",
               "highest bitrate within the estimate"],
              ["BOLA", "classical, buffer-based", "none; implicit, through the buffer", "Lyapunov utility"],
              ["RobustMPC", "intelligent, MPC", "harmonic mean with a correction; pessimistic estimate",
               "SSIM, stalls, smoothness"],
              ["Fugu", "intelligent, neural network + MPC",
               "distribution of the transmission time; expectation over it", "SSIM, stalls, smoothness"],
              ["FC-ABR", "proposed, quantile forecast + MPC",
               "15 quantiles, 12 horizons; weighted scenarios P05/P20/P50", "VMAF, stalls, smoothness, data"]]),
    "primary": dict(
        num=2, title="Primary hypotheses (6000 windows; “+” is better for FC-ABR; *h* as in Section V)",
        size=10, widths=[15, 18, 9, 9, 28, 9, 9]),
}


def primary_rows():
    """Table 2 = columns 1-8 of Table 4 of the journal version (same numbers; the natural-mix column is dropped)."""
    md = (PAPER / "journals" / "n7_computersystem" / "stattia_fcabr_n7_computersystem.md").read_text(encoding="utf-8")
    block = md.split("Table: Table 4.", 1)[1].split("\n\n", 2)[1]
    rows = []
    for line in block.strip().split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if set("".join(cells)) <= set("- "):
            continue
        rows.append(cells[1:8])
    assert len(rows) == 11 and rows[1][0] == "ThroughputRule" and rows[10][0] == "Fugu", rows
    rows[0] = ["Comparator", "Metric", "FC-ABR", "Com-\nparator", "Advantage [95% CI]", "h, browser",
               "h, simu\u00adlator"]
    return rows


# ================================================================================================= references
CITE = re.compile(r"\[@([^\]]+)\]")


def number_citations(blocks):
    order = []
    for b in blocks:
        for t in b[1:]:
            if isinstance(t, str):
                for grp in CITE.findall(t):
                    for k in (x.strip().lstrip("@") for x in grp.split(";")):
                        if k not in order:
                            order.append(k)
    missing = [k for k in order if k not in REFS]
    assert not missing, missing
    return {k: i + 1 for i, k in enumerate(order)}, order


def cite_text(grp, nums):
    ns = sorted(nums[x.strip().lstrip("@")] for x in grp.split(";"))
    out, i = [], 0
    while i < len(ns):
        j = i
        while j + 1 < len(ns) and ns[j + 1] == ns[j] + 1:
            j += 1
        out.append(f"[{ns[i]}]–[{ns[j]}]" if j - i >= 2 else ", ".join(f"[{n}]" for n in ns[i:j + 1]))
        i = j + 1
    return ", ".join(out)


# APA entries are taken from paper_uk/src/refs.json (field "apa"); the forum requires journal titles of non-Latin
# sources to be transliterated, so the three Ukrainian journal names are given in transliteration here.
APA_FIX = {
    "*Infocommunication Technologies and Electronic Engineering, ":
        "*Infokomunikatsiini tekhnolohii ta elektronna inzheneriia, ",
    "*Herald of Khmelnytskyi National University. Technical Sciences, ":
        "*Visnyk Khmelnytskoho natsionalnoho universytetu. Tekhnichni nauky, ",
}


def apa(key):
    s = REFS[key]["apa"]
    for a, b in APA_FIX.items():
        s = s.replace(a, b)
    assert not re.search("[Ѐ-ӿ]", s), key
    return s


# ================================================================================================= docx helpers
TOKEN = re.compile(r"\*\*(.+?)\*\*|\*(.+?)\*|_\{(.+?)\}|\^\{(.+?)\}|\[@([^\]]+)\]")


def add_runs(par, text, nums, bold=False, italic=False, va=None, size=None):
    pos = 0
    for m in TOKEN.finditer(text):
        if m.start() > pos:
            _run(par, text[pos:m.start()], bold, italic, va, size)
        b, i, sub, sup, cit = m.groups()
        if b is not None:
            add_runs(par, b, nums, True, italic, va, size)
        elif i is not None:
            add_runs(par, i, nums, bold, True, va, size)
        elif sub is not None:
            add_runs(par, sub, nums, bold, italic, "subscript", size)
        elif sup is not None:
            add_runs(par, sup, nums, bold, italic, "superscript", size)
        else:
            _run(par, cite_text(cit, nums), bold, italic, va, size)
        pos = m.end()
    if pos < len(text):
        _run(par, text[pos:], bold, italic, va, size)


def _run(par, t, bold, italic, va, size):
    r = par.add_run(t)
    if bold:
        r.bold = True
    if italic:
        r.italic = True
    if va == "subscript":
        r.font.subscript = True
    elif va == "superscript":
        r.font.superscript = True
    if size:
        r.font.size = Pt(size)
    return r


# OMML clean-up so that LibreOffice renders the equations as Word does (closing |, the asterisk, compact words)
M='{http://schemas.openxmlformats.org/officeDocument/2006/math}'
def _is_plain_alpha(r):
    if r.tag!=M+'r': return False
    rpr=r.find(M+'rPr')
    if rpr is None or rpr.find(M+'sty') is None or rpr.find(M+'sty').get(qn('m:val'))!='p': return False
    t=r.find(M+'t'); return t is not None and t.text and t.text.isalpha()
def fix_math(om):
    # an empty m:sepChr makes LibreOffice draw the closing bar of |x| as ')'; Word ignores it with one argument
    for sep in list(om.iter(M+'sepChr')):
        sep.getparent().remove(sep)
    for t in om.iter(M+'t'):
        if t.text=='*': t.text='∗'
    # merge upright letter runs (stall, end, reb, start) into one word
    for par in list(om.iter()):
        kids=list(par); k=0
        while k < len(kids)-1:
            a,b=kids[k],kids[k+1]
            if _is_plain_alpha(a) and _is_plain_alpha(b):
                a.find(M+'t').text+=b.find(M+'t').text; par.remove(b); kids.pop(k+1)
            else: k+=1
    return om


def omml(eqs):
    """LaTeX -> OMML with pandoc; returns the m:oMath elements in order."""
    with tempfile.TemporaryDirectory() as td:
        md, dx = Path(td) / "e.md", Path(td) / "e.docx"
        md.write_text("\n\n".join(f"$${e}$$" for e in eqs) + "\n", encoding="utf-8")
        subprocess.run(["pandoc", str(md), "-o", str(dx)], check=True)
        d = Document(str(dx))
        res = [fix_math(copy.deepcopy(e)) for e in d.element.body.iter(qn("m:oMath"))]
    assert len(res) == len(eqs), (len(res), len(eqs))
    return res


def set_cell_border(cell):
    tcpr = cell._tc.get_or_add_tcPr()
    b = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:val"), "single"), e.set(qn("w:sz"), "6"), e.set(qn("w:space"), "0"), e.set(qn("w:color"), "000000")
        b.append(e)
    tcpr.append(b)
    mar = OxmlElement("w:tcMar")
    for side, w in (("left", 57), ("right", 57)):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:w"), str(w)), e.set(qn("w:type"), "dxa")
        mar.append(e)
    tcpr.append(mar)


def para(doc, style, align=None, before=None, after=None, keep=False, indent=None, line=None):
    p = doc.add_paragraph(style=style)
    pf = p.paragraph_format
    if align is not None:
        pf.alignment = align
    if before is not None:
        pf.space_before = Pt(before)
    if after is not None:
        pf.space_after = Pt(after)
    if keep:
        pf.keep_with_next = True
    if indent is not None:
        pf.first_line_indent = Twips(indent)
    if line is not None:
        pf.line_spacing = line
    return p


def add_table(doc, spec, nums):
    rows = spec["rows"] if "rows" in spec else primary_rows()
    p = para(doc, "Table", align=R, before=6, after=0, keep=True)
    _run(p, f"Table {spec['num']}", False, False, None, None)
    p = para(doc, "Table head", align=C, after=3, keep=True, line=1.0)
    add_runs(p, spec["title"].replace("h by", "*h* by"), nums)
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    tot = sum(spec["widths"])
    ws = [int(TEXT_W * w / tot) for w in spec["widths"]]
    grid = t._tbl.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), ws):
        gc.set(qn("w:w"), str(w))
    for i, r in enumerate(rows):
        tr = t.rows[i]
        trpr = tr._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit")
        trpr.append(cs)
        if i == 0:
            th = OxmlElement("w:tblHeader")
            trpr.append(th)
        for j, txt in enumerate(r):
            cell = tr.cells[j]
            cell.width = Twips(ws[j])
            set_cell_border(cell)
            cp = cell.paragraphs[0]
            cp.style = doc.styles["Normal"]
            cp.paragraph_format.alignment = C
            cp.paragraph_format.space_after = Pt(0)
            cp.paragraph_format.line_spacing = 1.0
            if i < len(rows) - 1:
                cp.paragraph_format.keep_with_next = True
            txt = txt.replace("$h$", "h")
            if i == 0 and txt.startswith("h,"):
                txt = "*h*" + txt[1:]
            add_runs(cp, txt, nums, bold=(i == 0), size=spec["size"])
    after = para(doc, "Text", after=0, indent=0)
    after.paragraph_format.space_before = Pt(0)
    after.paragraph_format.line_spacing = Pt(6)
    return t


def build_docx():
    nums, order = number_citations(BODY)
    eqs = [b for b in BODY if b[0] == "eq"]
    maths = omml([b[1] for b in eqs])
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["soffice", "--headless", "--convert-to", "docx", "--outdir", td, str(TEMPLATE_DOC)],
                       check=True, capture_output=True)
        doc = Document(str(Path(td) / (TEMPLATE_DOC.stem + ".docx")))
    body = doc.element.body
    for el in list(body):
        if el.tag != qn("w:sectPr"):
            body.remove(el)
    part = doc.part
    for rid, rel in list(part.rels.items()):          # drop the template's sample OLE equation and logo images
        if rel.reltype.endswith(("/oleObject", "/image")):
            del part.rels[rid]
    # footer of the template still names the 2024 forum: update to the LEA-2026 dates
    for sec in doc.sections:
        for p in sec.footer.paragraphs:
            if "LITTERIS" in p.text:
                for r in p.runs[1:]:
                    r._r.getparent().remove(r._r)
                p.runs[0].text = "INTERNATIONAL YOUTH SCIENCE FORUM «LITTERIS ET ARTIBUS», NOVEMBER 19–20, " \
                                 "2026, LVIV, UKRAINE"
                p.runs[0].font.superscript = False
    cp = doc.core_properties
    cp.title, cp.author, cp.subject, cp.keywords, cp.comments = TITLE, "", "LEA-2026, CSE-2026", KEYWORDS, ""
    cp.last_modified_by = ""

    st = doc.styles
    for lang in st["Normal"].element.iter(qn("w:lang")):
        lang.set(qn("w:val"), "en-US")
    st["Main Title"].font.size = Pt(14)              # written rules of the template: 14 / 12 / 10 pt
    st["Author"].font.size = Pt(12)
    st["Affilation"].font.size = Pt(10)
    st["Heading"].paragraph_format.space_before = Pt(6)
    st["Heading"].paragraph_format.space_after = Pt(6)
    st["Heading"].paragraph_format.keep_with_next = True
    st["Heading 11"].paragraph_format.space_before = Pt(6)
    st["Heading 11"].paragraph_format.space_after = Pt(6)
    st["Heading 11"].paragraph_format.keep_with_next = True

    p = para(doc, "Main Title", after=6)
    p.add_run(TITLE)
    p = para(doc, "Author", after=6)
    r = p.add_run(AUTHOR)
    r.underline = True
    r = p.add_run("1")
    r.font.superscript = True
    p = para(doc, "Affilation", after=6)
    p.add_run(AFFIL)
    p = para(doc, "Abstract")
    p.add_run("Abstract – ")
    p.add_run(ABSTRACT)
    p = para(doc, "Index Terms")
    p.add_run("Keywords – " + KEYWORDS + ".")

    k = 0
    for b in BODY:
        kind = b[0]
        if kind == "h":
            add_runs(para(doc, "Heading"), b[1], nums)
        elif kind == "h1":
            add_runs(para(doc, "Heading 11"), b[1], nums)
        elif kind in ("p", "pn"):
            p = para(doc, "Text", after=0, indent=None if kind == "p" else 0)
            add_runs(p, b[1], nums)
        elif kind == "eq":
            t = doc.add_table(rows=1, cols=2)
            t.autofit = False
            ws = [TEXT_W - 700, 700]
            for gc, w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), ws):
                gc.set(qn("w:w"), str(w))
            for j, w in enumerate(ws):
                cell = t.rows[0].cells[j]
                cell.width = Twips(w)
                cell.vertical_alignment = 1  # center
                cp = cell.paragraphs[0]
                cp.style = doc.styles["Equation"]
                f = cp.paragraph_format
                f.first_line_indent, f.left_indent = Twips(0), Twips(0)
                f.space_before = f.space_after = Pt(6)    # template: 6 pt between an equation and text
                f.tab_stops.clear_all()
                if j == 0:
                    f.alignment = C
                    cp._p.append(maths[k])
                else:
                    f.alignment = R
                    r2 = cp.add_run(f"({b[2]})")
                    r2.font.size = Pt(12)
            k += 1
        elif kind == "fig":
            p = para(doc, "Figure", align=C, before=6, after=0, keep=True, indent=0)
            p.add_run().add_picture(str(FIG / f"fig{b[1]}.png"), width=Cm(16))
            p = para(doc, "Normal", align=C, before=3, after=6, line=1.0)
            add_runs(p, b[2], nums, size=12)
        elif kind == "tab":
            add_table(doc, TABLES[b[1]], nums)
    p = para(doc, "Heading 11")
    p.add_run("References")
    for key in order:
        p = para(doc, "References", align=L, after=0)
        add_runs(p, f"[{nums[key]}]\t" + apa(key), nums)
    doc.save(str(OUT))
    print("wrote", OUT.name, "references:", len(order))
    return nums


def render_pdf():
    pdf = OUT.with_suffix(".pdf")
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", td, str(OUT)], check=True,
                       capture_output=True)
        shutil.move(str(Path(td) / pdf.name), pdf)
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    print("wrote", pdf.name, "pages:", pages)
    return pdf, pages


def word_count(s):
    return len(s.split())


if __name__ == "__main__":
    print("abstract words:", word_count(ABSTRACT), "keywords:", len(KEYWORDS.split(", ")))
    make_figures()
    build_docx()
    render_pdf()
