#!/usr/bin/env python3
"""Build paper_uk/stattia_fcabr_uk_final.docx with pandoc in a compact journal layout: A4, Times New Roman 12 pt,
single spacing, 20 mm margins, 1 cm first-line indent, tables 10 pt (9 pt when 5+ columns) fitted to the text
width, figures centred with the caption below, table captions above. Formulas are Word equations (pandoc OMML)."""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt

HERE = Path(__file__).resolve().parent
SRC = HERE / "stattia_fcabr_uk_final.md"
OUT = HERE / "stattia_fcabr_uk_final.docx"
FONT = "Times New Roman"
TEXT_W = 9638  # twips: 170 mm
REF_PT = 10  # font size of the two reference lists


def style_font(st, size, bold=None, font=FONT):
    st.font.name = font
    st.font.size = Pt(size)
    rpr = st.element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = rpr.makeelement(qn("w:rFonts"), {})
        rpr.append(fonts)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        fonts.attrib.pop(qn(a), None)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(a), font)
    if bold is not None:
        st.font.bold = bold
    st.font.italic = False
    try:
        st.font.color.rgb = None
    except Exception:
        pass
    col = rpr.find(qn("w:color"))
    if col is not None:
        rpr.remove(col)


def make_reference(path: Path) -> None:
    ref = subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"], check=True,
                         capture_output=True).stdout
    path.write_bytes(ref)
    doc = Document(str(path))
    J, C, L = WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT
    for st in doc.styles:
        if st.type != 1:  # paragraph styles only
            continue
        name = st.name
        pf = st.paragraph_format
        pf.line_spacing = 1.0
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        if name.startswith("Heading"):
            style_font(st, 12, bold=True)
            pf.space_before = Pt(4)
            pf.space_after = Pt(2)
            pf.keep_with_next = True
            pf.alignment = C if name in ("Heading 1", "Heading 2") else L
            if name in ("Heading 1", "Heading 2"):
                pf.first_line_indent = Mm(0)
            if name == "Heading 3":
                pf.first_line_indent = Mm(12.5)
        elif name in ("Image Caption", "Caption"):
            style_font(st, 11)
            pf.alignment = C
            pf.first_line_indent = Mm(0)
            pf.space_after = Pt(4)
            pf.keep_together = True  # a caption never splits across pages
        elif name == "Table Caption":
            style_font(st, 11)
            pf.alignment = L
            pf.space_before = Pt(6)
            pf.space_after = Pt(2)
            pf.keep_with_next = True
        elif name == "Captioned Figure":
            style_font(st, 12)
            pf.alignment = C
            pf.first_line_indent = Mm(0)
            pf.space_before = Pt(4)
            pf.keep_with_next = True
        elif name == "Compact":  # list items; table cells get their size in fit_table
            style_font(st, 12)
            pf.alignment = J
        elif name == "Source Code":
            style_font(st, 9, font="Courier New")
            pf.alignment = L
        else:
            style_font(st, 12)
        if name in ("Body Text", "First Paragraph", "Normal"):
            pf.first_line_indent = Mm(12.5)
            pf.alignment = J
    for st in doc.styles:
        if st.type == 2 and st.name == "Verbatim Char":
            style_font(st, 9, font="Courier New")
    for sec in doc.sections:
        sec.page_width, sec.page_height = Mm(210), Mm(297)
        sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Mm(20)
    doc.save(str(path))


