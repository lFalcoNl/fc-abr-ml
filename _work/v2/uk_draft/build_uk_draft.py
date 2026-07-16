#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Builder for «Розгорнутий опис проєкту (чернетка)» -> Word .docx for the PhD supervisor.

Concatenates the two Ukrainian markdown sources in order (§1–9), adds a title block,
a live Word TOC field, embeds the two §3 methodology figures, and writes:

    scopus/report/Makohon_Rozgornutyi_opys_proektu_DRAFT_20260716.docx

Run:
    .venv-ml/bin/python3 _work/v2/uk_draft/build_uk_draft.py

Deterministic: same inputs -> same document body.

--------------------------------------------------------------------------------
HEADING-LEVEL NORMALISATION (the two sources are NOT consistent):
    part1.md :  '#'   = document title      -> dropped (title block replaces it)
                '##'  = §1–4                -> Heading 1
                '###' = §x.y                -> Heading 2
                '####'= §4.3.1              -> Heading 3
    part2.md :  '#'   = §5–9                -> Heading 1
                '##'  = §x.y                -> Heading 2
                '###' = §x.y.z              -> Heading 3
So §1…§9 all land on Heading 1 and the TOC field (\\o "1-3") is well-formed.

MERGE-SEAM EDITS (applied here, not in the sources, so the sources stay canonical):
    - part1 '# Розгорнутий опис проєкту (чернетка)'  -> dropped (title block)
    - part1 '**Частина 1: розділи 1–4** — …'          -> dropped (merged doc; TOC covers it)
    - part1 '*Кінець частини 1 … окремий документ.*'  -> dropped (merged doc)
