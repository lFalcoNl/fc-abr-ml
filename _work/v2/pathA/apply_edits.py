# -*- coding: utf-8 -*-
import sys, io

PATH = "_work/v2/pathA/unpacked/word/document.xml"
with io.open(PATH, encoding="utf-8") as f:
    doc = f.read()

def rep(old, new, n=1, label=""):
    c = doc.count(old)
    assert c == n, "COUNT %d != %d for [%s] :: %r" % (c, n, label, old[:70])
    return doc.replace(old, new)

# ---------- 1. IN-TEXT CITATIONS ----------
# piStream [10] + CQIC [11] at P42
doc = rep("to anticipate capacity changes for rate adaptation.",
          "to anticipate capacity changes for rate adaptation [10], [11].",
          label="piStream/CQIC")
# MERINA [12] at P43
doc = rep("DSL and satellite conditions where each",
          "DSL and satellite conditions [12] where each",
          label="MERINA")
# Safe-RL shielding [13] at P48
doc = rep("deployed under a strict causal safety layer that can only ever lower",
          "deployed under a strict causal safety layer [13] that can only ever lower",
          label="SafeRL")
# renumber [10]->[14], [11]->[15] at P51
doc = rep("hidden 128) [10] with", "hidden 128) [14] with", label="LSTM 10->14")
doc = rep("onnxruntime-web [11],", "onnxruntime-web [15],", label="onnx 11->15")
# [12]->[16] at P65
doc = rep("perceptual standard [12].", "perceptual standard [16].", label="ITU 12->16")
# [13]->[17] at P112
doc = rep("Schulman et al. [13],", "Schulman et al. [17],", label="Schulman 13->17")
# [14]->[18] at P119
doc = rep("hand-set threshold [14].", "hand-set threshold [18].", label="Sutton 14->18")
# Comyco [19] at P120
doc = rep("fits the actor to an expert oracle that holds",
          "fits the actor to an expert oracle [19] that holds", label="Comyco")
# CausalSim [20] + HLS.js [15]->[21] at P122
doc = rep("an event-level simulation: a harness drives a real HLS.js [15] player",
          "an event-level simulation [20]: a harness drives a real HLS.js [21] player",
          label="CausalSim/HLS")

# ---------- 2. TRAINING CORPUS SENTENCE (P120) ----------
doc = rep(
    "reflects generalisation rather than fit to the training set.",
    "reflects generalisation rather than fit to the training set. In scale, this corpus "
    "comprises 938952 decision transitions gathered from 8694 teacher-rollout episodes over "
    "16 network trace profiles and 27 generator seeds (414 trace-profile-by-seed groups), "
    "partitioned 843696 / 95256 into training and validation by a 90/10 split grouped by "
    "trace profile and seed and disjoint from the eight seeds reserved for held-out evaluation.",
    label="corpus sentence")

# ---------- 3. BOLA -> BOLA+tel (abstracts + one results mention) ----------
doc = rep("EWMA, BOLA та RobustMPC", "EWMA, BOLA+tel та RobustMPC", label="UA roster")
doc = rep("3,05 (BOLA);", "3,05 (BOLA+tel);", label="UA value")
doc = rep("buffer-based (BOLA) and model-predictive",
          "buffer-based (BOLA+tel) and model-predictive", label="EN roster")
doc = rep("RobustMPC and BOLA operate near their optimum",
          "RobustMPC and BOLA+tel operate near their optimum", label="results BOLA")

# ---------- 4. DENOMINATOR CLARIFIER (conclusion) ----------
doc = rep(
    "It cuts total rebuffering by 95.3% and stall events by 89.9% at 4.56 ms per decision,",
    "It cuts total rebuffering by 95.3% and stall events by 89.9% relative to the classical mean, "
    "at 4.56 ms per decision,", label="denominator")

# ---------- 5. REFERENCE-LIST INSERTIONS ----------
def ref_block(text):
    return (
        "    <w:p>\n"
        "      <w:pPr>\n"
        "        <w:spacing w:after=\"20\" w:line=\"252\" w:lineRule=\"auto\"/>\n"
        "        <w:jc w:val=\"both\"/>\n"
        "      </w:pPr>\n"
        "      <w:r>\n"
        "        <w:rPr>\n"
        "          <w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\" w:cs=\"Times New Roman\" w:eastAsia=\"Times New Roman\"/>\n"
        "          <w:b w:val=\"0\"/>\n"
        "          <w:i w:val=\"0\"/>\n"
        "          <w:sz w:val=\"16\"/>\n"
        "        </w:rPr>\n"
        "        <w:t>" + text + "</w:t>\n"
        "      </w:r>\n"
        "    </w:p>\n"
    )

