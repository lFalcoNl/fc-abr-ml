#!/usr/bin/env python3
"""Build stattia_fcabr_ictee.docx and .pdf from stattia_fcabr_ictee.md in the layout of the journal
"Інфокомунікаційні технології та електронна інженерія" (ICTEE, Lviv Polytechnic).

The journal's own template (jicteepapertamplate.doc, converted once to _src/tpl_docx/template.docx with LibreOffice)
is the pandoc reference document, so the styles, page set-up and running header come from it. Direct formatting then
applies the author instructions (https://science.lpnu.ua/uk/ictee/instrukciya-dlya-avtoriv): A4; margins left 20,
right 15, top 25, bottom 25 mm; page number top right 10 mm from the edge; Times New Roman 11 pt, line spacing 1.1,
first-line indent 1 cm, justified; title 14 pt bold capitals centred; authors 10 pt bold centred; affiliation 10 pt
italic centred; abstract with indents 15/10 mm; keywords and UDC indented 20 mm, 10 pt; subheadings 11 pt bold left;
figure captions 9.5 pt italic centred below; table number right italic, table title centred bold 11 pt, table text
10 pt; formulas centred with the number in brackets at the right margin; references 11 pt italic, numbered.

Usage: python3 build_ictee.py   (needs pandoc, python-docx, LibreOffice)"""

from __future__ import annotations

import copy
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
PAPER = HERE.parent.parent  # paper_uk: figures/ are resolved from here
SRC = HERE / "stattia_fcabr_ictee.md"
OUT = HERE / "stattia_fcabr_ictee.docx"
TEMPLATE = HERE / "_src" / "tpl_docx" / "template.docx"
FONT = "Times New Roman"
TEXT_W = 9921  # twips: 210 - 20 - 15 = 175 mm
J, C, L, R = (WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
              WD_ALIGN_PARAGRAPH.RIGHT)
AUTHOR_HEADER = "П. Макогон"
MISSING = {"FirstParagraph": "First Paragraph", "Compact": "Compact", "CaptionedFigure": "Captioned Figure",
           "ImageCaption": "Image Caption", "TableCaption": "Table Caption"}


def set_runs(p, size=None, bold=None, italic=None, font=FONT):
    for r in p.runs:
        if size is not None:
            r.font.size = Pt(size)
        if bold is not None:
            r.font.bold = bold
        if italic is not None:
            r.font.italic = italic
        r.font.name = font
        rpr = r._r.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts")
            rpr.insert(0, rf)
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(a), font)


def fmt(p, align=None, left=0.0, right=0.0, first=0.0, before=0, after=0, line=1.1, keep=False):
    pf = p.paragraph_format
    if align is not None:
        pf.alignment = align
    pf.left_indent, pf.right_indent, pf.first_line_indent = Mm(left), Mm(right), Mm(first)
    pf.space_before, pf.space_after = Pt(before), Pt(after)
    pf.line_spacing = line
    if keep:
        pf.keep_with_next = True


def col_widths(t, size):
    """Every column gets at least its longest word; the rest of the width goes where it saves most wrapped lines."""
    pad = 140
    body, head = size * 20 * 0.53, size * 20 * 0.62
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
    for tag in ("w:tblW", "w:tblLayout", "w:jc", "w:tblCellMar", "w:tblBorders", "w:tblInd"):
        for old in tblpr.findall(qn(tag)):
            tblpr.remove(old)
    tblpr.append(tblpr.makeelement(qn("w:tblW"), {qn("w:w"): str(TEXT_W), qn("w:type"): "dxa"}))
    tblpr.append(tblpr.makeelement(qn("w:jc"), {qn("w:val"): "center"}))
    tblpr.append(tblpr.makeelement(qn("w:tblLayout"), {qn("w:type"): "fixed"}))
    mar = OxmlElement("w:tblCellMar")
    for side in ("left", "right"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:w"), "40")
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblpr.append(mar)
    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{side}")
        for k, v in (("val", "single"), ("sz", "4"), ("space", "0"), ("color", "000000")):
            e.set(qn(f"w:{k}"), v)
        borders.append(e)
    tblpr.append(borders)
    order = ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize", "tblStyleColBandSize", "tblW",
             "jc", "tblCellSpacing", "tblInd", "tblBorders", "shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption",
             "tblDescription"]
    kids = sorted(tblpr, key=lambda e: order.index(e.tag.split("}")[1]) if e.tag.split("}")[1] in order else 99)
    for e in kids:
        tblpr.append(e)
    widths = col_widths(t, size)
    grid = t._tbl.find(qn("w:tblGrid"))
    for gc, wv in zip(grid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(wv))
    for ri, row in enumerate(t.rows):
        trpr = row._tr.get_or_add_trPr()
        for old in list(trpr):
            trpr.remove(old)
        trpr.append(OxmlElement("w:cantSplit"))
        if ri == 0:
            trpr.append(OxmlElement("w:tblHeader"))
        for j, tc in enumerate(row._tr.findall(qn("w:tc"))):
            tcpr = tc.get_or_add_tcPr()
            for old in tcpr.findall(qn("w:tcW")) + tcpr.findall(qn("w:tcBorders")):
                tcpr.remove(old)
            tcpr.insert(0, tcpr.makeelement(qn("w:tcW"), {qn("w:w"): str(widths[j]), qn("w:type"): "dxa"}))
        for cell in row.cells:
            for p in cell.paragraphs:
                fmt(p, align=L, line=1.0)
                set_runs(p, size=size, bold=True if ri == 0 else None)


