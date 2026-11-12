#!/usr/bin/env python3
"""Build the version for «Вчені записки ТНУ імені В.І. Вернадського. Серія: Технічні науки»
(ISSN 2663-5941 / 2663-595X): stattia_fcabr_n6_issn2663594126.docx and .pdf (LibreOffice).

Layout from the journal's rules page https://www.tech.vernadskyjournals.in.ua/rules, known from search summaries only
(the site is outside the session's allowed network domains; no template or article PDF was opened): A4; margins
25 mm left, 20 mm elsewhere; all text, abstracts and the reference list Times New Roman 14 pt, 1.5 line spacing;
tables, formulas and figure captions 12 pt; 12-20 pages. Paragraph indent (12.5 mm), the look of the title block,
run-in bold headings and single spacing inside tables/captions are our choice. Formulas are Word equations.
In the PDF, LibreOffice substitutes Liberation Serif for Times New Roman (same metrics).

Usage: python3 build_n6_issn2663594126.py"""

from __future__ import annotations

import re
import subprocess
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent.parent  # paper_uk: figures/ live there
SRC = HERE / "stattia_fcabr_n6_issn2663594126.md"
OUT = HERE / "stattia_fcabr_n6_issn2663594126.docx"
PDF = HERE / "stattia_fcabr_n6_issn2663594126.pdf"
FONT = "Times New Roman"
TEXT_W = 9354  # twips: 210 - 25 - 20 = 165 mm
REF_PT = 14  # reference list: same size as the text
BODY_PT, SMALL_PT, SPACING, INDENT = 14, 12, 1.5, 12.5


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
        pf.line_spacing = SPACING
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        if name in ("Image Caption", "Caption"):
            style_font(st, SMALL_PT)
            pf.alignment = C
            pf.line_spacing = 1.0
            pf.space_after = Pt(6)
        elif name == "Table Caption":
            style_font(st, SMALL_PT)
            pf.alignment = L
            pf.line_spacing = 1.0
            pf.space_before = Pt(6)
            pf.space_after = Pt(2)
            pf.keep_with_next = True
        elif name == "Captioned Figure":
            style_font(st, SMALL_PT)
            pf.alignment = C
            pf.line_spacing = 1.0
            pf.space_before = Pt(6)
            pf.keep_with_next = True
        elif name == "Compact":  # table cells get their size in fit_table
            style_font(st, SMALL_PT)
            pf.line_spacing = 1.0
            pf.alignment = J
        else:
            style_font(st, BODY_PT)
        if name in ("Body Text", "First Paragraph", "Normal"):
            pf.first_line_indent = Mm(INDENT)
            pf.alignment = J
    for sec in doc.sections:
        set_page(sec)
    doc.save(str(path))


def set_page(sec) -> None:
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.left_margin = Mm(25)
    sec.top_margin = sec.right_margin = sec.bottom_margin = Mm(20)