new_10_13 = (
  ref_block("10. Xie X. piStream: physical layer informed adaptive video streaming over LTE / X. Xie, X. Zhang, S. Kumar, L. E. Li // Proc. ACM MobiCom. – 2015. – P. 413–425. – DOI: https://doi.org/10.1145/2789168.2790118.")
  + ref_block("11. Lu F. CQIC: revisiting cross-layer congestion control for cellular networks / F. Lu, H. Du, A. Jain, G. M. Voelker, A. C. Snoeren, A. Terzis // Proc. ACM HotMobile. – 2015. – P. 45–50. – DOI: https://doi.org/10.1145/2699343.2699345.")
  + ref_block("12. Kan N. Improving generalization for neural adaptive video streaming via meta reinforcement learning / N. Kan, Y. Jiang, C. Li, W. Dai, J. Zou, H. Xiong // Proc. ACM Multimedia. – 2022. – P. 3006–3016. – DOI: https://doi.org/10.1145/3503161.3548331.")
  + ref_block("13. Alshiekh M. Safe reinforcement learning via shielding / M. Alshiekh, R. Bloem, R. Ehlers, B. Könighofer, S. Niekum, U. Topcu // Proc. AAAI. – 2018. – P. 2669–2678. – DOI: https://doi.org/10.1609/aaai.v32i1.11797.")
)
new_19_20 = (
  ref_block("19. Huang T. Comyco: quality-aware adaptive video streaming via imitation learning / T. Huang, C. Zhou, R.-X. Zhang, C. Wu, X. Yao, L. Sun // Proc. ACM Multimedia. – 2019. – P. 429–437. – DOI: https://doi.org/10.1145/3343031.3351014.")
  + ref_block("20. Alomar A. CausalSim: a causal framework for unbiased trace-driven simulation / A. Alomar, P. Hamadanian, A. Nasr-Esfahany, A. Agarwal, M. Alizadeh, D. Shah // Proc. USENIX NSDI. – 2023. – P. 1115–1147.")
)

def insert_before_block(doc, anchor_text, insertion, label):
    idx = doc.index(anchor_text)
    start = doc.rfind("    <w:p>", 0, idx)
    assert start != -1, "no <w:p> start for %s" % label
    return doc[:start] + insertion + doc[start:]

# insert new 10-13 before the (old) "10. Hochreiter" entry
doc = insert_before_block(doc, "<w:t>10. Hochreiter S.", new_10_13, "refs10-13")
# insert new 19-20 before the (old) "15. HLS.js" entry
doc = insert_before_block(doc, "<w:t>15. HLS.js:", new_19_20, "refs19-20")

# ---------- 6. RENUMBER EXISTING REF-LIST ENTRIES ----------
doc = rep("<w:t>10. Hochreiter S.", "<w:t>14. Hochreiter S.", label="ref 10->14")
doc = rep("<w:t>11. ONNX Runtime:", "<w:t>15. ONNX Runtime:", label="ref 11->15")
doc = rep("<w:t>12. ITU-T Recommendation", "<w:t>16. ITU-T Recommendation", label="ref 12->16")
doc = rep("<w:t>13. Schulman J.", "<w:t>17. Schulman J.", label="ref 13->17")
doc = rep("<w:t>14. Sutton R. S.", "<w:t>18. Sutton R. S.", label="ref 14->18")
doc = rep("<w:t>15. HLS.js:", "<w:t>21. HLS.js:", label="ref 15->21")

# ---------- 7. DATA & CODE AVAILABILITY (before References) ----------
avail_head = (
    "    <w:p>\n"
    "      <w:pPr>\n"
    "        <w:spacing w:after=\"60\" w:before=\"120\" w:line=\"312\" w:lineRule=\"auto\"/>\n"
    "      </w:pPr>\n"
    "      <w:r>\n"
    "        <w:rPr>\n"
    "          <w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\" w:cs=\"Times New Roman\" w:eastAsia=\"Times New Roman\"/>\n"
    "          <w:b/>\n"
    "          <w:i w:val=\"0\"/>\n"
    "          <w:sz w:val=\"20\"/>\n"
    "        </w:rPr>\n"
    "        <w:t>Data and code availability</w:t>\n"
    "      </w:r>\n"
    "    </w:p>\n"
)
avail_body_text = (
    "The evaluation reported in this article is reproducible from a pinned artifact snapshot rather "
    "than a live workspace: the serialised controller (model version 968f1aa80453458e) together with "
    "the run-era in-browser policy, the three classical baselines, the seeded trace generator and the "
    "single committed scoring script, each fixed by a sha256 manifest. Every reported number is "
    "produced by rebuilding an isolated container from this snapshot that binds only an output "
    "directory, holds no host mount and uses the serialised model without retraining, so a third party "
    "can rerun the whole suite deterministically. The artifact is not yet publicly hosted; the source "
    "code, the serialised model and the seeded trace generator are available from the author on "
    "reasonable request and will be deposited in a public archive upon acceptance."
)
avail_body = (
    "    <w:p>\n"
    "      <w:pPr>\n"
    "        <w:spacing w:after=\"40\" w:before=\"0\" w:line=\"312\" w:lineRule=\"auto\"/>\n"
    "        <w:ind w:firstLine=\"425\"/>\n"
    "        <w:jc w:val=\"both\"/>\n"
    "      </w:pPr>\n"
    "      <w:r>\n"
    "        <w:rPr>\n"
    "          <w:rFonts w:ascii=\"Times New Roman\" w:hAnsi=\"Times New Roman\" w:cs=\"Times New Roman\" w:eastAsia=\"Times New Roman\"/>\n"
    "          <w:b w:val=\"0\"/>\n"
    "          <w:i w:val=\"0\"/>\n"
    "          <w:sz w:val=\"20\"/>\n"
    "        </w:rPr>\n"
    "        <w:t>" + avail_body_text + "</w:t>\n"
    "      </w:r>\n"
    "    </w:p>\n"
)
doc = insert_before_block(doc, "<w:t>References</w:t>", avail_head + avail_body, "availability")

with io.open(PATH, "w", encoding="utf-8") as f:
    f.write(doc)
print("ALL EDITS APPLIED OK")
