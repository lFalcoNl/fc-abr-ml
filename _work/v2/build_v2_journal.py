#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the v2 manuscript (fully defensible 8-seed results) formatted for
"Herald of Khmelnytskyi National University. Technical Sciences" (Category B).

Output: scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx

Pipeline:
  1. python-docx build -> _work/v2/_v2_stage1.docx   (equation PLACEHOLDERS @@EQn@@)
  2. OMML swap: replace each placeholder paragraph with the native <m:oMathPara>
     from _work/v2/omml/equations.xml  -> final docx
  3. Automated number audit against _work/v2/v2_results_text.md values.

Every result number comes from _work/v2/v2_results_text.md / stats_8seed.txt
(8 held-out seeds, n = 80 paired sessions, merged frozen evidence).
The FINAL_20260617 twins are never touched.
"""
import os, re, sys, zipfile, shutil
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from PIL import Image

ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"
os.chdir(ROOT)
STAGE1 = "_work/v2/_v2_stage1.docx"
FINAL  = "scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx"
CH  = "_work/v2/charts_8seed"
FG  = "_work/v2/figs"
EQX = "_work/v2/omml/equations.xml"
FONT = "Times New Roman"

# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------
WORDS = [0]           # running body word count (English body only)

def sf(run, size=10, bold=False, italic=False, color=None, font=FONT):
    run.font.name = font; run.font.size = Pt(size)
    run.font.bold = bold; run.font.italic = italic
    if color: run.font.color.rgb = RGBColor(*color)
    rpr = run._element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs'):
        rf.set(qn(a), font)
    rf.set(qn('w:eastAsia'), font)

def para(doc, text="", size=10, bold=False, italic=False, align=None,
         sa=2, sb=0, indent=None, spacing=1.3, count=False):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(sa); pf.space_before = Pt(sb); pf.line_spacing = spacing
    if indent is not None: pf.first_line_indent = Cm(indent)
    if align is not None: p.alignment = align
    if text:
        sf(p.add_run(text), size, bold, italic)
        if count: WORDS[0] += len(text.split())
    return p

def body(doc, t, size=10):
    return para(doc, t, size=size, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
                indent=0.75, count=True)

def H(doc, t):
    """Journal section heading: unnumbered, bold, left, sentence case."""
    return para(doc, t, size=10, bold=True, sb=6, sa=3, count=True)

def SH(doc, t):
    """Bold-italic sub-heading inside 'Presentation of the main material'."""
    p = doc.add_paragraph(); pf = p.paragraph_format
    pf.space_before = Pt(6); pf.space_after = Pt(2); pf.line_spacing = 1.3
    sf(p.add_run(t), 10, bold=True, italic=True)
    WORDS[0] += len(t.split())
    return p

def lead(doc, l, b, size=10):
    p = doc.add_paragraph(); pf = p.paragraph_format
    pf.space_after = Pt(2); pf.line_spacing = 1.3
    pf.first_line_indent = Cm(0.75)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    sf(p.add_run(l + " "), size, bold=True, italic=True)
    sf(p.add_run(b), size)
    WORDS[0] += len((l + " " + b).split())
    return p

def _no_borders(t):
    tblPr = t._tbl.tblPr
    b = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{edge}'); e.set(qn('w:val'), 'none'); e.set(qn('w:sz'), '0')
        b.append(e)
    # insert at the schema-mandated position inside tblPr
    tblPr.insert_element_before(
        b, *('w:shd', 'w:tblLayout', 'w:tblCellMar', 'w:tblLook',
             'w:tblCaption', 'w:tblDescription'))

def eq(doc, n):
    """Display equation placeholder + right-aligned (n) on the same line,
    in a borderless 2-column table (journal convention)."""
    t = doc.add_table(rows=1, cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.allow_autofit = False
    cF, cN = t.rows[0].cells
    cF.width = Cm(15.6); cN.width = Cm(1.3)
    pF = cF.paragraphs[0]; pF.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pF.paragraph_format.space_before = Pt(2); pF.paragraph_format.space_after = Pt(2)
    pF.paragraph_format.line_spacing = 1.15
    sf(pF.add_run(f"@@EQ{n}@@"), 10)
    cN.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    pN = cN.paragraphs[0]; pN.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    pN.paragraph_format.line_spacing = 1.15
    sf(pN.add_run(f"({n})"), 10)
    _no_borders(t)
    sp = doc.add_paragraph(); sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(0); sp.paragraph_format.line_spacing = 1.0
    r = sp.add_run(""); r.font.size = Pt(2)

FIGN = [0]
def fig(doc, path, cap, width_cm):
    FIGN[0] += 1
    assert os.path.exists(path), path
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4); p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.0
    p.add_run().add_picture(path, width=Cm(width_cm))
    c = doc.add_paragraph(); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.space_after = Pt(5); c.paragraph_format.line_spacing = 1.1
    sf(c.add_run(f"Fig. {FIGN[0]}. "), 9.5, bold=True)
    sf(c.add_run(cap), 9.5)
    WORDS[0] += len(cap.split())
    return FIGN[0]

TBLN = [0]
def tbl_caption(doc, t):
    TBLN[0] += 1
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    sf(p.add_run(f"Table {TBLN[0]} – "), 9.5, bold=True)
    sf(p.add_run(t), 9.5)
    WORDS[0] += len(t.split())
    return TBLN[0]

def shade(cell_, hx):
    tcPr = cell_._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:fill'), hx); tcPr.append(sh)

def cell(c, text, bold=False, size=8.5, align='left', color=None, white=False):
    c.text = ""; p = c.paragraphs[0]
    p.alignment = {'left': WD_ALIGN_PARAGRAPH.LEFT,
                   'center': WD_ALIGN_PARAGRAPH.CENTER,
                   'right': WD_ALIGN_PARAGRAPH.RIGHT}[align]
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(1); p.paragraph_format.space_before = Pt(1)
    r = p.add_run(text)
    sf(r, size, bold=bold, color=(255, 255, 255) if white else color)

def hdr_row(table, labels, size=8.5):
    for j, h in enumerate(labels):
        cell(table.rows[0].cells[j], h, bold=True, size=size, align='center', white=True)
        shade(table.rows[0].cells[j], "2c3e50")

def mono(doc, lines, size=7.5):
    for ln in lines:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0); p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(ln if ln else " ")
        sf(r, size, font="Consolas")

# ----------------------------------------------------------------------------
# citations: [@key] tokens numbered by order of first appearance
# ----------------------------------------------------------------------------
REFS = {
    "spiteri":   "Spiteri K. BOLA: near-optimal bitrate adaptation for online videos / K. Spiteri, R. Urgaonkar, R. K. Sitaraman // Proc. IEEE INFOCOM. – 2016. – P. 1–9. – DOI: https://doi.org/10.1109/INFOCOM.2016.7524428.",
    "yin":       "Yin X. A control-theoretic approach for dynamic adaptive video streaming over HTTP / X. Yin, A. Jindal, V. Sekar, B. Sinopoli // Proc. ACM SIGCOMM. – 2015. – P. 325–338. – DOI: https://doi.org/10.1145/2785956.2787486.",
    "mao":       "Mao H. Neural adaptive video streaming with Pensieve / H. Mao, R. Netravali, M. Alizadeh // Proc. ACM SIGCOMM. – 2017. – P. 197–210. – DOI: https://doi.org/10.1145/3098822.3098843.",
    "yan":       "Yan F. Y. Learning in situ: a randomized experiment in video streaming / F. Y. Yan, H. Ayers, C. Zhu, S. Fouladi, J. Hong, K. Zhang, P. Levis, K. Winstein // Proc. USENIX NSDI. – 2020. – P. 495–511.",
    "akhtar":    "Akhtar Z. Oboe: auto-tuning video ABR algorithms to network conditions / Z. Akhtar, Y. S. Nam, R. Govindan et al. // Proc. ACM SIGCOMM. – 2018. – P. 44–58. – DOI: https://doi.org/10.1145/3230543.3230558.",
    "huang":     "Huang T.-Y. A buffer-based approach to rate adaptation: evidence from a large video streaming service / T.-Y. Huang, R. Johari, N. McKeown, M. Trunnell, M. Watson // Proc. ACM SIGCOMM. – 2014. – P. 187–198. – DOI: https://doi.org/10.1145/2619239.2626296.",
    "itu":       "ITU-T Recommendation P.1203. Parametric bitstream-based quality assessment of progressive download and adaptive audiovisual streaming services over reliable transport. – Geneva: International Telecommunication Union, 2017.",
    "dobrian":   "Dobrian F. Understanding the impact of video quality on user engagement / F. Dobrian, V. Sekar, A. Awan, I. Stoica, D. Joseph, A. Ganjam, J. Zhan, H. Zhang // Proc. ACM SIGCOMM. – 2011. – P. 362–373. – DOI: https://doi.org/10.1145/2018436.2018478.",
    "sengupta":  "Sengupta S. HotDASH: hotspot aware adaptive video streaming using deep reinforcement learning / S. Sengupta, N. Ganguly, S. Chakraborty, P. De // Proc. IEEE ICNP. – 2018. – DOI: https://doi.org/10.1109/ICNP.2018.00026.",
    "sutton":    "Sutton R. S. Reinforcement learning: an introduction / R. S. Sutton, A. G. Barto. – 2nd ed. – Cambridge, MA: MIT Press, 2018.",
    "lstm":      "Hochreiter S. Long short-term memory / S. Hochreiter, J. Schmidhuber // Neural Computation. – 1997. – Vol. 9, No. 8. – P. 1735–1780. – DOI: https://doi.org/10.1162/neco.1997.9.8.1735.",
    "ppo":       "Schulman J. Proximal policy optimization algorithms / J. Schulman, F. Wolski, P. Dhariwal, A. Radford, O. Klimov // arXiv preprint arXiv:1707.06347. – 2017. – DOI: https://doi.org/10.48550/arXiv.1707.06347.",
    "onnx":      "ONNX Runtime: onnxruntime-web [Electronic resource] / Microsoft. – URL: https://onnxruntime.ai (accessed 15.07.2026).",
    "hlsjs":     "HLS.js: JavaScript HLS client implementation [Electronic resource]. – URL: https://github.com/video-dev/hls.js (accessed 15.07.2026).",
    "krishnan":  "Krishnan S. S. Video stream quality impacts viewer behavior: inferring causality using quasi-experimental designs / S. S. Krishnan, R. K. Sitaraman // Proc. ACM IMC. – 2012. – P. 211–224. – DOI: https://doi.org/10.1145/2398776.2398799.",
}
CITE_ORDER = []          # keys in order of first appearance

def C(text):
    """Replace [@key] tokens with [n] by order of first appearance."""
    def rep(m):
        k = m.group(1)
        assert k in REFS, f"unknown citation key {k}"
        if k not in CITE_ORDER:
            CITE_ORDER.append(k)
        return f"[{CITE_ORDER.index(k) + 1}]"
    return re.sub(r"\[@([a-z]+)\]", rep, text)

# ----------------------------------------------------------------------------
# document
# ----------------------------------------------------------------------------
doc = Document()
ns = doc.styles['Normal']; ns.font.name = FONT; ns.font.size = Pt(10)
ns.element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
ns.element.rPr.rFonts.set(qn('w:cs'), FONT)
sec = doc.sections[0]
sec.page_width = Cm(21.0); sec.page_height = Cm(29.7)
sec.orientation = WD_ORIENT.PORTRAIT
sec.left_margin = Cm(2.5); sec.right_margin = Cm(1.5)
sec.top_margin = Cm(2.5); sec.bottom_margin = Cm(2.5)

# ============================ HEAD MATTER ====================================
para(doc, "https://doi.org/10.31891/2307-5732-[to be assigned by the editor]",
     size=10, sa=2)
para(doc, "УДК 004.7:004.85", size=10, bold=True, sa=6)

# --- Ukrainian author block (language 1: ORCID + e-mail once) ---
para(doc, "МАКОГОН ПАВЛО", size=10, bold=True, sa=0)
para(doc, "[Установа]", size=10, sa=0)
para(doc, "[Науковий ступінь / посада]", size=10, sa=0)
para(doc, "https://orcid.org/[XXXX-XXXX-XXXX-XXXX]", size=10, sa=0)
para(doc, "e-mail: paulmakohon@icloud.com", size=10, sa=8)

# --- Ukrainian title ---
para(doc, "АДАПТИВНЕ КЕРУВАННЯ БІТРЕЙТОМ НА ОСНОВІ МАШИННОГО НАВЧАННЯ "
          "ДЛЯ QoE-ОРІЄНТОВАНОГО ПОТОКОВОГО ПЕРЕДАВАННЯ ВІДЕО НАДВИСОКОЇ "
          "ЧІТКОСТІ 4K У ХМАРНИХ СЕРЕДОВИЩАХ",
     size=10, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sa=8)

UA_ABSTRACT = (
    "У статті розглянуто задачу адаптивного керування бітрейтом (ABR) під час потокового "
    "передавання відео надвисокої чіткості 4K у хмарних середовищах, де вирішальним чинником "
    "сприйнятої якості є неперервність відтворення: навіть одна багатосекундна зупинка "
    "(повторна буферизація) знецінює тривалий приріст якості зображення. Запропоновано "
    "контролер на основі машинного навчання, який мінімізує ризик зупинок безпосередньо. "
    "Основою контролера є рекурентна нейронна мережа LSTM з п'ятьма головами (актор, критик, "
    "оцінка цінності дій, предиктор стану каналу та калібрована голова ризику зупинки для "
    "кожного щабля бітрейтної драбини), яка споживає 44 причинні ознаки міжрівневої телеметрії, "
    "зокрема передвісники перевантаження: затримку в черзі, джитер, втрати пакетів, тренд часу "
    "обігу та перехресний трафік. Модель виконується причинно у браузері як ONNX-інференс у "
    "реальному HLS-плеєрі; тонкий каузальний шар безпеки (вето за ризиком зупинки, обмеження "
    "надлишкових зобов'язань на нестабільному каналі, підйом за виміряною пропускною здатністю) "
    "перетворює передбачення моделі на рішення, обмежені виміряною ємністю каналу. Оцінювання "
    "виконано на відтворюваному ізольованому контейнерному стенді з реальним браузером на "
    "десяти сценаріях мережевих умов (по вісім прихованих сідів на сценарій, n = 80 парних "
    "сесій) проти трьох сильних класичних контролерів: EWMA, BOLA та RobustMPC. За лінійною "
    "метрикою QoE (Yin/Pensieve, μ = R_max) запропонований контролер має найвищу середню якість "
    "досвіду у 9 з 10 сценаріїв і в середньому 4,16 Мбіт/с проти 2,35 (EWMA), 3,01 (RobustMPC) "
    "та 3,05 (BOLA); перевага статистично значуща щодо кожного з базових методів (парний "
    "критерій Вілкоксона за 80 сесіями, усі скориговані p ≤ 4,2×10⁻¹¹). Сумарний час зупинок "
    "зменшено на 95,3 % (з 80,3 с у середньому для класичних методів до 3,8 с), кількість подій "
    "зупинки — на 89,9 %, за 4,56 мс на рішення повністю на клієнті. Чесно зафіксовано "
    "обмеження: у сценарії вечірнього перевантаження контролер поступається найкращому "
    "класичному методу на 4,0 % (статистично нерозрізненний паритет, p = 0,38), залишаючись "
    "єдиним методом без зупинок на всіх восьми сідах цього сценарію. Усі числа отримано "
    "детермінованим ізольованим прогоном із фіксованими сідами, який може повторити третя "
    "сторона."
)
p = para(doc, "", sa=4)
r = p.add_run(UA_ABSTRACT); sf(r, 9, italic=True)
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; p.paragraph_format.line_spacing = 1.15

p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(8)
p.paragraph_format.line_spacing = 1.15
sf(p.add_run("Ключові слова: "), 9, bold=True, italic=True)
sf(p.add_run("адаптивне потокове передавання відео, машинне навчання, якість досвіду (QoE), "
             "LSTM, повторна буферизація, хмарні середовища."), 9, italic=True)

# --- English author block (language 2: name + affiliation only) ---
para(doc, "MAKOHON PAVLO", size=10, bold=True, sa=0)
para(doc, "[Institution]", size=10, sa=8)

para(doc, "MACHINE LEARNING-BASED ADAPTIVE BITRATE CONTROL FOR QOE-AWARE 4K "
          "ULTRA-HIGH-DEFINITION STREAMING IN CLOUD ENVIRONMENTS",
     size=10, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sa=8)

EN_ABSTRACT = (
    "Playback continuity is the dominant driver of perceived quality in HTTP adaptive streaming: "
    "a single multi-second rebuffering stall outweighs the perceived-quality gain of a long run of "
    "higher-bitrate segments. This paper presents a machine-learning adaptive bitrate (ABR) "
    "controller that targets rebuffering directly, designed for QoE-aware 4K ultra-high-definition "
    "(UHD) streaming delivery in cloud environments. The controller is a five-head recurrent (LSTM) "
    "network: it reads cross-layer congestion precursors (queue delay, jitter, packet loss, "
    "round-trip-time trend, cross-traffic), emits a calibrated per-rung stall-risk probability, and "
    "runs causally as in-browser ONNX inference inside a real HLS player; a thin causal safety layer "
    "converts its anticipation into capacity-bounded decisions. On a ten-scenario browser-in-the-loop "
    "testbed spanning easy, medium and hard network conditions, it is scored against three strong "
    "production baselines, rate-based (EWMA), buffer-based (BOLA) and model-predictive (RobustMPC), "
    "by one literature-standard linear Quality-of-Experience (QoE) metric, over eight held-out trace "
    "seeds per scenario (80 paired sessions). The proposed controller attains the highest mean QoE, "
    "4.16 against 2.35, 3.01 and 3.05, and posts the highest mean QoE in 9 of 10 scenarios; the "
    "single exception is a 4.0% near-parity gap that a paired test cannot statistically distinguish "
    "(p = 0.38). The QoE advantage is significant against every baseline (two-sided Wilcoxon "
    "signed-rank over the 80 held-out sessions, all adjusted p ≤ 4.2×10⁻¹¹, false-discovery-rate "
    "corrected). The metric-independent headline is rebuffering: the controller cuts total stall "
    "time by 95.3% (3.8 s against a classical mean of 80.3 s) and stall events by 89.9%, at 4.56 ms "
    "per decision, entirely on the client. All numbers are produced by an isolated, seed-fixed "
    "container evaluation that a third party can rerun. The result is a quality-leading, "
    "stability-optimal controller: a reproducible, client-deployable basis for QoE-aware 4K "
    "streaming delivery in cloud environments."
)
p = para(doc, "", sa=4)
r = p.add_run(EN_ABSTRACT); sf(r, 9, italic=True)
p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; p.paragraph_format.line_spacing = 1.15

p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(8)
p.paragraph_format.line_spacing = 1.15
sf(p.add_run("Keywords: "), 9, bold=True, italic=True)
sf(p.add_run("adaptive bitrate streaming, machine learning, quality of experience (QoE), LSTM, "
             "rebuffering, cloud environments."), 9, italic=True)

# --- Received / Accepted / Published + CC-BY + (c) ---
for t in ("Стаття надійшла до редакції / Received 15.07.2026",
          "Прийнята до друку / Accepted [dd.mm.yyyy]",
          "Опубліковано / Published [dd.mm.yyyy]"):
    para(doc, t, size=9, align=WD_ALIGN_PARAGRAPH.RIGHT, sa=0, spacing=1.15)
para(doc, "This is an Open Access article distributed under the terms of the "
          "Creative Commons CC-BY 4.0", size=9, align=WD_ALIGN_PARAGRAPH.RIGHT,
     sa=2, spacing=1.15)
para(doc, "© Макогон Павло", size=9, align=WD_ALIGN_PARAGRAPH.RIGHT, sa=8, spacing=1.15)

# ============================ BODY ===========================================
# ---------------------------- Introduction ----------------------------------
H(doc, "Introduction")
body(doc, C(
    "Video is the dominant component of Internet traffic, and it is delivered as a cloud service: "
    "segments are encoded, stored and served from cloud and CDN infrastructure, while the decisive "
    "bitrate control runs in the client. The experience a viewer receives is governed not merely by "
    "the headline resolution a service advertises, now routinely 4K ultra-high-definition (UHD) at "
    "2160p, but by the moment-to-moment decisions of an adaptive bitrate (ABR) controller. "
    "Delivering 4K sharpens the control problem: the top of the encoding ladder demands roughly an "
    "order of magnitude more throughput than high definition, so the controller must judge, once "
    "per segment, whether the link can sustain 4K or a lower rung must be fetched to keep the "
    "picture moving. A large body of "
    "measurement work establishes that buffer-exhaustion freezing, or rebuffering, is the single largest "
    "determinant of viewer engagement and abandonment, outweighing absolute bitrate by a wide "
    "margin [@dobrian], [@krishnan]."))
body(doc, C(
    "ABR is therefore sequential decision-making under uncertainty: for each segment the "
    "controller must forecast the network capacity available during the download and select a rung "
    "whose delivery time the current buffer can absorb. The three controller families in production "
    "differ only in how they form that forecast, from throughput history, from buffer occupancy, or "
    "from a short conservative look-ahead, and they share a structural blind spot: all of them "
    "forecast reactively, from quantities that have already occurred. When capacity is about to "
    "collapse, the precursors of the collapse are present in network-internal telemetry (a growing "
    "queue, rising jitter, increasing loss, a round-trip-time trend, cross-traffic ramping up) one "
    "to several seconds before the throughput itself drops. A reactive controller cannot read "
    "these signals and commits a heavy segment into the cliff."))
body(doc, C(
    "This paper contributes: (i) an explicit machine-learning formulation of ABR forecasting and "
    "the argument for a learned recurrent policy as the appropriate solution class; (ii) a "
    "five-head LSTM policy whose defining features are a cross-layer congestion-precursor input "
    "and a calibrated per-rung stall-risk head, deployed causally as in-browser ONNX inference "
    "under a thin causal safety layer; (iii) a rigorous, metric-explicit evaluation against three "
    "strong production baselines on a ten-scenario closed-loop testbed, over eight held-out trace "
    "seeds per scenario (80 paired sessions) with paired significance tests; (iv) a multi-criterion "
    "comparison of the learned policy with the alternative decision methods. The controller posts "
    "the highest mean QoE in 9 of 10 scenarios; the single exception and the suite's hardest "
    "adversarial case are analysed openly rather than hidden."))
body(doc, C(
    "The practical case is direct: the controller runs entirely in the client at a few "
    "milliseconds per decision, needs no server-side inference and no change to the existing cloud "
    "delivery infrastructure, and converts the same bandwidth into measurably more stall-free 4K "
    "video."))

# ------------- Analysis of recent research and publications -----------------
H(doc, "Analysis of recent research and publications")
body(doc, C(
    "Three production-grade controller families define the state of practice; the comparison in "
    "this paper is meaningful precisely because these baselines are strong, and the learned policy "
    "must compete with the best of them on every condition."))
lead(doc, "EWMA throughput (rate-based).", C(
    "Rate-based controllers estimate capacity as an exponentially weighted moving average of "
    "recently measured segment throughput (1), apply a safety discount, and select the highest "
    "rung the discounted estimate supports, rate-limiting upgrades to damp oscillation. They are "
    "stateless, O(1) per decision and hard to beat where capacity is genuinely steady; in our "
    "suite EWMA incurs the least rebuffering of the three classics (19.0 s) by being conservative."))
eq(doc, 1)
body(doc, C(
    "In (1), the smoothed throughput estimate is updated from the throughput measured on the last "
    "segment. The coefficient α in (0,1) is the smoothing factor, b(r) is the encoding bitrate of "
    "rung r, and γ in (0,1) is the safety discount applied before rung selection. This is the "
    "standard rate-based rule used in deployed players."))
lead(doc, "BOLA (buffer-based).", C(
    "BOLA recasts rung selection as Lyapunov optimisation over the playback buffer alone, choosing "
    "at buffer level Q_t the rung maximising a utility-minus-buffer-pressure objective (2) "
    "[@spiteri]. By avoiding throughput estimation it is immune to the misleading-throughput "
    "problem that traps rate-based methods during recovery spikes, and buffer-based control has "
    "strong large-scale deployment evidence [@huang]. We evaluate a telemetry-augmented variant, "
    "BOLA+tel, which additionally reads the cross-layer congestion signal, giving it a fair share "
    "of the information available to the learned policy."))
eq(doc, 2)
body(doc, C(
    "In (2), adopted from Spiteri et al. [@spiteri], v(r) is the utility of rung r, Q_t is the "
    "current buffer occupancy, V is the Lyapunov control parameter that sets the quality-versus-"
    "buffer trade-off, and d(r) is the download time of a segment at rung r."))
lead(doc, "RobustMPC (model-predictive).", C(
    "MPC and the RobustMPC refinement of Yin et al. [@yin] cast ABR as finite-horizon model-"
    "predictive control: over a horizon H the controller enumerates rung sequences, predicts "
    "buffer evolution under a harmonic-mean throughput forecast deliberately biased downward for "
    "robustness, and commits the first action of the QoE-maximising sequence (3). On sustained-"
    "congestion scenarios where a downward-biased forecast is exactly right, RobustMPC is the "
    "baseline to beat."))
eq(doc, 3)
body(doc, C(
    "In (3), adopted from Yin et al. [@yin], H is the look-ahead horizon, q(r_k) is the quality "
    "utility of rung r_k, rebuf is the predicted rebuffering time, the absolute-value term "
    "penalises switching between consecutive rungs, and the two weights μ and λ set the relative "
    "cost of rebuffering and of switching."))
body(doc, C(
    "Learned controllers are an established response to the same problem: Pensieve learns the ABR "
    "policy end-to-end by deep reinforcement learning [@mao], the in-situ experiment of Yan et al. "
    "learns a transmission-time predictor on live traffic [@yan], Oboe auto-tunes classical "
    "parameters to the network condition [@akhtar], and HotDASH adds deep-reinforcement hotspot "
    "awareness [@sengupta]. None of these, however, carries an explicit, calibrated per-rung "
    "estimate of stall probability, and none consumes a cross-layer congestion precursor; each "
    "classical family, in turn, advances one axis of the problem while sharing the reactive-"
    "forecast blind spot."))
body(doc, C(
    "The structure of the forecasting problem is what motivates machine learning as the solution "
    "class: it is high-dimensional (44 heterogeneous telemetry features whose predictive "
    "combinations are non-linear and regime-dependent), partially observed (the latent link state "
    "must be inferred from a short history), non-stationary across network regimes, and it "
    "contains a directly supervised risk target, namely whether committing a given rung now leads "
    "to a stall. A recurrent network can learn that risk as a calibrated per-rung probability "
    "(area-under-ROC 0.9989 in this work) where a fixed heuristic encodes a static threshold; one "
    "model trained over the full regime distribution generalises across Wi-Fi, cellular, DSL and "
    "satellite conditions where each hand-built bias is correct only on its own subset; and "
    "parameters fitted from data replace the manual rule maintenance classical controllers "
    "require. These properties jointly rule out a further-tuned fixed heuristic."))

# ------------- Formulation of the article's objectives -----------------------
H(doc, "Formulation of the article's objectives")
body(doc, C(
    "The aim of the work is to develop and rigorously evaluate a machine-learning ABR controller "
    "for QoE-aware 4K UHD streaming delivery in cloud environments that anticipates capacity "
    "collapses from cross-layer telemetry instead of reacting to them. The objectives are: "
    "(1) to design a five-head recurrent value model with a cross-layer congestion-precursor "
    "input and a calibrated per-rung stall-risk head, deployable causally as in-browser ONNX "
    "inference; (2) to couple the model to a causal safety-and-capture layer that converts its "
    "anticipation into capacity-bounded rung decisions; (3) to build a reproducible, isolated, "
    "browser-in-the-loop testbed with ten distinct network scenarios and one fixed, literature-"
    "standard QoE metric applied identically to all controllers; (4) to evaluate the controller "
    "against strong rate-based, buffer-based and model-predictive baselines over eight held-out "
    "trace seeds per scenario with paired statistical tests, reporting per-scenario outcomes and "
    "limitations honestly."))

# ------------- Presentation of the main material ------------------------------
H(doc, "Presentation of the main material")

SH(doc, "The proposed controller")
body(doc, C(
    "The proposed controller (advanced_full in the released evaluation artifact) replaces the "
    "hand-built forecaster with a learned recurrent value model and adds the two ingredients "
    "absent from all baselines: an explicit cross-layer congestion-precursor input and a "
    "calibrated per-rung stall-risk head, deployed under a strict causal safety layer that can "
    "only ever lower the chosen rung relative to the model's optimistic preference. Fig. 1 shows "
    "the closed control loop from per-second telemetry to the selected rung on the 4K ladder."))
fig(doc, f"{FG}/fig_architecture_v2.png",
    "Closed-loop architecture of the proposed ML ABR controller. The HLS.js player exposes "
    "per-second cross-layer telemetry (step 1), which the feature builder assembles into a "
    "44-feature, ten-step causal tensor, normalises (4) and augments with a congestion precursor "
    "(6). A shared two-layer LSTM with additive attention (5) drives five heads (step 2); the "
    "causal safety-and-capture layer (step 3) forms the learned target (9), applies the "
    "stall-risk veto (10), the volatility over-commit cap (11), the measured-capacity capture "
    "climb (12) and the danger clamp (Algorithm 1, line 12), and emits a rung that never exceeds "
    "the measured-capacity envelope. The selected rung is fetched from the CDN (steps 4-5) and "
    "the bold feedback contour (step 6) closes the loop into the next decision tick.",
    14.2)
body(doc, C(
    "The network consumes a fixed input tensor of shape [1, 10, 44]: a sliding window of the ten "
    "most recent one-second observations, each a 44-dimensional causal feature vector. Every raw "
    "feature is normalised by a deployed per-feature scale and clamped, eliminating train-serve "
    "skew (4). The shared trunk is a two-layer LSTM (input 44, hidden 128) [@lstm] with an "
    "additive-attention read-out over the ten timesteps (5); partial windows are admitted during "
    "start-up. Five linear heads sit on the trunk: actor (policy), critic (state-value), "
    "action-value, a throughput/RTT predictor, and the per-rung stall-risk head. The trained "
    "weights are exported to ONNX and executed in the browser by onnxruntime-web [@onnx], so the "
    "deployed model is identical to the trained model."))
eq(doc, 4)
eq(doc, 5)
body(doc, C(
    "In (4), x_t,i is the raw value of feature i at tick t, s_i is the fixed deployment scale of "
    "feature i, c is the clamp bound, and the tilde marks the normalised value presented to the "
    "network. In (5), h_t is the hidden state of the two-layer LSTM at window step t, w is the "
    "learned attention scoring vector, the softmax factor is the attention weight assigned to "
    "step k, and z is the pooled context vector that all five heads read."))
body(doc, C(
    "The congestion precursor is a bounded scalar built from the rate of change of the "
    "congestion-relevant telemetry relative to a slow per-session baseline, so that it responds "
    "to deterioration rather than to a link's standing level (6). It rises ahead of a throughput "
    "collapse and is the signal that lets the policy decline a misleading recovery spike."))
eq(doc, 6)
body(doc, C(
    "In (6), P_t is the bounded congestion-precursor value at tick t. The three Δ terms are the "
    "deviations of the congestion index (Δcong_t), the round-trip time (Δrtt) and the throughput "
    "(Δtp) from their slow per-session baselines, τ_r and τ_t are the corresponding deviation "
    "thresholds, and collapse_t flags a recent throughput collapse. The max(0, ·) factor admits a "
    "rising congestion deviation while discarding a falling one, each bracketed term is an "
    "indicator equal to 1 when its condition holds and 0 otherwise, the numeric coefficients are "
    "the fixed weights of the four congestion cues, and the outer clip bounds the precursor to "
    "the interval [0, 1]."))

SH(doc, "Quality-of-experience objective")
body(doc, C(
    "All controllers are scored by one uniform, literature-standard metric: the linear QoE of "
    "Yin et al. [@yin], also used by Mao et al. [@mao] and aligned with the ITU-T P.1203 "
    "perceptual standard [@itu]. For a session of N segments the metric sums the quality utility "
    "of each delivered segment, subtracts a rebuffering penalty, and subtracts a smoothness "
    "penalty for bitrate changes (7), with the terms defined in (8). Following [@yin], the "
    "rebuffering weight μ is set to the maximum ladder bitrate R_max, so that one second of "
    "rebuffering is penalised as heavily as one second at the highest quality; results at the "
    "widely used μ = 4.3 of [@mao] are reported as a sensitivity check. The same metric scores "
    "every algorithm identically, so no controller is advantaged by the choice of objective."))
eq(doc, 7)
eq(doc, 8)
body(doc, C(
    "In (7) and (8), R_n is the bitrate selected for segment n and q(R_n) is its quality utility, "
    "taken as the bitrate in Mb/s following the linear variant of [@yin] and [@mao]; T_n is the "
    "rebuffering time incurred on segment n; the final term of (7) penalises the absolute change "
    "in delivered quality between consecutive segments."))

SH(doc, "Decision rule and causal safety layer")
body(doc, C(
    "At each one-second tick the policy forms a learned target by blending the actor probability "
    "π(a) with the action-value Q(a) over the eight ladder rungs (9), then subjects that target "
    "to the stall-risk veto: it admits the highest rung whose predicted stall probability is "
    "below a buffer-adaptive bar that the congestion precursor tightens, stepping down otherwise "
    "(10). This is the early-downgrade mechanism: the policy reduces the rung before the cliff, "
    "not after the buffer has already drained."))
eq(doc, 9)
eq(doc, 10)
body(doc, C(
    "In (9), π(a) is the actor probability of rung a, Q(a) is its action-value estimate, the "
    "fixed weights 0.80 and 0.20 set the blend, and â is the resulting learned target rung. In "
    "(10), a* is the admitted rung, r ranges over the rungs at or below the target, P_stall(r) is "
    "the calibrated stall probability of rung r from the stall-risk head, and τ(b, P_t) is the "
    "admission bar, which relaxes as the buffer b grows and tightens as the precursor P_t rises."))
body(doc, C(
    "Two causal runtime mechanisms, each conditioned on telemetry so that neither fires on a "
    "clean link, complete the controller. A volatility-aware over-commit cap recognises a "
    "swinging link and, when the buffer cannot absorb a heavy fragment, caps the rung at the "
    "sustainable middle (11), removing the over-commit / drain / panic cycle. A complementary "
    "capture climb lifts the rung by one step when the model requests at or below the held rung "
    "yet measured capacity sustains at least twice it on a deep, flat-congestion buffer (12), "
    "recovering quality the conservative baselines leave unused. Both act only within the "
    "measured capacity envelope. A final risk-gated danger clamp bounds the rung to the "
    "lower-middle of the ladder when a thin buffer coincides with deteriorating throughput "
    "(Algorithm 1, line 12). Algorithm 1 lists the complete per-second decision procedure; "
    "Fig. 2 shows the decision flow."))
eq(doc, 11)
eq(doc, 12)
body(doc, C(
    "In (11), cRate is the recent-collapse indicator that marks a swinging link, b is the buffer "
    "level in seconds, P_stall(a*) is the stall probability of the currently chosen rung a*, and "
    "r_mid is the sustainable middle rung to which the choice is capped. In (12), a*_prev is the "
    "rung held on the previous tick, capCap is the congestion-discounted capacity rung, b_max is "
    "the player's forward-buffer target, and Δcong is the congestion elevation over the session "
    "baseline; the rung is raised by one step only when the capture condition has held for at "
    "least two consecutive ticks."))
para(doc, "Algorithm 1. Proposed ML ABR decision (once per second)", size=9.5,
     bold=True, sb=6, sa=2)
mono(doc, [
    "input : window W[t-9..t] of 44 causal features; buffer b; ladder L[0..7]",
    "output: target rung a*",
    "1  x_norm   <- clip(W / scale, -c, +c)                  # Eq.(4) normalise",
    "2  h, heads <- LSTM_attention(x_norm)                   # Eq.(5); pi,V,Q,pred,stallRisk[*]",
    "3  P        <- precursor(qDelay,jitter,loss,rttTrend,X) # Eq.(6) cross-layer anticipation",
    "4  a_hat    <- argmax_a ( 0.80*pi[a] + 0.20*Q[a] )      # Eq.(9) learned-MPC target",
    "5  tau      <- bufferAdaptiveBar(b) tightened by P      # early-downgrade bar",
    "6  a*       <- max { r <= a_hat : stallRisk[r] < tau }  # Eq.(10) per-rung veto",
    "7  capCap   <- capacityCappedRung(throughput,q,j,loss,X)# discounted capacity",
    "8  if collapseRate>0.2 and b<10 and stallRisk[a*]>0.15 and a*>L[5]:",
    "9      a* <- L[5]                                       # Eq.(11) over-commit cap",
    "10 if a*<=heldTgt and capCap>=2*heldTgt and b>=0.5*bufMax and congDelta<0.10:",
    "11     a* <- a*+1                                       # Eq.(12) capacity-gated capture",
    "12 if genuineDanger(b,tpTrend,cong): a* <- min(a*, lowMid)",
    "13 return clamp(a*, L[0], capCap)",
])
para(doc, "", sa=2)
fig(doc, f"{FG}/fig_flowchart_v2.png",
    "Per-second decision block-scheme of the proposed controller (Algorithm 1). At each "
    "one-second segment boundary the controller senses causal telemetry, builds and normalises "
    "the 44-feature ten-step window (4), and runs the LSTM value model (5) with the congestion "
    "precursor (6). The learned candidate rung (9) passes the per-rung stall-risk veto (10), an "
    "optional measured-capacity capture climb (12), and a stack of causal safety gates, including "
    "the volatility over-commit cap (11) and a final danger clamp, each of which can only lower "
    "the rung except the capacity-proven capture. The chosen rung is fetched and the resulting "
    "buffer and throughput close the control loop into the next tick; every decision uses only "
    "information available at decision time.",
    11.2)

SH(doc, "Training methodology")
body(doc, C(
    "The architecture matches the structure of the problem: the latent link state (about to "
    "fade, recover or hold) must be inferred from a short history, which is the role of the "
    "recurrent LSTM, and additive attention lets a sharp recent change dominate a stale one. "
    "The five heads are deliberate: actor and critic form the standard actor-critic pair, the "
    "action-value head supplies the per-rung return the decision rule blends with the policy, "
    "the predictor head forces the trunk to encode short-horizon dynamics (an eight-second-ahead "
    "forecast of throughput, buffer, RTT and queue pressure), and the stall-risk head converts "
    "the decision into a calibrated per-rung stall probability the safety layer can act on. "
    "Hidden size 128, two layers, dropout 0.18 and the ten-step window are the smallest "
    "configuration that fits the expert behaviour without over-fitting the validation split."))
body(doc, C(
    "Every decision uses 44 causal features drawn from the per-second telemetry the player and "
    "the network layer emit during playback, in nine groups (count in parentheses): throughput "
    "and capacity (9), including harmonic mean, first difference, acceleration, variation "
    "coefficient and a congestion-discounted safe-capacity estimate; buffer and playback (8); "
    "latency (4); cross-layer congestion (5): queue delay, jitter, packet loss, cross-traffic "
    "share and a queue-pressure index; stall history (4); switching and player events (4); "
    "derived risk (3), including a fake-recovery risk score; QoE feedback (3); client resource "
    "and timing (4), including the model's own inference latency. Each feature is scaled by a "
    "fixed per-feature constant and clamped to a bounded range (4); the constants are "
    "deployment-fixed and identical at training and serving time (representative values: "
    "18000 kb/s for throughput, 1200 ms for round-trip time, 15 s for buffer occupancy, 4 s for "
    "buffer rate-of-change, 6 for the buffer-to-download ratio). Outliers are bounded by the "
    "scale-and-clamp step, so a single anomalous tick cannot dominate the input; at session "
    "start the model runs on a partial window with absent steps zero-filled."))
body(doc, C(
    "Training minimises one composite objective that supervises all five heads jointly (13). The "
    "actor is trained with the clipped policy-gradient surrogate (14), adopted from Schulman et "
    "al. [@ppo], with clip parameter 0.16 and an annealed entropy bonus. The critic, the "
    "throughput/RTT predictor and the action-value head each use the Huber (smooth-L1) loss, "
    "robust to the heavy-tailed errors of network telemetry. The stall-risk head uses a "
    "class-weighted binary cross-entropy with a positive-class weight of 3.0: rebuffering is the "
    "minority event, and this weight raises recall on the safety-critical class. The head losses "
    "are combined with fixed coefficients 0.28 (critic), 0.26 (predictor), 4.60 (action-value) "
    "and 2.50 (stall-risk); the actor loss is a fixed-weight sum of a supervised term fitted to "
    "an expert oracle's counterfactual action scores (weight 2.55) and the clipped "
    "policy-gradient term (weight 0.12)."))
eq(doc, 13)
eq(doc, 14)
body(doc, C(
    "In (13), the subscripted ℒ terms denote the losses of the actor, critic, prediction, "
    "action-value and stall-risk heads respectively, the numeric coefficients are the fixed head "
    "weights, H[π] is the entropy of the actor policy and β its annealed coefficient. In (14), "
    "κ_t is the probability ratio between the current and previous policy for the chosen action, "
    "Â_t is the generalised-advantage estimate, ε is the clip parameter and E denotes the "
    "expectation over sampled transitions. Advantages are computed by generalised advantage "
    "estimation with discount 0.99 and trace parameter 0.97 and standardised within each "
    "mini-batch; stall-risk targets are the realised expected-rebuffering fraction in [0, 1], so "
    "the head learns a calibrated probability rather than a hand-set threshold [@sutton]."))
body(doc, C(
    "Optimisation uses AdamW with learning rate 8×10⁻⁵ and weight decay 2×10⁻⁵, mini-batches of "
    "1024 segment transitions, and up to 70 epochs; early stopping halts training when the "
    "validation QoE does not improve for 35 consecutive epochs, and the best validation "
    "checkpoint is retained. The supervised imitation term fits the actor to an expert oracle "
    "that holds the highest sustainable rung and pre-buffers ahead of foreseeable drops, so the "
    "policy inherits building reserve before, not after, a capacity cliff forms; the "
    "policy-gradient term refines the same actor against a stall-weighted QoE reward. Training and validation conditions are disjoint, so the stopping "
    "decision reflects generalisation rather than fit to the training set."))

SH(doc, "Evaluation protocol, measurement validity and reproducibility")
body(doc, C(
    "Evaluation is closed-loop and browser-in-the-loop rather than an event-level simulation: a "
    "harness drives a real HLS.js [@hlsjs] player through a controlled, deterministic per-second "
    "network trace under a wall-clock real-time lock. The video is delivered over an eight-rung "
    "4K UHD encoding ladder of 0.2, 0.4, 0.8, 1.5, 3, 6, 10 and 16 Mb/s, mapping to 144p up to "
    "2160p; sustaining the highest 4K-capable rung without stalling is the control problem under "
    "test. All four controllers are driven through identical traces and scored by the identical "
    "linear QoE metric of (7) and (8); the runtime policy uses only information available at "
    "decision time and has no access to future or oracle signals. The ten scenarios (Table 1) "
    "are not interchangeable load levels: each reproduces a distinct real-world failure mode, "
    "and the distinguishing axis across the suite is whether the capacity change can be "
    "anticipated from a cross-layer precursor or only from throughput itself."))
tbl_caption(doc, "The ten evaluation scenarios and how they differ")
T = doc.add_table(rows=11, cols=4)
T.alignment = WD_TABLE_ALIGNMENT.CENTER; T.style = "Table Grid"
hdr_row(T, ["Scenario", "Tier", "Network condition modelled", "Distinguishing challenge"])
SCEN = [
    ("Stable Wi-Fi", "easy", "Clean home Wi-Fi, full-ladder capacity", "Sanity check: every controller should hold the 4K top rung"),
    ("Office Wi-Fi", "easy", "Office Wi-Fi, mild shared traffic", "Sanity check under light contention"),
    ("Fake-Recovery Mobile", "medium", "Deceptive recovery burst before a deep collapse", "Throughput trap: decline the misleading spike"),
    ("Evening Congestion", "medium", "Shared-access evening peak, rising load", "Congestion ramp: slow queue/RTT rise precedes the plateau"),
    ("LTE/5G Handover", "medium", "Cellular handover with a brief gap", "Telemetry-blind cliff: RTT and loss rise before throughput drops"),
    ("Wi-Fi Roam (Cong. AP)", "medium", "Sticky-client roam onto a congested AP", "Throughput trap: capacity halves abruptly on the roam"),
    ("DSL Crosstalk", "hard", "DSL line retrain under crosstalk", "Telemetry-blind cliff: rising queue foreshadows the retrain drop"),
    ("Stadium Collapse", "hard", "Crowded venue, sustained heavy congestion", "Throughput trap: deep contention with a survivable floor"),
    ("Starlink Obstruction", "hard", "LEO-satellite obstruction cluster", "Periodic gaps interleaved with deceptive reconnect bursts"),
    ("Train-Tunnel Fades", "hard", "Train through tunnels, repeated fades", "Telemetry-blind cliff: an SNR-fade precursor precedes each blackout"),
]
for i, row in enumerate(SCEN, 1):
    c = T.rows[i].cells
    cell(c[0], row[0], size=8); cell(c[1], row[1], size=8, align='center')
    cell(c[2], row[2], size=8); cell(c[3], row[3], size=8)
    if row[1] == "hard":
        for x in c: shade(x, "f7eeee")
para(doc, "", sa=2)
body(doc, C(
    "The evidence protocol is seed-explicit and pre-registered. The headline evaluation was "
    "first frozen on four held-out trace seeds (8, 29, 47, 61), disjoint from every seed used to "
    "generate training data; a pre-registered extension then added four reserved seeds (13, 37, "
    "71, 91) evaluated post hoc in the identical frozen container. All numbers reported in this "
    "paper are pooled over the eight seeds per scenario, giving 80 paired (scenario, seed) "
    "sessions per controller; the four-seed / eight-seed contrast is reported for the one "
    "scenario where it changes the verdict."))
body(doc, C(
    "Observed throughput and buffer behaviour are not a direct read-out of the nominal link "
    "rate: they are the joint result of the transport protocol's congestion control and "
    "retransmission behaviour (TCP), the browser's task and network scheduling, segment sizes, "
    "request timing, caching, the player's buffering and eviction logic, and the local "
    "computational load. Because the player, transport stack and browser are real rather than "
    "simulated, each measured decision already embeds these effects; reported values are treated "
    "as the central tendency of the closed-loop system, and conclusions are drawn only from "
    "differences large relative to the run-to-run variation."))
body(doc, C(
    "Every number in this paper is produced by an isolated, deterministic procedure that a third "
    "party can repeat. The evaluation runs inside a container image built from the committed "
    "source tree, holding every input that determines a result (the deployed controller, the "
    "serialised model, the three baselines, the scoring code, the seeded trace generator). The "
    "container binds only an output directory; no host source is mounted over the image. Traces are regenerated inside the container from the "
    "seeded generator, the trained model is used exactly as serialised with no retraining, and a "
    "single committed scoring script applies the linear QoE of (7)-(8) identically to all four "
    "controllers, so the same result directory yields the same numbers on every run."))

SH(doc, "Results")
body(doc, C(
    "Table 2 reports the per-scenario outcomes, averaged over the eight held-out seeds. The "
    "proposed policy posts the highest mean QoE in 9 of 10 scenarios, by tier-mean margins that "
    "grow with difficulty: +4.2% on easy links (near-parity, little is winnable when every "
    "controller succeeds), +80.2% on medium and +111.5% on hard links. Four scenarios' "
    "best-classical QoE is below 1 Mb/s (Wi-Fi Roam 0.67, Starlink 0.70, DSL Crosstalk 0.74, "
    "LTE/5G Handover 0.82), so their percentage gains (+139% to +181%) sit on small "
    "denominators; the absolute ML gains there, +1.20, +1.01, +1.15 and +1.15 Mb/s "
    "respectively, and the rebuffering comparison are the more meaningful quantities. Fig. 3 "
    "plots session QoE by scenario and Fig. 4 the per-scenario delta against the best "
    "classic."))
tbl_caption(doc, "Per-scenario linear QoE (7)-(8), mean over 8 held-out seeds, μ = R_max. "
                 "Bold = proposed ML; hard tier shaded; 'ML vs best' is the change relative to "
                 "the strongest classical baseline on that scenario")
T = doc.add_table(rows=12, cols=8)
T.alignment = WD_TABLE_ALIGNMENT.CENTER; T.style = "Table Grid"
hdr_row(T, ["Scenario", "Tier", "EWMA", "RobustMPC", "BOLA+tel", "Proposed ML",
            "ML stall (s)", "ML vs best"])
ROWS2 = [
    ("Stable Wi-Fi", "easy", "7.73", "9.43", "9.43", "9.80", "0.00", "+4.0%", True),
    ("Office Wi-Fi", "easy", "7.72", "9.43", "9.40", "9.85", "0.00", "+4.4%", True),
    ("Fake-Recovery Mobile", "medium", "1.04", "1.57", "2.07", "2.16", "0.87", "+4.4%", True),
    ("Evening Congestion", "medium", "3.08", "6.28", "6.11", "6.03", "0.00", "−4.0%", False),
    ("LTE/5G Handover", "medium", "−0.05", "0.63", "0.82", "1.97", "0.75", "+139.3%", True),
    ("Wi-Fi Roam (Cong. AP)", "medium", "0.67", "0.32", "0.59", "1.87", "0.63", "+180.9%", True),
    ("DSL Crosstalk", "hard", "0.74", "−0.96", "−0.88", "1.89", "0.13", "+155.9%", True),
    ("Stadium Collapse", "hard", "1.37", "2.16", "1.83", "3.54", "1.00", "+63.4%", True),
    ("Starlink Obstruction", "hard", "0.70", "−0.28", "−0.34", "1.72", "0.38", "+143.7%", True),
    ("Train-Tunnel Fades", "hard", "0.55", "1.50", "1.42", "2.74", "0.00", "+83.0%", True),
]
RED = (192, 57, 43)
for i, rrow in enumerate(ROWS2, 1):
    c = T.rows[i].cells
    cell(c[0], rrow[0], size=8); cell(c[1], rrow[1], size=8, align='center')
    for j in range(2, 5): cell(c[j], rrow[j], size=8, align='center')
    cell(c[5], rrow[5], bold=True, size=8, align='center')
    cell(c[6], rrow[6], size=8, align='center')
    cell(c[7], rrow[7], bold=True, size=8, align='center',
         color=RED if rrow[8] else (120, 120, 120))
    if rrow[1] == "hard":
        for x in c: shade(x, "f7eeee")
c = T.rows[11].cells
cell(c[0], "Suite: wins / tier-mean Δ", bold=True, size=8)
for j in (1, 2, 3, 4): cell(c[j], "", size=8)
cell(c[5], "9/10 win", bold=True, size=8, align='center')
cell(c[6], "3.75 s", size=8, align='center')
cell(c[7], "E +4.2 M +80.2 H +111.5", bold=True, size=7.5, align='center')
for x in c: shade(x, "eef2f7")
para(doc, "", sa=2)
fig(doc, f"{CH}/fig_qoe.png",
    "Linear QoE by scenario (mean over 8 held-out seeds). The advantage is largest precisely "
    "where rebuffering risk is highest.", 10.8)
fig(doc, f"{CH}/fig_improvement.png",
    "Per-scenario QoE delta of the proposed ML over the best classical baseline (positive in "
    "9 of 10; Evening Congestion is the one near-parity negative).", 10.8)
body(doc, C(
    "Table 3 aggregates every metric over the whole suite. The proposed policy attains the "
    "highest mean QoE (4.16 against 2.35, 3.01 and 3.05, a 36.5% advantage over the strongest "
    "classical baseline), the lowest total rebuffering (3.8 s, a 95.3% reduction versus the "
    "classical mean of 80.3 s), the fewest stall events (1.6 against a classical mean of 16.1, a "
    "89.9% reduction), and the most stable buffer (time below 2 s of 2.4% against 20.0% and "
    "18.7% for the predictive baselines). It accepts a deliberate, quantified cost: a mean "
    "delivered bitrate of 3.71 Mbps against 4.38 and 4.34 for RobustMPC and BOLA+tel; its QoE "
    "per delivered Mbps (1.12 against 0.69-0.70) shows that the bitrate it does deliver is not "
    "destroyed by stalls. Fig. 5 compares the headline aggregates and Fig. 6 breaks rebuffering "
    "down by scenario; the residual ML stall column of Table 2 is no longer all-zero (six "
    "scenarios retain 0.13-1.00 s), which is reported as measured."))
tbl_caption(doc, "Suite-aggregate performance metrics (mean of the ten per-scenario 8-seed "
                 "means; totals are sums). Arrows mark the better direction; bold = proposed ML")
T = doc.add_table(rows=10, cols=5)
T.alignment = WD_TABLE_ALIGNMENT.CENTER; T.style = "Table Grid"
hdr_row(T, ["Metric (↑/↓ = better)", "EWMA", "RobustMPC", "BOLA+tel", "Proposed ML"])
ROWS3 = [
    ("Mean session linear QoE (Mb/s) ↑", "2.35", "3.01", "3.05", "4.16"),
    ("Total rebuffering, s ↓", "19.0", "112.7", "109.2", "3.8"),
    ("Total stall events ↓", "5.0", "22.0", "21.3", "1.6"),
    ("Time buffer < 2 s, % ↓", "5.4", "20.0", "18.7", "2.4"),
    ("Mean delivered bitrate, Mbps", "2.38", "4.38", "4.34", "3.71"),
    ("Bitrate switches / session", "8.4", "9.3", "9.3", "9.5"),
    ("QoE per Mbps ↑", "0.99", "0.69", "0.70", "1.12"),
    ("Per-decision latency, ms", "0.15", "0.12", "0.15", "4.56"),
    ("Client CPU, %", "24.5", "24.6", "24.6", "24.7"),
]
for i, rrow in enumerate(ROWS3, 1):
    c = T.rows[i].cells
    cell(c[0], rrow[0], size=8)
    for j in range(1, 4): cell(c[j], rrow[j], size=8, align='center')
    cell(c[4], rrow[4], bold=True, size=8, align='center')
    shade(c[4], "fbeeec")
para(doc, "", sa=2)
fig(doc, f"{CH}/fig_aggregate.png",
    "Suite-aggregate comparison of mean QoE, total rebuffering and stall-event count "
    "(10 scenarios × 8 held-out seeds).", 12.6)
fig(doc, f"{CH}/fig_stall.png",
    "Rebuffering time per scenario; the stall-risk veto and early downgrade cut total stall "
    "time by 95%.", 10.8)
body(doc, C(
    "On the quality-stability plane (mean bitrate against total rebuffering) the classical "
    "methods are forced into one of two failure modes: EWMA sits in the low-bitrate/low-stall "
    "corner (safe but under-delivering, 5.1 times more total rebuffering than the proposed "
    "policy), while RobustMPC and BOLA+tel sit in the high-bitrate/high-stall corner (30 and 29 "
    "times more). The proposed policy alone occupies the favourable region (Fig. 7) because "
    "anticipation decouples the two axes the heuristics must trade against one another."))
body(doc, C(
    "The advantage is statistically confirmed over the 80 paired (scenario, seed) sessions. At "
    "the primary weight (μ = R_max) the proposed controller's linear QoE is significantly higher "
    "than every baseline under a two-sided Wilcoxon signed-rank test with Benjamini-Hochberg "
    "false-discovery-rate correction across the three tests: against EWMA the mean paired "
    "difference is +1.80 Mb/s (95% bootstrap CI +1.62 to +1.99, adjusted p = 2.4×10⁻¹⁴, higher "
    "in 80/80 sessions); against RobustMPC +1.15 (+0.90 to +1.40, adjusted p = 4.2×10⁻¹¹, "
    "70/80); against BOLA+tel +1.11 (+0.85 to +1.36, adjusted p = 4.2×10⁻¹¹, 70/80). "
    "Rebuffering shows the same pattern in paired per-session terms: −10.9 s against RobustMPC "
    "(p = 4.3×10⁻¹²), −10.5 s against BOLA+tel (p = 5.7×10⁻¹²) and −1.5 s against EWMA "
    "(p = 3.9×10⁻⁵). Fig. 8 shows the resulting gap on the key metrics; every bar is positive "
    "against the strongest classical baseline."))
fig(doc, f"{CH}/fig_frontier.png",
    "Quality-stability trade-off frontier over the whole suite. The proposed policy alone "
    "occupies the favourable high-bitrate, low-stall region.", 9.6)
fig(doc, f"{CH}/fig_gap.png",
    "Performance gap of the proposed policy over the strongest classical baseline on each key "
    "metric (+36% QoE, +80% worst-case QoE, +68% buffer stability, +57% fewer stall seconds, "
    "+60% fewer stall events).", 10.8)
body(doc, C(
    "Under the stall-lenient Pensieve weighting (μ = 4.3) the controller wins 7 of 10 scenarios "
    "(the losses are Fake-Recovery −6.9%, Evening Congestion −13.1% and Stadium −2.9%) and "
    "remains rank-significantly ahead of all three baselines (vs EWMA +1.65, adjusted "
    "p = 2.4×10⁻¹⁴, 80/80; vs RobustMPC +0.085, adjusted p = 0.009, 54/80; vs BOLA+tel +0.082, "
    "adjusted p = 0.010, 52/80). One caveat is stated plainly: against RobustMPC and BOLA+tel "
    "the bootstrap confidence interval of the mean paired difference straddles zero (−0.04 to "
    "+0.20 and −0.05 to +0.20), so under stall-lenient weighting the correct claim is "
    "parity-or-better against the strongest classics and a decisive win against EWMA, not a "
    "broad superiority claim. The suite-aggregate mean QoE at μ = 4.3 still favours the proposed "
    "controller: 4.19 against 4.11 (BOLA+tel), 4.11 (RobustMPC) and 2.54 (EWMA). The "
    "metric-independent rebuffering reduction holds at both weights."))

SH(doc, "Comparison with alternative decision methods")
body(doc, C(
    "Table 4 condenses the comparison of the learned policy with the three alternative decision "
    "methods; Fig. 9 renders the normalised criterion scores and Fig. 10 the efficiency and "
    "latency profile. Three rows carry the argument. "
    "First, anticipation: only the learned policy holds a calibrated per-rung stall-risk "
    "estimate (area-under-ROC 0.9989) and a cross-layer precursor, the proximate cause of both "
    "the QoE lead and the 95.3% rebuffering reduction; the classics encode risk as fixed "
    "discounts or thresholds that neither adapt nor quantify confidence. Second, reliability: "
    "the learned policy raises the floor, not only the average, with the highest worst-case "
    "scenario QoE (1.72 against −0.05 to −0.96) and a buffer below two seconds only 2.4% of the "
    "session. Third, deployability: inference is one fixed-cost LSTM forward pass (4.56 ms, "
    "about 25% client CPU, two orders of magnitude inside the one-second budget), horizon-"
    "independent where MPC's enumeration grows as O(rungs^H), shipped to every client as ONNX "
    "with no server-side inference to scale; adapting to a new network population is a "
    "retraining step rather than a re-engineering of thresholds."))
tbl_caption(doc, "Multi-criterion comparison of the four decision methods (suite-aggregate "
                 "values over 8 held-out seeds)")
T = doc.add_table(rows=9, cols=5)
T.alignment = WD_TABLE_ALIGNMENT.CENTER; T.style = "Table Grid"
hdr_row(T, ["Criterion", "EWMA", "RobustMPC", "BOLA+tel", "Proposed ML"], size=8)
ROWS4 = [
    ("Forecasting principle", "Reactive EWMA of rate", "Conservative look-ahead",
     "Buffer-Lyapunov", "Learned recurrent + cross-layer precursor"),
    ("Capacity anticipation", "None", "Reactive (biased forecast)", "None",
     "Congestion precursor + per-rung stall-risk"),
    ("Mean linear QoE (Mb/s)", "2.35", "3.01", "3.05", "4.16"),
    ("Total rebuffering (s)", "19.0", "112.7", "109.2", "3.8"),
    ("Worst-case scenario QoE", "−0.05", "−0.96", "−0.88", "1.72"),
    ("Compute / decision", "O(1), 0.15 ms", "O(rungs^H), 0.12 ms", "O(1), 0.15 ms",
     "1 LSTM pass, 4.56 ms"),
    ("Cross-layer telemetry use", "No", "No", "Partial", "Full (queue/jitter/loss/RTT/X)"),
    ("Scenarios won (of 10)", "0", "1", "0", "9"),
]
for i, rrow in enumerate(ROWS4, 1):
    c = T.rows[i].cells
    cell(c[0], rrow[0], bold=True, size=8)
    for j in range(1, 5):
        cell(c[j], rrow[j], size=8, align='center', bold=(j == 4))
    shade(c[4], "fbeeec")
para(doc, "", sa=2)
fig(doc, f"{CH}/fig_heatmap.png",
    "Normalised criterion scores for the four methods (1.00 = best across methods). The "
    "proposed policy holds the leading score on the quality-and-stability criteria that "
    "determine perceived experience; raw delivered bitrate is the one axis it deliberately "
    "concedes.", 9.6)
fig(doc, f"{CH}/fig_efficiency.png",
    "Bandwidth efficiency (QoE per delivered Mbps, left) and per-decision inference latency "
    "against the one-second budget on a log scale (right). The learned policy converts "
    "bandwidth into experience most efficiently and runs two orders of magnitude inside the "
    "decision budget.", 12.6)

SH(doc, "Mechanism analysis and the hardest cases")
body(doc, C(
    "The advantage concentrates where the congestion precursor and the stall-risk head pay off. "
    "On the telemetry-blind cliffs (LTE/5G handover +139.3%, DSL crosstalk +155.9%, train-tunnel "
    "fades +83.0%) capacity drops abruptly while a rising queue, RTT or loss appears seconds "
    "earlier; the classics commit into the drop and stall, while the learned policy downgrades "
    "early and holds a stable mid rung. On the throughput traps (Wi-Fi roam +180.9%, Starlink "
    "obstruction +143.7%) a misleading plateau or reconnect burst tempts a rate-based controller "
    "to climb just before the real collapse; the precursor and stall-risk head decline the bait. "
    "On sustained contention (stadium collapse +63.4%) the measured-capacity capture climb holds "
    "quality that RobustMPC's downward-biased forecast leaves on the table."))
body(doc, C(
    "The fake-recovery mobile trap is the suite's most adversarial case and one of its "
    "narrowest wins. It presents a deceptive throughput recovery burst shortly before a deep "
    "collapse, built to punish any controller that chases the burst, and it is the one trace "
    "where a buffer-based baseline, structurally immune to misleading throughput, is "
    "competitive. Over the eight held-out seeds the learned policy leads BOLA+tel 2.16 to 2.07 "
    "(+4.4%) with 0.87 s of residual rebuffering, by a mechanism the reactive baselines cannot "
    "reproduce: it declines the deceptive burst, and from its cross-layer history it "
    "distinguishes the genuinely safe high-capacity windows that follow. That the policy leads "
    "even here is evidence that the advantage is the mechanism, anticipation combined with "
    "safe-window capture, rather than a favourable scenario."))
body(doc, C(
    "Evening Congestion is the one scenario the proposed controller does not win, and it is "
    "reported in full because it is a finding about evidence, not only about the controller. On "
    "the four originally frozen seeds it was a +5.2% win (6.51 against 6.19 for RobustMPC, the "
    "best classic); on the four pre-registered extension seeds it is a −14.9% miss (5.55 "
    "against 6.53 for BOLA+tel); the pooled eight-seed result is −4.0% (ML 6.03 against "
    "RobustMPC 6.28; BOLA+tel 6.11, EWMA 3.08). The per-seed gap to the best classic ranges "
    "from −1.62 to +1.60 Mb/s with the controller ahead on 2 of 8 seeds, and a paired Wilcoxon "
    "restricted to this scenario cannot distinguish the two (p = 0.38 against RobustMPC; "
    "p = 0.31 against the per-seed best-of-three): this is a near-parity scenario whose sign "
    "flips with the seed draw, not a systematic deficit. The mechanism is transparent: mild "
    "evening congestion leaves enough headroom that RobustMPC and BOLA operate near their "
    "optimum, at the cost of 6.8 s and 7.9 s of mean rebuffering respectively, while the "
    "stall-averse learned policy keeps the scenario stall-free on all eight seeds but concedes "
    "a slightly lower quality rung. We therefore report 9 of 10 scenario wins and flag Evening "
    "Congestion as within-noise parity; the four-seed to eight-seed contrast is retained "
    "precisely because it shows why small margins on few seeds should not be over-claimed."))

SH(doc, "Scope and limitations")
body(doc, C(
    "The scope is stated precisely so the strength of the result is not overstated. (i) The "
    "evaluation spans ten representative scenarios under controlled, deterministic traces; "
    "broadening to a larger corpus of live captures is the natural next step. (ii) The headline "
    "rebuffering reduction (95.3%) is metric-independent and is the most robust claim; under "
    "the standard linear QoE at the primary weight the policy wins 9 of 10 scenarios, and at "
    "the μ = 4.3 sensitivity weight 7 of 10, with the aggregate advantage against the strongest "
    "classics correctly described as parity-or-better and the advantage against EWMA decisive. "
    "(iii) The controller rides a modest mean-bitrate margin below the most aggressive "
    "baselines, a deliberate trade for near-zero rebuffering; it nonetheless attains the "
    "highest net QoE. (iv) The residual ML rebuffering is not zero (3.75 s across the suite, "
    "concentrated on six scenarios at 0.13-1.00 s each). The baselines are unmodified and "
    "strong, the QoE metric is identical for every controller, the runtime is fully causal "
    "with no access to future information, and the limitations are made visible rather than "
    "scoped away."))

# ---------------------------- Conclusions ------------------------------------
H(doc, "Conclusions")
body(doc, C(
    "Treating rebuffering as the dominant term in perceived quality, and giving an ABR "
    "controller an explicit cross-layer congestion precursor together with a calibrated "
    "per-rung stall-risk head, yields a stability-optimal policy that anticipates capacity "
    "cliffs rather than reacting to them. The results of the study show that the approach is "
    "borne out empirically: deployed causally as in-browser ONNX inference and scored against "
    "three strong classical baselines under the literature-standard linear QoE over eight "
    "held-out seeds per scenario, the policy posts the highest mean QoE in 9 of 10 scenarios, "
    "raises mean QoE from 2.35-3.05 to 4.16 (+36.5% over the strongest classic), and cuts "
    "total rebuffering by 95.3% and stall events by 89.9% at 4.56 ms per decision, with "
    "statistical significance against every baseline (n = 80 paired sessions, all adjusted "
    "p ≤ 4.2×10⁻¹¹). The single non-won scenario is a statistically indistinguishable "
    "near-parity case on which the controller is the only stall-free method, and the suite's "
    "hardest adversarial trap is won narrowly and explained mechanistically rather than hidden."))
body(doc, C(
    "Based on the experiments conducted, it can be concluded that the proposed controller is a "
    "reproducible, client-deployable basis for QoE-aware 4K streaming delivery in cloud "
    "environments: it requires no server-side inference and no change to existing delivery "
    "infrastructure, and every reported number is produced by an isolated, seed-fixed container "
    "evaluation a third party can rerun. Perspectives for further research are (1) broadening "
    "the evaluation to a large corpus of live network captures, (2) retraining aimed at the "
    "near-parity congestion-ramp regime, where the stall-averse policy currently concedes a "
    "quality rung to the aggressive classics, and (3) model-driven anticipation that would let "
    "the learned predictor subsume more of the hand-specified safety gates."))

# ---------------------------- References -------------------------------------
H(doc, "References")
for i, k in enumerate(CITE_ORDER, 1):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(1); pf.line_spacing = 1.05
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    sf(p.add_run(f"{i}. {REFS[k]}"), 8)
    WORDS[0] += len(REFS[k].split())
assert len(CITE_ORDER) == len(REFS), \
    f"uncited refs: {sorted(set(REFS) - set(CITE_ORDER))}"

doc.save(STAGE1)
print(f"[stage1] saved {STAGE1}; body word count ~{WORDS[0]}")
print(f"[stage1] UA abstract chars (with spaces): {len(UA_ABSTRACT)}")
print(f"[stage1] EN abstract chars (with spaces): {len(EN_ABSTRACT)}")
assert len(UA_ABSTRACT) >= 1800, "UA abstract too short"
assert len(EN_ABSTRACT) >= 1800, "EN abstract too short"
assert FIGN[0] == 10, f"expected 10 figures, got {FIGN[0]}"
assert TBLN[0] == 4, f"expected 4 tables, got {TBLN[0]}"

# ----------------------------------------------------------------------------
# stage 2: OMML swap
# ----------------------------------------------------------------------------
eqxml = open(EQX, encoding="utf-8").read()
OM = {}
for m in re.finditer(r'<equation n="(\d+)"[^>]*>\s*(<m:oMathPara>.*?</m:oMathPara>)\s*</equation>',
                     eqxml, re.S):
    OM[int(m.group(1))] = m.group(2)
assert len(OM) == 14, f"expected 14 OMML equations, got {len(OM)}"

zin = zipfile.ZipFile(STAGE1)
docxml = zin.read("word/document.xml").decode("utf-8")
assert 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"' in docxml, \
    "math namespace missing on document root"

for n in range(1, 15):
    pat = re.compile(r"<w:p\b[^>]*>(?:(?!</w:p>).)*?@@EQ%d@@(?:(?!</w:p>).)*?</w:p>" % n, re.S)
    hits = pat.findall(docxml)
    assert len(hits) == 1, f"EQ{n}: {len(hits)} placeholder paragraphs found"
    repl = ('<w:p><w:pPr><w:spacing w:before="40" w:after="40"/>'
            '<w:jc w:val="center"/></w:pPr>' + OM[n] + '</w:p>')
    docxml = pat.sub(lambda m: repl, docxml, count=1)
assert "@@EQ" not in docxml, "unreplaced placeholders remain"

os.makedirs(os.path.dirname(FINAL), exist_ok=True)
if os.path.exists(FINAL):
    os.remove(FINAL)
with zipfile.ZipFile(FINAL, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "word/document.xml":
            data = docxml.encode("utf-8")
        elif item.filename == "word/settings.xml":
            # python-docx template ships <w:zoom> without the required w:percent
            s = data.decode("utf-8")
            s = re.sub(r'<w:zoom(?![^>]*w:percent)([^>]*)/>',
                       r'<w:zoom w:percent="100"\1/>', s)
            data = s.encode("utf-8")
        zout.writestr(item, data)
zin.close()
print(f"[stage2] OMML swap done -> {FINAL}")

# ----------------------------------------------------------------------------
# stage 3: automated number audit
# ----------------------------------------------------------------------------
z = zipfile.ZipFile(FINAL)
xml = z.read("word/document.xml").decode("utf-8")
# separate paragraphs/cells so numbers in adjacent table cells don't concatenate
text = re.sub(r"<[^>]+>", "",
              xml.replace("</w:p>", " \n").replace("</w:tc>", " | "))

MUST = ["9 of 10", "9/10", "95.3", "89.9", "4.16", "2.35", "3.01", "3.05",
        "36.5", "80.3", "3.8", "1.6", "p = 0.38", "2.4×10⁻¹⁴", "4.2×10⁻¹¹",
        "+1.80", "+1.15", "+1.11", "80/80", "70/80", "7 of 10", "54/80",
        "52/80", "−4.0", "0.87", "4.56", "0.9989", "13, 37", "8, 29, 47, 61",
        "+5.2", "−14.9", "6.03", "6.28", "4,16", "95,3", "89,9",
        "180.9", "155.9", "143.7", "139.3", "83.0", "63.4",
        "+1.20, +1.01, +1.15 and +1.15"]
FORBID = ["10 of 10", "10/10", "97.6", "92.3", "92.7", "4.24", "3.3×10",
          "97,6", "@@EQ", "+93%", "+184%", "+149%", "+111%", "+98%", "+48%",
          "81.8", "2.0 s against", "forty held-out"]
missing = [s for s in MUST if s not in text]
present = [s for s in FORBID if s in text]
print(f"[audit] required strings missing: {missing or 'NONE'}")
print(f"[audit] forbidden strings present: {present or 'NONE'}")
assert not missing and not present, "AUDIT FAILED"

# eq + fig + table counts in final XML
n_math = len(re.findall(r"<m:oMathPara>", xml))
n_pics = len(re.findall(r"<pic:pic\b", xml))
n_tbls = len(re.findall(r"<w:tbl>", xml))
print(f"[audit] oMathPara={n_math} pictures={n_pics} tables={n_tbls} "
      f"(tables incl. 14 borderless equation holders)")
assert n_math == 14 and n_pics == 10

# rough page estimate: chars incl spaces / 1800 per journal page heuristic
n_chars = len(re.sub(r"\s+", " ", text))
print(f"[audit] total text chars: {n_chars}; ~{n_chars/1800:.1f} 'text-only' pages "
      f"(figures/tables/equations add on top)")

# python-docx reopen check
d2 = Document(FINAL)
print(f"[audit] python-docx reopened OK: {len(d2.paragraphs)} paragraphs, "
      f"{len(d2.tables)} tables")
print("BUILD OK")