def tabs(p, stops):
    ppr = p._p.get_or_add_pPr()
    for old in ppr.findall(qn("w:tabs")):
        ppr.remove(old)
    el = OxmlElement("w:tabs")
    for kind, pos in stops:
        t = OxmlElement("w:tab")
        t.set(qn("w:val"), kind)
        t.set(qn("w:pos"), str(pos))
        el.append(t)
    # w:tabs must precede w:spacing/w:ind/w:jc in pPr, otherwise Word and LibreOffice ignore the stops
    succ = [qn(f"w:{x}") for x in ("suppressAutoHyphens", "kinsoku", "wordWrap", "overflowPunct", "topLinePunct",
                                   "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd", "snapToGrid", "spacing",
                                   "ind", "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc", "textDirection",
                                   "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr",
                                   "sectPr", "pPrChange")]
    nxt = next((c for c in ppr if c.tag in succ), None)
    if nxt is not None:
        nxt.addprevious(el)
    else:
        ppr.append(el)


def run_text(p, text, italic=False):
    r = p.add_run(text)
    r.italic = italic
    return r


def make_reference(path: Path) -> None:
    """The journal template converted from .doc has no table or default character styles, and LibreOffice then lays
    pandoc tables out wrongly. Add the pandoc styles that the template lacks; the template's own styles stay as they are."""
    import zipfile
    dflt = subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"], check=True,
                          capture_output=True).stdout
    import io
    dstyles = zipfile.ZipFile(io.BytesIO(dflt)).read("word/styles.xml").decode("utf-8")
    with zipfile.ZipFile(TEMPLATE) as zin, zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/styles.xml":
                t = data.decode("utf-8")
                have = set(re.findall(r'w:styleId="([^"]+)"', t))
                add = [m.group(0) for m in re.finditer(r'<w:style [^>]*w:styleId="([^"]+)".*?</w:style>', dstyles, re.S)
                       if m.group(1) not in have]
                data = t.replace("</w:styles>", "".join(add) + "</w:styles>").encode("utf-8")
            zout.writestr(item, data)


def preprocess(s: str) -> tuple[str, list[str]]:
    """Take the '\\qquad (n)' equation numbers out of display formulas; they are set at the right margin later."""
    nums = []

    def strip(m):
        nums.append(m.group(2))
        return m.group(1) + "$$"

    s = re.sub(r"(\$\$.*?)\s*\\qquad\s*\((\d+)\)\s*\$\$", strip, s, flags=re.S)
    s = re.sub(r"^<!--.*?-->\s*\n", "", s, flags=re.M)
    return s, nums