def col_widths(t, size):
    """Automatic table layout: every column gets at least its longest word; the rest of the text width goes,
    step by step, to the column where it removes the most wrapped lines per twip."""
    pad = 140  # twips: cell margins and border
    body, head = size * 20 * 0.53, size * 20 * 0.62  # mean glyph width, regular and bold
    rows = [[c.text for c in r.cells] for r in t.rows]
    ncol = len(rows[0])
    tw = [[(head if i == 0 else body) * len(c) for c in r] for i, r in enumerate(rows)]
    mins = [max((head if i == 0 else body) * len(w) for i, r in enumerate(rows) for w in (r[j].split() or [""])) + pad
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
                p.paragraph_format.first_line_indent = Mm(0)
                for r in p.runs:
                    r.font.size = Pt(size)
                    r.font.name = FONT
                    if ri == 0:
                        r.font.bold = True


def main() -> None:
    with tempfile.TemporaryDirectory() as td:
        ref = Path(td) / "ref.docx"
        make_reference(ref)
        clean = Path(td) / "src_clean.md"
        s = SRC.read_text(encoding="utf-8")
        s = re.sub(r"^<!--.*?-->\s*\n", "", s, flags=re.M)
        s = re.sub(r'^title: .*\n', "", s, count=1, flags=re.M)  # the title is the first heading, not a Title block
        clean.write_text(s, encoding="utf-8")
        subprocess.run(
            ["pandoc", str(clean), "-o", str(OUT), f"--reference-doc={ref}", f"--resource-path={PAPER}",
             "-f", "markdown+pipe_tables+implicit_figures"],
            check=True,
            cwd=PAPER,
        )
    doc = Document(str(OUT))
    for sec in doc.sections:
        set_page(sec)
    for t in doc.tables:
        if t.rows and t.rows[0].cells and any(c.text.strip() for c in t.rows[0].cells):
            fit_table(t, SMALL_PT)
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
            sp.set(qn("w:before"), "120")
    C, L, J = WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.JUSTIFY
    # title block etc.: (alignment, first-line indent mm, space before pt, space after pt, keep with next)
    block = {"VZ UDC": (L, 0, 0, 6, False), "VZ Author": (L, 0, 0, 6, False), "VZ Title": (C, 0, 6, 6, False),
             "VZ Abstract": (J, INDENT, 0, 0, False), "VZ Sub": (J, INDENT, 6, 0, True),
             "VZ RefHead": (J, INDENT, 12, 0, True), "VZ AuthorEn": (J, INDENT, 12, 0, False),
             "VZ Dates": (L, 0, 12, 0, False)}
    for p in doc.paragraphs:
        cfg = block.get(p.style.name)
        if cfg is None:
            continue
        al, ind, sb, sa, keep = cfg
        pf = p.paragraph_format
        pf.alignment, pf.first_line_indent = al, Mm(ind)
        pf.space_before, pf.space_after, pf.line_spacing = Pt(sb), Pt(sa), SPACING
        pf.keep_with_next = keep
        for r in p.runs:
            r.font.name, r.font.size = FONT, Pt(BODY_PT)
            if p.style.name == "VZ Abstract":
                r.font.italic = True
    for p in doc.paragraphs:
        if p.style.name == "VZ Ref":
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.first_line_indent = Mm(INDENT)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = SPACING
            p.paragraph_format.widow_control = False
            for r in p.runs:
                r.font.size = Pt(REF_PT)
            ppr = p._p.get_or_add_pPr()  # the list number takes the size of the paragraph mark
            mark = ppr.find(qn("w:rPr"))
            if mark is None:
                mark = OxmlElement("w:rPr")
                ppr.append(mark)
            sz = OxmlElement("w:sz")
            sz.set(qn("w:val"), str(REF_PT * 2))
            mark.append(sz)
    number_equations(doc)
    body = doc.element.body
    n_eq = len(body.findall(".//" + qn("m:oMath")))
    for p in doc.paragraphs:
        if p._p.findall(qn("m:oMathPara")):  # display formulas: centred, no indent, small gaps
            p.paragraph_format.first_line_indent = Mm(0)
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.0
        elif p.style.name == "Source Code":
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Mm(0)
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            for r in p.runs:
                r.font.size = Pt(8)
        elif "\n" in p.text and p.style.name in ("Body Text", "First Paragraph"):  # affiliation with a line break
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        elif p.text.startswith("де ") and p.style.name in ("Body Text", "First Paragraph"):
            p.paragraph_format.first_line_indent = Mm(0)
    fix_abs_bars(doc)
    normalize_order(doc)
    doc.save(str(OUT))
    assert OUT.stat().st_size > 100_000, OUT.stat().st_size
    print("wrote", OUT, "| equations (m:oMath):", n_eq, "| tables:", len(doc.tables))
    render_pdf()


# Child order of property elements in the WordprocessingML schema (ECMA-376). python-docx appends and pandoc
# emits some children out of this order, and add_table() leaves a second w:tcW; Word may then report
# "unreadable content". normalize_order() drops duplicates (keeps the last) and sorts children stably.
SCHEMA_ORDER = {
    "pPr": "pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs "
           "suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi "
           "adjustRightInd snapToGrid spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection "
           "textAlignment textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange",
    "tblPr": "tblStyle tblpPr tblOverlap bidiVisual tblStyleRowBandSize tblStyleColBandSize tblW jc tblCellSpacing "
             "tblInd tblBorders shd tblLayout tblCellMar tblLook tblCaption tblDescription tblPrChange",
    "tcPr": "cnfStyle tcW gridSpan hMerge vMerge tcBorders shd noWrap tcMar textDirection tcFitText vAlign hideMark "
            "headers cellIns cellDel cellMerge tcPrChange",
    "rPr": "rStyle rFonts b bCs i iCs caps smallCaps strike dstrike outline shadow emboss imprint noProof snapToGrid "
           "vanish webHidden color spacing w kern position sz szCs highlight u effect bdr shd fitText vertAlign rtl "
           "cs em lang eastAsianLayout specVanish oMath",
}


def fix_abs_bars(doc) -> None:
    """|x| comes from pandoc as m:d with begChr = endChr = "|" and an empty m:sepChr. LibreOffice then draws the
    closing bar as ")" (seen in the PDF as |Δ_i) ). Dropping the empty separator (a one-argument delimiter shows no
    separator in Word either) makes LibreOffice draw both bars; Word is unaffected."""
    m = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
    for dpr in doc.element.body.iter(m + "dPr"):
        beg = dpr.find(m + "begChr")
        sep = dpr.find(m + "sepChr")
        n_args = len(dpr.getparent().findall(m + "e"))
        if beg is not None and beg.get(m + "val") == "|" and sep is not None and not sep.get(m + "val") and n_args == 1:
            dpr.remove(sep)


def normalize_order(doc) -> None:
    w = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    roots = [doc.element.body, doc.styles.element]
    for tag, names in SCHEMA_ORDER.items():
        order = {n: i for i, n in enumerate(names.split())}
        for root in roots:
            for el in root.iter(w + tag):
                kids = [c for c in el if c.tag.startswith(w) and c.tag[len(w):] in order]
                if not kids:
                    continue
                last = {}
                for c in kids:
                    last[c.tag] = c
                for c in kids:
                    el.remove(c)
                keep = sorted(last.values(), key=lambda c: order[c.tag[len(w):]])
                pos = 0
                for c in keep:
                    el.insert(pos, c)
                    pos += 1


def number_equations(doc) -> None:
    """Display formulas: move the trailing "(n)" out of the formula into a right-aligned cell of a borderless
    three-column table, so the number sits at the right margin in Word and in LibreOffice alike."""
    M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
    for p in list(doc.paragraphs):
        omp = p._p.find(qn("m:oMathPara"))
        if omp is None:
            continue
        om = omp.find(qn("m:oMath"))
        kids = list(om)
        if not kids or kids[-1].tag != M + "d":
            continue
        num = "".join(t.text or "" for t in kids[-1].iter(M + "t")).strip()
        mnum = re.fullmatch(r"\d", num)
        if not mnum:
            continue
        tail = [kids[-1]]
        for el in reversed(kids[:-1]):  # the spacing (\\qquad) before the number
            if el.tag == M + "r" and not "".join(t.text or "" for t in el.iter(M + "t")).strip():
                tail.append(el)
            else:
                break
        for el in tail:
            om.remove(el)
        side, mid = 850, TEXT_W - 2 * 850
        tbl = doc.add_table(rows=1, cols=3)._tbl
        tblpr = tbl.tblPr
        for tag in ("w:tblStyle", "w:tblW", "w:tblLook"):
            for old in tblpr.findall(qn(tag)):
                tblpr.remove(old)
        tblpr.append(tblpr.makeelement(qn("w:tblW"), {qn("w:w"): str(TEXT_W), qn("w:type"): "dxa"}))
        tblpr.append(tblpr.makeelement(qn("w:tblLayout"), {qn("w:type"): "fixed"}))
        for gc, wv in zip(tbl.find(qn("w:tblGrid")).findall(qn("w:gridCol")), (side, mid, side)):
            gc.set(qn("w:w"), str(wv))
        tcs = tbl.findall(".//" + qn("w:tc"))
        for tc, wv in zip(tcs, (side, mid, side)):
            tcpr = tc.get_or_add_tcPr()
            tcpr.append(tcpr.makeelement(qn("w:tcW"), {qn("w:w"): str(wv), qn("w:type"): "dxa"}))
            va = OxmlElement("w:vAlign")
            va.set(qn("w:val"), "center")
            tcpr.append(va)
        p._p.addprevious(tbl)
        mid_tc = tcs[1]
        mid_tc.remove(mid_tc.find(qn("w:p")))
        mid_tc.append(p._p)
        p.paragraph_format.first_line_indent = Mm(0)
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        num_p = tcs[2].find(qn("w:p"))
        from docx.text.paragraph import Paragraph
        np_ = Paragraph(num_p, p._parent)
        np_.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        np_.paragraph_format.first_line_indent = Mm(0)
        run = np_.add_run(f"({num})")
        run.font.name, run.font.size = FONT, Pt(SMALL_PT)


def render_pdf() -> None:
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["soffice", f"-env:UserInstallation=file://{td}/lo", "--headless", "--convert-to", "pdf",
                        "--outdir", str(HERE), str(OUT)], check=True, capture_output=True)
    info = subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True).stdout
    pages = re.search(r"Pages:\s+(\d+)", info).group(1)
    print("wrote", PDF, "| pages:", pages)


if __name__ == "__main__":
    main()
