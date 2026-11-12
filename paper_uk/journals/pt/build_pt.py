#!/usr/bin/env python3
"""Build the version for «Проблеми телекомунікацій» (KhNURE): stattia_fcabr_pt.docx, .pdf (LibreOffice) and the
separate abstract file abstract_pt.docx.

Layout from the journal's requirements (Vimogi.pdf, c. 2020, known from search snippets only; the journal site and
template could not be opened from this session): A4; body Palatino Linotype 12 pt, single spacing, 1 cm paragraph
indent; title in capitals, bold, 12 pt; UDC left without indent; reference lists Palatino Linotype 11 pt, Harvard
style, plus a Latin-script References list. Margins (20 mm), headings (bold, centred) and table sizes are our choice
(not stated in the sources seen). Figures centred with the caption below, table captions above; formulas are Word
equations. In the PDF, LibreOffice uses P052 (URW Palatino clone, fonts-urw-base35) for Palatino Linotype.

Usage: python3 build_pt.py"""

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
SRC = HERE / "stattia_fcabr_pt.md"
OUT = HERE / "stattia_fcabr_pt.docx"
PDF = HERE / "stattia_fcabr_pt.pdf"
ABS = HERE / "abstract_pt.docx"
FONT = "Palatino Linotype"
TEXT_W = 9638  # twips: 170 mm
REF_PT = 11  # font size of the two reference lists (journal: 11 pt)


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
            pf.space_before = Pt(6)
            pf.space_after = Pt(3)
            pf.keep_with_next = True
            pf.alignment = C
            if name == "Heading 3":
                pf.first_line_indent = Mm(10)
        elif name in ("Image Caption", "Caption"):
            style_font(st, 11)
            pf.alignment = C
            pf.space_after = Pt(6)
        elif name == "Table Caption":
            style_font(st, 11)
            pf.alignment = L
            pf.space_before = Pt(6)
            pf.space_after = Pt(2)
            pf.keep_with_next = True
        elif name == "Captioned Figure":
            style_font(st, 12)
            pf.alignment = C
            pf.space_before = Pt(6)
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
            pf.first_line_indent = Mm(10)
            pf.alignment = J
    for st in doc.styles:
        if st.type == 2 and st.name == "Verbatim Char":
            style_font(st, 9, font="Courier New")
    for sec in doc.sections:
        sec.page_width, sec.page_height = Mm(210), Mm(297)
        sec.top_margin = sec.left_margin = sec.right_margin = Mm(20)
        sec.bottom_margin = Mm(20)
    doc.save(str(path))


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
        sec.page_width, sec.page_height = Mm(210), Mm(297)
        sec.top_margin = sec.left_margin = sec.right_margin = Mm(20)
        sec.bottom_margin = Mm(20)
    for t in doc.tables:
        if t.rows and t.rows[0].cells and any(c.text.strip() for c in t.rows[0].cells):
            fit_table(t, 8 if len(t.columns) >= 8 else 9)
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
    # title block: (alignment, first-line indent mm, bold, italic, space before pt, space after pt)
    block = {"PT UDC": (L, 0, False, False, 0, 6), "PT Author": (C, 0, True, False, 6, 0),
             "PT Affil": (C, 0, False, True, 0, 6), "PT Title": (C, 0, True, False, 6, 6),
             "PT Abstract": (J, 10, False, False, 0, 3), "PT Keywords": (J, 10, None, False, 0, 6)}
    for p in doc.paragraphs:
        cfg = block.get(p.style.name)
        if cfg is None:
            continue
        al, ind, bold, ital, sb, sa = cfg
        pf = p.paragraph_format
        pf.alignment, pf.first_line_indent = al, Mm(ind)
        pf.space_before, pf.space_after, pf.line_spacing = Pt(sb), Pt(sa), 1.0
        for r in p.runs:
            r.font.name, r.font.size = FONT, Pt(12)
            if bold is not None:
                r.font.bold = bold
            if ital:
                r.font.italic = True
    for p in doc.paragraphs:
        if p.style.name == "PT Ref":
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Mm(-7.5)
            p.paragraph_format.left_indent = Mm(7.5)
            p.paragraph_format.space_after = Pt(0)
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
    doc.save(str(OUT))
    assert OUT.stat().st_size > 100_000, OUT.stat().st_size
    print("wrote", OUT, "| equations (m:oMath):", n_eq, "| tables:", len(doc.tables))
    make_abstract_file()
    render_pdf()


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
        run.font.name, run.font.size = FONT, Pt(12)


def make_abstract_file() -> None:
    """abstract_pt.docx: the separate abstract file the journal asks for (author, title, abstract, keywords in
    Ukrainian and English), taken from the article text."""
    src = SRC.read_text(encoding="utf-8")
    keep = ("PT Author", "PT Affil", "PT Title", "PT Abstract", "PT Keywords")
    divs = re.findall(r'::: \{custom-style="([^"]+)"\}\n(.*?)\n:::', src, flags=re.S)
    md = "\n\n".join(f'::: {{custom-style="{st}"}}\n{tx}\n:::' for st, tx in divs if st in keep)
    with tempfile.TemporaryDirectory() as td:
        ref = Path(td) / "ref.docx"
        make_reference(ref)
        m = Path(td) / "abs.md"
        m.write_text(md, encoding="utf-8")
        subprocess.run(["pandoc", str(m), "-o", str(ABS), f"--reference-doc={ref}"], check=True)
    d = Document(str(ABS))
    for p in d.paragraphs:
        p.paragraph_format.first_line_indent = Mm(0 if p.style.name in ("PT Author", "PT Affil", "PT Title") else 10)
        if p.style.name in ("PT Author", "PT Affil", "PT Title"):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        else:
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for r in p.runs:
            r.font.name, r.font.size = FONT, Pt(12)
            if p.style.name in ("PT Author", "PT Title"):
                r.font.bold = True
    for sec in d.sections:
        sec.page_width, sec.page_height = Mm(210), Mm(297)
        sec.top_margin = sec.left_margin = sec.right_margin = Mm(20)
        sec.bottom_margin = Mm(20)
    d.save(str(ABS))
    print("wrote", ABS)


def render_pdf() -> None:
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(["soffice", f"-env:UserInstallation=file://{td}/lo", "--headless", "--convert-to", "pdf",
                        "--outdir", str(HERE), str(OUT)], check=True, capture_output=True)
    info = subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True).stdout
    pages = re.search(r"Pages:\s+(\d+)", info).group(1)
    print("wrote", PDF, "| pages:", pages)


if __name__ == "__main__":
    main()
