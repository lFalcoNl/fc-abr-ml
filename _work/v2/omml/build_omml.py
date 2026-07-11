#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Hand-written OMML for the paper's 14 equations (supervisor comment #9).

Source of truth: _work/scripts/build_formula_imgs.py (mathtext) + visual reads
of the PNGs embedded in the Scopus twin (word/media/image{1,2,3,5,6,7,8,9,10,
11,12,13,15,16}.png). Each oMath block is typographically identical in content
to its PNG: same symbols, same coefficients (Eq.9 = 0.80/0.20).

Outputs:
  equations.xml   - all 14 <m:oMath> blocks, wrapped in <m:oMathPara>, with
                    per-equation comment headers (Eq number + media file).
Also used by make_test_build.py to splice the math into a test docx.

OMML namespace: xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"
(already declared on the twin's <w:document> root).
"""
import re

M = 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"'

# ---------------------------------------------------------------- primitives
def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def T(text):
    """m:t element; preserve spaces when present."""
    sp = ' xml:space="preserve"' if (" " in text) else ""
    return f"<m:t{sp}>{esc(text)}</m:t>"

def r(text):
    """Math run, default style (letters italic, digits/operators upright)."""
    return f"<m:r>{T(text)}</m:r>"

def rp(text):
    """Upright (plain/roman) math run - function names, text labels."""
    return f'<m:r><m:rPr><m:sty m:val="p"/></m:rPr>{T(text)}</m:r>'

def gap(n=1):
    """n em-spaces (U+2003) as a spacing run."""
    return f"<m:r><m:t>{' ' * n}</m:t></m:r>"

def ssub(base, sub):
    return f"<m:sSub><m:e>{base}</m:e><m:sub>{sub}</m:sub></m:sSub>"

def ssup(base, sup):
    return f"<m:sSup><m:e>{base}</m:e><m:sup>{sup}</m:sup></m:sSup>"

def ssubsup(base, sub, sup):
    return (f"<m:sSubSup><m:e>{base}</m:e><m:sub>{sub}</m:sub>"
            f"<m:sup>{sup}</m:sup></m:sSubSup>")

def frac(num, den):
    return f"<m:f><m:num>{num}</m:num><m:den>{den}</m:den></m:f>"

def acc(base, chr_):
    """Accent: chr_ is a combining char (U+0302 hat, U+0303 tilde)."""
    return (f'<m:acc><m:accPr><m:chr m:val="{chr_}"/></m:accPr>'
            f"<m:e>{base}</m:e></m:acc>")

HAT, TIL = "̂", "̃"

def d(content, beg="(", end=")"):
    """Delimiter (stretchy). Single m:e; commas written as literal runs."""
    pr = ""
    if beg != "(" or end != ")":
        pr = f'<m:dPr><m:begChr m:val="{beg}"/><m:endChr m:val="{end}"/></m:dPr>'
    return f"<m:d>{pr}<m:e>{content}</m:e></m:d>"

def nary(sub, sup, body, hide_sup=False):
    """Summation with under/over limits (U+2211)."""
    pr = ('<m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/>'
          + ('<m:supHide m:val="1"/>' if hide_sup else "")
          + "</m:naryPr>")
    sup_x = f"<m:sup>{sup}</m:sup>" if not hide_sup else "<m:sup/>"
    return (f"<m:nary>{pr}<m:sub>{sub}</m:sub>{sup_x}"
            f"<m:e>{body}</m:e></m:nary>")

def omath(content):
    return f"<m:oMath>{content}</m:oMath>"

def omathpara(content):
    return ('<m:oMathPara><m:oMathParaPr><m:jc m:val="center"/>'
            "</m:oMathParaPr>" + omath(content) + "</m:oMathPara>")

# Common tokens
SL   = "ℒ"   # script capital L  (mathcal L)
AST  = "∗"   # asterisk operator (superscript *)
CDOT = "⋅"   # dot operator
LAND = "∧"   # logical and
IMP  = "⇒"   # rightwards double arrow
LARR = "←"   # leftwards arrow
LEQ, GEQ, THIN = "≤", "≥", " "

That = ssub(acc(r("T"), HAT), r("t"))          # T-hat_t
ARGMAX = "arg" + THIN + "max"                  # upright 'arg max'

def scrL(sub=None):
    base = r(SL)
    return ssub(base, rp(sub)) if sub else base

def a_star():
    return ssup(r("a"), r(AST))

def P_stall():
    return ssub(r("P"), rp("stall"))

def kappa_t():
    return ssub(r("κ"), r("t"))

def A_hat_t():
    return ssub(acc(r("A"), HAT), r("t"))

def pi_cond():   # (a_t | s_t)
    return d(ssub(r("a"), r("t")) + r("|") + ssub(r("s"), r("t")))

# ---------------------------------------------------------------- equations
EQ = {}

# Eq 1: T^_t = alpha T_t + (1-alpha) T^_{t-1}    r_t = max{ r : b(r) <= gamma T^_t }
EQ[1] = (
    That + r("=") + r("α") + ssub(r("T"), r("t")) + r("+")
    + d(r("1") + r("−") + r("α"))
    + ssub(acc(r("T"), HAT), r("t−1"))
    + gap(2)
    + ssub(r("r"), r("t")) + r("=") + rp("max")
    + d(r("r") + r(":") + r("b") + d(r("r")) + r(LEQ) + r("γ") + That,
        "{", "}")
)

# Eq 2: r_t = arg max_r  (V v(r) + V Q_t) / d(r)
EQ[2] = (
    ssub(r("r"), r("t")) + r("=") + ssub(rp(ARGMAX), r("r")) + gap(1)
    + frac(r("V") + r("v") + d(r("r")) + r("+") + r("V") + ssub(r("Q"), r("t")),
           r("d") + d(r("r")))
)

# Eq 3: r_t = first( arg max_{r_{t:t+H}} sum_{k=t}^{t+H} [ q(r_k) - mu rebuf(r_k) - lambda |r_k - r_{k-1}| ] )
EQ[3] = (
    ssub(r("r"), r("t")) + r("=") + rp("first")
    + d(
        ssub(rp(ARGMAX), ssub(r("r"), r("t:t+H")))
        + nary(r("k=t"), r("t+H"),
               d(r("q") + d(ssub(r("r"), r("k")))
                 + r("−") + r("μ") + rp("rebuf")
                 + d(ssub(r("r"), r("k")))
                 + r("−") + r("λ")
                 + d(ssub(r("r"), r("k")) + r("−")
                     + ssub(r("r"), r("k−1")), "|", "|"),
                 "[", "]"))
    )
)

# Eq 4: x~_{t,i} = clip( x_{t,i} / s_i , -c, +c )
EQ[4] = (
    ssub(acc(r("x"), TIL), r("t,i")) + r("=") + rp("clip")
    + d(frac(ssub(r("x"), r("t,i")), ssub(r("s"), r("i")))
        + r(",") + r("−c") + r(",") + r("+c"))
)

# Eq 5: h_t = LSTM(x~_t)    z = sum_k softmax(w . h_k) h_k
EQ[5] = (
    ssub(r("h"), r("t")) + r("=") + rp("LSTM")
    + d(ssub(acc(r("x"), TIL), r("t")))
    + gap(2)
    + r("z") + r("=")
    + nary(r("k"), "",
           rp("softmax") + d(r("w") + r(CDOT) + ssub(r("h"), r("k")))
           + ssub(r("h"), r("k")),
           hide_sup=True)
)

# Eq 6: P_t = clip(0.7 max(0, Dcong_t) + 0.25[Drtt > tau_r] + 0.25[Dtp < -tau_t] + 0.2[collapse_t], 0, 1)
EQ[6] = (
    ssub(r("P"), r("t")) + r("=") + rp("clip")
    + d(
        r("0.7") + rp("max")
        + d(r("0") + r(",") + ssub(rp("Δcong"), r("t")))
        + r("+") + r("0.25")
        + d(rp("Δrtt") + r(">") + ssub(r("τ"), r("r")), "[", "]")
        + r("+") + r("0.25")
        + d(rp("Δtp") + r("<") + r("−")
            + ssub(r("τ"), r("t")), "[", "]")
        + r("+") + r("0.2")
        + d(ssub(rp("collapse"), r("t")), "[", "]")
        + r(",") + r("0") + r(",") + r("1")
    )
)

# Eq 7: QoE = sum_{n=1}^{N} q(R_n) - mu sum_{n=1}^{N} T_n - sum_{n=1}^{N-1} |q(R_{n+1}) - q(R_n)|
EQ[7] = (
    rp("QoE") + r("=")
    + nary(r("n=1"), r("N"), r("q") + d(ssub(r("R"), r("n"))))
    + r("−") + r("μ")
    + nary(r("n=1"), r("N"), ssub(r("T"), r("n")))
    + r("−")
    + nary(r("n=1"), r("N−1"),
           d(r("q") + d(ssub(r("R"), r("n+1"))) + r("−")
             + r("q") + d(ssub(r("R"), r("n"))), "|", "|"))
)

# Eq 8: q(R_n) = R_n (Mb/s),  mu = R_max,  T_n = rebuffering time for segment n
EQ[8] = (
    r("q") + d(ssub(r("R"), r("n"))) + r("=") + ssub(r("R"), r("n"))
    + gap(1) + rp("(Mb/s)") + r(",") + gap(2)
    + r("μ") + r("=") + ssub(r("R"), rp("max")) + r(",") + gap(2)
    + ssub(r("T"), r("n")) + r("=")
    + rp("rebuffering time for segment ") + r("n")
)

# Eq 9: a^ = arg max_a [ 0.80 pi(a) + 0.20 Q(a) ]   <- coefficients 0.80/0.20
EQ[9] = (
    acc(r("a"), HAT) + r("=") + ssub(rp(ARGMAX), r("a"))
    + d(r("0.80") + r("π") + d(r("a")) + r("+")
        + r("0.20") + r("Q") + d(r("a")), "[", "]")
)

# Eq 10: a* = max{ r <= a^ : P_stall(r) < tau(b, P_t) }
EQ[10] = (
    a_star() + r("=") + rp("max")
    + d(r("r") + r(LEQ) + acc(r("a"), HAT) + r(":")
        + P_stall() + d(r("r")) + r("<")
        + r("τ") + d(r("b") + r(",") + ssub(r("P"), r("t"))),
        "{", "}")
)

# Eq 11: if cRate>0.2 ^ b<10 ^ P_stall(a*)>0.15 ^ a*>r_mid  =>  a* <- r_mid
EQ[11] = (
    rp("if") + gap(1)
    + rp("cRate") + r(">") + r("0.2") + r(LAND)
    + r("b") + r("<") + r("10") + r(LAND)
    + P_stall() + d(a_star()) + r(">") + r("0.15") + r(LAND)
    + a_star() + r(">") + ssub(r("r"), rp("mid"))
    + gap(1) + r(IMP) + gap(1)
    + a_star() + r(LARR) + ssub(r("r"), rp("mid"))
)

# Eq 12: if a*<=a*_prev ^ capCap>=2 a*_prev ^ b>=0.5 b_max ^ Dcong<0.10 (sustained >= 2 ticks) => a* <- a*+1
EQ[12] = (
    rp("if") + gap(1)
    + a_star() + r(LEQ) + ssubsup(r("a"), rp("prev"), r(AST)) + r(LAND)
    + rp("capCap") + r(GEQ) + r("2")
    + ssubsup(r("a"), rp("prev"), r(AST)) + r(LAND)
    + r("b") + r(GEQ) + r("0.5") + ssub(r("b"), rp("max")) + r(LAND)
    + rp("Δcong") + r("<") + r("0.10")
    + gap(1) + rp("(sustained " + GEQ + " 2 ticks)")
    + gap(1) + r(IMP) + gap(1)
    + a_star() + r(LARR) + a_star() + r("+") + r("1")
)

# Eq 13: L = L_actor + 0.28 L_critic + 0.26 L_pred + 4.60 L_AV + 2.50 L_stall - beta H[pi]
EQ[13] = (
    scrL() + r("=") + scrL("actor")
    + r("+") + r("0.28") + scrL("critic")
    + r("+") + r("0.26") + scrL("pred")
    + r("+") + r("4.60") + scrL("AV")
    + r("+") + r("2.50") + scrL("stall")
    + r("−") + r("β") + r("H") + d(r("π"), "[", "]")
)

# Eq 14: L_actor = -E[ min( kappa_t A^_t, clip(kappa_t, 1-eps, 1+eps) A^_t ) ],
#        kappa_t = pi(a_t|s_t)/pi_old(a_t|s_t),  eps = 0.16
EQ[14] = (
    scrL("actor") + r("=") + r("−") + rp("E")
    + d(rp("min")
        + d(kappa_t() + A_hat_t() + r(",") + gap(1)
            + rp("clip")
            + d(kappa_t() + r(",") + r("1−ε") + r(",")
                + r("1+ε"))
            + A_hat_t()),
        "[", "]")
    + r(",") + gap(1)
    + kappa_t() + r("=")
    + frac(r("π") + pi_cond(),
           ssub(r("π"), rp("old")) + pi_cond())
    + r(",") + gap(1)
    + r("ε") + r("=") + r("0.16")
)

# ------------------------------------------------------------------- output
MEDIA = {1: "image1.png", 2: "image2.png", 3: "image3.png", 4: "image5.png",
         5: "image6.png", 6: "image7.png", 7: "image8.png", 8: "image9.png",
         9: "image10.png", 10: "image11.png", 11: "image12.png",
         12: "image13.png", 13: "image15.png", 14: "image16.png"}
RID = {1: "rId9", 2: "rId10", 3: "rId11", 4: "rId13", 5: "rId14", 6: "rId15",
       7: "rId16", 8: "rId17", 9: "rId18", 10: "rId19", 11: "rId20",
       12: "rId21", 13: "rId23", 14: "rId24"}
DESC = {
    1: "EWMA throughput estimate + rate rule",
    2: "BOLA Lyapunov rung selection",
    3: "RobustMPC lookahead argmax",
    4: "Feature normalisation clip",
    5: "LSTM encoding + attention pooling",
    6: "Congestion precursor P_t (0.7/0.25/0.25/0.2)",
    7: "Linear QoE (Yin/Pensieve)",
    8: "QoE term definitions (q, mu=R_max, T_n)",
    9: "Actor-critic blend 0.80/0.20",
    10: "Stall-risk gate a*",
    11: "Emergency mid-ladder override rule",
    12: "Sustained-headroom promotion rule",
    13: "Composite training loss (0.28/0.26/4.60/2.50)",
    14: "PPO clipped actor loss, eps=0.16",
}

if __name__ == "__main__":
    import os
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "equations.xml")
    parts = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>']
    parts.append(f"<equations {M}>")
    parts.append("<!-- Native OMML for the 14 numbered equations of the "
                 "canonical paper (Makohon_ABR_*_FINAL_20260617.docx). -->")
    parts.append("<!-- Each m:oMathPara replaces the <w:r><w:drawing> run "
                 "whose pic:cNvPr name matches eq_<n>.png; the separate "
                 "right-aligned \"(n)\" number paragraph is KEPT. -->")
    for n in range(1, 15):
        parts.append(f'<!-- ============ Eq. ({n}): {DESC[n]} | replaces '
                     f"word/media/{MEDIA[n]} (r:embed={RID[n]}, "
                     f'pic:cNvPr name="eq_{n}.png") ============ -->')
        parts.append(f'<equation n="{n}" media="{MEDIA[n]}" rid="{RID[n]}">')
        parts.append(omathpara(EQ[n]))
        parts.append("</equation>")
    parts.append("</equations>")
    xml = "\n".join(parts)
    with open(out, "w", encoding="utf-8") as f:
        f.write(xml)
    print(f"wrote {out}  ({len(xml)} bytes, {len(EQ)} equations)")
