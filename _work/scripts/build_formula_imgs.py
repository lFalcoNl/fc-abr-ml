#!/usr/bin/env python3
"""Render the paper's equations as properly typeset math (LaTeX via matplotlib
STIX math fonts) to scopus/final_versions/formula_imgs/eq_<n>.png."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"
OUT = f"{ROOT}/scopus/final_versions/formula_imgs"
os.makedirs(OUT, exist_ok=True)
plt.rcParams["mathtext.fontset"] = "stix"
plt.rcParams["font.family"] = "STIXGeneral"
DPI = 220

FORMULAS = {
    "1":  r"$\hat{T}_t = \alpha\,T_t + (1-\alpha)\,\hat{T}_{t-1}"
          r"\qquad r_t = \max\{\,r : b(r) \leq \gamma\,\hat{T}_t\,\}$",
    "2":  r"$r_t = \mathrm{arg\,max}_{\,r}\;\; \frac{V\,v(r) + V\,Q_t}{d(r)}$",
    "3":  r"$r_t = \mathrm{first}\!\left(\mathrm{arg\,max}_{\,r_{t:t+H}}"
          r"\sum_{k=t}^{t+H}\left[\,q(r_k) - \mu\,\mathrm{rebuf}(r_k)"
          r"- \lambda\,|r_k - r_{k-1}|\,\right]\right)$",
    "4":  r"$\tilde{x}_{t,i} = \mathrm{clip}\!\left(\frac{x_{t,i}}{s_i},\,-c,\,+c\right)$",
    "5":  r"$h_t = \mathrm{LSTM}(\tilde{x}_t)"
          r"\qquad z = \sum_{k} \mathrm{softmax}(w\!\cdot\!h_k)\,h_k$",
    "6":  r"$P_t = \mathrm{clip}\!\left(0.7\,\max(0,\Delta\mathrm{cong}_t)"
          r"+ 0.25\,[\Delta\mathrm{rtt}>\tau_r]"
          r"+ 0.25\,[\Delta\mathrm{tp}<-\tau_t]"
          r"+ 0.2\,[\mathrm{collapse}_t],\;0,\,1\right)$",
    "7":  r"$\mathrm{QoE} = \sum_{n=1}^{N} q(R_n)"
          r"\;-\; \mu \sum_{n=1}^{N} T_n"
          r"\;-\; \sum_{n=1}^{N-1} \left| q(R_{n+1}) - q(R_n) \right|$",
    "8":  r"$q(R_n) = R_n \;\;(\mathrm{Mb/s}), \qquad \mu = R_{\max}, \qquad"
          r"T_n = \mathrm{rebuffering\ time\ for\ segment}\ n$",
    "9":  r"$\hat{a} = \mathrm{arg\,max}_{\,a}\,\left[\,0.80\,\pi(a) + 0.20\,Q(a)\,\right]$",
    "10": r"$a^{*} = \max\{\,r \leq \hat{a} \;:\; P_{\mathrm{stall}}(r) < \tau(b,\,P_t)\,\}$",
    "11": r"$\mathrm{if}\;\; \mathrm{cRate}>0.2 \,\wedge\, b<10 \,\wedge\,"
          r"P_{\mathrm{stall}}(a^{*})>0.15 \,\wedge\, a^{*}>r_{\mathrm{mid}}"
          r"\;\;\Rightarrow\;\; a^{*} \leftarrow r_{\mathrm{mid}}$",
    "12": r"$\mathrm{if}\;\; a^{*}\leq a^{*}_{\mathrm{prev}} \,\wedge\,"
          r"\mathrm{capCap}\geq 2\,a^{*}_{\mathrm{prev}} \,\wedge\, b\geq 0.5\,b_{\max}"
          r"\,\wedge\, \Delta\mathrm{cong}<0.10 \;\;(\mathrm{sustained}\;\geq 2\;\mathrm{ticks})"
          r"\;\;\Rightarrow\;\; a^{*} \leftarrow a^{*}\!+\!1$",
    "13": r"$\mathcal{L} = \mathcal{L}_{\mathrm{actor}}"
          r"+ 0.28\,\mathcal{L}_{\mathrm{critic}}"
          r"+ 0.26\,\mathcal{L}_{\mathrm{pred}}"
          r"+ 4.60\,\mathcal{L}_{\mathrm{AV}}"
          r"+ 2.50\,\mathcal{L}_{\mathrm{stall}}"
          r"- \beta\,H[\pi]$",
    "14": r"$\mathcal{L}_{\mathrm{actor}} = -\,\mathrm{E}\!\left[\min\!\left("
          r"\kappa_t\,\hat{A}_t,\;"
          r"\mathrm{clip}(\kappa_t,\,1\!-\!\epsilon,\,1\!+\!\epsilon)\,\hat{A}_t"
          r"\right)\right],\quad \kappa_t = \frac{\pi(a_t\,|\,s_t)}{\pi_{\mathrm{old}}(a_t\,|\,s_t)},\;\; \epsilon=0.16$",
}

errors = []
for n, tex in FORMULAS.items():
    try:
        fig = plt.figure(figsize=(0.01, 0.01))
        fig.text(0.5, 0.5, tex, ha="center", va="center", fontsize=16, color="#111111")
        fig.savefig(f"{OUT}/eq_{n}.png", dpi=DPI, bbox_inches="tight",
                    pad_inches=0.04, transparent=True)
        plt.close(fig)
    except Exception as e:
        errors.append((n, str(e)[:120]))
        plt.close("all")

if errors:
    print("RENDER ERRORS:")
    for n, e in errors:
        print(f"  eq {n}: {e}")
else:
    print(f"rendered {len(FORMULAS)} formulas to {OUT}")
    from PIL import Image
    for n in FORMULAS:
        w, h = Image.open(f"{OUT}/eq_{n}.png").size
        print(f"  eq_{n}.png  {w}x{h}px  ({w/DPI:.2f}in wide at {DPI}dpi)")
