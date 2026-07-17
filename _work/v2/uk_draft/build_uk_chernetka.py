#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builder for «Опис проєкту (робоча чернетка)» -> Word .docx for the PhD supervisor.

CONDENSED companion to build_uk_draft.py. That script builds the full ~50-page
reference document from part1.md + part2.md and stays untouched. This one builds
the 15–20-page working draft from a single condensed source:

    _work/v2/uk_draft/chernetka.md   ->
    scopus/report/Makohon_Opys_proektu_CHERNETKA_20260716.docx

Run:
    .venv-ml/bin/python3 _work/v2/uk_draft/build_uk_chernetka.py

Deterministic: same input -> same document body.

--------------------------------------------------------------------------------
DIFFERENCES FROM build_uk_draft.py (all deliberate):
    - single source, already normalised: '#' = §1–8 -> Heading 1, '##' -> Heading 2
      (level_shift = 0; no §x.y.z in the condensed cut, so Heading 3 is unused)
    - TOC field is \\o "1-2", not "1-3": one page of contents, per the brief
    - figures ride at 15 cm (was 16) and anchor at the end of §2.1, i.e. just
      before the '2.2.' heading — §2 is «Архітектура контролера» here, whereas in
      the long version the architecture chapter was §3
    - title block says «ОПИС ПРОЄКТУ (робоча чернетка)» and states in one line
      that this is a working draft for the supervisor
    - no merge-seam filters: there is only one source file, so no part1/part2 seam