def col_widths(t, size):
    """Automatic table layout: every column gets at least its longest word; the rest of the text width goes,
    step by step, to the column where it removes the most wrapped lines per twip."""
    pad = 140  # twips: cell margins and border
    body, head = size * 20 * 0.53, size * 20 * 0.62  # mean glyph width, regular and bold
    rows = [[c.text for c in r.cells] for r in t.rows]
    ncol = len(rows[0])
    tw = [[(head if i == 0 else body) * len(c) for c in r] for i, r in enumerate(rows)]
    mins = [max((head if i == 0 else body) * len(w) for i, r in enumerate(rows) for w in (r[j].split(" ") or [""])) + pad
            for j in range(ncol)]
    nats = [max(max(r[j] for r in tw) + pad, mins[j]) for j in range(ncol)]
    if sum(mins) >= TEXT_W:
        return [int(TEXT_W * m / sum(mins)) for m in mins]
    if sum(nats) <= TEXT_W:
        return [int(TEXT_W * x / sum(nats)) for x in nats]

    def lines(ws):
        return sum(max(-(-r[j] // (ws[j] - pad)) for j in range(ncol)) for r in tw)

    ws = list(mins)
    while True:
        left = TEXT_W - sum(ws)
        base, best = lines(ws), None
        for j in range(ncol):
            for inc in range(40, int(min(left, nats[j] - ws[j])) + 1, 40):
                gain = base - lines(ws[:j] + [ws[j] + inc] + ws[j + 1:])
                if gain > 0:
                    if best is None or gain / inc > best[0]:
                        best = (gain / inc, j, inc)
                    break
        if best is None:
            break
        ws[best[1]] += best[2]
    left = TEXT_W - sum(ws)
    need = [max(x - w, 1) for x, w in zip(nats, ws)]
    return [int(w + left * d / sum(need)) for w, d in zip(ws, need)]


def fit_table(t, size):
    tblpr = t._tbl.tblPr
    for tag in ("w:tblW", "w:tblLayout", "w:jc", "w:tblCellMar"):
        for old in tblpr.findall(qn(tag)):
            tblpr.remove(old)
    tblpr.append(tblpr.makeelement(qn("w:tblW"), {qn("w:w"): str(TEXT_W), qn("w:type"): "dxa"}))
    tblpr.append(tblpr.makeelement(qn("w:tblLayout"), {qn("w:type"): "fixed"}))
    mar = OxmlElement("w:tblCellMar")
    for side in ("left", "right"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:w"), "40")
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblpr.append(mar)
    borders = tblpr.find(qn("w:tblBorders"))
    if borders is not None:
        tblpr.remove(borders)
    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), "000000")
        borders.append(e)
    tblpr.append(borders)
    widths = col_widths(t, size)
    heads = [c.text for c in t.rows[0].cells]
    if "Допуск" in heads:  # Table 9: «час запуску, с» on one line, «кількість зупинок, шт.» on two
        widths = [1320, 1565, 774, 970, 1270, 970, 1270, 1494]
    elif "h, симулятор" in heads:  # Table 7: «частка часу зупинок» on two lines
        widths = [377, 1305, 1013, 815, 1111, 1643, 815, 962, 1593]
    grid = t._tbl.find(qn("w:tblGrid"))
    for gc, wv in zip(grid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(wv))
    for ri, row in enumerate(t.rows):
        trpr = row._tr.get_or_add_trPr()
        trpr.append(OxmlElement("w:cantSplit"))
        if ri == 0:
            trpr.append(OxmlElement("w:tblHeader"))
        for j, tc in enumerate(row._tr.findall(qn("w:tc"))):
            tcpr = tc.get_or_add_tcPr()
            for old in tcpr.findall(qn("w:tcW")):
                tcpr.remove(old)
            tcpr.insert(0, tcpr.makeelement(qn("w:tcW"), {qn("w:w"): str(widths[j]), qn("w:type"): "dxa"}))
            for old in tcpr.findall(qn("w:tcBorders")):
                tcpr.remove(old)
        for cell in row.cells:
            for p in cell.paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.keep_with_next = ri < len(t.rows) - 1  # Word keeps the table on one page
                p.paragraph_format.first_line_indent = Mm(0)
                for r in p.runs:
                    r.font.size = Pt(size)
                    r.font.name = FONT
                    if ri == 0:
                        r.font.bold = True
            for mr in cell._tc.iter(qn("m:r")):  # formulas in a cell take the size of the cell text (Word)
                rpr = OxmlElement("w:rPr")
                fonts = OxmlElement("w:rFonts")
                fonts.set(qn("w:ascii"), "Cambria Math")
                fonts.set(qn("w:hAnsi"), "Cambria Math")
                rpr.append(fonts)
                for tag in ("w:sz", "w:szCs"):
                    e = OxmlElement(tag)
                    e.set(qn("w:val"), str(size * 2))
                    rpr.append(e)
                mr.find(qn("m:t")).addprevious(rpr)


def bars_for_libreoffice(body) -> None:
    """|x| as plain bar glyphs, for the PDF copy only: LibreOffice draws the closing bar of a |..| delimiter (m:d)
    as ")" or as logical or, and round brackets one line high as near-vertical strokes. Round brackets around
    fractions and sums stay native. The delivered .docx keeps the native Word delimiters."""
    for d in body.findall(".//" + qn("m:d")):
        dpr = d.find(qn("m:dPr"))
        beg = dpr.find(qn("m:begChr")) if dpr is not None else None
        val = beg.get(qn("m:val")) if beg is not None else "("
        if val not in ("|", "[", "("):
            continue
        flat = val == "("  # round brackets one line high: LibreOffice draws the scalable ones as straight strokes
        if flat and any(d.find(".//" + qn(t)) is not None for t in ("m:f", "m:nary", "m:limLow", "m:limUpp")):
            continue
        end = dpr.find(qn("m:endChr")) if dpr is not None else None
        chars = (val, end.get(qn("m:val")) if end is not None else (")" if flat else val))
        parent, idx = d.getparent(), d.getparent().index(d)
        parts = []
        for e in d.findall(qn("m:e")):
            parts.extend(list(e))
        bars = []
        for ch in chars:
            r = OxmlElement("m:r")
            rpr = OxmlElement("m:rPr")
            if flat:  # a normal-text "(" is printed as "\\("; an upright math run gives a plain bracket
                sty = OxmlElement("m:sty"); sty.set(qn("m:val"), "p"); rpr.append(sty)
            else:
                rpr.append(OxmlElement("m:nor"))
            r.append(rpr)
            t = OxmlElement("m:t")
            t.text = ch
            r.append(t)
            bars.append(r)
        parent.remove(d)
        for k, el in enumerate([bars[0]] + parts + [bars[1]]):
            parent.insert(idx + k, el)


def upright_names_for_libreoffice(body) -> None:
    """Multi-letter upright names (QoE, RTT, max, start) as one normal-text run, for the PDF copy only: LibreOffice
    draws every one-letter run with m:sty=p as an italic variable. The delivered .docx stays as pandoc wrote it."""
    def plain(r):
        rpr = r.find(qn("m:rPr"))
        if rpr is None or len(rpr) != 1 or rpr[0].tag != qn("m:sty") or rpr[0].get(qn("m:val")) != "p":
            return False
        t = r.find(qn("m:t"))
        return t is not None and bool(t.text) and t.text.isalpha()

    for r in list(body.iter(qn("m:r"))):
        if r.getparent() is None or not plain(r):
            continue
        t = r.find(qn("m:t"))
        nxt = r.getnext()
        while nxt is not None and nxt.tag == qn("m:r") and plain(nxt):
            t.text += nxt.find(qn("m:t")).text
            nxt.getparent().remove(nxt)
            nxt = r.getnext()
        r.find(qn("m:rPr")).insert(0, OxmlElement("m:nor"))


def decimals_for_libreoffice(body) -> None:
    """A decimal number (digits, comma, digits in three runs) as one normal-text run, for the PDF copy only:
    LibreOffice sets the comma as a separator with a gap before it."""
    def text(r):
        t = r.find(qn("m:t")) if r is not None and r.tag == qn("m:r") else None
        return t.text if t is not None and t.text else ""

    for r in list(body.iter(qn("m:r"))):
        if r.getparent() is None or not text(r).isdigit():
            continue
        c = r.getnext()
        f = c.getnext() if c is not None else None
        if text(c) != "," or not text(f).isdigit():
            continue
        r.find(qn("m:t")).text = text(r) + "," + text(f)
        c.getparent().remove(c)
        f.getparent().remove(f)
        rpr = r.find(qn("m:rPr"))
        if rpr is None:
            rpr = OxmlElement("m:rPr")
            r.insert(0, rpr)
        rpr.insert(0, OxmlElement("m:nor"))


def operators_for_libreoffice(body) -> None:
    """«+», «>» and «⋅» as normal-text runs, for the PDF copy only: the substitute math font of LibreOffice draws
    them heavier than the other signs."""
    for r in body.iter(qn("m:r")):
        t = r.find(qn("m:t"))
        if t is None or t.text not in ("+", ">", "\u22c5"):
            continue
        rpr = r.find(qn("m:rPr"))
        if rpr is None:
            rpr = OxmlElement("m:rPr")
            r.insert(0, rpr)
        if rpr.find(qn("m:nor")) is None:
            rpr.insert(0, OxmlElement("m:nor"))


def spaces_for_libreoffice(body) -> None:
    """Math spaces «\\qquad» (U+2001) and «\\ » (U+2005) as no-break spaces in normal-text runs, for the PDF copy only:
    LibreOffice drops them. The thin space U+2009 stays as it is."""
    for r in body.iter(qn("m:r")):
        t = r.find(qn("m:t"))
        if t is None or not t.text or t.text.strip("\u2001\u2005") != "":
            continue
        t.text = t.text.replace("\u2001", "\u00a0\u00a0").replace("\u2005", "\u00a0")
        rpr = r.find(qn("m:rPr"))
        if rpr is None:
            rpr = OxmlElement("m:rPr")
            r.insert(0, rpr)
        if rpr.find(qn("m:nor")) is None:
            rpr.insert(0, OxmlElement("m:nor"))


def make_pdf() -> None:
    """PDF via LibreOffice from a temporary copy of the .docx with the |x| workaround applied."""
    pdf = OUT.with_suffix(".pdf")
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / OUT.name
        d2 = Document(str(OUT))
        bars_for_libreoffice(d2.element.body)
        upright_names_for_libreoffice(d2.element.body)
        decimals_for_libreoffice(d2.element.body)
        operators_for_libreoffice(d2.element.body)
        spaces_for_libreoffice(d2.element.body)
        for t in d2.element.body.iter(qn("w:t")):  # no line break inside a numeric range, PDF copy only
            if t.text and "–" in t.text:
                t.text = re.sub(r"(?<=\d)–(?=\d)", "–⁠", t.text)
        d2.save(str(src))
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, str(src)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        shutil.move(str(Path(tmp) / pdf.name), str(pdf))
    print("wrote", pdf)


def number_formulas(doc, nums) -> None:
    """Each display formula goes into a borderless one-row table: the Word equation in the middle cell (centred on the text column),
    its number «(n)» in the right cell at the right margin, outside the equation object."""
    paras = [p for p in doc.paragraphs if p._p.findall(qn("m:oMathPara"))]
    assert len(paras) == len(nums), (len(paras), len(nums))
    w_num = 567  # twips: 10 mm
    widths = (w_num, TEXT_W - 2 * w_num, w_num)  # an empty left cell keeps the formula on the centre of the column
    for p, n in zip(paras, nums):
        t = doc.add_table(rows=1, cols=3)
        tbl = t._tbl
        p._p.addprevious(tbl)
        prev = tbl.getprevious()  # the lead-in line stays on the page of its formula
        if prev is not None and prev.tag == qn("w:p"):
            ppr = prev.get_or_add_pPr()
            ppr.insert(1 if ppr.find(qn("w:pStyle")) is not None else 0, OxmlElement("w:keepNext"))
        tpr = tbl.tblPr
        for tag in ("w:tblStyle", "w:tblBorders", "w:tblLayout", "w:tblW", "w:tblCellMar", "w:tblLook"):
            for e in tpr.findall(qn(tag)):
                tpr.remove(e)
        tw = OxmlElement("w:tblW"); tw.set(qn("w:w"), str(TEXT_W)); tw.set(qn("w:type"), "dxa"); tpr.append(tw)
        lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tpr.append(lay)
        mar = OxmlElement("w:tblCellMar")
        for side in ("left", "right"):
            e = OxmlElement(f"w:{side}"); e.set(qn("w:w"), "0"); e.set(qn("w:type"), "dxa"); mar.append(e)
        tpr.append(mar)
        nob = OxmlElement("w:tblBorders")  # explicit: Word must not take the rule of the default table style
        for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
            e = OxmlElement(f"w:{side}"); e.set(qn("w:val"), "nil"); nob.append(e)
        lay.addprevious(nob)
        look = OxmlElement("w:tblLook"); look.set(qn("w:val"), "0000"); look.set(qn("w:firstRow"), "0")
        look.set(qn("w:lastRow"), "0"); look.set(qn("w:firstColumn"), "0"); look.set(qn("w:lastColumn"), "0")
        look.set(qn("w:noHBand"), "0"); look.set(qn("w:noVBand"), "0"); tpr.append(look)
        for cell, w in zip(t.rows[0].cells, widths):
            cell.width = w * 635  # EMU
            tcpr = cell._tc.get_or_add_tcPr()
            va = OxmlElement("w:vAlign"); va.set(qn("w:val"), "center"); tcpr.append(va)
        for gc, w in zip(tbl.tblGrid.findall(qn("w:gridCol")), widths):
            gc.set(qn("w:w"), str(w))
        pad, left, right = t.rows[0].cells
        e = pad.paragraphs[0]
        e.style = p.style
        e.paragraph_format.first_line_indent = Mm(0)
        e.paragraph_format.space_before = e.paragraph_format.space_after = Pt(0)
        left._tc.remove(left.paragraphs[0]._p)
        left._tc.append(p._p)
        q = right.paragraphs[0]
        q.style = p.style
        q.add_run(f"({n})")
        q.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        q.paragraph_format.first_line_indent = Mm(0)
        q.paragraph_format.space_before = q.paragraph_format.space_after = Pt(0)
        # the formula row stays whole and on the page of the «де …» paragraph that follows it (Word)
        trpr = t.rows[0]._tr.get_or_add_trPr()
        if trpr.find(qn("w:cantSplit")) is None:
            trpr.append(OxmlElement("w:cantSplit"))
        for cell in (pad, left, right):
            for cp in cell.paragraphs:
                cp.paragraph_format.keep_with_next = True


def aligned_to_eqarr(body) -> int:
    """pandoc writes \\begin{aligned} as a two-column matrix (m:m), which Word sets with a column gap before «=».
    Each such matrix of a display formula becomes an equation array (m:eqArr): one m:e per line, the lines aligned
    at the first sign of the right-hand column (m:aln). Returns the number of converted formulas."""
    n = 0
    for mm in list(body.iter(qn("m:m"))):
        rows = mm.findall(qn("m:mr"))
        if not rows or any(len(r.findall(qn("m:e"))) != 2 for r in rows):
            continue
        if not any(a.tag == qn("m:oMathPara") for a in mm.iterancestors()):
            continue
        arr = OxmlElement("m:eqArr")
        for r in rows:
            lhs, rhs = r.findall(qn("m:e"))
            e = OxmlElement("m:e")
            first = rhs[0] if len(rhs) else None
            if first is not None and first.tag == qn("m:r"):
                rpr = first.find(qn("m:rPr"))
                if rpr is None:
                    rpr = OxmlElement("m:rPr")
                    first.insert(0, rpr)
                rpr.append(OxmlElement("m:aln"))  # schema order: m:sty, then m:aln
            for child in list(lhs) + list(rhs):
                e.append(child)
            arr.append(e)
        mm.addprevious(arr)
        mm.getparent().remove(mm)
        n += 1
    return n


NOBREAK_MAX = 28  # characters of formula text


def no_break_inline_math(body) -> int:
    """Word may break a line inside an inline formula after «=». Every short inline formula (not a display one,
    up to NOBREAK_MAX characters of text) is wrapped in m:box with m:noBreak, which forbids a break inside it.
    Long formulas stay breakable so that justified lines get no holes. Returns the number of wrapped formulas."""
    n = 0
    for om in list(body.iter(qn("m:oMath"))):
        if om.getparent().tag == qn("m:oMathPara") or len(om) == 0:
            continue
        text = "".join(t.text or "" for t in om.iter(qn("m:t")))
        if not text.strip() or len(text) > NOBREAK_MAX:
            continue
        box = OxmlElement("m:box")
        bpr = OxmlElement("m:boxPr")
        nb = OxmlElement("m:noBreak")
        nb.set(qn("m:val"), "1")
        bpr.append(nb)
        box.append(bpr)
        e = OxmlElement("m:e")
        for child in list(om):
            e.append(child)
        box.append(e)
        om.append(box)
        n += 1
    return n


AUTHOR = "П. Макогон"
TITLE = ("Керування бітовою швидкістю відео на основі зважених за ризиком сценаріїв імовірнісного прогнозу: "
         "перевірка в браузері за наперед зафіксованим протоколом")
APP_XML = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
           '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" '
           'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"/>')


def _neutral_styles(st: str, doc: str) -> tuple[str, str]:
    """Give the styles of the pandoc build the names a document typed in Word has: the used custom styles get
    built-in or plain Ukrainian names, and the unused pandoc-only styles (code tokens, abstract, author, ...) are
    removed. Formatting definitions are kept unchanged."""
    blocks = {}
    for m in re.finditer(r'<w:style [^>]*w:styleId="([^"]+)"[^>]*>.*?</w:style>', st, re.S):
        blocks[m.group(1)] = m.group(0)
    used = set(re.findall(r'w:(?:pStyle|rStyle|tblStyle) w:val="([^"]+)"', doc))
    rename = {"FirstParagraph": ("BodyTextFirstIndent", "Body Text First Indent"),
              "Compact": ("NoSpacing", "No Spacing"),
              "ImageCaption": ("Caption", "caption"),
              "TableCaption": ("TableTitle", "Назва таблиці"),
              "CaptionedFigure": ("FigureParagraph", "Рисунок"),
              "Table": ("TableGrid", "Table Grid")}
    keep_builtin = {"Normal", "BodyText", "Title", "Subtitle", "BlockText", "FootnoteText", "DefaultParagraphFont",
                    "FootnoteReference", "Hyperlink", "TOCHeading"} | {f"Heading{i}" for i in range(1, 10)}
    drop = [sid for sid in blocks if sid not in rename and sid not in keep_builtin and sid not in used]
    drop += ["Caption", "Figure"]  # replaced by the renamed caption and figure styles
    for sid in set(drop):
        if sid in blocks and sid not in used:
            st = st.replace(blocks[sid], "")
    for old, (new, name) in rename.items():
        if old not in blocks:
            continue
        blk = blocks[old]
        nb = blk.replace(f'w:styleId="{old}"', f'w:styleId="{new}"')
        nb = re.sub(r'<w:name w:val="[^"]+"/>', f'<w:name w:val="{name}"/>', nb, count=1)
        nb = nb.replace(' w:customStyle="1"', "") if name[0].isascii() else nb
        st = st.replace(blk, nb)
        doc = doc.replace(f'w:val="{old}"', f'w:val="{new}"')
    for old, (new, _n) in rename.items():  # references between styles
        st = re.sub(rf'(<w:(?:basedOn|next|link) w:val=")({old})(")', rf"\g<1>{new}\g<3>", st)
    # styles that pointed to removed ones
    if 'w:styleId="Caption"' not in st:
        st = st.replace('<w:basedOn w:val="Caption"/>', '<w:basedOn w:val="Normal"/>')
    else:  # the renamed figure caption must not be based on itself
        st = re.sub(r'(<w:style [^>]*w:styleId="Caption"[^>]*>(?:(?!</w:style>).)*?)<w:basedOn w:val="Caption"/>',
                    r'\1<w:basedOn w:val="Normal"/>', st, flags=re.S)
    for gone in ("BodyTextChar", "VerbatimChar"):
        if f'w:styleId="{gone}"' not in st:
            st = st.replace(f'<w:link w:val="{gone}"/>', "")
            st = st.replace(f'<w:basedOn w:val="{gone}"/>', '<w:basedOn w:val="DefaultParagraphFont"/>')
    for gone in ("Figure",):
        if f'w:styleId="{gone}"' not in st:
            st = st.replace(f'<w:basedOn w:val="{gone}"/>', '<w:basedOn w:val="Normal"/>')
    return st, doc


def clean_package(path: Path) -> dict:
    """Remove build leftovers from the .docx package: zero-width spaces that pandoc puts into n-ary formulas, the
    stale template statistics in docProps/app.xml, the empty comments and custom-properties parts, the automatic
    heading bookmarks, file names in the pictures' alternative text, pandoc style names and media names."""
    import zipfile
    tmp = path.with_suffix(".tmp.docx")
    stats = {"zwsp": 0, "dropped": [], "bookmarks": 0, "pictures": 0}
    with zipfile.ZipFile(path) as zin:
        infos = zin.infolist()
        data = {i.filename: zin.read(i.filename) for i in infos}
    drop = set()
    if "word/comments.xml" in data and "<w:comment " not in data["word/comments.xml"].decode("utf-8"):
        drop.add("word/comments.xml")
    if "docProps/custom.xml" in data and "<property" not in data["docProps/custom.xml"].decode("utf-8"):
        drop.add("docProps/custom.xml")
    doc = data["word/document.xml"].decode("utf-8")
    st = data["word/styles.xml"].decode("utf-8")
    stats["zwsp"] = doc.count("\u200b") + doc.count("\ufeff")
    doc = doc.replace("\u200b", "").replace("\ufeff", "")
    stats["bookmarks"] = len(re.findall(r"<w:bookmarkStart\b", doc))
    doc = re.sub(r"<w:bookmark(?:Start|End)\b[^>]*/>", "", doc)
    n = [0]

    def alt(m):
        n[0] += 1
        return f'<wp:docPr id="{m.group(1)}" name="Рисунок {n[0]}" descr="Рисунок {n[0]}"/>'
    doc = re.sub(r'<wp:docPr\b[^>]*?\bid="(\d+)"[^>]*/>', alt, doc)
    k = [0]

    def alt2(m):
        k[0] += 1
        return f'<pic:cNvPr id="{m.group(1)}" name="Рисунок {k[0]}" descr="Рисунок {k[0]}"/>'
    doc = re.sub(r'<pic:cNvPr\b[^>]*?\bid="(\d+)"[^>]*/>', alt2, doc)
    stats["pictures"] = n[0]
    st, doc = _neutral_styles(st, doc)
    rels = data["word/_rels/document.xml.rels"].decode("utf-8")
    media = sorted({m for m in re.findall(r'Target="(media/[^"]+)"', rels)},
                   key=lambda t: doc.find(re.search(rf'Id="([^"]+)"[^>]*Target="{re.escape(t)}"', rels).group(1)))
    newname = {}
    for i, t in enumerate(media, 1):
        ext = t.rsplit(".", 1)[-1]
        newname["word/" + t] = f"word/media/image{i}.{ext}"
        rels = rels.replace(f'Target="{t}"', f'Target="media/image{i}.{ext}"')
    for d in drop:
        part = d.split("/", 1)[1]
        rels = re.sub(r'<Relationship\b[^>]*Target="' + re.escape(part) + r'"[^>]*/>', "", rels)
    data["word/document.xml"] = doc.encode("utf-8")
    data["word/styles.xml"] = st.encode("utf-8")
    data["word/_rels/document.xml.rels"] = rels.encode("utf-8")
    data["docProps/app.xml"] = APP_XML.encode("utf-8")
    for name in ("[Content_Types].xml", "_rels/.rels"):
        t = data[name].decode("utf-8")
        for d in drop:
            t = re.sub(r'<(?:Override|Relationship)\b[^>]*"/?' + re.escape(d) + r'"[^>]*/>', "", t)
        data[name] = t.encode("utf-8")
    for f in ("word/footnotes.xml", "word/numbering.xml"):
        if f in data:
            t = data[f].decode("utf-8").replace("\u200b", "")
            data[f] = t.encode("utf-8")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for i in infos:
            if i.filename in drop:
                stats["dropped"].append(i.filename)
                continue
            zout.writestr(newname.get(i.filename, i.filename), data[i.filename])
    tmp.replace(path)
    return stats

def main() -> None:
    with tempfile.TemporaryDirectory() as td:
        ref = Path(td) / "ref.docx"
        make_reference(ref)
        clean = Path(td) / "src_clean.md"
        s = SRC.read_text(encoding="utf-8")
        s = re.sub(r"^<!--.*?-->\s*\n", "", s, flags=re.M)
        s = re.sub(r'^title: .*\n', "", s, count=1, flags=re.M)  # the title is the first heading, not a Title block
        # non-breaking space: thousands groups, number + unit, «табл./рис./п./пп.» + number
        s = re.sub(r"(\d) (?=\d{3}(?!\d))", "\\1\u00a0", s)
        s = re.sub(r"(\d) (?=(?:с|мс|кбіт/с|Мбіт/с|кбіт|МБ|дБ|р\.|рр\.|бала|ум\. од\.)(?![\w/]))", "\\1\u00a0", s)
        s = re.sub(r"(\d\$) (?=(?:с|кбіт/с|балів|бала|бали|записів|фрагментів)(?![\w/]))", "\\1\u00a0", s)  # the same after a formula
        s = s.replace("ум. од.", "ум.\u00a0од.")
        s = re.sub(r"\b(табл\.|рис\.|пп?\.) (?=\d)", "\\1\u00a0", s)
        s = re.sub(r"(?<!\$)\$ – ", lambda m: "\\text{\u00a0–}$ ", s)  # the dash after an inline formula stays on its line
        # the formula number leaves the equation object: it is set at the right margin by number_formulas()
        # (a two-line formula in \begin{aligned} carries its commas inside the environment)
        eq_nums = re.findall(r"(?:,|\\end\{aligned\})\s*\\qquad \((\d+)\)\$\$", s)
        s = re.sub(r"(,|\\end\{aligned\})\s*\\qquad \((\d+)\)\$\$", r"\1$$", s)
        clean.write_text(s, encoding="utf-8")
        subprocess.run(
            ["pandoc", str(clean), "-o", str(OUT), f"--reference-doc={ref}", f"--resource-path={HERE}",
             "-f", "markdown+pipe_tables+implicit_figures"],
            check=True,
            cwd=HERE,
        )
    doc = Document(str(OUT))
    for sec in doc.sections:
        sec.page_width, sec.page_height = Mm(210), Mm(297)
        sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Mm(20)
    for p in doc.paragraphs:  # one style for all steps of a numbered list
        if p.style.name == "Normal" and p._p.find(qn("w:pPr")) is not None and p._p.pPr.find(qn("w:numPr")) is not None:
            p.style = doc.styles["Compact"]
    for t in doc.tables:
        if t.rows and t.rows[0].cells and any(c.text.strip() for c in t.rows[0].cells):
            fit_table(t, 9 if len(t.columns) >= 5 else 10)
        else:  # pandoc wraps a figure in a one-cell table in some versions
            pass
    for t in doc.tables:  # a gap between a table and the text after it
        nxt = t._tbl.getnext()
        if nxt is not None and nxt.tag == qn("w:p"):
            ppr = nxt.get_or_add_pPr()
            sp = ppr.find(qn("w:spacing"))
            if sp is None:
                sp = OxmlElement("w:spacing")
                ppr.append(sp)
            sp.set(qn("w:before"), "80")
    for p in list(doc.paragraphs):  # «Таблиця N» on its own line on the right, the title bold and centred below it
        m = re.match(r"Таблиця (\d+) – ", p.text) if p.style.name == "Table Caption" else None
        if not m:
            continue
        first = p.runs[0]
        assert first.text.startswith(m.group(0)), first.text
        first.text = first.text[len(m.group(0)):]
        mm = re.search(r" \((?!\d+\))", first.text)  # the explanation in brackets stays in regular weight
        cut = mm.start() if mm else -1
        if cut > 0:
            new = OxmlElement("w:r")
            rpr = first._r.find(qn("w:rPr"))
            if rpr is not None:
                new.append(rpr.__deepcopy__({}))
            t = OxmlElement("w:t")
            t.set(qn("xml:space"), "preserve")
            t.text = first.text[cut:]
            new.append(t)
            first._r.addnext(new)
            first.text = first.text[:cut]
        first.bold = True
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        num = p.insert_paragraph_before(f"Таблиця {m.group(1)}", style=p.style)
        num.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        num.paragraph_format.space_before = Pt(4)
        num.paragraph_format.space_after = Pt(0)
        num.paragraph_format.keep_with_next = True
    in_refs = False  # the two reference lists are set in 10 pt
    for p in doc.paragraphs:
        is_item = p._p.pPr is not None and p._p.pPr.find(qn("w:numPr")) is not None
        if p.style.name.startswith("Heading"):
            in_refs = p.text.strip() in ("Список використаних джерел", "References")
        elif in_refs and not is_item and p.text.strip():  # the English block after the list is body text
            in_refs = False
            p.paragraph_format.space_before = Pt(12)  # it has no heading: a gap after the reference list
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.first_line_indent = Mm(0)  # centred like the Ukrainian title on p. 1
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif in_refs:
            for r in p.runs:
                r.font.size = Pt(REF_PT)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            ppr = p._p.get_or_add_pPr()  # the list number takes the size of the paragraph mark
            mark = ppr.find(qn("w:rPr"))
            if mark is None:
                mark = OxmlElement("w:rPr")
                ppr.append(mark)
            sz = OxmlElement("w:sz")
            sz.set(qn("w:val"), str(REF_PT * 2))
            mark.append(sz)
    body = doc.element.body
    n_eq = len(body.findall(".//" + qn("m:oMath")))
    for p in doc.paragraphs:
        if p._p.findall(qn("m:oMathPara")):  # display formulas: centred, no indent, small gaps
            p.paragraph_format.first_line_indent = Mm(0)
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
        elif p.style.name == "Source Code":
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Mm(0)
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            for r in p.runs:
                r.font.size = Pt(8)
        elif p.style.name in ("Body Text", "First Paragraph") and (
                "\n" in p.text or p.text.startswith("Lviv Polytechnic National University")):  # affiliation block
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.left_indent = Mm(12.5)
            p.paragraph_format.first_line_indent = Mm(0)
            p.paragraph_format.keep_with_next = True  # the affiliation stays on the page of the abstract
        elif p.text.startswith("де ") and p.style.name in ("Body Text", "First Paragraph"):
            p.paragraph_format.first_line_indent = Mm(0)
    for p in doc.paragraphs:  # a lead-in ending in «:» stays on the page of the numbered list it introduces
        nxt = p._p.getnext()
        if (p.style.name in ("Body Text", "First Paragraph") and p.text.rstrip().endswith(":")
                and nxt is not None and nxt.tag == qn("w:p") and nxt.pPr is not None
                and nxt.pPr.find(qn("w:numPr")) is not None):
            p.paragraph_format.keep_with_next = True
    number_formulas(doc, eq_nums)
    n_arr = aligned_to_eqarr(body)
    n_box = no_break_inline_math(body)
    cp = doc.core_properties
    cp.author, cp.title, cp.last_modified_by, cp.language = AUTHOR, TITLE, AUTHOR, "uk-UA"
    cp.comments = cp.keywords = cp.subject = cp.category = ""
    doc.save(str(OUT))
    print("cleaned package:", clean_package(OUT))
    assert OUT.stat().st_size > 500_000, OUT.stat().st_size
    print("wrote", OUT, "| equations (m:oMath):", n_eq, "| tables:", len(doc.tables),
          "| inline formulas with m:noBreak:", n_box, "| m:eqArr:", n_arr)
    make_pdf()


if __name__ == "__main__":
    main()