--------------------------------------------------------------------------------
"""

import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "_work" / "v2" / "uk_draft"
FIGS = ROOT / "_work" / "v2" / "figs"
OUT = ROOT / "scopus" / "report" / "Makohon_Rozgornutyi_opys_proektu_DRAFT_20260716.docx"

BODY_PT = 11
TABLE_PT = 9.5
CODE_PT = 9
FIG_WIDTH_CM = 16.0

# ---------------------------------------------------------------- merge-seam filters
DROP_EXACT = {
    "# Розгорнутий опис проєкту (чернетка)",
}
DROP_PREFIX = (
    "**Частина 1: розділи 1–4**",
    "*Кінець частини 1",
)

# ---------------------------------------------------------------- inline markdown
CODE_RE = re.compile(r"`([^`]+)`")
# bold: **…**  |  italic: *…* but ONLY when the '*' is not glued to a word character.
# The italic guard matters: §3.9 is full of policy notation like "a* ← a* + 1" and
# "a*_prev", which a naive /\*(.+?)\*/ would mangle into italics.
INLINE_RE = re.compile(
    r"\*\*(?=\S)(.+?)(?<=\S)\*\*"          # group 1 = bold
    r"|(?<![\w*])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![\w*])"  # group 2 = italic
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
    """Light left rule for blockquote/callout paragraphs."""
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
    pf.line_spacing = 1.25
    pf.first_line_indent = Cm(1.25)
    pf.space_after = Pt(6)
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
        p.space_before = Pt(12 if lvl == 0 else 10)
        p.space_after = Pt(6)
        p.line_spacing = 1.15
        # make sure the outline level is present so TOC \o "1-3" collects it
        pPr = st._element.get_or_add_pPr()
        for tag in ("w:outlineLvl",):
            old = pPr.find(qn(tag))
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
    doc.add_paragraph().paragraph_format.space_after = Pt(36)

    plain(doc, "РОЗГОРНУТИЙ ОПИС ПРОЄКТУ (чернетка)", size=20, bold=True,
          align=WD_ALIGN_PARAGRAPH.CENTER, indent=0, space_after=14)

    plain(doc,
          "Адаптивне керування бітрейтом на основі машинного навчання "
          "для QoE-орієнтованого потокового передавання відео надвисокої "
          "чіткості 4K у хмарних середовищах",
          size=13, ital=True, align=WD_ALIGN_PARAGRAPH.CENTER, indent=0, space_after=30)

    plain(doc, "Макогон Павло", size=12, bold=True,
          align=WD_ALIGN_PARAGRAPH.CENTER, indent=0, space_after=2)
    plain(doc, "paulmakohon@icloud.com", size=11,
          align=WD_ALIGN_PARAGRAPH.CENTER, indent=0, space_after=16)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_after = Pt(4)
    add_runs(p, "**Дисертаційна тема:** «Моделі та методи розгортання "
                "інформаційних сервісів у хмарних середовищах»", size=11)

    plain(doc, "16.07.2026", size=11, align=WD_ALIGN_PARAGRAPH.CENTER,
          indent=0, space_after=30)

    # purpose-of-document note, boxed
    note = doc.add_paragraph()
    note.paragraph_format.first_line_indent = Cm(0)
    note.paragraph_format.left_indent = Cm(1.0)
    note.paragraph_format.right_indent = Cm(1.0)
    note.paragraph_format.space_after = Pt(4)
    note.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_runs(note, "**Призначення документа.**")

    body = doc.add_paragraph()
    body.paragraph_format.first_line_indent = Cm(0)
    body.paragraph_format.left_indent = Cm(1.0)
    body.paragraph_format.right_indent = Cm(1.0)
    body.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_runs(body,
             "Це **робоча чернетка** — детальний опис того, **що** і **як** було "
             "зроблено, підготовлений для наукового керівника з метою читання та "
             "коментування. Це **не стаття**: стаття подається окремо до «Вісника "
             "Хмельницького національного університету». На відміну від статті, тут "
             "навмисно збережено те, що до статті не входить, — механізми, негативні "
             "результати, відкати, межі методу й провенанс кожного числа.")
    left_border(note, cm=1.0)
    left_border(body, cm=1.0)
    body.paragraph_format.right_indent = Cm(1.0)


def build_toc(doc):
    doc.add_page_break()
    plain(doc, "Зміст", size=14, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
          indent=0, space_after=10)
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    add_field(p, ' TOC \\o "1-3" \\h \\z \\u ',
              "Оновіть поле (F9), щоб побачити зміст")


def add_figure(doc, path, caption):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    keep_with_next(p)
    p.add_run().add_picture(str(path), width=Cm(FIG_WIDTH_CM))

    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.CENTER
    c.paragraph_format.first_line_indent = Cm(0)
    c.paragraph_format.space_after = Pt(12)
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
    sp.paragraph_format.space_after = Pt(8)
    sp.paragraph_format.first_line_indent = Cm(0)
    return t


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_table_sep(line):
    return bool(re.match(r"^\|[\s:|-]+\|?\s*$", line)) and "-" in line


def render(doc, lines, level_shift, figure_hook=None):
    i, n = 0, len(lines)
    first_h1_seen = [False]

    while i < n:
        raw = lines[i]
        line = raw.rstrip()
        stripped = line.strip()

        if not stripped:
            i += 1
            continue
        if stripped in DROP_EXACT or stripped.startswith(DROP_PREFIX):
            i += 1
            continue
        if re.match(r"^-{3,}$", stripped):  # section rule -> H1 page breaks cover it
            i += 1
            continue

        # ---- heading
        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            lvl = len(m.group(1)) + level_shift
            title = m.group(2).strip()
            if lvl < 1:
                i += 1
                continue
            lvl = min(lvl, 3)
            if figure_hook:
                figure_hook(doc, title)
            p = doc.add_heading(title, level=lvl)
            if lvl == 1:
                p.paragraph_format.page_break_before = True
                first_h1_seen[0] = True
            i += 1
            continue

        # ---- table.  Note: formula (7) is a BLOCKQUOTE containing '|' characters,
        #      but it starts with '>', so it never reaches this branch.
        if stripped.startswith("|"):
            block = []
            while i < n and lines[i].strip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            rows = [split_row(b) for b in block if not is_table_sep(b)]
            if rows:
                add_table(doc, [rows[0], ["-"] * len(rows[0])] + rows[1:])
            continue

        # ---- blockquote (formulas + callouts).  Tested before tables in practice
        #      because formula (7) contains '|' but starts with '>'.
        mq = re.match(r"^(\s*)>\s?(.*)$", line)
        if mq:
            indent_extra = 0.6 if len(mq.group(1)) >= 2 else 0.0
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
                left_border(p, cm=0.75 + indent_extra)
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
        #      handed to Word auto-numbering, on purpose:
        #        * every 'List Number' paragraph in the stock template shares numId 5,
        #          so Word would run one counter 1..N across all nine sections;
        #        * per-list numId + startOverride would fix that but would then BREAK
        #          §9.3, where items 8–9 deliberately continue across an intervening
        #          paragraph and the prose references «пунктів 8–9»;
        #        * the source numbers are authoritative and cross-referenced in prose
        #          («Задача 1», «пункти 8–9»), so they must render verbatim.
        #      Hanging indent + tab stop make it look like a native Word list.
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

        # ---- indented continuation of a list item
        mi = re.match(r"^(\s{2,})(\S.*)$", line)
        if mi:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.left_indent = Cm(0.75)
            p.paragraph_format.space_after = Pt(4)
            add_runs(p, mi.group(2).strip())
            i += 1
            continue

        # ---- plain paragraph
        p = doc.add_paragraph()
        add_runs(p, stripped)
        i += 1

    return first_h1_seen[0]


# ---------------------------------------------------------------- figure placement
FIG1 = ("Рисунок 1. Замкнений контур керування: від посекундної міжрівневої "
        "телеметрії плеєра через конструктор ознак і п'ятиголову модель LSTM "
        "до каузального шару безпеки, запиту сегмента з хмари/CDN і зворотного "
        "зв'язку, що замикає систему.")
FIG2 = ("Рисунок 2. Блок-схема ухвалення рішення: порядок виконання воріт "
        "каузального шару безпеки — від навченої цілі (0,80·π + 0,20·Q) через "
        "вето за ризиком зупинки й підйом за виміряною пропускною здатністю "
        "до обмеження надлишкових зобов'язань як останнього слова.")


def make_figure_hook():
    """§3.1 names 'рис. 1' and 'рис. 2' explicitly -> that is the natural anchor.
    Emit both figures at the END of §3.1, i.e. just before the §3.2 heading."""
    done = {"v": False}

    def hook(doc, title):
        if done["v"]:
            return
        if title.startswith("3.2."):
            add_figure(doc, FIGS / "fig_architecture_v2.png", FIG1)
            add_figure(doc, FIGS / "fig_flowchart_v2.png", FIG2)
            done["v"] = True

    return hook, done


# ---------------------------------------------------------------- main
def main():
    p1 = (SRC / "part1.md").read_text(encoding="utf-8").split("\n")
    p2 = (SRC / "part2.md").read_text(encoding="utf-8").split("\n")

    doc = Document()
    fix_stock_template_defects(doc)
    build_styles(doc)
    build_page(doc)
    build_titleblock(doc)
    build_toc(doc)

    hook, done = make_figure_hook()
    render(doc, p1, level_shift=-1, figure_hook=hook)   # part1: ## -> H1
    render(doc, p2, level_shift=0)                       # part2: #  -> H1

    if not done["v"]:
        raise SystemExit("FATAL: §3 figure anchor (heading '3.2.') not found")

    doc.core_properties.title = "Розгорнутий опис проєкту (чернетка)"
    doc.core_properties.author = "Макогон Павло"
    doc.core_properties.subject = (
        "Адаптивне керування бітрейтом на основі машинного навчання для "
        "QoE-орієнтованого потокового передавання відео 4K у хмарних середовищах"
    )
    doc.core_properties.language = "uk-UA"

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT))
    print(f"WROTE {OUT}")


if __name__ == "__main__":
    main()