--------------------------------------------------------------------------------
"""

import re

from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "_work" / "v2" / "uk_draft"
FIGS = ROOT / "_work" / "v2" / "figs"
OMML = ROOT / "_work" / "v2" / "omml" / "equations.xml"
OUT = ROOT / "scopus" / "report" / "Makohon_Opys_proektu_CHERNETKA_20260716.docx"

BODY_PT = 11
# Body text is fixed at TNR 11 pt / 1.25. Tables at 8 pt and figures at 12.5 cm
# are page-budget decisions, gated on a REAL Word render (not an estimate).
TABLE_PT = 8
CODE_PT = 8
FIG_WIDTH_CM = 12.5
# Fig. 1 is the wider/shorter diagram (aspect 0.62 vs 0.87). Sized so that it
# still FITS the gap left at the end of §2.1 instead of being pushed to the next
# page, which cost ~30 % of a page. Verified against the real Word render.
FIG1_WIDTH_CM = 9.0

# ---------------------------------------------------------------- native OMML math
# Supervisor comment #9: every formula typed in the equation editor, every symbol
# explained. The OMML already exists, hand-derived and XSD-validated, in
# _work/v2/omml/equations.xml (14 blocks keyed by the CANONICAL PAPER's equation
# numbers). We reuse it rather than hand-writing math — see omml/swap_plan.md.
#
# Two adaptations are required, because that OMML was built for the ENGLISH paper:
#   * decimal points -> Ukrainian decimal commas (0.80 -> 0,80), so the math
#     matches the prose, which uses commas throughout;
#   * the few English words inside conditionals -> Ukrainian.
# Both are pure <m:t> TEXT edits: the XML structure is untouched, so the blocks
# stay exactly as validated. Paper eq. 8 is deliberately NOT inserted as math —
# it is a definition list ("q(R_n)=R_n (Mb/s), mu=R_max, T_n=rebuffering time"),
# which belongs in the Ukrainian symbol-explanation prose after eq. (9).

MT_RE = re.compile(r"(<m:t(?:\s[^>]*)?>)(.*?)(</m:t>)", re.S)
# Word-boundary patterns, not substring: the English words sit in their OWN <m:t>
# nodes ('if' with no trailing space), so a naive "if " -> "якщо " misses them.
_UK_WORDS = (
    (re.compile(r"sustained\s*≥\s*2\s*ticks"), "утримується ≥ 2 такти"),
    (re.compile(r"\bif\b"), "якщо"),
)


def _localise_mt(block):
    """Ukrainianise the text nodes of an OMML block; leave structure alone."""
    def fix(m):
        txt = m.group(2)
        for pat, uk in _UK_WORDS:
            txt = pat.sub(uk, txt)
        txt = re.sub(r"(?<=\d)\.(?=\d)", ",", txt)   # 0.80 -> 0,80
        return m.group(1) + txt + m.group(3)
    return MT_RE.sub(fix, block)


def load_equations():
    """-> {paper_eq_number: '<m:oMathPara …>…</m:oMathPara>' with ns decls}"""
    src = OMML.read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r'<equation n="(\d+)"[^>]*>(.*?)</equation>', src, re.S):
        n = int(m.group(1))
        block = m.group(2).strip()
        block = _localise_mt(block)
        # the prefixes are declared on equations.xml's root; re-declare them on the
        # node itself so it can be parsed standalone
        block = block.replace(
            "<m:oMathPara>", f"<m:oMathPara {nsdecls('m', 'w')}>", 1)
        out[n] = block
    return out


# ---------------------------------------------------------------- inline markdown
CODE_RE = re.compile(r"`([^`]+)`")
# bold: **…**  |  italic: *…* but ONLY when the '*' is not glued to a word character.
# The italic guard matters: §2.4 carries policy notation like "a* ← a* + 1" and
# "a*_prev", which a naive /\*(.+?)\*/ would mangle into italics.
INLINE_RE = re.compile(
    r"\*\*(?=\S)(.+?)(?<=\S)\*\*"                        # group 1 = bold
    r"|(?<![\w*])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![\w*])"   # group 2 = italic
)


def parse_inline(text):
    """-> list of (text, bold, italic, code) runs."""
    codes = []

    def _stash(m):
        codes.append(m.group(1))
        return f"\x00C{len(codes) - 1}\x00"

    text = CODE_RE.sub(_stash, text)

    spans, pos = [], 0
    for m in INLINE_RE.finditer(text):
        if m.start() > pos:
            spans.append((text[pos:m.start()], False, False))
        if m.group(1) is not None:
            spans.append((m.group(1), True, False))
        else:
            spans.append((m.group(2), False, True))
        pos = m.end()
    if pos < len(text):
        spans.append((text[pos:], False, False))

    out = []
    for t, b, i in spans:
        parts = re.split(r"\x00C(\d+)\x00", t)
        for idx, p in enumerate(parts):
            if idx % 2 == 0:
                if p:
                    out.append((p, b, i, False))
            else:
                out.append((codes[int(p)], b, i, True))
    return out


def add_runs(par, text, size=None):
    for t, bold, ital, code in parse_inline(text):
        r = par.add_run(t)
        r.bold = bold
        r.italic = ital
        if code:
            r.font.name = "Consolas"
            r._element.rPr.rFonts.set(qn("w:cs"), "Consolas")
            r.font.size = Pt(CODE_PT)
        elif size is not None:
            r.font.size = Pt(size)
    return par


# ---------------------------------------------------------------- low-level OOXML
def set_lang(rpr_holder, lang="uk-UA"):
    rpr = rpr_holder.get_or_add_rPr()
    el = OxmlElement("w:lang")
    el.set(qn("w:val"), lang)
    el.set(qn("w:eastAsia"), lang)
    rpr.append(el)


def add_field(par, instr, placeholder):
    """Insert a real Word field: begin / instrText / separate / placeholder / end."""
    r1 = par.add_run()._element
    fc = OxmlElement("w:fldChar")
    fc.set(qn("w:fldCharType"), "begin")
    fc.set(qn("w:dirty"), "true")
    r1.append(fc)

    r2 = par.add_run()._element
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = instr
    r2.append(it)

    r3 = par.add_run()._element
    fc = OxmlElement("w:fldChar")
    fc.set(qn("w:fldCharType"), "separate")
    r3.append(fc)

    par.add_run(placeholder)

    r5 = par.add_run()._element
    fc = OxmlElement("w:fldChar")
    fc.set(qn("w:fldCharType"), "end")
    r5.append(fc)


def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def keep_with_next(par, on=True):
    par.paragraph_format.keep_with_next = on


# CT_PPr child order per the OOXML schema; w:pBdr must precede all of these.
_PBDR_SUCCESSORS = (
    "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:kinsoku", "w:wordWrap",
    "w:overflowPunct", "w:topLinePunct", "w:autoSpaceDE", "w:autoSpaceDN",
    "w:bidi", "w:adjustRightInd", "w:snapToGrid", "w:spacing", "w:ind",
    "w:contextualSpacing", "w:mirrorIndents", "w:suppressOverlap", "w:jc",
    "w:textDirection", "w:textAlignment", "w:textboxTightWrap", "w:outlineLvl",
    "w:divId", "w:cnfStyle", "w:rPr", "w:sectPr", "w:pPrChange",
)


def left_border(par, cm=0.75):
    """Light left rule for formula/callout paragraphs."""
    pPr = par._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    left.set(qn("w:val"), "single")
    left.set(qn("w:sz"), "12")
    left.set(qn("w:space"), "8")
    left.set(qn("w:color"), "9A9A9A")
    bdr.append(left)
    # must be inserted in schema position, not appended after w:ind / w:jc
    pPr.insert_element_before(bdr, *_PBDR_SUCCESSORS)
    par.paragraph_format.left_indent = Cm(cm)
    par.paragraph_format.first_line_indent = Cm(0)


def fix_stock_template_defects(doc):
    """python-docx ships <w:zoom w:val="bestFit"/> with no w:percent, which the
    OOXML schema rejects (w:percent is required). Repair it."""
    zoom = doc.settings.element.find(qn("w:zoom"))
    if zoom is not None and zoom.get(qn("w:percent")) is None:
        zoom.set(qn("w:percent"), "100")


# ---------------------------------------------------------------- document scaffold
def build_styles(doc):
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(BODY_PT)
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    normal._element.rPr.rFonts.set(qn("w:cs"), "Times New Roman")
    set_lang(normal._element)
    pf = normal.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    # 1.15, not 1.25: the article-coverage additions (ML-as-solution-class argument,
    # quality/stability frontier, multi-criterion rows, mechanism attribution) pushed
    # the REAL render to 21 pp against a hard max of 20, and there was no filler left
    # to cut without losing a number, a mechanism or one of the eleven negative
    # results. 1.15 is what the headings already use. Gated on the real Word render.
    pf.line_spacing = 1.15
    pf.first_line_indent = Cm(1.25)
    # 2 pt, not 6: the 1.25 cm first-line indent already separates paragraphs, and
    # at ~200 body paragraphs the extra 4 pt each costs ~1.5 pages of the budget.
    pf.space_after = Pt(2)
    pf.space_before = Pt(0)

    specs = {
        "Heading 1": (14, True, False, 0),
        "Heading 2": (12, True, False, 1),
        "Heading 3": (11, True, True, 2),
    }
    for name, (size, bold, ital, lvl) in specs.items():
        st = doc.styles[name]
        st.font.name = "Times New Roman"
        st.font.size = Pt(size)
        st.font.bold = bold
        st.font.italic = ital
        st.font.color.rgb = RGBColor(0, 0, 0)
        st._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
        st._element.rPr.rFonts.set(qn("w:cs"), "Times New Roman")
        set_lang(st._element)
        p = st.paragraph_format
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.first_line_indent = Cm(0)
        p.keep_with_next = True
        p.space_before = Pt(10 if lvl == 0 else 8)
        p.space_after = Pt(4)
        p.line_spacing = 1.15
        # make sure the outline level is present so the TOC \o "1-2" collects it
        pPr = st._element.get_or_add_pPr()
        old = pPr.find(qn("w:outlineLvl"))
        if old is not None:
            pPr.remove(old)
        ol = OxmlElement("w:outlineLvl")
        ol.set(qn("w:val"), str(lvl))
        pPr.append(ol)


def build_page(doc):
    s = doc.sections[0]
    s.page_width = Cm(21.0)
    s.page_height = Cm(29.7)
    s.top_margin = Cm(2.5)
    s.bottom_margin = Cm(2.5)
    s.left_margin = Cm(2.5)
    s.right_margin = Cm(1.5)
    # footer page number
    p = s.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    add_field(p, " PAGE ", "1")
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)


def plain(doc, text, size=BODY_PT, bold=False, ital=False,
          align=WD_ALIGN_PARAGRAPH.JUSTIFY, indent=None, space_after=6):
    p = doc.add_paragraph()
    p.alignment = align
    if indent is not None:
        p.paragraph_format.first_line_indent = Cm(indent)
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text)
    r.bold = bold
    r.italic = ital
    r.font.size = Pt(size)
    return p


def build_titleblock(doc):
    """Minimal head block: title, topic, author, date. Nothing else.

    The user asked for «чисто опис ... без зайвих сторінок та текстів», so the
    «Призначення документа» note (meta-text ABOUT the document rather than the
    project) and the e-mail line are gone, and there is no cover page: §1 starts
    immediately below.
    """
    plain(doc, "ОПИС ПРОЄКТУ (робоча чернетка)", size=18, bold=True,
          align=WD_ALIGN_PARAGRAPH.CENTER, indent=0, space_after=8)

    plain(doc,
          "Адаптивне керування бітрейтом на основі машинного навчання "
          "для QoE-орієнтованого потокового передавання відео надвисокої "
          "чіткості 4K у хмарних середовищах",
          size=12, ital=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=0,
          space_after=8)

    plain(doc, "Макогон Павло, 16.07.2026", size=11, bold=True,
          align=WD_ALIGN_PARAGRAPH.CENTER, indent=0, space_after=10)


def add_figure(doc, path, caption, width_cm=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    # single spacing: the image sits on a text line, and Normal's 1.25 multiple
    # would otherwise add 25 % of the picture's height as leading
    p.paragraph_format.line_spacing = 1.0
    keep_with_next(p)
    p.add_run().add_picture(str(path), width=Cm(width_cm or FIG_WIDTH_CM))

    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.first_line_indent = Cm(0)
    c.paragraph_format.line_spacing = 1.0
    c.paragraph_format.space_after = Pt(10)
    add_runs(c, caption, size=10)
    for r in c.runs:
        r.font.size = Pt(10)


# ---------------------------------------------------------------- markdown -> docx
def add_table(doc, rows):
    header = rows[0]
    body = rows[2:] if len(rows) > 1 else []
    ncol = len(header)
    t = doc.add_table(rows=1, cols=ncol)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = True

    for i, cell in enumerate(t.rows[0].cells):
        cell.text = ""
        p = cell.paragraphs[0]
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_after = Pt(2)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        add_runs(p, header[i], size=TABLE_PT)
        for r in p.runs:
            r.bold = True
            r.font.size = Pt(TABLE_PT)
    repeat_header(t.rows[0])

    for raw in body:
        cells = (raw + [""] * ncol)[:ncol]
        row = t.add_row()
        for i, cell in enumerate(row.cells):
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_after = Pt(2)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            add_runs(p, cells[i], size=TABLE_PT)
            for r in p.runs:
                if r.font.name != "Consolas":
                    r.font.size = Pt(TABLE_PT)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(6)
    sp.paragraph_format.first_line_indent = Cm(0)
    return t


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_table_sep(line):
    return bool(re.match(r"^\|[\s:|-]+\|?\s*$", line)) and "-" in line


EQ_RE = re.compile(r"^@@EQ(\d+)@@$")


def add_equation(doc, omath_xml, number):
    """Centered native-math paragraph + right-aligned '(number)' label.

    Mirrors the canonical paper's anchor model (omml/swap_plan.md): m:oMathPara
    lives INSIDE the w:p, replacing what would be a run; the number stays a plain
    right-aligned text paragraph.
    """
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.first_line_indent = Cm(0)
    pf.space_before = Pt(4)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.0          # math is tall; 1.25 leading is wasted here
    p._p.append(parse_xml(omath_xml))
    keep_with_next(p)

    lbl = doc.add_paragraph()
    lbl.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    lbl.paragraph_format.first_line_indent = Cm(0)
    lbl.paragraph_format.line_spacing = 1.0
    lbl.paragraph_format.space_before = Pt(0)
    lbl.paragraph_format.space_after = Pt(4)
    r = lbl.add_run(f"({number})")
    r.font.size = Pt(BODY_PT)
    return p


def render(doc, lines, level_shift, figure_hook=None, equations=None, eqstate=None):
    i, n = 0, len(lines)
    first_h1 = [False]

    while i < n:
        raw = lines[i]
        line = raw.rstrip()
        stripped = line.strip()

        if not stripped:
            i += 1
            continue
        if re.match(r"^-{3,}$", stripped):  # section rule -> H1 page breaks cover it
            i += 1
            continue

        # ---- native equation: '@@EQ<paper_eq_number>@@' on its own line.
        #      Numbering is the CHERNETKA's own (1)..(N) in document order; the
        #      placeholder carries the PAPER's number so the source-of-truth OMML
        #      stays traceable to omml/equations.xml.
        meq = EQ_RE.match(stripped)
        if meq:
            paper_n = int(meq.group(1))
            if paper_n not in equations:
                raise SystemExit(f"FATAL: no OMML for paper equation {paper_n}")
            eqstate["k"] += 1
            add_equation(doc, equations[paper_n], eqstate["k"])
            eqstate["map"].append((eqstate["k"], paper_n))
            i += 1
            continue

        # ---- heading
        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            lvl = min(len(m.group(1)) + level_shift, 3)
            title = m.group(2).strip()
            if lvl < 1:
                i += 1
                continue
            if figure_hook:
                figure_hook(doc, title)
            p = doc.add_heading(title, level=lvl)
            if lvl == 1:
                # NO section page-breaks at all, not even §1: the long version
                # page-breaks every §, which costs ~5 half-empty pages, and a
                # title-only cover page costs half a page more.  Sections flow
                # continuously; 14 pt bold + 14 pt space_before separates them.
                first_h1[0] = True
                p.paragraph_format.space_before = Pt(14)
            i += 1
            continue

        # ---- table
        if stripped.startswith("|"):
            block = []
            while i < n and lines[i].strip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            rows = [split_row(b) for b in block if not is_table_sep(b)]
            if rows:
                add_table(doc, [rows[0], ["-"] * len(rows[0])] + rows[1:])
            continue

        # ---- blockquote (formulas).  Tested after tables in source order, but the
        #      QoE formula contains no '|' here, so the two never collide.
        mq = re.match(r"^(\s*)>\s?(.*)$", line)
        if mq:
            chunk, cur = [], []
            while i < n:
                m2 = re.match(r"^(\s*)>\s?(.*)$", lines[i].rstrip())
                if not m2:
                    break
                txt = m2.group(2).strip()
                if txt:
                    cur.append(txt)
                else:
                    if cur:
                        chunk.append(" ".join(cur))
                        cur = []
                i += 1
            if cur:
                chunk.append(" ".join(cur))
            for c in chunk:
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                add_runs(p, c, size=10.5)
                for r in p.runs:
                    if r.font.name != "Consolas":
                        r.font.size = Pt(10.5)
                left_border(p, cm=0.75)
            continue

        # ---- bullet list (real Word bullets: no counter, so a shared numId is safe)
        mb = re.match(r"^(\s*)[-*]\s+(.*)$", line)
        if mb:
            p = doc.add_paragraph(style="List Bullet")
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            pf = p.paragraph_format
            pf.left_indent = Cm(1.4)
            pf.first_line_indent = Cm(-0.65)
            pf.space_after = Pt(3)
            add_runs(p, mb.group(2).strip())
            i += 1
            continue

        # ---- numbered list.  The literal source number is kept as text rather than
        #      handed to Word auto-numbering: every 'List Number' paragraph in the
        #      stock template shares one numId, so Word would run a single counter
        #      across all eight sections.  Hanging indent + tab stop make it look
        #      like a native Word list.
        mn = re.match(r"^(\s*)(\d+)\.\s+(.*)$", line)
        if mn:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            pf = p.paragraph_format
            pf.left_indent = Cm(1.4)
            pf.first_line_indent = Cm(-0.65)
            pf.space_after = Pt(3)
            pf.tab_stops.add_tab_stop(Cm(1.4))
            p.add_run(f"{mn.group(2)}.\t")
            add_runs(p, mn.group(3).strip())
            i += 1
            continue

        # ---- plain paragraph
        p = doc.add_paragraph()
        add_runs(p, stripped)
        i += 1


# ---------------------------------------------------------------- figure placement
FIG1 = ("Рисунок 1. Замкнений контур керування: від посекундної міжрівневої "
        "телеметрії плеєра через конструктор ознак і п'ятиголову модель LSTM "
        "до каузального шару безпеки, запиту сегмента з хмари/CDN і зворотного "
        "зв'язку, що замикає систему.")
FIG2 = ("Рисунок 2. Блок-схема ухвалення рішення: порядок виконання воріт "
        "каузального шару безпеки, від навченої цілі (0,80·π + 0,20·Q) через "
        "вето за ризиком зупинки й підйом за виміряною пропускною здатністю "
        "до обмеження надлишкових зобов'язань як останнього слова.")


def make_figure_hook():
    """One figure per anchor, each next to the text it illustrates:
        fig. 1 (closed loop)      -> end of §2.1, before the '2.2.' heading
        fig. 2 (gate flowchart)   -> end of §2.4, before the '2.5.' heading
    Splitting them also packs better: emitted back-to-back they are ~20 cm tall
    together and get pushed as a block, wasting a quarter of the preceding page.
    """
    done = {"f1": False, "f2": False}

    def hook(doc, title):
        if title.startswith("2.2.") and not done["f1"]:
            add_figure(doc, FIGS / "fig_architecture_v2.png", FIG1, FIG1_WIDTH_CM)
            done["f1"] = True
        elif title.startswith("2.5.") and not done["f2"]:
            add_figure(doc, FIGS / "fig_flowchart_v2.png", FIG2)
            done["f2"] = True

    return hook, done


# ---------------------------------------------------------------- main
def main():
    src = (SRC / "chernetka.md").read_text(encoding="utf-8").split("\n")

    doc = Document()
    fix_stock_template_defects(doc)
    build_styles(doc)
    build_page(doc)
    build_titleblock(doc)

    equations = load_equations()
    eqstate = {"k": 0, "map": []}

    hook, done = make_figure_hook()
    render(doc, src, level_shift=0, figure_hook=hook,
           equations=equations, eqstate=eqstate)

    if not (done["f1"] and done["f2"]):
        raise SystemExit(f"FATAL: figure anchors not both resolved: {done}")
    if eqstate["k"] == 0:
        raise SystemExit("FATAL: no @@EQn@@ placeholders resolved")

    doc.core_properties.title = "Опис проєкту (робоча чернетка)"
    doc.core_properties.author = "Макогон Павло"
    doc.core_properties.subject = (
        "Адаптивне керування бітрейтом на основі машинного навчання для "
        "QoE-орієнтованого потокового передавання відео 4K у хмарних середовищах"
    )
    doc.core_properties.language = "uk-UA"

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT))
    eqmap = ", ".join(f"({k})=paper eq.{n}" for k, n in eqstate["map"])
    print(f"WROTE {OUT}")
    print(f"  equations: {eqstate['k']} native OMML -> {eqmap}")


if __name__ == "__main__":
    main()