def main() -> None:
    s, eq_nums = preprocess(SRC.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as td:
        clean = Path(td) / "src.md"
        clean.write_text(s, encoding="utf-8")
        ref = Path(td) / "reference.docx"
        make_reference(ref)
        subprocess.run(["pandoc", str(clean), "-o", str(OUT), f"--reference-doc={ref}",
                        f"--resource-path={PAPER}", "-f", "markdown+pipe_tables+implicit_figures+fenced_divs"],
                       check=True, cwd=PAPER)
    doc = Document(str(OUT))
    st = doc.styles
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.left_margin, sec.right_margin, sec.top_margin, sec.bottom_margin = Mm(20), Mm(15), Mm(25), Mm(25)
    sec.header_distance, sec.footer_distance = Mm(10), Mm(10)
    sec.different_first_page_header_footer = True
    # running header of the template: author(s) left, page number right (10 mm from the top edge)
    for hp in sec.header.paragraphs:
        texts = [t for t in hp._p.iter(qn("w:t"))]
        if texts and texts[0].text.strip() and not texts[0].text.strip().isdigit():
            texts[0].text = AUTHOR_HEADER
        tabs(hp, [("clear", 4153), ("clear", 8306), ("center", TEXT_W // 2), ("right", TEXT_W)])
        set_runs(hp, size=10)
        for r in hp.runs[:1]:
            r.font.italic = True

    eq_i = 0
    title_seen = 0
    after_heading_block = False
    paras = list(doc.paragraphs)
    for i, p in enumerate(paras):
        sid = p._p.pPr.pStyle.val if p._p.pPr is not None and p._p.pPr.pStyle is not None else ""
        name = p.style.name if p.style is not None else MISSING.get(sid, sid)
        if p.style is None:  # pandoc styles absent from the journal template: base them on Normal
            p.style = st["Normal"]
        text = p.text.strip()
        if name == "Heading":  # article title (Ukrainian at the top, English after the references)
            title_seen += 1
            fmt(p, align=C, before=0 if title_seen == 1 else 12, after=14, line=1.0, keep=True)
            set_runs(p, size=14, bold=True)
            if title_seen == 2:
                p.paragraph_format.page_break_before = True
        elif name == "AU":
            fmt(p, align=C, after=7, line=1.0, keep=True)
            set_runs(p, size=10, bold=True)
        elif name == "PI":
            is_aff = any(r.italic for r in p.runs)
            fmt(p, align=C, after=14, line=1.0, keep=True)
            set_runs(p, size=10, italic=is_aff)
        elif name == "copyright":  # date of submission
            fmt(p, align=C, after=14, line=1.0)
            set_runs(p, size=10, italic=True)
        elif name == "Abstract":
            fmt(p, align=J, left=15, right=10, after=14, line=1.0)
            set_runs(p, size=10)  # published issues set the abstract in regular weight;
            for r in p.runs:  # only the run-in headings of the structured abstract are bold
                r.font.bold = bool(r.bold)
        elif name == "Keywords":
            is_udc = text.startswith("УДК")
            fmt(p, align=L, left=20, after=14 if is_udc else 4, line=1.0)
            set_runs(p, size=10, italic=None if is_udc else True)
            for r in p.runs:  # only the label ("Ключові слова:", "УДК:") is bold, as in published issues
                r.font.bold = bool(r.bold)
        elif name == "Heading 1":
            fmt(p, align=L, before=10, after=5, keep=True, line=1.1)
            set_runs(p, size=11, bold=True)
        elif name == "Heading 2":
            fmt(p, align=L, before=6, after=3, keep=True, line=1.1)
            set_runs(p, size=11, bold=True)
        elif name == "Literature":
            ppr = p._p.get_or_add_pPr()
            num = OxmlElement("w:numPr")
            for tag, val in (("w:ilvl", "0"), ("w:numId", "0")):
                e = OxmlElement(tag)
                e.set(qn("w:val"), val)
                num.append(e)
            ppr.insert(1, num)
            fmt(p, align=J, left=7.5, first=-7.5, after=0, line=1.1)
            set_runs(p, size=11, italic=True)
        elif name in ("Captioned Figure", "Figure"):
            p.style = st["Figure"]
            fmt(p, align=C, before=6, after=2, line=1.0, keep=True)
        elif name in ("Image Caption", "Caption"):
            p.style = st["FigureName"]
            fmt(p, align=C, before=0, after=6, line=1.0)
            set_runs(p, size=9.5, italic=True)
        elif name == "Table Caption":  # "Таблиця N – title" -> number (right, italic) + title (centred, bold)
            m = re.match(r"(Таблиця \d+)\s*–\s*(.*)", text, re.S)
            num_p = copy.deepcopy(p._p)
            p._p.addprevious(num_p)
            from docx.text.paragraph import Paragraph
            np_ = Paragraph(num_p, p._parent)
            for r in list(np_.runs)[1:]:
                r._r.getparent().remove(r._r)
            for tag in ("w:hyperlink", "w:bookmarkStart", "w:bookmarkEnd", "m:oMath", "m:oMathPara"):
                for h in num_p.findall(qn(tag)):
                    num_p.remove(h)
            np_.runs[0].text = m.group(1)
            np_.style = st["TableNumber"]
            fmt(np_, align=R, before=6, after=0, line=1.0, keep=True)
            set_runs(np_, size=11, italic=True, bold=False)
            # drop the "Таблиця N – " prefix from the title paragraph
            prefix = m.group(1)
            for r in p.runs:
                if prefix in r.text or r.text.startswith("Таблиця"):
                    r.text = re.sub(r"^Таблиця \d+\s*–\s*", "", r.text)
                    break
            p.style = st["TableName"]
            fmt(p, align=C, before=0, after=3, line=1.0, keep=True)
            set_runs(p, size=11, bold=True)
        elif p._p.findall(qn("m:oMathPara")):  # display formula: centre tab, number at the right margin
            omp = p._p.find(qn("m:oMathPara"))
            maths = omp.findall(qn("m:oMath"))
            p._p.remove(omp)
            p.style = st["Equation"]
            fmt(p, align=L, before=4, after=4, line=1.0)
            tabs(p, [("center", TEXT_W // 2), ("right", TEXT_W)])
            run_text(p, "\t")
            anchor = p.runs[-1]._r
            for mth in maths:
                anchor.addnext(mth)
                anchor = mth
            run_text(p, "\t")
            if eq_i < len(eq_nums):
                run_text(p, f"({eq_nums[eq_i]})")
            set_runs(p, size=11)
            eq_i += 1
        elif name == "Source Code":
            fmt(p, align=L, before=4, after=4, line=1.0)
            set_runs(p, size=9, font="Courier New")
        elif name in ("First Paragraph", "Body Text", "Compact", "Normal"):
            in_cell = p._p.getparent().tag == qn("w:tc")
            if in_cell:
                continue
            if name != "Compact":
                p.style = st["Normal"]
            fmt(p, align=J, first=10 if name != "Compact" else 0, line=1.1)
            if text.startswith("де "):
                p.paragraph_format.first_line_indent = Mm(0)
            set_runs(p, size=11)
    assert eq_i == len(eq_nums), (eq_i, len(eq_nums))

    for t in doc.tables:
        ncol = len(t.columns)
        fit_table(t, 9 if ncol >= 9 else 10)
        nxt = t._tbl.getnext()
        if nxt is not None and nxt.tag == qn("w:p"):
            ppr = nxt.get_or_add_pPr()
            sp = ppr.find(qn("w:spacing"))
            if sp is None:
                sp = OxmlElement("w:spacing")
                ppr.append(sp)
            sp.set(qn("w:before"), "120")
    # document language for spelling and hyphenation
    for el in doc.styles.element.iter(qn("w:lang")):
        el.set(qn("w:val"), "uk-UA")
    doc.core_properties.title = "Керування бітрейтом відео на зважених за ризиком квантильних сценаріях"
    doc.core_properties.author = AUTHOR_HEADER
    doc.core_properties.subject = "УДК 004.738.5:004.85"
    doc.core_properties.keywords = "FC-ABR; DASH; ABR"
    doc.core_properties.comments = ""
    # math glyphs that LibreOffice's OMML import mis-renders: "*" in a superscript shows as a red "¿",
    # and the overline accent U+203E shows as an acute; use U+2217 and the combining macron (Word's \bar)
    for t in doc.element.body.iter(qn("m:t")):
        if t.text == "*":
            t.text = "∗"
    for c in doc.element.body.iter(qn("m:chr")):
        if c.get(qn("m:val")) == "‾":
            c.set(qn("m:val"), "̄")
    doc.save(str(OUT))
    print("wrote", OUT, "| formulas:", eq_i, "| tables:", len(doc.tables))
    with tempfile.TemporaryDirectory() as prof:
        subprocess.run(["soffice", f"-env:UserInstallation=file://{prof}", "--headless", "--norestore",
                        "--convert-to", "pdf", "--outdir", str(HERE), str(OUT)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    pdf = OUT.with_suffix(".pdf")
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    print("pdf pages:", re.search(r"Pages:\s+(\d+)", info).group(1))


if __name__ == "__main__":
    main()
